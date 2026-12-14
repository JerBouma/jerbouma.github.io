---
title: "AIG's 2008 Bailout: The Insurer That Sold Itself Off"
date: 2028-01-11 15:00:00 +0100
last_modified_at: 2028-01-11
permalink: /articles/aig-2008-bailout
excerpt: "AIG needed $182 billion of government support in 2008 over contracts that it thought could never cost it a dollar. It spent the years after that selling the company piece by piece."
description: "AIG's 2008 bailout: why the insurer ran out of cash, how $182 billion came back, and why the Asian business it sold was worth more than AIG itself in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The largest insurer in the world had promised to pay if the safest bonds on the market went wrong. It had not read the small print of its own promise."
cover:
  image: /assets/images/articles/aig-2008-bailout/cover.jpg
  alt: "A tall stone skyscraper from the 1930s seen from street level, narrowing in steps towards the top against a clear blue sky."
  credit: "70 Pine Street in New York, AIG's headquarters until it was sold in 2009, photo by Kidfly182, 2024, CC BY 4.0 (Wikimedia Commons), cropped"
  link: "https://commons.wikimedia.org/wiki/File:70_Pine_Street_005.jpg"
  position: "50% 35%"
  creator: "Kidfly182"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In August 2007 Joseph Cassano told investors that they had nothing to worry about. He ran a small unit of the insurer AIG that sold protection on bonds, and people had begun to ask about the ones that were built from American mortgages. "It is hard for us, without being flippant, to even see a scenario within any kind of realm or reason that would see us losing $1 in any of those transactions," [he said](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=297){:target="_blank"}. A few days later he left for a cycling trip through Germany and Austria.

Thirteen months after that call the US government had to keep AIG alive. How does an insurer with a trillion dollars in assets run out of money within a week, and how does it ever pay back such a rescue? The first answer is in the contracts that Cassano's unit had signed. The second is that AIG sold a large part of itself, including the business it had started with.

## A Promise With Small Print

AIG was [the largest insurer in the world](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=168){:target="_blank"} by the value of its shares, and it insured cars, houses, factories and lives in more or less every corner of it. Until 2005 it was also one of only a handful of American companies with the highest possible credit rating, and after that its rating was still very good. Cassano's unit, AIG Financial Products, had found [a way to earn money with that rating](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=169){:target="_blank"}. Banks owned bonds that were packed with mortgages, and for a small yearly fee AIG promised to make up the difference if those bonds weren't paid back. Such a promise is called a credit default swap.

It looks a lot like an insurance policy, but legally it wasn't one. An insurer has to put money aside for every policy it sells. For these swaps nobody required that, and AIG didn't do it. It only covered the safest slice of each package, and its model said with near certainty that this slice would be fine, even in a recession as bad as the worst since the Second World War.

What most of the top executives didn't know is that the contracts had [another clause](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=295){:target="_blank"}. If the bonds became worth less, or if AIG's credit rating went down, the banks [could ask for a deposit](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=170){:target="_blank"} straight away. No one had to miss a payment for that. The bonds only had to look worse than before. When the first bank, Goldman Sachs, asked for such a deposit in the summer of 2007, one of AIG's accountants was so stunned that he had to sit down.

