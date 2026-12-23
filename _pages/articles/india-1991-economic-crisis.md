---
title: "India's 1991 Economic Crisis: A Fortnight of Reserves"
seo_title: "1991 Indian Economic Crisis: Causes, Devaluation and Reforms"
date: 2031-12-23 15:00:00 +0100
last_modified_at: 2030-01-15
permalink: /articles/india-1991-economic-crisis
excerpt: "In the summer of 1991 India could pay for only two more weeks of imports, and a government barely a month old had to find a way out."
description: "The 1991 Indian economic crisis in data: reserves for a fortnight of imports, a rupee devalued 19.6% in three days, and reforms that opened trade more than they raised growth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 1991 a new government in India found the country close to running out of the foreign money it needed to pay for its imports."
cover:
  image: /assets/images/articles/india-1991-economic-crisis/cover.jpg
  alt: "Black and white photo of Manmohan Singh in a turban and glasses, seated at a desk with his hands folded and speaking into a microphone, with a second man seated beside him and a wall map behind them."
  credit: "Finance minister Manmohan Singh gives a television interview after presenting the budget for 1991-92, New Delhi, 24 July 1991, Press Information Bureau, Government of India, GODL-India (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Union_Minister_for_Finance_Dr._Manmohan_Singh_giving_TV_interview_after_presenting_the_Union_Budget_for_the_year_1991-92_to_the_Parliament,_in_New_Delhi_on_July_24,_1991.jpg"
  position: "45% 30%"
  creator: "Press Information Bureau, Government of India"
  license: "https://data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf"
---

On 24 July 1991 Manmohan Singh rose in the Indian parliament to present his first budget as finance minister. He opened by remembering Rajiv Gandhi, the former prime minister, who had died that May, and then described the economy his government had taken over barely a month before. The foreign exchange reserves, he said, "would suffice to finance imports for a mere fortnight".[^budget] The country was a couple of weeks away from not being able to pay for its oil and the other goods it bought abroad. How it got that close, and what the new government did about it, is the story here.

## The Rupee Was Cut Twice in One Week

The government had already acted before the budget. In 1991 the rupee did not trade freely: the Reserve Bank of India, the central bank, set its rate and had let it slide a little at a time for years. In the first week of July, while the new government was still settling in, it cut the value of the rupee in two steps, on the Monday and again on the Wednesday. The Reserve Bank's own chronology calls it a devaluation "in two stages", taken in the middle of a crisis over paying the country's foreign bills.[^rbi] The price of a dollar in rupees that summer:

{% capture code_rupee %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

# rupees per US dollar, one quote per trading day
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rupee = rates["India"].dropna()

summer = rupee.loc["1991-06-03":"1991-08-30"]
long_run = rupee.loc["1985-01-02":"2000-12-29"]

# the dollar value of the rupee after each step, 28 June 1991 = 100
first_step = rupee.loc["1991-06-28"] / rupee.loc["1991-07-01"] * 100
both_steps = rupee.loc["1991-06-28"] / rupee.loc["1991-07-03"] * 100

# the largest rises of the dollar in one day
largest_moves = rupee.pct_change().nlargest(5)
```
{% endcapture %}
{% include ft-chart.html id="ind-rupee" src="/assets/data/article-charts.json" label="Indian rupees per US dollar, daily from June to August 1991 and from 1985 to 2000" code=code_rupee mcp="What was the daily BIS exchange rate of India against the US dollar from 24 June 1991 to 12 July 1991, and how much did it change between 28 June and 3 July 1991?" %}

**Within three days the rupee lost about a fifth of its value against the dollar.**

The rupee had been losing value for years before 1991 and kept losing it afterwards, so a weaker rupee was nothing new for India. What made July 1991 different was that the fall came all at once and by decision. A government only does that when it can no longer pay to defend the old rate, which raises the question of where the money had gone.

## A Decade of Borrowing Met a War in the Gulf

The usual yardstick for reserves is how many months of imports they can pay for, and three months is the common rule of thumb for a safe minimum. India's reserves by that measure through the 1980s:

{% capture code_before %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1991-12-31")

# total reserves at the end of the year in months of imports
import_cover = economics.get_reserves_import_cover(countries=["India"])
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover["India"].loc["1980":"1991"]

# the current account and the government balance as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["India"])
current_account.index = current_account.index.astype(str)
current_account = current_account["India"].loc["1980":"1991"]

government_balance = economics.get_government_deficit_to_gdp_ratio(countries=["India"])
government_balance.index = government_balance.index.astype(str)
government_balance = government_balance["India"].loc["1980":"1991"]
average_deficit = government_balance.loc["1985":"1990"].mean()

# Brent crude oil, monthly average in dollars per barrel
commodities = economics.get_commodity_prices()
commodities.index = commodities.index.astype(str)
brent = commodities["Crude oil Brent"].loc["1990-01":"1991-12"]
```
{% endcapture %}
{% include ft-chart.html id="ind-before" src="/assets/data/article-charts.json" label="India's total reserves in months of imports, current account and government balance as a share of GDP from 1980 to 1991, and the monthly Brent oil price in 1990 and 1991" code=code_before mcp="What were India's total reserves in months of imports, its current account balance as a share of GDP and its government deficit as a share of GDP in each year from 1980 to 1991?" %}

**By the end of 1990 the reserves covered two months of imports, a third of what they had covered four years earlier.**

Most of the trouble was made at home. Through the 1980s the government spent far more than it collected, year after year, and Singh told parliament that this had left the country as a whole spending more abroad than it earned. Loans from abroad and the deposits of Indians living overseas filled the gap, so the foreign debt kept growing. Politics made things worse. Confidence abroad, Singh said, had held until November 1989, while Congress, the party of the new government, was still in office. After that, the political instability, the budget and "the Gulf crisis" together caused "a great weakening of international confidence".[^budget]

The Gulf crisis began in August 1990, when Iraq invaded Kuwait. The price of oil more than doubled within a few months, which made India's oil imports far more expensive, and the money that Indians working in the Gulf sent home fell away. Banks abroad lent less, and Indians abroad stopped adding to their deposits at home. In the summer of 1990 and again in January 1991, India borrowed from the International Monetary Fund (IMF), which lends to countries in a crisis, and still the reserves kept falling. By July the Reserve Bank had pledged part of the country's gold with the Bank of England as security for a loan.[^gold]

## Imports Were Squeezed to Close the Gap

The new government went back to the IMF for a larger loan, and that loan came with conditions.[^imf] In the meantime the government had to stop more money leaving the country than was coming in. What happened to prices at home, and to what India bought and sold abroad:

{% capture code_crisis %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1995-12-31")

# consumer price inflation on a year earlier, monthly
inflation = economics.get_inflation_rate(countries=["India"], period="monthly")
inflation.index = inflation.index.astype(str)
inflation = inflation["India"].loc["1989-01":"1994-12"]
highest = (inflation.idxmax(), inflation.max())

# the Bank Rate of the Reserve Bank of India, daily, and the days it changed
bank_rate = economics.get_central_bank_policy_rate(countries=["India"])
bank_rate.index = bank_rate.index.astype(str)
bank_rate = bank_rate["India"].dropna()
changes = bank_rate[bank_rate.diff() != 0].loc["1989":"1994"]

# exports and imports of goods and services in billions of dollars
exports = economics.get_exports(countries=["India"], usd=True)["India"] / 1000
imports = economics.get_imports(countries=["India"], usd=True)["India"] / 1000
imports_change = imports.pct_change()

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["India"])["India"]
```
{% endcapture %}
{% include ft-chart.html id="ind-crisis" src="/assets/data/article-charts.json" label="India's consumer price inflation and Bank Rate from 1989 to 1994, exports and imports in billions of US dollars and the current account as a share of GDP from 1985 to 1995" code=code_crisis mcp="What was India's monthly consumer price inflation from January 1991 to December 1992, on which days did the BIS policy rate of India change in 1991, and what was India's current account balance as a share of GDP in each year from 1988 to 1993?" %}

**India bought about a tenth less from abroad in 1991, and the deficit with the rest of the world all but closed within the year.**

Exports grew a little that year, so nearly all of the adjustment came from imports. Part of that was the devaluation, which made foreign goods more expensive in rupees. Part was the government holding imports back by rule, a policy the budget called "import compression". Growth slowed as well, to a slower pace than in any year of the late 1980s.

At home the crisis was felt in the shops. Prices were rising by more than 16% a year by that autumn, and Singh pointed out that this hurt the poorest most, since their incomes did not rise with prices. The Reserve Bank raised its rate twice that year, but the rate stayed below inflation, so the squeeze came mostly from the budget and the rules on imports.

## A Budget That Opened the Economy

Next to closing the gap, Singh's budget took on the rules that had kept foreign goods and money out. For four decades India had protected its industry from foreign competition, and Singh said the time had come to expose it "in a phased manner". Some import duties stood at "more than 300 percent", and he cut the maximum to 150%. Foreign companies could own up to 51% of a business in industries the government gave high priority, and would get prompt approval to do so.

The currency followed in steps: a market rate next to the official one in 1992, a single market rate a year later, and from 1994 a rupee that could be exchanged freely for trade. Singh closed the speech with Victor Hugo, "no power on earth can stop an idea whose time has come", and said that India's rise as a major economic power was such an idea.[^budget] India's exports and imports as a share of its economy:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2012-12-31")

# exports and imports of goods and services as a share of GDP
exports = economics.get_exports_to_gdp_ratio(countries=["India"])["India"]
imports = economics.get_imports_to_gdp_ratio(countries=["India"])["India"]

openness = pd.DataFrame({"Exports": exports, "Imports": imports})
openness["Trade"] = openness["Exports"] + openness["Imports"]
openness.index = openness.index.astype(str)

# total reserves, in months of imports and in billions of dollars
import_cover = economics.get_reserves_import_cover(countries=["India"])["India"]
reserves = economics.get_foreign_exchange_reserves(countries=["India"])["India"] / 1000
```
{% endcapture %}
{% include ft-chart.html id="ind-trade" src="/assets/data/article-charts.json" label="India's exports and imports as a share of GDP, total reserves in months of imports and total reserves in billions of US dollars, 1980 to 2012" code=code_trade mcp="What were India's exports and imports as a share of GDP in 1980, 1990, 2000 and 2012, and how many months of imports did its total reserves cover at the end of each of those years?" %}

**Over the following ten years India's exports and imports together grew from about a sixth of its economy to more than a quarter.**

The figure had ended the 1980s about where it began, so this was a real change of direction, and it kept going in the decade after. The reserves recovered with it. Within four years they paid for more months of imports than in the years just before the crisis.

## Growth Had Already Picked Up in the 1980s

The reforms of 1991 are often credited with India's fast growth. The data shows that the timing is less neat than that story suggests. India's real GDP growth by year:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2010-12-31")

# GDP at constant prices and its change on the previous year
real_gdp = economics.get_gross_domestic_product(countries=["India"], inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
growth = real_gdp["India"].pct_change()

# single years are noisy, so compare averages over periods
periods = [("1976", "1980"), ("1981", "1990"), ("1992", "2000"), ("2001", "2010")]
averages = {f"{start} to {end}": growth.loc[start:end].mean() for start, end in periods}

# real GDP per person with 1990 at 100
per_person = economics.get_real_gross_domestic_product_per_capita(countries=["India"])
per_person.index = per_person.index.astype(str)
per_person = per_person["India"] / per_person["India"].loc["1990"] * 100
per_person_growth = {f"{start} to {end}": per_person.pct_change().loc[start:end].mean() for start, end in periods}

# how the growth after 1991 was financed: the current account as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["India"])
current_account.index = current_account.index.astype(str)
average_deficit = current_account["India"].loc["1992":"2000"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ind-growth" src="/assets/data/article-charts.json" label="India's real GDP growth by year from 1976 to 2010 and real GDP per person from 1975 to 2010, 1990 = 100" code=code_growth mcp="What was India's yearly real GDP growth from 1976 to 2010 according to the Global Macro Database, and what was the average over 1981 to 1990, 1992 to 2000 and 2001 to 2010?" %}

**The economy grew about as fast in the nine years after the crisis as in the ten years before it, close to 6% a year.**

Single years swing with the monsoon and the harvest, which is why I compare averages over a decade. The clearest change of pace came around 1980, and a second, smaller step up came only in the 2000s. Dani Rodrik and Arvind Subramanian, who studied the question, also date the pick-up to around 1980.

So what did 1991 change? The growth of the 1980s was paid for with government borrowing and foreign loans, and it ended with two weeks of reserves. The growth of the 1990s ran at about the same speed with a much smaller deficit with the rest of the world and with reserves that grew almost every year. My reading is that the reforms made India's growth something the country could pay for. The data shows when growth changed and how it was financed, but it can't prove what caused it.

## Then and Now: In 2013 the Rupee Fell Again and India Did Not Go to the IMF

Twenty-two years later the rupee came under pressure once more. In May 2013 Ben Bernanke, the chairman of the Federal Reserve, told Congress that the American central bank could slow its bond purchases.[^bernanke] Money left the countries that relied on foreign capital, and India was one of them. What a rupee was worth in dollars after the last day before the 1991 devaluation, and again after Bernanke spoke:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rupee = rates["India"].dropna()


def path(day_zero, trading_days):
    position = list(rupee.index).index(day_zero)
    part = rupee.iloc[position : position + trading_days + 1]
    # the dollar value of the rupee with day 0 at 100
    return pd.Series((rupee.loc[day_zero] / part * 100).to_numpy(), index=range(len(part)))


trading_days = len(rupee.loc["2013-05-22":"2014-12-31"]) - 1
paths = pd.DataFrame(
    {
        "From 28 June 1991": path("1991-06-28", trading_days),
        "From 22 May 2013": path("2013-05-22", trading_days),
    }
)
lowest = (paths.min(), paths.idxmin())

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["India"])["India"]
import_cover = economics.get_reserves_import_cover(countries=["India"])["India"]
import_cover.index = import_cover.index.astype(str)
reserves = economics.get_foreign_exchange_reserves(countries=["India"])["India"] / 1000
reserves.index = reserves.index.astype(str)

# the reserves around 2013 and up to the end of 2025
import_cover_2008_2014 = import_cover.loc["2008":"2014"]
import_cover_since_1980 = import_cover.loc["1980":"2025"]
end_of_2025 = (import_cover.loc["2025"], reserves.loc["2025"])

real_gdp = economics.get_gross_domestic_product(countries=["India"], inflation_adjusted=True)["India"]
growth = real_gdp.pct_change()
```
{% endcapture %}
{% include ft-chart.html id="ind-then-now" src="/assets/data/article-charts.json" label="Dollar value of the Indian rupee by trading day after 28 June 1991 and after 22 May 2013, India's current account as a share of GDP from 2008 to 2014, and its reserves in months of imports from 2008 to 2014 and from 1980 to 2025" code=code_then_now mcp="What was the daily BIS exchange rate of India against the US dollar from 22 May 2013 to 31 December 2014, on which day was it highest, and what were India's current account balance as a share of GDP and total reserves in months of imports in each year from 2010 to 2014, and how many months of imports did India's total reserves cover and what were they worth in US dollars at the end of each year from 1980 to 2025?" %}

**The rupee lost about as much as in 1991, but over three months instead of three days.**

On paper India looked more exposed than in 1990, with a larger deficit with the rest of the world as a share of its economy. Yet it did not go to the IMF or pledge gold. It did not squeeze imports across the board either, though it did make gold more expensive and harder to import. The Reserve Bank raised its interest rate and offered banks a swap: the banks handed over new dollars that they had collected from Indians abroad or borrowed abroad themselves, got rupees in return and could swap them back later. This raised more than $30 billion within a few months.[^swap] By the end of 2014 the rupee had won back part of its loss.

Two things had changed since 1991. The rupee now floated, which means the market set its price. It could fall a little each day without anyone having to defend a fixed level, as Mexico had tried to do until [the peso gave way in December 1994](/articles/tequila-crisis-1994). And the reserves, the buffer against such a shock, were far larger: at the end of 2012 the reserves paid for about three times as many months of imports as in 1990.

The buffer kept growing after that. At the end of 2025 India's reserves came to about $700 billion and paid for almost eight months of imports, close to four times the cover of 1990. For a country that depends on foreign money, I would watch how its reserves compare with what it has to pay abroad within a year, more closely than the deficit itself.

[^budget]: [Manmohan Singh, budget speech for 1991-92, 24 July 1991](https://www.indiabudget.gov.in/doc/bspeech/bs199192.pdf){:target="_blank"}
[^rbi]: [Reserve Bank of India, chronology of 1991](https://rbi.org.in/Scripts/chro_1991.aspx){:target="_blank"}
[^gold]: [Reserve Bank of India, on its gold reserves and the pledge of 1991](https://rbi.org.in/scripts/PublicationsView.aspx?id=13843){:target="_blank"}
[^imf]: [IMF, record of its lending to India](https://www.imf.org/external/np/fin/tad/extarr2.aspx?memberKey1=430&date1key=2020-12-31){:target="_blank"}
[^bernanke]: [Ben Bernanke, testimony to Congress, 22 May 2013](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"}
[^swap]: [Reserve Bank of India, bulletin on the dollar deposit swap of 2013](https://rbi.org.in/scripts/BS_ViewBulletin.aspx?Id=14724){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates, the policy rate and the consumer prices of the Bank for International Settlements, 1985 to 2014; the World Bank's total reserves in dollars and in months of imports, which come from the IMF's International Financial Statistics, 1980 to 2025; the World Bank's monthly commodity prices (the Pink Sheet) for Brent crude, 1990 and 1991; and the current account, government balance, exports, imports and real GDP of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1975 to 2014.

**How the series is built:** the exchange rate is one quote of rupees per dollar for each trading day. Reserves are the total at the end of the year, gold included, and the months of imports divide that total by the monthly imports of goods and services. Inflation is the change of the consumer price index on the same month a year earlier. The Global Macro Database joins national and international sources into one yearly series per country and assigns India's April-to-March years to calendar years.

**What I did to it:** I took the inverse of the exchange rate to get the dollar value of the rupee and rebased it to 28 June 1991, the last trading day before the first devaluation, and to 22 May 2013. I counted trading days from those two dates. Growth is the change of real GDP on the year before, averaged over 1976 to 1980, 1981 to 1990, 1992 to 2000 and 2001 to 2010, with 1991 left out of both sides. Trade is exports plus imports as a share of GDP. Dollar amounts of exports, imports and reserves are converted from millions to billions.

**Limits:** year-end reserves hide the low point of the summer of 1991, and they include gold that cannot be spent at once. The gold pledge, the IMF loans, the duty rates, the deposit swap of 2013 and what Singh and Bernanke said come from the sources in the notes, not from the data. The database's growth for a single year can differ from India's official fiscal-year figure, which is why the text uses averages. The government balance is the database's consolidated measure and is not the same as the central government's deficit in the budget speech.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Valerie Cerra and Sweta Chaman Saxena, "[What Caused the 1991 Currency Crisis in India?](https://www.imf.org/en/Publications/WP/Issues/2016/12/30/What-Caused-the-1991-Currency-Crisis-in-India-3794){:target="_blank"}" (IMF Working Paper 00/157, 2000), which tests how much of the fall came from an overvalued rupee, the current account and lost confidence. Montek S. Ahluwalia, "[Economic Reforms in India Since 1991: Has Gradualism Worked?](https://www.aeaweb.org/articles?id=10.1257/089533002760278721){:target="_blank"}" (Journal of Economic Perspectives, 2002), a review of the first ten years by one of the officials who designed the reforms. Dani Rodrik and Arvind Subramanian, "[From 'Hindu Growth' to Productivity Surge: The Mystery of the Indian Growth Transition](https://www.nber.org/papers/w10376){:target="_blank"}" (NBER Working Paper 10376, 2004), which dates the pick-up in growth to around 1980.

{% include ft-charts-script.html %}

