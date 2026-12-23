---
title: "Lehman Brothers: How a Funding Run Froze Global Credit"
seo_title: "What Caused the 2008 Financial Crisis? Lehman and the Run"
date: 2029-07-24 15:00:00 +0200
last_modified_at: 2028-06-06
permalink: /articles/lehman-brothers-2008-financial-crisis
excerpt: "In September 2008 an investment bank ran out of lenders over a weekend, and within weeks banks across the world could not borrow from each other."
description: "What caused the 2008 financial crisis: after Lehman Brothers failed, three-month money cost 1.65 points over the Fed's rate and 24 countries had a banking crisis."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "By the late summer of 2008 American house prices had been falling for more than a year and Wall Street was used to bad news. Then the people who lent to the banks overnight stopped lending."
cover:
  image: /assets/images/articles/lehman-brothers-2008-financial-crisis/cover.jpg
  alt: "A television reporter in a suit stands with a microphone on a street corner at night while his crew works around him, in front of an office building with bright green screens along its facade."
  credit: "A television crew outside the Lehman Brothers headquarters in New York on 15 September 2008, photo by Robert Scoble, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lehman_Brothers-NYC-20080915.jpg"
  position: "50% 40%"
  creator: "Robert Scoble"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On the second weekend of September 2008 the heads of the largest banks on Wall Street were called to the Federal Reserve Bank of New York. The Treasury Secretary, Henry Paulson, and the president of the New York Fed, Timothy Geithner, wanted them to find a way to save Lehman Brothers. The firm had started out as a cotton trader in Alabama in 1850 and had become the fourth-largest investment bank in the United States. Bank of America and the British bank Barclays both looked at buying it. By Sunday evening neither deal had worked out and the government had made clear it would not put up public money, so early on Monday 15 September Lehman filed for bankruptcy, the largest in American history.[^fcic]

What caused the 2008 financial crisis? The usual answer is bad mortgages, and they did start it. The puzzle is why losses that had been building up for more than a year turned into a worldwide panic within a few weeks of that weekend. I follow the episode from 2000 to 2013 and compare it with the spring of 2020. For that I use the OECD's house prices and interbank rates, the daily policy rates of the Bank for International Settlements, daily closes of the S&P 500, the Federal Reserve's weekly balance sheet and the banking crisis years of the Global Macro Database.

## A Housing Bust That Took Its Time

Through the first half of the 2000s Americans bought homes with cheap mortgages, many of them given to borrowers with weak credit, the so-called subprime loans. Prices climbed for most of a decade and then turned:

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

**When Lehman failed, house prices were about a tenth below their high, so half of their fall was still to come.** Subprime borrowers had been missing payments since early 2007, the mortgage lender New Century had gone bankrupt that spring, and in March 2008 the investment bank Bear Stearns had to be sold to JPMorgan with help from the Federal Reserve. A week before Lehman the government took over the mortgage giants Fannie Mae and Freddie Mac.

Subprime loans were also not that large compared with the size of financial markets. Ben Bernanke, who chaired the Federal Reserve at the time, later put all subprime mortgages outstanding in 2007 at "well less than $1 trillion", and said a single bad day on the world's stock markets could cost more on paper than all the losses on these loans.[^bernanke] He drew a line between what set the crisis off and the weaknesses that made it so large. One of those weaknesses was the reliance on short-term funding from markets.

## Lehman Lived on Money Borrowed Overnight

Like the other investment banks, Lehman held no deposits from households. It financed itself largely with repo, which means borrowing with securities as collateral, often for a single night. That money had to be found again every morning. The commission that investigated the crisis described how two large money market funds, which invest savers' cash in short-term loans, pulled their lending to Lehman in July 2008.[^fcic] Banks also lend to each other without collateral, and the rate on those loans normally sits just above the central bank's rate. For a year before the bankruptcy banks had been charging each other a little more than usual, and after it they charged far more:

{% capture code_funding %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

places = ["United States", "Euro Area", "United Kingdom"]

# what banks asked each other for three months, monthly average
interbank = economics.get_short_term_interest_rate(period="monthly")[places]
interbank.index = interbank.index.astype(str)

# the policy rate on each day, averaged per month
policy = economics.get_central_bank_policy_rate(period="daily")[places]
policy.index = pd.to_datetime(policy.index.astype(str))
policy = policy.resample("ME").mean()
policy.index = policy.index.strftime("%Y-%m")

gap_2025 = (interbank - policy).loc["2006-01":"2025-12"]
gap = gap_2025.loc["2006-01":"2009-12"]

usual_gap = gap.loc["2006-01":"2007-06"].mean()
largest_gap = gap.max()
december_2025 = gap_2025.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="lb-funding" src="/assets/data/article-charts.json" label="Three-month interbank rate and federal funds target in the United States from 2006 to 2009, and the gap between the interbank rate and the policy rate in the United States, the euro area and the United Kingdom from 2006 to 2009 and from 2006 to 2025" code=code_funding mcp="What was the monthly average three-month interbank rate of the United States, the euro area and the United Kingdom in the OECD data from January 2006 to December 2025, what were their central bank policy rates according to the BIS over the same months, and how large was the gap between the two in October 2008 and in December 2025?" %}

