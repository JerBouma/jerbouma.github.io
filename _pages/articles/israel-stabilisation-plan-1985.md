---
title: "Israel's 1985 Stabilisation Plan: Inflation From 373% to 19%"
seo_title: "Israel's Economic Stabilization Plan of 1985 in Data"
date: 2027-06-29 15:00:00 +0200
last_modified_at: 2027-06-29
permalink: /articles/israel-stabilisation-plan-1985
excerpt: "Consumer prices in Israel rose 373% in 1984 and 19% in 1987. One package on 1 July 1985 cut the deficit, fixed the shekel and froze wages and prices, and the economy kept growing through it."
description: "Israel's economic stabilization plan of 1985 in data: inflation fell from 373% in 1984 to 19% in 1987 and the deficit from 28% to 7% of GDP, without a recession."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Prices in Israel were rising by a seventh every month. The government stopped that within weeks, with a budget cut, a fixed exchange rate and a deal on wages that all started on the same day."
key_points:
  - "Consumer prices in Israel rose 373.2% in 1984 and 19.1% in 1987. Per month the rise went from 14.2% on average between January 1984 and June 1985 to 1.9% between August 1985 and December 1986."
  - "The government deficit fell from 28.2% of GDP in 1984 to 7.1% in 1986, and the dollar stayed between 1.4694 and 1.5063 new shekels from 1 July 1985 to 12 January 1987."
  - "Real GDP per person grew 2.2%, 2.6% and 5.4% in 1985, 1986 and 1987. But inflation averaged 18.4% a year from 1987 to 1991 and only came under 10% again in 1995, for the first time since 1970."
cover:
  image: /assets/images/articles/israel-stabilisation-plan-1985/cover.jpg
  alt: "A black-and-white photo of a dense crowd of mostly older men and women, many in hats, pressing towards the barred entrance of a bank building with a patterned concrete wall."
  credit: "People waiting at the Bank of Israel to cash in old government bonds, April 1984, photo by Yosi Aloni, Dan Hadani collection, National Library of Israel, CC BY 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Thousands_of_citizens_gathered_in_line_to_get_in_the_Bank_of_Israel_to_collect_the_money_they_invested_many_years_ago_in_bonds_that_are_finally_worth_some_money_(FL45747712).jpg"
  position: "50% 60%"
  creator: "Yosi Aloni"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In 1984 consumer prices in Israel rose 373.2%, the highest rate of any year from 1970 to 1995. In 1987 they rose 19.1%.

