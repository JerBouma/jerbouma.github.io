---
title: "The 1982 Tylenol Recall Cost J&J's Shares Six Weeks"
seo_title: "Tylenol Recall 1982: Johnson & Johnson's Stock and the Cost"
date: 2027-02-09 15:00:00 +0100
last_modified_at: 2027-02-09
permalink: /articles/tylenol-recall-1982
excerpt: "In 1982 someone put cyanide in Tylenol capsules and seven people died. Johnson & Johnson took the capsules off the shelves everywhere, and its customers came back sooner than the advertising world expected."
description: "The 1982 Tylenol recall in numbers: Johnson & Johnson's shares fell 15% in four trading days, recovered in six weeks and the recall cost $50 million after tax."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the autumn of 1982 Americans learned that the country's best-selling painkiller could be poisoned. Its maker had to decide what to do about every other bottle in the country."
cover:
  image: /assets/images/articles/tylenol-recall-1982/cover.jpg
  alt: "Blue and green medicine capsules spilling out of an orange plastic pill bottle that lies on its side on a white surface."
  credit: "Capsules spilling from a bottle, NIAID, CC BY 2.0 (Wikimedia Commons, cropped and background extended)"
  link: "https://commons.wikimedia.org/wiki/File:Capsules_Spilling_from_Bottle_(34356373370).jpg"
  position: "50% 55%"
  creator: "NIAID"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On a sunny morning at the end of September 1982, James Burke, the chairman of Johnson & Johnson, was having a quiet meeting at the head office in New Jersey. The American economy was in a bad state and many companies were struggling, but his was growing steadily. A few weeks earlier he had asked his colleagues, offhand, what would happen if something went wrong with one of their best brands, "[like Tylenol](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}". Nobody could come up with anything.

Then a colleague walked in and told him that people in Chicago had died after taking it. This is the story of what the company did next, and of how its customers and its shareholders responded.

## The First Call Came From a Reporter

