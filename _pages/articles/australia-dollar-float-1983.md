---
title: "Why Australia Floated Its Dollar in 1983"
seo_title: "Australian Dollar Float 1983: Why It Happened and What Followed"
date: 2037-07-14 15:00:00 +0200
last_modified_at: 2037-07-14
permalink: /articles/australia-dollar-float-1983
excerpt: "On 12 December 1983 Australia stopped setting the price of its dollar. By the end of July 1986 the dollar had lost more than a third of its value against the US dollar, and interest rates did the defending."
description: "The Australian dollar float of December 1983: why the Hawke government let the dollar go, how it lost more than a third by July 1986 and what the 'banana republic' slide cost."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Until December 1983 a committee of officials decided what an Australian dollar was worth, first each week and later each morning. Then the government handed that decision to the market, and the market soon tested it."
cover:
  image: /assets/images/articles/australia-dollar-float-1983/cover.jpg
  alt: "The long white front of Old Parliament House in Canberra under a blue sky, with a wide green lawn in front of it, trees on both sides and a hill behind."
  credit: "Old Parliament House, Canberra, 2019, Dietmar Rabich, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Canberra_(AU),_Old_Parliament_House_--_2019_--_1744.jpg"
  position: "50% 55%"
  creator: "Dietmar Rabich"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Friday 9 December 1983 the Treasurer, Paul Keating, told the press in Canberra that the Australian dollar would float. From the Monday the Reserve Bank would no longer announce each morning what the currency was worth, and most of the rules that kept money from moving in and out of the country would go. Next to Keating sat the governor of the Reserve Bank, Bob Johnston, and not the head of the Treasury, who had argued against it.

Why did a government only nine months in office give up control of its currency? By then it had very little control left. Every dollar that speculators brought into the country had to be bought by the central bank, and with that went its grip on interest rates at home. The float gave that control back, at the price of a currency that could fall without anyone deciding it should, and by the end of July 1986 it had lost more than a third. The story is told with the Bank for International Settlements' daily exchange rates and cash rates and the Global Macro Database for inflation and the current account.

## A Price Set Every Morning

The Australian dollar had been tied to sterling, then to the US dollar and from 1974 to a basket of the currencies of its trading partners. From November 1976 it moved in small steps, a crawling peg: a committee of officials set the rate, first each week and later each day, and announced it at 9.30 in the morning.[^conv] A rate set in advance is easy to bet against, because a wrong bet costs little when the rate simply stays where it is. When the market expected a devaluation, money left, and when it expected the dollar to rise, money poured in:

{% capture code_peg %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="1983-12-31")

# the BIS quotes Australian dollars per US dollar, so 100 over the rate gives US cents
rates = economics.get_exchange_rates(period="daily", rounding=8)["Australia"].dropna()
cents = 100 / rates
cents.index = cents.index.astype(str)

month_end = cents.groupby(cents.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="afl-peg" src="/assets/data/article-charts.json" label="US cents per Australian dollar, 1976 to 1983" code=code_peg mcp="Using the BIS daily exchange rates, how many Australian dollars did a US dollar cost at the end of each month from January 1976 to December 1983, and what was that in US cents per Australian dollar?" %}

**In March 1983 the bets were on a devaluation, and they were right: the new government cut the dollar by a tenth in a day.**

Bob Hawke's Labor party won the election of 5 March 1983, in the middle of a deep recession. Money had flowed out in the weeks before the vote, and the devaluation that followed rewarded everyone who had moved it. By the second half of the year the bets had turned around. With the dollar cheaper and the economy recovering, investors expected the next move to be up, and they brought their money in to be ready for it.

## The Reserve Bank Could No Longer Control Its Own Money

Under the crawling peg the Reserve Bank had to buy every foreign dollar that came in at the price it had set, paying with Australian dollars it created. In the words of a later governor, Glenn Stevens, inflows in anticipation of a revaluation "led conditions to become too easy".[^rba] With inflation still around a tenth a year, that was the last thing the bank wanted. It shows in the rate banks paid each other for overnight loans in the days before the float:

