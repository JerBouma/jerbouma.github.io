---
title: "The Barber Boom of 1972: Britain's Dash for Growth"
seo_title: "The Barber Boom of 1972: Tax Cuts, Easy Money, Inflation"
date: 2035-01-30 15:00:00 +0100
last_modified_at: 2035-01-30
permalink: /articles/barber-boom-1972
excerpt: "In 1972 Britain cut taxes and let money and credit grow by a fifth a year to bring unemployment down. Output grew fast for a year, and by 1975 prices were rising by almost a quarter a year."
description: "The Barber boom of 1972 and 1973 in data: tax cuts, broad money up 22% a year, house prices up by half and UK inflation of 24% by 1975."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the winter of 1972 a million people in Britain were out of work, and the government decided it would rather risk inflation than wait. The chancellor cut taxes, the pound was let go, and the banks were free to lend."
cover:
  image: /assets/images/articles/barber-boom-1972/cover.jpg
  alt: "Black-and-white photograph of two men in suits seated at a conference table, the Governor of the Bank of England on the left and the Chancellor of the Exchequer beside him, with officials standing and talking behind them."
  credit: "Leslie O'Brien, Governor of the Bank of England, and Anthony Barber, Chancellor of the Exchequer, Brussels, 11 March 1973, © European Union (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Leslie_O%27Brien_and_Anthony_Barber,_1973.tif"
  position: "50% 50%"
  creator: "European Union"
  license: "https://commons.wikimedia.org/wiki/Template:European_Union_Government"
---

On 24 January 1972 Harold Wilson, leader of the opposition, opened a debate in the House of Commons with a number nobody in British politics had wanted to hear again: more than a million people registered as unemployed in the United Kingdom.[^jobs] For a generation that remembered the 1930s, it was a figure that should never come back. Edward Heath's Conservative government, in office since 1970, had come in promising not to rescue failing companies. Within weeks it turned the other way. On 21 March the chancellor, Anthony Barber, gave a budget that cut taxes by about £1,200 million in a single year and aimed for output to grow at 5% a year.[^budget]

What did that dash for growth do? For about a year it worked. Output grew faster than in any year of the 1960s, and unemployment came down. It also set off a boom in money, credit and house prices, and by 1975 consumer prices were rising by almost a quarter a year. It is a clear case of what happens when a government pushes demand hard at the same time as it lets go of the brakes on money. I follow it from 1965 to 1980 in the Bank of England's millennium dataset, the Global Macro Database and the OECD's house prices.

## A Million Out of Work Changed the Plan

Unemployment had been creeping up since the late 1960s, and in the winter of 1971 to 1972 it rose sharply. A million out of work was a political line, and Heath took it as one. Barber's budget raised the allowances people could earn before paying income tax and gave companies larger tax allowances for investment. He also made clear that the pound would not be allowed to stop it, saying it was "neither necessary nor desirable" to distort the economy "in order to maintain unrealistic exchange rates".[^budget] The jobless rate and the government's budget over the years around it:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1980-12-31")

unemployment = economics.get_unemployment_rate(countries="United Kingdom", period="yearly", gmdb_source=True)
balance = economics.get_government_deficit_to_gdp_ratio(countries="United Kingdom")
```
{% endcapture %}
{% include ft-chart.html id="brb-jobs" src="/assets/data/article-charts.json" label="Unemployment rate and government budget balance against GDP in the United Kingdom, yearly from 1965 to 1980" code=code_jobs mcp="What were the unemployment rate (Global Macro Database) and the government deficit to GDP ratio of the United Kingdom in each year from 1965 to 1980?" %}

**The budget went from a surplus of about 1.6% of GDP in 1971 to a deficit of almost 4% in 1973.**

By later standards the jobless rate was low, at a little over 4%, and that matters for what came next. Officials judged how much room the economy had by the experience of the 1950s and 1960s, and they thought there was far more spare capacity than there turned out to be. Edward Nelson and Kalin Nikolov of the Bank of England later found that this misjudgement of the gap between what the economy produced and what it could produce explains a good part of British inflation in the 1970s.[^nn]

## Money Grew by a Fifth a Year

The tax cuts came on top of a change at the banks. In 1971 the Bank of England had dropped the ceilings it set on each bank's lending, in a reform called competition and credit control, and the banks used their new freedom at once. Then, three months after the budget, the pound came under heavy selling, and on 23 June Barber told the House that "sterling will be allowed to float".[^float] It was the first time since 1931 that Britain had let its currency go on its own. With no fixed rate to defend, nothing forced the Bank to raise interest rates as money poured out of the banks:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1980-12-31", rounding=None)

money = economics.get_millennium_of_macroeconomic_data(series=["Broad Money", "Credit"])
money.index = money.index.astype(str)

# growth from the end of one year to the end of the next
growth = money.pct_change().loc["1963":"1980"]
average_1963_to_1970 = growth.loc["1963":"1970", "Broad Money"].mean()
```
{% endcapture %}
{% include ft-chart.html id="brb-money" src="/assets/data/article-charts.json" label="Growth of broad money and bank credit in the United Kingdom, yearly from 1963 to 1980" code=code_money mcp="By how much did broad money and credit in the United Kingdom grow in each year from 1963 to 1980 according to the Bank of England's millennium of macroeconomic data?" %}

