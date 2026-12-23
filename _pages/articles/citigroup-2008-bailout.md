---
title: "Citigroup's 2008 Bailout: Taxpayers Won, Shareholders Lost"
date: 2028-11-28 15:00:00 +0100
last_modified_at: 2027-12-28
permalink: /articles/citigroup-2008-bailout
excerpt: "Citigroup survived the financial crisis with $45 billion from the US government. Taxpayers earned more than $13 billion on it. For the people who owned the shares, the rescue came with almost six times as many shares."
description: "Citigroup's 2008 bailout: government money, a share price below $1 and six times as many shares. At the end of 2025 they were worth a fifth of their old price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "One of the largest banks in the United States was rescued over a weekend, because nobody dared to find out what would happen without it."
cover:
  image: /assets/images/articles/citigroup-2008-bailout/cover.jpg
  alt: "A metal-clad skyscraper seen from the street, resting on huge square columns with an open space underneath, with trees in front and other towers around it."
  credit: "Citigroup Center in New York, built for the bank in 1977, photo by Andrew Moore, 2015, public domain (Wikimedia Commons), cropped"
  link: "https://commons.wikimedia.org/wiki/File:Citigroup_Center_at_601_Lexington_Avenue_(1977)_(A._Moore)_-_Flickr.jpg"
  position: "50% 40%"
  creator: "Andrew Moore"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 2007 a journalist of the Financial Times asked Charles Prince, the chief executive of Citigroup, about the loans his bank was handing out for takeovers. "When the music stops, in terms of liquidity, things will be complicated," [he said](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=204){:target="_blank"}. "But as long as the music is playing, you've got to get up and dance. We're still dancing."

Four months later he was out of a job, and a year after that the US government had to save his bank. What is left for the owners of a bank after such a rescue? The bank itself recovered, and the government even made a profit. For the shareholders it turned out very differently, and the reason is easy to miss if you only look at the share price.

## The Safest Part Was the Dangerous Part

In 2007 Citigroup was the largest bank in the United States, with offices in more than a hundred countries. Next to lending money it packaged American mortgages, many of them given to people who could barely afford them, into bonds that it sold to investors. Such a package was cut into slices. The lowest slice took the first losses and the highest one, called 'super senior', would only lose money if nearly everything below it was gone.

Citigroup kept many of those highest slices for itself. Others it had sold to investors, with the promise to buy them back if nobody else would. Within the bank these holdings were seen as about as safe as it gets. The head of trading kept telling Prince that they were ["never going to lose a penny"](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=293){:target="_blank"} on them.

Then house prices fell all over the country, which hadn't happened since the 1930s. In October 2007 Citigroup told analysts that it had $13 billion in risky mortgages. Three weeks later [it turned out to be $55 billion](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=294){:target="_blank"}, and Prince resigned. Investors had begun to walk away long before the bank needed help:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["C", "JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2010-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

