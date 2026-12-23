---
title: "Tencent and China's Game Rules: Shares Fell, Sales Held"
seo_title: "Tencent and China's Gaming Crackdown: Share Price and Revenue"
date: 2032-09-14 15:00:00 +0200
last_modified_at: 2033-05-10
permalink: /articles/tencent-gaming-crackdown
excerpt: "From January 2021 to October 2022 Tencent's shares lost almost three quarters of their value while Beijing froze game approvals and limited children to three hours of play a week. Its revenue fell by only 1%, in 2022."
description: "Tencent and China's gaming crackdown, 2018 to 2022: the game licence freezes, the three-hour rule for minors, the share price against the Hang Seng and revenue, to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Tencent ran the games that hundreds of millions of Chinese played every day. Twice in four years the state decided how many new games there could be and how long children could play them."
cover:
  image: /assets/images/articles/tencent-gaming-crackdown/cover.jpg
  alt: "A long, empty internet café in Chengdu with rows of computer screens and grey gaming chairs under a blue ceiling with round lamps and small star-like lights."
  credit: "Internet bar in Chengdu, ShiyuZW, 2020, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:%E6%88%90%E9%83%BD%E7%BD%91%E5%90%A7-chengdu-xingkong-internet-bar-parallect-design.jpg"
  position: "50% 60%"
  creator: "ShiyuZW"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On the morning of 3 August 2021 Economic Information Daily, a state-run newspaper in China, called online games "spiritual opium" for the country's teenagers and named Honor of Kings, Tencent's most popular game, as an example. Tencent's shares fell by about 10% within hours. The article was taken offline around noon and put back with the words "spiritual opium" removed, but the shares still closed 6% lower.[^opium]

Investors had reason to be nervous. Tencent was the largest games company in the world, and for the second time in four years Beijing was deciding how many new games could be sold and how long children could play them. What did those rules do to Tencent? From January 2021 to October 2022 its shares lost almost three quarters of their value, yet its revenue fell in only one year, and by 1%. For a company whose products need a licence from the state, the risk shows up in what investors will pay long before it shows up in the accounts. The figures are Tencent's yearly accounts for 2014 to 2025 and its share price in Hong Kong against the Hang Seng Index from the end of 2017 to the end of 2025.

## A Year Without New Games

The first warning came in 2018. In March of that year China reorganised the agencies that oversee its media, and while that happened no new games were approved for sale, from Tencent or anyone else. In August Tencent had to stop selling Monster Hunter: World, a Japanese hit, a few days after launching it in China. That same month Tencent reported its first fall in quarterly profit in nearly 13 years.[^profit] Two weeks later the Ministry of Education announced it would limit the number of new online games and the time children spent on them, to protect their eyesight.

Approvals started again in December 2018, but the shares had by then lost almost half their value from their high in January. Tencent's revenue still grew strongly that year, because the games it already sold kept selling. Next to that, a large part of its income came from WeChat, advertising and payments, none of which needed a game licence.

## Three Hours a Week

The second time went deeper. In 2021 Beijing turned on China's large internet companies one after the other, and Tencent's turn came in the summer. The opium article came first. Four weeks later, on 30 August 2021, the National Press and Publication Administration ruled that anyone under 18 could play online games for one hour, from 8 to 9 in the evening, on Fridays, weekends and public holidays only, which comes to about three hours in a normal week.[^hours] At the same time new game approvals stopped again, this time until April 2022, and Tencent's own games were not on the first list when they resumed.[^approvals]