**Broad money grew by about 22% in both 1972 and 1973, more than twice its pace of the 1960s.**

Broad money is the money households and companies hold, mostly as bank deposits, and it grows when banks lend. Much of the lending went to property and to the small finance houses that funded it, a story of its own that ended in [the secondary banking crisis of 1973](/articles/secondary-banking-crisis-1973). The government did not mind at first. Barber had told the House he set no figure for the growth of the money supply,[^budget] and from November 1972 the government tried to hold prices down with a freeze on pay and prices instead of with higher interest rates.

## Output Grew Fast for a Year

The economy answered quickly. People spent more in the shops, firms hired again, and unemployment started to fall. The housing market, where the new credit went first, rose much faster than anything else:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="1980-12-31", rounding=None)

gdp = economics.get_gross_domestic_product(countries="United Kingdom", inflation_adjusted=True)
gdp.index = gdp.index.astype(str)
growth = gdp.pct_change().loc["1960":"1980"]

houses = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)
houses.index = houses.index.astype(str)

# after inflation, the last quarter before the budget is 100
houses = houses.loc["1968Q2":"1980Q4"] / houses.loc["1971Q4"] * 100
```
{% endcapture %}
{% include ft-chart.html id="brb-growth" src="/assets/data/article-charts.json" label="Real GDP growth in the United Kingdom, yearly from 1960 to 1980, and house prices after inflation, quarterly from 1968 to 1980" code=code_growth mcp="What was the real GDP growth of the United Kingdom in each year from 1960 to 1980, and what were UK house prices adjusted for inflation in each quarter from 1968 to 1980 according to the OECD?" %}

**In 1973 output grew by 6.5%, and house prices after inflation were more than half higher than before the budget.**

The boom did not last into 1974. Firms ran into shortages of parts and skilled workers, imports surged, and the trade deficit widened. Then, in October 1973, war in the Middle East led the oil producers to cut supply, and by the new year the price of oil had quadrupled. A country that had already used up its spare capacity then also had to pay far more for its energy. Output fell in 1974 and again in 1975, and by 1977 house prices after inflation had lost almost everything they had gained.

## Prices Followed Two Years Later

The cost of the boom came through slowly, which is why it was easy to keep going. Prices take time to respond to money: firms first sell more and hire more, and only when they run short do they raise their prices, and workers then ask for more pay to keep up:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31", rounding=None)

inflation = economics.get_inflation_rate(countries="United Kingdom", period="yearly")
inflation.index = inflation.index.astype(str)

money = economics.get_millennium_of_macroeconomic_data(series="Broad Money")
money.index = money.index.astype(str)
money_growth = money["Broad Money"].pct_change()

# where it stands: inflation to the latest complete year
inflation = inflation.loc["1965":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="brb-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation and broad money growth in the United Kingdom, yearly from 1965 to 1980, and inflation from 1965 to 2025" code=code_inflation mcp="What was the yearly consumer price inflation of the United Kingdom in each year from 1965 to 2025, and in which year of the 1970s was it highest?" %}

**In 1975 consumer prices rose by 24%, the highest rate of the postwar years.**

The oil shock is often given as the reason for that, and it did add a great deal. But inflation was already near a tenth in 1973, before the price of oil moved, and West Germany, which faced the same oil bill, never had inflation above about 7% in those years. My reading is that the money and credit of 1972 and 1973 did most of the work, with oil and a wage round linked to prices on top. The data shows the order of events, and it cannot prove the cause.

The government changed course in the winter of 1973. On 17 December Barber announced cuts of about £1,200 million to public spending for the following year, brought back limits on hire purchase and gave the Bank a new way to penalise banks whose deposits grew too fast.[^dec] It came too late to stop the prices already on their way. A miners' strike put industry on a three-day week that winter, and Heath lost the election of February 1974. British inflation did not fall back to single figures until 1978. In 2025 it was 3.4%.

## Then and Now: Lawson Cut Taxes Into a Boom Again

Sixteen years later another Conservative chancellor did something similar. On 15 March 1988 Nigel Lawson cut the basic rate of income tax to 25p in the pound and abolished every higher rate above 40%.[^lawson] The economy was already growing by more than 5% a year, credit had been freed from controls in the years before, and the same budget told unmarried couples that the tax relief each of them could claim on a mortgage would end that August, which set off a rush to buy. House prices after inflation, counted from each budget:

{% capture code_lawson %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1968-01-01", end_date="1994-12-31", rounding=None)

houses = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)["United Kingdom"]
houses.index = houses.index.astype(str)


def from_quarter(start, length=21):
    """House prices after inflation by quarters from the budget, the budget quarter at 100."""
    i = list(houses.index).index(start)
    part = houses.iloc[i : i + length]
    return pd.Series((part / part.iloc[0] * 100).values, index=range(length))


budgets = pd.DataFrame({"1972": from_quarter("1972Q1"), "1988": from_quarter("1988Q1")})

inflation = economics.get_inflation_rate(countries="United Kingdom", period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1984":"1994"]
```
{% endcapture %}
{% include ft-chart.html id="brb-lawson" src="/assets/data/article-charts.json" label="UK house prices after inflation by quarters from the budgets of March 1972 and March 1988, budget quarter = 100, and consumer price inflation from 1984 to 1994" code=code_lawson mcp="What were UK house prices adjusted for inflation in each quarter from 1972 to 1977 and from 1988 to 1993 according to the OECD, and what was UK consumer price inflation in each year from 1984 to 1994?" %}

