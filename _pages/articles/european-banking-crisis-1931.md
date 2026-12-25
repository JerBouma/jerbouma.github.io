---
title: "The 1931 Banking Crisis: How One Bank in Vienna Shook Europe"
seo_title: "Creditanstalt and the 1931 European Banking Crisis"
date: 2035-07-31 15:00:00 +0200
last_modified_at: 2035-07-31
permalink: /articles/european-banking-crisis-1931
excerpt: "In May 1931 Austria's largest bank, the Creditanstalt, admitted a loss that wiped out most of its capital. By the end of the year banking crises had begun in 16 countries, Germany had frozen its foreign debts and Britain had left gold."
description: "The 1931 European banking crisis: how the Creditanstalt failure in Vienna spread to Berlin and London, and what it cost Austria, Germany and Britain."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Austria was a small country with one very large bank. When that bank turned out to be broke in the spring of 1931, the money that foreigners had lent to Central Europe started to leave, first from Vienna, then from Berlin and finally from London."
cover:
  image: /assets/images/articles/european-banking-crisis-1931/cover.jpg
  alt: "Old black-and-white postcard of a large five-storey stone building on a square in Vienna, with people and a horse-drawn carriage in front of it and an equestrian statue on a high pedestal on the right."
  credit: "The main building of the Creditanstalt at Am Hof in Vienna, about 1900, postcard by C. Ledermann jun., CC0 (Wien Museum via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Creditanstalt_(Am_Hof_6,_Vienna),_ca._1900_(2).jpg"
  position: "50% 45%"
  creator: "C. Ledermann jun."
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On Monday 11 May 1931 the Creditanstalt in Vienna, the largest bank in Austria, announced that it had lost 140 million schillings in 1930, most of its capital. The bank had been founded by the Rothschilds in 1855 and held the accounts of a large part of Austrian industry. Within days Austrians and foreign banks were taking their money out, and the government, the central bank and the Rothschilds had to put in new money and guarantee its debts.[^schubert]

How could the failure of one bank in a small country become a European crisis? Foreign banks had lent heavily to Central Europe in the 1920s, much of it for short periods, and the Creditanstalt showed them how weak the borrowers had become. They pulled their money out of Austria, then out of Hungary and Germany, and the losses this left in London helped to push Britain off gold in September. By the end of 1931 a banking crisis had begun in 16 countries. I follow Austria, Germany and Britain from 1925 to 1938 in the yearly series of the Global Macro Database, and the Swiss bank rescue of March 2023 in daily share prices.

## A Bank Too Big for Austria

After the First World War Austria was what was left of the Habsburg empire: a country of six and a half million people with a capital built for an empire of fifty million. Its banks still lent to firms across Central Europe, and as they ran into trouble one by one in the 1920s, the stronger ones were asked to take over the weaker. In October 1929, pressed by the government, the Creditanstalt took over the failing Bodencreditanstalt, the second largest bank in the country. It was the same month as the Wall Street crash, and the Creditanstalt now carried the debts and the bad loans of both banks into the Great Depression.

The firms that owed the bank money sold much of their output abroad, and the depression closed those markets fast:

{% capture code_exports %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

exports = economics.get_exports(countries=["Austria", "Germany", "United Kingdom"])
exports.index = exports.index.astype(str)

# each country's exports in its own currency, 1929 = 100
exports = exports.loc["1926":"1936"]
exports = exports / exports.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ebc-exports" src="/assets/data/article-charts.json" label="Exports of Austria, Germany and the United Kingdom, yearly from 1926 to 1936, 1929 = 100" code=code_exports mcp="In the Global Macro Database, what were the yearly exports of Austria, Germany and the United Kingdom from 1926 to 1936, and how much were they in 1931 and 1932 compared with 1929?" %}

**In 1932 Austria exported about a third of what it had sold abroad in 1929.**

That fall was in schillings and includes falling prices, but it shows what happened to the bank's borrowers. Many of them could no longer pay, and the losses on those loans are a large part of what the Creditanstalt admitted in May 1931. Almost half of the loss came from the bank it had taken over in 1929.[^schubert]

## The Run Moved From Vienna to Berlin

The rescue of the Creditanstalt did not stop the run. Much of the money leaving belonged to foreign banks, which had lent the Creditanstalt and other Austrian banks large sums for short periods and now refused to renew those loans. The Austrian National Bank lost its reserves of gold and foreign currency while it lent to the banks, and the help from abroad came slowly and in small amounts. Politics made it worse. In March 1931 Austria and Germany had announced plans for a customs union, and France, which had the largest gold reserves in Europe, was not willing to help either country while that plan stood.

Foreign lenders then asked the same question about Germany, which had borrowed even more than Austria in the 1920s, much of it short term, while it still paid reparations for the war. In June money left Germany so fast that the American president, Herbert Hoover, proposed a one-year pause on all payments of war debts and reparations between governments.[^hoover] France took more than two weeks to agree, and in the meantime a large textile firm in Bremen failed, taking a big share of the Darmstädter und Nationalbank's capital with it. On 13 July 1931 that bank, the second largest in Germany, closed its doors, and the government shut every bank in the country for several days.

When the banks opened again, Germany no longer let marks be freely changed into gold or foreign money, and foreign banks agreed to leave their short-term loans in the country. That agreement, the standstill, stopped the run on Germany by freezing the money in place. Isabel Schnabel later showed that the German crisis had two causes that fed each other: a run on the mark set off by politics, and a run on banks that had taken too much risk.[^schnabel] By then the crisis had reached most of Europe:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1938-12-31")

# 1 in the year a country's banking crisis began
crisis = economics.get_banking_crisis()
crisis.index = crisis.index.astype(str)
crisis = crisis.loc["1925":"1938"].fillna(0)

countries_per_year = crisis.sum(axis=1)

europe = ["Austria", "Belgium", "Finland", "France", "Germany", "Greece", "Hungary", "Iceland", "Italy",
          "Netherlands", "Norway", "Poland", "Portugal", "Romania", "Spain", "Switzerland", "United Kingdom"]
europe_per_year = crisis[[country for country in europe if country in crisis.columns]].sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="ebc-crises" src="/assets/data/article-charts.json" label="Number of countries where a banking crisis began, in the world and in Europe, yearly from 1925 to 1938" code=code_crises mcp="In the Global Macro Database, in which countries did a banking crisis begin in each year from 1925 to 1938, and how many countries were there in 1931?" %}

**In 1931 a banking crisis began in 16 countries, 10 of them in Europe, more than in any other year of the decade.**

Hungary closed its banks in July as well, and Romania, Poland, Switzerland and others followed in the course of the year. Each new failure made lenders look harder at the next country on the list, and they took their money out before they knew whether that country's banks were sound.

## London Was the Next Place to Pull Money From

Much of the short-term money in Germany had come through London. The merchant banks of the City had guaranteed German trade bills for years, and with the standstill the money owed to them was stuck. Olivier Accominotti found that the banks with the largest German claims were the ones that lost deposits in the summer of 1931, and that the doubts about them turned into doubts about the pound.[^accominotti] Next to that, two official reports in July added to the worry: one showed how much London owed to foreigners at short notice, the other warned of a large budget deficit.

Investors who could no longer get their money out of Berlin took what they could out of London instead. The Bank of England lost gold through August and September, the Labour government fell over spending cuts, and on 21 September 1931 Britain stopped selling gold for pounds. [How that decision came about](/articles/britain-leaves-gold-standard-1931) is a story of its own. For Germany and Austria it meant that the pound, the currency of one of their largest markets, was soon more than a quarter cheaper.

## Germany Chose Falling Prices, and Lost Its Workers' Jobs

Britain let its currency go. Germany kept the mark at its old value in gold, protected by exchange controls, and tried to make its goods cheaper by pushing wages and prices down instead. Heinrich Brüning, the chancellor, governed by emergency decree, and in December 1931 he ordered cuts in wages, prices and rents. Prices in Germany fell far faster than in Britain:

{% capture code_germany %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1940-12-31")

inflation = economics.get_inflation_rate(countries=["Austria", "Germany", "United Kingdom"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1926":"1938"]

unemployment = economics.get_unemployment_rate(countries=["Germany", "United Kingdom"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1926":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="ebc-germany" src="/assets/data/article-charts.json" label="Consumer price inflation in Austria, Germany and the United Kingdom, and the unemployment rate of Germany and the United Kingdom, yearly from 1926 to 1938" code=code_germany mcp="In the Global Macro Database, what was yearly consumer price inflation in Austria, Germany and the United Kingdom and the unemployment rate of Germany and the United Kingdom in each year from 1926 to 1938, and in which year did German prices fall the most?" %}

**German consumer prices fell by about a tenth in 1932, on top of 8% the year before.**

Falling prices made every debt heavier, and firms laid off workers instead of borrowing. Unemployment in Germany rose to about a sixth of the labour force in 1932 by the estimate in the database, and counts of the time, such as the share of trade union members without work, were far higher. In the elections of July 1932 the National Socialists became the largest party, and on 30 January 1933 Hitler was made chancellor. Historians have long argued about how much room Brüning had, with reparations, foreign debts and the memory of the hyperinflation of 1923 all pressing on him. The data shows what the policy cost, and it cannot say what another one would have done.

## Output Fell Furthest Where the Banks Broke

The three countries came out of 1931 in very different ways:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(inflation_adjusted=True)
gdp.index = gdp.index.astype(str)
gdp = gdp[["Austria", "Germany", "United Kingdom"]]

# real GDP with 1929, the last year before the depression, at 100
output = gdp.loc["1925":"1938"]
output = output / output.loc["1929"] * 100

# where it stands: real GDP from 1929 to the latest complete year
long_run = gdp.loc["1929":"2025"]
long_run = long_run / long_run.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ebc-output" src="/assets/data/article-charts.json" label="Real GDP of Austria, Germany and the United Kingdom, yearly from 1925 to 1938 and from 1929 to 2025, 1929 = 100" code=code_output mcp="In the Global Macro Database, what was the inflation-adjusted gross domestic product of Austria, Germany and the United Kingdom in each year from 1925 to 1938 with 1929 set to 100, and how many times its 1929 level was each country's real GDP in 2025?" %}

**In 1932 German output was about a quarter below its level of 1929, against about 5% below in Britain.**

Britain's banks did not fail, it let the pound fall and cut its interest rate, and by 1934 its output was above the level of 1929. Germany fell much further and then grew fast after 1933, when the new government spent heavily on public works and, more and more, on weapons, behind the same exchange controls that had been put in place in 1931. Austria had the slowest recovery of the three: its output was still about a fifth below 1929 in 1935, and it only got close to that level in 1938, the year Germany annexed it.

The decades after the Second World War made up for all of it. In 2025 Austria's real output was more than nine times its level of 1929, Britain's eight and a half times and Germany's seven and a half times.

## Then and Now: In 2023 the Swiss Rescued Credit Suisse in a Weekend

In March 2023 another old bank with nearly the same name was in trouble. Credit Suisse had been founded in Zurich in 1856 as the Schweizerische Kreditanstalt, a year after the Creditanstalt in Vienna. It had lost money and clients for years, and when Silicon Valley Bank failed in California on 10 March, investors and clients turned on the weakest large bank in Europe. Within a week its shares had lost almost a third of their value. On Sunday 19 March the Swiss government announced that UBS would take over Credit Suisse, with a state guarantee against part of the losses and loans from the Swiss National Bank behind it:[^swiss]

{% capture code_2023 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CS", "UBS", "EUFN", "KRE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-03-01", end_date="2023-06-30", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Adj Close"]
prices.index = prices.index.astype(str)

# closing price of 8 March 2023, before Silicon Valley Bank's troubles, at 100
prices = prices / prices.loc["2023-03-08"] * 100
```
{% endcapture %}
{% include ft-chart.html id="ebc-2023" src="/assets/data/article-charts.json" label="Shares of Credit Suisse, UBS, European banks and US regional banks, daily from 1 March to 30 June 2023, 8 March 2023 = 100" code=code_2023 mcp="What were the daily adjusted closing prices of CS, UBS, EUFN and KRE from 1 March to 30 June 2023, set to 100 on 8 March 2023, and how far did each fall by 20 March 2023?" %}

**By the middle of April the shares of European banks were back where they had been before Silicon Valley Bank failed.**

The run stopped at Credit Suisse because the rescue was agreed before markets opened on Monday, by one government, with a central bank that could lend as many francs as were needed. In 1931 the help for Austria came in small amounts over weeks and depended on politics between France and Germany, and every week of delay gave lenders time to move to the next country. American regional banks did not recover in the same way in 2023, and First Republic failed on 1 May, which shows that a quick rescue in one place doesn't fix banks with the same weakness elsewhere.

For a professional, the figures that warned in 1931 are the ones to watch in any run of this kind. The first is how much of a country's or a bank's funding is short term and owed to foreigners, and how fast those deposits and reserves are leaving. The second is whether the government and central bank that could stop a run are able to act within days, as the Swiss did, or need weeks of talks between countries, as Austria and Germany did.

[^schubert]: [Aurel Schubert, The Credit-Anstalt Crisis of 1931, Cambridge University Press, 1991](https://doi.org/10.1017/CBO9780511664632){:target="_blank"}
[^hoover]: [Herbert Hoover, Statement announcing the proposal of the moratorium on intergovernmental debts, 21 June 1931, The American Presidency Project](https://www.presidency.ucsb.edu/documents/statement-announcing-the-proposal-the-moratorium-intergovernmental-debts){:target="_blank"}
[^schnabel]: [Isabel Schnabel, "The German Twin Crisis of 1931", The Journal of Economic History, 2004](https://doi.org/10.1017/S0022050704002980){:target="_blank"}
[^accominotti]: [Olivier Accominotti, "London Merchant Banks, the Central European Panic, and the Sterling Crisis of 1931", The Journal of Economic History, 2012](https://doi.org/10.1017/S0022050711002427){:target="_blank"}
[^swiss]: [Swiss Federal Council, "Federal Council welcomes and supports UBS takeover of Credit Suisse", 19 March 2023](https://www.admin.ch/gov/en/start/documentation/media-releases.msg-id-93793.html){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for yearly exports, consumer price inflation, unemployment rates and real GDP of Austria, Germany and the United Kingdom from 1925 to 1938, real GDP to 2025, and the years in which banking crises began in each country. Daily share prices of Credit Suisse, UBS and two exchange-traded funds of bank shares from 1 March to 30 June 2023 are from FinancialModelingPrep. The size of the Creditanstalt's loss is from Aurel Schubert's history of the crisis.

**How the series is built:** every macroeconomic series is yearly. Exports are in each country's own currency at the prices of the day. The banking crisis series marks the year in which the database dates the start of each crisis, so a country counts once per crisis. Real GDP and unemployment before 1950 are reconstructions by historians, made in different ways in each country. The share prices are those listed in New York and are adjusted for dividends.

**What I did to it:** I set exports and real GDP to 100 in 1929, the last year before the depression, and counted the countries where a banking crisis began in each year, in the world and in the 17 European countries in the database. The share prices are set to 100 at the close of 8 March 2023, the last day before Silicon Valley Bank's troubles became public.

**Limits:** yearly series cannot show the weeks between May and September 1931 in which the crisis spread, so the order of events comes from the histories cited. The database dates Germany's banking crisis from 1930, where most accounts put the run in July 1931. The comparison of output shows how the three countries came out of the crisis, and it cannot separate the banks from the other things that differed between them, such as the exchange rate, the budget and, in Germany after 1933, rearmament.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)) and share prices from FinancialModelingPrep. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Isabel Schnabel, "[The German Twin Crisis of 1931](https://doi.org/10.1017/S0022050704002980){:target="_blank"}" (The Journal of Economic History, 2004, vol. 64, no. 3), on how the run on the mark and the run on the banks fed each other. Olivier Accominotti, "[London Merchant Banks, the Central European Panic, and the Sterling Crisis of 1931](https://doi.org/10.1017/S0022050711002427){:target="_blank"}" (The Journal of Economic History, 2012, vol. 72, no. 1), on how the crisis reached London. Aurel Schubert, [The Credit-Anstalt Crisis of 1931](https://doi.org/10.1017/CBO9780511664632){:target="_blank"} (Cambridge University Press, 1991), the standard history of the Austrian side.

{% include ft-charts-script.html %}
