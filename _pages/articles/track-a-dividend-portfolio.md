---
title: "How to Track a Dividend Portfolio: Yield, Payout and Growth"
seo_title: "Track Dividend Stocks in Python: Yield, Payout and Growth"
date: 2028-02-29 15:00:00 +0100
last_modified_at: 2028-02-29
permalink: /articles/track-a-dividend-portfolio
excerpt: "At the end of 2022 Intel's shares yielded 5.5%, and two months later it cut its dividend by two thirds. Its free cash flow had already turned negative. Four worked examples in Python of checking whether a company can keep paying its dividend."
description: "Track the dividend yield, payout ratio, free cash flow payout and dividend growth of your holdings in Python, and see which numbers warned before Intel and 3M cut."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
series: howto
tags: [Fundamental Analysis, Finance How-to]
share: true
standfirst: "A dividend is only worth its yield if the company can keep paying it. Whether it can shows in four numbers you can follow for every holding: the yield, the share of profit and of free cash flow that goes out, and how fast the dividend grows. In Python, each is one method call."
key_points:
  - "Six well-known US dividend payers yielded 3.0% on average at the end of 2025. Intel and 3M, two of the three highest yields of 2022, both cut their dividend within two years."
  - "Intel's free cash flow turned negative in 2022, before it cut its dividend by two thirds in February 2023. Its payout of profit, 75% that year, didn't look alarming on its own."
  - "One-off charges can make a dividend look unaffordable: the US tax reform of 2017 lifted Coca-Cola's average payout over 2015 to 2025 from 82% to 120% of its profit."
image: /assets/images/articles/track-a-dividend-portfolio/cover.jpg
cover:
  image: /assets/images/articles/track-a-dividend-portfolio/cover.jpg
  alt: "A black and white photograph of a clerk in a waistcoat at a desk inside a wire cage, with stacks of paper and boxes on the counter beside him and windows behind."
  credit: "Paying teller's cage of the National Bank Redemption Agency, Office of the US Treasurer, 1914, National Photo Company Collection, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Treasury_Dept.,_Ofc._of_U.S._Treasuer._National_Bank_Redeption_Agency_paying_tellers_cage,_(1914)_LCCN2016852690.jpg"
  position: "35% 50%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---
At the end of 2022 Intel's shares yielded 5.5%, more than Coca-Cola, PepsiCo or Johnson & Johnson and second only to Verizon among the companies in this article. Two months later Intel cut its dividend by about two thirds, and from the end of 2024 it paid none at all. A shareholder who had bought it for the income ended up with nothing.

The yield alone doesn't tell you which dividends a company can keep paying, and in Intel's case it pointed the wrong way, since it was high because the share price had fallen. Far more telling are how much of its profit and of its free cash flow (the cash left after investments) a company pays out, and whether the dividend has been growing. Intel's free cash flow had already turned negative in 2022. With the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, each of these is one method call for every company you hold. Below are four worked examples on six well-known US dividend payers, with their fiscal years from 2015 to 2025, and a section on the numbers that can mislead.

<div class="ca-strip">
  <div><strong>6 companies</strong><span>Coca-Cola, PepsiCo, Johnson &amp; Johnson, Verizon, 3M and Intel</span></div>
  <div><strong>11 years</strong><span>fiscal years 2015 to 2025</span></div>
  <div><strong>4</strong><span>worked examples below, with charts</span></div>
  <div><strong>Free</strong><span>open-source code, with a data key</span></div>
</div>

<div class="article-cta">
  <p class="article-cta__title">Free and open source</p>
  <p>The Finance Toolkit gives you financial statements, 1400+ ratios, models and indicators, and macro data for 60+ countries, each calculated in the open so you can check how a number was made.</p>
  <p class="article-cta__actions"><a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Finance Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a><a href="/projects/financetoolkit/docs" class="hp-btn hp-btn--ghost">Documentation</a></p>
</div>

## What You Need

<div class="ca-cards">
  <div><i class="ca-icon fab fa-python" aria-hidden="true"></i><p class="ca-card-title">Python with the Finance Toolkit</p><p>Any recent Python version and one command, <code>pip install financetoolkit</code>. A notebook works well for looking at the tables.</p></div>
  <div><i class="ca-icon fas fa-key" aria-hidden="true"></i><p class="ca-card-title">A Financial Modeling Prep key</p><p>The prices, dividends and statements come from <a href="/fmp" target="_blank">Financial Modeling Prep</a>. Its pricing page lists which plans include ten years of statements.</p></div>
</div>

