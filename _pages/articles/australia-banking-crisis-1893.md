---
title: "Australia's 1893 Banking Crisis: When Half the Banks Shut"
seo_title: "Australian Banking Crisis 1893: How Melbourne's Land Boom Ended"
date: 2034-08-15 15:00:00 +0200
last_modified_at: 2034-08-15
permalink: /articles/australia-banking-crisis-1893
excerpt: "In the first five months of 1893, 13 of Australia's 23 trading banks closed their doors after Melbourne's land boom ended, and output per person fell by a fifth."
description: "The Australian banking crisis of 1893: Melbourne's land boom ended, 13 of 23 trading banks closed, house prices halved and output per person fell by a fifth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the 1880s Melbourne grew rich on British money and rising land prices. When both stopped, the banks that had lent against the land found out how little of it they could get back."
cover:
  image: /assets/images/articles/australia-banking-crisis-1893/cover.jpg
  alt: "A sepia photograph of Collins Street in Melbourne, with an ornate four-storey building on the left, a horse-drawn cab at the kerb, a man sweeping the road and a cable tram passing domed buildings on the right."
  credit: "Collins Street, near the corner of Spring Street, between 1880 and 1900, possibly by Charles Cheney Simpson, State Library of Victoria, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Collins_Street,_near_the_corner_of_Spring_Street.jpg"
  position: "50% 55%"
  creator: "Charles Cheney Simpson (attributed)"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1893 the Federal Bank of Australia went into liquidation in Melbourne. In April the Commercial Bank of Australia stopped paying out its deposits, and by the end of May thirteen trading banks had closed their doors, more than half of the banks that issued their own notes. Between them they held around half of all the deposits of Australia's trading banks.[^rba] For Melbourne it was the worst bank and financial crisis in its history.[^dep]

How did it come to that? The answer is a land boom in and around Melbourne, paid for to a large extent with money borrowed in Britain. When British lending dried up after 1890 the land lost its value, and the banks that had lent against it could no longer pay their depositors. What followed was a depression that lasted most of the decade. I follow it in the Global Macro Database, with house prices, borrowing from abroad and output for Australia from 1870 to 1915, and compare it with the property bust of 1989.

## Land Prices Rose by Half in Six Years

Gold and wool had made the colony of Victoria rich, and in the 1880s its government borrowed to build railways out into the country around Melbourne. Between about 1883 and 1889 the city went through a rapid and uncontrolled boom in land.[^boom] Land companies bought farms on the edge of the city, cut them into building blocks and sold them on credit, and building societies and so-called land banks took in deposits to lend to the buyers. Prices kept rising for as long as new money came in:

{% capture code_land %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1905-12-31")

house_prices = economics.get_house_prices(countries="Australia", gmdb_source=True)["Australia"]
house_prices.index = house_prices.index.astype(str)

# 1889, the peak of the boom = 100
rebased = house_prices / house_prices.loc["1889"] * 100

fall_1889_to_1895 = rebased.loc["1895"] / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="au93-land" src="/assets/data/article-charts.json" label="House prices in Australia, 1870 to 1905, 1889 = 100" code=code_land mcp="According to the Global Macro Database, what was the house price index of Australia in each year from 1870 to 1905, rebased to 1889 = 100?" %}

**House prices in Australia rose by half between 1883 and 1889, and by 1895 they had lost more than half of their value at the peak.**

The national index shows the boom in a milder form than Melbourne lived it, since it also holds the prices of Sydney and the other colonies. The order of events is clear all the same. Prices turned in 1890, and by 1892 they were already about 30% below the peak, before a single large bank had closed. The first to go were the building societies and land banks of Melbourne. In 1891 and 1892 a long list of them suspended, with almost £3 million of deposits at stake, and the deposits of Victoria's building societies halved in two years.[^rba]

## British Money Stopped Coming

The boom ran on money from London. British savers put their money in deposits and shares of Australian banks and land companies, and the colonial governments sold their railway loans there. Year after year Australia spent far more abroad than it earned, and Britain lent it the difference:

{% capture code_capital %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1875-01-01", end_date="1900-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="Australia")["Australia"]
investment = economics.get_investment_to_gdp_ratio(countries="Australia")["Australia"]

