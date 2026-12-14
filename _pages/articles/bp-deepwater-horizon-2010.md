---
title: "BP and Deepwater Horizon: Half the Market Value in Ten Weeks"
seo_title: "BP Deepwater Horizon: What the 2010 Spill Did to BP's Stock"
date: 2027-04-06 15:00:00 +0200
last_modified_at: 2027-04-06
permalink: /articles/bp-deepwater-horizon-2010
excerpt: "In the spring of 2010 an oil well in the Gulf of Mexico ran out of control, and for a whole summer nobody could say what it would cost BP. This is how the company, its owners and the people on the coast got through it."
description: "The Deepwater Horizon spill of 2010 in numbers: BP's shares lost 53.8% in ten weeks, a $40.9 billion charge turned profit into a loss and the dividend stopped for a year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "An oil rig exploded off Louisiana on an April evening in 2010, and the well below it kept leaking until the middle of July. The coast, the courts and the stock market each had to work out what that would cost."
cover:
  image: /assets/images/articles/bp-deepwater-horizon-2010/cover.jpg
  alt: "Supply vessels spray water on the burning Deepwater Horizon rig in the Gulf of Mexico, with flames and a tall column of black smoke rising from the platform."
  credit: "Deepwater Horizon offshore drilling unit on fire, US Coast Guard, 21 April 2010, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Deepwater_Horizon_offshore_drilling_unit_on_fire_2010.jpg"
  position: "50% 55%"
  creator: "United States Coast Guard"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 20 April 2010 the crew of the Deepwater Horizon, a drilling rig some 40 miles off the coast of Louisiana, was nearly done with a difficult job. The Macondo well was weeks behind schedule and far over budget, and some of the men had started to call it "[the well from hell](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}". Two managers of BP, which had hired the rig, had flown in that day, one of them partly to learn what made its crew so good. It had gone seven years without an accident serious enough to keep anyone from work. Just before ten in the evening gas shot up from the well and exploded. Eleven men died, and two days later the rig sank.

BP was one of the largest companies in the world, and a tenth of its oil came from the Gulf of Mexico. It had money, engineers and lawyers, and no quick, tested way to close a broken well a mile below the surface. This is the story of what happens to a company when everybody can see that it will have to pay, and nobody can say how much.

## A Quiet First Week

