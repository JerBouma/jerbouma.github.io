---
title: "Altria and the 1998 Tobacco Settlement: Smokers Paid the Bill"
seo_title: "Tobacco Settlement 1998: What It Did to Philip Morris (Altria)"
date: 2029-01-09 15:00:00 +0100
last_modified_at: 2028-01-25
permalink: /articles/altria-tobacco-settlement-1998
excerpt: "In 1998 the cigarette makers agreed to pay the states $206 billion over 25 years. Philip Morris passed the bill on to smokers, and still its shares lost two thirds in the fifteen months after the deal."
description: "The 1998 tobacco Master Settlement Agreement: how Philip Morris (Altria) passed $206 billion on to smokers, why its shares fell two thirds and how they recovered."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "American states had sued the cigarette makers for the cost of treating sick smokers. In November 1998 forty-six states settled with them, and Philip Morris had to work out who would pay."
cover:
  image: /assets/images/articles/altria-tobacco-settlement-1998/cover.jpg
  alt: "A black wooden tobacco barn with an open door and bales of hay inside, behind a field of yellow wildflowers in Kentucky."
  credit: "A traditional black Kentucky tobacco barn, photo by Carol M. Highsmith, between 1980 and 2006, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:A_traditional_black_Kentucky_tobacco_barn_LCCN2011632269.tif"
  position: "50% 55%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 23 November 1998 the attorneys general of 46 American states signed a deal with the four largest cigarette makers. The companies would pay the states about $206 billion over the next 25 years, and keep paying for as long as they sold cigarettes. They also gave up cartoon characters, billboards and most of the other ways they had used to sell their brands.[^msa] That same Monday Philip Morris raised the price of Marlboro and its other brands by a record 45 cents a pack, and its rivals followed.[^price]

Who pays for the largest legal settlement in American history, and what does it do to the company that pays the biggest share? Smokers paid for most of it, through the price of a pack. The shareholders of Philip Morris still lost two thirds of their money in the fifteen months after the deal, because it settled with the states and not with everyone else who wanted to sue. Over the following years, as the courts dealt with those claims, the shares did far better than the market. I use Philip Morris's share prices, dividends and annual accounts from 1985 to 2025, and compare the shares with the S&P 500.

## The States Sued for Their Medical Bills

For decades the tobacco companies had won almost every case brought against them. A smoker who sued had chosen to smoke, and juries agreed. In 1994 Mississippi's attorney general, Mike Moore, tried something else. The state itself had never smoked a cigarette, but it paid for the hospital care of poor smokers through Medicaid, and it wanted that money back. Within a few years some forty states had followed.

The companies' position got weaker by the month. Internal documents came out in court that showed what the industry had known about nicotine and cancer, and in 1997 the smallest of the large makers, Liggett, broke ranks and admitted that smoking caused disease. That summer the industry and the states agreed on a national deal worth $368.5 billion. It needed a law from Congress, and the bill died in the Senate in June 1998. Mississippi, Florida, Texas and Minnesota settled on their own, and the other 46 states signed the Master Settlement Agreement that November.

Philip Morris had the most at stake. It sold Marlboro, the best-selling cigarette in the country, and close to half of all cigarettes smoked in America. It was also much more than a tobacco company: it owned Kraft, the largest food company in the country, and the brewer Miller. Investors liked the deal at first. On the day it was signed, the shares closed at their highest level of the year.

## The Settlement Became Part of the Price

The payments weren't a fixed bill for each company. They were worked out from the number of cigarettes each one sold, so the cost came with every pack, much like a tax. That made it easy to pass on, and analysts saw the 45 cents as the money for the settlement.

**Philip Morris sold fewer packs and earned more on each one.** Higher prices do make people smoke less, and that was part of what the states wanted, but smokers are rather loyal customers.

The deal also protected the companies that signed it. A new, small cigarette maker could have sold cheaper packs without the settlement costs. To prevent that, the states passed laws that made every maker outside the deal put money aside for each cigarette it sold, and the advertising limits made it hard for a newcomer to build a brand. With nearly half the market and the best-known brand, Philip Morris had the most to gain from a market in which the ranking of the brands could hardly change.