How does a country get from the one to the other in three years? Israel did it with one package that started on 1 July 1985: a budget cut, a fixed exchange rate and an agreement on wages and prices. Prices had risen 14.2% a month on average from January 1984 to June 1985, and from August 1985 to December 1986 they rose 1.9% a month. Real GDP per person grew in each of the three years after 1984. It matters because high inflation is usually stopped with a recession, and this plan is a well-known case of stopping it without one. I follow prices, the budget, the shekel and growth with the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, the monthly price index of the OECD and the daily exchange rates of the [Bank for International Settlements](https://data.bis.org/topics/XRU){:target="_blank"}, from 1970 to 1995.

## Prices Rose 14% a Month, Then Less Than 2%

Inflation in Israel went up in steps. It averaged 36.2% a year from 1974 to 1977 and 128.5% from 1980 to 1983, and after each step it stayed where it was. Wages were linked to the price index, and so was much of what people had saved, which meant that a price rise in one month came back as a wage rise a few months later. In October 1983 the shares of the large banks collapsed and the stock exchange closed for eighteen days, and in 1984 the rate went up another step. Inflation per year, with the change per month from 1984 to 1987 on the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1995-12-31")

# per year: the change in the average price level on the year before
yearly = economics.get_inflation_rate(period="yearly")["Israel"].astype(float)
yearly.index = yearly.index.astype(str)
steps = {period: yearly.loc[period[:4] : period[-4:]].mean() for period in ("1974-1977", "1980-1983", "1987-1991")}

# per month: the change in the consumer price index on the month before
prices = economics.get_consumer_price_index(period="monthly")["Israel"].astype(float)
prices.index = prices.index.astype(str)
monthly = prices.pct_change().loc["1984-01":"1987-12"]

before = monthly.loc["1984-01":"1985-06"].mean()
after = monthly.loc["1985-08":"1986-12"].mean()
months_above_10 = (monthly.loc["1984-01":"1985-07"] > 0.10).sum()
highest_after = monthly.loc["1985-08":"1987-12"].max()

# over twelve months
twelve_months = prices.pct_change(12).loc[["1985-07", "1986-12"]]
```
{% endcapture %}
{% include ft-chart.html id="isr-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Israel per year from 1970 to 1995 and per month from January 1984 to December 1987" code=code_inflation mcp="What was the yearly inflation rate of Israel in each year from 1980 to 1990 according to the Global Macro Database, and how much did the monthly consumer price index of Israel rise per month on average from January 1984 to June 1985 and from August 1985 to December 1986?" %}

**Prices rose 14.2% a month on average from January 1984 to June 1985, and 1.9% a month from August 1985 to December 1986.** Before the plan, almost every month brought a double-digit rise. July 1985 has the largest rise of all, 27.5%, because the plan opened with a devaluation and with higher prices for subsidised goods. After that month, no month until the end of 1987 had a rise above 4.7%.

The yearly figures make the change look slower than it was. The figure for 1985 is 307.2%, because it compares the average of 1985 with the average of 1984 and half of 1985 was over when the plan started. Measured over twelve months, inflation was 445.2% in July 1985 and 19.6% in December 1986.

## The Deficit Fell From 28% of GDP to 7%

Behind the inflation was a government that spent far more than it raised. Spending was 78.9% of GDP on average from 1980 to 1984 and revenue 51.4%, and part of the gap was covered with money that the Bank of Israel created. The plan cut spending, subsidies on basic goods among them, and it took away the central bank's room to print money for the budget. The deficit per year, with spending and revenue on the second tab and debt on the third:

{% capture code_budget %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1995-12-31")

deficit = economics.get_government_deficit_to_gdp_ratio()["Israel"]
spending = economics.get_government_expenditure_to_gdp_ratio()["Israel"]
revenue = economics.get_government_revenue_to_gdp_ratio()["Israel"]
debt = economics.get_government_debt_to_gdp_ratio()["Israel"]

# the deficit as a positive number, all as a share of GDP
budget = pd.DataFrame({"Deficit": -deficit, "Spending": spending, "Revenue": revenue, "Debt": debt}).astype(float)
budget.index = budget.index.astype(str)
budget = budget.loc["1975":"1995"]

before_the_plan = budget.loc["1980":"1984"].mean()
```
{% endcapture %}
{% include ft-chart.html id="isr-budget" src="/assets/data/article-charts.json" label="Government deficit, spending, revenue and debt of Israel as a share of GDP, per year, 1975 to 1995" code=code_budget mcp="What were the government deficit, government expenditure, government revenue and government debt of Israel as a share of GDP in each year from 1980 to 1990 according to the Global Macro Database?" %}

**The deficit was 28.2% of GDP in 1984, 13.7% in 1985 and 7.1% in 1986.** The change came from spending, which went from 88.6% of GDP in 1984 to 62.3% in 1986. Revenue fell as well, by 7.6 percentage points, so the smaller deficit came from lower spending alone.

The deficit stayed above 7% of GDP until 1989, which is large by any other standard. The difference was in how it was paid for. A government that can't have its deficit covered by the central bank has to borrow the money from people who expect to get its value back, and that puts a limit on it. Debt went from 275.8% of GDP in 1984 to 136.4% in 1987 and to 95.1% in 1995.

## The Dollar Cost 1.5 Shekels for Eighteen Months

A budget cut takes months to show, and the plan needed prices to stop at once. For that it used the exchange rate. Israel imports much of what it uses, so the price of a dollar sat behind many other prices, and everyone could see it every day. In the eighteen months from January 1984 to the end of June 1985 the dollar had become 11.6 times as expensive. On 1 July the rate was moved once more and then held. The price of a dollar per day, in the new shekels that replaced 1,000 old ones on 4 September 1985, with 1977 to 1990 on the second tab:

{% capture code_shekel %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1977-01-01", end_date="1990-12-31")

# new shekels per US dollar, per day
shekel = economics.get_exchange_rates(period="daily")["Israel"].astype(float).dropna()
shekel.index = pd.PeriodIndex(shekel.index, freq="D").to_timestamp()

# the eighteen months before the plan, and the devaluation of 1 July 1985
times_as_expensive = shekel.loc["1985-06-28"] / shekel.loc["1984-01-02"]
devaluation = shekel.loc["1985-07-01"] / shekel.loc["1985-06-28"] - 1

# the fixed rate, until the devaluation of 13 January 1987
fixed = shekel.loc["1985-07-01":"1987-01-12"]
lowest, highest = fixed.min(), fixed.max()
january_1987 = shekel.loc["1987-01-13"] / shekel.loc["1987-01-12"] - 1

# against consumer prices between July 1985 and December 1986
prices = economics.get_consumer_price_index(period="monthly")["Israel"].astype(float)
prices.index = prices.index.astype(str)
price_rise = prices.loc["1986-12"] / prices.loc["1985-07"] - 1
dollar_change = shekel.loc["1986-12-31"] / shekel.loc["1985-07-01"] - 1

# the chart: per day from 1984 to 1988, and at the end of each month from 1977 to 1990
daily = shekel.loc["1984-01-01":"1988-12-31"]
month_end = shekel.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="isr-shekel" src="/assets/data/article-charts.json" label="New shekels per US dollar, per day from January 1984 to December 1988 and at the end of each month from 1977 to 1990" code=code_shekel mcp="What was the daily exchange rate of the Israeli shekel against the US dollar from the Bank for International Settlements on 28 June 1985, 1 July 1985, 12 January 1987 and 13 January 1987, and what were the lowest and highest rate between 1 July 1985 and 12 January 1987?" %}

**On 1 July 1985 the dollar went up 18.8% to 1.5000 shekels, and until 12 January 1987 it stayed between 1.4694 and 1.5063.**

The third part of the plan was the agreement with the Histadrut, the federation of trade unions, and with employers. Wages were cut loose from the price index for a while, and the prices of a broad range of goods and services were put under temporary controls. Economists call a plan with such an agreement 'heterodox', next to the orthodox recipe of a tight budget and tight money alone. The idea is that when everyone's price follows everyone else's, all of them have to stop on the same day, and a fixed dollar and a wage deal are ways to arrange that.

What ended the fixed rate can be read from the first chart. Consumer prices rose 36.4% between July 1985 and December 1986, and at the end of 1986 the dollar cost 0.9% less than on 1 July 1985. Israeli goods had become more than a third more expensive against foreign ones, which is hard on exporters. On 13 January 1987 the shekel was devalued by 9.7%, and in the last week of December 1988 it was devalued again.

## Output per Person Grew in Each Year of the Plan

Stopping inflation normally costs output. When the United States brought inflation down in the early 1980s, it went through a deep recession first. Israel did not have one. Growth of real GDP per person, with the current account on the second tab:

{% capture code_economy %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1977-01-01", end_date="1992-12-31")

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Israel"].astype(float)
current_account = economics.get_current_account_balance_to_gdp_ratio()["Israel"].astype(float)

economy = pd.DataFrame({"Growth": gdp_per_person.pct_change(), "Current account": current_account})
economy.index = economy.index.astype(str)
economy = economy.loc["1978":"1992"]

growth_before = economy["Growth"].loc["1980":"1984"].mean()
growth_during = economy["Growth"].loc["1985":"1987"].mean()
```
{% endcapture %}
{% include ft-chart.html id="isr-economy" src="/assets/data/article-charts.json" label="Change in real GDP per person and current account balance as a share of GDP in Israel, per year, 1978 to 1992" code=code_economy mcp="What was the real GDP per capita of Israel in each year from 1979 to 1992 and how much did it grow per year, and what was the current account balance of Israel as a share of GDP in the same years according to the Global Macro Database?" %}

**Real GDP per person grew 2.2% in 1985, 2.6% in 1986 and 5.4% in 1987, against 0.8% a year on average from 1980 to 1984.** Michael Bruno, who helped design the plan and became governor of the Bank of Israel in 1986, wrote with Sylvia Piterman after two years that inflation had come down "at no visible unemployment cost".

The current account turned in the same year, from a deficit of 5.2% of GDP in 1984 to a surplus of 3.4% in 1985, so Israel stopped spending more abroad than it earned there.

My reading is that there was no recession because nobody had to be forced to stop raising prices one at a time. Very high inflation that runs on indexation is mostly everyone following everyone else, and once the budget, the dollar and wages stopped together there was little left to push prices up. The data shows the timing and can't prove that. A note of caution is also due on how far the plan got. Inflation averaged 18.4% a year from 1987 to 1991, growth per person was 1.2% in 1988 and negative in 1989, and the yearly rate only came under 10% again in 1995, at 9.9%, for the first time since 1970. The plan took Israel from very high inflation to ordinary high inflation, and the rest took another ten years.

## Then and Now: Mexico's Pact Took Inflation From 132% to 7%

Mexico used the same design two years later. On 15 December 1987 the government, the unions and the employers signed the Pacto de Solidaridad Económica, with agreed wages and prices and a managed path for the peso. The budget was tightened in the same years, and the Mexican deficit went from 11.6% of GDP in 1987 to 3.1% in 1990. The two plans by years since the last year before each of them, with the price of a dollar on the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1984-01-01", end_date="1995-12-31")

inflation = economics.get_inflation_rate(period="yearly")[["Israel", "Mexico"]].astype(float)
inflation.index = inflation.index.astype(str)

rates = economics.get_exchange_rates(period="daily")[["Israel", "Mexico"]].astype(float)
rates.index = pd.PeriodIndex(rates.index, freq="D").to_timestamp()
month_end = rates.resample("ME").last()
month_end.index = month_end.index.strftime("%Y-%m")


def since(series: pd.Series, start: str, steps: int) -> pd.Series:
    """The series from a starting year or month, for a number of steps after it."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + steps + 1].reset_index(drop=True)


# inflation by years since the last year before the plan
by_year = pd.DataFrame({"Israel, from 1984": since(inflation["Israel"], "1984", 8), "Mexico, from 1987": since(inflation["Mexico"], "1987", 8)})

# the price of a dollar by months since the plan, with the month of the plan at 100
israel = since(month_end["Israel"], "1985-07", 96)
mexico = since(month_end["Mexico"], "1987-12", 96)
by_month = pd.DataFrame({"Israel": israel / israel.iloc[0] * 100, "Mexico": mexico / mexico.iloc[0] * 100})

# Mexico: the dollar against consumer prices up to 1994, and the budget
peso_to_november_1994 = month_end["Mexico"].loc["1994-11"] / month_end["Mexico"].loc["1987-12"] - 1
mexican_prices_1988_to_1994 = (1 + inflation["Mexico"].loc["1989":"1994"]).prod()
mexican_deficit = -economics.get_government_deficit_to_gdp_ratio()["Mexico"]
mexican_current_account = economics.get_current_account_balance_to_gdp_ratio()["Mexico"]
```
{% endcapture %}
{% include ft-chart.html id="isr-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation in Israel by years since 1984 and in Mexico by years since 1987, and the price of a US dollar in shekels and pesos by months since each plan" code=code_then_now mcp="What was the yearly inflation rate of Mexico in each year from 1987 to 1995 and of Israel in each year from 1984 to 1992 according to the Global Macro Database, and what was the exchange rate of the Mexican peso against the US dollar at the end of December 1987, November 1994 and December 1995?" %}

**Mexican inflation went from 131.8% in 1987 to 7.0% in 1994.** Israel was still at 19.1% after the same number of years, so Mexico got further down.

Mexico also held the exchange rate tighter. In November 1994 a dollar cost 54.6% more pesos than in December 1987, and consumer prices had gone up about 2.5 times between 1988 and 1994.

That gap ended the Mexican plan. The current account deficit was 5.4% of GDP in 1994, the peso was let go in December of that year in [the crisis that followed the devaluation of the peso](/articles/tequila-crisis-1994), and in 1995 inflation was 35.0%. Israel had the same gap after eighteen months and gave in to it, with one devaluation after another. By July 1993, 96 months after the plan, a dollar cost 94.6% more shekels than in July 1985. Inflation stayed higher than in Mexico for years, and there was no year in which it went back up the way it did in Mexico in 1995.

For anyone who looks at a country that stops inflation with a fixed exchange rate, the first months say little, because the rate works at once in almost every case. The series to watch after that are the budget deficit, the rise in consumer prices since the rate was fixed set against the change in the rate itself, and the current account. In Israel the first of these was cut by half within a year, and the plan had help from outside as well, in the form of emergency aid from the United States. Where the deficit stays and only the exchange rate holds prices down, the second and third series show how long that can last.


### Data and method

**Source:** yearly inflation, the government deficit, spending, revenue and debt as a share of GDP, the current account as a share of GDP and real GDP per person of Israel and Mexico come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 1995. The monthly consumer price index of Israel, 1983 to 1988, comes from the OECD. The daily exchange rates of the shekel and the peso against the US dollar, 1977 to 1995, come from the [Bank for International Settlements](https://data.bis.org/topics/XRU){:target="_blank"}.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The exchange rate is in new shekels for the whole period, also for the years in which Israel used the pound and the old shekel, and in new pesos for Mexico.

**What I did to it:** the monthly rise in prices is the change in the index on the month before, and the averages are plain averages of those monthly figures. The deficit is shown as a positive number. Growth is the yearly change in real GDP per person. For the comparison with Mexico the years are counted from 1984 and 1987, and the price of a dollar is set to 100 at the end of July 1985 and of December 1987.

**Limits:** ratios to GDP are rough in years with inflation of several hundred percent, and measures of the deficit for these years differ with what is counted as government and as revenue, so the fall is firmer than the level. The data has no unemployment rate for Israel in these years. The dates and the contents of both plans, the aid from the United States and the events of October 1983 come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bruno and Sylvia Piterman, "[Israel's Stabilization: A Two-Year Review](https://econpapers.repec.org/paper/nbrnberwo/2398.htm){:target="_blank"}" (NBER Working Paper 2398, 1987), with what worked and what was left to do. Rüdiger Dornbusch and Mario Henrique Simonsen, "[Inflation Stabilization with Incomes Policy Support](https://econpapers.repec.org/paper/nbrnberwo/2153.htm){:target="_blank"}" (NBER Working Paper 2153, 1987), which compares the plans of Argentina, Brazil and Israel and explains the case for a heterodox plan. Michael Bruno, "[Crisis, Stabilization, and Economic Reform: Therapy by Consensus](https://econpapers.repec.org/bookchap/oxpobooks/9780198286639.htm){:target="_blank"}" (Oxford University Press, 1993), the book-length account, with the later plans in Latin America next to it.

{% include ft-charts-script.html %}
