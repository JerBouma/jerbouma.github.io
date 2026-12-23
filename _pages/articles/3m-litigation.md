---
title: "3M's Earplug and PFAS Lawsuits: Two Thirds Off the Shares"
seo_title: "3M's Earplug and PFAS Lawsuits, 2018 to 2025"
date: 2033-09-20 15:00:00 +0200
last_modified_at: 2033-09-20
permalink: /articles/3m-litigation
excerpt: "Lawsuits over military earplugs and PFAS chemicals cost 3M more than $14 billion in charges in 2023 and led to its first yearly loss since at least 1985. Its shares lost two thirds from their high of January 2018."
description: "How the Combat Arms earplug and PFAS lawsuits hit 3M's profit, cash, balance sheet and share price from 2018 to 2025, and what changed once it settled."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "3M made Post-it notes, tape and tens of thousands of other ordinary products. Two of them, an earplug and a family of chemicals, ended up in court in hundreds of thousands of claims."
cover:
  image: /assets/images/articles/3m-litigation/cover.jpg
  alt: "The aircraft carrier USS John F. Kennedy at sea in 1987, seen from ahead and above, with its whole flight deck covered in white firefighting foam during a test of its foam system."
  credit: "Aqueous film-forming foam system test on USS John F. Kennedy (CV-67), PH2 Day, US Navy, 1987, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Aqueous_film-forming_foam_system_test_on_USS_JF_Kennedy_(CV-67)_1987.JPEG"
  position: "50% 45%"
  creator: "PH2 Day, US Navy"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 2018 3M paid $9.1 million to settle a claim by the US government. A rival earplug maker had told the Justice Department that the Combat Arms earplug, which soldiers wore in Iraq and Afghanistan, was too short to sit tight in some ears and could loosen without the wearer noticing.[^doj] For a company that earned about $5 billion that year, it was a rounding error. Within a few years, veterans who blamed the earplug for their hearing loss had filed so many lawsuits against 3M that they became the largest set of cases ever brought together in an American federal court.

At the same time 3M faced a second wave of claims over PFAS, the "forever chemicals" it had made for decades for Scotchgard, which keeps stains off fabrics, for coatings and for the foam that firefighters and the navy sprayed on burning fuel. How much did the two cost a company that had made a profit in every year since at least 1985? In 2023 they turned 3M's profit into a loss of about $7 billion, and by then its shares had lost two thirds of their value. Yet the business kept bringing in cash, and once the bill had a limit, the shares won back a good part of the fall. The figures are 3M's accounts for 1985 to 2025 and its share price from 2018 to 2025.

## Two Old Products, Two Floods of Claims

Neither product was new. The earplug came with Aearo Technologies, a maker of safety equipment that 3M bought in 2008, and Aearo had sold it to the army from the early 2000s. After the settlement of 2018, the veterans' lawyers took up the same claim, and the cases were brought together before one federal judge in Pensacola, Florida. By 2023 there were about 260,000 of them.

The PFAS claims went back further. These chemicals don't break down in nature, and over the decades they reached the water that millions of Americans drink. In February 2018, on the day the jury was to be chosen, 3M settled a suit by the state of Minnesota for $850 million.[^mn] Cities and water companies across the country followed with suits of their own, many over foam that had been used at airports and military bases.

