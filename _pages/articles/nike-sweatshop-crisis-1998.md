---
title: "Nike's Sweatshop Crisis: Sales Grew Through the Outcry"
seo_title: "Nike's Sweatshop Crisis: Revenue, Profit and Shares, 1996 to 2000"
date: 2033-11-22 15:00:00 +0100
last_modified_at: 2033-11-22
permalink: /articles/nike-sweatshop-crisis-1998
excerpt: "Nike's revenue nearly doubled in the two years to May 1997, while the criticism of the factories that made its shoes grew louder. When sales did fall, in fiscal 1999, Asia lost a third and the United States less than a tenth."
description: "How the criticism of Nike's Asian factories from 1996 to 1998 showed in its revenue, net income and share price, what Phil Knight promised, and boohoo in 2020."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Nike never made its own shoes. In the second half of the 1990s the factories that did became the best-known thing about the company, and its founder had to answer for them in public."
cover:
  image: /assets/images/articles/nike-sweatshop-crisis-1998/cover.jpg
  alt: "A computer-controlled sewing machine with a touchscreen and a yellow stitching template in a shoe factory, with rows of numbered sewing machines behind it."
  credit: "Computer-controlled stitching machine for shoe uppers, Quanzhou, DOING SHOES, 2026, CC BY 4.0, nameplate blurred (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Computer-controlled_stitching_machine_for_shoe_uppers,_Quanzhou.jpg"
  position: "50% 55%"
  creator: "DOING SHOES"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In November 1997 a confidential report on a shoe factory near Ho Chi Minh City reached the press. A Korean contractor ran the factory, which made shoes for Nike. Auditors of Ernst & Young, hired by Nike itself, had found toluene, a solvent in the glue, in the air at 6 to 177 times the level Vietnamese rules allowed. They also found that workers were made to work 65 hours a week.[^audit] Six months later, on 12 May 1998, Nike's founder Phil Knight stood up at the National Press Club in Washington and repeated what his critics said: that Nike's products had become "synonymous with slave wages, forced overtime, and arbitrary abuse".[^knight]

Did the outcry cost Nike its customers? The accounts hardly show it. Sales nearly doubled while the criticism was building. When they did fall, Nike lost a third of its sales in Asia, which was in the middle of a financial crisis, and less than a tenth in the United States. The shares fell by almost two thirds from their record, but on the two big days for the factory story, the audit and Knight's speech, they did no worse than the market. The campaign did change how Nike ran the factories it didn't own, which an analyst could not read from the income statement. The figures are Nike's yearly accounts from fiscal 1993 to fiscal 2025 and its share price against the S&P 500 from the end of 1995.

## The Outcry Grew With the Sales

Nike designed and sold shoes, and contractors made them, mostly Korean and Taiwanese firms with factories in Indonesia, China and Vietnam. From the early 1990s campaigners looked at what the workers in those factories were paid. In 1992 the labour activist Jeff Ballinger wrote in Harper's Magazine about an Indonesian woman who made Nike shoes for 14 cents an hour, and set her pay against what Michael Jordan earned from Nike.[^ballinger] By the mid-1990s newspapers ran stories about children stitching footballs in Pakistan, and in 1997 students at American universities began campaigns against the sweatshops that made the clothes sold with their college's name.