At one point the unit had started to buy some protection of its own against a fall in the mortgage market. Cassano put a stop to it when it cost money. "I don't think the world is going to blow up," he said, [as a colleague remembered it](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=296){:target="_blank"}. House prices kept falling though, and more banks sent in their claims. Shareholders could see that something was wrong a long time before the rescue:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes, fetched in blocks of years
blocks = [("2006-01-01", "2012-12-31"), ("2013-01-01", "2019-12-31"), ("2020-01-01", "2025-12-31")]
parts = []
for start, end in blocks:
    toolkit = Toolkit(["AIG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# the last close of each month, with December 2006 set to 100
months = close.groupby(close.index.str[:7]).last()
rebased = months.loc["2006-12":] / months.loc["2006-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="aig-price" src="/assets/data/article-charts.json" label="Share price of AIG and the S&P 500, last close of each month with December 2006 set to 100, to December 2010 and to December 2025" code=code_price mcp="What were the closing prices of AIG and the S&P 500 (^GSPC) at the end of December 2006, December 2007, August 2008, February 2009, December 2010 and December 2025?" %}

**By the end of August 2008, two weeks before the rescue, AIG had already lost more than two thirds of its value.** Over the same months the stock market as a whole was down by about a tenth.

## A Trillion Dollars and No Cash

In the second week of September all eyes were on the investment bank [Lehman Brothers](/articles/lehman-brothers-2008-financial-crisis). On the Friday, while the heads of Wall Street were being called to the Federal Reserve Bank of New York to find a solution for Lehman, a team from AIG [walked into the same building](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=374){:target="_blank"} with a problem of its own. Its treasurer thought that the company had five to ten days left.

AIG owned more than a trillion dollars in bonds, buildings and other investments. But nearly all of it belonged to its insurance companies, and the regulators of those companies made sure that the money stayed there for the policyholders. The parent company could only use [$9 billion in cash](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=373){:target="_blank"}, and it was losing that from several sides at once. The banks wanted larger deposits. Investors who had lent it money for a few weeks at a time no longer wanted to. And AIG had lent out bonds of its life insurers in exchange for cash, and had put that cash into mortgages as well, so when the borrowers brought the bonds back the money wasn't there.

Over the weekend investors came and went without a deal. On Monday morning Lehman went bankrupt, and in the afternoon all three large rating agencies [lowered AIG's rating](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=378){:target="_blank"}. That was the second trigger in the small print, and it meant billions more in deposits. This is how quickly it went:

{% capture code_weeks %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AIG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2008-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

# 29 August 2008 set to 100
weeks = close.loc["2008-08-29":"2008-10-31"]
weeks = weeks / weeks.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="aig-weeks" src="/assets/data/article-charts.json" label="Daily closing price of AIG and the S&P 500 with 29 August 2008 set to 100, to 31 October 2008" code=code_weeks mcp="What were the daily closing prices of AIG and the S&P 500 (^GSPC) from 29 August 2008 to 19 September 2008, and how far did AIG fall on 15 September and over the whole period?" %}

**On that Monday alone the shares lost about 60%.** A day later, in the evening, the Federal Reserve announced that it would [lend AIG up to $85 billion](https://www.federalreserve.gov/newsevents/pressreleases/other20080916a.htm){:target="_blank"}. In return the government got almost 80% of the company. It had let Lehman go the day before, but AIG's promises were on the books of large banks all over the United States and Europe, and if it failed they would all have to take the loss in the same week.

The press release also had a sentence that decided the rest of AIG's history: the loan was expected to be repaid from the sale of the company's assets.

## One Year Against Eighteen

The $85 billion wasn't enough. The government came back with more money a few times, until it had committed [$182 billion](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=379){:target="_blank"}. Part of that went to a new fund that bought the mortgage bonds from the banks, for [the full amount](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=405){:target="_blank"} AIG had promised on them. The banks didn't have to take any loss, which [drew a lot of criticism](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=407){:target="_blank"}, also from the watchdogs that kept an eye on the rescue money. AIG itself was left with this:

{% capture code_result %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AIG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# net income for all shareholders, before dividends on preferred stock, in billions of dollars
income = toolkit.get_income_statement().T / 1e9
income.index = income.index.astype(str)
net_income = income["Net Income before Deductions"]
earned_before = net_income.loc["1990":"2007"].sum()
```
{% endcapture %}
{% include ft-chart.html id="aig-result" src="/assets/data/article-charts.json" label="AIG's net income in billions of dollars per year, 1990 to 2010 and 1990 to 2025" code=code_result mcp="What was the net income before deductions of AIG in each year from 1990 to 2025, and how does the loss of 2008 compare with everything it earned from 1990 to 2007?" %}

**AIG lost $99 billion in 2008, more than it had earned in the eighteen years before it taken together.** A good part of it came from the swaps and from the mortgages it had bought with the cash for the bonds it lent out. Neither of them had much to do with insuring a car or a house.

Then it turned out in March 2009 that the staff of Financial Products, the unit where it had started, was getting [$165 million in bonuses](https://abcnews.go.com/print?id=7102844){:target="_blank"}. They had been promised this money before the rescue so that they wouldn't leave. Edward Liddy, who had been brought in to lead the company, was called to Congress to explain it. He asked everybody who had received more than $100,000 to "do the right thing" and give at least half of it back.

## Selling the House to Pay the Mortgage

Liddy and his successor Robert Benmosche had to find buyers for a lot of companies at a time when hardly anyone had money to spend. The car insurer went to Zurich and the insurer of boilers and machines to Munich Re. The [office in Tokyo](https://www.insurancenews.com.au/international/aig-garage-sale-continues){:target="_blank"} was sold, and in the summer of 2009 also the [headquarters in New York](https://www.insurancejournal.com/news/national/2009/06/10/101238.htm){:target="_blank"}, a skyscraper with 66 floors close to Wall Street. A large life insurer that worked in many countries [went to MetLife](https://home.treasury.gov/news/press-releases/pr_11012010){:target="_blank"} in 2010. You can see the company shrink from year to year:

{% capture code_assets %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AIG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# liabilities and equity together are equal to total assets, in billions of dollars
balance = toolkit.get_balance_sheet_statement().T / 1e9
balance.index = balance.index.astype(str)
assets = balance["Total Liabilities and Equity"]
```
{% endcapture %}
{% include ft-chart.html id="aig-assets" src="/assets/data/article-charts.json" label="AIG's total assets in billions of dollars at the end of each year, 2000 to 2012 and 2000 to 2025" code=code_assets mcp="What were the total liabilities and equity on the balance sheet of AIG at the end of each year from 2000 to 2025?" %}

**At the end of 2012 AIG was about half the size it had been five years earlier.** That December the government sold its last shares. It got back everything it had put in, with [$22.7 billion on top](https://home.treasury.gov/news/press-releases/tg1805){:target="_blank"}.

The sales didn't pay for all of it. They covered the loans. Much of the rest came from investors who bought the government's shares, and from the mortgage bonds in the new fund, which [recovered](https://home.treasury.gov/data/troubled-assets-relief-program/aig/status){:target="_blank"} once the panic was over. I find that last part quite remarkable. Many of those bonds were worth more than people were willing to pay for them in 2008, so on the value of the bonds Cassano was less wrong than it seemed at the time. But AIG had signed contracts that had to be settled at the price of the day, and it didn't have the cash to wait.

## The Business From Shanghai

I can imagine that the sale of AIA hurt the most. In 1919 a young American, Cornelius Vander Starr, had opened [an insurance agency in two rooms in Shanghai](https://www.aig.com/about-us/history){:target="_blank"}. AIG grew out of that office, and so did AIA, its life insurer for Asia. In October 2010 AIG took it to the stock exchange in Hong Kong, which raised more than $20 billion in one go and paid off a large part of the debt to the Federal Reserve. [The last shares](https://www.foxbusiness.com/markets/aig-marks-end-of-era-with-6-45-billion-aia-stake-sale){:target="_blank"} went two years later. This is what the two did after they were separated:

{% capture code_aia %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes in Hong Kong and New York, fetched in blocks of years
blocks = [("2010-10-29", "2012-12-31"), ("2013-01-01", "2019-12-31"), ("2020-01-01", "2025-12-31")]
parts = []
for start, end in blocks:
    months = {}
    for ticker in ["1299.HK", "AIG"]:
        toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
        close = toolkit.get_historical_data()["Close"][ticker].dropna()
        close.index = close.index.astype(str)
        months[ticker] = close.groupby(close.index.str[:7]).last()
    parts.append(pd.DataFrame(months))
months = pd.concat(parts)

# October 2010 set to 100
rebased = months / months.loc["2010-10"] * 100

# the value of each company at the end of 2025 in billions of US dollars
value = {}
for ticker, dollars in [("1299.HK", 0.1285), ("AIG", 1)]:
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    income = toolkit.get_income_statement().T
    income.index = income.index.astype(str)
    value[ticker] = income.loc["2025", "Weighted Average Shares"] * months.loc["2025-12", ticker] * dollars / 1e9
```
{% endcapture %}
{% include ft-chart.html id="aig-aia" src="/assets/data/article-charts.json" label="Share prices of AIA in Hong Kong and AIG in New York, last close of each month with October 2010 set to 100, to December 2025" code=code_aia mcp="What were the closing prices of AIA (1299.HK) and AIG at the end of October 2010, December 2012 and December 2025, and what was the weighted average number of shares of each in 2025?" %}

**In December 2025 an AIA share was worth almost three and a half times as much as in October 2010.** At that point AIA as a whole was worth more than twice as much as AIG, the company that had sold it.

AIG kept getting smaller. In 2024 [its American life insurer](https://www.nasdaq.com/press-release/aig-completes-deconsolidation-corebridge-financial-2024-06-10){:target="_blank"}, which it had listed under the name Corebridge, left the accounts as well. What remained is an insurer that covers damage and liability instead of lives. It made a profit of about $3 billion in 2025, with less than a sixth of the assets it had before the crisis. Someone who had bought AIG shares at the end of 2006 and kept them had lost more than nine tenths of their money by December 2025, as the second tab of the first chart shows. It is the same thing that happened to [the owners of Citigroup](/articles/citigroup-2008-bailout): the company made it through the crisis and most of their money didn't.

## Then and Now: Uniper Had Promised Gas

Few people outside the energy business had heard of Uniper before 2022. The German company bought gas, for a large part from Russia, and had promised to deliver it to cities and factories for a price that was fixed beforehand. This had worked for years, as the gas had always come.

At the end of 2021 the price of gas went through the roof. Uniper had sold gas and power ahead on the exchange, and there you have to put down a deposit when the price moves against you. That works a lot like the clause that had caught AIG. In January 2022 the company needed [up to €10 billion in credit](https://www.fortum.com/media/2022/01/fortums-subsidiary-uniper-takes-precautionary-financing-measures-including-credit-facilities-kfw-bank-and-fortum-secure-liquidity-extremely-volatile-markets){:target="_blank"} from its parent company and a state bank to be able to pay those deposits. Then Russia invaded Ukraine, and in the summer it sent less and less gas until it stopped altogether. Uniper had to keep its promise to its customers with gas that it bought elsewhere [at very high prices](https://finance.yahoo.com/news/germany-may-sell-part-uniper-150631503.html){:target="_blank"}:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UN01.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-12-01", end_date="2022-12-30", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

# 30 December 2021 set to 100
year = close.loc["2021-12-30":]
year = year / year.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="aig-then-now" src="/assets/data/article-charts.json" label="Daily closing price of Uniper and the DAX with 30 December 2021 set to 100, to 30 December 2022" code=code_then_now mcp="What were the closing prices of Uniper (UN01.DE) and the DAX (^GDAXI) on 30 December 2021, 28 June 2022, 26 July 2022 and 30 December 2022?" %}

**In 2022 Uniper's shares lost 94% of their value.** In December the German state took over 99% of the company. As with AIG the rescue came with a list of things to sell. The European Commission required that Uniper [part with](https://www.rte.ie/news/business/2022/1221/1343088-eu-approves-uniper-plan/){:target="_blank"} a new coal-fired power station, its district heating in Germany and its power business in North America, among others. In March 2025 it paid [€2.6 billion](https://www.rigzone.com/news/uniper_makes_nearly_3b_bailoutrelated_payment_to_germany-14-mar-2025-179920-article/){:target="_blank"} back to the state.

Both companies had sold a promise that cost nothing as long as the world behaved as it always had. When I read an annual report I would therefore look for two things that are easy to skip: what the company has to hand over when prices move or its rating drops, and how much cash the parent company itself can reach. For AIG a trillion dollars in assets said very little about either of them.

### Data and method

**Source:** the share prices, the indices and the statements of AIG, AIA and Uniper are from FinancialModelingPrep. What happened inside AIG and during the weekend in September 2008 follows the [final report of the Financial Crisis Inquiry Commission](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}, and what the government put in and got back is from the US Treasury.

**How the series is built:** AIG swapped twenty shares for one in the summer of 2009 and gave its shareholders warrants, the right to buy more shares at a fixed price, in January 2011. Prices are adjusted for both and leave out dividends. Net income is the figure before dividends on preferred stock.

**What I did to it:** prices are set to 100 at the start of each chart. The eighteen years are 1990 to 2007, in which AIG earned $95.2 billion together, against a loss of $99.3 billion in 2008. The size of the company is its total assets: $1,061 billion at the end of 2007, $549 billion at the end of 2012 and $161 billion at the end of 2025. The value of AIA and AIG at the end of 2025 is the last price times the average number of shares in that year, about $108 billion and $48 billion, with a Hong Kong dollar at 12.85 US cents.

**Limits:** the $182 billion is the most that the Federal Reserve and the Treasury had committed together, and not all of it was used at the same time. The government's result leaves out what the money could have earned elsewhere. Both companies bought back shares in 2025, so the average number of shares slightly overstates their value at the end of the year. The profits before 2005 are partly from before AIG corrected its accounts, which lowered them, so the comparison with eighteen years is on the careful side. That the mortgage bonds were worth more than their price in 2008 is my reading of the profit that the government made on them.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Financial Crisis Inquiry Commission, "[The Financial Crisis Inquiry Report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}" (2011), chapter 19, on the week in which AIG ran out of cash. US Treasury, "[AIG program status](https://home.treasury.gov/data/troubled-assets-relief-program/aig/status){:target="_blank"}", for what each part of the rescue cost and returned.

{% include ft-charts-script.html %}