The share price fell further than in 2018:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["0700.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-12-01", end_date="2025-12-31", benchmark_ticker="^HSI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["0700.HK", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Tencent and the Hang Seng Index = 100 at their closes on 29 December 2017
close = close.loc["2017-12-29":].dropna()
rebased = close / close.iloc[0] * 100
to_2022 = rebased.loc[:"2022-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="tcr-price" src="/assets/data/article-charts.json" label="Share price of Tencent against the Hang Seng Index, 29 December 2017 set to 100, 2018 to 2022 and 2018 to 2025" code=code_price mcp="What were the closing prices of Tencent (0700.HK) and the Hang Seng Index (^HSI) on 29 December 2017, 23 January 2018, 30 October 2018, 25 January 2021, 3 August 2021, 28 October 2022 and 31 December 2025, from FinancialModelingPrep?" %}

**From their high in January 2021 to their low in October 2022, Tencent's shares lost almost three quarters of their value.** That is far more than the rules on children alone can explain. Tencent itself said that players under 16 brought in only 2.6% of what it earned from games in China in the spring of 2021.[^minors] On the day after the three-hour rule its shares even rose, because investors had feared worse.

Other things weighed on the shares as well. The Hang Seng Index fell by half over the same months, pulled down by the same crackdown on technology companies, by China's lockdowns and by the troubles of its property developers, and Tencent is one of the largest companies in that index. The data shows when the shares fell, but it can't say how much of the fall each of these caused. My reading is that investors stopped believing the state would let China's largest private companies grow as they pleased, and the game rules were one sign of that.

## Revenue Fell for the First Time

Revenue tells a much calmer story. Games had been Tencent's largest business, but by 2021 it also ran WeChat, China's main messaging app, an advertising business, a large payments business and a cloud business. Growth had already slowed from the very high rates of the years before 2018:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["0700.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of yuan and its growth on the year before, 2014 to 2025
revenue = income["Revenue"].loc["2014":"2025"] / 1e9
growth = revenue.pct_change().loc["2015":]
```
{% endcapture %}
{% include ft-chart.html id="tcr-revenue" src="/assets/data/article-charts.json" label="Revenue of Tencent in billions of yuan and its growth on the year before, 2014 to 2022 and 2014 to 2025" code=code_revenue mcp="What was the revenue of Tencent (0700.HK) in Chinese yuan (currency CNY) and its growth on the year before, for each year from 2014 to 2025, from FinancialModelingPrep?" %}

**In 2022 Tencent's revenue fell for the first time in the data, which starts in 2004, and only by 1%.** Fewer new games, weaker advertising during the lockdowns and a slower Chinese economy all played a part that year. Even so, a business that went months at a time without new game approvals, and lost part of its youngest players, kept almost all of its sales.

The growth came back, if more slowly than before. In 2025 Tencent's revenue was about 750 billion yuan, its highest ever and 14% more than a year earlier.

## A Leaner Tencent That Paid Out

What changed more than its sales was the way Tencent was run. Gross margin is the share of every yuan of revenue that is left after the direct costs of what a company sells, such as the cut of game sales that goes to app stores, the content it buys and its servers. Tencent's had been falling for years as it moved into payments and cloud computing, which earn less per yuan than games, and it kept falling into the crackdown:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["0700.HK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# gross profit as a share of revenue, 2014 to 2025
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2014":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tcr-margin" src="/assets/data/article-charts.json" label="Gross margin of Tencent, gross profit as a share of revenue, 2014 to 2025" code=code_margin mcp="What was the gross margin of Tencent (0700.HK) in Chinese yuan (currency CNY), gross profit as a share of revenue, for each year from 2014 to 2025, from FinancialModelingPrep?" %}

**Tencent's gross margin rose from 43% in 2022 to 56% in 2025, back close to where it was ten years earlier.** From 2022 Tencent closed or cut businesses that lost money and held down its costs, and more of its revenue came from advertising in WeChat, which costs little to add. A company that can no longer count on fast growth has a reason to care more about what each yuan of sales earns.

The cash went back to shareholders as well. Tencent handed most of its shares in JD.com and Meituan, two other Chinese internet companies, to its own shareholders, and from 2022 to 2025 it spent about 250 billion yuan buying back its own shares. At the end of 2025 its shares were still below their high of January 2021, but well above where they stood at the end of 2017. The Hang Seng Index was still lower than at the end of 2017.

## Then and Now: NetEase and the Rules That Were Pulled

On 22 December 2023 the same regulator published draft rules that would have limited how much players could spend in a game and banned rewards for logging in every day or for a first purchase.[^draft] NetEase, China's second-largest games company, had just as much to lose from such limits as Tencent. Its shares in Hong Kong fell by almost a quarter that day.

The draft did not last:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NTES"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-11-01", end_date="2024-02-29", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["NTES", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# NetEase and the S&P 500 = 100 at their closes on 21 December 2023, 1 December 2023 to 29 February 2024
close = close.loc["2023-12-01":"2024-02-29"].dropna()
rebased = close / close.loc["2023-12-21"] * 100
```
{% endcapture %}
{% include ft-chart.html id="tcr-then-now" src="/assets/data/article-charts.json" label="Share price of NetEase against the S&P 500, 21 December 2023 set to 100, 1 December 2023 to 29 February 2024" code=code_then_now mcp="What were the closing prices of NetEase (NTES) and the S&P 500 (^GSPC) on 21 and 22 December 2023, 27 December 2023, 22 and 23 January 2024, 6 February 2024 and 29 February 2024, from FinancialModelingPrep?" %}

**NetEase's shares also trade in New York, where they fell by about 16% on the day the draft came out, and they were back above their old level by early February 2024.** In January the regulator quietly took the draft off its website,[^pulled] and NetEase's shares rose as soon as this became known. In 2021 the state had followed through. This time it stepped back a month later.

For a company in Tencent's or NetEase's position, the figures I would watch are how much of its revenue depends on a licence or a rule the state can change, and how much of the business would keep earning if that part stopped growing. At Tencent the second number turned out to be large, yet it took the share price years to reflect it.

[^profit]: [CNBC, "Tencent profit falls for the first time in nearly 13 years, sending stock down more than 6 percent", 15 August 2018](https://www.cnbc.com/2018/08/15/tencent-q2-2018-earnings.html){:target="_blank"}
[^opium]: [Sixth Tone, "Newspaper Article Plunges Stocks of Chinese Gaming Giants", 4 August 2021](https://www.sixthtone.com/news/1008172/newspaper-article-plunges-stocks-of-chinese-gaming-giants-){:target="_blank"}
[^hours]: [Al Jazeera, "China forbids minors from gaming more than three hours per week", 30 August 2021](https://www.aljazeera.com/economy/2021/8/30/china-forbids-minors-from-gaming-more-than-3-hours-per-week){:target="_blank"}
[^minors]: [Tencent, results for the second quarter and interim of 2021, 18 August 2021](https://static.www.tencent.com/uploads/2021/08/18/56f0153d6360435934c7d66aede5e161.pdf){:target="_blank"}
[^approvals]: [Sixth Tone, "China Releases New Games as Regulators Unfreeze License Approval", 12 April 2022](https://www.sixthtone.com/news/1010105){:target="_blank"}
[^draft]: [Fortune, "Shares in Tencent and NetEase plunge after Beijing surprises investors with new spending limits for video game players", 22 December 2023](https://fortune.com/asia/2023/12/22/tencent-netease-shares-plunge-china-beijing-new-rules-spending-limits/){:target="_blank"}
[^pulled]: [TechCrunch, "China quietly pulls draft gaming rules from website", 22 January 2024](https://techcrunch.com/2024/01/22/china-quietly-pulls-draft-gaming-rules-from-website){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Tencent Holdings for 2014 to 2025 and the daily closing prices of Tencent (0700.HK) and the Hang Seng Index (^HSI) from 29 December 2017 to 31 December 2025 and of NetEase (NTES) and the S&P 500 (^GSPC) from 1 December 2023 to 29 February 2024, all from FinancialModelingPrep. The 2018 freeze, the opium article, the three-hour rule, the approvals of April 2022, the share of revenue from players under 16 and the draft rules of December 2023 follow the sources above.

**How the series is built:** Tencent reports in Chinese yuan and its year ends on 31 December. Gross margin is gross profit divided by revenue. Operating income and net income are left out, as they include large gains and losses on Tencent's stakes in other companies. Buybacks are the shares bought back in each year from the cash flow statement; the JD.com and Meituan shares handed to shareholders are not in it. The prices of Tencent are those of its shares in Hong Kong, in Hong Kong dollars, as FinancialModelingPrep reports them, adjusted for those share distributions, and those of NetEase are its American depositary shares in New York, in dollars; none count cash dividends.

**What I did to it:** Tencent and the Hang Seng are set to 100 at their closes of 29 December 2017. Tencent's highest close of 2018 was on 23 January and its lowest on 30 October, 46.9% lower, against 25.3% for the Hang Seng over the same days. Its highest close of the period was on 25 January 2021 and its lowest after it on 28 October 2022, 73.0% lower, against 50.7% for the Hang Seng. On 3 August 2021 Tencent closed 6.1% lower and on 31 August 2021 3.3% higher. On 31 December 2025 the two stood at 160 and 86, and Tencent was 15.2% below its close of 25 January 2021. Revenue grew 31.5% in 2018, fell 1.0% in 2022 to 554.6 billion yuan and grew 13.9% in 2025 to 751.8 billion. Gross margin was 60.9% in 2014, 43.1% in 2022 and 56.3% in 2025. Buybacks added up to 248.7 billion yuan from 2022 to 2025. NetEase and the S&P 500 are set to 100 at their closes of 21 December 2023; NetEase closed 16.1% lower on 22 December, at its lowest on 27 December (83.9) and first back above 100 on 6 February 2024. Charts of Tencent show the last close of each week plus the highs and lows named here; the NetEase chart shows every trading day.

**Limits:** the Hang Seng is a price index and Tencent is one of its largest members, so the comparison understates how far Tencent fell on its own. The crackdown came together with lockdowns, a property crisis and a weaker Chinese economy, so the charts show the timing of the falls and not what caused each part of them. The accounts don't split out revenue from games, so the effect of the rules on that business can't be measured here.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Curtis Milhaupt and Wentong Zheng (2015), "[Beyond Ownership: State Capitalism and the Chinese Firm](https://law.stanford.edu/publications/beyond-ownership-state-capitalism-and-the-chinese-firm/){:target="_blank"}", Georgetown Law Journal 103, on how close China's large private companies stand to the state; and Scott Baker, Nicholas Bloom and Steven Davis (2016), "[Measuring Economic Policy Uncertainty](https://www.nber.org/papers/w21633){:target="_blank"}", Quarterly Journal of Economics 131(4), on how uncertainty about government policy weighs on share prices.

{% include ft-charts-script.html %}
