---
title: "How to Get a Company's Fundamentals in Python"
seo_title: "Get a Company's Financial Statements in Python"
date: 2027-05-25 15:00:00 +0200
last_modified_at: 2027-05-25
permalink: /articles/get-company-fundamentals-in-python
excerpt: "Three method calls give you a company's income statement, balance sheet and cash flow statement as tables in Python, with the same line names for every company. Five worked examples, from Netflix's growth to Amazon's $132 billion of capital spending in 2025."
description: "Get the income statement, balance sheet and cash flow statement of any company in Python: growth, common-size, quarterly and trailing figures in a few lines."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "Copying figures from an annual report into a spreadsheet takes an afternoon per company, and the line names change from one report to the next. In Python it takes three lines, for as many companies as you like."
key_points:
  - "One Toolkit object gives the income statement, balance sheet and cash flow statement of every ticker you pass it, with the same line names for each company."
  - "Five worked examples show what comes back, such as Amazon's capital spending of $132 billion in 2025, which left $7.7 billion of free cash flow from $77.7 billion of profit."
  - "Fiscal years are shown as the calendar year they mostly fall in, so an end date of 31 December leaves out Nvidia's year to January 2026."
image: /assets/images/articles/get-company-fundamentals-in-python/cover.jpg
cover:
  image: /assets/images/articles/get-company-fundamentals-in-python/cover.jpg
  alt: "An elderly bookkeeper in a red cap and a silk gown trims his quill at a desk with papers, an hourglass and a shelf of ledgers."
  credit: "The Bookkeeper, Philip van Dijk, c. 1725, Mauritshuis, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Philip_van_Dijk_-_The_Bookkeeper_-_30_-_Mauritshuis.jpg"
  position: "50% 40%"
  creator: "Philip van Dijk"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
Every listed company in the United States files an income statement, a balance sheet and a cash flow statement each year, and most of them each quarter as well. The numbers are public, but getting them into a form you can work with is another matter. Annual reports are long PDFs, and the same item is called "net sales" by one company and "total revenues" by the next, so comparing a few companies by hand quickly becomes an afternoon of copying and checking.

How do you get those three statements as tables in Python? With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, it takes one object and three method calls: `get_income_statement`, `get_balance_sheet_statement` and `get_cash_flow_statement`. Each one returns a pandas DataFrame with the line items as rows and the years as columns, using the same line names for every company, so comparing ten companies takes no longer than looking at one. Below are five worked examples with statements up to the 2025 fiscal year, retrieved on 20 December 2026.

<div class="ca-strip">
  <div><strong>3 lines</strong><span>from import to a full income statement</span></div>
  <div><strong>3 statements</strong><span>income, balance sheet and cash flow</span></div>
  <div><strong>5</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, free data plan to start</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The statements come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the annual examples in this article.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance, which has fewer years and a shorter list of line items. Every example below uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key.

## Getting the Three Statements

The steps are the same for every company:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with your tickers, your key and the period you want.
3. Call the statement you need. The data is downloaded once and reused by every later call on the same object.
{: .ca-steps}

