---
title: "Infosys and Indian IT Outsourcing: Sales Up Seventyfold"
seo_title: "Infosys and Indian IT Outsourcing: Growth and Margins, 1999 to 2015"
date: 2032-12-07 15:00:00 +0100
last_modified_at: 2033-08-02
permalink: /articles/infosys-indian-it-outsourcing
excerpt: "Infosys listed on Nasdaq in March 1999 with revenue of about $120 million. By the year to March 2015 it sold $8.7 billion, about seventy times as much, and kept a quarter or more of it as operating profit."
description: "Infosys from its 1999 Nasdaq listing to 2015: how Indian IT outsourcing grew revenue seventyfold at margins twice Accenture's, the share price, and EPAM in 2022."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 1999 a software company from Bangalore sold shares in America for the first time. It made its money from a simple gap: an engineer in India cost a fraction of one in the United States, and the work could be sent down a phone line."
cover:
  image: /assets/images/articles/infosys-indian-it-outsourcing/cover.jpg
  alt: "Aerial view of a large dark glass pyramid among palm trees, paths and flat-roofed office buildings on the Infosys campus in Electronic City, Bangalore."
  credit: "The Glass Pyramid @ Infosys Campus, Vinu Thomas, 2011, CC BY-SA 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aerial_view_of_the_Glass_Pyramid_at_the_Infosys_Campus.jpg"
  position: "50% 45%"
  creator: "Vinu Thomas"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

On 11 March 1999 Infosys became the first company from India to list its shares in the United States. It sold American depositary shares, certificates that let Americans trade a foreign share in dollars, on Nasdaq at $34 each and raised about $61 million. Seven founders had started it in 1981, and by then it wrote and maintained software from offices in Bangalore for clients that were mostly in North America. Its prospectus put the business model in two lines: it did about 80% of its project work in India, where a software professional earned about 15% of the American wage.[^f1]

What did that gap do for the business once Wall Street was paying attention? Infosys's revenue grew about seventyfold in sixteen years, and it kept close to 30 cents of every dollar as operating profit, more than twice as much as Accenture. A company that sells hours of skilled work earns the difference between what the client pays for an hour and what the engineer costs, so a wide wage gap meant high margins as long as the gap lasted. The figures are Infosys's accounts for each year to March from 1999 to 2025, and its share price in Mumbai from the day of the Nasdaq listing to the end of 2025.

## A Third More Every Year, Until 2008

Indian software companies had been sending programmers to work at client sites in America since the 1980s. What changed in the 1990s was that the work could stay in India. After [the crisis of 1991](/articles/india-1991-economic-crisis), when India nearly ran out of foreign currency and opened up its economy, it became far easier to import computers and to send data abroad over satellite links. Infosys built what it called offshore development centres in Bangalore and other Indian cities, and an American client could hand over a project in the evening and find the work done the next morning. In the year to March 1998 more than four fifths of its revenue came from North America.[^f1]

The year 2000 problem, old programs that stored the year in two digits, brought a rush of work just as the company listed, and the internet boom brought more. Growth didn't stop when both were over:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INFY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# Infosys' years end on 31 March; label each year by the year it ends in (2015 = year to March 2015)
income.index = [str(int(str(year)) + 1) for year in income.index]

