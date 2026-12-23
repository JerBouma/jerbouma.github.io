---
title: "The Panic of 1819: A Depression Made of Falling Prices"
date: 2033-03-29 15:00:00 +0200
last_modified_at: 2030-11-19
permalink: /articles/panic-of-1819
excerpt: "America's first panic in peacetime ruined land buyers, merchants and banks, while the farms kept producing about as much as before."
description: "The Panic of 1819 in data: US GDP in dollars fell 34.2% between 1814 and 1820 and exports 36.5% in three years, while output per person fell 1.1% in 1819."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1819 the young United States went through its first financial panic in peacetime. It ruined land buyers, merchants and banks from Philadelphia to Kentucky."
cover:
  image: /assets/images/articles/panic-of-1819/cover.jpg
  alt: "A hand-coloured engraving of the Second Bank of the United States in Philadelphia, a marble building with eight columns and a wide flight of steps, with people walking in the street in front of it."
  credit: "United States Bank, Philadelphia, drawn by Charles Burton, engraved by Fenner, Sears and Company (1831), Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:United_States_Bank,_Philadelphia_-_drawn_by_C._Burton,_N.Y._;_engraved_%26_printed_by_Fenner,_Sears_%26_Co._LCCN2015650264.jpg"
  position: "50% 40%"
  creator: "Charles Burton"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1818 the United States had been at peace with Britain for three years. The crops it sold abroad fetched high prices, new banks opened every month and settlers in the West bought land from the government on credit, counting on the next harvests to pay for it. In July the directors of the Second Bank of the United States, the country's new national bank, ordered four of their branches to cut their loans. Within a year merchants were failing from Boston to Richmond, many banks had stopped paying out coin and the crops the country sold abroad were worth far less.[^haulman]

This was the Panic of 1819, the first financial crisis the young country went through in peacetime. What did it do to the American economy? The letters of those years describe a country in ruins, but the estimates of what it produced tell a quieter story, in which the dollars shrank far more than the harvests. That difference decides who gets hurt, because a debt is fixed in dollars. A farmer who grows as much cotton as before and sells it for half the price can no longer pay for land he bought on credit. I follow the story in the yearly series of the Global Macro Database from 1810 to 1830, and to 1928 for a comparison with the years after the First World War.

## A National Bank Built to Bring Back Coin

The Bank was two years old when it gave that order. During the War of 1812 most American banks had stopped exchanging their notes for gold and silver, and Congress created the Bank in 1816 to bring back a currency people could trust. It opened in Philadelphia early in 1817.[^fedhistory] Under its first president, William Jones, it did little to hold back the boom. It lent freely itself, and the number of banks in the country grew by more than half in two years. By the summer of 1818 the Bank had lent about sixteen times the gold and silver it held.[^rothbard]

Then the coin ran out. Notes of the Bank's branches in the West and the South were brought to the East and handed in for silver, and in the autumn the government repaid the bonds that had paid for the Louisiana Purchase, most of it to owners abroad. Langdon Cheves, who took over from Jones in 1819, kept calling in loans and sent the notes of state banks back to them for payment in coin. Within little more than a year the Bank's notes and deposits had fallen by more than half.

That is the panic as it is usually told, with the Bank as its cause. Prices in the shops had a longer story, which started with the end of the war:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1790-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation[["United States", "United Kingdom"]]

# the price level from the yearly inflation rates, with 1814 = 100
price_level = (1 + inflation).cumprod()
price_level = price_level / price_level.loc["1814"] * 100
data = price_level.loc["1810":"1830"]

# the third tab: American prices from 1810 to 2025, on a log scale
to_2025 = price_level.loc["1810":"2025", "United States"]
first_year_above_1814 = to_2025.loc["1815":].gt(100).idxmax()
times_1814_in_2025 = to_2025.loc["2025"] / 100
inflation_2025 = inflation.loc["2025", "United States"]

