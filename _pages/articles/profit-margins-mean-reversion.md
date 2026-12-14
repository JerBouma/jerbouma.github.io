---
title: "Do High Profit Margins Revert to the Mean?"
seo_title: "Profit Margins and Mean Reversion Since 1947"
date: 2027-11-18 15:00:00 +0100
last_modified_at: 2027-11-18
permalink: /articles/profit-margins-mean-reversion
excerpt: "Profits after tax averaged 6.2% of US national income from 1947 to 1999 and kept returning to that level. From 2010 to 2025 they averaged 10.2%, and a forecast of a return to the old average missed by more than three points."
description: "Mean reversion of US profit margins from 1947 to 2025: companies give up part of a high margin in ten years, while the economy's profit share moved to 10.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Competition should wear down a high margin. For single companies it partly does, but the margin of the whole American economy found a new level, and taxes are a large part of the reason."
key_points:
  - "Among S&P 500 companies, the gap between the highest and the lowest margins closed by about 40% on average in ten years, over five starting years from 1995 to 2015."
  - "Up to 1999 a high share of profits in national income fell in the next five years in 12 of 16 cases. From 2000 it fell in 6 of 19."
  - "Before tax, the 12.2% of 2010 to 2025 is not far above the 10.9% of the 1950s. The tax rate on those profits went from 46% to 16%."