Through all of this, the shoes kept selling:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# the data labels Nike's fiscal years (to 31 May) one year early: fiscal 1998 is "1997"
revenue = income.loc["Revenue"]
revenue.index = [int(str(year)) + 1 for year in revenue.index]
revenue = revenue.loc[1993:2025]
```
{% endcapture %}
{% include ft-chart.html id="nsw-revenue" src="/assets/data/article-charts.json" label="Revenue of Nike, fiscal years 1993 to 2002 and 1993 to 2025" code=code_revenue mcp="What was the yearly revenue of Nike (NKE) for each fiscal year from 1993 to 2025, from the income statements of FinancialModelingPrep?" %}

**Nike's revenue nearly doubled in the two years to May 1997, from about $4.8 billion to about $9.2 billion.** The criticism was in the newspapers and on campuses, and nothing in the sales of those years suggests that many buyers stopped buying because of it.

The company kept growing long after the campaign. In fiscal 2025, the year to May 2025, Nike's revenue was about $46 billion, almost five times its level of fiscal 1998, although about a tenth lower than the year before.

## Sales Fell Hardest in Asia

The turn came in fiscal 1998. In the United States revenue slipped for the first time in four years, as young buyers moved to hiking boots and other "brown shoes" (the story of that shift and of Nike's growth before it is in [how Nike's brand carried it through the 1990s](/articles/nike-brand-boom-1990s)). At the same time the Asian financial crisis hit the region Nike had counted on for its next stage of growth. Nike's annual report named both: "The Asian economic crisis and declining revenues in the United States were the primary reasons for the lower earnings."[^tenk98]

The profit fell harder than the sales:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# the data labels Nike's fiscal years (to 31 May) one year early: fiscal 1998 is "1997"
net_income = income.loc["Net Income"]
net_income.index = [int(str(year)) + 1 for year in net_income.index]
net_income = net_income.loc[1993:2006]
```
{% endcapture %}
{% include ft-chart.html id="nsw-profit" src="/assets/data/article-charts.json" label="Net income of Nike, fiscal years 1993 to 2006" code=code_profit mcp="What was the yearly net income of Nike (NKE) for each fiscal year from 1993 to 2006, from the income statements of FinancialModelingPrep?" %}

**Nike's net income halved in fiscal 1998, to about $400 million.** Shops had ordered too many shoes and sold them off at a discount, and Nike cut jobs and closed offices. In fiscal 1999, the first full year after Knight's speech, revenue fell by about 8%.

If shoppers had turned away because of the factories, I would expect it to show most in the United States, where the campaign was. In fiscal 1999 Nike's sales fell by about as many dollars in the United States as in Asia Pacific. In the United States that was less than a tenth of its sales there, and in Asia Pacific it was a third.[^tenk99] The American slowdown fits the change in fashion as well as it fits a boycott. The data can't separate the two, and it can't say how many people quietly bought another brand because of the factories.

## The Shares Barely Moved on the Headlines

By the day of his speech, Nike's shares had been falling for more than a year. In Washington he announced that Nike would raise the minimum age of workers to 18 in its shoe factories and to 16 for clothing. Every shoe factory would have to meet the American standards for indoor air, with glues based on water in place of the solvent. Outside groups would take part in checking the factories. Nike would also pay for school classes for the workers in its shoe factories and lend to more small businesses in Indonesia, Pakistan, Vietnam and Thailand.[^knight] On the day the shares rose about 4%, against 1% for the market.

The fall went on after the speech:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NKE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-12-29", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["NKE", "Benchmark"]].dropna()

