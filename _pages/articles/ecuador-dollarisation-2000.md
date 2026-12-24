---
title: "Ecuador's Dollarisation: Why Inflation Rose After the Switch"
seo_title: "Ecuador Dollarization 2000: Why It Gave Up the Sucre"
date: 2034-12-05 15:00:00 +0100
last_modified_at: 2034-12-05
permalink: /articles/ecuador-dollarisation-2000
excerpt: "In January 2000 Ecuador fixed the sucre at 25,000 to the dollar and gave up its own currency. Inflation still climbed to 108% that September, and took almost three years to fall below 10%."
description: "Ecuador's dollarization of 2000: why the country gave up the sucre for the US dollar, why inflation peaked at 108% after the switch and how long it took to fall."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1999 Ecuador lost its banks, its credit abroad and most of the value of its money within a few months. The president's answer was to stop having a currency of its own, and it cost him his job within two weeks."
cover:
  image: /assets/images/articles/ecuador-dollarisation-2000/cover.jpg
  alt: "A cobbled street of the food market in Otavalo, Ecuador, with stalls of oranges, grapes and vegetables under white awnings along arched colonial arcades, a woman in a black shawl walking in front."
  credit: "Food market in Otavalo, Ecuador, October 2012, Bbb-Commons, CC BY-SA 3.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:EC-Bbb_MarketFood01_2012.jpg"
  position: "50% 55%"
  creator: "Bbb-Commons"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On the evening of 9 January 2000 President Jamil Mahuad went on national television and announced that Ecuador would give up the sucre and use the US dollar instead. The rate was set at 25,000 sucres to the dollar. Twelve days later he was out of office, after indigenous groups, with the support of part of the army, had occupied Congress in Quito. His vice-president, Gustavo Noboa, took over and kept the dollar.[^fischer]

Why would a country give up its own money? In Ecuador's case because almost everything else had already failed: the banks had collapsed, the government had stopped paying its foreign debts, and the sucre had lost most of its value in a year. The dollar did bring inflation down, but not straight away: prices kept rising fast for almost three years after the switch. I follow the episode in the Global Macro Database and Ecuador's monthly consumer prices, 1990 to 2008, and compare it with Ecuador and Colombia after the oil crash of 2014.

## Oil, Floods and the Banks Went Down Together

Ecuador sold oil, bananas and shrimp to the world, and in the mid-1990s oil alone brought in about half of its exports.[^fischer] In late 1997 the El Niño rains flooded the coast, wrecked roads and harvests and, by the IMF's estimate, did damage of about 13% of a year's GDP.[^fischer] Then the price of oil fell, as the Asian crisis cut demand:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2001-12-31")

oil = economics.get_commodity_prices(commodity="Crude oil average")
```
{% endcapture %}
{% include ft-chart.html id="ecu-oil" src="/assets/data/article-charts.json" label="Price of crude oil, monthly, 1996 to 2001" code=code_oil mcp="Using the World Bank commodity prices, what was the monthly average price of crude oil from January 1996 to December 2001, and in which month was it lowest?" %}

**By December 1998 a barrel cost about $10, half of what it had cost in 1996 and 1997.**

With less oil money the government had less to spend and the banks had more bad loans. A large part of those loans was in dollars, so every fall of the sucre made borrowers who earned sucres poorer at once. In March 1999, with a run on the banks under way, the government closed them for a week and froze deposits. In the end 16 banks and other lenders, which held about two-thirds of the system's assets, were taken over or closed.[^pin]

In September 1999 Ecuador missed an interest payment on its Brady bonds, the bonds that had replaced its bank loans after the [Latin American debt crisis](/articles/latin-american-debt-crisis-1982). It was the first country ever to default on them.[^crs]

## The Sucre Had Slid for Years Before It Collapsed

The sucre had been losing value against the dollar for years. Prices in Ecuador rose by between a fifth and a half a year through the 1990s, so the currency slid along with them. In February 1999 the central bank gave up its band and let the sucre float, and it then fell faster than in any year since 1985:

{% capture code_sucre %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="1999-12-31")

# average sucres per US dollar in each year (from 2000 the database counts in dollars)
sucre = economics.get_exchange_rates(countries=["Ecuador"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="ecu-sucre" src="/assets/data/article-charts.json" label="Price of a US dollar in Ecuadorian sucres, yearly average, 1985 to 1999" code=code_sucre mcp="Using the Global Macro Database, what was the average exchange rate of the Ecuadorian sucre against the US dollar in each year from 1985 to 1999?" %}

**In 1998 a dollar cost about 5,400 sucres on average. The rate Mahuad fixed in January 2000 was 25,000.**

That is a loss of almost four-fifths of the sucre's value in about a year and a half. People who could swapped their sucres for dollars, which pushed the rate down further. Dollarisation was decided in a hurry. Stanley Fischer, then the second in command at the IMF, said a few months later that "the decision to dollarize was taken in desperation".[^fischer] In March 2000 Congress passed the law behind it, and in September the dollar replaced the sucre as the country's money. Sucre notes could be swapped at the central bank for a while longer.[^abc]

## Inflation Peaked After the Dollar Arrived

The aim was to stop prices rising. Inflation over twelve months is the rise in prices compared with the same month a year before, and in Ecuador it kept rising for most of 2000:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2025-12-31")

# consumer prices on the same month a year before
inflation = economics.get_inflation_rate(countries=["Ecuador"], period="monthly")

crisis = inflation.loc["1997-01":"2004-12"]
```
{% endcapture %}
{% include ft-chart.html id="ecu-inflation" src="/assets/data/article-charts.json" label="Inflation over 12 months in Ecuador, monthly, 1997 to 2004 and 1997 to 2025" code=code_inflation mcp="What was the monthly inflation rate over 12 months of Ecuador from January 1997 to December 2004, in which month did it peak, and what was it in December 2025?" %}

