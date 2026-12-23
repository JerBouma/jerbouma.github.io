---
title: "The Long Depression of 1873 to 1896: Deflation With Growth"
date: 2033-06-21 15:00:00 +0200
last_modified_at: 2031-02-11
permalink: /articles/long-deflation-1873-1896
excerpt: "For more than twenty years after 1873 prices fell in Britain and America, and businessmen spoke of a depression. Output and pay tell a different story."
description: "The Long Depression of 1873 to 1896 in data: British consumer prices fell 23.5% and wholesale prices 45.1%, while real GDP grew 49.2% and real wages 40.0%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1873 panics shook Vienna and New York, and prices began a slow slide that would last a generation. Business owners called it a depression. The people who earned a wage saw those years rather differently."
cover:
  image: /assets/images/articles/long-deflation-1873-1896/cover.jpg
  alt: "A painting of a labourer standing by a hedge on a country road with his tools at his feet, looking into the distance, while his wife and two children rest on the verge beside their bundles."
  credit: "Hard Times, Hubert von Herkomer (1885), Manchester Art Gallery, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Hubert_von_Herkomer_-_Hard_Times.JPG"
  position: "35% 50%"
  creator: "Hubert von Herkomer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In May 1873 the stock exchange in Vienna crashed, and in September panic broke out on Wall Street in New York. The year is remembered for those two panics. Something slower started at the same time: the price of almost everything began to fall, in Britain and in America, and it kept falling for more than twenty years. The people who sold goods in those years called it the Great Depression, a name that stuck until the 1930s took it over. Was it one? That depends rather on whose income you look at.

## Gold Became the Rule and Prices Began to Slide

Until the early 1870s many countries backed their money with silver or with both silver and gold. That changed within a few years. The new German Empire moved its currency onto gold, the United States left the silver dollar out of its Coinage Act of 1873, and most of Europe followed.[^coinage] More countries now wanted the same metal for their money, while the amount of it in the world grew slowly. Prices in Britain and America, with their level of 1873 at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1840-01-01", end_date="2025-12-31")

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

# the yearly change in British consumer prices, 1860 to 2025
british_inflation = economics.get_inflation_rate(period="yearly")["United Kingdom"]
british_inflation.index = british_inflation.index.astype(str)
since_1860 = british_inflation.loc["1860":"2025"]
last_year_with_a_fall = since_1860[since_1860 < -0.0001].index[-1]
change_in_2025 = since_1860.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="ld-prices" src="/assets/data/article-charts.json" label="Consumer and wholesale prices in the United Kingdom and two price indices for the United States, yearly, 1860 to 1900, with 1873 at 100, and the yearly change in British consumer prices, 1860 to 2025" code=code_prices mcp="What were the consumer price index and the wholesale price index of the United Kingdom in each year from 1860 to 1900 according to the Bank of England's millennium of macroeconomic data, rebased to 100 in 1873, and what was the yearly inflation rate of the United Kingdom in each year from 1860 to 2025?" %}

**Prices drifted down for more than twenty years, a little at a time.** No single year did much of it, and in most years the fall was small enough to go unnoticed by a shopper. What made it unusual was its length. By 1896 British consumer prices were about a quarter lower than in 1873, and they did not pass their old level again until 1915, during the First World War.

Wholesale prices, which follow goods traded in bulk, fell about twice as far, and that gap says where the fall came from. Wheat, cotton, iron and sugar crossed oceans and were sold on exchanges, and each of them got much cheaper to produce and to ship. A family's cost of living also includes rent, coal delivered to the door and the baker's wage, which did not get cheaper in the same way. American prices tell the same story.

After 1896 prices in Britain rose again. The last time they fell year after year was in the 1920s and early 1930s, when Britain first squeezed prices down to return to gold at its pre-war value and then went through the Great Depression of that decade. In 2025 British consumer prices rose 3.4%.

## Merchants Complained While the Country Grew

By the middle of the 1880s the complaints were loud enough for the government to act. In 1885 it set up a Royal Commission to inquire into the depression of trade and industry.[^commission] Its witnesses were manufacturers and merchants, and they described falling prices and thin margins. Estimates of what the country produced, made by economic historians long afterwards, with 1873 again at 100:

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