Investors saw the bill grow for five years:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MMM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# 3M and the S&P 500 = 100 at the close of 2 January 2018
rebased = close / close.loc["2018-01-02"] * 100
to_2023 = rebased.loc[:"2023-12-29"]
```
{% endcapture %}
{% include ft-chart.html id="mmm-price" src="/assets/data/article-charts.json" label="Share price of 3M against the S&P 500, 2 January 2018 set to 100, 2018 to 2023 and 2018 to 2025" code=code_price mcp="What were the daily closing prices of 3M (MMM) and the S&P 500 (^GSPC) from 2 January 2018 to 31 December 2025, rebased to 100 on 2 January 2018?" %}

**From its high of January 2018 to its low of October 2023, 3M's share price fell by two thirds, while the S&P 500 rose by almost half.** Not all of that was the lawsuits, as sales also slowed after the pandemic. But the court news kept getting worse for 3M. Juries in the first earplug trials awarded veterans large sums, and in July 2022 3M put Aearo into bankruptcy, a route that would have settled all earplug claims at once. In June 2023 a judge threw out the bankruptcy case, and 3M was back to facing every claim on its own.

## A $7 Billion Loss in One Year

In the end 3M reached two large settlements in the summer of 2023. In June it agreed to pay US public water systems at least $10.5 billion, spread over thirteen years, to clean PFAS out of drinking water.[^pws] In August it agreed to pay $6 billion for the earplug claims, most of it in cash and the rest in shares.[^cae] It had already said in December 2022 that it would stop making PFAS altogether by the end of 2025.[^exit]

Accounting rules make a company book an expected settlement as a cost on the day it becomes likely, even when the money goes out years later. So the whole bill landed in 2023:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MMM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
cash_flow = toolkit.get_cash_flow_statement()

net_income = income.loc["Net Income", "1985":"2025"]
cash_from_operations = cash_flow.loc["Cash Flow from Operations", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mmm-cash" src="/assets/data/article-charts.json" label="Net income and cash from operations of 3M, 2015 to 2025, and net income 1985 to 2025" code=code_cash mcp="What were the yearly net income of 3M (MMM) from 1985 to 2025 and its cash flow from operations from 2015 to 2025?" %}

**The 2023 loss was 3M's first yearly loss since at least 1985, as far back as these accounts go.** The charges for the two settlements came to more than $14 billion before tax.[^tenk23] The business itself carried on much as before: cash from operations, the money it brought in before any investment, was close to $7 billion in 2023, about as much as in earlier years. The loss came from payments that were still to be made.

## The Cash Left Later

Those payments started in earnest in 2024. Until it is paid, a settlement sits on the balance sheet as a liability, money the company still owes. 3M books it among its other liabilities, which jumped in 2023, while the value of the company in its books, its shareholders' equity, fell by two thirds:

{% capture code_liabilities %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MMM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

balance = toolkit.get_balance_sheet_statement()

other_liabilities = balance.loc["Other Current Liabilities", "2015":"2025"] + balance.loc["Other Non Current Liabilities", "2015":"2025"]
equity = balance.loc["Total Equity", "2015":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mmm-liab" src="/assets/data/article-charts.json" label="Other liabilities and shareholders' equity of 3M, 2015 to 2025" code=code_liabilities mcp="What were the other current liabilities, other non-current liabilities and total equity of 3M (MMM) at the end of each year from 2015 to 2025?" %}

**By the end of 2025, 3M had paid $8.2 billion of the two settlements.**[^tenk25] Cash from operations fell from about $7 billion in 2023 to about $2 billion in 2024 and stayed close to that in 2025.

The spin-off of Solventum, the health care business, in April 2024 also took some of the cash flow with it. 3M halved its dividend after the spin-off, which ended more than six decades of yearly increases. The company that was left is smaller too, with sales of about $25 billion in 2025, against $34 billion in 2022, when health care was still part of it.

What the settlements did do was put a ceiling on the bill. The payments are fixed in amount and spread over years, up to 2029 for the earplugs and 2036 for the water systems. In 2025 3M earned about $3.3 billion. At the end of December 2025 its share price was more than twice its low of October 2023, though still about a quarter below its high of January 2018. My reading is that investors were more afraid of a bill with no limit than of a large one with a payment schedule, but the share price can't separate that from the rest of what changed at 3M.

## Then and Now: Hawaiian Electric After the Maui Fires

On 8 August 2023, three weeks before 3M settled the earplug claims, fires driven by hurricane winds burnt down the town of Lahaina on Maui and killed about 100 people. Power lines of Hawaiian Electric, the utility for most of the islands, were blamed for starting at least one of them, and lawsuits followed within days. A year later the utility, the landowners, the state and others agreed to pay about $4 billion to the victims. Hawaiian Electric's part was about $2 billion, spread over four years.[^he] For a company that earned around $200 million a year, that was about ten years of profit, and the shares showed it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"].loc["2023-08-07":"2025-12-31"]

# Hawaiian Electric and the S&P 500 = 100 at the close of 7 August 2023
rebased = close / close.loc["2023-08-07"] * 100

net_income = toolkit.get_income_statement().loc["Net Income", "2021":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="mmm-then-now" src="/assets/data/article-charts.json" label="Share price of Hawaiian Electric against the S&P 500, 7 August 2023 set to 100, to 2025, and its net income 2021 to 2025" code=code_then_now mcp="What were the daily closing prices of Hawaiian Electric (HE) and the S&P 500 (^GSPC) from 7 August 2023 to 31 December 2025, rebased to 100 on 7 August 2023, and the yearly net income of Hawaiian Electric from 2021 to 2025?" %}

**At the end of 2025 Hawaiian Electric's shares were still two thirds below their price on the day before the fires.** They fell further than 3M's, and unlike 3M's they did not come back after the settlement, mostly because of the size of the bill. 3M's bill came to about three years of its profit and could be paid from the cash its business made. Hawaiian Electric could not pay its bill that way, so it stopped its dividend, sold most of its bank and issued new shares to pay.

For a company facing claims like these, I would compare the size of the possible bill with a year of cash from operations. Next to that, I would check whether the claims can still grow or a settlement has capped them, and over how many years the payments are spread. At 3M the loss in the accounts came in 2023, while the cash went out in the years after it, which is why I would read the income statement and the cash flow statement side by side.

[^doj]: [US Department of Justice, "3M Company Agrees to Pay $9.1 Million to Resolve Allegations That it Supplied the United States With Defective Dual-Ended Combat Arms Earplugs", 26 July 2018](https://www.justice.gov/archives/opa/pr/3m-company-agrees-pay-91-million-resolve-allegations-it-supplied-united-states-defective-dual){:target="_blank"}
[^mn]: [Minnesota Attorney General, the 3M lawsuit and the settlement of 20 February 2018](https://www.ag.state.mn.us/Office/Cases/3M/default.asp){:target="_blank"}
[^pws]: [NPR, "3M reaches $10.3 billion settlement over contamination of water systems", 22 June 2023](https://www.npr.org/2023/06/22/1183922303/3m-reaches-10-3-billion-settlement-over-contamination-of-water-systems){:target="_blank"}
[^cae]: [3M, "3M Announces Combat Arms Settlement", 29 August 2023](https://news.3m.com/2023-08-29-3M-Announces-Combat-Arms-Settlement){:target="_blank"}
[^exit]: [3M, "3M to Exit PFAS Manufacturing by the End of 2025", 20 December 2022](https://news.3m.com/2022-12-20-3M-to-Exit-PFAS-Manufacturing-by-the-End-of-2025){:target="_blank"}
[^tenk23]: [3M Company, Form 10-K for the year ended 31 December 2023](https://www.sec.gov/Archives/edgar/data/66740/000006674024000016/mmm-20231231.htm){:target="_blank"}
[^tenk25]: [3M Company, Form 10-K for the year ended 31 December 2025](https://www.sec.gov/Archives/edgar/data/66740/000006674026000014/mmm-20251231.htm){:target="_blank"}
[^he]: [PBS NewsHour (Associated Press), "Parties in lawsuits seeking damages for Maui wildfires reach $4 billion global settlement", 2 August 2024](https://www.pbs.org/newshour/nation/parties-in-lawsuits-seeking-damages-for-maui-wildfires-reach-4-billion-global-settlement){:target="_blank"}

### Data and method

**Source:** 3M's (MMM) yearly income statements for 1985 to 2025 and its cash flow statements and balance sheets for 2015 to 2025; Hawaiian Electric Industries' (HE) income statements for 2021 to 2025; daily closing prices of 3M and the S&P 500 (^GSPC) from 2 January 2018 to 31 December 2025 and of Hawaiian Electric from 7 August 2023 to 31 December 2025; all from FinancialModelingPrep. The settlements and their charges follow 3M's annual reports and the sources above.

**How the series is built:** net income and cash from operations are as reported, including the food safety business that 3M split off in 2022 and Solventum, spun off on 1 April 2024. Revenue from 2023 is shown without Solventum, as 3M restated it, so it is not comparable with earlier years. Other liabilities are the sum of the provider's other current and other non-current liabilities; 3M's annual reports say the settlement accruals sit in those two lines, next to pensions, taxes and other items. 3M's share prices before 1 April 2024 are adjusted by the data provider for the Solventum spin-off. Share prices leave out dividends, and the S&P 500 is a price index.

**What I did to it:** share prices are rebased to 100 on the first day of each chart. 3M's highest close was on 26 January 2018 and its lowest on 23 October 2023, 66.9% lower on the adjusted prices; the S&P 500 rose 46.8% over the same days. At the close of 31 December 2025 3M was 2.24 times its 2023 low and 26.0% below its 2018 high. Net income was $5.78 billion in 2022, with a gain of about $2.7 billion on the food safety split-off, -$7.00 billion in 2023, $4.17 billion in 2024 and $3.25 billion in 2025. Cash from operations was $6.68 billion in 2023, $1.82 billion in 2024 and $2.31 billion in 2025. Other liabilities rose from $8.62 billion at the end of 2022 to $24.10 billion at the end of 2023 and were $16.63 billion at the end of 2025; equity fell from $14.77 billion to $4.87 billion. Hawaiian Electric closed at $37.36 on 7 August 2023, at $7.74 at its low of 8 July 2024 and at $12.30 on 31 December 2025, 67.1% below its price before the fires; its net income was -$1.43 billion in 2024.

**Limits:** the share price moved for more reasons than the lawsuits, and the data can't say how much of the fall each one caused. The charges are estimates of settlements that pay out over many years, and many PFAS claims by people and states that the water settlement did not cover were still open at the end of 2025. Hawaiian Electric's loss of 2024 also includes the sale of its bank.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the US Environmental Protection Agency's page on [PFAS explained](https://www.epa.gov/pfas/pfas-explained){:target="_blank"}, on what these chemicals are and why they last; and the decision of the US Bankruptcy Court for the Southern District of Indiana of 9 June 2023 dismissing the Aearo Technologies case, summarised in [3M's statement of that day](https://news.3m.com/2023-06-09-3M-Reinforces-Preparedness-to-Defend-Combat-Arms-Earplug-Litigation-Docket){:target="_blank"}.

{% include ft-charts-script.html %}