To create a Toolkit for Netflix from 2021 to the end of 2025:

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")
```

To get the three statements, each as a DataFrame:

```python
income_statement = toolkit.get_income_statement()
balance_sheet = toolkit.get_balance_sheet_statement()
cash_flow_statement = toolkit.get_cash_flow_statement()
```

The income statement has 31 rows, from Revenue and Cost of Goods Sold down to earnings per share (EPS) and the share count. The balance sheet has 53 rows and the cash flow statement 39. You rarely need all of them, so `show_columns` keeps only the lines you name:

```python
toolkit.get_income_statement(show_columns=["Revenue", "Net Income"])
```

Which returns:

| | 2021 | 2022 | 2023 | 2024 | 2025 |
|:--|--:|--:|--:|--:|--:|
| Revenue | 29,697,844,000 | 31,615,550,000 | 33,723,297,000 | 39,000,966,000 | 45,183,036,000 |
| Net Income | 5,116,228,000 | 4,491,924,000 | 5,407,990,000 | 8,711,631,000 | 10,981,201,000 |

The amounts are in the company's reporting currency, here US dollars. Pass several tickers and the rows get an extra level for the ticker, so `income_statement.loc["NFLX"]` gives you the rows of one company.

## What You Can Get

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#netflix-income-statement"><i class="fas fa-chart-line" aria-hidden="true"></i>Netflix's growth</a>
  <a href="#costco-versus-visa"><i class="fas fa-percent" aria-hidden="true"></i>Costco vs Visa margins</a>
  <a href="#boeing-balance-sheet"><i class="fas fa-plane" aria-hidden="true"></i>Boeing's balance sheet</a>
  <a href="#amazon-cash-flow"><i class="fas fa-coins" aria-hidden="true"></i>Amazon's cash flow</a>
  <a href="#quarterly-and-trailing"><i class="fas fa-calendar-days" aria-hidden="true"></i>Quarters and TTM</a>
</div>

### How fast have Netflix's sales and profits grown? {#netflix-income-statement}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How have Netflix's revenue, operating income and net income developed since 2021, and how fast did each grow?<span class="ca-q__tool">Finance Toolkit · get_income_statement</span></p></div>

To get the three lines, and their growth on the year before with `growth=True`:

```python
toolkit.get_income_statement(show_columns=["Revenue", "Operating Income", "Net Income"])
toolkit.get_income_statement(growth=True, show_columns=["Revenue", "Operating Income", "Net Income"])
```

When plotted:

{% capture code_netflix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

amounts = toolkit.get_income_statement(show_columns=["Revenue", "Operating Income", "Net Income"])
growth = toolkit.get_income_statement(growth=True, show_columns=["Revenue", "Operating Income", "Net Income"])
```
{% endcapture %}
{% include ft-chart.html id="pyfund-netflix" src="/assets/data/article-charts.json" label="Revenue, operating income and net income of Netflix" code=code_netflix mcp="Give the revenue, operating income and net income of Netflix per fiscal year from 2021 to 2025, and their growth on the year before." %}

Revenue grew every year, from $29.7 billion in 2021 to $45.2 billion in 2025, while net income more than doubled to $11.0 billion. The growth tab shows where revenue and net income moved differently. In 2022, the year Netflix lost subscribers for the first time in a decade, sales still rose 6% but net income fell 12%. In 2024 sales rose 16% and net income 61%, so most of the extra revenue ended up as profit.

<div class="ca-take"><p>Profit grew far faster than sales, which is what a wider margin looks like in an income statement.</p></div>

### How much of each dollar of sales do Costco and Visa keep? {#costco-versus-visa}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the income statements of Costco and Visa as a share of revenue: how much of every dollar of sales is left as gross profit, operating income and net income?<span class="ca-q__tool">Finance Toolkit · get_income_statement · common_size</span></p></div>

A retailer with $275 billion in sales and a payments network with $40 billion can't be compared on amounts. With `common_size=True` every line becomes a share of revenue (of total assets for the balance sheet), and both tickers go into one Toolkit:

```python
companies = Toolkit(["COST", "V"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

companies.get_income_statement(common_size=True, show_columns=["Gross Profit", "Operating Income", "Net Income"])
```

When plotted:

{% capture code_common_size %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["COST", "V"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

common_size = companies.get_income_statement(common_size=True, show_columns=["Gross Profit", "Operating Income", "Net Income"])
```
{% endcapture %}
{% include ft-chart.html id="pyfund-common-size" src="/assets/data/article-charts.json" label="Gross, operating and net margin of Costco and Visa" code=code_common_size mcp="Give the common-size income statements of Costco and Visa from 2021 to 2025: gross profit, operating income and net income as a share of revenue per fiscal year." %}

Costco kept 2.9 cents of every dollar of sales as profit in 2025 and Visa 49.6 cents, a gap that mostly comes from the two business models. Costco sells goods at close to what it paid for them and earns its money on volume and membership fees, while Visa's costs barely grow with the number of payments it handles. Next to that, the common-size view makes a change easy to spot: Visa's net margin, the share of sales left as profit, dropped from 55% to 50% in 2025, a fall you would hardly see in the amounts.

<div class="ca-take"><p>Common-size statements put a retailer and a payments network on the same scale, and show how differently they make money.</p></div>

### How much does Boeing owe, and what is left for shareholders? {#boeing-balance-sheet}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show Boeing's total debt, cash and total equity at the end of each year since 2021.<span class="ca-q__tool">Finance Toolkit · get_balance_sheet_statement</span></p></div>

The balance sheet is a snapshot at the end of each fiscal year. To get Boeing's debt, cash and equity:

```python
boeing = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

boeing.get_balance_sheet_statement(show_columns=["Total Debt", "Cash and Cash Equivalents", "Total Equity"])
```

When plotted:

{% capture code_boeing %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

boeing = Toolkit(["BA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

balance_sheet = boeing.get_balance_sheet_statement(show_columns=["Total Debt", "Cash and Cash Equivalents", "Total Equity"])
```
{% endcapture %}
{% include ft-chart.html id="pyfund-boeing" src="/assets/data/article-charts.json" label="Total debt, cash and total equity of Boeing" code=code_boeing mcp="Give Boeing's total debt, cash and cash equivalents and total equity at each fiscal year end from 2021 to 2025." %}

Boeing's equity was below zero for four of these five years, at its lowest −$17.2 billion at the end of 2023. Years of share buybacks had already eaten into it. Then, in 2019, two crashes led to the grounding of the 737 MAX, which kept the plane out of the sky for almost two years, and the pandemic followed. The losses of those years pushed equity below zero. After a large share sale in late 2024, equity was back above zero by the end of 2025, at $5.5 billion, while debt was about $54 billion in both 2024 and 2025.

<div class="ca-take"><p>Debt hardly moved, so Boeing's balance sheet recovered on the equity side, with new money from shareholders.</p></div>

### Where did Amazon's cash go? {#amazon-cash-flow}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare Amazon's operating cash flow, capital expenditure and free cash flow with its net income since 2021.<span class="ca-q__tool">Finance Toolkit · get_cash_flow_statement</span></p></div>

The cash flow statement shows what the income statement leaves out: the money spent on buildings and equipment. To get Amazon's cash flows next to its net income:

```python
amazon = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

amazon.get_cash_flow_statement(show_columns=["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Net Income"])
```

When plotted:

{% capture code_amazon %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

amazon = Toolkit(["AMZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

cash_flow = amazon.get_cash_flow_statement(show_columns=["Operating Cash Flow", "Capital Expenditure", "Free Cash Flow", "Net Income"])
```
{% endcapture %}
{% include ft-chart.html id="pyfund-amazon" src="/assets/data/article-charts.json" label="Operating cash flow, capital expenditure, free cash flow and net income of Amazon" code=code_amazon mcp="Give Amazon's operating cash flow, capital expenditure, free cash flow and net income per fiscal year from 2021 to 2025." %}

Amazon's operating cash flow reached $139.5 billion in 2025, but capital expenditure rose to $131.8 billion, much of it for data centres for artificial intelligence. That left $7.7 billion of free cash flow, the cash that remains after this spending, against a net income of $77.7 billion. The second tab shows the two moving apart: profit rose every year after 2022, while free cash flow fell in 2025 to about a quarter of the year before.

<div class="ca-take"><p>In 2025 Amazon reinvested almost all of its operating cash flow, so its profit says little about the cash it had left.</p></div>

### What were Netflix's sales over the last twelve months? {#quarterly-and-trailing}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Show Netflix's revenue per quarter since 2023, and the revenue over the last four quarters at each quarter end.<span class="ca-q__tool">Finance Toolkit · get_income_statement · quarterly, trailing</span></p></div>

Annual statements come out once a year, so between annual reports analysts use the trailing twelve months (TTM): the sum of the last four quarters. With `quarterly=True` the Toolkit returns quarters, and `trailing=4` adds up each quarter with the three before it:

```python
quarters = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-12-31", quarterly=True)

quarters.get_income_statement(show_columns="Revenue")
quarters.get_income_statement(trailing=4, show_columns="Revenue")
```

When plotted:

{% capture code_quarterly %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

quarters = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-12-31", quarterly=True)

per_quarter = quarters.get_income_statement(show_columns="Revenue")
trailing_twelve_months = quarters.get_income_statement(trailing=4, show_columns="Revenue")
```
{% endcapture %}
{% include ft-chart.html id="pyfund-quarterly" src="/assets/data/article-charts.json" label="Netflix's revenue per quarter and over the last four quarters" code=code_quarterly mcp="Give Netflix's revenue per quarter from the first quarter of 2023 to the fourth quarter of 2025, and the trailing twelve-month revenue at each quarter end." %}

Netflix's revenue was $12.1 billion in the fourth quarter of 2025, and $45.2 billion over the four quarters up to it, the same as the annual figure because Netflix's year ends in December. A price-to-earnings or price-to-sales ratio calculated between two annual reports is built on this trailing figure. Quarterly statements may need a paid Financial Modeling Prep plan, so check your plan if the call comes back empty.

<div class="ca-take"><p>Between two annual reports, the trailing twelve months are the most recent full-year figure there is.</p></div>

## A December End Date Drops January Fiscal Years

The Toolkit shows every fiscal year as the calendar year it mostly falls in, so that companies can be compared like for like. Nvidia's fiscal year 2026 ran from February 2025 to January 2026, which makes it the Toolkit's 2025. With `end_date="2025-12-31"` that year ends after the end date, and the 2025 column is simply not there: the latest year Nvidia shows is 2024, with revenue of $130.5 billion. Set the end date to March 2026 and 2025 appears, with revenue of $215.9 billion and net income of $120.1 billion. **Set the end date a few months past the last year end you want**, or the latest year of a company with a January or June year end goes missing without a warning.

Money going out is shown as a negative number: capital expenditure, dividends paid and share buybacks all come back below zero, so free cash flow is operating cash flow plus capital expenditure. And a ratio with equity in it means nothing when equity is negative, as it was at Boeing until 2025. The return on equity of such a company can even come out positive while it makes a loss.

## Tips for Working with Statements

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-layer-group" aria-hidden="true"></i><p class="ca-card-title">Pass all tickers at once</p><p>One Toolkit with twenty tickers downloads everything in one go and returns one table, with the ticker as the first level of the rows.</p></div>
  <div><i class="ca-icon fas fa-filter" aria-hidden="true"></i><p class="ca-card-title">Name the lines</p><p>Print the full statement once to see the line names, then keep the ones you need with <code>show_columns</code>.</p></div>
  <div><i class="ca-icon fas fa-calendar" aria-hidden="true"></i><p class="ca-card-title">Mind the fiscal year</p><p>Apple closes its books in September, Microsoft in June and Nvidia in January. Leave room after the end date.</p></div>
  <div><i class="ca-icon fas fa-download" aria-hidden="true"></i><p class="ca-card-title">Export when you need to</p><p>Every result is a pandas DataFrame, so <code>to_excel</code> or <code>to_csv</code> gives you the spreadsheet in one more line.</p></div>
  <div><i class="ca-icon fas fa-gauge" aria-hidden="true"></i><p class="ca-card-title">Mind the free plan</p><p>The free plan allows 250 requests a day and five years of data for US companies. Start with a few tickers.</p></div>
  <div><i class="ca-icon fas fa-calculator" aria-hidden="true"></i><p class="ca-card-title">Build on the statements</p><p>The same object calculates 140+ ratios and models from these statements, such as <code>toolkit.ratios.get_return_on_equity()</code>.</p></div>
</div>

## Not a Python User?

The same statements are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** the income statements, balance sheets and cash flow statements as companies file them, via Financial Modeling Prep, for the fiscal years 2021 to 2025 (Netflix's quarters from the first quarter of 2023 to the fourth quarter of 2025), retrieved on 20 December 2026.

**How the series is built:** Financial Modeling Prep maps each company's own line items to one set of names, so Revenue is Revenue for Netflix and Costco alike. Fiscal years are shown as the calendar year they mostly fall in.

**What I did to it:** nothing beyond the Toolkit's own options: `show_columns` to keep lines, `growth=True` for the change on the year before, `common_size=True` for shares of revenue and `trailing=4` for the trailing twelve months. Amounts stay in US dollars as reported.

**Limits:** the mapping to standard names can put an unusual item under a different line than the annual report does, so check a number against the filing before you rely on it. Companies restate earlier years, and the data shows the latest version.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the US Securities and Exchange Commission, [Beginners' Guide to Financial Statements](https://www.sec.gov/about/reports-publications/beginners-guide-financial-statements){:target="_blank"}, on what each statement shows. The International Accounting Standards Board, [IAS 1 Presentation of Financial Statements](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements/){:target="_blank"} and [IAS 7 Statement of Cash Flows](https://www.ifrs.org/issued-standards/list-of-standards/ias-7-statement-of-cash-flows/){:target="_blank"}, the standards that set out what the statements contain.

{% include ft-charts-script.html %}
