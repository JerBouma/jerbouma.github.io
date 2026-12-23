---
title: "Israel's 1985 Stabilisation Plan: Inflation From 373% to 19%"
seo_title: "Israel's Economic Stabilization Plan of 1985 in Data"
date: 2028-12-05 15:00:00 +0100
last_modified_at: 2028-01-04
permalink: /articles/israel-stabilisation-plan-1985
excerpt: "In the middle of the 1980s prices in Israel were running away. In the summer of 1985 a new government stopped them with a budget cut, a fixed dollar and a deal on wages, and the economy kept growing."
description: "Israel's economic stabilization plan of 1985 in data: inflation fell from 373% in 1984 to 19% in 1987 and the deficit from 28% to 7% of GDP, without a recession."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the middle of the 1980s prices in Israel were running away, and wages and savings ran after them. In the summer of 1985 a new government tried to stop all of them on the same day."
cover:
  image: /assets/images/articles/israel-stabilisation-plan-1985/cover.jpg
  alt: "A black-and-white photo of a dense crowd of mostly older men and women, many in hats, pressing towards the barred entrance of a bank building with a patterned concrete wall."
  credit: "People waiting at the Bank of Israel to cash in old government bonds, April 1984, photo by Yosi Aloni, Dan Hadani collection, National Library of Israel, CC BY 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Thousands_of_citizens_gathered_in_line_to_get_in_the_Bank_of_Israel_to_collect_the_money_they_invested_many_years_ago_in_bonds_that_are_finally_worth_some_money_(FL45747712).jpg"
  position: "50% 60%"
  creator: "Yosi Aloni"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In the summer of 1984 Israelis voted in an election that neither of the two large parties won. After long talks Shimon Peres of Labour and Yitzhak Shamir of Likud agreed to govern together, with Peres as prime minister for the first two years. What they took over was an economy in which inflation had been climbing for years, and in which wages, savings and many contracts were tied to the price index, the official measure of consumer prices, so that every rise fed the next one. In 1984 consumer prices were on average almost five times as high as the year before. This is the story of how the country got out of that, and of what it cost.

## A Country Where Every Price Chased Every Other

Inflation in Israel had gone up in steps since the 1970s, and after each step it stayed where it was. A price rise in one month came back as a wage rise a few months later, and that wage rise came back in prices again. Indexation, this tying of wages and savings to prices, made very high inflation easier to live with, which also made it harder to stop.

The banks had their own part in it. For years they bought their own shares to keep the price rising, and the government tacitly accepted this, because the money helped it finance its deficits. In 1983 people sold their bank shares and moved into deposits in foreign currency faster than the banks could buy the shares back. In October the Tel Aviv Stock Exchange closed for eighteen days, and when it opened again the state had promised to stand behind the shareholders.[^banks] In 1984 inflation went up another step. This is how high inflation climbed, year by year and in the months around the plan:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

