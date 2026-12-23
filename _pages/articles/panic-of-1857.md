---
title: "The Panic of 1857: The First Crisis That Went Global"
seo_title: "The Panic of 1857 Explained"
date: 2033-09-27 15:00:00 +0200
last_modified_at: 2033-09-27
permalink: /articles/panic-of-1857
excerpt: "A failed firm in New York set off a panic among American banks in the summer of 1857. By November the Bank of England had raised its rate to 10%, and banking crises had started in four countries."
description: "The Panic of 1857 in data: from the Ohio Life failure in New York to Bank Rate at 10% in London and banking crises in four countries, the first worldwide crisis."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the late summer of 1857 a firm from Cincinnati closed its New York office. By Christmas the shock had travelled by telegraph and steamship to Liverpool, Glasgow, London, Hamburg and Scandinavia."
cover:
  image: /assets/images/articles/panic-of-1857/cover.jpg
  alt: "An old sepia photograph looking down Wall Street in New York from a church tower, with flags hanging across the street, people and carts on the pavement and the masts of sailing ships in the East River behind the rooftops."
  credit: "Wall Street, New York, seen from Trinity Church, William England, 1859, public domain (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:17_William_England_-_Wall_Street,_New_York.jpg"
  position: "50% 45%"
  creator: "William England"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 August 1857 the New York office of the Ohio Life Insurance and Trust Company closed its doors. The firm was based in Cincinnati and had a good name, and its New York office had lent money with railway shares and bonds as security. Those had been falling in price all summer. A writer of the time said the news "struck on the public mind like a cannon shot".[^nyfed] Brokers sold what they could, banks called in their loans, and within weeks the trouble had spread along the telegraph lines to the rest of the country.

What made this panic different from the many American ones before it was how far it went. By November the Bank of England was charging 10% for its loans, banks had failed in Liverpool and Glasgow, and the merchant houses of Hamburg were going under one after another. So how did the failure of one firm in New York become what is often called the first worldwide financial crisis? Trade between America and Europe ran on credit, and when American buyers could not pay, the losses landed with the merchants and banks that had lent to them on the other side of the ocean. The data comes from the Global Macro Database and the Bank of England's millennium dataset, by year from 1800 to 1900, and the Bank of England's interest rate runs up to 2025.

## A Run on the Banks of New York

The boom before the panic had been long. Gold from California had poured in since 1849, railways were being built across the Midwest, and land in the West was bought on credit in the hope that a railway would come past it. The Crimean War of 1853 to 1856 had kept Russian wheat out of Europe and wheat prices high for American farmers. When the war ended, Russian grain came back, and the land and railway shares bought on the hope of rising farm incomes began to fall. Charles Calomiris and Larry Schweikart put the fall in western land and railway investments at the root of the panic. The first to feel it were the brokers and banks in the eastern cities that had lent against those investments.[^cs]

Ohio Life was one of those lenders, and its failure made every bank suspect. Banks tried to hold on to their gold by calling in their loans to brokers and merchants. Those then had to sell at any price, and more of them went bankrupt. In September the steamship Central America sank off the coast of South Carolina in a hurricane. It carried some 15 tons of gold from California that New York's banks had been waiting for.[^natgeo] On 13 October a run on the banks of New York became so large that all but one of them stopped paying out gold and silver.[^nyfed]

This was called a suspension of payments, and it sounds worse than it was. The banks stayed open and kept lending, but for two months nobody could turn a banknote or a deposit into coin. Most banks in the rest of the country did the same, and few of them failed. Merchants who owed money abroad, though, still had to pay in gold or in promises to pay that London would accept.

## British Goods Had Been Sold on Credit

Much of what America bought abroad came from Britain, and much of it was paid for with bills of exchange: promises to pay in London a few months later, which British banks and discount houses (firms that traded in these bills) bought and held. When American merchants could not pay, those bills went bad, and America bought less:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="1860-12-31")

