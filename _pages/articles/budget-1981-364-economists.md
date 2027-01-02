---
title: "The 1981 Budget: Why 364 Economists Said It Would Fail"
seo_title: "The 1981 Budget and the 364 Economists: What Happened Next"
date: 2036-09-23 15:00:00 +0200
last_modified_at: 2036-09-23
permalink: /articles/budget-1981-364-economists
excerpt: "In March 1981 Britain raised taxes in the middle of a recession, and 364 economists wrote that it would fail. Output reached its low that quarter and then grew, but unemployment rose for three more years, to about 12%."
description: "The 1981 budget and the 364 economists in data: how Geoffrey Howe raised taxes in a recession, what UK output, unemployment, inflation and interest rates did next."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain was in its deepest recession in fifty years when the Chancellor stood up to raise taxes. Three weeks later a large part of the country's economics profession put its name to a statement against him."
cover:
  image: /assets/images/articles/budget-1981-364-economists/cover.jpg
  alt: "Margaret Thatcher in a dark dress talks and gestures on the steps of a house in The Hague, next to the Dutch prime minister Dries van Agt, with officials in suits behind them in the doorway."
  credit: "Margaret Thatcher and Dries van Agt at the Catshuis in The Hague, 6 February 1981, a month before the budget, Marcel Antonisse / Anefo, CC0 (Nationaal Archief, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:V.l.n.r._Premier_Margareth_Thatcher_en_Minister-President_Dries_van_Agt_op_het_t,_Bestanddeelnr_931-3060.jpg"
  position: "50% 30%"
  creator: "Marcel Antonisse / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On the afternoon of 10 March 1981 the Chancellor of the Exchequer, Geoffrey Howe, told the House of Commons that he would raise taxes. Britain was deep in a recession, factories were closing and unemployment was rising every month. Howe left the income tax allowances where they were, although prices had risen by almost a fifth in 1980, put up the duties on drink, tobacco and petrol, and added a one-off tax on the deposits of the banks.[^allowances] Together the measures were meant to take about £3.5 billion out of the economy in a year.[^psbr] The same day the Bank of England cut its lending rate by two percentage points, to 12%, and Howe told the House that the tax rises were what made that cut possible.[^mlr]

Within three weeks 364 economists from British universities had signed a statement against the budget. They expected it to deepen the slump, while the government expected lower interest rates to bring a recovery. What followed gave each side something to point at, because output began to grow within months while unemployment kept rising for years. That is why the argument has never quite ended, and why it came back in full after the financial crisis of 2008, when Britain again had to decide how fast to cut its deficit. I follow it in the Bank of England's millennium dataset, the OECD's quarterly GDP, the monthly unemployment rate of the Office for National Statistics and the Bank of England's policy rate, mostly from 1975 to 1990.

## Taxes Went Up in the Middle of a Recession

Margaret Thatcher's government had come into office in May 1979 to bring inflation down, and its plan was to do it by slowing the growth of money. To keep its own borrowing from undoing that, it promised a borrowing limit for every year ahead. By early 1981 that promise was in trouble. Interest rates had been at 17% for much of 1980, the pound was being pushed up by North Sea oil, and British industry was losing customers at home and abroad. As output fell, tax receipts fell with it and spending on the unemployed went up, so the government was on course to borrow far more than it had promised.

The usual response in a recession is to let that borrowing happen. Howe did the opposite. He raised taxes at the bottom of the recession, and borrowing fell in 1981 and 1982:

{% capture code_borrowing %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1990-12-31")

lending = economics.get_millennium_of_macroeconomic_data(series="Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)")
borrowing = -lending.iloc[:, 0]
```
{% endcapture %}
{% include ft-chart.html id="b81-borrowing" src="/assets/data/article-charts.json" label="UK public sector net borrowing as a percent of GDP, 1975 to 1990" code=code_borrowing mcp="What was UK public sector net borrowing as a percent of GDP in each year from 1975 to 1990 according to the Bank of England's millennium of macroeconomic data?" %}

**Public borrowing fell from almost 4% of GDP in 1980 to just over 2% in 1982, while the economy was only starting to come out of its deepest recession since the 1930s.**

The government's reasoning was that less borrowing would let interest rates come down, and that lower rates would do more for industry than the money the tax rises took away. Thatcher's own economic adviser, Alan Walters, had pressed for a tighter budget, and many in her cabinet did not like it.

## 364 Economists Said It Would Fail

Two economists in Cambridge, Frank Hahn and Robert Neild, read the budget as a mistake. Three days after the speech they sent a short statement to colleagues at universities across Britain and asked them to sign it. By the end of March 364 had done so, among them 76 present or past professors and most of the government's former chief economic advisers, and the statement was published on 30 March.[^statement] Its core was one sentence:

> There is no basis in economic theory or supporting evidence for the Government's belief that by deflating demand they will bring inflation permanently under control and thereby induce an automatic recovery in output and employment.

The signatories also wrote that the policy would "deepen the depression, erode the industrial base of our economy and threaten its social and political stability", and asked the government to look for other policies. The riots in Brixton that April, and in Toxteth and other cities in July, were read by many as a sign of what they had warned about. The government did not change course.

## Output Recovered, Jobs Did Not

From the peak in the spring of 1979 to the start of 1981, output had fallen by about 5%. It reached its low in the quarter of the budget and then started to grow, slowly at first, and by early 1983 it was back at its level of 1979:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product_growth(countries="United Kingdom", rounding=6)["United Kingdom"]
level = (1 + growth).cumprod()
output = level / level.loc["1979Q2"] * 100

unemployment = economics.get_unemployment_rate(countries="United Kingdom", period="monthly")["United Kingdom"]
```
{% endcapture %}
{% include ft-chart.html id="b81-economy" src="/assets/data/article-charts.json" label="UK real GDP, quarterly with the second quarter of 1979 = 100, and the monthly unemployment rate, 1979 to 1987 and 1979 to 2025" code=code_economy mcp="What was the quarterly real GDP growth of the United Kingdom from 1978 to 1986 according to the OECD, and what was the monthly UK unemployment rate from 1979 to 2025?" %}

**Output reached its low in the quarter of the budget and grew from the next one, while unemployment kept rising for three more years, to about 12% in 1984.**

For the government's supporters this settled the matter. The economists had predicted a deeper slump, and the recovery started almost as their statement was printed. But in a normal recovery jobs come back, and these did not. Unemployment was about 9% at the time of the budget, passed 10% by the end of 1981 and did not fall back below it until late 1987. Stephen Nickell, one of the 364 and by then a member of the Bank of England's Monetary Policy Committee, argued 25 years on that this was exactly the deepening they had predicted: an economy can grow and still fall further behind what it could produce, and as long as unemployment rises, it does.[^nickell] Both readings fit the same data, because they measure the depression in a different way.

It took until 2000 for unemployment to get back to where it had been in 1979. In December 2025 it was 5.2%, about the level of the spring of 1979.

## The Rate Cut Lasted Six Months

The budget's own logic depended on interest rates, and for a few months after the cut the plan seemed to work. Then it came apart:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="1990-12-31")

rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = rate[rate.index.dayofweek < 5]

inflation = economics.get_inflation_rate(countries="United Kingdom", period="yearly")

# pounds per dollar, for the fall of the pound in 1981
pound = economics.get_exchange_rates(period="daily")["United Kingdom"]
dollars_per_pound = 1 / pound.loc["1981-01-02":"1981-09-14"]
```
{% endcapture %}
{% include ft-chart.html id="b81-rates" src="/assets/data/article-charts.json" label="Bank of England policy rate, daily, 1979 to 1984, and UK consumer price inflation, yearly, 1975 to 1990" code=code_rates mcp="What was the daily central bank policy rate of the United Kingdom from 1979 to 1984 according to the Bank for International Settlements, and what was UK consumer price inflation in each year from 1975 to 1990?" %}

**By October 1981 the Bank of England's rate was at 15%, higher than before the budget.**

In 1981 American interest rates were at their highest in modern times, after the [Volcker shock](/articles/volcker-shock-1979), and money moved to the dollar. Between January and the middle of September the pound lost about a quarter of its value against the dollar, and the Bank of England raised its rate twice in four weeks to stop the fall. The cheaper money the budget was meant to buy did not last. The weaker pound did, and for British exporters that was probably worth more than the rate cut. Inflation came down anyway, from 18% in 1980 to below 5% in 1983, with unemployment at more than 11% doing much of the work.

So the data can't show that the budget caused the recovery. Recessions end, firms stop running down their stocks, and falling inflation gives people more to spend. That is my reading; the data shows the timing, not the cause.

## Then and Now: Britain Cut Again in 2010

Almost thirty years later the same argument came back. In February 2010, with the deficit swollen by the financial crisis, Tim Besley and 19 other economists wrote to the Sunday Times that Britain should cut its deficit faster. Four days later Robert Skidelsky and dozens of others answered in the Financial Times that the first priority must be to restore growth.[^ft] After the election that May the new Chancellor, George Osborne, presented an emergency budget in June 2010 that raised VAT to 20% and planned years of spending cuts.[^osborne] Counted from the quarter of each budget, the economy grew more slowly after 2010:

{% capture code_2010 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product_growth(countries="United Kingdom", rounding=6)["United Kingdom"]
level = (1 + growth).cumprod()
level.index = level.index.astype(str)


def from_quarter(start: str, length: int = 20) -> pd.Series:
    """Real GDP from the quarter of a budget, with that quarter at 100."""
    position = list(level.index).index(start)
    window = level.iloc[position : position + length + 1]
    return pd.Series((window / level.loc[start] * 100).values)


after = pd.DataFrame({"1981": from_quarter("1981Q1"), "2010": from_quarter("2010Q2")})
```
{% endcapture %}
{% include ft-chart.html id="b81-2010" src="/assets/data/article-charts.json" label="UK real GDP by quarters after the budgets of March 1981 and June 2010, quarter of the budget = 100, 20 quarters" code=code_2010 mcp="What was the quarterly real GDP growth of the United Kingdom from 1981 to 1986 and from 2010 to 2015 according to the OECD?" %}

**Five years after each budget, output was about 16% higher after 1981 and about 10% higher after 2010.**

The two are not quite alike. In 1981 the line starts at the bottom of the recession, while in 2010 the economy had already been growing for almost a year, so part of the gap is simply where each one started. The bigger difference is in what the central bank could do. In 1981 the Bank of England had a rate of 14% to cut, and the pound could fall a long way. In 2010 its rate was already 0.5%, where it stayed for six more years, so when the budget tightened it had almost no room left to cut and could only buy more government bonds. For anyone who wants to judge a budget that tightens in a weak economy, the first thing I would look at is how much room the central bank has left to cut. Next to that, I would watch the currency, and unemployment as well as output, because in 1981 the two told a different story for years.

[^allowances]: [House of Commons, Budget statement of 10 March 1981, Hansard (the sections on personal taxation, drinks and tobacco, road fuel and the banks)](https://api.parliament.uk/historic-hansard/commons/1981/mar/10){:target="_blank"}
[^psbr]: [House of Commons, Budget statement of 10 March 1981: public sector borrowing, Hansard](https://api.parliament.uk/historic-hansard/commons/1981/mar/10/public-sector-borrowing){:target="_blank"}
[^mlr]: [House of Commons, Budget statement of 10 March 1981: monetary control, Hansard](https://api.parliament.uk/historic-hansard/commons/1981/mar/10/monetary-control){:target="_blank"}
[^statement]: [Statement on Economic Policy by 364 university economists, with the covering letter of F. H. Hahn and R. R. Neild of 13 March 1981 (Margaret Thatcher Foundation archive)](https://archive.margaretthatcher.org/doc02/FECEBF1EA893413EB9D3FA246218F30A.pdf){:target="_blank"}
[^nickell]: [Stephen Nickell, The Budget of 1981 was over the top, Bank of England speech, 13 March 2006](https://www.bankofengland.co.uk/-/media/boe/files/speech/2006/the-budget-of-1981-was-over-the-top){:target="_blank"}
[^ft]: [Robert Skidelsky and others, First priority must be to restore robust growth, letter to the Financial Times, 18 February 2010](https://robertskidelsky.com/2010/02/18/letter-to-the-financial-times-first-priority-must-be-to-restore-robust-growth/){:target="_blank"}
[^osborne]: [RTÉ News, UK raises VAT rate to 20% in budget, 22 June 2010](https://www.rte.ie/news/2010/0622/132464-ukbudget/){:target="_blank"}

### Data and method

**Source:** public sector net borrowing as a share of GDP is from the Bank of England's A millennium of macroeconomic data for the UK (Thomas and Dimsdale, v3.1), 1975 to 1990. Quarterly real GDP growth of the United Kingdom is from the OECD's quarterly national accounts, 1978 to 2015. The monthly unemployment rate is the Office for National Statistics' seasonally adjusted rate for people aged 16 and over, 1979 to 2025. Yearly consumer price inflation is from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), and the daily policy rate of the Bank of England and the daily exchange rate of the pound from the Bank for International Settlements. The budget measures, the statement and the letters of 2010 are from the sources in the notes.

**How the series is built:** the borrowing series covers the whole public sector by calendar year, while Howe's targets were for the financial year from April 1981. Before August 1981 the BIS policy rate follows the Bank of England's minimum lending rate, and after it the rate at which the Bank dealt in the money market.

**What I did to it:** I turned the Bank of England's net lending into net borrowing by changing its sign. I chained the OECD's quarterly growth rates into an index of real GDP and set it to 100 in the second quarter of 1979, the peak before the recession, and, for the comparison with 2010, in the quarter of each budget (the first quarter of 1981 and the second quarter of 2010), counting 20 quarters from there. The rate chart shows weekdays only. The pound fell from $2.38 at the start of January 1981 to $1.77 on 14 September 1981.

**Limits:** the growth rates are published to one decimal, so the chained index can drift a little over many years; over the windows used here that changes nothing that is said. That the budget did not cause the recovery, and that the low rate of 2010 explains part of the slower recovery after 2010, is my reading of the timing, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Duncan Needham and Anthony Hotson (eds.), *[Expansionary Fiscal Contraction: The Thatcher Government's 1981 Budget in Perspective](https://ideas.repec.org/b/cup/cbooks/9781107042933.html){:target="_blank"}* (Cambridge University Press, 2014), with chapters by Robert Neild and others on both sides. Stephen Nickell, "[The Budget of 1981 was over the top](https://www.bankofengland.co.uk/-/media/boe/files/speech/2006/the-budget-of-1981-was-over-the-top){:target="_blank"}" (2006), the case of one of the signatories. For the interest rate shock that hit Britain in 1981, see [the Volcker shock](/articles/volcker-shock-1979).

{% include ft-charts-script.html %}
