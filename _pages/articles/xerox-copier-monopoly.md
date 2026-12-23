---
title: "Xerox's Copier Monopoly: Opened in 1975, Never Won Back"
seo_title: "Xerox and the 1975 Copier Patent Order: Shares and Margins"
date: 2030-08-20 15:00:00 +0200
last_modified_at: 2031-05-13
permalink: /articles/xerox-copier-monopoly
excerpt: "In 1975 Xerox had to license its copier patents to its rivals. From the end of 1972 to the end of 1982 its shares lost three quarters of their value, while the S&P 500 rose by about a fifth."
description: "How Xerox lost its copier monopoly after the 1975 FTC patent order: share price against the S&P 500 from 1962, the 1999 fall, gross margin and revenue to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Xerox made the first office copier that worked on plain paper, and for a decade almost every copy in the world came from one of its machines. Then a government order opened its patents to everyone else."
cover:
  image: /assets/images/articles/xerox-copier-monopoly/cover.jpg
  alt: "The control panel of a Xerox 914 copier in brown and beige, with a dial to choose from 1 to 15 copies and a cream Print button next to a red On button."
  credit: "Xerox 914 copier at the Museum of Business History and Technology, photo by Marcin Wichary, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Museumofbusinesshistoryandtechnology_(32000831922).jpg"
  position: "50% 50%"
  creator: "Marcin Wichary"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In 1959 a small company from Rochester, New York, put a machine on the market that could copy a page onto ordinary paper in seconds. The Xerox 914 weighed almost 300 kilograms and was rented out rather than sold, at a monthly fee plus a few cents for every copy. Offices made far more copies than anyone had expected, and the Haloid Company, soon renamed Xerox, became one of the fastest growing companies in America. In 1971 it took 93% of the world's copier revenue.[^sb]

What happens to a company when the patents that protect it are opened to its rivals? In 1975 Xerox agreed with the Federal Trade Commission to license its copier patents to anyone who asked, and Japanese makers came in with small, cheap machines. Xerox's shares ended 1982 three quarters below their level at the end of 1972, while the S&P 500 rose by about a fifth. Xerox recovered in the 1980s by cutting its costs and improving its quality, and fell again in 1999 and 2000. The story shows what can happen to a company's margin once the monopoly it was built on is gone. The figures are Xerox's share price against the S&P 500 from 1962 to 2025 and its yearly accounts from 1995 to 2025.

## The 914 Made Xerox a Monopoly

The idea behind the 914 was older than the company that sold it. Chester Carlson, a patent attorney who was tired of copying documents by hand, made the first xerographic copy in a rented room in Queens in 1938. Xerography used static electricity and a dry powder, the toner, to put an image on plain paper. Most large companies he showed it to turned it down. Haloid, a maker of photographic paper, bought the rights in the late 1940s and spent more than a decade turning the idea into a machine that an office could use.

The way Xerox sold the 914 mattered as much as the machine. A business that rented one paid for each copy it made, so the more a machine was used, the more Xerox earned. Xerox also owned thousands of patents that kept anyone else from building something similar. In 1962 Xerox also set up Fuji Xerox, a joint venture with Fuji Photo Film, to sell its machines in Japan and the rest of Asia.

On the stock market Xerox became one of the Nifty Fifty, the large American growth companies that investors in the early 1970s were willing to own at almost any price. Few companies looked as safe: Xerox had nearly the whole market to itself, and every year more paper went through its machines.

## The Patents Opened and the Shares Never Recovered

In 1972 the Federal Trade Commission charged Xerox with keeping its monopoly through its patents. The case was settled in 1975 with a consent order: Xerox had to license all of its copier patents, in the United States and abroad, to any company that wanted them, three of them for free and the rest at rates set in the order.[^ftc] By then its share of the world's copier revenue had already fallen to 60%.[^sb]

The rivals were mostly Japanese. Canon, Ricoh and Konica built small desktop copiers that cost far less than a Xerox machine and were sold outright through dealers. Xerox's big machines were made for central copy rooms, and it had little to offer an office that wanted a cheap copier next to its desks. From 1972 to 1977 the price of plain-paper copiers fell by more than 30%, and Xerox's share of new machines placed in the United States fell from close to all of them to less than a fifth.[^lmu]