us_imports = economics.get_imports(countries=["United States"])
uk_exports = economics.get_exports(countries=["United Kingdom"])
```
{% endcapture %}
{% include ft-chart.html id="p57-trade" src="/assets/data/article-charts.json" label="Imports of the United States in millions of dollars and exports of the United Kingdom in millions of pounds, yearly, 1850 to 1860" code=code_trade mcp="According to the Global Macro Database, what were the imports of the United States and the exports of the United Kingdom in each year from 1850 to 1860?" %}

**American imports fell by about a tenth between 1856 and 1858.** For the merchants of Liverpool and Glasgow, who shipped cloth and iron to America and had lent against the cotton and grain that came back, that was a fall in sales and a pile of unpaid bills at the same time. British exports as a whole held up better, because they also went to Europe, India and South America, and by 1859 they were at a new high.

The banks that had lent most freely against American trade went first. The Borough Bank of Liverpool failed in late October.[^bu] In November two banks in Glasgow, the Western Bank of Scotland and the City of Glasgow Bank, stopped payment. Every failure sent more banks and merchants to London, to borrow from the Bank of England.

## London Raised Its Rate to 10%

The Bank of England bought bills for cash before they fell due, for a little less than their full value. The rate it charged for this, Bank Rate, was the price at which the rest of the City, London's financial district, could turn its bills into cash. The Bank raised it to keep its gold: a high rate made it worth bringing gold to London and expensive to take gold out. In 1857 it moved quickly:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="2025-12-31")

# Bank Rate at the end of each year
bank_rate = economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="p57-rate" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England at the end of each year, 1850 to 1860 and 1850 to 2025" code=code_rate mcp="What was the yearly central bank policy rate of the United Kingdom at the end of each year from 1850 to 2025?" %}

**In about five weeks from early October, Bank Rate went from 6% to 10%, the highest it had ever been.**[^bankrate] Even that was not enough. The law of 1844 that governed the Bank, the Bank Charter Act, allowed it to print only a fixed amount of notes beyond its gold, and by the middle of November it was close to that limit. On 12 November Prime Minister Palmerston and his Chancellor of the Exchequer wrote to the Bank that the government would ask Parliament to forgive it for going over the limit. The government had written such a letter in the crisis of 1847 too, but this time the Bank actually issued the notes, and Parliament approved it afterwards in December.[^bu] Nine years later the Bank was back at 10%, in the [Overend Gurney crisis](/articles/overend-gurney-crisis-1866).

On 24 December the Bank cut the rate back to 8%, and by February 1858 it was at 3%. Bank Rate ended 1857 at 8%, and no later year ended that high until 1967. In December 2025 it was 3.75%.

## The Crisis Reached Hamburg and Scandinavia

From London the strain went on to the continent. Hamburg, then a free city and the main port and money market of northern Germany, financed much of the trade of Scandinavia, and its merchant houses had bought bills drawn on American and British firms that now could not pay. In November and December many of them failed. Norway's exporters depended on credit from Hamburg, and the Norwegian central bank decided to send part of its silver there by ship so that the city could keep lending.[^norges] In a speech in the House of Commons on 4 December, Benjamin Disraeli listed where it was felt: "in Germany, in Austria, in Prussia, in Denmark, [and] in Sweden".[^bu]

The record of banking crises shows how unusual that was. The Global Macro Database marks for each country the years in which a banking crisis started, back to 1800:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="1900-12-31")

# 1 in a year when a banking crisis started in a country
banking_crisis = economics.get_banking_crisis()
countries_per_year = (banking_crisis == 1).sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="p57-crises" src="/assets/data/article-charts.json" label="Number of countries in which a banking crisis started, per year, 1800 to 1900" code=code_crises mcp="According to the banking crisis series of the Global Macro Database, in which years between 1800 and 1900 did a banking crisis start in the United States, the United Kingdom, Germany, Denmark, France, Sweden, Norway, the Netherlands and Austria?" %}

**In 1857 a banking crisis started in four countries at once, the United States, Britain, Germany and Denmark, more than in any earlier year since 1800.** That number looks small next to what came later, and the database misses places where merchants failed without a full banking crisis. But it was the first time a crisis that began in one country started others on two continents within months, and the next time it happened on a larger scale was in 1873, when five countries were hit, as I describe in [the Panic of 1873](/articles/panic-of-1873).

Telegraph lines carried the news across America within hours, and steamships carried it across the Atlantic in under two weeks. The bills that financed trade had already tied the balance sheets of New York, Liverpool and Hamburg to each other, so the losses travelled with the news.

## Prices Fell Hard, Output Hardly Did

The crisis was short. American banks paid out gold again from December, and by the spring of 1858 money in London was cheap again. What the crisis did leave behind was falling prices, as merchants sold stock at any price to pay their debts:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="1862-12-31")

inflation = economics.get_inflation_rate(countries=["United States", "United Kingdom"], period="yearly")

broad_money = economics.get_millennium_of_macroeconomic_data(series="Broad Money")

real_gdp_per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States", "United Kingdom"])
real_gdp_per_person = real_gdp_per_person / real_gdp_per_person.loc["1856"] * 100
```
{% endcapture %}
{% include ft-chart.html id="p57-after" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States and the United Kingdom, broad money in Britain and real GDP per person (1856 = 100), yearly, 1850 to 1862" code=code_after mcp="Using the Global Macro Database, what were the yearly inflation rate and the real GDP per capita of the United States and the United Kingdom from 1850 to 1862, and what was British broad money in those years according to the Bank of England's millennium dataset?" %}

**In 1858 consumer prices fell by about a tenth in Britain and by about 6% in the United States.** Money in Britain, mostly bank deposits and notes, shrank by a tenth in the same year, as banks lent less and people held on to coin.

Output tells a milder story. Output per person is the value of what a country produced in a year, after inflation, divided by its population. In America it fell by about 2% in 1857 and was above its level of 1856 again by 1859. In Britain it dipped slightly in 1857 and again in 1858. For the people who lost their jobs in the mills and docks that winter it was a hard time, and British unemployment went up in 1858. Still, as far as yearly figures for the 1850s can tell, it was a sharp panic in money and trade, and a short one.

## Then and Now: 1907 Ran the Same Way and Hit Harder

Fifty years later another New York panic took the same road. In October 1907 a run on the Knickerbocker Trust Company spread to the other trust companies of New York, banks again stopped paying out cash, and the demand for gold reached London, as I describe in [the Panic of 1907](/articles/panic-of-1907). On 7 November 1907 the Bank of England raised Bank Rate to 7%.[^bankrate] This time the database marks a banking crisis in eight countries. American output per person took a very different path after the two panics:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="1915-12-31")

us = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])["United States"]
us.index = us.index.astype(str).astype(int)

# by years from the year before each panic, that year = 100
path = pd.DataFrame(
    {
        "From 1856": (us.loc[1856:1861] / us.loc[1856] * 100).to_numpy(),
        "From 1906": (us.loc[1906:1911] / us.loc[1906] * 100).to_numpy(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="p57-1907" src="/assets/data/article-charts.json" label="Real GDP per person in the United States by years from the year before the panic, 1856 to 1861 and 1906 to 1911, the year before = 100" code=code_then_now mcp="According to the Global Macro Database, what was the real GDP per capita of the United States in each year from 1856 to 1861 and from 1906 to 1911?" %}

**After 1857 American output per person was back above its old level within two years, while after 1907 it fell by about an eighth and was still lower in 1911.** My reading is that the economy of 1907 ran far more on factories and bank credit than the farming economy of 1857, so a shortage of credit hit it harder. In both panics there was no central bank in the United States to lend when every bank wanted cash at once, and after 1907 Congress set out to build one, which became the Federal Reserve in 1913.

What a professional would watch for is the same in both cases: how much of a country's trade and investment runs on short-term credit from abroad, and what happens to the rate in the main lending centre when that credit is called in. In 1857 and in 1907 the first sign that an American panic had become everyone's problem was Bank Rate going up in London.

[^nyfed]: [Thomas Klitgaard and James Narron, "Crisis Chronicles: Defensive Suspension and the Panic of 1857", Liberty Street Economics, Federal Reserve Bank of New York, 2 October 2015](https://libertystreeteconomics.newyorkfed.org/2015/10/crisis-chronicles-defensive-suspension-and-the-panic-of-1857/){:target="_blank"}
[^cs]: [Charles W. Calomiris and Larry Schweikart, "The Panic of 1857: Origins, Transmission, and Containment", Journal of Economic History, 1991](https://doi.org/10.1017/S0022050700040122){:target="_blank"}
[^natgeo]: [Roff Smith, on the wreck of the SS Central America and the Panic of 1857, National Geographic, 2025](https://www.nationalgeographic.com/history/article/shipwreck-ss-central-america-panic-1857){:target="_blank"}
[^bu]: [Tobias Neumann, "The nightmare before Christmas: 1857 financial crises go global", Bank Underground, Bank of England, 20 December 2016](https://bankunderground.co.uk/2016/12/20/the-nightmare-before-christmas-1857-financial-crises-go-global/){:target="_blank"}
[^bankrate]: [Bank of England, changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}
[^norges]: [Norges Bank, "1857 - Ny internasjonal krise", history of Norges Bank (in Norwegian)](https://www.norges-bank.no/tema/Om-Norges-Bank/historie/norges-banks-historie/e3-artikkel2/1857-/){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for American imports, British exports, inflation and real GDP per person of both countries, the years in which banking crises started in 68 countries from 1800, and Bank Rate at the end of each year to 2025; the Bank of England's [A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (version 3.1) for British broad money and Bank Rate up to 2016.

**How the series is built:** imports and exports are in money of the time, dollars for the United States and pounds for Britain. Inflation is the change in the yearly average of consumer prices. Bank Rate is the rate at the end of each year, so the 10% of November 1857 is not in it. A banking crisis is marked in the year it started.

**What I did to it:** I counted the countries with a banking crisis start in each year, rebased real GDP per person to 1856 = 100, and lined up American output after 1857 and 1907 by years from the year before each panic, 1856 and 1906. Nothing else is adjusted.

**Limits:** yearly data cannot show the weeks from August to December 1857. The dates of the failures, the steps of Bank Rate within the year and the letter of 12 November come from the sources cited. Bank Rate reached 10% on 9 November, the date the Chancellor of the Exchequer [gave in the House of Commons](https://api.parliament.uk/historic-hansard/commons/1857/dec/04/bank-issues-indemnity-bill){:target="_blank"} on 4 December 1857. The Bank of England's own table of rate changes has 12 November. Output figures for the 1850s are reconstructions by economic historians, so moves of one or two percent are within their margin of error. The database's list of crises is a low estimate for 1857, because it does not count places where merchants failed without a full banking crisis.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Charles Calomiris and Larry Schweikart, "[The Panic of 1857: Origins, Transmission, and Containment](https://doi.org/10.1017/S0022050700040122){:target="_blank"}" (Journal of Economic History, 1991), on why the panic started in the West and how the banks of different states got through it. J.R.T. Hughes, "[The Commercial Crisis of 1857](https://doi.org/10.1093/oxfordjournals.oep.a042262){:target="_blank"}" (Oxford Economic Papers, 1956), on the British side and the bills that tied it to America.

{% include ft-charts-script.html %}
