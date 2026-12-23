---
title: "Nvidia's 2018 Crypto Crash: The Shares Halved in 12 Weeks"
date: 2028-08-15 15:00:00 +0200
last_modified_at: 2027-10-19
permalink: /articles/nvidia-crypto-crash-2018
excerpt: "In 2018 cryptocurrency miners stopped buying graphics cards, and Nvidia's shares lost more than half their value while its profit was still at a record."
description: "Nvidia's 2018 crypto crash in numbers: the shares fell 56% in 12 weeks and revenue fell 31% in one quarter, months after the price of ether had collapsed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2017 and early 2018 gamers could hardly find a graphics card at a normal price, because cryptocurrency miners were buying them too. Nvidia, the company behind the chips, had never earned more."
cover:
  image: /assets/images/articles/nvidia-crypto-crash-2018/cover.jpg
  alt: "Two bare graphics chips next to each other on a black background, with their circuits visible in blue, green, orange and purple."
  credit: "The chips of the GeForce GTX 1070 (left) and GTX 1060 (right), photo by Fritzchens Fritz, July 2017, CC0, slightly cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:GTX1070(GP104)_vs_GTX1060(GP106)_(36230799276).jpg"
  position: "50% 50%"
  creator: "Fritzchens Fritz"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 2017 the price of ether, the coin of the Ethereum network, rose so fast that people started to set up computers just to earn more of it. Those computers ran on graphics cards, the same cards gamers buy to play on a PC, and soon a gamer couldn't find one for a normal price. Most of those cards were built around chips from Nvidia, an American company that designs the chips and sells them to card makers, which in turn sell to shops. For Nvidia it was the best time it had ever had, and its shares followed.

Then, on 16 November 2018, the shares lost almost a fifth of their value in one day. The evening before, Nvidia had said that its revenue in the quarter that had just started would be far below what analysts were counting on, and it blamed a pile of unsold cards in the shops.[^cnbc] How did a company whose profit over the past year had never been higher lose more than half of its market value in a few months, and why did nobody see it coming? I use Nvidia's quarterly statements from 2017 to January 2026, its share price and the price of ether to follow it.

## Gamers Were Not the Only Ones Buying

Mining means that computers compete to solve a calculation, and the winner is paid in new coins. Graphics cards happened to be very good at the calculation for ether, so every miner wanted as many of them as possible. Nvidia's revenue and profit per quarter, through the boom and after it:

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

**After the miners stopped buying, almost a third of Nvidia's revenue disappeared in one quarter.** Most of the loss was in gaming, and Nvidia also wrote off a part of its own stock of chips, so profit fell by more than half.

Investors had been told about crypto, but only about a small part of it. Nvidia sold special cards for miners and reported those separately, and when these had almost stopped selling by the summer of 2018, it left crypto out of its forecasts altogether. Miners had also bought ordinary gaming cards in shops, though, and those sales were simply counted as gaming. When an analyst asked in August how large that part was, Jensen Huang, Nvidia's co-founder and chief executive, answered that it was hard to tell whether somebody had bought a card to play or to mine.[^aug] The Securities and Exchange Commission, the American regulator, came back to this in 2022. It found that Nvidia should have told investors in 2017 that mining was a significant part of its growth in gaming, and Nvidia paid a fine of $5.5 million without admitting or denying the finding.[^sec]

## Ether Fell Long Before the Shares Did

The price of the coin itself was public, and it said something about how much mining paid. Ether and Nvidia's shares in 2018, both starting at 100:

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

**By the middle of August the coin had lost about four-fifths of its value, and Nvidia's shares were still going up.** Ether peaked in the middle of January, and Nvidia's shares only turned at the start of October.

That looks hard to miss, but I think it's far easier to see afterwards. In August Nvidia told investors that it wasn't worried about the number of cards in the shops, as the start of the school year was still to come.[^aug] What went wrong is that shops lowered their prices more slowly than Nvidia had expected, and gamers waited for them to come down. In November Huang called it a setback and said he wished they had seen it earlier.[^nov]

## The Cards Were Sold, but Nobody Had Bought Them

Nvidia counts a chip as revenue once it leaves for a card maker, which can be months before a gamer takes the card home. So the cards in the shops had already been booked as sales, while they were still sitting on a shelf. To clear those shelves, Nvidia decided in November to stop shipping its mid-range cards for a whole quarter. Its own stock of chips over the same months:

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

**Within a year Nvidia's own stock had gone from enough for about two months of sales to enough for about five.** A good part of that was planned, as Nvidia was building up stock of its new Turing chips. The cards in the shops aren't in these figures at all, so the balance sheet only shows a piece of the problem.

Nvidia explained the rest in February 2019. It estimated what a normal quarter of gaming sales looked like, and by that measure it had sold too much in the two quarters before the warning and too little in the two after it.[^feb] It is only Nvidia's own estimate, as nobody outside the company can count how many cards went to miners. The stock was back to a normal level by early 2020. In January 2026, at the end of Nvidia's latest fiscal year, it was enough for about 110 days, after a peak in early 2023 when another boom in graphics cards had ended.

## The Price Fell Before the Profit Did

The end of 2018 was a bad time for the whole stock market, so not all of this is about crypto. Nvidia's shares next to the S&P 500, the index of the large American companies, from the start of October:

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

**Investors were soon paying less than half as much for each dollar of Nvidia's profit, while that profit had not gone down yet.** The S&P 500 lost a fifth by Christmas Eve, and Nvidia had already lost nearly a third before its warning came out. The worst days for the shares after that came from news about the company itself: the day of the warning, and a day in late January 2019 when it lowered its forecast again, this time pointing to weaker demand in China and disappointing sales of its new, expensive cards.[^update]

