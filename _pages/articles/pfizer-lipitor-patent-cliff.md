---
title: "Pfizer's Lipitor Patent Cliff: The Shares Fell First"
seo_title: "Pfizer and the Lipitor Patent Cliff: Revenue and Shares"
date: 2031-11-25 15:00:00 +0100
last_modified_at: 2032-07-20
permalink: /articles/pfizer-lipitor-patent-cliff
excerpt: "Lipitor was the best-selling medicine in the world, about a quarter of Pfizer's sales in 2006. Its patent ran out on 30 November 2011, but Pfizer's shares had lost about two thirds of their value long before that day came."
description: "Pfizer and Lipitor from the 1996 approval through the Warner-Lambert and Wyeth deals to the end of the US patent in November 2011: revenue, profit, research spending and the share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A cholesterol pill turned Pfizer into a giant. Everybody knew the day on which it would stop being Pfizer's alone, which left one question: what the company would look like after it."
cover:
  image: /assets/images/articles/pfizer-lipitor-patent-cliff/cover.jpg
  alt: "A pile of pale oval tablets seen from above, filling the whole picture."
  credit: "Pills, photo by Tony Hisgett, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Pills_(52880589024).jpg"
  position: "50% 50%"
  creator: "Tony Hisgett"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 17 December 1996 the US Food and Drug Administration approved Lipitor, a pill that lowers the cholesterol in the blood. It had been found in the laboratories of Warner-Lambert, a company better known for its chewing gum and mouthwash, and Warner-Lambert signed a deal with Pfizer to sell the drug together, using Pfizer's far larger sales force. Within four years Lipitor was the second best-selling medicine of any kind in the world, and Pfizer wanted all of it.[^ar00]

How does a company prepare for the day its largest product loses its patent, when everyone knows that day years in advance? Pfizer had about a decade to get ready for the end of Lipitor's US patent in November 2011, and its sales did fall sharply when copies arrived. Its shareholders, however, did not wait for that day. The share price reached a high in 1999 and had lost about two thirds of its value by the end of 2010, while Pfizer was selling far more than in 1999. The figures come from Pfizer's accounts from 1998 and its share price from the day of the approval, both up to 2025.

## Pfizer Bought the Company to Own the Pill

