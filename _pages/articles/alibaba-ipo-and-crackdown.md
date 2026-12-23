---
title: "Alibaba's IPO and China's Crackdown: Four Fifths Gone"
seo_title: "Alibaba's 2014 IPO and the 2020 Crackdown: Share Price and Revenue"
date: 2032-08-24 15:00:00 +0200
last_modified_at: 2033-04-19
permalink: /articles/alibaba-ipo-and-crackdown
excerpt: "Alibaba listed in New York in 2014 in the largest share sale the world had seen. By October 2020 its shares were worth almost five times the offer price. After two years of pressure from Beijing they had lost four fifths of their value and were back below that price."
description: "Alibaba's 2014 IPO at $68 and China's 2020 crackdown: the share price against the S&P 500, revenue growth, the record fine and the buybacks, to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Investors around the world lined up to buy a piece of China's largest online marketplace. Six years later its founder gave a speech in Shanghai, and the Chinese state showed who set the limits."
cover:
  image: /assets/images/articles/alibaba-ipo-and-crackdown/cover.jpg
  alt: "A row of stone colonial-era buildings along a wide street on the Bund in Shanghai in morning light, with modern towers rising behind them and Chinese flags on the roofs."
  credit: "Shanghai: The Bund, Gary Todd, 2015, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Shanghai_The_Bund_(22217999000).jpg"
  position: "50% 55%"
  creator: "Gary Todd"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 19 September 2014 the shares of Alibaba traded on the New York Stock Exchange for the first time. They had been sold at $68 the night before, opened at $92.70 and closed at $93.89. With the extra shares the banks sold a few days later, the listing raised about $25 billion, the largest share sale the world had seen until then.[^ipo]

What did those buyers end up with? Six years later, in October 2020, their shares were worth almost five times the offer price. Then the Chinese state turned on the company, and two years later the shares had lost four fifths of their value and were back below $68. When a company's growth depends on how much room its government gives it, that room is part of what an investor buys, and Alibaba shows how quickly it can shrink. The figures are Alibaba's yearly accounts for the fiscal years to March 2015 to 2025 and its share price against the S&P 500 from the listing to the end of 2025.

## Hong Kong Said No, New York Said Yes

Jack Ma founded Alibaba in his flat in Hangzhou in 1999. By 2014 its sites Taobao and Tmall were where most of China shopped online, and the company wanted to list close to home, in Hong Kong. But it also wanted a group of its own managers, the Alibaba Partnership, to nominate most of its board, even though they owned only a small part of the shares. Hong Kong's rules treat all shareholders alike, and in September 2013 the talks with its regulators broke down over this point.[^hk] New York had no such objection.

Buyers in New York also did not get shares in the Chinese businesses themselves. China limits foreign ownership of internet companies, so investors bought shares in a holding company on the Cayman Islands, which controls the businesses in China through contracts. That made the investors depend on the goodwill of Chinese regulators from the first day, something few of them worried about at the time. What they were paying for was growth, and for six years Alibaba delivered it:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BABA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# Alibaba's fiscal year ends on 31 March; the year to March 2015 is labelled 2014 in the data,
# so it is renamed FY2015, as Alibaba calls it
income.index = [f"FY{int(str(year)) + 1}" for year in income.index]

