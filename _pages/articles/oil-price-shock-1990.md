---
title: "The 1990 Oil Price Shock: Oil Doubled, Then Fell Back"
seo_title: "1990 Oil Price Shock: Iraq's Invasion of Kuwait Explained"
date: 2029-02-27 15:00:00 +0100
last_modified_at: 2028-02-29
permalink: /articles/oil-price-shock-1990
excerpt: "In August 1990 Iraq overran Kuwait and the price of oil doubled within three months. What that did to shares, jobs and prices, and why it was over so quickly."
description: "The 1990 oil price shock explained: crude oil doubled from $17.20 to $34.50 in three months after Iraq invaded Kuwait, the S&P 500 fell 19.9% and the US was in recession."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 1990 Iraqi troops crossed into Kuwait, and the world's oil buyers had to guess how much of the Gulf's oil was about to disappear."
cover:
  image: /assets/images/articles/oil-price-shock-1990/cover.jpg
  alt: "Burning oil wells in the desert outside Kuwait City in March 1991, with flames at the wellheads and black smoke that covers most of the sky."
  credit: "Oil well fires outside Kuwait City, 21 March 1991, Tech. Sgt. David McLeod, US Department of Defense, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Operation_Desert_Storm_22.jpg"
  position: "50% 60%"
  creator: "Tech. Sgt. David McLeod"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1990 Iraq was still deeply in debt from eight years of war with Iran, and much of that money was owed to its neighbours in the Gulf. Saddam Hussein, Iraq's leader, asked them to cancel those debts. They did not, and he accused Kuwait of pumping more oil than it was allowed under its quota in OPEC, the group of oil-exporting countries. That, he said, kept the price too low, and with it Iraq's income. On 2 August 1990 his army crossed the border and overran Kuwait within hours.[^state] This is the story of what that did to oil, to shares and to an American economy that was already losing speed.

## The Embargo Shut In Iraq's and Kuwait's Oil

Within days the United Nations Security Council banned all trade with Iraq and with the Kuwait it now occupied. Together they had produced nearly a tenth of the world's oil, and there were fears at the time that the fighting would spread into Saudi Arabia, the largest producer in OPEC.[^hamilton] The price of crude oil, averaged by the World Bank over its main types, reacted at once:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
oil.index = oil.index.astype(str)

# in dollars of December 2003, the last month of the period
real = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States", rounding=2)
real.index = real.index.astype(str)

# how many times the price rose, and the real peak against that of November 1979
rise = oil.loc["1990-10"] / oil.loc["1990-07"]
real_against_1979 = real.loc["1990-10"] / real.loc["1979-11"]

oil = oil.loc["1989-01":"1991-12"]
real = real.loc["1970-01":"1991-12"]

# the same monthly price up to December 2025
later = Economics(start_date="1989-01-01", end_date="2025-12-31")

oil_to_2025 = later.get_commodity_prices(commodity="Crude oil average")
oil_to_2025.index = oil_to_2025.index.astype(str)
oil_to_2025 = oil_to_2025.loc["1989-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="o90-price" src="/assets/data/article-charts.json" label="Crude oil price from 1989 to 1991, from 1970 to 1991 in real terms, and from 1989 to 2025" code=code_price mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 1989 to December 1991, how many times did it rise between July 1990 and October 1990, and what were the prices of November 1979 and October 1990 when deflated with United States consumer prices with an end date of 31 December 2003, and what was the monthly average crude oil price from January 1989 to December 2025?" %}

**By October a barrel cost twice as much as in July.**

Americans did not queue at petrol stations as they had in the 1970s, and the worry showed in the price instead. The relief came from Saudi Arabia. It had kept a lot of its oil fields idle through the 1980s, and by November it had used that capacity to bring world production back to where it stood before the invasion.[^hamilton] By February 1991 the price was back close to where it had been before the invasion. The shock was also smaller than it looked. Adjusted for the rise in American consumer prices, the peak of 1990 was less than half of the one that followed [the Iranian revolution of 1979](/articles/oil-crisis-1979).

