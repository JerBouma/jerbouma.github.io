---
title: "How to Read the Yield Curve and What It Says"
seo_title: "How to Read the Yield Curve: Shape, Slope and Recession Odds"
date: 2028-05-23 15:00:00 +0200
last_modified_at: 2028-05-23
permalink: /articles/read-the-yield-curve
excerpt: "In June 2023 a three-month US Treasury bill paid 5.4% and a ten-year Treasury 3.8%, and the New York Fed's model put the odds of a recession at about 70%, but no recession followed. Four worked examples in Python for the shape of the curve, its slope, other countries and the recession odds."
description: "How to read the yield curve in Python: the US Treasury curve, the 10-year minus 2-year and 3-month spreads, other countries and the recession probability."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Macroeconomics, Finance How-to]
share: true
standfirst: "The yield curve is the line through the interest rates a government pays for borrowing over a month, a year or thirty years. Its shape is read as a forecast, and getting it for any country takes one method call in Python, with no key or sign-up."
key_points:
  - "The US curve was inverted in June 2023, with the three-month bill at 5.4% and the ten-year Treasury at 3.8%. By the end of 2025 it sloped upward again from two years out."
  - "The 10-year minus 2-year spread was below zero from mid-2022 to mid-2024, while the 10-year minus 3-month spread also inverted in 2019 and kept dipping below zero until mid-2025."
  - "The New York Fed's model put the odds of a US recession at 71% in May 2023, and no recession had come by the end of 2025."
cover:
  image: /assets/images/articles/read-the-yield-curve/cover.jpg
  alt: "A painting of a river valley with a broken Roman stone bridge, one high arch still standing on the right, a sandy path down the hillside on the left and blue mountains in the distance."
  credit: "The Bridge at Narni, Jean-Baptiste-Camille Corot, 1826, Musée du Louvre, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Le_pont_de_Narni_-_Jean-Baptiste_Camille_Corot_-_Mus%C3%A9e_du_Louvre_Peintures_RF_1613.jpg"
  position: "50% 50%"
  creator: "Jean-Baptiste-Camille Corot"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
At the end of June 2023 the US government paid 5.4% a year to borrow for three months and 3.8% to borrow for ten years. Lending for longer normally earns more, so a curve like that is called inverted, and in the United States it has come before every recession since the 1960s. This time the economy kept growing, and by the end of 2025 the curve had turned the right way up again.

To read the yield curve and judge how far to trust it, you need four answers: what shape the curve has, which two rates you compare, how other countries compare and what odds of a recession the slope implies. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, each is one method call, and none of them needs a key. Below are four worked examples with data up to December 2025, retrieved on 21 December 2026, and a section on how the choice of short rate can double the size of an inversion.

<div class="ca-strip">
  <div><strong>1 curve</strong><span>US Treasuries from one month to 30 years</span></div>
  <div><strong>2 spreads</strong><span>10-year minus 2-year and minus 3-month</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>No key</strong><span>the rates data is free to use</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-lock-open" aria-hidden="true"></i><p class="ca-card-title">No API key</p><p>The yields come from the US Treasury, the OECD and central banks, and the recession dates from the NBER. The Toolkit fetches them for you, so there is nothing to sign up for.</p></div>
</div>

The company data elsewhere in the Toolkit needs a key from Financial Modeling Prep, but none of the examples here do. A free key from FRED is optional: with it, the recession probability in the last example uses the Federal Reserve's own series and goes back further than 1990.

## Getting the Data

The steps are the same for every country:

1. Install the library with `pip install financetoolkit`.
2. Create a `FixedIncome` object for the full curve, or an `Economics` object for the slope and the recession odds, with the period you want.
3. Call the method, such as `get_government_bond_yield_curve`, with one or more countries.
{: .ca-steps}

