---
title: "Nike's 1990s Boom: Sales Up Tenfold, Then the Shares Halved"
seo_title: "Nike's Growth History: Revenue, Margins and Shares, 1986-2000"
date: 2030-10-22 15:00:00 +0200
last_modified_at: 2031-08-05
permalink: /articles/nike-brand-boom-1990s
excerpt: "Nike's revenue fell below $1 billion in fiscal 1987, when Reebok had taken the lead. Eleven years later it was more than $9.5 billion, and then shoppers turned to other shoes and the shares lost more than half their value in 19 months."
description: "How Nike went from running shoes to the largest sportswear brand: revenue, margins and share price from 1985 to 2000, the 1998 slump, and Crocs after 2007."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Phil Knight started out selling running shoes from the boot of his car at track meets in Oregon. His company left the making of shoes to others, and in the 1980s and 1990s it found out how far a brand alone could carry a company, and how quickly the same brand could go out of fashion."
cover:
  image: /assets/images/articles/nike-brand-boom-1990s/cover.jpg
  alt: "A basketball backboard and hoop on a court in front of a large block of flats in pastel blue, green, yellow and orange, with washing hanging from the windows and palm trees along the bottom."
  credit: "Outdoor basketball court at Choi Hung, Hong Kong, Steven Wei, 2016, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Outdoor_basketball_court_(Unsplash).jpg"
  position: "50% 100%"
  creator: "Steven Wei"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the spring of 1987 Reebok's sales were still growing at a sprinter's pace. The Massachusetts company had made its name with a soft leather shoe for aerobics, the exercise classes that had filled with women earlier in the decade.[^reebok] Nike, the running shoe company from Oregon, had not taken aerobics seriously. By then Reebok sold more shoes in America than Nike did, and Nike's revenue for the year to May 1987 fell below $1 billion.

How did a company that made almost none of its own shoes win that lead back and then grow to more than ten times its size? It put its money into the brand. It signed Michael Jordan, gave the shoes a slogan people remembered, and had them made by contract factories in Asia, so most of what it spent went into design and advertising. By fiscal 1998, the year to May 1998, its revenue was more than $9.5 billion. Then shoppers turned to other shoes, Asia fell into a crisis, and the shares lost more than half their value. For anyone reading the accounts of a brand company, the slump shows where to look first when fashion turns. The figures are Nike's yearly accounts from fiscal 1986 and its share price against the S&P 500 from the end of 1984.

## Jordan and a Slogan Turned the Sales Around

Phil Knight, a runner, and Bill Bowerman, his coach at the University of Oregon, started the business in 1964 by importing running shoes from Japan. They began selling shoes under the Nike name in 1972 and listed the company on the stock market in December 1980. The running boom of the 1970s carried it to the top of the American market. Then the aerobics boom passed it by, and in fiscal 1987 its sales fell by almost a fifth.

Two decisions changed that. In 1984 Nike signed Michael Jordan, a rookie with the Chicago Bulls, and in the spring of 1985 it put a shoe with his name on sale. In 1988 its advertising agency, Wieden+Kennedy in Portland, came up with "Just Do It".[^jdi] The adverts sold the idea of being an athlete as much as the shoes, to people who would never play a game in them. Within a few years the sales had turned around:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# the data labels each year by the calendar year it mostly falls in; Nike names it by the
# year in which it ends (fiscal 1997 is the year to 31 May 1997), so add one
income.index = (income.index.astype(str).astype(int) + 1).astype(str)

# revenue in billions of dollars, fiscal years 1986 to 2000 and 1986 to 2025
revenue = income["Revenue"].loc["1986":"2025"] / 1e9
revenue_to_2000 = revenue.loc["1986":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="nkb-revenue" src="/assets/data/article-charts.json" label="Revenue of Nike, fiscal years 1986 to 2000 and 1986 to 2025" code=code_revenue mcp="What was the yearly revenue of Nike (NKE) for each fiscal year from 1985 to 2025, from FinancialModelingPrep?" %}

**Nike's revenue went from under $0.9 billion in fiscal 1987 to more than $9.5 billion in fiscal 1998, more than ten times as much.** By about 1990 Nike was back ahead of Reebok, and by early 1998 almost half of all athletic shoes sold in America were Nikes, against about one in seven for Reebok.[^king] Most of the growth came in the last four of those years, as Nike sold more abroad and its shoes became something people wore to school and on the street.

In fiscal 1994, the year in which Jordan first retired from basketball, the sales slipped for the only time between 1987 and 1998. That dip was small, but it showed how much of the business hung on what young people thought was worth wearing.

## The Profit Came From the Brand

Nike owned almost no shoe factories. In fiscal 1998 more than a third of its shoes came from contractors in China and another third from Indonesia, with most of the rest from Vietnam and Thailand.[^tenk] What Nike kept was the design, the athletes and the advertising, and that is where its margin came from.