Every example uses the placeholder `FINANCIAL_MODELING_PREP_KEY`, which you replace with your own key. The six companies are an example of a dividend portfolio, picked because they cover the cases you will meet, from steady payers to a high yield and two cuts. This is not a recommendation.

## Getting the Data

The steps are the same for any list of holdings:

1. Install the library with `pip install financetoolkit`.
2. Create a `Toolkit` object with your tickers and the period.
3. Call the dividend ratios in `toolkit.ratios`, one per question.
{: .ca-steps}

To create a `Toolkit` for the six companies:

```python
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP", "JNJ", "VZ", "MMM", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")
```

The dividend yield is the dividend a share paid over the year as a share of its price at the end of the year, the cash income before any change in the price. To get it for every company and year:

```python
toolkit.ratios.get_dividend_yield()
```

Which returns, for the last two years:

| | 2024 | 2025 |
|:--|--:|--:|
| INTC | 0.0185 | 0.0000 |
| JNJ | 0.0339 | 0.0248 |
| KO | 0.0312 | 0.0292 |
| MMM | 0.0260 | 0.0182 |
| PEP | 0.0349 | 0.0391 |
| VZ | 0.0668 | 0.0668 |

Each row is a company and each column a fiscal year, and 0.0668 is a yield of 6.68%. The dividends are the ones paid in that year, adjusted for stock splits, so Intel's zero in 2025 is a year without any dividend.

## What You Can Check

Each example below starts with the question you want answered and the call that answers it. **The code is what you run, the chart is what comes back.** Swap in your own holdings and it works the same way.

<div class="ca-nav">
  <a href="#yield"><i class="fas fa-percent" aria-hidden="true"></i>Yield</a>
  <a href="#payout"><i class="fas fa-scale-balanced" aria-hidden="true"></i>Payout</a>
  <a href="#growth"><i class="fas fa-arrow-trend-up" aria-hidden="true"></i>Growth</a>
  <a href="#cuts"><i class="fas fa-scissors" aria-hidden="true"></i>Cuts</a>
</div>

### What does the portfolio yield? {#yield}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What was the dividend yield of KO, PEP, JNJ, VZ, MMM and INTC at the end of every fiscal year from 2015 to 2025, and what did the six yield on average?<span class="ca-q__tool">Finance Toolkit · valuation · get_dividend_yield</span></p></div>

With an equal amount in each company, the yield of the portfolio is about the average of the six yields. To get that average per year:

```python
dividend_yield = toolkit.ratios.get_dividend_yield()
dividend_yield.mean()
```

The three steady payers stayed close to 3% for most of the decade, while the yields of Verizon, 3M and Intel moved far more:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP", "JNJ", "VZ", "MMM", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

# The dividends paid over each fiscal year as a share of the share price at its end
dividend_yield = toolkit.ratios.get_dividend_yield()

# The yield of the six together, with an equal amount in each
portfolio_yield = dividend_yield.mean()
```
{% endcapture %}
{% include ft-chart.html id="divhow-yield" src="/assets/data/article-charts.json" label="Dividend yield of six US dividend payers" code=code_yield mcp="What was the dividend yield of Coca-Cola, PepsiCo, Johnson and Johnson, Verizon, 3M and Intel (KO, PEP, JNJ, VZ, MMM, INTC) at the end of every fiscal year from 2015 to 2025, and what was the average of the six in each year?" %}

The six together yielded 3.0% at the end of 2025. The average peaked at 4.1% at the end of 2022, and most of that rise came from Intel and 3M, whose shares had fallen. Those two were the dividends that were cut within the next two years. Verizon yielded the most for the whole decade, at 6.7% in 2025, and kept paying.

PepsiCo shows the other way a yield can rise. Its dividend grew every year, and still its yield went from 2.5% at the end of 2022 to 3.9% at the end of 2025, because its shares ended about a fifth lower. A rising yield can come from a growing dividend or from a falling price, and only the second needs a closer look at the company. Next to that, a high yield didn't mean a higher return in these years: when I [sorted the Dow stocks into groups on their valuation ratios](/articles/sort-stocks-into-value-portfolios), the companies with the highest dividend yield more often did worse over the following year.

<div class="ca-take"><p>Read a high yield as a question about the price: did the dividend rise, or did the shares fall?</p></div>

### Can they afford it? {#payout}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How much of their net income and of their free cash flow did KO, PEP, JNJ and VZ pay out as dividends in every fiscal year from 2015 to 2025?<span class="ca-q__tool">Finance Toolkit · valuation · get_dividend_payout_ratio, get_free_cash_flow_payout_ratio</span></p></div>

The payout ratio is the dividends paid as a share of net income, the part of the profit that goes to shareholders instead of staying in the company. Dividends are paid in cash, though, so the free cash flow payout ratio compares them with the cash flow from operations after investments. Above 100%, the company paid more than it earned or had left, and the rest came from its cash or from borrowing. To get both:

```python
toolkit.ratios.get_dividend_payout_ratio()
toolkit.ratios.get_free_cash_flow_payout_ratio()
```

In most years the four companies paid out between half and four fifths of their profit, with a few years far outside that:

{% capture code_payout %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP", "JNJ", "VZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2025-12-31")

# The dividends paid as a share of net income and as a share of free cash flow
payout_ratio = toolkit.ratios.get_dividend_payout_ratio()
cash_payout_ratio = toolkit.ratios.get_free_cash_flow_payout_ratio()
```
{% endcapture %}
{% include ft-chart.html id="divhow-payout" src="/assets/data/article-charts.json" label="Dividends as a share of profit and of free cash flow" code=code_payout mcp="What share of their net income and of their free cash flow did Coca-Cola, PepsiCo, Johnson and Johnson and Verizon (KO, PEP, JNJ, VZ) pay out as dividends in every fiscal year from 2015 to 2025?" %}