capital = pd.DataFrame({"Current account": current_account, "Investment": investment})
capital.index = capital.index.astype(str)
```
{% endcapture %}
{% include ft-chart.html id="au93-capital" src="/assets/data/article-charts.json" label="The current account balance and investment of Australia as a share of GDP, 1875 to 1900" code=code_capital mcp="What were the current account balance of Australia as a share of GDP and its investment as a share of GDP in each year from 1875 to 1900, according to the Global Macro Database?" %}

**In 1885 Australia borrowed about 11% of its GDP from abroad in a single year, and in 1893 it borrowed nothing at all.**

The turn came from the other side of the world. In November 1890 Barings, one of the oldest banks in London, could not pay its debts after lending too much to Argentina, and the [Baring crisis](/articles/baring-crisis-1890) made British credit much harder to come by for borrowers far away.[^rba] The colonial governments found it hard to raise new loans in London, and without that money there was little left to pay for the building. Investment fell from close to 30% of GDP in the late 1880s to about 15% in the years after 1893, which left the builders, brickmakers and timber yards of Melbourne without work.

## Thirteen Banks Closed Their Doors

By early 1893 the trading banks were left with loans that the land companies could no longer repay, against land that nobody wanted to buy, and their depositors began to take their money out. Twelve of the thirteen banks that closed were open again by August, as new companies with the same name, after their shareholders had lost their capital. More than 85% of the deposits were to be paid back in cash, but only over the following years, and the rest was turned into preference shares. Some depositors had to wait until 1918 for the last of their money.[^rba] The Bank of New South Wales, the Bank of Australasia and the Union Bank, which had stayed out of the land trade, kept their doors open and took in the deposits that the others lost.

Output and prices fell for years after the banks closed:

{% capture code_depression %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Australia")["Australia"]
inflation = economics.get_inflation_rate(countries="Australia", period="yearly")["Australia"]
per_person.index = per_person.index.astype(str)
inflation.index = inflation.index.astype(str)

# the price level from yearly inflation, and both series with 1889 = 100
prices = (1 + inflation.loc["1870":]).cumprod()
depression = pd.DataFrame(
    {
        "Real GDP per person": per_person / per_person.loc["1889"] * 100,
        "Consumer prices": prices / prices.loc["1889"] * 100,
    }
)

to_1915 = depression.loc["1880":"1915"]
to_2025 = depression.loc["1880":"2025", ["Real GDP per person"]]
```
{% endcapture %}
{% include ft-chart.html id="au93-depression" src="/assets/data/article-charts.json" label="Real GDP per person and consumer prices in Australia, 1880 to 1915 and 1880 to 2025, 1889 = 100" code=code_depression mcp="What were the real GDP per person and the inflation rate of Australia in each year from 1880 to 2025 according to the Global Macro Database, and how did real GDP per person in 1897, 1907 and 2025 compare with 1889?" %}

**By 1897 the average Australian produced about a fifth less than in 1889, and it took until 1907 to get back to the level of the boom.**

That makes the 1890s a deeper fall than the 1930s, when output per person in Australia fell by about a tenth and no trading bank closed.[^rba] Prices fell as well, by about 14% between 1891 and 1895, which made every debt that was left heavier to carry. By 1893 more than a quarter of trade unionists in Melbourne had no work.[^dep] Then, from 1895, came a drought that lasted until 1902.[^drought] How much of the long slump came from the banks and how much from the drought and the end of the building boom is hard to separate, since the data shows the timing and not the cause.

Over the longer run Australia grew far beyond the boom. In 2025 real GDP per person was about five times its level of 1889.

## Then and Now: The 1989 Property Bust Stayed in the Banks

A century later Australia had another property boom, this time in commercial property, and again the losses ended up with banks. In 1989 high interest rates and a weakening commercial property market showed how bad some of the loans of the late 1980s had been. The two banks owned by the state governments of Victoria and South Australia lost more than three times their capital, and Westpac and ANZ had to write down their property loans as well. In the words of two economists of the Reserve Bank of Australia, the 1990s began with the banks' "worst losses in almost a century".[^gl] Output per person, measured from the peak of each boom:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1880-01-01", end_date="2010-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries="Australia")["Australia"]
per_person.index = per_person.index.astype(str)


