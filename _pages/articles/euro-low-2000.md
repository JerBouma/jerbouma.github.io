---
title: "The Euro's Slide to 82 Cents in 2000"
seo_title: "The Euro's 2000 Low: Why It Fell to 82 Cents Against the Dollar"
date: 2037-12-15 15:00:00 +0100
last_modified_at: 2037-12-15
permalink: /articles/euro-low-2000
excerpt: "The euro started in January 1999 at $1.18 and was worth a little over 82 cents by October 2000, 30% less. Four central banks bought euros together in September, and the ECB kept buying on its own in November."
description: "The euro's 2000 low: from $1.18 in January 1999 to $0.825 on 26 October 2000, the joint intervention of 22 September and how the dollar turned in 2002."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Europe's new currency was meant to stand next to the dollar as an equal. In its first two years it did little but fall, until the central banks of the rich world stepped in to buy it."
cover:
  image: /assets/images/articles/euro-low-2000/cover.jpg
  alt: "Two men in dark suits, glasses and ties stand side by side in a conference hall: Wim Duisenberg, president of the European Central Bank, and Tommaso Padoa-Schioppa of its executive board."
  credit: "Wim Duisenberg and Tommaso Padoa-Schioppa of the European Central Bank before a meeting of the IMF in Prague, 24 September 2000, International Monetary Fund, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Duisenberg_and_Padoa-Schioppa.jpg"
  position: "50% 30%"
  creator: "International Monetary Fund"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Friday 22 September 2000 the European Central Bank started buying euros in the currency markets, and the Federal Reserve and the Bank of Japan bought with it. The Bank of England and the Bank of Canada joined in too.[^ecb922] It is rare for central banks to spend their reserves on another country's currency. This time they did it for a currency that was less than two years old and had lost more than a quarter of its value against the dollar.

Why did the new euro fall so far, and what stopped it? Mostly it was the American economy. The euro fell while the United States grew faster and paid more interest, reached its low a month after the central banks bought it, and only recovered once the American boom had ended and the Federal Reserve had cut its rate far below the ECB's. I follow it with the daily exchange rates and policy rates of the Bank for International Settlements, from 1999 to 2025.

## From $1.18 to 82 Cents in 22 Months

