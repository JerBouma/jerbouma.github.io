---
title: "China's 2015 Devaluation: A 2% Move That Shook Markets"
seo_title: "China Devaluation 2015: The Yuan's 1.9% Fall Explained"
date: 2029-04-10 15:00:00 +0200
last_modified_at: 2028-03-28
permalink: /articles/china-devaluation-2015
excerpt: "In August 2015 China let its tightly managed yuan slip by less than 2%, and markets around the world spent the next weeks working out what that said about China."
description: "China's 2015 devaluation explained: the yuan fell 1.9% on 11 August 2015, the S&P 500 lost 11.2% in six trading days and China's reserves fell $802 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For ten years the yuan had barely moved without Beijing's say-so. One morning in the summer of 2015 the central bank changed a rule, and the world's markets took it as a warning."
cover:
  image: /assets/images/articles/china-devaluation-2015/cover.jpg
  alt: "The towers of Shanghai's Lujiazui financial district seen across the Huangpu river in May 2015, with two barges on the water under a blue sky."
  credit: "Shanghai skyline from the Bund, May 2015, CC0 (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Shanghai_skyline_from_the_bund.jpg"
  position: "50% 55%"
  creator: "pxfuel"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the summer of 2015 China's economy was the second largest in the world and its currency was one of the calmest. For ten years the People's Bank of China had let the yuan rise against the dollar in small, careful steps, and traders had come to treat its rate almost as a given. By that summer the Shanghai stock market had boomed and then crashed, and the government was trying hard to hold it up. Then, on a Tuesday morning in August, the central bank announced a small technical change to the way it set the yuan's daily rate.

The yuan fell by less than 2% that day, a move that would go unnoticed in most currencies. Yet within two weeks share prices around the world were falling hard and investors were asking what China knew about its own economy that they did not. This is the story of why such a small step caused so much worry, what it cost China to keep the fall slow, and why the yuan's next sharp fall, four years later, worried markets far less.

## A Currency That Hardly Moved

Until July 2005 the yuan was pegged to the dollar, at the same rate day after day. China then revalued it slightly and let it rise slowly, with a pause during the financial crisis of 2008, when the central bank held it still again for two years. What a dollar has cost in yuan since 2005:

{% capture code_yuan %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

# the change on the previous trading day
change = yuan.pct_change()
one_day = change.loc["2015-08-11"]
three_days = yuan.loc["2015-08-13"] / yuan.loc["2015-08-10"] - 1
largest_before = change.loc["2005-07-22":"2015-08-10"].abs().max()

# the strongest yuan of the period against the rate before the revaluation of 2005
strongest = yuan.loc[:"2016-12-30"].min()
rise_since_2005 = strongest / yuan.loc["2005-07-20"] - 1

since_2005 = yuan.loc["2005-01-03":"2016-12-30"]
summer_2015 = yuan.loc["2015-07-01":"2015-09-30"]
```
{% endcapture %}
{% include ft-chart.html id="cny-yuan" src="/assets/data/article-charts.json" label="Chinese yuan per US dollar from 2005 to 2016, and in the summer of 2015" code=code_yuan mcp="What was the daily exchange rate of the Chinese yuan against the US dollar in the BIS data from 3 January 2005 to 30 December 2016, by how much did it change on 11 August 2015 against the day before, and what was the largest one-day change between 22 July 2005 and 10 August 2015?" %}

**In the almost nine years after that first step, a dollar came to buy about a quarter fewer yuan, and the rate never moved by as much as 1% in a day.** For Chinese exporters that meant a slowly rising price abroad. For everyone else it meant that the yuan was a currency the central bank steered, and that any change in its direction would come from Beijing and not from the market.

That is why the announcement of 11 August 2015 mattered. Each morning the People's Bank of China sets a fixing, a midpoint around which the yuan may trade 2% up or down. From that day on, the fixing would be based on where the yuan had closed the day before, so that the market would have more say. The central bank called the lower rate that came with the change a "one-off" adjustment that closed the gap between its fixing and the market rate.[^pboc] The yuan fell 1.9% that day and about 3% over three days, its largest moves since the end of the peg.

In principle the new rule allowed a far larger fall. John Clark of the Federal Reserve Bank of New York notes that it would have let the yuan fall as much as 10% in a week, and that the authorities stepped in heavily to prevent that.[^clark]

## A Strong Dollar Had Pulled the Yuan Up With It

The reason for the timing lay in the dollar. From the middle of 2014 the American economy was recovering faster than Europe and Japan, and investors expected the Federal Reserve to raise its interest rate while the European Central Bank and the Bank of Japan were still adding stimulus. Money moved into dollars, and the yuan, tied closely to the dollar, went along. The price of a dollar in yuan, euros and yen over that year:

{% capture code_dollar %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the price of a dollar in yuan, euros and yen, with 30 June 2014 at 100
dollar = rates[["China", "Euro Area", "Japan"]].loc["2014-06-30":"2015-08-10"].dropna()
dollar = dollar / dollar.iloc[0] * 100

# the yuan against China's trading partners, adjusted for inflation
effective = economics.get_real_effective_exchange_rate(countries="China")
effective.index = effective.index.astype(str)
effective = effective.loc["2005":"2016"]

rise = effective.loc["2015"] / effective.loc["2013"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cny-dollar" src="/assets/data/article-charts.json" label="Price of a US dollar in yuan, euros and yen from June 2014 to August 2015, and the real effective exchange rate of China from 2005 to 2016" code=code_dollar mcp="How did the daily BIS exchange rates of the Chinese yuan, the euro and the Japanese yen against the US dollar move between 30 June 2014 and 10 August 2015 when 30 June 2014 is set to 100, and what was the real effective exchange rate of China in each year from 2005 to 2016?" %}

**While the dollar rose by about a quarter against the euro and the yen, the yuan stayed where it was, and Chinese goods became dearer for everyone outside America.** The real effective exchange rate, which measures the yuan against the currencies of all of China's trading partners and corrects for inflation, was about 13% higher in 2015 than two years earlier. That hurt an economy that had grown on exports since [it joined the World Trade Organization in 2001](/articles/china-wto-accession), and a fall of 2% against the dollar won back only a small part of that rise.

There was a second motive. The International Monetary Fund was deciding whether the yuan should join the dollar, the euro, the pound and the yen in the Special Drawing Right, the Fund's own reserve asset, whose value is based on a basket of currencies. A currency whose rate followed the market fitted that ambition better than one set by the central bank each morning, and in November 2015 the Fund agreed to include it.[^imf] The data can't tell the two motives apart, and both fit what happened.

## Shanghai Was Already in Trouble

Investors did not see a technical reform in the announcement, and the Chinese stock market explains why. In the year to June 2015 share prices in Shanghai had become two and a half times as high. Then the market turned:

{% capture code_shanghai %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["000001.SS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

shanghai = toolkit.get_historical_data()["Close"].dropna().astype(float)
shanghai.index = shanghai.index.astype(str)
window = shanghai.loc["2014-01-02":"2016-12-30"]

# each close as a percentage below the highest close since 2 January 2014
below_high = window / window.cummax() - 1

times_higher = shanghai.loc["2015-06-12"] / shanghai.loc["2014-06-30"]
before_devaluation = shanghai.loc["2015-08-10"] / shanghai.loc["2015-06-12"] - 1
seven_days = shanghai.loc["2015-08-26"] / shanghai.loc["2015-08-17"] - 1
worst_day = shanghai.pct_change().loc["2015-08-24"]

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

# the lending rate of the People's Bank of China on each day
policy_rate = economics.get_central_bank_policy_rate(period="daily")["China"]
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2015-06-26":"2015-08-27"]
```
{% endcapture %}
{% include ft-chart.html id="cny-shanghai" src="/assets/data/article-charts.json" label="Shanghai Composite index from 2014 to 2016, and its distance below its highest close" code=code_shanghai mcp="What were the daily closes of the Shanghai Composite index (000001.SS) from 2 January 2014 to 30 December 2016, how far did it fall between its close of 12 June 2015 and its close of 10 August 2015, and how far between 17 August 2015 and 26 August 2015?" %}

Within a month the index had lost about a third. The government responded with one measure after another. The central bank cut its interest rate, brokerages and fund managers promised to buy shares with cash that the central bank made available, and shareholders who held more than 5% of a company were barred from selling for six months. At the worst point about half of all listed companies had simply asked for their shares to be suspended.[^rescue]

**The day before the devaluation, the Shanghai market stood about a quarter below its high of June.** So the same government that was spending heavily to hold up share prices now let its currency fall. To many investors that looked like an economy in more trouble than the official figures showed, one that needed a cheaper currency to keep growing. That is my reading of the mood, and Robert McCauley and Chang Shu of the Bank for International Settlements put it more briefly: the change to the fixing "shook global markets".[^bis]

A second round of falls started a week after the devaluation. On 24 August the Shanghai index lost 8.5%, its worst day since early 2007, and two days later the central bank cut its rate again. The fall did not end there. By the start of 2016 the index had lost about half of its value from the high.

## Wall Street Took a Week to Worry

On the day of the devaluation the S&P 500, the index of the largest American companies, lost about 1%, and a week later it was back where it had been. Then the selling in Shanghai spread:

{% capture code_sp500 %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC", "^VIX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"].astype(float)
closes.index = closes.index.astype(str)
sp500 = closes["^GSPC"].dropna()
vix = closes["^VIX"].dropna()
days = list(sp500.index)

fall = sp500.loc["2015-08-25"] / sp500.loc["2015-08-17"] - 1
trading_days_down = days.index("2015-08-25") - days.index("2015-08-17")
trading_days_back = days.index("2015-11-02") - days.index("2015-08-25")
day_of_devaluation = sp500.pct_change().loc["2015-08-11"]
worst_day = sp500.pct_change().loc["2015-08-24"]

# the last earlier day on which the VIX closed at least as high as on 24 August 2015
earlier = vix.loc[:"2015-08-21"]
last_as_high = earlier[earlier >= vix.loc["2015-08-24"]].index[-1]

sp500 = sp500.loc["2015-07-01":"2015-12-31"]
vix = vix.loc["2015-07-01":"2015-12-31"]

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the price of a dollar in ringgit, lira and yuan, with 10 August 2015 at 100
currencies = rates[["Malaysia", "Turkey", "China"]].loc["2015-07-01":"2015-09-30"].dropna()
currencies = currencies / currencies.loc["2015-08-10"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cny-sp500" src="/assets/data/article-charts.json" label="S&P 500 and VIX from July to December 2015, and the Malaysian ringgit, Turkish lira and yuan against the dollar from July to September 2015" code=code_sp500 mcp="What were the daily closes of the S&P 500 (^GSPC) and the VIX (^VIX) from 1 July 2015 to 31 December 2015, how far did the S&P 500 fall between its close of 17 August 2015 and its close of 25 August 2015, and how did the BIS exchange rates of the Malaysian ringgit, the Turkish lira and the Chinese yuan against the US dollar move from 1 July 2015 to 30 September 2015 when 10 August 2015 is set to 100?" %}

**In six trading days the S&P 500 fell by more than a tenth, the first fall of that size since 2011.** The VIX, a measure of how much movement option traders expect over the next month and often called the fear index, tripled in a week. By then the yuan had steadied, and American shares were now moving with the Chinese stock market rather than with the currency. I think the devaluation mattered mostly because it changed how investors looked at China. The data gives the dates, but it can't prove the cause.

The currencies of countries that sell to China or compete with it, such as Malaysia and Turkey, fell further against the dollar than the yuan did. In September the Federal Reserve, which had been expected to raise its interest rate for the first time since 2006, left the rate unchanged and wrote that "recent global economic and financial developments may restrain economic activity somewhat".[^fed] By early November the S&P 500 was back at its level of mid-August.

## Keeping the Fall Slow Cost a Fifth of the Reserves

After the first three days the People's Bank of China did what it could to keep the yuan from falling fast. Once people expect a currency to lose value, they move money abroad before that happens, and a central bank that wants a slow fall has to sell dollars to everyone who leaves. China's reserves of foreign currency and gold at the end of each year:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2019-12-31")

# total reserves including gold, from millions of dollars to dollars
reserves = economics.get_foreign_exchange_reserves(countries="China") * 1_000_000
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["2005":"2017"]

lost = reserves.loc["2016"] - reserves.loc["2014"]
lost_share = reserves.loc["2016"] / reserves.loc["2014"] - 1

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

# the price of a dollar at the end of 2016 against the day before the devaluation
weaker = yuan.loc["2016-12-30"] / yuan.loc["2015-08-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="cny-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of China at the end of each year, 2005 to 2017" code=code_reserves mcp="What were the total foreign exchange reserves of China including gold at the end of each year from 2005 to 2017 according to the World Bank, and by how much did they fall between the end of 2014 and the end of 2016?" %}

**In two years China's reserves fell by about $800 billion, a fifth of the total.** In each of the nine years before they had grown. Part of the fall came from the lower dollar value of the euros and yen in the reserves, and the rest mostly from selling dollars to slow the yuan's fall.

The 'one-off' adjustment turned into a slide all the same. By the end of 2016 a dollar bought about 12% more yuan than on the day before the devaluation. China had reached that point in small steps over a year and a half, and while it kept the fall from happening in a week, its reserves shrank by a fifth.

## Then and Now: The Yuan Passed 7 and Markets Shrugged

Four years later the yuan made its next sharp move. In August 2019, in the middle of a tariff dispute with the United States, a dollar cost more than 7 yuan for the first time since 2008:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yuan = rates["China"].dropna()

one_day = yuan.pct_change().loc["2019-08-05"]

# the same rate up to the end of 2025, and where it stood then against the day before the devaluation
since_2019 = yuan.loc["2019-01-02":"2025-12-31"]
end_2025 = yuan.loc["2025-12-31"] / yuan.loc["2015-08-10"] - 1
yuan = yuan.loc["2019-01-02":"2019-12-31"]

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-03", end_date="2019-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)


def around(last_close_before, before=20, after=60):
    position = days.index(last_close_before)
    path = sp500.iloc[position - before : position + after + 1]
    return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-before, after + 1))


# the index from 20 trading days before to 60 after the last close before the yuan fell, with that close at 100
paths = pd.DataFrame({"Around 11 August 2015": around("2015-08-10"), "Around 5 August 2019": around("2019-08-02")})
```
{% endcapture %}
{% include ft-chart.html id="cny-then-now" src="/assets/data/article-charts.json" label="Chinese yuan per US dollar in 2019 and from 2019 to 2025, and the S&P 500 around 11 August 2015 and 5 August 2019" code=code_then_now mcp="What was the daily BIS exchange rate of the Chinese yuan against the US dollar from 2 January 2019 to 31 December 2025, how did its close of 31 December 2025 compare with 10 August 2015, and how did the S&P 500 (^GSPC) move from 20 trading days before to 60 trading days after its closes of 10 August 2015 and 2 August 2019 when each of those closes is set to 100?" %}

The fall of that day was a little smaller than the one of 2015, and the S&P 500 lost 3%, its worst day of the year. The US Treasury named China a currency manipulator the same evening.[^treasury]

**This time the S&P 500 needed about a month to get properly back above where it had stood before the fall, where in 2015 that had taken about three months.** It had already got there briefly on the fourth trading day, before slipping back. The size of the move can't explain the difference. In 2015 nobody outside the central bank knew what the new rule meant or how far the yuan would be allowed to go, and the Chinese stock market was falling at the same time. In 2019 the rule had been in use for four years and the cause, the tariffs, was public.

The yuan has moved in both directions since. It was strongest early in 2022 and weakest in April 2025, when the United States and China raised their tariffs on each other's goods once more. At the end of 2025 a dollar still bought about 13% more yuan than on the day before the devaluation of 2015.

For a managed currency I would therefore watch more than the rate itself. Next to the rate, the effective exchange rate shows the pressure that builds up while the rate against the dollar looks calm, the reserves show what that calm costs, and the country's own stock market shows how nervous investors already are on the day the rate moves.

[^pboc]: [Xinhua via People's Daily, "China improves exchange rate formation system; yuan falls sharply", 11 August 2015](https://en.people.cn/n/2015/0811/c90000-8934466.html){:target="_blank"}
[^clark]: [John Clark, China's Evolving Managed Float, Federal Reserve Bank of New York Staff Report 828, 2017](https://www.newyorkfed.org/research/staff_reports/sr828){:target="_blank"}
[^imf]: [IMF, Executive Board completes review of SDR basket and includes the Chinese renminbi, 30 November 2015](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr15540){:target="_blank"}
[^rescue]: [Reuters via Mail & Guardian, "China stocks rise after Beijing slaps curbs on selling", 9 July 2015](https://mg.co.za/article/2015-07-09-china-stocks-rise-after-beijing-slaps-curbs-on-selling){:target="_blank"}
[^bis]: [Robert McCauley and Chang Shu, Recent RMB policy and currency co-movements, BIS Working Paper 727, 2018](https://www.bis.org/publ/work727.htm){:target="_blank"}
[^fed]: [Federal Reserve, statement of 17 September 2015](https://www.federalreserve.gov/newsevents/pressreleases/monetary20150917a.htm){:target="_blank"}
[^treasury]: [US Treasury, Treasury Designates China as a Currency Manipulator, 5 August 2019](https://home.treasury.gov/news/press-releases/sm751){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates of the Bank for International Settlements, 2005 to 2019, and for the yuan up to 31 December 2025; the yearly real effective exchange rate of China from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2005 to 2016; daily closes of the Shanghai Composite, the S&P 500 and the VIX via FinancialModelingPrep, 2005 to 2019; the World Bank's total reserves including gold, which come from the IMF's International Financial Statistics, 2005 to 2017; and the policy rates of the Bank for International Settlements.

**How the series is built:** the exchange rate is the number of yuan a dollar buys in the onshore market on each trading day. It is the market rate and not the daily fixing of the People's Bank of China, so the change of 11 August 2015 is the move in the market. The real effective exchange rate is a yearly average against trading partners, weighted by trade and adjusted for inflation. The three indices are closing values without dividends. Reserves are the level at the end of the year in US dollars.

**What I did to it:** I took the change in the exchange rate on the previous trading day, rebased the dollar's price in yuan, euros, yen, ringgit and lira to 100 on a start date, measured each close of the Shanghai Composite against the highest close since 2 January 2014, and converted reserves from millions of dollars to dollars. For the comparison of 2015 and 2019, each line is the S&P 500 divided by its last close before the yuan fell.

**Limits:** the real effective exchange rate is yearly, so it can't show the months around the devaluation. Reserves are valued in dollars, and part of their fall in 2015 comes from the lower dollar value of the euros and yen in them and not from sales. The series show the timing and the size of the moves. The reasons for the devaluation and for the reaction of share prices come from the sources named in the text and from my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** John Clark, "[China's Evolving Managed Float: An Exploration of the Roles of the Fix and Broad Dollar Movements in Explaining Daily Exchange Rate Changes](https://www.newyorkfed.org/research/staff_reports/sr828){:target="_blank"}" (Federal Reserve Bank of New York Staff Report 828, 2017), on how the daily fixing was set after August 2015. Robert McCauley and Chang Shu, "[Recent RMB policy and currency co-movements](https://www.bis.org/publ/work727.htm){:target="_blank"}" (BIS Working Paper 727, 2018), on how other currencies came to move with the yuan. Sonali Das, "[China's Evolving Exchange Rate Regime](https://ideas.repec.org/p/imf/imfwpa/2019-050.html){:target="_blank"}" (IMF Working Paper 2019/050, 2019), on the steps from the peg to a managed float.

{% include ft-charts-script.html %}
