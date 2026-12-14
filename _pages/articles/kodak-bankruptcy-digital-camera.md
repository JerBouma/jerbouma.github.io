---
title: "Kodak's Bankruptcy: It Went Digital and Lost the Profit"
date: 2027-08-24 15:00:00 +0200
last_modified_at: 2027-08-24
permalink: /articles/kodak-bankruptcy-digital-camera
excerpt: "Kodak's digital sales went from $3.0 billion in 2002 to $7.8 billion in 2005 and passed those of film. With total sales back at the level of 2000, it made $2 billion less gross profit."
description: "Kodak's bankruptcy and the digital camera in numbers: digital sales passed film in 2005, yet gross profit fell $2 billion and patents covered the losses."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Kodak is remembered as the company that invented the digital camera and then ignored it. Its annual reports show a company that did switch to digital, and found much less profit there."
key_points:
  - "Kodak's digital sales went from $3.0 billion in 2002 to $7.8 billion in 2005, when they were 54% of the total and larger than those of film and other traditional products."
  - "Its sales were slightly higher in 2005 than in 2000, but gross profit fell from $5.6 billion to $3.7 billion, because the gross margin went from 40% to 26%."
  - "Without patent licences, the consumer digital business lost between $400 million and $560 million in every year from 2008 to 2011. Kodak filed for bankruptcy on 19 January 2012."
cover:
  image: /assets/images/articles/kodak-bankruptcy-digital-camera/cover.jpg
  alt: "A brick film factory with a tall white chimney, pipes and tanks behind an empty, overgrown lot under a blue sky with clouds."
  credit: "The Kodak factory in Harrow, London, cropped from a photo by Robert Cutts, 3 December 2011, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:The_Kodak_Factory,_Harrow_(6448693205).jpg"
  position: "50% 15%"
  creator: "Robert Cutts"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

Kodak sold $7.8 billion of digital products in 2005, more than two and a half times as much as in 2002. For the first time in its history they brought in more than film, paper and everything else that came from the darkroom.

So why did the company that built the first digital camera go bankrupt on 19 January 2012? Its sales in 2005 were slightly higher than in 2000, but it kept $2 billion less of them as gross profit. The new products sold well and earned far less than the old ones. This is a useful case for anyone who follows a company in transition, because the share of sales from new products is the number such a company likes to show, and it says little about what those sales are worth. I use Kodak's annual reports for 1999 to 2011, next to its yearly statements from 1985.

## Profit Peaked 25 Years After the First Digital Camera

Steve Sasson, an engineer at Kodak, built the first portable digital camera in 1975. For the next 25 years that did the company no harm at all. Kodak's net income per year, with its highest bar in 2000 and its sales in the second tab:

{% capture code_history %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["KODK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2004-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T / 1e6
income.index = income.index.astype(str)

# from 2005 as Kodak published them, in millions of dollars (Form 10-K for 2005, 2007 and 2011)
reported = pd.DataFrame(
    {"Revenue": [14268, 10568, 10301, 9416, 7609, 7167, 6022], "Net Income": [-1362, -601, 676, -442, -210, -687, -764]},
    index=[str(year) for year in range(2005, 2012)],
)
history = pd.concat([income[["Revenue", "Net Income"]], reported])

# paid to shareholders from 1996 to 2000, next to the free cash flow
cash_flow = toolkit.get_cash_flow_statement().T / 1e6
cash_flow.index = cash_flow.index.astype(str)
paid = cash_flow.loc["1996":"2000", ["Common Dividends Paid", "Common Stock Purchased", "Free Cash Flow"]].sum()
```
{% endcapture %}
{% include ft-chart.html id="kdk-history" src="/assets/data/article-charts.json" label="Net income and net sales of Eastman Kodak in billions of dollars per year, 1985 to 2011" code=code_history mcp="What were the revenue and net income of Eastman Kodak (KODK) in each year from 1985 to 2004, in US dollars?" %}

**Kodak earned $1.4 billion in each of the years 1998, 1999 and 2000, and the $1,407 million of 2000 was its highest net income between 1985 and 2011.** Film was a wonderful product for its owner. It was hard to make, so only Fujifilm and Agfa-Gevaert could compete at scale, and customers had to buy it again after every 36 pictures.

The profits of the good years were also paid out. From 1996 to 2000 Kodak spent $7.2 billion on dividends and its own shares, while its free cash flow over those five years was $3.0 billion. Its debt went from $1.3 billion to $3.4 billion in the same period. [Nokia did something similar](/articles/nokia-decline-smartphones) just before its own market changed.

Kodak's managers did know what was coming. Willy Shih, who ran its consumer digital business from 1997 to 2003, wrote later that they were "acutely aware of the approaching storm" and constantly tracked how fast digital was replacing film. He has a side in this story, of course, but the sales figures support him.

## Digital Sales Passed Film in 2005

The volume of film sold to American consumers fell by about 3% in 2002, 8% in 2003, 18% in 2004 and 25% in 2005. Kodak grew its digital sales faster than that. The two halves of the company, with the lead changing in 2005:

{% capture code_digital %}
```python
# pip install pandas
import pandas as pd

# net sales in millions of dollars, Kodak's Form 10-K for 2004 (2002), 2005 (2003 to 2005) and 2006 (2006)
sales = pd.DataFrame(
    {"Digital": [2963, 3978, 5532, 7757, 7736], "Traditional": [9564, 8931, 7985, 6511, 5538]},
    index=range(2002, 2007),
)
digital_share = sales["Digital"] / sales.sum(axis=1)
growth_to_2005 = sales.loc[2005] / sales.loc[2002]
```
{% endcapture %}
{% include ft-chart.html id="kdk-digital" src="/assets/data/article-charts.json" label="Kodak's net sales of digital and traditional products in billions of dollars per year, 2002 to 2006" code=code_digital mcp="What were the revenue and gross margin of Eastman Kodak (KODK) in each year from 2000 to 2004?" %}

**Digital products went from 24% of sales in 2002 to 54% in 2005.** Between those two years Kodak lost $3.1 billion of traditional sales and gained $4.8 billion of digital ones. In the United States it sold more digital cameras than anyone else in 2004, with a market share of 22% according to the research firm IDC.

Part of this growth was bought. In 2005 Kodak took over Creo and the other half of Kodak Polychrome Graphics, which both supply commercial printers, and that division accounts for $1.4 billion of the $2.2 billion that digital sales grew that year. Still, anyone who looked only at the mix of sales would have called the transition a success.

## The Same Sales Earned $2 Billion Less

A digital camera is made of parts that any electronics company can buy, and its owner doesn't need film. Kodak's gross margin, which is what is left of each dollar of sales after the cost of making the product, shows what that means:

{% capture code_margin %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

# millions of dollars, Kodak's Form 10-K for 2002 (2000 to 2002), 2005 (2003 to 2005), 2007, 2009 and 2011
kodak = pd.DataFrame(
    {
        "Net sales": [13994, 13229, 12835, 12909, 13517, 14268, 10568, 10301, 9416, 7609, 7167, 6022],
        "Gross profit": [5619, 4568, 4610, 4158, 3935, 3651, 2409, 2516, 2169, 1759, 1946, 887],
    },
    index=range(2000, 2012),
)
kodak["Gross margin"] = kodak["Gross profit"] / kodak["Net sales"]

# the change in gross profit from 2000 to 2005, split into margin and sales
start, end = kodak.loc[2000], kodak.loc[2005]
from_margin = (end["Gross margin"] - start["Gross margin"]) * end["Net sales"]
from_sales = (end["Net sales"] - start["Net sales"]) * start["Gross margin"]

# to 2025: 2012 from the Form 10-K for 2012, from 2013 the statements of the company that came out of bankruptcy
toolkit = Toolkit(["KODK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")
later = toolkit.get_income_statement().T.loc[:, ["Revenue", "Gross Profit"]] / 1e6
later.index = later.index.astype(str).astype(int)
later = later.set_axis(["Net sales", "Gross profit"], axis=1)
report_2012 = pd.DataFrame({"Net sales": [4114], "Gross profit": [591]}, index=[2012])
to_2025 = pd.concat([kodak[["Net sales", "Gross profit"]], report_2012, later])
to_2025["Gross margin"] = to_2025["Gross profit"] / to_2025["Net sales"]

# the first two tabs stop at 2011
first_tabs = to_2025.loc[2000:2011]
```
{% endcapture %}
{% include ft-chart.html id="kdk-margin" src="/assets/data/article-charts.json" label="Kodak's gross margin, and its gross profit in billions of dollars, per year, 2000 to 2011, and its gross margin to 2025" code=code_margin mcp="What was the gross margin of Eastman Kodak (KODK) in each year from 2000 to 2025?" %}

**In 2000 Kodak sold $14.0 billion and kept 40% of it as gross profit, and in 2005 it sold $14.3 billion and kept 26%.** Gross profit went from $5.6 billion to $3.7 billion. The slightly higher sales added $0.1 billion and the lower margin took away $2.1 billion, so the whole decline came from the margin.

That gross profit had to pay for a company built around film. Kodak employed 80,650 people at the end of 1999 and still 51,100 at the end of 2005, and the years in between are full of restructuring costs. Shih describes why this is so hard: film is coated in very large batches, and when volumes drop, the cost per roll goes up. Prices of both film and cameras were falling as well, and I can't separate that from the change in products with these figures.

The company that came out of bankruptcy was far smaller than the one of 2000. In 2025 Kodak sold $1.07 billion and kept $232 million of it as gross profit, a gross margin of 22% compared with 40% in 2000.

## Patents Paid for the Digital Business

Did digital start to earn money once film was small? Kodak reported the two separately, and one part of the digital business did very well. The earnings of consumer digital split into patent licences and everything else, with film in the second tab:

{% capture code_patents %}
```python
# pip install pandas
import pandas as pd

# earnings before interest, taxes and restructuring in millions of dollars, Kodak's Form 10-K for 2009 and 2011
segments = pd.DataFrame(
    {"Film": [281, 196, 187, 91, 34], "Consumer digital": [-17, -177, -10, 278, -349]},
    index=range(2007, 2012),
)

# non-recurring patent licences: 2.3% and 2.4% of net sales in 2007 and 2008, in dollars after that
segments["Patent licences"] = [0.023 * 10301, 0.024 * 9416, 435, 838, 64]
segments["Everything else"] = segments["Consumer digital"] - segments["Patent licences"]
total = segments.loc[2008:2011].sum()
```
{% endcapture %}
{% include ft-chart.html id="kdk-patents" src="/assets/data/article-charts.json" label="Earnings of Kodak's consumer digital business, split into patent licences and everything else, and of its film business, in millions of dollars per year, 2007 to 2011" code=code_patents mcp="What were the operating income and net income of Eastman Kodak (KODK) in each year from 2007 to 2009?" %}

In 2010 the consumer digital business reported a profit of $278 million, its only one in these five years. That year included $838 million from licensing its digital imaging patents. **Without the patents, the business lost between $400 million and $560 million in every year from 2008 to 2011, or $1.8 billion in total.** Some of that was a choice, because Kodak was spending heavily to enter the market for inkjet printers.

Film, the business that was disappearing, made a profit in each of these years, although it went from $281 million in 2007 to $34 million in 2011. So Kodak's digital inventions did pay in the end, but mostly when other companies used them.

Patent income has an awkward property, which is that it arrives in large one-off deals. In 2011 the licences brought in $82 million for the whole company, a tenth of the year before, and the loss was visible to everyone.

## The Shares Fell 99% and the Cash Ran Out

Investors had started to leave long before that. The highest and lowest share price in each quarter, with cash flow and cash in the other tabs:

{% capture code_cash %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["KODK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-01-01", end_date="2011-12-31", enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T / 1e6
cash_flow.index = cash_flow.index.astype(str)
balance = toolkit.get_balance_sheet_statement().T / 1e6
balance.index = balance.index.astype(str)
operating = cash_flow["Cash Flow from Operations"]
cash = balance["Cash and Short Term Investments"]
used_2008_to_2011 = operating.loc["2008":"2011"].sum()

# highest and lowest share price of each quarter, first to fourth, Kodak's Form 10-K for 1999 to 2011
high = {
    1998: [67.75, 76.1875, 88.9375, 85.25], 1999: [80.375, 79.8125, 78.25, 77.5], 2000: [67.50, 63.63, 65.69, 48.50],
    2001: [46.65, 49.95, 47.38, 36.10], 2002: [34.30, 35.49, 32.36, 38.48], 2003: [41.08, 32.46, 30.10, 25.83],
    2004: [31.55, 27.44, 33.50, 34.74], 2005: [35.19, 33.10, 29.24, 25.14], 2006: [30.91, 28.68, 23.87, 27.57],
    2007: [27.08, 30.20, 29.29, 29.60], 2008: [22.03, 19.60, 17.71, 15.68], 2009: [7.66, 4.57, 6.82, 4.74],
    2010: [6.94, 9.08, 5.11, 5.95], 2011: [5.85, 3.81, 3.44, 1.63],
}
low = {
    1998: [57.9375, 62.75, 72.8125, 70], 1999: [62.3125, 60.8125, 68.25, 56.625], 2000: [53.31, 53.19, 39.75, 35.31],
    2001: [38.19, 37.76, 30.75, 24.40], 2002: [25.58, 28.15, 26.30, 25.60], 2003: [26.88, 26.99, 20.39, 20.43],
    2004: [24.25, 24.55, 24.75, 28.93], 2005: [30.87, 24.63, 23.97, 20.77], 2006: [23.49, 22.49, 18.93, 21.93],
    2007: [22.41, 22.54, 24.71, 21.42], 2008: [16.31, 12.20, 12.80, 5.83], 2009: [2.01, 2.44, 2.65, 3.26],
    2010: [4.12, 4.33, 3.49, 3.84], 2011: [2.90, 2.75, 0.54, 0.62],
}
prices = pd.DataFrame({"High": pd.DataFrame(high).T.stack(), "Low": pd.DataFrame(low).T.stack()})
fall = prices["Low"].min() / prices["High"].max() - 1
```
{% endcapture %}
{% include ft-chart.html id="kdk-cash" src="/assets/data/article-charts.json" label="Kodak's highest and lowest share price per quarter, 1998 to 2011, and its cash flow from operations and cash at the end of the year in billions of dollars, 2001 to 2011" code=code_cash mcp="What were the cash flow from operations and the cash and short-term investments of Eastman Kodak (KODK) in each year from 2001 to 2011?" %}

The shares reached $88.94 in the third quarter of 1998 and $0.54 in the third quarter of 2011, a fall of 99%. In 2000, the year of the highest profit, the price was already down 60% at its lowest. It then stayed mostly between $20 and $40 from 2002 to 2007, the years in which the operations still brought in cash.

**That ended in 2008: over the next four years the operations used $1.2 billion more cash than they brought in.** The $2.35 billion Kodak had received for its Health Group in 2007 helped it through, and at the end of 2007 it held $2.9 billion. Four years later $861 million was left, next to $1.5 billion of debt and $3.1 billion of obligations for pensions and other benefits of retired employees. Kodak had made many of those promises when it was a much larger employer than the 17,100 people it had left.

In July 2011 Kodak put its digital imaging patents up for sale, and it hadn't found a buyer when it filed for bankruptcy six months later. They were sold on 1 February 2013 for $527 million, which is less than the licences had brought in during 2010 alone. Kodak left bankruptcy on 3 September 2013 as a much smaller company that mainly served commercial printers.

## Then and Now: Garmin's New Products Earned More

On 28 October 2009 Google announced free turn-by-turn navigation on phones, and the shares of Garmin fell 16% that day. Garmin made navigation devices for cars, which were 73% of its sales in 2008. Like Kodak, it saw its main product become a feature of something else. Its sales of car navigation and of everything else from 2007 to 2019, with the gross margin and the share price in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["GRMN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2019-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)
rebased = prices / prices.loc["2007-10-29"] * 100
change_on_the_day = prices["GRMN"].pct_change().loc["2009-10-28"]

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
gross_margin = income["Gross Profit"] / income["Revenue"]

# net sales in millions of dollars, Garmin's Form 10-K for 2009, 2012, 2015, 2018 and 2019
sales = pd.DataFrame(
    {
        "Car navigation": [2342.2, 2538.4, 2054.1, 1668.9, 1590.6, 1492.4, 1302.3, 1240.4, 1048.1, 909.7, 785.1, 634.2, 548.1],
        "Total": [3180.3, 3494.1, 2946.4, 2689.9, 2758.6, 2715.7, 2631.9, 2870.7, 2820.3, 3045.8, 3121.6, 3347.4, 3757.5],
    },
    index=range(2007, 2020),
)
sales["Everything else"] = sales["Total"] - sales["Car navigation"]
change = sales.loc[2019] / sales.loc[2008]
```
{% endcapture %}
{% include ft-chart.html id="kdk-then-now" src="/assets/data/article-charts.json" label="Garmin's net sales of car navigation and of everything else in billions of dollars and its gross margin per year, 2007 to 2019, and its share price against the S&P 500, weekly, with 29 October 2007 set to 100" code=code_then_now mcp="What were the closing prices of Garmin (GRMN) on 29 October 2007, 27 October 2009, 28 October 2009 and 31 December 2019, and what was its gross margin in each year from 2007 to 2019?" %}

Garmin lost 78% of its car navigation sales between 2008 and 2019. But the sales of everything else, such as sports watches and equipment for boats and aircraft, went from $1.0 billion to $3.2 billion. **Garmin's gross margin rose from 44% to 59% in the same period, so each dollar of new sales was worth more than the one it replaced.**

Shareholders still needed patience. Garmin closed 2019 at $97.56, 21% below its high of October 2007, while the S&P 500 had doubled. The comparison isn't entirely fair to Kodak either. Garmin was much smaller, it already made these other products in 2008, and it didn't have a century of pensions to pay.

For a company that replaces its main product I would therefore put gross profit next to the share of sales from new products. At Kodak that share passed 50% while gross profit had fallen by a third in five years. At Garmin both went up. I would also take licences and other one-off income out of the new business before judging it. If Kodak's digital products had earned even a small profit without the patents, I'd have to read its story differently, but between 2007 and 2011 there was no such year.

### Data and method

**Source:** Kodak's yearly statements up to 2004 and from 2013, its cash flow and cash, and the prices and statements of Garmin are from FinancialModelingPrep. Digital and traditional sales, segment earnings, patent licences, share prices, film volumes and employees are from Kodak's annual reports on Form 10-K for [1999](https://www.sec.gov/Archives/edgar/data/31235/000003123500000004/0000031235-00-000004.txt){:target="_blank"}, [2001](https://www.sec.gov/Archives/edgar/data/31235/000003123502000002/ek10-k2001.txt){:target="_blank"}, [2002](https://www.sec.gov/Archives/edgar/data/31235/000003123503000017/ek10k0212.txt){:target="_blank"}, [2004](https://www.sec.gov/Archives/edgar/data/31235/000120677405000535/ek910724.htm){:target="_blank"}, [2005](https://www.sec.gov/Archives/edgar/data/31235/000120677406000357/ek111562.htm){:target="_blank"}, [2006](https://www.sec.gov/Archives/edgar/data/31235/000120677407000543/kodak_10k.htm){:target="_blank"}, [2007](https://www.sec.gov/Archives/edgar/data/31235/000120677408000374/kodak_10k.htm){:target="_blank"}, [2009](https://www.sec.gov/Archives/edgar/data/31235/000003123510000038/ek2009_10k.htm){:target="_blank"}, [2011](https://www.sec.gov/Archives/edgar/data/31235/000003123512000036/ek2011_10k.htm){:target="_blank"} and [2012](https://www.sec.gov/Archives/edgar/data/31235/000119312513101202/d495783d10k.htm){:target="_blank"}. The end of the bankruptcy is in the one for [2013](https://www.sec.gov/Archives/edgar/data/31235/000119312514106388/d693724d10k.htm){:target="_blank"}, and the price of the patents is from [Printing Impressions](https://www.piworld.com/article/sales-enables-kodak-repay-much-its-initial-debtor-in-process-loan/){:target="_blank"} (8 February 2013). Garmin's segments are from its Form 10-K for [2009](https://www.sec.gov/Archives/edgar/data/1121788/000114420410009642/v175216_10k.htm){:target="_blank"}, [2012](https://www.sec.gov/Archives/edgar/data/1121788/000114420413011527/v332085_10k.htm){:target="_blank"}, [2015](https://www.sec.gov/Archives/edgar/data/1121788/000161577416004243/s102606_10k.htm){:target="_blank"}, [2018](https://www.sec.gov/Archives/edgar/data/1121788/000161577419002739/s116041_10k.htm){:target="_blank"} and [2019](https://www.sec.gov/Archives/edgar/data/1121788/000156459020005133/grmn-10k_20191228.htm){:target="_blank"}, and Google's announcement is from [CNBC](https://www.cnbc.com/id/33532163){:target="_blank"} (29 October 2009).

**How the series is built:** Kodak kept selling and regrouping businesses, and restated its older figures each time. I use the figures from the report closest to each year, so sales and profit are what investors saw at the time. From 2006 the Health Group is left out, except in the chart of digital and traditional sales. The gross margin up to 2025 takes 2012 from the report for that year and the years from 2013 from the statements.

**What I did to it:** the change in gross profit from 2000 to 2005 is split into the change in margin times the sales of 2005, and the change in sales times the margin of 2000. The consumer digital business without patents is its reported earnings minus the licences Kodak calls non-recurring. Garmin and the S&P 500 are set to 100 on 29 October 2007.

**Limits:** daily prices of the old Kodak shares aren't in the source, so I can't compare them with an index day by day. Subtracting the licences in full leaves out the costs of obtaining them, and these licences exist because of the research that went into the products, so the business without them is a rough estimate. Kodak's definition of digital is its own and includes medical and printing equipment.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the figures from the annual reports written out in it. The MCP button has a question that returns the statements and prices of the companies. Digital sales, segments and patent income are only in the reports.

**Further reading:** Willy Shih, "[The Real Lessons From Kodak's Decline](https://sloanreview.mit.edu/article/the-real-lessons-from-kodaks-decline/){:target="_blank"}" (MIT Sloan Management Review, 2016), on why scaling down a film factory is harder than building one. Natalya Vinokurova and Rahul Kapoor, "[Kodak's Surprisingly Long Journey towards Strategic Renewal](https://web-docs.stern.nyu.edu/management/strategyscience/Kodaks_Surprisingly_Long_Journey.pdf){:target="_blank"}" (working paper, 2022), on the decades of digital work inside the company, including Sasson's camera.

{% include ft-charts-script.html %}