Warner-Lambert had just agreed to merge with another drug company, American Home Products, when Pfizer made a hostile bid for it in November 1999. Pfizer won, paid in its own shares, and completed the deal on 19 June 2000.[^ar00] Lipitor was the prize. It sold $5 billion that year and kept growing, as doctors gave it to millions of people who would take a pill every day for the rest of their lives. Pfizer then bought Pharmacia in 2003, which lifted its revenue again:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PFE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1998-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per year
revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e9
to_2013 = revenue.loc["1998":"2013"]
```
{% endcapture %}
{% include ft-chart.html id="pfl-revenue" src="/assets/data/article-charts.json" label="Revenue of Pfizer in billions of US dollars, 1998 to 2013 and 1998 to 2025" code=code_revenue mcp="What was the yearly revenue of Pfizer (PFE) from 1998 to 2025, from FinancialModelingPrep?" %}

**In 2006 Lipitor sold $12.9 billion, about a quarter of all of Pfizer's revenue.** Pfizer's own annual report called it the best-selling pharmaceutical product in the world.[^ar06] That made Pfizer a very profitable company, and it also made the company's future depend on one patent. A patent gives the inventor of a medicine the sole right to sell it for a fixed period. When it ends, other companies can sell copies, called generics, for a fraction of the price, and most prescriptions move to them within months.

For Lipitor that end date was known years ahead, as it followed from the patent and from Pfizer's legal settlements with the companies that wanted to sell copies. Investors had plenty of time to put a price on it.

## The Shares Fell Long Before the Patent Ended

Pfizer's shares had their best years while Lipitor was still new. From the approval to the spring of 1999 they almost quadrupled, while the S&P 500 did not quite double. From there they went the other way, through the dot-com crash, the financial crisis and the years in between:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PFE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["PFE", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 17 December 1996, the day Lipitor was approved
rebased = close.loc["1996-12-17":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2012 = rebased.loc[:"2012-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="pfl-price" src="/assets/data/article-charts.json" label="Share price of Pfizer against the S&P 500, 17 December 1996 = 100, 1996 to 2012 and 1996 to 2025" code=code_price mcp="What were the closing prices of Pfizer (PFE) and the S&P 500 (^GSPC) on 17 December 1996, 12 April 1999, 31 December 2010, 30 November 2011, 31 December 2012 and 31 December 2025, from FinancialModelingPrep?" %}

**From its high in April 1999 to the end of 2010, Pfizer's share price fell by about two thirds, while the S&P 500 lost less than a tenth.** Over the same years Pfizer's revenue more than doubled. A share price is a bet on what a company will earn over the next ten or twenty years, and the further investors looked ahead, the more clearly they saw the hole that Lipitor would leave. Next to that, the high prices investors paid for large drug companies at the end of the 1990s did not last, so part of the fall had little to do with Pfizer itself.

That is also why the day itself was quiet. From the end of the patent on 30 November 2011 to the end of 2012, Pfizer's shares rose by about a quarter, more than the market. My reading is that the bad news had been in the price for years, although the data shows the timing and not the cause.

## Wyeth Bought Pfizer Time

Pfizer's own laboratories did not find a new Lipitor. So in January 2009, in the middle of the financial crisis, it agreed to buy Wyeth, a maker of medicines, vaccines and baby food, for about $68 billion in cash and shares.[^wyeth] It borrowed for the cash part, and its debt almost tripled in a year. The deal was completed in October 2009 and brought in Wyeth's best sellers, among them Prevnar, a vaccine against pneumonia for babies, and Enbrel, a treatment for rheumatoid arthritis.

The revenue that Wyeth added came just in time. Pfizer's revenue reached about $65 billion in 2010, the year before the patent ended. When copies of Lipitor arrived in the United States at the end of 2011, the drug's sales fell by more than half in a single year, from $9.6 billion in 2011 to $3.9 billion in 2012.[^ar12] Pfizer's total revenue fell by about a sixth from 2011 to 2013, a far smaller fall than Lipitor's own.

## Profit Held Up Because Research Was Cut

A company that loses a large part of its sales would normally see its profit fall even faster, because many of its costs stay the same. Pfizer did not let that happen. It closed research sites, cut jobs and spent less on finding new medicines. That kept its operating income, the profit from its business before interest and tax, at about the same level through the patent cliff, as the sudden drop in sales at the end of a patent is called:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PFE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2015-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# billions of dollars per year, and the operating margin in % of revenue
operating_income = income.loc["Operating Income"].astype(float) / 1e9
research = income.loc["Research and Development Expenses"].astype(float) / 1e9
operating_margin = operating_income / (income.loc["Revenue"].astype(float) / 1e9) * 100
```
{% endcapture %}
{% include ft-chart.html id="pfl-profit" src="/assets/data/article-charts.json" label="Operating income and research spending of Pfizer in billions of US dollars, and its operating margin, 2004 to 2015" code=code_profit mcp="What were the operating income, the research and development expenses and the operating margin of Pfizer (PFE) in each year from 2004 to 2015, from FinancialModelingPrep?" %}

**Pfizer earned about $17 billion of operating income in each year from 2010 to 2012, while it cut its research spending by more than a quarter from 2010 to 2013.** Next to that, it bought back about $33 billion of its own shares from 2011 to 2013, so each remaining share got a larger part of the profit. That kept the profit per share up for a while. Less research also meant fewer new medicines later on, though, which was the same problem that had made Pfizer buy Wyeth.

