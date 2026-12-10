---
title: "The Panic of 1819: A Depression Made of Falling Prices"
date: 2028-12-05 15:00:00 +0100
last_modified_at: 2028-12-05
permalink: /articles/panic-of-1819
excerpt: "American GDP in dollars was 34.2% lower in 1820 than in 1814 and exports lost 36.5% of their value in three years. Output per person fell 1.1% in the year of the panic."
description: "The Panic of 1819 in data: US GDP in dollars fell 34.2% between 1814 and 1820 and exports 36.5% in three years, while output per person fell 1.1% in 1819."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "America's first financial panic in peacetime ruined land buyers, merchants and banks from Philadelphia to Kentucky. The country kept producing about as much as before, for far fewer dollars."
key_points:
  - "American consumer prices were 27.5% lower in 1818, the year the Second Bank of the United States began to call in its loans, than in 1814, and 35.5% lower in 1821."
  - "Exports were worth $75.3 million in 1818 and $47.8 million in 1821, 36.5% less, and it took until 1833 before they were worth more than in 1818."
  - "Output per person was 1.1% lower in 1819 than in 1818 and passed that level again in 1821, an estimate that leans on farms and says little about the towns."
cover:
  image: /assets/images/articles/panic-of-1819/cover.jpg
  alt: "A hand-coloured engraving of the Second Bank of the United States in Philadelphia, a marble building with eight columns and a wide flight of steps, with people walking in the street in front of it."
  credit: "United States Bank, Philadelphia, drawn by Charles Burton, engraved by Fenner, Sears and Company (1831), Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:United_States_Bank,_Philadelphia_-_drawn_by_C._Burton,_N.Y._;_engraved_%26_printed_by_Fenner,_Sears_%26_Co._LCCN2015650264.jpg"
  position: "50% 40%"
  creator: "Charles Burton"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 1818 the directors of the Second Bank of the United States ordered their branches in Philadelphia, Baltimore, Richmond and Norfolk to cut their loans by $5 million. The Bank had lent more than $41 million by then and held about $2.5 million in gold and silver. Within a year merchants were failing from Boston to Richmond, many banks had stopped paying out coin and the crops the country exported had lost half their price.

What did the Panic of 1819 do to the American economy? Mostly it took dollars out of it. GDP in dollars was 34.2% lower in 1820 than in 1814 and exports lost 36.5% of their value between 1818 and 1821, while output per person was 1.1% lower in 1819 than the year before. That difference decides who gets hurt. A debt is fixed in dollars, so a farmer who grows as much cotton as before and sells it for half the price can no longer pay for land he bought on credit. I use the yearly series of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1810 to 1830, and to 1928 for the comparison at the end.

## Prices Had Fallen for Four Years Before the Panic

The Bank was two years old when it gave that order. Congress had created it in April 1816 to bring back a currency that could be exchanged for coin, which most banks had stopped doing in the War of 1812, and it opened in Philadelphia in January 1817. Under its first president, William Jones, it restrained nobody. Its notes and deposits came to $23 million at the start of 1818, and the number of banks in the country rose from 246 in 1816 to 392 in 1818.

The coin ran out in the second half of 1818. Notes of the western and southern branches were handed in for silver in the east, and in October the government repaid about $4.5 million of the bonds that had paid for the Louisiana Purchase, of which about $3.5 million went abroad. The Bank's notes and deposits fell from $22 million in the autumn of 1818 to $10 million in January 1820. Langdon Cheves, who took over from Jones in 1819, kept calling in loans and presenting the notes of state banks for payment in coin.

That is the panic as it is usually told, with the Bank as its cause. Consumer prices give it a longer history, here in both countries with the last year of the war at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1790-01-01", end_date="1830-12-31")

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation[["United States", "United Kingdom"]]

# the price level from the yearly inflation rates, with 1814 = 100
price_level = (1 + inflation).cumprod()
data = (price_level / price_level.loc["1814"] * 100).loc["1810":"1830"]

