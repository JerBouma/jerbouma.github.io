---
title: "How to Compare Two Companies' Profitability"
seo_title: "Compare Two Companies' Margins, ROIC and ROE in Python"
date: 2027-06-22 15:00:00 +0200
last_modified_at: 2027-06-22
permalink: /articles/compare-company-profitability
excerpt: "In 2025 Coca-Cola's operating margin was more than twice PepsiCo's, yet PepsiCo earned the higher return on its capital in nine of the ten years to 2025. Four worked examples in Python with margins, return on invested capital, return on equity and the DuPont analysis."
description: "Compare the margins, return on invested capital and return on equity of two companies in Python, and see why a higher margin does not mean a higher return."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "A higher profit margin looks like the better business, but it says nothing about how much capital it took to earn that profit. A fair comparison of two companies needs three ratios, and in Python each of them is one line."
key_points:
  - "Coca-Cola kept 29 cents of operating profit from each dollar of sales in 2025 and PepsiCo 12 cents, yet PepsiCo earned the higher return on invested capital in nine of the ten years from 2016."
  - "The DuPont analysis shows why: each dollar of PepsiCo's assets brings in about twice as much in sales as one of Coca-Cola's."
  - "Return on equity stops working when buybacks push equity below zero: Lowe's shows a return on equity of −55% for fiscal 2025, a year in which it made a profit of $6.7 billion."
image: /assets/images/articles/compare-company-profitability/cover.jpg
cover:
  image: /assets/images/articles/compare-company-profitability/cover.jpg
  alt: "Two men in sixteenth-century dress lean over an account book, one writing with a quill and the other pointing at the page with coins on the table in front of them."
  credit: "The Tax Collectors, Marinus van Reymerswale, first half of the 16th century, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Marinus_van_Reymerswale_-_The_Tax_Collectors_-_WGA19330.jpg"
  position: "50% 40%"
  creator: "Marinus van Reymerswale"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
In 2025 Coca-Cola kept 29 cents of operating profit from every dollar of sales, and PepsiCo 12 cents. The two have been compared with each other since the [cola wars](/articles/new-coke-1985) of the 1980s, and on margins alone it isn't close. Yet in nine of the ten years from 2016 to 2025, PepsiCo earned the higher return on the money invested in its business.

How do you compare the profitability of two companies? With three ratios that each answer a different question. The margin says how much of each sale is left as profit. The return on invested capital (ROIC) says how much profit the business makes on all the money put into it, by lenders and shareholders alike. The return on equity (ROE) says how much it makes on the shareholders' part. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, each of them is one method call for as many companies as you like. Below are four worked examples with fiscal years 2016 to 2025, retrieved on 20 December 2026.

<div class="ca-strip">
  <div><strong>3 ratios</strong><span>margin, return on invested capital, return on equity</span></div>
  <div><strong>10 years</strong><span>fiscal 2016 to 2025 for each company</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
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
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The statements behind the ratios come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. The free plan (250 requests a day, five years of data, companies listed in the US) covers the last five years of each example; the full ten years need a paid plan.</p></div>
</div>

Without a key, the Toolkit falls back to Yahoo Finance, which has fewer years and fewer line items. Every example below uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The ratios are calculated from the income statement, balance sheet and cash flow statement, which [the previous how-to](/articles/get-company-fundamentals-in-python) shows how to get.

## Getting the Ratios

The steps are the same for every pair of companies:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` with both tickers, your key and the period you want.
3. Call the ratios you need from `toolkit.ratios`. The statements are downloaded once and every ratio is calculated from them.
{: .ca-steps}

To create a Toolkit for Coca-Cola and PepsiCo from 2016 to the end of 2025:

```python
from financetoolkit import Toolkit