revenue = income["Revenue"].loc["1999":"2025"] / 1e9
growth = income["Revenue"].pct_change().loc["2000":"2015"]
```
{% endcapture %}
{% include ft-chart.html id="inf-revenue" src="/assets/data/article-charts.json" label="Revenue of Infosys, years to March 1999 to 2015 and 1999 to 2025, and its yearly growth" code=code_revenue mcp="What was the yearly revenue of Infosys (INFY) in US dollars for its fiscal years ending March 1999 to March 2025, and its growth each year, from FinancialModelingPrep?" %}

**For a decade revenue grew by a third or more almost every year, from about $120 million in the year to March 1999 to $4.2 billion in the year to March 2008.** The first real stop came with the financial crisis of 2008, when banks and other large clients cut their technology budgets. In the year to March 2010 revenue grew by only 3%.

Growth picked up again after that, and revenue reached $8.7 billion in the year to March 2015, but it never grew at the old pace. A company selling 8 billion dollars of work a year has to win far more new contracts to grow by a third than one selling half a billion, and by then it was competing for them with Tata Consultancy Services, Wipro, Cognizant and Accenture, which had all built large teams in India of their own.

## Thirty Cents of Every Dollar

The operating margin is operating profit, what is left of revenue after salaries and running costs but before interest and tax, as a share of revenue. For a company that sells the time of its people, it shows how much more the client pays for an hour than that hour costs. Accenture, the largest of the Western firms selling the same kind of work, kept a much smaller share:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INFY", "ACN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1997-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

operating_margin = toolkit.ratios.get_operating_margin().T

# Infosys' years end on 31 March and are labelled by the year they start in, so move them one year on;
# Accenture's years end on 31 August and keep their labels
infosys = operating_margin["INFY"].copy()
infosys.index = [str(int(str(year)) + 1) for year in infosys.index]
accenture = operating_margin["ACN"].copy()
accenture.index = [str(year) for year in accenture.index]

infosys = infosys.loc["2000":"2025"]
accenture = accenture.loc["2002":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="inf-margins" src="/assets/data/article-charts.json" label="Operating margins of Infosys and Accenture, 2000 to 2015 and 2000 to 2025" code=code_margins mcp="What were the yearly operating margins of Infosys (INFY), for fiscal years ending March 2000 to March 2025, and Accenture (ACN), for fiscal years ending August 2002 to August 2025?" %}

**Until the year to March 2012 Infosys kept between 27 and 33 cents of every dollar as operating profit, while Accenture kept 10 to 13.** Infosys also grew far faster than Accenture, so the high margin wasn't bought by holding back on growth. My reading is that the wage gap paid for both. An engineer in Bangalore could be billed out well below the rate of an American one and still leave Infosys a larger share of the fee than Accenture kept on staff it paid Western salaries.

The margin started to slip after the year to March 2012, and by the year to March 2014 it was about 24%. Salaries in Indian IT had risen quickly through the 2000s, and with so many firms selling the same offshore model, clients could push prices down. In June 2014 Infosys named Vishal Sikka, who came from the German software company SAP, as its chief executive. He was the first one who wasn't a founder, and he arrived after what Bloomberg called four years of tight margins.[^sikka]

The margin never went back to 30%. In the year to March 2025 Infosys sold more than twice as much work as ten years earlier, and kept 21% of it as operating profit, against 15% at Accenture. The gap between the two had narrowed to about a third of what it had been in the 2000s, which is what you would expect once a cost advantage is open to every competitor.

## The Shares Ran Eight Times Ahead, Then Lost 83%

Investors who bought the American shares saw a company that was growing by more than 50% a year, at a time when anything connected to computers and the internet was in demand. The share price in Mumbai, where Infosys had been listed since 1993, soon showed that enthusiasm:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INFY.NS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker="^BSESN", enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["INFY.NS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Infosys in Mumbai and the Sensex = 100 at their closes on 11 March 1999, the day of the Nasdaq listing
close = close.loc["1999-03-11":].dropna()
rebased = close / close.iloc[0] * 100
to_2015 = rebased.loc[:"2015-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="inf-price" src="/assets/data/article-charts.json" label="Share price of Infosys in Mumbai against the Sensex, 11 March 1999 set to 100, 1999 to 2015 and 1999 to 2025" code=code_price mcp="What were the closing prices of Infosys (INFY.NS) and the Sensex (^BSESN) on 11 March 1999, 7 March 2000, 3 October 2001, 31 December 2015 and 31 December 2025?" %}

**In the twelve months after the listing the share price rose eightfold, and by October 2001 it had fallen 83% from its high.** The Sensex, the main index of the Bombay Stock Exchange, rose by about half over the same first year. Revenue kept growing through the crash, by about a third in the year to March 2002, so the business didn't shrink. What fell away was the price investors had been willing to pay for it in the spring of 2000.

It took until April 2006 for the share price to pass its peak of March 2000, even though revenue had grown about tenfold in between. The crash of 2008, after the collapse of Lehman Brothers, took about a third off the shares in three months, and by the end of 2009 they were higher than before it.

Over the whole period the shares still did far better than the market. At the end of 2015 they stood at about 22 times their level of the listing day, against about 7 times for the Sensex, and at the end of 2025 at about 65 times, against 23 times.

## Then and Now: EPAM and the War in Ukraine

The same model worked from other countries with good engineers and lower wages. EPAM Systems was founded in 1993 by Arkadiy Dobkin, who had emigrated from Minsk to the United States, and it built its teams in Belarus, Ukraine and Russia to write software for western clients. It listed on the New York Stock Exchange in February 2012, and its revenue grew by about a quarter a year for the next decade. At the end of 2021 more than half of its delivery, administrative and support staff were in Ukraine, Belarus and Russia.[^epam10k]

On 24 February 2022 Russia invaded Ukraine:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["EPAM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2022-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["EPAM", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# EPAM and the S&P 500 = 100 at their closes on 8 February 2012, EPAM's first day of trading
close = close.loc["2012-02-08":"2022-12-30"].dropna()
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="inf-then-now" src="/assets/data/article-charts.json" label="Share price of EPAM Systems against the S&P 500, 8 February 2012 set to 100, 2012 to 2022" code=code_then_now mcp="What were the closing prices of EPAM Systems (EPAM) and the S&P 500 (^GSPC) on 8 February 2012, 8 November 2021, 23 February 2022, 7 March 2022 and 30 December 2022?" %}

**EPAM's share price fell by more than half in the eight trading days after the invasion.** Its 14,000 staff in Ukraine were suddenly in a war zone, and within days Western governments put sanctions on Russia, where thousands more of its engineers worked. On 4 March 2022 EPAM said it would stop serving customers in Russia and set aside $100 million to support its people in Ukraine and their families.[^epampr] Revenue still grew in 2022 and fell slightly in 2023. The shares, however, ended 2022 at less than half of their record of November 2021.

EPAM never earned margins like those of Infosys. Its operating margin was around 12 to 15%, but the company was built on the same idea. A company that sells skilled hours from a cheaper country earns its margin from where its people work, and that is also where its risk is. For Infosys that risk showed slowly, as Indian wages caught up and rivals copied the model. For EPAM it arrived within two weeks. If I were following an outsourcer, I would watch the operating margin, which shows what is left of the wage gap, and how much of the staff works in one country.

[^f1]: [Infosys Technologies, prospectus for the American depositary shares (Form 424B4), March 1999](https://www.sec.gov/Archives/edgar/data/0001067491/000101287099000740/0001012870-99-000740.txt){:target="_blank"}
[^sikka]: [Bloomberg, "Infosys Hires Ex-SAP Executive as CEO to Revive Margins", 12 June 2014](https://www.bloomberg.com/news/articles/2014-06-12/infosys-names-sikka-ceo-after-four-years-of-tight-margins){:target="_blank"}
[^epam10k]: [EPAM Systems, annual report on Form 10-K for 2021, 25 February 2022](https://www.sec.gov/Archives/edgar/data/1352010/000135201022000020/epam-20211231.htm){:target="_blank"}
[^epampr]: [EPAM Systems, "EPAM Provides Update on Ukraine", 4 March 2022](https://www.sec.gov/Archives/edgar/data/1352010/000135201022000026/exhibit991_prxmarch42021.htm){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Infosys (INFY) for each year to March from 1999 to 2025 and of Accenture (ACN) for each year to August from 2002 to 2025, and EPAM Systems' (EPAM) daily prices with the S&P 500 (^GSPC) from 8 February 2012 to 30 December 2022, all from FinancialModelingPrep; Infosys's daily share price in Mumbai (INFY.NS) and the Sensex (^BSESN) from 11 March 1999 to 31 December 2025 from Yahoo Finance. The listing, the founders, the share of work done in India and the wage comparison follow the 1999 prospectus; the change of chief executive and EPAM's staff and response to the war follow the sources above.

**How the series is built:** Infosys reports in US dollars to the SEC, for years that end on 31 March; the data labels each year by the year it starts in, and the charts and text move it to the year it ends in (2015 is the year to 31 March 2015). Accenture's years end on 31 August. Operating profit is revenue minus the cost of the services sold and the running costs, before interest and tax. Share prices are adjusted for splits and bonus shares and leave out cash dividends.

**What I did to it:** Revenue was $0.121 billion in the year to March 1999, $4.80 billion in the year to March 2010, $8.71 billion in the year to March 2015 (72 times 1999, 30.6% a year) and $19.28 billion in the year to March 2025. It grew 3.0% in the year to March 2010 and 31.7% in the year to March 2002. Infosys's operating margin was 29.7% in the year to March 2000, 33.2% in 2001, 30.4% in 2010, 28.8% in 2012, 24.0% in 2014, 25.9% in 2015 and 21.1% in 2025; Accenture's was 10.6% in 2002, 13.5% in 2015 and 14.7% in 2025. The margin chart starts in the year to March 2000, the first full year after the listing, and Accenture in its year to August 2002, its first full year as a listed company. The share prices are set to 100 at their closes on 11 March 1999; Infosys peaked at 806 on 7 March 2000 and fell to 136.7 on 3 October 2001 (83% below the peak), and first closed above the peak again on 17 April 2006. On 31 December 2015 Infosys stood at 2,210 and the Sensex at 711, and on 31 December 2025 at 6,460 and 2,320. EPAM's close fell from $418.23 on 23 February 2022 to $174.80 on 7 March 2022, 58% lower, against its record close of $717.49 on 8 November 2021 and $327.74 on 30 December 2022. Its revenue grew 27.1% a year from 2012 to 2021, and its operating margin was between 11.5% and 15.2% from 2012 to 2022. The price charts show the last close of each week.

**Limits:** the margins are those of the whole company, and they show how much it earned, not why: wages, prices, the rupee and the mix of work all moved at the same time, so the role of the wage gap is my reading of the figures and of the prospectus. The share price is the one in Mumbai, in rupees; the American depositary shares traded in dollars at a price of their own.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Ashish Arora, V. S. Arunachalam, Jai Asundi and Ronald Fernandes (2001), "[The Indian software services industry](https://doi.org/10.1016/S0048-7333(00)00148-7){:target="_blank"}", Research Policy 30(8), on how Indian firms grew from sending programmers abroad to offshore projects; and Suma S. Athreye (2005), "[The Indian software industry and its evolving service capability](https://doi.org/10.1093/icc/dth056){:target="_blank"}", Industrial and Corporate Change 14(3), on how firms such as Infosys built the processes that let them take on larger work.

{% include ft-charts-script.html %}
