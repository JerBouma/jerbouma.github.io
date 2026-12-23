---
title: "The Great Moderation: US Growth Swings More Than Halved"
seo_title: "The Great Moderation in Economics: 1984 to 2007 in Data"
date: 2032-02-03 15:00:00 +0100
last_modified_at: 2030-02-12
permalink: /articles/great-moderation
excerpt: "How the American economy went quiet after 1984, and what households and investors did with the calm."
description: "The Great Moderation in economics: the standard deviation of US quarterly GDP growth fell from 1.2% to 0.5% after 1984, and recessions from 19% of months to 6%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the middle of the 1980s the American economy began to move more calmly, and it took economists years to notice. By the time they gave the calm a name, households and investors had already started to count on it."
cover:
  image: /assets/images/articles/great-moderation/cover.jpg
  alt: "Alan Greenspan, chin resting on his hand, and Lawrence Summers, fingers at his lips, sit side by side at a table with microphones and listen."
  credit: "Federal Reserve chairman Alan Greenspan and Treasury Secretary Lawrence Summers, 21 June 2000, US Department of the Treasury, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Lawrence_Summers_and_Alan_Greenspan.jpg"
  position: "50% 35%"
  creator: "US Department of the Treasury"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the start of the 1980s the American economy was anything but calm. Two oil shocks in the 1970s had pushed inflation into double digits, and in October 1979 Paul Volcker, the new chairman of the Federal Reserve, announced that the central bank would hold back the supply of money until prices stopped racing ahead.[^volcker] Interest rates rose to levels that few borrowers had ever seen, and the economy fell into two recessions in three years.

Then, from about 1984, the economy settled down. In 2000 two economists, Margaret McConnell and Gabriel Perez-Quiros, showed that this was a lasting change.[^mpq] Four years later Ben Bernanke, then a governor of the Federal Reserve, gave a speech about what by then was called the Great Moderation, and asked where it had come from.

## Steadier Quarters After 1984

The clearest way to see the change is to look at how much growth jumped around from one quarter to the next. Economists measure that with the standard deviation, which says how far a typical quarter sits from the average one: the larger it is, the bumpier the ride. American growth per quarter from 1950 to 2007:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# the change of real GDP on the previous quarter, not annualised
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]

before = growth.loc["1950Q1":"1983Q4"]
during = growth.loc["1984Q1":"2007Q4"]

standard_deviations = before.std(), during.std()
averages = before.mean(), during.mean()
large_moves = (before.abs() > 0.015).sum(), (during.abs() > 0.015).sum()

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1954Q4":"2007Q4"]
```
{% endcapture %}
{% include ft-chart.html id="gm-growth" src="/assets/data/article-charts.json" label="Quarterly growth of US real GDP from 1950 to 2007, and its standard deviation over the previous 20 quarters" code=code_growth mcp="What was the quarterly growth of real GDP of the United States on the previous quarter from the first quarter of 1950 to the fourth quarter of 2007, and what is its standard deviation and average over 1950 to 1983 and over 1984 to 2007?" %}

**After 1984 a typical quarter moved less than half as far from the average as before.**

Average growth stayed about the same, and the gain was in how evenly the economy grew. In the decades after the war a strong quarter was often followed by a weak one, and the oil shocks of the 1970s added sharp falls of their own. After 1984 the quarters looked much more alike. The change went unnoticed for a long time because a quiet spell looks like luck until it has lasted long enough to test.

## Fewer Slumps and Fewer Spurts

A calmer economy mostly meant fewer and milder recessions. Each recession shows up as a dip in growth compared with a year earlier:

{% capture code_recessions %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# real GDP against the same quarter a year earlier
yearly_growth = economics.get_gross_domestic_product_growth(countries=["United States"], year_over_year=True)
yearly_growth.index = yearly_growth.index.astype(str)
yearly_growth = yearly_growth["United States"].loc["1950Q1":"2007Q4"]

# 1 in the months the National Bureau of Economic Research dates as a recession
recession = economics.get_recession_indicator()
recession.index = pd.PeriodIndex(recession.index, freq="M").astype(str)
recession = recession["United States"]

months = recession.loc["1950-01":"1983-12"].sum(), recession.loc["1984-01":"2007-12"].sum()
shares = recession.loc["1950-01":"1983-12"].mean(), recession.loc["1984-01":"2007-12"].mean()

# quarterly growth in the quarters without a recession month
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]
recession_quarter = recession.groupby(pd.PeriodIndex(recession.index, freq="M").asfreq("Q").astype(str)).max()
expansion = growth[recession_quarter.reindex(growth.index) == 0]
expansion_deviations = expansion.loc["1950Q1":"1983Q4"].std(), expansion.loc["1984Q1":"2007Q4"].std()
```
{% endcapture %}
{% include ft-chart.html id="gm-recessions" src="/assets/data/article-charts.json" label="Growth of US real GDP on a year earlier from 1950 to 2007, and the share of months in an NBER recession per period" code=code_recessions mcp="In how many months from January 1950 to December 1983 and from January 1984 to December 2007 was the United States in a recession according to the NBER recession indicator, and what was the lowest year-over-year growth of US real GDP in each of those two periods?" %}