**Six quarters after Lawson's budget, house prices after inflation were about a quarter higher, against half higher after Barber's.**

Both booms had the same shape, a rise of a year and a half and then a slow fall that took it all back within five years. Inflation climbed to about 8% in 1990, and Britain went into the recession of the early 1990s with many homeowners owing more than their homes were worth. The second boom was smaller, and one reason is that interest rates went up within months of the budget, from about 7.5% in the spring of 1988 to about 15% by the autumn of 1989. In 1972 the government had kept them down. Both times the warning was in the same two places years before prices took off: broad money and credit growing far faster than the economy, and house prices rising far faster than incomes. Those are the series I would watch when a government cuts taxes into a recovery.

[^jobs]: [House of Commons, Unemployment, Hansard, 24 January 1972](https://api.parliament.uk/historic-hansard/commons/1972/jan/24/unemployment){:target="_blank"}
[^budget]: [House of Commons, Budget statement of 21 March 1972: the economic outlook and personal direct taxation, Hansard](https://api.parliament.uk/historic-hansard/commons/1972/mar/21/the-economic-outlook){:target="_blank"}
[^nn]: [Edward Nelson and Kalin Nikolov, UK inflation in the 1970s and 1980s: the role of output gap mismeasurement, Bank of England Working Paper 148, 2001](https://www.bankofengland.co.uk/working-paper/2001/uk-inflation-in-the-1970s-and-1980s-the-role-of-output-gap-mismeasurement){:target="_blank"}
[^float]: [House of Commons, £ Sterling, Hansard, 23 June 1972](https://api.parliament.uk/historic-hansard/commons/1972/jun/23/lb-sterling){:target="_blank"}
[^dec]: [House of Commons, Public expenditure, Hansard, 17 December 1973](https://api.parliament.uk/historic-hansard/commons/1973/dec/17/public-expenditure){:target="_blank"}
[^lawson]: [House of Commons, Budget statement of 15 March 1988: income tax, Hansard](https://api.parliament.uk/historic-hansard/commons/1988/mar/15/income-tax){:target="_blank"}

### Data and method

**Source:** broad money and credit come from the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly to 2016. The unemployment rate, the budget balance against GDP, real GDP and consumer price inflation come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly to 2025. House prices are the OECD's analytical house price indicators, quarterly from 1968. The budget measures, the float of the pound and the spending cuts of December 1973 are from Hansard.

**How the series is built:** broad money is the money households and companies hold, mostly deposits, and credit is what banks lend to them, both in pounds at the end of each year. The unemployment rate is the share of the labour force out of work, which is a different measure from the count of registered unemployed quoted in the Commons. The budget balance is revenue minus spending of the government against GDP. House prices after inflation are the OECD's index divided by the price index of consumer spending, as the OECD does.

**What I did to it:** growth rates are the change from one year to the next. House prices are set to 100 in the fourth quarter of 1971, the last before the budget. For Then and Now I set them to 100 in the quarter of each budget, the first quarter of 1972 and of 1988, and counted 20 quarters from there. The average growth of broad money in the 1960s is the mean of 1963 to 1970, about 9% a year.

**Limits:** every series but house prices is yearly, so the months between the budget and the float, and between the oil shock and the election, blur together. Money and credit include inflation, so part of their growth in 1973 is rising prices. The order of events is clear in the data, and how much of the inflation came from money, from oil and from wages is a matter of reading, not something these series can settle.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all three datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Edward Nelson and Kalin Nikolov, "[UK inflation in the 1970s and 1980s: the role of output gap mismeasurement](https://www.bankofengland.co.uk/working-paper/2001/uk-inflation-in-the-1970s-and-1980s-the-role-of-output-gap-mismeasurement){:target="_blank"}" (Bank of England Working Paper 148, 2001), on how badly officials misjudged the economy's spare capacity. The Bank of England, "[The secondary banking crisis and the Bank of England's support operations](https://www.bankofengland.co.uk/quarterly-bulletin/1978/q2/the-secondary-banking-crisis-and-the-bank-of-englands-support-operations){:target="_blank"}" (Quarterly Bulletin, 1978), on where much of the credit of 1972 went. What followed for the pound is in [the 1976 IMF crisis](/articles/imf-crisis-1976).

{% include ft-charts-script.html %}