**Inflation peaked at 108% in September 2000, eight months after the switch.**

It took until November 2002 before inflation fell below 10%, and until 2004 before it was down to the low single digits that the United States had. After that it stayed low, and it rose only briefly when food and fuel prices jumped around the world in 2008. In December 2025 prices in Ecuador were 1.9% higher than a year before.

## Prices Kept Rising Until They Caught Up With the Dollar

The reason is that the sucre had fallen much further than prices had risen. Someone paid in dollars found Ecuador far cheaper in 1999 than a year before. Fixing the rate at 25,000 locked that in, so prices in sucres, and from September in dollars, had a lot of catching up to do. Measured in dollars, Ecuador's consumer prices did just that:

{% capture code_dollar_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2008-12-31")

prices = economics.get_consumer_price_index(countries=["Ecuador"], period="yearly")["Ecuador"]
sucre = economics.get_exchange_rates(countries=["Ecuador"], period="yearly")["Ecuador"]

# from 2000 the sucre was fixed at 25,000 to the dollar
sucre.loc[sucre.index.year >= 2000] = 25_000

# consumer prices in dollars and real GDP, 1998 = 100
in_dollars = prices / sucre
in_dollars = in_dollars / in_dollars.loc["1998"] * 100

real_gdp = economics.get_gross_domestic_product(countries=["Ecuador"], inflation_adjusted=True)["Ecuador"]
real_gdp = real_gdp / real_gdp.loc["1998"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ecu-dollar-prices" src="/assets/data/article-charts.json" label="Consumer prices of Ecuador in US dollars and real GDP, yearly, 1990 to 2008, 1998 = 100" code=code_dollar_prices mcp="Using the Global Macro Database, what were the consumer price index and the average sucre per dollar exchange rate of Ecuador in each year from 1990 to 2008, and how did real GDP change from 1998 to 2001?" %}

**In dollars Ecuador was about a third cheaper in 2000 than in 1998, and by 2002 it was back where it had been.**

So most of the inflation after the switch was a one-off catching up, and it ended once the prices of shops, rents and wages had made up for the sucre's fall. That is my reading of the timing. The data shows when prices moved, not every reason why. Next to that the government raised fuel prices in 2000, which pushed inflation up for a while.[^pin]

Output had fallen by about 5% in 1999, the year of the bank holiday. It grew again from 2000 and was above its 1998 level by 2001. The dollar helped by giving people and companies a currency they trusted again, but so did oil, which by the autumn of 2000 cost three times as much as at its low.

## Then and Now: Without a Currency, Ecuador Took the 2014 Oil Crash Harder

Having no currency of its own also has a price, and Ecuador paid it when [oil fell again in 2014](/articles/oil-price-crash-2014). Neighbouring Colombia, also an oil exporter, let its peso fall by about a third against the dollar, which made its other exports cheaper abroad. Ecuador could not do that, and the dollar itself was rising against almost every other currency at the time:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["Ecuador", "Colombia"])

# real GDP per person, 2014 = 100
per_person = per_person / per_person.loc["2014"] * 100

# the share of its dollar value the Colombian peso lost from 2014 to 2016 (yearly averages)
peso = economics.get_exchange_rates(countries=["Colombia"], period="yearly")["Colombia"]
value_lost = 1 - peso.loc["2014"] / peso.loc["2016"]
```
{% endcapture %}
{% include ft-chart.html id="ecu-then-now" src="/assets/data/article-charts.json" label="Real GDP per person of Ecuador and Colombia, yearly, 2012 to 2019 and 2012 to 2025, 2014 = 100" code=code_then_now mcp="Using the Global Macro Database, what was the real GDP per capita of Ecuador and Colombia in each year from 2012 to 2025, and how much did each change from 2014 to 2019?" %}

**By 2019 Colombia's output per person was 5% above its 2014 level, and Ecuador's about 1% below it.**

Not all of that gap comes from the currency. Ecuador was hit by an earthquake on its coast in April 2016 and its government cut spending as the oil money dried up. The gap was still there in 2025, when output per person in Ecuador was only about 2% above its 2014 level and in Colombia 13% above it. What Ecuador did keep was low inflation.

For a country that thinks about doing the same, I would watch two things next to the inflation it wants to end. The first is how far the currency has already fallen when the rate is fixed, because prices will catch up with it. The second is how much room the government has in its budget when its main export falls, since there is no central bank left to help.

[^fischer]: [Stanley Fischer, Ecuador and the IMF, address at the Hoover Institution conference on currency unions, 19 May 2000](https://www.imf.org/external/np/speeches/2000/051900.htm){:target="_blank"}
[^pin]: [IMF, Public Information Notice: IMF Concludes Article IV Consultation with Ecuador, 7 September 2000](https://www.imf.org/external/np/sec/pn/2000/pn0075.htm){:target="_blank"}
[^crs]: [Congressional Research Service, Ecuador's Brady Bond Default: Background and Implications, 1 February 2000](https://www.everycrsreport.com/reports/RL30348.html){:target="_blank"}
[^abc]: [Carlos A. DeJuana, Ecuador Accepts Dollar as Its New Currency, ABC News, 9 September 2000](https://abcnews.go.com/International/story?id=82666){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the sucre's yearly exchange rate, 1985 to 1999, the yearly consumer price index and real GDP of Ecuador, 1990 to 2008, and real GDP per person of Ecuador and Colombia, 2012 to 2025; Ecuador's national consumer price index, published by its statistics office INEC and collected by the IMF, for monthly inflation, 1997 to 2025; and the World Bank's commodity prices (the Pink Sheet) for crude oil, 1996 to 2001.

**How the series is built:** the exchange rate is the average number of sucres per US dollar over each year. Inflation is the rise in the consumer price index on the same month a year before. Oil is the World Bank's average of Brent, Dubai and West Texas Intermediate in dollars per barrel, not adjusted for inflation. Real GDP and real GDP per person are adjusted for inflation and counted in each country's own currency.

**What I did to it:** from 2000 the Global Macro Database counts Ecuador in dollars and shows an exchange rate of 1, so I ended the sucre chart in 1999 and used the conversion rate of 25,000 sucres to the dollar from 2000 on. Consumer prices in dollars are the yearly price index divided by the price of a dollar in sucres, with 1998 set to 100. I set real GDP to 100 in 1998 and real GDP per person to 100 in 2014. The fall of the Colombian peso is one minus its average rate of 2014 divided by that of 2016, both from the Global Macro Database.

**Limits:** the exchange rate and prices in dollars are yearly averages, so the months in which the sucre fell fastest are spread out over the year. The first estimates of 1999 showed output falling by 7% to 8%, and the revised national accounts in the database show a smaller fall. The events and the reasons for the high inflation after 2000 come from the sources cited, and the weight I give to each is my reading, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Luis Jácome, "[The Late 1990's Financial Crisis in Ecuador: Institutional Weaknesses, Fiscal Rigidities, and Financial Dollarization At Work](https://econpapers.repec.org/RePEc:imf:imfwpa:04/12){:target="_blank"}" (IMF Working Paper 04/12, 2004), on how weak institutions, rigid public finances and loans in dollars made the crisis worse. Stanley Fischer, "[Ecuador and the IMF](https://www.imf.org/external/np/speeches/2000/051900.htm){:target="_blank"}" (2000), the IMF's view of the switch four months after it.

{% include ft-charts-script.html %}