The shares had turned before the order, and they kept falling after it:

{% capture code_monopoly %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XRX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1962-01-02", end_date="1982-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["XRX", "Benchmark"]].dropna()

# both = 100 at the close of 2 January 1962, the last close of each week
rebased = close / close.iloc[0] * 100
rebased = rebased.groupby(rebased.index.to_timestamp().to_period("W-FRI")).tail(1)
```
{% endcapture %}
{% include ft-chart.html id="xrx-monopoly" src="/assets/data/article-charts.json" label="Share price of Xerox against the S&P 500, 2 January 1962 to 31 December 1982" code=code_monopoly mcp="What were the closing prices of Xerox (XRX) and the S&P 500 (^GSPC) at the end of each year from 1962 to 1982, from Yahoo Finance?" %}

**From the end of 1974 to the end of 1982, the S&P 500 about doubled while Xerox's shares lost another quarter.** Most of the fall from their record of August 1972 came in the bear market of 1973 and 1974, when the Nifty Fifty fell together.

The order was not the only cause. IBM had sold a plain-paper copier of its own since 1970, and the bear market played its part too. But the order opened Xerox's patents at the moment that Japanese makers were ready to use them, and for the first time Xerox had to compete on price.

## Kearns Rebuilt Xerox on Cost and Quality

David Kearns became chief executive in 1982 and later described what he found: "The Japanese were selling products in the United States for what it cost us to make them."[^sb] Part of the answer came from inside the group. Fuji Xerox had learned to build small copiers cheaply for the Japanese market, and Xerox used its methods and its costs as the yardstick for its own factories. Xerox called this benchmarking, and it became the company's word for comparing every part of the business with the best rival it could find.

In 1983 Kearns started a programme called Leadership Through Quality, which trained the whole workforce in the same methods to cut defects and costs. In 1989 the copier business won the Malcolm Baldrige National Quality Award, the prize the American government gives for quality management. From the start of 1983 the shares kept pace with the market again:

{% capture code_peak %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XRX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1982-12-31", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["XRX", "Benchmark"]].dropna()

# both = 100 at the close of 31 December 1982
rebased = close / close.iloc[0] * 100
to_2000 = rebased.loc[:"2000-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="xrx-peak" src="/assets/data/article-charts.json" label="Share price of Xerox against the S&P 500 from 31 December 1982, to 2000 and to 2025" code=code_peak mcp="What were the closing prices of Xerox (XRX) and the S&P 500 (^GSPC) at the end of each year from 1982 to 2025, from Yahoo Finance?" %}

**From the end of 1982 to the end of 1998 Xerox's share price rose to about 9.5 times its level, a little more than the S&P 500.** It reached a record on 3 May 1999. Xerox had not won back its monopoly. It had become one strong company among several, next to Canon and Ricoh, and it leaned more on service and on its large, fast machines for print shops and copy rooms than on small office copiers.

## The Sales Machine Broke in 1999

The next fall was faster than that of the 1970s. In 1999 a new chief executive, Rick Thoman, who had come from IBM, reorganised the American sales force by industry instead of by region and changed the billing system at the same time. The new billing system could not cope with the new sales structure, invoices went wrong, sales staff spent their time on complaints, and customers paid later.[^wharton] On 8 October 1999 Xerox warned that its profit for the third quarter would fall, and the shares lost about a quarter of their value that day.[^cnn] Thoman left in May 2000.

By December 2000 the share price was 93% below the record of May 1999. In April 2002 Xerox also settled with the SEC over its accounts for 1997 to 2000: it had used what the SEC called accounting actions, many of them on its copier leases, to book more than $3 billion of equipment revenue earlier than the rules allowed. It paid a $10 million penalty, at the time the largest the SEC had imposed on a public company in a financial fraud case, and restated those years.[^sec]

Next to the accounting problems, Xerox was losing room on its prices. The gross margin, the part of revenue left after paying for the machines, supplies and service sold, shows how much:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XRX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# gross profit as a share of revenue, and revenue in billions of dollars
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["1995":"2025"]
revenue = income["Revenue"].loc["1995":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="xrx-margin" src="/assets/data/article-charts.json" label="Gross margin and revenue of Xerox, 1995 to 2025" code=code_margin mcp="What were the revenue and gross profit of Xerox (XRX) in each year from 1995 to 2025, and the gross margin, gross profit divided by revenue?" %}

**Xerox kept about 54% of its revenue as gross profit until 1998 and about 41% in 2001.** The copier was turning from a machine that Xerox rented out into one that many companies could build, and from 1999 office printers and digital copiers from its rivals competed on price for the same work. That is my reading of the timing: the data shows when the margin fell, not why.

The margin never got back to its old level. In 2025 Xerox had revenue of about $7 billion, about a third of its revenue in 1998, even with Lexmark, the printer maker it bought that year. It kept 27% of its revenue as gross profit and lost money, and its shares closed the year 98.6% below their record of 1999.

## Then and Now: iRobot and the Cheaper Robot Vacuums

iRobot, the company that brought out the Roomba in 2002, made the robot vacuum cleaner into something people bought for their homes, and for years it sold more of them than anyone else. Its patents and its brand kept it ahead, until rivals from China brought out robots with better navigation at lower prices. In August 2022 Amazon agreed to buy iRobot, and in January 2024 the deal was dropped after objections from American and European competition regulators. iRobot cut its prices and its staff, and on 14 December 2025 it filed for Chapter 11, to be taken over by Picea, the Chinese company that made most of its robots.[^irobot]

{% capture code_irobot %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["IRBT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-19", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["IRBT", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 at iRobot's record close of 27 January 2021
close = close.loc["2021-01-27":"2025-12-19"]
rebased = close / close.iloc[0] * 100

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# gross profit as a share of revenue
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2017":"2024"]
```
{% endcapture %}

