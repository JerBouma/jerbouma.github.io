---
title: "Nvidia's 2018 Crypto Crash: The Shares Halved in 12 Weeks"
date: 2027-10-19 15:00:00 +0200
last_modified_at: 2027-10-19
permalink: /articles/nvidia-crypto-crash-2018
excerpt: "Nvidia's shares lost 56% between 1 October and 24 December 2018, while its profit over the last four quarters was the highest it had ever been. The price of ether had peaked more than eight months earlier."
description: "Nvidia's 2018 crypto crash in numbers: the shares fell 56% in 12 weeks and revenue fell 31% in one quarter, months after the price of ether had collapsed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Crypto miners bought graphics cards that were made for gamers, and Nvidia didn't tell investors how many. When they stopped, the company had to wait until the shops had sold what was left."
key_points:
  - "Nvidia's shares fell 56% from 1 October to 24 December 2018, against 20% for the S&P 500, and were back at their old level on 14 February 2020."
  - "Revenue went from $3.18 billion to $2.21 billion in one quarter. Gaming revenue fell 46%, as Nvidia stopped shipping cards that shops still had plenty of."
  - "Nvidia put its normal gaming revenue at about $1.4 billion per quarter, after two quarters near $1.8 billion. That is its own estimate, and nobody outside the company can check how many cards went to miners."
cover:
  image: /assets/images/articles/nvidia-crypto-crash-2018/cover.jpg
  alt: "Two bare graphics chips next to each other on a black background, with their circuits visible in blue, green, orange and purple."
  credit: "The chips of the GeForce GTX 1070 (left) and GTX 1060 (right), photo by Fritzchens Fritz, July 2017, CC0, slightly cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:GTX1070(GP104)_vs_GTX1060(GP106)_(36230799276).jpg"
  position: "50% 50%"
  creator: "Fritzchens Fritz"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 16 November 2018 Nvidia's shares fell 19% in one day. The evening before, the company had said it expected $2.70 billion of revenue in the quarter that had just started, where analysts had counted on $3.40 billion. The reason it gave was a pile of unsold graphics cards, left over from the time that people used them to mine cryptocurrency.

How can a company that had just reported a profit of $1.2 billion lose half of its market value? The shares fell 56% between 1 October and 24 December 2018, and in those twelve weeks the reported profit didn't go down at all. Investors paid far less for each dollar of it, because a part of the sales behind that profit wasn't going to come back. I use Nvidia's quarterly statements from 2017 to January 2026, its share price and the price of ether.

## Almost a Third of Revenue Was Gone in One Quarter

Mining means that computers compete to solve a calculation, and the winner is paid in new coins. For ether, the coin of the Ethereum network, graphics cards were very good at this. In 2017 and early 2018 miners bought so many of them that gamers couldn't find one for a normal price. You can see the end of that in the quarter to January 2019:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")

# 2018Q4 is Nvidia's quarter to 27 January 2019
income = toolkit.get_income_statement().T
revenue = (income["Revenue"] / 1e9).loc["2017Q1":"2019Q4"]
net_income = (income["Net Income"] / 1e9).loc["2017Q1":"2019Q4"]
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2017Q1":"2019Q4"]

