---
title: "Eli Lilly Loses Prozac in Court: Shares Fell 29% in a Day"
seo_title: "Eli Lilly's Prozac Patent Expiry, 1987 to 2025"
date: 2034-10-10 15:00:00 +0200
last_modified_at: 2034-10-10
permalink: /articles/eli-lilly-prozac-patent
excerpt: "On 9 August 2000 an appeals court cut about two years off Eli Lilly's protection for Prozac, and the shares fell 29% in a day. A year later the copies came and the shares hardly moved. Revenue kept growing, and profit fell about a tenth."
description: "How Eli Lilly lost its Prozac patent in court in 2000: the share price fell 29% in a day, while revenue held up on Zyprexa and net income fell about 11% by 2002."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Prozac turned an old Indianapolis drug maker into one of the most valuable companies in America. Then a court decided its protection would end in 2001, not in 2003."
cover:
  image: /assets/images/articles/eli-lilly-prozac-patent/cover.jpg
  alt: "A painted bird's-eye view of a large block of red brick factory and laboratory buildings on a street corner, with a smokestack, water towers and trees around it."
  credit: "Principal Office and Laboratories, Indianapolis, from Eli Lilly and Company's Hand Book of Pharmacy and Therapeutics, about 1919, public domain (Science History Institute, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Eli_Lilly_and_Company_Headquarters_ca1919_b1007511_003_tif_zs25x9459.png"
  position: "50% 50%"
  creator: "Eli Lilly and Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 9 August 2000 three judges of the US Court of Appeals for the Federal Circuit in Washington ruled on a patent that most people had never heard of. Eli Lilly had counted on it to keep copies of Prozac, its antidepressant, off the American market until 2003. The court found that it claimed again what an earlier patent had already covered, and that it was invalid.[^court] Lilly's shares fell 29% that day, while the S&P 500 barely moved. Barr Laboratories, the small generic drug maker that had brought the case, saw its own shares rise by about two thirds.[^buffalo]

What does it do to a company when it loses its best-known product? For Lilly, the shares took the loss on the day of the ruling, a year before the first copy of Prozac was sold. When the copies arrived, sales of Prozac collapsed within months, but Lilly's revenue still grew that year and fell only 4% the next, and its profit fell about a tenth. A drug company's share price is a bet on how long its medicines stay protected, so it moves when that date moves, and the accounts follow later and by less. The figures are Lilly's yearly accounts from 1985 to 2025 and its share price against the S&P 500 from the end of 1987 to the end of 2025.

## Prozac Made Lilly a Growth Company

Eli Lilly was more than a hundred years old when the US Food and Drug Administration approved Prozac on 29 December 1987. The company made insulin, antibiotics and a long list of older medicines. Prozac was one of the first of a new kind of antidepressant that worked on serotonin, a chemical messenger in the brain, and it had fewer side effects than the drugs doctors had used before. It went on sale in January 1988 and became a household name, on magazine covers and in bestsellers about what it did to the people who took it.

For Lilly it meant growth that the old business could not give. By 2000 Prozac sold about $2.6 billion a year, about a quarter of Lilly's sales.[^k02] Investors paid for that growth, and the shares left the market behind:

{% capture code_run %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1987-12-01", end_date="2000-08-08", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["LLY", "Benchmark"]]

# both = 100 on 29 December 1987, the day Prozac was approved
close = close.loc["1987-12-29":"2000-08-08"]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="lpz-run" src="/assets/data/article-charts.json" label="Share price of Eli Lilly against the S&P 500, 29 December 1987 = 100, to 8 August 2000" code=code_run mcp="What were the daily closing prices of Eli Lilly (LLY) and the S&P 500 (^GSPC) from Yahoo Finance from 29 December 1987 to 8 August 2000, rebased to 100 on 29 December 1987?" %}

**From the approval of Prozac to the day before the ruling, Lilly's shares rose about 11-fold, against about six times for the S&P 500.** Not all of that was Prozac. Lilly split off its medical devices business in 1995, and from 1996 it had a second big seller in Zyprexa, a medicine for schizophrenia. But Prozac was the drug people knew Lilly for, and the one with a date attached to it. Until August 2000 that date was 2003.

