---
title: "India's 1991 Economic Crisis: A Fortnight of Reserves"
seo_title: "1991 Indian Economic Crisis: Causes, Devaluation and Reforms"
date: 2030-01-15 15:00:00 +0100
last_modified_at: 2030-01-15
permalink: /articles/india-1991-economic-crisis
excerpt: "In July 1991 India had foreign exchange for a fortnight of imports and devalued the rupee by 19.6% in two steps. Trade went from 16.4% of GDP in 1990 to 27.4% in 2000, while growth barely changed: 5.7% a year before, 5.9% after."
description: "The 1991 Indian economic crisis in data: reserves for a fortnight of imports, a rupee devalued 19.6% in three days, and reforms that opened trade more than they raised growth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "India ran out of foreign exchange in the summer of 1991 and answered with a devaluation and a budget that opened the economy. The data shows what ran out, how fast the gap closed and what the reforms changed."
key_points:
  - "A dollar cost 21.13 rupees on 28 June 1991 and 26.28 on 3 July: the rupee lost 19.6% of its dollar value in two steps."
  - "India's reserves paid for 5.9 months of imports at the end of 1986 and for 2.0 months at the end of 1990, and the current account deficit of 1990 was 3.3% of GDP."
  - "Exports plus imports went from 16.4% of GDP in 1990 to 27.4% in 2000, but growth averaged 5.9% a year from 1992 to 2000 against 5.7% from 1981 to 1990."
cover:
  image: /assets/images/articles/india-1991-economic-crisis/cover.jpg
  alt: "Black and white photo of Manmohan Singh in a turban and glasses, seated at a desk with his hands folded and speaking into a microphone, with a second man seated beside him and a wall map behind them."
  credit: "Finance minister Manmohan Singh gives a television interview after presenting the budget for 1991-92, New Delhi, 24 July 1991, Press Information Bureau, Government of India, GODL-India (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Union_Minister_for_Finance_Dr._Manmohan_Singh_giving_TV_interview_after_presenting_the_Union_Budget_for_the_year_1991-92_to_the_Parliament,_in_New_Delhi_on_July_24,_1991.jpg"
  position: "45% 30%"
  creator: "Press Information Bureau, Government of India"
  license: "https://data.gov.in/sites/default/files/Gazette_Notification_OGDL.pdf"
---

On 24 July 1991 India's finance minister, Manmohan Singh, told parliament that the country's foreign exchange reserves "would suffice to finance imports for a mere fortnight". On 28 June a dollar had cost 21.13 rupees. After two devaluations in three days it cost 26.28.

How did India get to within two weeks of not paying for its imports, and what did the reforms that followed change? The government had borrowed about 8.5% of GDP a year for six years, part of it abroad, and the oil price more than doubled after Iraq invaded Kuwait in August 1990. Reserves that paid for 5.9 months of imports at the end of 1986 paid for 2.0 months at the end of 1990. The reforms opened the economy: trade went from 16.4% of GDP in 1990 to 27.4% in 2000. They did less for growth than their reputation suggests, because output grew almost as fast in the ten years before. It matters because the same economy took a fall of the same size in its currency in 2013 without asking anyone for help. I follow India from 1975 to 2014 with the daily exchange rates of the Bank for International Settlements, the World Bank's reserve data and the Global Macro Database.

## The Rupee Lost 19.6% of Its Dollar Value in Three Days

In 1991 the Reserve Bank of India set the rupee's rate, and it had let the currency slide for years. The devaluation came on top of that, on Monday 1 July and Wednesday 3 July. Rupees per dollar in the summer of 1991, with 1985 to 2000 in the second tab:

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

**A dollar cost 21.13 rupees on 28 June 1991, 23.09 on 1 July and 26.28 on 3 July, so the rupee lost 19.6% of its dollar value in three trading days.** The first step took 8.5% and the second 12.0% of what was left. The Reserve Bank of India's own [chronology](https://rbi.org.in/Scripts/chro_1991.aspx){:target="_blank"} calls it an external payments crisis and a devaluation "in two stages". On 3 July the dollar rose 13.7% against the rupee, the largest move of any day in the series from 1985 to 2000.

The second tab puts the two days in a longer line. A dollar cost 12.38 rupees at the start of 1985 and 46.67 at the end of 2000. The slide had been going on for six years before 1991, and it went on after. July 1991 stands out because the fall came at once and by decision.

A government devalues like this when it is running out of the foreign money needed to hold the old rate. The next question is where India's had gone.

## Reserves Went From 5.9 Months of Imports to 2.0

The usual yardstick for reserves is how many months of imports they pay for. Three months is the common rule of thumb for the minimum. India's reserves by that measure, with the current account, the government balance and the oil price in the next tabs:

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

**India's reserves paid for 5.9 months of imports at the end of 1986 and for 2.0 months at the end of 1990.** In dollars they went from $10.5 billion to $5.6 billion in those four years, gold included, while imports kept growing.