Pfizer did not grow its way out of the cliff. Revenue stayed below the level of 2010 for a decade, as other patents ran out and Pfizer sold or spun off (split off as separate companies) whole businesses, from baby food to animal health. Revenue only went above that level again in 2021 and 2022, with the COVID-19 vaccine it made with BioNTech, and then fell back. In 2025 Pfizer's revenue was about $63 billion. On 31 December 2025 its shares closed at $24.90, about half of its high of April 1999, while the S&P 500 had risen to about five times its level of that day.

## Then and Now: Bristol Myers Squibb and Revlimid

Bristol Myers Squibb repeated much of Pfizer's path a decade later. In November 2019 it completed the purchase of Celgene, whose best seller was Revlimid, a treatment for multiple myeloma, a cancer of the blood.[^celg] Like Lipitor, Revlimid came with a known end date: under settlements with the generic makers, copies could be sold in the United States in limited amounts from March 2022 and without a limit from 31 January 2026.[^revl] The sales went down step by step, while two other medicines, Eliquis against blood clots and Opdivo against cancer, grew:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BMY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2025-12-31")

# revenue by product in billions of dollars per year
products = toolkit.get_revenue_product_segmentation()
products = products.loc[["Revlimid", "Eliquis", "Opdivo"]].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="pfl-then-now" src="/assets/data/article-charts.json" label="Revenue of Revlimid, Eliquis and Opdivo of Bristol Myers Squibb in billions of US dollars, 2020 to 2025" code=code_then_now mcp="What was the yearly revenue of Revlimid, Eliquis and Opdivo of Bristol Myers Squibb (BMY) from 2020 to 2025, from FinancialModelingPrep?" %}

**Revlimid sold about $12.8 billion in 2021 and less than $3 billion in 2025, yet Bristol Myers Squibb's total revenue was a little higher in 2025 than in 2021.** The growth of Eliquis and Opdivo made up almost two thirds of what Revlimid lost, and newer medicines did the rest. Shareholders were not rewarded for it: from the end of 2021 to the end of 2025 the shares fell by about an eighth, while the S&P 500 rose by more than two fifths.

Both companies saw their cliff coming. Pfizer bought Wyeth to soften its own, while Bristol Myers Squibb got Revlimid and its end date by buying Celgene, and made up for the lost sales with Eliquis, Opdivo and newer medicines. In both cases the total revenue held up better than the share price, because investors look at what is left once the patent is gone. For a drug company, the series I would watch is the share of revenue that comes from medicines with a known end date, set against the growth of those that are still protected.

