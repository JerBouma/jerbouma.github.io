---
title: "Iceland Financial Crisis 2008: Three Banks Failed in a Week"
seo_title: "Iceland Financial Crisis 2008: Banks, Krona and Recovery"
date: 2030-07-16 15:00:00 +0200
last_modified_at: 2030-07-16
permalink: /articles/iceland-financial-crisis-2008
excerpt: "In the week of 6 October 2008 Iceland's three large banks, with assets of close to 870% of the country's GDP, were taken over by the state. The krona lost 55% against the euro, share prices fell 95.1% and inflation reached 18.6%."
description: "Iceland's financial crisis of 2008: three banks with assets of almost nine times GDP failed in a week, the krona lost 55%, shares fell 95.1% and inflation hit 18.6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Iceland's banks had grown too large for the country to rescue, so it let them fail and kept only their domestic business going. What did that cost, and who paid for it?"
key_points:
  - "Between July 2007 and November 2009 the krona lost 55% of its value against the euro, and Icelandic share prices were 95.1% lower in April 2009 than in July 2007."
  - "Inflation reached 18.6% in January 2009, unemployment rose from 2.7% in 2007 to 8.9% at the end of 2010 and output per person fell 9.7% between 2007 and 2010."
  - "The weaker krona turned a trade deficit of 16.5% of GDP in 2006 into a surplus of 8.0% in 2009, but output per person only passed its level of 2007 in 2016, nine years later."
cover:
  image: /assets/images/articles/iceland-financial-crisis-2008/cover.jpg
  alt: "A group of people in winter coats and woollen hats standing on a square in front of older town buildings and bare trees, several of them beating pots and pan lids with spoons and one blowing a whistle."
  credit: "Protesters with pots and pans on Austurvöllur square in Reykjavik, in front of the parliament, 20 January 2009, OddurBen, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:W15_Protesters_1217.JPG"
  position: "50% 45%"
  creator: "OddurBen"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