{% capture code_float %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1983-10-01", end_date="1984-03-31")

rates = economics.get_exchange_rates(period="daily", rounding=8)["Australia"].dropna()
cents = 100 / rates

# the overnight cash rate, a market rate of each day before 1990
cash = economics.get_central_bank_policy_rate(period="daily")["Australia"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="afl-float" src="/assets/data/article-charts.json" label="The Australian dollar and the overnight cash rate, October 1983 to March 1984" code=code_float mcp="Using the BIS data, what were the daily US dollar exchange rate of the Australian dollar and the overnight cash rate of Australia from October 1983 to March 1984?" %}

**In the first week of December the overnight rate fell below 1%, while money from abroad poured into the banks.**

The Reserve Bank's own report for that year says the inflows grew strong again in November and particularly in early December, leaving an overhang of cash just before the float.[^ar84] Johnston wrote to Keating on 9 December that the bank recommended a float, given the volume of foreign currency it was having to buy.[^conv] The Treasury secretary, John Stone, preferred direct controls on money coming in and had said so in the cabinet room. The government decided by lunchtime, and on Monday 12 December the market opened without the Reserve Bank making a price for the first time in decades.[^rba]

The dollar was worth about 91 US cents on the last day of the old rate. It dipped in the last weeks of December, then rose over the Australian summer, to close to 97 US cents in March 1984. Keating said at the time that speculators would now be speculating against themselves, and for a while that is what it looked like.

## The Dollar Fell by More Than a Third

Australia lived from selling coal, wheat, wool, metals and beef, and in the mid-1980s the prices it got for them fell against the prices of what it bought abroad.[^cad] A floating currency takes such a fall straight into its price. The first big drop came in February 1985, when the US dollar was at its strongest and the dollar lost about a sixth in three weeks:

{% capture code_slide %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1983-12-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily", rounding=8)["Australia"].dropna()
cents = 100 / rates
cents.index = cents.index.astype(str)

slide = cents.loc["1983-12-12":"1987-12-31"]
long_run = cents.groupby(cents.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="afl-slide" src="/assets/data/article-charts.json" label="US cents per Australian dollar, daily 1983 to 1987 and monthly 1983 to 2025" code=code_slide mcp="Using the BIS daily exchange rates, how many US cents was an Australian dollar worth on each day from 12 December 1983 to December 1987, when was it highest and lowest, and what was it worth on 31 December 2025?" %}

**From its high in March 1984 to its low at the end of July 1986, the dollar lost 38% against the US dollar.**

The second blow came from Keating himself. On 14 May 1986, a day after figures showed another large deficit with the rest of the world, he told the radio host John Laws that without changes in policy Australia would end up a third-rate economy, "a banana republic".[^keating] The dollar lost about 3.5% that day. It won most of that back within a week, then fell through June and July, to just under 60 US cents at the end of July.

On 31 December 2025 an Australian dollar was worth about 67 US cents, about a quarter less than the 91 cents at which it was floated.

## Interest Rates Did the Defending

A government that no longer sets its exchange rate still cares where it goes. A falling dollar makes imports dearer, and that goes straight into prices. Stephen Grenville, later a deputy governor of the Reserve Bank, wrote that the weak exchange rate was "the preoccupation of policy" from February 1985 until around September or October 1986.[^gren] The bank's answer was to make Australian dollars expensive to borrow, so that holding them paid well:

{% capture code_cost %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1979-01-01", end_date="1991-12-31")

cash = economics.get_central_bank_policy_rate(period="daily")["Australia"].dropna()
cash = cash.groupby(cash.index.asfreq("M")).mean()

inflation = economics.get_inflation_rate(period="yearly")["Australia"]
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Australia"])["Australia"]
```
{% endcapture %}
{% include ft-chart.html id="afl-cost" src="/assets/data/article-charts.json" label="The cash rate, inflation and the current account of Australia, 1979 to 1991" code=code_cost mcp="Using the BIS policy rates and the Global Macro Database, what was the average overnight cash rate of Australia in each month from 1983 to 1991, and what were its yearly inflation rate and current account balance as a share of GDP from 1979 to 1991?" %}

**At the end of 1985 the overnight rate averaged close to 20%, which in my reading was the price of keeping the slide from turning into a run.**

That worked only in part. Inflation went back up to about 9% in 1986 and 1987, as the cheaper dollar worked its way into the prices of imported goods. The deficit with the rest of the world, about 5% of GDP in 1986, stayed large for the rest of the decade, and with it the foreign debt that worried Keating. After a short break rates went back to about 18% in 1989 to cool a property and credit boom, which ended in the recession of 1990 and 1991. Stevens put that recession down to asset prices and credit and not to the exchange rate.[^rba]

## Then and Now: The End of the Mining Boom

A quarter of a century later the dollar went through almost the same fall. China's demand for iron ore and coal had pushed Australia's export prices to a record, and in the middle of 2011 the dollar was worth about 1.10 US dollars, its highest since the float. When those prices came down, so did the currency. Measured from its peak month, it fell about as far as in the 1980s, only more slowly, while interest rates went the other way:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1984-01-01", end_date="2016-12-31")

rates = economics.get_exchange_rates(period="daily", rounding=8)["Australia"].dropna()
cents = 100 / rates
cents = cents.groupby(cents.index.asfreq("M")).mean()

cash = economics.get_central_bank_policy_rate(period="daily")["Australia"].dropna()
cash = cash.groupby(cash.index.asfreq("M")).mean()

# 60 months from the peak months of March 1984 and July 2011, peak month = 100
then = cents.loc["1984-03":].iloc[:61].reset_index(drop=True)
now = cents.loc["2011-07":].iloc[:61].reset_index(drop=True)
then, now = then / then.iloc[0] * 100, now / now.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="afl-then" src="/assets/data/article-charts.json" label="The Australian dollar and the cash rate in the 60 months after the peaks of March 1984 and July 2011" code=code_then mcp="Using the BIS data, what were the monthly average US dollar exchange rate of the Australian dollar and the monthly average cash rate of Australia in the 60 months from March 1984 and from July 2011?" %}

**Both times the dollar lost about a third from its peak month, but in the 1980s the cash rate went up by about 7 percentage points and after 2011 it went down by 3.**

In my reading the difference came from inflation. In the 1980s a falling dollar threatened to set off another round of rising prices, so the bank had to lean against it. By 2011 it had an inflation target, in place since the early 1990s, a few years after [New Zealand became the first country to adopt one](/articles/new-zealand-inflation-target-1990), and people believed it, so a cheaper dollar no longer fed through to prices the same way. The bank could let the currency fall and cut rates at the same time to help the parts of the economy that were not mining. Looking back on thirty years of floating in November 2013, in the middle of that fall, Stevens said the dollar had acted as a shock absorber "as intended".[^rba] At the end of 2025 the cash rate target was 3.6% and the dollar was worth about 67 US cents.

For a commodity exporter with a floating currency, the series I would watch are its export prices against the prices it pays for imports, the exchange rate that follows them and the inflation rate after a fall. The first two show when the dollar is likely to move, and the inflation rate shows whether the central bank can let it fall without raising rates.

[^conv]: [Selwyn Cornish and John Hawkins, Happy birthday AUD: how our Australian dollar was floated, 40 years ago this week, The Conversation, 3 December 2023](https://theconversation.com/happy-birthday-aud-how-our-australian-dollar-was-floated-40-years-ago-this-week-217548){:target="_blank"}
[^rba]: [Glenn Stevens, The Australian Dollar: Thirty Years of Floating, Reserve Bank of Australia, 21 November 2013](https://www.rba.gov.au/speeches/2013/sp-gov-211113.html){:target="_blank"}
[^keating]: [Paul Keating, 'Banana Republic' statement, 40 years on, 14 May 2026](https://www.paulkeating.net.au/persistent/catalogue_files/products/20260514bananarepublic40yearson.pdf){:target="_blank"}
[^ar84]: [Reserve Bank of Australia, Annual Report 1984, The Economy and the Bank's Policies](https://www.rba.gov.au/publications/annual-reports/rba/1984/eco-bank-pol.html){:target="_blank"}
[^gren]: [Stephen Grenville, The Evolution of Monetary Policy: From Money Targets to Inflation Targets, Reserve Bank of Australia conference, 1997](https://www.rba.gov.au/publications/confs/1997/grenville.html){:target="_blank"}
[^cad]: [Rochelle Belkar, Lynne Cockerell and Christopher Kent, The History of Australia's Current Account, Reserve Bank of Australia, Research Discussion Paper 2007-02](https://www.rba.gov.au/publications/rdp/2007/2007-02/history-australia-current.html){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' daily US dollar exchange rates for the Australian dollar, January 1976 to December 2025, and its central bank policy rates for Australia, daily from 1976; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly inflation and the current account balance as a share of GDP.

**How the series is built:** the BIS quotes Australian dollars per US dollar on each trading day. Before 1990 the Reserve Bank did not announce a target for the cash rate, so the policy rate of those years is the overnight rate banks paid each other on the day, which jumps from day to day; from January 1990 it is the target the bank announced. Inflation is the change in the average level of consumer prices on the year before.

**What I did to it:** I turned the exchange rate into US cents per Australian dollar (100 divided by the BIS rate). For the monthly views I kept the last rate of each month, and for the comparison of 1984 and 2011 the average of each month, set to 100 in the peak month. The cash rate is shown as the average of each month, except in the daily view around the float.

**Limits:** Australia's terms of trade, the prices of its exports against those of its imports, are not in the data, so the role of export prices rests on the sources cited. The daily cash rate of the 1980s shows how tight money was, not a rate the Reserve Bank set. The events come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Glenn Stevens, "[The Australian Dollar: Thirty Years of Floating](https://www.rba.gov.au/speeches/2013/sp-gov-211113.html){:target="_blank"}" (Reserve Bank of Australia, 2013), on why the float came and how it worked out. Adrian Blundell-Wignall, Jerome Fahrer and Alexandra Heath, "[Major Influences on the Australian Dollar Exchange Rate](https://www.rba.gov.au/publications/confs/1993/blundell-wignall-fahrer-heath.html){:target="_blank"}" (Reserve Bank of Australia conference volume, 1993), on the terms of trade and interest rates behind the dollar's moves. Tim Atkin, Mark Caputo, Tim Robinson and Hao Wang, "[Macroeconomic Consequences of Terms of Trade Episodes, Past and Present](https://www.rba.gov.au/publications/rdp/2014/pdf/rdp2014-01.pdf){:target="_blank"}" (Reserve Bank of Australia, Research Discussion Paper 2014-01), which compares the booms and busts of export prices and how the economy took them.

{% include ft-charts-script.html %}