## A Court Took Two Years Off the Patent

Lilly's protection for Prozac rested on more than one patent. The main one, on the medicine itself, ran out in February 2001, and a six-month extension for testing it in children pushed that to August 2001. A later patent, on the use of the medicine, was meant to keep the copies out until 2003. Barr argued that this later patent only claimed what an earlier one had already covered. The court agreed, and in one ruling Lilly lost about two years of selling Prozac on its own. Lilly asked the full court to look at the case again, and in May 2001 it issued a revised opinion with the same outcome.[^enbanc] Investors did not wait for that:

{% capture code_ruling %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["LLY", "Benchmark"]]

# both = 100 on 8 August 2000, the day before the ruling
rebased = close / close.loc["2000-08-08"] * 100
```
{% endcapture %}
{% include ft-chart.html id="lpz-ruling" src="/assets/data/article-charts.json" label="Share price of Eli Lilly against the S&P 500, 8 August 2000 = 100, 2000 to 2002 and 2000 to 2025" code=code_ruling mcp="What were the daily closing prices of Eli Lilly (LLY) and the S&P 500 (^GSPC) from Yahoo Finance from 3 January 2000 to 31 December 2025, rebased to 100 on 8 August 2000?" %}

**On 9 August 2000 Lilly's shares fell 29%, which took more than $30 billion off its market value in one day.** That is far more than the profit Prozac could still have made in the two years it lost. Investors also marked down how much they were willing to pay for the rest of the company, which had leaned on Prozac's growth. When Barr's copies went on sale on 2 August 2001, the shares rose a little that day: the loss had been priced a year earlier.

The fall after that is harder to pin on Prozac. By the end of 2002 Lilly and the S&P 500 were both down about two fifths from the day before the ruling, in a market that was falling everywhere after the dot-com bubble. The shares first closed above their price of 8 August 2000 again on 3 October 2018, eighteen years later. Those prices leave out the dividends Lilly paid all along, and in between it lost the protection on Zyprexa and other medicines too. In December 2025 they closed at $1,074.68, about ten times their price before the ruling, against less than five times for the S&P 500.

## Revenue Hardly Fell When the Copies Came

Prozac's sales collapsed once the copies were in the pharmacies. The copies cost far less, pharmacies and insurers switched to them quickly, and Lilly wrote in its annual report of "a very rapid and substantial decline in U.S. Prozac sales".[^k01] Its worldwide sales of Prozac fell to $734 million in 2002, less than a third of what they were in 2000.[^k02] Lilly's total revenue tells a calmer story:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of US dollars, calendar years
revenue = income.loc["Revenue", "1985":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="lpz-revenue" src="/assets/data/article-charts.json" label="Revenue of Eli Lilly, 1995 to 2005 and 1985 to 2025" code=code_revenue mcp="What was the yearly revenue of Eli Lilly (LLY) from 1985 to 2025, from FinancialModelingPrep?" %}

**Lilly's revenue rose 6% in 2001, the year the copies arrived, and fell 4% in 2002.** The reason is Zyprexa. Its sales grew from about $2.4 billion in 2000 to $3.7 billion in 2002, which filled most of the hole Prozac left.[^k02] Lilly also had the seven years since Prozac's launch to build up other medicines, and by 2003 its revenue was above its 2001 level again.

That is the part the share price on 9 August 2000 could not know. Investors had to guess how much of Lilly's growth would leave with Prozac, and they guessed a lot. In the accounts it turned out to be a dip of one year. Lilly's revenue in 2025 was $65.2 billion, six times its revenue in 2000, most of the growth in the last years from its diabetes and weight-loss medicines, which I wrote about in [the story of Ozempic and Novo Nordisk](/articles/novo-nordisk-glp-1).

## Profit Fell About a Tenth

Prozac was more profitable than the average Lilly product, because a medicine that has already paid back its research costs earns a lot on every extra pack. Losing it took more off profit than off revenue:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LLY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-01-01", end_date="2005-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income in billions of US dollars and diluted earnings per share
net_income = income.loc["Net Income", "1995":"2005"] / 1e9
eps = income.loc["EPS Diluted", "1995":"2005"]
```
{% endcapture %}
{% include ft-chart.html id="lpz-profit" src="/assets/data/article-charts.json" label="Net income of Eli Lilly, 1995 to 2005" code=code_profit mcp="What was the yearly net income of Eli Lilly (LLY) from 1995 to 2005, from FinancialModelingPrep?" %}

