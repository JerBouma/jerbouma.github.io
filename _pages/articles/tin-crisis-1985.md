---
title: "The 1985 Tin Crisis: A Supported Price Falls 57%"
date: 2029-01-09 15:00:00 +0100
last_modified_at: 2029-01-09
permalink: /articles/tin-crisis-1985
excerpt: "Tin averaged $12,391 a tonne in October 1985, the month the International Tin Council ran out of money, and $5,378 in June 1986. The tin crisis of 1985 took 56.6% off the price in eight months and closed the London tin market until June 1989."
description: "The tin crisis of 1985 in data: the International Tin Council ran out of money on 24 October 1985, tin fell 56.6% in eight months and London stopped trading it until 1989."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For three years 22 governments held the price of a metal where they wanted it, with borrowed money. When the money ran out, the price found its own level within eight months."
key_points:
  - "Tin averaged $12,391 a tonne in October 1985 and $5,378 in June 1986, a fall of 56.6% in the eight months after the International Tin Council stopped buying."
  - "Corrected for consumer prices, tin stood 18.8% above its average of the 1960s in October 1985, while copper was 60.5% below its own and aluminium 46.0%."
  - "The Council held more than 100,000 tonnes with commitments of over £800 million, its creditors settled for £182.5 million in March 1990, and the monthly price only passed that of October 1985 in February 2007."
cover:
  image: /assets/images/articles/tin-crisis-1985/cover.jpg
  alt: "A sepia photograph of an open tin mine in Malaya around 1910, with wooden towers, a raised track with ore wagons, sluices and a stream of muddy water in the foreground."
  credit: "Tin mine at Tronoh near Ipoh, Malaysia, around 1910, photo by C.J. Kleingrothe, Leiden University Library, KITLV 79980, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:KITLV_-_79980_-_Kleingrothe,_C.J._-_Medan_-_Tin_mine_at_Tronoh_in_Ipoh,_Malaysia_-_circa_1910.tif"
  position: "50% 45%"
  creator: "C.J. Kleingrothe"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 October 1985 the International Tin Council announced that it could not pay its debts to banks and metal brokers. Tin averaged $12,391 a tonne that month, which was also its average over the three years before. Eight months later, in June 1986, the average was $5,378.

How could a price that 22 governments stood behind lose 56.6% in eight months? The tin crisis of 1985 was the end of a buffer stock, a fund that buys a commodity when its price falls to an agreed floor and sells when it reaches a ceiling. The Council had held tin above what the market would pay for three years, and it did so with far more borrowed money than money of its own. The high price brought in new mines outside the agreement, the stock kept growing, and the price fell to where it would have been without the buyer once the credit stopped. It matters beyond tin because every price that is defended with a balance sheet, whether a commodity floor or a currency peg, ends the same way if the balance sheet runs out first. I use the monthly prices of the World Bank's Pink Sheet from January 1960 to December 2023, the daily exchange rates of the Bank for International Settlements for 1980 to 1987, and the statements made in the British parliament at the time.

## Tin Fell 56.6% in Eight Months

