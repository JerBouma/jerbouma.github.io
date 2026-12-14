---
title: "Why Did Gold Peak in 1980? A 19-Fold Rise, Then an 83% Fall"
seo_title: "Why Did Gold Peak in 1980? The Rise and the 20-Year Fall"
date: 2027-02-16 15:00:00 +0100
last_modified_at: 2027-02-16
permalink: /articles/gold-peak-1980
excerpt: "In January 1980 people stood in line to sell their gold jewellery at prices nobody had seen before. Whoever bought that month had to wait 45 years to get the same buying power back."
description: "Why did gold peak in 1980? The price rose 19-fold in ten years to $675 while cash paid less than inflation, then lost 83% in real terms by April 2001."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1970s Americans lost faith in their money, and many of them turned to the oldest alternative there is. Then a new man at the central bank set out to win that faith back."
cover:
  image: /assets/images/articles/gold-peak-1980/cover.jpg
  alt: "A black-and-white photo of a vault with gold bars stacked against the walls from the floor to above head height, around 1935."
  credit: "Photograph of a vault with gold bars, around 1935, U.S. National Archives and Records Administration, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Photograph_of_a_vault_with_gold_bars_-_NARA_-_296609.jpg"
  position: "50% 50%"
  creator: "U.S. National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1980 long lines formed outside jewellers and metal refiners in [cities around the world](https://www.csmonitor.com/1980/0124/012408.html){:target="_blank"}. People had brought jewellery, coins and family heirlooms, because gold had never been worth so much. Others were buying just as eagerly. Prices in American shops had risen by more than a tenth in a year, and a dollar bought less every month.

A few years earlier most Americans weren't even allowed to own a gold bar. So how did the metal become such an obsession, and why did the rise end that very month?

## The Dollar Let Go of Gold