**From 1950 to 1983 the United States was in recession for almost a fifth of the time, and from 1984 to 2007 for about one month in eighteen.**

There were seven recessions from 1950 to 1983 and only two from 1984 to 2007. The first came in 1990, the summer Iraq invaded Kuwait and the price of oil jumped. The second came in 2001, after the internet bubble burst. Both were short, and neither pushed output far below where it had been a year earlier. Between them the economy grew for ten years without a break, at that point the longest expansion since the Second World War. Next to that, the very fast quarters disappeared too, so the calm worked on both sides of the average.

## Volcker's Squeeze Held

Inflation calmed down as well. That set the period apart from the years before it, when bringing inflation down had cost a recession. How fast prices rose from the 1950s until the calm ended:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries=["United States"], period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United States"].pct_change(12)

before = inflation.loc["1956-01":"1983-12"]
during = inflation.loc["1984-01":"2007-12"]

standard_deviations = before.std(), during.std()
averages = before.mean(), during.mean()
months_above_5_percent = (before > 0.05).sum(), (during > 0.05).sum()

# the standard deviation over the previous 60 months
rolling = inflation.rolling(60).std().loc["1960-12":"2007-12"]
```
{% endcapture %}
{% include ft-chart.html id="gm-inflation" src="/assets/data/article-charts.json" label="US consumer price inflation, monthly from 1956 to 2007, and its standard deviation over the previous 60 months" code=code_inflation mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United States from January 1956 to December 2007, and what is its standard deviation, average and highest value over January 1956 to December 1983 and over January 1984 to December 2007?" %}

**From 1984 inflation was lower and far more predictable than in the three decades before.**

In March 1980 prices were rising by almost 15% a year. After Volcker's squeeze inflation came down to a few percent, and it never came near that peak again.

For anyone who lends money for many years, that steadiness mattered more than the level itself. A lender who can count on inflation staying in a narrow band asks less extra interest for the risk of being wrong. During the Great Moderation the yield on a 10-year government bond, the return for lending to the government for ten years, fell to about a third of its level of 1984.

## Other Countries Calmed Too, and Nobody Agreed Why

Was this an American story? How the swings changed in five large economies:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

countries = ["United States", "United Kingdom", "Canada", "Australia", "Japan"]

growth = economics.get_gross_domestic_product_growth(countries=countries)
growth.index = growth.index.astype(str)

# from the start of each country's series to 1983, and from 1984 to 2007
periods = pd.DataFrame(
    {
        "To 1983": growth.loc[:"1983Q4"].std(),
        "1984 to 2007": growth.loc["1984Q1":"2007Q4"].std(),
    }
)
quarters_of_falling_output = (growth.loc[:"1983Q4"] < 0).sum(), (growth.loc["1984Q1":"2007Q4"] < 0).sum()

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1966Q2":"2007Q4", ["United Kingdom", "Australia", "Canada"]]
```
{% endcapture %}
{% include ft-chart.html id="gm-countries" src="/assets/data/article-charts.json" label="Standard deviation of quarterly real GDP growth in the United States, the United Kingdom, Canada, Australia and Japan before 1984 and from 1984 to 2007, and over the previous 20 quarters" code=code_countries mcp="What was the quarterly growth of real GDP on the previous quarter of the United States, the United Kingdom, Canada, Australia and Japan up to the fourth quarter of 2007, and what is its standard deviation per country up to the fourth quarter of 1983 and from the first quarter of 1984 to the fourth quarter of 2007?" %}

**In Britain, Canada and Australia growth calmed down in the same years.**

Britain and Australia saw their swings roughly halve, much like the United States. Japan fits less well. Its swings also became a little smaller after 1984, but around a far lower average. Growth slowed sharply after its bubble in property and shares burst at the start of the 1990s, and output fell much more often than before.

That it happened in several countries at once narrows down the explanations. In his speech Bernanke listed three.[^bernanke] The first is that the economy itself had changed. Firms managed their inventories, the goods they keep in stock, better, which is what McConnell and Perez-Quiros pointed to, and more of the economy was in services and less in manufacturing.

