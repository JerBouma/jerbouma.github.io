---
title: "China's Reserves Fell From $4 Trillion to $3 Trillion"
seo_title: "China's Foreign Reserves 2014 to 2016: Why a Trillion Dollars Left"
date: 2038-04-20 15:00:00 +0200
last_modified_at: 2038-04-20
permalink: /articles/china-reserves-2014
excerpt: "China's foreign currency reserves peaked at $3.99 trillion in June 2014 and fell below $3 trillion by January 2017, while the country was still earning a trade surplus every year."
description: "Why China's foreign exchange reserves fell from $3.99 trillion in 2014 to below $3 trillion in 2017: capital outflows, the yuan's defence and the capital controls that stopped it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For fifteen years China bought dollars to keep its currency from rising. Then the money started to leave, and Beijing found out what its famous pile was really for."
cover:
  image: /assets/images/articles/china-reserves-2014/cover.jpg
  alt: "The Yangshan deep-water container port near Shanghai, with a long row of red and white cranes along the quay and stacks of shipping containers under a hazy sky."
  credit: "Yangshan port containers, photo by Reb42, CC BY 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Yangshan-Port-Containers.jpg"
  position: "50% 50%"
  creator: "Reb42"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

In November 2013 Yi Gang, the deputy governor of the People's Bank of China who also ran the agency that manages its foreign currency, told an audience in Beijing that "it's no longer in China's favour to accumulate foreign-exchange reserves."[^yi] China held more of them than any country ever had, and it kept adding for another half year. At the end of June 2014 its foreign currency reserves reached $3.99 trillion.[^cnbc] Two and a half years later they had fallen below $3 trillion.

Where did a trillion dollars go in a country that kept selling far more to the world than it bought? Part of it was lost in value as the dollar rose, but most of it was sold, to Chinese companies and households who wanted dollars and to foreign lenders who wanted to be repaid. Reserves are a country's buffer for exactly that moment, when money that came in starts to leave. I follow the episode with the World Bank's figures for reserves, the Global Macro Database's current account and the Bank for International Settlements' daily exchange rates, 2000 to 2025.

## A Pile Built From Dollars Nobody Was Allowed to Keep

After China joined the World Trade Organization in 2001, its exports grew faster than almost anyone had expected, and [exports rose to more than a third of its economy](/articles/china-wto-accession). Each container that left a port like Yangshan brought dollars back. Chinese exporters could not hold on to most of them: they sold them to their banks for yuan, and the banks sold them on to the central bank. Until July 2005 the yuan was pegged to the dollar, and after that it was allowed to rise only slowly. To keep it there, the People's Bank of China bought every dollar the market did not want, and from the middle of the decade money from abroad, betting on a stronger yuan, came on top of the trade surplus:

{% capture code_build %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

# total reserves including gold, from millions to US dollars
reserves = economics.get_foreign_exchange_reserves(countries="China") * 1_000_000
```
{% endcapture %}
{% include ft-chart.html id="crf-build" src="/assets/data/article-charts.json" label="China's total reserves including gold at the end of each year, 2000 to 2014 and 2000 to 2025" code=code_build mcp="What were the total reserves including gold of China at the end of each year from 2000 to 2025 according to the World Bank?" %}

**In fourteen years China's reserves grew more than twentyfold, to almost $4 trillion.**

Most of the pile was invested in safe government bonds, above all American Treasuries, at low interest. That is what Yi Gang meant. The central bank paid for the dollars with yuan it created, and then had to pull that money back out of the economy by selling its own bills and by making banks hold more in reserve, which cost it more than the Treasuries earned. On top of that, the pile lost value in yuan every time the yuan rose. By 2013 the reserves had become less a safety margin and more a side effect of holding the yuan down.

At the end of 2025 China's reserves including gold were worth $3.75 trillion, helped by a gold price that climbed sharply that year. Its foreign currency alone stood at $3.36 trillion in December 2025, still about a sixth below the peak of June 2014.[^safe2025]

## The Bet on a Stronger Yuan Came to an End

For almost nine years after the peg ended, anyone who held yuan had made money. Chinese companies borrowed in dollars, which was cheap, and held yuan, which rose and paid more interest. Money also came in through Hong Kong, where people and companies built up deposits in yuan. All of that rested on one expectation, and in 2014 it began to change:

{% capture code_yuan %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2017-12-31")

rates = economics.get_exchange_rates(countries="China", period="daily")
rates.index = pd.PeriodIndex(rates.index).to_timestamp()
yuan = rates["China"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="crf-yuan" src="/assets/data/article-charts.json" label="Yuan per US dollar, daily, 2012 to 2017" code=code_yuan mcp="How many yuan did one US dollar cost on each day from January 2012 to December 2017 according to the BIS daily exchange rates?" %}

**The yuan was at its strongest in January 2014 and about 15% weaker three years later.**

Three things turned at once. China's economy slowed, and its property market with it. The American economy recovered faster than Europe and Japan, and investors expected the Federal Reserve to raise its interest rate first, which pulled money into the dollar. Next to that, in the spring of 2014 the central bank let the yuan slip for a few months, as a warning to those who thought it could only go up. For a company with dollar debts and yuan income, the safe bet had become a risk, and the sensible thing to do was to pay the dollars back.

The best-known moment came a year and a half later. In August 2015 the central bank changed how it set the yuan's daily rate, and the yuan fell by almost 2% in a day, [a small step that shook markets around the world](/articles/china-devaluation-2015). It turned a slow flow out of the country into a rush.

## The Trade Surplus Kept Coming and the Reserves Still Fell

The strange thing about China's reserves in 2015 and 2016 is that the country was still earning dollars. It sold far more goods than it bought in both years. When reserves fall while a country earns a surplus, the money must be leaving through other doors: loans repaid, deposits moved abroad, companies and families buying assets outside the country. The surplus and the change in the reserves, year by year:

{% capture code_flows %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2004-01-01", end_date="2019-12-31")

# current account in US dollars and the change in reserves over each year, both from millions to dollars
balance = economics.get_current_account_balance(countries="China", usd=True) * 1_000_000
reserves = economics.get_foreign_exchange_reserves(countries="China") * 1_000_000
change = reserves.diff()
```
{% endcapture %}
{% include ft-chart.html id="crf-flows" src="/assets/data/article-charts.json" label="China's current account balance and the change in its reserves over each year, 2005 to 2019" code=code_flows mcp="What was China's current account balance in US dollars in each year from 2005 to 2019, and how much did its total reserves including gold change over each of those years according to the World Bank?" %}

**In 2015 China earned a surplus of close to $300 billion, and its reserves still fell by about $500 billion.**

Some of that fall was not spending at all. The reserves are counted in dollars, and the euros and yen in them were worth fewer dollars as the dollar rose. But the agency that manages the reserves, which counts only actual sales, put them at about $340 billion in 2015, and in 2016 they were larger still.[^safe2015] Economists at the Bank for International Settlements followed the money that left through the banks in the second half of 2015. Chinese firms paid down their dollar debts, and deposits in yuan outside the mainland, most of them in Hong Kong, shrank. Both mattered more, in their reading, than investors selling Chinese assets in a panic.[^bis]

That makes the drain easier to understand. The money that had come in to bet on the yuan was now going home, and it left in dollars that only the central bank could supply. Every dollar it sold kept the yuan from falling faster, and every dollar sold made the next buyer a little more nervous.

## Closing the Doors Stopped the Drain

By the end of 2016 Beijing changed tactics. Instead of selling ever more dollars, it made them harder to get. According to reports, the foreign exchange agency began to check transfers abroad of $5 million or more, regulators looked hard at Chinese companies buying firms overseas, and from January 2017 anyone changing yuan into dollars had to state what the money was for, even within the yearly allowance of $50,000.[^controls] The reserves had never been close to running out:

{% capture code_cover %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

cover = economics.get_reserves_import_cover(countries="China")
```
{% endcapture %}
{% include ft-chart.html id="crf-cover" src="/assets/data/article-charts.json" label="China's total reserves in months of imports, 2000 to 2025" code=code_cover mcp="How many months of imports could China's total reserves pay for in each year from 2000 to 2025 according to the World Bank?" %}

**At the end of 2016 China's reserves could still pay for about 17 months of imports, more than five times the usual rule of thumb.**

Import cover is the simplest test of whether a country can pay its way if foreign money dries up, and the usual rule asks for three months. By that test China was in no danger. But imports were never what the reserves had to cover. Chinese households and companies held trillions of yuan in bank deposits, and if even a small part of that had tried to leave, the pile would have shrunk far faster. That is my reading of why Beijing stopped near $3 trillion. It still had plenty, and it did not want to find out how quickly the rest could go. The controls worked. In 2017 the reserves grew again and the yuan rose.

## Then and Now: In 2022 the Yuan Fell as Far and the Reserves Held

Five years later the yuan came under the same kind of pressure. From March 2022 the Federal Reserve raised its interest rate faster than it had in forty years, while China's central bank was cutting rates and Shanghai was locked down for two months in the spring against the pandemic. Money moved into the dollar once more:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(countries="China", period="daily")
rates.index = pd.PeriodIndex(rates.index).to_timestamp()
yuan = rates["China"].dropna()

# both falls from the yuan's strongest day, that day = 100, by trading days
from_2014 = yuan.loc["2014-01-14":].iloc[:801]
from_2022 = yuan.loc["2022-02-28":].iloc[:801]
both = pd.DataFrame(
    {
        "From 14 January 2014": (from_2014 / from_2014.iloc[0] * 100).to_numpy(),
        "From 28 February 2022": (from_2022 / from_2022.iloc[0] * 100).to_numpy(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="crf-then" src="/assets/data/article-charts.json" label="Yuan per US dollar, daily, 2021 to 2023, and both falls by trading days from the strongest day" code=code_then mcp="Using the BIS daily exchange rates, how many yuan did one US dollar cost on each day from January 2021 to December 2023, and how far did the yuan fall against the dollar in the 800 trading days after 14 January 2014 and after 28 February 2022?" %}

**The yuan lost about as much as it had after 2014, and this time China's reserves ended 2023 higher than two years before.**

The central bank defended the yuan with quieter tools. In September 2022 it cut the share of their foreign currency deposits that banks had to set aside, which put dollars into the market,[^rrr] and the large state-owned banks were seen selling dollars in the autumn when the yuan was weakest.[^banks] The reserves fell by about $120 billion in 2022, much of it the lower value of bonds as interest rates rose around the world, and they were back above the level of the end of 2021 a year later. Flat reserves do not prove that nobody sold dollars, since the state banks hold dollars of their own. Even so, the drain of 2015 did not come back. The controls of 2017 were still in place, and this time everyone could see the cause, higher American interest rates, instead of wondering what China knew about its own economy.

A pile built by holding a currency down is spent quickly once the people who brought the money in want it back, and it is the expectation of where the currency goes that decides how fast. For a managed currency I would watch the gap between the current account and the change in reserves first, since a surplus with falling reserves means money is leaving, and then the rules on moving money out, which in China's case decided when the drain stopped.

[^yi]: [Euromoney, FX investors should look east: China could taper before the Fed, November 2013](https://www.euromoney.com/article/b12kjqy6385jwd/fx-investors-should-look-east-china-could-taper-before-the-fed){:target="_blank"}
[^cnbc]: [CNBC, A $3 trillion burden or a blessing? Beijing changes its attitude about its forex stockpile, 30 November 2016](https://www.cnbc.com/2016/11/30/a-3-trillion-burden-or-a-blessing-beijing-changes-its-attitude-about-its-forex-stockpile.html){:target="_blank"}
[^safe2025]: [State Administration of Foreign Exchange, China's foreign exchange reserves at the end of December 2025, 7 January 2026](https://www.safe.gov.cn/en/2026/0107/2382.html){:target="_blank"}
[^safe2015]: [State Administration of Foreign Exchange, spokesperson on the balance of payments in 2015, 14 March 2016](https://www.safe.gov.cn/en/2016/0314/1193.html){:target="_blank"}
[^bis]: [Robert McCauley and Chang Shu, Dollars and renminbi flowed out of China, BIS Quarterly Review, March 2016](https://www.bis.org/publ/qtrpdf/r_qt1603u.htm){:target="_blank"}
[^controls]: [Caixin, Five things to know about personal forex purchases in China, 3 January 2017](https://www.caixinglobal.com/2017-01-03/five-things-to-know-about-personal-forex-purchases-in-china-101032939.html){:target="_blank"}
[^rrr]: [People's Daily, China's central bank to cut forex reserve requirement ratio by 2 percentage points, 6 September 2022](https://en.people.cn/n3/2022/0906/c90000-10143718.html){:target="_blank"}
[^banks]: [Reuters via The Star, Chinese banks sell US dollars to support yuan, 27 October 2022](https://www.thestar.com.my/business/business-news/2022/10/27/chinese-banks-sell-us-dollars-to-support-yuan){:target="_blank"}

### Data and method

**Source:** total reserves including gold and total reserves in months of imports from the World Bank, which takes them from the IMF's International Financial Statistics, 2000 to 2025; the current account balance in US dollars from the Global Macro Database of Müller, Xu, Lehbib and Chen, 2005 to 2019; and daily exchange rates of the yuan against the US dollar from the Bank for International Settlements, 2012 to 2025.

**How the series is built:** reserves are the stock at the end of each year in US dollars, including foreign currency, gold, special drawing rights and the reserve position in the IMF. Import cover divides that stock by a month of imports of goods and services. The exchange rate is yuan per dollar, so a higher number is a weaker yuan.

**What I did to it:** I converted reserves and the current account from millions to dollars, and took the change in reserves as the difference between two year-ends. For the last chart I set the yuan to 100 on its strongest day, 14 January 2014 and 28 February 2022, and counted 800 trading days from each.

**Limits:** year-end figures miss the monthly peak of June 2014 and the low of January 2017, which come from the State Administration of Foreign Exchange and count foreign currency only. The change in the reserves includes changes in value, so it is larger or smaller than the actual sales; the agency's own sales figures are in the text. Part of China's dollar holdings sits with state banks and is not counted as reserves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the World Bank, Global Macro Database and BIS data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert McCauley and Chang Shu, "[Dollars and renminbi flowed out of China](https://www.bis.org/publ/qtrpdf/r_qt1603u.htm){:target="_blank"}" (BIS Quarterly Review, March 2016), on who took the money out. Maurice Obstfeld, Jay Shambaugh and Alan Taylor, "[Financial Stability, the Trilemma, and International Reserves](https://www.aeaweb.org/articles?id=10.1257/mac.2.2.57){:target="_blank"}" (American Economic Journal: Macroeconomics, 2010), on why countries with open banking systems hold far more reserves than their imports alone would ask for.

{% include ft-charts-script.html %}