companies = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")
```

To get the operating margin, the operating income as a share of revenue:

```python
companies.ratios.get_operating_margin()
```

Which returns:

| | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| KO | 0.2068 | 0.2142 | 0.2668 | 0.2706 | 0.2725 | 0.2667 | 0.2537 | 0.2472 | 0.2123 | 0.2871 |
| PEP | 0.1561 | 0.1618 | 0.1564 | 0.1532 | 0.1432 | 0.1404 | 0.1333 | 0.1310 | 0.1403 | 0.1224 |

The ratios come back as fractions, so 0.2871 is 28.7%, with a row per company and a column per fiscal year. Every ratio has the same shape, which makes it easy to put two of them side by side or to take one company with `.loc["KO"]`.

## What You Can Compare

Each example below starts with the question you want answered and the call that answers it. **Each call is the code you run, and the chart shows what comes back.** Swap in your own tickers and it works the same way.

<div class="ca-nav">
  <a href="#margins"><i class="fas fa-percent" aria-hidden="true"></i>Margins</a>
  <a href="#returns-on-capital"><i class="fas fa-coins" aria-hidden="true"></i>Returns on capital</a>
  <a href="#dupont-analysis"><i class="fas fa-layer-group" aria-hidden="true"></i>DuPont analysis</a>
  <a href="#home-depot-versus-lowes"><i class="fas fa-hammer" aria-hidden="true"></i>Home Depot vs Lowe's</a>
</div>

### Which company keeps more of each sale? {#margins}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the gross, operating and net margin of Coca-Cola and PepsiCo for each year from 2016 to 2025.<span class="ca-q__tool">Finance Toolkit · ratios · get_gross_margin, get_operating_margin, get_net_profit_margin</span></p></div>

The three margins follow the income statement from top to bottom. The gross margin is what is left of each dollar of sales after the cost of making the product, the operating margin what is left after the running costs of the business as well, and the net margin what is left after interest and tax. To get all three:

```python
companies.ratios.get_gross_margin()
companies.ratios.get_operating_margin()
companies.ratios.get_net_profit_margin()
```

When plotted:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

gross_margin = companies.ratios.get_gross_margin()
operating_margin = companies.ratios.get_operating_margin()
net_margin = companies.ratios.get_net_profit_margin()
```
{% endcapture %}
{% include ft-chart.html id="cprof-margins" src="/assets/data/article-charts.json" label="Gross, operating and net margin of Coca-Cola and PepsiCo" code=code_margins mcp="Give the gross margin, operating margin and net profit margin of Coca-Cola (KO) and PepsiCo (PEP) for each fiscal year from 2016 to 2025." %}

Coca-Cola had the higher gross and operating margin in every one of the ten years, and the higher net margin in all but the two years with large tax items, which I come back to further down. The gap is smallest at the top, a gross margin of 62% against 54% in 2025, and much wider one line below, where Coca-Cola's operating margin was more than twice PepsiCo's. Most of Coca-Cola's drinks are bottled and delivered by separate bottling companies, which buy the concentrate from Coca-Cola. PepsiCo makes and delivers much of its snacks and drinks itself, which takes far more staff, trucks and factories per dollar of sales. That is my reading of the gap. The margins show how big it is, and they can't say why.

<div class="ca-take"><p>Measured by margin, Coca-Cola is the more profitable company by a wide distance.</p></div>

### Which company earns more on its capital? {#returns-on-capital}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the return on invested capital, return on equity and return on assets of Coca-Cola and PepsiCo from 2016 to 2025.<span class="ca-q__tool">Finance Toolkit · ratios · get_return_on_invested_capital, get_return_on_equity, get_return_on_assets</span></p></div>

A margin leaves out how much money it took to earn the profit. The return on invested capital sets the operating profit after tax against everything lenders and shareholders have put into the company, so it doesn't matter how the business is financed. The return on equity sets the net income against the shareholders' money only, and the return on assets against everything the company owns. To get all three:

```python
companies.ratios.get_return_on_invested_capital()
companies.ratios.get_return_on_equity()
companies.ratios.get_return_on_assets()
```

When plotted:

{% capture code_returns %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

return_on_invested_capital = companies.ratios.get_return_on_invested_capital()
return_on_equity = companies.ratios.get_return_on_equity()
return_on_assets = companies.ratios.get_return_on_assets()

# The ten-year averages, and the same without the tax years 2017 and 2018
average = return_on_invested_capital.mean(axis=1)
average_without_tax_years = return_on_invested_capital.drop(columns=["2017", "2018"]).mean(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="cprof-returns" src="/assets/data/article-charts.json" label="Return on invested capital, return on equity and return on assets of Coca-Cola and PepsiCo" code=code_returns mcp="Give the return on invested capital, the return on equity and the return on assets of Coca-Cola (KO) and PepsiCo (PEP) for each fiscal year from 2016 to 2025." %}

Here the order turns around. PepsiCo earned the higher return on invested capital in every year but the last, and over the ten years it averaged 15.8% against 11.2% for Coca-Cola. Only in 2025, when Coca-Cola's operating margin jumped, did it come out ahead, at 14.7% against 13.9%. **A much higher margin still left Coca-Cola with the lower return on its capital in nine of the ten years.**

Both companies show a return on equity of more than 40% in most years, far above their return on invested capital. That gap comes from debt: the less of the business the shareholders paid for themselves, the higher the return on their part, which is why the return on equity says more about how a company is financed than about how good the business is.

The return on assets puts Coca-Cola ahead again from 2019, at 12.8% against 8.0% in 2025. Coca-Cola owns large stakes in bottling companies. Its share of their profit is part of its net income, but it is booked below the operating income that the return on invested capital starts from. So the return on invested capital leaves out part of what Coca-Cola earns, although the money tied up in those stakes still counts as invested capital. Which of the two returns you trust more depends on whether you see those stakes as part of the business.

<div class="ca-take"><p>Margin and return on capital can point in opposite directions, so compare both before you call one company the more profitable.</p></div>

### Why does PepsiCo earn more on a lower margin? {#dupont-analysis}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Split the return on equity of Coca-Cola and PepsiCo into net margin, asset turnover and equity multiplier for each year from 2016 to 2025.<span class="ca-q__tool">Finance Toolkit · models · get_dupont_analysis</span></p></div>

The DuPont analysis, named after the chemical company where it was developed, splits the return on equity into three parts that multiply into it: the net margin, the asset turnover (sales for each dollar of assets) and the equity multiplier (assets for each dollar of equity, a measure of leverage). It is one call on the `models` module:

```python
companies.models.get_dupont_analysis()
```

When plotted:

{% capture code_dupont %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

companies = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31")

dupont_analysis = companies.models.get_dupont_analysis()
```
{% endcapture %}
{% include ft-chart.html id="cprof-dupont" src="/assets/data/article-charts.json" label="Net margin, asset turnover, equity multiplier and return on equity of Coca-Cola and PepsiCo" code=code_dupont mcp="Run the DuPont analysis for Coca-Cola (KO) and PepsiCo (PEP) for each fiscal year from 2016 to 2025: net profit margin, asset turnover, equity multiplier and return on equity." %}

The two companies get to their return in different ways. Each dollar of PepsiCo's assets brought in about 91 cents of sales in 2025, against 47 cents at Coca-Cola, so PepsiCo makes up for its thin margin by selling almost twice as much from the same assets. Next to that, PepsiCo carries more debt for each dollar of equity, with an equity multiplier of 5.4 against 3.6, which lifts its return on equity further.

As I read it, the stakes in bottling companies play a part here too. Their profit counts towards Coca-Cola's net income, but their sales don't count towards its revenue, so the stakes lower Coca-Cola's turnover while they raise its net margin. Together with PepsiCo's higher turnover, that is how PepsiCo ends up with the higher return on invested capital despite its thinner margin.

<div class="ca-take"><p>Coca-Cola earns its return with a high margin, PepsiCo with more sales per dollar of assets and more debt.</p></div>

### Which earns more, Home Depot or Lowe's? {#home-depot-versus-lowes}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>Compare the total equity, return on invested capital and return on assets of Home Depot and Lowe's for the fiscal years 2016 to 2025.<span class="ca-q__tool">Finance Toolkit · ratios · get_return_on_invested_capital, get_return_on_assets</span></p></div>

The two largest home improvement retailers in the United States look like the easiest comparison there is. Their balance sheets make it harder, because both bought back so many of their own shares that their equity fell close to zero or below it. Lowe's spent $13 billion on its own shares in fiscal 2021 alone, the year its equity turned negative, according to its [annual report](https://www.sec.gov/Archives/edgar/data/60667/000006066722000038/low-20220128.htm){:target="_blank"}. Both companies close their year in early February, so the end date runs into 2026 to include fiscal 2025:

```python
retailers = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-03-31")

retailers.get_balance_sheet_statement(show_columns="Total Equity")
retailers.ratios.get_return_on_invested_capital()
retailers.ratios.get_return_on_assets()
```

When plotted:

{% capture code_retailers %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

retailers = Toolkit(["HD", "LOW"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2026-03-31")

total_equity = retailers.get_balance_sheet_statement(show_columns="Total Equity")
return_on_invested_capital = retailers.ratios.get_return_on_invested_capital()
return_on_assets = retailers.ratios.get_return_on_assets()
return_on_equity = retailers.ratios.get_return_on_equity()
```
{% endcapture %}
{% include ft-chart.html id="cprof-home-improvement" src="/assets/data/article-charts.json" label="Total equity, return on invested capital and return on assets of Home Depot and Lowe's" code=code_retailers mcp="Give the total equity, return on invested capital and return on assets of Home Depot (HD) and Lowe's (LOW) for each fiscal year from 2016 to 2025, with an end date of 31 March 2026 so that fiscal 2025 is included." %}

With equity at Lowe's below zero since 2021, its return on equity is negative even though it made a profit every year: −55% for fiscal 2025, a year with $6.7 billion of net income. Home Depot's equity was close to zero for most of these years, so its return on equity jumped between thousands of percent above and below zero, which says nothing about how well its stores are run.

The return on invested capital puts Lowe's ahead in each of the last three years, 25.7% against 21.6% in 2025, but that lead partly comes from the same negative equity. Invested capital is equity plus debt, so negative equity shrinks the base Lowe's profit is divided by. The return on assets doesn't depend on how the assets are financed, and it puts Home Depot ahead in every one of the ten years, as does the operating margin.

<div class="ca-take"><p>When equity is close to zero or below it, compare the return on assets and the operating margin instead of the return on equity.</p></div>

## One Tax Year Can Move a Ten-Year Average

Coca-Cola's net margin fell to 3.4% in 2017, from 15.6% the year before. That was the year of the US tax reform signed in December 2017, which taxed the profits that American companies had kept abroad, and Coca-Cola booked a one-time charge of $3.6 billion for it, according to its [results for the year](https://www.sec.gov/Archives/edgar/data/21344/000002134418000004/a2017q4earningsreleaseex-9.htm){:target="_blank"}. PepsiCo had the opposite in 2018, net tax benefits of $4.3 billion from reorganising its international operations, as its [annual report](https://www.sec.gov/Archives/edgar/data/77476/000007747619000017/pepsico201810-k.htm){:target="_blank"} says, and its return on equity jumped to 98.5% that year.

The return on invested capital is after tax as well, so the same two years move it. Coca-Cola's fell to 2.1% in 2017. Leave 2017 and 2018 out of the ten-year averages and Coca-Cola's return on invested capital rises from 11.2% to 12.4%, while PepsiCo's stays at 15.8%. **Without the two tax years the gap narrows by about a quarter, and PepsiCo still leads.** The operating margin is before tax, so it doesn't move at all, which makes it the safest ratio to compare across years with one-offs in them.

The definition makes a difference too. The Toolkit's invested capital is equity plus debt, while others, such as Aswath Damodaran, subtract the company's cash from it first. For a company with a lot of cash the two can be far apart, so compare a return on invested capital from one source only with a figure from the same source.

## Tips for Comparing Companies

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-industry" aria-hidden="true"></i><p class="ca-card-title">Compare within an industry</p><p>A retailer and a software company differ in margins and turnover by design. Banks and insurers need their own ratios, because debt is part of what they sell.</p></div>
  <div><i class="ca-icon fas fa-calendar" aria-hidden="true"></i><p class="ca-card-title">Look at several years</p><p>One year can carry a tax charge, a write-down or a sale of a business. Ten years show which company is ahead most of the time.</p></div>
  <div><i class="ca-icon fas fa-scale-balanced" aria-hidden="true"></i><p class="ca-card-title">Check equity first</p><p>Print the total equity before you read a return on equity. Close to zero or below it, use return on assets instead.</p></div>
  <div><i class="ca-icon fas fa-layer-group" aria-hidden="true"></i><p class="ca-card-title">Pass all tickers at once</p><p>One Toolkit with twenty tickers returns one table per ratio, with a row per company, so a peer group takes as long as a pair.</p></div>
  <div><i class="ca-icon fas fa-chart-line" aria-hidden="true"></i><p class="ca-card-title">Look at the change too</p><p>Every ratio takes <code>growth=True</code> for the change on the year before, which shows whose margin is improving.</p></div>
  <div><i class="ca-icon fas fa-calendar-days" aria-hidden="true"></i><p class="ca-card-title">Mind the fiscal year</p><p>Home Depot and Lowe's close their books in February. Set the end date a few months past the last year end you want.</p></div>
</div>

## Not a Python User?

The same ratios are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** the income statements, balance sheets and cash flow statements as the companies file them, via Financial Modeling Prep, for the fiscal years 2016 to 2025, retrieved on 20 December 2026. Coca-Cola and PepsiCo close their year in late December, Home Depot and Lowe's around the start of February.

**How the series is built:** the gross, operating and net margin are gross profit, operating income and net income over revenue. The return on invested capital is operating income taxed at the effective tax rate, over the average of the opening and closing equity plus debt, without deducting cash. The return on equity is net income over average shareholders' equity, the return on assets net income over average total assets. The DuPont analysis multiplies net margin, asset turnover and equity multiplier into the return on equity. Fiscal years are shown as the calendar year they mostly fall in.

**What I did to it:** nothing beyond the Toolkit's own calculations. The averages in the section on the tax year are plain averages of the ten yearly values, with and without 2017 and 2018. The return on equity of Home Depot and Lowe's is left out of the chart because negative or near-zero equity makes it meaningless.

**Limits:** the statements are mapped to one set of line names, which can put an unusual item under a different line than the annual report does, and companies restate earlier years, so the data shows the latest version. One-off items such as the tax effects of 2017 and 2018 are not removed.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Mark T. Soliman (2008), [The Use of DuPont Analysis by Market Participants](https://doi.org/10.2308/accr.2008.83.3.823){:target="_blank"}, The Accounting Review 83(3), on what asset turnover and margin say about a company's future profitability. Aswath Damodaran, [the definitions of the variables in his data sets](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/variable.htm){:target="_blank"}, including his return on capital with cash deducted.

{% include ft-charts-script.html %}