The International Tin Agreement dated from the 1950s, and by 1985 it was in its sixth version. Producing countries such as Malaysia, Indonesia and Thailand sat in the Council next to consuming countries, and a buffer stock manager traded on their behalf on the London Metal Exchange. On 24 October 1985 the Council [announced](https://api.parliament.uk/historic-hansard/lords/1985/nov/25/tin-trading){:target="_blank"} that the manager no longer had the resources to support the price, and the exchange suspended tin the same day. The monthly averages show what the support had done and what its end did:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

# the average price of each month in US dollars per tonne
tin = economics.get_commodity_prices(commodity=["Tin"])
data = tin.loc["1975-01":"1990-12"]

# the same prices in dollars of December 2023
real_tin = economics.get_commodity_prices(commodity=["Tin"], deflate_with="United States")
real_data = real_tin.loc["1960-01":"2023-12"]

fall_to_june_1986 = tin.loc["1986-06", "Tin"] / tin.loc["1985-10", "Tin"] - 1
three_years_before = tin.loc["1982-11":"1985-10", "Tin"].agg(["mean", "min", "max"])
later = tin.loc["1985-11":, "Tin"]
first_month_above = later[later > tin.loc["1985-10", "Tin"]].index[0]
```
{% endcapture %}
{% include ft-chart.html id="tin-price" src="/assets/data/article-charts.json" label="Average tin price of each month in US dollars per tonne, January 1975 to December 1990, and in dollars of December 2023 from January 1960 to December 2023" code=code_price mcp="What was the monthly tin price in US dollars per tonne from January 1975 to December 1990 according to the World Bank Pink Sheet, and what was it from January 1960 to December 2023 in real terms, deflated with United States consumer prices?" %}

**Tin averaged $12,391 a tonne in October 1985 and $5,378 in June 1986, a fall of 56.6% in eight months.** It came in two steps. November 1985 was 20.1% below October. Then the talks between the Council and its creditors [broke down](https://api.parliament.uk/historic-hansard/commons/1986/mar/07/international-tin-council){:target="_blank"} on 7 March 1986, and April averaged 22.3% less than March.

The three years before the fall are the odd part of the chart. From November 1982 to October 1985 the monthly average stayed between $10,946 and $13,793, and the mean of those 36 months was $12,391, the same as the last of them. A metal price does not sit that flat by itself. Tin had gone from an average of $3,740 in 1972 to $16,775 in 1980, about 4.5 times as much, and the Council spent the first half of the 1980s trying to keep most of that rise.

## Tin Stayed 19% Above Its 1960s Level While Copper Lost 60%

Whether a price is too high cannot be read from the price itself, so tin needs a comparison. Copper and aluminium are metals with the same customers in industry, and neither had a buffer stock or export quotas in these years. All three corrected for US consumer prices, with their own average of the 1960s at 100:

{% capture code_metals %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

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

**In October 1985 tin stood at 118.8 with the 1960s at 100, while copper stood at 39.5 and aluminium at 54.0.** The recession of the early 1980s took copper and aluminium far below what they had bought twenty years earlier. Over the months from January 1982 to October 1985 tin averaged 128.9, copper 45.0 and aluminium 70.8. Tin was the one metal of the three that a mine could sell for more, in real terms, than in the 1960s.

A price like that draws in new supply, and the agreement only bound its members. Miners outside it were free to sell as much as they could dig at the price the Council paid for. A [report by UNCTAD](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"} gives the mine production. Brazil, which was not a member, went from 6,900 tonnes in 1980 to 40,400 tonnes in 1990 and was the largest producer in the world by 1987. Malaysia, the largest in 1980 with 61,400 tonnes, produced 28,500 tonnes in 1990. The members paid for the stock and the newcomers got the price. The British minister who answered for the affair in the House of Lords put it in one sentence: the crisis had arisen through the over-production of tin over the years.

Once the support was gone, tin joined the others within months. It stood at 51.2 in June 1986, and over 1986 to 1990 it averaged 60.4 against 57.9 for copper.

## The Tin Was Worth 13% Less in Pounds Before the Collapse

The stock itself was large. When the market collapsed the Council held more than 100,000 tonnes in metal and in contracts for future delivery, according to UNCTAD, which is more than half of what the world's mines produced in a year in the late 1980s. Its members had [paid in](https://api.parliament.uk/historic-hansard/lords/1985/nov/12/international-tin-council-funding){:target="_blank"} the equivalent of 19,666 tonnes at £7,084 a tonne, about £139 million. The rest was bought on credit from banks and on forward contracts with brokers, and the minister for trade put the gross commitments at more than £800 million.

Those commitments were counted in pounds, because the London Metal Exchange priced tin in pounds, and 1985 was a bad year to owe pounds. The same tonne of tin in three currencies:

{% capture code_currencies %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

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

**Between March and October 1985 the tin price rose 10.5% in dollars and 5.4% in ringgit, and fell 13.1% in pounds.** The whole difference is the exchange rate. A dollar bought 0.895 pounds in March 1985 and 0.703 in October, 21.4% less. For a miner in Malaysia, paid in ringgit, the support was working. In pounds the price went from about £10,030 a tonne to £8,712 while the Council was still buying.

I read this as the reason the money ran out when it did. Tin bought on credit is its own collateral, and a lender who sees the collateral lose 13% in seven months asks for cash or stops lending. This is my reading of the three lines. The data shows the prices, and the Council's accounts were never published in a form that settles it. At the price of October 1985 its 100,000 tonnes came to about £871 million, close to the commitments the minister named, so there was no margin left for a further fall.

The further fall came after the suspension. By June 1986 tin averaged about £3,568 a tonne, 59.0% less than in October. Banks that had lent against tin were left holding 45,000 tonnes of it, by the count of a member of parliament in the debate of 7 March 1986. The member governments argued for years over who owed what. The United Kingdom, with a share of 4%, had offered £50 million towards a rescue that the others did not join, and the creditors went to court. On 16 January 1990 the trade secretary [reported](https://api.parliament.uk/historic-hansard/written_answers/1990/jan/16/international-tin-council){:target="_blank"} a settlement of £182.5 million, payable on 30 March 1990. Tin had come back to the London Metal Exchange in June 1989, after more than three and a half years.

The price did not come back with it. The best month of the five years after the collapse was April 1989 with $10,196, and December 1990 averaged $5,615. The monthly average only passed that of October 1985 in February 2007, more than 21 years later.

## Then and Now: Coffee Lost Its Quotas in 1989 and Fell 45%

Tin was not the last commodity agreement to give way. The International Coffee Agreement supported the price with export quotas for its producing members instead of a stock. Its members could not agree on a new agreement, and the council [suspended them](https://api.parliament.uk/historic-hansard/written_answers/1989/jul/28/international-coffee-agreement){:target="_blank"} with effect from 4 July 1989. Both prices, counted in months from the last month of support:

{% capture code_coffee %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2023-12-31")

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

**Arabica coffee averaged $2.76 a kilogram in June 1989 and $1.51 in October 1989, a fall of 45.3% in four months.** The low came in August 1992 at $1.17, which is 57.6% below June 1989 and almost the same loss as tin's 56.6%. Four years after the end of support, coffee stood at 50.0 and tin at 63.9 with the last supported month at 100.

The two agreements used different tools and ended alike. In both, the price had been held above what buyers and the producers outside the scheme would settle on, and the fall went about as far as the support had lifted it. It is the pattern of the oil price [when OPEC decided not to cut output in 2014](/articles/oil-price-crash-2014). Tin differs from the other two in one respect. The coffee producers and OPEC stopped limiting their sales, which cost them income. The Tin Council had borrowed, so its end also left banks and brokers with losses and a court case for the member states.

For a professional there are three things to watch in a supported price. The first is the price against its peers. Tin above its level of the 1960s while copper had lost more than half was visible for years before October 1985. The second is supply from outside the scheme, because those producers get the price without carrying the cost, and Brazil's output was in the statistics all along. The third is the currency in which the supporter owes money. The 13.1% that tin lost in pounds between March and October 1985 never showed in the dollar price.


### Data and method

**Source:** monthly prices of tin, copper, aluminium and coffee are from the World Bank's [Commodity Price Data](https://www.worldbank.org/en/research/commodity-markets){:target="_blank"} (the Pink Sheet), January 1960 to December 2023. The exchange rates of the pound and the Malaysian ringgit against the US dollar are the daily bilateral rates of the Bank for International Settlements, 1980 to 1987. The events, the member contributions, the commitments and the settlement are from statements in the British parliament between November 1985 and January 1990, recorded in Hansard. The size of the stock and the mine production by country are from UNCTAD's report on the tin market of 1995.

**How the series is built:** the Pink Sheet gives the average price of each month in US dollars per tonne for the metals and per kilogram for coffee. The tin price is the London Metal Exchange price, and for the months without trading there, from November 1985 to May 1989, it comes from other markets.

**What I did to it:** the real prices are the monthly prices corrected with US consumer prices. For the comparison of metals I set each to 100 at its own average of 1960 to 1969. The tin price in pounds and in ringgit is the dollar price times the average of the daily exchange rates of that month. For tin and coffee I counted the months from October 1985 and June 1989 and set those months to 100. The value of the stock is 100,000 tonnes times the price in pounds of October 1985.

**Limits:** monthly averages hide the day of the suspension, and the price in pounds is calculated and is not the price quoted in London. The Council's own accounts are not in any of these sources, so the tonnage is UNCTAD's round figure and the commitments are those the minister named, gross of the tin held against them. The 45,000 tonnes held by banks is a figure from an opposition member in the debate and not from the Council. That the pound's rise set the date of the collapse is my reading, and the data only shows that the two happened together.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Pink Sheet and the exchange rates directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Prest, "[The Collapse of the International Tin Agreement](https://www.ids.ac.uk/publications/the-collapse-of-the-international-tin-agreement){:target="_blank"}" (IDS Bulletin 17(4), 1986), written within a year of the events. UNCTAD secretariat, "[Market Situation and Outlook for Tin, 1994](https://unctad.org/system/files/official-document/pocomd54.en.pdf){:target="_blank"}" (UNCTAD/COM/54, 7 June 1995), for the stock, the mine production by country and the years after the collapse. Takamasa Akiyama and Panayotis Varangis, "[The Impact of the International Coffee Agreement on Producing Countries](https://documents.worldbank.org/en/publication/documents-reports/documentdetail/148721468765603318){:target="_blank"}" (World Bank Economic Review 4(2), 1990), on what the coffee quotas did to prices and export income.

{% include ft-charts-script.html %}