The profit followed the price a year later: over four quarters it had halved. Anyone who thought the shares were cheap at the end of 2018 was looking at a profit that still included the miners. The shares only got back to their level of October 2018 in February 2020, more than sixteen months later. By December 2025 they were about 26 times as high, which has everything to do with data centres and AI, as I describe in my article on [Nvidia's revenue and profit since 2023](/articles/nvidia-ai-boom-2023).

## Then and Now: Enphase's Customers Stopped Buying

Enphase, also an American company, makes the small devices that turn the power of a solar panel into power for a house. It sells them to distributors and installers, so it can also book revenue long before a product is on a roof. In 2023 those distributors had bought far more than they could sell:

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

**Full warehouses explain only a small part of the fall in Enphase's revenue, and the rest was demand that had really gone.** For a while, like Nvidia, Enphase shipped less than its customers were selling, so that they could clear their stock.[^enph] California had started to pay households much less for the solar power they deliver to the grid, and high interest rates made the panels expensive to finance. At the end of 2025 its revenue was still less than half of its peak and its shares were about 90% below their highest price, while Nvidia's revenue was close to its old peak again within two years.

Both companies pointed to unsold products at their customers, and in both cases that was true. My reading is that the demand underneath made the difference, as Nvidia's gamers kept buying once the miners had left. For a company that sells through shops or distributors I would therefore look at its sales to the end customer, when it reports them, and otherwise at inventory and unpaid invoices that grow faster than revenue. Nvidia's own accounts showed that in the summer of 2018, three months before the warning, although a new product was a perfectly normal explanation for it as well.

[^cnbc]: [CNBC on Nvidia's results and forecast, 15 November 2018](https://www.cnbc.com/2018/11/15/nvidia-earnings-q3-2019.html){:target="_blank"}
[^aug]: [Nvidia, earnings call of 16 August 2018](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-Aug-16-NVDA.txt){:target="_blank"}
[^sec]: [Securities and Exchange Commission, charges against Nvidia, 6 May 2022](https://www.sec.gov/news/press-release/2022-79){:target="_blank"}
[^nov]: [Nvidia, earnings call of 15 November 2018](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-Nov-15-NVDA.txt){:target="_blank"}
[^feb]: [Nvidia, earnings call of 14 February 2019](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2019-Feb-14-NVDA.txt){:target="_blank"}
[^update]: [Nvidia, update of its forecast, 28 January 2019](https://nvidianews.nvidia.com/news/nvidia-updates-financial-guidance-for-fourth-quarter-of-fiscal-year-2019){:target="_blank"}
[^enph]: [Enphase Energy, earnings call of February 2024](https://finance.yahoo.com/news/enphase-energy-inc-nasdaq-enph-155052227.html){:target="_blank"}

### Data and method

**Source:** the quarterly statements of Nvidia and Enphase and the daily prices of their shares, the S&P 500 and ether, from FinancialModelingPrep. The forecasts, the comments of Nvidia's management and the regulator's findings are from the sources in the notes, and gaming revenue, the sales of crypto products and the write-offs are from the comments of Nvidia's chief financial officer on the quarters to [July 2018](https://www.sec.gov/Archives/edgar/data/1045810/000104581018000113/q2fy19cfocommentary.htm){:target="_blank"}, [October 2018](https://www.sec.gov/Archives/edgar/data/1045810/000104581018000148/q3fy19cfocommentary.htm){:target="_blank"} and [January 2019](https://www.sec.gov/Archives/edgar/data/1045810/000104581019000007/q4fy19cfocommentary.htm){:target="_blank"}. The $289 million of crypto products is from the [earnings call of May 2018](https://huggingface.co/spaces/awinml/2-qa-earnings-sentencewise/raw/main/Transcripts/NVDA/2018-May-10-NVDA.txt){:target="_blank"}.

**How the series is built:** Nvidia's fiscal year ends on the last Sunday of January, and its quarters end in April, July, October and January. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** prices are set to 100 on a start date and shown per week, or per month in the long tab. The price-to-earnings ratio is the market value with diluted shares, divided by the net income of the last four quarters that had ended. Days of inventory uses the average of the inventory at the start and the end of a quarter. The part of Enphase's fall that came from full warehouses is the planned $130 million divided by the $463 million that quarterly revenue went down.

**Limits:** nobody knows exactly how many gaming cards went to miners. The normal level of $1.4 billion is Nvidia's own estimate, and as it is an average of four quarters, the part that was sold too early and the shortfall that followed cancel out by definition. The price of ether is only a rough measure of what mining paid.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit), [days of inventory docs](/projects/financetoolkit/docs/ratios/days-of-inventory-outstanding-dio)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Hau Lee, V. Padmanabhan and Seungjin Whang, "[Information Distortion in a Supply Chain: The Bullwhip Effect](https://www.gsb.stanford.edu/faculty-research/publications/information-distortion-supply-chain-bullwhip-effect){:target="_blank"}" (Management Science, 1997), on why orders swing more than the sales to the end customer. The law firm Goodwin, "[SEC Enforcement Broadens Its Crypto Focus](https://www.goodwinlaw.com/en/insights/publications/2022/05/05_10-sec-enforcement-broadens){:target="_blank"}" (May 2022), on what Nvidia knew about the share of miners and what it should have told investors.

{% include ft-charts-script.html %}