**Britain produced about half as much again in 1896 as in 1873.** Output dipped in a few years, but never by much, and there is nothing in these figures like the 1930s, when output stayed far below its old level for years. The United States grew much faster still.

Growth in Britain did slow down. It was lower in these two decades than in the two before, and it hardly picked up when prices started to rise again after 1896. My reading is that Britain slowed for reasons of its own, with America and Germany catching up in steel and machinery, and that the price level had little to do with it. Per person, the data shows the slowdown in Britain and not in America, which is not enough to settle the cause.

## Workers Gained What Employers Lost

If the country kept growing, why did the people who lived through it speak of a depression? Because the ones who gave evidence sold goods, and what they sold lost much of its price while what they paid in wages did not. The economist Alfred Marshall told a later commission, the one on gold and silver, that he had read nearly all the evidence given to the earlier commission and found in it "a depression of prices, a depression of interest, and a depression of profits". He saw no reason to believe in a depression of anything else.[^marshall] Pay, prices and the real wage in Britain:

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

**Pay in pounds hardly moved, so every fall in prices made a wage buy more.** By 1896 earnings were a little above their level of 1873, and what a wage could buy had risen by about two fifths. Employers could not cut pay as far as the market cut their prices. The difference came out of profits, and the share of income that went to labour rose from about three fifths to more than two thirds. Gains in the real wage of that size were rare in English history, and the earlier one I wrote about needed [the Black Death](/articles/black-death-economic-effects) to bring it about.

A note of caution is due here. The real wage counts people who had work, and work was less certain. Unemployment among trade union members was a little higher than in the two decades before, and it rose sharply at the end of the 1870s. Those figures only cover skilled men in a few trades, so the cost to those out of work is the part of these years the data measures worst.

## Too Little Gold for a Growing World

The price of everything a country produces is the money spent on it divided by the amount of goods, so prices can fall because money grows slowly or because goods grow fast. In these years both happened. Broad money, which is notes and coin plus bank deposits, next to GDP in pounds and real GDP:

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

**Money grew more slowly than the goods it had to pay for.** Under the gold standard the amount of money depended on the gold the banks held, and for two decades little new gold was found while more countries wanted it. British money grew less than half as fast as before 1873. At the same time steamships, railways and cheap steel kept output growing. Michael Bordo, John Landon-Lane and Angela Redish separate the two and conclude that both were at work, and that the shortage of money did little harm to output, which makes it in their words mainly a good deflation.

Lenders did well out of it. The yield on consols, the government's perpetual bonds, was low, but with prices falling the holder earned about 4% a year in what the money could buy. Whoever owed money paid for that. In the United States, where farmers had mortgages and sold wheat and cotton at falling prices, it became the main political question, and in 1896 William Jennings Bryan ran for president against the gold standard. He lost, and the deflation ended anyway, without a change of policy. Gold had been found on the Witwatersrand in South Africa in 1886,[^witwatersrand] and by 1899 the world produced more than twice as much gold as in 1891.[^gold] With more gold came more money, and prices began to rise.

## Then and Now: Japan's Quieter Deflation

A century later another large economy went through years of falling prices. Japanese consumer prices were highest in 1998, the year Japan's banking crisis came to a head, and fell slowly until 2012, the year before the Bank of Japan set itself an inflation target of 2%.[^boj] Both countries, counted in years from the year prices were highest:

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

**Japan's prices fell far less than Victorian Britain's, and still its debt grew far heavier.** After 14 years Japanese prices were about 4% lower, where British prices had lost about a fifth in the same time. Output per person rose in both, somewhat more in Japan. Where the two differ is the size of the economy in money. Britain's population grew, so after a fall in the early years its GDP in pounds recovered and then climbed well above where it began, while Japan's population hardly changed and its GDP in yen shrank. Debts are paid out of that figure. Over the whole period to 1896 British government debt fell against GDP, with a budget close to balance. Japan's almost doubled in 14 years.