Oil did not stay that cheap for good. In the summer of 2008, when demand from fast-growing economies such as China ran into supply that had stopped growing, the monthly average went above $130 a barrel. In December 2025 it was about $61.

## Wall Street Waited for a War

Investors had no idea whether the crisis would end in a deal, a short war or a long one that set the oil fields of the Gulf on fire. On Wall Street, the S&P 500, the index of the largest American companies, slid through the summer:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2003-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

# each close as a percentage below the highest close up to that day
below_high = (sp500 / sp500.cummax() - 1).loc["1990-01-02":"1991-12-31"]

fall = sp500.loc["1990-10-11"] / sp500.loc["1990-07-16"] - 1
fall_before_invasion = sp500.loc["1990-08-01"] / sp500.loc["1990-07-16"] - 1
trading_days_down = days.index("1990-10-11") - days.index("1990-07-16")
trading_days_back = days.index("1991-02-13") - days.index("1990-10-11")
first_day_of_war = sp500.loc["1991-01-17"] / sp500.loc["1991-01-16"] - 1

sp500 = sp500.loc["1990-01-02":"1991-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="o90-shares" src="/assets/data/article-charts.json" label="S&P 500 from 1990 to 1991, and its distance below its highest close" code=code_shares mcp="What were the daily closes of the S&P 500 (^GSPC) from 2 January 1990 to 31 December 1991, how far did the index fall between its close of 16 July 1990 and its close of 11 October 1990, and on which date did it first close above the level of 16 July 1990 again?" %}

**Through the summer and autumn shares lost almost a fifth of their value, a little short of the fall of a fifth that Wall Street calls a bear market.**

The index had set a record in the middle of July, so part of the fall came before the invasion, but most of it followed. The low came in October, at about the same time as the highest oil price. In the months that followed the United States gathered a coalition of more than thirty countries, and the UN gave Iraq a deadline to leave Kuwait. When the deadline passed, the air war began on the evening of 16 January 1991, after the New York market had closed.[^state]

The next day shares had their best day of those two years, and the price of American crude oil fell by about a third in a single day.[^eia] I read both moves as the end of months of uncertainty about how much oil the war would cost, although the prices themselves don't say why they moved. The ground war lasted four days and ended at the end of February, and by then the index had already passed its record of the previous summer.

## The Economy Had Started to Slow Before the Invasion

The oil shock is often given as the cause of the American recession of 1990 and 1991, and the timing only partly supports that. The National Bureau of Economic Research, which dates the American business cycle, puts the peak, after which the economy started to shrink, in July 1990, the month before the invasion. It puts the end of the recession in the spring of 1991.[^nber] Jobs, unemployment and the growth of GDP, the economy's total output, show how the downturn unfolded:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

# 1 in the months the NBER dates as a recession
recession = economics.get_recession_indicator()
recession.index = recession.index.astype(str).str[:7]
recession_months = recession.loc["1989-01":"1992-12"]

# nonfarm payrolls in millions
payrolls = economics.get_nonfarm_payrolls() / 1000
payrolls.index = payrolls.index.astype(str).str[:7]
payrolls = payrolls.loc["1989-01":"1992-12"]

unemployment = economics.get_unemployment_rate(countries="United States", period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1989-01":"1992-12"]

# real GDP growth on the previous quarter
growth = economics.get_gross_domestic_product_growth(countries="United States")
growth.index = growth.index.astype(str)
growth = growth.loc["1989Q1":"1992Q4"]

# the fall in GDP over the fourth quarter of 1990 and the first of 1991
fall = (1 + growth.loc["1990Q4"]) * (1 + growth.loc["1991Q1"]) - 1
```
{% endcapture %}
{% include ft-chart.html id="o90-economy" src="/assets/data/article-charts.json" label="US nonfarm payrolls, unemployment rate and GDP growth, 1989 to 1992" code=code_economy mcp="Which months between 1989 and 1992 does the NBER recession indicator mark as a US recession, what were US nonfarm payrolls and the US unemployment rate in each month from January 1989 to December 1992, and what was US real GDP growth on the previous quarter from the first quarter of 1989 to the fourth quarter of 1992?" %}

**Employers had stopped adding jobs two months before Iraq invaded.**

Growth had slowed to almost nothing by the summer, so the oil price hit an economy that was close to standing still. What the shock added can be seen in the two quarters after it, the only ones in these four years in which the economy shrank. I can't tell from these figures how much of that was due to oil. The economist James Hamilton counts the episode among the oil shocks that were followed by a recession, and he dates the recession from the same month as the Bureau.[^hamilton]

For the people who lost their jobs, the recession lasted far longer than its official dates. Employers kept cutting after the economy had started to grow again, and by the spring of 1991 about 1.6 million jobs were gone. Unemployment kept rising until the summer of 1992, more than a year after the recession had officially ended.

## The Fed Looked Through the Price of Petrol

More expensive oil reaches shoppers within weeks, through petrol and heating oil. Inflation, the rise in consumer prices over a year, soon picked up, and interest rates reacted:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

# consumer prices against the same month a year earlier
all_items = economics.get_inflation_rate(countries="United States", period="monthly")
core = economics.get_inflation_rate(countries="United States", period="monthly", measure="core")
energy = economics.get_inflation_rate(countries="United States", period="monthly", measure="energy")
for frame in (all_items, core, energy):
    frame.index = frame.index.astype(str)
all_items, core, energy = (frame.loc["1989-01":"1991-12"] for frame in (all_items, core, energy))

# the federal funds target on each day
policy = economics.get_central_bank_policy_rate(period="daily")["United States"]
policy.index = policy.index.astype(str)
policy = policy.loc["1990-01-02":"1991-12-31"]

fixed_income = FixedIncome(start_date="1990-01-02", end_date="1991-12-31")

ten_year = fixed_income.get_treasury_rates()["10 Year"]
ten_year.index = ten_year.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="o90-inflation" src="/assets/data/article-charts.json" label="US consumer price inflation, energy inflation, the federal funds target and the 10-year Treasury yield, 1989 to 1991" code=code_inflation mcp="What was US consumer price inflation for all items, for core and for energy in each month from January 1989 to December 1991, and what were the daily US central bank policy rate and the 10-year US Treasury par yield from 2 January 1990 to 31 December 1991?" %}

**Almost all of the extra inflation came from energy, and inflation without food and energy hardly moved.**

That left the Federal Reserve, the American central bank, in an awkward spot, with prices rising and jobs falling at the same time. Raising its rate would have fought the inflation and deepened the downturn. It had just made a small cut in July and then left its rate alone while the oil price climbed. Once the price had peaked in October it started to cut again, step by step through 1991.

Bond investors were more worried in the first weeks. The yield on 10-year US government bonds, the interest rate investors earn on them, rose by about 0.7 percentage points within a month of the invasion, at the same time as shares fell, because the same shock that hurt companies also raised the inflation investors expected. By the end of the year the yield was below where it had been before the invasion.

## Then and Now: In 2003 the Market Saw the War Coming

Twelve years later the United States went to war with Iraq again, this time after months of open preparation. Once again the oil price climbed before the war, while the stock market waited:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"]
oil.index = oil.index.astype(str)
oil = oil.loc["2002-01":"2003-12"]

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-03", end_date="2003-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)


def around(last_close_before, span=60):
    position = days.index(last_close_before)
    path = sp500.iloc[position - span : position + span + 1]
    return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-span, span + 1))


# the index in the 60 trading days before and after the last close before each war, with that close at 100
paths = pd.DataFrame({"Around 16 January 1991": around("1991-01-16"), "Around 19 March 2003": around("2003-03-19")})
```
{% endcapture %}
{% include ft-chart.html id="o90-then-now" src="/assets/data/article-charts.json" label="Crude oil price from 2002 to 2003, and the S&P 500 around the start of the wars of 1991 and 2003" code=code_then_now mcp="What was the monthly average crude oil price in the World Bank commodity price data from January 2002 to December 2003, and how did the S&P 500 (^GSPC) move in the 60 trading days before and after its closes of 16 January 1991 and 19 March 2003 when each of those closes is set to 100?" %}

**In both wars the oil price peaked before the bombing started, and it fell once the fighting began.**

In early 2003 the price had been pushed up by the coming war and by a general strike in Venezuela, which cut that country's oil output sharply for two months.[^hamilton] When the bombing began in March, the price fell back within weeks, much as it had in 1991. Shares made their low about a week before the war began, and they rose less in the months that followed than they had in 1991. Hamilton lists twelve oil price episodes after the Second World War, and 2003 is the only one that was not followed by an American recession.

For a shock of this kind I would watch whether other producers have idle capacity to replace what is lost, since that is what limited the high prices of 1990 to a few months. Next to that, I would look at the oil price after adjusting for inflation, at the gap between headline inflation, which covers all prices, and core inflation, which leaves out food and energy, and at whether jobs were already falling before the shock arrived.

[^state]: [US Office of the Historian, "The Gulf War, 1991"](https://history.state.gov/milestones/1989-1992/gulf-war){:target="_blank"}
[^hamilton]: [James D. Hamilton, "Historical Oil Shocks" (NBER Working Paper 16790, 2011)](https://econweb.ucsd.edu/~jhamilto/oil_history.pdf){:target="_blank"}
[^eia]: [US Energy Information Administration, daily spot price of West Texas Intermediate](https://www.eia.gov/dnav/pet/hist/RWTCD.htm){:target="_blank"}
[^nber]: [National Bureau of Economic Research, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), 1960 to 2003; daily closes of the S&P 500 via FinancialModelingPrep, 1989 to 2003; the business cycle dates of the National Bureau of Economic Research; nonfarm payrolls and consumer prices of the US Bureau of Labor Statistics, 1989 to 1992; the OECD's unemployment rates and quarterly national accounts, 1989 to 1992; the policy rates of the Bank for International Settlements and the daily par yield curve of the US Treasury, 1990 to 1991. US consumer prices for the real oil price come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** the oil price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude, a monthly average in US dollars per barrel. The S&P 500 is a price index without dividends. The recession months are the months after the Bureau's peak up to its trough. Inflation is the change in the consumer price index on the same month a year earlier, and GDP growth is the change on the previous quarter.

**What I did to it:** I restated the oil price in dollars of December 2003 with the US consumer price index, measured each close of the S&P 500 against the highest close up to that day, converted payrolls from thousands to millions, and compounded the two quarters of falling GDP. For the comparison of 1991 and 2003, each line is the index divided by its last close before the air strikes began.

**Limits:** monthly oil prices hide the daily extremes, which is why the daily oil price around the start of the air war comes from the Energy Information Administration and not from the charts. The jobs and GDP figures are the revised ones, and people at the time saw earlier estimates. The data shows the timing and the size of the moves. The part played by Saudi output, by the uncertainty before the war and by the oil price in the recession comes from the sources in the notes and not from the series themselves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James D. Hamilton, "[Historical Oil Shocks](https://econweb.ucsd.edu/~jhamilto/oil_history.pdf){:target="_blank"}" (NBER Working Paper 16790, 2011), which sets both Gulf wars next to the other supply disruptions since 1859. Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://econpapers.repec.org/RePEc:aea:aecrev:v:99:y:2009:i:3:p:1053-69){:target="_blank"}" (American Economic Review, 2009), on telling a loss of supply apart from demand for oil as a precaution. Olivier Blanchard, "[Consumption and the Recession of 1990-1991](https://econpapers.repec.org/RePEc:aea:aecrev:v:83:y:1993:i:2:p:270-74){:target="_blank"}" (American Economic Review, 1993), on household spending in that recession.

{% include ft-charts-script.html %}