Gross margin is what is left of each dollar of sales after paying for the shoes and clothes themselves. As the brand grew, Nike kept more of each sale:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# label each year by Nike's own fiscal year, which ends on 31 May
income.index = (income.index.astype(str).astype(int) + 1).astype(str)
income = income.loc["1986":"2025"]

# gross profit and operating income as a share of revenue
gross_margin = income["Gross Profit"] / income["Revenue"]
operating_margin = income["Operating Income"] / income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="nkb-margin" src="/assets/data/article-charts.json" label="Gross and operating margin of Nike, fiscal years 1986 to 2000 and 1986 to 2025" code=code_margin mcp="What were the gross margin and the operating margin of Nike (NKE) for each fiscal year from 1985 to 2025, from FinancialModelingPrep?" %}

**Nike's gross margin rose from about a third of sales in fiscal 1987 to about 42% in fiscal 1997.** My reading is that people paid more for a shoe with the swoosh on it, while the factories were paid by the pair; the accounts show the margin, not the prices. A shoe company that owns its factories has to keep them busy in a bad year, but Nike could simply order less. It had much less say over how many of its shoes the shops still had on their shelves.

## Shoppers Moved On, and the Shares Halved

By the end of 1997 the young people who bought Nike's shoes were buying hiking boots and leather walking shoes instead, a change the shoe trade called the "brown shoe" trend. At the same time the Asian financial crisis hit the region Nike had counted on for its next stage of growth. Shops in Asia, and then in America and Europe, were left with too many Nikes, and they sold them off at a discount.[^brown]

Nike reports its futures orders, which are the shoes and clothes that shops have ordered for delivery in the coming months. At the end of May 1998 they were about a seventh lower than a year earlier.[^tenk] In fiscal 1998 its net income halved, and it cut jobs. The operating margin, what is left of each dollar of sales once advertising, staff and offices are paid for too, fell from about 15% to about 9%.

The share price had moved first:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-12-31", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["NKE", "Benchmark"]].dropna()

