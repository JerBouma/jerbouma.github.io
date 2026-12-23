---
title: "Why Did Gold Peak in 2011? It Doubled, Then Fell 39%"
seo_title: "Gold's 2011 Peak: Why the Price Doubled and Then Fell 39%"
date: 2034-01-10 15:00:00 +0100
last_modified_at: 2034-01-10
permalink: /articles/gold-peak-2011
excerpt: "After the financial crisis of 2008 gold more than doubled in under three years, to $1,772 an ounce in September 2011. The inflation its buyers feared never came, and by December 2015 the price was 39% lower."
description: "Gold's 2011 peak in data: the price more than doubled from November 2008 to $1,772 in September 2011, then fell 39% by December 2015, worst in 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After the crisis of 2008 the Federal Reserve bought bonds with newly created money, and many investors were sure that inflation would follow. They bought gold to protect themselves, until it became clear that inflation was not coming."
cover:
  image: /assets/images/articles/gold-peak-2011/cover.jpg
  alt: "A worker in a silver heat-protective suit and helmet pours glowing molten gold from a large furnace into a row of ingot moulds, with sparks flying."
  credit: "Gold pour at the LaRonde mine, Agnico-Eagle Mines Limited, 2006, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:LaRonde_Gold_Pour.jpg"
  position: "50% 50%"
  creator: "Agnico-Eagle Mines Limited"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 6 September 2011 gold traded at a record of about $1,920 an ounce.[^record] That same morning the Swiss National Bank said it would no longer let its franc rise above 1.20 to the euro, and that it would buy foreign currency in unlimited amounts to defend that line.[^snb] Investors had been piling into the franc, as they had into gold, because both seemed safe places for their money. A month earlier Standard & Poor's had taken away the top credit rating of the United States, and the euro area was struggling with the debts of Greece and Italy. By the end of that day gold had come down from its high, and it would not see such a price again for nine years.

Why did gold rise so far after the financial crisis, and why did it stop there? In under three years the price more than doubled, while the Federal Reserve bought bonds with new money and safe bonds paid almost nothing after inflation. Next to that, investors feared for the dollar and for the euro. The inflation they were insuring against did not arrive, and by the end of 2015 gold had lost about two fifths of its value, with its sharpest falls in the spring of 2013. This is the story of that rise and fall, with the World Bank's monthly gold prices, US real yields from the Treasury and daily futures prices, from 2000 to 2025.

## The Fed Bought Bonds and Gold More Than Doubled

Gold had been rising since the start of the century, when an ounce cost less than $300. Funds that held gold bars and traded on the stock exchange made it easy to buy, and every year more investors did. When Lehman Brothers collapsed in September 2008, the price at first fell, because investors sold whatever they could to raise cash. In November 2008 the Federal Reserve announced that it would buy mortgage bonds with money it created for the purpose, and in December it cut its rate to almost zero.[^nyfed] It extended the purchases in March 2009 and started a second round in November 2010. Many investors expected that so much new money would end in inflation and a weaker dollar, and gold was their insurance against both:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"]
gold.index = gold.index.astype(str)

real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States")["Gold"]
real.index = real.index.astype(str)
# the consumer price index has no figure for October 2025
real = real.interpolate(limit_area="inside")

to_2016 = gold.loc["2000-01":"2016-12"]
real_to_2016 = real.loc["2000-01":"2016-12"]
real_to_2025 = real.loc["2000-01":"2025-12"]

# from the low after Lehman Brothers to the peak, and from the peak to December 2015
rise = gold.loc["2011-09"] / gold.loc["2008-11"]
fall = gold.loc["2015-12"] / gold.loc["2011-09"] - 1

