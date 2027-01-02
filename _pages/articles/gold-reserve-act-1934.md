---
title: "Why Roosevelt Raised the Price of Gold to $35 in 1934"
seo_title: "Gold Reserve Act 1934: How the Dollar Devaluation Ended Deflation"
date: 2036-10-21 15:00:00 +0200
last_modified_at: 2036-10-21
permalink: /articles/gold-reserve-act-1934
excerpt: "In January 1934 Roosevelt fixed the price of gold at $35 an ounce, which cut the dollar to 59% of its old gold value. Prices that had fallen for four years had already turned when the dollar left gold the spring before, and shares rose by about 80% that summer."
description: "The Gold Reserve Act of 1934 and the dollar devaluation explained: gold went from $20.67 to $35, US prices stopped falling and share prices rose by about 80% in 1933."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a century a dollar had been worth a fixed weight of gold. In the worst year of the Depression a new president decided that it should be worth less, and then kept changing how much less."
cover:
  image: /assets/images/articles/gold-reserve-act-1934/cover.jpg
  alt: "A black and white photograph of President Franklin Roosevelt seated at his desk signing a bill, with five men in dark suits standing behind him, among them Treasury official Henry Morgenthau Jr. and the economist George Warren, 30 January 1934."
  credit: "President Franklin D. Roosevelt signs the Gold Reserve Act, 30 January 1934, Underwood & Underwood, Franklin D. Roosevelt Presidential Library and Museum, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Franklin_Delano_Roosevelt_signs_Gold_Bill_1934.jpg"
  position: "50% 30%"
  creator: "Underwood & Underwood"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 30 January 1934 Franklin Roosevelt signed the Gold Reserve Act, and the next day he set the price of gold at $35 an ounce. Since 1900 the law had fixed it at $20.67. From one day to the next a dollar was worth 59% of the gold it used to stand for.[^act] George Warren, the farm economist from Cornell behind the idea, stood behind the president's chair as he signed.

Why would a government make its own money worth less, and did it help? The data says the turn came before the $35 price itself. Consumer prices had fallen for four years, and they stopped falling in the spring of 1933, in the weeks in which Roosevelt cut the dollar loose from gold, while share prices rose by about 80% that spring and summer. The $35 price of January 1934 turned that into law. It matters for any country that has tied its money to something it can't print: as long as the tie holds, the central bank can't fight falling prices. I follow it with Robert Shiller's monthly US prices and share prices and the yearly prices and exchange rates of the Global Macro Database, 1929 to 1937.

## Gold Tied the Dollar's Hands

Under the gold standard the Federal Reserve had to hold gold worth at least 40% of the notes it issued, and it had to hand out gold at $20.67 an ounce to anyone who brought in a dollar.[^program] That promise came first. When gold flowed out, the Fed had to raise interest rates or watch its reserves run down, whatever the economy needed.

Between the autumn of 1929 and the spring of 1933 American consumer prices fell by about a quarter, which made every debt heavier for the farmers, home owners and companies that had borrowed at the old prices ([how the bank runs of those years ended in the 1933 bank holiday](/articles/bank-holiday-1933)). In early 1933 people at home and abroad expected the dollar to be devalued and swapped their dollars for gold, until the Federal Reserve Bank of New York could no longer honour its promise.

Roosevelt let go of gold in steps. On 20 April 1933 he banned gold exports and stopped the Treasury and the banks from changing dollars into gold. In May Congress allowed him to cut the gold content of the dollar by as much as half, and on 5 June it voided the clauses in contracts that promised payment in gold.[^program] People had also been ordered to hand in their gold coins. Prices turned within weeks:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# consumer prices with March 1933 at 100
cpi = shiller["Consumer Price Index"]
prices = (cpi / cpi.loc["1933-03"] * 100).loc["1932-01":"1935-12"]

inflation = economics.get_inflation_rate(countries="United States", period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="gra-prices" src="/assets/data/article-charts.json" label="US consumer prices by month from January 1932 to December 1935 with March 1933 at 100, and US inflation by year from 1920 to 2025" code=code_prices mcp="What was the US consumer price index in each month from January 1932 to December 1935 in Robert Shiller's stock market data, and what was the yearly US inflation rate from 1920 to 2025 in the Global Macro Database?" %}

**Consumer prices stopped falling in April 1933 and were about 5% higher by the end of that summer.**

After four years in which prices only went down, that was a sharp break. The banks had reopened only a month before, though, so the data can't say how much of the turn came from the gold decisions and how much from the end of the bank runs. Economic historians, from Milton Friedman and Anna Schwartz to Christina Romer, have concluded that letting go of gold sped up the recovery.[^program] A year in which prices fell became rare after the 1930s. In 2025, the last year in the data, US consumer prices rose by 2.7%.

