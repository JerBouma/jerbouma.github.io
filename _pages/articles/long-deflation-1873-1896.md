---
title: "The Long Depression of 1873 to 1896: Deflation With Growth"
date: 2031-02-11 15:00:00 +0100
last_modified_at: 2031-02-11
permalink: /articles/long-deflation-1873-1896
excerpt: "British consumer prices were 23.5% lower in 1896 than in 1873, and real GDP was 49.2% higher. Pay kept its level in pounds, so the fall in prices went to wage earners and came out of profits."
description: "The Long Depression of 1873 to 1896 in data: British consumer prices fell 23.5% and wholesale prices 45.1%, while real GDP grew 49.2% and real wages 40.0%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For 23 years prices fell in Britain and America, and businessmen called it a depression. Output kept growing through most of those years, and so did the pay of anyone with work."
key_points:
  - "British consumer prices were 23.5% lower in 1896 than in 1873 and wholesale prices 45.1% lower, after falling in 15 of the 23 years."
  - "Real GDP grew 49.2% over those years, 1.8% a year against 2.6% in the 23 years before, and the real wage rose 40.0% because earnings per head in pounds ended 7.2% higher."
  - "Unemployment among trade union members averaged 5.2%, against 4.2% between 1851 and 1873, and the share of labour in income went from 61.9% to 68.4%, so profits paid for the fall."
cover:
  image: /assets/images/articles/long-deflation-1873-1896/cover.jpg
  alt: "A painting of a labourer standing by a hedge on a country road with his tools at his feet, looking into the distance, while his wife and two children rest on the verge beside their bundles."
  credit: "Hard Times, Hubert von Herkomer (1885), Manchester Art Gallery, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hubert_von_Herkomer_-_Hard_Times.JPG"
  position: "35% 50%"
  creator: "Hubert von Herkomer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1896 British consumer prices were 23.5% lower than in 1873. They had fallen in 15 of the 23 years in between, and wholesale prices, which follow the goods that are traded in bulk, had lost 45.1%. Contemporaries called those years the Great Depression, until the 1930s took the name.

Was it a depression? For prices it was, and the output figures say otherwise. British real GDP grew 49.2% between 1873 and 1896, which is 1.8% a year against 2.6% in the 23 years before, and American real GDP grew 3.9% a year. That matters because a fall in prices is usually read as a sign of a shrinking economy, and here it went together with two decades of growth. Who gained and who lost depended on whether your income was fixed in pounds. I use the Bank of England's millennium dataset for Britain from 1850 to 1913, the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the United States and for the comparison with Japan from 1995 to 2012, and Robert Shiller's price index for the United States from 1871.

## Prices Fell in 15 of 23 Years

