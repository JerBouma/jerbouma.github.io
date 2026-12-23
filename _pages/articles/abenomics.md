---
title: "Abenomics Explained: What Bond Buying Did to Japan"
seo_title: "Abenomics Explained: The Yen, Japanese Shares and Inflation"
date: 2033-09-06 15:00:00 +0200
last_modified_at: 2033-09-06
permalink: /articles/abenomics
excerpt: "Japan's central bank more than tripled the money it creates to end fifteen years of falling prices. The yen lost more than a third of its value and shares more than doubled, but until 2022 inflation reached 2% only in the year a sales tax went up."
description: "Abenomics explained with data: the yen lost 37% against the dollar, the Nikkei 225 rose 141%, and inflation hit 2.8% in 2014, the year the consumption tax rose."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In late 2012 Japan had lived with falling prices for some fifteen years. A former prime minister promised to end that with a central bank that would create money until prices rose, and the markets believed him before he had even won."
cover:
  image: /assets/images/articles/abenomics/cover.jpg
  alt: "The trading hall of the Tokyo Stock Exchange seen from the gallery, with a round glass room in the middle and a ring of red and green share prices running around its top."
  credit: "Interior of the Tokyo Stock Exchange, 29 May 2015, Wpcpey, CC BY 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Tokyo_Stock_Exchange_Interior_201505.JPG"
  position: "50% 30%"
  creator: "Wpcpey"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

On 14 November 2012, in a debate in parliament, Japan's prime minister Yoshihiko Noda told the leader of the opposition, Shinzo Abe, that he would dissolve the lower house in two days. Abe was almost certain to win the election that followed, and for weeks he had said what he would do with that victory: push the Bank of Japan to create money, without limit if needed, until prices rose again. The yen started to fall the next day.

Abe won in December, and his plan soon became known as Abenomics. It had three "arrows": bold monetary easing, more government spending, and reforms to make the economy grow faster. The first arrow was the one markets cared about. So what did the Bank of Japan's mass bond buying do to the yen, Japanese shares and prices? The yen lost more than a third of its value against the dollar and shares more than doubled, but until 2022 inflation reached 2% only in the year a sales tax went up. A large part of the move in the yen and in shares came before the Bank had bought a single extra bond. I use daily data on the yen and on the Nikkei 225, Japan's best-known share index, from 2010 to 2016, with yearly figures on money, prices and jobs from the Global Macro Database.

## The Yen Fell Before the Bank Bought a Bond

Prices in Japan had been falling slowly since the late 1990s. The [bubble of 1989](/articles/japan-bubble-economy-1989) had burst, and the banks had spent a decade struggling with bad loans. Next to that, the yen had become very strong. Investors bought it as a safe place for their money after the crisis of 2008 and again after the earthquake and tsunami of March 2011. That made Japanese exports expensive and pushed prices down further.

In January 2013 the new government and the Bank of Japan signed a joint statement that set a target of 2% inflation for the first time.[^joint] In March Haruhiko Kuroda became governor of the Bank. At his first meeting, on 4 April 2013, he announced that the Bank would double the monetary base (the money the central bank itself creates) and its holdings of government bonds in two years, and reach the 2% "at the earliest possible time, with a time horizon of about two years".[^qqe] The currency market had not waited for him:

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
yen_per_dollar = rates["Japan"].dropna()

before = yen_per_dollar.loc["2012-11-13"]
eve_of_easing = yen_per_dollar.loc[:"2013-04-03"].iloc[-1]
weakest = yen_per_dollar.loc["2012-11-14":"2016-12-31"].max()