Between 7 and 9 October 2008 Iceland's Financial Supervisory Authority took control of Landsbanki, Glitnir and Kaupthing, the country's three large banks. Their combined assets were [close to 870% of Iceland's GDP in 2007](https://www.imf.org/external/pubs/ft/scr/2012/cr1291.pdf){:target="_blank"}, according to the IMF, against just over one year's GDP at the turn of the century.

What happens to a country when nearly all of its banking system fails within a week? In Iceland the krona lost 55% of its value against the euro, share prices fell 95.1% and inflation reached 18.6%, and unemployment rose to 8.9%. This matters beyond Iceland because a state can only stand behind its banks up to a certain size. Beyond that, the banks' foreign creditors take the loss and the country itself adjusts through its currency. I follow the episode with daily exchange rates of the Bank for International Settlements, monthly share prices and consumer prices from the OECD, unemployment rates from Eurostat, and yearly trade, output and debt figures from the Global Macro Database, from 2000 to 2019.

## The Krona Lost 55% Against the Euro

The failures took ten days. On 29 September 2008, two weeks after Lehman Brothers went bankrupt, the government said it would take 75% of Glitnir for €600 million, because the bank could not refinance a loan that was coming due. That announcement set off a run on the other two. On 6 October parliament passed an emergency law that let the supervisor take over a bank and split it, and it took over Landsbanki and Glitnir on 7 October and Kaupthing on 9 October. The krona against the euro from 2007 to 2010, with share prices in the second tab:

{% capture code_krona %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2010-12-31")

# kronur per dollar and euros per dollar, divided to get kronur per euro
rates = economics.get_exchange_rates(countries=["Iceland", "Euro Area"], period="daily")
krona_per_euro = (rates["Iceland"] / rates["Euro Area"]).dropna()
krona_per_euro.index = krona_per_euro.index.astype(str)
krona_per_euro = krona_per_euro.loc["2007-01-01":]

monthly = krona_per_euro.groupby(krona_per_euro.index.str[:7]).mean()
loss = monthly.loc["2007-07"] / monthly.loc["2009-11"] - 1

# the OECD share price index, average of 2007 = 100
shares = economics.get_share_prices(countries=["Iceland"], period="monthly")["Iceland"]
shares.index = shares.index.astype(str)
shares = shares / shares.loc["2007-01":"2007-12"].mean() * 100
fall = shares.loc["2009-04"] / shares.loc["2007-07"] - 1

# the policy rate of the Central Bank of Iceland on the days it changed
policy_rate = economics.get_central_bank_policy_rate(countries=["Iceland"], period="daily")["Iceland"].dropna()
changes = policy_rate[policy_rate.diff() != 0].loc["2008-01-01":"2008-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="isl-krona" src="/assets/data/article-charts.json" label="Icelandic kronur per euro, daily, 3 January 2007 to 31 December 2010, and the share price index of Iceland, monthly, January 2003 to December 2010, average of 2007 = 100" code=code_krona mcp="How many Icelandic kronur and how many euros did a US dollar cost on each day from 3 January 2007 to 31 December 2010 according to the BIS, and what does that make the monthly average of kronur per euro in July 2007 and in November 2009?" %}

**A euro cost 83 kronur on average in July 2007 and 185 kronur in November 2009, which means the krona lost 55% of its value.** The daily rate was weakest on 2 December 2008, at 187.67 kronur.

More than half of that fall came before any bank had failed. On 26 September 2008, the last trading day before the Glitnir announcement, a euro cost 141.71 kronur against 91.27 at the end of 2007, so the krona had already lost 35.6% in nine months. Investors who had borrowed in low-interest currencies to hold kronur at Iceland's policy rate of 15.5% were leaving, and the banks could no longer borrow abroad to replace them.

After the takeovers the rate in the chart is hardly a market price. On 7 October the central bank offered to trade at 131 kronur per euro and gave that up a day later, because there was 'insufficient support for this exchange rate'. There was almost no trading after that, and from 28 November capital controls stopped residents and foreign holders from moving kronur out of the country. The central bank lowered its rate to 12% on 15 October and then raised it to 18% on 28 October, as part of the programme it had agreed with the IMF.

Shareholders lost nearly everything. The three banks made up most of the stock market, and the share price index of October 2008 was 54.5% below that of September. By April 2009 it stood 95.1% below its high of July 2007, and at the end of 2010 it was 92.8% below it.

## A Current Account Deficit of 22.5% of GDP

The banks got that large on foreign money. After their privatisation, completed in 2003, they borrowed in the international bond markets and lent the money on to Icelandic households and holding companies and to buyers of companies abroad. When the bond markets became wary of them in 2006 they turned to deposits from foreign savers, through internet accounts such as Landsbanki's Icesave in the United Kingdom and the Netherlands. What the country as a whole borrowed shows in the current account, the trade balance plus the net income from abroad. Iceland's current account and its net foreign position:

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

**The current account deficit was 22.5% of GDP in 2006 and averaged 18.1% of GDP from 2005 to 2008.** From 2000 to 2003 the average had been 4.4%.

A deficit of that size means the country spent almost a fifth more than it earned, four years in a row, and financed the difference abroad. The stock of debt grew with it. What Iceland owed the rest of the world, net of what it owned there, went from 61% of GDP at the end of 2003 to 103% at the end of 2007.

Then the falling krona did the rest. The debts were in euros, dollars and pounds and GDP was in kronur, so each fall of the currency made the same debt larger against the economy. By the third quarter of 2008 the net foreign position was 188% of GDP. I read most of that last step as a currency effect. The series can't separate it from new borrowing.

This is also why there was no rescue. A central bank can lend its own currency to its banks without limit, but the banks' short-term debts were in foreign currency, and the Central Bank of Iceland could not create euros or pounds. Its reserves and the government's capacity to borrow were small next to a banking system of almost nine times GDP.

## Inflation Reached 18.6% in January 2009

For households the fall of the krona arrived as higher prices. Iceland imports most of what it consumes other than fish and energy, so import prices feed into the shops within months. Consumer price inflation over 12 months, with the real exchange rate in the second tab:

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

**Inflation went from 3.4% in August 2007 to 18.6% in January 2009, and it stayed above 10% for 18 months, from April 2008 to September 2009.** Over the three years to December 2010 consumer prices rose 30.1%.

Higher prices at unchanged wages are how a devaluation works. The real effective exchange rate, the krona against the currencies of Iceland's trading partners after correcting for the difference in inflation, was 37.1% lower in 2009 than in 2007. In other words, Icelandic labour and goods had become more than a third cheaper for the rest of the world in two years, without nominal wages having to fall.

The debts made it harder than that sounds. In a footnote to its [programme request of November 2008](https://www.imf.org/external/pubs/ft/scr/2008/cr08362.pdf){:target="_blank"} the IMF put about 80% of household debt as indexed to consumer prices and 13% as in foreign currencies. The principal of an indexed mortgage rose by the same 30.1% while house prices fell, and a loan in foreign currency about doubled in kronur. The inflation was over by December 2010, when it stood at 2.5%, but the higher debts remained and took years of write-downs and court rulings to settle.

## Unemployment Rose From 2.7% to 8.9%

The real economy followed with a delay of a few months. Construction stopped, imports of cars and other durable goods all but ended, and the banks themselves shed staff. The unemployment rate and output per person:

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

**Unemployment was 2.7% in the second half of 2007, 4.2% in September 2008 and 8.9% from September to December 2010.** It did not fall below 4% again until December 2015.

For a country used to almost full employment that was a large change, and yet it is a modest number next to the financial losses. Output per person fell 9.7% between 2007 and 2010. A stock market that loses 95.1% and a banking system that defaults on debts of several times GDP would suggest something far worse.

The explanation is in who took the losses. The emergency law moved the domestic deposits and loans of each bank into a new, state-owned bank, which opened the next morning with the same branches and cash machines. The foreign assets and nearly all of the debts stayed behind in the old banks, to be wound up for their creditors. So payments in Iceland never stopped and no Icelandic depositor lost money. The creditors of the old banks bore the cost, which Benediktsdottir, Danielsson and Zoega put at around €47 billion.

That choice had a price abroad. The United Kingdom [froze Landsbanki's British assets](https://www.legislation.gov.uk/uksi/2008/2668/contents/made){:target="_blank"} on 8 October 2008 under its Anti-terrorism, Crime and Security Act, and the dispute over who should repay the Icesave depositors lasted until the EFTA Court ruled in Iceland's favour on 28 January 2013.

## A Trade Deficit of 16.5% of GDP Became a Surplus of 8.0%

The recovery came through trade. With imports expensive and Icelandic fish, aluminium and hotel rooms cheap for foreigners, the country went from buying far more than it sold to the opposite within three years. Exports and imports as a share of GDP, with government debt in the second tab:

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

**Iceland's trade balance went from a deficit of 16.5% of GDP in 2006 to a surplus of 8.0% in 2009.** Exports rose from 32.4% of GDP in 2007 to 54.2% in 2012.

Part of that is arithmetic. Exports are paid in foreign currency, so their value in kronur rises with the exchange rate even when no extra fish is sold. The surplus itself is real, though, and it is what allowed Iceland to service its remaining foreign debt without new borrowing.

The state did not get away free. It had to put capital into the new banks and to cover the losses of its central bank, which had lent to the old banks against their own paper, and its tax revenue fell with the economy. Gross government debt went from 67.5% of GDP in 2007 to 136.6% in 2011. A [loan of $2.1 billion from the IMF](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr08296){:target="_blank"}, approved on 19 November 2008, and about $2.5 billion from the Nordic countries covered the first years.

The debt came down again, to 62.3% of GDP in 2018, helped by the payments the creditors of the old banks made to the state in return for the release of their kronur. The capital controls, introduced as a temporary measure, stayed until 14 March 2017. Output per person passed its level of 2007 in 2016, nine years after the peak.

## Then and Now: Cyprus Kept the Euro and Lost 19.1% of Output per Person

In March 2013 another small island with oversized banks ran out of options. The banks of Cyprus had [assets of 718% of GDP](https://ec.europa.eu/economy_finance/publications/occasional_paper/2013/pdf/ocp149_en.pdf){:target="_blank"} at the end of 2012, by the European Commission's count, and had lost heavily on Greek government bonds. On 25 March 2013 the government agreed with the other euro countries on a loan of up to €10 billion. Laiki Bank was wound up, and at Bank of Cyprus 47.5% of the deposits above €100,000 were converted into shares. Cyprus also put the loss on the banks' creditors and had capital controls, from 28 March 2013 to 6 April 2015, but as a member of the euro it had no currency of its own to let go. The two countries, each from the year in which its output per person peaked:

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

**Output per person in Cyprus fell 19.1% between 2008 and 2014, about twice the 9.7% that Iceland lost.** Unemployment averaged 16.1% in 2014, against a highest yearly average of 8.8% in Iceland.

Prices show where the adjustment went. In Iceland they rose 12.7% in 2008 and 12.0% in 2009, which lowered real wages for everyone at once. In Cyprus consumer prices fell four years in a row, by 5.2% in total between 2012 and 2016. Without an exchange rate to move, wages and prices had to come down one contract at a time, and until they had, the difference was made up in jobs.

The comparison is not clean. The recession in Cyprus had started in 2009, the government had lost access to the bond market in 2011, before the banks failed, and from 2015 its economy grew faster than Iceland's had at the same distance from the peak, although in 2019 output per person was 0.9% short of its level of 2008. Two countries can't settle whether a currency of one's own is worth its cost in other years. They do show that the loss does not go away with the choice of regime, because Iceland took it in prices and Cyprus in employment.

What I would watch for the Icelandic kind of failure is the foreign-currency debt of a country's banks that falls due within a year, set against the reserves of its central bank, because that gap is the part no lender of last resort can fill. A current account deficit above 10% of GDP for several years and a net foreign position that worsens faster than the deficits explain are the two series that showed it early in Iceland. Both were public in 2006, two years before the banks failed, [much as Mexico's were before its devaluation of December 1994](/articles/tequila-crisis-1994).

### Data and method

**Source:** daily [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements; monthly share price indices and consumer price indices of the [OECD](https://data-explorer.oecd.org/){:target="_blank"}; monthly unemployment rates of [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/une_rt_m/default/table){:target="_blank"}; the net international investment position of the [IMF](https://data.imf.org/){:target="_blank"}; and the yearly current account, trade, output, inflation, real exchange rate and government debt series of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} of Müller, Xu, Lehbib and Chen (2025). The size of the banks, the dates and the terms of the takeovers are from the Special Investigation Commission and the IMF reports listed below, and the central bank's words on the exchange rate from its [press release of 8 October 2008](https://cb.is/news-and-publications/article/2008-10-08-Foreign-exchange-market--e4a4){:target="_blank"}.

**How the series is built:** the BIS publishes each currency per US dollar. The share price index is a broad index of Icelandic shares without dividends, as a monthly average of daily values. The unemployment rate comes from labour force surveys and is seasonally adjusted. The Global Macro Database combines national accounts, IMF and OECD sources into one yearly series per country.

**What I did to it:** kronur per euro is the krona rate divided by the euro rate of the same day, and the 55% is measured between the monthly averages of July 2007 and November 2009. Share prices are set to 100 at their average of 2007 and the real exchange rate and output per person at 2007. Inflation over 12 months is calculated from the monthly index. The trade balance is exports minus imports as shares of GDP. For the comparison with Cyprus I averaged the monthly unemployment rates per year and counted the years from each country's peak in output per person, 2007 for Iceland and 2008 for Cyprus.

**Limits:** the exchange rate after October 2008 is an official rate under capital controls, with little trading behind it. The net international investment position is shown to the third quarter of 2008 only, because the later figures include the debts of the failed banks. Gross government debt leaves out the assets the state held against it. The comparison with Cyprus covers two countries that differ in more than their currency.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Special Investigation Commission, "[Report of the Special Investigation Commission](https://www.rna.is/eldri-nefndir/addragandi-og-orsakir-falls-islensku-bankanna-2008/skyrsla-nefndarinnar/english){:target="_blank"}" (delivered to the Icelandic parliament on 12 April 2010), with an [executive summary](https://www.rna.is/media/skjol/RNAvefKafli2Enska.pdf){:target="_blank"} in English. Sigridur Benediktsdottir, Jon Danielsson and Gylfi Zoega, "[Lessons from a collapse of a financial system](https://www.riskresearch.org/files/BenediktsdottirDanielssonZoega2011.pdf){:target="_blank"}" (Economic Policy, volume 26, number 66, 2011, pages 183 to 235). International Monetary Fund, "[Iceland: Ex Post Evaluation of Exceptional Access Under the 2008 Stand-by Arrangement](https://www.imf.org/external/pubs/ft/scr/2012/cr1291.pdf){:target="_blank"}" (Country Report 12/91, April 2012).

{% include ft-charts-script.html %}
