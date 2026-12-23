---
title: "American Express Loses Costco and a Fifth of Its Loans"
seo_title: "American Express Loses Costco: The 2015 Card Split"
date: 2034-04-04 15:00:00 +0200
last_modified_at: 2034-04-04
permalink: /articles/american-express-costco-2015
excerpt: "When Costco and American Express failed to agree on a new contract in 2015, American Express lost the cards behind about a fifth of its card loans, and its shares fell by two fifths within a year."
description: "American Express and Costco in 2015: the end of the co-brand deal, a fifth of its card loans sold to Citi, the share price fall and how profits recovered by 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For years the only credit card Costco's American warehouses took was American Express. In February 2015 the two companies stopped negotiating, and one of the largest card programmes in the country had a year to find a new home."
cover:
  image: /assets/images/articles/american-express-costco-2015/cover.jpg
  alt: "Black and white close-up of the wheels of shopping carts standing in two long rows on a concrete floor."
  credit: "Cart Wheels, Maxx@night, CC BY 2.0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Cart_Wheels_-_Flickr_-_Night_Photo.jpg"
  position: "50% 60%"
  creator: "Maxx@night"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On the morning of 12 February 2015 American Express said that its agreements with Costco in the United States would end in just over a year. There were two of them. Under the first, Costco's warehouses accepted no other credit card. Under the second, American Express issued the Costco credit card, a co-brand card that carries the names of both companies and earns its holders money back on what they spend. Kenneth Chenault, the chief executive, said the talks had started well before the contract ran out, "however, we were unable to reach terms that would have made economic sense for our Company and shareholders."[^pr] The shares fell 6% that day.

What does it cost a card company to lose its largest partner? For American Express it meant handing over about a fifth of its card loans, and in the year after the announcement its shares lost two fifths of their value, although Costco was only part of the reason. The figures are American Express's quarterly and yearly accounts from 2013 to 2025 and its share price against the S&P 500 and Costco from 2014 to 2025.

## Costco Wanted a Cheaper Card

A card company earns money in three ways: the fee a shop pays on every purchase, called the discount rate, the annual fees of cardholders, and the interest on balances people don't pay off. American Express charged shops more than Visa and Mastercard did, and offered richer rewards and wealthier customers in return. Costco is the opposite kind of business. It sells goods at a small markup and makes its profit from membership fees, as told in [the article on Costco's membership model](/articles/costco-membership-model), so every cent it pays on a card purchase comes out of a thin margin. American Express never published what Costco paid, and neither company said what the other had asked for. What is clear is that the talks were about price, and that neither side moved.

The Costco card was much larger than the single shop. At the end of 2015 these cards were about a tenth of all American Express cards, generated about 8% of all the spending on its cards worldwide, and held about 19% of its card loans. About 70% of what they spent was spent outside Costco.[^k15] Those cardholders would get a new card from whoever won the contract, and they would take their spending at petrol stations and restaurants with them. On 2 March 2015 Costco named the winners: Citi would issue the new card and Visa would be the only card accepted in its warehouses.[^costco]

The shares kept falling for a year:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AXP", "COST"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["AXP", "COST", "Benchmark"]]
monthly = close.groupby(close.index.asfreq("M")).mean()

# all = 100 in January 2015, the last full month before the announcement
rebased = monthly / monthly.loc["2015-01"] * 100
```
{% endcapture %}
{% include ft-chart.html id="axc-price" src="/assets/data/article-charts.json" label="Share price of American Express against the S&P 500 and Costco, January 2015 = 100, to 2017 and to 2025" code=code_price mcp="What were the monthly average closing prices of American Express (AXP), Costco (COST) and the S&P 500 (^GSPC) from Yahoo Finance from January 2014 to December 2025, each rebased to 100 in January 2015?" %}

**From the day before the announcement to its low on 11 February 2016, the share price of American Express fell by 41%, while the S&P 500 lost 12%.** Costco was not the only cause. A week after the announcement a federal court ruled in the Justice Department's case that American Express could not stop shops from steering customers to cheaper cards, which threatened the high fees on which the business rests.[^k15] Next to that, the company had warned in its annual report that competition for co-brand partners was intense and could cost it others. On 22 January 2016, the day after American Express reported a weak last quarter of 2015 and a plan to take $1 billion out of its costs by the end of 2017, the shares fell another 12%.[^jan16] My reading is that Costco made investors ask what else the company might lose. The data shows the timing, not the cause.

## The Cards Left in June 2016

The switch was first set for 1 April 2016, and American Express kept accepting payments at Costco until the sale of the card loans was done. It agreed in February 2016 to sell them to Citi, and the sale was completed on 17 June 2016.[^q216] At the end of 2015 these loans and the card balances that came with them were worth $13.9 billion.[^k15] JetBlue had also ended its card with American Express, and those loans were sold in March 2016. Without the gains on the two sales, revenue barely moved until the cards left:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AXP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2016-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = (income.loc["Revenue"] - income.loc["Interest Expense"]) / 1e9
net_income = income.loc["Net Income"] / 1e9

# take out the gains on selling the JetBlue and Costco card loans, which American Express booked as lower expenses
revenue.loc["2016Q1"] -= 0.127
revenue.loc["2016Q2"] -= 1.091
```
{% endcapture %}
{% include ft-chart.html id="axc-quarters" src="/assets/data/article-charts.json" label="Revenue and net income of American Express per quarter, 2013 to 2016" code=code_quarters mcp="What were the quarterly revenue, interest expense and net income of American Express (AXP) from 2013 to 2016, based on the income statements of FinancialModelingPrep?" %}

