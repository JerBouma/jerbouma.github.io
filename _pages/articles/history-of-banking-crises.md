---
title: "The History of Banking Crises Has a 31-Year Gap"
seo_title: "History of Banking Crises: 277 Crises in 68 Countries Since 1800"
date: 2031-03-25 15:00:00 +0100
last_modified_at: 2029-07-17
permalink: /articles/history-of-banking-crises
excerpt: "For two centuries banks failed in waves, often in many countries at once, and for one generation after the Great Depression there were no banking crises at all."
description: "A history of banking crises since 1800: 277 crises in 68 countries, a record 17 in 2008, none between 1940 and 1970, and how often currency crises and defaults came along."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Bank runs, failures and rescues have come back again and again since the early 1800s, and then, for a generation, they stayed away. Two centuries of crisis dates tell when and where banks failed, and what may have kept them standing."
cover:
  image: /assets/images/articles/history-of-banking-crises/cover.jpg
  alt: "A black and white wood engraving of a crowd of men in top hats pushing along a pavement towards a doorway, with a boy running through them and a ragpicker bending over papers in the gutter."
  credit: "Run on the Seamen's Savings' Bank during the panic, Harper's Weekly, 31 October 1857, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:1857_panic.jpeg"
  position: "50% 45%"
  creator: "Unknown artist, Harper's Weekly"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 1857 a crowd of men in top hats pushed along a New York pavement towards the door of the Seamen's Savings Bank to take their savings out. Harper's Weekly drew the scene for its readers. Banks in Britain got into trouble the same year, and scenes like it came back again and again over the next century and a half, often in many countries at once.

How often does a banking system fail, and why do the failures come in waves? To find out I follow the crisis dates of the Global Macro Database, which records for every country and every year whether a banking crisis started, from 1800 to 2024. The dates show waves around wars and great crashes, and one long stretch after the Great Depression in which no banking crisis started at all. My reading is that how often banks fail has a lot to do with how free they are to lend and to move money across borders.

## Wars and Crashes Took Many Countries Down at Once

A systemic banking crisis is a year in which depositors run on the banks, several banks fail or the government has to step in with a large rescue to prevent that. Each one is counted once, in the year it started, and I look at the 68 countries the dataset follows all the way from 1800. In most years a crisis started in one or two of them, or in none, and a few years stand far above the rest:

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

**In 2008 a banking crisis started in a quarter of the 68 countries, more than in any other year since 1800.**

Each of the high points has a well-known event behind it. In the summer of 1914 the First World War broke out, the stock exchanges from London to New York closed for months, and banks in country after country got into trouble at the same moment. In 1931, in the middle of the Great Depression, the failure of the Creditanstalt, Austria's largest bank, started runs that spread through Germany, the rest of Europe and Latin America, on top of the waves of panics that had already gone through American banks since the autumn of 1930.[^panics] In 2008 it was the bankruptcy of the investment bank Lehman Brothers in September that turned a crisis in American mortgages into a global one.[^lehman]

In all three, banks in many countries depended on each other and on the same markets, so the trouble did not stay where it began. Between the waves, crises came one country at a time, and the long-run average of one crisis per country every half century or so hides how unevenly they were spread.

## The Old Financial Centres Failed Most Often

The United States leads the count since 1800, with the old banking countries of Europe right behind it:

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

**The United States had 14 banking crises, and most of them came before it set up a central bank in 1913.**

For most of the nineteenth century the United States had a great many small banks and nobody to fall back on when depositors lost their nerve. A panic came about once every ten years, and after the crisis of 1907 Congress finally created the Federal Reserve to act as a lender of last resort.[^fedact] It did not prevent the bank panics of the early 1930s, and federal deposit insurance only came with the Banking Act of 1933.[^glass] The next American crisis in this record came half a century later, in the 1980s, when the savings and loan banks got into trouble.

Britain went down the same road earlier. Most of its crises fall in the nineteenth century, when the Bank of England learned to lend freely to sound banks in a panic, as Walter Bagehot urged it to do in 1873. After 1914 Britain had no banking crisis until 1973.

Most countries are far below these numbers, with three crises in 225 years for the typical one. The differences partly reflect history, since a country without a banking system can't have a banking crisis, and a country with old and well-documented banks has more of them on record. Next to that, the count says nothing about how deep a crisis went. South Korea has just one on record, that of 1997, and it was a severe one.

## After the Depression the Banks Went Quiet

After the wave of the 1930s came the Second World War, the rebuilding of Europe and two devaluations of the British pound, and through all of it crises of other kinds carried on. A currency crisis is a year in which a country's exchange rate falls sharply, and a sovereign default one in which its government stops paying its debt:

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

**For three decades no banking crisis started anywhere in these countries, while currencies kept collapsing, almost as often as in the 1930s.**

There were about 130 currency crises in those years, so the economies were far from calm. The banks, however, worked under rules that left them little room. In the United States the Banking Act of 1933 separated commercial from investment banking and let the Federal Reserve cap the interest banks could pay on deposits, and most other countries limited what banks could lend and what money could leave the country.[^glass] Reinhart and Rogoff see in those restrictions the main reason for the calm, and that is my reading too, but the data shows the timing and not the cause.

The calm ended in the 1970s, after the fixed exchange rates agreed at Bretton Woods broke down and the controls were taken apart one country at a time. The 1980s and 1990s had more banking crises than any two decades before them. Between 1970 and 2016 a banking crisis came with a currency crisis more often than it had under the gold standard. In Mexico, for example, both came around [the devaluation of the peso in December 1994](/articles/tequila-crisis-1994). Over the whole record, though, three in four banking crises came without a currency crisis or a default within a year of them, so banks mostly failed on their own.