The papers had other news in those days. The New York Times [filled part of its front page](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"} with travellers in Europe who were stuck without clean socks after a volcano in Iceland had grounded their flights. Investors were calm as well. Then the well turned out to be leaking, and far more than BP had first said. BP's share price next to the FTSE 100, the index of the largest companies in London:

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

**The longer the oil kept flowing, the further the shares fell.**

Late in May BP tried a 'top kill', which means pumping heavy mud into the well until the oil can't push back any more. Tony Hayward, the chief executive, put the chance of success at [60 to 70 percent](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}. It failed over a weekend, and the first day of trading after it was the worst of the whole episode. By the end of June the shares had lost more than half of their value, and only a small part of that can be explained by a weak stock market. BP had to [deny talk](https://www.csmonitor.com/From-the-news-wires/2010/0625/BP-stock-plummets-with-oil-spill-clean-up-at-key-stage){:target="_blank"} that it was looking for protection against bankruptcy.

## A Summer Without Shrimp or Brides

On the coast the damage had arrived weeks earlier. Dean Blanchard ran the biggest shrimp business of Louisiana on Grand Isle, and after a cold winter he was counting on a very good catch. The season [was cancelled just as it was about to start](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}. "I don't know what to do with myself," he told the commission that investigated the spill for the president. At the worst point more than a third of the American waters in the Gulf was closed to fishing.

The fear of oil kept visitors away too. In Orange Beach, Alabama, Sheryl Lindsay organised weddings on the sand, and one bride after the other called to cancel. The beach was dirty for about three weeks, she said, and people stayed away for the rest of the summer.

**Hayward made the anger worse almost every time he spoke.**

He called the spill tiny compared to the size of the ocean. At the end of May, with oil in the marshes of Louisiana, he apologised for the disruption and added: "[I would like my life back](https://www.bbc.com/news/10360084){:target="_blank"}." Eleven men had died on the rig. Three weeks later he was seen at a sailing race around the Isle of Wight. In July BP announced that he would leave, and he said he had been "[demonised and vilified](https://www.channel4.com/news/demonised-and-vilified-tony-haywards-departure){:target="_blank"}".

## Obama Asked for Twenty Billion

In the middle of June President Obama called the leadership of BP to the White House. BP agreed to put $20 billion into a fund for the people and businesses that had lost income, run by somebody from outside the company. Obama [reminded its chairman](https://obamawhitehouse.archives.gov/the-press-office/statement-president-after-meeting-with-bp-executives){:target="_blank"} that the fishermen and shrimpers had only just come through Hurricane Katrina and a deep recession, and that many of them had little to fall back on. He also said that the fund was "not a cap", so the final bill could be higher.

On the same day BP [scrapped its dividend](https://www.sec.gov/Archives/edgar/data/313807/000119163810000743/bp201006166k3.htm){:target="_blank"} for the rest of the year. The dividend per share, and the cash that came in and went out:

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

**Shareholders, many of them British savers, gave up their income so that BP could pay the Gulf.**

That was felt far from Louisiana. BP paid [about 12% of all dividends](https://insideclimatenews.org/news/16062010/obama-secures-20-billion-clean-fund-bp-shareholders-forfeit-dividend/){:target="_blank"} of British companies, and most pension funds in the country owned the shares. When the dividend came back early the next year it was half of what it had been, and in the years up to 2015 it never returned to its old level.

Even so, the shares went up on the day after the meeting. My reading is that a fixed amount, even a very large one, was easier to live with than an open one, though the prices only show the timing. A month later a new cap finally closed the well, 87 days after the explosion.

## The Oil Business Kept Earning

At the end of July BP showed for the first time what the spill did to its accounts, together with [a plan to sell oil fields and other assets](https://www.sec.gov/Archives/edgar/data/313807/000119163810000876/bp201007276k.htm){:target="_blank"} to raise cash. By the end of the year it had set aside [about $40 billion](https://www.sec.gov/Archives/edgar/data/313807/000119163811000100/bp201102016k5.htm){:target="_blank"}, roughly two years of its usual profit. BP's profit before and after the spill:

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

**The year of the spill ended in a loss, and the year after it was the best of the eleven in the chart.**

The Macondo well was one of many. Everywhere else BP went on pumping and selling oil, and the oil price had recovered from the financial crisis. Without the spill, 2010 would have been an excellent year.

I would not say that investors had simply panicked in June. An amount set aside in the accounts covers what a company can estimate at that moment, and the fines and most of the claims still had to go through the courts. The shareholders had to put a price on that part as well.

## Five Years of Judges

The president's commission concluded that the disaster [could have been prevented](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}. It found mistakes by BP, by Transocean, the owner of the rig, and by Halliburton, which had done the cement work in the well. It also pointed to an explosion at BP's refinery in Texas City, where fifteen people had been killed five years earlier and investigators had already been critical of how the company dealt with safety.

In 2012 BP [agreed to plead guilty to crimes](https://www.sec.gov/Archives/edgar/data/313807/000119163812001476/bp201211156k2.htm){:target="_blank"} over the deaths and the spill. Two years later Judge Carl Barbier in New Orleans blamed the blowout on BP's "[profit-driven decisions](https://www.csmonitor.com/USA/USA-Update/2014/0904/Federal-judge-rules-BP-grossly-negligent-in-Gulf-oil-spill){:target="_blank"}" and found the company grossly negligent, which opened the way to a far higher fine. BP disagreed and said it would appeal. In the summer of 2015 it [settled with the American government and the five states on the Gulf](https://www.sec.gov/Archives/edgar/data/313807/000119163815000881/bp201507026k.htm){:target="_blank"} for up to $18.7 billion, spread over many years. Bob Dudley, who had taken over from Hayward, spoke of "[clarity and certainty for all parties](https://www.pbs.org/newshour/nation/bp-pay-18-7-billion-5-states-gulf-mexico-oil-spill){:target="_blank"}". The shares over those years, and in the third tab up to December 2025:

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
{% include ft-chart.html id="bp-years" src="/assets/data/article-charts.json" label="Share price of BP and the FTSE 100, weekly closing prices in London with 20 April 2010 set to 100, January 2010 to December 2015 and to December 2025, and BP divided by the index" code=code_years mcp="What were the weekly closing prices of BP in London (BP.L) and of the FTSE 100 (^FTSE) from January 2010 to 31 December 2025 when 20 April 2010 is set to 100, and what was the highest daily close of BP from 2011 to 2015 and from 2016 to 2025?" %}

**The shares never got back to where they had been on the day of the explosion.**

For a few years they settled well below the rest of the London market, which fits with a company that had a smaller dividend and a court case without an end date. Then, in the summer of 2014, [the oil price collapsed](/articles/oil-price-crash-2014), and that hurt every oil company. From there on the chart is about much more than the spill.

By the end of 2015 BP had booked about $55 billion for the disaster in total. At the low point of June 2010 investors had taken off almost twice as much. They seem to have feared an even larger bill than the one BP had booked by then. In December 2025 the shares stood about a third below their level of before the explosion, while the index was more than 70% above its own. A lot happened to the oil price in those years, so I would not put that gap down to one well.

## Then and Now: PG&E Could Not Pay for Its Fires

Early on a November morning in 2018 a fire started in the hills of northern California. It reached the town of Paradise within hours, destroyed most of it and killed 85 people. The Camp Fire, as it was called, had been [started by the power lines](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000026/pcg-20200331.htm){:target="_blank"} of PG&E, the electricity company of the region, which later [pleaded guilty to 84 counts of involuntary manslaughter](https://www.nbcnews.com/news/us-news/california-wildfire-survivors-struggle-rebuild-settlement-money-trickl-rcna45049){:target="_blank"}. PG&E's shares and its profit in the years around the fire:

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

**BP could pay from its profits and the sale of assets, and PG&E was bankrupt within three months.**

The claims for this fire and the ones before it were estimated at more than $30 billion, and a utility that earned less than $2 billion in a good year could never pay that. A bankruptcy court had to divide what there was. The victims were promised [$13.5 billion, half of it in new PG&E shares](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000048/pcg-20200630.htm){:target="_blank"}, so people who had lost their house became part owners of the company that had caused the fire. The old shareholders were left with a much smaller slice. Nearly four years after the fire, survivors were [living in trailers and tents](https://www.nbcnews.com/news/us-news/california-wildfire-survivors-struggle-rebuild-settlement-money-trickl-rcna45049){:target="_blank"} while they waited for the rest of their money.

After a disaster like this the first estimate of the bill says little, because it only holds what is known by then. I would look at how it compares with a normal year of profit, and at whether the company can agree on an amount before its cash runs out. BP was rich enough to buy itself that time. The people on the Gulf coast had some benefit from that as well, however angry they were, because a company that earns well can keep paying its claims.

### Data and method

**Source:** the daily closing prices of BP in London and of the FTSE 100 from 2010 to 2025, the prices and dividends of BP's depositary shares in New York, the prices of PG&E and the S&P 500 from 2018 to 2020, and the annual statements of BP for 2005 to 2015 and of PG&E for 2016 to 2020, all from FinancialModelingPrep. The time of the explosion is from the [US Coast Guard's report of investigation](https://www.bsee.gov/sites/bsee.gov/files/reports/safety/2-deepwaterhorizon-roi-uscg-volume-i-20110707-redacted-final.pdf){:target="_blank"}. BP's own figures come from its filings with the SEC: the [claims fund and dividend of 16 June 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163810000743/bp201006166k3.htm){:target="_blank"}, the [results of 27 July 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163810000876/bp201007276k.htm){:target="_blank"} (the charge of $32.2 billion, the asset sales and the number of shares) and the [change of chief executive](https://www.sec.gov/Archives/edgar/data/313807/000119163810000877/bp201007276k2.htm){:target="_blank"}, the [results for 2010](https://www.sec.gov/Archives/edgar/data/313807/000119163811000100/bp201102016k5.htm){:target="_blank"} (the charge of $40.9 billion and the dividend of 7 cents), the [criminal settlement of 15 November 2012](https://www.sec.gov/Archives/edgar/data/313807/000119163812001476/bp201211156k2.htm){:target="_blank"}, the [ruling of 4 September 2014](https://www.sec.gov/Archives/edgar/data/313807/000119163814001222/bp201409046k.htm){:target="_blank"}, the [settlement of 2 July 2015](https://www.sec.gov/Archives/edgar/data/313807/000119163815000881/bp201507026k.htm){:target="_blank"} and the [results for 2015](https://www.sec.gov/Archives/edgar/data/313807/000119163816001624/bp201602026k2.htm){:target="_blank"} (the charges of $55.5 billion since 2010). PG&E's dividend stop is from its [filing of 20 December 2017](https://www.sec.gov/Archives/edgar/data/1004980/000119312517375028/d505221d8k.htm){:target="_blank"}, the plan to file for bankruptcy from its [filing of 14 January 2019](https://www.sec.gov/Archives/edgar/data/1004980/000095015719000032/form8k.htm){:target="_blank"}, the cause and toll of the Camp Fire from its [report for the first quarter of 2020](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000026/pcg-20200331.htm){:target="_blank"}, and the exit from bankruptcy, the trust and the new shares from its [report for the second quarter of 2020](https://www.sec.gov/Archives/edgar/data/1004980/000100498020000048/pcg-20200630.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for later splits and leave dividends out. BP reports in US dollars, its shares trade in London in pence, and each depositary share in New York stands for six ordinary shares. Both companies report per calendar year.

**What I did to it:** each pair of lines is set to 100 on the last close before the event, which is 20 April 2010 for BP and 7 November 2018 for PG&E. The ratio to the index is the rebased line of the company divided by the rebased index, times 100. BP's market value is the close of its depositary shares times the weighted number of shares of 2010 in the statements, in depositary shares: it went from $189 billion on 20 April to $85 billion on 25 June 2010, the lowest close in New York. The dividend per ordinary share is the dividend per depositary share divided by six.

**Limits:** the spill charges are not a line of their own in these statements, so the $40.9 billion and $55.5 billion are BP's own figures. The price lines leave out dividends, which BP cut and the FTSE 100 companies kept paying, so up to 2015 BP's shareholders did somewhat worse than the gap in the charts. Over the longer period to 2025 dividends count for much more, and the price lines don't show the total return. The reasons I give for the moves of the share price are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** National Commission on the BP Deepwater Horizon Oil Spill and Offshore Drilling, "[Deep Water: The Gulf Oil Disaster and the Future of Offshore Drilling](https://www.govinfo.gov/app/details/GPO-OILCOMMISSION){:target="_blank"}" (report to the President, January 2011). United States Coast Guard, "[Report of Investigation into the Circumstances Surrounding the Explosion, Fire, Sinking and Loss of Eleven Crew Members Aboard the Mobile Offshore Drilling Unit Deepwater Horizon](https://www.bsee.gov/sites/bsee.gov/files/reports/safety/2-deepwaterhorizon-roi-uscg-volume-i-20110707-redacted-final.pdf){:target="_blank"}" (volume I, 2011). BP, "[BP to settle federal, state and local Deepwater Horizon claims for up to $18.7 billion](https://www.sec.gov/Archives/edgar/data/313807/000119163815000881/bp201507026k.htm){:target="_blank"}" (2 July 2015), with the parts of the settlement and their payment periods.

{% include ft-charts-script.html %}