# per year: the change in the average price level on the year before
yearly = economics.get_inflation_rate(period="yearly")["Israel"].astype(float)
yearly.index = yearly.index.astype(str)
to_1995 = yearly.loc["1970":"1995"]
to_2025 = yearly.loc["1970":"2025"]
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
twelve_months = prices.pct_change(12).loc[["1985-07", "1986-12", "2025-12"]]
```
{% endcapture %}
{% include ft-chart.html id="isr-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Israel per year from 1970 to 1995, per month from January 1984 to December 1987 and per year from 1970 to 2025" code=code_inflation mcp="What was the yearly inflation rate of Israel in each year from 1970 to 2025, how much did the monthly consumer price index of Israel rise per month on average from January 1984 to June 1985 and from August 1985 to December 1986, and how much higher was it in December 2025 than in December 2024?" %}

**In most months of the year and a half before the plan, prices rose by a tenth or more.**

At that pace money lost much of its value within weeks, and anyone who could kept savings in something tied to the index or to the dollar. The yearly figures understate how fast the change came after the plan, because each one is an average over a whole year. The monthly figures show it better: one last jump in July 1985, the month the plan started, and after that rises of a few percent at most.

## A New Government Cut the Budget

Behind all of this was a government that spent far more than it raised, and a central bank that printed part of the difference. Peres gathered a team of economists led by Michael Bruno, and he took their plan through his cabinet in a meeting that went on through the night.[^peres] It started on 1 July 1985. It cut spending, the subsidies on food and other basic goods among them, and it took away the central bank's room to print money for the budget. This is how far the deficit fell, and what happened to spending, revenue and debt:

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

**Within two years the deficit was cut to about a quarter of what it had been.**

All of that came from spending, which fell by about a quarter of GDP, more than enough to make up for revenue going down as well. The deficit stayed large by the standards of other countries for some years. What changed was how it was paid for. A government that can't have its deficit covered by the central bank has to borrow from people who expect to get the value of their money back, and that limits how large the deficit can be.

## A Fixed Dollar and a Deal With the Unions

A budget cut takes months to show, and the plan needed prices to stop rising at once. Israel imports much of what it uses, so many other prices depended on the price of a dollar, and everyone could follow it every day. On the first day of the plan the shekel was devalued once more, which means it was made cheaper against the dollar, and from then on the rate was held. In September one new shekel replaced a thousand old ones. This is what happened to the price of a dollar in new shekels, day by day:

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

**After that devaluation a dollar cost one and a half new shekels, and the price stayed there for a year and a half.**

The third part of the plan was an agreement with the Histadrut, the federation of trade unions, and with employers. Wages were cut loose from the price index for a while and frozen, with small increases agreed in advance, and the prices of a broad range of goods and services were put under temporary controls. Economists call a plan with such an agreement 'heterodox', as opposed to the orthodox recipe of only a tight budget and tight money.[^heterodox] The idea is that when every price follows every other price, all of them have to stop rising on the same day, and a fixed dollar and a wage deal are ways to arrange that.

The fixed rate had a cost that grew every month. Prices in Israel kept rising, by more than a third over the first eighteen months, while a dollar still cost about the same as at the start. Israeli goods became more expensive for foreign buyers, which is hard on exporters, and in January 1987 the shekel was devalued again.

## No Recession This Time

Stopping high inflation usually costs output and jobs. When the United States brought its inflation down in the early 1980s, it went through a deep recession first, and in Israel too the plan was expected to push up unemployment and to be unpopular for that reason. The test is the growth of real GDP per person, which leaves out growth that only comes from more people:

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

**Output per person grew in each of the three years after the plan, faster on average than in the five years before it.**

Bruno, who became governor of the Bank of Israel in 1986, wrote with Sylvia Piterman after two years that inflation had come down "at no visible unemployment cost".[^bruno] Next to that, the current account, the balance of what a country earns and spends abroad, turned from a deficit into a surplus in 1985.

My reading is that there was no recession because prices did not have to be forced down one at a time. Very high inflation that runs on indexation is mostly everyone following everyone else, and once the budget, the dollar and wages stopped together there was little left to push prices up. The data shows the timing and can't prove that.

## Ordinary High Inflation for Another Ten Years

**The plan ended very high inflation, but bringing it down to single digits took another decade.**

After the first two years inflation settled at just under a fifth a year, and growth slowed at the end of the 1980s. In 1995 inflation came in under 10% for the first time since 1970. From the early 2000s it stayed low, with a few years in which prices even fell. In 2025 consumer prices rose 3.0%, and in December 2025 they were 2.6% higher than a year before.

## Then and Now: Mexico Copied the Recipe and Went Further

Two years after Israel, Mexico used the same design. In December 1987 the government, the unions and the employers signed the Pacto de Solidaridad Económica, with agreed wages and prices and a managed path for the peso, and the budget was tightened in the same years. The two plans side by side, counted from the last year before each:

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

**Mexico brought inflation down much further, from 132% in 1987 to 7% by 1994.**

It did so by holding the peso nearly still for years, and that is also what ended the plan. Mexican prices rose much more than the price of a dollar, the country bought more abroad than it sold, and in December 1994 the peso was let go. In [the crisis that followed the devaluation of the peso](/articles/tequila-crisis-1994), inflation jumped back up in 1995. Israel ran into the same gap between prices and the dollar after eighteen months and gave way to it, with one devaluation after another. Its inflation took longer to get below 10%, but it never jumped back the way Mexico's did.

For anyone who looks at a country that stops inflation with a fixed exchange rate, the first months say little, because the fixed rate works at once in almost every case. After that there are three things to watch: the budget deficit, the current account, and how far prices have risen since the rate was fixed compared with the rate itself. Israel cut its deficit in half within a year, and it had emergency aid from the United States behind it. Where only the exchange rate holds prices down, the other two show how long that can last.

[^banks]: [Natalie Leonard, Israeli Bank Shares Arrangement, Journal of Financial Crises (2021)](https://elischolar.library.yale.edu/journal-of-financial-crises/vol3/iss3/13){:target="_blank"}
[^peres]: [Dany Bahar, How Shimon Peres saved the Israeli economy, Brookings (2016)](https://www.brookings.edu/articles/how-shimon-peres-saved-the-israeli-economy/){:target="_blank"}
[^heterodox]: [Rüdiger Dornbusch and Mario Henrique Simonsen, Inflation Stabilization with Incomes Policy Support, NBER Working Paper 2153 (1987)](https://econpapers.repec.org/paper/nbrnberwo/2153.htm){:target="_blank"}
[^bruno]: [Michael Bruno and Sylvia Piterman, Israel's Stabilization: A Two-Year Review, NBER Working Paper 2398 (1987)](https://econpapers.repec.org/paper/nbrnberwo/2398.htm){:target="_blank"}

### Data and method

**Source:** yearly inflation, the government deficit, spending, revenue and debt as a share of GDP, the current account as a share of GDP and real GDP per person of Israel and Mexico come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), 1970 to 1995, and yearly inflation of Israel runs on to 2025. The monthly consumer price index of Israel, 1983 to 1988 and up to December 2025, comes from the OECD. The daily exchange rates of the shekel and the peso against the US dollar, 1977 to 1995, come from the [Bank for International Settlements](https://data.bis.org/topics/XRU){:target="_blank"}.

**How the series is built:** yearly inflation is the change in the average consumer price level of a year on the year before. The exchange rate is in new shekels for the whole period, also for the years in which Israel used the pound and the old shekel, and in new pesos for Mexico.

**What I did to it:** the monthly rise in prices is the change in the index on the month before, and the averages are plain averages of those monthly figures. The deficit is shown as a positive number. Growth is the yearly change in real GDP per person. For the comparison with Mexico the years are counted from 1984 and 1987, and the price of a dollar is set to 100 at the end of July 1985 and of December 1987.

**Limits:** ratios to GDP are rough in years with inflation of several hundred percent, and measures of the deficit for these years differ with what is counted as government and as revenue, so the fall is firmer than the level. The data has no unemployment rate for Israel in these years. The dates and the contents of both plans, the aid from the United States and the events of October 1983 come from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bruno and Sylvia Piterman, "[Israel's Stabilization: A Two-Year Review](https://econpapers.repec.org/paper/nbrnberwo/2398.htm){:target="_blank"}" (NBER Working Paper 2398, 1987), with what worked and what was left to do. Rüdiger Dornbusch and Mario Henrique Simonsen, "[Inflation Stabilization with Incomes Policy Support](https://econpapers.repec.org/paper/nbrnberwo/2153.htm){:target="_blank"}" (NBER Working Paper 2153, 1987), which compares the plans of Argentina, Brazil and Israel and explains the case for a heterodox plan. Michael Bruno, "[Crisis, Stabilization, and Economic Reform: Therapy by Consensus](https://econpapers.repec.org/bookchap/oxpobooks/9780198286639.htm){:target="_blank"}" (Oxford University Press, 1993), the book-length account, with the later plans in Latin America next to it.

{% include ft-charts-script.html %}