# both = 100 at the close of 29 December 1995
rebased = close / close.iloc[0] * 100
to_2000 = rebased.loc[:"2000-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="nsw-price" src="/assets/data/article-charts.json" label="Share price of Nike against the S&P 500, 29 December 1995 = 100, 1996 to 2000 and 1996 to 2025" code=code_price mcp="What were the daily closing prices of Nike (NKE) and the S&P 500 (^GSPC) from 29 December 1995 to 31 December 2025, from Yahoo Finance, rebased to 100 on 29 December 1995?" %}

**From its record on 13 February 1997 to its low on 25 February 2000, Nike's share price fell by almost two thirds, while the S&P 500 rose by about two thirds.** On the first trading day after the factory audit was reported, Nike's shares moved with the market. Neither the headlines nor the yearly accounts explain the timing well: the record came while Nike was still in its best year, and the low came when its profit was already rising again. My reading is that the last stretch of the fall had more to do with the market of early 2000, when investors favoured technology shares over companies like Nike. By the end of that year Nike's shares were more than twice their low.

The campaign may still have cost Nike in ways these figures can't show. Investors may have paid less for its earnings because of it, and its managers spent years answering it.

## What the Promise Changed

The criticism also went to court. In 1998 a Californian activist, Marc Kasky, sued Nike for false advertising over the letters and statements in which it had defended its factories. In May 2002 the Supreme Court of California ruled that such statements counted as commercial speech, which may not mislead. Nike appealed, and in June 2003 the US Supreme Court declined to rule and sent the case back to the Californian courts. In September 2003 Nike settled by paying $1.5 million to the Fair Labor Association, a group that checks factories for its member companies.[^kasky]

The bigger change was in how Nike watched its suppliers. In April 2005 it published the list of the more than 700 factories that made its Nike-brand products. A study of Nike's own audits of more than 800 suppliers from 1998 to 2005 found that the checks alone had improved conditions only a little, and that conditions improved considerably where the checks came with help on the causes, such as how the work in the factory was planned.[^locke]

The accounts have no separate line for what the reforms cost. Nike's operating margin is the share of revenue left after paying for the shoes, advertising, staff and offices. By fiscal 2005 it was back at about 14%, close to its level before the slump. In fiscal 2025, a year of falling sales, it was about 8%.

## Then and Now: boohoo's Leicester Suppliers

boohoo, a British online fashion seller that grew fast by selling cheap clothes made close to home, went through the same thing much faster. In July 2020 The Sunday Times reported that a factory in Leicester making clothes for boohoo paid its workers as little as £3.50 an hour, far below the minimum wage, during a local lockdown in the pandemic. The shares reacted at once:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BOO.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-06-01", end_date="2020-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["BOO.L", "Benchmark"]].dropna().sort_index()