## Then Shareholders Lost Two Thirds

The settlement had two large holes. It ended the claims of the states, but not those of the smokers themselves, and not those of the federal government. Claims from both came quickly.

In September 1999 the Justice Department sued the industry to recover what the federal government had spent on sick smokers through Medicare, its health insurance for older Americans, and other programmes, and it charged the companies with racketeering.[^doj] In Florida a class action, a single lawsuit for a whole group of people, on behalf of every smoker in the state who had fallen ill was already in court. Next to that, money was pouring into technology shares in those months, and a company that sold cigarettes, cheese and beer looked dull and dangerous at the same time.

The share price shows how the years around the settlement went:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Philip Morris (Altria, MO) and the S&P 500, fetched two years at a time
parts = []
for start, end in [("1996-01-01", "1997-12-31"), ("1998-01-01", "1999-12-31"), ("2000-01-01", "2001-12-31")]:
    toolkit = Toolkit(["MO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 31 December 1996 set to 100
price = close.loc["1996-12-31":"2001-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mos-price" src="/assets/data/article-charts.json" label="Daily closing price of Philip Morris and the S&P 500 with 31 December 1996 set to 100, to 31 December 2001" code=code_price mcp="What were the closing prices of Altria (MO) and the S&P 500 (^GSPC) on 31 December 1996, 23 November 1998, 14 February 2000, 14 July 2000 and 31 December 2001?" %}

**By February 2000 the shares had lost about two thirds of their value since the day the settlement was signed.** The S&P 500 was higher over the same months.

In July 2000 the Florida jury decided. It awarded the smokers $145 billion in punitive damages, money meant to punish the companies, the largest award in American history, and Philip Morris's share of it was about $74 billion.[^verdict] That was more than the whole company was worth on the stock market that day, and yet the shares hardly moved.

## The Courts Gave the Shares Back

The award never had to be paid. In 2003 a Florida appeals court threw it out, and in 2006 the Florida Supreme Court agreed that it was far too high and that the smokers' cases had to be tried one by one.[^engle] Many of those cases were brought and some were won, but one at a time they were a cost the company could carry. In the federal lawsuit a judge ruled in 2006 that the companies had misled the public for decades, but none of the billions the government had asked for were awarded.

All that time Philip Morris kept paying and raising its dividend. For someone who bought near the low, the dividends alone came to about 10% of the price paid each year. Philip Morris took the name Altria in January 2003. Counting the dividends, a shareholder who held on through the low came out well ahead of the market:

{% capture code_return %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily close and dividend of Altria (MO), and the S&P 500 total return index, fetched two years at a time
blocks = [("1998-01-01", "1999-12-31"), ("2000-01-01", "2001-12-31"), ("2002-01-01", "2003-12-31"), ("2004-01-01", "2005-12-31"), ("2006-01-01", "2007-03-31")]
altria, index = [], []
for start, end in blocks:
    toolkit = Toolkit(["MO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    data = toolkit.get_historical_data()
    altria.append(pd.DataFrame({"close": data["Close"]["MO"], "dividend": data["Dividends"]["MO"]}))
    toolkit = Toolkit(["^SP500TR"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    index.append(toolkit.get_historical_data()["Close"]["^SP500TR"])
altria = pd.concat(altria).dropna(subset=["close"])
index = pd.concat(index).dropna()
altria.index = altria.index.astype(str)
index.index = index.index.astype(str)

# every dividend put back into the shares on the day it is paid
daily = (altria["close"] + altria["dividend"].fillna(0)) / altria["close"].shift(1)
growth = pd.DataFrame({"Altria": daily.fillna(1).cumprod(), "S&P 500": index}).loc[:"2007-03-30"].dropna()

# the last value of each month, November 1998 set to 100
months = growth.groupby(growth.index.str[:7]).last()
rebased = months.loc["1998-11":] / months.loc["1998-11"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mos-return" src="/assets/data/article-charts.json" label="Total return of Altria and the S&P 500 with dividends reinvested, November 1998 set to 100, to March 2007" code=code_return mcp="What were the closing prices and dividends of Altria (MO), and the closing values of the S&P 500 total return index (^SP500TR), from November 1998 to March 2007?" %}

**From the settlement to March 2007 Altria returned about 11% a year with dividends, against 4% for the S&P 500.** When Jeremy Siegel went through the history of the S&P 500 a few years later, he found that Philip Morris had been the best stock of all, with about 17% a year from 1925 to 2003, dividends reinvested.[^siegel]

That doesn't mean the return came for free. Finance teaches that a higher return is the reward for a risk, and here the risk was real: in 2000 one Florida jury had put a price on the company that was larger than the company. Shareholders who held on were paid for carrying that risk. The chart only shows how things turned out, and not what would have happened if the award had stood.

## What Remained Kept Half of Every Dollar

In 2007 Altria handed its shares in Kraft to its own shareholders, and in 2008 it did the same with Philip Morris International, the business outside the United States. What was left was mainly the American cigarette business, the part that paid the settlement. After the split Altria's operating margin, the share of revenue left after the costs of running the business, climbed a long way:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# operating income as a share of revenue, and revenue in billions of dollars
margin = income["Operating Income"] / income["Revenue"]
revenue = income["Revenue"] / 1e9

# up to 2005 the whole group, from 2006 without Kraft and Philip Morris International
group, altria = margin.loc[:"2005"], margin.loc["2006":]
```
{% endcapture %}
{% include ft-chart.html id="mos-margin" src="/assets/data/article-charts.json" label="Operating margin and revenue of Philip Morris and Altria, 1985 to 2025" code=code_margin mcp="What were the revenue, operating income and operating margin of Altria (MO) in each year from 1985 to 2025?" %}

**Altria's operating margin went from about 30% in 2006 to well over 50% in the early 2020s.** Americans smoked fewer and fewer cigarettes, and Altria kept raising the price of each pack by more than it lost in volume, so revenue grew only slowly while profit grew much faster. In 2025 Altria's revenue was $20.1 billion and its operating margin 49%, and it was still making the payments it had agreed to in 1998.

## Then and Now: The Opioid Distributors Paid Over Eighteen Years

More than twenty years later the states took the same approach to another industry. Nearly every state and thousands of cities and counties had sued the companies that shipped prescription painkillers to pharmacies, to recover the cost of the opioid crisis. On 21 July 2021 the three largest distributors, McKesson, Cardinal Health and AmerisourceBergen, agreed with the attorneys general to pay up to $21 billion over 18 years, with Johnson & Johnson adding $5 billion.[^opioid] As with tobacco, the bill was spread over many years, and the deal only took effect once enough states and local governments had signed on, which happened in February 2022.

McKesson, the largest of the three, did well in the years that followed:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of McKesson and the S&P 500, fetched two years at a time
parts = []
for start, end in [("2021-01-01", "2022-12-31"), ("2023-01-01", "2024-12-31"), ("2025-01-01", "2025-12-31")]:
    toolkit = Toolkit(["MCK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 20 July 2021 set to 100
price = close.loc["2021-07-20":]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mos-then-now" src="/assets/data/article-charts.json" label="Daily closing price of McKesson and the S&P 500 with 20 July 2021 set to 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of McKesson (MCK) and the S&P 500 (^GSPC) on 20 July 2021, 25 February 2022 and 31 December 2025?" %}

**By the end of 2025 McKesson's shares were worth more than four times as much as before the deal, while the S&P 500 had risen by about 60%.** Most of that came from the business itself, which grew with the drugs it delivered, so the chart shows the timing and not the cause. What the settlement did was turn a claim nobody could put a size on into a payment that could be planned for.

The lesson from Philip Morris is in who was left out. In 1998 a deal with the states looked like the end of the matter, and the shares fell hard in the months after it, because the smokers and the federal government could still sue. When a company settles, I would read first which claims the deal closes and which it leaves open, and then how the payments are tied to what the company sells.

[^msa]: [California Department of Justice, Tobacco Master Settlement Agreement summary](https://oag.ca.gov/node/235){:target="_blank"}
[^price]: [CBS News (AP), "Cigarette Prices Going Up", 23 November 1998](https://www.cbsnews.com/news/cigarette-prices-going-up/){:target="_blank"}
[^doj]: [US Department of Justice, press release on the lawsuit against the tobacco industry, 22 September 1999](https://www.justice.gov/archive/opa/pr/1999/September/428civ.htm){:target="_blank"}
[^verdict]: [Public Citizen, "Record-setting Jury Award Against Tobacco Industry in Miami Case Is Just First Step in Legal Process", 14 July 2000](https://www.citizen.org/news/record-setting-jury-award-against-tobacco-industry-in-miami-case-is-just-first-step-in-legal-process/){:target="_blank"}
[^engle]: [CBS News (AP), "Court Rejects $145B Award To Smokers", 2006](https://www.cbsnews.com/news/court-rejects-145b-award-to-smokers-17-08-2006){:target="_blank"}
[^siegel]: [Knowledge at Wharton, "Jeremy Siegel's Latest Book Lays out the Future for Investors", 23 March 2005](https://knowledge.wharton.upenn.edu/podcast/knowledge-at-wharton-podcast/jeremy-siegels-latest-book-lays-out-the-future-for-investors/){:target="_blank"}
[^opioid]: [California Department of Justice, proposed $26 billion settlement with opioid distributors and Johnson & Johnson, 21 July 2021](https://oag.ca.gov/news/press-releases/attorney-general-bonta-announces-proposed-26-billion-settlement-opioid){:target="_blank"}

### Data and method

**Source:** the share prices, dividends and annual accounts of Philip Morris and Altria (ticker MO) and McKesson are from FinancialModelingPrep, the S&P 500 and its total return index from S&P Dow Jones Indices through the same provider. The terms of the settlement follow the summary of the California Department of Justice.

**How the series is built:** prices are adjusted for share splits and leave out dividends, except on the total return chart. Revenue is net of excise taxes. Up to 2005 the accounts are those of the whole group with Kraft, Miller (sold in 2002) and the international tobacco business; from 2006 they are restated without Kraft and Philip Morris International.

**What I did to it:** prices are set to 100 at the start of each chart. On the total return chart each dividend is reinvested on the day it was paid. From November 1998 to March 2007 that gives 11.3% a year for Altria and 4.1% for the S&P 500. The low was on 14 February 2000, 67.5% below the close on the day of the settlement. The dividend at the low is the dividend paid in 2000 against the price of 9 March 2000, 10.4%. The market value in July 2000 is the close of $24.50 on the day of the verdict times 2.27 billion shares, the average number in 2000, about $56 billion.

**Limits:** the price data isn't adjusted for the spin-offs of Kraft in March 2007 and Philip Morris International in March 2008, so the total return stops before them. The accounts before and after 2006 cover different businesses and can't be compared with each other. Philip Morris's share of the Florida award is as reported by the press, and the award was in the name of Philip Morris Inc., the tobacco subsidiary. Taxes and trading costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jeremy Siegel and Jeremy Schwartz, "[Long-Term Returns on the Original S&P 500 Companies](https://econpapers.repec.org/RePEc:taf:ufajxx:v:62:y:2006:i:1:p:18-31){:target="_blank"}", Financial Analysts Journal (2006). Jeremy Bulow and Paul Klemperer, "[The Tobacco Deal](https://www.brookings.edu/wp-content/uploads/2016/07/1998_bpeamicro_bulow.pdf){:target="_blank"}", Brookings Papers on Economic Activity: Microeconomics (1998), on how the payments work like a tax and who pays them.

{% include ft-charts-script.html %}
