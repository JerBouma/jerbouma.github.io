---
title: "Do High Profit Margins Revert to the Mean?"
seo_title: "Profit Margins and Mean Reversion Since 1947"
date: 2030-02-05 15:00:00 +0100
last_modified_at: 2027-11-18
permalink: /articles/profit-margins-mean-reversion
excerpt: "Companies with a high profit margin give up part of it within ten years. The profits of the US economy as a whole kept returning to about 6% of its income until 1999, then settled near 10%, and lower taxes are a large part of the reason."
description: "Do high profit margins revert to the mean? US companies give up part of a high margin in ten years, while the profit share of the whole economy settled at a higher level after 1999. Tested from 1947 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Competition should wear down a high margin. For single companies it partly does, but the margin of the whole American economy found a new level, and taxes are a large part of the reason."
key_points:
  - "Among S&P 500 companies, those with the highest margins gave up part of their lead in ten years. On average about two fifths of the gap to the lowest margins closed."
  - "Until 1999 the profits of the whole US economy kept coming back to their average. Since 2004 they have stayed above the old highest level in every year but one, and a forecast of a return to the old average was wrong for more than twenty years."
  - "Compared with the 1950s, most of the rise in profits after tax came from a lower tax rate, while profits before tax rose only a little."
cover:
  image: /assets/images/articles/profit-margins-mean-reversion/cover.jpg
  alt: "Painting of a wide park under storm clouds, with a woman in a yellow dress high on a swing between tall trees and small groups of people watching from the grass."
  credit: "Jean-Honoré Fragonard, The Swing, about 1775 to 1780, National Gallery of Art, Washington, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Jean_Honor%C3%A9_Fragonard,_The_Swing,_c._1775-1780,_NGA_46116.jpg"
  position: "50% 85%"
  creator: "Jean-Honoré Fragonard"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In November 1999 Warren Buffett [argued in Fortune](https://fortune.com/1999/11/22/warren-buffett-on-stock-market/){:target="_blank"} that you have to be 'wildly optimistic' to believe that corporate profits can hold much above 6% of GDP for any sustained period. From 2010 to 2025 the profits of American companies after tax averaged about 10% of gross domestic income, which is GDP measured by what everyone earns. From 1947 to 1999 they had averaged about 6%.

Do high profit margins come back down? For single companies they partly do, as the theory says. For the economy as a whole they did until 1999, but then profits settled at a higher level, and anyone who forecast a return to the old average was wrong for more than twenty years. Lower taxes are a large part of the reason.

This matters because nearly every valuation assumes a profit margin, and letting a high one fall back to its average gives a much lower value than keeping it where it is. I use two sources. The first is the US national accounts from 1947 to 2025, where profits as a share of the economy's income are the profit margin of the whole economy. The second is the financial statements of S&P 500 companies from 1995 to 2025. The test says nothing about what shares will return.

## Companies Give Up Part of a High Margin

A company that earns a lot attracts competitors, who lower their prices until the extra profit is gone. A company that earns too little changes its business, is taken over or disappears. Eugene Fama and Kenneth French found in [Forecasting Profitability and Earnings](https://doi.org/10.1086/209638){:target="_blank"} in 2000 that a company's profitability closed more than a third of its distance to the average every year.

The profit margin, the part of its revenue a company keeps as profit, can be followed in the same way. I put the companies in the S&P 500 into five groups by their margin and kept those groups the same for ten years. The best ones lost much of their lead, but not all of it:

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

The companies with the highest margins in 2005 kept 22% of their revenue as profit, and ten years later about 12%, still above the middle group. Part of such a fall is simply that a very good year is rarely followed by another one.

**On average, about two fifths of the gap between the highest and the lowest margins closed in ten years.** So margins do come back, but they stop well short of the middle. A company with a high margin usually still had a relatively high one a decade later, probably because a brand, a patent or a network doesn't disappear that quickly. How much of the gap closed depended a lot on the starting year, from about half for the companies of 2005 to a sixth for those of 2010.

## The Whole Economy Reverted Too, Until 1999

What holds for single companies doesn't have to hold for all of them together. When one company takes profit from another, the total stays the same. For total profits to fall, the money has to go to employees, lenders, the government or customers.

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
{% include ft-chart.html id="pmr-share" src="/assets/data/article-charts.json" label="US corporate profits after tax as a share of gross domestic income, 1947 to 2025" code=code_share mcp="What were US corporate profits after tax as a share of gross domestic income in every year from 1947 to 2025, what was the average of 1947 to 1999, and which years were above the highest value of that period?" %}

For more than fifty years the share moved within a narrow band, between about 5% and 8% of the economy's income. Buffett's 6% came from older figures, which put these years lower than the figures used here do. So the fair test is the top of the band in today's figures, which was 8%, reached in 1965.

**Since 2004 the share has stayed above that old top in every year but 2008.** Even the financial crisis only brought it down to what would have been a very good year before 1999. In 2025 it was 11%, close to its record of 2021.

Jeremy Grantham of the asset manager GMO, a well-known believer in reversion, looked back on it in [his letter of the first quarter of 2017](https://www.gmo.com/americas/research-library/this-time-seems-very-very-different/){:target="_blank"}: 'I used to call profit margins the most dependably mean-reverting series in finance. And they were through 1997.'

## From 2000 the Old Average Was a Poor Forecast

It's easy to see afterwards that an average has moved, but a forecaster in 2005 only had the data up to 2005. So for every year I made two forecasts with only the data known then: that the share goes back to its average since 1947, or that it stays where it is. Before 2000 the average did slightly better, and after that it fell far behind:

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

Up to 1999 a forecast of a return to the average missed by less than one percentage point of the economy's income after five years, a little less than a forecast of no change. When the share was above its average, it was lower five years later in about three of every four cases.

**From 2000 the average missed by about three points, three times as much as a forecast of no change.** A share above the average fell in only about one case in three. The average known at the time did rise, but far too slowly to catch up.

A note of caution is due, because these forecasts overlap. The years from 2000 hold little more than two separate decades. This isn't proof that margins have stopped reverting. The share may well be moving around a new average, between about 9% and 11% since 2010, but nobody could have known that level in 2000. The same thing happened to [the level the CAPE ratio returns to](/articles/cape-ratio-predictive-power).

## Since the 1950s It Was Tax, Since the 1980s Profits

Where did the larger share come from? Profits after tax can rise because companies earn more, or because they pay less tax on what they earn. Over the long run the tax rate moved far more than profits before tax did:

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

Profits before tax were only a little higher from 2010 to 2025 than in the 1950s. The tax rate on them, the part of profits that goes to the government, fell from almost half to about a sixth. **Compared with the 1950s, about four fifths of the rise after tax comes from the lower tax rate.**

Starting from the 1980s, the answer turns around. Profits before tax were unusually low then, and their recovery explains about three quarters of the rise. Grantham puts most of it down to lower real interest rates combined with more debt, and he also mentions monopoly power. This data can't choose between them.

The tax rate needs a closer look, though. [S corporations](https://www.bea.gov/help/faq/317){:target="_blank"} pay no federal corporate tax, because their owners pay income tax on the profit, but they are counted in these profits. So part of the lower rate is tax that moved from the company to its owners. Next to that, these profits include what American companies earn abroad.

## Before Tax, the Average Never Worked Well

If margins had really been the most dependable series in finance up to the 1990s, the same test should work before tax as well, because competition pushes down prices whatever the tax rate is. Even before 2000 it did not:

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

**Even up to 1999, a forecast of no change beat the average before tax.** Profits before tax fell from the 1950s to the 1980s, but the tax rate fell as well. The two largely cancelled out, which is why the share after tax looked so stable.

It is also a trap to call any margin above its average too high. That average depends on the first year, the tax rate and which companies are counted, and a high share can fall without a single company doing worse, for example when a tax rate goes up.

Another one is to treat profits as a share of GDP as if they were the margin of a share index. The S&P 500 has moved towards software and health care, which have high margins, so its margin can rise even when no company changes its own.

## What This Means for a Margin Assumption

For a single company, letting a very high margin come down part of the way fits the data, and letting it fall all the way to the average in ten years doesn't. Because the result moved so much with the starting year, a range is safer than one number.

For the whole market, the choice of the average decides the outcome. A return from the 11% of 2025 to the old average of 1947 to 1999 within ten years would take more than 5% a year off the growth of profits, and it also assumes the old tax rates. A return to the average of 2010 to 2025 would take off less than 1% a year.

I would therefore forecast profits before tax and the tax rate separately, as the first depends on competition and wages and the second on politics. Buffett's argument that a share of the economy can't keep growing holds, and it also limits [how long earnings can outgrow the economy](/articles/earnings-growth-vs-gdp-growth) and [how far the value of companies can rise against GDP](/articles/buffett-indicator-market-cap-to-gdp). But it doesn't say at which level the growth stops. If profits before tax fell below 10% of the economy's income outside a recession, which didn't happen between 2010 and 2025, that would be the first sign that the old average is coming back.

### Data and method

**Source:** corporate profits and gross domestic income are from the national accounts of the US Bureau of Economic Analysis, yearly from 1947 to 2025. The company margins come from annual statements via FinancialModelingPrep, from 1995 to 2025, with the members of the S&P 500 at the end of 1995, 2000, 2005, 2010 and 2015.

**How the series is built:** profits are those of all US corporations, with the adjustments for inventories and depreciation, so that a gain on old stock doesn't count as profit. Gross domestic income is the sum of all income earned in the country and equals GDP apart from a small statistical difference. A company's net profit margin is its net income divided by its revenue.

**What I did to it:** the tax rate is one minus profits after tax divided by profits before tax. The average used in a forecast runs from 1947 to the year of the forecast, and the forecasts start in 1956. The parts in the tax chart use logarithmic growth, so that they add up. Companies in finance and real estate are left out, because their revenue means something else. The groups use medians.

**Limits:** the national accounts are revised, so a forecaster at the time saw other figures. The company data is complete for fewer companies in the early years (197 of 489 in 1995 and 369 of 504 in 2015), and those that disappeared have no margin afterwards. If the missing ones mostly did badly, the lowest group looks better than it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which has the national accounts in its [Economics module](/projects/financetoolkit/docs/economics) and the margins in its [Ratios module](/projects/financetoolkit/docs/ratios). The Python button on each chart shows the code and the MCP button a question that returns the data behind it, for the first chart with four of the companies.

**Further reading:** Eugene Fama and Kenneth French, [Forecasting Profitability and Earnings](https://doi.org/10.1086/209638){:target="_blank"} (Journal of Business, 2000). Warren Buffett and Carol Loomis, [Mr. Buffett on the Stock Market](https://fortune.com/1999/11/22/warren-buffett-on-stock-market/){:target="_blank"} (Fortune, 1999). Jeremy Grantham, [This Time Seems Very, Very Different](https://www.gmo.com/americas/research-library/this-time-seems-very-very-different/){:target="_blank"} (GMO Quarterly Letter, first quarter of 2017), with his own list of reasons for the higher margins.

{% include ft-charts-script.html %}