The drain had two sources at home. The government spent more than it collected, 8.5% of GDP a year on average from 1985 to 1990, and that spending pulled in imports. The current account, the balance with the rest of the world on trade and income, was in deficit every year of the 1980s. In 1990 the deficit was 3.3% of GDP, the largest of any year from 1975 to 1990. In his [budget speech](https://www.indiabudget.gov.in/doc/bspeech/bs199192.pdf){:target="_blank"} Singh put the external debt that had built up at 23% of GDP, the deposits of Indians living abroad included.

Then came the shock from outside. Iraq invaded Kuwait on 2 August 1990, and Brent crude went from $15.7 a barrel in June 1990 to $36.1 in October. India paid more for the oil it imported, and the money that Indians working in the Gulf sent home fell away. The budget speech adds what the yearly series can't show: lenders and depositors abroad stopped renewing, and there was "a sharp decline in capital inflows through commercial borrowing and non-resident deposits".

By the summer of 1991 the usable part of the reserves was far smaller than the year-end total suggests. A Reserve Bank of India [paper on its gold](https://rbi.org.in/scripts/PublicationsView.aspx?id=13843){:target="_blank"} puts the foreign exchange reserves at $1.2 billion in July 1991 and records that the bank pledged gold with the Bank of England to raise loans.

## Imports Fell 11.0% and the Deficit Closed in a Year

The money to get through came from the IMF, and it came with conditions. The fund's [record of its lending to India](https://www.imf.org/external/np/fin/tad/extarr2.aspx?memberKey1=430&date1key=2020-12-31){:target="_blank"} shows a first arrangement of 552 million special drawing rights, the IMF's unit of account, on 18 January 1991 and a second of 1,656 million on 31 October 1991. Both were drawn in full. Inflation and the central bank's rate in those years, with exports and imports in dollars in the second tab and the current account in the third:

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

**India's imports fell 11.0% in 1991, to $23.9 billion from $26.9 billion, and the current account deficit went to 0.4% of GDP from 3.3%.** Exports grew 6.6% in dollars that year, so most of the gap closed on the import side. Part of that was the devaluation, which made foreign goods a quarter more expensive in rupees. Part was the government holding imports back by rule, which the budget speech calls "import compression".

The first tab shows what it cost at home. Consumer prices were 16.3% higher in September 1991 than a year earlier, the highest reading from 1989 to 1994. The Reserve Bank of India raised its Bank Rate, at 10% since 1981, to 11% on 4 July 1991 and to 12% on 9 October. The rate stayed below inflation through 1991, so the squeeze came mostly from the budget and the import rules.

## Trade Went From 16.4% of GDP to 27.4% in Ten Years

The budget of 24 July 1991 went further than closing the gap. Singh told parliament that some import duties stood at "more than 300 percent" and cut the maximum to 150%. Foreign companies could own up to 51% of a business in priority industries. Later steps followed on the currency: a second, market rate next to the official one from March 1992, a single market rate from 1993, and from August 1994 a rupee that could be exchanged freely for trade and other current payments. Exports and imports as a share of GDP, with the reserves in the next tabs:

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

**Exports plus imports were 16.4% of GDP in 1990, 27.4% in 2000 and 56.4% in 2012.** In 1980 the figure had been 16.5%, so the 1980s brought no opening at all. Exports alone went from 7.6% of GDP in 1990 to 13.5% in 2000.

The reserves tell the same story from the other side. They paid for 6.9 months of imports at the end of 1994, four years after the low of 2.0. In dollars they went from $5.6 billion at the end of 1990 to $41.1 billion at the end of 2000.

## Growth Was 5.7% a Year Before 1991 and 5.9% After

The reforms of 1991 are often credited with India's growth. The dates don't fit that neatly. Real GDP growth by year, with output per person in the second tab:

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

**India's real GDP grew 5.7% a year on average from 1981 to 1990 and 5.9% from 1992 to 2000.** I compare averages because single years swing with the harvest and with how the database assigns India's April-to-March accounts to calendar years. The break in the series is around 1980: from 1976 to 1980 the average was 3.3%. Per person the picture is the same, 3.5% a year in the 1980s and 3.9% from 1992 to 2000.

A clear step up came later. From 2001 to 2010 growth averaged 6.8%, and output per person in 2010 was 2.3 times its level of 1990.

So what did 1991 change? The growth of the 1980s had been paid for with government borrowing and foreign loans, and it ended at the fortnight of reserves. The growth of the 1990s ran at the same speed with a current account deficit that averaged 1.2% of GDP from 1992 to 2000 and with reserves that rose every year but one. My reading is that the reforms made the growth rate one the country could finance. Dani Rodrik and Arvind Subramanian, who date the pick-up to around 1980, read the timing the same way. The series show when growth changed and how it was financed. They don't prove what caused it.

## Then and Now: In 2013 the Rupee Fell 19.4% and India Borrowed Nothing

Twenty-two years later the rupee fell by the same amount. On 22 May 2013 the chairman of the Federal Reserve, Ben Bernanke, [told Congress](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"} that the bank could slow its bond purchases, and money left the countries that depended on foreign capital. India was one of them. The dollar value of the rupee after 28 June 1991 and after 22 May 2013, with the current account and the reserves in the next tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1991-01-01", end_date="2014-12-31")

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
reserves = economics.get_foreign_exchange_reserves(countries=["India"])["India"] / 1000

real_gdp = economics.get_gross_domestic_product(countries=["India"], inflation_adjusted=True)["India"]
growth = real_gdp.pct_change()
```
{% endcapture %}
{% include ft-chart.html id="ind-then-now" src="/assets/data/article-charts.json" label="Dollar value of the Indian rupee by trading day after 28 June 1991 and after 22 May 2013, and India's current account as a share of GDP and reserves in months of imports from 2008 to 2014" code=code_then_now mcp="What was the daily BIS exchange rate of India against the US dollar from 22 May 2013 to 31 December 2014, on which day was it highest, and what were India's current account balance as a share of GDP and total reserves in months of imports in each year from 2010 to 2014?" %}

**A dollar cost 55.57 rupees on 22 May 2013 and 68.98 on 28 August, a loss of 19.4% for the rupee in 70 trading days, against 19.6% in three days in 1991.** The starting position looked worse than in 1990 on one count. The current account deficit was 5.0% of GDP in 2012, against 3.3% in 1990.

What followed was different. India did not go to the IMF, pledge gold or cut imports by rule. The Reserve Bank of India raised its policy rate from 7.25% to 8% between September 2013 and January 2014. It also offered banks a [swap for dollar deposits](https://rbi.org.in/scripts/BS_ViewBulletin.aspx?Id=14724){:target="_blank"} from Indians abroad, which brought in $34.3 billion by 30 November 2013. On 31 December 2014 the rupee stood 12.1% below its level of 22 May 2013. At the same number of trading days after June 1991 it was 30.4% down. The economy grew 6.4% a year on average from 2012 to 2014.

The difference was in the buffer and in the regime. At the end of 2012 India's reserves were $300.4 billion and paid for 5.9 months of imports, about three times the 2.0 months of 1990. And the rate was set in the market, so the rupee could fall a little every day and nobody had to defend a level with reserves, as Mexico had done until [the peso gave way in December 1994](/articles/tequila-crisis-1994). With a floating rate and six months of import cover, a deficit of 5.0% of GDP cost India a weak quarter for the rupee. With a managed rate and two months of cover, a smaller deficit had sent it to the IMF.

For a country that depends on foreign money, I would watch the reserves against what falls due within a year, more than the deficit itself. India's deficit was larger in 2012 than in 1990, and of the two years it was 1990 that ended at the IMF.

### Data and method

**Source:** the daily US dollar exchange rates, the policy rate and the consumer prices of the Bank for International Settlements, 1985 to 2014; the World Bank's total reserves in dollars and in months of imports, which come from the IMF's International Financial Statistics, 1980 to 2014; the World Bank's monthly commodity prices (the Pink Sheet) for Brent crude, 1990 and 1991; and the current account, government balance, exports, imports and real GDP of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1975 to 2014.

**How the series is built:** the exchange rate is one quote of rupees per dollar for each trading day. Reserves are the total at the end of the year, gold included, and the months of imports divide that total by the monthly imports of goods and services. Inflation is the change of the consumer price index on the same month a year earlier. The Global Macro Database joins national and international sources into one yearly series per country and assigns India's April-to-March years to calendar years.

**What I did to it:** I took the inverse of the exchange rate to get the dollar value of the rupee and rebased it to 28 June 1991, the last trading day before the first devaluation, and to 22 May 2013. I counted trading days from those two dates. Growth is the change of real GDP on the year before, averaged over 1976 to 1980, 1981 to 1990, 1992 to 2000 and 2001 to 2010, with 1991 left out of both sides. Trade is exports plus imports as a share of GDP. Dollar amounts of exports, imports and reserves are converted from millions to billions.

**Limits:** year-end reserves hide the low point of the summer of 1991, and they include gold that cannot be spent at once. The reserves of July 1991, the gold pledge, the IMF arrangements, the debt figure and the duty rates come from the sources linked in the text. The database's growth for a single year can differ from India's official fiscal-year figure, which is why the text uses averages. The government balance is the database's consolidated measure and is not the same as the central government's deficit in the budget speech.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Valerie Cerra and Sweta Chaman Saxena, "[What Caused the 1991 Currency Crisis in India?](https://www.imf.org/en/Publications/WP/Issues/2016/12/30/What-Caused-the-1991-Currency-Crisis-in-India-3794){:target="_blank"}" (IMF Working Paper 00/157, 2000), which tests how much of the fall came from an overvalued rupee, the current account and lost confidence. Montek S. Ahluwalia, "[Economic Reforms in India Since 1991: Has Gradualism Worked?](https://www.aeaweb.org/articles?id=10.1257/089533002760278721){:target="_blank"}" (Journal of Economic Perspectives, 2002), a review of the first ten years by one of the officials who designed the reforms. Dani Rodrik and Arvind Subramanian, "[From 'Hindu Growth' to Productivity Surge: The Mystery of the Indian Growth Transition](https://www.nber.org/papers/w10376){:target="_blank"}" (NBER Working Paper 10376, 2004), which dates the pick-up in growth to around 1980.

{% include ft-charts-script.html %}