Verizon, with the highest yield, paid out 67% of its profit and 58% of its free cash flow in 2025, so its dividend was covered by the cash the business made. Johnson & Johnson paid out less than half of its profit that year. PepsiCo is the one to watch. It paid out about all of its free cash flow in 2024 and 2025, and 93% of its profit in 2025. A company can keep that up for a while, but it leaves little room if profits fall.

Coca-Cola's payout of free cash flow jumped to 176% in 2024 and 166% in 2025. In 2024 it paid a deposit of $6.0 billion to the IRS over a tax dispute, and in 2025 a payment of $6.1 billion for fairlife, the milk company it bought in 2020. Without those two payments its free cash flow covered the dividend with room to spare.

<div class="ca-take"><p>Check the payout on cash next to the payout on profit, and look up the reason before you trust a single year.</p></div>

### Is the dividend growing? {#growth}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>How fast did the dividend per share of KO, PEP, JNJ, VZ, MMM and INTC grow per year over the five years to 2025, and how did the growth of KO, PEP and VZ change from year to year?<span class="ca-q__tool">Finance Toolkit · valuation · get_dividend_growth</span></p></div>

John Lintner found in 1956 that managers raise the dividend only when they believe the higher earnings will last, and cut it only when they have to. A dividend that keeps growing is a sign of that confidence. To get the growth per year over five years:

```python
toolkit.ratios.get_dividend_growth(years=5)
```

Among the four that didn't cut, PepsiCo raised its dividend fastest, and Verizon, with the highest yield, slowest:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP", "JNJ", "VZ", "MMM", "INTC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31")

# The growth per year of the dividend per share over five years, and over one year
five_year_growth = toolkit.ratios.get_dividend_growth(years=5)
yearly_growth = toolkit.ratios.get_dividend_growth()
```
{% endcapture %}
{% include ft-chart.html id="divhow-growth" src="/assets/data/article-charts.json" label="Growth of the dividend per share" code=code_growth mcp="By how much per year did the dividend per share of Coca-Cola, PepsiCo, Johnson and Johnson, Verizon, 3M and Intel (KO, PEP, JNJ, VZ, MMM, INTC) grow over the five years to 2025, and what was the growth of KO, PEP and VZ in each year from 2016 to 2025?" %}

PepsiCo's dividend grew 6.9% a year over the five years, Verizon's 1.9%. At those rates PepsiCo's dividend doubles in about ten years and Verizon's in more than 35. If those rates hold, the income from PepsiCo catches up a little with that from Verizon every year, so the choice is between more cash now and more cash later. Coca-Cola and Johnson & Johnson sit in between, at 4.5% and 5.2% a year.

The yearly growth shows how steady those raises were: Verizon added about 2% every single year, and Coca-Cola slowed to about 2.5% a year from 2019 to 2021 before speeding up again. The dividends of 3M and Intel shrank over the five years because of their cuts.

<div class="ca-take"><p>Compare the yield with the growth: a low yield that grows fast can pay more within a decade than a high one that hardly moves.</p></div>

### Did the numbers warn before a cut? {#cuts}

<div class="ca-q"><span class="ca-q__avatar"><i class="fas fa-user" aria-hidden="true"></i></span><p>What share of their net income and of their free cash flow did Intel and 3M (INTC, MMM) pay out as dividends from 2018 to 2025, and in which month did a dividend that was due not get paid?<span class="ca-q__tool">Finance Toolkit · valuation · get_dividend_payout_ratio, get_free_cash_flow_payout_ratio, get_dividend_events</span></p></div>

Intel cut its quarterly dividend by about two thirds in February 2023 and suspended it from the end of 2024. 3M halved its dividend in 2024, right after it spun off its health care business as Solventum. The payout ratios of the years before show how much warning there was, and the dividend events mark the month in which a dividend that was due didn't come. To get them:

```python
toolkit.ratios.get_free_cash_flow_payout_ratio()
toolkit.ratios.get_dividend_events(method="omission")
```

Intel has no payout of free cash flow after 2021, because its free cash flow turned negative in 2022:

{% capture code_cuts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["INTC", "MMM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31")

# The dividends paid as a share of net income and of free cash flow
payout_ratio = toolkit.ratios.get_dividend_payout_ratio()
cash_payout_ratio = toolkit.ratios.get_free_cash_flow_payout_ratio()

# 1 in a month in which a dividend was due on the company's own schedule but not paid
omissions = toolkit.ratios.get_dividend_events(method="omission")
```
{% endcapture %}
{% include ft-chart.html id="divhow-warning" src="/assets/data/article-charts.json" label="Intel and 3M before their dividend cuts" code=code_cuts mcp="What share of their net income and of their free cash flow did Intel and 3M (INTC, MMM) pay out as dividends in each fiscal year from 2018 to 2025, and in which months from 2022 to 2025 was a dividend that was due on their own schedule not paid?" %}

