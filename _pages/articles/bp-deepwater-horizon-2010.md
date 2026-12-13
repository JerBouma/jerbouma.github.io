---
title: "BP and Deepwater Horizon: Half the Market Value in Ten Weeks"
seo_title: "BP Deepwater Horizon: What the 2010 Spill Did to BP's Stock"
date: 2027-04-06 15:00:00 +0200
last_modified_at: 2027-04-06
permalink: /articles/bp-deepwater-horizon-2010
excerpt: "BP's shares closed 53.8% below their level of 20 April 2010 on 29 June, ten weeks after the Deepwater Horizon blowout, and the spill cost BP $40.9 billion before tax in 2010 alone."
description: "The Deepwater Horizon spill of 2010 in numbers: BP's shares lost 53.8% in ten weeks, a $40.9 billion charge turned profit into a loss and the dividend stopped for a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The oil spill in the Gulf of Mexico took half of BP's market value before anyone knew what it would cost. Five years of accounts later, the bill had grown and the shares had not come back."
key_points:
  - "BP's shares closed at 302.9 pence on 29 June 2010, 53.8% below 20 April, while the FTSE 100 was 15.0% lower: in New York that was about $105 billion of market value."
  - "A pre-tax charge of $40.9 billion turned 2010 into a net loss of $3.72 billion, against an average profit of $20.6 billion a year from 2005 to 2009."
  - "BP paid no dividend for three quarters and came back at 7 cents a share, half the old 14 cents, and at the end of 2015 the shares were still 46.0% below 20 April 2010."
cover:
  image: /assets/images/articles/bp-deepwater-horizon-2010/cover.jpg
  alt: "Supply vessels spray water on the burning Deepwater Horizon rig in the Gulf of Mexico, with flames and a tall column of black smoke rising from the platform."
  credit: "Deepwater Horizon offshore drilling unit on fire, US Coast Guard, 21 April 2010, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Deepwater_Horizon_offshore_drilling_unit_on_fire_2010.jpg"
  position: "50% 55%"
  creator: "United States Coast Guard"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

BP's shares closed at 302.9 pence in London on 29 June 2010, 53.8% below where they stood on 20 April. That evening, at about 9.50 local time, the drilling rig Deepwater Horizon exploded above BP's Macondo well in the Gulf of Mexico. Eleven men died, and the rig sank two days later.

How much did the spill cost BP's shareholders? In the first months far more than the accounts showed. In ten weeks the market took about $105 billion off BP's value in New York, while the charge in the accounts for 2010 came to $40.9 billion before tax. Five years later the charges had grown to $55.5 billion and the shares were still 46.0% below 20 April. With an accident like this the market has to price a bill with no upper limit, and BP shows what that does to the shares, the accounts and the dividend. I follow the company through its daily share price against the FTSE 100 from 2010 to 2015, its annual statements for 2005 to 2015, and BP's own announcements, court rulings and press reports of those years.

## The Shares Lost Half in Ten Weeks

The first days were calm. On 21 April BP closed 1.1% lower, about as much as the FTSE 100, and the oil leaking from the well a mile below the surface had not yet become the main news. The share price and the index through the rest of 2010, both set to 100 on 20 April:

{% capture code_spill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BP.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2010-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 20 April 2010, the last close before the rig exploded that evening
rebased = prices.loc["2010-04-01":] / prices.loc["2010-04-20"] * 100
rebased["BP divided by the FTSE 100"] = rebased["BP.L"] / rebased["Benchmark"] * 100

lowest = rebased["BP.L"].loc["2010-04-20":].agg(["min", "idxmin"])
largest_falls = prices["BP.L"].pct_change().sort_values().head(5)
```
{% endcapture %}
{% include ft-chart.html id="bp-spill" src="/assets/data/article-charts.json" label="Share price of BP and the FTSE 100, daily closing prices in London with 20 April 2010 set to 100, 1 April to 31 December 2010, and BP divided by the index" code=code_spill mcp="What were the daily closing prices of BP in London (BP.L) in pence and of the FTSE 100 (^FTSE) from 1 April to 31 December 2010, how far below its close of 20 April 2010 did BP close at its lowest, and on which days did it fall most?" %}

**The lowest close came on 29 June 2010, 53.8% below 20 April, while the FTSE 100 was 15.0% lower.** In New York the depositary shares bottomed a few days earlier, on 25 June, at $27.02 against $60.48. With about 3.1 billion of them outstanding, that took BP's market value from $189 billion to $85 billion. The fall came in steps, several of them on days of bad news about the leak. The worst day was 1 June, when the shares lost 13.1% after BP said over the weekend that its "top kill", pumping heavy mud into the well, had not worked.

In those weeks the market had to price a bill that nobody could count yet. On 16 June, after a meeting with President Obama, BP agreed to put $20 billion into a fund for claims and to pay no more dividends in 2010. The shares rose 6.7% the next day. My reading is that a fixed number, even a large one, was easier to price than an open one, though the prices show the timing and not the cause. The leak itself was stopped on 15 July, when a new cap closed the well, and by then the shares had made back more than a quarter of their fall.

## A $40.9 Billion Charge Turned a Year's Profit Into a Loss

The accounts arrived on 27 July, with a charge of $32.2 billion for the second quarter and the news that Tony Hayward would hand over to Bob Dudley as chief executive on 1 October. By the end of the year the charge for the spill had reached $40.9 billion before tax. BP's profit before tax and its net income from 2005 to 2015:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2015-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Income Before Tax", "Income Tax Expense", "Net Income"], "2005":"2015"] / 1e9

average_net_income_before = income.loc["Net Income", "2005":"2009"].mean()
pretax_without_spill_charge_2010 = income.loc["Income Before Tax", "2010"] + 40.9
```
{% endcapture %}
{% include ft-chart.html id="bp-profit" src="/assets/data/article-charts.json" label="Profit before tax and net income of BP per year in billions of US dollars, 2005 to 2015" code=code_profit mcp="What were the revenue, income before tax, income tax expense and net income of BP (BP) in each year from 2005 to 2015?" %}

**BP made a net loss of $3.72 billion in 2010, against an average profit of $20.6 billion a year from 2005 to 2009.** Profit before tax was a loss of $4.82 billion. Add the charge of $40.9 billion back and 2010 comes to about $36 billion before tax, more than in any year from 2005 to 2009. The oil price had recovered from 2009 and revenue rose to $302 billion. Next to that, the business that earned the money was untouched: in 2011 net income was $25.2 billion, the highest of the eleven years in the chart.

That is also why the market and the accounts were so far apart in June. The $105 billion the shares had lost at the low was about five years of BP's normal net income, and more than the $55.5 billion before tax that BP had booked for the spill by the end of 2015. A provision is a best estimate of what is known, and in 2010 the fines under the Clean Water Act and the claims of businesses along the Gulf coast were not known.

## The Dividend Paid for the Spill

BP had been one of the largest dividend payers in the London market, at 14 US cents a share every quarter since late 2008. BP paid the $20 billion fund out of cash, and the first thing it stopped in order to pay for it was the dividend. The dividend per share by quarter, and BP's cash flow per year:

{% capture code_dividend %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2015-12-31", enforce_source="FinancialModelingPrep")

# one American depositary share is six ordinary shares; BP declares its dividend in US cents per ordinary share
dividends = toolkit.get_historical_data()["Dividends"]["BP"]
dividend_per_share = dividends[dividends > 0] / 6 * 100

cash_flow = toolkit.get_cash_flow_statement()
cash_flow = cash_flow.loc[["Cash Flow from Operations", "Capital Expenditure", "Dividends Paid"], "2005":"2015"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="bp-dividend" src="/assets/data/article-charts.json" label="Dividend per ordinary share of BP in US cents by quarter, 2008 to 2015, and cash from operations, capital spending and dividends paid per year in billions of US dollars, 2005 to 2015" code=code_dividend mcp="What dividends did BP (BP) pay per share in each quarter from 2008 to 2015, and what were its cash flow from operations, capital expenditure and dividends paid in each year from 2005 to 2015?" %}

**BP paid no dividend for three quarters, and when it came back in February 2011 it was 7 cents a share, half the 14 cents of before.** In cash that meant $2.63 billion paid to shareholders in 2010, against $10.48 billion in 2009, a saving of $7.9 billion in the year that cash from operations halved to $13.6 billion. The dividend then rose every year or so, to 10 cents in late 2014, and was still below its old level at the end of 2015.

The rest of the money came from selling assets. BP set out to sell $30 billion of them in July 2010, and the cash flow shows the result: capital spending stayed at about $18 billion a year and net debt hardly moved, at $26.8 billion at the end of 2010 against $26.3 billion a year earlier. My reading is that the dividend was the one payment that BP could stop on its own, without a buyer or a lender, which is why the shareholders paid for the first year of the spill with their income while the creditors were left almost where they were.

## The Bill Kept Growing for Five Years

Most of the charges after 2010 were set by courts and settlements. On 15 November 2012 BP pleaded guilty to 14 criminal counts and agreed to pay $4 billion, including a criminal fine of $1.256 billion. On 4 September 2014 Judge Carl Barbier in New Orleans found that BP had been grossly negligent, which raised the maximum fine under the Clean Water Act, and on 2 July 2015 BP agreed to settle the claims of the federal government and five Gulf states for up to $18.7 billion, paid over 18 years. BP's share price against the FTSE 100 over those years, and in the third tab up to December 2025:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BP.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 20 April 2010; the chart keeps the last close of each week
rebased = prices / prices.loc["2010-04-20"] * 100
rebased["BP divided by the FTSE 100"] = rebased["BP.L"] / rebased["Benchmark"] * 100

# the first two tabs stop at the end of 2015, the third runs to December 2025
until_2015 = rebased.loc[:"2015-12-31"]
highest_after_2010 = until_2015["BP.L"].loc["2011-01-01":].agg(["max", "idxmax"])
end_of_2015 = rebased.loc["2015-12-31"]

highest_after_2015 = rebased["BP.L"].loc["2016-01-01":].agg(["max", "idxmax"])
end_of_2025 = rebased.loc["2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="bp-years" src="/assets/data/article-charts.json" label="Share price of BP and the FTSE 100, weekly closing prices in London with 20 April 2010 set to 100, January 2010 to December 2015 and to December 2025, and BP divided by the index" code=code_years mcp="What were the weekly closing prices of BP in London (BP.L) and of the FTSE 100 (^FTSE) from January 2010 to 31 December 2025 when 20 April 2010 is set to 100, and what was the highest weekly close of BP from 2011 to 2015 and from 2016 to 2025?" %}

**At the end of 2015 BP's shares were 46.0% below 20 April 2010, while the FTSE 100 was 7.9% higher.** They never got back to their level of before the blowout in these years: the highest point after 2010 was on 24 June 2014, still 20.1% below it. That summer the oil price started to fall by more than half, which took the shares of every oil company down with it, so the last 18 months of the chart are not about the spill alone.

Before that fall, the gap with the index had settled at about a third. My reading is that the market kept a discount on BP for the bill that the courts had still to set, and the dividend that was smaller than before. With the settlement of July 2015 that bill finally got an upper limit, five years after the market had first tried to put a number on it.

After 2015 the shares came closer to their old level without getting back to it, with a highest daily close 8.7% below it on 4 October 2018. In December 2025 they ended the year at 432.8 pence, 34.0% below 20 April 2010, while the FTSE 100 was 71.7% higher.

## Then and Now: PG&E Could Not Pay Its Fire Bill

On 8 November 2018 the Camp Fire started in Butte County, California. It killed 85 people and destroyed the town of Paradise, and investigators of the state found in May 2019 that power lines of the utility PG&E had started it. PG&E had already stopped its dividend on 20 December 2017, after the wildfires of October 2017. PG&E's shares against the S&P 500, and its profit in the years around the fire:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PCG"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2020-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on the last close before the Camp Fire started on 8 November 2018
rebased = prices.loc["2018-10-01":] / prices.loc["2018-11-07"] * 100
lowest = rebased["PCG"].agg(["min", "idxmin"])

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income", "Weighted Average Shares"], "2016":"2020"]
```
{% endcapture %}
{% include ft-chart.html id="bp-then-now" src="/assets/data/article-charts.json" label="Share price of PG&E and the S&P 500, daily closing prices with 7 November 2018 set to 100, October 2018 to December 2020, and operating income and net income of PG&E per year in billions of US dollars, 2016 to 2020" code=code_then_now mcp="What were the daily closing prices of PG&E (PCG) and the S&P 500 (^GSPC) from 1 October 2018 to 31 December 2020, how far below its close of 7 November 2018 did PG&E close at its lowest, and what were its operating income, net income and weighted average shares in each year from 2016 to 2020?" %}

**PG&E's shares closed 63.6% below their level of 7 November 2018 one week later, on 15 November, and 92.2% below it at their lowest, on 28 October 2019.** BP had lost 53.8% at its worst. The difference was the size of the bill against the company. PG&E made net losses of $6.85 billion in 2018 and $7.66 billion in 2019, after a profit of $1.65 billion in 2017, and the claims for the fires were widely estimated at more than $30 billion, far more than the company could pay. On 14 January 2019 it said it would file for bankruptcy, and the shares fell 52.4% that day. It filed on 29 January.

PG&E left bankruptcy on 1 July 2020. The trust for the victims of the fires got $13.5 billion, half of it in new PG&E shares, and the company raised $9 billion more in new equity. The number of shares went from 530 million in April 2020 to 1.94 billion at the end of July, and at the end of 2020 the shares stood 74.5% below their level before the fire, against a rise of 33.5% for the S&P 500. BP had paid its bill out of profit, asset sales and a year of dividends, so its shareholders kept the company, while PG&E's shareholders had to share theirs with the people the fire had hurt.

From these two cases I would look at three things after an accident with no upper limit on the bill, although none of them says what the shares are worth: the first estimate against a normal year's profit, whether the company can put a fixed number on the claims, and how much cash it can raise without its shareholders. BP's charge of $40.9 billion came to about two years of its net income, which it could pay, while PG&E's bill ran to many years of profit.

### Data and method

**Source:** the daily closing prices of BP in London and of the FTSE 100 from 2010 to 2025, the prices and dividends of BP's depositary shares in New York, the prices of PG&E and the S&P 500 from 2018 to 2020, and the annual statements of BP for 2005 to 2015 and of PG&E for 2016 to 2020, all from FinancialModelingPrep. The time of the explosion is from the [US Coast Guard's report of investigation](https://www.bsee.gov/sites/bsee.gov/files/reports/safety/2-deepwaterhorizon-roi-uscg-volume-i-20110707-redacted-final.pdf){:target="_blank"}. BP's own figures come from its filings with the SEC: the [claims fund and dividend of 16 June 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163810000743/bp201006166k3.htm){:target="_blank"}, the [results of 27 July 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163810000876/bp201007276k.htm){:target="_blank"} (the charge of $32.2 billion, the asset sales and the number of shares) and the [change of chief executive](https://www.sec.gov/Archives/edgar/data/313807/000119163810000877/bp201007276k2.htm){:target="_blank"}, the [results for 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163811000100/bp201102016k5.htm){:target="_blank"} (the charge of $40.9 billion and the dividend of 7 cents), the [criminal settlement of 15 November 2012](https://www.sec.gov/Archives/edgar/data/313807/000119163812001476/bp201211156k2.htm){:target="_blank"}, the [ruling of 4 September 2014](https://www.sec.gov/Archives/edgar/data/313807/000119163814001222/bp201409046k.htm){:target="_blank"}, the [settlement of 2 July 2015](https://www.sec.gov/Archives/edgar/data/313807/000119163815000881/bp201507026k.htm){:target="_blank"} and the [results for 2015](https://www.sec.gov/Archives/edgar/data/313807/000119163816001624/bp201602026k2.htm){:target="_blank"} (the charges of $55.5 billion since 2010). PG&E's dividend stop is from its [filing of 20 December 2017](https://www.sec.gov/Archives/edgar/data/1004980/000119312517375028/d505221d8k.htm){:target="_blank"}, the plan to file for bankruptcy from its [filing of 14 January 2019](https://www.sec.gov/Archives/edgar/data/1004980/000095015719000032/form8k.htm){:target="_blank"}, the cause and toll of the Camp Fire from its [report for the first quarter of 2020](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000026/pcg-20200331.htm){:target="_blank"}, and the exit from bankruptcy, the trust and the new shares from its [report for the second quarter of 2020](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000048/pcg-20200630.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for later splits and leave dividends out. BP reports in US dollars, its shares trade in London in pence, and each depositary share in New York stands for six ordinary shares. Both companies report per calendar year.

**What I did to it:** each pair of lines is set to 100 on the last close before the event, which is 20 April 2010 for BP and 7 November 2018 for PG&E. The ratio to the index is the rebased line of the company divided by the rebased index, times 100. BP's market value is the close of its depositary shares times the weighted number of shares of 2010 in the statements, in depositary shares. The dividend per ordinary share is the dividend per depositary share divided by six.

**Limits:** the spill charges are not a line of their own in these statements, so the $40.9 billion and $55.5 billion are BP's own figures. The price lines leave out dividends, which BP cut and the FTSE 100 companies kept paying, so up to 2015 BP's shareholders did somewhat worse than the gap in the charts. Over the longer period to 2025 dividends count for much more, and the price lines don't show the total return. The reasons I give for the moves of the share price are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** National Commission on the BP Deepwater Horizon Oil Spill and Offshore Drilling, "[Deep Water: The Gulf Oil Disaster and the Future of Offshore Drilling](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}" (report to the President, January 2011). United States Coast Guard, "[Report of Investigation into the Circumstances Surrounding the Explosion, Fire, Sinking and Loss of Eleven Crew Members Aboard the Mobile Offshore Drilling Unit Deepwater Horizon](https://www.bsee.gov/sites/bsee.gov/files/reports/safety/2-deepwaterhorizon-roi-uscg-volume-i-20110707-redacted-final.pdf){:target="_blank"}" (volume I, 2011). BP, "[BP to settle federal, state and local Deepwater Horizon claims for up to $18.7 billion](https://www.sec.gov/Archives/edgar/data/313807/000119163815000881/bp201507026k.htm){:target="_blank"}" (2 July 2015), with the parts of the settlement and their payment periods.

{% include ft-charts-script.html %}