The second is better monetary policy, the way the central bank sets interest rates. Richard Clarida, Jordi Galí and Mark Gertler estimated that from 1979 the Federal Reserve met a rise in inflation with an even larger rise in its interest rate. Before then it had raised the rate by less and let inflation run.[^cgg] Bernanke leaned towards this one. The third is plain luck. James Stock and Mark Watson found that the shocks hitting the economy, from oil prices and productivity, had simply become smaller, and they gave luck most of the credit.[^sw] How five central banks responded to one later rise in prices is compared in [one inflation shock and five policy responses](/articles/macroeconomic-indicators-finance-toolkit). The data here show when the swings shrank. They can't say how much of the credit each explanation deserves, and the economists who built models for it never agreed.

## Investors and Households Took the Calm at Its Word

A steadier economy did not make for a steadier stock market. The stock market and household borrowing, from the 1950s until the calm ended:

{% capture code_markets %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the monthly change of the S&P Composite and its standard deviation in the two periods
monthly_change = shiller["Price"].pct_change()
standard_deviations = monthly_change.loc["1950-01":"1983-12"].std(), monthly_change.loc["1984-01":"2007-12"].std()
rolling = monthly_change.rolling(60).std().loc["1954-12":"2007-12"]


# the largest fall from a high within each period
def largest_fall(first, last):
    price = shiller.loc[first:last, "Price"]
    return (price / price.cummax() - 1).min()


falls = largest_fall("1950-01", "1983-12"), largest_fall("1984-01", "2007-12")

# credit to households as a share of GDP
household_debt = economics.get_credit_to_gdp_ratio(countries=["United States"], borrowers="households")
household_debt.index = household_debt.index.astype(str)
household_debt = household_debt.loc["1950Q1":"2007Q4"]
```
{% endcapture %}
{% include ft-chart.html id="gm-markets" src="/assets/data/article-charts.json" label="Standard deviation of the monthly change of the S&P Composite over 60 months from 1954 to 2007, and US household debt as a share of GDP from 1950 to 2007" code=code_markets mcp="What was the BIS credit to households as a share of GDP of the United States in the fourth quarter of 1983 and the fourth quarter of 2007, and in Robert Shiller's US stock market data what is the standard deviation of the monthly change of the S&P Composite price over January 1950 to December 1983 and over January 1984 to December 2007?" %}

**Share prices swung as much after 1984 as before, and investors paid far more for them.**

The crash of October 1987, the largest one-day fall in the history of the American stock market, came right in the middle of the calm. The fall after the internet bubble burst in 2000 was as deep as the long slide in share prices of 1973 and 1974. So the risk an investor in shares carried did not shrink with the risk in the economy, while the price investors paid for shares went up. In 1984 share prices stood at about ten times the average yearly profits of the decade before. By 2007 that multiple was more than two and a half times as high. Steadier profits and lower interest rates can justify part of that. My reading is that the high price also left less room for disappointment, although the data can't prove it.

Households drew their own conclusion from the calm. Their debt went from about half of a year's GDP, the value of everything the country produces, in 1983 to almost a full year's GDP in 2007. The economist Hyman Minsky had argued since the 1970s that stability invites exactly this, because income that looks dependable gets borrowed against. The debt reached its highest point at the end of 2007, and the recession that followed started the next month.

## Then and Now: The Calm Came Back After 2008

The recession of 2008 and 2009, which grew out of the American housing market and the debt behind it, is usually taken as the end of the Great Moderation. In the growth figures it looks more like an interruption. American growth from the financial crisis to the end of 2025:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["United States"])
growth.index = growth.index.astype(str)
growth = growth["United States"]

after_2007 = growth.loc["2008Q1":"2025Q4"]
standard_deviation_2010_2019 = growth.loc["2010Q1":"2019Q4"].std()
largest_falls = growth.nsmallest(3)
largest_rises = growth.nlargest(3)

# the standard deviation over the previous 20 quarters
rolling = growth.rolling(20).std().loc["1954Q4":"2025Q4"]
lowest = rolling.idxmin(), rolling.min()
end_of_2025 = rolling.loc["2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="gm-then-now" src="/assets/data/article-charts.json" label="Quarterly growth of US real GDP from 2008 to 2025, and its standard deviation over the previous 20 quarters from 1954 to 2025" code=code_then_now mcp="What was the quarterly growth of real GDP of the United States on the previous quarter from the first quarter of 2008 to the fourth quarter of 2025, what is its standard deviation over the first quarter of 2010 to the fourth quarter of 2019 and over the first quarter of 2021 to the fourth quarter of 2025, and which three quarters from 1947 to 2025 had the largest fall?" %}

**The calmest five years in the whole series came right before the largest fall.**

The fall at the end of 2008, when the collapse of Lehman Brothers set off a run on money market funds as investors rushed to take their money out, was the deepest in fifty years. The decade after it had no recession at all. Then, in the spring of 2020, the economy was shut down to stop the coronavirus, and output fell by about 8% in a single quarter, the largest fall since the series started in 1947. Output then bounced back almost as much in the next quarter.

Those two quarters kept the standard deviation over the previous five years high until early 2025. Once they dropped out of that window, it fell back as quickly as it had jumped. In the fourth quarter of 2025 it was 0.5%, about as calm as in the Great Moderation itself.

For anyone who uses past swings as a measure of risk, two things follow. A long calm says nothing certain about what comes next, as 2008 and 2020 both showed. And while a calm lasts, the warning signs are in what people build on it. Before 2007 that was household debt, and at the end of 2019 share prices were again high against profits. During a calm I would watch debt and share prices against profits more closely than growth itself, because they show what people have come to rely on. A note of caution is due here: these series show that debt and prices rose during the calm, and they can't show that the calm caused it.

[^volcker]: [Federal Reserve History, Volcker's announcement of anti-inflation measures, October 1979](https://www.federalreservehistory.org/essays/anti-inflation-measures){:target="_blank"}
[^mpq]: [Margaret McConnell and Gabriel Perez-Quiros, American Economic Review, 2000](https://ideas.repec.org/a/aea/aecrev/v90y2000i5p1464-1476.html){:target="_blank"}
[^bernanke]: [Ben Bernanke, "The Great Moderation", remarks of 20 February 2004](https://www.federalreserve.gov/boarddocs/speeches/2004/20040220/){:target="_blank"}
[^cgg]: [Richard Clarida, Jordi Galí and Mark Gertler, Quarterly Journal of Economics, 2000](https://ideas.repec.org/a/oup/qjecon/v115y2000i1p147-180..html){:target="_blank"}
[^sw]: [James Stock and Mark Watson, NBER Working Paper 9127, 2002](https://ideas.repec.org/p/nbr/nberwo/9127.html){:target="_blank"}

### Data and method

**Source:** the OECD's Quarterly National Accounts for real GDP of the United States (from 1947), Japan and Australia (from 1960) and Canada (from 1961), and the Office for National Statistics for the United Kingdom (from 1955), all to the fourth quarter of 2024 and for the United States to the fourth quarter of 2025 in the last chart; the OECD's monthly consumer price indices from 1955; the [business cycle dates](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"} of the National Bureau of Economic Research; [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its earnings and the 10-year government bond yield; and the Bank for International Settlements' credit to households as a share of GDP.

**How the series is built:** growth is the change of seasonally adjusted real GDP on the previous quarter and is not annualised, so it is about a quarter of the rate the Bureau of Economic Analysis headlines. A recession month is one between an NBER peak and trough, counted from the month after the peak. Inflation is the change of the consumer price index on the same month a year earlier. Shiller's index is the monthly average of daily closing prices.

**What I did to it:** I took the standard deviation of quarterly growth over 1950 to 1983, 1984 to 2007 and 2010 to 2019, and over a moving window of 20 quarters, which ends in the fourth quarter of 2025 for where it stands. For the other four economies the first period starts where their series start. I counted a quarter as a recession quarter when it holds at least one recession month, to compare the remaining quarters between periods. For inflation and share prices the moving window is 60 months. The break at 1984 is the one McConnell and Perez-Quiros estimated and I did not test for it again.

**Limits:** these are the national accounts as revised up to 2024, and the figures of the time were different. The standard deviation depends on where the periods are cut: starting the first one in 1960 gives 1.1% instead of 1.2%. Monthly averages of share prices understate the swings within a month, in both periods alike. The series show when the swings became smaller, and they don't tell policy, structure and luck apart.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Margaret McConnell and Gabriel Perez-Quiros, "[Output Fluctuations in the United States: What Has Changed since the Early 1980's?](https://ideas.repec.org/a/aea/aecrev/v90y2000i5p1464-1476.html){:target="_blank"}" (American Economic Review, 2000), which dates the break to the first quarter of 1984. James Stock and Mark Watson, "[Has the Business Cycle Changed and Why?](https://ideas.repec.org/p/nbr/nberwo/9127.html){:target="_blank"}" (NBER Working Paper 9127, 2002), where the name comes from and luck gets most of the credit. Ben Bernanke, "[The Great Moderation](https://www.federalreserve.gov/boarddocs/speeches/2004/20040220/){:target="_blank"}" (remarks of 20 February 2004), the case for better monetary policy.

{% include ft-charts-script.html %}
