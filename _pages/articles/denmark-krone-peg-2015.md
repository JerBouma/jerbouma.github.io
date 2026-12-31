---
title: "Denmark's 2015 Krone Defence: Rates Cut to -0.75%"
seo_title: "The Danish Krone Peg in 2015: How Denmark Held the Line"
date: 2037-11-03 15:00:00 +0100
last_modified_at: 2037-11-03
permalink: /articles/denmark-krone-peg-2015
excerpt: "When Switzerland let its franc go in January 2015, money rushed into Denmark. The central bank cut its rate to -0.75%, bought foreign currency for 275 billion kroner and kept the krone where it was."
description: "The Danish krone peg in 2015: after the Swiss franc floor ended, Denmark cut rates to -0.75%, bought 275 billion kroner of foreign currency and stopped selling bonds."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Investors who had just watched Switzerland give up its currency floor bet that Denmark would be next. Copenhagen answered with negative interest rates, a pile of euros and a government that stopped borrowing."
cover:
  image: /assets/images/articles/denmark-krone-peg-2015/cover.jpg
  alt: "The headquarters of Danmarks Nationalbank in Copenhagen, a long block of dark glass with a wall of pale stone columns at one end, standing on a stone base with a row of young trees in front of it."
  credit: "Danmarks Nationalbank, Havnegade 5, Copenhagen, photo by Mahlum, 14 October 2007, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Danmarks_Nationalbank.jpg"
  position: "50% 50%"
  creator: "Mahlum"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 30 January 2015 Denmark's Ministry of Finance announced that it would stop selling government bonds until further notice. Denmark had plenty of buyers for its bonds. Money was pouring into the country, and every new bond gave investors one more reason to buy Danish kroner, which is exactly what Danmarks Nationalbank, the central bank, was trying to discourage when it asked for the stop.[^bonds] Two weeks earlier Switzerland had given up holding its franc down against the euro, and the markets were testing whether Denmark would let go of its own peg as well.

How did a small country keep its currency fixed to the euro when investors bet heavily that it would give way? It cut its interest rate below zero, to -0.75%, bought foreign currency for about 275 billion kroner in two months and kept the krone within a fraction of a percent of its fixed rate. By the summer the money was flowing out again. I follow the episode with the daily exchange rates and policy rates of the Bank for International Settlements from 1999 to 2025, and with the OECD's government bond yields for 2013 to 2016.

## Switzerland Let Go and Denmark Was Next in Line

For more than three years the Swiss National Bank had promised to sell as many francs as it took to keep a euro worth at least 1.20 francs. On the morning of 15 January 2015 it dropped that promise without warning, and the franc jumped against the euro within minutes ([the Swiss story is told here](/articles/swiss-franc-unpeg-2015)). A week later the European Central Bank announced that it would buy government bonds on a large scale, which pushed euro interest rates down further and weakened the euro. For anyone holding euros, a currency tied to the euro by a promise suddenly looked like a cheap bet.

Denmark was the obvious one to try. The two currencies took very different paths that winter:

{% capture code_swiss %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2014-12-01", end_date="2015-06-30")

dollar = economics.get_exchange_rates(countries=["Denmark", "Switzerland", "Euro Area"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# the price of a euro in kroner and in francs, 14 January 2015 = 100
euro = pd.DataFrame(
    {
        "Kroner per euro": dollar["Denmark"] / dollar["Euro Area"],
        "Swiss francs per euro": dollar["Switzerland"] / dollar["Euro Area"],
    }
).dropna()
euro = euro / euro.loc["2015-01-14"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dkp-swiss" src="/assets/data/article-charts.json" label="Price of a euro in Danish kroner and in Swiss francs, daily, December 2014 to June 2015, 14 January 2015 = 100" code=code_swiss mcp="Using the daily BIS exchange rates, how many Danish kroner and how many Swiss francs did a euro cost each day from December 2014 to June 2015, with both set to 100 on 14 January 2015?" %}

**The euro lost about a seventh of its value in francs in one day, and its price in kroner barely moved.**

Both currencies drew money from investors leaving the euro. Switzerland had decided that holding its floor cost more than it was worth. Denmark said from the first day that its peg would stay, and over the next few weeks it had to show that it meant it.

## A Peg Older Than the Euro

Denmark has fixed the krone since 1982, first to the D-mark and from 1999 to the euro. When the euro started, Denmark kept its own currency but joined the euro's exchange rate mechanism, ERM II, with a central rate of 7.46038 kroner per euro. The rules allow the krone to move 2.25% either side of that rate. Danmarks Nationalbank has never used much of that room:[^spange]

{% capture code_band %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

dollar = economics.get_exchange_rates(countries=["Denmark", "Euro Area"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# kroner per euro by month, next to the central rate and the ERM II band of 2.25%
krone = (dollar["Denmark"] / dollar["Euro Area"]).dropna()
krone = krone.groupby(krone.index.strftime("%Y-%m")).mean().to_frame("Kroner per euro")
krone["Central rate"] = 7.46038
krone["Weak edge of the band"] = 7.46038 * 1.0225
krone["Strong edge of the band"] = 7.46038 * 0.9775
```
{% endcapture %}
{% include ft-chart.html id="dkp-band" src="/assets/data/article-charts.json" label="Danish kroner per euro by month, 1999 to 2025, with the central rate and the ERM II band" code=code_band mcp="Using the daily BIS exchange rates, how many Danish kroner did a euro cost on average in each month from January 1999 to December 2025, and how far was that from the ERM II central rate of 7.46038?" %}

**In 27 years the monthly average of the krone never strayed more than about half a percent from its central rate.**

Denmark has no inflation target of its own: it keeps prices stable by tying its currency to that of a large, low-inflation neighbour, and lets the European Central Bank set the tone. That only works if nobody doubts the link. A peg that wobbles invites the kind of bets that [pushed the pound out of the European exchange rate mechanism in 1992](/articles/black-wednesday-1992), so the central bank keeps the krone close to the central rate at all times and moves its interest rate with the ECB's. In December 2025 a euro cost 7.47 kroner, a hundredth of a krone from the central rate.

## Four Rate Cuts in Three Weeks

The first defence was the interest rate. When money flows into a currency, a central bank can make holding it more expensive. The rate that mattered was the one on certificates of deposit, which is what Danish banks earn on the money they park at the central bank. It was already slightly negative, and Danmarks Nationalbank cut it on 19, 22 and 29 January and again on 5 February 2015, until it stood at -0.75%:[^dnrate]

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2014-01-01", end_date="2025-12-31")

policy = economics.get_central_bank_policy_rate(countries=["Denmark", "Euro Area", "Switzerland"], period="daily")
policy.index = pd.PeriodIndex(policy.index).to_timestamp()
policy = policy.ffill()

# daily from 2014 to 2016 and at the end of each month from 2014 to 2025
daily = policy.loc["2014-01-01":"2016-12-31", ["Denmark", "Switzerland"]]
month_end = policy.groupby(policy.index.strftime("%Y-%m")).last()
```
{% endcapture %}
{% include ft-chart.html id="dkp-rates" src="/assets/data/article-charts.json" label="Central bank policy rates of Denmark, Switzerland and the euro area, daily from 2014 to 2016 and by month from 2014 to 2025" code=code_rates mcp="What were the daily central bank policy rates of Denmark and Switzerland from January 2014 to December 2016, and the policy rates of Denmark, Switzerland and the euro area at the end of each month from 2014 to December 2025, according to the BIS?" %}

**In three weeks Denmark took its rate down to -0.75%, the same level as Switzerland.**

A negative rate means a bank pays to keep money at the central bank. For a foreign investor buying kroner, it took away the interest they would normally earn while waiting for the krone to rise. So the bet on a stronger krone cost money for every day it did not pay off.

Denmark kept the rate at -0.75% for almost a year. It raised it slightly, to -0.65%, in January 2016, and did not go above zero again until the ECB began raising rates in 2022. In December 2025 the Danish rate stood at 1.6%, with the ECB's deposit rate at 2%.

## The Central Bank Could Print Without Limit

Rate cuts alone did not stop the flow, so the central bank also sold kroner and bought foreign currency. Its governor, Lars Rohde, put it plainly in a speech that March: with the krone under pressure to rise, Danmarks Nationalbank "can sell unlimited amounts of kroner", because it creates them itself. Defending a currency that is falling is harder, as the reserves used to buy it back can run out. He also said that nearly two thirds of the extra demand for kroner came from inside Denmark, from insurers and pension funds among others.[^rohde]

The amounts were large for a country of under six million people. In January and February the central bank bought foreign currency for about 275 billion kroner, most of it in the days around the last rate cut, and its reserves rose from about 460 billion to 737 billion kroner.[^dnfeb] Stopping the sale of government bonds was the third step. The central bank expected it to bring down the interest rates on longer Danish bonds and so make them less attractive to buy with foreign money. With no new bonds coming, Danish yields fell further:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2013-01-01", end_date="2016-12-31")

yields = economics.get_long_term_interest_rate(countries=["Denmark", "Germany"])
```
{% endcapture %}
{% include ft-chart.html id="dkp-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Denmark and Germany, monthly, 2013 to 2016" code=code_yields mcp="What were the monthly long-term (ten-year) government bond yields of Denmark and Germany from January 2013 to December 2016 according to the OECD?" %}

**In February 2015 Denmark could borrow for ten years more cheaply than Germany, the only month in four years that it did.**

That month was the peak. From the second half of February the central bank no longer had to step in, and by April the krone was back at its central rate. As the money flowed out again, the central bank sold a substantial amount of its foreign currency back. In August 2015 it said the extraordinary measures were no longer needed, and the government went back to selling bonds in October.[^resume] The investors who had bet on a break lost, and the krone ended 2015 almost exactly where the peg says it should be.

## Then and Now: In 2020 the Pressure Ran the Other Way

Five years later the krone came under pressure again, this time to fall. In March 2020, as the pandemic reached Europe and [investors everywhere rushed for dollars](/articles/dash-for-cash-march-2020), money flowed out of Denmark. Now the central bank had to do the hard side of the job: sell its foreign currency to buy kroner. It sold about 65 billion kroner of it in March,[^dnmar] and on 19 March it raised its rate by 0.15 percentage points, to -0.60%, in the same weeks that the Federal Reserve and the Bank of England cut theirs.[^dn2020] Set side by side, the two episodes look like mirror images:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2020-12-31")

dollar = economics.get_exchange_rates(countries=["Denmark", "Euro Area"], period="daily")
dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()

# the krone against its central rate of 7.46038 per euro, by trading days from the start of each episode
deviation = ((dollar["Denmark"] / dollar["Euro Area"]).dropna() / 7.46038 - 1) * 100
paths = pd.DataFrame(
    {
        "From 14 January 2015": deviation.loc["2015-01-14":].iloc[:91].to_numpy(),
        "From 2 March 2020": deviation.loc["2020-03-02":].iloc[:91].to_numpy(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="dkp-then" src="/assets/data/article-charts.json" label="Danish kroner per euro against the central rate of 7.46038, in percent, by trading days from 14 January 2015 and from 2 March 2020" code=code_then mcp="Using the daily BIS exchange rates, how far in percent was the number of Danish kroner per euro from the central rate of 7.46038 in the 90 trading days after 14 January 2015 and in the 90 trading days after 2 March 2020?" %}

**In both episodes the krone stayed within about a third of a percent of its central rate.**

In 2015 the krone was pushed up and the central bank took in foreign currency, and in 2020 it was pushed down and the central bank paid it out. The peg held both times, and in 2020 the pressure passed within weeks. How long a peg can be defended depends on which way the money runs. A central bank defending a strong currency can go on as long as it is willing to pile up reserves and live with negative rates. One defending a weak currency can only spend what it has, and in March 2020 Denmark could draw on the reserves it had built up for years. For a professional watching a peg, the series to follow are the central bank's monthly intervention figures, its reserves and the gap between its rate and the anchor's.

[^bonds]: [Danmarks Nationalbank, Suspension of government bond issuance, 30 January 2015](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2015/suspension-of-government-bond-issuance-30-01-2015){:target="_blank"}
[^spange]: [Morten Spange and Martin Wagner Toftdahl, Fixed exchange rate policy in Denmark, Danmarks Nationalbank Monetary Review, 1st quarter 2014](https://www.nationalbanken.dk/media/yimncks3/fixed-mon1-2014.pdf){:target="_blank"}
[^dnrate]: [Danmarks Nationalbank, Interest rate reduction, 5 February 2015](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2015/interest-rate-reduction-05-02-2015){:target="_blank"}
[^rohde]: [Lars Rohde, Monetary policy, foreign exchange intervention and GDP growth seen rising, speech of 25 March 2015 (BIS central bankers' speeches)](https://www.bis.org/review/r150409c.pdf){:target="_blank"}
[^dnfeb]: [Danmarks Nationalbank, Foreign exchange and liquidity and monthly balance sheet, February 2015](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2015/foreign-exchange-and-liquidity-and-monthly-balance-sheet-february-2015-03-03-2015){:target="_blank"}
[^resume]: [Danmarks Nationalbank, Resumption of government-bond issuance and reduction of the current-account limits, 26 August 2015](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2015/resumption-of-government-bond-issuance-and-reduction-of-the-current-account-limits-26-08-2015){:target="_blank"}
[^dnmar]: [Danmarks Nationalbank, Foreign exchange and liquidity and monthly balance sheet, March 2020](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2020/foreign-exchange-and-liquidity-and-monthly-balance-sheet-march-2020-02-04-2020){:target="_blank"}
[^dn2020]: [Danmarks Nationalbank, Interest rate increase and expansion of lending facility, 19 March 2020](https://www.nationalbanken.dk/en/news-and-knowledge/press/archive/2020/interest-rate-increase-and-expansion-of-lending-facility-19-03-2020){:target="_blank"}

### Data and method

**Source:** daily exchange rates and central bank policy rates from the Bank for International Settlements, 1999 to 2025, and monthly long-term government bond yields from the OECD, 2013 to 2016.

**How the series is built:** the BIS gives each currency per US dollar, so kroner per euro and francs per euro are the kroner and francs per dollar divided by the euros per dollar on the same day. Denmark's policy rate in the BIS series is the rate on Danmarks Nationalbank's certificates of deposit. For the euro area the BIS series is the ECB's main refinancing rate until September 2024 and its deposit rate after that, so I only set it next to Denmark's in the long view, and use the December 2025 figure, when both are deposit rates. The bond yields are the OECD's long-term interest rates, the monthly average yield on ten-year government bonds.

**What I did to it:** I averaged the daily krone rate by month for the long view and drew the ERM II central rate of 7.46038 and the band of 2.25% on either side next to it. For the Swiss comparison I set the price of a euro in kroner and in francs to 100 on 14 January 2015. For the comparison with 2020 I turned the krone into its percentage distance from the central rate and counted trading days from 14 January 2015 and from 2 March 2020. Policy rates are carried forward over days without a value, and the long view keeps the rate at the end of each month.

**Limits:** the planned chart of the central bank's reserves is left out, because the yearly reserve figures available end each year in December and miss the build-up of early 2015 and its reversal within the same year. The intervention amounts and reserve levels in the text come from Danmarks Nationalbank's monthly releases, not from the charts. The exchange rate shows how well the peg held, not how much it cost to hold it, and the reasons investors bought or sold kroner come from the sources at the foot of the page.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS and OECD data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the Monetary Review article by Spange and Toftdahl linked above, on how the fixed exchange rate policy works from day to day and why the krone is kept so close to its central rate. Lars Rohde's speech of March 2015, also linked above, on who bought kroner in early 2015 and why a central bank can always hold a strong currency down.

{% include ft-charts-script.html %}
