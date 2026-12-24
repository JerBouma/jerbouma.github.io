---
title: "Brazil's 1999 Devaluation: Why Inflation Stayed Low"
seo_title: "Brazil 1999 Devaluation: How the Real Floated Without Inflation"
date: 2034-09-05 15:00:00 +0200
last_modified_at: 2034-09-05
permalink: /articles/brazil-devaluation-1999
excerpt: "In January 1999 Brazil stopped defending the real, and within seven weeks it had lost 45% of its value. The inflation everyone feared never came: prices rose 8.9% that year."
description: "Brazil's 1999 devaluation: the real lost 45% of its dollar value in seven weeks, yet inflation stayed at 8.9% and output held up, against fears of up to 80%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Brazilians had spent years getting rid of high inflation, and a steady exchange rate had helped them do it. In January 1999 that exchange rate gave way, and nearly everyone expected prices to follow."
cover:
  image: /assets/images/articles/brazil-devaluation-1999/cover.jpg
  alt: "The pale stone front of the Palácio da Liberdade in Belo Horizonte, with arched windows and a Brazilian flag, seen through tall iron gates between palm trees and flowering shrubs."
  credit: "Palácio da Liberdade, the former seat of the government of Minas Gerais, Belo Horizonte, September 2022, Próxima Etapa, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pal%C3%A1cio_da_Liberdade_em_Belo_Horizonte.jpg"
  position: "50% 50%"
  creator: "Próxima Etapa"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the first week of January 1999 Itamar Franco, the new governor of Minas Gerais and a former president of Brazil, announced that his state would not pay its debts to the federal government for the next 90 days. It had no money, he said. On the Thursday the São Paulo stock exchange fell by more than 6% in a morning, and other opposition governors hinted that they might do the same.[^ips] Within ten days the central bank had given up defending the real.

For a country with Brazil's history that looked like the start of something very bad. Until 1994 prices had risen by hundreds or thousands of percent a year, and a steady exchange rate had been one of the things that brought them down. Why did inflation not come back once the real fell? I think it was mostly because the economy was already weak and the real had become expensive, with a central bank that acted quickly on top of that. I follow the episode in the Bank for International Settlements' daily exchange rates and monthly prices, 1997 to 2001, and compare it with Argentina's devaluation three years later.

## Brazil Borrowed Abroad to Hold the Real

After the [Plano Real of 1994](/articles/plano-real-brazil-1994) the real was kept in a band against the dollar and allowed to slide only slowly. Prices in Brazil still rose faster than in the United States, so Brazilian goods became expensive abroad and imports cheap at home. The country bought more abroad than it sold, and it paid for the difference with money from foreign investors, who were attracted by some of the highest interest rates in the world. Each year that gap grew a little wider:

{% capture code_defence %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2002-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Brazil"])

# total reserves in billions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries=["Brazil"]) / 1000
```
{% endcapture %}
{% include ft-chart.html id="bz99-defence" src="/assets/data/article-charts.json" label="Brazil's current account balance as a share of GDP and its total reserves, 1993 to 2002" code=code_defence mcp="Using the Global Macro Database and the World Bank, what were the current account balance as a share of GDP and the total reserves of Brazil in each year from 1993 to 2002?" %}

**By 1998 Brazil borrowed about 4% of its GDP from abroad each year, and its reserves had fallen by a quarter in two years.**

That kind of borrowing lasts only as long as the lenders stay calm. When the Asian currencies collapsed in late 1997, the central bank roughly doubled its rate overnight to keep the money in. When [Russia defaulted in August 1998](/articles/russia-1998-default), investors pulled out of almost every emerging market at once, and Brazil lost dollars week after week. In October President Fernando Henrique Cardoso was re-elected, with the defence of the real still in place.

In November the IMF, the World Bank and a group of rich countries put together support of more than $41 billion over three years.[^imf] The idea was new: a loan made before a crisis, so that investors would see there were enough dollars to defend the band. In return Brazil had to cut its budget deficit. In December Congress voted down part of those cuts, a bill on pension contributions, and the bad news kept coming into the new year.[^franco]

## A Governor Stopped Paying, and the Band Broke in Two Days

The damage of the moratorium in Minas Gerais lay mostly in what it suggested, namely that Cardoso might not get his budget cuts past the states and Congress. Money left even faster. Cardoso decided that the exchange rate had to change, and Gustavo Franco, the central bank governor who had defended the band for years, resigned over it. His successor, Francisco Lopes, moved and widened the band on 13 January. Franco later wrote that it collapsed "within forty-eight hours".[^franco] On 15 January the real was left to float:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2025-12-31")

real = economics.get_exchange_rates(period="daily")["Brazil"].dropna()
real.index = real.index.astype(str)

# the share of its dollar value the real lost from 12 January to 3 March 1999
value_lost = 1 - real.loc["1999-01-12"] / real.loc["1999-03-03"]

crisis = real.loc["1998-07-01":"1999-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="bz99-real" src="/assets/data/article-charts.json" label="Price of a US dollar in Brazilian reais, daily, July 1998 to December 1999 and 1997 to 2025" code=code_real mcp="Using the BIS daily exchange rates, how many Brazilian reais did a US dollar cost on each day from 11 January 1999 to 31 March 1999, on which day was the real at its weakest, and what was the rate on 31 December 2025?" %}

**In seven weeks the real lost 45% of its dollar value.**

For those weeks nobody knew where it would stop. Lopes resigned after two weeks in which the real kept falling, before he had even been formally sworn in, and the fall went on until early March.[^franco] Brazilians had seen this before. In the 1980s a fall like this would have been in every price and wage within months, and with the dollar at more than two reais many economists expected inflation of 30% or more for the year.[^fraga]

The real never went back to its old rate. It recovered a good part of the fall by the middle of 1999 and was tested again in 2002 and 2015. In December 2025 a dollar cost about 5.5 reais.

## Arminio Fraga Raised the Rate to 45%

In early March Arminio Fraga took over the central bank. His first decision was to raise the policy rate from 39% to 45%. In his own account he assumed that 30% to 40% of the fall would end up in prices, which at the rate of that moment "could mean a very high inflation rate, so something had to be done".[^fraga] He also promised a single-digit rate of inflation by the end of the year, and in June the government made that formal: an inflation target of 8% for 1999, with 2 percentage points either way.[^target] Prices went up, but not by nearly as much as feared:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2025-12-31")

prices = economics.get_consumer_price_index(period="monthly")["Brazil"]
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12)

# the policy rate at the end of each month, from the Selic target of March 1999
policy = economics.get_central_bank_policy_rate(period="daily")["Brazil"].dropna()
policy.index = policy.index.astype(str)
policy = policy.groupby(policy.index.str[:7]).last()

rates = pd.DataFrame({"Inflation over 12 months": inflation, "Policy rate": policy}).loc["1998-01":"2025-12"]
crisis = rates.loc["1998-01":"2000-12"]
```
{% endcapture %}
{% include ft-chart.html id="bz99-prices" src="/assets/data/article-charts.json" label="Inflation over 12 months and the policy rate in Brazil, monthly, 1998 to 2000 and 1998 to 2025" code=code_prices mcp="Using the BIS data, what was the rise in Brazil's consumer price index over 12 months in each month from January 1998 to December 2000, what was the central bank's policy rate at the end of each month from March 1999 to December 2000, and what were both in December 2025?" %}

**Prices rose 8.9% over 1999, inside the target.**

The high rate did not need to last. Once the real stopped falling, the central bank cut in small steps, and by late June the rate was down to 21%.[^loi] Inflation peaked at the end of the year and was lower again in 2000. That gave the new target a good start, and Brazil kept it through every later fall of the real. In December 2025 inflation over twelve months was 4.3%, with the policy rate at 15%.

## The Recession That Did Not Come

When Brazil and the IMF rewrote their programme in March 1999, they expected output to fall by 3.5% to 4% that year.[^loi] It didn't. The economy had already stalled in 1998, under the high rates of the defence, and it held up through the float:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2001-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["Brazil"])
growth.index = growth.index.astype(str)

# the level of real GDP, with the fourth quarter of 1998 set to 100
real_gdp = (1 + growth["Brazil"].loc["1997Q1":"2001Q4"]).cumprod()
real_gdp = real_gdp / real_gdp.loc["1998Q4"] * 100

change_1999 = real_gdp.loc["1999Q1":"1999Q4"].mean() / real_gdp.loc["1998Q1":"1998Q4"].mean() - 1
```
{% endcapture %}
{% include ft-chart.html id="bz99-output" src="/assets/data/article-charts.json" label="Real GDP of Brazil, quarterly, 1997 to 2001, fourth quarter of 1998 = 100" code=code_output mcp="What was the quarterly real GDP growth of Brazil from the first quarter of 1997 to the fourth quarter of 2001 according to the OECD, and how much larger was real GDP in 1999 than in 1998?" %}

**Instead of a fall of almost 4%, output in 1999 was about the same as in 1998.**

My reading is that companies could not pass on much of the higher cost of imports, because demand had been flat for a year and shoppers had little to spend. The real had also become expensive in the years before, so part of the fall only undid that. Goldfajn and Werlang, in a study of 71 countries written at the Brazilian central bank, find that in emerging economies how expensive the currency was beforehand matters most for how much of a fall reaches prices, with the state of the economy next to it.[^gw] And since 1995 the law no longer let contracts follow prices more than once a year, so a jump in prices did not go round in a circle through wages and rents.

That reading has a limit. In 2002 and 2003, with the inflation target already in place, a new fall of the real pushed inflation to about 17%. A target alone is no guarantee, and the data shows the timing of each step, not which one mattered most.

## Then and Now: Argentina's Peso Fell Further, With the Same Share in Prices

Three years later it was Argentina's turn. Its peso had been tied one to one to the dollar for a decade, and the cheap real of 1999 had made that harder still, because Brazil was its largest customer. In January 2002, after a freeze on bank deposits and a default, [Argentina gave up the link](/articles/argentina-2001-crisis). The peso fell much further than the real had:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2003-12-31")

rates = economics.get_exchange_rates(period="daily")[["Brazil", "Argentina"]]
rates.index = rates.index.astype(str)
month_end = rates.groupby(rates.index.str[:7]).last()
# the Argentine market was shut from 10 January to 11 February 2002, so January has no month-end rate
month_end.loc["2002-01", "Argentina"] = None

prices = economics.get_consumer_price_index(period="monthly")[["Brazil", "Argentina"]]
prices.index = prices.index.astype(str)

# 24 months from the last month of each peg, that month = 100
def from_start(series, start):
    series = series.loc[start:].iloc[:25]
    return (series / series.iloc[0] * 100).reset_index(drop=True)

dollar = pd.DataFrame({"Brazil": from_start(month_end["Brazil"], "1998-12"), "Argentina": from_start(month_end["Argentina"], "2001-12")})
consumer_prices = pd.DataFrame({"Brazil": from_start(prices["Brazil"], "1998-12"), "Argentina": from_start(prices["Argentina"], "2001-12")})
```
{% endcapture %}
{% include ft-chart.html id="bz99-then-now" src="/assets/data/article-charts.json" label="The price of a dollar and consumer prices in Brazil from December 1998 and in Argentina from December 2001, by months" code=code_then_now mcp="Using the BIS data, how much did the price of a US dollar in Argentine pesos and the consumer prices of Argentina rise from December 2001 to December 2002, and how much did the price of a dollar in Brazilian reais and Brazil's consumer prices rise from December 1998 to December 1999?" %}

**In both countries prices rose about a sixth as much as the price of a dollar in the first year.**

A year after the break a dollar cost more than three times as many pesos, and Argentine prices were up by about 40%. In Brazil a dollar cost about half as much again, and prices were up by about 9%. Both economies were in a slump when their currency went, Argentina's far deeper. So Argentina's higher inflation came mostly from the much larger fall of its currency, and less from Argentines reacting differently to it. By the end of 2003 inflation there was back to low single digits.

For a country that lets its currency go, I would watch three things next to the size of the fall: how expensive the currency had become before, how much room the economy has to absorb higher prices, and whether wages and contracts follow inflation automatically. In 1999 all three were on Brazil's side.

[^ips]: [Mario Osava, Finance-Brazil: The Provinces Strike Back, Inter Press Service, 7 January 1999](https://www.ipsnews.net/?p=84913){:target="_blank"}
[^imf]: [IMF, press conference of Michel Camdessus and Stanley Fischer on Brazil, 13 November 1998](https://www.imf.org/external/np/tr/1998/tr981113.htm){:target="_blank"}
[^franco]: [Gustavo Franco, The Real Plan and the Exchange Rate, Princeton Essays in International Finance 217, 2000](https://ies.princeton.edu/pdf/E217.pdf){:target="_blank"}
[^fraga]: [Arminio Fraga, Monetary Policy During the Transition to a Floating Exchange Rate: Brazil's Recent Experience, IMF Finance & Development, March 2000](https://www.imf.org/external/pubs/ft/fandd/2000/03/fraga.htm){:target="_blank"}
[^target]: [Decree 3,088 of 21 June 1999 on inflation targets (Portuguese)](https://www.planalto.gov.br/ccivil_03/decreto/d3088.htm){:target="_blank"}
[^loi]: [Brazil, Memorandum of Economic Policies to the IMF, 2 July 1999](https://www.imf.org/external/NP/LOI/1999/070299.HTM){:target="_blank"}
[^gw]: [Ilan Goldfajn and Sérgio Werlang, The Pass-Through from Depreciation to Inflation: A Panel Study, Banco Central do Brasil Working Paper 5, 2000](https://www.bcb.gov.br/pec/wps/ingl/wps05.pdf){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements' daily US dollar exchange rates for the real, 1997 to 2025, and the peso, 2001 to 2003, its monthly consumer price indices for Brazil and Argentina and its central bank policy rates for Brazil, 1998 to 2025; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the current account, 1993 to 2002; the World Bank's World Development Indicators for total reserves; and the OECD for quarterly real GDP growth, 1997 to 2001.

**How the series is built:** the exchange rate is reais or pesos per US dollar on each trading day. Inflation is the change in the consumer price index on the same month a year before. The policy rate is the Selic target. Reserves are the stock at the end of each year in current dollars, gold included. GDP growth is quarter on quarter, adjusted for inflation and seasonal patterns.

**What I did to it:** the loss in the real's value is one minus the rate of 12 January 1999 divided by the rate of 3 March 1999. I took the policy rate and the price of a dollar at the end of each month, and left the policy rate out before March 1999, when the database shows only the lower of the central bank's two rates. I chained the quarterly growth rates into a level of real GDP with the fourth quarter of 1998 at 100. For the comparison with Argentina I set the price of a dollar and consumer prices to 100 in the last month of each peg, December 1998 and December 2001. The "sixth" is the rise in consumer prices over the first 12 months divided by the rise in the price of a dollar.

**Limits:** the reserves and the current account are yearly, so the months in which Brazil lost its dollars are not in them. The Argentine currency market was closed for a month in early 2002, so that month has no rate. The events, the IMF projections and the policy decisions come from the sources cited, and the reasons I give for the low inflation are my reading of them, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gustavo Franco, "[The Real Plan and the Exchange Rate](https://ies.princeton.edu/pdf/E217.pdf){:target="_blank"}" (Princeton Essays in International Finance 217, 2000), the defence of the band and its end, told by the governor who resigned over it. Arminio Fraga, "[Monetary Policy During the Transition to a Floating Exchange Rate: Brazil's Recent Experience](https://www.imf.org/external/pubs/ft/fandd/2000/03/fraga.htm){:target="_blank"}" (Finance & Development, 2000), the months after the float from the governor who followed. Ilan Goldfajn and Sérgio Werlang, "[The Pass-Through from Depreciation to Inflation: A Panel Study](https://www.bcb.gov.br/pec/wps/ingl/wps05.pdf){:target="_blank"}" (Banco Central do Brasil, 2000), on why a fall of the currency reaches prices in some countries far more than in others.

{% include ft-charts-script.html %}