def from_peak(peak: int, years: int = 15) -> list:
    """Real GDP per person by years after the peak year, peak year = 100."""
    window = per_person.loc[str(peak) : str(peak + years)]
    return list(window / window.iloc[0] * 100)


then_now = pd.DataFrame({"From 1889": from_peak(1889), "From 1989": from_peak(1989)})
```
{% endcapture %}
{% include ft-chart.html id="au93-then-now" src="/assets/data/article-charts.json" label="Real GDP per person in Australia by years after the peaks of 1889 and 1989, peak year = 100" code=code_then_now mcp="What was the real GDP per person of Australia in each year from 1889 to 1904 and from 1989 to 2004 according to the Global Macro Database, and how did each year compare with 1889 and with 1989?" %}

**After 1989 output per person fell by about 3% and was above its old peak within four years, against a fall of a fifth and eighteen years after 1889.**

The losses of the 1990s were large, but depositors were kept out of them. The state governments guaranteed the deposits of the banks they owned, and the four large banks could carry their losses with their own capital. The closest echo of 1893 was the Pyramid Building Society in Victoria: after runs in 1990 its accounts were frozen, and the state government guaranteed that depositors would get their money back over up to five years.[^gl] My reading is that the difference came from who carried the losses. In 1893 depositors and foreign lenders carried them, in a country without a central bank, and in the 1990s it was mostly the two state governments that owned the worst banks. For the next such bust, the series to watch are the same in both episodes: property prices, and how much of the lending against them is paid for with money borrowed abroad or with deposits that can leave in a hurry.

[^rba]: [Chay Fisher and Christopher Kent, "Two Depressions, One Banking Collapse", Reserve Bank of Australia Research Discussion Paper 1999-06](https://www.rba.gov.au/publications/rdp/1999/1999-06/two-depressions-output-and-banking.html){:target="_blank"}
[^dep]: [Tony Dingle, "Depressions", eMelbourne, the Encyclopedia of Melbourne](https://www.emelbourne.net.au/biogs/EM00460b.htm){:target="_blank"}
[^boom]: [Graeme Davison, "Land Boom", eMelbourne, the Encyclopedia of Melbourne](https://www.emelbourne.net.au/biogs/EM00825b.htm){:target="_blank"}
[^drought]: [Tom Griffiths, "Drought", eMelbourne, the Encyclopedia of Melbourne](https://www.emelbourne.net.au/biogs/EM00489b.htm){:target="_blank"}
[^gl]: [Joanna Gizycki and Philip Lowe, "The Australian Financial System in the 1990s", Reserve Bank of Australia Conference, 2000](https://www.rba.gov.au/publications/confs/2000/gizycki-lowe.html){:target="_blank"}

### Data and method

**Source:** the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025) for Australia: house prices from 1870, the current account balance and investment as shares of GDP, real GDP per person and consumer price inflation, yearly from 1870 to 2025.

**How the series is built:** before 1970 the house price index comes from the long-run index of Jordà, Schularick and Taylor, a historical reconstruction for Australia that leans on Melbourne and Sydney. The figures before 1901 are for the six colonies together, which federated into the Commonwealth of Australia that year. Real GDP per person is output after inflation divided by the population.

**What I did to it:** house prices and real GDP per person are set to 100 in 1889, the last year before both fell. The consumer price level is chained from the yearly inflation rate. For the comparison with 1989, real GDP per person is set to 100 in each peak year and followed for 15 years.

**Limits:** output, prices and trade for the 1880s and 1890s are reconstructions, and yearly estimates differ on whether the largest fall in output came in 1892 or 1893. The national house price index moves much less than land in Melbourne did. The dates and figures for the banks come from the sources, not from the data, and the reasons I give for the depth of the depression are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Chay Fisher and Christopher Kent, "[Two Depressions, One Banking Collapse](https://www.rba.gov.au/publications/rdp/1999/1999-06.html){:target="_blank"}" (Reserve Bank of Australia, 1999), which compares the banks of the 1890s and the 1930s with the data behind both. Joanna Gizycki and Philip Lowe, "[The Australian Financial System in the 1990s](https://www.rba.gov.au/publications/confs/2000/gizycki-lowe.html){:target="_blank"}" (Reserve Bank of Australia, 2000), on the bank losses after 1989.

{% include ft-charts-script.html %}
