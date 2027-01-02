---
title: "Global Imbalances Before 2008: Who Lent America the Money"
seo_title: "Global Imbalances Before 2008: The US Deficit and Who Paid"
date: 2037-11-17 15:00:00 +0100
last_modified_at: 2037-11-17
permalink: /articles/global-imbalances-2008
excerpt: "In 2006 the United States spent almost 6% more than it earned and borrowed the rest from China, Japan, Germany and the oil exporters. The run on the dollar that many expected never came."
description: "Global imbalances before 2008: how the US current account deficit reached 6% of GDP, who financed it, why the dollar did not crash and where the balances stood in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For years before the financial crisis the richest country in the world borrowed from much poorer ones. Economists argued about why, and many expected it to end with a collapse of the dollar."
cover:
  image: /assets/images/articles/global-imbalances-2008/cover.jpg
  alt: "Aerial photograph of the port of Bremerhaven in Germany, with a long quay of container cranes and stacked containers along the river, car carriers in the docks and car parks full of new cars waiting for export."
  credit: "Aerial image of the Bremerhaven container terminal, Carsten Steger, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_image_of_the_Bremerhaven_container_terminal_(view_from_the_southeast).jpg"
  position: "50% 45%"
  creator: "Carsten Steger"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On 10 March 2005 Ben Bernanke, then a governor of the Federal Reserve, gave a lecture to the Virginia Association of Economists in Richmond about a puzzle. The United States, the richest large economy in the world, was borrowing more than $600 billion a year from abroad, and a growing part of that money came from developing countries such as China. Most people blamed American spending. Bernanke looked the other way, at the rest of the world, where in his words a "global saving glut" had appeared in the previous eight to ten years.[^bernanke]

How did America's deficit and the surpluses on the other side grow so large before 2008, and did they end the way people feared? The deficit reached almost 6% of GDP in 2006, and it was financed by China, Japan, Germany and the oil exporters at the same time. The collapse of the dollar that many economists warned about never came: the crisis arrived through banks and mortgages instead, and when it did the dollar rose. It matters because a country that spends more than it earns depends every year on foreigners who are willing to buy its bonds, shares and houses. I follow the current account balances in the Global Macro Database from 1996 to 2008, and America's net foreign assets in the statistics of the International Monetary Fund.

## America Spent More Than It Earned

The current account is what a country earns from the rest of the world, through its exports and its income from abroad, minus what it spends there. A deficit means it buys more than it sells and borrows the difference. In the late 1990s the American deficit came from a boom in investment, as companies spent heavily on computers and the internet. After 2001 it came from the government, which cut taxes and paid for wars in Afghanistan and Iraq, and from households, who saved less and less of their income while house prices rose. On the other side of the world, the countries hit by [the Asian financial crisis of 1997](/articles/asian-financial-crisis-1997) had learned that borrowing from abroad could end in a run on their currency, and they started to save instead. China joined the World Trade Organization in December 2001, and [its exports took off](/articles/china-wto-accession). Within a few years the balances had moved far apart:

{% capture code_balances %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2008-12-31")

balances = economics.get_current_account_balance_to_gdp_ratio(countries=["United States", "China", "Germany"])
```
{% endcapture %}
{% include ft-chart.html id="gim-balances" src="/assets/data/article-charts.json" label="Current account balance of the United States, China and Germany as a percentage of GDP, 1996 to 2008" code=code_balances mcp="According to the Global Macro Database, what was the current account balance as a share of GDP of the United States, China and Germany in each year from 1996 to 2008?" %}

**In 2006 the American deficit was almost 6% of GDP, close to four times its size ten years earlier.**

Germany's path is the least known of the three. In the late 1990s it ran a small deficit, as it paid for the rebuilding of the east after reunification. Then its companies held down wages for years and sold machines and cars to the rest of the world, while Germans spent little at home, and by 2007 its surplus, as a share of its economy, was larger than Japan's. A deficit doesn't have to be a problem. A country that borrows to build factories can pay the money back from what those factories produce. The worry about America was that it borrowed to consume and to buy houses.

## Oil Exporters Lent About as Much as China

Bernanke's point was that the money came from many places at once. Japan had run a surplus for decades, and as late as 2005 it was larger than China's. The oil price climbed year after year from 2003, and countries such as Saudi Arabia, Russia and Norway earned far more than they could spend. In dollars, the surpluses stacked up against the American deficit:

{% capture code_lenders %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2008-12-31")

countries = ["United States", "China", "Japan", "Germany", "Saudi Arabia", "Russia", "Norway"]
share_of_gdp = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
gdp_in_dollars = economics.get_gross_domestic_product(countries=countries, usd=True)

# the balance in billions of dollars: its share of GDP times GDP in millions of dollars
balances = share_of_gdp * gdp_in_dollars / 1000
balances["Japan, Germany"] = balances[["Japan", "Germany"]].sum(axis=1)
balances["Oil exporters"] = balances[["Saudi Arabia", "Russia", "Norway"]].sum(axis=1)
balances = balances[["United States", "China", "Japan, Germany", "Oil exporters"]]
```
{% endcapture %}
{% include ft-chart.html id="gim-lenders" src="/assets/data/article-charts.json" label="Current account balances in billions of dollars of the United States, China, Japan and Germany, and Saudi Arabia, Russia and Norway, 1996 to 2008" code=code_lenders mcp="According to the Global Macro Database, what were the current account balances in US dollars of the United States, China, Japan, Germany, Saudi Arabia, Russia and Norway in each year from 1996 to 2008?" %}

**In 2006 Saudi Arabia, Russia and Norway together had a surplus of about $260 billion, more than China's.**

China became the largest single lender only in 2006, and by 2008 its surplus was more than $400 billion. Much of it ended up with its central bank, which bought dollars to keep the yuan from rising and put them into American government bonds. That is why the debate about global imbalances so often turned into a debate about China. The data shows a wider group, with Japan and its ageing population, Germany as Europe's largest exporter and a handful of oil states. Each of them saved more than it invested at home and sent the rest to the American market, which was deep enough to take it.

## The Dollar Slid Instead of Crashing

Many economists expected this to end badly for the dollar. If foreigners one day stopped buying American assets, the deficit would have to close quickly, and only a much cheaper dollar could make American exports cheap enough to do that. Maurice Obstfeld and Kenneth Rogoff, two of the best-known economists in the field, wrote in 2005 that the deficit was "an all-time record" and that closing it could take sharp moves in the exchange rate.[^or] The dollar did lose value, but slowly, and when the crisis came it went the other way:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2012-12-31")

dollar = economics.get_real_effective_exchange_rate(countries="United States")
```
{% endcapture %}
{% include ft-chart.html id="gim-dollar" src="/assets/data/article-charts.json" label="Real effective exchange rate of the US dollar, 1995 to 2012" code=code_dollar mcp="According to the Global Macro Database, what was the real effective exchange rate of the United States in each year from 1995 to 2012?" %}

**From its high in 2001 to 2008 the dollar lost about a fifth of its value against the currencies of America's trading partners, and in 2009 it was stronger again.**

When Lehman Brothers failed in September 2008, investors all over the world sold what they could and bought American Treasury bonds, the asset they trusted most in a panic. So the country at the centre of the crisis saw its currency rise. The damage came through American mortgages instead, and through the banks that had bought them with borrowed money.

Many of those banks were European. Europe as a whole had no large surplus, but its banks borrowed dollars and used them to buy American mortgage securities that looked safe, a point made in a study by Bernanke and three Fed economists in 2011.[^ifdp] Claudio Borio and Piti Disyatat of the Bank for International Settlements went further and argued that net balances like these say little about the crisis, because it was the gross flows, the money banks lent and borrowed across borders in both directions, that built up the credit boom.[^bis] My reading is that both are right in part. The surpluses helped keep long-term interest rates low, which I wrote about in [the article on the housing bubble](/articles/us-housing-bubble-2008), but the banks turned that cheap money into the loans that failed.

## America's Debts Grew Far Less Than Its Borrowing

Years of deficits should leave a country deep in debt to the rest of the world. The measure for that is the net international investment position: everything Americans own abroad, such as foreign shares, companies and bonds, minus everything foreigners own in America. Before the crisis it did something unexpected:

{% capture code_position %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2025-12-31")

position = economics.get_net_international_investment_position_to_gdp_ratio(countries="United States", period="yearly")
balances = economics.get_current_account_balance_to_gdp_ratio(countries="United States")

# the deficits of 2002 to 2007 added up, as a share of a year's GDP
borrowed = balances.loc["2002":"2007"].sum()
```
{% endcapture %}
{% include ft-chart.html id="gim-position" src="/assets/data/article-charts.json" label="Net international investment position of the United States as a percentage of GDP, 1996 to 2008 and 1996 to 2025" code=code_position mcp="According to the IMF, what was the net international investment position of the United States as a share of GDP at the end of each year from 1996 to 2025, and what were its current account balances from 2002 to 2007?" %}

**From 2002 to 2007 America borrowed almost a third of a year's GDP from abroad, and its net debt to the rest of the world still shrank.**

The reason is what the two sides owned. Foreigners held mostly American bonds, which pay little and are fixed in dollars. Americans held more shares and companies abroad, which rose in value in those years, and every fall of the dollar made them worth more in dollars. Pierre-Olivier Gourinchas and Hélène Rey called America a "world venture capitalist" that earns more on its foreign assets than it pays on its debts.[^gr] In 2008 the same effect ran the other way, as foreign stock markets fell and the dollar rose, and the net position went from about minus 9% to about minus 27% of GDP in a single year.

After that, the debt kept growing. At the end of 2025 foreigners owned American assets worth about 71% of GDP more than what Americans owned abroad.

## Then and Now: The Deficit Widened Again After the Pandemic

The imbalances shrank after 2008, as Americans saved more and the oil price fell back. The next widening came with the pandemic. From 2020 the American government spent heavily to support incomes, households bought far more goods from abroad, and the deficit grew again. On the other side, China's surplus rose as its factories sold more abroad while spending at home stayed weak after the fall of its property market, and the oil exporters dropped out of the picture:

{% capture code_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

countries = ["United States", "China", "Japan", "Germany", "Saudi Arabia", "Russia", "Norway"]
share_of_gdp = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
gdp_in_dollars = economics.get_gross_domestic_product(countries=countries, usd=True)

# the balance in billions of dollars: its share of GDP times GDP in millions of dollars
balances = share_of_gdp * gdp_in_dollars / 1000
balances["Japan, Germany"] = balances[["Japan", "Germany"]].sum(axis=1)
balances["Oil exporters"] = balances[["Saudi Arabia", "Russia", "Norway"]].sum(axis=1)
balances = balances[["United States", "China", "Japan, Germany", "Oil exporters"]]
```
{% endcapture %}
{% include ft-chart.html id="gim-now" src="/assets/data/article-charts.json" label="Current account balances in billions of dollars of the United States, China, Japan and Germany, and Saudi Arabia, Russia and Norway, 2019 to 2025" code=code_now mcp="According to the Global Macro Database, what were the current account balances in US dollars of the United States, China, Japan, Germany, Saudi Arabia, Russia and Norway in each year from 2019 to 2025, and as a share of GDP?" %}

**In 2024 the American deficit passed a trillion dollars for the first time, but at 4% of GDP it was still smaller than in 2006.**

The American economy was far larger in 2024 than in 2006, so the same number of dollars weighed less. In 2025 the American deficit was 3.6% of GDP, China's surplus 3.8% and Germany's 4.5%. Measured in dollars, China's surplus of about $735 billion was the largest in this data since 1996, well above its level of 2008.

For a professional watching for the next adjustment, the current account is only the start. The series I would watch next to it are the net investment position, who is buying American Treasury bonds, and the dollar. Before 2008 the deficit was financed without trouble for years, and the losses came from the mortgages the money paid for.

[^bernanke]: [Ben S. Bernanke, "The Global Saving Glut and the U.S. Current Account Deficit", Sandridge Lecture, Virginia Association of Economists, Richmond, 10 March 2005 (Federal Reserve Board)](https://www.federalreserve.gov/boarddocs/speeches/2005/200503102/){:target="_blank"}
[^or]: [Maurice Obstfeld and Kenneth Rogoff, "Global Current Account Imbalances and Exchange Rate Adjustments" (Brookings Papers on Economic Activity, 2005, No. 1)](https://www.brookings.edu/articles/global-current-account-imbalances-and-exchange-rate-adjustments/){:target="_blank"}
[^ifdp]: [Ben S. Bernanke, Carol Bertaut, Laurie Pounder DeMarco and Steven Kamin, "International Capital Flows and the Returns to Safe Assets in the United States, 2003-2007" (Federal Reserve, International Finance Discussion Papers 1014, 2011)](https://www.federalreserve.gov/pubs/ifdp/2011/1014/default.htm){:target="_blank"}
[^bis]: [Claudio Borio and Piti Disyatat, "Global imbalances and the financial crisis: Link or no link?" (BIS Working Papers 346, 2011)](https://www.bis.org/publ/work346.htm){:target="_blank"}
[^gr]: [Pierre-Olivier Gourinchas and Hélène Rey, "From World Banker to World Venture Capitalist: US External Adjustment and the Exorbitant Privilege" (NBER Working Paper 11563, 2005)](https://www.nber.org/papers/w11563){:target="_blank"}

### Data and method

**Source:** the current account balances as a share of GDP, GDP in US dollars and the real effective exchange rate of the dollar come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly from 1995 to 2025. The net international investment position of the United States comes from the International Monetary Fund, at the end of each year from 1996 to 2025.

**How the series is built:** the current account is the balance of trade in goods and services plus the net income and transfers from abroad, as a share of nominal GDP. The net international investment position is the value of the foreign assets of American residents minus their foreign liabilities, at market prices where they exist, against GDP. The real effective exchange rate weighs the dollar against the currencies of America's trading partners by trade and corrects for differences in inflation. Higher means a stronger dollar.

**What I did to it:** the balances in dollars are the share of GDP times GDP in current US dollars, divided by 1,000 to turn millions into billions. Japan and Germany are added together, and so are Saudi Arabia, Russia and Norway. The amount borrowed from 2002 to 2007 is the sum of the six yearly deficits as a share of GDP, about 31% of a year's output.

**Limits:** the world's current accounts should add up to zero but never do in the statistics, and the seven countries shown leave out other large savers such as South Korea, Switzerland and the Gulf states besides Saudi Arabia. Dollar amounts are not adjusted for inflation, so they compare only within each chart's period. Across decades the share of GDP is the better measure. The figures for 2025 are first estimates and may still be revised. The charts show where the money came from, not whether it caused the crisis. That part is the reading of the papers cited and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database and the IMF directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Maurice Obstfeld and Kenneth Rogoff, "[Global Imbalances and the Financial Crisis: Products of Common Causes](https://ideas.repec.org/p/cpr/ceprdp/7606.html){:target="_blank"}" (CEPR Discussion Paper 7606, 2009), on how low interest rates, cheap credit and the imbalances fed each other. Claudio Borio and Piti Disyatat's paper above, for the case that gross flows matter more than net balances.

{% include ft-charts-script.html %}
