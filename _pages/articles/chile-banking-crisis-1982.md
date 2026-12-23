---
title: "Chile's 1982 Banking Crisis: When the State Took the Banks"
seo_title: "Chile's 1982 Banking Crisis Explained"
date: 2033-08-16 15:00:00 +0200
last_modified_at: 2033-08-16
permalink: /articles/chile-banking-crisis-1982
excerpt: "Chile fixed its peso, opened its doors to foreign loans and let its banks lend freely. In January 1983 the government took over the largest banks, and between 1981 and 1983 output per person fell by almost a fifth."
description: "Chile's 1982 banking crisis in data: a peso fixed at 39 to the dollar, borrowing of 13.5% of GDP, an 18% devaluation and government debt from 11% to 79% of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Chile's economists had freed prices, trade and banking and fixed the peso to the dollar. For three years it looked like a success, and then one evening in January 1983 the country heard on radio and television which banks the state had taken over."
cover:
  image: /assets/images/articles/chile-banking-crisis-1982/cover.jpg
  alt: "The grey stone front of the Banco de Chile's head office in Santiago, with tall columns, three arched doors at the top of a few steps and two Chilean flags hanging from the balcony."
  credit: "Head office of the Banco de Chile in Santiago, May 2023, Carlos Figueroa Rojas, CC BY-SA 4.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Casa_matriz_del_Banco_de_Chile,_Santiago_20230521.jpg"
  position: "50% 55%"
  creator: "Carlos Figueroa Rojas"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

One evening in January 1983 Chile's government went on radio and television, on every channel at once, to say which banks it had taken over, which it would close and which could carry on. Among those it took over were the two largest in the country, the Banco de Chile and the Banco de Santiago. Lionel Olavarría, then a banker in Santiago, remembered it forty years later: "Era terrible estar escuchando eso", it was terrible to listen to.[^df]

For almost a decade a team of economists trained at the University of Chicago had freed prices, cut tariffs, sold the banks back to private owners and fixed the peso to the dollar, and from 1977 to 1981 the economy grew fast. So how did a government this devoted to free markets end up owning most of its banking system? A peso fixed to the dollar had let the country borrow abroad cheaply, and its banks had lent much of that money to companies of their own owners. When copper fell and American interest rates rose, the whole arrangement came down within two years. I use the Global Macro Database for Chile from 1975 to 1990, plus monthly figures for the peso and the copper price.

## A Peso Fixed at 39 to the Dollar

In the mid-1970s Chile still had inflation of several hundred percent a year, left over from the last years of Salvador Allende's government, which a military coup ended in September 1973. The new government brought it down step by step. In June 1979 it took the last step and fixed the peso at 39 to the dollar, so that Chilean prices would have to follow American ones.

That took longer than planned. By law, wages were still raised in line with past inflation, and many prices followed. Inflation came down only slowly, and in the meantime the peso became expensive:

{% capture code_setup %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1990-12-31")

inflation = economics.get_inflation_rate(countries=["Chile"], period="yearly")

real_exchange_rate = economics.get_real_effective_exchange_rate(countries=["Chile"])
real_exchange_rate = real_exchange_rate / real_exchange_rate.loc["1979"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="cl82-setup" src="/assets/data/article-charts.json" label="Inflation in Chile and the real effective exchange rate of the peso, yearly, 1975 to 1990" code=code_setup mcp="Using the Global Macro Database, what were the yearly inflation rate and the real effective exchange rate of Chile in each year from 1975 to 1990?" %}

**Between 1979 and 1981 the peso became about a third more expensive against the currencies of Chile's trading partners.** The measure behind this is the real exchange rate, which adjusts the value of the peso for the difference in inflation between Chile and those countries. With the peso stuck at 39 and Chilean prices still rising faster than foreign ones, Chilean goods became dearer abroad every month, and imported goods cheaper at home.

For a while that felt like prosperity. Imported cars, televisions and clothes were within reach of far more people than before, and the shops in Santiago filled with them. All of it had to be paid for in dollars, though.

## Banks Borrowed Dollars and Lent to Their Owners

The dollars came from abroad. In the late 1970s American and European banks had plenty of money to lend, much of it deposited by oil exporters, and Chile had just removed most limits on borrowing from abroad. Chilean banks borrowed in dollars and lent the money on at home. With the peso fixed, a dollar loan looked as safe as a peso loan, and it was cheaper:

{% capture code_borrowing %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1990-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Chile"])
```
{% endcapture %}
{% include ft-chart.html id="cl82-borrowing" src="/assets/data/article-charts.json" label="Current account balance of Chile as a percentage of GDP, yearly, 1975 to 1990" code=code_borrowing mcp="What was the current account balance of Chile as a percentage of GDP in each year from 1975 to 1990 according to the Global Macro Database?" %}

**In 1981 Chile borrowed from abroad a sum equal to about 13.5% of everything it produced that year.** That is the current account deficit: what the country spent abroad on goods, services and interest, minus what it earned there. Unlike in most of Latin America, the borrower was not the government, which had a budget surplus. It was private banks and companies.

Who owned the banks made matters worse. When they were sold in the mid-1970s, most ended up with a handful of business groups, the largest built around Manuel Cruzat and Fernando Larraín and around Javier Vial. The groups used their banks to lend to their own companies, often against little more than the group's word. In Chile this became known as *cartera relacionada*, lending to related parties, and a supervisor of the time called it the great lesson of the whole period.[^df] The economist Carlos Díaz-Alejandro later wrote about these years under the title "Good-bye financial repression, hello financial crash".[^diaz]

The first cracks showed in 1981. A large sugar company, CRAV, went under that year, and in November the government took over eight banks and finance companies that could no longer meet their obligations.

## Copper Fell, Rates Rose and the Peso Gave Way

In 1981 and 1982 the world outside turned against Chile as well. In the United States the Federal Reserve under Paul Volcker had pushed interest rates up to break American inflation, so every dollar loan Chile had taken became more expensive to carry. At the same time the price of copper, Chile's largest export by far, kept falling:

{% capture code_copper %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

# in US dollars of December 2025
copper = economics.get_commodity_prices(commodity="Copper", deflate_with="United States")
copper.index = copper.index.astype(str)
copper = copper.loc["1977-01":"1986-12"]

peso = economics.get_exchange_rates(countries=["Chile"], period="monthly")
peso.index = peso.index.astype(str)
peso = peso.loc["1977-01":"1986-12"]
```
{% endcapture %}
{% include ft-chart.html id="cl82-copper" src="/assets/data/article-charts.json" label="Copper price in US dollars of December 2025 and Chilean pesos per US dollar, monthly, 1977 to 1986" code=code_copper mcp="Using the World Bank commodity prices deflated with US consumer prices, what was the monthly copper price from 1977 to 1986, and how many Chilean pesos did a US dollar cost in each month of those years according to the OECD?" %}

**After inflation, a tonne of copper fetched about half as much in the middle of 1982 as it had in 1979.** Less money from copper meant fewer dollars coming in, just when the dollar loans became more expensive. Foreign banks became cautious, and after Mexico stopped paying in August 1982 they stopped lending to the region almost altogether, as I describe in [the Latin American debt crisis](/articles/latin-american-debt-crisis-1982).

The government had promised the peso would stay at 39, and for months it tried to wait out the pressure, hoping that prices and wages would fall instead. Output and jobs fell first. In June 1982 it gave up and devalued the peso by 18%.[^memoria] The new rate did not hold either, and by the end of 1982 a dollar cost almost twice as many pesos as in May.

For every company with a dollar loan, that meant the debt nearly doubled in pesos within half a year, while its sales in pesos were falling. Many could not pay, and their loans sat with the banks.

## The State Took Over the Banks

By the end of 1982 many of the large banks were insolvent, though their books did not yet show it, and their owners' companies were the largest debtors. In January 1983 the government stepped in. It closed a few smaller banks and put the other troubled ones under its own managers, among them the Banco de Chile and the Banco de Santiago. Mauricio Larraín, writing for the World Bank, reckoned that the crisis reached about 60% of the loans in the whole banking system.[^larrain]

From there the cost moved to the state. The central bank bought the banks' bad loans in exchange for its own bonds, offered a cheaper dollar to companies with dollar debts, and gave households and firms more time to pay. Foreign lenders also insisted that the state guarantee what the private banks owed them, so those loans ended up as state debt too:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1992-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries=["Chile"])
```
{% endcapture %}
{% include ft-chart.html id="cl82-debt" src="/assets/data/article-charts.json" label="Government debt of Chile as a percentage of GDP, yearly, 1975 to 1992" code=code_debt mcp="What was the government debt of Chile as a percentage of GDP in each year from 1975 to 1992 according to the Global Macro Database?" %}

**Government debt went from about a tenth of GDP in 1981 to almost four fifths in 1986.** Hardly any of it paid for roads or schools. Most of it was the cost of rescuing the banks and their borrowers, and the falling peso made it larger still.

A government that had sold off the banks to get the state out of the economy now ran most of the credit in the country. It did not keep that role for long. In 1985 and 1986 the rescued banks were sold again, this time to many thousands of small savers, who bought small parcels of shares on easy credit, under the name *capitalismo popular*. The banks also had to pay back the central bank for the loans it had taken over, a debt that ran for decades.

## Output Fell by Almost a Fifth

All this happened in a country that had very little cushion. Companies stopped hiring and many went bankrupt, and the government set up emergency work schemes that paid a small part of the minimum wage for sweeping streets and digging ditches. In May 1983 the first national day of protest against the military government was called, and the protests came back month after month. The damage to output and jobs was severe:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

real_gdp_per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Chile"])
real_gdp_per_person = real_gdp_per_person / real_gdp_per_person.loc["1981"].iloc[0] * 100

unemployment = economics.get_unemployment_rate(countries=["Chile"], period="yearly")

# the years the Global Macro Database marks as the start of a banking crisis in Chile
banking_crisis = economics.get_banking_crisis(countries=["Chile"])
crisis_years = banking_crisis[banking_crisis["Chile"] == 1].index
```
{% endcapture %}
{% include ft-chart.html id="cl82-output" src="/assets/data/article-charts.json" label="Real GDP per person in Chile, 1975 to 1990 and 1975 to 2025, 1981 = 100, and the unemployment rate, 1975 to 1990" code=code_output mcp="Using the Global Macro Database, what were the real GDP per capita and the unemployment rate of Chile in each year from 1975 to 1990, and what was the real GDP per capita in 2025?" %}

**In two years output per person fell by almost a fifth, and the official unemployment rate doubled to about one in five.** The people in the work schemes are not counted in that rate, so the real share without a proper job was higher still.

The recovery started in 1984 and took hold after 1985, when Hernán Büchi became finance minister. A cheap peso helped exporters of fruit, wood and fish as well as copper, and by 1989 output per person was back above its level of 1981. Growth stayed strong through the 1990s. In 2025 Chile's output per person was about three times its level of 1981, after inflation, and the Global Macro Database marks no new banking crisis for Chile after 1982.

## Then and Now: Ireland Also Took Over Its Banks' Debts

A quarter of a century later Ireland went through something similar, which I describe in [the Irish property crash](/articles/ireland-property-crash-2008). Its banks had borrowed heavily abroad, it could not let its currency fall because it used the euro, and when the property market turned the banks could not pay. On 30 September 2008 the government guaranteed their debts.[^oireachtas] The state's debt followed a path much like Chile's:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

debt_to_gdp = economics.get_government_debt_to_gdp_ratio(countries=["Chile", "Ireland"])
debt_to_gdp.index = debt_to_gdp.index.astype(str).astype(int)

# from the last year before each crisis: 1981 for Chile and 2007 for Ireland
path = pd.DataFrame(
    {
        "Chile from 1981": debt_to_gdp["Chile"].loc[1981:1991].to_numpy(),
        "Ireland from 2007": debt_to_gdp["Ireland"].loc[2007:2017].to_numpy(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="cl82-ireland" src="/assets/data/article-charts.json" label="Government debt of Chile from 1981 to 1991 and of Ireland from 2007 to 2017, as a percentage of GDP, by years from the last year before the crisis" code=code_then_now mcp="According to the Global Macro Database, what was the government debt as a percentage of GDP of Chile in each year from 1981 to 1991 and of Ireland in each year from 2007 to 2017?" %}

**In both countries the government debt was several times higher within five years of the crash, and in both the banks were the cause.** Ireland's debt went from about a quarter of GDP in 2007 to more than its whole GDP by 2012. The difference was the way out. Chile could let its peso fall, which hurt everyone with a dollar loan but made its exports cheap. Ireland could not, so it had to cut wages and spending instead, and its debt ratio came down mainly once the economy grew again.

In both cases the warning signs were visible years in advance: a large deficit with the rest of the world, paid for by banks borrowing abroad, and credit going to borrowers close to the lenders or to one market. A professional watching for the next case would look at how much a country borrows abroad each year, in which currency, and through whom, before looking at the government's own debt. In Chile and Ireland that debt was low right up until the government took on the debts of the banks.

[^df]: [Diario Financiero, "Las lecciones de una crisis y el rearme de la banca en voz de Olavarría", 6 September 2023](https://www.df.cl/las-lecciones-de-una-crisis-y-el-rearme-de-la-banca-en-voz-de-olavarria){:target="_blank"}
[^diaz]: [Carlos Díaz-Alejandro, "Good-bye financial repression, hello financial crash", Journal of Development Economics, 1985](https://doi.org/10.1016/0304-3878(85)90036-7){:target="_blank"}
[^memoria]: [Biblioteca Nacional de Chile, Memoria Chilena, "Crisis económica 1982"](https://www.memoriachilena.gob.cl/609/w3-article-98012.html){:target="_blank"}
[^larrain]: [Mauricio Larraín, "How the 1981-83 Chilean banking crisis was handled", World Bank Policy Research Working Paper 300, 1989](https://ideas.repec.org/p/wbk/wbrwps/300.html){:target="_blank"}
[^oireachtas]: [Houses of the Oireachtas, Report of the Joint Committee of Inquiry into the Banking Crisis, volume 1, chapter 7](https://inquiries.oireachtas.ie/banking/volume-1-report/chapter-7/){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for Chile's inflation, real effective exchange rate, current account, government debt, real GDP per person, unemployment and banking crisis years, 1975 to 2025, and Ireland's government debt, 2007 to 2017; the World Bank's Commodity Price Data (the Pink Sheet) for the monthly copper price; and the OECD for the monthly peso per US dollar, 1977 to 1986.

**How the series is built:** inflation is the change in the yearly average of consumer prices. The real effective exchange rate weighs the peso against the currencies of Chile's trading partners and corrects for the difference in inflation. A higher value is a more expensive peso. The current account and government debt are shares of GDP in the same year. The copper price is the London Metal Exchange grade A price in US dollars per tonne.

**What I did to it:** I rebased the real exchange rate to 1979 = 100 and real GDP per person to 1981 = 100, deflated the copper price with US consumer prices to dollars of December 2025, and lined up Chile's and Ireland's government debt by years from the last year before each crisis, 1981 and 2007. Nothing else is adjusted.

**Limits:** the official unemployment rate leaves out the people in the emergency work schemes of those years, so it understates how many had no regular job. The government debt series covers the central government, and the bad loans the central bank bought are only partly in it. The events come from the sources cited, and the reading of why the banks failed is that of those sources and mine. The yearly data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carlos Díaz-Alejandro, "[Good-bye financial repression, hello financial crash](https://doi.org/10.1016/0304-3878(85)90036-7){:target="_blank"}" (Journal of Development Economics, 1985), the classic account of how freed banks and a fixed peso ended in a crash. Edgardo Barandiarán and Leonardo Hernández, "[Origins and Resolution of a Banking Crisis: Chile 1982-86](https://ideas.repec.org/p/chb/bcchwp/57.html){:target="_blank"}" (Central Bank of Chile Working Paper 57, 1999), on what the central bank did and which of it worked. Mauricio Larraín, "[How the 1981-83 Chilean banking crisis was handled](https://ideas.repec.org/p/wbk/wbrwps/300.html){:target="_blank"}" (World Bank, 1989), on how the losses were shared out.

{% include ft-charts-script.html %}
