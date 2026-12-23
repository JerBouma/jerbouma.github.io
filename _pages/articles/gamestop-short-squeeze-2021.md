---
title: "GameStop's 2021 Squeeze: It Sold Shares Into the Rally"
seo_title: "GameStop's 2021 Short Squeeze: Short Interest, Shares and Cash"
date: 2031-10-14 15:00:00 +0200
last_modified_at: 2032-06-08
permalink: /articles/gamestop-short-squeeze-2021
excerpt: "In January 2021 GameStop's shares rose to about 18 times their price at the end of 2020, while the shop chain itself kept shrinking. The company sold new shares at the high prices, paid off its bonds, and by January 2025 held almost $5 billion in cash."
description: "The GameStop short squeeze of January 2021: short interest above all its shares, the record close, the broker limits, the share sales of 2021 and 2024 and where it stood in 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Hedge funds had bet that a chain of video game shops in American malls would slowly fade away. In January 2021 a crowd of small investors bet the other way, and the shop chain found out what that was worth."
cover:
  image: /assets/images/articles/gamestop-short-squeeze-2021/cover.jpg
  alt: "Rows of video game cartridges in plastic wrapping lie for sale on a market stall."
  credit: "Video game cartridges for sale at Shilin Night Market, photo by Takuma Mori, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:2009-12-29_Video_game_cartridges_for_sale_at_Shilin_Night_Market.jpg"
  position: "50% 50%"
  creator: "Takuma Mori"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Wednesday 27 January 2021 a share of GameStop, a chain of shops that sold video games in American malls, closed at almost $350. At the end of 2020, less than a month earlier, it had cost less than $19. The shops were still selling the same games. The buying came from a crowd of small investors, many of them reading the same forum on Reddit. They had piled into a company that professional investors had bet heavily against, and the professionals were losing billions trying to get out.

The story is usually told as a fight between a crowd and the hedge funds. What did it do to the company itself? GameStop's business did not recover, but the company used the high price twice to sell new shares, first in 2021 and again in 2024. It paid off its bonds with the money and turned a business that lost cash into one that earned most of its profit as interest. A company whose share price runs far ahead of its business can sell new shares at that price, and the money stays with the company after the price comes back down. The figures are GameStop's accounts for its financial years 2015 to 2025, which end in late January, its daily share price from December 2020 to the end of 2025 and the short interest that brokers report to FINRA.

## Hedge Funds Bet on a Shrinking Shop Chain

For years GameStop made its money from people who walked into a mall to buy a new game, or to trade in an old one for credit. Then games moved online. Players downloaded them straight to their consoles, malls lost their visitors, and in the spring of 2020 the pandemic closed the shops altogether:

{% capture code_business %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GME"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2026-03-31", enforce_source="FinancialModelingPrep")

