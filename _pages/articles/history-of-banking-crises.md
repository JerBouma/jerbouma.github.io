---
title: "The History of Banking Crises Has a 31-Year Gap"
seo_title: "History of Banking Crises: 277 Crises in 68 Countries Since 1800"
date: 2028-04-04 15:00:00 +0200
last_modified_at: 2028-04-04
permalink: /articles/history-of-banking-crises
excerpt: "In 68 countries, 277 banking crises started between 1800 and 2024, with 17 of them in 2008 alone. Between 1940 and 1970 there was not one, while the same countries went through 130 currency crises."
description: "A history of banking crises since 1800: 277 crises in 68 countries, a record 17 in 2008, none between 1940 and 1970, and how often currency crises and defaults came along."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Banking crises come in waves, and for one generation they did not come at all. Two centuries of crisis dates show when banks failed, where, and what failed with them."
key_points:
  - "In 68 countries, 277 systemic banking crises started between 1800 and 2024, and 17 of them started in 2008, the most in one year."
  - "Between 1940 and 1970 no banking crisis started in any of the 68 countries, 31 years in a row, while 130 currency crises and 32 sovereign defaults did."
  - "The calm ended with 75 crises between 1980 and 1999. In the 16 years after 2008 the count was seven, in a chronology whose final years can change."
cover:
  image: /assets/images/articles/history-of-banking-crises/cover.jpg
  alt: "A black and white wood engraving of a crowd of men in top hats pushing along a pavement towards a doorway, with a boy running through them and a ragpicker bending over papers in the gutter."
  credit: "Run on the Seamen's Savings' Bank during the panic, Harper's Weekly, 31 October 1857, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:1857_panic.jpeg"
  position: "50% 45%"
  creator: "Unknown artist, Harper's Weekly"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2008 a systemic banking crisis started in 17 of 68 countries, the most in any year since 1800. The previous high was 15 countries in 1931.

How often does a banking system fail? In these 68 countries it happened 277 times between 1800 and 2024, which comes down to once per country every 55 years. The average hides most of the story, because the crises come in waves and for 31 years, from 1940 to 1970, not a single one started. My reading is that how often banks fail depends on how much freedom they have to lend and to move money across borders. I use the crisis dates of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}, which records per country and per year whether a banking crisis, a currency crisis or a sovereign default started, from 1800 to 2024.

## No Banking Crisis Started Between 1940 and 1970

A systemic banking crisis is a year with bank runs, a string of bank failures or a large rescue by the government to prevent them, and each crisis is counted once, in the year it started. Three years stand far above the rest, and between the second and the third lies a long stretch of nothing:

