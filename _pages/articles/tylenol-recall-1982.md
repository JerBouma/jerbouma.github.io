---
title: "The 1982 Tylenol Recall Cost J&J's Shares Six Weeks"
seo_title: "Tylenol Recall 1982: Johnson & Johnson's Stock and the Cost"
date: 2027-02-09 15:00:00 +0100
last_modified_at: 2027-02-09
permalink: /articles/tylenol-recall-1982
excerpt: "Johnson & Johnson's shares fell 15% in four trading days after the Tylenol poisonings of 1982 and were back within six weeks. Two years later they had halved against the S&P 500, for other reasons."
description: "The 1982 Tylenol recall in numbers: Johnson & Johnson's shares fell 15% in four trading days, recovered in six weeks and the recall cost $50 million after tax."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Seven people died from poisoned Tylenol capsules and Johnson & Johnson took 31 million bottles off the shelves. The share price shows how quickly investors expected the customers to come back, and how little that said about the years after."
key_points:
  - "Johnson & Johnson's shares fell 15% between 29 September and 5 October 1982, about $1.3 billion of market value, against a recall charge of $50 million after tax."
  - "The shares were back at their level of 29 September on 8 November 1982, after 28 trading days, and Tylenol's market share went from 35% to 7% and back to nearly 29% within a year."
  - "The recovery said little about the years after: on 16 October 1984 the shares stood at 49% of where the S&P 500 would have put them, and they caught up with the index only in June 1990."
cover:
  image: /assets/images/articles/tylenol-recall-1982/cover.jpg
  alt: "Blue and green medicine capsules spilling out of an orange plastic pill bottle that lies on its side on a white surface."
  credit: "Capsules spilling from a bottle, NIAID, CC BY 2.0 (Wikimedia Commons, cropped and background extended)"
  link: "https://commons.wikimedia.org/wiki/File:Capsules_Spilling_from_Bottle_(34356373370).jpg"
  position: "50% 55%"
  creator: "NIAID"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

Johnson & Johnson's shares closed 15% lower on 5 October 1982 than on 29 September, four trading days earlier. In those days seven people in the Chicago area had died after taking Tylenol capsules that someone had filled with cyanide, and the company had decided to take every Tylenol capsule in the United States out of the shops.

What did the recall cost the shareholders, and for how long? The shares were back at their level of 29 September on 8 November 1982, within six weeks, and the recall itself cost $50 million after tax. The larger loss came later and had other causes, because by October 1984 the shares had halved against the S&P 500. In a recall, the share price shows whether investors expect the customers to come back long before the accounts do. I follow Johnson & Johnson through its daily share price against the S&P 500 from 1980 to 2025, its annual statements for 1985 to 1989, and the press reports and filings of those years.

## The Shares Fell 15% and Were Back in Six Weeks

Tylenol was the best-selling pain reliever in the United States, with 35% of the market, and it was made by McNeil Consumer Products, a subsidiary of Johnson & Johnson. *Fortune* estimated in November 1982 that it brought in 7% of the group's sales and 15% to 20% of its profits.

The seven deaths fell between 29 September and 1 October 1982. On 30 September the medical examiner of Cook County made the link with Extra-Strength Tylenol capsules public, and McNeil recalled a first lot of 93,000 bottles that day. On 5 October it withdrew all Tylenol capsules in the country, which according to *Fortune* came to 31 million bottles with a retail value of over $100 million. The share price and the S&P 500 in those weeks, both set to 100 on the last close before the news:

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

**The shares fell 6% on 30 September and stood 15% below their close of 29 September on 5 October, while the S&P 500 was 0.3% higher.** On 6 October 52.0 million shares changed hands, counted in the shares that exist after the later splits. That is 17 times the 3.1 million of a median day between January and September.