Mary Kellerman was twelve years old and had a cold, so her parents [gave her a Tylenol capsule](https://www.pbs.org/newshour/health/tylenol-murders-1982){:target="_blank"}. She died that same day. In another suburb of Chicago a postal worker, Adam Janus, died of what looked like a heart attack. His brother and sister-in-law came to the house to mourn, both had a headache, and both took capsules from the bottle he had used. They died as well.

The head office of Johnson & Johnson [heard about it from the *Chicago Sun-Times*](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}, which called for a comment because the medical examiner had reported cyanide in the capsules. "It looked like the plague," said David Collins, who ran the subsidiary that made Tylenol, and who flew to the factory by helicopter that day.

The first question was whether something had gone wrong at the factory. The answer arrived in the middle of the night, when it turned out that one of the victims had taken capsules [made at a second plant, in Texas](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}, and poisoning at both was close to impossible.

**The poison had been put in after the bottles left the factory, by someone in the Chicago area.**

The police thought that this person had taken bottles from the shelves of shops, filled some of the capsules with cyanide and put the bottles back. In the end seven people died.

## The FBI Advised Against a National Recall

At first the company recalled only the batches that were involved. Burke wanted to go further, and went to Washington to discuss it with the FBI and the Food and Drug Administration, which oversees medicines in the United States. Both [advised him not to rush](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}. The FBI thought it would tell the killer that he could bring a large company to its knees, and the FDA feared that it would cause more panic than it took away.

A day later a man in California turned out to have been [poisoned with strychnine](https://www.upi.com/Archives/1982/10/05/Tylenol-capsules-tainted-with-strychnine-poisoned-a-man-in/8803402638400/){:target="_blank"} in Tylenol capsules, probably by someone who copied the idea. Now the FDA agreed, and all Tylenol capsules in the country had to go. The share price around those days, next to the S&P 500:

{% capture code_recall %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1982-01-01", end_date="1982-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

history = toolkit.get_historical_data()
prices = history["Close"]
prices.index = prices.index.astype(str)

# both set to 100 on the last close before the deaths were linked to Tylenol
rebased = prices.loc["1982-09-01":] / prices.loc["1982-09-29"] * 100
first_close_back = rebased.loc["1982-10-06":][rebased.loc["1982-10-06":, "JNJ"] >= 100].index[0]

# shares traded per day, in the shares that exist after the later splits
volume = history["Volume"]["JNJ"]
volume.index = volume.index.astype(str)
busiest_day = volume.loc["1982-09-30":"1982-10-13"].max() / volume.loc["1982-01-04":"1982-09-28"].median()

# market value lost: the charge of $50 million was 27 cents a share, and 16 of these shares are one share of 1982
shares_in_1982 = 50_000_000 / 0.27
value_lost = (prices.loc["1982-09-29", "JNJ"] - prices.loc["1982-10-05", "JNJ"]) * 16 * shares_in_1982
```
{% endcapture %}
{% include ft-chart.html id="tyl-recall" src="/assets/data/article-charts.json" label="Share price of Johnson & Johnson and the S&P 500, daily closing prices with 29 September 1982 set to 100, and shares of Johnson & Johnson traded per day, 1 September to 31 December 1982" code=code_recall mcp="What were the daily closing prices and the daily volume of Johnson & Johnson (JNJ) and the S&P 500 (^GSPC) from 1 September to 31 December 1982, and how far did Johnson & Johnson fall between 29 September and 5 October 1982?" %}

**By the day of the national recall the shares had lost 15% of their value, while the rest of the market had hardly moved.**

Tylenol was good for a large part of the group's profits, and the recall itself explains little of the fall. The value that the shares had lost was roughly 25 times [what the company booked for the recall](https://www.upi.com/Archives/1982/10/28/The-national-withdrawal-of-Tylenol-capsules-reduced-Johnson/7385404625600/){:target="_blank"}. My reading is that investors were mostly afraid that the product would never come back, although the share price can't confirm that.

The company had to pay for the recall itself. It had [cancelled its insurance against recalls](https://www.upi.com/Archives/1986/09/18/JJ-out-100-million-for-1982-Tylenol-recall/4622527400000/){:target="_blank"} before the poisonings because the premium was too high, and a judge later ruled that its other insurance didn't cover it.

## Winning Back the Loyal Customers

Among advertising executives in New York the consensus was that the Tylenol name [would never recover](https://time.com/archive/6697900/tylenols-miracle-comeback){:target="_blank"}. The company's own polls showed why. Most users [knew that the maker was not to blame](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}, and most of them still said they were unlikely to buy the capsules again.

Burke refused to bring the product back under another name. The polls had also shown that people who used Tylenol often [were more willing to return](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"} than people who took it now and then, so the plan was to win back those loyal customers first. Many of them had started with it in a hospital or because their doctor recommended it, and the sales force was sent to doctors and pharmacists to ask for that recommendation again. Burke himself [went on television, and the company gave away millions of coupons](https://time.com/archive/6697900/tylenols-miracle-comeback){:target="_blank"}.

The new package looked different. The box was glued shut, the cap had a plastic seal around it and [a layer of foil covered the opening](https://www.upi.com/Archives/1982/11/11/Maker-of-Tylenol-reveal-new-packaging/5407405838800/){:target="_blank"}, with a warning not to use the capsules if a seal was broken. The authorities made packaging of this kind mandatory for most medicines sold without a prescription, and the year after, Congress made it [a federal crime to tamper with consumer products](https://www.pbs.org/newshour/health/tylenol-murders-1982){:target="_blank"}.

**Within a year Tylenol had won back [more than 80% of the market share](https://time.com/archive/6697900/tylenols-miracle-comeback){:target="_blank"} it had before the poisonings.**

Investors did not wait for that. By early November, before the new package had even been presented, the share price was back where it had been on the eve of the news. Part of that was luck, because the whole stock market was rising fast in those weeks, now that [interest rates were coming down from their 1981 high](/articles/volcker-shock-1979).

The killer was never found. A man who had demanded money to stop the poisonings was convicted of extortion, and forty years later investigators were [still testing the evidence for DNA](https://www.cbsnews.com/chicago/news/tylenol-murders-chicago-illinois/){:target="_blank"}.

## The Harder Years Came Later

With Tylenol on its way back, the shareholders had reason to think that the worst was over. The shares against the index in the years after, and up to December 2025 in the third tab:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="1990-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

rebased = prices / prices.loc["1982-09-29"] * 100

# the share price divided by the index: below 100 means the shares did worse than the S&P 500 since 29 September 1982
relative = rebased["JNJ"] / rebased["Benchmark"] * 100

lowest = relative.loc["1982-09-29":].agg(["min", "idxmin"])
back_at_100 = relative.loc["1982-10-06":][relative.loc["1982-10-06":] >= 100].index[0]
before_the_recall = prices.loc["1982-09-29"] / prices.loc["1980-01-02"] - 1

# the third tab: the same ratio to the end of 2025, at the last close of each month, from Yahoo Finance
toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")

long_prices = toolkit.get_historical_data()["Close"]
long_prices.index = long_prices.index.astype(str)

long_rebased = long_prices / long_prices.loc["1982-09-29"] * 100
long_relative = long_rebased["JNJ"] / long_rebased["Benchmark"] * 100
month_ends = long_relative.groupby(long_relative.index.str[:7]).tail(1)
```
{% endcapture %}
{% include ft-chart.html id="tyl-after" src="/assets/data/article-charts.json" label="Share price of Johnson & Johnson and the S&P 500, daily closing prices with 29 September 1982 set to 100, to the end of 1984, and the share price divided by the index from 1980 to 1990 and to 2025" code=code_after mcp="Using Yahoo Finance as the source, what were the closing prices of Johnson & Johnson (JNJ) and the S&P 500 (^GSPC) at the end of each year from 1980 to 2025 when 29 September 1982 is set to 100, and how far was Johnson & Johnson ahead of or behind the index at the end of 1984 and of 2025?" %}

**Two years after the poisonings the shares were worth about half of what they would have been if they had kept up with the index.**

Tylenol is an unlikely cause, since the customers were back by then. Other things had gone wrong. In the spring of 1983 the company withdrew Zomax, a prescription painkiller made by another subsidiary, after [several people had died](https://www.upi.com/Archives/1983/03/05/Five-killed-in-drug-reaction/1351415688400/){:target="_blank"} of what seemed to be allergic reactions to it. This time the problem was the medicine itself. Sales [hardly grew the year after](https://www.sec.gov/Archives/edgar/data/200406/0000950123-94-000687.txt){:target="_blank"}, and the shares had started from a high level, after rising far more than the market in the years before the poisonings. How much each of these mattered can't be read from the prices.

It took until 1990 before the shares had caught up with the index. In the decades after that they moved well ahead, and the lead was at its largest early in 2009, when the financial crisis had pulled down most other shares. Much of it was lost again in the years that followed. In December 2025 the shares had done 28% better than the S&P 500 since the day before the news from Chicago. Tylenol was no longer part of that, because Johnson & Johnson had split off its consumer brands as a separate company, Kenvue, [in 2023](https://www.sec.gov/Archives/edgar/data/1944048/000194404824000057/kvue-20231231.htm){:target="_blank"}.

## It Happened Again in New York

In February 1986 a young woman, Diane Elsroth, died near New York City after taking Tylenol capsules with cyanide in them. They came from [a supermarket in the suburb of Bronxville](https://www.upi.com/Archives/1986/09/18/JJ-out-100-million-for-1982-Tylenol-recall/4622527400000/){:target="_blank"}. A capsule can be pulled apart and filled with something else, and little more than a week later Johnson & Johnson decided to stop selling any medicine in that form without a prescription. The share price in those weeks, and the profits of the years around it in the second tab:

{% capture code_second %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1989-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# both set to 100 on the last close before the death in Yonkers
rebased = prices.loc["1986-01-02":"1986-04-30"] / prices.loc["1986-02-07"] * 100
first_close_back = rebased.loc["1986-02-10":][rebased.loc["1986-02-10":, "JNJ"] >= 100].index[0]

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Total Other Income Expenses", "Net Income"], "1985":"1989"]
change_in_1986 = income["1986"] / income["1985"] - 1
```
{% endcapture %}
{% include ft-chart.html id="tyl-1986" src="/assets/data/article-charts.json" label="Share price of Johnson & Johnson and the S&P 500, daily closing prices with 7 February 1986 set to 100, January to April 1986, and operating income and net income of Johnson & Johnson per year, 1985 to 1989" code=code_second mcp="What were the daily closing prices of Johnson & Johnson (JNJ) and the S&P 500 (^GSPC) from 2 January to 30 April 1986, and what were the operating income and net income of Johnson & Johnson in each year from 1985 to 1989?" %}

**The second recall cost more than the first, and the shares fell less and were back within five weeks.**

Investors had seen the first time that customers return. I think that explains the calmer reaction, and that it also helped them to look past a bad year in the accounts, in which net income fell by almost half. Most of that drop had nothing to do with Tylenol. It came mainly from the company's business in medical scanners, which it [sold to General Electric](https://insights.citeline.com/PS009973/JampJ-WILL-TAKE-450-MIL-PRETAX-CHARGE-AGAINST-FIRST-QUARTER-EARNINGS/){:target="_blank"} that spring after writing down its value. The ordinary business earned more than the year before, and a year later net income was higher than it had been before all this.

## Then and Now: At Bridgestone the Tyre Was the Problem

In the summer of 2000 it was a car part that Americans had doubts about. The tread came off Firestone tyres while people were driving, most often on the Ford Explorer, a best-selling SUV. Firestone belonged to the Japanese company Bridgestone, and in August it [recalled millions of tyres](https://www.upi.com/Archives/2000/08/09/Firestone-to-replace-millions-of-tires/8041965793600/){:target="_blank"}, after the retailer Sears had already stopped selling them. By the end of that year the American road safety regulator [had reports of more than a hundred deaths](https://www.everycrsreport.com/reports/RL30710.html){:target="_blank"}. Bridgestone's share price against the Nikkei 225, the index of the large Japanese companies, and its profits:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["5108.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2005-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on the last close in Tokyo before the recall was announced
rebased = prices / prices.loc["2000-08-08"] * 100
lowest = rebased["5108.T"].loc["2000-08-08":].agg(["min", "idxmin"])
first_close_back = rebased.loc["2000-08-10":][rebased.loc["2000-08-10":, "5108.T"] >= 100].index[0]

income = toolkit.get_income_statement()
income = income.loc[["Operating Income", "Net Income"], "2000":"2005"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="tyl-then-now" src="/assets/data/article-charts.json" label="Share price of Bridgestone and the Nikkei 225, daily closing prices with 8 August 2000 set to 100, January 2000 to December 2005, and operating income and net income of Bridgestone per year in billions of yen, 2000 to 2005" code=code_then_now mcp="What were the daily closing prices of Bridgestone (5108.T) in yen and the Nikkei 225 (^N225) from 4 January 2000 to 30 December 2005, on which day after 8 August 2000 did Bridgestone close lowest, and what were its operating income and net income in each year from 2000 to 2005?" %}

**Bridgestone's shares lost half their value in about a month, and it took five years before they were back.**

Nobody had tampered with these tyres. Firestone and Ford [blamed the design, the way they were made and the way they were used](https://www.everycrsreport.com/reports/RL30710.html){:target="_blank"}, but they did not stay on the same side for long. In the spring of 2001 Firestone [broke with Ford](https://www.govinfo.gov/content/pkg/CHRG-107hhrg73739/html/CHRG-107hhrg73739.htm){:target="_blank"} after a partnership of almost a century, and a day later Ford announced that it would replace millions more of its tyres. The bill for the shareholders kept growing.

The story of Tylenol is often told as a lesson in honesty, and the company did act quickly and openly. However, it also had something that Bridgestone lacked, which is a product that was sound. Once the bottles were sealed, customers had far less reason to stay away, and investors knew within weeks what the recall would cost. So with a recall I would first ask whether the product itself is at fault, and then whether the company can say what the whole thing will cost. These are two companies that differ in more than that, so I would not make it a rule.

### Data and method

**Source:** the daily closing prices of Johnson & Johnson and the S&P 500 from 1980 to 1992 and of Bridgestone and the Nikkei 225 from 2000 to 2005, and the annual income statements of Johnson & Johnson for 1985 to 1989 and of Bridgestone for 2000 to 2005, all from FinancialModelingPrep. The month-end closes of Johnson & Johnson and the S&P 500 from 1980 to 2025 are from Yahoo Finance. The dated events and the company's own figures come from the press reports and filings under Further reading, and from United Press International's reports of [30 September](https://www.upi.com/Archives/1982/09/30/At-least-two-bottles-of-an-over-the-counter-aspirin-substitute/5550402206400/){:target="_blank"}, [1 October](https://www.upi.com/Archives/1982/10/01/Cyanide-laced-Extra-Strength-Tylenol-capsules-were-blamed-Friday-for-killing/2156402292800/){:target="_blank"}, [5 October](https://www.upi.com/Archives/1982/10/05/Tylenol-capsules-tainted-with-strychnine-poisoned-a-man-in/8803402638400/){:target="_blank"} and [11 November 1982](https://www.upi.com/Archives/1982/11/11/Maker-of-Tylenol-reveal-new-packaging/5407405838800/){:target="_blank"}, [5 March 1983](https://www.upi.com/Archives/1983/03/05/Five-killed-in-drug-reaction/1351415688400/){:target="_blank"}, [18 September 1986](https://www.upi.com/Archives/1986/09/18/JJ-out-100-million-for-1982-Tylenol-recall/4622527400000/){:target="_blank"}, and [4](https://www.upi.com/Archives/2000/08/04/Sears-to-drop-Firestone-SUV-tires/3776965361600/){:target="_blank"} and [9 August 2000](https://www.upi.com/Archives/2000/08/09/Firestone-to-replace-millions-of-tires/8041965793600/){:target="_blank"}. The packaging rule is described in the [Federal Register of 18 January 1994](https://www.govinfo.gov/content/pkg/FR-1994-01-18/html/94-1049.htm){:target="_blank"}. Bridgestone's charge of $754 million is quoted from its annual report for 2000 in a [ruling of the US Court of Appeals for the Sixth Circuit](https://caselaw.findlaw.com/court/us-6th-circuit/1000920.html){:target="_blank"}, the events of May 2001 are in a [hearing of the House of Representatives of 19 June 2001](https://www.govinfo.gov/content/pkg/CHRG-107hhrg73739/html/CHRG-107hhrg73739.htm){:target="_blank"}, and the loss of ¥203 billion was [reported by just-auto](https://www.just-auto.com/news/japan-bridgestone-profits-deflated-by-firestone){:target="_blank"} on 22 February 2002.

**How the series is built:** the share prices are adjusted for later share splits and not for dividends, and the indices are price indices. The statements of Johnson & Johnson in this source start in 1985, so the earnings of 1983 and 1984 come from the company's own ten-year summary. Bridgestone reports per calendar year, and the financial year of Johnson & Johnson ends around 31 December.

**What I did to it:** each pair of lines is set to 100 on the last close before the news, which is 29 September 1982, 7 February 1986 and 8 August 2000. The ratio to the index is the rebased share price divided by the rebased index, times 100. The number of shares in 1982 is the charge of $50 million divided by the 27 cents a share the company gave for it, and the market value lost is that number times the fall in the share price in dollars of the time.

**Limits:** the share prices of 1982 are rounded to whole cents after the split adjustment, so the changes in the share price of Johnson & Johnson are given in whole percentages. Without dividends the shares look somewhat worse against themselves over several years, and the comparison with the index in the 1980s is hardly affected because both sides leave them out. Over the four decades to 2025 a difference in dividends adds up, and the ratio doesn't show it. The reasons I give for the size of the fall in 1982 and for the calmer reaction in 1986 are readings and cannot be tested with these numbers. Other sources put the number of recalled bottles at 22 million and Tylenol's market share before the poisonings at 37%, against 31 million and 35% in *Fortune*.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thomas Moore, "[The Fight to Save Tylenol](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}" (*Fortune*, 29 November 1982), written while the outcome was open. Johnson & Johnson, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/200406/0000950123-94-000687.txt){:target="_blank"}" (March 1994), with the summary of operations for 1983 to 1993. Congressional Research Service, "[Firestone Tire Recall: NHTSA, Industry, and Congressional Responses](https://www.everycrsreport.com/reports/RL30710.html){:target="_blank"}" (report RL30710, January 2001).

{% include ft-charts-script.html %}