{% capture code_share %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2024-12-31")

banking = economics.get_banking_crisis().astype(float)
banking.index = banking.index.astype(str)

# the 68 countries with a record from 1800; a 1 is the year a crisis started
panel = [country for country in banking.columns if banking[country].first_valid_index() == "1800"]
banking = banking[panel]

per_year = banking.sum(axis=1)
share_of_countries = per_year / banking.notna().sum(axis=1)
per_decade = per_year.groupby(lambda year: year[:3] + "0s").sum()

# crises per 100 country-years in each period
for first, last in [("1800", "1869"), ("1870", "1913"), ("1914", "1939"), ("1940", "1969"), ("1970", "2008"), ("1980", "1999"), ("1800", "2024")]:
    period = banking.loc[first:last]
    print(first, last, period.sum().sum(), period.sum().sum() / period.notna().sum().sum() * 100)
```
{% endcapture %}
{% include ft-chart.html id="bc-share" src="/assets/data/article-charts.json" label="Share of 68 countries in which a banking crisis started per year, 1800 to 2024, and the number of banking crises per decade" code=code_share mcp="In which years between 1800 and 2024 did a systemic banking crisis start in the United States, the United Kingdom, France, Germany, Italy, Spain, Japan and Belgium according to the banking crisis series of the Global Macro Database, and did any start between 1940 and 1970?" %}

**Between 1940 and 1970 no banking crisis started in any of the 68 countries, 31 years in a row.** Belgium had one in 1939 and the Philippines in 1971. The next longest gaps in the series are eight years, and both date from before 1860.

Single years say little in a series of rare events, so I compare periods by the number of crises per 100 country-years. That number was 0.8 between 1800 and 1869 and 2.1 between 1870 and 1913, when banking spread and capital moved freely under the gold standard. From 1914 to 1939 it was 3.5.

After the gap it went higher than ever. Between 1980 and 1999 the 68 countries had 75 crises, or 5.5 per 100 country-years, which is one per country every 18 years. The 1990s alone had 44, more than any other decade.

The three peaks each have a known trigger. In 1914 the outbreak of war closed markets in 13 countries at once, in 1931 the failure of Austria's Creditanstalt spread through Europe and Latin America, and in 2008 it was the bankruptcy of Lehman Brothers. The gap has no trigger. In those decades most countries restricted what banks could pay on deposits, what they could lend and what could leave the country. That the restrictions explain the calm is the reading of Reinhart and Rogoff and also mine, since the data shows the timing and not the cause.

## The United States Had 14 Crises, Ten of Them Before 1914

The countries at the top of the count are the old financial centres. The 15 countries with the most banking crises since 1800, with the spread over all 68 on the second tab:

{% capture code_countries %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2024-12-31")

banking_all = economics.get_banking_crisis().astype(float)
banking_all.index = banking_all.index.astype(str)
panel = [country for country in banking_all.columns if banking_all[country].first_valid_index() == "1800"]
banking = banking_all[panel]

per_country = banking.sum().sort_values(ascending=False)
most = per_country.head(15)
countries_by_number_of_crises = per_country.astype(int).value_counts().sort_index()
median = per_country.median()

# the years in which a crisis started in the United States and the United Kingdom
united_states = [year for year in banking.index if banking.loc[year, "United States"] == 1]
united_kingdom = [year for year in banking.index if banking.loc[year, "United Kingdom"] == 1]

# all 162 countries of the dataset from 1970
since_1970 = banking_all.loc["1970":"2024"].sum().sort_values(ascending=False)
without_a_crisis = (since_1970 == 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="bc-countries" src="/assets/data/article-charts.json" label="Number of banking crises per country between 1800 and 2024, the 15 countries with the most and the spread over 68 countries" code=code_countries mcp="How many systemic banking crises started between 1800 and 2024 in the United States, France, the United Kingdom, Spain, Italy, Belgium, Japan and Argentina according to the banking crisis series of the Global Macro Database, and in which years did they start in the United States and the United Kingdom?" %}

**The United States leads with 14 banking crises, and ten of them started before the Federal Reserve Act of 1913.** France and the United Kingdom follow with 12 each and Spain with 11.

Most countries are far below that. The median country had three crises in 225 years, and Guatemala, Honduras, Myanmar and Singapore had none.

The American list changes after the country got a central bank in 1913 and deposit insurance in 1933. Up to 1907 a crisis started about once every ten years. After the wave of 1930 there are three more, in 1984, 1990 and 2007.

The United Kingdom got there earlier. Eight of its 12 crises fall between 1811 and 1890, in the decades in which the Bank of England learned to lend freely in a panic. After 1914 the next one came in 1973.

A count like this favours countries with an old banking system, because a country without banks can't have a banking crisis, and it says nothing about depth. South Korea has one crisis on record, that of 1997. Over a shorter period the ranking looks different. Among all 162 countries the dataset covers from 1970, Argentina had five crises up to 2024, no other country had more than three and 36 countries had none.

## The Quiet Years Had 130 Currency Crises

The 31 quiet years were quiet for banks only. A currency crisis is a year in which the exchange rate falls sharply, and a sovereign default a year in which a government stops paying or restructures its debt. The three kinds per decade, with on the second tab how often the other two came along with a banking crisis:

{% capture code_kinds %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2024-12-31")


def crisis_starts(data):
    data = data.astype(float)
    data.index = data.index.astype(str)
    return data


banking = crisis_starts(economics.get_banking_crisis())
panel = [country for country in banking.columns if banking[country].first_valid_index() == "1800"]

# 2016 is the last year with a record of all three kinds for every country
banking = banking[panel].loc["1800":"2016"]
currency = crisis_starts(economics.get_currency_crisis())[panel].loc["1800":"2016"]
defaults = crisis_starts(economics.get_sovereign_debt_crisis())[panel].loc["1800":"2016"]

# per decade, up to the last complete decade
per_decade = pd.DataFrame(
    {
        "Banking": banking.sum(axis=1),
        "Currency": currency.sum(axis=1),
        "Default": defaults.sum(axis=1),
    }
).loc["1800":"2009"].groupby(lambda year: year[:3] + "0s").sum()


def within_a_year(starts):
    # a crisis of this kind started in the year before, the same year or the year after
    starts = starts.fillna(0)
    return (starts.shift(1).fillna(0) + starts + starts.shift(-1).fillna(0)) > 0


near_currency, near_default = within_a_year(currency), within_a_year(defaults)
for first, last in [("1800", "1913"), ("1914", "1939"), ("1940", "1969"), ("1970", "2016"), ("1800", "2016")]:
    started = banking.loc[first:last] == 1
    with_currency = (started & near_currency.loc[first:last]).sum().sum()
    with_default = (started & near_default.loc[first:last]).sum().sum()
    with_both = (started & near_currency.loc[first:last] & near_default.loc[first:last]).sum().sum()
    print(first, last, started.sum().sum(), with_currency, with_default, with_both)
    print(currency.loc[first:last].sum().sum(), defaults.loc[first:last].sum().sum())

# the same for any country-year, as a baseline
baseline_currency, baseline_default = near_currency.values.mean(), near_default.values.mean()
```
{% endcapture %}
{% include ft-chart.html id="bc-kinds" src="/assets/data/article-charts.json" label="Banking crises, currency crises and sovereign defaults started per decade in 68 countries, 1800 to 2009, and the share of banking crises with a currency crisis or default within a year" code=code_kinds mcp="Using the banking crisis, currency crisis and sovereign debt crisis series of the Global Macro Database, how many crises of each kind started between 1940 and 1969 in the United Kingdom, France, Argentina, Brazil, Chile and Mexico?" %}

**Between 1940 and 1969 the same 68 countries had 130 currency crises and 32 sovereign defaults, and no banking crisis.** Currencies fell more often in those years than in any other period, 6.4 times per 100 country-years. The Second World War and the devaluations of the pound in 1949 and 1967 fall in them, and the banks stood through all of it.

Outside those years the three kinds do come together, though less often than the well-known cases suggest. Of the 275 banking crises up to 2016, 52 had a currency crisis starting within a year before or after, which is 18.9%. For an arbitrary country and year that chance is 8.6%, so a banking crisis roughly doubles it.

A default came within a year of 30 of the 275, and 15 had both a currency crisis and a default.

That leaves 208 banking crises, three in four, in which the banks failed alone. Before 1914 that was the rule, with a currency crisis next to 8.7% of banking crises. Under the gold standard a bank run rarely took the exchange rate with it. Between 1970 and 2016 the share was 23.6%. Mexico is one of those cases, with a banking crisis dated in 1994 and a currency crisis in 1995, on either side of [the devaluation of the peso in December 1994](/articles/tequila-crisis-1994).

## Then and Now: Seven Crises in the 16 Years After 2008

After the wave of 2008 the count drops again, as it did after the wave of 1931. Banking crises per year from 1970 to 2024, for the 68 countries and on the second tab for all 162 countries the dataset covers from 1970:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2024-12-31")
long_run = Economics(start_date="1800-01-01", end_date="2024-12-31")

# all 162 countries from 1970, and the 68 with a record from 1800
banking_all = economics.get_banking_crisis().astype(float)
banking_all.index = banking_all.index.astype(str)
since_1800 = long_run.get_banking_crisis()
since_1800.index = since_1800.index.astype(str)
panel = [country for country in since_1800.columns if since_1800[country].first_valid_index() == "1800"]

for banking in (banking_all[panel], banking_all):
    per_year = banking.sum(axis=1)
    for first, last in [("1970", "2008"), ("2009", "2024")]:
        period = banking.loc[first:last]
        print(first, last, period.sum().sum(), period.sum().sum() / period.notna().sum().sum() * 100)

# where a crisis started after 2008
after_2008 = banking_all.loc["2009":"2024"]
starts = {year: [country for country in after_2008.columns if after_2008.loc[year, country] == 1] for year in after_2008.index}
```
{% endcapture %}
{% include ft-chart.html id="bc-after" src="/assets/data/article-charts.json" label="Banking crises started per year from 1970 to 2024 in 68 countries and in 162 countries" code=code_after mcp="According to the banking crisis series of the Global Macro Database, in which years from 1970 to 2024 did a systemic banking crisis start in Nigeria, Portugal, Ghana, Angola, Italy, Nicaragua and Sri Lanka?" %}

**In the 16 years from 2009 to 2024 a banking crisis started seven times in the 68 countries, against 105 times in the 39 years before.** Per 100 country-years that is 0.7 against 4.0. The seven are Nigeria in 2009, Portugal in 2014, Ghana in 2015, Angola and Italy in 2016, Nicaragua in 2018 and Sri Lanka in 2023.

The wider set of countries gives the same picture. In all 162 countries 176 crises started between 1970 and 2008, 24 of them in 2008, and 20 between 2009 and 2024.

Both quiet stretches follow a wave that hit more than a fifth of the countries in one year, and both follow new rules. After the 1930s those were deposit insurance and the separation of banking activities in the United States, and controls on capital in most countries. After 2008 they were the capital and liquidity requirements of Basel III, agreed in 2010. The second stretch is half as long as the first and less complete, and capital moved freely during it, which it did not between 1940 and 1970.

A chronology is written afterwards, and what counts as systemic is a judgement. The failures of Silicon Valley Bank and Credit Suisse in March 2023 are not in this one as a crisis for the United States or Switzerland.

For anyone who wants to know whether the calm holds, the dates themselves come too late. Schularick and Taylor found that fast growth of bank credit in the years before is a strong predictor of a financial crisis, so credit relative to GDP is the series to watch, next to the rules on capital. The first quiet period ended with six crises in the 1970s, and the two decades after that had 75.

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: the banking crisis series from 1800 to 2024, and the currency crisis and sovereign debt crisis series from 1800 to 2016. The dates are in the tradition of the chronologies of Reinhart and Rogoff and of Laeven and Valencia.

**How the series is built:** each series is 1 in the year a crisis started in a country and 0 in every other year with a record. A banking crisis is dated from events (runs, closures, takeovers, large public support), a currency crisis from a sharp fall of the exchange rate and a default from a missed payment or a restructuring. Of the 162 countries with a banking record, 68 have one from 1800, 6 from 1870 and 88 from 1970.

**What I did to it:** I kept the 68 countries with a record from 1800 so the group stays the same over the whole period, and used all 162 only from 1970. Crises per 100 country-years are the number of crisis starts divided by the number of country-years with a record, times 100. Another crisis counts as coming along with a banking crisis when it started in the year before, the same year or the year after. That comparison stops in 2016, the last year in which every country has a record of all three kinds. A few missing years in the default series before 1970 count as no default.

**Limits:** the record runs from 1800 also for countries that became independent later, so the low numbers of the early nineteenth century partly reflect countries without banks. A crisis is one event whether it lasted one year or ten, and the count ignores its cost. Five of the 68 countries have no record for the final 4 to 10 years. The triggers of 1914, 1931 and 2008, the rules after the 1930s and Basel III are from the historical literature and are not in the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carmen Reinhart and Kenneth Rogoff, "[This Time Is Different](https://press.princeton.edu/books/paperback/9780691152646/this-time-is-different){:target="_blank"}" (Princeton University Press, 2009), the source of the long crisis chronology. Graciela Kaminsky and Carmen Reinhart, "[The Twin Crises: The Causes of Banking and Balance-of-Payments Problems](https://www.aeaweb.org/articles?id=10.1257/aer.89.3.473){:target="_blank"}" (American Economic Review, 1999). Moritz Schularick and Alan Taylor, "[Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008](https://www.aeaweb.org/articles?id=10.1257/aer.102.2.1029){:target="_blank"}" (American Economic Review, 2012).

{% include ft-charts-script.html %}