change = revenue.loc["2018Q4"] / revenue.loc["2018Q3"] - 1
```
{% endcapture %}
{% include ft-chart.html id="n18-revenue" src="/assets/data/article-charts.json" label="Nvidia's revenue, net income and gross margin per quarter, April 2017 to January 2020" code=code_revenue mcp="What were the revenue, gross profit and net income of Nvidia (NVDA) in each quarter from 2017 to January 2020?" %}

**Revenue went from $3.18 billion to $2.21 billion, a fall of 31% in three months.** Net income fell by more than half. The gross margin went down as well, partly because Nvidia wrote off about $128 million of its own inventory.

More than 80% of the fall in revenue came from gaming, which went down 46% to $954 million.

Nvidia had given investors a number for crypto, but a small one. It sold special cards for miners, and these brought in $289 million in the quarter to April 2018 and only $18 million in the quarter after that. Nvidia then left crypto out of its forecasts completely. If that had been all of it, the problem would have been over by the summer.

Miners had also bought normal gaming cards in shops, though, and those sales were counted as gaming. In August 2018 an analyst asked how much that was. Jensen Huang, the chief executive, answered that it was hard to say whether somebody had bought a card for gaming or for mining. The Securities and Exchange Commission, the American regulator, came back to this in 2022. It found that Nvidia should have told investors in two quarterly reports of 2017 that mining was a significant part of the growth in gaming. Nvidia paid $5.5 million without admitting or denying it.

## Ether Fell Long Before the Shares Did

There was a public number that said something about how attractive mining was. Both prices start at 100 on 2 January 2018:

{% capture code_ether %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# ether also trades in the weekend, so it gets its own object
shares = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-02", end_date="2018-12-31", enforce_source="FinancialModelingPrep")
coin = Toolkit(["ETHUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2018-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

nvidia = shares.get_historical_data()["Close"]["NVDA"]
ether = coin.get_historical_data()["Close"].squeeze()
nvidia.index, ether.index = nvidia.index.astype(str), ether.index.astype(str)

nvidia_index = nvidia / nvidia.loc["2018-01-02"] * 100
ether_index = ether / ether.loc["2018-01-02"] * 100

# the day of the highest close, and ether's loss from there to the results of 16 August
top_nvidia, top_ether = nvidia.idxmax(), ether.idxmax()
loss = ether.loc["2018-08-16"] / ether.max() - 1
```
{% endcapture %}
{% include ft-chart.html id="n18-ether" src="/assets/data/article-charts.json" label="The price of ether and Nvidia's share price in 2018, with 2 January 2018 set to 100" code=code_ether mcp="What were the closing prices of ether (ETHUSD) and Nvidia (NVDA) at the end of each week in 2018?" %}

Ether had its highest close on 13 January 2018. **By 16 August, when Nvidia said that it expected nothing more from crypto, the coin had lost 79%.** Nvidia's shares were 29% higher than at the start of the year on that same day, and they kept rising until 1 October.

That seems hard to miss, but I think it's easier to see afterwards. The company itself told investors in August that it wasn't concerned about the number of cards in shops, as the start of the school year was still to come. What went wrong is that shops lowered their prices more slowly than Nvidia had expected, and gamers waited. In November Huang called it a setback and said he wished they had seen it earlier.

## Nvidia Had Sold Its Cards Too Early

The cards had left Nvidia and were counted as revenue, while they were still on a shelf somewhere. To clear those shelves, Nvidia decided in November to stop shipping its mid-range cards for a quarter. Its own inventory went up at the same time:

{% capture code_inventory %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-01-31", quarterly=True, enforce_source="FinancialModelingPrep")

# billions of dollars at the end of each quarter
balance = toolkit.get_balance_sheet_statement().T
inventory = balance["Inventory"] / 1e9

# the change of inventory and unpaid invoices in the quarter to July 2018
early_sign = balance[["Inventory", "Accounts Receivable"]].loc["2018Q2"] / balance[["Inventory", "Accounts Receivable"]].loc["2018Q1"] - 1

# average inventory divided by the cost of sales, in days
days = toolkit.ratios.get_days_of_inventory_outstanding().T

first_period = days.loc["2017Q1":"2019Q4"]
whole_period = days.loc["2017Q1":"2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="n18-inventory" src="/assets/data/article-charts.json" label="Nvidia's inventory in billions of dollars and in days, April 2017 to January 2020, and in days to January 2026" code=code_inventory mcp="What were the days of inventory outstanding of Nvidia (NVDA) in each quarter from 2017 to January 2026?" %}

**In April 2018 Nvidia had enough inventory for 64 days of sales, and a year later for 148 days.** The amount doubled in nine months, from $0.80 billion to $1.58 billion. A good part of this was planned, as Nvidia was building up its new Turing chips. The cards at the shops aren't in these figures at all, so the balance sheet only shows a part of the problem.

In February 2019 Nvidia explained how large the rest was. It put normal gaming revenue at about $1.4 billion per quarter, the average of the four quarters to April 2019. In the first two of those it had sold $1.80 billion and $1.76 billion, which together is almost $0.8 billion too much. In the next two it sold that same amount too little. In effect, a part of the sales of one half year had been booked in the half year before it.

It took until the quarter to January 2020 before the days were back at 85. The third tab goes on to January 2026, when Nvidia had 110 days of inventory, worth $21.4 billion. The highest point of the whole period is January 2023 with 198 days, after another boom in graphics cards had ended.

## The Price Fell Before the Profit Did

The stock market as a whole also had a bad end of 2018, so not everything here is about crypto:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

prices = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = prices.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2018-10-01":] / close.loc["2018-10-01"] * 100
low = rebased.loc["2018-12-24"]

# the first day on which the shares were back at the close of 1 October 2018
nvidia = rebased["NVDA"].loc["2018-12-26":]
back = nvidia[nvidia >= 100].index[0]

# market value divided by the net income of the last four quarters
statements = Toolkit(["NVDA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2020-01-31", quarterly=True, enforce_source="FinancialModelingPrep")
profit = statements.get_income_statement().T["Net Income"].rolling(4).sum()
value = statements.models.get_enterprise_value_breakdown().T
price_to_earnings = (value["Market Capitalization"] / profit).loc["2017Q1":]

# the same ratio on 1 October and 24 December 2018, with the last quarter that had ended
shares = value["Market Capitalization"] / value["Share Price"]
at_top = close["NVDA"].loc["2018-10-01"] * shares.loc["2018Q2"] / profit.loc["2018Q2"]
at_low = close["NVDA"].loc["2018-12-24"] * shares.loc["2018Q3"] / profit.loc["2018Q3"]
```
{% endcapture %}
{% include ft-chart.html id="n18-price" src="/assets/data/article-charts.json" label="Nvidia's share price and the S&P 500 with 1 October 2018 set to 100, to February 2020 and to December 2025, and Nvidia's price-to-earnings ratio" code=code_price mcp="How did the share price of Nvidia (NVDA) compare with the S&P 500 (^GSPC) from 1 October 2018 to 28 February 2020?" %}

The S&P 500 fell 20% between 1 October and 24 December 2018. Nvidia had already lost 30% when the stock market closed on 15 November, a few hours before its forecast. The three worst days after that have a clear link to the company: 19% on 16 November, another 12% on the next trading day, and 14% on 28 January 2019, when it lowered its forecast again, to $2.20 billion. That second time it also pointed to weaker demand in China and to disappointing sales of its new, expensive cards.

**Nvidia's price-to-earnings ratio went from 42 to 17 in those twelve weeks, while the profit over four quarters went up 9%.** So the whole fall came from what investors were willing to pay, and the profit followed. One year later that profit had halved, from $4.7 billion to $2.4 billion, and the ratio was back above 50 without the shares reaching their old price. Anyone who thought the shares were cheap at 17 times earnings was looking at a profit that included the miners.

The shares were back at the level of 1 October 2018 on 14 February 2020, after more than sixteen months. The second tab runs to the end of 2025, when they were almost 26 times as high. That has everything to do with data centres and AI, which I describe in my article on [Nvidia's revenue and profit since 2023](/articles/nvidia-ai-boom-2023).

## Then and Now: Enphase's Sales Stayed at About Half

Enphase, an American company, makes the small devices that turn the power of a solar panel into power for your house. It sells them to distributors and installers, so it can also book revenue long before a product is on a roof. In 2023 those distributors had bought more than they could sell:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ENPH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

revenue = (toolkit.get_income_statement().T["Revenue"] / 1e6).loc["2022Q1":"2025Q4"]
fall = revenue.loc["2024Q1"] / revenue.loc["2023Q1"] - 1

# the share price from its highest close, against the S&P 500
prices = Toolkit(["ENPH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-01-03", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
close = prices.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)
rebased = close.loc["2022-12-02":] / close.loc["2022-12-02"] * 100
```
{% endcapture %}
{% include ft-chart.html id="n18-then-now" src="/assets/data/article-charts.json" label="Enphase's revenue in millions of dollars per quarter, 2022 to 2025, and its share price next to the S&P 500 with 2 December 2022 set to 100" code=code_then_now mcp="What was the revenue of Enphase Energy (ENPH) in each quarter from 2022 to 2025?" %}

Quarterly revenue went from $726 million at the start of 2023 to $263 million a year later. Enphase did what Nvidia had done and shipped less than its customers were selling. For that last quarter it planned a difference of about $130 million. **That explains less than a third of the fall, so most of it was demand that had really gone down.** California had started to pay households much less for the solar power they deliver to the grid, and high interest rates made the panels expensive to finance.

In the last quarter of 2025 revenue was $343 million, less than half of the peak. The shares closed that year 90% below their highest price, which was on 2 December 2022. Nvidia's revenue had come back to about 3% below its old peak less than two years after it.

Both companies pointed to unsold products at their customers, and in both cases that was true. My reading is that the demand underneath made the difference, as Nvidia's gamers kept buying after the miners had left. For a company that sells through shops or distributors I would therefore look at sales to the end customer, when it reports them, and otherwise at inventory and unpaid invoices that grow faster than revenue. In the quarter to July 2018 Nvidia's inventory rose 37% and its receivables 36%, while revenue fell 3%. That was three months before the warning, although a new product was a normal explanation for it as well.

### Data and method

**Source:** the statements and the prices of the shares, the S&P 500 and ether are from FinancialModelingPrep. The forecast and the reason for it are in Nvidia's [results of 15 November 2018](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2019){:target="_blank"}, and the estimate of analysts in [CNBC's report](https://www.cnbc.com/2018/11/15/nvidia-earnings-q3-2019.html){:target="_blank"}. The second warning is in the [update of 28 January 2019](https://nvidianews.nvidia.com/news/nvidia-updates-financial-guidance-for-fourth-quarter-of-fiscal-year-2019){:target="_blank"}. Gaming revenue, the $18 million of crypto products and the write-offs are in the comments of the chief financial officer on the quarters to [July 2018](https://www.sec.gov/Archives/edgar/data/1045810/000104581018000113/q2fy19cfocommentary.htm){:target="_blank"}, [October 2018](https://www.sec.gov/Archives/edgar/data/1045810/000104581018000148/q3fy19cfocommentary.htm){:target="_blank"} and [January 2019](https://www.sec.gov/Archives/edgar/data/1045810/000104581019000007/q4fy19cfocommentary.htm){:target="_blank"}. The $289 million, the normal level of gaming revenue and the answers of Jensen Huang are from the earnings calls of [May](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-May-10-NVDA.txt){:target="_blank"}, [August](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-Aug-16-NVDA.txt){:target="_blank"} and [November 2018](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-Nov-15-NVDA.txt){:target="_blank"} and [February 2019](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2019-Feb-14-NVDA.txt){:target="_blank"}. The fine is in the [announcement of the regulator](https://www.sec.gov/news/press-release/2022-79){:target="_blank"}, and the figures on Enphase's customers are in its [call of February 2024](https://finance.yahoo.com/news/enphase-energy-inc-nasdaq-enph-155052227.html){:target="_blank"}.

**How the series is built:** Nvidia's fiscal year ends on the last Sunday of January, and its quarters end in April, July, October and January. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** prices are set to 100 on a start date and shown per week, or per month in the long tab. The price-to-earnings ratio is the market value with diluted shares, divided by the net income of the last four quarters that had ended. Days of inventory uses the average of the inventory at the start and the end of a quarter. Enphase's share of the fall is the planned $130 million divided by the $463 million that quarterly revenue went down.

**Limits:** nobody knows exactly how many gaming cards went to miners. The normal level of $1.4 billion is Nvidia's own estimate, and as it is an average of four quarters, the part that was sold too early and the part that was sold too little cancel out by definition. The price of ether is only a rough measure of what mining paid.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [days of inventory docs](/projects/financetoolkit/docs/ratios/days-of-inventory-outstanding-dio)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Hau Lee, V. Padmanabhan and Seungjin Whang, "[Information Distortion in a Supply Chain: The Bullwhip Effect](https://www.gsb.stanford.edu/faculty-research/publications/information-distortion-supply-chain-bullwhip-effect){:target="_blank"}" (Management Science, 1997), on why orders swing more than the sales to the end customer. The law firm Goodwin, "[SEC Enforcement Broadens Its Crypto Focus](https://www.goodwinlaw.com/en/insights/publications/2022/05/05_10-sec-enforcement-broadens){:target="_blank"}" (May 2022), on what Nvidia knew about the share of miners and what it should have told investors.

{% include ft-charts-script.html %}