The company put the cost of the recall at $100 million before tax and [booked $50 million after tax](https://www.upi.com/Archives/1982/10/28/The-national-withdrawal-of-Tylenol-capsules-reduced-Johnson/7385404625600/){:target="_blank"}, or 27 cents a share, in the third quarter. That charge per share points to about 185 million shares, so the fall of about $7 a share took roughly $1.3 billion off the market value, which is 26 times the charge. The recall explains a small part of the fall. My reading is that most of it was the chance that a product with 15% to 20% of the profits would not come back, and the share price can't confirm that.

The shares closed above their level of 29 September again on 8 November 1982, after 28 trading days. Three days later, on 11 November, the chairman, James Burke, presented the new package with three seals, and the company handed out coupons of $2.50 towards a new bottle. The Food and Drug Administration made tamper-resistant packaging mandatory for most over-the-counter medicines with a rule of 5 November 1982.

The customers followed within a year. According to [*Time*](https://time.com/archive/6697900/tylenols-miracle-comeback){:target="_blank"}, Tylenol's share of the market fell to 7% from 35% and was back at nearly 29% in October 1983.

A note of caution is due about the six weeks, because the S&P 500 was 15.5% higher on 8 November than on 29 September, in the rally that followed [the fall in interest rates from their 1981 high](/articles/volcker-shock-1979). Against the index the shares were 12.8% behind on that day and 6.9% behind at the end of 1982.

## Two Years Later the Shares Had Halved Against the Index

The recovery ended on 4 January 1983, when the shares closed 11% above their level of 29 September 1982. From there they fell for a year and a half while the market rose. The shares and the index to the end of 1984, and the shares divided by the index over the whole decade and, in the third tab, up to December 2025:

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

**On 16 October 1984 the shares were 34% below their close of 29 September 1982 and the S&P 500 was 35.5% above it, which puts the shares at 49% of where the index would have taken them.** Their lowest close came on 19 July 1984, at 39% below the level of before the poisonings, against the 15% of October 1982.

Tylenol does not explain this, as far as the numbers go, because the brand had most of its market back by October 1983. Other things went wrong. On 4 March 1983 another subsidiary withdrew the prescription painkiller Zomax after five deaths from allergic reactions, and the shares fell 4% that day. Net earnings were $489 million in 1983 and $515 million in 1984, according to the ten-year summary in the company's annual report, on sales that grew 2.5% in 1984.

The starting point matters as well. Between 2 January 1980 and 29 September 1982 the shares had risen 80% and the S&P 500 15%, so a lot of growth was in the price on the day before the news. The data shows the timing of the fall and can't split it between these causes.

The shares closed below their level of 29 September 1982 for the last time on 23 October 1985. Against the index it took far longer: the ratio in the second tab was back at 100 on 28 June 1990. The six weeks after the recall were a good guide to what would happen to Tylenol, and they say little about the shares of the group in the seven years that followed.

After the spring of 2000 the shares pulled far ahead of the index and later gave most of that lead back. At the end of January 2009, after the stock market had fallen in the financial crisis, the ratio was 295, and at the end of 2024 it was 104. In December 2025 it was 128, which means the shares had done 28% better than the S&P 500 since the day before the news. By then Tylenol belonged to another company, because Johnson & Johnson had completed the separation of Kenvue, its consumer health business, [in August 2023](https://www.sec.gov/Archives/edgar/data/1944048/000194404824000057/kvue-20231231.htm){:target="_blank"}.

## The Second Poisoning Cost More and Moved the Shares Less

On 8 February 1986 a woman died in Yonkers, New York, after taking Extra-Strength Tylenol capsules laced with cyanide. On 17 February Johnson & Johnson decided to stop selling over-the-counter medicines in capsules altogether. It put the cost at $150 million before tax, against $100 million in 1982. The share price in those weeks, and the profit of the years around it:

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

**The shares fell 11% between 7 and 14 February 1986, against 15% in 1982, and were back at their level of 7 February on 14 March, after 24 trading days.** The S&P 500 rose 2.4% in that week. The 8% fall of 14 February was the fourth largest of any day between 1980 and 1992, and three of the larger ones belong to the market falls of October 1987 and October 1989.

The accounts of 1986 look far worse than the share price did. Net income fell 46.3% to $329.5 million, and in the same year operating income rose 17.1% to $983.6 million on revenue that was 9.1% higher. The difference is a line of $592.8 million of other expenses below operating income.

The capsules were a quarter of that. According to the trade publication [the Pink Sheet](https://insights.citeline.com/PS009973/JampJ-WILL-TAKE-450-MIL-PRETAX-CHARGE-AGAINST-FIRST-QUARTER-EARNINGS/){:target="_blank"}, the company also took $450 million before tax for writing down and selling its medical imaging business, which made $600 million before tax in the first quarter and the first quarterly loss in its history. A year later net income was $833 million.

Investors had seen in 1982 that the customers came back. That is my reading of why a larger charge moved the shares less the second time, and of why they looked through a year in which net income almost halved.

## Then and Now: Bridgestone Needed Five Years

On 9 August 2000 Bridgestone's American subsidiary Firestone announced in Washington that it would recall 6.5 million tyres after reports of treads that came off, about two-thirds of them on the Ford Explorer. The retailer Sears had stopped selling the tyres five days earlier. By 6 December 2000 the American road safety regulator had received reports of 148 deaths, according to a report of the Congressional Research Service. The share price in Tokyo against the Nikkei 225, and the profit of the years after:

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

**Bridgestone's shares lost 51.0% between 8 August and 11 September 2000 and closed at their level of 8 August again on 1 August 2005, five years later.** At the low of 17 September 2001 they were 63.7% down, with the Nikkei 225 down 39.9%. Johnson & Johnson had needed 28 trading days.

The accounts show why the market did not look through this one. Bridgestone's net income fell 80% in 2000, to ¥17.7 billion, and was ¥17.4 billion in 2001. It took until 2003 to reach ¥88.7 billion. After the first charge, of $754 million for replacing the tyres, more followed. On 21 May 2001 Firestone ended its supply relationship with Ford, a day later Ford said it would replace another 13 million Firestone tyres, and Bridgestone booked a further loss of ¥203 billion on its American business that year.

The two companies differed in what the recall said about the product. At Johnson & Johnson a criminal had tampered with a product that was sound, the company put a number on the cost within four weeks, and that number held. At Bridgestone the product had failed, the claims and the lost customer could not be counted in August 2000, and each later charge showed that the earlier one had been too low.

For a recall I would therefore read three things before the share price: the charge against a year's profit, whether the company calls the charge final, and the market share of the product in the quarters after. At Johnson & Johnson the charge of $50 million compared with net earnings of $146.5 million in the third quarter of 1982 alone, and the market share was back within a year. None of the three says what the shares are worth, because Johnson & Johnson passed all three and its shares still halved against the index in the two years that followed.

### Data and method

**Source:** the daily closing prices of Johnson & Johnson and the S&P 500 from 1980 to 1992 and of Bridgestone and the Nikkei 225 from 2000 to 2005, and the annual income statements of Johnson & Johnson for 1985 to 1989 and of Bridgestone for 2000 to 2005, all from FinancialModelingPrep. The month-end closes of Johnson & Johnson and the S&P 500 from 1980 to 2025 are from Yahoo Finance. The dated events and the company's own figures come from the press reports and filings under Further reading, and from United Press International's reports of [30 September](https://www.upi.com/Archives/1982/09/30/At-least-two-bottles-of-an-over-the-counter-aspirin-substitute/5550402206400/){:target="_blank"}, [1 October](https://www.upi.com/Archives/1982/10/01/Cyanide-laced-Extra-Strength-Tylenol-capsules-were-blamed-Friday-for-killing/2156402292800/){:target="_blank"}, [5 October](https://www.upi.com/Archives/1982/10/05/Tylenol-capsules-tainted-with-strychnine-poisoned-a-man-in/8803402638400/){:target="_blank"} and [11 November 1982](https://www.upi.com/Archives/1982/11/11/Maker-of-Tylenol-reveal-new-packaging/5407405838800/){:target="_blank"}, [5 March 1983](https://www.upi.com/Archives/1983/03/05/Five-killed-in-drug-reaction/1351415688400/){:target="_blank"}, [18 September 1986](https://www.upi.com/Archives/1986/09/18/JJ-out-100-million-for-1982-Tylenol-recall/4622527400000/){:target="_blank"}, and [4](https://www.upi.com/Archives/2000/08/04/Sears-to-drop-Firestone-SUV-tires/3776965361600/){:target="_blank"} and [9 August 2000](https://www.upi.com/Archives/2000/08/09/Firestone-to-replace-millions-of-tires/8041965793600/){:target="_blank"}. The packaging rule is described in the [Federal Register of 18 January 1994](https://www.govinfo.gov/content/pkg/FR-1994-01-18/html/94-1049.htm){:target="_blank"}. Bridgestone's charge of $754 million is quoted from its annual report for 2000 in a [ruling of the US Court of Appeals for the Sixth Circuit](https://caselaw.findlaw.com/court/us-6th-circuit/1000920.html){:target="_blank"}, the events of May 2001 are in a [hearing of the House of Representatives of 19 June 2001](https://www.govinfo.gov/content/pkg/CHRG-107hhrg73739/html/CHRG-107hhrg73739.htm){:target="_blank"}, and the loss of ¥203 billion was [reported by just-auto](https://www.just-auto.com/news/japan-bridgestone-profits-deflated-by-firestone){:target="_blank"} on 22 February 2002.

**How the series is built:** the share prices are adjusted for later share splits and not for dividends, and the indices are price indices. The statements of Johnson & Johnson in this source start in 1985, so the earnings of 1983 and 1984 come from the company's own ten-year summary. Bridgestone reports per calendar year, and the financial year of Johnson & Johnson ends around 31 December.

**What I did to it:** each pair of lines is set to 100 on the last close before the news, which is 29 September 1982, 7 February 1986 and 8 August 2000. The ratio to the index is the rebased share price divided by the rebased index, times 100. The number of shares in 1982 is the charge of $50 million divided by the 27 cents a share the company gave for it, and the market value lost is that number times the fall in the share price in dollars of the time.

**Limits:** the share prices of 1982 are rounded to whole cents after the split adjustment, so the changes in the share price of Johnson & Johnson are given in whole percentages. Without dividends the shares look somewhat worse against themselves over several years, and the comparison with the index in the 1980s is hardly affected because both sides leave them out. Over the four decades to 2025 a difference in dividends adds up, and the ratio doesn't show it. The reasons I give for the size of the fall in 1982 and for the calmer reaction in 1986 are readings and cannot be tested with these numbers. Other sources put the number of recalled bottles at 22 million and Tylenol's market share before the poisonings at 37%.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Thomas Moore, "[The Fight to Save Tylenol](https://fortune.com/article/the-fight-to-save-tylenol-fortune-1982/){:target="_blank"}" (*Fortune*, 29 November 1982), written while the outcome was open. Johnson & Johnson, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/200406/0000950123-94-000687.txt){:target="_blank"}" (March 1994), with the summary of operations for 1983 to 1993. Congressional Research Service, "[Firestone Tire Recall: NHTSA, Industry, and Congressional Responses](https://www.everycrsreport.com/reports/RL30710.html){:target="_blank"}" (report RL30710, January 2001).

{% include ft-charts-script.html %}