# billions of dollars per financial year to the end of January (2020 is February 2020 to January 2021)
income = toolkit.get_income_statement()
revenue = income.loc["Revenue"].astype(float) / 1e9
net_income = income.loc["Net Income"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gsq-business" src="/assets/data/article-charts.json" label="Revenue and net income of GameStop in billions of US dollars, financial years 2015 to 2020 and 2015 to 2025" code=code_business mcp="What were the revenue and net income of GameStop (GME) in each financial year from 2015 to 2025, from FinancialModelingPrep?" %}

**In the year to January 2021 GameStop sold for about $5 billion, little more than half of what it sold five years earlier, and it lost money for the third year running.** To many professional investors this looked like a business that would follow the video rental shops into history, and they sold its shares short. A short seller borrows shares, sells them, and hopes to buy them back later for less. If the price rises instead, the loss has no limit.

Not everyone agreed. In 2020 Ryan Cohen, who had built the online pet food shop Chewy, bought more than a tenth of GameStop and pushed it to sell online. On a Reddit forum called WallStreetBets, a small investor named Keith Gill had been posting about his own bet on GameStop since 2019, with screenshots of his account, and others had started to follow him.

## More Shares Were Sold Short Than There Were

Short selling on this scale is rare. The usual measure is short interest, the number of shares sold short and not yet bought back, which brokers report twice a month. For most companies it is a few percent of their shares. GameStop's was far higher:

{% capture code_short %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["GME"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-06-01", end_date="2021-12-31", enforce_source="FinancialModelingPrep")

# shares sold short and not yet bought back, from FINRA, as traded before the 2022 split
short_interest = toolkit.get_short_interest()["Short Interest"]

quarterly = Toolkit(["GME"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2022-03-31", quarterly=True, enforce_source="FinancialModelingPrep")

# shares in issue per financial quarter, divided by four to undo the four-for-one split of July 2022
shares = quarterly.get_income_statement().loc["Weighted Average Shares"].astype(float) / 4
shares.index = shares.index.astype(str)

# GameStop's quarters end a month after the calendar quarter
quarter = [str((pd.Timestamp(str(day)) - pd.DateOffset(months=1)).to_period("Q")) for day in short_interest.index]
short_interest_pct = short_interest.values / shares[quarter].values * 100
```
{% endcapture %}
{% include ft-chart.html id="gsq-short" src="/assets/data/article-charts.json" label="Short interest in GameStop as a percentage of its shares in issue, June 2020 to December 2021" code=code_short mcp="What was the short interest in GameStop (GME) from June 2020 to December 2021 from FINRA, and its weighted average number of shares in each quarter from FinancialModelingPrep?" %}

**At the end of 2020 the short sellers owed about 109 shares for every 100 that GameStop had issued.** That is possible because a share that is sold short can be bought by someone who lends it out again, so the same share is counted twice. The SEC found no other stock that month with short interest above its number of shares.[^sec] It meant that if the price rose and the short sellers all wanted out at once, they would need to buy more shares than the company had issued.

The investors on Reddit understood that too. They bought the shares and call options, contracts that pay off when the price rises, and the banks that sold them those options had to buy shares to cover themselves. Each rise in the price made it more expensive to stay short.

## Eighteen Times the Price in Four Weeks

On 11 January 2021 GameStop agreed to give Cohen and two of his colleagues seats on its board.[^rc] The shares rose that day and again two days later, and from there the buying fed on itself. On 22 January, a Friday, about three times as many shares changed hands as GameStop had issued:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GME"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

historical = toolkit.get_historical_data()
close = historical["Close"][["GME", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close of 31 December 2020
rebased = close / close.loc["2020-12-31"] * 100
squeeze = rebased.loc["2020-12-15":"2021-02-26"]

# shares traded as a percentage of the roughly 261 million shares in issue (after the 2022 split)
volume = historical["Volume"]["GME"].astype(float)
traded_pct = volume.loc["2020-12-15":"2021-02-26"] / 260.8e6 * 100
```
{% endcapture %}
{% include ft-chart.html id="gsq-price" src="/assets/data/article-charts.json" label="Share price of GameStop against the S&P 500, 31 December 2020 = 100, December 2020 to February 2021 and 2020 to 2025, and shares traded as a percentage of its shares in issue" code=code_price mcp="What were the daily closing prices and volumes of GameStop (GME) and the closing prices of the S&P 500 (^GSPC) from 15 December 2020 to 26 February 2021, and their closes on 31 December 2025, from FinancialModelingPrep?" %}

**At its record close on 27 January GameStop's share price was about 18 times its level at the end of 2020.** Melvin Capital, one of the funds that was short, needed $2.75 billion from two other hedge funds to keep going.[^melvin] Some short sellers bought back at any price, but the SEC later found that their buying was a small part of the total. What kept the price up for weeks was the crowd that went on buying.[^sec]

The next morning the run stopped. Several brokers that served small investors, Robinhood the best known of them, only let their customers sell GameStop and a few other stocks. The clearing house that settles trades had asked Robinhood for a deposit of $1.4 billion that day, most of it because of GameStop and the cinema chain AMC, and stopping new purchases was how Robinhood kept that deposit within reach.[^rh]

The shares fell by more than 40% that day, and within three weeks they were back at about twice their price at the end of 2020. By then the short interest had fallen to about a quarter of the shares in issue.

## GameStop Sold Shares at the High Prices

GameStop made use of the high price. In April and June 2021 it sold new shares directly into the market, for about $1.7 billion, and used part of the money to pay off its bonds early.[^atm21] In June 2021 Cohen became its chairman, and he later became its chief executive as well. When Keith Gill started posting again in May 2024 the shares jumped once more, and GameStop sold shares again, for more than $3 billion:[^atm24]

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GME"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2026-03-31", enforce_source="FinancialModelingPrep")

# billions of dollars at the end of each financial year (end of January)
balance_sheet = toolkit.get_balance_sheet_statement()
cash = balance_sheet.loc["Cash and Short Term Investments"].astype(float) / 1e9
debt = balance_sheet.loc["Total Debt"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gsq-cash" src="/assets/data/article-charts.json" label="Cash and debt of GameStop in billions of US dollars at the end of each financial year, 2015 to 2025" code=code_cash mcp="What were the cash and short-term investments and the total debt of GameStop (GME) at the end of each financial year from 2015 to 2025, from FinancialModelingPrep?" %}

**GameStop went into the squeeze with about $0.5 billion in cash and $1 billion of debt, and came out of the second share sale with almost $5 billion in cash.** In 2025 it borrowed again, through bonds that can be turned into shares, and spent part of the money on bitcoin, which is why the debt rose that year. The shops were still shrinking. In the year to January 2026 GameStop sold for about $3.6 billion, less than in the year of the squeeze, but it made a profit of about $0.4 billion. About two thirds of that was interest on its cash.

The shareholders who bought in late January 2021 did far worse than the company. On 31 December 2025 a GameStop share closed at $20.08, about four times its price at the end of 2020 and less than a quarter of its record close. My reading is that GameStop sold part of itself at a price the shops alone would never have fetched, although the data shows the timing of the sales and not what the buyers had in mind.

## Then and Now: AMC Sold Shares to Pay Its Way

The same crowd bought AMC Entertainment, the largest cinema chain in the United States, whose cinemas had been closed for months in 2020. Its rally peaked later, in the first days of June 2021, and AMC sold shares into it as well. On 1 June it sold 8.5 million new shares to a hedge fund for about $230 million, and two days later it sold another 11.6 million into the market:[^amc]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AMC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["AMC", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close of 31 December 2020
rebased = close.loc["2020-12-31":] / close.loc["2020-12-31"] * 100

# billions of dollars at the end of each year
balance_sheet = toolkit.get_balance_sheet_statement()
cash = balance_sheet.loc["Cash and Short Term Investments"].astype(float) / 1e9
debt = balance_sheet.loc["Total Debt"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gsq-then-now" src="/assets/data/article-charts.json" label="Share price of AMC Entertainment against the S&P 500, 31 December 2020 = 100, 2021 to 2025, and its cash and debt in billions of US dollars, 2019 to 2025" code=code_then_now mcp="What were the closing prices of AMC Entertainment (AMC) and the S&P 500 (^GSPC) on 31 December 2020, 2 June 2021 and 31 December 2025, and AMC's cash and total debt at the end of each year from 2019 to 2025, from FinancialModelingPrep?" %}

**At the end of 2021 AMC had about five times as much cash as a year earlier, and it still owed more than $10 billion.** The money from the shares kept the cinemas open through a slow return of their audiences, but it was small next to the debt and the rent of the cinemas, and AMC lost money in every year from 2019 to 2025. It kept selling shares to pay its way, until there were many times as many as in 2020, and each one was worth less. At the end of 2025 AMC's debt was still about $8 billion.

Both companies sold shares at prices that their businesses could not explain. GameStop's debt was small, so the sales left it with a pile of cash. AMC's debt was many times larger, so the same sales only bought it time. When a company's shares rise for reasons that have nothing to do with its business, the numbers I would watch are the new shares it sells and how much debt stands against the cash.

[^sec]: [U.S. Securities and Exchange Commission, Staff Report on Equity and Options Market Structure Conditions in Early 2021, 14 October 2021, pages 26 and 27](https://www.sec.gov/files/staff-report-equity-options-market-struction-conditions-early-2021.pdf){:target="_blank"}
[^rc]: [GameStop, Current report on Form 8-K on the agreement with RC Ventures, 11 January 2021](https://www.sec.gov/Archives/edgar/data/1326380/000132638021000006/gme-20210111.htm){:target="_blank"}
[^melvin]: [Melvin Capital, "Melvin announces $2.75 billion investment from Citadel and Point72", 25 January 2021](https://prnewswire.com/news-releases/melvin-announces-2-75-billion-investment-from-citadel-and-point72--301214477.html){:target="_blank"}
[^rh]: [Robinhood, "When and why we restrict trading", 23 March 2021](https://robinhood.com/us/en/newsroom/when-and-why-we-restrict-trading/){:target="_blank"}
[^atm21]: [GameStop, "GameStop completes at-the-market equity offering program", 26 April 2021](https://investor.gamestop.com/news-releases/news-details/2021/GameStop-Completes-At-The-Market-Equity-Offering-Program-04-26-2021/default.aspx){:target="_blank"}
[^atm24]: [GameStop, Current report on Form 8-K on the completion of its at-the-market offering, 11 June 2024](https://www.sec.gov/Archives/edgar/data/1326380/000132638024000030/pratmcompletion6-11x24.htm){:target="_blank"}
[^amc]: [AMC Entertainment, Current report on Form 8-K on the sale of 8.5 million shares to Mudrick Capital Management, 1 June 2021](https://www.sec.gov/Archives/edgar/data/1411579/000110465921074526/tm2117986d2_8k.htm){:target="_blank"}

### Data and method

**Source:** GameStop's (GME) yearly and quarterly accounts for its financial years 2015 to 2025 and its daily prices and volumes from December 2020 to 31 December 2025, with the S&P 500 (^GSPC), are from FinancialModelingPrep, as are AMC Entertainment's (AMC) yearly accounts for 2019 to 2025 and its prices from 31 December 2020 to 31 December 2025. The short interest is FINRA's consolidated short interest for the settlement dates from June 2020 to December 2021. The board agreement, Melvin Capital's funding, Robinhood's deposit, the share sales of 2021 and 2024, AMC's sale to Mudrick and the SEC's findings follow the documents above.

**How the series is built:** GameStop's financial year ends on the Saturday closest to 31 January, so "the year to January 2021" runs from February 2020 to January 2021. Its prices and volumes are adjusted for the four-for-one split of July 2022; FINRA's short interest is not, so it is set against the average shares in issue of each financial quarter divided by four, and that chart stops at the end of 2021. AMC's prices are adjusted for its one-for-ten reverse split of August 2023. Cash includes short-term investments, and debt includes lease debt.

**What I did to it:** GameStop closed 2020 at $4.71 after the split ($18.84 before it), which is set to 100, and reached 1,844.6 at its record close of 27 January 2021 ($86.88, or about $347.5 before the split); it fell 44.3% on 28 January and 60.0% on 2 February, stood at 215.5 on 19 February, rose 74.4% on 13 May 2024 and stood at 426.3 on 31 December 2025, against 182.3 for the S&P 500. On 22 January 2021 788.6 million shares changed hands after the split, 302% of the 260.8 million average shares of that quarter. Short interest was 71.2 million shares on 31 December 2020, 109.2% of the shares in issue (the SEC gives 109.26%), 32.8% on 29 January, 25.0% on 12 February and 11.3% on 30 June 2021. Revenue was $9.36 billion in the year to January 2016, $5.09 billion in the year to January 2021 and $3.63 billion in the year to January 2026; net income was -$0.22 billion in the year to January 2021 and $0.42 billion in the year to January 2026, when interest income was $0.27 billion. Cash was $0.51 billion and debt $1.05 billion at the end of January 2021, cash $1.27 billion and debt $0.65 billion a year later, cash $4.78 billion at the end of January 2025 and cash $9.01 billion and debt $4.36 billion at the end of January 2026. New shares brought in $1.67 billion in the year to January 2022 and $3.45 billion in the year to January 2025 in the cash flow statement. AMC closed 2020 at 100 and 2 June 2021 at 2,950.5; its cash was $0.31 billion at the end of 2020, $1.59 billion at the end of 2021 and $0.43 billion at the end of 2025, and its debt $11.38 billion, $10.75 billion and $8.14 billion.

**Limits:** the accounts are those FinancialModelingPrep reports. The short interest counts positions at two dates a month and misses what happened in between, which in January 2021 was most of the story. Prices are without dividends; AMC's leave out the APE units it gave its shareholders in August 2022, so its line understates what they kept from then on. Share prices move with the market as a whole, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Asquith, Pathak and Ritter (2005), ["Short interest, institutional ownership, and stock returns"](https://doi.org/10.1016/j.jfineco.2005.01.001){:target="_blank"}, on what high short interest has meant for later returns, and GameStop's [Annual report on Form 10-K for the year to January 2021](https://www.sec.gov/Archives/edgar/data/1326380/000132638021000032/gme-20210130.htm){:target="_blank"}, written at the time of the squeeze.

{% include ft-charts-script.html %}