**In the second half of 2016, the first without Costco, revenue was about 4% lower than a year earlier and net income about 10% lower.** That is less than the size of the Costco card might suggest. My reading is that it comes down to the economics of the deal: Costco paid a low fee on what was spent in its warehouses and the cardholders got cash back on everything, so the spending that left earned American Express less than most. The loans were worth more, because interest on balances people carry from month to month is steady income, and those went to Citi.

Revenue had not grown since 2014 either, partly because the strong dollar shrank what was spent abroad, and in the last quarter of 2016 it was still below the same quarter of 2014. The cost plan of January 2016 was meant to make up for exactly this.

## The Gain Hid the Hole for a Year

Citi paid more for the loans than they were worth on the books, and American Express booked a gain of $1.1 billion before tax, about $677 million after tax, in the second quarter of 2016.[^q216] It said it would spend part of it on growth, meaning new cardholders and rewards. Over a whole year the gain makes 2016 look better than 2015:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AXP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

net_income = income.loc["Net Income"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="axc-years" src="/assets/data/article-charts.json" label="Net income of American Express per year, 2010 to 2025" code=code_years mcp="What was the yearly net income of American Express (AXP) from 2010 to 2025, based on the income statements of FinancialModelingPrep?" %}

**Without the Costco gain, net income in 2016 was about $4.6 billion, below the $5.1 billion of 2015 and far below the $5.8 billion of 2014.** The reported figure rose a little, and that is what an investor reading only the headline would have seen. The share price took until August 2017 to close above its level of the day before the announcement, two and a half years later. Net income for 2017 fell to $2.7 billion, but that was a charge for the US tax reform of December 2017 and had nothing to do with Costco.

From there profit grew well past where it had been with Costco. In 2025 American Express earned $10.7 billion, about twice as much as in 2015, and it had bought back so many shares that each one had a claim on a larger part of that profit. In December 2025 its share price was more than four times its level of January 2015. That is ahead of the S&P 500, at about three and a third times, but behind Costco, whose shares were at about six times.

## Then and Now: Synchrony Lost Walmart in 2018

Three years later the same thing happened to one of the largest issuers of store cards in the United States. On 26 July 2018 Walmart said that Capital One would issue its store and co-brand cards from August 2019, which ended its programme with Synchrony.[^wmt] Synchrony's shares fell by a tenth that day. Like American Express, it then had a year to settle who would own the loans. Walmart sued it in the meantime, and in January 2019 Synchrony agreed to sell the loans to Capital One and Walmart dropped the case.[^syf18] The sale was completed on 11 October 2019:[^syf19]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SYF", "COF"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-01", end_date="2019-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["SYF", "COF", "Benchmark"]]
close = close.loc["2018-07-25":]

# all = 100 on 25 July 2018, the day before Walmart chose Capital One
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="axc-then-now" src="/assets/data/article-charts.json" label="Share price of Synchrony against the S&P 500 and Capital One, 25 July 2018 = 100, to 31 December 2019" code=code_then_now mcp="What were the daily closing prices of Synchrony Financial (SYF), Capital One (COF) and the S&P 500 (^GSPC) from Yahoo Finance from 25 July 2018 to 31 December 2019, each rebased to 100 on 25 July 2018?" %}

**By the end of 2019 Synchrony's shares were about 8% above their level of the day before the Walmart news, while the S&P 500 had gained about 14%.** The low came in December 2018, when the whole market fell. The largest one-day rise came on the day the sale to Capital One and the end of the lawsuit were announced, when the shares gained 11%. As with American Express, not knowing what would happen to the loans seems to have weighed more than the loss of the shop itself, and the price rose once a buyer was found.

For a card company I would read the size of a partner in loans and in profit, rather than in spending: a large share of spending can earn little when the partner pays a low fee, while the loans earn interest every month. Next to that I would watch when its large contracts end, because these are the dates a negotiation can fail, and whether the company says what the partner's cards contribute before it has to.