The US Treasury publishes a yield for every maturity it borrows at, every trading day. To create a `FixedIncome` object for the end of 2021 to the end of 2025:

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2021-12-01", end_date="2025-12-31")
```

To get the US curve at the end of every month:

```python
curve = fixedincome.get_government_bond_yield_curve(countries="United States", period="monthly")
curve["United States"][["3M", "2Y", "10Y", "30Y"]].tail(3)
```

Which returns, for the last three months of 2025:

| | 3M | 2Y | 10Y | 30Y |
|:--|--:|--:|--:|--:|
| October 2025 | 0.0389 | 0.0360 | 0.0411 | 0.0467 |
| November 2025 | 0.0388 | 0.0347 | 0.0402 | 0.0467 |
| December 2025 | 0.0367 | 0.0347 | 0.0418 | 0.0484 |

Each number is a yield as a fraction, so 0.0418 is 4.18%, on the last trading day of the month. The columns are the maturities, from one month (1M) to thirty years (30Y), and each country gets its own block of columns, so several countries can come back in one table.

## What You Can Read From It

Each example below starts with the question you want answered and the call that answers it. **The curve, its slope and the recession odds all come from the same rates, and which two rates you compare decides what you see.**

<div class="ca-nav">
  <a href="#shape"><i class="fas fa-bezier-curve" aria-hidden="true"></i>Shape</a>
  <a href="#spreads"><i class="fas fa-arrows-up-down" aria-hidden="true"></i>Spreads</a>
  <a href="#countries"><i class="fas fa-earth-europe" aria-hidden="true"></i>Countries</a>
  <a href="#probability"><i class="fas fa-percent" aria-hidden="true"></i>Recession odds</a>
</div>

### What shape is the curve? {#shape}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What were the US Treasury yields for every maturity from one month to 30 years at the end of December 2021, June 2023 and December 2025?<span class="ca-q__tool">Finance Toolkit · rates · get_government_bond_yield_curve</span></p></div>

The yield curve puts the yields of all maturities side by side, from the shortest bill to the longest bond. Short yields follow the central bank's rate closely, while long yields also carry what investors expect for rates over the years ahead. To pick three month-ends from the curve:

```python
us_curve = curve["United States"].loc[["2021-12", "2023-06", "2025-12"]]
```

In three and a half years the curve went from steep to upside down and back:

{% capture code_shape %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2021-12-01", end_date="2025-12-31")

curve = fixedincome.get_government_bond_yield_curve(countries="United States", period="monthly")

maturities = ["1M", "2M", "3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y", "20Y", "30Y"]
us_curve = curve["United States"].loc[["2021-12", "2023-06", "2025-12"], maturities].T
```
{% endcapture %}
{% include ft-chart.html id="ychow-shape" src="/assets/data/article-charts.json" label="US Treasury yield curve" code=code_shape mcp="What were the US Treasury par yields for every maturity from one month to 30 years on the last trading day of December 2021, June 2023 and December 2025?" %}

At the end of 2021 a three-month bill paid almost nothing and the ten-year Treasury 1.5%, the usual upward slope. By June 2023 the Federal Reserve had raised its rate by five percentage points to bring inflation down. Bills paid 5.4% and the ten-year 3.8%, and from six months to ten years every maturity paid less than the one before it.

The curve of December 2025 is less simple. It dips from 3.7% for three months to 3.5% for one and two years, and then rises to 4.8% for thirty years. The dip shows that markets expected the Fed, which had cut its rate three times that autumn, to keep cutting.

<div class="ca-take"><p>Look at the whole curve before you boil it down to one number.</p></div>

### Which spread inverted first? {#spreads}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What were the 10-year minus 2-year and the 10-year minus 3-month US Treasury spreads at the end of every month from 2019 to 2025, and in which months was each below zero?<span class="ca-q__tool">Finance Toolkit · rates · get_government_bond_yield_curve</span></p></div>

The slope of the curve is usually measured as one spread: the ten-year yield minus a shorter one. Markets and the press mostly quote the ten-year minus the two-year, while economists who study recessions mostly use the ten-year minus the three-month bill. To get both from the same curve:

```python
us = curve["United States"]
spreads = {"10Y-2Y": us["10Y"] - us["2Y"], "10Y-3M": us["10Y"] - us["3M"]}
```

The two spreads told different stories for most of the period:

{% capture code_spreads %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2019-01-01", end_date="2025-12-31")

curve = fixedincome.get_government_bond_yield_curve(countries="United States", period="monthly")

us = curve["United States"]
spreads = pd.DataFrame({"10-year minus 2-year": us["10Y"] - us["2Y"], "10-year minus 3-month": us["10Y"] - us["3M"]})

# The months in which each spread was below zero
inverted = {name: spread[spread < 0].index for name, spread in spreads.items()}
```
{% endcapture %}
{% include ft-chart.html id="ychow-spreads" src="/assets/data/article-charts.json" label="Two measures of the US yield curve slope" code=code_spreads mcp="What were the 10-year minus 2-year and the 10-year minus 3-month US Treasury yield spreads on the last trading day of every month from January 2019 to December 2025, and in which months was each below zero?" %}

The ten-year minus two-year spread went below zero in the summer of 2022, a few months after the Fed began raising rates, and stayed there for two years. It turned positive again around the Fed's first rate cut, in September 2024. The three-month spread inverted later, in the autumn of 2022, went deeper, to about 1.9 percentage points below zero, and kept slipping back below zero until the summer of 2025.

At month-ends in 2019, only the three-month spread was below zero, for a few months before the pandemic.

<div class="ca-take"><p>Name the spread you use: the 10-year minus 2-year and the 10-year minus 3-month did not invert at the same time.</p></div>

### How do countries compare? {#countries}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the yield curve slope, the 10-year government bond yield minus the 3-month rate, of the United States, the euro area, the United Kingdom and Japan in every month from 2019 to 2025, and how deep was each inversion?<span class="ca-q__tool">Finance Toolkit · rates · get_yield_curve_slope</span></p></div>

For other countries the Toolkit gives the slope in one number, the ten-year government bond yield minus the three-month interbank rate (the rate at which banks lend to each other), from the OECD. To create an `Economics` object and get it for four economies:

```python
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")
slope = economics.get_yield_curve_slope(countries=["United States", "Euro Area", "United Kingdom", "Japan"], period="monthly")
```

From late 2022 three of the four curves inverted, and Japan's did not:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

countries = ["United States", "Euro Area", "United Kingdom", "Japan"]

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

slope = economics.get_yield_curve_slope(countries=countries, period="monthly")

deepest = slope.min()
deepest_month = slope.idxmin()
months_inverted_since_2022 = (slope.loc["2022":] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="ychow-countries" src="/assets/data/article-charts.json" label="Yield curve slope by country" code=code_countries mcp="What was the yield curve slope, the 10-year government bond yield minus the 3-month interbank rate, of the United States, the Euro Area, the United Kingdom and Japan in every month from January 2019 to December 2025, and in which month was each lowest?" %}

The US curve inverted furthest, to 1.6 points below zero in May 2023, and was last below zero in the spring of 2025. The UK and the euro area followed the same path less deeply, with their lowest point at the end of 2023. Japan's slope dipped just below zero in 2019 and early 2020 and stayed above it after that, as the Bank of Japan held its short rate near zero and only ended negative rates in March 2024.

At the end of 2025 the order had turned around. The euro area had the steepest curve of the four, at 1.2 points, and the US the flattest, at 0.4 points. Next to that, Japan's curve, at 1 point, was the steepest it had been since 2007.

<div class="ca-take"><p>The same slope can mean different things: in Japan it showed the central bank's policy more than the market's outlook.</p></div>

### What are the odds of a recession? {#probability}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the New York Fed's probability of a US recession twelve months ahead, from the 10-year minus 3-month Treasury spread, in every month from 2000 to 2025, and when was it highest?<span class="ca-q__tool">Finance Toolkit · rates · get_yield_curve_recession_probability</span></p></div>

The textbook reading is that an inverted curve warns of a recession about a year ahead, and the Federal Reserve Bank of New York turns that into a number. Its model gives the probability of a US recession twelve months ahead from the ten-year minus three-month spread, using monthly averages. An inverted curve gives a probability above 30%. To get it with the NBER's recession dates:

```python
probability = economics.get_yield_curve_recession_probability()
recessions = economics.get_recession_indicator()
```

The model warned ahead of all three recessions since 2000, and its strongest warning came after all three:

{% capture code_probability %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

probability = economics.get_yield_curve_recession_probability()["Recession Probability"]

# 1 in the months of an NBER recession, 0 otherwise
recessions = economics.get_recession_indicator()["United States"]

peak = probability.max()
peak_month = probability.idxmax()
```
{% endcapture %}
{% include ft-chart.html id="ychow-probability" src="/assets/data/article-charts.json" label="Probability of a US recession twelve months ahead" code=code_probability mcp="What was the probability of a US recession twelve months ahead from the 10-year minus 3-month Treasury spread, as the New York Fed calculates it, in every month from January 2000 to December 2025, and in which month was it highest?" %}

The probability rose above 40% before the recession of 2001, after the dot-com bust, and before the one that began at the end of 2007 and turned into the financial crisis. It came close to 40% again in the summer of 2019, half a year before the pandemic, which no yield curve could have seen coming. In May 2023 it reached 71%, the highest since the early 1980s, and it stayed above 30% for two years. No recession followed by December 2025, when the model gave 20%.

The probability is the slope written in different units, so it carries the same limits. It says how worried the curve is, but not when a recession will start or whether one will. For the test of this signal since 1962, with every warning and false alarm, see [the yield curve as a recession signal](/articles/yield-curve-inversion-recession).

<div class="ca-take"><p>Read the recession probability as a translation of the slope, with the same false alarms.</p></div>

## The Short Rate You Subtract Can Double an Inversion

The slope looks like one number, but the short rate behind it can be a Treasury bill, an interbank rate or the central bank's own rate. They usually move together. In a banking scare they do not, because an interbank rate also carries the risk of lending to a bank.

The UK in late 2007 shows how large that gap can be. After the run on the British bank Northern Rock that September, banks charged each other far more than Bank Rate, the Bank of England's own rate, and the OECD slope fell to 1.7 points below zero by December. Measured against Bank Rate itself, the ten-year gilt, a British government bond, was only 0.8 points below. **About half of that UK inversion was the price of bank credit, and not a forecast of lower rates.** A year later, in October 2008, a month after Lehman Brothers collapsed, the interbank slope was still 1.6 points below zero, while against Bank Rate the curve was already slightly positive.

The same choice moves the US figures too. At the deepest point, in May 2023, the ten-year yield was 1.6 points below the interbank rate, 1.7 points below the bill on a monthly average, and 1.9 points below the bill on the last day of the month. The sign is the same in all three, but a threshold such as "an inversion of more than one point" only works if you keep to one measure.

Japan is the other trap. From 2016 to 2024 the Bank of Japan targeted the ten-year yield itself, under a policy called yield curve control, so the slope mostly showed where the central bank put it. A flat or steep Japanese curve in those years said more about the Bank of Japan's target than about the economy. There is more on that policy in [Japan's yield curve control](/articles/yield-curve-control-japan).

