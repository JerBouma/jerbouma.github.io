---
title: "General Electric's Decline: The Bank Inside the Company"
seo_title: "General Electric's Decline in Numbers: Debt, Losses, Breakup"
date: 2027-01-26 15:00:00 +0100
last_modified_at: 2027-01-26
permalink: /articles/general-electric-decline
excerpt: "General Electric was once the most valuable company in the world, with a lender inside it that earned almost half the profit and later got the whole company into trouble."
description: "General Electric's decline in numbers: $524 billion of debt in 2008, a $22.8 billion loss in 2018, the split in three, and shares 42% below their 2000 record."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "It made light bulbs, jet engines and power turbines. A growing part of its profit came from somewhere else."
cover:
  image: /assets/images/articles/general-electric-decline/cover.jpg
  alt: "Black-and-white photograph of a long, pale factory building with three smoking chimneys behind it and a large car park full of 1940s cars in front."
  credit: "General Electric's turbine plant in Schenectady, New York, 1949, Gottscho-Schleisner Collection, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:General_Electric_turbine_plant,_Schenectady,_New_York._LOC_gsc.5a16169.jpg"
  position: "50% 45%"
  creator: "Gottscho-Schleisner, Inc."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 2000 the internet bubble had just begun to lose air, Apple was selling [candy-coloured computers](https://www.fa-mag.com/news/ge-s--500-billion-market-loss-is-like-erasing-facebook-41120.html){:target="_blank"} and no company in the world was worth more than General Electric. It traced its roots to Thomas Edison, it had been in the Dow Jones index without a break since 1907, and its chief executive, Jack Welch, had just been named [manager of the century](https://www.pbs.org/newshour/economy/former-ge-ceo-jack-welch-dies-at-84){:target="_blank"} by Fortune magazine.

The years that followed brought a rescue by Warren Buffett, three chief executives in little more than a year and in the end the break-up of the company. This is the story of how that happened, and it starts with the part of General Electric that did not make anything.

## The Company That Never Had a Bad Year

Welch, a chemical engineer, had taken over in 1981. He sold and closed businesses that did not lead their market and cut tens of thousands of jobs, which gave him the nickname [Neutron Jack](https://www.kuow.org/2020-03-02/jack-welch-legendary-ceo-of-general-electric-dead-at-84){:target="_blank"}. Under him the profit went up almost every year. Jeffrey Immelt, who succeeded him in September 2001, had been in the job for only a few days when the attacks of 11 September hit both [its jet engine and its insurance business](https://www.fa-mag.com/news/ge-s--500-billion-market-loss-is-like-erasing-facebook-41120.html){:target="_blank"}. Even then the profit kept rising. Net income per year:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31")

income = toolkit.get_income_statement()
net_income = income.loc["Net Income", "1990":"2024"]

change_2000_to_2007 = net_income["2007"] / net_income["2000"] - 1
years_with_a_rise = (net_income.diff().loc["1992":"2007"] > 0).sum()
losses_2017_to_2019 = net_income.loc["2017":"2019"].sum()
```
{% endcapture %}
{% include ft-chart.html id="ge-income" src="/assets/data/article-charts.json" label="Net income of General Electric per calendar year, 1990 to 2024" code=code_income mcp="What was the net income of General Electric (GE) in each year from 1990 to 2024, and how much did it rise between 2000 and 2007?" %}

**By 2007 almost half of the profit came from lending money.**

The lender was called GE Capital. It had started as a way to help customers pay for the company's own appliances and equipment, and under Welch it grew into something much larger. By the time of the financial crisis it leased aircraft, issued credit cards, lent to companies, owned offices and wrote mortgages in several countries, and [the annual report](https://www.sec.gov/Archives/edgar/data/40545/000004054509000012/frm10k.htm){:target="_blank"} shows what that brought in.

A lender can steer its profit from quarter to quarter far more easily than a factory can. It decides when to sell a building at a gain, and how much to set aside for loans that may go bad. I think that explains a good part of the smooth profits, although yearly figures can't prove it. The American market regulator, the SEC, later looked at the accounts of 2002 and 2003 and alleged that some of the accounting broke the rules on purpose. General Electric [paid $50 million to settle](https://www.ge.com/news/press-releases/ge-announces-sec-settlement-2002-2003-accounting-issues){:target="_blank"} in 2009, without admitting or denying it.

## A Lender Without Savers

An ordinary bank lends out the savings of its customers. GE Capital borrowed most of its money from investors, and did so cheaply because General Electric carried the highest credit rating there is, AAA, which it owed to its turbines and engines. A large part came from commercial paper, which are loans that run for a few weeks or months and are then replaced by new ones. Debt and shareholders' equity, the owners' own money in the company, at the end of each year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2024-12-31")

balance = toolkit.get_balance_sheet_statement()
balance = balance.loc[["Total Debt", "Short Term Debt", "Total Shareholder Equity", "Total Assets"], "1990":"2024"]

debt_to_equity = balance.loc["Total Debt"] / balance.loc["Total Shareholder Equity"]

# return on equity is the return on assets times the assets per dollar of equity
income = toolkit.get_income_statement()
net_income = income.loc["Net Income", "1990":"2024"]
return_on_equity = net_income / balance.loc["Total Shareholder Equity"]
return_on_assets = net_income / balance.loc["Total Assets"]
assets_to_equity = balance.loc["Total Assets"] / balance.loc["Total Shareholder Equity"]
```
{% endcapture %}
{% include ft-chart.html id="ge-debt" src="/assets/data/article-charts.json" label="Total debt and shareholders' equity of General Electric at the end of each year, 1990 to 2024, and debt as a multiple of equity" code=code_debt mcp="What were the total debt, the short-term debt, the total assets and the total shareholder equity of General Electric (GE) at the end of each year from 1990 to 2024?" %}

**At the end of 2008 General Electric owed five dollars for every dollar of its own.**

As long as the rating held this worked very well, because the company could borrow at one rate and lend at a higher one. The weak spot was time. More than a third of the debt had to be paid back within a year, while a lease on an aircraft or a mortgage runs for many years. So the company depended on investors who kept lending to it.

## September 2008: The Phone Call to Washington

When the investment bank Lehman Brothers failed in September 2008, many of those investors stopped lending. Henry Paulson, who was Treasury Secretary at the time, wrote in his book on the crisis that Immelt had already phoned him a week before to say that General Electric was struggling to sell its commercial paper. On the day Lehman went under he came by in person and said it was [very difficult to borrow for longer than overnight](https://www.propublica.org/article/paulson-ge-timeline){:target="_blank"}.

**In public the company kept saying that it had no trouble borrowing.**

Meanwhile it was raising money wherever it could. Two weeks after Lehman's failure it [sold $3 billion of preferred shares to Warren Buffett's Berkshire Hathaway](https://www.ge.com/news/press-releases/ge-announces-common-stock-offering-warren-buffett-announces-investment-ge){:target="_blank"}, on which it had to pay a dividend of 10% a year, and it sold new ordinary shares to the public as well. The Federal Reserve [stepped in to buy commercial paper](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081007c.htm){:target="_blank"}. In November, after Immelt had made his case in Washington, the government agreed to guarantee new debt of GE Capital as well, under a scheme drawn up for banks.

General Electric survived, and it even reported a profit for that year. In February 2009 it cut its dividend by two-thirds, [the first cut since 1938](https://www.nbcnews.com/id/wbna29431869){:target="_blank"}. Two weeks later it lost its AAA rating, which was the reason it had been able to borrow so cheaply.

## Back to Making Things

Immelt spent the next years making the lender smaller. In the spring of 2015 he went all the way and announced that [most of GE Capital would be sold](https://www.ge.com/news/press-releases/ge-create-simpler-more-valuable-industrial-company-selling-most-ge-capital-assets){:target="_blank"}, so that General Electric would be an industrial company again. Much of the money would go to the shareholders. The dividends and the company's purchases of its own shares:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2024-12-31")

cash_flow = toolkit.get_cash_flow_statement()
dividends = -cash_flow.loc["Dividends Paid", "2005":"2024"]
buybacks = -cash_flow.loc["Common Stock Purchased", "2005":"2024"]

paid_out_2015_to_2017 = (dividends + buybacks).loc["2015":"2017"].sum()

income = toolkit.get_income_statement()
net_income_2015_to_2017 = income.loc["Net Income", "2015":"2017"].sum()

balance = toolkit.get_balance_sheet_statement()
equity = balance.loc["Total Shareholder Equity", "2014":"2019"]
```
{% endcapture %}
{% include ft-chart.html id="ge-payout" src="/assets/data/article-charts.json" label="Dividends paid and shares bought back by General Electric per calendar year, 2005 to 2024" code=code_payout mcp="How much did General Electric (GE) pay in dividends and spend on buying back its own shares in each year from 2005 to 2024?" %}

**In three years, from 2015 to 2017, shareholders received about $52 billion from a company that lost money over the same period.**

The plan was that the factories would take over from the lender as the source of profit. At the end of 2015 General Electric completed [its largest industrial purchase ever](https://www.ge.com/news/press-releases/ge-completes-acquisition-alstom-power-and-grid-businesses){:target="_blank"}, the power business of the French company Alstom, which supplied gas and coal plants. The money that had gone to shareholders would not be there if the plan failed.

## Power and Insurance Went Wrong Together

It did fail. There were more power plants than needed and [wind and solar were getting cheaper fast](https://ieefa.org/wp-content/uploads/2019/06/General-Electric-Misread-the-Energy-Transition_June-2019.pdf){:target="_blank"}, so orders for large turbines collapsed within two years of the Alstom deal. Immelt left in the summer of 2017. His successor John Flannery had to deal with the consequences, and in December the power division announced that [12,000 people would lose their jobs](https://www.ge.com/news/press-releases/ge-power-announces-global-headcount-reduction-12000-jobs-part-plan-take-out-1){:target="_blank"}.

The second blow came from a corner of GE Capital that had taken on no new business for more than ten years. It carried the risk of long-term care policies, sold by other insurers, which pay for a nursing home or help at home in old age. [People lived longer and more of them needed that care than expected](https://www.ge.com/sites/default/files/GE_Insurance_Update_011618_2_0.pdf){:target="_blank"}, and in January 2018 the company said it would have to [put aside about $15 billion](https://www.ge.com/news/press-releases/ge-provides-update-insurance-review-62b-after-tax-gaap-charge-4q17){:target="_blank"} to keep the promises made in those policies.

**The lender was mostly sold, and its old promises were still on the books.**

General Electric was [taken out of the Dow Jones index](https://www.cnbc.com/2018/06/19/walgreens-replacing-ge-on-the-dow.html){:target="_blank"} that summer and replaced by a chain of drugstores. In the autumn Flannery was sent away after little more than a year, and the company wrote off nearly all the goodwill of its power business, the amount it had paid for acquisitions above the value of what it bought. The dividend went down to a single cent per quarter. The SEC concluded afterwards that investors had been misled about both power and insurance, and the company [paid $200 million](https://www.cnbc.com/2020/12/09/general-electric-pays-200-million-sec-fine-for-misleading-investors.html){:target="_blank"}, again without admitting or denying the findings.

## Twenty-Five Years Back to the Top

For the first time the board picked a chief executive [who had not come up through the company](https://ieefa.org/wp-content/uploads/2019/06/General-Electric-Misread-the-Energy-Transition_June-2019.pdf){:target="_blank"}: Lawrence Culp, who had led the industrial group Danaher. He sold businesses to pay off debt, and then the pandemic of 2020 grounded the airlines. The jet engine division planned to cut [up to a quarter of its staff](https://www.ge.com/news/press-releases/update-covid-19-ge-aviation-business-impact){:target="_blank"}. The shares of General Electric against the S&P 500, the index of large American companies:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
prices = history["Close"]
prices.index = prices.index.astype(str)
prices = prices.loc["2000-01-03":"2025-12-31"].dropna()

# both set to 100 on the highest close of General Electric
rebased = prices.loc["2000-08-28":] / prices.loc["2000-08-28"] * 100

# the first two tabs: to the end of 2009 and to the end of 2024
to_2009 = rebased.loc[:"2009-12-31"]
to_2024 = rebased.loc[:"2024-12-31"]

# where it stood at the end of 2025, and the first close above the record
end_of_2025 = rebased.loc["2025-12-31"]
change_in_2025 = prices.loc["2025-12-31"] / prices.loc["2024-12-31"] - 1
first_close_above_record = rebased.index[rebased["GE"] > 100][0]

lowest_close = prices["GE"].agg(["min", "idxmin"])
lows = rebased.loc[["2009-03-05", "2018-12-12", "2020-05-15", "2024-12-31"]]

# the same period with dividends reinvested
with_dividends = history["Adj Close"]["GE"]
with_dividends.index = with_dividends.index.astype(str)
total_return = with_dividends.loc["2024-12-31"] / with_dividends.loc["2000-08-28"] - 1
```
{% endcapture %}
{% include ft-chart.html id="ge-shares" src="/assets/data/article-charts.json" label="Share price of General Electric and the S&P 500, daily closing prices with 28 August 2000 set to 100, to the end of 2009, of 2024 and of 2025" code=code_shares mcp="What were the daily closing prices of General Electric (GE) and the S&P 500 from 28 August 2000 to 31 December 2025 when 28 August 2000 is set to 100, on which day did General Electric close lowest, and when did it first close above 100 again?" %}

**Someone who bought at the top in 2000 and reinvested every dividend was only about 6% ahead at the end of 2024.**

The index had almost quadrupled in the meantime, even without its dividends. The shares of General Electric fell three times along the way and reached their lowest point in the spring of the pandemic.

In November 2021 Culp announced that the company would [split into three](https://www.ge.com/news/press-releases/ge-plans-to-form-three-public-companies-focused-on-growth-sectors-of-aviation){:target="_blank"}. The medical scanners went their own way in early 2023 and the power and wind business in the spring of 2024. What remained makes jet engines and is called GE Aerospace.

By then airlines were flying again and [ordered engines and maintenance](https://www.geaerospace.com/news/press-releases/ge-aerospace-announces-fourth-quarter-2025-results){:target="_blank"} in large numbers, and in September 2025 the share price passed the old record, with the two spin-offs taken into account. In December 2025 it was about 7% above it.

## Then and Now: Siemens Met the Same Slump With Less Debt

Siemens, the German maker of trains, turbines and medical scanners, was the closest thing General Electric had to a twin in Europe. The collapse in orders for large turbines hit it just as suddenly, and it announced [6,900 job cuts](https://www.cnbc.com/2017/11/16/siemens-to-cut-6900-jobs-worldwide-half-of-them-in-germany.html){:target="_blank"} three weeks before the American company announced its own. It also broke itself up: the medical business was [listed in 2018](https://www.siemens-healthineers.com/press/releases/pr-2018030202coen.html){:target="_blank"} and the power business [followed in 2020](https://assets.new.siemens.com/siemens/assets/api/uuid:3f251b8e-9078-4f9c-b952-d48a8352ca78/HQCOPR202009276009EN.pdf){:target="_blank"}. The debt of both companies compared with their equity:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SIE.DE", "GE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2024-12-31", convert_currency=False)

balance = toolkit.get_balance_sheet_statement()
income = toolkit.get_income_statement()

# Siemens: fiscal years to 30 September, in billions of euros
debt = balance.loc[("SIE.DE", "Total Debt"), "2005":"2024"] / 1e9
equity = balance.loc[("SIE.DE", "Total Shareholder Equity"), "2005":"2024"] / 1e9
net_income = income.loc[("SIE.DE", "Net Income"), "2005":"2024"] / 1e9

debt_to_equity = balance.xs("Total Debt", level=1).loc[:, "2005":"2024"] / balance.xs("Total Shareholder Equity", level=1).loc[:, "2005":"2024"]
```
{% endcapture %}
{% include ft-chart.html id="ge-then-now" src="/assets/data/article-charts.json" label="Debt as a multiple of shareholders' equity at Siemens and General Electric, and the debt, equity and net income of Siemens per fiscal year to 30 September, 2005 to 2024" code=code_then_now mcp="What were the total debt, the total shareholder equity and the net income of Siemens (SIE.DE) in euros in each fiscal year from 2005 to 2024, and how does its debt to equity compare with that of General Electric (GE)?" %}

**In 2018 the debt of General Electric was more than three times its equity, and at Siemens it was smaller than the equity.**

Siemens reported a profit in every year of the chart. It could decide for itself when to split and in which order, while General Electric first had to sell what it could to pay off its debts. The two differ in more than their debt, so I would not put everything down to that. However, it did decide how much room each had when things went wrong, much as [the cash on hand decided what Apple had to give up in 1997](/articles/apple-turnaround-1997).

Profits made with borrowed money look the same in the net income line as any other profits. For an industrial company with a finance arm I would therefore look at the balance sheet first: how much debt there is for each dollar of equity, how much of it has to be renewed within a year, and whether more is paid out to shareholders than is earned. At General Electric the first two already looked worrying in 2007, the year of its record profit. They can't tell when lenders will stop lending, but they do show how much depends on them.

### Data and method

**Source:** the annual income statements, balance sheets and cash flow statements of General Electric for 1990 to 2024 and of Siemens for the fiscal years 2005 to 2024, and the daily closing prices of the S&P 500 from 2000 to 2025, all from FinancialModelingPrep. The daily closing prices of General Electric from 2000 to 2025 are from Yahoo Finance. The dated events, the profit of GE Capital, the terms of the share sales of October 2008, the charges of 2018 and the dividends per share come from General Electric's reports and press releases filed with the SEC, listed under Further reading, and the other events from the sources linked in the text. The value of about $600 billion in August 2000 is from a [Bloomberg report](https://www.fa-mag.com/news/ge-s--500-billion-market-loss-is-like-erasing-facebook-41120.html){:target="_blank"}. The dates of the Siemens transactions come from the press releases of [Siemens Healthineers](https://www.siemens-healthineers.com/press/releases/pr-2018030202coen.html){:target="_blank"} and [Siemens](https://assets.new.siemens.com/siemens/assets/api/uuid:3f251b8e-9078-4f9c-b952-d48a8352ca78/HQCOPR202009276009EN.pdf){:target="_blank"}.

**How the series is built:** General Electric's fiscal year is the calendar year, and Siemens' ends on 30 September. Net income is the amount attributed to ordinary shareholders, and some years carry the restated figure of a later annual report. The balance sheet is that of the whole group, with GE Capital consolidated. The share price is adjusted for the 1-for-8 reverse split of 30 July 2021 and for the two spin-offs, and not for dividends, except in the one figure where I say so. The dividends per share in the text are the amounts as declared at the time.

**What I did to it:** debt is short-term and long-term borrowing together, and debt to equity divides it by the shareholders' equity without minority interests. Return on equity and return on assets are the net income of a year divided by the equity and the assets at the end of that year. Dividends and buybacks are the cash amounts of the cash flow statement with the sign turned. Both share price lines are set to 100 on 28 August 2000. Siemens' figures are converted to billions of euros. I left revenue out, because the revenue of later years is restated without the businesses that were sold and cannot be compared with the earlier years.

**Limits:** the statements do not split General Electric into its industrial part and GE Capital, so the share of GE Capital in the profit comes from the annual report and the leverage is that of the group. The buybacks leave out the exchange of GE shares for shares of Synchrony Financial in November 2015, in which no cash was paid and which retired $20.4 billion of shares. The spin-off adjustment assumes that the value of the new shares stayed in General Electric, which is one of several ways to treat it. The explanation I give for the smooth profit line is a reading and cannot be tested with annual numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** General Electric, "[Annual Report on Form 10-K for the fiscal year ended December 31, 2008](https://www.sec.gov/Archives/edgar/data/40545/000004054509000012/frm10k.htm){:target="_blank"}" (February 2009), with the earnings and borrowings of the financial services arm. General Electric, "[GE to Create Simpler, More Valuable Industrial Company by Selling Most GE Capital Assets](https://www.sec.gov/Archives/edgar/data/40545/000004054515000036/ge8kex99apr10.htm){:target="_blank"}" (press release, 10 April 2015), for the plan to sell GE Capital and the buyback of up to $50 billion. General Electric, "[Annual Report on Form 10-K for the fiscal year ended December 31, 2018](https://www.sec.gov/Archives/edgar/data/40545/000004054519000014/ge10-k2018.htm){:target="_blank"}" (February 2019), for the goodwill write-off, the insurance charge and the dividend.

{% include ft-charts-script.html %}