## Then and Now: A Second Calm After 2008

From 1970 the record covers most of the world's countries, and the last great wave stands out in it:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
long_run = Economics(start_date="1800-01-01", end_date="2024-12-31")

# all 162 countries from 1970, and the 68 with a record from 1800
banking_long = economics.get_banking_crisis().astype(float)
banking_long.index = banking_long.index.astype(str)
banking_all = banking_long.loc[:"2024"]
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

# the third tab: all 162 countries up to 2025
to_2025 = banking_long.loc["1970":"2025"].sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="bc-after" src="/assets/data/article-charts.json" label="Banking crises started per year from 1970 to 2024 in 68 countries and in 162 countries, and up to 2025 in 162 countries" code=code_after mcp="According to the banking crisis series of the Global Macro Database, in which years from 1970 to 2025 did a systemic banking crisis start in Nigeria, Portugal, Ghana, Angola, Italy, Nicaragua and Sri Lanka?" %}

**In the 16 years after 2008 a banking crisis started seven times in the 68 countries, against more than a hundred in the 39 years before.**

Both quiet periods follow a wave that hit a fifth or more of the countries in a single year, and both follow new rules. After the 1930s the new rules were deposit insurance and the controls on banks and capital. After 2008 they were mainly the capital and liquidity rules of Basel III, agreed by the central banks and supervisors of the largest economies in 2010.[^basel] The second calm is about half as long as the first, though, it has had a few crises in it, and money moved freely across borders during it, which it did not between 1940 and 1970.

A list of crises like this one is drawn up afterwards, and whether a crisis counts as systemic is a judgement. The failures of Silicon Valley Bank and Credit Suisse in the spring of 2023 did not make it into this record for the United States or Switzerland. The last crisis in it is that of Sri Lanka in 2023, after the country's economy had collapsed the year before. In 2024 and 2025, the last two years of the record, no banking crisis started in any of the 155 countries it follows up to the end of 2025.

For anyone who wants to know whether the second calm holds, the crisis dates themselves come too late. Moritz Schularick and Alan Taylor found that fast growth of bank lending in the years before is one of the best warning signs of a financial crisis, so bank credit next to the size of the economy is the series I would watch, together with the rules on how much capital banks must hold.

[^panics]: [Federal Reserve History, Banking Panics of 1930-31](https://www.federalreservehistory.org/essays/banking-panics-1930-31){:target="_blank"}
[^lehman]: [Federal Reserve History, The Great Recession and Its Aftermath](https://www.federalreservehistory.org/essays/great-recession-and-its-aftermath){:target="_blank"}
[^fedact]: [Federal Reserve History, Federal Reserve Act Signed into Law](https://www.federalreservehistory.org/essays/federal-reserve-act-signed){:target="_blank"}
[^glass]: [Federal Reserve History, Banking Act of 1933 (Glass-Steagall)](https://www.federalreservehistory.org/essays/glass-steagall-act){:target="_blank"}
[^basel]: [Bank for International Settlements, Basel III: international regulatory framework for banks](https://www.bis.org/bcbs/basel3.htm){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: the banking crisis series from 1800 to 2024, and to 2025 for the third tab of the last chart, and the currency crisis and sovereign debt crisis series from 1800 to 2016. The dates are in the tradition of the chronologies of Reinhart and Rogoff and of Laeven and Valencia.

**How the series is built:** each series is 1 in the year a crisis started in a country and 0 in every other year with a record. A banking crisis is dated from events (runs, closures, takeovers, large public support), a currency crisis from a sharp fall of the exchange rate and a default from a missed payment or a restructuring. Of the 162 countries with a banking record, 68 have one from 1800, 6 from 1870 and 88 from 1970.

**What I did to it:** I kept the 68 countries with a record from 1800 so the group stays the same over the whole period, and used all 162 only from 1970. Crises per 100 country-years are the number of crisis starts divided by the number of country-years with a record, times 100. Another crisis counts as coming along with a banking crisis when it started in the year before, the same year or the year after. That comparison stops in 2016, the last year in which every country has a record of all three kinds. A few missing years in the default series before 1970 count as no default.

**Limits:** the record runs from 1800 also for countries that became independent later, so the low numbers of the early nineteenth century partly reflect countries without banks. A crisis is one event whether it lasted one year or ten, and the count ignores its cost. Five of the 68 countries have no record for the final 4 to 10 years. The triggers of 1914, 1931 and 2008, the rules after the 1930s and Basel III come from the sources in the notes and the historical literature, not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Carmen Reinhart and Kenneth Rogoff, "[This Time Is Different](https://press.princeton.edu/books/paperback/9780691152646/this-time-is-different){:target="_blank"}" (Princeton University Press, 2009), the source of the long crisis chronology. Graciela Kaminsky and Carmen Reinhart, "[The Twin Crises: The Causes of Banking and Balance-of-Payments Problems](https://www.aeaweb.org/articles?id=10.1257/aer.89.3.473){:target="_blank"}" (American Economic Review, 1999). Moritz Schularick and Alan Taylor, "[Credit Booms Gone Bust: Monetary Policy, Leverage Cycles, and Financial Crises, 1870-2008](https://www.aeaweb.org/articles?id=10.1257/aer.102.2.1029){:target="_blank"}" (American Economic Review, 2012).

{% include ft-charts-script.html %}