After the Second World War the dollar was as good as gold, at least for governments. A foreign central bank could bring its dollars to the US Treasury and receive an ounce for every $35. By the summer of 1971 there were [more dollars abroad than gold](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"} to pay them with, inflation was rising and a run on what was left seemed close. President Richard Nixon took his advisers to Camp David for a weekend and announced on the Sunday evening that the exchange was over. From then on gold was worth whatever buyers would pay for it:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

gold = economics.get_commodity_prices(commodity="Gold")
gold.index = gold.index.astype(str)
gold = gold.loc["1968-01":"1980-12"]

# how many times the price rose in ten years and in the last twelve months
ten_years = gold.loc["1980-01"] / gold.loc["1970-01"]
last_year = gold.loc["1980-01"] / gold.loc["1979-01"]

# the setback of the mid-1970s
setback = gold.loc["1976-08"] / gold.loc["1974-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-price" src="/assets/data/article-charts.json" label="Gold price, 1968 to 1980" code=code_price mcp="What was the monthly average gold price in the World Bank commodity price data from January 1968 to December 1980, and how many times did it rise between January 1970 and January 1980 and between January 1979 and January 1980?" %}

**In ten years the price of an ounce rose to 19 times what it had been.**

It was not a smooth ride. The first wave came in the years around the oil embargo of 1973, when Arab producers cut off shipments to the United States and the cost of living jumped. Americans could only watch, since the government had [forbidden them to own gold bullion](https://fraser.stlouisfed.org/files/docs/historical/frbclev/econcomm/econcomm_19800128.pdf){:target="_blank"} since 1933, in the depths of the Great Depression. The ban was [lifted on the last day of 1974](https://www.archives.gov/federal-register/codification/executive-order/11825.html){:target="_blank"}, and the timing was painful. The price had just reached its high for the next three years, and those who rushed in on the first day saw a large part of their money disappear before it recovered.

## Savings Lost Value in the Bank

Gold pays no interest, and keeping it safe costs money. In normal times that is a good reason to leave it alone, because a savings account or a short-term government bond does pay something. The 1970s were not normal times. The interest rate set by the Federal Reserve, the American central bank, next to inflation, with the difference between the two in the second tab:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

inflation = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]
inflation.index = inflation.index.astype(str)

# the average of the daily federal funds rate in each month
policy = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
policy = policy.groupby(policy.index.astype(str).str[:7]).mean()

rates = pd.DataFrame({"Federal funds rate": policy, "Inflation": inflation}).loc["1970-01":"1985-12"]
rates["Real rate"] = rates["Federal funds rate"] - rates["Inflation"]

# before and after the turn of late 1980
before = rates.loc["1974-01":"1980-10", "Real rate"]
after = rates.loc["1980-11":"1985-12", "Real rate"]
months_below_zero = (before < 0).sum(), len(before)
averages = before.mean(), after.mean()
```
{% endcapture %}
{% include ft-chart.html id="g80-rates" src="/assets/data/article-charts.json" label="Federal funds rate, inflation and the real rate in the United States, 1970 to 1985" code=code_rates mcp="Using the BIS central bank policy rates and United States consumer price inflation over 12 months, what was the monthly average federal funds rate minus inflation from January 1970 to December 1985, in how many months between January 1974 and October 1980 was it negative, and what did it average from November 1980 to December 1985?" %}

**For much of the decade, interest did not make up for what inflation took away.**

Someone who carefully put money aside could buy less with it a year later, interest included. Seen that way, a metal that paid nothing was no worse than cash, and no government could print more of it. The Federal Reserve itself had a part in this. Its own history [blames the inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"} on years in which it let the amount of money grow too fast, partly in the belief that a bit more inflation would buy lower unemployment.

How much of the gold price this explains is less certain. Economists at the Chicago Fed [looked at five decades of data](https://www.chicagofed.org/publications/chicago-fed-letter/2021/464){:target="_blank"} and found that until 2000 gold mostly followed what people expected inflation to be, while the link with interest rates after inflation only became clear later. The two are hard to pull apart in the 1970s, as it was the fear of more inflation that made cash look so poor.

## Fear Did the Rest

In 1979 the story changed pace. The [revolution in Iran](/articles/oil-crisis-1979) sent the oil price up for the second time in a decade, and American drivers stood in line for petrol. At the end of December the Soviet Union [sent its army into Afghanistan](https://history.state.gov/milestones/1977-1980/soviet-invasion-afghanistan){:target="_blank"}. Gold and silver in 1979 and 1980:

{% capture code_spike %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

metals = economics.get_commodity_prices(commodity=["Gold", "Silver"], rounding=2)
metals.index = metals.index.astype(str)

# both prices with January 1979 at 100
spike = metals.loc["1979-01":"1980-12"]
spike = spike / spike.loc["1979-01"] * 100

# the months in which gold averaged more than $600 before 2006
gold = metals["Gold"]
months_above_600 = gold[gold > 600].loc[:"2005-12"].index.tolist()
```
{% endcapture %}
{% include ft-chart.html id="g80-spike" src="/assets/data/article-charts.json" label="Gold and silver prices with January 1979 at 100, 1979 to 1980" code=code_spike mcp="In the World Bank commodity price data, what were the monthly average gold and silver prices from January 1979 to December 1980, and how many times did each rise between January 1979 and January 1980?" %}

**Within twelve months gold had almost tripled, and most of that came in the last two months.**

Interest rates can't explain such a jump, since the gap between the Fed's rate and inflation hardly moved during 1979. The Federal Reserve Bank of Cleveland [published an article that January](https://fraser.stlouisfed.org/files/docs/historical/frbclev/econcomm/econcomm_19800128.pdf){:target="_blank"} on who was probably buying. There were people who no longer believed that inflation could be brought under control, which the article called "truly sobering". Next to that, there were buyers in the Middle East and Asia who feared war or revolution and wanted something they could hide and carry. And there were speculators, who bought because the price was going up and planned to sell to somebody else.

Silver had a story of its own. The Hunts, a Texan oil family, had built up an enormous position in it, which a [staff report of the Securities and Exchange Commission](https://www.sechistorical.org/collection/papers/1980/1982_1001_SECSilverCrisis_01.pdf){:target="_blank"} later described, and its price went up even faster than that of gold and came down harder.

On 21 January the London price [reached $850 an ounce](https://www.csmonitor.com/1980/0122/012214.html){:target="_blank"}. The article from Cleveland, published a week later, ended with the remark that what goes up sometimes comes back down.

## One Man Set Out to Break Inflation

The person who took away the reason to own gold had been in office since the previous summer. Paul Volcker, the new chairman of the Federal Reserve, had [called reporters together](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} on a Saturday evening in October 1979 to say that the Fed would now limit the amount of money itself, and let interest rates go wherever that took them. The gold buyers of that winter do not seem to have been convinced. But by the middle of 1981 the Fed's rate was far above inflation, and money in the bank clearly gained value again.

The country paid dearly for it. Unemployment rose to almost 11% in the recession that followed, farmers protested in front of the Fed's headquarters and car dealers [sent coffins](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"} with the keys of the cars they could not sell. Inflation did come down, though, and the fear that had carried gold went with it. The price in dollars of the day and after inflation, with the distance to the peak in the second tab and the years up to 2025 in the third:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

nominal = economics.get_commodity_prices(commodity="Gold")["Gold"]

# in dollars of December 2015, the last month of the period
real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]

prices = pd.DataFrame({"In dollars of December 2015": real, "In dollars of the day": nominal})
prices = prices.loc["1970-01":"2015-12"]

# how far each month is below the highest price up to that month
below_peak = prices / prices.cummax() - 1

# the largest drawdown of both series, with its peak, trough and recovery dates
econometrics = Econometrics(data=prices)

drawdowns = econometrics.get_level_significance()
drawdowns = drawdowns[["Largest Drawdown", "Drawdown Peak Date", "Drawdown Trough Date", "Recovery Date"]]

# the third tab: the same prices to the end of 2025, in dollars of December 2025
economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

long_nominal = economics.get_commodity_prices(commodity="Gold")["Gold"]
long_real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]

long_prices = pd.DataFrame({"In dollars of December 2025": long_real, "In dollars of the day": long_nominal})
long_prices = long_prices.loc["1970-01":"2025-12"]

# the first month above January 1980 in real terms, and the gain up to December 2025, in total and per year
real_2025 = long_prices["In dollars of December 2025"]
first_month_above = real_2025[real_2025 > real_2025.loc["1980-01"]].index[0]
gain = real_2025.loc["2025-12"] / real_2025.loc["1980-01"] - 1
gain_per_year = (1 + gain) ** (12 / 551) - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-real" src="/assets/data/article-charts.json" label="Gold price in dollars of the day and in dollars of December 2015, 1970 to 2015, its distance below the earlier peak, and the price to 2025 in dollars of December 2025" code=code_real mcp="Using the World Bank commodity price data from January 1970 to December 2025, what was the monthly gold price deflated with United States consumer prices, in dollars of December 2025, what was its largest drawdown after January 1980 and in which month, when did it first pass its January 1980 level, and how far above that level was it in December 2025?" %}

**After inflation, an ounce bought at the peak lost more than four fifths of its value in two decades.**

These were also years in which shops raised their prices again and again, only more slowly. Gold is often called a protection against inflation, but anyone who bought in January 1980 lost out to it for twenty years. What buyers had paid for that winter was protection against a loss of trust in money, and that trust was coming back.

## Even Governments Sold Their Gold

In May 1999 the British Treasury announced that it would [sell a large part of its gold](https://www.nao.org.uk/reports/the-sale-of-part-of-the-uk-gold-reserves/){:target="_blank"} and hold more foreign currency instead, to [make its reserves less risky](https://api.parliament.uk/historic-hansard/written_answers/2003/jan/14/gold){:target="_blank"}. Gold had been losing value for most of twenty years by then.

**The first auction was held in July, which turned out to be the month with the lowest dollar price since the 1970s.**

That autumn a group of European central banks [promised to limit their sales](https://www.ecb.europa.eu/press/pr/date/1999/html/pr990926.en.html){:target="_blank"}, and the long decline was nearly over.

Early in 2025 the buyer of January 1980 was finally whole again after inflation, 45 years later. The World Gold Council, the trade body of the gold mines, [describes that year](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025){:target="_blank"} as one of investors looking for safety and central banks that were buyers this time. In December 2025 an ounce averaged about $4,300, roughly half as much again as at the old peak in real terms. For almost half a century of waiting that comes down to less than 1% a year.

## Then and Now: A Crisis of Banks Instead of Prices

Long before that, gold had already had a second great run, which began after the turn of the century. During the financial crisis of 2008 the Fed [cut its rate to almost zero](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081216b.htm){:target="_blank"}. In the summer of 2011 [several euro countries](https://www.irishtimes.com/business/markets/investors-pour-money-into-gold-and-swiss-franc-1.593930){:target="_blank"} struggled with their debts and the United States [lost its top credit rating](https://www.wbur.org/news/2011/08/08/gold-record){:target="_blank"} at Standard & Poor's, and investors [fled to gold](https://www.foxbusiness.com/markets/gold-surges-1-percent-to-record-on-growth-woes){:target="_blank"} once more. The real price in the years around both peaks:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2015-12-31")

real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States", rounding=2)["Gold"]
real.index = real.index.astype(str)


def path(peak, before=120, after=51):
    position = list(real.index).index(peak)
    window = real.iloc[position - before : position + after + 1]
    return pd.Series((window / real.loc[peak] * 100).values, index=range(-before, after + 1))


# the real price from ten years before each peak to 51 months after it, with the peak month at 100
paths = pd.DataFrame({"Around January 1980": path("1980-01"), "Around September 2011": path("2011-09")})

# the peak of 2011 against that of 1980, in dollars of December 2015
gap = real.loc["2011-09"] / real.loc["1980-01"] - 1
```
{% endcapture %}
{% include ft-chart.html id="g80-then-now" src="/assets/data/article-charts.json" label="Real gold price around the peaks of January 1980 and September 2011, peak month at 100" code=code_then_now mcp="Using the World Bank commodity price data with an end date of 31 December 2015 and the gold price deflated with United States consumer prices, how did the real gold price of September 2011 compare with that of January 1980, and how far had the real price fallen 51 months after each of those two months?" %}

**Newspapers wrote about record prices in 2011, but after inflation gold had been more expensive in 1980.**

There were similarities. Cash again paid less than inflation, and people worried about what their money would be worth. But this time the great inflation never came. Prices in the United States were hardly rising by 2015, and gold had lost about 40% of its real value by the end of that year, without a Volcker to push it down. The Fed only [raised its rate](https://www.federalreserve.gov/newsevents/pressreleases/monetary20151216a.htm){:target="_blank"} again that December.

What the two have in common, in my reading, is that gold did well when people doubted whether somebody was looking after their money, and lost its shine once that doubt faded. The prices alone can't prove it. When gold is in the news again, I would look at what cash pays after inflation, and then at how fast the price has been rising. By the time people queue around the block, a lot of the fear is already in the price.

### Data and method

**Source:** the World Bank's monthly "[Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"}" (the Pink Sheet), gold from 1968 to 2025 and silver from 1979 to 1980; and from the Bank for International Settlements the US consumer prices ([Consumer prices](https://data.bis.org/topics/CPI){:target="_blank"}, the CPI-U of the Bureau of Labor Statistics), 1970 to 2025, and the daily central bank policy rates, 1970 to 2015.

**How the series is built:** the gold price is the monthly average of the London afternoon fixing in US dollars per troy ounce, which the source rounds to whole dollars, and silver to ten cents. Inflation is the change in US consumer prices on the same month a year earlier. The policy rate is the federal funds rate as the BIS records it.

**What I did to it:** I restated the gold price in dollars of December 2015 with the US consumer price index, and in dollars of December 2025 for the series that runs to that month. I averaged the daily federal funds rate per month and subtracted the 12-month inflation rate from it for the real rate. The drawdown is each month's price divided by the highest price up to that month, minus one. For the two peaks, each line is the real price divided by the real price of the peak month.

**Limits:** US consumer prices were not published for October 2025, so the real price has no value for that month. Monthly averages hide the daily extremes, so the $675 of January 1980 sits well below the $850 fixing of 21 January. The real rate subtracts the inflation of the past 12 months and not the inflation investors expected, which can't be observed in these series. The data shows that gold and the real rate turned together. That one caused the other, and the part played by Afghanistan, Iran and the silver market in the last months, comes from the sources named in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barsky and Lawrence Summers, "[Gibson's Paradox and the Gold Standard](https://econpapers.repec.org/RePEc:ucp:jpolec:v:96:y:1988:i:3:p:528-50){:target="_blank"}" (Journal of Political Economy, 1988), which ties the real price of gold to the real interest rate. Claude Erb and Campbell Harvey, "[The Golden Dilemma](https://econpapers.repec.org/RePEc:nbr:nberwo:18706){:target="_blank"}" (NBER Working Paper 18706, 2013), on how well gold has hedged inflation over different horizons. Robert Barro and Sanjay Misra, "[Gold Returns](https://econpapers.repec.org/RePEc:nbr:nberwo:18759){:target="_blank"}" (NBER Working Paper 18759, 2013), with the real return on gold in the United States from 1836 to 2011.

{% include ft-charts-script.html %}
