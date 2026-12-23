---
title: "The 1985 Tin Crisis: A Supported Price Falls 57%"
date: 2033-06-14 15:00:00 +0200
last_modified_at: 2031-01-28
permalink: /articles/tin-crisis-1985
excerpt: "In 1985 a council of 22 governments ran out of money defending the price of tin, and the London tin market stayed shut for more than three years."
description: "The tin crisis of 1985 in data: the International Tin Council ran out of money on 24 October 1985, tin fell 56.6% in eight months and London stopped trading it until 1989."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For three years a group of governments kept the price of tin where they wanted it, and they did it largely with borrowed money. In the autumn of 1985 the money ran out."
cover:
  image: /assets/images/articles/tin-crisis-1985/cover.jpg
  alt: "A sepia photograph of an open tin mine in Malaya around 1910, with wooden towers, a raised track with ore wagons, sluices and a stream of muddy water in the foreground."
  credit: "Tin mine at Tronoh near Ipoh, Malaysia, around 1910, photo by C.J. Kleingrothe, Leiden University Library, KITLV 79980, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:KITLV_-_79980_-_Kleingrothe,_C.J._-_Medan_-_Tin_mine_at_Tronoh_in_Ipoh,_Malaysia_-_circa_1910.tif"
  position: "50% 45%"
  creator: "C.J. Kleingrothe"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1985 much of the world's tin was traded in London, and its price was held up by a body of 22 governments. The International Tin Council had a manager for its stock of tin, who bought on the London Metal Exchange whenever the price fell towards an agreed floor, and for three years he had kept it close to the same level. On 24 October 1985 the Council announced that he no longer had the resources to support the price, and tin trading in London stopped the same day.[^announce] This is the story of how the Council got there, why the money ran out when it did, and who was left with the bill.

## Governments Agreed to Hold the Price of Tin

The International Tin Agreement was nearly thirty years old by then, and in 1985 it was in its sixth version. Producing countries such as Malaysia, Indonesia and Thailand sat in the Council next to the countries that bought their tin, the United Kingdom among them. The idea is called a buffer stock: a fund that buys a commodity when its price falls to a floor and sells it when the price reaches a ceiling, so that miners and their customers can count on a steadier price. Tin had become about four and a half times as expensive in the eight years to 1980, and in the first half of the 1980s the Council tried to keep most of that rise. The monthly price, before and after the day the support ended:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the average price of each month in US dollars per tonne
tin = economics.get_commodity_prices(commodity=["Tin"])
data = tin.loc["1975-01":"1990-12"]

# the same prices in dollars of December 2025
real_tin = economics.get_commodity_prices(commodity=["Tin"], deflate_with="United States")
real_data = real_tin.loc["1960-01":"2025-12"]

