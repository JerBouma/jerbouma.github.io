---
title: "The 1978 Dutch Housing Crash: Prices Halved After Inflation"
seo_title: "The Dutch House Price Crash of 1978 and Its 20-Year Recovery"
date: 2037-05-19 15:00:00 +0200
last_modified_at: 2037-05-19
permalink: /articles/dutch-house-price-crash-1978
excerpt: "Dutch house prices more than doubled in the three years to 1978. Then they fell by a third in money and by half after inflation, and took twenty years to get back."
description: "The Dutch house price crash of 1978 in data: how cheap money fed the boom, why rising interest rates ended it, and why prices took 20 years to recover after inflation."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the late 1970s buying a house in the Netherlands looked like the safest bet a family could make. For those who bought at the top, it became a debt they carried for years."
cover:
  image: /assets/images/articles/dutch-house-price-crash-1978/cover.jpg
  alt: "Black and white photo of new brick homes with rounded gables next to the tower of the Zuiderkerk in Amsterdam in February 1978, with snow on the ground and two parked cars in front."
  credit: "New homes by the Zuiderkerk in Amsterdam, 14 February 1978, Rob C. Croes for Anefo, Nationaal Archief, CC0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Nieuwbouw_bij_Zuiderkerk_in_Amsterdam,_Bestanddeelnr_929-5714.jpg"
  position: "50% 65%"
  creator: "Rob C. Croes (Anefo)"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 1978 the average Dutch home sold for about 200,000 guilders.[^cbs] Prices had gone up year after year, and in the twelve months to the spring of 1977 they rose by almost half, the fastest rise in the OECD's data from 1970 to 2025. To many families a house looked like the one thing inflation could not take away. In the second half of 1978 prices stopped rising, and then they began to fall.

How deep did the fall go, and why did it take so long to undo? In money, prices fell by about a third in four years. After inflation they fell by half, and it took twenty years before they were back at the 1978 level. It shows what happens to a housing market that was priced for high inflation and cheap money when inflation comes down and interest rates go up at the same time. I follow it in the OECD's quarterly house prices for the Netherlands, the Dutch long-term interest rate and inflation, 1970 to 2025.

## A Boom Fed by Inflation

The 1970s were the decade of inflation in the Netherlands, as in most of Europe. After the oil crisis of 1973, when the Arab oil embargo quadrupled the price of oil, consumer prices rose by close to 10% a year. Wages were indexed to prices, so incomes kept up, and money in a savings account lost value every year. For a family with a steady income, a house with a mortgage was the obvious way out: the debt shrank with inflation while the house kept its value. Next to that, mortgage interest could be deducted from taxable income, which made borrowing cheaper still.

From the middle of the decade prices started to run:

{% capture code_boom %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

real = economics.get_house_prices(countries="Netherlands", quarterly=True, inflation_adjusted=True)["Netherlands"]
nominal = economics.get_house_prices(countries="Netherlands", quarterly=True)["Netherlands"]
real.index = real.index.astype(str)
nominal.index = nominal.index.astype(str)
houses = real.loc["1970Q1":"1990Q4"]

real_rise = real.loc["1978Q2"] / real.loc["1975Q1"] - 1
rise_in_money = nominal.loc["1978Q2"] / nominal.loc["1975Q1"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nhc-boom" src="/assets/data/article-charts.json" label="Dutch house prices after inflation, quarterly index with 2015 = 100, 1970 to 1990" code=code_boom mcp="What were Dutch house prices adjusted for inflation in each quarter from 1970 to 1990 according to the OECD?" %}

**In money, Dutch house prices more than doubled in the three years to the spring of 1978, and after inflation they still rose by about 70%.**

A rise like that is hard to explain by more people needing a home. After inflation, prices had hardly moved in the first half of the decade, and then they took off within a few years. My reading is that buyers came to expect the rise to continue, and that every year it did made the next buyer more willing to pay. The data shows the timing, not what was in people's heads.

## Cheap Money Became Expensive

What made a house such a good deal in the mid-1970s was that borrowing cost almost nothing once inflation was taken into account. That changed within a few years:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1990-12-31")

rate = economics.get_long_term_interest_rate(countries="Netherlands", period="yearly", rounding=4)["Netherlands"]
inflation = economics.get_inflation_rate(countries="Netherlands", period="yearly")["Netherlands"]

rates = pd.DataFrame({"10-year government bond yield": rate, "Inflation": inflation})
rates.index = rates.index.astype(str)
real_rate = rates["10-year government bond yield"] - rates["Inflation"]

monthly = economics.get_long_term_interest_rate(countries="Netherlands", period="monthly", rounding=4)["Netherlands"]
highest_yield = monthly.loc["1975":"1990"].idxmax()
```
{% endcapture %}
{% include ft-chart.html id="nhc-rates" src="/assets/data/article-charts.json" label="Dutch 10-year government bond yield and inflation, yearly, 1970 to 1990" code=code_rates mcp="What were the long-term interest rate and the inflation rate of the Netherlands in each year from 1970 to 1990?" %}

**In 1975 inflation was above the yield on Dutch government bonds. By 1978 it had fallen to about 4%, while the yield stayed near 8%.**

The gap between the two lines is roughly what a loan really cost after inflation, and it went from below zero to several percentage points in three years. The second oil crisis of 1979, when the revolution in Iran cut its oil exports, then pushed interest rates up across the world. The Dutch guilder was tied closely to the German D-mark, so Dutch rates followed. The bond yield reached about 12% in the autumn of 1981, and mortgage rates went up with it. A family that had stretched to buy in 1978 faced a far higher payment once its fixed rate ran out, just as the recession of the early 1980s set in. The price fall was the result of the oil crisis and rising mortgage rates, as Statistics Netherlands put it later.[^cbs]

## Half the Value Gone, Twenty Years to Get It Back

House prices began to slip in the second half of 1978, and from 1980 the fall picked up speed. In money it was over in 1982, but after inflation it went on for years:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

nominal = economics.get_house_prices(countries="Netherlands", quarterly=True)["Netherlands"]
real = economics.get_house_prices(countries="Netherlands", quarterly=True, inflation_adjusted=True)["Netherlands"]

houses = pd.DataFrame({"In money": nominal, "After inflation": real})
houses.index = houses.index.astype(str)
from_peak = houses / houses.loc["1978Q2"] * 100

low_in_money = from_peak.loc["1978Q2":"1990Q4", "In money"].min()
low_after_inflation = from_peak.loc["1978Q2":"1990Q4", "After inflation"].min()
end_2025 = from_peak.loc["2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="nhc-fall" src="/assets/data/article-charts.json" label="Dutch house prices in money and after inflation, second quarter of 1978 = 100, 1976 to 2000 and 1976 to 2025" code=code_fall mcp="What were Dutch house prices in each quarter from 1976 to 2025 according to the OECD, both nominal and adjusted for inflation?" %}

**In money, prices fell by about a third by 1982, and after inflation by half by 1985.**

After 1982 prices in money hardly moved for four years, while consumer prices kept rising, so the value of a house after inflation kept falling. For the people who had bought near the top, the fall in money was what counted. Those who had borrowed close to the full price soon owed more than their home was worth, and with unemployment rising, more and more owners could not keep up their payments. In 1982 the housing economist Hugo Priemus wrote that the number of forced sales was growing, and that in the year before about 100 construction firms had gone bankrupt every month.[^priemus] The remedies being discussed, such as longer terms and adding unpaid interest to the debt, he called stopgaps. Looking back, economists at De Nederlandsche Bank found that the losses on mortgages from those years fell mostly on households that had bought around 1978. Earlier buyers had built up a cushion in the boom.[^dnb]

The recovery was slow. In money, prices only got back above the 1978 peak in 1993. After inflation it took until the autumn of 1998, twenty years after the peak. From there the long rise of the following decades took over, and in the last quarter of 2025 Dutch house prices after inflation were about twice as high as at the peak of 1978.

## Then and Now: After 2008 the Rates Fell Instead

The Netherlands had a second large fall in house prices after the financial crisis of 2008. Prices after inflation peaked at the end of 2007 and fell until early 2014, through a recession, government spending cuts and stricter rules on how much people could borrow. Counted from each peak, the later fall was smaller and the recovery far faster:

{% capture code_2008 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")

real = economics.get_house_prices(countries="Netherlands", quarterly=True, inflation_adjusted=True)["Netherlands"]
yields = economics.get_long_term_interest_rate(countries="Netherlands", period="quarterly", rounding=4)["Netherlands"]
real.index = real.index.astype(str)
yields.index = yields.index.astype(str)


def from_peak(series: pd.Series, peak: str, length: int = 72, rebase: bool = True) -> pd.Series:
    """The series from the quarter of the peak, by quarters from the peak."""
    start = list(series.index).index(peak)
    window = series.iloc[start : start + length + 1]
    if rebase:
        window = window / series.loc[peak] * 100
    return pd.Series(window.values)


houses = pd.DataFrame({"From 1978Q2": from_peak(real, "1978Q2"), "From 2007Q4": from_peak(real, "2007Q4")})
bond_yields = pd.DataFrame(
    {"From 1978Q2": from_peak(yields, "1978Q2", rebase=False), "From 2007Q4": from_peak(yields, "2007Q4", rebase=False)}
)
```
{% endcapture %}
{% include ft-chart.html id="nhc-2008" src="/assets/data/article-charts.json" label="Dutch house prices after inflation and the 10-year bond yield by quarters from the peaks of 1978 and 2007, 72 quarters" code=code_2008 mcp="What were Dutch house prices adjusted for inflation according to the OECD and the Dutch long-term interest rate in each quarter from 1978 to 1996 and from 2007 to 2025?" %}

**After 2007 prices after inflation fell by about a quarter and were back at their peak in 2020, after twelve and a half years instead of twenty.**

The difference lies largely in what interest rates did. After 1978 the bond yield went up, to above 10% within two years, and it stayed high until the mid-1980s. After 2007 it went the other way and fell below zero in 2019, so year after year a household could borrow more against the same income. When rates rose again in 2022, prices after inflation fell by more than a tenth, and by the end of 2025 they were back at their old high. That interest rates explain most of the gap between the two recoveries is my reading of the timing, not something the data proves. For anyone who follows a housing market, the series I would watch are the long-term interest rate after inflation, house prices against incomes, and how many buyers stretch to the largest loan they can get.

[^cbs]: [Statistics Netherlands (CBS), De ontwikkeling van de huizenprijzen, in Achtergrond bij de huizenprijsstijgingen vanaf 2013, 11 March 2022](https://www.cbs.nl/nl-nl/longread/de-nederlandse-economie/2022/achtergrond-bij-de-huizenprijsstijgingen-vanaf-2013/2-de-ontwikkeling-van-de-huizenprijzen){:target="_blank"}
[^priemus]: [H. Priemus, Economische crisis en volkshuisvesting, ESB, 17 March 1982](https://esb.nu/economische-crisis-en-volkshuisvesting/){:target="_blank"}
[^dnb]: [J. Kakes and D. van der Wal, Hypotheekverliezen tijdens crisis deze eeuw lager dan in jaren tachtig, ESB, 18 June 2019](https://esb.nu/hypotheekverliezen-tijdens-crisis-deze-eeuw-lager-dan-in-jaren-tachtig/){:target="_blank"}

### Data and method

**Source:** quarterly Dutch house prices, in money and deflated by consumer prices, are the OECD's analytical house price indicators, 1970 to 2025. The long-term interest rate, the yield on 10-year Dutch government bonds, is from the OECD and the Global Macro Database, and yearly inflation from the Global Macro Database. The average sale price of 1978 is from Statistics Netherlands, the forced sales and construction bankruptcies of the early 1980s from Priemus (1982), and the losses on mortgages from Kakes and Van der Wal (2019), as in the notes.

**How the series is built:** the OECD index of Dutch house prices has 2015 at 100, and the real index divides it by the deflator of household consumption. The long-term rate is a government bond yield, not a mortgage rate: Dutch mortgage rates were higher, but moved with it.

**What I did to it:** for the fall I set both house price indices to 100 in the second quarter of 1978, the peak. For the comparison with 2008 I set the real index to 100 in each peak quarter, the second quarter of 1978 and the fourth quarter of 2007, and counted 72 quarters from there, the length to the end of 2025. The bond yields in that comparison are quarterly averages. The real interest rate in the text is the yearly bond yield minus yearly inflation. Real prices were 46.8 in the first quarter of 1975, 80.3 at the peak and 40.2 at the low in the first quarter of 1985. In money they were 33% below the peak in the second quarter of 1982.

**Limits:** a national index hides differences between regions and between new and existing homes. It measures prices, not how many homes changed hands, and the losses of households depend on what they paid and borrowed, which the index does not show. That expectations drove the boom and that falling rates sped up the recovery after 2008 is my reading of the timing, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** J. Kakes and D. van der Wal, "[Hypotheekverliezen tijdens crisis deze eeuw lager dan in jaren tachtig](https://esb.nu/hypotheekverliezen-tijdens-crisis-deze-eeuw-lager-dan-in-jaren-tachtig/){:target="_blank"}" (ESB, 2019), on why the mortgage losses of the 1980s were larger than those after 2008. For a British boom and bust a decade later, see [the Lawson boom](/articles/lawson-boom-and-bust), and for the link between rates and prices across countries, [interest rates and house prices](/articles/interest-rates-house-prices).

{% include ft-charts-script.html %}