# what one yen bought in dollars, against the day before the election was called
loss_before_easing = 1 - before / eve_of_easing
loss_to_june_2015 = 1 - before / weakest
```
{% endcapture %}
{% include ft-chart.html id="ab-yen" src="/assets/data/article-charts.json" label="Japanese yen per US dollar, daily, 2010 to 2016 and 2010 to 2025" code=code_yen mcp="What was the daily exchange rate of the Japanese yen against the US dollar from January 2010 to December 2025 according to the Bank for International Settlements, and what was it on 13 November 2012, 3 April 2013 and at its weakest point in 2015?" %}

**By the day Kuroda announced his plan, the yen had already lost about 15% of its value against the dollar.**

The fall went on for two more years. By June 2015 a yen bought 37% fewer dollars than in November 2012. Traders sold yen as soon as they believed the Bank of Japan would create far more yen, so part of the effect was there before the bond buying began.

The yen never went back to where it was. At the end of December 2025 a dollar cost about 157 yen, against about 80 on the day before the election was called.

## Shares More Than Doubled in Yen

Japanese shares rose as the yen fell. A weaker yen makes the dollar earnings of Toyota, Sony and other exporters worth more yen, and the Bank also bought shares itself, through exchange-traded funds (funds that trade like shares), at a pace of one trillion yen a year. By the time Kuroda spoke, the Nikkei 225 was already more than 40% above its level of November. In yen the rise kept going until the summer of 2015:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2016-12-31", benchmark_ticker=None)

nikkei = toolkit.get_historical_data()["Close"].squeeze()
nikkei.index = nikkei.index.to_timestamp()

economics = Economics(start_date="2010-01-01", end_date="2016-12-31")

yen_per_dollar = economics.get_exchange_rates(period="daily")["Japan"].dropna()
yen_per_dollar.index = yen_per_dollar.index.to_timestamp()

both = pd.concat({"In yen": nikkei, "Rate": yen_per_dollar}, axis=1).dropna().loc["2012-11-13":]
both["In dollars"] = both["In yen"] / both["Rate"]
rebased = both[["In yen", "In dollars"]] / both[["In yen", "In dollars"]].iloc[0] * 100

high = both["In yen"].idxmax()
rise_to_high = rebased.loc[high] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="ab-shares" src="/assets/data/article-charts.json" label="Nikkei 225, daily closes, 2010 to 2016, and the Nikkei 225 in yen and in US dollars with 13 November 2012 at 100, to December 2016" code=code_shares mcp="What were the daily closing prices of the Nikkei 225 (^N225) from November 2012 to December 2016, and by how much did the index rise between 13 November 2012 and its high of June 2015?" %}

**From the day before the election was called to the high of June 2015, the Nikkei 225 rose by about 140% in yen, but by only about 55% in dollars.**

On 23 May 2013 the index fell more than 7% in one day, after a weak Chinese factory survey and a hint from the Federal Reserve that it would slow its own bond buying. That hint started the [taper tantrum](/articles/taper-tantrum-2013). By the end of November the index was back above its May high.

An investor who bought Japanese shares with dollars and did not protect themselves against the fall of the yen kept far less of the gain. A good part of the rise measured in yen was simply the yen losing value, which is what the policy was meant to do.

## The Money Grew, Prices Hardly Did

The monetary base is the money the central bank creates itself: notes and coins, plus the money that banks keep in their accounts at the Bank of Japan. When the Bank buys a government bond from a bank, it pays by adding to that bank's account, and the base grows. The plan rested on the idea that a much larger base would lift prices. The base did grow:

{% capture code_money %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

monetary_base = economics.get_money_supply()["M0"]["Japan"].astype(float)
prices = economics.get_consumer_price_index(period="yearly", rounding=8)["Japan"].astype(float)

money_and_prices = pd.DataFrame({"Monetary base": monetary_base, "Consumer prices": prices})
money_and_prices.index = money_and_prices.index.astype(str)
money_and_prices = (money_and_prices / money_and_prices.loc["2012"] * 100).loc["2010":"2019"]

inflation = economics.get_inflation_rate(period="yearly")["Japan"].astype(float)
inflation.index = inflation.index.astype(str)
inflation_to_2019 = inflation.loc["2008":"2019"]
inflation_to_2025 = inflation.loc["2008":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="ab-prices" src="/assets/data/article-charts.json" label="Monetary base and consumer prices in Japan with 2012 at 100, 2010 to 2019, and inflation in Japan, 2008 to 2019 and 2008 to 2025" code=code_money mcp="What were the M0 money supply and the consumer price index of Japan in each year from 2010 to 2019, and the yearly inflation rate of Japan from 2008 to 2025, according to the Global Macro Database?" %}

**By 2017 the monetary base was three and a half times its size of 2012, while consumer prices were about 4% higher.**

Most of the new money never left the banks. They sold their bonds to the Bank of Japan and kept the payment in their accounts there, since companies and households did not want to borrow much more. Money that sits in a bank's account at the central bank does not buy anything in the shops. My reading is that the larger base mattered mainly as a signal to markets about the future, which moved the yen and share prices, and very little through more spending. The data shows money and prices side by side, not why one grew so much and the other hardly did.

## Inflation Touched 2% Only in the Year of a Tax Rise

In 2014 inflation did go above 2%, for the only time between 2013 and 2019. On 1 April 2014 the government raised the consumption tax, Japan's sales tax, from 5% to 8%, to pay for the pensions and health care of an ageing population and to narrow the budget deficit. The Bank of Japan's own estimate was that the tax alone would add 2 percentage points to inflation over the following twelve months.[^outlook] The tax was in force for nine months of 2014, so without it prices that year would have risen by a little over 1%.

Oil prices began to fall in the second half of 2014, and in October the Bank raised its bond buying to about 80 trillion yen a year, by five votes to four.[^more] In January 2016 it added a negative interest rate on part of the money banks kept with it, which meant that banks had to pay to leave that money there. Inflation was slightly below zero that year, and in September 2016 the Bank changed course again and began to [aim at the 10-year yield](/articles/yield-curve-control-japan), the interest rate on 10-year government bonds, instead of at the amount of money.

**Inflation came back only when prices rose all over the world.** In 2022, the year energy and food became dearer after Russia's invasion of Ukraine, inflation in Japan went above 2% and stayed there. In 2025 it was 3.2%.

## Jobs Improved, as They Already Were

Abe's supporters often pointed to the labour market. More people found work, and in 2019 unemployment was the lowest in more than twenty-five years. The trend had started before him, though:

{% capture code_jobs %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

unemployment = economics.get_unemployment_rate(period="yearly")["Japan"].astype(float)
gdp_per_person = economics.get_real_gross_domestic_product_per_capita()["Japan"].astype(float)

jobs = pd.DataFrame({"Unemployment": unemployment, "Growth per person": gdp_per_person.pct_change()})
jobs.index = jobs.index.astype(str)
jobs = jobs.loc["2005":"2019"]

average_growth_2013_2019 = jobs["Growth per person"].loc["2013":"2019"].mean()
```
{% endcapture %}
{% include ft-chart.html id="ab-jobs" src="/assets/data/article-charts.json" label="Unemployment in Japan and the growth of real GDP per person, yearly, 2005 to 2019" code=code_jobs mcp="What were the unemployment rate and the real GDP per capita of Japan in each year from 2005 to 2019 according to the Global Macro Database, and by how much did real GDP per capita grow each year?" %}

