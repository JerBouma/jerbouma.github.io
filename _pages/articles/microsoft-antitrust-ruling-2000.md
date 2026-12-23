---
title: "Microsoft's Antitrust Case: The Break-Up That Never Came"
seo_title: "Microsoft Antitrust Ruling of 2000: The Break-Up Order and the Shares"
date: 2033-01-18 15:00:00 +0100
last_modified_at: 2033-09-13
permalink: /articles/microsoft-antitrust-ruling-2000
excerpt: "In June 2000 a federal judge ordered Microsoft split in two. A year later the appeals court threw the order out, and by then the shares had gained three quarters from their low."
description: "The Microsoft antitrust case of 1998 to 2002: the trial, the ruling of April 2000, the break-up order, the appeal and the settlement, and what each did to the share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The American government took one of the most valuable companies in the world to court over a free web browser. For a year it looked as if Microsoft would come out of it as two companies."
cover:
  image: /assets/images/articles/microsoft-antitrust-ruling-2000/cover.jpg
  alt: "The pale stone front of the E. Barrett Prettyman federal courthouse in Washington, with tall narrow windows in rows under a blue sky and a tree on the left."
  credit: "E. Barrett Prettyman Federal Courthouse, DC, AgnosticPreachersKid, September 2008, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:E._Barrett_Prettyman_Federal_Courthouse,_DC.jpg"
  position: "50% 45%"
  creator: "AgnosticPreachersKid"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 18 May 1998 the United States Justice Department and 20 states sued Microsoft in the federal court in Washington. Windows ran on almost every personal computer sold. The government said Microsoft had used that hold to crush Netscape, whose browser people used to get onto the internet, and to "extend that monopoly to internet browsing software".[^doj] Microsoft had built its own browser, Internet Explorer, gave it away and built it into Windows. Two years later Judge Thomas Penfield Jackson agreed with the government, and in June 2000 he ordered the company split in two.

The break-up never happened. So what did four years in court do to Microsoft's business and to its shares? The business kept growing throughout. The shares had two very bad days in the spring of 2000, and by the time the appeals court threw out the break-up they were back where they had stood when it was ordered, though still about a third below their level of March 2000. For investors, a case like this is about what the company will be allowed to keep, and they put a price on that long before the courts decide. I follow the case through Microsoft's share price from the eve of the filing to the end of 2002, and through its accounts for the fiscal years 1995 to 2002, which each end in June.

## The Trial Did Not Stop the Shares

The trial opened in October 1998. It became famous for Bill Gates' videotaped testimony, in which he quibbled over the meaning of words. In November 1999 Jackson published his findings of fact, his account of what had happened: Microsoft had a monopoly in operating systems for personal computers and had used it to harm competitors and consumers.[^case] Meanwhile the internet boom was running at full speed, and Microsoft's shares with it:

{% capture code_trial %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT", "^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-05-01", end_date="2000-03-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# 15 May 1998, the last close before the case was filed, set to 100
rebased = close.loc["1998-05-15":] / close.loc["1998-05-15"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mat-trial" src="/assets/data/article-charts.json" label="Share price of Microsoft against the S&P 500 and the Nasdaq Composite, daily close with 15 May 1998 set to 100, May 1998 to March 2000" code=code_trial mcp="What were the daily closing prices of Microsoft (MSFT), the Nasdaq Composite (^IXIC) and the S&P 500 (^GSPC) from 15 May 1998 to 31 March 2000, rebased to 100 on 15 May 1998, from FinancialModelingPrep?" %}

**By the day the judge published his findings, Microsoft's shares had doubled since the case was filed.** The findings were as harsh as Microsoft could have feared, and the shares slipped by less than 2% on the next trading day. Seven weeks later, at the end of December 1999, they closed at a record. Investors seemed to treat the case as a cost of doing business, and as long as more computers were sold every year, each of them with Windows on it, the case looked small next to the growth.

## Three Weeks in the Spring of 2000 Cost a Third

That changed in the spring of 2000. Over the weekend of 1 April, the talks to settle the case, led by the appeals judge Richard Posner, broke down. On Monday 3 April the shares lost about a seventh of their value, and after the market had closed, Jackson ruled that Microsoft had broken the Sherman Act, America's main competition law: "Microsoft maintained its monopoly power by anticompetitive means and attempted to monopolize the Web browser market."[^ruling] The weeks that followed, with 31 March as the starting point:

{% capture code_spring %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT", "^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-03-01", end_date="2000-06-30", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# 31 March 2000, the last close before the talks failed and the ruling came, set to 100
rebased = close.loc["2000-03-31":] / close.loc["2000-03-31"] * 100
daily_change = close.pct_change().loc[["2000-04-03", "2000-04-04", "2000-04-24", "2000-06-07", "2000-06-08"]]
```
{% endcapture %}
{% include ft-chart.html id="mat-spring" src="/assets/data/article-charts.json" label="Share price of Microsoft against the S&P 500 and the Nasdaq Composite, daily close with 31 March 2000 set to 100, April to June 2000" code=code_spring mcp="What were the daily closing prices of Microsoft (MSFT), the Nasdaq Composite (^IXIC) and the S&P 500 (^GSPC) from 31 March 2000 to 30 June 2000, rebased to 100 on 31 March 2000, and what were the daily changes on 3 April, 24 April and 7 June 2000, from FinancialModelingPrep?" %}

**By 24 April Microsoft had lost more than a third of its value, against about a quarter for the Nasdaq.** The second big blow came after Easter. Microsoft had reported its quarterly results the Thursday before, with its finance chief saying it remained "guarded about near-term growth" because companies were buying fewer computers.[^results] Over the long weekend, newspapers reported that the government would ask the judge to break the company up. On the Monday the shares lost about a sixth, their worst day of the whole case.

It is hard to pull the case apart from the market. The spring of 2000 was also when the internet bubble burst, and the Nasdaq, where Microsoft's shares traded, fell almost as fast in the first two weeks of April. What the two bad days show is the part that was Microsoft's own: it fell about twice as far as the Nasdaq on the first and more than three times as far on the second. When Jackson ordered the split on 7 June, into one company for Windows and one for Office and the rest of Microsoft's software,[^order] the shares barely moved, and the day after they fell further than the market. My reading is that investors had mostly priced it in by then.

## The Appeal Took the Break-Up off the Table

Jackson put his order on hold while Microsoft appealed. The case went to the full appeals court in Washington, which sits in the same building as the trial court and heard it in February 2001. On 28 June 2001 the seven judges agreed with Jackson that Microsoft had illegally kept its monopoly, but they threw out the break-up and took him off the case, because he had given interviews about it to reporters while it was still running. Microsoft said the ruling was "removing the breakup cloud from the company".[^appeal] The shares from the day of the order:

{% capture code_case %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT", "^IXIC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-05-01", end_date="2002-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# from the break-up order of 7 June 2000, and from the eve of the filing on 18 May 1998
after_order = close.loc["2000-06-07":] / close.loc["2000-06-07"] * 100
whole_case = close.loc["1998-05-15":] / close.loc["1998-05-15"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mat-case" src="/assets/data/article-charts.json" label="Share price of Microsoft against the S&P 500 and the Nasdaq Composite, daily close from the break-up order of 7 June 2000 and from 15 May 1998, to December 2002" code=code_case mcp="What were the daily closing prices of Microsoft (MSFT), the Nasdaq Composite (^IXIC) and the S&P 500 (^GSPC) from 7 June 2000 to 31 December 2002, rebased to 100 on 7 June 2000, and where did each stand on 31 December 2002 against its close of 15 May 1998, from FinancialModelingPrep?" %}

**Between its low of December 2000 and the day of the appeal, Microsoft's share price rose by three quarters, while the Nasdaq lost ground.** Much of that climb came in January and April 2001, in the months around the hearing. On the day itself the shares rose about as much as the Nasdaq, and my reading is that investors had expected the outcome. In November 2001 the Justice Department settled. Microsoft agreed to rules on how it dealt with computer makers and to share technical information with rivals, and it stayed in one piece. Judge Colleen Kollar-Kotelly approved the settlement a year later.

From the eve of the filing to the end of 2002, Microsoft's shares were up about a sixth, while the S&P 500 had lost about a fifth and the Nasdaq more than a quarter (the second tab). The case may still have cost the shareholders something. It was fought during the largest technology boom and bust in decades, and nobody can say where the shares would have been without it.

## The Business Kept Growing Through the Case

The case was about the way Microsoft sold Windows, and the court never touched the money it made from it. Here are its revenue, its operating income (what is left after the costs of running the business) and its net income for each fiscal year to June:

{% capture code_business %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1994-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# billions of dollars per fiscal year to 30 June
business = income.loc[["Revenue", "Operating Income", "Net Income"]].astype(float) / 1e9
operating_margin = business.loc["Operating Income"] / business.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="mat-business" src="/assets/data/article-charts.json" label="Revenue, operating income and net income of Microsoft in billions of US dollars, per fiscal year to June, 1995 to 2002 and 1995 to 2025" code=code_business mcp="What were the revenue, operating income and net income of Microsoft (MSFT) in each fiscal year from 1995 to 2025, and what was its operating margin in 2000 and in 2025, from FinancialModelingPrep?" %}

**Revenue nearly doubled between the fiscal years to June 1998 and 2002, and Microsoft kept more than 40 cents of operating income on every dollar of it.** Margins like that came from selling copies of software that cost almost nothing to make. The dip in net income in 2001 came from write-downs: Microsoft cut the recorded value of the stakes it had bought in other companies during the boom. It did not come from the case.

The settlement left that business whole. In the fiscal year to June 2025 Microsoft's revenue was about $280 billion, and it kept 46 cents of operating income on every dollar, close to the 48 cents of the year of the ruling (the second tab). By then Windows was a small part of the company, next to its cloud business and Office.

## Investors Paid Less for the Same Earnings

If the business kept growing and the shares went sideways, something else had to give. That was the price-to-earnings ratio, the number of years of current earnings that investors pay for a share. Here is Microsoft's at the end of each fiscal year:

{% capture code_pe %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSFT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2002-12-31", enforce_source="FinancialModelingPrep")

# share price at the end of each fiscal year to 30 June over diluted earnings per share
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
price_to_earnings = price_to_earnings.loc[:, "1996":"2002"]
```
{% endcapture %}
{% include ft-chart.html id="mat-pe" src="/assets/data/article-charts.json" label="Price-to-earnings ratio of Microsoft at the end of each fiscal year to June, 1996 to 2002" code=code_pe mcp="What was the price-to-earnings ratio of Microsoft (MSFT) at the end of each fiscal year from 1996 to 2002, from FinancialModelingPrep?" %}

**In June 1998, a month after the case was filed, a Microsoft share cost 65 times its yearly earnings, and in June 2002 it cost 39 times.** The ratio held up for most of the trial and was much lower two years after the ruling. By then the bubble had burst for every technology company. My reading is that the case was a small part of this. Investors in 1999 paid for growth that the next decade did not bring, and the ratio kept falling long after the settlement, as I describe in [Microsoft's lost decade](/articles/microsoft-lost-decade).

## Then and Now: Google Kept Chrome

A quarter of a century later the same court in Washington heard the largest American monopoly case since Microsoft's. In August 2024 Judge Amit Mehta ruled that Google had kept its search monopoly illegally, above all by paying Apple and others to make it the default search engine.[^google] The government asked him to order Google to sell its Chrome browser. Alphabet's share price from the last close before the ruling:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-07-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].astype(float)
close.index = close.index.astype(str)

# 2 August 2024, the last close before the ruling of 5 August 2024, set to 100
rebased = close.loc["2024-08-02":] / close.loc["2024-08-02"] * 100
remedies_day = close.pct_change().loc["2025-09-03"]
```
{% endcapture %}
{% include ft-chart.html id="mat-then-now" src="/assets/data/article-charts.json" label="Share price of Alphabet against the S&P 500, daily close with 2 August 2024 set to 100, August 2024 to December 2025" code=code_then_now mcp="What were the daily closing prices of Alphabet (GOOGL) and the S&P 500 (^GSPC) from 2 August 2024 to 31 December 2025, rebased to 100 on 2 August 2024, and what was the daily change on 3 September 2025, from FinancialModelingPrep?" %}

**When Mehta ruled in September 2025 that Google could keep Chrome, Alphabet's shares rose by 9% the next day.**[^remedies] He did order Google to share some of its search data with rivals and banned exclusive deals, much as the Microsoft settlement had set rules instead of splitting the company. By the end of 2025 Alphabet's shares were close to twice their level of the day before the first ruling.

In both cases the court found a monopoly kept by illegal means and then left the company whole. Alphabet's shares jumped on the day the remedy was known, while Microsoft's moved with the market on the day of its appeal, after months in which the shares had already climbed. Either way, what the court might take away moved the price more than the finding that the law had been broken. In a case like this I would watch how the shares do against their own market on the days the remedy becomes clearer, because that is where the case itself shows in the price.

[^doj]: [U.S. Department of Justice, "Justice Department Files Antitrust Suit Against Microsoft for Unlawfully Monopolizing Computer Software Markets", 18 May 1998](https://www.justice.gov/archive/atr/public/press_releases/1998/1764.htm){:target="_blank"}
[^case]: [U.S. Department of Justice, U.S. v. Microsoft Corporation: findings of fact, conclusions of law, appeal and final judgment](https://www.justice.gov/atr/cases/ms_index.htm){:target="_blank"}
[^ruling]: [PBS NewsHour, "Microsoft Violated Antitrust Laws", 3 April 2000](https://www.pbs.org/newshour/politics/law-jan-june00-microsoft_04-03){:target="_blank"}
[^results]: [Microsoft, "Microsoft Announces Quarterly Revenue and Income", 20 April 2000](https://news.microsoft.com/source/2000/04/20/microsoft-announces-quarterly-revenue-and-income/){:target="_blank"}
[^order]: [PBS NewsHour, "Microsoft: The Final Judgement", text of the order of 7 June 2000](https://www.pbs.org/newshour/politics/law-jan-june00-ruling_06-07){:target="_blank"}
[^appeal]: [Microsoft, "Microsoft Response to U.S. Court of Appeals Decision", 28 June 2001](https://news.microsoft.com/source/2001/06/28/microsoft-response-to-u-s-court-of-appeals-decision/){:target="_blank"}
[^google]: [NPR, "Google loses massive antitrust case over its search dominance", 5 August 2024](https://www.npr.org/2024/08/05/nx-s1-5064624/google-justice-department-antitrust-search){:target="_blank"}
[^remedies]: [NPR, "In a major antitrust ruling, a judge lets Google keep Chrome but levies other penalties", 2 September 2025](https://www.npr.org/2025/09/02/nx-s1-5478625/google-chrome-doj-antitrust-ruling){:target="_blank"}

### Data and method

**Source:** Microsoft's (MSFT) daily closing prices from 15 May 1998 to 31 December 2002, with the Nasdaq Composite (^IXIC) and the S&P 500 (^GSPC), its yearly accounts for the fiscal years to June 1995 to 2025 and its price-to-earnings ratios for 1996 to 2002 are from FinancialModelingPrep, as are Alphabet's (GOOGL) daily closing prices from 2 August 2024 to 31 December 2025. The dates and quotes of the case follow the court documents, filings and reports above.

**How the series is built:** prices are adjusted for splits and without dividends; Microsoft paid none until 2003. Microsoft's fiscal year ends on 30 June, so 2000 runs from July 1999 to June 2000. Operating income is revenue minus the costs of running the business, before interest, tax and investment gains and losses. The price-to-earnings ratio is the share price on the last trading day of the fiscal year over the diluted earnings per share of that year. Microsoft changed its accounting in 2003 to count employee share awards as a cost; FinancialModelingPrep's figures from fiscal 2003 follow the new method and those before it the old one, which is why the short tabs end in 2002.

**What I did to it:** each price chart is set to 100 on a stated day: 15 May 1998 (the last close before the filing), 31 March 2000 (before the talks failed), 7 June 2000 (the break-up order) and, for Alphabet, 2 August 2024. Microsoft fell 14.5% on 3 April 2000 (the Nasdaq 7.6%), 2.6% on 4 April and 15.6% on 24 April (the Nasdaq 4.4%), and stood at 62.7 on 24 April against 76.2 for the Nasdaq (31 March = 100). It rose 1.3% on 7 June and fell 2.4% on 8 June. From its low of 20 December 2000 to 28 June 2001 it rose 75.3%; against 7 June 2000 = 100 it was at 103.2 on 28 June 2001, when the Nasdaq was at 55.4. Against 15 May 1998 = 100 it was at 204.7 on 5 November 1999, 266.4 at its record close of 27 December 1999 and 115.6 on 31 December 2002, against 72.3 for the Nasdaq and 79.4 for the S&P 500. Revenue was $15.3 billion in fiscal 1998, $23.0 billion in 2000 and $28.4 billion in 2002, with an operating margin of 47.9% in 2000 and 42.0% in 2002; in fiscal 2025 revenue was $281.7 billion and the margin 45.6%. The price-to-earnings ratio was 65.1 in 1998, 47.1 in 2000 and 38.8 in 2002. Alphabet rose 9.1% on 3 September 2025 and ended 2025 at 187.8, the S&P 500 at 128.0.

**Limits:** the share price moves with the market as much as with the case, and the case ran through the rise and fall of the internet bubble, so the charts show the timing of events and not their effect. The Nasdaq Composite holds Microsoft itself, which makes the comparison with it a little kinder to Microsoft. The accounts are those FinancialModelingPrep reports.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the appeals court's opinion in [United States v. Microsoft Corp., 253 F.3d 34 (D.C. Cir. 2001)](https://www.justice.gov/atr/case-document/file/504276/dl){:target="_blank"}, which sets out why the monopoly finding stood and the break-up did not, and the [findings of fact of November 1999](https://www.justice.gov/atr/cases/f3800/msjudgex.htm){:target="_blank"}, on how Microsoft dealt with Netscape and the computer makers.

{% include ft-charts-script.html %}