# December 2025 against the peak, in dollars and after inflation
december_2025 = gold.loc["2025-12"] / gold.loc["2011-09"]
december_2025_real = real.loc["2025-12"] / real.loc["2011-09"]
```
{% endcapture %}
{% include ft-chart.html id="g11-price" src="/assets/data/article-charts.json" label="Gold price by month, 2000 to 2016, and after inflation, 2000 to 2016 and 2000 to 2025" code=code_price mcp="In the World Bank commodity price data, what was the monthly gold price from January 2000 to December 2025, also deflated with United States consumer prices, and by how much did it change from November 2008 to September 2011 and from September 2011 to December 2015?" %}

**From November 2008 to September 2011 the gold price more than doubled, to $1,772 an ounce.**

That is the average of the month. On the best single days, in late August and early September, gold traded above $1,900. After inflation the price stayed below its [peak of January 1980](/articles/gold-peak-1980): in dollars of December 2025, September 2011 comes to about $2,500 an ounce.

## Safe Bonds Paid Nothing After Inflation

Gold pays no interest, so holding it costs you what you could have earned elsewhere. The usual measure of that cost is the real yield: what a safe ten-year US government bond pays on top of inflation, read from the bonds whose payments rise with consumer prices. Before the crisis that was about 2% a year. Then the Fed's purchases and the hunt for safe assets pushed it down:

{% capture code_real_yield %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2015-12-31")

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
real_yield = real_yields[("United States", "10Y")].dropna()
real_yield.index = real_yield.index.to_timestamp()
real_yield = real_yield.resample("ME").mean()
real_yield.index = real_yield.index.strftime("%Y-%m")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"]
gold.index = gold.index.astype(str)

window = pd.DataFrame({"Gold": gold, "Real yield": real_yield}).loc["2006-01":"2015-12"]

lowest_month = window["Real yield"].idxmin()
```
{% endcapture %}
{% include ft-chart.html id="g11-real-yield" src="/assets/data/article-charts.json" label="Gold price and the US 10-year real yield by month, 2006 to 2015" code=code_real_yield mcp="What were the monthly average gold price in the World Bank commodity price data and the average of the daily US 10-year real yield in each month from January 2006 to December 2015, and what was that average in September 2011 and in November 2012?" %}

**In September 2011, when gold peaked, a ten-year US government bond paid almost nothing on top of inflation.**

For most of these years the two moved against each other, as they did until 2021, which I looked at more closely in [Do Real Yields Drive the Gold Price?](/articles/gold-real-yields) But the real yield does not explain the peak. It kept falling for more than a year after September 2011, to about minus 0.8% in November 2012, and in that time gold did not rise any further. It moved sideways and ended 2012 a little lower, so whatever pushed it to the top had already gone by then.

## A Summer of Fear Ended in Four Days

That last push had more to do with fear. In the summer of 2011 the American Congress argued for months about raising the government's debt limit, and on 5 August Standard & Poor's lowered the rating of the United States from AAA to AA+, the first downgrade in its history. At the same time, investors worried that the debt problems of Greece would spread to Italy and Spain. They bought gold through August:

{% capture code_summer %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GCUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-07-01", end_date="2011-12-30", benchmark_ticker=None)

gold = toolkit.get_historical_data()["Close"]

# from the day before the downgrade to the highest close, and from the day before Operation Twist to 26 September
summer = gold.loc["2011-08-22"] / gold.loc["2011-08-04"] - 1
after_twist = gold.loc["2011-09-26"] / gold.loc["2011-09-20"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g11-summer" src="/assets/data/article-charts.json" label="Gold futures price by trading day, 1 July to 30 December 2011" code=code_summer mcp="What was the daily closing price of gold futures (GCUSD) from 1 July to 30 December 2011, and by how much did it change from 4 to 22 August 2011 and from 20 to 26 September 2011?" %}

**In the two and a half weeks after the downgrade, gold rose by 14%.**

On 21 September the Fed announced that it would sell short-term bonds it held and buy long ones with the money, a plan that became known as Operation Twist.[^nyfed] It added no new money, which took away part of the reason many people held gold. Between the day before the announcement and 26 September, four trading days, gold lost about 12%. It did not get back to its summer high until 2020.

## Gold Broke in April 2013

Consumer prices in the United States rose by almost 4% in the twelve months to September 2011, the same month gold peaked. From 2012 to 2015 inflation averaged a little over 1% a year, and with inflation that low much of the reason to hold gold was gone. In the spring of 2013 the selling turned into a rush:

{% capture code_crash %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["GCUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-03-01", end_date="2013-07-31", benchmark_ticker=None)

gold = toolkit.get_historical_data()["Close"]

# the two trading days of 12 and 15 April 2013, and from the day before the testimony to the low of June
two_days = gold.loc["2013-04-15"] / gold.loc["2013-04-11"] - 1
taper = gold.loc["2013-06-27"] / gold.loc["2013-05-21"] - 1

economics = Economics(start_date="2004-01-01", end_date="2015-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
consumer_prices = shiller["Consumer Price Index"]

inflation = (consumer_prices / consumer_prices.shift(12) - 1).loc["2005-01":"2015-12"]
inflation_2012_2015 = inflation.loc["2012-01":"2015-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="g11-crash" src="/assets/data/article-charts.json" label="Gold futures price by trading day, 1 March to 31 July 2013" code=code_crash mcp="What was the daily closing price of gold futures (GCUSD) from 1 March to 31 July 2013, by how much did it change from 11 to 15 April 2013 and from 21 May to 27 June 2013, and what was the average yearly US inflation rate from 2012 to 2015 in Robert Shiller's data?" %}

**On 12 and 15 April 2013 gold lost 13%, its largest fall in more than 30 years.**[^april]

One trigger was a report that Cyprus, which had just been rescued by the rest of the euro area, might sell some of its gold reserves to help pay for the rescue.[^april] In May, Ben Bernanke, the chairman of the Fed, told Congress that the Fed could slow its bond purchases, and at his press conference of 19 June he said it expected to do so later that year and to stop buying around the middle of 2014.[^presser] Bond yields jumped, the real yield rose above zero within weeks, and by the end of June gold had lost about an eighth more. It kept falling until December 2015, when the Fed raised its rate for the first time since 2006. By then the price was 39% below its peak.

## Then and Now: After 2020 Gold Fell by Only 15%

Nine years later the same story seemed to start again. When the pandemic hit in 2020, the Fed cut its rate to zero and bought bonds on a far larger scale than after 2008. The real yield fell to about minus 1%, and in August 2020 gold reached a new monthly record of $1,969. Then, in 2021 and 2022, inflation did come, and the Fed raised its rate faster than it had in decades. The real yield rose to about 1.6% by October 2022, a larger jump than in 2013. Measured from each peak, the two falls look very different:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

gold = economics.get_commodity_prices(commodity="Gold")["Gold"]
gold.index = gold.index.astype(str)

months = range(-36, 52)


def around(peak: str) -> list:
    """The gold price from three years before to 51 months after a month, that month = 100."""
    start = list(gold.index).index(peak)
    return [gold.iloc[start + month] / gold.iloc[start] * 100 for month in months]


then_and_now = pd.DataFrame({"September 2011": around("2011-09"), "August 2020": around("2020-08")}, index=list(months))

fall_2020 = gold.loc["2020-09":"2023-12"].min() / gold.loc["2020-08"] - 1

real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
real_yield = real_yields[("United States", "10Y")].dropna()
real_yield.index = real_yield.index.to_timestamp()
real_yield = real_yield.resample("ME").mean()
real_yield.index = real_yield.index.strftime("%Y-%m")
real_yield_2020_2022 = real_yield.loc[["2020-08", "2022-10"]]
```
{% endcapture %}
{% include ft-chart.html id="g11-then-now" src="/assets/data/article-charts.json" label="Gold price from three years before to 51 months after its peaks of September 2011 and August 2020, peak month = 100" code=code_then_now mcp="In the World Bank commodity price data, what was the monthly gold price from September 2008 to December 2015 and from August 2017 to November 2024, and by how much did it fall from September 2011 and from August 2020 to its lowest month in the years after?" %}

**After its peak of August 2020 gold fell by only 15%, against 39% after September 2011, and by April 2023 it was at a new record.**

One difference was the buyers. Central banks bought more gold in 2022 than in any year the World Gold Council had recorded, about 1,080 tonnes, and they kept buying in the years after.[^wgc] After 2011 the selling came from investors who had bought as insurance against inflation, and they had little reason to stay. My reading is that this, more than the real yield, decided how far the price fell. The data shows the timing, not the cause.

That rise went much further. In December 2025 gold cost $4,309 an ounce on average, about two and a half times the peak of 2011, and after inflation it had first passed the level of September 2011 in August 2024. For anyone watching gold, I would follow two things: the real yield, which says what it costs to hold it, and who is buying.

[^snb]: [Swiss National Bank, "Swiss National Bank sets minimum exchange rate at CHF 1.20 per euro", 6 September 2011](https://www.snb.ch/en/publications/communication/press-releases/2011/pre_20110906){:target="_blank"}
[^record]: [Gulf News (Reuters and Bloomberg), "Gold falls back from record high", 6 September 2011](https://gulfnews.com/amp/story/business%2Fmarkets%2Fgold-falls-back-from-record-high-1.862330){:target="_blank"}
[^nyfed]: [Federal Reserve Bank of New York, Large-Scale Asset Purchases](https://www.newyorkfed.org/markets/programs-archive/large-scale-asset-purchases){:target="_blank"}
[^april]: [TheJournal.ie, "Gold prices hit biggest slump in 30 years", 16 April 2013](https://www.thejournal.ie/gold-prices-hits-biggest-slump-in-30-years-872102-Apr2013/){:target="_blank"}
[^presser]: [Federal Reserve, transcript of Chairman Bernanke's press conference, 19 June 2013](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20130619.pdf){:target="_blank"}
[^wgc]: [World Gold Council, Central Bank Gold Reserves Survey](https://www.gold.org/goldhub/research/central-banks-survey){:target="_blank"}

### Data and method

**Source:** monthly gold prices come from the World Bank's Commodity Price Data (The Pink Sheet), 2000 to 2025. The US 10-year real yield comes from the US Treasury's daily real yield curve rates, 2006 to 2015 and 2020 to 2022. Daily gold prices are closing prices of COMEX gold futures from FinancialModelingPrep, for 2011 and 2013. US consumer prices come from Robert Shiller's US stock market data, 2004 to 2015.

**How the series is built:** the World Bank's gold price is the average London price of each month in US dollars per troy ounce. The real yield is the Treasury's yield of 10-year inflation-protected securities (TIPS). The futures prices are the daily close of the nearest contract in New York, which differs a little from London prices.

**What I did to it:** the real gold price is deflated with US consumer prices to dollars of December 2025. The consumer price index has no figure for October 2025, so that month's real price is filled in halfway between September and November. The daily real yields are averaged by month. Inflation is the change of the consumer price index over twelve months. For the comparison with 2020, both peaks are set to 100 and the price is shown from three years before to 51 months after, which ends in December 2015 and November 2024.

**Limits:** monthly averages hide the highest days, so the record of September 2011 shows as $1,772 and not as the $1,920 reached during trading. The real yield of late 2008 is distorted by the panic in which TIPS were sold to raise cash. The downgrade, the Cyprus reports and the Fed's announcements come from the sources and not from the data, and the role of central bank buying after 2020 is my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Claude Erb and Campbell Harvey, "[The Golden Dilemma](https://www.nber.org/papers/w18706){:target="_blank"}" (NBER Working Paper 18706, 2013), on why gold is a poor hedge against inflation over short horizons. Dirk Baur and Brian Lucey, "[Is Gold a Hedge or a Safe Haven? An Analysis of Stocks, Bonds and Gold](https://doi.org/10.1111/j.1540-6288.2010.00244.x){:target="_blank"}" (Financial Review, 2010), on gold in market panics.

{% include ft-charts-script.html %}