## The Government Bought Gold at Ever Higher Prices

By the autumn the rise in prices had stalled, and Roosevelt turned to Warren. His idea was that the prices of wheat, cotton and other goods followed the price of gold, so a higher gold price would bring them back to their level of 1926. In October 1933 the Reconstruction Finance Corporation started to buy gold at prices that the government raised step by step.[^program] The Federal Reserve Bank of New York, which did the buying, debated whether it could ethically carry out a policy it thought wholly unsound, and only went ahead as an agent of the Treasury. Critics called the whole programme "completely immoral".

Switzerland, France and a few other countries still kept their currencies on gold, so a dollar that was worth less gold also bought fewer of their francs:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="1940-12-31")

rates = economics.get_exchange_rates(countries=["Switzerland", "United Kingdom"], period="yearly")
rates.index = rates.index.astype(str)

# the price of a dollar in Swiss francs and in pounds, with 1929 at 100
dollar = (rates / rates.loc["1929"] * 100).loc["1928":"1938"]

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")
```
{% endcapture %}
{% include ft-chart.html id="gra-dollar" src="/assets/data/article-charts.json" label="Price of a US dollar in Swiss francs and in pounds by year from 1928 to 1938 with 1929 at 100, and the price of gold in US dollars by month from 1960 to 2025" code=code_dollar mcp="According to the Global Macro Database, how many Swiss francs and how many pounds did one US dollar cost in each year from 1928 to 1938, and what was the monthly gold price in US dollars from January 1960 to December 2025 in the World Bank Pink Sheet?" %}

**In 1934 a dollar bought about 60% of the Swiss francs it had bought in 1929.**

That matches the new gold price almost exactly, since $20.67 is 59% of $35. Against the pound it went differently. Britain had left gold in September 1931, and by 1932 a dollar bought about 40% more pounds than in 1929, which made British goods cheap for Americans and American goods dear for the British. The devaluation took that advantage away again, and by 1934 the dollar was back at about its old value in pounds.

Within the United States the gold buying did less than Warren had promised. Consumer prices hardly moved between the end of the summer of 1933 and the signing of the Gold Reserve Act. The act put an end to the changes. It moved all monetary gold, including the gold of the Federal Reserve, to the Treasury, and Roosevelt fixed the new price by proclamation the next day. Of the profit the government made on its gold, $2 billion went into an Exchange Stabilization Fund that the Treasury could use to steer the dollar without the Federal Reserve. In Roosevelt's words, the aim was "to stabilize domestic prices and to protect the foreign commerce against the adverse effect of depreciated foreign currencies".[^act]

The $35 price lasted a long time. Other central banks could still change their dollars into gold at that price until 1971 ([the Nixon shock](/articles/nixon-shock-1971)), although the market price in London had already left it in 1968, after [the London gold pool](/articles/london-gold-pool-1968) gave up. In December 2025 an ounce of gold cost $4,309, about 120 times the price Roosevelt set.

## Shares Ran Ahead of Prices

Share prices moved first and by far the most. For a company, a cheaper dollar meant higher prices for what it sold, while its debts stayed the same in dollars:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1925-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

price = shiller["Price"]
cpi = shiller["Consumer Price Index"]

# after inflation, in dollars of December 2025
real_price = price * cpi.loc["2025-12"] / cpi

price = price.loc["1932-01":"1937-12"]
real_price = real_price.loc["1932-01":"1937-12"]
```
{% endcapture %}
{% include ft-chart.html id="gra-shares" src="/assets/data/article-charts.json" label="S&P Composite price index by month from January 1932 to December 1937, in dollars and after inflation" code=code_shares mcp="What was the S&P Composite price in each month from January 1932 to December 1937 in Robert Shiller's US stock market data, and what was it after inflation in dollars of December 2025?" %}

**From March to July 1933 the S&P Composite rose by about 80%.**

Most of that came in the weeks around the end of the gold link, when investors started to expect higher prices. After that, the gold buying of the autumn did not impress the market: shares fell back by about a sixth, and they only passed their level of February 1934, just after the Gold Reserve Act, in the summer of 1935. In February of that year the Supreme Court upheld the voiding of the gold clauses,[^program] which spared the government and many companies from paying their bond holders 69% more.

By February 1937 the index was almost three times its level of March 1933, and after inflation about two and a half times. That still left it about 40% below its peak of September 1929. A few months later the Federal Reserve and the Treasury tightened, and shares and the economy fell again in [the recession of 1937](/articles/recession-of-1937).

## Then and Now: The Czech Koruna Floor Moved Prices Slowly