# both = 100 at the close of 3 July 2020, the last trading day before the report
rebased = close / close.loc["2020-07-03"] * 100
```
{% endcapture %}
{% include ft-chart.html id="nsw-then-now" src="/assets/data/article-charts.json" label="Share price of boohoo against the FTSE 100, 3 July 2020 = 100, June to December 2020" code=code_then_now mcp="What were the daily closing prices of boohoo (BOO.L) and the FTSE 100 (^FTSE) from 1 June 2020 to 31 December 2020, from FinancialModelingPrep, rebased to 100 on 3 July 2020?" %}

**boohoo's shares lost about 42% in the three trading days after the report.** The company asked a barrister, Alison Levitt, to review its supply chain. Her report in September 2020 found that boohoo "did not deliberately allow poor conditions and low pay to exist within its supply chain", but also that it "has not felt any real sense of responsibility for the factory workers in Leicester".[^levitt] The shares rose on the day it came out, and in the year to February 2021 boohoo's revenue still grew by about two fifths.

boohoo's shares took the news at once, while Nike's did not fall more than the market on the day. Yet at neither company do the sales show many shoppers walking away. For a brand that has its goods made by others, I would read the company's own reports on its suppliers next to the accounts: which factories it uses, what its audits found and what it changed after them.

[^ballinger]: [ProPublica, "How Cicih Sukaesih Crusaded for Nike Factory Workers' Rights in Indonesia", 30 January 2026](https://www.propublica.org/article/nike-factory-workers-rights-indonesia-advocate){:target="_blank"}
[^audit]: [Steven Greenhouse, "Nike Shoe Plant in Vietnam Is Called Unsafe for Workers", The New York Times, 8 November 1997 (reprint, MIT)](https://web.mit.edu/dorourke/www/media/nyt-97.html){:target="_blank"}
[^knight]: [Matt Wilsey and Scott Lichtig, "The Nike Controversy", Stanford University, with excerpts of Phil Knight's speech of 12 May 1998](https://web.stanford.edu/class/e297c/trade_environment/wheeling/hnike.html){:target="_blank"}
[^tenk98]: [Nike, Form 10-K405 for the fiscal year to 31 May 1998](https://www.sec.gov/Archives/edgar/data/320187/000032018798000018/0000320187-98-000018.txt){:target="_blank"}
[^tenk99]: [Nike, Form 10-K for the fiscal year to 31 May 1999](https://www.sec.gov/Archives/edgar/data/320187/000032018799000010/0000320187-99-000010.txt){:target="_blank"}
[^kasky]: [Reporters Committee for Freedom of the Press, "Nike settles controversial First Amendment case", 15 September 2003](https://reporterscommittee.org/nike-settles-controversial-first-amendment-case/){:target="_blank"}
[^locke]: [Richard M. Locke, Fei Qin and Alberto Brause (2007), "Does Monitoring Improve Labor Standards? Lessons from Nike", ILR Review 61(1)](https://doi.org/10.1177/001979390706100101){:target="_blank"}
[^levitt]: [TheIndustry.fashion, "In detail: what the Boohoo report tells us about its supply chain", 25 September 2020](https://www.theindustry.fashion/in-detail-what-the-boohoo-report-tells-us-about-its-supply-chain/){:target="_blank"}

### Data and method

**Source:** Nike's (NKE) yearly income statements for fiscal 1993 to fiscal 2025 and boohoo's (BOO.L) for the years to February 2017 to February 2024, from FinancialModelingPrep; daily closing prices of Nike and the S&P 500 (^GSPC) from 29 December 1995 to 31 December 2025 from Yahoo Finance, and of boohoo and the FTSE 100 (^FTSE) from 1 June to 31 December 2020 from FinancialModelingPrep. Revenue by region and the restructuring charge are from Nike's annual reports for fiscal 1998 and 1999.

**How the series is built:** Nike's fiscal year ends on 31 May and boohoo's at the end of February. The data labels each year by the calendar year it mostly falls in, so I added one year to each label to use the companies' own names (fiscal 1998 is the year to May 1998). Operating margin is operating income over revenue; in this data operating income for fiscal 1998 leaves out the restructuring charge of $129.9 million, which net income includes. Nike's prices are adjusted for its later share splits and leave out dividends.

**What I did to it:** prices are rebased to 100 on 29 December 1995 for Nike and on 3 July 2020 for boohoo; the longer Nike tab shows the close of each week on a log scale. Nike's revenue was $4.76 billion in fiscal 1995, $9.19 billion in fiscal 1997, $9.55 billion in fiscal 1998, $8.78 billion in fiscal 1999 and $46.31 billion in fiscal 2025 (9.8% lower than fiscal 2024). Net income was $796 million in fiscal 1997 and $400 million in fiscal 1998. Operating margin was 15.0% in fiscal 1997, 13.8% in fiscal 2005 and 8.0% in fiscal 2025. In the annual report for fiscal 1999, revenue in the United States fell from $5.46 billion to $5.04 billion (7.6%) and in Asia Pacific from $1.25 billion to $0.84 billion (32.7%); the report for fiscal 1998 shows US revenue of $5.53 billion in fiscal 1997 and $5.45 billion in fiscal 1998, before a later restatement. Nike's shares closed at 217.6 (rebased) on 13 February 1997 and at 76.3 on 25 February 2000, 64.9% lower, while the S&P 500 went from 131.8 to 216.5 (64.3% higher). They fell 0.6% on 10 November 1997, the first trading day after the audit was reported, against 0.7% for the S&P 500, and rose 4.4% on 12 May 1998, against 0.8%. In fiscal 1999 US revenue fell by $417 million and Asia Pacific revenue by $409 million. boohoo closed at 387.5 pence on 3 July 2020, 224.5 pence on 8 July (42.1% lower), 374.5 pence on 25 September (15.4% above the day before) and 343.0 pence on 31 December 2020 (11.5% below 3 July), while the FTSE 100 was 4.9% higher.

**Limits:** the accounts show what Nike sold and earned, not why people bought or stopped buying, so the effect of the campaign on sales can't be separated from fashion and the Asian crisis. A share price move on one day says little about a story that built up over years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Richard M. Locke (2013), [*The Promise and Limits of Private Power: Promoting Labor Standards in a Global Economy*](https://doi.org/10.1017/CBO9781139381840){:target="_blank"}, Cambridge University Press, which follows Nike's supplier audits and those of other brands over a decade.

{% include ft-charts-script.html %}
