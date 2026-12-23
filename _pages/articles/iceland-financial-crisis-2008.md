---
title: "Iceland Financial Crisis 2008: Three Banks Failed in a Week"
seo_title: "Iceland Financial Crisis 2008: Banks, Krona and Recovery"
date: 2032-09-21 15:00:00 +0200
last_modified_at: 2030-07-16
permalink: /articles/iceland-financial-crisis-2008
excerpt: "In one week of October 2008 Iceland's three large banks failed, and the country had to work out who would pay for it."
description: "Iceland's financial crisis of 2008: three banks with assets of almost nine times GDP failed in a week, the krona lost 55%, shares fell 95.1% and inflation hit 18.6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 2008 a small country found out that its banks had grown far larger than the country itself."
cover:
  image: /assets/images/articles/iceland-financial-crisis-2008/cover.jpg
  alt: "A group of people in winter coats and woollen hats standing on a square in front of older town buildings and bare trees, several of them beating pots and pan lids with spoons and one blowing a whistle."
  credit: "Protesters with pots and pans on Austurvöllur square in Reykjavik, in front of the parliament, 20 January 2009, OddurBen, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:W15_Protesters_1217.JPG"
  position: "50% 45%"
  creator: "OddurBen"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

For most of the 2000s Iceland looked like one of the success stories of Europe. Its three large banks, Landsbanki, Glitnir and Kaupthing, had been sold by the state early in the decade, and in a few years they had grown from local lenders into international ones, financing Icelandic households, holding companies and buyers of businesses abroad. By 2007 the assets of the three together came to almost nine times the country's yearly output, according to the IMF, against just over one year's output at the turn of the century.[^imf2012]

In one week of October 2008 all three failed. This is the story of how that happened, why the state let them go, and who ended up paying for it.

## A Rescue for Glitnir Set Off a Run on the Others

In the middle of September 2008 the American investment bank Lehman Brothers went bankrupt, and banks around the world all but stopped lending to each other. Two weeks later Glitnir could not refinance a loan that was coming due, and the government said it would take three quarters of the bank. Instead of calming people, that announcement started a run on the other two. On 6 October 2008 parliament passed an emergency law that let the financial supervisor take over a bank and split it in two, and within days the state held all three. What that did to the krona and to Icelandic shares:

{% capture code_krona %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2025-12-31")

# kronur per dollar and euros per dollar, divided to get kronur per euro
rates = economics.get_exchange_rates(countries=["Iceland", "Euro Area"], period="daily")
krona_per_euro = (rates["Iceland"] / rates["Euro Area"]).dropna()
krona_per_euro.index = krona_per_euro.index.astype(str)
krona_per_euro = krona_per_euro.loc["2007-01-01":]

# the first tab: daily, 2007 to 2010; the second: monthly averages, 2007 to 2025
monthly = krona_per_euro.groupby(krona_per_euro.index.str[:7]).mean()
crisis = krona_per_euro.loc[:"2010-12-31"]
loss = monthly.loc["2007-07"] / monthly.loc["2009-11"] - 1
december_2025 = monthly.loc["2025-12"]

# the OECD share price index, average of 2007 = 100
shares = economics.get_share_prices(countries=["Iceland"], period="monthly")["Iceland"]
shares.index = shares.index.astype(str)
shares = shares / shares.loc["2007-01":"2007-12"].mean() * 100
shares = shares.loc["2003-01":"2010-12"]
fall = shares.loc["2009-04"] / shares.loc["2007-07"] - 1

# the policy rate of the Central Bank of Iceland on the days it changed
policy_rate = economics.get_central_bank_policy_rate(countries=["Iceland"], period="daily")["Iceland"].dropna()
changes = policy_rate[policy_rate.diff() != 0].loc["2008-01-01":"2008-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="isl-krona" src="/assets/data/article-charts.json" label="Icelandic kronur per euro, daily, 3 January 2007 to 31 December 2010, and monthly averages, January 2007 to December 2025, and the share price index of Iceland, monthly, January 2003 to December 2010, average of 2007 = 100" code=code_krona mcp="How many Icelandic kronur and how many euros did a US dollar cost on each day from 3 January 2007 to 31 December 2025 according to the BIS, and what does that make the monthly average of kronur per euro in July 2007, November 2009, May 2017 and December 2025?" %}

**A euro that cost about 83 kronur in the summer of 2007 cost about 185 two years later.**

More than half of that fall came before any bank had failed. For years investors had borrowed in currencies with low interest rates to hold kronur at Iceland's far higher rates, and in 2008 they were leaving. The banks could no longer borrow abroad to replace that money. After the takeovers the central bank tried to fix the krona at a set rate and gave up a day later, saying there was "insufficient support for this exchange rate".[^cb] Trading in kronur all but stopped, and from late November capital controls kept money from leaving the country. Shareholders lost nearly everything, as the three banks made up most of the stock market.

The krona never went back to where it had been. It was at its strongest after the crisis in the spring of 2017, just after the last capital controls were lifted, and in December 2025 a euro cost about 148 kronur on average.

## A Country That Lived on Borrowed Money

The banks had grown that large on foreign money. They borrowed in the international bond markets and lent the money on at home and abroad, and when those markets became wary of them in 2006 they turned to savers in other countries, through internet accounts such as Landsbanki's Icesave in the United Kingdom and the Netherlands. How much the country as a whole borrowed shows in its current account, which is what Iceland earned from the rest of the world, through exports and income, minus what it spent there. Iceland's current account and what it owed abroad, net of what it owned there:

{% capture code_abroad %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2012-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Iceland"])["Iceland"]
current_account.index = current_account.index.astype(str)
average = current_account.loc["2005":"2008"].mean()

# what residents own abroad minus what they owe abroad, as a share of GDP
net_position = economics.get_net_international_investment_position_to_gdp_ratio(countries=["Iceland"])["Iceland"]
net_position.index = net_position.index.astype(str)
net_position = net_position.loc["2003Q1":"2008Q3"]
```
{% endcapture %}
{% include ft-chart.html id="isl-abroad" src="/assets/data/article-charts.json" label="Current account balance of Iceland as a share of GDP, yearly, 2000 to 2012, and its net international investment position as a share of GDP, quarterly, 2003 to the third quarter of 2008" code=code_abroad mcp="What was the current account balance of Iceland as a share of GDP in each year from 2000 to 2012, and what was its net international investment position as a share of GDP in each quarter from 2003 to the third quarter of 2008?" %}

**For four years in a row Iceland spent far more than it earned, on average by close to a fifth of its yearly output, and borrowed the difference abroad.**

The debt grew every year, and then the falling krona did the rest. The debts were in euros, dollars and pounds while the economy earned in kronur, so each fall of the currency made the same debt larger against it. By the autumn of 2008 Iceland owed the rest of the world, net, almost twice its yearly output. I read most of that last step as a currency effect, although the series can't separate it from new borrowing.

This is also why there was no rescue. A central bank can lend its own currency to its banks without limit, but the banks' short-term debts were in foreign currency, and the Central Bank of Iceland could not create euros or pounds. Its reserves and what the government could borrow were small next to banks of that size.

## The Bill Arrived in the Shops

For households the fall of the krona showed up as higher prices. Iceland imports most of what it consumes other than fish and energy, so a weaker currency reaches the shops within months. How fast prices rose, and what that did to the real value of the krona:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2012-12-31")

# the consumer price index and its change on the same month a year earlier
prices = economics.get_consumer_price_index(countries=["Iceland"], period="monthly", oecd_source=True)["Iceland"]
prices.index = prices.index.astype(str)
inflation = (prices / prices.shift(12) - 1).loc["2007-01":"2012-12"]
three_years = prices.loc["2010-12"] / prices.loc["2007-12"] - 1

# the real effective exchange rate, 2007 = 100
real_rate = economics.get_real_effective_exchange_rate(countries=["Iceland"])["Iceland"]
real_rate.index = real_rate.index.astype(str)
real_rate = real_rate / real_rate.loc["2007"] * 100
```
{% endcapture %}
{% include ft-chart.html id="isl-prices" src="/assets/data/article-charts.json" label="Consumer price inflation of Iceland over 12 months, monthly, January 2007 to December 2012, and its real effective exchange rate, yearly, 2000 to 2012, 2007 = 100" code=code_prices mcp="What was the consumer price index of Iceland in each month from January 2006 to December 2012, how much did it change on the same month a year earlier, and in which month was that change largest?" %}

**By early 2009 prices were almost a fifth higher than a year before.**

A devaluation works through prices that rise while wages stay where they are. The result shows in the real exchange rate, which is the krona against the currencies of Iceland's trading partners after correcting for the difference in inflation. In 2009 Icelandic labour and goods were more than a third cheaper for the rest of the world than two years before, without anyone's wage being cut.

For households with debts it was harder than that sounds. When it lent to Iceland, the IMF noted that most household debt was indexed to consumer prices and that some of it was in foreign currencies.[^imf2008] The amount owed on an indexed mortgage rose with prices while house prices fell, and a loan in foreign currency about doubled in kronur. The worst of the inflation was over by the end of 2010, but the higher debts remained and took years of write-downs and court rulings to settle.

## The Foreign Creditors Took the Loss

The real economy followed a few months later. Construction stopped, imports of cars and other durable goods all but ended, and the banks themselves let staff go. The unemployment rate and output per person:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2016-12-31")

unemployment = economics.get_unemployment_rate(countries=["Iceland"], period="monthly")["Iceland"]
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2006-01":"2014-12"]

# real GDP per person, 2007 = 100
output = economics.get_real_gross_domestic_product_per_capita(countries=["Iceland"])["Iceland"]
output.index = output.index.astype(str)
output = output / output.loc["2007"] * 100
```
{% endcapture %}
{% include ft-chart.html id="isl-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Iceland, monthly, January 2006 to December 2014, and its real GDP per person, yearly, 2003 to 2016, 2007 = 100" code=code_jobs mcp="What was the monthly unemployment rate of Iceland from January 2006 to December 2014, in which months was it lowest and highest, and what was its real GDP per capita in each year from 2003 to 2016?" %}

**Unemployment more than tripled, in a country used to almost everyone having a job.**

Painful as that was, output per person fell by about a tenth between 2007 and 2010, far less than the collapse of a banking system many times the size of the economy would suggest.

The explanation is in who took the losses. The emergency law moved the domestic deposits and loans of each bank into a new, state-owned bank, which opened the next morning with the same branches and cash machines. The foreign assets and nearly all of the debts stayed behind in the old banks, to be wound up for their creditors. Payments in Iceland never stopped and no Icelandic depositor lost money. The creditors of the old banks bore the cost, which Benediktsdottir, Danielsson and Zoega put at around €47 billion.[^bdz]

That choice had a price abroad. The British government froze Landsbanki's assets in the United Kingdom under an anti-terrorism law,[^uk] and the dispute over who should repay the Icesave savers lasted until the court of the European Free Trade Association, the EFTA Court, ruled in Iceland's favour early in 2013.

## Fish, Aluminium and Tourists Paid the Way Back

The recovery came through trade. With imports expensive and Icelandic fish, aluminium and hotel rooms cheap for foreigners, the country went from buying far more than it sold to the opposite. What Iceland sold and bought abroad as a share of its output, and what the state owed:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2018-12-31")

exports = economics.get_exports_to_gdp_ratio(countries=["Iceland"])["Iceland"]
imports = economics.get_imports_to_gdp_ratio(countries=["Iceland"])["Iceland"]
trade_balance = exports - imports

debt = economics.get_government_debt_to_gdp_ratio(countries=["Iceland"])["Iceland"]
```
{% endcapture %}
{% include ft-chart.html id="isl-trade" src="/assets/data/article-charts.json" label="Exports and imports of goods and services of Iceland as a share of GDP, yearly, 2003 to 2016, and its gross government debt as a share of GDP, yearly, 2003 to 2018" code=code_trade mcp="What were the exports and the imports of goods and services of Iceland as a share of GDP in each year from 2003 to 2016, and what was its government debt as a share of GDP in each year from 2003 to 2018?" %}

**Within three years a large trade deficit had turned into a surplus.**

Part of that is arithmetic, because exports are paid in foreign currency and their value in kronur rises with the exchange rate even when no extra fish is sold. The surplus itself was real, though, and it let Iceland keep paying its remaining foreign debt without borrowing more.

The state did not get away free. It put capital into the new banks and covered the losses of its central bank, which had lent to the old banks and taken their own debt as security, while tax revenue fell with the economy. Government debt about doubled as a share of output between 2007 and 2011, and loans from the IMF and the Nordic countries carried the first years.[^imfloan] The debt came down again in the years after, helped by the payments the creditors of the old banks made to the state to have their kronur released from the capital controls. Output per person passed its level of 2007 in 2016, nine years after the peak.

## Then and Now: Cyprus Kept the Euro and Paid in Jobs

In March 2013 another small island with oversized banks ran out of options. The banks of Cyprus had lost heavily on Greek government bonds during the euro crisis, and by the European Commission's count their assets came to about seven times the country's output.[^ec] The other euro countries agreed to a loan, and the banks' large depositors shared the loss. Laiki Bank was wound up, and at Bank of Cyprus almost half of the deposits above €100,000 were converted into shares. Cyprus also had capital controls for two years, but as a member of the euro it had no currency of its own to let go. Counted from the year in which output per person peaked, the two countries took very different paths:

{% capture code_cyprus %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2019-12-31")

countries = ["Iceland", "Cyprus"]
peaks = {"Iceland": 2007, "Cyprus": 2008}

output = economics.get_real_gross_domestic_product_per_capita(countries=countries)
inflation = economics.get_inflation_rate(countries=countries, period="yearly")

# the yearly average of the monthly unemployment rates
unemployment = economics.get_unemployment_rate(countries=countries, period="monthly")
unemployment = unemployment.groupby(unemployment.index.year).mean()

def since_peak(series, year):
    part = series[series.index.astype(str).astype(int) >= year]
    return pd.Series(part.to_numpy(), index=range(len(part)))

# each country from its own peak year: output with the peak at 100
output_since = pd.DataFrame({c: since_peak(output[c], y) / output[c].loc[str(y)] * 100 for c, y in peaks.items()})
unemployment_since = pd.DataFrame({c: since_peak(unemployment[c], y) for c, y in peaks.items()})
inflation_since = pd.DataFrame({c: since_peak(inflation[c], y) for c, y in peaks.items()})
```
{% endcapture %}
{% include ft-chart.html id="isl-cyprus" src="/assets/data/article-charts.json" label="Real GDP per person, unemployment rate and consumer price inflation of Iceland from 2007 and Cyprus from 2008, yearly to 2019, by the number of years after the peak in output per person" code=code_cyprus mcp="How did real GDP per capita, the unemployment rate and the inflation rate of Iceland and Cyprus develop in each year from 2007 to 2019, and how far did the real GDP per capita of each fall from its level of 2007 for Iceland and of 2008 for Cyprus?" %}

**Cyprus lost about a fifth of its output per person, twice as much as Iceland.**

Prices show where the adjustment went. In Iceland they rose quickly for two years, which lowered real wages for everyone at once. In Cyprus prices fell four years in a row. Without an exchange rate to move, wages and prices had to come down one contract at a time, and until they had, the difference was made up in jobs. Unemployment in Cyprus rose far higher than it ever did in Iceland.

The comparison is not clean, as the recession in Cyprus had started in 2009 and its government had lost access to the bond market two years before the banks failed. Two countries can't settle whether a currency of one's own is worth its cost. They do show that the loss doesn't go away with either choice, because Iceland took it in prices and Cyprus in jobs.

What I would watch for the Icelandic kind of failure is the foreign-currency debt of a country's banks that falls due within a year, set against the reserves of its central bank, because a central bank can't fill that gap with money of its own. Iceland showed two other warnings early: a current account deficit above a tenth of output for several years, and a foreign debt that grew faster than those deficits explain. Both were public in 2006, two years before the banks failed, [much as Mexico's were before its devaluation of December 1994](/articles/tequila-crisis-1994).

[^imf2012]: [International Monetary Fund, Iceland: Ex Post Evaluation of Exceptional Access Under the 2008 Stand-by Arrangement, April 2012](https://www.imf.org/external/pubs/ft/scr/2012/cr1291.pdf){:target="_blank"}
[^cb]: [Central Bank of Iceland, press release on the foreign exchange market, 8 October 2008](https://cb.is/news-and-publications/article/2008-10-08-Foreign-exchange-market--e4a4){:target="_blank"}
[^imf2008]: [International Monetary Fund, Iceland: Request for Stand-By Arrangement, November 2008](https://www.imf.org/external/pubs/ft/scr/2008/cr08362.pdf){:target="_blank"}
[^bdz]: [Benediktsdottir, Danielsson and Zoega, Lessons from a collapse of a financial system, Economic Policy, 2011](https://www.riskresearch.org/files/BenediktsdottirDanielssonZoega2011.pdf){:target="_blank"}
[^uk]: [The Landsbanki Freezing Order 2008, UK legislation](https://www.legislation.gov.uk/uksi/2008/2668/contents/made){:target="_blank"}
[^imfloan]: [International Monetary Fund, press release on the loan to Iceland, 19 November 2008](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr08296){:target="_blank"}
[^ec]: [European Commission, The Economic Adjustment Programme for Cyprus, Occasional Paper 149, 2013](https://ec.europa.eu/economy_finance/publications/occasional_paper/2013/pdf/ocp149_en.pdf){:target="_blank"}

### Data and method

**Source:** daily [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"}, up to 31 December 2025 for the second tab of the first chart, and [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements; monthly share price indices and consumer price indices of the [OECD](https://data-explorer.oecd.org/){:target="_blank"}; monthly unemployment rates of [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table){:target="_blank"}; the net international investment position of the [IMF](https://data.imf.org/){:target="_blank"}; and the yearly current account, trade, output, inflation, real exchange rate and government debt series of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} of Müller, Xu, Lehbib and Chen (2025). The size of the banks, the dates and the terms of the takeovers are from the Special Investigation Commission and the IMF reports listed below and in the Sources.

**How the series is built:** the BIS publishes each currency per US dollar. The share price index is a broad index of Icelandic shares without dividends, as a monthly average of daily values. The unemployment rate comes from labour force surveys and is seasonally adjusted. The Global Macro Database combines national accounts, IMF and OECD sources into one yearly series per country.

**What I did to it:** kronur per euro is the krona rate divided by the euro rate of the same day, and the 55% loss of the krona is measured between the monthly averages of July 2007 (83 kronur per euro) and November 2009 (185). The second tab of the first chart shows the monthly averages from January 2007 to December 2025. Share prices are set to 100 at their average of 2007 and the real exchange rate and output per person at 2007. Inflation over 12 months is calculated from the monthly index. The trade balance is exports minus imports as shares of GDP. For the comparison with Cyprus I averaged the monthly unemployment rates per year and counted the years from each country's peak in output per person, 2007 for Iceland and 2008 for Cyprus.

**Limits:** the exchange rate after October 2008 is an official rate under capital controls, with little trading behind it. The net international investment position is shown to the third quarter of 2008 only, because the later figures include the debts of the failed banks. Gross government debt leaves out the assets the state held against it. The comparison with Cyprus covers two countries that differ in more than their currency.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Special Investigation Commission, "[Report of the Special Investigation Commission](https://www.rna.is/eldri-nefndir/addragandi-og-orsakir-falls-islensku-bankanna-2008/skyrsla-nefndarinnar/english){:target="_blank"}" (delivered to the Icelandic parliament on 12 April 2010), with an [executive summary](https://www.rna.is/media/skjol/RNAvefKafli2Enska.pdf){:target="_blank"} in English. Sigridur Benediktsdottir, Jon Danielsson and Gylfi Zoega, "[Lessons from a collapse of a financial system](https://www.riskresearch.org/files/BenediktsdottirDanielssonZoega2011.pdf){:target="_blank"}" (Economic Policy, volume 26, number 66, 2011, pages 183 to 235). International Monetary Fund, "[Iceland: Ex Post Evaluation of Exceptional Access Under the 2008 Stand-by Arrangement](https://www.imf.org/external/pubs/ft/scr/2012/cr1291.pdf){:target="_blank"}" (Country Report 12/91, April 2012).

{% include ft-charts-script.html %}
