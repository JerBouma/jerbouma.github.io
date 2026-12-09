---
title: "Lehman Brothers: How a Funding Run Froze Global Credit"
seo_title: "What Caused the 2008 Financial Crisis? Lehman and the Run"
date: 2027-09-14 15:00:00 +0200
last_modified_at: 2027-09-12
permalink: /articles/lehman-brothers-2008-financial-crisis
excerpt: "In October 2008, the month after Lehman Brothers failed, banks paid 1.65 percentage points over the Federal Reserve's rate for three-month money, against 0.07 points before. Banking crises started in 24 countries that year, the most in any year since 1800."
description: "What caused the 2008 financial crisis: after Lehman Brothers failed, three-month money cost 1.65 points over the Fed's rate and 24 countries had a banking crisis."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "US house prices had been falling for a year and a half when Lehman Brothers failed, and the stock market was down a fifth. Most of the damage came after September 2008, when the lenders of overnight money left."
key_points:
  - "In October 2008 banks paid 3.19% for three-month money, 1.65 percentage points above the federal funds target, against an average gap of 0.07 points from January 2006 to June 2007."
  - "The S&P 500 was 20.0% below its high when Lehman Brothers failed and 56.8% below it on 9 March 2009. Banking crises started in 24 countries in 2008, the most in any year from 1800 to 2023."
  - "The gap only fell back below 0.25 points in June 2009, after the Federal Reserve had cut its rate to a range of 0% to 0.25% and grown its balance sheet from $926 billion to $2.25 trillion."
cover:
  image: /assets/images/articles/lehman-brothers-2008-financial-crisis/cover.jpg
  alt: "A television reporter in a suit stands with a microphone on a street corner at night while his crew works around him, in front of an office building with bright green screens along its facade."
  credit: "A television crew outside the Lehman Brothers headquarters in New York on 15 September 2008, photo by Robert Scoble, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lehman_Brothers-NYC-20080915.jpg"
  position: "50% 40%"
  creator: "Robert Scoble"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Monday 15 September 2008 Lehman Brothers, the fourth-largest investment bank of the United States, filed for bankruptcy. In October banks paid 3.19% to borrow for three months, 1.65 percentage points above the Federal Reserve's target rate. Between January 2006 and June 2007 that gap had averaged 0.07 points.

What caused the 2008 financial crisis? Falling house prices started it, but the losses on bad mortgages were small against the size of financial markets. They turned into a crisis because investment banks and many European banks financed themselves with money that had to be renewed every day or every few weeks, and after Lehman the lenders of that money left at the same time. A loss can therefore stay modest for a year and a half and then do most of its damage within a few weeks, once it reaches whoever funds the system overnight. I follow the episode with the OECD's house prices and interbank rates, the daily policy rates of the Bank for International Settlements, daily closes of the S&P 500, the Federal Reserve's weekly balance sheet and the banking crisis years of the Global Macro Database, from 2000 to 2013, and compare it with March 2020.

## House Prices Fell 21% and Took Four Years to Do It

The loss that started it was large and slow. House prices in the United States with their highest quarter at 100, and against incomes in the second tab:

{% capture code_houses %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2000-01-01", end_date="2012-12-31")

nominal = economics.get_house_prices(countries="United States", quarterly=True)["United States"]
real = economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"]
to_income = economics.get_house_prices(countries="United States", quarterly=True, measure="price_to_income")["United States"]

# prices with the first quarter of 2007, the highest quarter, at 100
prices = pd.DataFrame({"Nominal": nominal, "After inflation": real})
prices.index = prices.index.astype(str)
prices = prices.loc["2000Q1":"2012Q4"]
prices = prices / prices.loc["2007Q1"] * 100

# the fall from the highest quarter to the lowest one after it
fall = prices["Nominal"].loc["2007Q1":].min() / prices["Nominal"].max() - 1
fall_at_lehman = prices["Nominal"].loc["2008Q3"] / prices["Nominal"].max() - 1

# prices against income per person, with the average of the period at 100
to_income.index = to_income.index.astype(str)
to_income = to_income.loc["2000Q1":"2012Q4"]
to_income = to_income / to_income.mean() * 100
```
{% endcapture %}
{% include ft-chart.html id="lb-houses" src="/assets/data/article-charts.json" label="Nominal and real house prices in the United States from 2000 to 2012, and house prices against disposable income per person" code=code_houses mcp="How did the quarterly OECD house price index of the United States move from the first quarter of 2000 to the fourth quarter of 2012, in nominal terms and after inflation, in which quarter did it peak and how far did it fall afterwards, and what did the price-to-income ratio do over the same period?" %}

**House prices rose 63.3% between the first quarter of 2000 and the first quarter of 2007, and then fell 21.3% to the second quarter of 2011.** After inflation the fall was 28.0%, from the first quarter of 2006 to the first quarter of 2012. Against incomes, homes were at their most expensive at the end of 2005, 19% above the average of 2000 to 2012.

The timing matters more than the size. In the third quarter of 2008, the quarter in which Lehman failed, prices were 10.5% below their high, so half of the fall was yet to come. Mortgages to borrowers with weak credit had been going bad since 2007, and the mortgage lender New Century had filed for bankruptcy in April of that year. The financial system had carried that for six quarters.

The loans at the centre of it were also a small market. Ben Bernanke, who chaired the Federal Reserve at the time, put the total of subprime mortgages outstanding in 2007 at "well less than $1 trillion" in a [speech in 2012](https://www.federalreserve.gov/newsevents/speech/bernanke20120413a.htm){:target="_blank"}, and called the exposures "quite modest" against the size of global financial markets. A single bad day on the world's stock markets, he said, could cost more on paper than all the losses on these mortgages. He separated the triggers of the crisis from the weaknesses that made it so large, and among those weaknesses he named the heavy reliance on short-term funding from markets.

## Three-Month Money Cost 1.65 Points Over the Fed's Rate

The price of three-month money shows where the housing loss turned into something else. The interbank rate is what banks ask each other for a loan without collateral, and it normally sits just above the central bank's policy rate. The US interbank rate against the federal funds target, with the gap for the euro area and the United Kingdom in the second tab:

{% capture code_funding %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2009-12-31")

places = ["United States", "Euro Area", "United Kingdom"]

# what banks asked each other for three months, monthly average
interbank = economics.get_short_term_interest_rate(period="monthly")[places]
interbank.index = interbank.index.astype(str)

# the policy rate on each day, averaged per month
policy = economics.get_central_bank_policy_rate(period="daily")[places]
policy.index = pd.to_datetime(policy.index.astype(str))
policy = policy.resample("ME").mean()
policy.index = policy.index.strftime("%Y-%m")

gap = (interbank - policy).loc["2006-01":"2009-12"]

usual_gap = gap.loc["2006-01":"2007-06"].mean()
largest_gap = gap.max()
```
{% endcapture %}
{% include ft-chart.html id="lb-funding" src="/assets/data/article-charts.json" label="Three-month interbank rate and federal funds target in the United States from 2006 to 2009, and the gap between the interbank rate and the policy rate in the United States, the euro area and the United Kingdom" code=code_funding mcp="What was the monthly average three-month interbank rate of the United States, the euro area and the United Kingdom in the OECD data from January 2006 to December 2009, what were their central bank policy rates according to the BIS over the same months, and how large was the gap between the two in October 2008?" %}

The gap began to widen in the second half of 2007 and stood at 0.76 percentage points in August 2008, so funding had been strained for a year. **In October 2008 it reached 1.65 points in the United States, against 0.07 points in an ordinary month, and 1.52 points in the United Kingdom and 1.14 points in the euro area.** The Federal Reserve had cut its target to 1.5% that month and the rate banks paid each other went up anyway, to 3.19%.

Lehman had been losing its lenders since the summer. It depended on repo, which is borrowing against securities as collateral, and according to the [Financial Crisis Inquiry Report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"} of 2011 it was reliant on "the portions that matured overnight and were collateralized by illiquid assets". The report describes two large money market funds pulling their repo lines from the firm in July 2008. A bank funded this way has to find its money again every morning, and Lehman could not on 15 September. The report calls what followed "the largest bankruptcy in American history".

The run then moved to the lenders themselves. The Reserve Primary Fund, a money market fund of $62 billion, held Lehman paper and on Tuesday 16 September could no longer pay back a full dollar per share. Naohiko Baba, Robert McCauley and Srichander Ramaswamy of the Bank for International Settlements [counted what followed](https://www.bis.org/publ/qtrpdf/r_qt0903g.pdf){:target="_blank"}: investors asked for $60 billion of that fund's $62 billion back within the week, and took $350 billion out of prime funds as a group in the 11 business days to 1 October. Prime funds are the money market funds that buy the short-term paper of banks and companies, so the money they paid out was money they stopped lending.

## The S&P 500 Lost 46% More After Lehman

Stock prices tell the same story about timing. How far the S&P 500 closed below its high of 9 October 2007, and the number of days per year with a move of 4% or more in the second tab:

{% capture code_stocks %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2020-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)

# how far the index closed below its high of 9 October 2007
since_high = close.loc["2007-10-09":"2013-03-28"]
fall = since_high / since_high.iloc[0] - 1

fall_before_lehman = close.loc["2008-09-12"] / close.loc["2007-10-09"] - 1
fall_after_lehman = close.loc["2009-03-09"] / close.loc["2008-09-12"] - 1

# the number of days per year on which the index moved 4% or more
returns = close.pct_change().dropna()
large = returns[returns.abs() >= 0.04]
days_per_year = large.groupby(large.index.str[:4]).count()
```
{% endcapture %}
{% include ft-chart.html id="lb-stocks" src="/assets/data/article-charts.json" label="The S&P 500 against its close of 9 October 2007 until 28 March 2013, and the number of trading days per year with a move of 4% or more from 1928 to 2020" code=code_stocks mcp="How far did the S&P 500 (^GSPC) close below its close of 9 October 2007 on each day until 28 March 2013, how far below was it on 12 September 2008 and on 9 March 2009, and on how many trading days in each year from 1928 to 2020 did the index move 4% or more in a day?" %}

On Friday 12 September 2008 the index closed 20.0% below its high of eleven months earlier, which is the usual threshold for a bear market. **From that close it lost another 46.0% in six months, to a low on 9 March 2009 that was 56.8% below the high.** It first closed above the old high on 28 March 2013.

The day of the bankruptcy was not the worst one. The index fell 4.7% on 15 September, was back at its level of 12 September by the end of that week, and then lost 8.8% on 29 September and 9.0% on 15 October. In 2008 the index moved 4% or more on 28 days, and 27 of those came on or after 15 September. No year had seen as many since 1933, which had 38, and the 58 years from 1950 to 2007 together had 38.

My reading is that the stock market before September priced a housing recession and after September priced a financial system that could not fund itself. The prices show the timing, and they can't show which of the events of those weeks did the damage: within three days of Lehman the Federal Reserve also [lent $85 billion to the insurer AIG](https://www.federalreserve.gov/newsevents/pressreleases/other20080916a.htm){:target="_blank"}, and Merrill Lynch agreed to be bought by Bank of America.

## The Fed Went From 2% to Zero in Three Months

Central banks answered with the two things they had. Policy rates in the United States, the euro area and the United Kingdom, and the size of the Federal Reserve's balance sheet in the second tab:

{% capture code_response %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2009-12-31")

# the policy rate on each day, and the days on which it changed
rates = economics.get_central_bank_policy_rate(period="daily")[["United States", "Euro Area", "United Kingdom"]]
rates.index = rates.index.astype(str)
rates = rates.loc["2007-01-02":"2009-12-31"].ffill()
steps = rates["United States"][rates["United States"].diff() != 0]

# total assets of the Federal Reserve on each Wednesday, from millions of dollars to dollars
fed = economics.get_central_bank_balance_sheet(countries="United States")["United States"].dropna() * 1_000_000
fed.index = [str(week).split("/")[0] for week in fed.index]
fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
fed = fed.loc["2008-01-02":"2009-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="lb-response" src="/assets/data/article-charts.json" label="Policy rates of the United States, the euro area and the United Kingdom from January 2007 to December 2009, and total assets of the Federal Reserve from January 2008 to December 2009" code=code_response mcp="On which days did the central bank policy rates of the United States, the euro area and the United Kingdom change between 2 January 2007 and 31 December 2009 according to the BIS, and what were the total assets of the Federal Reserve each week from January 2008 to December 2009?" %}

The federal funds target had stood at 2% since April 2008 and it stayed there for three weeks after the bankruptcy. On 8 October the Federal Reserve cut it to 1.5% [on the same day](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081008a.htm){:target="_blank"} as the European Central Bank, the Bank of England, the Bank of Canada, Sweden's Riksbank and the Swiss National Bank lowered theirs. **On 16 December 2008 the target became [a range of 0% to 0.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081216b.htm){:target="_blank"}, three months and a day after Lehman filed.** Bank Rate in the United Kingdom went from 5% to 0.5% by 5 March 2009, and the European Central Bank's rate from 4.25% to 1% by 13 May 2009.

The rate cuts did little for a bank that could not borrow at any rate, and the second tab shows what did more. The Federal Reserve's total assets went from $926 billion on 10 September 2008 to $2.25 trillion on 17 December, 2.4 times as much in 14 weeks. That growth was the central bank taking the place of the lenders who had left. On 19 September the Treasury announced a guarantee for money market funds and the Federal Reserve a programme of loans against the paper those funds had to sell, and on 7 October it [set up a facility](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081007c.htm){:target="_blank"} to buy commercial paper from companies directly. The gap between the interbank rate and the target fell back below 0.25 points in June 2009.

## Banking Crises Started in 24 Countries in One Year

The funding run did not stay in New York. The Global Macro Database marks the year in which a country's banking crisis starts, from 1800 on. The number of countries per year since 1870, and as a share of the countries in the database in the second tab:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2023-12-31")

# 1 in the year a country's banking crisis starts
crisis = economics.get_banking_crisis()
crisis.index = crisis.index.astype(str)

# the number of countries per year, and as a share of the countries the database follows
countries = (crisis == 1).sum(axis=1)
share = countries / crisis.notna().sum(axis=1)

in_2008 = [country for country in crisis.columns if crisis.loc["2008", country] == 1]
```
{% endcapture %}
{% include ft-chart.html id="lb-crises" src="/assets/data/article-charts.json" label="Number of countries with a banking crisis starting in each year from 1870 to 2023, and as a share of the countries in the Global Macro Database" code=code_crises mcp="In which years between 2000 and 2012 does the Global Macro Database mark the start of a banking crisis for the United States, Ireland, the United Kingdom, Germany, France, the Netherlands, Switzerland, Spain, Italy, Iceland, Russia and Japan, and how many of these twelve countries does it mark in 2008?" %}

**The database marks 24 countries in 2008, the most in any year from 1800 to 2023, after six in all of the eight years before.** The United States and Ireland are dated to 2007 and come on top of that. The earlier highs are 17 countries in 1995, 16 in 1931 and 14 in 1914.

Of the 24 countries, 21 are in Europe, from Iceland and the United Kingdom to Germany, Switzerland and Russia. The BIS study explains why a bankruptcy in New York hit European banks first. They had built up large holdings of dollar assets and borrowed the dollars short-term, and US money market funds were among their main lenders. By mid-2008 those funds had placed an estimated $1 trillion with banks outside the United States, half of what they held. When investors ran from the funds, the funds stopped renewing that paper, and the authors put the dollar funding that non-US banks lost through it at $175 billion. The Federal Reserve filled the hole by lending dollars to other central banks, which is a large part of the balance sheet growth above.

One caution on the record. The database follows 74 countries until 1969 and about 160 after, so a count favours recent years. As a share of the countries followed, 2008 comes to 14.9% and ranks third, behind 1931 with 21.6% and 1914 with 20.3%.

## Then and Now: In 2020 the Low Came After 23 Trading Days

In March 2020 the same lenders ran again, and the central bank had its answer ready. The S&P 500 after its highs of 2007 and 2020 by trading day, with the Federal Reserve's balance sheet and policy rate of 2020 in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-10-01", end_date="2020-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna().astype(float)
close.index = close.index.astype(str)

# the index against its high, counted in trading days after the high
after_2007 = close.loc["2007-10-09":"2009-03-09"]
after_2020 = close.loc["2020-02-19":"2020-12-31"]
paths = pd.DataFrame({
    "After 9 October 2007": (after_2007 / after_2007.iloc[0] - 1).reset_index(drop=True),
    "After 19 February 2020": (after_2020 / after_2020.iloc[0] - 1).reset_index(drop=True),
})

economics = Economics(start_date="2019-07-01", end_date="2020-12-31")

# total assets of the Federal Reserve on each Wednesday, from millions of dollars to dollars
fed = economics.get_central_bank_balance_sheet(countries="United States")["United States"].dropna() * 1_000_000
fed.index = [str(week).split("/")[0] for week in fed.index]
fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
fed = fed.loc["2020-01-01":"2020-12-30"]

# the middle of the target range for the federal funds rate
policy_rate = economics.get_central_bank_policy_rate(period="daily")["United States"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2019-07-01":"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="lb-then-now" src="/assets/data/article-charts.json" label="The S&P 500 by trading day after its highs of 9 October 2007 and 19 February 2020, total assets of the Federal Reserve in 2020 and the federal funds target from July 2019 to December 2020" code=code_then_now mcp="How far did the S&P 500 (^GSPC) close below its close of 19 February 2020 on each day until 31 December 2020 and below its close of 9 October 2007 on each day until 9 March 2009, what were the total assets of the Federal Reserve each week in 2020, and what was the US policy rate according to the BIS from 1 July 2019 to 31 December 2020?" %}

The trigger in 2020 was a pandemic and had nothing to do with housing, but the funding side looked familiar. The Federal Reserve's [Financial Stability Report](https://www.federalreserve.gov/publications/files/financial-stability-report-20200515.pdf){:target="_blank"} of May 2020 describes investors pulling away from the same kind of money market funds as in 2008, with redemptions that "threatened to exhaust these funds' holdings of their most liquid assets", and companies that could only sell commercial paper for a few days at a time.

**The S&P 500 fell 33.9% in 23 trading days, to 23 March 2020, and was back above its high on 18 August, after 126 trading days.** After the high of 2007 the low came on trading day 355 and the recovery took until day 1,376. The response was much faster as well. The Federal Reserve [cut its target to a range of 0% to 0.25%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm){:target="_blank"} on Sunday 15 March, eight days before the low, and brought back its commercial paper facility on 17 March and its lending for money market funds on 18 March. In 2008 the commercial paper facility had taken three weeks from the bankruptcy and the cut to zero three months. Its total assets went from $4.31 trillion on 11 March 2020 to $7.17 trillion on 10 June.

The comparison has a limit, which is that the banks themselves were in better shape in 2020 and no large one failed, so the speed of the central bank is not the only difference. What the two episodes share is where the damage started. In both, the money that could leave overnight left first, and it sat in money market funds, repo and commercial paper and not in the deposits of households. [Mexico met the same problem as a government in 1994](/articles/tequila-crisis-1994), with short-term paper that investors stopped renewing.

For the system I would therefore watch the gap between the three-month interbank rate and the policy rate before any measure of losses. It went from an average of 0.07 points before the summer of 2007 to 0.76 points in August 2008 and more than doubled in the two months after, while house prices moved a few percent per quarter throughout. For a single bank the matching number is the share of its funding that falls due within days and is not insured. Lehman reported more equity at the end of August 2008 than a year earlier, and the Financial Crisis Inquiry Report quotes an official of the New York Fed who had written to colleagues in July: "Balance-sheet capital isn't too relevant if you're suffering a massive run."

### Data and method

**Source:** the OECD's quarterly house price indicators for the United States, 2000 to 2012, and its monthly three-month interbank rates for the United States, the euro area and the United Kingdom, 2006 to 2009; the daily central bank policy rates of the Bank for International Settlements, 2007 to 2009 and July 2019 to December 2020; daily closing levels of the S&P 500, 1928 to 2020; the Federal Reserve's weekly total assets (H.4.1 release), 2008 to 2009 and 2020; the banking crisis years of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1800 to 2023.

**How the series is built:** the house price indices are seasonally adjusted, and the real one is deflated with the prices of consumer spending. The interbank rate is a monthly average of daily rates for unsecured three-month loans between banks. The S&P 500 is a price index, so dividends are left out. A banking crisis is marked in the year it starts, dated in the manner of Reinhart and Rogoff and of Laeven and Valencia.

**What I did to it:** I rebased house prices to the first quarter of 2007 and the price-to-income ratio to its average of 2000 to 2012, averaged the daily policy rates per month and subtracted them from the interbank rates, took the federal funds target at the middle of its range from 16 December 2008, divided each close of the S&P 500 by the close of 9 October 2007 or 19 February 2020, counted the days per year with a move of 4% or more, dated the Federal Reserve's weekly figures on their Wednesday and converted them from millions of dollars, and counted the countries with a crisis year, also as a share of the countries the database follows.

**Limits:** monthly averages hide the days on which the interbank market moved most, and part of the gap in any month is the expected path of the policy rate. The national house price index understates the fall in the regions with the most subprime lending. Nothing here comes from Lehman's own accounts or from the money market funds directly. The figures on repo, the Reserve Primary Fund, the redemptions and the dollar funding of European banks are taken from the documents linked in the text. The crisis years are a yes or no per country and say nothing about how large a crisis was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Markus Brunnermeier, "[Deciphering the Liquidity and Credit Crunch 2007-2008](https://www.aeaweb.org/articles?id=10.1257/jep.23.1.77){:target="_blank"}" (Journal of Economic Perspectives, 2009), on how mortgage losses were amplified through funding markets. Naohiko Baba, Robert McCauley and Srichander Ramaswamy, "[US dollar money market funds and non-US banks](https://www.bis.org/publ/qtrpdf/r_qt0903g.pdf){:target="_blank"}" (BIS Quarterly Review, March 2009), for the run on money market funds and its effect on European banks. Ben Bernanke, "[Some Reflections on the Crisis and the Policy Response](https://www.federalreserve.gov/newsevents/speech/bernanke20120413a.htm){:target="_blank"}" (speech, 13 April 2012), on triggers and vulnerabilities.

{% include ft-charts-script.html %}