change_1814_to_1818 = data.loc["1818"] / 100 - 1
change_1814_to_1821 = data.loc["1821"] / 100 - 1
change_1818_to_1821 = data.loc["1821"] / data.loc["1818"] - 1
years_of_falling_prices = (inflation.loc["1815":"1821", "United States"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="p19-prices" src="/assets/data/article-charts.json" label="The consumer price level of the United States and the United Kingdom, yearly, 1810 to 1830, with 1814 at 100, and the yearly change of American consumer prices" code=code_prices mcp="What was the yearly inflation rate of the United States and the United Kingdom in each year from 1810 to 1830 according to the Global Macro Database?" %}

**American consumer prices were 27.5% lower in 1818, the year the Bank began to call in its loans, than in 1814, and 35.5% lower in 1821.** The war had pushed prices up by a third in three years, and they came down in six of the seven years after it. Of the whole fall to 1821, about three quarters had happened before the panic. The three years from 1818 to 1821 took off another 11.1%.

Britain went the same way, which makes it hard to blame one bank in Philadelphia for all of it. British prices were 34.0% lower in 1821 than in 1814, and most of that fall came after 1818, in the years in which the Bank of England prepared to pay gold for its notes again, as it did from 1821. Both countries were returning from wartime paper money to coin at the same moment and needed the same gold and silver to do it. My reading is that the Second Bank chose the month of the panic and that the fall in prices would have come without it. The data shows the timing and not the cause.

## What America Sold Lost Half Its Price

Consumer prices fell 11.1% in three years, which is a lot and does not explain the ruin. The explanation is in what the country sold abroad. An index of the prices of the export crops at Charleston stood at 169 in August 1818 and at 77 in June 1819, a fall of 54% in ten months. European harvests were good again after 1817, and business in Britain was contracting. The value of American trade shows what that did:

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

**Exports were worth $75.3 million in 1818 and $47.8 million in 1821, 36.5% less.** According to the trade statistics of those years the quantities shipped kept growing, so the whole fall was a fall in price. Exports were not worth more than in 1818 again until 1833. A country that lives off one or two commodities has no defence against this, as the exporters of crude found out in [the oil price crash of 2014](/articles/oil-price-crash-2014).

Imports fell further, by 48.0% over the same three years. Since the peace of 1815 Americans had bought far more abroad than they sold, much of it British cloth on credit, and that credit ended with the price of cotton. On the second tab imports go from 15.6% of GDP in 1818 to 8.1% in 1821.

The debts that had been made at the old prices stayed. The government sold its western land on credit, with a quarter paid at purchase, and those sales reached $13.6 million in 1818. In 1821 they were $1.3 million. By 1819 the buyers owed the Treasury $23 million, about as much as the whole revenue of the federal government in that year. Congress gave way early in 1821 and let them hand back the land they had not paid for and keep the rest.

## Output Per Person Fell 1.1% in 1819

Letters from those years describe a country in ruins, and for the towns they were right. A committee in Philadelphia counted 9,672 people at work in 30 trades in 1816 and 2,137 in 1819. The estimates of what the whole country produced look very different:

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

**Output per person in the United States was 1.1% lower in 1819 than in 1818, and in 1821 it was 2.0% above the level of 1818.** By this measure the worst year of the panic was a mild one, and Britain lost more, 3.1% in 1819. The larger American fall had come earlier, as with prices. Output per person dropped 5.1% between 1814 and 1817, when the wartime workshops lost their customers to British imports, and it passed the level of 1814 again in 1824.

The second tab splits the dollars from the goods. GDP in dollars was 34.2% lower in 1820 than in 1814. Prices, measured over everything produced, were 41.9% lower, and the volume of output was 13.3% higher, in a country whose population grew 2.9% a year. Everything the panic is remembered for sits in the first two numbers.

The crisis lists agree in their own way. The Global Macro Database marks 1814, 1825 and 1837 as years with a banking crisis in the United States, and not 1818, 1819 or 1820. The only country it marks in 1819 is the Netherlands.

A note of caution is due here. Before the war the cities held 7% of the population, and an estimate of output for these years is mostly an estimate of what farms grew. A farm grows the same crop when the price halves, so the estimate hardly moves, while the people who lived off money, the merchants, the craftsmen and anyone with a mortgage, could lose everything. Both are true of 1819. The figure of 1.1% is the right one for what the country produced and the wrong one for how the panic felt in Philadelphia.

## Then and Now: After 1920 the Same Fall Took Two Years

A century later the United States went through the same sequence after another war. Prices rose 84.1% between 1916 and 1920, and then the central bank made credit dearer. The discount rate of the Federal Reserve Bank of New York [went to 7% on 1 June 1920](https://fraser.stlouisfed.org/files/docs/historical/monetary_policy/FR_structure/HR_92_1_121971.pdf){:target="_blank"}. Both episodes, counted in years from the year prices were highest:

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

**Consumer prices fell 16.4% in the two years after 1920 and then stopped falling, where the fall after 1814 took seven years and reached 35.5%.** Output per person was 4.2% lower in 1921 than in 1920 and 11.0% higher in 1923. After 1814 it stayed below the level of that year for nine years.

Exports are where the two look most alike. They were worth 53.3% less in 1922 than in 1920, and on the third tab they go from 10.4% of GDP to 5.9%, close to the path from 10.1% in 1818 to 6.4% in 1821. The database marks neither 1920 nor 1921 as a banking crisis year in the United States, as it leaves out 1819.

The 1920s did in two years what the 1810s spread over seven, and lost about four times as much output in the worst year. I would not conclude from this that a slow fall is the kinder one, because the debtor of 1819 had already had four years of falling prices behind him when the Bank called in its loans. For a professional the two episodes point to the same three series: the price of what a country exports next to its consumer prices, the debts that were made while that price was high, and the reserve of the bank that has to defend the currency. Before the panic the first had risen 22% in 17 months, the second came to $23 million for public land alone, and the third was $2.5 million. The finding that output hardly fell rests on estimates made long afterwards, and better figures for the towns would deepen the fall of 1819 without changing that most of it was a price.


### Data and method

**Source:** consumer price inflation, exports, imports, GDP in dollars, the GDP deflator, real GDP per person, population and the banking crisis years are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1810 to 1830 and from 1916 to 1928.

**How the series is built:** the database joins historical reconstructions to the official statistics. For the United States before 1830 these are estimates of output and prices made by economic historians long afterwards. The export figure for 1818, $75.3 million, is close to the $74 million of domestic exports that Rothbard gives from the trade statistics, so goods that were only shipped through American ports seem to be left out. The banking crisis years are in the tradition of the chronologies of Reinhart and Rogoff.

**What I did to it:** I built a price level from the yearly inflation rates and set it to 100 in 1814, and in 1920 for the comparison. Real GDP per person is set to 100 in 1818, the year before the panic. Real GDP on the second tab of the output chart is GDP in dollars divided by the deflator. The shares of GDP are exports and imports divided by GDP in dollars. For the comparison I counted the years from 1814 and from 1920, the years with the highest price level.

**Limits:** yearly figures can't show the months of the panic, and every series before 1830 is an estimate. The figures on the Second Bank's loans, notes, deposits and coin, the number of banks, the index of export staples at Charleston, the sales of public land and the debt of its buyers are from Rothbard's book below, and the loan reductions of July 1818, the repayment of the Louisiana bonds, the count of the Philadelphia committee and the relief act of 1821 from Haulman's article. They are not in the dataset. The dates of the Bank's charter and opening and its presidents are from the Federal Reserve's [history of the Second Bank](https://www.federalreservehistory.org/essays/second-bank-of-the-us){:target="_blank"}.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Murray Rothbard, "[The Panic of 1819: Reactions and Policies](https://cdn.mises.org/The%20Panic%20of%201819%20Reactions%20and%20Policies_2.pdf){:target="_blank"}" (Columbia University Press, 1962), of which the first chapter has the figures on the boom and the contraction. Clyde Haulman, "[The Panic of 1819: America's First Great Depression](https://static.moaf.org/docs/Panic_of_1819.pdf){:target="_blank"}" (Financial History, Museum of American Finance, 2010), for the role of foreign demand and of the repayment of federal debt. Joseph Davis, "[An Improved Annual Chronology of U.S. Business Cycles since the 1790s](https://doi.org/10.1017/S0022050706000040){:target="_blank"}" (Journal of Economic History, 2006), which dates the cycles of these decades from industrial production.

{% include ft-charts-script.html %}