**In October 2008 banks charged each other more than one and a half percentage points more than the Fed's rate for a three-month loan, while before the summer of 2007 the two rates had been almost the same.** The Federal Reserve cut its rate that month, and the rate banks paid each other went up anyway. The same happened to banks in London and the euro area.

## The Panic Came After the Bankruptcy

The run, with lenders taking their money back all at once, did not stop at Lehman. The day after the filing, the Reserve Primary Fund, a money market fund that held Lehman's short-term debt, announced it could no longer pay back a full dollar per share. Savers and companies used these funds almost like a bank account, and the funds in turn bought commercial paper, the short-term IOUs that banks and companies issue to raise money. Investors pulled around $350 billion out of these funds in the following two weeks, and money the funds paid out was money they stopped lending.[^bis] In the same days the Federal Reserve lent $85 billion to the insurer AIG to keep it from failing as well, and Merrill Lynch agreed to be bought by Bank of America.[^aig]

The stock market had already had a hard year before any of this. It was about a fifth below its high of October 2007 on the Friday before Lehman failed, and the real fall came afterwards:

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

**In the six months after Lehman the S&P 500 lost almost half of what was left, and it took until 2013 to get back to its old high.** The day of the bankruptcy was not the worst one. Larger falls came in the weeks after, such as on 29 September, when the House of Representatives voted down the government's first rescue plan for the banks. In the autumn of 2008 alone, the index moved by 4% or more in a day more often than in any full year since the Great Depression.

My reading is that before September the stock market was pricing in a recession caused by housing, and after September a financial system that could no longer fund itself. Prices can't show which of the events of those weeks did the damage, since so many came at once.

## The Fed Took the Place of the Lenders

Central banks answered with the two tools they had. On 8 October the Federal Reserve, the European Central Bank, the Bank of England and three other central banks cut their rates on the same day, and the cuts kept coming through the winter:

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

**By the middle of December the Federal Reserve's rate was close to zero, three months after Lehman filed.** Lower rates did little for a bank that could not borrow at any rate, though. What helped more was that the central bank lent directly. The Treasury guaranteed the money market funds, and the Federal Reserve lent against the commercial paper those funds had to sell. It also bought commercial paper from companies itself. Its balance sheet, the total of what it had lent and bought, more than doubled before the end of the year as it stepped in where the funds and the banks had stopped. By the summer of 2009 the rate on three-month loans between banks was back to normal.

## European Banks Had Borrowed Dollars

A bankruptcy in New York did its greatest damage abroad. The Global Macro Database marks the year in which a country's banking crisis starts, from 1800 on, and 2008 stands out:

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

**In 2008 banking crises started in 24 countries, more than in any other year since 1800, and almost all of them were in Europe.** A study by the Bank for International Settlements explains why. European banks had bought large amounts of dollar assets and had borrowed dollars for short periods to pay for them, often from the same American money market funds. When savers ran from those funds, the funds stopped renewing those loans, and the banks lost their dollars almost overnight.[^bis] The Federal Reserve filled the hole by lending dollars to other central banks, which accounts for a large part of the growth of its balance sheet.

The database follows far more countries after 1970 than before, so a count favours recent years. Measured as a share of the countries followed, 1931, during the Great Depression, and 1914, when the First World War broke out, were both worse.

## Then and Now: The Same Run in 2020, Stopped Within Weeks

Twelve years later the lenders ran again. The trigger in March 2020 was a pandemic and had nothing to do with housing, but investors again pulled money from the same kind of funds as in 2008. The Federal Reserve described redemptions that "threatened to exhaust these funds' holdings of their most liquid assets", and companies that could only sell their commercial paper for a few days at a time.[^fsr] This time the central bank moved within days:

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

**In 2020 the [stock market fell by a third in about a month](/articles/covid-stock-market-crash-2020) and was back at its high that August.** The Federal Reserve cut its rate to zero on a Sunday in the middle of March, a week before the low, and soon after brought back its 2008 programmes to buy commercial paper and to support money market funds. In 2008 the same steps had taken weeks and months. The banks themselves were also in better shape in 2020 and no large one failed, so the speed of the central bank is not the only difference.

