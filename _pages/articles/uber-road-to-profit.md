---
title: "Uber's Road to Profit: Fourteen Years to an Operating Profit"
seo_title: "Uber's Road to Profit: Losses, Free Cash Flow and the First Profit"
date: 2032-12-28 15:00:00 +0100
last_modified_at: 2033-08-23
permalink: /articles/uber-road-to-profit
excerpt: "Uber lost about $29 billion on its operations between 2016 and 2022 and told investors at its 2019 listing that it might never make a profit. In 2023 it made its first operating profit, and by 2025 it kept about 11 cents of every dollar of revenue."
description: "Uber from its 2019 listing to its first operating profit in 2023: the pandemic, the cost cuts, free cash flow, net income swung by stakes and tax, and DoorDash in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For years Uber paid part of the cost of every ride to win a city before a rival did. When it listed on the stock market, the question investors asked was whether those rides would ever pay for themselves."
cover:
  image: /assets/images/articles/uber-road-to-profit/cover.jpg
  alt: "A smartphone held by a magnetic mount on the air vent of a car's dashboard, seen from the side, with the steering wheel out of focus on the left."
  credit: "Smartphone mounted on car dashboard, Shixart1985, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Smartphone_mounted_on_car_dashboard_during_a_drive_in_a_modern_vehicle_with_a_focus_on_navigation_use.jpg"
  position: "50% 50%"
  creator: "Shixart1985"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

When Uber sold its shares to the public in May 2019, its prospectus said it plainly: "We have incurred significant losses since inception, including in the United States and other major markets." A few lines further on, it added that its costs would rise sharply and that it "may not achieve profitability".[^s1] Ten years after it was founded in San Francisco, Uber ran rides and meal deliveries in hundreds of cities, and it had never made money from them. Riders and drivers were often offered incentives to use the app, because the company that had the most of both in a city tended to win that city.

So how did a business that lost billions every year end up making a profit? Mostly by growing while holding its costs back. Uber only began to do that in earnest after the pandemic had emptied its cars and, in 2022, its chief executive told staff to judge the business on cash. Its first operating profit came in the spring of 2023, fourteen years after its founding. A platform that matches riders with drivers has large fixed costs for its technology and its offices, so once its volume grows faster than those costs, a loss can turn into a profit quite quickly. The figures are Uber's yearly and quarterly accounts from 2016 to 2025 and its share price from the listing to the end of 2025.

## Billions Lost Every Year Before the Listing

In its first years Uber spent heavily to grow. It fought price wars with Didi in China, Grab in Southeast Asia and Yandex in Russia, and then sold those businesses to its rivals in return for stakes in those rivals. In 2017 a string of scandals over its culture and its conduct led its founder, Travis Kalanick, to resign, and in August of that year Dara Khosrowshahi, who had run the travel site Expedia, took over. Operating income, also called operating profit, is what is left of revenue after the costs of running the business. It was negative every year:

{% capture code_operating %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# billions of dollars per calendar year
operating_income = toolkit.get_income_statement().loc["Operating Income"].astype(float) / 1e9
to_2023 = operating_income.loc[:"2023"]
```
{% endcapture %}
{% include ft-chart.html id="ubp-operating" src="/assets/data/article-charts.json" label="Operating income of Uber in billions of US dollars, 2016 to 2023 and 2016 to 2025" code=code_operating mcp="What was the operating income of Uber Technologies (UBER) in each year from 2016 to 2025, from FinancialModelingPrep?" %}

**From 2016 to 2022 Uber lost about $29 billion on its operations.** The worst year was 2019, with a loss of more than $8 billion, but more than half of that was share-based pay: staff had been paid in share awards that would only become theirs once the company listed, so the listing released them all at once. Even without that charge, Uber lost about a third of every dollar it took in that year. Investors paid $45 a share anyway, which valued the company at about $75 billion. They were betting that a business that big would one day earn its costs back.

## The Pandemic Swapped Rides for Meals

Then in March 2020 cities went into lockdown and people stopped going anywhere. Uber cut about 6,700 jobs that May, gave away its electric bike business to Lime and later sold its self-driving unit to Aurora, keeping a stake in it.[^atg] People who stayed at home ordered dinner instead, and Uber Eats, which Uber renamed Delivery, grew fast enough that Uber agreed to buy the delivery company Postmates for $2.65 billion in shares that July:

{% capture code_segments %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2023-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue per business in billions of dollars; 2019 uses the old names Rides and Eats
segments = toolkit.get_revenue_product_segmentation().astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ubp-segments" src="/assets/data/article-charts.json" label="Revenue of Uber by business in billions of US dollars, 2019 to 2023" code=code_segments mcp="What was the revenue of Uber Technologies (UBER) by business (Mobility, Delivery, Freight) in each year from 2019 to 2023, from FinancialModelingPrep?" %}

**Revenue from rides fell by more than 40% in 2020, while delivery grew by more than half.** In 2021 delivery even brought in more than rides. That helped the whole company, because a meal order and a ride use the same app, the same payment system and the same pool of drivers, so the pandemic kept the fixed costs working while the rides were gone. When travel came back, Uber had two large businesses on one platform instead of one.

Revenue nearly doubled in 2022, but not all of that was new business. From March 2022 Uber changed how it ran its rides in the United Kingdom, after rulings in British courts on how its business there worked, and booked the full fare there as its revenue with the driver's pay as a cost. That added close to $4 billion of revenue for the year without a single extra ride.[^q422]

## The First Operating Profit Came in the Spring of 2023

The market turned against loss-making technology companies early in 2022, as interest rates went up. In May 2022, after a quarter in which Uber's bottom line showed a loss of almost $6 billion, Khosrowshahi wrote to his staff that the company would treat hiring as "a privilege" and pull back its least efficient spending on marketing and incentives. From then on it would judge itself on free cash flow, the cash the business actually brings in, instead of the adjusted profit figure it had used until then.[^memo] Over the following year the losses narrowed:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2023-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

# billions of dollars per calendar quarter
operating_income = toolkit.get_income_statement().loc["Operating Income"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ubp-quarters" src="/assets/data/article-charts.json" label="Operating income of Uber in billions of US dollars, by quarter, 2019 to 2023" code=code_quarters mcp="What was the quarterly operating income of Uber Technologies (UBER) from 2019 to 2023, from FinancialModelingPrep?" %}

**In the second quarter of 2023 Uber made an operating profit of about $0.3 billion, the first in its history.**[^q223] It stayed in profit for the rest of the year, and in December 2023 the company joined the S&P 500. What changed was mostly the costs: revenue kept growing by close to a fifth a year, while the spending on marketing, technology and offices grew far more slowly, so more of every extra dollar stayed with Uber.

## Net Income Swung With Stakes and Taxes

Operating income is the measure to follow for Uber, because its net income, the bottom line, moved for reasons that had little to do with rides and meals. The stakes Uber had taken in Didi, Grab, Aurora and others were valued at their market price, so when technology shares fell in 2022 those stakes lost billions in the accounts. Later, Uber's past losses came back as a tax benefit:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# billions of dollars per calendar year; net income attributable to Uber
net_income = toolkit.get_income_statement().loc["Net Income before Deductions"].astype(float) / 1e9
free_cash_flow = toolkit.get_cash_flow_statement().loc["Free Cash Flow"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ubp-cash" src="/assets/data/article-charts.json" label="Net income and free cash flow of Uber in billions of US dollars, 2016 to 2025" code=code_cash mcp="What were the net income and the free cash flow of Uber Technologies (UBER) in each year from 2016 to 2025, from FinancialModelingPrep?" %}

**Free cash flow turned positive in 2022, a year before the operating profit, even though the net loss that year was still about $9 billion.** Most of that loss came from the fall in value of the stakes.[^q422] Cash came first because share-based pay, close to $2 billion a year, counts as a cost in the accounts but is not paid out in cash.

In 2024 net income jumped to almost $10 billion, but about $6 billion of that was a one-off tax benefit: once Uber was clearly profitable, it could count on using its old losses to lower its future tax bills, and it booked the whole value at once.[^q424] In February 2024 it announced its first share buyback, of up to $7 billion.[^buy]

In 2025 Uber made an operating profit of about 11 cents on every dollar of revenue. Its free cash flow was close to $10 billion that year, and it spent about two thirds of that on buying back its own shares.

## The Shares Waited for the Profit

Uber's shares closed their first day below the $45 listing price and, as I described in [the story of Facebook's 2012 IPO](/articles/facebook-ipo-2012), they spent most of the next four years there. At the low of the pandemic, in March 2020, they were worth about a third of the listing price:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-05-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["UBER", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Uber set to 100 at its $45 listing price, the S&P 500 at its close of 9 May 2019
rebased = pd.DataFrame({
    "Uber": close["UBER"].loc["2019-05-10":] / 45 * 100,
    "S&P 500": close["Benchmark"].loc["2019-05-09":] / close.loc["2019-05-09", "Benchmark"] * 100,
})
to_2023 = rebased.loc[:"2023-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="ubp-price" src="/assets/data/article-charts.json" label="Share price of Uber against the S&P 500, listing price of $45 = 100, 2019 to 2023 and 2019 to 2025" code=code_price mcp="What were the closing prices of Uber Technologies (UBER) on 10 May 2019, 18 March 2020, 1 November 2023 and 31 December 2025, and of the S&P 500 (^GSPC) on 9 May 2019 and 31 December 2025, from FinancialModelingPrep?" %}

**From November 2023, with Uber's first profitable quarters behind it, the shares did not close below $45 again.** On 31 December 2025 a share closed at about $82, roughly 80% above the listing price. Over the same years the S&P 500 had more than doubled, so a patient investor in Uber still did worse than one in the index. My reading is that the price of 2019 already assumed the profit would come, and the shares only moved ahead once it did. The data shows the timing, though, not the cause.

## Then and Now: DoorDash Took Until 2025

DoorDash, the largest food delivery company in the United States and Uber Eats' main rival there, listed on the New York Stock Exchange in December 2020, in the middle of the pandemic boom in home delivery. Like Uber, it brought in cash well before it made an operating profit, for the same reason: a large part of its costs was share-based pay. Its operating loss was largest in 2022 and shrank every year after that:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DASH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# billions of dollars per calendar year
operating_income = toolkit.get_income_statement().loc["Operating Income"].astype(float) / 1e9
free_cash_flow = toolkit.get_cash_flow_statement().loc["Free Cash Flow"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="ubp-then-now" src="/assets/data/article-charts.json" label="Operating income and free cash flow of DoorDash in billions of US dollars, 2019 to 2025" code=code_then_now mcp="What were the operating income and the free cash flow of DoorDash (DASH) in each year from 2019 to 2025, from FinancialModelingPrep?" %}

**DoorDash made its first full year of operating profit in 2025, about $0.7 billion on $14 billion of revenue.** That is about 5 cents of every dollar, close to where Uber was in its second profitable year. Its free cash flow had been positive every year since its listing, and it was above $2 billion in 2025.

DoorDash got there two years after Uber, from a smaller base. For platforms like these, the number I would follow next to the loss is how fast costs grow compared with revenue. As long as revenue grows faster, each year brings the business closer to covering its fixed costs, and after that point a large part of every extra dollar of revenue is profit.

[^s1]: [Uber Technologies, Prospectus (Form 424B4), 9 May 2019](https://www.sec.gov/Archives/edgar/data/1543151/000119312519144716/d647752d424b4.htm){:target="_blank"}
[^atg]: [Uber Technologies, "Aurora is acquiring Uber's self-driving unit, Advanced Technologies Group", 7 December 2020](https://investor.uber.com/news-events/news/press-release-details/2020/Aurora-is-acquiring-Ubers-self-driving-unit-Advanced-Technologies-Group-accelerating-development-of-the-Aurora-Driver/default.aspx){:target="_blank"}
[^q422]: [Uber Technologies, "Uber Announces Results for Fourth Quarter and Full Year 2022", 8 February 2023](https://www.sec.gov/Archives/edgar/data/1543151/000154315123000004/uberq422earningspressrelea.htm){:target="_blank"}
[^memo]: [CNBC, "Uber to cut down on costs, treat hiring as a 'privilege,' CEO says in email", 9 May 2022](https://www.cnbc.com/2022/05/09/uber-to-cut-down-on-costs-treat-hiring-as-a-privilege-ceo-email.html){:target="_blank"}
[^q223]: [Uber Technologies, "Uber Announces Results for Second Quarter 2023", 1 August 2023](https://www.sec.gov/Archives/edgar/data/1543151/000154315123000021/uberq223earningspressrelea.htm){:target="_blank"}
[^q424]: [Uber Technologies, "Uber Announces Results for Fourth Quarter and Full Year 2024", 5 February 2025](https://www.sec.gov/Archives/edgar/data/1543151/000154315125000004/uberq424earningspressrelea.htm){:target="_blank"}
[^buy]: [Uber Technologies, "Uber Announces Inaugural $7 Billion Share Repurchase Authorization", 14 February 2024](https://investor.uber.com/news-events/news/press-release-details/2024/Uber-Announces-Inaugural-7-Billion-Share-Repurchase-Authorization/default.aspx){:target="_blank"}

### Data and method

**Source:** Uber Technologies' (UBER) yearly accounts for 2016 to 2025, its quarterly accounts for 2019 to 2023 and its revenue by business for 2019 to 2023 are from FinancialModelingPrep, as are its daily closing prices from 10 May 2019 to 31 December 2025, with the S&P 500 (^GSPC), and DoorDash's (DASH) yearly accounts for 2019 to 2025. The quote from the prospectus, the sale of the self-driving unit, the change in the United Kingdom, the email of May 2022, the first operating profit, the tax benefit and the buyback follow the filings and reports above.

**How the series is built:** Uber and DoorDash report by calendar year. Operating income is revenue minus the costs of running the business, before interest, tax and gains or losses on stakes in other companies. Net income is the income attributable to Uber. Free cash flow is cash from operations minus capital spending. Uber renamed its Rides and Eats businesses Mobility and Delivery in 2020. Prices are adjusted for splits and without dividends; Uber paid none.

**What I did to it:** Uber's operating income was -$8.60 billion in 2019, -$4.86 billion in 2020, -$1.83 billion in 2022, $1.11 billion in 2023 and $5.57 billion in 2025, and the losses of 2016 to 2022 add up to $29.3 billion; share-based pay was $4.60 billion in 2019. Revenue was $13.0 billion in 2019, $11.1 billion in 2020, $31.9 billion in 2022 and $52.0 billion in 2025, for an operating margin of 3.0% in 2023 and 10.7% in 2025. Rides brought in $10.74 billion in 2019 and Mobility $6.09 billion in 2020 (-43%); Eats brought in $2.51 billion in 2019 and Delivery $3.90 billion in 2020 (+55%) and $8.36 billion in 2021, against $6.95 billion for Mobility. The first quarterly operating profit was $0.33 billion in the second quarter of 2023. Net income was -$9.14 billion in 2022, $1.89 billion in 2023, $9.86 billion in 2024 (with a $6.4 billion tax benefit) and $10.05 billion in 2025 (with a $5.0 billion tax benefit). Free cash flow was $0.39 billion in 2022, $3.36 billion in 2023 and $9.76 billion in 2025, and Uber bought back $6.52 billion of shares in 2025. Uber is set to 100 at its $45 listing price and the S&P 500 at its close of 9 May 2019 (2,870.72): Uber closed its first day at $41.57, reached its low of $14.82 on 18 March 2020 (32.9), last closed below $45 on 1 November 2023, and ended 2025 at $81.71 (181.6), the S&P 500 at 238.5; it closed below $45 on 74.9% of trading days to the end of 2023. DoorDash's operating income was -$1.12 billion in 2022, -$0.04 billion in 2024 and $0.72 billion in 2025, on revenue of $13.7 billion (5.3%), and its free cash flow $2.17 billion in 2025. The long price tab shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, and Uber's own adjusted figures differ. The valuation of about $75 billion at the listing is the figure reported at the time and depends on the share count used. Revenue from 2022 is not comparable with earlier years for the United Kingdom, where the full fare is booked as revenue. A share price moves with the market and with interest rates as much as with the company, so the price chart shows the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Uber Technologies' [Annual report on Form 10-K for 2022](https://www.sec.gov/Archives/edgar/data/1543151/000154315123000010/uber-20221231.htm){:target="_blank"}, on the change in the United Kingdom and the losses on its stakes, and its [prospectus of May 2019](https://www.sec.gov/Archives/edgar/data/1543151/000119312519144716/d647752d424b4.htm){:target="_blank"}, with the risk factors and the losses of its early years.

{% include ft-charts-script.html %}
