---
title: "New Zealand's First Inflation Target: Under 2% in Two Years"
seo_title: "New Zealand Inflation Targeting 1990: The First Inflation Target"
date: 2035-11-20 15:00:00 +0100
last_modified_at: 2035-11-20
permalink: /articles/new-zealand-inflation-target-1990
excerpt: "In March 1990 New Zealand gave its central bank a single number to hit: inflation of 0 to 2%. Inflation had been in double figures for most of 15 years, and by the end of 1991 it was 1%."
description: "New Zealand's 1990 inflation target was the world's first. How the Reserve Bank Act and a contract with the governor took inflation under 2%, and what it cost."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After fifteen years of high inflation, New Zealand wrote a number into a contract with its central bank governor, who could lose his job if he missed it. Most of the world's central banks later copied the idea."
cover:
  image: /assets/images/articles/new-zealand-inflation-target-1990/cover.jpg
  alt: "The tower of the Reserve Bank of New Zealand in Wellington at night, its office windows lit against a black sky, with a street lamp glowing at the bottom right."
  credit: "Reserve Bank of New Zealand building, Wellington, by Clilly4, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Reserve_Bank_of_New_Zealand_building,_Wellington.jpg"
  position: "50% 40%"
  creator: "Clilly4"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 2 March 1990 the Finance Minister of New Zealand, David Caygill, and the Governor of the Reserve Bank, Don Brash, signed a short document in Wellington. It said that the Bank should bring inflation down to between 0 and 2% a year by the end of 1992 and keep it there. It was the first agreement of its kind anywhere, and under the law that came with it the government could dismiss the governor if the Bank failed.[^frbny]

Did a number in a contract bring inflation down? Only in part, because inflation was already falling when the agreement was signed. The target took it the last few steps: by the end of 1991 prices were rising by 1% a year, a year before the first deadline. It also made one person answer for inflation in public, and that lasted far longer than the first deadline. The price was the deepest slump New Zealand had seen in decades, with unemployment above 11%. I follow it in consumer prices, unemployment and output from 1965 to 2025, from the Global Macro Database, the Bank for International Settlements and the OECD.

## Fifteen Years of Double-Digit Inflation

New Zealand came out of the 1970s with one of the worst inflation records among rich countries. The oil shock of 1973 hit a small economy that sold wool, meat and butter to Britain just as Britain joined the European Community and turned to European farmers. Governments of both parties tried to hold prices down by decree and to keep jobs and farm incomes up at the same time. The Reserve Bank had no say of its own: it set policy as the Minister of Finance told it to, and the Minister had several aims at once.

Prices rose by about a tenth or more in almost every year from 1974 to 1987:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="New Zealand", period="yearly")
inflation = inflation.loc["1965":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="nzt-inflation" src="/assets/data/article-charts.json" label="Yearly consumer price inflation in New Zealand, 1965 to 1995 and 1965 to 2025" code=code_inflation mcp="What was the yearly consumer price inflation of New Zealand in each year from 1965 to 2025, according to the Global Macro Database?" %}

**From 1974 to 1987 inflation in New Zealand averaged about 13.5% a year.**

The one break came from a freeze. In June 1982 the Prime Minister, Robert Muldoon, who was also his own Minister of Finance, froze wages, prices, rents and dividends by law. Inflation fell to about 6% while the freeze lasted, but the pressure behind it did not go away, and when the controls were lifted after Labour won the election of July 1984 it went straight back above 15%. Interest rates had been frozen as well.

The new Labour government, with Roger Douglas as Finance Minister, took the opposite route. It floated the New Zealand dollar in March 1985, removed farm subsidies and price controls, and let interest rates find their own level. The Reserve Bank kept money tight for years, and by the end of the decade underlying inflation had come down to about 5%.[^frbny]

## A Contract With the Governor

The next step was to make that last. The Reserve Bank of New Zealand Act passed Parliament in December 1989 and took effect on 1 February 1990. It gave the Bank one aim, "stability in the general level of prices", and left the Bank free to choose how to get there.[^frbny] The number itself was left to a Policy Targets Agreement between the Minister and the Governor, published for everyone to see. If the Bank missed it, the Governor had to explain why in public, and he could be dismissed.

The first agreement asked for 0 to 2% by December 1992. It was not an easy start: a rise in the goods and services tax in July 1989 had pushed up prices at the very moment the target was announced, and it took a year to drop out of the yearly rate:

{% capture code_target %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1987-01-01", end_date="1994-12-31")

inflation = economics.get_inflation_rate(countries="New Zealand", period="monthly")

# Stats NZ measures consumer prices once a quarter: keep the quarter ends
inflation = inflation.dropna()
```
{% endcapture %}
{% include ft-chart.html id="nzt-target" src="/assets/data/article-charts.json" label="Consumer price inflation in New Zealand by quarter, 1987 to 1994, with the top of the 0 to 2% target from 1990" code=code_target mcp="What was the yearly consumer price inflation of New Zealand in each quarter from 1987 to 1994?" %}

**Inflation was 1% at the end of 1991, below the top of the target a year before the first deadline.**

That came faster than anyone had planned. The Labour government lost the election of October 1990, and the new National government thought the original pace too costly and moved the deadline back a year, to December 1993.[^frbny] Inflation got there anyway, two years early. The Bank itself said it was surprised by how quickly prices slowed in 1991. Wage settlements were low, the world economy was in recession and the slump at home was deeper than the Bank had expected.

The tie between the target and the Governor's job had its first real test in 1995, when underlying inflation went just over 2%. Brash took "full responsibility" and said he would not resign, and the Finance Minister backed him.[^frbny] He kept his job. In practice the threat of dismissal counted for less than having to explain a miss in public. In December 1996 the range was widened to 0 to 3%, and in 2002 it became 1 to 3% on average over the medium term.

## The Slump That Came With It

Bringing inflation down from 15% to 1% in five years did not come free. Unemployment, which is the share of people who want a job and can't find one, roughly tripled:

{% capture code_cost %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1986-01-01", end_date="1995-12-31")

unemployment = economics.get_unemployment_rate(countries="New Zealand", period="quarterly")
growth = economics.get_gross_domestic_product_growth(countries="New Zealand", year_over_year=True)

cost = pd.concat([unemployment["New Zealand"].rename("Unemployment rate"), growth["New Zealand"].rename("Real GDP growth")], axis=1)
cost = cost.loc["1986Q1":"1995Q4"]
```
{% endcapture %}
{% include ft-chart.html id="nzt-cost" src="/assets/data/article-charts.json" label="Unemployment rate and real GDP growth over the past year in New Zealand by quarter, 1986 to 1995" code=code_cost mcp="What were the quarterly unemployment rate and the real GDP growth over four quarters of New Zealand from 1986 to 1995?" %}

**Unemployment went from about 4% in 1987 to just over 11% in 1991, and the economy hardly grew for five years.**

Not all of that was the Reserve Bank's doing. The share crash of October 1987 hit New Zealand's market harder than most, and the reforms closed farms, factories and government departments that had lived on subsidies or protection. The high interest rates and the strong currency needed to squeeze out inflation came on top of it. My reading is that monetary policy made a deep slump deeper and longer, which is why the new government slowed the timetable; the data shows the timing, not how much of the cost came from each cause.

When growth did return, it came fast. From 1993 the economy grew by 5% to 7% a year, and unemployment fell back below 7% by 1995 without inflation running away again. For the Bank that was the real result: for the first time in decades, a boom did not end in an inflation or currency crisis.[^frbny]

## Canada and Australia Followed

Other central banks watched closely. Canada announced its own targets for reducing inflation in February 1991, in a joint statement of the Finance Minister and the Governor of the Bank of Canada on the day of the budget.[^frbnyca] Britain set a target in October 1992, after the pound left the European exchange rate mechanism, and Sweden in January 1993 ([which had tried a price-level goal once before, in the 1930s](/articles/sweden-price-level-target-1930s)). Australia began aiming for 2 to 3% on average in 1993, at first without a law or a formal agreement.[^rba] Inflation in the three countries ended up in much the same place:

{% capture code_peers %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2000-12-31")

inflation = economics.get_inflation_rate(countries=["New Zealand", "Canada", "Australia"], period="yearly")
inflation = inflation.loc["1985":"2000"]
```
{% endcapture %}
{% include ft-chart.html id="nzt-peers" src="/assets/data/article-charts.json" label="Yearly consumer price inflation in New Zealand, Canada and Australia, 1985 to 2000" code=code_peers mcp="What was the yearly consumer price inflation of New Zealand, Canada and Australia in each year from 1985 to 2000?" %}

**By 1993 inflation was below 2% in all three countries, and it stayed close to that level for the rest of the decade.**

This limits how much credit the target can take. Inflation fell across the rich world in the early 1990s, helped by a world recession and cheaper oil, and it fell in Australia before its central bank had a formal target. Next to that, the target gave the public a number to judge the central bank by, and a reason to expect that low inflation would last. In New Zealand it held: from 1992 to 2020 inflation averaged about 2% a year and stayed below 3% in all but five of those years.

## Then and Now: The Target's Hardest Test Came in 2021

The target was tested again after the Covid-19 pandemic, when prices rose across the world as economies reopened with supply chains still tangled. In New Zealand inflation went above 7% in 2022, the highest in more than 30 years. The Reserve Bank moved earlier than most central banks of rich countries, with its first rise in the Official Cash Rate, the rate it sets for overnight money, in October 2021:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries="New Zealand", period="monthly").dropna()
cash_rate = economics.get_central_bank_policy_rate(countries="New Zealand", period="monthly")

# the cash rate at the end of each quarter, next to inflation over the past year
cash_rate = cash_rate[cash_rate.index.month % 3 == 0]
then_now = pd.concat([inflation["New Zealand"].rename("Inflation"), cash_rate["New Zealand"].rename("Official Cash Rate")], axis=1)
```
{% endcapture %}
{% include ft-chart.html id="nzt-2021" src="/assets/data/article-charts.json" label="Consumer price inflation by quarter and the Official Cash Rate at the end of each quarter in New Zealand, 2019 to 2025" code=code_then_now mcp="What were the yearly consumer price inflation of New Zealand in each quarter and the Official Cash Rate of the Reserve Bank of New Zealand at the end of each quarter from 2019 to 2025?" %}

**The cash rate went from 0.25% to 5.5% in under two years, and inflation was back below 3% by the third quarter of 2024.**

The trade-off of 1990 came back with it, but smaller. Unemployment rose from about 3% at the end of 2021 to just over 5% at the end of 2025, and output shrank in the middle of 2024 while the Bank held its rate at 5.5% for more than a year. That is a rise of about two percentage points, against about seven from 1987 to 1991. My reading is that the difference lies in what people expected: after three decades of inflation near 2%, households and firms assumed prices would calm down again, so the Bank did not have to break those expectations first. In December 2025 inflation was 3.1%, just above the top of the 1 to 3% range, and the cash rate was 2.25%.

For a test like this, the series I would watch is inflation against the top of the range, next to unemployment. A target works when inflation comes back inside it without unemployment rising the way it did in 1991, and in New Zealand that took about two years from the peak of 2022.

[^frbny]: [Ben Bernanke, Thomas Laubach, Frederic Mishkin and Adam Posen, Inflation Targeting: Lessons from the International Experience, Part IV: New Zealand, Federal Reserve Bank of New York Economic Policy Review, August 1997](https://www.newyorkfed.org/medialibrary/media/research/epr/97v03n3/9708part4.pdf){:target="_blank"}
[^frbnyca]: [Ben Bernanke, Thomas Laubach, Frederic Mishkin and Adam Posen, Part V: Canada, Federal Reserve Bank of New York Economic Policy Review, August 1997](https://www.newyorkfed.org/medialibrary/media/research/epr/97v03n3/9708part5.pdf){:target="_blank"}
[^rba]: [Glenn Stevens, Six Years of Inflation Targeting, Reserve Bank of Australia, 20 April 1999](https://www.rba.gov.au/speeches/1999/sp-ag-200499.html){:target="_blank"}

### Data and method

**Source:** yearly consumer price inflation comes from the Global Macro Database (Müller, Xu, Lehbib and Chen), which republishes the national consumer price indices. Inflation by quarter is the consumer price index of Stats NZ as published by the Bank for International Settlements, and the Official Cash Rate comes from the BIS central bank policy rates. Unemployment and real GDP growth come from the OECD.

**How the series is built:** the yearly rate is the change in the average level of consumer prices from one year to the next. The quarterly rate is the change in the index over the twelve months to the end of each quarter, the measure the targets were written in. Unemployment is the seasonally adjusted rate of the Household Labour Force Survey, which starts in 1986. Real GDP growth is the change in output against the same quarter a year earlier.

**What I did to it:** the BIS publishes New Zealand's consumer prices on a monthly calendar with only the quarter ends filled in, so I kept those and labelled them by quarter. For the 2019 to 2025 chart I took the cash rate on the last month of each quarter. The "top of the target" line is the 2% ceiling of the agreements from March 1990 to 1996; the deadlines and later ranges are described in the text and the notes, not drawn.

**Limits:** the targets from 1991 applied to underlying inflation, which leaves out mortgage interest, oil prices and changes in taxes, and that measure is not in these series. The charts show headline inflation, which runs above underlying inflation when the tax rose in 1989 and when mortgage rates rose in 1994. The split of the slump of 1988 to 1992 between monetary policy and the wider reforms is a reading of the sources, not something the data can show.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database, the BIS and the OECD directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Ben Bernanke, Thomas Laubach, Frederic Mishkin and Adam Posen, "[Inflation Targeting: Lessons from the International Experience](https://www.newyorkfed.org/medialibrary/media/research/epr/97v03n3/9708part4.pdf){:target="_blank"}" (1997), whose New Zealand chapter follows each agreement and Monetary Policy Statement from 1990 to 1996. Glenn Stevens, "[Six Years of Inflation Targeting](https://www.rba.gov.au/speeches/1999/sp-ag-200499.html){:target="_blank"}" (1999), on how Australia came to a target without a law.

{% include ft-charts-script.html %}