The euro began trading on Monday 4 January 1999, when eleven countries locked their currencies to it, a weekend I wrote about in [the euro's introduction in 1999](/articles/euro-introduction-1999). On the first day a euro cost $1.18, a little more than the currencies it replaced had been worth together. Banks and forecasters mostly expected it to rise: a currency backed by an economy almost as large as America's, they argued, would soon be held by central banks and investors around the world. It went the other way from the first week:

{% capture code_slide %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2003-12-31")

exchange_rates = economics.get_exchange_rates(countries=["Euro Area"], period="daily")
exchange_rates.index = pd.PeriodIndex(exchange_rates.index).to_timestamp()

# the BIS gives euros per US dollar, so the price of a euro in dollars is its inverse
dollars_per_euro = (1 / exchange_rates["Euro Area"]).dropna()
```
{% endcapture %}
{% include ft-chart.html id="e82-slide" src="/assets/data/article-charts.json" label="US dollars per euro, daily, 1999 to 2003" code=code_slide mcp="Using the daily BIS exchange rates, how many US dollars did one euro cost each day from 4 January 1999 to 31 December 2003, and on which day was it lowest?" %}

**By 26 October 2000 a euro cost a little over 82 cents, 30% less than on its first day.**

The fall came slowly, without a single day of panic. Month after month the euro was simply worth a little less. For people in the euro area that made imports, oil above all, more expensive, and in 2000 the price of oil in dollars was rising as well. For the ECB it was embarrassing. It had just been given charge of a new currency and watched it lose almost a third of its value, and nothing it did seemed to help.

## Money Went Where the Growth Was

The late 1990s were the years of the American boom. The US economy grew by more than 4% a year from 1997 to 2000, companies invested heavily in computers and the internet, and productivity rose faster than it had in decades. Shares of American technology companies rose so fast that they became the [dot-com bubble](/articles/dot-com-bubble-2000). European investors wanted a part of it, and European companies went shopping abroad. By the ECB's count, people and companies in the euro area put about €140 billion into foreign shares and companies in the first seven months of 2000 alone.[^mb] Most of that money had to be changed from euros into dollars first.

The interest rates pointed the same way. In April 1999, when the euro was already falling, the ECB cut its rate to 2.5% because growth in Germany and Italy was weak. The Federal Reserve was worried about the opposite, an economy running too hot, and began to raise its rate that summer. Both central banks raised rates through 2000, but the Fed started from higher up:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2003-12-31")

policy_rates = economics.get_central_bank_policy_rate(countries=["Euro Area", "United States"], period="daily")
policy_rates.index = pd.PeriodIndex(policy_rates.index).to_timestamp()
policy_rates = policy_rates.ffill()
```
{% endcapture %}
{% include ft-chart.html id="e82-rates" src="/assets/data/article-charts.json" label="Policy rates of the European Central Bank and the Federal Reserve, daily, 1999 to 2003" code=code_rates mcp="What were the daily central bank policy rates of the euro area and the United States from January 1999 to December 2003, according to the BIS?" %}

**In the spring of 2000 dollars earned almost three percentage points more than euros.**

An investor who held dollars instead of euros earned the difference in interest every year, and in 2000 the dollar also kept rising. The ECB raised its rate seven times between November 1999 and October 2000, partly to stop the weak euro from pushing up prices, but it never closed the gap. My reading is that the euro fell for both reasons at once: the rate gap made holding dollars pay, and the American boom made buying American assets look like the better bet. The data shows the timing, not how much each of them mattered.

## Four Central Banks Bought Euros Together

By September 2000 the euro had fallen below 85 cents, and the finance ministers of the euro area were asking for action. The ECB took the initiative, and the central banks of the United States, Japan, Britain and Canada joined in, worried about what a falling euro could do to the world economy.[^mb] On the day it worked:

{% capture code_autumn %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-09-01", end_date="2000-11-30")

exchange_rates = economics.get_exchange_rates(countries=["Euro Area"], period="daily")
exchange_rates.index = pd.PeriodIndex(exchange_rates.index).to_timestamp()

dollars_per_euro = (1 / exchange_rates["Euro Area"]).dropna()
```
{% endcapture %}
{% include ft-chart.html id="e82-autumn" src="/assets/data/article-charts.json" label="US dollars per euro, daily, September to November 2000" code=code_autumn mcp="Using the daily BIS exchange rates, how many US dollars did one euro cost each day from 1 September to 30 November 2000?" %}

**The euro gained about 4% on the day of the joint intervention, and a month later it was lower than before.**

Buying a currency only holds it up if investors believe the buying will go on, or that interest rates will follow. In the weeks after 22 September neither seemed likely. The Fed's rate was still higher, the American economy still looked the stronger of the two, and a week later Danish voters rejected the euro in a referendum. The euro reached its low on 26 October. On 3 November the ECB bought euros again, this time on its own, saying the exchange rate did not reflect the favourable conditions of the euro area.[^ecb113] From then on the euro stopped falling.

## The Euro Came Back When the Boom Ended

What turned the euro was the end of the American boom. Technology shares had been falling since the spring of 2000, American companies cut investment, and the US economy went into recession in 2001. The Federal Reserve cut its rate eleven times that year, from 6.5% to 1.75%, while the ECB, with inflation in the euro area above its target, cut by much less. By the end of 2001 euros earned more interest than dollars.

The euro did not follow straight away. It spent more than half of 2001 below 90 cents, and the banknotes and coins that reached people's wallets on 1 January 2002 were worth less than the currencies they replaced had been three years earlier. Only in the spring of 2002 did it begin to climb, and on 15 July 2002 a euro cost more than a dollar again. By the end of 2003 it was worth $1.26, more than on its first day. The central banks had stopped the slide, but it took a change in the American economy to reverse it.

## Then and Now: The Euro Fell Again When the Fed Raised Faster

Twenty years later the same thing happened on a smaller scale. At the start of 2021 a euro cost more than $1.23. In 2022 inflation took off on both sides of the Atlantic, Russia invaded Ukraine and gas prices in Europe rose many times over. The Federal Reserve began raising its rate in March 2022 and did so faster than at any time since the 1980s. The ECB waited until July. Once again dollars paid more than euros, and once again the euro fell for the better part of two years. Measured from each high, the two slides look alike:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

exchange_rates = economics.get_exchange_rates(countries=["Euro Area"], period="daily")
exchange_rates.index = pd.PeriodIndex(exchange_rates.index).to_timestamp()
dollars_per_euro = (1 / exchange_rates["Euro Area"]).dropna()

# both slides from their high (high = 100), by trading days
from_1999 = dollars_per_euro.loc["1999-01-04":]
from_2021 = dollars_per_euro.loc["2021-01-06":]
paths = pd.DataFrame(
    {
        "From 4 January 1999": (from_1999.iloc[:481] / from_1999.iloc[0] * 100).to_numpy(),
        "From 6 January 2021": (from_2021.iloc[:481] / from_2021.iloc[0] * 100).to_numpy(),
    }
)

# and the monthly average from 1999 to 2025
monthly = dollars_per_euro.groupby(dollars_per_euro.index.strftime("%Y-%m")).mean()
```
{% endcapture %}
{% include ft-chart.html id="e82-then" src="/assets/data/article-charts.json" label="US dollars per euro by trading days from the highs of January 1999 and January 2021, and by month from 1999 to 2025" code=code_then mcp="Using the daily BIS exchange rates, how did the number of US dollars per euro move in the 480 trading days after 4 January 1999 and after 6 January 2021, with both set to 100 on the first day, and what was the monthly average from January 1999 to December 2025?" %}

**In 2022 the euro fell by about a fifth from its high, against almost a third in 2000.**

In August 2022 the euro fell below one dollar for the first time since 2002, and its low came on 28 September. This time no central bank bought euros. The ECB raised its rate instead, by three quarters of a percentage point in September alone,[^ecb22] and the euro recovered once the gap with the Fed stopped widening. In December 2025 a euro cost $1.17 on average, about what it had cost on its first day in 1999.

Both slides started with a Federal Reserve that paid more than the ECB and an American economy that looked the stronger of the two. For a professional watching the euro, the series to follow are the gap between the two policy rates and what the markets expect it to be a year ahead. Buying a currency can stop a fall for a day. In 2000 and in 2022 the euro only came back for good once that gap began to close.

[^ecb922]: [European Central Bank, The ECB announces joint intervention in the exchange markets, 22 September 2000](https://www.ecb.europa.eu/press/pr/date/2000/html/pr000922.en.html){:target="_blank"}
[^mb]: [European Central Bank, Monthly Bulletin, October 2000](https://www.ecb.europa.eu/pub/pdf/mobu/mb200010en.pdf){:target="_blank"}
[^ecb113]: [European Central Bank, The ECB confirms intervention in the exchange markets, 3 November 2000](https://www.ecb.europa.eu/press/pr/date/2000/html/pr001103.en.html){:target="_blank"}
[^ecb22]: [European Central Bank, Monetary policy decisions, 8 September 2022](https://www.ecb.europa.eu/press/pr/date/2022/html/ecb.mp220908~c1b6839378.en.html){:target="_blank"}

### Data and method

**Source:** daily exchange rates and central bank policy rates from the Bank for International Settlements, 1999 to 2025. The US growth rates in the text are the yearly change in real GDP from the same Economics module (`get_gross_domestic_product` with `inflation_adjusted=True`), 1997 to 2000.

**How the series is built:** the BIS gives the euro as euros per US dollar, following the ECB's daily reference rate, so dollars per euro are its inverse. For the euro area the BIS policy rate is the rate on the ECB's main refinancing operations, and for the United States the Federal Reserve's target for the federal funds rate (the middle of the target range from December 2008).

**What I did to it:** policy rates are carried forward over days without a value. For the comparison with 2022 I set the euro to 100 on its first trading day, 4 January 1999, and on its highest close of 2021, 6 January, and counted trading days from there. The long view is the monthly average of the daily rates.

**Limits:** the reference rates are set once a day in the early afternoon in Frankfurt, so they miss the moves within the day, including the lows traders quote for 26 October 2000. The amounts the central banks spent in 2000 come from their own releases, not from the charts. In 2022 the ECB's deposit rate, which was negative until July, was lower than the main refinancing rate, so the gap with the Fed was larger than the rates chart would show for that year.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS data directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Lucio Sarno and Mark Taylor, [Official Intervention in the Foreign Exchange Market: Is It Effective and, If So, How Does It Work?](https://www.aeaweb.org/articles?id=10.1257/jel.39.3.839){:target="_blank"}, Journal of Economic Literature, 2001, on when buying a currency moves it and when it doesn't. The ECB's Monthly Bulletin of October 2000, linked above, for the ECB's own account of the intervention and of the money that left the euro area that year.

{% include ft-charts-script.html %}