**Unemployment fell from 4.3% in 2012 to 2.4% in 2019, but it had been falling since 2010.**

Part of the reason is that Japan's working-age population shrank every year, so fewer people were looking for work. Output per person, the amount the economy produces for each inhabitant after taking out the rise in prices, grew a little over 1% a year from 2013 to 2019. That is respectable for an ageing country, though far from a boom.

The other two arrows were weaker than the first. Government spending was raised in 2013, but the tax rise of 2014 partly undid that boost, and output per person grew by less than 1% that year. The reforms came slowly. The data can't separate what the Bank of Japan did from what a cheaper yen and a growing world economy would have done anyway.

## Then and Now: The Euro Fell by a Quarter and Prices Stayed Low

Two years after Japan, the European Central Bank faced the same problem. Euro area inflation was below 1%, and in the spring of 2014 Mario Draghi, its president, started to signal that the bank would act. In January 2015 it announced that it would buy 60 billion euros of bonds a month, until at least September 2016.[^ecb] As with the yen, the currency moved before the buying started:

{% capture code_euro %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
yen_per_dollar = rates["Japan"].dropna()
euros_per_dollar = rates["Germany"].dropna()  # the BIS series for Germany is the euro from 1999


def dollars_bought(series, start, days=750):
    """What one unit of a currency buys in dollars by trading days from start, start = 100."""
    part = series.loc[start:].iloc[: days + 1]
    part = part.iloc[0] / part * 100
    part.index = range(len(part))
    return part


currencies = pd.DataFrame(
    {
        "Yen from November 2012": dollars_bought(yen_per_dollar, "2012-11-13"),
        "Euro from May 2014": dollars_bought(euros_per_dollar, "2014-05-08"),
    }
)

euro_area_inflation = economics.get_inflation_rate(countries="Euro Area").iloc[:, 0]
euro_area_inflation = euro_area_inflation.loc["2013-01":"2019-12"]
```
{% endcapture %}
{% include ft-chart.html id="ab-euro" src="/assets/data/article-charts.json" label="What one yen and one euro bought in US dollars by trading days from 13 November 2012 and 8 May 2014, and euro area inflation, monthly, 2013 to 2019" code=code_euro mcp="What was the daily exchange rate of the Japanese yen from November 2012 to December 2015 and of Germany from May 2014 to May 2017 against the US dollar according to the Bank for International Settlements, and what was the monthly inflation rate of the Euro Area from 2013 to 2019?" %}

**Three years after each central bank's first signal, a euro bought about a quarter fewer dollars, and a yen about a third fewer.**

Prices hardly moved, just as in Japan. Euro area inflation averaged around 1% from 2015 to 2019 and only reached 2% in a few months, when oil prices rose. In both places a weaker currency made imports dearer for a while, and then inflation went back to where wages and spending kept it.

When a central bank tries to raise inflation by buying bonds, I would first watch the currency in the months before the buying starts, since a large part of the effect showed there both times. Next to that, inflation without the one-off effects of taxes and energy tells you whether prices are really rising. Wages tell you whether the rise can last, since prices rarely keep rising for long when pay does not.

[^joint]: [Government of Japan and Bank of Japan, Joint Statement on Overcoming Deflation and Achieving Sustainable Economic Growth, 22 January 2013](https://www.boj.or.jp/en/announcements/release_2013/k130122c.pdf){:target="_blank"}
[^qqe]: [Bank of Japan, Introduction of the Quantitative and Qualitative Monetary Easing, 4 April 2013](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2013/k130404a.pdf){:target="_blank"}
[^outlook]: [Bank of Japan, Outlook for Economic Activity and Prices, April 2014](https://www.boj.or.jp/en/mopo/outlook/gor1404b.pdf){:target="_blank"}
[^more]: [Bank of Japan, Expansion of the Quantitative and Qualitative Monetary Easing, 31 October 2014](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2014/k141031a.pdf){:target="_blank"}
[^ecb]: [European Central Bank, ECB announces expanded asset purchase programme, 22 January 2015](https://www.ecb.europa.eu/press/pr/date/2015/html/pr150122_1.en.html){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates of the [Bank for International Settlements](https://data.bis.org/topics/XRU){:target="_blank"} for the yen (2010 to 2025) and the euro (2014 to 2017). The daily closes of the Nikkei 225 from Nikkei Inc. via FinancialModelingPrep, 2010 to 2016. The [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen) for the monetary base, consumer prices, inflation, unemployment and real GDP per person of Japan, yearly from 2005 to 2025. Monthly euro area inflation from the OECD, 2013 to 2019.

**How the series is built:** the BIS rates are the daily rates that each central bank reports against the dollar, and the series for Germany is the euro from 1999. The Nikkei 225 is a price index of 225 large companies listed in Tokyo, without dividends. The monetary base is at the end of each year, consumer prices and inflation are yearly averages, and euro area inflation is the change in the harmonised consumer price index on the same month a year earlier.

**What I did to it:** the losses of the yen and the euro are the change in what one unit buys in dollars, which is why the yen's loss to June 2015 is 37% while the number of yen per dollar rose by 58%. The Nikkei in dollars is the index divided by the yen per dollar of the same day, on days when both are known, and both lines are set to 100 on 13 November 2012, the day before the election was called. The monetary base and consumer prices are set to 100 in 2012. Growth per person is the change in real GDP per person on the year before. In the closing comparison the yen starts on 13 November 2012 and the euro on 8 May 2014, the day Draghi said the bank was comfortable acting at its next meeting and the euro's high of that year, and both run for 750 trading days.

**Limits:** the start dates are my choice, and a few days either way change the losses by a point or two. The Bank of Japan's estimate of the tax effect assumes the whole tax was passed on to prices. Yearly inflation hides the months in which oil prices fell. The comparison between Japan and the euro area puts two economies side by side that differ in much more than their central bank.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of Japan, "[Introduction of the Quantitative and Qualitative Monetary Easing](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2013/k130404a.pdf){:target="_blank"}" (4 April 2013), the decision itself, with the projected balance sheet. Bank of Japan, "[Comprehensive Assessment](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921b.pdf){:target="_blank"}" (21 September 2016), the Bank's own review of why inflation did not reach 2%.

{% include ft-charts-script.html %}