# both = 100 at the close of 31 December 1984
rebased = close / close.iloc[0] * 100
to_2000 = rebased.loc[:"2000-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="nkb-price" src="/assets/data/article-charts.json" label="Share price of Nike against the S&P 500 from 31 December 1984, to 2000 and to 2025" code=code_price mcp="What were the closing prices of Nike (NKE) and the S&P 500 (^GSPC) at the end of each year from 1984 to 2025, from Yahoo Finance?" %}

**From its record on 13 February 1997 to its low in September 1998, Nike's share price fell by almost three fifths, while the S&P 500 rose by about a fifth.** Before that, the shares had risen about 77-fold from the end of 1984, when Nike was losing to Reebok, far more than the market. The price had assumed that the growth would go on, and it fell through 1997 and 1998 as the growth slowed and then stopped.

The business itself held up better than the shares. Revenue dipped for one year, and by fiscal 2000 the gross margin was back at its old level. By the end of 2000 the shares were still about a quarter below their 1997 record.

The brand kept growing for a long time after that. In fiscal 2025, the year to May 2025, Nike's revenue was about $46 billion, almost five times its 1998 level, with an operating margin of about 8%. At the end of 2025 its shares were at a little more than a third of their record of November 2021.

## Then and Now: Crocs and Its One Shoe

Crocs, from Colorado, sold a foam clog with holes in it, first meant for boating. The company listed on the stock market in February 2006, and for two years the clog was everywhere. Its revenue went from about $110 million in 2005 to almost $850 million in 2007. In 2008 shoppers had had enough, shops were left with clogs they couldn't sell, and Crocs wrote down the value of its own unsold stock. It made a loss of about $185 million that year.[^crocs]

The shares rose fivefold and then lost almost everything:

{% capture code_crocs %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CROX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-02-08", end_date="2009-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CROX", "Benchmark"]].dropna()

# both = 100 at the close of 8 February 2006, Crocs' first day of trading
rebased = close / close.iloc[0] * 100

statements = Toolkit(["CROX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2010-06-30", convert_currency=False, enforce_source="FinancialModelingPrep")

income = statements.get_income_statement().T.astype(float)

# revenue and net income in millions of dollars, 2005 to 2009
crocs = income[["Revenue", "Net Income"]].loc["2005":"2009"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="nkb-crocs" src="/assets/data/article-charts.json" label="Crocs: share price against the S&P 500 from 8 February 2006 to 31 December 2009, and revenue and net income for 2005 to 2009" code=code_crocs mcp="What were the closing prices of Crocs (CROX) and the S&P 500 (^GSPC) at the end of each month from February 2006 to December 2009, and Crocs' revenue and net income for 2005 to 2009?" %}

**From its record on 31 October 2007 to its low in November 2008, Crocs' share price fell by about 99%.** Part of that was the financial crisis, but the S&P 500 lost about half in the same months. At the end of 2009 the shares were still well below their first-day price.

Nike and Crocs both sold a brand, and both found out that shoppers can drop a brand much faster than a company can stop shipping it. A professional following such a company would watch its orders and how its stock of unsold goods compares with its sales, and would treat a falling gross margin as the first sign of discounting.

[^reebok]: [Mark Clayton, "Sales of Reebok's fashionable sneakers still run at sprinter's pace", The Christian Science Monitor, 1 May 1987](https://proof.csmonitor.com/1987/0501/frebok.html){:target="_blank"}
[^jdi]: [Sophie Peel, "1988: Just Do It", Willamette Week, 12 November 2024](https://www.wweek.com/culture/2024/11/12/1988-just-do-it/){:target="_blank"}
[^king]: [Sharon R. King, "Nike falls victim to drop in popularity of sneakers", The New York Times in The Spokesman-Review, 1 March 1998](https://www.spokesman.com/stories/1998/mar/01/nike-falls-victim-to-drop-in-popularity-of/){:target="_blank"}
[^brown]: [Robert O'Harrow Jr., "Ailing Nike finding it tough to just do it", The Washington Post in The Spokesman-Review, 26 January 1998](https://www.spokesman.com/stories/1998/jan/26/ailing-nike-finding-it-tough-to-just-do-it/){:target="_blank"}
[^tenk]: [Nike, Inc., annual report on Form 10-K for the fiscal year ended 31 May 1998, filed 26 August 1998](https://www.sec.gov/Archives/edgar/data/0000320187/000032018798000018/0000320187-98-000018.txt){:target="_blank"}
[^crocs]: [Crocs, Inc., "Crocs, Inc. reports fiscal 2008 fourth quarter and annual financial results", 19 February 2009](https://investors.crocs.com/news-and-events/press-releases/press-release-details/2009/CROCS-INC-REPORTS-FISCAL-2008-FOURTH-QUARTER-AND-ANNUAL-FINANCIAL-RESULTS/default.aspx){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Nike for fiscal 1986 to 2025 and of Crocs for 2005 to 2009 are from FinancialModelingPrep. Daily closing prices of Nike, Crocs and the S&P 500 (^GSPC) are from Yahoo Finance, Nike from 31 December 1984 to 31 December 2025 and Crocs from 8 February 2006 to 31 December 2009. The dates of the events follow the sources above.

**How the series is built:** Nike's fiscal year ends on 31 May. The data labels each year by the calendar year it mostly falls in, so the year to May 1997 comes as 1996; the charts and the text use Nike's own name for it, fiscal 1997. The yearly accounts in the data start with fiscal 1986. Gross margin is gross profit divided by revenue and operating margin is operating income divided by revenue; operating income for fiscal 1998 includes a restructuring charge of $129.9 million. Crocs' fiscal year is the calendar year, and its 2008 net loss in the data ($185.1 million) is a little larger than the $183.6 million first reported.

**What I did to it:** the share prices are set to 100 at the close of 31 December 1984 (Nike and the S&P 500) and 8 February 2006 (Crocs and the S&P 500), adjusted for splits and not for dividends. The long price charts show the last close of each week on a log scale; the numbers in the text come from daily closes. Nike's revenue was $0.88 billion in fiscal 1987, $9.19 billion in fiscal 1997, $9.55 billion in fiscal 1998 and $46.31 billion in fiscal 2025; net income was $796 million in fiscal 1997 and $400 million in fiscal 1998. Gross margin was 33.4% in fiscal 1987 and 41.9% in fiscal 1997, operating margin 15.0% in fiscal 1997, 9.0% in fiscal 1998 and 8.0% in fiscal 2025. Futures orders were $4.9 billion at 31 May 1997 and $4.2 billion at 31 May 1998. Nike closed at 7,698 on 13 February 1997 (S&P 500 485), at 3,227 on 2 September 1998 (S&P 500 592) and at 5,672 at the end of 2000; its record close was $177.51 on 5 November 2021 and it ended 2025 at $63.71. Crocs had revenue of $108.6 million in 2005 and $847.4 million in 2007; its shares closed at 524 on 31 October 2007, 6.6 on 20 November 2008 (S&P 500 from 122 to 60) and 40 at the end of 2009.

**Limits:** neither price line includes dividends. The data has no breakdown of Nike's sales by country or product for these years, no market shares and no Reebok figures, as Reebok was bought by Adidas in 2006 and its prices and accounts are not in the data; those come from the sources. The causes of the 1998 slump are the ones Nike and the press gave at the time; the accounts show its size, not its cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Phil Knight (2016), [*Shoe Dog: A Memoir by the Creator of Nike*](https://search.worldcat.org/oclc/945804148){:target="_blank"}, Scribner, on the first two decades of the company told by its founder; and Richard M. Locke, Fei Qin and Alberto Brause (2007), ["Does Monitoring Improve Labor Standards? Lessons from Nike"](https://doi.org/10.1177/001979390706100101){:target="_blank"}, *ILR Review* 61(1), 3-31, on the contract factories behind Nike's shoes and clothes.

{% include ft-charts-script.html %}