cover:
  image: /assets/images/articles/profit-margins-mean-reversion/cover.jpg
  alt: "Painting of a wide park under storm clouds, with a woman in a yellow dress high on a swing between tall trees and small groups of people watching from the grass."
  credit: "Jean-Honoré Fragonard, The Swing, about 1775 to 1780, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jean_Honor%C3%A9_Fragonard,_The_Swing,_c._1775-1780,_NGA_46116.jpg"
  position: "50% 85%"
  creator: "Jean-Honoré Fragonard"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In November 1999 Warren Buffett [argued in Fortune](https://fortune.com/1999/11/22/warren-buffett-on-stock-market/){:target="_blank"} that you have to be 'wildly optimistic' to believe that corporate profits can hold much above 6% of GDP for any sustained period. From 2010 to 2025 the profits of American companies after tax averaged 10.2% of national income, against 6.2% from 1947 to 1999.

Do high profit margins come back down? For single companies they partly do, as the theory says. For the economy as a whole they did until 1999, but after that the average moved up and a forecast of a return to the old one was wrong for more than twenty years.

This matters because a valuation nearly always contains a margin. Someone who lets it fall back to its average gets a much lower value than someone who keeps it where it is. I use the national accounts from 1947 to 2025, in which the profit share is the profit margin of the whole economy, and the statements of the companies in the S&P 500 from 1995 to 2025. The test is about the margins themselves and doesn't say what shares will return.

## Companies Give Up Part of a High Margin

A company that earns a lot attracts competitors, who lower their prices until the extra profit is gone. A company that earns too little changes its business, is taken over or disappears. Eugene Fama and Kenneth French tested this in [Forecasting Profitability and Earnings](https://ideas.repec.org/a/ucp/jnlbus/v73y2000i2p161-75.html){:target="_blank"} in 2000. They measured profitability as the return on assets and found that a company moves back to the mean at about 38% a year, and faster when it's below the mean.

Profit margins can be followed in the same way. I sorted the companies in the S&P 500 by their net profit margin, made five groups and left those groups unchanged for ten years:

{% capture code_companies %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# the members at the end of each year, including those that left the index later
discovery = Discovery(api_key=API_KEY)
members = {
    year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index)
    for year in [1995, 2000, 2005, 2010, 2015]
}

toolkit = Toolkit(
    sorted(set(sum(members.values(), []))),
    api_key=API_KEY,
    start_date="1995-01-01",
    end_date="2025-12-31",
)

margins = toolkit.ratios.get_net_profit_margin().apply(pd.to_numeric, errors="coerce")
margins.columns = [int(str(column)) for column in margins.columns]
margins = margins.replace([float("inf"), float("-inf")], float("nan"))

sectors = toolkit.get_profile().loc["Sector"].dropna()
companies = sectors[~sectors.isin(["Financial Services", "Real Estate"])].index

paths, gap_closed = {}, {}
for year, tickers in members.items():
    selection = margins.index.isin(tickers) & margins.index.isin(companies)
    start = margins.loc[selection, year].dropna()
    fifth = pd.qcut(start, 5, labels=["Lowest", "Second", "Middle", "Fourth", "Highest"])

    paths[year] = margins.loc[start.index, range(year, year + 11)].groupby(fifth, observed=True).median().T
    gap = paths[year]["Highest"] - paths[year]["Lowest"]
    gap_closed[year] = 1 - gap[year + 10] / gap[year]

average_gap_closed = sum(gap_closed.values()) / len(gap_closed)
```
{% endcapture %}
{% include ft-chart.html id="pmr-companies" src="/assets/data/article-charts.json" label="Net profit margins of S&P 500 companies grouped by their margin in the first year" code=code_companies mcp="What was the net profit margin of Microsoft, Intel, Walmart and Kroger in every year from 2005 to 2015, and which of the four had the highest and the lowest margin at the start and at the end?" %}

The companies with the highest margins in 2005 kept 22.0% of their revenue as profit, and ten years later 12.4%. Those with the lowest margins went from 2.0% to 2.7%. Part of such a move is simply that a very good or very bad year is rarely followed by another one.

**Over the five starting years, the gap between the top and the bottom closed by about 40% on average in ten years.** So there is reversion, but it stops well short of the middle. A company with a high margin still had a high one a decade later, probably because a brand, a patent or a network doesn't disappear that quickly. The differences between the groups of companies are large too. Starting in 2005 about half of the gap closed, and starting in 2010 only 16%.

## The Whole Economy Reverted Too, Until 1999

What holds for single companies doesn't have to hold for all of them together. When one company takes profit from another, the total stays the same. For the total to fall, the money has to go to employees, lenders, the government or customers.

Buffett gave two reasons why that would happen. Competition keeps the share down, and a share that keeps growing would 'justifiably raise political problems', because others have to settle for less. Up to that moment the data was on his side:

{% capture code_share %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)

share = economics.get_corporate_profits(period="yearly", share_of_income=True)
share.index = share.index.year
after_tax = share["Profits After Tax"].astype(float)

average_to_1999 = after_tax.loc[1947:1999].mean()
highest_to_1999 = after_tax.loc[1947:1999].max()
average_from_2010 = after_tax.loc[2010:2025].mean()

years_above = after_tax.index[after_tax > highest_to_1999]
```
{% endcapture %}
{% include ft-chart.html id="pmr-share" src="/assets/data/article-charts.json" label="US corporate profits after tax as a share of national income, 1947 to 2025" code=code_share mcp="What were US corporate profits after tax as a share of gross domestic income in every year from 1947 to 2025, what was the average of 1947 to 1999, and which years were above the highest value of that period?" %}

For more than fifty years the share stayed between 5.1% and 8.0%. The 6% Buffett mentioned comes from the figures he had in 1999, and the statistics have been revised upwards since, so the fair comparison is with that highest value of 8.0%, from 1965.

**The share went above 8.0% in 2004 and has been there in every year up to 2025 except 2008.** Even the financial crisis only brought it down to 7.5%, which in the old days would have been a very good year. In 2025 it was 11.0%, close to the highest value of 11.1% from 2021.

Jeremy Grantham of the asset manager GMO, a well-known believer in reversion, looked back on it in [his letter of the first quarter of 2017](https://wealthtrack.com/wp-content/uploads/2018/01/This-Time-Seems-Very-Very-Different-by-Jeremy-Grantham.pdf){:target="_blank"}: 'I used to call profit margins the most dependably mean-reverting series in finance. And they were through 1997.'

## From 2000 the Old Average Missed by Three Points

It's easy to see afterwards that an average has moved. A forecaster in 2005 only had the data up to 2005. So I made two forecasts for every year, using only the data up to that year. The first says that the share returns to its average since 1947, and the second that it stays where it is:

{% capture code_forecast %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)

share = economics.get_corporate_profits(period="yearly", share_of_income=True)
share.index = share.index.year
after_tax = share["Profits After Tax"].astype(float)

# the average a forecaster could know in each year
average_known = after_tax.expanding().mean()

misses = {}
for years in [5, 10]:
    actual = after_tax.shift(-years)
    miss = pd.DataFrame({
        "Back to the average": (average_known - actual).abs(),
        "No change": (after_tax - actual).abs(),
    }).loc[1956:].dropna()
    misses[years] = pd.DataFrame({
        "Forecasts up to 1999": miss.loc[:1999 - years].mean(),
        "From 2000": miss.loc[2000:].mean(),
    }).T

# what happened in the five years after a share above the average
change = (after_tax.shift(-5) - after_tax).loc[1956:].dropna()
high = change[after_tax.loc[change.index] > average_known.loc[change.index]]
fell_before = (high.loc[:1994] < 0).sum(), len(high.loc[:1994])
fell_after = (high.loc[2000:] < 0).sum(), len(high.loc[2000:])
```
{% endcapture %}
{% include ft-chart.html id="pmr-forecast" src="/assets/data/article-charts.json" label="Average miss of two forecasts of the US profit share, before and after 2000" code=code_forecast mcp="Using US corporate profits after tax as a share of gross domestic income since 1947, what was the average up to 1990, up to 2000, up to 2010 and up to 2020, and what was the share five years after each of those years?" %}

Up to 1999 the average was the better forecast, although not by much. Over five years it missed by 0.8 percentage points and no change by 1.0. When the share was above its average, it was lower five years later in 12 of 16 cases.

**From 2000 the average missed by 3.3 points over five years and no change by 1.1.** A share above the average fell in only 6 of 19 cases. The average known at the time did rise every year, but far too slowly to catch up.

A note of caution is due, because these forecasts overlap and the years from 2000 hold little more than two separate periods of ten years. This isn't proof that margins have stopped reverting. The share may well be moving around a new average, and 2010 to 2025 looks like that, with values between 9.4% and 11.1%. But nobody could have known that level in 2000. The same thing happened to [the level the CAPE ratio returns to](/articles/cape-ratio-predictive-power).

## Since the 1950s It Was Tax, Since the 1980s Profits

Where did the larger share come from? Profits after tax can rise because companies earn more, or because they pay less tax on what they earn:

{% capture code_tax %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)

share = economics.get_corporate_profits(period="yearly", share_of_income=True)
share.index = share.index.year
before_tax = share["Corporate Profits"].astype(float)
after_tax = share["Profits After Tax"].astype(float)
tax_rate = 1 - after_tax / before_tax

# logarithms, so that the two parts add up
parts = {}
for name, (start, end) in {"1950s": (1950, 1959), "1980s": (1980, 1989)}.items():
    total = np.log(after_tax.loc[2010:2025].mean() / after_tax.loc[start:end].mean())
    profits = np.log(before_tax.loc[2010:2025].mean() / before_tax.loc[start:end].mean())
    parts[name] = {"Profits before tax": profits / total, "Lower tax rate": 1 - profits / total}

# yearly effect on profit growth of three margin assumptions, over ten years from 2025
levels = {
    "Average of 1947 to 1999": after_tax.loc[1947:1999].mean(),
    "That average before tax, with the tax rate of 2025": before_tax.loc[1947:1999].mean() * (1 - tax_rate[2025]),
    "Average of 2010 to 2025": after_tax.loc[2010:2025].mean(),
}
effect = {name: (level / after_tax[2025]) ** (1 / 10) - 1 for name, level in levels.items()}
```
{% endcapture %}
{% include ft-chart.html id="pmr-tax" src="/assets/data/article-charts.json" label="US corporate profits before and after tax, and the tax rate on them, 1947 to 2025" code=code_tax mcp="What were US corporate profits and US profits after tax, both as a share of gross domestic income, on average from 1950 to 1959, from 1980 to 1989 and from 2010 to 2025, and what tax rate follows from each pair?" %}

Before tax, companies earned 10.9% of national income in the 1950s and 12.2% from 2010 to 2025. That's higher, but the difference is small next to the one after tax. The tax rate on those profits fell from 46% to 16%. **Compared with the 1950s, about four fifths of the rise after tax comes from the lower tax rate.**

Compared with the 1980s the answer turns around. Profits before tax were then only 7.7% of national income, and their recovery explains about three quarters of the rise. Grantham puts most of it down to lower real interest rates combined with more debt, and he also mentions monopoly power. This data can't choose between them.

The tax rate also needs a closer look. [S corporations](https://www.bea.gov/help/faq/317){:target="_blank"} are companies that pay no federal corporate tax, because their owners pay income tax on the profit. They are counted in these profits, and by 2008 they earned about 27% of them. So part of the lower rate is tax that moved from the company to its owners. Next to that, American companies include the profits they earn abroad, which have little to do with prices and wages at home.

## Before Tax, the Average Never Worked Well

If margins had really been the most dependable series in finance up to the 1990s, the same test should work before tax as well, because competition pushes down prices and has nothing to do with the tax rate:

{% capture code_pretax %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)

share = economics.get_corporate_profits(period="yearly", share_of_income=True)
share.index = share.index.year
before_tax = share["Corporate Profits"].astype(float)
average_known = before_tax.expanding().mean()

misses = {}
for years in [5, 10]:
    actual = before_tax.shift(-years)
    miss = pd.DataFrame({
        "Back to the average": (average_known - actual).abs(),
        "No change": (before_tax - actual).abs(),
    }).loc[1956:].dropna()
    misses[years] = pd.DataFrame({
        "Forecasts up to 1999": miss.loc[:1999 - years].mean(),
        "From 2000": miss.loc[2000:].mean(),
    }).T
```
{% endcapture %}
{% include ft-chart.html id="pmr-pretax" src="/assets/data/article-charts.json" label="Average miss of two forecasts of the US profit share before tax, before and after 2000" code=code_pretax mcp="Using US corporate profits before tax on corporate income, with inventory and capital consumption adjustments, as a share of gross domestic income since 1947, what was the average up to 1965, up to 1985, up to 1999 and up to 2015, and what was the share ten years after each of those years?" %}

**Up to 1999 the average missed by 1.5 points over five years before tax, and no change by 1.3.** So even in the good years the average was the worse forecast. Between the 1950s and the 1980s profits before tax fell from 10.9% to 7.7% of national income, but the tax rate fell as well. The two largely cancelled out, and the share after tax looked stable because of it.

A second trap is to call any margin above its average too high. That average depends on the first year, on the tax rate in it and on which companies are counted. And a high share can fall without a single company doing worse, for example when a tax rate goes up.

The third one is to take profits as a share of GDP for the margin of an index. The S&P 500 holds large listed companies, and its mix has moved over time to software and health care, which have high margins. That changes the margin of the index even when no company changes its own.

## What This Means for a Margin Assumption

For a single company, letting a very high margin come down part of the way fits the data, and letting it fall all the way to the average in ten years doesn't. The gap closed by anything from 16% to 52% depending on the starting year, which is a good reason to use a range.

For the whole market, the choice of the average decides the outcome. Starting from the 11.0% of 2025, a return to the 6.2% of 1947 to 1999 in ten years would take 5.6% a year off the growth of profits. But that also assumes the old tax rates. With the old average before tax and the tax rate of 2025 it's 3.1% a year, and with a return to the average of 2010 to 2025 it's 0.7%.

I would therefore forecast profits before tax and the tax rate separately, as the first depends on competition and wages and the second on politics. Buffett's argument that a share of the economy can't keep growing holds, and it also limits [how long earnings can outgrow the economy](/articles/earnings-growth-vs-gdp-growth) and [how far the value of companies can rise against GDP](/articles/buffett-indicator-market-cap-to-gdp). But it doesn't say at which level the growth stops. A fall of the share before tax below 10% outside a recession, which didn't happen between 2010 and 2025, would be the first sign that the old average is coming back.

### Data and method

**Source:** corporate profits and gross domestic income are from the national accounts of the US Bureau of Economic Analysis, yearly from 1947 to 2025. The company margins come from annual statements via FinancialModelingPrep, from 1995 to 2025, with the members of the S&P 500 at the end of 1995, 2000, 2005, 2010 and 2015.

**How the series is built:** profits are those of all US corporations, with the adjustments for inventories and depreciation, so that a gain on old stock doesn't count as profit. Gross domestic income is the sum of all income earned in the country and equals GDP apart from a small statistical difference. A company's net profit margin is its net income divided by its revenue.

**What I did to it:** the tax rate is one minus profits after tax divided by profits before tax. The average used in a forecast runs from 1947 to the year of the forecast, and the forecasts start in 1956. The parts in the tax chart use logarithmic growth, so that they add up. Companies in finance and real estate are left out, because their revenue means something else. The groups use medians.

**Limits:** the national accounts are revised, so a forecaster at the time saw other figures. The company data is complete for fewer companies in the early years (197 of 489 in 1995 and 369 of 504 in 2015), and those that disappeared have no margin afterwards. If the missing ones mostly did badly, the lowest group looks better than it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the national accounts in its [Economics module](/projects/financetoolkit/docs/economics) and the margins in its [Ratios module](/projects/financetoolkit/docs/ratios). The Python button on each chart shows the code and the MCP button a question that returns the data behind it, for the first chart with four of the companies.

**Further reading:** Eugene Fama and Kenneth French, [Forecasting Profitability and Earnings](https://ideas.repec.org/a/ucp/jnlbus/v73y2000i2p161-75.html){:target="_blank"} (Journal of Business, 2000). Warren Buffett and Carol Loomis, [Mr. Buffett on the Stock Market](https://fortune.com/1999/11/22/warren-buffett-on-stock-market/){:target="_blank"} (Fortune, 1999). Jeremy Grantham, [This Time Seems Very, Very Different](https://wealthtrack.com/wp-content/uploads/2018/01/This-Time-Seems-Very-Very-Different-by-Jeremy-Grantham.pdf){:target="_blank"} (GMO Quarterly Letter, first quarter of 2017), with his own list of reasons for the higher margins.

{% include ft-charts-script.html %}