The year 1873 is remembered for its panics, in Vienna in May and in New York in September. It was also the year in which the price level turned. The German Empire was moving its new currency onto gold, the United States left the silver dollar out of its [Coinage Act of 12 February 1873](https://www.govinfo.gov/link/statute/17/424){:target="_blank"}, and over the next years most of Europe followed. Prices in both countries with their level of 1873 at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="1913-12-31")

millennium = economics.get_millennium_of_macroeconomic_data(
    series=["Consumer price index", "Wholesale/producer price index"]
)
millennium.index = millennium.index.astype(str)

# British consumer and wholesale prices with 1873 = 100
united_kingdom = millennium / millennium.loc["1873"] * 100

change_1873_to_1896 = united_kingdom.loc["1896"] / 100 - 1
yearly_change = millennium["Consumer price index"].pct_change().loc["1874":"1896"]
years_of_falling_prices = (yearly_change < 0).sum()
first_year_above_1873 = united_kingdom["Consumer price index"].loc["1874":].gt(100)

# two American price indices with 1873 = 100
inflation = economics.get_inflation_rate(period="yearly")["United States"]
inflation.index = inflation.index.astype(str)
consumer_prices = (1 + inflation).cumprod()

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller_index = shiller["Consumer Price Index"].groupby(shiller.index.str[:4]).mean()

united_states = pd.DataFrame({"Consumer prices": consumer_prices, "Shiller's index": shiller_index})
united_states = united_states / united_states.loc["1873"] * 100

data = united_kingdom.loc["1860":"1900"].join(united_states.loc["1860":"1900"])
```
{% endcapture %}
{% include ft-chart.html id="ld-prices" src="/assets/data/article-charts.json" label="Consumer and wholesale prices in the United Kingdom and two price indices for the United States, yearly, 1860 to 1900, with 1873 at 100" code=code_prices mcp="What were the consumer price index and the wholesale price index of the United Kingdom in each year from 1860 to 1900 according to the Bank of England's millennium of macroeconomic data, rebased to 100 in 1873?" %}

**British consumer prices were 23.5% lower in 1896 than in 1873, and wholesale prices 45.1% lower.** No single year did much of it. The largest fall of consumer prices in one year was 4.5%, in 1874, and over the whole period it comes to 1.2% a year. What made it unusual was its length. Consumer prices did not pass their level of 1873 again until 1915.

Wholesale prices fell about twice as far, and that gap says where the fall came from. Wheat, cotton, iron and sugar crossed oceans and were sold on exchanges, and each of them got much cheaper to make and to ship. A consumer price index also holds rent, coal delivered to the door and the baker's wage, which did not. The American tab shows the same gap between two indices. Consumer prices in the Global Macro Database were 29.9% lower in 1896 than in 1873, and Shiller's index, which follows wholesale prices before 1913, was 49.0% lower.

## Output Grew 49.2% While Prices Fell

In August 1885 the British government [announced a Royal Commission](https://api.parliament.uk/historic-hansard/lords/1885/aug/10/royal-commission-on-the-depression-of){:target="_blank"} to inquire into the depression of trade and industry, and its final report is dated 1886. Its witnesses were manufacturers and merchants, and they described falling prices and thin margins. The estimates of what the country produced tell a different story, here with the same base year:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="1913-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
british_gdp = millennium[
    "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
]

# American real GDP is GDP in dollars divided by the GDP deflator
gdp = economics.get_gross_domestic_product()["United States"]
deflator = economics.get_gross_domestic_product_deflator()["United States"]

real_gdp = pd.DataFrame({"United Kingdom": british_gdp, "United States": gdp / deflator}).astype(float)
real_gdp.index = real_gdp.index.astype(str)
data = (real_gdp / real_gdp.loc["1873"] * 100).loc["1860":"1900"]

per_person = economics.get_real_gross_domestic_product_per_capita()[["United Kingdom", "United States"]]
per_person.index = per_person.index.astype(str)


def growth_a_year(frame: pd.DataFrame, start: str, end: str) -> pd.Series:
    return (frame.loc[end] / frame.loc[start]) ** (1 / (int(end) - int(start))) - 1


periods = [("1850", "1873"), ("1873", "1896"), ("1896", "1913")]
growth = pd.DataFrame({f"{start} to {end}": growth_a_year(real_gdp, start, end) for start, end in periods})
growth_per_person = pd.DataFrame(
    {f"{start} to {end}": growth_a_year(per_person, start, end) for start, end in periods}
)

change_1873_to_1896 = data.loc["1896"] / 100 - 1
years_of_falling_output = (real_gdp["United Kingdom"].pct_change().loc["1874":"1896"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="ld-output" src="/assets/data/article-charts.json" label="Real GDP of the United Kingdom and the United States, yearly, 1860 to 1900, with 1873 at 100, and average growth a year in three periods between 1850 and 1913" code=code_output mcp="What was the real GDP of the United Kingdom at market prices in each year from 1860 to 1900 according to the Bank of England's millennium of macroeconomic data, rebased to 100 in 1873?" %}

**British real GDP was 49.2% higher in 1896 than in 1873, and American real GDP was 2.4 times its level of 1873.** British output fell in six of the 23 years, never by more than 2.6% in one year. A depression in the sense of the 1930s, with output far below its old level for years, is not in these figures.

For Britain they do show a slowdown. The second tab gives the growth a year in three periods: 2.6% between 1850 and 1873, 1.8% between 1873 and 1896 and 1.9% between 1896 and 1913. Growth dropped when prices started to fall, and it hardly improved when they rose again after 1896. In the United States it went from 4.5% to 3.9% and then to 3.4%, and per person it was 1.7% a year before and during the deflation. My reading is that Britain slowed down for reasons of its own, with America and Germany catching up in steel and machinery, and that the price level had little to do with it. The data shows that the two came together in one country and not in the other, which is not enough to settle the cause.

## Labour's Share Rose From 61.9% to 68.4%

If output kept growing, why did the people who lived through it speak of a depression? Because the ones who wrote the reports sold goods, and what they sold lost a quarter to half of its price while what they paid in wages did not. The economist Alfred Marshall told the Gold and Silver Commission in January 1888 that he had read nearly all the evidence given to the earlier commission and found in it ["a depression of prices, a depression of interest, and a depression of profits"](https://archive.org/details/in.ernet.dli.2015.191362){:target="_blank"}, and no reason to believe in a depression of anything else. Earnings per head, consumer prices and the real wage in Britain:

{% capture code_wages %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="1913-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

pay = millennium[["Earnings per head", "Consumer price index", "Real consumption wages"]].astype(float)
data = (pay / pay.loc["1873"] * 100).loc["1860":"1900"]

labour_share = millennium["Labour share, whole economy excluding rents"].loc["1860":"1900"]
unemployment = millennium["Unemployment rate"].astype(float)

change_1873_to_1896 = data.loc["1896"] / 100 - 1
lowest_earnings = data["Earnings per head"].loc["1873":"1896"].min() / 100 - 1
unemployment_1851_to_1873 = unemployment.loc["1851":"1873"].mean()
unemployment_1874_to_1896 = unemployment.loc["1874":"1896"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ld-wages" src="/assets/data/article-charts.json" label="Earnings per head, consumer prices and the real consumption wage in the United Kingdom, yearly, 1860 to 1900, with 1873 at 100, the share of labour in income and the unemployment rate" code=code_wages mcp="What were earnings per head, the consumer price index, real consumption wages, the labour share and the unemployment rate of the United Kingdom in each year from 1860 to 1900 according to the Bank of England's millennium of macroeconomic data?" %}

**Earnings per head in pounds were 7.2% higher in 1896 than in 1873, and with prices 23.5% lower the real wage rose 40.0%.** Money wages gave way a little and then held. At their lowest, in 1879, earnings were 4.0% below the level of 1873, and from 1889 they were above it. An employer could not cut pay by a quarter over 20 years, and the market did cut his prices by that much.

The difference came out of profits. On the second tab the share of labour in income goes from 61.9% in 1873 to 68.4% in 1896, with a high of 71.2% in 1893. For anyone with a job these were good decades, with a gain in the real wage of 1.5% a year against 0.6% between 1850 and 1873. A rise of that size was rare enough in English history that the earlier one I wrote about needed [the Black Death to raise real wages](/articles/black-death-economic-effects).

A note of caution is due here. The real wage counts people in work, and work was less certain. Unemployment among trade union members averaged 5.2% between 1874 and 1896, against 4.2% between 1851 and 1873, and it reached 7.8% in 1879.

## Money Grew 1.4% a Year and Output 1.8%

The price of everything produced is the amount of money spent divided by the amount of goods, so a price level can fall because money grows slowly or because goods grow fast. Broad money, which is notes and coin plus bank deposits, next to GDP in pounds and real GDP:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="1913-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

columns = {
    "Broad Money": "Broad money",
    "Nominal UK GDP at market prices": "GDP in pounds",
    "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders": "Real GDP",
}
money = millennium[list(columns)].rename(columns=columns).astype(float)
data = (money / money.loc["1873"] * 100).loc["1860":"1900"]

rates = millennium[
    ["Consols / long-term government bond yields", "Bank Rate (%, calendar year average)"]
].loc["1860":"1900"]


def growth_a_year(start: str, end: str):
    return (money.loc[end] / money.loc[start]) ** (1 / (int(end) - int(start))) - 1


growth_1850_to_1873 = growth_a_year("1850", "1873")
growth_1873_to_1896 = growth_a_year("1873", "1896")
growth_1896_to_1913 = growth_a_year("1896", "1913")
average_consol_yield = rates["Consols / long-term government bond yields"].loc["1874":"1896"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ld-money" src="/assets/data/article-charts.json" label="Broad money, GDP in pounds and real GDP of the United Kingdom, yearly, 1860 to 1900, with 1873 at 100, and the consol yield next to Bank Rate" code=code_money mcp="What were broad money, nominal GDP, real GDP, the consol yield and Bank Rate of the United Kingdom in each year from 1860 to 1900 according to the Bank of England's millennium of macroeconomic data?" %}

**Broad money grew 1.4% a year between 1873 and 1896, against 3.9% a year in the 23 years before, while output grew 1.8%.** People also held a little more money against their income each year, which took another 0.4% off. What was left is the growth of GDP in pounds, 0.9% a year, and with output growing twice as fast the price of that output fell 0.8% a year.

Both explanations that economists have given for these years are in that sum. Gold was the base of the money supply, more countries wanted it after 1873 and for two decades little new gold was found, which kept money growth low. At the same time steamships, railways and cheap steel made goods cheaper to produce and to move, which kept output growth up. Bordo, Landon-Lane and Redish separate the two for the years from 1880 and conclude that both were at work and that the shortage of money did little harm to output, which makes the deflation in their words primarily a good one. The British figures fit that: money growth fell by more than half, and output growth lost a third.

Lenders did well out of it. The yield on consols, the government's perpetual bonds, went from 3.26% in 1873 to 2.30% in 1896 and averaged 2.84% in between. With prices falling 1.2% a year the holder earned about 4% a year in goods. Whoever owed money paid that. In the United States, where farmers had mortgages and sold wheat and cotton, this became the main political question, and William Jennings Bryan ran for president in 1896 against the gold standard. The deflation ended in that year without a change of policy. Gold had been found on the Witwatersrand in South Africa in 1886, and the world's gold output in 1899 was [more than twice that of 1891](https://www66.statcan.gc.ca/eng/1939/193904100338_p.%20338.pdf){:target="_blank"}. British broad money grew 1.9% a year between 1896 and 1913, and consumer prices rose 17.6%.

## Then and Now: Japan's Prices Fell 4.0% in 14 Years

A century later another large economy went through years of falling prices. Japanese consumer prices were highest in 1998 and lowest in 2012, the year before the Bank of Japan [set itself an inflation target of 2%](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2013/k130122b.pdf){:target="_blank"} on 22 January 2013. Both countries, counted in years from the year prices were highest:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="2012-12-31")

inflation = economics.get_inflation_rate(period="yearly")
per_person = economics.get_real_gross_domestic_product_per_capita()
gdp = economics.get_gross_domestic_product()
debt = economics.get_government_debt_to_gdp_ratio()
price_level = (1 + inflation).cumprod()
for frame in (price_level, per_person, gdp, debt):
    frame.index = frame.index.astype(str)


def both(frame: pd.DataFrame, rebase: bool = True) -> pd.DataFrame:
    """The United Kingdom from 1870 to 1896 and Japan from 1995 to 2012, by years from 1873 and 1998."""
    windows = {}
    for country, year, last in [("United Kingdom", 1873, 23), ("Japan", 1998, 14)]:
        window = frame[country].astype(float).loc[str(year - 3) : str(year + last)]
        if rebase:
            window = window / frame[country].loc[str(year)] * 100
        windows[f"{country} from {year}"] = window.set_axis(range(-3, last + 1))
    return pd.DataFrame(windows)


prices = both(price_level)
output = both(per_person)
gdp_in_money = both(gdp)
debt_to_gdp = both(debt, rebase=False)

change_after_14_years = prices.loc[14] / 100 - 1
japanese_years_of_falling_prices = (inflation["Japan"].loc["1999":"2012"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="ld-japan" src="/assets/data/article-charts.json" label="Consumer prices, real GDP per person, GDP in own currency and government debt as a share of GDP in the United Kingdom from 1873 and in Japan from 1998, by years from the highest price level" code=code_then_now mcp="What were the yearly inflation rate, real GDP per capita, gross domestic product and government debt to GDP ratio of Japan in each year from 1995 to 2012 and of the United Kingdom from 1870 to 1896 according to the Global Macro Database?" %}

**Japanese consumer prices were 4.0% lower in 2012 than in 1998, after falling in 11 of the 14 years, where British prices had lost 20.3% in the first 14 years after 1873.** By that measure Japan's deflation was the mild one of the two. Output per person looks much the same in both. It was 9.1% higher in Japan after 14 years and 6.4% higher in Britain, and 17.4% higher in Britain after 23.

Where the two differ is GDP in money. British GDP in pounds was back at its level of 1873 after 14 years and 23.1% above it in 1896, because the population grew 1.1% a year. Japan's population hardly changed, and its GDP in yen was 7.0% lower in 2012 than in 1998. Debts are measured against that figure. British government debt went from 56.6% of GDP in 1873 to 40.7% in 1896, with a budget that was close to balance, and Japan's went from 101.6% to 197.1%.

In both countries a slow fall in prices went together with growing output per person, so Japan confirms that part of the Victorian record. For a professional the series to watch in such years are money wages, because prices that fall under fixed wages move income from profits to labour, the long bond yield next to the change in prices, because that sum is what a lender earns and a borrower pays, and GDP in money next to the debt. Both falls were slow, 1.2% a year at most, and neither came with a wave of bank failures, so they say little about a fast fall in prices. The British finding also leans on estimates of output made a century afterwards, and the unemployment figures cover union members only, so the cost to those out of work is the part of these 23 years that the data measures worst.


### Data and method

**Source:** British prices, earnings, real wages, real and nominal GDP, broad money, the labour share, unemployment, the consol yield and Bank Rate are from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1), yearly from 1850 to 1913. American consumer price inflation, GDP, the GDP deflator and real GDP per person, and the Japanese and British series of the comparison, are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The second American price index is from Robert Shiller's [online data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from 1871.

**How the series is built:** the Bank of England joins the work of economic historians to the official statistics. Its consumer price index for these years is a cost of living index for working households, and the unemployment rate before 1913 comes from the records of trade unions. Shiller's index before 1913 is the wholesale price index of Warren and Pearson. The Global Macro Database joins historical reconstructions to official figures in the same way.

**What I did to it:** I set every level to 100 in 1873. American real GDP is GDP in dollars divided by the deflator. The American consumer price level is built from the yearly inflation rates, and Shiller's index is averaged by calendar year. Growth a year is the compound rate between the first and the last year of a period. The yearly change in how much money people held against their income is the growth of GDP in pounds minus the growth of broad money. For the comparison I counted the years from 1873 and from 1998, the years with the highest consumer price level, to 1896 and to 2012.

**Limits:** yearly figures hide the panics and the months in which prices fell fastest. Every output figure before 1900 is an estimate, and the British and American real GDP series are built by different methods. The British consumer price change over the 23 years is 23.5% in the Bank of England's index and 23.4% in the Global Macro Database, which I use only for the comparison with Japan. The dates and events around the series are not in the datasets: the Coinage Act and the Royal Commission are from the linked statute and Hansard, Marshall's words from his Official Papers (Macmillan, 1926, question 9824), the gold output from the Canada Year Book of 1939, which takes it from the Director of the United States Mint, and the year of the Witwatersrand discovery from [South African History Online](https://www.sahistory.org.za/article/discovery-gold-1884){:target="_blank"}.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bordo, John Landon-Lane and Angela Redish, "[Good versus Bad Deflation: Lessons from the Gold Standard Era](https://www.nber.org/papers/w10329){:target="_blank"}" (NBER Working Paper 10329, 2004), which separates the effects of money and of supply on prices and output in the United States, Britain and Germany. Michael Bordo and Andrew Filardo, "[Deflation in a historical perspective](https://www.bis.org/publ/work186.htm){:target="_blank"}" (BIS Working Papers 186, 2005), for two centuries of deflations sorted into good, bad and ugly. Andrew Atkeson and Patrick Kehoe, "[Deflation and Depression: Is There an Empirical Link?](https://www.aeaweb.org/articles?id=10.1257/0002828041301588){:target="_blank"}" (American Economic Review, 2004), which tests the link across 17 countries and more than 100 years.

{% include ft-charts-script.html %}