# the last close of each month, with December 2006 set to 100
months = close.groupby(close.index.str[:7]).last()
rebased = months.loc["2006-12":] / months.loc["2006-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="citi-price" src="/assets/data/article-charts.json" label="Share prices of Citigroup and JPMorgan Chase and the S&P 500, last close of each month with December 2006 set to 100, to December 2010" code=code_price mcp="What were the closing prices of Citigroup (C), JPMorgan Chase (JPM) and the S&P 500 (^GSPC) at the end of December 2006, December 2007, February 2009 and December 2010?" %}

**Citigroup lost almost half of its value in 2007, when the stock market as a whole still went up.** JPMorgan Chase lost about a tenth. Banks work with very little money of their own: for every dollar that belonged to its shareholders, Citigroup had nineteen dollars of loans and investments at the end of that year. You don't need a large loss for that dollar to be gone.

## "We Will Not Pull a Lehman"

In September 2008 the investment bank Lehman Brothers went bankrupt and panic spread through the financial system. Citigroup saw a way out. Wachovia, another large bank, was about to fail, and it had what Citigroup lacked: the savings of millions of ordinary Americans, which tend to stay where they are. The two had a deal within a weekend. A few days later Wells Fargo came by with [seven times as much](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=399){:target="_blank"} as Citigroup had offered, and Wachovia went with Wells Fargo. The lost deal raised an awkward question.

"If we needed it and didn't get it, what did that imply for the strength of the firm going forward?" a vice chairman of Citigroup [said about it later](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=408){:target="_blank"}. Everybody else asked the same question. Each time the share price dropped, more companies and other banks wondered if their money was safe there, and some took it out to be sure. You can see where that led:

{% capture code_weeks %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["C"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2009-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"]["C"].dropna()
close.index = close.index.astype(str)

# ten shares became one in 2011, so divide by ten to get the price as quoted at the time
quoted = close.loc["2008-09-15":"2009-03-31"] / 10
week_before_the_rescue = quoted.loc["2008-11-21"] / quoted.loc["2008-11-14"] - 1
```
{% endcapture %}
{% include ft-chart.html id="citi-weeks" src="/assets/data/article-charts.json" label="Citigroup's daily closing share price in dollars as quoted at the time, 15 September 2008 to 31 March 2009" code=code_weeks mcp="What were the closing prices of Citigroup (C) on 14 November 2008, 21 November 2008, 24 November 2008 and 5 March 2009, and what are they when divided by ten to undo the reverse split of 2011?" %}

**In the third week of November the shares lost 60%.** By the Friday of that week the regulators expected that Citigroup would [run out of cash within days](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf#page=409){:target="_blank"}. "Let the world know that we will not pull a Lehman," an official of the deposit insurer wrote to a colleague on Saturday. Vikram Pandit, the new chief executive, thought that the bank was healthy and that the market was simply panicking. The regulators didn't want to wait and see if Pandit was right.

Late on Sunday [the rescue was there](https://www.federalreserve.gov/newsevents/pressreleases/bcreg20081123a.htm){:target="_blank"}. The government put in $20 billion, on top of what it had given a month earlier, and promised to carry most of the losses on a large pool of Citigroup's loans if they got out of hand. On Monday the shares rose by more than half. It is the same medicine as in 1933, when [the government closed every bank](/articles/bank-holiday-1933) and only reopened those it stood behind: once people believe that their money is safe, they leave it where it is.

## The Loss Was Larger Than Its Best Profit

The rescue kept people from taking their money out, but the bad mortgages were still there and the bank had to write them off. This is what that did to its profits:

{% capture code_result %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["C"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# net income for all shareholders, before dividends on preferred stock, in billions of dollars
income = toolkit.get_income_statement().T / 1e9
income.index = income.index.astype(str)
net_income = income["Net Income before Deductions"].loc["2003":]

# equity of the ordinary shareholders and of the holders of preferred stock
balance = toolkit.get_balance_sheet_statement().T / 1e9
balance.index = balance.index.astype(str)
preferred = balance["Preferred Stock"]
equity = pd.DataFrame({"Ordinary": balance["Total Shareholder Equity"] - preferred, "Preferred": preferred}).loc["2005":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="citi-result" src="/assets/data/article-charts.json" label="Citigroup's net income in billions of dollars per year from 2003 to 2025, and its ordinary and preferred equity at the end of each year from 2005 to 2010" code=code_result mcp="What was the net income before deductions of Citigroup (C) in each year from 2003 to 2010, and what were its total shareholder equity and preferred stock at the end of 2007, 2008 and 2009?" %}

**In 2008 Citigroup lost $27.7 billion, more than it had ever earned in a single year.** How it stayed on its feet shows in its equity, which is what a bank owns minus what it owes. On paper the bank had more equity at the end of that year than at the start. But half of it was preferred stock, which is closer to a loan: it pays a fixed dividend that comes before everyone else's, and most of that preferred stock came from the government.

Politicians and voters kept a close eye on what the bank did with their money. When it came out in January 2009 that Citigroup was about to receive [a new private jet](https://abcnews.go.com/print?id=6740011){:target="_blank"}, the government called to complain and the bank gave up the plane. Two weeks later Pandit told the US Congress that he would work for [one dollar a year](https://www.govinfo.gov/content/pkg/CHRG-111hhrg48675/html/CHRG-111hhrg48675.htm){:target="_blank"} until the bank made a profit again. "I get the new reality," he said, "and I will make sure Citi gets it as well."

## Six Times as Many Shares

Investors had by then stopped looking at equity in total and looked at what was there for the ordinary shareholders. So at the end of February 2009 Citigroup and the government agreed to make that part bigger. The government would turn a large part of its preferred stock [into ordinary shares](https://www.sec.gov/Archives/edgar/data/831001/000095010309000421/dp12698_ex9901.htm){:target="_blank"}, and private investors could do the same with theirs.

For the bank this was good news, as it no longer had to pay a dividend on that money. For the people who already owned shares it meant that they would own only about a quarter of their own bank. That day the shares lost more than a third of their value. A week later you could buy one for 97 cents, less than [a roll of toilet paper](https://www.domain-b.com/companies/companies_c/Citigroup/20090306_citigroup.html){:target="_blank"}, as one news site worked out. The new shares came that summer, and at the end of the year Citigroup sold billions of extra shares to pay back the rest of the government's money:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["C"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# average number of shares per year in billions, adjusted for the reverse split of 2011
income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
shares = income["Weighted Average Shares"] / 1e9
times_as_many = shares.loc["2010"] / shares.loc["2007"]

# the value of the whole company: the last price of the year times the number of shares
prices = []
for start, end in [("2006-01-01", "2006-12-31"), ("2025-01-01", "2025-12-31")]:
    part = Toolkit(["C"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, convert_currency=False, enforce_source="FinancialModelingPrep")
    prices.append(part.get_historical_data()["Close"]["C"].dropna().iloc[-1])
value_2006 = prices[0] * shares.loc["2006"]
value_2025 = prices[1] * shares.loc["2025"]
```
{% endcapture %}
{% include ft-chart.html id="citi-shares" src="/assets/data/article-charts.json" label="Average number of Citigroup shares per year in billions, adjusted for the reverse split of 2011, 2005 to 2025" code=code_shares mcp="What was the weighted average number of shares of Citigroup (C) in each year from 2005 to 2012 and in 2025?" %}

**For every share from before the crisis there were almost six in 2010.** That stays true however well the bank is run afterwards. Even if the profit comes back completely, each share gets only about a sixth of what it got before. In 2011 Citigroup turned every ten shares [into one](https://www.sec.gov/Archives/edgar/data/831001/000119312511131957/dex991.htm){:target="_blank"}, which made the price look respectable again but changed nothing for the owners, as each of them kept the same part of the bank.

## A Fifth of the Old Price at the End of 2025

The government sold its shares [over the course of 2010](https://home.treasury.gov/news/press-releases/tg1000){:target="_blank"}, for more than it had paid. With the dividends and everything else it received, taxpayers earned [more than $13 billion](https://home.treasury.gov/news/press-releases/tg1841){:target="_blank"} on the rescue. I wouldn't conclude from this that it was a great investment. The government took a risk in November 2008 that no one else wanted to take, and it could have gone very differently.

For those who had held on to their shares, the years after the rescue looked like this:

{% capture code_long %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes, fetched in blocks of years
blocks = [("2006-01-01", "2012-12-31"), ("2013-01-01", "2019-12-31"), ("2020-01-01", "2025-12-31")]
parts = []
for start, end in blocks:
    toolkit = Toolkit(["C", "JPM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# the last close of each month, with December 2006 set to 100
months = close.groupby(close.index.str[:7]).last()
rebased = months.loc["2006-12":] / months.loc["2006-12"] * 100
```
{% endcapture %}
{% include ft-chart.html id="citi-long" src="/assets/data/article-charts.json" label="Share prices of Citigroup and JPMorgan Chase and the S&P 500, last close of each month with December 2006 set to 100, to December 2025" code=code_long mcp="What were the closing prices of Citigroup (C), JPMorgan Chase (JPM) and the S&P 500 (^GSPC) at the end of December 2006 and at the end of December 2025?" %}

**At the end of 2025 a Citigroup share was worth about a fifth of what it was worth at the end of 2006.** Over the same years the price of a JPMorgan Chase share rose almost sevenfold. The bank itself did a lot better than its share price suggests. It was making good profits again, and all its shares together were worth roughly three quarters of what they were before the crisis. There were just far more shares, even after years in which Citigroup bought back its own shares.

Is that unfair to the shareholders? I don't think so. It was their bank that had taken the risk, and without the rescue their shares would most likely have been worth nothing.

## Then and Now: Lufthansa's Shareholders Paid for a Rescue Too

In the spring of 2020 the planes of Lufthansa stood still. Governments had closed their borders against the coronavirus, and an airline without passengers still has to pay for its planes and its people. The German government came with a package of [up to €9 billion](https://newsroom.lufthansagroup.com/en/shareholders-pave-the-way-for-stabilization-measures/){:target="_blank"}, and, as the US government did with Citigroup, it became a shareholder, with a fifth of the company. Nobody could blame Lufthansa for the virus. Its shareholders had a hard time all the same:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

parts = []
for start, end in [("2019-06-01", "2022-12-31"), ("2023-01-01", "2025-12-31")]:
    toolkit = Toolkit(["LHA.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# the last close of each month, with December 2019 set to 100
months = close.groupby(close.index.str[:7]).last()
rebased = months.loc["2019-12":] / months.loc["2019-12"] * 100

# net income in billions of euros
statements = Toolkit(["LHA.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T / 1e9
income.index = income.index.astype(str)
net_income = income["Net Income"].loc["2017":]
```
{% endcapture %}
{% include ft-chart.html id="citi-then-now" src="/assets/data/article-charts.json" label="Lufthansa's share price and the DAX, last close of each month with December 2019 set to 100, to December 2022 and to December 2025, and Lufthansa's net income in billions of euros from 2017 to 2025" code=code_then_now mcp="What were the closing prices of Lufthansa (LHA.DE) and the DAX (^GDAXI) at the end of December 2019, October 2020, December 2022 and December 2025, and what was the net income of Lufthansa in each year from 2017 to 2025?" %}

Lufthansa wanted to get rid of the government quickly. In 2021 it asked its shareholders for money to repay the aid, with [one new share for every old one](https://www.aviation24.be/airlines/lufthansa-group/lufthansa-increases-capital-by-2-1-billion-euros-to-repay-german-stabilisation-package){:target="_blank"} at a large discount, which doubled the number of shares. A year later the government [sold its last shares](https://newsroom.lufthansagroup.com/en/stabilization-of-deutsche-lufthansa-ag-successfully-completed/){:target="_blank"}, with a profit of [€760 million](https://www.ch-aviation.com/news/119480-germanys-lufthansa-private-again-after-state-bows-out){:target="_blank"}. **In 2023 Lufthansa earned more than in the year before the pandemic, but at the end of 2025 its shares were still more than a quarter below their old price.**

When a company is rescued, the first questions are usually whether it survives and whether the taxpayer gets the money back. As a shareholder I would also want to know how many shares there will be when it is over, since that number decides how much of a recovery is left for each of them.

### Data and method

**Source:** the share prices, the indices and the statements of Citigroup, JPMorgan Chase and Lufthansa are from FinancialModelingPrep. The story of the mortgages and of the weekend in November 2008 follows the [final report of the Financial Crisis Inquiry Commission](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}, and what the government earned is from the US Treasury. The numbers of shares at the end of 2007, 2008 and 2009 in the chart note are from [Citigroup's annual report for 2009](https://www.sec.gov/Archives/edgar/data/0000831001/000120677410000406/citi_10k.htm){:target="_blank"}.

**How the series is built:** Citigroup swapped ten shares for one in May 2011. Prices and numbers of shares are adjusted for that, except in the chart of the rescue, which shows the dollars of the time. Lufthansa's prices are adjusted for the discount on its new shares in 2021. All prices leave out dividends.

**What I did to it:** prices are set to 100 at the end of December 2006 and, for Lufthansa, December 2019. Net income is the figure before dividends on preferred stock, as Citigroup reports it, and the equity of ordinary shareholders is total equity minus preferred stock. Nineteen dollars of loans and investments is total assets divided by equity at the end of 2007. The value of all shares together is the last price of the year times the average number of shares in that year, $272 billion in 2006 and $212 billion in 2025. The government's profit is on the $45 billion it put into Citigroup in total. It paid $3.25 for each ordinary share and sold them for $4.14 on average. Citigroup's net income in 2025 was $14.3 billion.

**Limits:** the average number of shares is a little higher than the number at the end of 2025, because Citigroup was buying back shares, so the value at the end of that year is somewhat overstated. The comparison with JPMorgan Chase doesn't separate the rescue from everything else that differs between the two. JPMorgan Chase also took government money in October 2008 and bought Bear Stearns and Washington Mutual that year, two banks in trouble. What the shares would have been worth without a rescue is my own reading, and no data can settle it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Financial Crisis Inquiry Commission, "[The Financial Crisis Inquiry Report](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf){:target="_blank"}" (2011), for the chapters on the mortgage losses of 2007 and on the panic of 2008. Federal Reserve, "[Citigroup](https://www.federalreserve.gov/newsevents/reform_citi.htm){:target="_blank"}", on how the guarantee ended.

{% include ft-charts-script.html %}