In 2001 the economist Lars Svensson proposed what he called a foolproof way out of falling prices for a central bank whose interest rates are already at zero: devalue the currency, promise to hold it at the weaker rate and print as much money as needed to do so. The Czech National Bank tried a version of it. On 7 November 2013, with its interest rates at what it called technical zero and its forecasts pointing to a deflation-recession spiral, it promised to keep the koruna at 27 per euro or weaker and to intervene without limits.[^cnb] Inflation in the following years:

{% capture code_czech %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2018-12-31")

inflation = economics.get_inflation_rate(countries="Czechia", period="monthly")

# koruna per euro: koruna per dollar divided by euro per dollar
rates = economics.get_exchange_rates(countries=["Czechia", "Euro Area"], period="monthly")
koruna_per_euro = rates["Czech Republic"] / rates["Euro Area"]
```
{% endcapture %}
{% include ft-chart.html id="gra-czech" src="/assets/data/article-charts.json" label="Czech inflation and the Czech koruna per euro by month from January 2012 to December 2018" code=code_czech mcp="What was the monthly inflation rate of the Czech Republic from January 2012 to December 2018, and how many koruna did one euro cost in each month, based on the koruna and euro exchange rates against the US dollar?" %}

**Czech inflation stayed close to zero for three years and only reached 2% at the end of 2016.**

The koruna weakened by about a twentieth, far less than the dollar's 41% in 1933 and 1934, and the bank had to keep the floor much longer than it planned. In its own account, falling oil prices and falling prices in the euro area held inflation down, while the economy recovered and core inflation, which leaves out energy and food, rose above 1% from late 2014.[^cnb] The floor was ended on 6 April 2017 ([how the Swiss franc floor ended in 2015, and the Czech one after it](/articles/swiss-franc-unpeg-2015)).

Next to the size, the setting was different. In 1933 the dollar left a system that had forced prices down for four years, and nobody knew how far it would go, which is what made people expect higher prices. The Czech bank promised one level and showed exactly where its limit was. For a country that fights falling prices with its exchange rate, the series I would watch are inflation expectations, the change in import prices and the size of the move against the main trading partners. In 1933 all three moved at once, and in 2014 the move against the euro was small while prices abroad kept falling.

[^act]: [Federal Reserve History, Gold Reserve Act of 1934](https://www.federalreservehistory.org/essays/gold-reserve-act){:target="_blank"}
[^program]: [Federal Reserve History, Roosevelt's Gold Program](https://www.federalreservehistory.org/essays/roosevelts-gold-program){:target="_blank"}
[^cnb]: [Czech National Bank, Jan Filáček and Petr Král, A look back at the discontinued exchange rate commitment, Inflation Report II/2017](https://www.cnb.cz/en/monetary-policy/inflation-reports/boxes-and-annexes-contained-in-inflation-reports/A-look-back-at-the-discontinued-exchange-rate-commitment){:target="_blank"}

### Data and method

**Source:** the monthly US consumer price index and the S&P Composite are from Robert Shiller's US stock market data. The yearly US inflation rate and the yearly exchange rates of the Swiss franc and the pound against the dollar are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025). The gold price is the World Bank's monthly Commodity Price Data (the Pink Sheet), from 1960. Czech inflation is Eurostat's harmonised index of consumer prices and the koruna and euro rates against the dollar are the OECD's monthly averages.

**How the series is built:** Shiller's share prices are monthly averages of daily closes, without dividends, and his consumer price index is the US consumer price index of the Bureau of Labor Statistics. The exchange rates are yearly averages in units of each currency per dollar. Czech inflation is the change on the same month a year earlier.

**What I did to it:** I rebased consumer prices to March 1933, the month of the bank holiday, and the exchange rates to 1929. The share prices after inflation are the price index times the consumer price index of December 2025 over that of each month. The koruna per euro is the koruna per dollar divided by the euro per dollar.

**Limits:** monthly data can't separate the end of the gold link from the reopening of the banks and the other measures of the spring of 1933, which came at the same time. Yearly exchange rates smooth out the moves within 1933 and 1934, when the value of the dollar abroad moved from month to month.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data, the Global Macro Database, the Pink Sheet, Eurostat and the OECD directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Gauti Eggertsson, "[Great Expectations and the End of the Depression](https://www.aeaweb.org/articles?id=10.1257/aer.98.4.1476){:target="_blank"}" (American Economic Review, 2008), on how the end of the gold standard changed what people expected prices to do. Lars Svensson, "[The Zero Bound in an Open Economy: A Foolproof Way of Escaping from a Liquidity Trap](https://www.imes.boj.or.jp/research/papers/english/me19-s1-11.pdf){:target="_blank"}" (Bank of Japan, Monetary and Economic Studies, 2001), the proposal behind exchange rate floors such as the Czech one.

{% include ft-charts-script.html %}