[^ar00]: [Pfizer, 2000 Annual Report, financial review (exhibit 13, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/78003/000095012301002716/y46668ex13-a.htm){:target="_blank"}
[^ar06]: [Pfizer, 2006 Financial Report (exhibit 13, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/78003/000093041307001807/c46660_ex13.htm){:target="_blank"}
[^wyeth]: [Pfizer and Wyeth, "Pfizer to Acquire Wyeth, Creating the World's Premier Biopharmaceutical Company", 26 January 2009 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/5187/000119312509011186/dex991.htm){:target="_blank"}
[^ar12]: [Pfizer, 2012 Financial Report (exhibit 13, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/78003/000007800313000006/pfe-12312012xex13.htm){:target="_blank"}
[^celg]: [Bristol-Myers Squibb, "Bristol-Myers Squibb Completes Acquisition of Celgene, Creating a Leading Biopharma Company", 20 November 2019 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/14272/000114036119021048/ex99_1.htm){:target="_blank"}
[^revl]: [Bristol Myers Squibb, "Bristol Myers Squibb Announces Settlement of U.S. Patent Litigation for REVLIMID (lenalidomide) With Dr. Reddy's", 17 September 2020](https://www.businesswire.com/news/home/20200917005211/en/){:target="_blank"}

### Data and method

**Source:** Pfizer's (PFE) yearly accounts for 1998 to 2025 and its daily closing prices from 17 December 1996 to 31 December 2025, with the S&P 500 (^GSPC), are from FinancialModelingPrep, as are the yearly accounts and revenue by product of Bristol Myers Squibb (BMY) for 2020 to 2025 and its prices to 31 December 2025. Lipitor's own sales, the Warner-Lambert and Wyeth deals, the end of the US patent and the Revlimid settlements follow the company filings above.

**How the series is built:** Pfizer's financial year is the calendar year. Warner-Lambert was merged as a pooling of interests, so 1998 and 1999 are restated as one company; Pharmacia and Wyeth count from the day they were bought. FinancialModelingPrep reports most years as Pfizer later restated them, without businesses it sold or spun off, so its 2010 figure ($65.2 billion) still includes animal health and its 2011 figure ($61.0 billion) does not. The fall from 2011 to 2013 compares years on the same basis. Operating income is revenue minus the cost of sales, selling, administration and research, before interest and tax. I chart operating income rather than net income, because net income in 2006, 2012 and 2013 includes large one-off gains from the sale of consumer health and nutrition and the spin-off of Zoetis.

**What I did to it:** Lipitor sold $5.03 billion in 2000, $12.89 billion in 2006, $10.73 billion in 2010, $9.58 billion in 2011 and $3.95 billion in 2012, as Pfizer reported it; Pfizer's revenue was $48.37 billion in 2006, so Lipitor was 26.6% of it. Revenue was $65.17 billion in 2010, $61.04 billion in 2011, $54.66 billion in 2012, $51.58 billion in 2013 (15.5% below 2011), $101.18 billion in 2022 and $62.58 billion in 2025. Operating income was $16.56 billion in 2010, $16.81 billion in 2011 and $17.07 billion in 2012; research spending was $9.48 billion in 2010 and $6.68 billion in 2013. Buybacks were $9.00 billion, $8.23 billion and $16.29 billion in 2011 to 2013 ($33.52 billion). Total debt was $17.28 billion at the end of 2008 and $48.66 billion at the end of 2009. The share prices are set to 100 at the close of 17 December 1996 ($12.76 for Pfizer and 726.04 for the S&P 500). Pfizer's record close before 2003 was $47.44 on 12 April 1999 (S&P 500 1,358.63); on 31 December 2010 it was $16.60 (-65.0%) and the S&P 500 1,257.64 (-7.4%). From 30 November 2011 ($19.03) to 31 December 2012 ($23.77) Pfizer rose 24.9% and the S&P 500 14.4%. On 31 December 2025 Pfizer closed at $24.90 (-47.5% from April 1999) and the S&P 500 at 6,845.49 (+403.9%); Pfizer's highest close in the data was $61.25 on 16 December 2021. Bristol Myers Squibb sold $12.82 billion of Revlimid in 2021 and $2.95 billion in 2025, $10.76 billion and $14.44 billion of Eliquis and $7.52 billion and $10.05 billion of Opdivo; its revenue was $46.38 billion in 2021 and $48.20 billion in 2025. Its shares closed at $62.35 on 31 December 2021 and $53.94 on 31 December 2025 (-13.5%), the S&P 500 at 4,766.18 and 6,845.49 (+43.6%). The price charts show the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, restated in some years and not in others, so a change between two years can be a change of basis. Prices are without dividends, which Pfizer and Bristol Myers Squibb both paid, so the total return to a shareholder was higher than the price alone shows. Prices are adjusted for splits and spin-offs as FinancialModelingPrep reports them. A share price moves with the market and with interest rates as much as with the company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Henry Grabowski, Genia Long and Richard Mortimer (2014), ["Recent trends in brand-name and generic drug competition"](https://doi.org/10.3111/13696998.2013.873723){:target="_blank"}, Journal of Medical Economics, on how long medicines keep their market to themselves and how fast sales move to copies, and its [2016 update](https://doi.org/10.1080/13696998.2016.1176578){:target="_blank"} with Ani Boyo.

{% include ft-charts-script.html %}