By then its shares had lost almost everything they had been worth at the start of 2021:

{% include ft-chart.html id="xrx-irobot" src="/assets/data/article-charts.json" label="iRobot's share price against the S&P 500, 27 January 2021 to 19 December 2025, and its gross margin, 2017 to 2024" code=code_irobot mcp="What were the closing prices of iRobot (IRBT) and the S&P 500 (^GSPC) at the end of each year from 2021 to 2025, and iRobot's gross margin, gross profit divided by revenue, for 2017 to 2024, from FinancialModelingPrep?" %}

**From its record on 27 January 2021 to 19 December 2025, iRobot's share price lost 99.7% of its value, while the S&P 500 rose by about four fifths.** Its gross margin went from about 47% in 2020 to 21% in 2024. Like Xerox, it kept making a product people wanted and lost the room to price it above its rivals.

In both cases the margin rested on patents and on being first, and it lasted only as long as nobody else could build the product for less. For a company in that position, a professional would look at when its key patents run out, at the gross margin quarter by quarter for the first signs of price pressure, and at its share of new sales, next to its share of the machines already in use.

[^sb]: [Benjamin Gomes-Casseres, "Competing in Constellations: The Case of Fuji Xerox", strategy+business, 1 January 1997](https://www.strategy-business.com/article/8969){:target="_blank"}
[^ftc]: [Charles J. Goetz and Warren F. Schwartz, "Industry structure investigations: Xerox's multiple patents and competition", in The Federal Trade Commission since 1970, Cambridge University Press, 1981](https://www.cambridge.org/core/books/abs/federal-trade-commission-since-1970/industry-structure-investigations-xeroxs-multiple-patents-and-competition/425292B55F48EAB940A8C2BBD77035F4){:target="_blank"}
[^lmu]: [Robin Mamrak, "Antitrust and (Foreign) Innovation: Evidence from the Xerox Case", CRC TRR 190 Discussion Paper No. 396, 12 May 2023](https://epub.ub.uni-muenchen.de/96293/1/396.pdf){:target="_blank"}
[^wharton]: [Knowledge at Wharton, "What Xerox Should Copy, and Not Copy, from Its Past", 25 October 2000](https://knowledge.wharton.upenn.edu/article/what-xerox-should-copy-and-not-copy-from-its-past/){:target="_blank"}
[^cnn]: [CNNfn, "Xerox warns on 3Q profit", 8 October 1999 (Internet Archive copy)](https://web.archive.org/web/2000/http://money.cnn.com/1999/10/08/companies/xerox/){:target="_blank"}
[^sec]: [SEC, "Xerox Settles SEC Enforcement Action Charging Company with Fraud", press release 2002-52, 11 April 2002](https://www.sec.gov/newsroom/press-releases/2002-52-xerox-settles-sec-enforcement-action-charging-company-fraud){:target="_blank"}
[^irobot]: [The Robot Report, "iRobot to enter Chapter 11 and be acquired by Chinese creditor", 15 December 2025](https://www.therobotreport.com/irobot-to-enter-chapter-11-acquired-chinese-creditor/){:target="_blank"}

### Data and method

**Source:** daily closing prices of Xerox (XRX) and the S&P 500 (^GSPC) from 2 January 1962 to 31 December 2025 are from Yahoo Finance. The yearly accounts of Xerox for 1995 to 2025 and those of iRobot (IRBT) for 2017 to 2024, and iRobot's daily prices from 27 January 2021 to 19 December 2025, are from FinancialModelingPrep. Market shares, the terms of the FTC order and the SEC settlement, and the dates of the events follow the sources above.

**How the series is built:** the prices are adjusted by Yahoo Finance for later share splits, the spin-off of Conduent at the end of 2016 and the reverse split of 2017, so they show the percentage changes of the time, not the prices traded. Gross margin is gross profit divided by revenue. Xerox's accounts in the data start in 1985, but those before 1995 are on another basis (revenue jumps in 1988, a year without cost figures), so the margin and revenue chart starts in 1995.

**What I did to it:** the share prices are set to 100 at the close of 2 January 1962 and 31 December 1982 (Xerox) and 27 January 2021 (iRobot), each with the S&P 500. The charts of 1962 to 1982 and 1982 to 2025 show the last close of each week. The numbers in the text come from daily closes. Xerox's shares rose from 100 to 1,607.8 at the record of 8 August 1972 (S&P 500: 156.0), and fell 78.0% from there to the low of 14 December 1981. From the end of 1972 to the end of 1982 Xerox lost 75.0% and the S&P 500 gained 19.1%; from the end of 1974 to the end of 1982 Xerox lost 27.4% and the S&P 500 gained 105.1%. From 31 December 1982 to 31 December 1998 Xerox rose to 9.47 times its level and the S&P 500 to 8.74 times. On 8 October 1999 the shares fell 24.0%, and from the record of 3 May 1999 to the low of 7 December 2000 they fell 93.0%. The gross margin was 54.0% in 1997, 45.7% in 2000, 40.9% in 2001 and 27.1% in 2025; revenue was $19.45 billion in 1998 and $7.02 billion in 2025, with a net loss of $1.04 billion in 2025; the shares closed 2025 at $2.37. iRobot closed at $161.16 on 27 January 2021 and $0.47 on 19 December 2025, when the S&P 500 stood at 182.2 (27 January 2021 = 100); its gross margin was 46.9% in 2020 and 20.9% in 2024.

**Limits:** none of the price lines includes dividends. Xerox restated its accounts for 1997 to 2000 in 2002, and the data holds the restated figures for those years, not the ones first published. The market shares come from studies of the copier market, not from Xerox's accounts. The data shows the timing, not the cause: how much of the fall in the 1970s came from the FTC order, from new rivals such as IBM or from the bear market of 1973 and 1974 is my reading of the events.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Timothy F. Bresnahan (1985), ["Post-Entry Competition in the Plain Paper Copier Market"](https://ideas.repec.org/a/aea/aecrev/v75y1985i2p15-19.html){:target="_blank"}, *American Economic Review* 75(2), 15-19; and Robin Mamrak (2023), ["Antitrust and (Foreign) Innovation: Evidence from the Xerox Case"](https://epub.ub.uni-muenchen.de/96293/1/396.pdf){:target="_blank"}, CRC TRR 190 Discussion Paper No. 396, on how the order changed who invented copiers.

{% include ft-charts-script.html %}