In 2022 Intel paid out 75% of its profit, up from under 30% a year earlier, which is high but not alarming on its own. Its free cash flow was below zero, though, as it spent heavily on new chip factories, so every dollar of dividend came from its cash or from borrowing. **The cash flow showed the problem before the cut, while the payout of profit didn't look alarming yet.** The dividend events mark November 2024 as the first month in which Intel's quarterly dividend was due and didn't come.

3M gave a less clear warning. Its payout of free cash flow was 88% in 2022 and 65% in 2023, high but covered, and its net loss of 2023 came from the settlements over its earplugs and the PFAS chemicals in drinking water. The cut followed from the split of the company: 3M set its new dividend at about 40% of its adjusted free cash flow after Solventum left. The ratios showed the pressure, but not when the board would act.

<div class="ca-take"><p>Watch the free cash flow first: a payout of profit that looks fine can hide a dividend paid from borrowed money.</p></div>

## One-Off Charges and Short Histories Bend the Numbers

Three things can make these numbers say something they don't mean.

The first is a one-off charge. When the US tax reform passed at the end of 2017, companies with profits held abroad booked a one-time tax on them, which cut that year's profit. Coca-Cola's payout ratio jumped to 506% and Johnson & Johnson's to 688%, while their dividends were as safe as before. Averaged over 2015 to 2025, Coca-Cola paid out 120% of its profit; leave out 2017 and it is 82%. **Use the median or leave out the odd year, and check the free cash flow, which a tax charge on paper doesn't touch.**

The second is a loss, which turns the payout ratio negative. 3M's ratio for 2023 is -47%, and a screen for payouts below 60% would have marked it as one of the safest dividends of that year. A free cash flow below zero gives no ratio at all, so Intel's years from 2022 simply drop out of a screen on the cash payout, and the company with the worst cover disappears from the list instead of standing at the top.

The third is the dividend growth streak, the number of years in a row a company has raised its dividend. `get_dividend_growth(method="streak")` counts it from the dividend payments in the data, and even with payments back to 1962, Coca-Cola comes out at 23 years in 2025, against the 63 years it reported itself that February. The reason is that the data holds one payment twice in September 2001, which makes 2001 look like a big raise and 2002 like a cut. Johnson & Johnson, with a clean history, comes out at 62 against the 63 it reports. Check the payments behind a broken streak before you drop a company for it.

## Tips for Dividend Portfolios