## Tips for Reading the Curve

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-day" aria-hidden="true"></i><p class="ca-card-title">Use daily data</p><p><code>period="daily"</code>, the default of <code>get_government_bond_yield_curve</code>, gives the curve of every trading day.</p></div>
  <div><i class="ca-icon fas fa-globe" aria-hidden="true"></i><p class="ca-card-title">Other curves</p><p>The same method returns the curves of Germany, the euro area, the UK, Japan, Canada and more, each from its central bank or treasury.</p></div>
  <div><i class="ca-icon fas fa-wave-square" aria-hidden="true"></i><p class="ca-card-title">Smooth the slope</p><p><code>transform="sma:3"</code> averages the slope over three months, so a single month around zero stands out less.</p></div>
  <div><i class="ca-icon fas fa-landmark" aria-hidden="true"></i><p class="ca-card-title">Add the policy rate</p><p><code>get_central_bank_policy_rate</code> gives the short rate a central bank sets, for the slope against it instead of the interbank rate.</p></div>
  <div><i class="ca-icon fas fa-calendar" aria-hidden="true"></i><p class="ca-card-title">Go back further</p><p><code>period="yearly"</code> on <code>get_yield_curve_slope</code> gives yearly figures from the Global Macro Database for far more countries and years.</p></div>
  <div><i class="ca-icon fas fa-chart-area" aria-hidden="true"></i><p class="ca-card-title">Mark recessions</p><p><code>get_recession_indicator</code> gives the NBER's US recession months, to shade next to any series.</p></div>
</div>

## Not a Python User?

The same data is available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

For inflation, policy rates and growth across the same four economies, see [how to compare inflation, rates and growth across countries](/articles/compare-inflation-rates-and-growth). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily par yield curve rates from the U.S. Department of the Treasury; long-term (10-year government bond) and short-term (3-month interbank) interest rates from the OECD's Main Economic Indicators; UK Bank Rate from the Bank for International Settlements; US recession months from the NBER. The recession probability uses the coefficients of the Federal Reserve Bank of New York's model. January 2000 to December 2025 (the curve from January 2019), retrieved on 21 December 2026.

**How the series is built:** the Treasury curve with `period="monthly"` keeps the last trading day of each month; the yields are par yields. The spreads are the 10-year yield minus the 2-year and minus the 3-month yield of the same day. The OECD slope is the monthly average 10-year yield minus the monthly average 3-month interbank rate; for the euro area the 10-year yield is an average of member countries. The recession probability is N(-0.5333 - 0.6330 x spread), with the spread in percentage points between the monthly average 10-year yield and the monthly average 3-month bill yield on a bond-equivalent basis, and N the standard normal distribution.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than subtracting the 2-year and 3-month yields from the 10-year yield, counting the months each spread was below zero, and subtracting UK Bank Rate from the OECD's 10-year gilt yield for the comparison in the last section. The OECD has no US value for April 2020.

**Limits:** the 10-year yield also carries a term premium, the extra return for holding a long bond, which has changed over time and was pushed down by central bank bond buying, so the same slope can reflect different expectations. The recession model is fitted on US data, and its record outside the United States is weaker. Seven years of curves show how to read them, and they do not test the signal. The article on the yield curve as a recession signal does that.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome) and [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Arturo Estrella and Frederic S. Mishkin (1996), [The Yield Curve as a Predictor of U.S. Recessions](https://www.newyorkfed.org/research/current_issues/ci2-7.html){:target="_blank"}, Federal Reserve Bank of New York, Current Issues in Economics and Finance 2(7), the paper behind the 10-year minus 3-month spread. Arturo Estrella and Mary R. Trubin (2006), [The Yield Curve as a Leading Indicator: Some Practical Issues](https://www.newyorkfed.org/research/current_issues/ci12-5.html){:target="_blank"}, Current Issues in Economics and Finance 12(5), on which rates to use and how to read the signal. U.S. Department of the Treasury, [Treasury Yield Curve Methodology](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology){:target="_blank"}, how the par yield curve is built.

{% include ft-charts-script.html %}