change_1814_to_1818 = data.loc["1818"] / 100 - 1
change_1814_to_1821 = data.loc["1821"] / 100 - 1
change_1818_to_1821 = data.loc["1821"] / data.loc["1818"] - 1
years_of_falling_prices = (inflation.loc["1815":"1821", "United States"] < 0).sum()
falling_years_1815_1899 = (inflation.loc["1815":"1899", "United States"] < 0).sum()
falling_years_1950_2025 = (inflation.loc["1950":"2025", "United States"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="p19-prices" src="/assets/data/article-charts.json" label="The consumer price level of the United States and the United Kingdom, yearly, 1810 to 1830, with 1814 at 100, the yearly change of American consumer prices, and the American price level from 1810 to 2025" code=code_prices mcp="What was the yearly inflation rate of the United States and the United Kingdom in each year from 1810 to 1830 according to the Global Macro Database, and the yearly inflation rate of the United States from 1810 to 2025?" %}

**American prices had been falling for four years when the Bank called in its loans.** The war had pushed prices up by a third in three years, and they came down in almost every year after it. Of the whole fall up to 1821, about three quarters came before the panic.

Britain went the same way, which makes it hard to blame one bank in Philadelphia for all of it. There most of the fall came after 1818, when the Bank of England was preparing to pay gold for its notes again, which it did from 1821. Both countries were returning from wartime paper money to coin at the same moment and needed the same gold and silver to do it. My reading is that the Second Bank chose the moment of the panic and that the fall in prices would have come without it. The data shows the timing and not the cause.

Prices kept drifting down for most of the century that followed, with some years up and many down, and they did not pass their level of 1814 until 1920, at the end of another great war. From the middle of the 1930s the direction was mostly up. In 2025 American consumer prices rose 2.7%, and they were about 18 times as high as in 1814.

## What America Sold Lost Half Its Price

The ruin came from what the country sold abroad. Europe had good harvests again after 1817 and bought less American grain, and business in Britain, the largest buyer of American cotton, was slowing down. The export crops traded at Charleston lost more than half their price in less than a year.[^rothbard] The money the country earned abroad shrank with them:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1810-01-01", end_date="1840-12-31")

exports = economics.get_exports()
imports = economics.get_imports()
gdp = economics.get_gross_domestic_product()

# millions of dollars of each year, and the share of GDP
data = pd.DataFrame(
    {
        "Exports": exports["United States"],
        "Imports": imports["United States"],
        "Exports to GDP": exports["United States"] / gdp["United States"],
        "Imports to GDP": imports["United States"] / gdp["United States"],
    }
)
data.index = data.index.astype(str)

change_1818_to_1821 = data.loc["1821", ["Exports", "Imports"]] / data.loc["1818", ["Exports", "Imports"]] - 1
federal_revenue_1819 = economics.get_government_revenue()["United States"].loc["1819"]
exports_above_1818 = data["Exports"].loc["1819":].gt(data["Exports"].loc["1818"]).idxmax()
data = data.loc["1810":"1830"]
```
{% endcapture %}
{% include ft-chart.html id="p19-trade" src="/assets/data/article-charts.json" label="Exports and imports of the United States, yearly, 1810 to 1830, in millions of dollars and as a share of GDP" code=code_trade mcp="What were the exports, the imports and the gross domestic product of the United States in each year from 1810 to 1830 according to the Global Macro Database?" %}

**Exports lost more than a third of their value in three years, and falling prices did much of that.** Cotton, the largest export, shows it best. In 1821 the country shipped about a third more pounds of it than in 1818 and was paid about a third less for them, although tobacco shipments did shrink.[^census] Exports were not worth more than in 1818 again until 1833. A country that lives off one or two commodities has little defence against this, as the exporters of crude found out in [the oil price crash of 2014](/articles/oil-price-crash-2014).

Next to that, imports fell even further. Since the peace of 1815 Americans had bought far more abroad than they sold, much of it British cloth on credit, and that credit ended when the price of cotton fell.

The debts that had been made at the old prices stayed. The government sold its western land on credit, with a quarter paid at purchase, and by 1819 the buyers owed the Treasury about as much as the whole federal government took in that year.[^rothbard] New sales almost stopped. Congress gave way early in 1821 and let the buyers hand back the land they had not paid for and keep the rest.[^haulman]

## Ruin in the Towns, a Quiet Year on the Farms

For the towns the letters were right. A committee in Philadelphia counted the people at work in thirty trades, and between 1816 and 1819 almost four in five of those jobs disappeared.[^haulman] The estimates of what the whole country produced look very different:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="1840-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita()
per_person.index = per_person.index.astype(str)
per_person = per_person[["United States", "United Kingdom"]]

# real GDP per person with 1818 = 100
data = (per_person / per_person.loc["1818"] * 100).loc["1810":"1830"]
change_1818_to_1819 = data.loc["1819"] / 100 - 1
change_1814_to_1819 = per_person.loc["1819"] / per_person.loc["1814"] - 1

# GDP in dollars split into prices and volume, with 1814 = 100
gdp = economics.get_gross_domestic_product()["United States"]
deflator = economics.get_gross_domestic_product_deflator()["United States"]
split = pd.DataFrame({"GDP in dollars": gdp, "Prices": deflator, "Real GDP": gdp / deflator})
split.index = split.index.astype(str)
split = (split / split.loc["1814"] * 100).loc["1810":"1830"]
change_1814_to_1820 = split.loc["1820"] / 100 - 1

# the years marked as a banking crisis
crises = economics.get_banking_crisis()
crises.index = crises.index.astype(str)
american_crisis_years = crises.index[crises["United States"] == 1]
marked_in_1819 = crises.columns[crises.loc["1819"] == 1]
```
{% endcapture %}
{% include ft-chart.html id="p19-output" src="/assets/data/article-charts.json" label="Real GDP per person in the United States and the United Kingdom, yearly, 1810 to 1830, with 1818 at 100, and American GDP in dollars split into prices and real GDP with 1814 at 100" code=code_output mcp="What was real GDP per capita in the United States and the United Kingdom in each year from 1810 to 1830 according to the Global Macro Database, rebased to 100 in 1818?" %}

**In the worst year of the panic, output per person fell by about one percent.** Britain lost more in that same year. The larger American fall had come earlier, between the end of the war and 1817, when the workshops that had supplied the country during the blockade lost their customers to British imports.

GDP in dollars was about a third lower in 1820 than in 1814, while the volume of what the country produced kept growing, if a little more slowly than its population. The database doesn't count 1819 as a banking crisis year in the United States at all.

A note of caution is due here. Before the war the cities held 7% of the population, so an estimate of output for these years is mostly an estimate of what the farms grew. A farm grows the same crop when the price halves, so the estimate hardly moves. The people who lived off money, such as merchants, craftsmen and anyone with a mortgage, could still lose everything. Both are true of 1819. The figure for the country is the right one for what it produced and the wrong one for how the panic felt in Philadelphia.

## Then and Now: After 1920 Prices Stopped Falling After Two Years

A century later the United States went through the same sequence after another war. Prices rose by more than four fifths from 1916 to 1920, during and just after the First World War, and in 1920 the Federal Reserve made credit dearer to bring them down, with the discount rate in New York at 7% from early June.[^fraser] Both falls, each from the year prices were highest:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1790-01-01", end_date="1928-12-31")

inflation = economics.get_inflation_rate(period="yearly")["United States"]
per_person = economics.get_real_gross_domestic_product_per_capita()["United States"]
export_share = economics.get_exports()["United States"] / economics.get_gross_domestic_product()["United States"]
price_level = (1 + inflation).cumprod()
for series in (price_level, per_person, export_share):
    series.index = series.index.astype(str)


def around(series: pd.Series, year: int, rebase: bool = True) -> pd.Series:
    """The series from four years before a year to eight years after it."""
    window = series.loc[str(year - 4) : str(year + 8)]
    if rebase:
        window = window / series.loc[str(year)] * 100
    return window.set_axis(range(-4, 9))


prices = pd.DataFrame({"1814": around(price_level, 1814), "1920": around(price_level, 1920)})
output = pd.DataFrame({"1814": around(per_person, 1814), "1920": around(per_person, 1920)})
exports = pd.DataFrame(
    {"1814": around(export_share, 1814, rebase=False), "1920": around(export_share, 1920, rebase=False)}
)

fall_in_two_years = prices.loc[2] / 100 - 1
fall_in_seven_years = prices.loc[7] / 100 - 1
years_below_year_0 = output.loc[1:].lt(100).sum()
```
{% endcapture %}
{% include ft-chart.html id="p19-1920" src="/assets/data/article-charts.json" label="Consumer prices, real GDP per person and exports as a share of GDP in the United States, by years from 1814 and from 1920" code=code_then_now mcp="What were the yearly inflation rate, real GDP per capita, exports and gross domestic product of the United States in each year from 1810 to 1822 and from 1916 to 1928 according to the Global Macro Database?" %}

**After 1920 prices fell for two years and then stopped, where after 1814 they kept falling for seven.** Output dropped harder at first, by about 4% per person in 1921, and two years later it was well above its level of 1920. After 1814 it stayed below the level of that year for nine years. Exports are where the two episodes look most alike. As a share of GDP they fell from about a tenth to about 6% both times, between 1818 and 1821 and again between 1920 and 1922.

I would not conclude from this that a slow fall is the kinder one, because the debtor of 1819 already had four years of falling prices behind him when the Bank called in its loans.

For a professional the two episodes point to the same three series: the price of what a country exports next to its consumer prices, the debts that were made while that price was high, and the reserve of the bank that has to defend the currency. In the summer of 1818 the crop prices were near their top, the land debts were large and the Bank's coin was running low. The finding that output hardly fell rests on estimates made long afterwards, and better figures for the towns would show a deeper fall in 1819. Even so, most of that fall would still be a fall in prices.

[^fedhistory]: [Federal Reserve History, The Second Bank of the United States](https://www.federalreservehistory.org/essays/second-bank-of-the-us){:target="_blank"}
[^rothbard]: [Murray Rothbard, The Panic of 1819: Reactions and Policies (1962), chapter 1](https://cdn.mises.org/The%20Panic%20of%201819%20Reactions%20and%20Policies_2.pdf){:target="_blank"}
[^haulman]: [Clyde Haulman, The Panic of 1819: America's First Great Depression (Financial History, 2010)](https://static.moaf.org/docs/Panic_of_1819.pdf){:target="_blank"}
[^census]: [US Census Bureau, Historical Statistics of the United States, Colonial Times to 1957, chapter U](https://www2.census.gov/library/publications/1960/compendia/hist_stats_colonial-1957/hist_stats_colonial-1957-chU.pdf){:target="_blank"}, series U 73-77
[^fraser]: [Federal Reserve discount rates, FRASER](https://fraser.stlouisfed.org/files/docs/historical/monetary_policy/FR_structure/HR_92_1_121971.pdf){:target="_blank"}

### Data and method

**Source:** consumer price inflation, exports, imports, GDP in dollars, the GDP deflator, real GDP per person, population and the banking crisis years are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1810 to 1830 and from 1916 to 1928, and American consumer prices up to 2025.

**How the series is built:** the database joins historical reconstructions to the official statistics. For the United States before 1830 these are estimates of output and prices made by economic historians long afterwards. The export figure for 1818, $75.3 million, is close to the $74 million of domestic exports that Rothbard gives from the trade statistics, so goods that were only shipped through American ports seem to be left out. The banking crisis years are in the tradition of the chronologies of Reinhart and Rogoff.

**What I did to it:** I built a price level from the yearly inflation rates and set it to 100 in 1814, and in 1920 for the comparison. The long view of American prices runs the same price level to 2025 on a log scale. Real GDP per person is set to 100 in 1818, the year before the panic. Real GDP on the second tab of the output chart is GDP in dollars divided by the deflator. The shares of GDP are exports and imports divided by GDP in dollars. For the comparison I counted the years from 1814 and from 1920, the years with the highest price level.

**Limits:** yearly figures can't show the months of the panic, and every series before 1830 is an estimate. The figures on the Second Bank's loans, notes, deposits and coin, the number of banks, the index of export staples at Charleston, the sales of public land and the debt of its buyers are from Rothbard's book below, and the loan reductions of July 1818, the repayment of the Louisiana bonds, the count of the Philadelphia committee and the relief act of 1821 from Haulman's article. The quantities and values of cotton and tobacco exports, for years ending on 30 September, are from the Census Bureau's Historical Statistics. None of these are in the dataset. The dates of the Bank's charter and opening and its presidents are from the Federal Reserve's [history of the Second Bank](https://www.federalreservehistory.org/essays/second-bank-of-the-us){:target="_blank"}.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Murray Rothbard, "[The Panic of 1819: Reactions and Policies](https://cdn.mises.org/The%20Panic%20of%201819%20Reactions%20and%20Policies_2.pdf){:target="_blank"}" (Columbia University Press, 1962), of which the first chapter has the figures on the boom and the contraction. Clyde Haulman, "[The Panic of 1819: America's First Great Depression](https://static.moaf.org/docs/Panic_of_1819.pdf){:target="_blank"}" (Financial History, Museum of American Finance, 2010), for the role of foreign demand and of the repayment of federal debt. Joseph Davis, "[An Improved Annual Chronology of U.S. Business Cycles since the 1790s](https://doi.org/10.1017/S0022050706000040){:target="_blank"}" (Journal of Economic History, 2006), which dates the cycles of these decades from industrial production.

{% include ft-charts-script.html %}