<div class="ca-cards ca-cards--3">
  <div><i class="ca-icon fas fa-calendar-day" aria-hidden="true"></i><p class="ca-card-title">The yield every day</p><p><code>get_dividend_yield(show_daily=True)</code> gives the yield on each trading day, with the dividends of the 365 days before it, to track a holding between year ends.</p></div>
  <div><i class="ca-icon fas fa-rotate-left" aria-hidden="true"></i><p class="ca-card-title">Buybacks count too</p><p><code>get_dividend_payout_ratio(method="total")</code> adds share buybacks to the dividends, and <code>get_shareholder_yield</code> does the same for the yield.</p></div>
  <div><i class="ca-icon fas fa-calendar-week" aria-hidden="true"></i><p class="ca-card-title">Quarterly figures</p><p><code>quarterly=True</code> on the <code>Toolkit</code> gives every ratio per quarter, over the trailing twelve months, so a change shows up sooner.</p></div>
  <div><i class="ca-icon fas fa-bell" aria-hidden="true"></i><p class="ca-card-title">Dividend events</p><p><code>get_dividend_events</code> also marks the months in which a dividend is due, a first dividend after two years without one, and the yield to expect.</p></div>
  <div><i class="ca-icon fas fa-coins" aria-hidden="true"></i><p class="ca-card-title">Your own currency</p><p><code>currency="EUR"</code> on the <code>Toolkit</code> converts the amounts, for an investor who holds US shares from abroad.</p></div>
  <div><i class="ca-icon fas fa-list-ol" aria-hidden="true"></i><p class="ca-card-title">The streak</p><p><code>get_dividend_growth(method="streak")</code> counts the years in a row of raises. Set <code>start_date</code> as early as the data goes.</p></div>
</div>

## Not a Python User?

The same checks are available without writing code, through the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), which connects an AI assistant to the same methods. The MCP question under each chart above returns the same data when you type it into a connected assistant. The guides for each assistant cover the setup:

<div class="ca-clients">
  <a href="/articles/connect-claude-to-financial-data"><i class="fas fa-comments" aria-hidden="true"></i>Claude<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-chatgpt-to-financial-data"><i class="fas fa-comment-dots" aria-hidden="true"></i>ChatGPT<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-gemini-to-financial-data"><i class="fab fa-google" aria-hidden="true"></i>Gemini<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
  <a href="/articles/connect-grok-to-financial-data"><i class="fas fa-bolt" aria-hidden="true"></i>Grok<i class="fas fa-arrow-right ca-clients__go" aria-hidden="true"></i></a>
</div>

To find more dividend payers by sector, country or size, see [how to find and analyze stocks and ETFs with Claude](/articles/find-stocks-and-etfs-with-claude). Problems or ideas for the library are welcome as an issue on [GitHub](https://github.com/JerBouma/FinanceToolkit/issues){:target="_blank"}.

### Data and method

**Source:** daily prices, dividend payments and annual financial statements of the six companies via Financial Modeling Prep, fiscal years 2015 to 2025 (from 2010 for the five-year growth and from 1962 for the streak), retrieved on 21 December 2026. The amounts of Coca-Cola's tax deposit and fairlife payment are from its results for 2024 and 2025, and the dividend streaks the companies report are from their own announcements of February and April 2025.

**How the series is built:** the dividend yield is the dividends with an ex-dividend date in the fiscal year, adjusted for splits, divided by the share price at the end of that year. The payout ratio divides the dividends paid in the cash flow statement by net income, and the free cash flow payout ratio by the cash flow from operations minus capital expenditure. The dividend growth compounds the change in the dividend per share over one or five years. An omission is a month in which a dividend was due on the company's own schedule, judged by the gap between its last two payments, and none was paid.

**What I did to it:** nothing beyond the Toolkit's own calculations, other than averaging the six yields per year, and averaging Coca-Cola's payout ratio over 2015 to 2025 with and without 2017.

**Limits:** six companies are an example, not a market, and they were picked knowing which ones cut. The ratios use annual statements, so a problem inside a year shows up only at its end. Yields are before withholding and personal taxes.

**Reproduce it:** every chart is made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** John Lintner (1956), [Distribution of Incomes of Corporations Among Dividends, Retained Earnings, and Taxes](https://www.jstor.org/stable/1910664){:target="_blank"}, The American Economic Review 46(2), on how managers smooth dividends. Roni Michaely, Richard H. Thaler and Kent L. Womack (1995), [Price Reactions to Dividend Initiations and Omissions: Overreaction or Drift?](https://doi.org/10.1111/j.1540-6261.1995.tb04796.x){:target="_blank"}, The Journal of Finance 50(2), on what happens to shares when a dividend starts or stops. Jacob Boudoukh, Roni Michaely, Matthew Richardson and Michael R. Roberts (2007), [On the Importance of Measuring Payout Yield](https://doi.org/10.1111/j.1540-6261.2007.01226.x){:target="_blank"}, The Journal of Finance 62(2), on why buybacks belong in the yield.

{% include ft-charts-script.html %}