# revenue in billions of yuan and its growth on the year before, FY2015 to FY2025
revenue = income["Revenue"].loc["FY2015":"FY2025"] / 1e9
growth = revenue.pct_change().loc["FY2016":]
```
{% endcapture %}
{% include ft-chart.html id="bab-revenue" src="/assets/data/article-charts.json" label="Revenue of Alibaba in billions of yuan and its growth on the year before, fiscal years to March 2015 to 2025" code=code_revenue mcp="What was the revenue of Alibaba (BABA) in Chinese yuan (currency CNY) and its growth on the year before, for each fiscal year ending in March from 2015 to 2025 (shown as 2014 to 2024), from FinancialModelingPrep?" %}

**In the six years after its listing, Alibaba's revenue grew more than ninefold, to about 720 billion yuan in the year to March 2021.** Part of that came from companies it bought, and the rest from more Chinese shoppers spending more online and from new businesses such as cloud computing. Investors paid for that: on 27 October 2020 Alibaba's shares closed at $317, and the company was worth more than $800 billion.

## A Speech in Shanghai, Then the Regulators

Three days earlier, on 24 October 2020, Jack Ma had spoken at a financial summit on the Bund in Shanghai. With senior officials in the room, he called China's financial rules outdated and said they held back new ideas. At that moment Ant Group was about to list in Shanghai and Hong Kong, in what would have been the largest share sale ever. Ant is the payments and lending company behind Alipay, and Alibaba owned a third of it. On 3 November, the day after Ma and Ant's managers were called in by the regulators, the Shanghai exchange stopped the listing.[^ant]

Next the regulators turned to Alibaba itself. On 24 December China's market regulator opened an investigation into whether Alibaba had abused its position, by forcing merchants to sell on its sites and nowhere else, a practice known in China as "choosing one from two".[^probe] In April 2021 the regulator fined it 18.2 billion yuan, about $2.8 billion, or 4% of what Alibaba had sold in China in 2019.[^fine] No company had paid a larger fine under China's competition rules.

The fine did not stop the shares from falling:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BABA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-09-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["BABA", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Alibaba = 100 at its offer price of $68, the S&P 500 = 100 at its close on 18 September 2014
alibaba = close["BABA"].loc["2014-09-19":] / 68 * 100
sp500 = close["Benchmark"].loc["2014-09-19":] / close.loc[:"2014-09-18", "Benchmark"].dropna().iloc[-1] * 100
to_2022 = alibaba.loc[:"2022-12-31"], sp500.loc[:"2022-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="bab-price" src="/assets/data/article-charts.json" label="Share price of Alibaba against the S&P 500 with the offer price of $68 and the S&P 500 on 18 September 2014 set to 100, 2014 to 2022 and 2014 to 2025" code=code_price mcp="What were the closing prices of Alibaba (BABA) and the S&P 500 (^GSPC) on 18 and 19 September 2014, 27 October 2020, 3 November 2020, 24 December 2020, 24 October 2022 and at the end of each year from 2014 to 2025, from FinancialModelingPrep?" %}

**From their peak in October 2020 to October 2022, Alibaba's shares lost four fifths of their value and fell back below the offer price of 2014.** The speech itself barely moved them. The shares fell when the state acted: by 8% on the day Ant's listing was stopped and by 13% on the day the investigation was announced, the largest fall in a day since the listing.

In 2021 the pressure spread from Alibaba to the rest of China's internet companies, from ride-hailing to video games and private tutoring, and a new American law threatened to remove Chinese companies from the exchanges in New York if their auditors could not be inspected. In 2022 lockdowns in Shanghai and other cities hurt Chinese shoppers as well. The data shows when the shares fell, but it can't say how much of the fall each of these caused. My reading is that investors stopped paying for growth they could no longer be sure the state would allow.

## Growth Stopped and the Cash Went Back to Shareholders

The growth did slow, and quickly. Alibaba's revenue rose by 41% in the year to March 2021, which already included the first months of the crackdown, and by 2% two years later. Rivals such as Pinduoduo and Douyin were taking shoppers from Taobao, and without its exclusive deals Alibaba had fewer ways to keep merchants to itself. With less room to grow, Alibaba found another use for its cash:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BABA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T.astype(float)

# fiscal years to 31 March, renamed FY2015 to FY2025 as Alibaba calls them
cash_flow.index = [f"FY{int(str(year)) + 1}" for year in cash_flow.index]

# free cash flow, buybacks and dividends paid in billions of yuan
free_cash_flow = cash_flow["Free Cash Flow"].loc["FY2015":"FY2025"] / 1e9
buybacks = -cash_flow["Common Stock Purchased"].loc["FY2015":"FY2025"] / 1e9
dividends = -cash_flow["Common Dividends Paid"].loc["FY2015":"FY2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="bab-cash" src="/assets/data/article-charts.json" label="Free cash flow, buybacks and dividends of Alibaba in billions of yuan, fiscal years to March 2015 to 2025" code=code_cash mcp="What were the free cash flow, common stock purchased and common dividends paid of Alibaba (BABA) in Chinese yuan (currency CNY), for each fiscal year ending in March from 2015 to 2025 (shown as 2014 to 2024), from FinancialModelingPrep?" %}

**In the four years to March 2025, Alibaba handed about three quarters of its free cash flow back to its shareholders, mostly by buying back its own shares.** Free cash flow is the cash the business brings in after what it spends on buildings and equipment. Before the crackdown almost all of it stayed in the company, to pay for new businesses. After it, Alibaba bought back so many shares that their number fell by about 13%, and in January 2024 it paid its first dividend.

Companies tend to do this when they expect to grow more slowly, and the old pace did not come back. In the year to March 2025 Alibaba's revenue was about 1 trillion yuan, 6% more than a year earlier. At the end of 2025 its shares closed at $147, about twice the offer price, after a strong rise during that year. Over the same years the S&P 500 had more than tripled.

## Then and Now: New Oriental

On 24 July 2021 China published rules that barred companies from making a profit on tutoring children in school subjects.[^edu] New Oriental Education, which had grown from a school in Beijing into one of the largest tutoring companies in the country, lost about 70% of its market value over the two trading days around the announcement. As at Alibaba, the business was legal and growing one week and the state redrew its limits the next.

For New Oriental the limits cut far deeper:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["EDU"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-12-01", end_date="2024-05-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["EDU", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# New Oriental and the S&P 500 = 100 at their closes on 31 December 2020, to 31 May 2024
close = close.loc["2020-12-31":].dropna()
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bab-then-now" src="/assets/data/article-charts.json" label="Share price of New Oriental Education against the S&P 500, 31 December 2020 set to 100, to 31 May 2024" code=code_then_now mcp="What were the closing prices of New Oriental Education (EDU) and the S&P 500 (^GSPC) on 31 December 2020, 16 February 2021, 22 and 26 July 2021, 14 March 2022 and 31 May 2024, from FinancialModelingPrep?" %}

**By March 2022 New Oriental's shares had lost about 96% from their high of February 2021.** It closed its school-subject classes and moved into other courses and other businesses, and its revenue fell by about 30% in two years before growing back to its old level in the year to May 2024. Its shares recovered far less: at the end of May 2024 they were still well over half below where they had started 2021.

For a company in this position, the figures I would watch are how much of its revenue comes from a business that regulators are looking at, and what it does with its cash once growth slows. Alibaba's buyers of 2014 had still about doubled their money by the end of 2025. Those who bought at the peak of October 2020 were still more than half down.

[^ipo]: [Fortune, "Alibaba is officially the biggest IPO ever after green shoe released", 22 September 2014](https://fortune.com/2014/09/22/alibaba-is-officially-the-biggest-ipo-ever-after-green-shoe-released/){:target="_blank"}
[^hk]: [RTÉ News, "Alibaba to seek US IPO after Hong Kong talks break down - sources", 25 September 2013](https://www.rte.ie/news/business/2013/0925/476313-alibaba-group-holding){:target="_blank"}
[^ant]: [Al Jazeera, "Listing interrupted: China suspends Ant Group's $37bn IPO", 3 November 2020](https://www.aljazeera.com/economy/2020/11/3/listing-interrupted-ant-group-ipo-suspended-by-shanghai-exchange){:target="_blank"}
[^probe]: [Al Jazeera, "China launches antitrust probe into technology giant Alibaba", 24 December 2020](https://www.aljazeera.com/economy/2020/12/24/china-launches-antitrust-probe-into-tech-giant-alibaba){:target="_blank"}
[^fine]: [Xinhua via People's Daily, "China's top market regulator imposes penalty on Alibaba Group over monopoly conduct", 10 April 2021](https://en.people.cn/n3/2021/0410/c90000-9837748.html){:target="_blank"}
[^edu]: [Caixin Global, "Chinese education stocks on NYSE collapse amid new crackdown", 24 July 2021](https://www.caixinglobal.com/2021-07-24/chinese-education-stocks-on-nyse-collapse-amid-new-crackdown-101744729.html){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Alibaba Group for the fiscal years to 31 March 2015 to 2025, the revenue of New Oriental Education for the fiscal years to 31 May 2021 to 2024, and the daily closing prices of Alibaba (BABA) and the S&P 500 (^GSPC) from 19 September 2014 to 31 December 2025 and of New Oriental (EDU) from 31 December 2020 to 31 May 2024, all from FinancialModelingPrep. The listing, the Hong Kong talks, Ant's suspended listing, the investigation, the fine and the tutoring rules follow the sources above.

**How the series is built:** Alibaba reports in Chinese yuan and its fiscal year ends on 31 March; the data labels the year to March 2015 as 2014, and I renamed it FY2015, as Alibaba does. Free cash flow is the cash from operations minus capital spending; buybacks are the shares bought back in the year and dividends those paid to ordinary shareholders. The prices are those of the American depositary shares in New York, in dollars, without dividends.

**What I did to it:** Alibaba is set to 100 at its offer price of $68 and the S&P 500 at its close of 18 September 2014 (2,011.36). Alibaba's highest close was $317.14 on 27 October 2020 (466 against 169 for the S&P 500), and its lowest close after it $63.15 on 24 October 2022 (93 against 189), 80% below the peak; its lowest close of all came earlier, $57.39 on 28 September 2015. At the end of 2025 the two stood at 216 and 340. The market value at the peak, about $857 billion, is the price times the average number of shares in the year to March 2021, counted in depositary shares. From FY2022 to FY2025 free cash flow added up to about 481 billion yuan, buybacks to 310 billion and dividends to 47 billion, 74% of free cash flow together; the average number of shares fell by 13.1% from FY2021 to FY2025. Revenue grew 40.7% in FY2021 and 1.8% in FY2023. New Oriental and the S&P 500 are set to 100 at their closes of 31 December 2020; New Oriental fell 69.7% from 22 to 26 July 2021, its lowest close was 95.6% below its high, and on 31 May 2024 the two stood at 43 and 141. Its revenue was $4.28 billion in the year to May 2021, $3.00 billion in the year to May 2023 and $4.31 billion in the year to May 2024. Charts show the last close of each week plus the highs and lows named in the text.

**Limits:** the S&P 500 is a price index and leaves out dividends, as does Alibaba's line, which paid none before 2024. Alibaba's revenue includes businesses it bought, so its growth before 2021 is partly bought growth. The crackdown came at the same time as lockdowns, a weaker Chinese economy and stronger rivals, so the charts show the timing of the fall and not what caused each part of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Jay Ritter (1991), "[The Long-run Performance of Initial Public Offerings](https://econpapers.repec.org/RePEc:bla:jfinan:v:46:y:1991:i:1:p:3-27){:target="_blank"}", Journal of Finance 46(1), on how the shares of newly listed companies did in the years after their listing; and Curtis Milhaupt and Wentong Zheng (2015), "[Beyond Ownership: State Capitalism and the Chinese Firm](https://law.stanford.edu/publications/beyond-ownership-state-capitalism-and-the-chinese-firm/){:target="_blank"}", Georgetown Law Journal 103, on how close China's large private companies stand to the state and what that means for them.

{% include ft-charts-script.html %}