**Lilly's net income fell from $3.1 billion in 2000 to $2.7 billion in 2002, about 11% less.** Lilly still kept almost a quarter of every dollar of sales as profit. What held it back in those years was as much its factories as Prozac. The Food and Drug Administration had found problems at its plants in Indianapolis, and Lilly wrote that the approval of new medicines, among them the antidepressant Cymbalta, would depend on fixing them.[^k02] A drug maker that loses a best seller needs the next one on time, and Lilly's next ones came later than planned.

## Then and Now: AstraZeneca Lost a Third of Its Revenue

AstraZeneca went through the same thing a decade later, with more than one medicine at once. Its antipsychotic Seroquel lost its protection in the United States in 2012, its stomach drug Nexium in the years after, and its cholesterol pill Crestor in May 2016, when the first copies went on sale two months before the patent protection fully ended.[^crestor] Unlike Lilly in 2000, AstraZeneca knew these dates years ahead:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

statements = Toolkit(["AZN"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2018-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue in billions of US dollars
revenue = statements.get_income_statement().loc["Revenue", "2009":"2018"] / 1e9

# London share price against the FTSE 100, = 100 on 30 December 2011
toolkit = Toolkit(["AZN.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-12-01", end_date="2018-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["AZN.L", "Benchmark"]]
close = close.loc["2011-12-30":]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="lpz-azn" src="/assets/data/article-charts.json" label="Revenue of AstraZeneca from 2009 to 2018, and its share price against the FTSE 100 from 30 December 2011 to 31 December 2018" code=code_then_now mcp="What was the yearly revenue of AstraZeneca (AZN) from 2009 to 2018 from FinancialModelingPrep, and what were the daily closing prices of AstraZeneca (AZN.L) and the FTSE 100 (^FTSE) from Yahoo Finance from 30 December 2011 to 31 December 2018, rebased to 100 on 30 December 2011?" %}

**AstraZeneca's revenue fell by about a third between 2011 and 2018, and over the same years its shares in London nearly doubled.** Investors had priced the losses long before, and paid for what was coming next, new cancer medicines that were then still in testing. When Pfizer offered about £55 a share for the company in May 2014 and the board turned it down, the shares fell about 11% in a day.[^pfizer] Part of the rise in London is the weaker pound after the vote to leave the European Union in 2016, so in dollars it was smaller, but the shares rose in both while revenue fell.

Put next to each other, the two cases say the same thing. A patent cliff hurts the share price on the day investors learn its date, whether that is a court ruling or a plan that was known for years, and much less on the day the copies arrive. For a drug company I would watch when its largest medicines lose their protection and how much of its sales they make up, and next to that whether the next medicines are approved before those dates. Lilly in 2000 was surprised by the date and late with its next medicines, and it still lost only one year of revenue growth.

[^court]: [US Court of Appeals for the Federal Circuit, Eli Lilly and Company v. Barr Laboratories, 9 August 2000 (FindLaw)](https://caselaw.findlaw.com/court/us-federal-circuit/1296248.html){:target="_blank"}
[^buffalo]: [The Buffalo News, "Prozac patent ruling", 10 August 2000](https://fbaum.unc.edu/lobby/002_Patent_Extension/News_Stories/Buffalo_News_081000.htm){:target="_blank"}
[^enbanc]: [US Court of Appeals for the Federal Circuit, Eli Lilly and Company v. Barr Laboratories, 251 F.3d 955, 30 May 2001 (vLex)](https://case-law.vlex.com/vid/251-f-3d-955-603338038){:target="_blank"}
[^k01]: [Eli Lilly, annual report on Form 10-K for 2001 (SEC filing)](https://www.sec.gov/Archives/edgar/data/59478/000095013702001754/c67933e10-k405.htm){:target="_blank"}
[^k02]: [Eli Lilly, annual report for 2002, with the sales of Prozac and Zyprexa and the manufacturing issues (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000059478/000095013703001575/c75275exv13.htm){:target="_blank"}
[^crestor]: [AstraZeneca, "AstraZeneca settles CRESTOR patent litigation", 25 March 2013](https://www.astrazeneca.com/media-centre/press-releases/2013/astrazeneca-crestor-patent-litigation-settled-25032013.html){:target="_blank"}
[^pfizer]: [Fortune, "AstraZeneca rejects higher 'final' offer from Pfizer", 19 May 2014](https://fortune.com/2014/05/19/astrazeneca-rejects-higher-final-offer-from-pfizer/){:target="_blank"}

### Data and method

**Source:** yearly income statements of Eli Lilly (LLY) for 1985 to 2025 and of AstraZeneca (AZN) for 2009 to 2018, from FinancialModelingPrep. Daily closing prices of Eli Lilly and the S&P 500 (^GSPC) from 29 December 1987 to 31 December 2025, and of AstraZeneca's London shares (AZN.L) and the FTSE 100 (^FTSE) from 30 December 2011 to 31 December 2018, from Yahoo Finance. The sales of Prozac and Zyprexa are from Lilly's annual reports for 2001 and 2002, because FinancialModelingPrep has no sales by product for these years.

**How the series is built:** revenue and net income are as reported, in US dollars. Prices are adjusted for share splits and leave dividends out. AstraZeneca's London price is in pence and its revenue in US dollars.

**What I did to it:** the price charts are rebased to 100 on a fixed day, 29 December 1987, 8 August 2000 and 30 December 2011, and use month-end closes, except the first tab of the ruling chart, which is daily. Lilly closed at $108.55 on 8 August 2000 and at $76.88 on 9 August 2000, a fall of 29.2%, while the S&P 500 fell 0.7%; times the weighted average of 1.08 billion shares outstanding in 2000, that is about $34 billion of market value. From 29 December 1987 to 8 August 2000 Lilly's shares rose 11.1 times and the S&P 500 6.1 times. Lilly closed at $78.90 on 1 August 2001 and $79.55 on 2 August 2001, at $48.15 on 19 July 2002, its low after the ruling, and at $1,074.68 on 31 December 2025 (990, against 462 for the S&P 500, on the 8 August 2000 = 100 base). Revenue was $10.86 billion in 2000, $11.54 billion in 2001, $11.08 billion in 2002 and $65.18 billion in 2025; net income was $3.06 billion in 2000 and $2.71 billion in 2002 (11.4% less), and diluted earnings per share $2.79 and $2.50; the net margin was 28.2% in 2000 and 24.4% in 2002. Prozac's sales were $1.99 billion in 2001, 23% less than in 2000, and $733.7 million in 2002; Zyprexa's were $3.09 billion in 2001, 31% more than in 2000, and $3.69 billion in 2002. AstraZeneca's revenue was $33.59 billion in 2011 and $22.09 billion in 2018 (34.2% less); its London shares stood at 197, against 121 for the FTSE 100, at the end of 2018, and fell 11.1% on 19 May 2014.

**Limits:** FinancialModelingPrep's statements for Eli Lilly start in 1985. The share prices leave out dividends, so with dividends Lilly's shareholders were back above their August 2000 level well before October 2018. The end date of the later Prozac patent, 2003, follows from the court's opinion, which says it would have added about nine years to a patent that ran out in April 1994. That investors marked down the rest of Lilly along with Prozac is my reading of the size of the fall; the data shows the fall, not the reasons for it. AstraZeneca's revenue also moved with currencies and with the sale of rights to older medicines, so not all of its fall is patents.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Henry Grabowski and Margaret Kyle (2007), "Generic competition and market exclusivity periods in pharmaceuticals", *Managerial and Decision Economics*, on how fast copies take over once protection ends; [Pfizer's Lipitor patent cliff](/articles/pfizer-lipitor-patent-cliff), on a loss that was known for years; and [Merck's Vioxx withdrawal](/articles/merck-vioxx-withdrawal), on a drug maker that lost a medicine overnight.

{% include ft-charts-script.html %}
