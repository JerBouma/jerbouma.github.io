---
title: "Baring Crisis 1890: The Rescue That Kept London Calm"
seo_title: "Baring Crisis 1890: How the Bank of England Rescued Barings"
date: 2027-11-09 15:00:00 +0100
last_modified_at: 2026-12-10
permalink: /articles/baring-crisis-1890
excerpt: "In November 1890 Baring Brothers could not pay £21 million of liabilities after lending too much to Argentina. A guarantee fund of £17 million carried the bank, and British share prices fell 2.9% the year after."
description: "The Baring crisis of 1890: Barings owed £21 million after Argentina's boom ended, the Bank of England raised a £17 million guarantee, and UK share prices fell 2.9%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "One of London's oldest merchant banks had lent Argentina more than it could sell on. The Bank of England had a week to decide whether to let it fail, and the yearly data shows how little of the crisis reached London's own markets."
key_points:
  - "Baring Brothers had liabilities of about £21 million in November 1890, which is 1.4% of British GDP in that year, and a guarantee fund of £17 million from the Bank of England and other banks covered them."
  - "British share prices fell 2.9% in 1891 and 8.6% between 1890 and 1893, and the yield on consols rose from 2.69% to 2.70%."
  - "Argentina paid for the boom: output per person fell 18.7% between 1889 and 1891 and the public debt went from 20% of GDP in 1887 to 115% in 1891."
cover:
  image: /assets/images/articles/baring-crisis-1890/cover.jpg
  alt: "A sepia photograph of Buenos Aires seen from the Río de la Plata around 1890, with sailing boats and a small rowing boat on the water and the domes and towers of the city along the horizon."
  credit: "Samuel Boote, Buenos Aires seen from the river, from the album Souvenir de Buenos-Aires (between 1880 and 1900), Bibliothèque nationale de France, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Souvenir_de_Buenos-Aires_-_Photogr._de_Samuel_Boote_-_btv1b8443054n_(07_of_58).jpg"
  position: "50% 45%"
  creator: "Samuel Boote"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Saturday 15 November 1890 the City of London learned that Baring Brothers, one of its oldest merchant banks, could not pay liabilities of about £21 million as they came due. It learned on the same day that the Bank of England and other banks had guaranteed them. British share prices were 2.9% lower in 1891 than in 1890, and the yield on government bonds moved from 2.69% to 2.70%.

How did a bank's Argentine bonds nearly take down the City, and why did so little happen? Barings had taken on Argentine securities that it could not sell to investors, and it paid for them with short-term borrowing from the rest of the City. When Argentina's boom ended, a failure of Barings would have left other banks holding bills that nobody paid. The Bank of England had the first pledges of a guarantee fund, which grew to £17 million, before the news was out, so the run did not start. Later rescues follow the same reasoning: a bank whose debts are the liquid assets of other banks gets carried when its losses can be bounded. I use the Bank of England's millennium dataset for Britain from 1870 to 1900 and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for Argentina from 1880 to 1905 and for its debt crises from 1800 to 2014.

## Britain Lent 7% of Its GDP Abroad in 1890

The crisis began with money looking for a return. Britain earned more abroad than it spent there, and it invested the surplus abroad again, so the current account surplus measures how much the country lent to the rest of the world in a year. That surplus, and on the second tab where a good part of it went:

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

**Britain's surplus was 7.0% of GDP in 1890, the highest since the 7.4% of 1872.** It averaged 6.3% over the five years from 1886 to 1890, against 4.2% between 1870 and 1885. Consols, the government bonds without a maturity date, yielded 2.65% in 1889, so a foreign government or railway that offered 5% or 6% found buyers.

A large part of that money went to Argentina. Kris James Mitchener and Marc Weidenmier estimate that the country took 40% to 50% of all British lending abroad in 1889. It was building railways, a port and the water supply and drainage of Buenos Aires, and it paid for them and for the goods it bought in Europe with new loans. The second tab shows what that looked like, with imports at 29.8% of GDP in 1889 and exports at 18.8%. A country can run such a gap for as long as new loans arrive. Barings had managed the first bond issue of Buenos Aires in London in 1824, and in the 1880s it underwrote Argentine loans again.

## Argentina's Debt Rose From 20% to 115% of GDP

The new loans stopped arriving in 1889. Investors in London no longer took up Argentine issues, and Barings was left with securities it had underwritten and could not sell, among them the shares and debentures of the Buenos Ayres Water Supply and Drainage Company of 1888. In Argentina the paper peso fell against gold, and after an uprising in Buenos Aires in July 1890 President Miguel Juárez Celman resigned on 6 August. The government's debt against GDP, with output per person on the second tab:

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