fall_to_june_1986 = tin.loc["1986-06", "Tin"] / tin.loc["1985-10", "Tin"] - 1
three_years_before = tin.loc["1982-11":"1985-10", "Tin"].agg(["mean", "min", "max"])
later = tin.loc["1985-11":, "Tin"]
first_month_above = later[later > tin.loc["1985-10", "Tin"]].index[0]
real_december_2025_vs_october_1985 = real_tin.loc["2025-12", "Tin"] / real_tin.loc["1985-10", "Tin"] - 1
```
{% endcapture %}
{% include ft-chart.html id="tin-price" src="/assets/data/article-charts.json" label="Average tin price of each month in US dollars per tonne, January 1975 to December 1990, and in dollars of December 2025 from January 1960 to December 2025" code=code_price mcp="What was the monthly tin price in US dollars per tonne from January 1975 to December 1990 according to the World Bank Pink Sheet, and what was it from January 1960 to December 2025 in real terms, deflated with United States consumer prices?" %}

**For three years the price barely moved, and within eight months of the announcement it had lost more than half.**

A metal price does not stay that flat by itself, so the odd part of the story is the years before the fall. The fall came in two steps. The first followed the suspension in October. The second came in March 1986, when the Minister for Trade, Alan Clark, told the House of Commons that the talks between the Council and the banks and brokers it owed money to had broken down without an agreement.[^talks]

## Copper Fell While Tin Did Not

Whether a price is too high can't be read from the price itself, so tin needs something to be compared with. Copper and aluminium are sold to the same kind of industrial customers, and neither had a buffer stock or export quotas in these years. The recession of the early 1980s, when high interest rates in America and Europe held back the factories that buy metals, hit both of them hard. All three corrected for US consumer prices, each set against its own average of the 1960s:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# monthly prices corrected for US consumer prices
metals = ["Tin", "Copper", "Aluminum"]
real = economics.get_commodity_prices(commodity=metals, deflate_with="United States")

# each metal against its own average of 1960 to 1969
index = real / real.loc["1960-01":"1969-12"].mean() * 100
data = index.loc["1970-01":"1990-12"]

october_1985 = index.loc["1985-10"]
supported_years = index.loc["1982-01":"1985-10"].mean()
after = index.loc["1986-01":"1990-12"].mean()
```
{% endcapture %}
{% include ft-chart.html id="tin-metals" src="/assets/data/article-charts.json" label="Monthly prices of tin, copper and aluminium corrected for US consumer prices, January 1970 to December 1990, with the average of 1960 to 1969 at 100" code=code_metals mcp="What were the monthly prices of tin, copper and aluminum from January 1970 to December 1990 according to the World Bank Pink Sheet in real terms, deflated with United States consumer prices and indexed to 100 at their average of 1960 to 1969?" %}

**When the support ended, tin was the only one of the three metals that a mine could still sell for more, after inflation, than in the 1960s.**

In October 1985 tin stood about a fifth above its level of the 1960s, while copper was worth less than half of its own. Once the support was gone tin joined the other two within months, and over the second half of the 1980s it was worth about as little as copper, measured the same way.

## Brazil Dug While the Members Paid

A price like that draws in new supply, and the agreement only bound its members. Miners in other countries were free to sell as much as they could dig at the price the Council was holding up. Brazil, which was not a member, went from a small producer at the start of the 1980s to the largest tin producer in the world by 1987, and by 1990 it mined about six times as much as in 1980. Over the same decade Malaysia, the largest producer in 1980, more than halved its output.[^unctad]

The members paid for the stock, and the newcomers got the price. Lord Brabazon of Tara, who answered for the government in the House of Lords a few weeks after the collapse, put the cause in a single sentence: "The crisis has arisen through the over-production of tin over the years."[^funding]

## The Council Bought With Borrowed Money

By the time it stopped, the Council held more than 100,000 tonnes of tin in metal and in contracts for future delivery, according to UNCTAD, more than half of what all the world's mines produced in a year in the late 1980s. The members had put in money of their own worth about £139 million.[^funding] Everything beyond that was bought on credit from banks and on forward contracts with metal brokers, and the minister put the Council's gross commitments at more than £800 million.

Those debts were in pounds, because the London Metal Exchange priced tin in pounds, and 1985 was a bad year to owe pounds. The dollar had peaked in February, and in September the largest economies agreed at the Plaza Hotel in New York to push it lower. The same tonne of tin in three currencies:

{% capture code_currencies %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

tin = economics.get_commodity_prices(commodity=["Tin"])["Tin"]
tin.index = tin.index.astype(str)

# daily pounds and ringgit per US dollar, averaged per month
rates = economics.get_exchange_rates(period="daily")[["United Kingdom", "Malaysia"]]
monthly_rates = rates.groupby(rates.index.astype(str).str[:7]).mean()

prices = pd.DataFrame(
    {
        "Dollars": tin,
        "Pounds": tin * monthly_rates["United Kingdom"],
        "Ringgit": tin * monthly_rates["Malaysia"],
    }
).loc["1980-01":"1987-12"]

# each against its own average of 1984
index = prices / prices.loc["1984-01":"1984-12"].mean() * 100
data = index.loc["1984-01":"1986-12"]

march_to_october_1985 = prices.loc["1985-10"] / prices.loc["1985-03"] - 1
value_of_100000_tonnes = 100000 * prices.loc["1985-10", "Pounds"]
```
{% endcapture %}
{% include ft-chart.html id="tin-currencies" src="/assets/data/article-charts.json" label="Monthly tin price in US dollars, pounds and Malaysian ringgit, January 1984 to December 1986, with the average of 1984 at 100, and the price in pounds per tonne from January 1980 to December 1987" code=code_currencies mcp="What was the monthly tin price in US dollars per tonne from January 1984 to December 1986 according to the World Bank Pink Sheet, and what were the monthly average exchange rates of the pound and the Malaysian ringgit against the US dollar over the same months according to the BIS?" %}

**While the Council was still buying, the tin it held lost value in the currency it owed.**

Between March and October 1985 tin rose about a tenth in dollars and fell by about an eighth in pounds, and the whole difference is the exchange rate. For a miner in Malaysia, paid in ringgit, the support seemed to work, but the Council's debts were in pounds. When tin is bought on credit, the tin itself is the lender's collateral, and a lender who sees it lose an eighth of its value in seven months asks for cash or stops lending. I read this as the reason the money ran out in October and not a year later. The data only shows the prices, though, and the Council's accounts were never published in a form that settles it. At the price of October its stock was worth about as much as the commitments the minister named, so there was no room left for any further fall.

## Banks and Brokers Were Left Holding the Tin

The further fall came anyway. By June 1986 the tin price in pounds was less than half of what it had been in October. In the Commons debate of March 1986 an opposition member, Alan Williams, described sixteen banks beginning to sell 45,000 tonnes of tin on to the market, and thirteen brokers at risk of large losses.[^talks] The member governments argued for years over who owed what. The United Kingdom, bound by the agreement to pay 4% of the costs, had put £50 million on the table for a rescue that the others did not join, and the creditors went to court.

Tin came back to the London Metal Exchange in June 1989, after more than three and a half years without trading. Early in 1990 the Secretary of State for Trade and Industry, Nicholas Ridley, reported a settlement of £182.5 million, payable at the end of March.[^settle] That was well under a quarter of the commitments the Council had left behind, and the British share of it was at most about £32 million.

## Then and Now: Coffee Quotas Ended the Same Way

Tin was not the last commodity agreement to give way. The International Coffee Agreement held the price up with export quotas for its producing members, which limited what each country could sell. When its members could not agree on a new agreement, the coffee council suspended the quotas from 4 July 1989.[^coffee] Both prices, counted in months from the last month of support:

{% capture code_coffee %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

prices = economics.get_commodity_prices(commodity=["Tin", "Coffee Arabica", "Coffee Robusta"])
prices.index = prices.index.astype(str)


def around(series: pd.Series, month: str) -> pd.Series:
    """The series from 12 months before a month to 48 months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - 12 : position + 49]
    return (window / series.loc[month] * 100).set_axis(range(-12, 49))


data = pd.DataFrame(
    {"Tin": around(prices["Tin"], "1985-10"), "Coffee": around(prices["Coffee Arabica"], "1989-06")}
)

coffee = prices.loc["1985-01":"1993-12", ["Coffee Arabica", "Coffee Robusta"]]
arabica = coffee["Coffee Arabica"]
fall_to_october_1989 = arabica.loc["1989-10"] / arabica.loc["1989-06"] - 1
low = arabica.loc["1989-06":].idxmin(), arabica.loc["1989-06":].min()
```
{% endcapture %}
{% include ft-chart.html id="tin-coffee" src="/assets/data/article-charts.json" label="Monthly prices of tin from October 1984 to October 1989 and of arabica coffee from June 1988 to June 1993, by months from October 1985 and June 1989, with that month at 100, and the prices of arabica and robusta coffee from January 1985 to December 1993" code=code_coffee mcp="What were the monthly prices of arabica and robusta coffee in US dollars per kilogram from January 1985 to December 1993 according to the World Bank Pink Sheet, and the monthly tin price from October 1984 to October 1989?" %}

**Coffee lost almost half its price within four months of the end of its quotas.**

The two agreements used different tools and ended alike. In both, the price had been held above what buyers and producers outside the scheme would settle on, and at its low in 1992 arabica coffee had fallen about as far as tin did after 1985. It is the same pattern as the oil price [when OPEC decided not to cut output in 2014](/articles/oil-price-crash-2014). When the coffee producers and OPEC stopped holding back their sales, it cost them income. Tin was different because the Council had borrowed, so its end also left banks and brokers with losses and the member states with a court case.

The tin price itself took decades to get back. In December 2025 tin averaged about $41,000 a tonne. Corrected for US consumer prices that is about a tenth more than in October 1985, the last month the Council paid for, so by then the market had reached the Council's price on its own. It first got there in late 2010, twenty-five years later.

For anyone who has to judge a supported price, the history of tin points at three things to watch: the price against metals that have no support, the supply of producers outside the scheme, and the currency in which the supporter owes its money. In 1985 all three were in the statistics well before October.

[^announce]: [Hansard, House of Lords, Tin Trading, 25 November 1985](https://api.parliament.uk/historic-hansard/lords/1985/nov/25/tin-trading){:target="_blank"}
[^talks]: [Hansard, House of Commons, International Tin Council, 7 March 1986](https://api.parliament.uk/historic-hansard/commons/1986/mar/07/international-tin-council){:target="_blank"}
[^unctad]: [UNCTAD, Market Situation and Outlook for Tin, 1994 (1995)](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"}
[^funding]: [Hansard, House of Lords, International Tin Council: Funding, 12 November 1985](https://api.parliament.uk/historic-hansard/lords/1985/nov/12/international-tin-council-funding){:target="_blank"}
[^settle]: [Hansard, written answer, International Tin Council, 16 January 1990](https://api.parliament.uk/historic-hansard/written_answers/1990/jan/16/international-tin-council){:target="_blank"}
[^coffee]: [Hansard, written answer, International Coffee Agreement, 28 July 1989](https://api.parliament.uk/historic-hansard/written_answers/1989/jul/28/international-coffee-agreement){:target="_blank"}

### Data and method

**Source:** monthly prices of tin, copper, aluminium and coffee are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2025. The exchange rates of the pound and the Malaysian ringgit against the US dollar are the daily bilateral rates of the Bank for International Settlements, 1980 to 1987. The events, the member contributions, the commitments and the settlement are from statements in the British parliament between November 1985 and January 1990, recorded in Hansard. The size of the stock and the mine production by country are from UNCTAD's report on the tin market of 1995.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per tonne for the metals and per kilogram for coffee. The tin price is the London Metal Exchange price, and for the months without trading there, from November 1985 to May 1989, it comes from other markets.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices, in dollars of December 2025. For the comparison of metals I set each to 100 at its own average of 1960 to 1969. The tin price in pounds and in ringgit is the dollar price times the average of the daily exchange rates of that month. For tin and coffee I counted the months from October 1985 and June 1989 and set those months to 100. The value of the stock is 100,000 tonnes times the price in pounds of October 1985.

**Limits:** monthly averages hide the day of the suspension, and the price in pounds is calculated and is not the price quoted in London. The Council's own accounts are not in any of these sources, so the tonnage is UNCTAD's round figure and the commitments are those the minister named, gross of the tin held against them. The 45,000 tonnes held by banks is a figure from an opposition member in the debate and not from the Council. That the pound's rise set the date of the collapse is my reading, and the data only shows that the two happened together.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the exchange rates directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Prest, "[The Collapse of the International Tin Agreement](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}" (IDS Bulletin 17(4), 1986), written within a year of the events. UNCTAD secretariat, "[Market Situation and Outlook for Tin, 1994](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"}" (UNCTAD/COM/54, 7 June 1995), for the stock, the mine production by country and the years after the collapse. Takamasa Akiyama and Panayotis Varangis, "[The Impact of the International Coffee Agreement on Producing Countries](https://documents.worldbank.org/en/publication/documents-reports/documentdetail/148721468765603318){:target="_blank"}" (World Bank Economic Review 4(2), 1990), on what the coffee quotas did to prices and export income.

{% include ft-charts-script.html %}