Japan confirms one part of the Victorian record, since in both countries a slow fall in prices went together with rising output per person. Deflation also moved income, from profits to wages fixed in pounds or yen and from borrowers to lenders. Neither fall was fast, and neither came with a wave of bank failures, so they say little about a fast fall in prices, such as the one of the early 1930s. The British figures also lean on estimates of output made a century later, so the case that those years were good ones rests partly on reconstruction.

[^coinage]: [Coinage Act of 12 February 1873, United States Statutes at Large, volume 17, page 424](https://www.govinfo.gov/link/statute/17/424){:target="_blank"}
[^commission]: [Hansard, House of Lords, Royal Commission on the Depression of Trade, 10 August 1885](https://api.parliament.uk/historic-hansard/lords/1885/aug/10/royal-commission-on-the-depression-of){:target="_blank"}
[^marshall]: [Alfred Marshall, Official Papers (Macmillan, 1926), evidence to the Gold and Silver Commission, question 9824](https://archive.org/details/in.ernet.dli.2015.191362){:target="_blank"}
[^witwatersrand]: [South African History Online, The discovery of gold](https://www.sahistory.org.za/article/discovery-gold-1884){:target="_blank"}
[^gold]: [Canada Year Book 1939, world production of gold, from the Director of the United States Mint](https://www66.statcan.gc.ca/eng/1939/193904100338_p.%20338.pdf){:target="_blank"}
[^boj]: [Bank of Japan, the price stability target of 22 January 2013](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2013/k130122b.pdf){:target="_blank"}

### Data and method

**Source:** British prices, earnings, real wages, real and nominal GDP, broad money, the labour share, unemployment, the consol yield and Bank Rate are from the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1), yearly from 1850 to 1913. American consumer price inflation, GDP, the GDP deflator and real GDP per person, and the Japanese and British series of the comparison, and the yearly change in British consumer prices from 1860 to 2025, are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The second American price index is from Robert Shiller's [online data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly from 1871.

**How the series is built:** the Bank of England joins the work of economic historians to the official statistics. Its consumer price index for these years is a cost of living index for working households, and the unemployment rate before 1913 comes from the records of trade unions. Shiller's index before 1913 is the wholesale price index of Warren and Pearson. The Global Macro Database joins historical reconstructions to official figures in the same way.

**What I did to it:** I set every level to 100 in 1873. American real GDP is GDP in dollars divided by the deflator. The American consumer price level is built from the yearly inflation rates, and Shiller's index is averaged by calendar year. Growth a year is the compound rate between the first and the last year of a period. The yearly change in how much money people held against their income is the growth of GDP in pounds minus the growth of broad money. For the comparison I counted the years from 1873 and from 1998, the years with the highest consumer price level, to 1896 and to 2012.

**Limits:** yearly figures hide the panics and the months in which prices fell fastest. Every output figure before 1900 is an estimate, and the British and American real GDP series are built by different methods. The British consumer price change from 1873 to 1896 is 23.5% in the Bank of England's index and 23.4% in the Global Macro Database, which I use for the comparison with Japan and for the years after 1913. The dates and events around the series are not in the datasets; they come from the sources listed at the foot of the page.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Bordo, John Landon-Lane and Angela Redish, "[Good versus Bad Deflation: Lessons from the Gold Standard Era](https://www.nber.org/papers/w10329){:target="_blank"}" (NBER Working Paper 10329, 2004), which separates the effects of money and of supply on prices and output in the United States, Britain and Germany. Michael Bordo and Andrew Filardo, "[Deflation in a historical perspective](https://www.bis.org/publ/work186.htm){:target="_blank"}" (BIS Working Papers 186, 2005), for two centuries of deflations sorted into good, bad and ugly. Andrew Atkeson and Patrick Kehoe, "[Deflation and Depression: Is There an Empirical Link?](https://www.aeaweb.org/articles?id=10.1257/0002828041301588){:target="_blank"}" (American Economic Review, 2004), which tests the link across 17 countries and more than 100 years.

{% include ft-charts-script.html %}