In both episodes the money that could leave overnight left first. That money sat in money market funds, repo and commercial paper, not in household deposits. [Mexico met the same problem as a government in 1994](/articles/tequila-crisis-1994), with short-term debt that investors stopped renewing.

After 2009 the gap between what banks charge each other and the central bank's rate went back to a small fraction of a point. It widened again for a while in 2018, in March 2020 and in 2022. In 2022 central banks raised their rates faster than in decades, and the rate on a three-month loan already included the increases expected in the months ahead. In December 2025 banks in the United States paid 3.74% to borrow for three months. The Fed cut its target to a range of 3.5% to 3.75% that month, so there was hardly any gap left.

For the system as a whole I would watch that gap, next to what the central bank is expected to do with its rate. For a single bank the matching measure is the share of its funding that falls due within days and is not insured. Lehman reported more equity at the end of August 2008 than a year earlier, and in July an official of the New York Fed had written to colleagues: "Balance-sheet capital isn't too relevant if you're suffering a massive run."[^fcic]

[^fcic]: [Financial Crisis Inquiry Commission, The Financial Crisis Inquiry Report, 2011](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}
[^bernanke]: [Ben Bernanke, "Some Reflections on the Crisis and the Policy Response", speech of 13 April 2012](https://www.federalreserve.gov/newsevents/speech/bernanke20120413a.htm){:target="_blank"}
[^bis]: [Naohiko Baba, Robert McCauley and Srichander Ramaswamy, "US dollar money market funds and non-US banks", BIS Quarterly Review, March 2009](https://www.bis.org/publ/qtrpdf/r_qt0903g.pdf){:target="_blank"}
[^aig]: [Federal Reserve, statement on AIG of 16 September 2008](https://www.federalreserve.gov/newsevents/pressreleases/other20080916a.htm){:target="_blank"}
[^fsr]: [Federal Reserve, Financial Stability Report, May 2020](https://www.federalreserve.gov/publications/files/financial-stability-report-20200515.pdf){:target="_blank"}

### Data and method

**Source:** the OECD's quarterly house price indicators for the United States, 2000 to 2012, and its monthly three-month interbank rates for the United States, the euro area and the United Kingdom, 2006 to 2025; the daily central bank policy rates of the Bank for International Settlements, 2006 to 2025; daily closing levels of the S&P 500, 1928 to 2020; the Federal Reserve's weekly total assets (H.4.1 release), 2008 to 2009 and 2020; the banking crisis years of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1800 to 2023.

**How the series is built:** the house price indices are seasonally adjusted, and the real one is deflated with the prices of consumer spending. The interbank rate is a monthly average of daily rates for unsecured three-month loans between banks. The S&P 500 is a price index, so dividends are left out. A banking crisis is marked in the year it starts, dated in the manner of Reinhart and Rogoff and of Laeven and Valencia.

**What I did to it:** I rebased house prices to the first quarter of 2007 and the price-to-income ratio to its average of 2000 to 2012. I averaged the daily policy rates per month and subtracted them from the interbank rates, taking the federal funds target at the middle of its range from 16 December 2008. I divided each close of the S&P 500 by the close of 9 October 2007 or 19 February 2020 and counted the days per year with a move of 4% or more. I dated the Federal Reserve's weekly figures on their Wednesday and converted them from millions of dollars. Finally, I counted the countries with a crisis year, also as a share of the countries the database follows.

**Limits:** monthly averages hide the days on which the interbank market moved most, and part of the gap in any month is the expected path of the policy rate. The national house price index understates the fall in the regions with the most subprime lending. Nothing here comes from Lehman's own accounts or from the money market funds directly. The figures on repo, the Reserve Primary Fund, the redemptions and the dollar funding of European banks are taken from the documents in the Sources list. The crisis years are a yes or no per country and say nothing about how large a crisis was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Markus Brunnermeier, "[Deciphering the Liquidity and Credit Crunch 2007-2008](https://www.aeaweb.org/articles?id=10.1257/jep.23.1.77){:target="_blank"}" (Journal of Economic Perspectives, 2009), on how mortgage losses were amplified through funding markets. Naohiko Baba, Robert McCauley and Srichander Ramaswamy, "[US dollar money market funds and non-US banks](https://www.bis.org/publ/qtrpdf/r_qt0903g.pdf){:target="_blank"}" (BIS Quarterly Review, March 2009), for the run on money market funds and its effect on European banks. Ben Bernanke, "[Some Reflections on the Crisis and the Policy Response](https://www.federalreserve.gov/newsevents/speech/bernanke20120413a.htm){:target="_blank"}" (speech, 13 April 2012), on triggers and vulnerabilities.

{% include ft-charts-script.html %}