[^pr]: [American Express, "American Express and Costco U.S. Partnership Agreements Set to End March 31, 2016", press release of 12 February 2015, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/4962/000000496215000007/ex_991pressrelease.htm){:target="_blank"}
[^k15]: [American Express, annual report on Form 10-K for 2015 (SEC filing)](https://www.sec.gov/Archives/edgar/data/4962/000119312516469798/d131774d10k.htm){:target="_blank"}
[^costco]: [Costco, press release of 2 March 2015 on its new co-brand card with Citi and Visa, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/909832/000119312515078956/d885985dex991.htm){:target="_blank"}
[^jan16]: [American Express, fourth-quarter 2015 results, press release of 21 January 2016, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/4962/000000496216000116/99_1pressrelease.htm){:target="_blank"}
[^q216]: [American Express, second-quarter 2016 results, press release of 20 July 2016, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000004962/000000496216000176/exhibit99_1.htm){:target="_blank"}
[^wmt]: [Walmart, "Walmart and Capital One Sign Credit Card Program Agreement", press release of 26 July 2018](https://corporate.walmart.com/news/2018/07/26/walmart-and-capital-one-sign-credit-card-program-agreement){:target="_blank"}
[^syf18]: [Synchrony, fourth-quarter 2018 results, press release of 23 January 2019, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1601712/000160171219000021/earningsrelease4q18.htm){:target="_blank"}
[^syf19]: [Synchrony, third-quarter 2019 results, press release of 22 October 2019, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1601712/000160171219000238/earningsrelease3q19.htm){:target="_blank"}

### Data and method

**Source:** quarterly income statements of American Express (AXP) from 2013 to 2016 and yearly income statements from 2010 to 2025, from FinancialModelingPrep; daily closing prices of American Express, Costco (COST) and the S&P 500 (^GSPC) from 2 January 2014 to 31 December 2025, and of Synchrony (SYF) and Capital One (COF) from 1 June 2018 to 31 December 2019, from Yahoo Finance. The terms and dates of the Costco and Walmart agreements, the size of the Costco portfolio, the gains, the court ruling and the cost plan are from the press releases and annual report in the sources.

**How the series is built:** revenue is total revenue less interest expense, which is how American Express reports its revenue. Net income is the income attributable to common shareholders, after preferred dividends and earnings allocated to share awards, so it is a little below the headline net income in the annual reports ($5.06 billion against $5.16 billion for 2015). Prices leave out dividends.

**What I did to it:** the gains on the sale of the JetBlue card loans ($127 million before tax, first quarter of 2016) and the Costco card loans ($1.091 billion, second quarter) are taken out of quarterly revenue, because American Express booked them as lower expenses; the four quarters of 2016 then add up to $32.12 billion, the figure in its annual report. Revenue was $16.52 billion in the second half of 2015 and $15.80 billion in the second half of 2016, net income $2.11 billion and $1.91 billion. Net income was $5.84 billion in 2014, $5.06 billion in 2015, $5.25 billion in 2016 (about $4.57 billion without the after-tax Costco gain of $677 million) and $10.70 billion in 2025. The share prices of the first chart are monthly averages of the daily closes, rebased to 100 in January 2015; in December 2025 American Express stood at 431, the S&P 500 at 338 and Costco at 621. American Express closed at $86.01 on 11 February 2015 and at its low of $51.11 on 11 February 2016, and first closed above $86.01 again on 15 August 2017. It fell 6.4% on 12 February 2015, 3.0% on 13 February and 12.1% on 22 January 2016. Synchrony fell 10.3% on 26 July 2018 and rose 10.7% on 23 January 2019; on 31 December 2019 it stood at 107.7 against 113.5 for the S&P 500 and 104.0 for Capital One (25 July 2018 = 100), after a low of 66.3 on 24 December 2018.

**Limits:** the accounts don't show what the Costco cards earned on their own, so the effect of losing them is read from the change in the totals, which also moved with the strong dollar, the cost cuts and the spending on rewards. That the share price fell more on fears of further losses than on the Costco cards themselves is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jean-Charles Rochet and Jean Tirole (2003), [*Platform Competition in Two-Sided Markets*](https://doi.org/10.1162/154247603322493212){:target="_blank"}, Journal of the European Economic Association 1(4); the US Supreme Court ruling in [*Ohio v. American Express Co.* (2018)](https://www.supremecourt.gov/opinions/17pdf/16-1454_5h26.pdf){:target="_blank"}, which upheld the appeal ruling of 2016 that had overturned the 2015 decision on steering; and [Costco's membership model](/articles/costco-membership-model), the other side of the deal.

{% include ft-charts-script.html %}