**The public debt was 20% of GDP in 1887 and 115% in 1891.** New borrowing explains only a part of that. Most of the debt was owed in pounds or in gold, and the economy that had to carry it is measured in paper pesos, so a falling peso made the same debt larger. That is my reading of the series, because the data shows the rise and not its parts.

Output per person fell 18.7% between 1889 and 1891, and it was back above the level of 1889 in 1894. The government in Buenos Aires did not repudiate its debt. In January 1891 it agreed a Funding Loan of £15 million with a committee of London bankers under Lord Rothschild, and for three years it paid the interest on its foreign bonds in bonds of that loan and not in cash. In 1893 the 'Arreglo Romero' lowered the interest payments for five more years. Bondholders received less than they were promised and received it later, which is why the database marks 1890 as the start of a sovereign debt crisis.

## London's Share Prices Fell 8.6% in Three Years

Barings told the Bank of England on Saturday 8 November 1890 that it could not go on. It owed about £21 million, of which nearly £16 million were bills that it had accepted and that other City houses held as a safe short-term asset. That is 1.4% of the British GDP of that year, owed by one partnership. The governor, William Lidderdale, had a precedent in front of him. In May 1866 the Bank had refused to help Overend, Gurney and Company, and the panic that followed took Bank Rate to 10%.

Lidderdale had the books examined first, and the examiners valued the assets of Barings at about £25 million, more than its liabilities if they could be sold slowly. He added gold to the Bank's reserve, £3 million borrowed from the Banque de France and £1.5 million bought from Russia. He then asked the City to share the risk. The government agreed to carry half of any loss for one day, the Bank put £1 million into a guarantee fund, the large banks followed, and the fund grew to £17 million. The Bank advanced the money to pay the liabilities as they came due, and the guarantors promised to share any loss on the liquidation of Barings. What the yearly data for London shows of all this:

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

**British share prices were 2.9% lower in 1891 than in 1890 and 8.6% lower in 1893, and passed the level of 1890 again in 1895.** No year in that stretch lost more than 3.4%.

The consol yield rose from 2.69% to 2.70%, and the gap between corporate bonds and consols narrowed from 0.32 to 0.30 percentage points. Lenders did not ask a higher price for British risk.

The other tabs show where the crisis did leave a mark. Bank Rate averaged 4.52% over 1890, the highest yearly average since the 4.80% of 1873, and the monetary base grew 11.2% in that year, when the Bank took in gold and lent it on.

The cost came later and more slowly. With foreign lending cut back, the current account surplus fell to 4.7% of GDP in 1891 and 3.8% in 1893, and the economy shrank 2.6% in 1892.

The guarantors lost nothing. A new Baring Brothers and Company Limited with £1 million of capital took over the business within weeks, the old partnership was wound up over four years, and the partners made up the rest from their own wealth.

## For Argentina It Was the Second of 11 Debt Crises

For the borrower the episode was less of an exception. The Global Macro Database marks the first year of every sovereign debt crisis. The running count for Argentina from 1800 to 2014:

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

**The database counts 11 debt crises in Argentina between 1800 and 2014, of which 1890 was the second.** The first was in 1828, four years after the bond issue that Barings had managed for Buenos Aires. After 1890 the database has no new one for 60 years, a period with the First World War and the Depression of the 1930s in it, and the other nine all started between 1951 and 2014.

So the borrower that nearly broke Barings kept paying for the next half century. Argentina resumed the full interest payments on 12 July 1897, a year earlier than the Arreglo Romero required, and the debt ratio was back at 26% of GDP in 1905. A count like this one says how often a country stopped paying and leaves out how it settled. In 1890 it settled within a few years, and my reading is that this was because the creditors needed both Argentina and Barings to survive.

## Then and Now: In 1995 Barings Failed and the FTSE 100 Fell 0.4%

Barings came back to the Bank of England 104 years later. In February 1995 it found that Nick Leeson, a trader in its Singapore office, had hidden losses on futures on the Nikkei 225 that were larger than the capital of the whole group. The Bank called the other banks together over the weekend, as Lidderdale had done. They were willing to put in new capital but not to carry the open futures positions, and on Sunday 26 February 1995 Barings was placed in administration. The FTSE 100 and the Nikkei 225 around that weekend:

{% capture code_1995 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["^FTSE", "^N225"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1995-01-04",
    end_date="1995-06-30",
    benchmark_ticker=None,
)

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# both indices with the last close before the collapse, 24 February 1995, at 100
indexed = prices / prices.loc["1995-02-24"] * 100

first_day = indexed.loc["1995-02-27"] / 100 - 1
to_end_of_june = indexed.loc["1995-06-30"] / 100 - 1
lowest_after = indexed.loc["1995-02-27":].min() / 100 - 1
```
{% endcapture %}
{% include ft-chart.html id="bar-1995" src="/assets/data/article-charts.json" label="The FTSE 100 and the Nikkei 225 from 4 January to 30 June 1995, with 24 February 1995 at 100" code=code_1995 mcp="What were the daily closing prices of the FTSE 100 (^FTSE) and the Nikkei 225 (^N225) from 4 January 1995 to 30 June 1995, rebased to 100 on 24 February 1995?" %}

**The FTSE 100 closed 0.4% lower on Monday 27 February 1995, and its lowest close in the weeks after was 2.0% below the level before the collapse.** On 30 June it stood 9.1% higher. The Nikkei 225, the market in which the losses were made, fell 3.8% on that Monday and was 16.9% lower at the end of June, but it had already lost 9.2% between the Kobe earthquake of 17 January and 24 February, so the collapse is one of several reasons for that fall.

The two decisions look opposite, and both follow from the same two questions. In 1890 the loss could be bounded, because the assets were worth more than the debts when given time, and the debts were bills that the rest of the City held as its liquid reserve. In 1995 the futures positions were still open, so nobody could say what the final loss would be, and the Bank judged that the problem was specific to Barings. The loss stood at £827 million on 27 February, and the Dutch bank ING bought Barings in March 1995 for £1. The FTSE 100 gives no sign that investors sold British shares over it.

This is why I would look at two things when a bank or a borrower is in trouble: whether its loss has a ceiling, and who holds its short-term debt. Where other lenders can see the ceiling they tend to share the risk, as the City did in 1890 and as the United States and the IMF did when [their loans kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994). Where they cannot, the firm fails. The share prices of 1891 and the FTSE 100 of 1995 both suggest that the market can take either outcome when it is settled within days. A note of caution is due here, because these are two cases around one bank, and a failure that leaves other banks unpaid would look different.


### Data and method

**Source:** the British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1870 to 1900. The imports, exports, government debt and real GDP per person of Argentina, yearly from 1880 to 1905, and its sovereign debt crises from 1800 to 2014 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025). The FTSE 100 and the Nikkei 225 are daily closing prices from FinancialModelingPrep, from 4 January to 30 June 1995.

**How the series is built:** the millennium dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year, and its share price index joins several historical indices of shares in London. The Global Macro Database combines historical sources into one series per country. Its crisis variable takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that, and marks only the first year of a crisis.

**What I did to it:** I set share prices to 100 in 1890 and Argentina's real GDP per person to 100 in 1889, and added up the crisis years into a running count. The two indices of 1995 are set to 100 on 24 February 1995, the last close before the collapse, and a day on which one market was closed keeps the previous close. The 1.4% of GDP is £21 million against the nominal GDP of 1890 in the millennium dataset, £1,530 million.

**Limits:** yearly data cannot show the days of November 1890. The dates, the balance sheet of Barings, the guarantee fund, the gold from Paris and Russia, Argentina's share of British lending, its loans and the figures of 1995 are from the literature below and are not in the datasets. Sources differ on details: the liabilities are £21.0 million in the balance sheet of 31 October 1890 and £22.0 million after a correction in December, and the loss of 1995 was £827 million on 27 February and £927 million after the positions were closed. Argentina's GDP for the 19th century is a reconstruction, and the debt ratio has a break in 1888. The crisis years of the database differ from those of other authors, and some of the later ones are restructurings and not new defaults.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene White, "[Censored Success: How to Prevent a Banking Panic, the Barings Crisis of 1890 Revisited](https://economics.rutgers.edu/images/documents/workshops/EugeneWhiteFeb12.pdf){:target="_blank"}" (working paper, Rutgers University, 2018), with the balance sheet of Barings and the list of guarantors from the archive of the Bank of England. Kris James Mitchener and Marc Weidenmier, "[The Baring Crisis and the Great Latin American Meltdown of the 1890s](https://doi.org/10.1017/S0022050708000375){:target="_blank"}" (Journal of Economic History, 2008), on Argentina's borrowing and how the crisis spread to other Latin American borrowers. Board of Banking Supervision, "[Report into the Collapse of Barings Bank](https://www.gov.uk/government/publications/report-into-the-collapse-of-barings-bank){:target="_blank"}" (House of Commons paper 673, July 1995), on the losses of 1995 and the weekend of the failed rescue.

{% include ft-charts-script.html %}
