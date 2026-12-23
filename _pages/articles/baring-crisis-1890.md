---
title: "Baring Crisis 1890: The Rescue That Kept London Calm"
seo_title: "Baring Crisis 1890: How the Bank of England Rescued Barings"
date: 2030-01-08 15:00:00 +0100
last_modified_at: 2028-09-26
permalink: /articles/baring-crisis-1890
excerpt: "In 1890 Barings could not pay its debts after lending too much to Argentina, and the Bank of England had a week to keep a panic out of London."
description: "The Baring crisis of 1890: Barings owed £21 million after Argentina's boom ended, the Bank of England raised a £17 million guarantee, and UK share prices fell 2.9%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1890 one of the oldest banks in London had lent Argentina more than it could sell on. The Bank of England had to decide, within days, whether to let it fall."
cover:
  image: /assets/images/articles/baring-crisis-1890/cover.jpg
  alt: "A sepia photograph of Buenos Aires seen from the Río de la Plata around 1890, with sailing boats and a small rowing boat on the water and the domes and towers of the city along the horizon."
  credit: "Samuel Boote, Buenos Aires seen from the river, from the album Souvenir de Buenos-Aires (between 1880 and 1900), Bibliothèque nationale de France, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Souvenir_de_Buenos-Aires_-_Photogr._de_Samuel_Boote_-_btv1b8443054n_(07_of_58).jpg"
  position: "50% 45%"
  creator: "Samuel Boote"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On a Saturday in November 1890 the City of London heard that Baring Brothers could not pay its debts. Barings was one of the oldest names in the City. It had financed trade and brought the bonds of governments to market for over a century, and its name on a bill was as good as cash to most of the people who held one. The same news said that the Bank of England and the other large banks would stand behind those debts.

How did a firm like that end up unable to pay, and why did London take it so calmly? The answer starts in Buenos Aires, with a country that borrowed in a hurry and a bank that could not sell what it had underwritten. It ends with a governor of the Bank of England who had a week to decide, and who remembered what had happened the last time the Bank said no. I trace the story in the Bank of England's millennium dataset for Britain and the Global Macro Database for Argentina.

## Britain Had Savings to Spare and Argentina Wanted Them

In the 1880s Britain's exports, its shipping and the interest on earlier loans earned it more abroad than it spent there, and it lent the difference out again. At home its government bonds, the consols, paid well under 3%, so a foreign government or railway that offered 5% or 6% found buyers easily. Year after year a large part of the country's savings went abroad:

{% capture code_boom %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1900-12-31")

# Britain's current account surplus as a share of GDP
millennium = economics.get_millennium_of_macroeconomic_data()
lending = millennium["Current account (as a % of nominal GDP)"]

average_1886_1890 = lending.loc["1886":"1890"].mean()
average_1870_1885 = lending.loc["1870":"1885"].mean()

# Argentina's imports and exports as a share of GDP
imports = economics.get_imports_to_gdp_ratio(countries="Argentina")
exports = economics.get_exports_to_gdp_ratio(countries="Argentina")

trade = pd.DataFrame({"Imports": imports["Argentina"], "Exports": exports["Argentina"]})
trade = trade.loc["1880":"1900"]
```
{% endcapture %}
{% include ft-chart.html id="bar-boom" src="/assets/data/article-charts.json" label="The current account surplus of the United Kingdom as a share of GDP, 1870 to 1900, and the imports and exports of Argentina as a share of GDP, 1880 to 1900" code=code_boom mcp="What was the current account balance of the United Kingdom as a share of GDP in each year from 1870 to 1900 according to the Bank of England's millennium of macroeconomic data, and what were the imports and exports of Argentina as a share of GDP in each year from 1880 to 1900?" %}

**By 1890 Britain was lending about 7% of everything it produced to the rest of the world, more than in almost twenty years.**

A large share of that money went to Argentina. Kris James Mitchener and Marc Weidenmier estimate that the country took between 40% and 50% of all British lending abroad in 1889.[^mw] It was building railways, a port and new water works for its capital, and it paid for them, and for the goods it bought in Europe, with new loans. By 1889 Argentina was importing far more than it exported, which works only for as long as the next loan arrives. Barings had a long history there. It had brought the first bond of Buenos Aires to London in 1824, and in the 1880s it underwrote Argentine loans again, buying the bonds and shares first and selling them on to investors.

## The Money Stopped and the Peso Fell

In 1889 the investors in London stopped buying. Barings was left holding Argentine securities it had underwritten and could not sell, among them the shares and bonds of the Buenos Ayres Water Supply and Drainage Company. In Argentina the paper peso fell against gold, an armed uprising in Buenos Aires in July 1890 failed but shook the government, and in August President Miguel Juárez Celman resigned. What that did to the state's debt:

{% capture code_argentina %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1880-01-01", end_date="1905-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries="Argentina")
output = economics.get_real_gross_domestic_product_per_capita(countries="Argentina")

data = pd.DataFrame({"Debt to GDP": debt["Argentina"], "Output per person": output["Argentina"]})
data.index = data.index.astype(str)

# real GDP per person with 1889 = 100
data["Output per person"] = data["Output per person"] / data["Output per person"].loc["1889"] * 100

fall_1889_to_1891 = data["Output per person"].loc["1891"] / 100 - 1

debt_to_gdp = data["Debt to GDP"]
output_per_person = data["Output per person"].loc["1880":"1900"]
```
{% endcapture %}
{% include ft-chart.html id="bar-argentina" src="/assets/data/article-charts.json" label="Government debt of Argentina as a share of GDP, 1880 to 1905, and real GDP per person in Argentina, 1880 to 1900" code=code_argentina mcp="What was the government debt to GDP ratio of Argentina in each year from 1880 to 1905, and the real GDP per capita of Argentina in each year from 1880 to 1900, according to the Global Macro Database?" %}

**In four years the government's debt went from a fifth of the economy to more than the whole of it.**

New borrowing explains only part of that rise. From 1889 to 1891 the peso lost about half its value against the dollar, which was tied to gold, while the debt counted in dollars grew by a little over a quarter. Most of the debt was owed in pounds or in gold, and the economy that had to carry it earned paper pesos, so every fall of the peso made the same debt larger. For the people of Argentina it meant a deep recession, and output per person fell by about a fifth in two years before it came back.

## Lidderdale Had a Week to Decide

Barings told the Bank of England on Saturday 8 November 1890 that it could not go on. It owed about £21 million, and most of that was bills it had accepted. A bill was a promise to pay in a few months, and a bill accepted by Barings was something other City houses kept as a safe asset they could always sell. If Barings failed, those bills would go unpaid, and the houses that held them would have to sell whatever else they had.

The governor, William Lidderdale, knew how that could end. In 1866 the Bank had refused to help Overend, Gurney and Company, and in the panic that followed Bank Rate went to 10%. This time he had the books of Barings examined first, and the examiners found that its assets were worth more than its debts if they could be sold slowly. He borrowed gold from the Banque de France and bought more from Russia, so that the Bank could lend freely if a run started. Then he asked the City to share the risk. The government agreed to carry part of any loss for one day. The Bank put the first £1 million into a guarantee fund, and the large banks followed until the fund covered most of the debts.[^white] The test came in the markets over the following years:

{% capture code_city %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1880-01-01", end_date="1896-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

data = pd.DataFrame(
    {
        "Share prices": millennium["Share prices"] / millennium["Share prices"].loc["1890"] * 100,
        "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
        "Consols": millennium["Consols / long-term government bond yields"],
        "Corporate bonds": millennium["Corporate bond yields"],
        "Monetary base": millennium["Monetary base"],
    }
)

share_prices_1891 = data["Share prices"].loc["1891"] / 100 - 1
share_prices_1893 = data["Share prices"].loc["1893"] / 100 - 1
monetary_base_1890 = data["Monetary base"].loc["1890"] / data["Monetary base"].loc["1889"] - 1

# Barings' liabilities of about 21 million pounds against the GDP of 1890, in millions of pounds
liabilities_to_gdp = 21 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1890"]
```
{% endcapture %}
{% include ft-chart.html id="bar-city" src="/assets/data/article-charts.json" label="Share prices, the yearly average of Bank Rate, the yields on consols and corporate bonds and the monetary base of the United Kingdom, 1880 to 1896" code=code_city mcp="What were the share prices, the calendar year average of Bank Rate, the consols yield, the corporate bond yield and the monetary base of the United Kingdom in each year from 1880 to 1896 according to the Bank of England's millennium of macroeconomic data?" %}

**London's share prices lost less than a tenth over the next three years, and by 1895 they were higher than before the crisis.**

Lenders did not ask for more to take British risk either, as the yields on government and company bonds hardly moved. The strain showed at the Bank itself, which kept its rate high through November, took in gold and lent it on. The real cost came later and more slowly. British investors lent far less abroad in the years after, and the economy shrank in 1892.

The guarantors lost nothing. A new company, Baring Brothers and Co. Limited, took over the business within weeks, the old partnership was wound up over four years, and the partners paid what was still missing from their own wealth.

## Argentina Kept Paying, More Slowly

For the borrower the story was a more familiar one. Argentina did not walk away from its debt. In January 1891 its government agreed a Funding Loan with a committee of London bankers under Lord Rothschild, and for three years it paid the interest on its foreign bonds in new bonds instead of cash. A second agreement in 1893, the Arreglo Romero, lowered the payments for five more years. Bondholders received less than they had been promised and received it later, and that is why the database counts 1890 as a debt crisis. Seen over two centuries:

{% capture code_defaults %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2014-12-31")

crises = economics.get_sovereign_debt_crisis(countries="Argentina")
crises.index = crises.index.astype(str)

crisis_years = crises.index[crises["Argentina"] == 1]
running_count = crises["Argentina"].cumsum()
```
{% endcapture %}
{% include ft-chart.html id="bar-defaults" src="/assets/data/article-charts.json" label="The running count of sovereign debt crises that started in Argentina, 1800 to 2014" code=code_defaults mcp="In which years between 1800 and 2014 did a sovereign debt crisis start in Argentina according to the Global Macro Database?" %}

**Argentina has had eleven sovereign debt crises since 1800, and 1890 was only the second.**

The first came in 1828, a few years after the loan that Barings had brought to London. After 1890 the country went sixty years without a new one, through the First World War and the Depression of the 1930s, and the other nine all started after 1950. In 1897 Argentina went back to paying its full interest, a year earlier than the Arreglo Romero required. A count like this one leaves out how each crisis was settled. The crisis of 1890 was settled within a few years, and my reading is that this happened because the creditors needed both Argentina and Barings to survive.

## Then and Now: In 1995 Nobody Saved Barings

Barings came back to the Bank of England 104 years later. In February 1995 the firm found that Nick Leeson, a trader in its Singapore office, had hidden losses on futures on the Japanese stock market that were larger than the capital of the whole group. The Bank called the other banks together over the weekend, as Lidderdale had done. They were willing to put in new capital but not to take over the open futures positions, and on Sunday 26 February Barings was placed in administration.[^bbs] The markets opened the next day without it:

{% capture code_1995 %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# one request per index and per window, since one request over 31 years cuts the first year
columns = {}
for ticker in ["^FTSE", "^N225"]:
    parts = []
    for start, end in [("1995-01-04", "2009-12-31"), ("2010-01-01", "2025-12-31")]:
        toolkit = Toolkit(
            tickers=[ticker],
            api_key="FINANCIAL_MODELING_PREP_KEY",
            start_date=start,
            end_date=end,
            benchmark_ticker=None,
        )
        part = toolkit.get_historical_data()["Close"].squeeze()
        part.index = part.index.astype(str)
        parts.append(part.loc[start:end])
    series = pd.concat(parts)
    columns[ticker] = series[~series.index.duplicated()]

prices = pd.DataFrame(columns).sort_index().ffill()

# both indices with the last close before the collapse, 24 February 1995, at 100
indexed = prices / prices.loc["1995-02-24"] * 100

first_half_1995 = indexed.loc["1995-01-04":"1995-06-30"]
first_day = indexed.loc["1995-02-27"] / 100 - 1
to_end_of_june = indexed.loc["1995-06-30"] / 100 - 1
lowest_after = first_half_1995.loc["1995-02-27":].min() / 100 - 1

# the last close of each month up to December 2025
monthly = indexed.copy()
monthly.index = pd.to_datetime(monthly.index)
monthly = monthly.resample("ME").last()
end_of_2025 = monthly.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="bar-1995" src="/assets/data/article-charts.json" label="The FTSE 100 and the Nikkei 225 from 4 January to 30 June 1995 and at the end of each month to December 2025, with 24 February 1995 at 100" code=code_1995 mcp="What were the closing prices of the FTSE 100 (^FTSE) and the Nikkei 225 (^N225) from 4 January 1995 to 31 December 2025, daily up to 30 June 1995 and at the end of each month after that, rebased to 100 on 24 February 1995?" %}

**The FTSE 100 lost less than half a percent on that Monday, and by the summer it was higher than before.**

Tokyo, the market behind the losses, fell further, but Japanese shares had been falling since the Kobe earthquake in January, so the collapse is only one of several reasons. The Dutch bank ING bought what was left of Barings for £1. In December 2025 the FTSE 100 ended the year at a little over three times its level on the Friday before the collapse, counting the price alone and not the dividends.

The two decisions look opposite, but both follow from the same two questions. In 1890 the loss had a ceiling, because the assets were worth more than the debts when given time, and the debts were bills that the rest of the City held as its reserve. In 1995 the futures were still open, so nobody could say what the final loss would be, and the Bank judged that the problem stayed inside Barings.

That is why I would look at two things when a bank or a borrower is in trouble: whether its loss has a ceiling, and who holds its short-term debt. Where other lenders can see the ceiling, they tend to share the risk, as the City did in 1890 and as the United States and the IMF did when [their loans kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994). Where they cannot, the firm fails. The share prices of 1891 and of 1995 both suggest that a market can take either outcome when it is settled within days. A note of caution is due here, because these are two cases around one bank, and a failure that leaves other banks unpaid would look different.

[^mw]: [Kris James Mitchener and Marc Weidenmier, The Baring Crisis and the Great Latin American Meltdown of the 1890s, Journal of Economic History, 2008](https://doi.org/10.1017/S0022050708000375){:target="_blank"}
[^white]: [Eugene White, Censored Success: How to Prevent a Banking Panic, the Barings Crisis of 1890 Revisited, Rutgers University, 2018](https://economics.rutgers.edu/images/documents/workshops/EugeneWhiteFeb12.pdf){:target="_blank"}
[^bbs]: [Board of Banking Supervision, Report into the Collapse of Barings Bank, July 1995](https://www.gov.uk/government/publications/report-into-the-collapse-of-barings-bank){:target="_blank"}

### Data and method

**Source:** the British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1870 to 1900. The imports, exports, government debt and real GDP per person of Argentina, yearly from 1880 to 1905, its sovereign debt crises from 1800 to 2014, and the exchange rate and debt behind the comparison in dollars for 1889 and 1891 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The FTSE 100 and the Nikkei 225 are daily closing prices from FinancialModelingPrep, from 4 January 1995 to 31 December 2025.

**How the series is built:** the millennium dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year, and its share price index joins several historical indices of shares in London. The Global Macro Database combines historical sources into one series per country. Its crisis variable takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that, and marks only the first year of a crisis.

**What I did to it:** I set share prices to 100 in 1890 and Argentina's real GDP per person to 100 in 1889, and added up the crisis years into a running count. The two indices of 1995 are set to 100 on 24 February 1995, the last close before the collapse, and a day on which one market was closed keeps the previous close. The second tab of that chart shows the last close of each month up to December 2025, and the FTSE 100 ended 2025 at 9,931, against 3,038 on 24 February 1995. Barings' liabilities of £21 million come to about 1.4% of the nominal GDP of 1890, which is £1,530 million in the millennium dataset.

**Limits:** yearly data cannot show the days of November 1890. The dates, the balance sheet of Barings, the guarantee fund, the gold from Paris and Russia, Argentina's share of British lending, its loans and the figures of 1995 are from the literature below and are not in the datasets. Sources differ on details: the liabilities are £21.0 million in the balance sheet of 31 October 1890 and £22.0 million after a correction in December, and the loss of 1995 was £827 million on 27 February and £927 million after the positions were closed. Argentina's GDP for the 19th century is a reconstruction, and the debt ratio has a break in 1888. The crisis years of the database differ from those of other authors, and some of the later ones are restructurings and not new defaults.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene White, "[Censored Success: How to Prevent a Banking Panic, the Barings Crisis of 1890 Revisited](https://economics.rutgers.edu/images/documents/workshops/EugeneWhiteFeb12.pdf){:target="_blank"}" (working paper, Rutgers University, 2018), with the balance sheet of Barings and the list of guarantors from the archive of the Bank of England. Kris James Mitchener and Marc Weidenmier, "[The Baring Crisis and the Great Latin American Meltdown of the 1890s](https://doi.org/10.1017/S0022050708000375){:target="_blank"}" (Journal of Economic History, 2008), on Argentina's borrowing and how the crisis spread to other Latin American borrowers. Board of Banking Supervision, "[Report into the Collapse of Barings Bank](https://www.gov.uk/government/publications/report-into-the-collapse-of-barings-bank){:target="_blank"}" (House of Commons paper 673, July 1995), on the losses of 1995 and the weekend of the failed rescue.

{% include ft-charts-script.html %}
