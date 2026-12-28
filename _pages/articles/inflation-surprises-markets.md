---
title: "Inflation Surprises Tested: Bonds Reacted, Stocks Rarely"
seo_title: "Inflation Surprises: How Stocks and Bonds React to CPI"
date: 2036-02-05 15:00:00 +0100
last_modified_at: 2036-02-05
permalink: /articles/inflation-surprises-markets
excerpt: "When US inflation came out higher than economists expected, Treasury yields rose on the day, most of all when inflation was above 3%. Shares reacted clearly only then, and mostly in 2022."
description: "How stocks and bonds react to CPI surprises, 2013 to 2025: Treasury yields rose on average when inflation came out above the forecast, while the S&P 500 reacted only when inflation was above 3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Once a month the US publishes its consumer prices, and a number above the forecast should hurt both bonds and shares. For bonds it did. For shares it depended on how high inflation already was."
key_points:
  - "When inflation came out higher than expected, Treasury yields rose on the day, which means bond prices fell. A cooler figure did the opposite. The moves were large only when inflation was above 3%."
  - "On average, shares fell on a hot inflation figure and rose on a cool one only when inflation was above 3%. With lower inflation the surprise made no clear difference to them."
  - "Most of the reaction of shares came in a few days of 2022. Without that year most of it disappears, while the reaction of bonds stays."
cover:
  image: /assets/images/articles/inflation-surprises-markets/cover.jpg
  alt: "Black and white photo of a 1955 supermarket in Seattle, with long aisles of shelves full of tins and packets under strip lights, balloons hanging from the ceiling and cash registers in the front."
  credit: "Unidentified supermarket interior, Seattle, 1955, Seattle Municipal Archives, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Supermarket_interior,_1955.jpg"
  position: "50% 45%"
  creator: "Seattle Municipal Archives"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 13 September 2022 the US Bureau of Labor Statistics reported that core consumer prices, which leave out food and energy, had risen 0.6% in August. Economists had expected half that. The S&P 500 fell 4.3% that day, its worst day since June 2020.

Does a hotter inflation figure than expected hurt stocks and bonds? For bonds it did: on average their yields rose on a hot figure, which means bond prices fell, and the opposite happened on a cool one, by far the most when inflation was already high. For shares it depended on inflation itself. When it was above 3%, shares fell on a hot figure and rose on a cool one, and with lower inflation the surprise made no clear difference to them. That matters for anyone who holds both, because when shares fell on a hot figure in 2022, bonds usually fell with them. I use the consumer price index (CPI) as first published, with the day of every release from 1960, and the economists' forecasts from 2013, against daily S&P 500 prices and Treasury yields to December 2025.

## Unexpected Inflation Should Hurt Both

The textbook view is clear for bonds. A bond pays a fixed amount of money, so news of higher inflation makes those payments worth less, and a central bank that fights inflation raises its rate. Both push bond prices down and their yields up. For shares it is less clear: company profits rise with prices over time, but a higher interest rate makes future profits worth less today. Eugene Fama and William Schwert found in 1977 that US shares did badly when inflation came out higher than expected, and in 1981 Schwert studied how share prices took in the monthly CPI announcement itself.[^fs] [^schwert]

The CPI is published at 8:30 in the morning New York time, before the stock market opens, so its effect shows in that day's close. For most of six decades that day was an ordinary one for shares:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome, Toolkit

# the CPI as first published comes from FRED: set a free key in the FRED_API_KEY environment variable
economics = Economics(start_date="1960-01-01", end_date="2025-12-31", point_in_time=True)

cpi = economics.get_consumer_price_index(countries="United States")
release_days = cpi.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1959-01-02", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = prices.index.astype(str)
shares = prices.astype(float).pct_change().loc["1960":]

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31", api_key="FINANCIAL_MODELING_PREP_KEY")

two_year = fixedincome.get_treasury_rates()["2 Year"]
two_year.index = two_year.index.astype(str)
two_year = two_year.diff() * 10000

# the average size of the daily move, up or down, on CPI days and other days, by decade
for name, series in [("S&P 500", shares), ("2-year yield", two_year.dropna())]:
    decade = series.index.str[:3] + "0s"
    on_cpi_day = series.index.isin(release_days)
    print(name, series.abs().groupby([decade, on_cpi_day]).mean().unstack().round(4))
```
{% endcapture %}
{% include ft-chart.html id="cpx-days" src="/assets/data/article-charts.json" label="Average daily move of the 2-year Treasury yield and the S&P 500 on CPI release days and other days, by decade" code=code_days mcp="Using the US consumer price index with point_in_time set to true, which gives the day each CPI was first published, and the daily US Treasury par yields from 2020 to 2025, how did the average absolute daily change in the 2-year Treasury yield on those release days compare with other days?" %}

**Bond yields moved clearly more on CPI days in the 1990s and from 2020, and shares hardly did until the 2020s.** From the 1960s to the 2010s the S&P 500 moved about as much on a CPI day as on any other day, also in the 1970s, when inflation reached double digits twice. From 2020 to 2025 the 2-year Treasury yield moved about two thirds more on CPI days than on other days.

My reading is that in the 1970s the Federal Reserve did not set its rate in a way that markets could tie to the monthly price figure, so the release changed little about what investors expected. The data can't prove that, it only shows that the day was an ordinary one.

## Bonds Moved With the Surprise

A large move on CPI days says that the figure mattered, not in which direction. For that you need what was expected. From April 2013 the economic calendar holds the economists' forecast for the monthly change in core CPI, so each release can be marked as hotter than expected, as expected or cooler. I also split the releases by the yearly inflation rate known that morning, which was above 3% from June 2021 to July 2024. A yield moves in basis points, hundredths of a percentage point. Bonds did what the textbook says:

{% capture code_yields %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

economics = Economics(api_key="FINANCIAL_MODELING_PREP_KEY")

calendar = economics.get_economic_calendar(start_date="2013-01-01", end_date="2025-12-31", countries="United States", events="Core Inflation Rate MoM", impact=["High", "Medium", "Low"])
calendar.index = pd.to_datetime(calendar.index.astype(str)).normalize()
calendar = calendar[calendar["Event"].str.startswith("Core Inflation Rate MoM")]

# the core CPI against the consensus, in percentage points; one record has the headline estimate and is left out
surprise = ((calendar["Actual"] - calendar["Estimate"]) * 100).round(2).dropna().drop(pd.to_datetime(["2014-11-20"]))

# the yearly inflation rate as first published, to see what was known on the morning of each release
history = Economics(start_date="2012-01-01", end_date="2025-12-31", point_in_time=True)

inflation = history.get_inflation_rate(countries="United States")["United States"]
inflation.index = pd.to_datetime(inflation.index.astype(str))

fixedincome = FixedIncome(start_date="2013-01-01", end_date="2025-12-31", api_key="FINANCIAL_MODELING_PREP_KEY")

rates = fixedincome.get_treasury_rates()
rates.index = pd.to_datetime(rates.index.astype(str))
changes = rates[["2 Year", "10 Year"]].diff() * 10000

releases = surprise.to_frame("surprise").join(changes, how="inner")
releases["inflation above 3%"] = [inflation[inflation.index < day].iloc[-1] > 0.03 for day in releases.index]
releases["release"] = pd.cut(releases["surprise"], [-1, -0.01, 0.01, 1], labels=["Cooler", "As expected", "Hotter"])

average = releases.groupby(["inflation above 3%", "release"])[["2 Year", "10 Year"]].mean().round(1)
```
{% endcapture %}
{% include ft-chart.html id="cpx-yields" src="/assets/data/article-charts.json" label="Average change in the 2-year and 10-year Treasury yields on CPI days, by core CPI against the consensus, April 2013 to October 2025" code=code_yields mcp="Using the US economic calendar, what were the expected and actual monthly changes in core CPI for each release from June 2022 to December 2022, and how much did the 2-year Treasury yield change on each of those days?" %}

**When inflation was above 3%, the 2-year yield rose by about 12 basis points on a hot figure and fell by about as much on a cool one.** With lower inflation the moves went the same way but were very small, and the 10-year yield followed the same pattern.

With inflation above 3% the 2-year yield reacted the most, because it moves with what the market expects the Federal Reserve to do over the next two years. A price figure above the forecast made a rate rise more likely, and from March 2022 to July 2023 the Fed was raising rates fast, so each figure changed that outlook by more.

## Shares Reacted Only When Inflation Was High

Shares are the less clear case, since a hot print can also say that the economy is strong. John Boyd, Jian Hu and Ravi Jagannathan found the same tension for unemployment figures: in good times the stock market read that news mainly for what it meant for interest rates, and in bad times for what it meant for profits.[^bhj] The two inflation periods answered differently:

{% capture code_stocks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(api_key="FINANCIAL_MODELING_PREP_KEY")

calendar = economics.get_economic_calendar(start_date="2013-01-01", end_date="2025-12-31", countries="United States", events="Core Inflation Rate MoM", impact=["High", "Medium", "Low"])
calendar.index = pd.to_datetime(calendar.index.astype(str)).normalize()
calendar = calendar[calendar["Event"].str.startswith("Core Inflation Rate MoM")]
surprise = ((calendar["Actual"] - calendar["Estimate"]) * 100).round(2).dropna().drop(pd.to_datetime(["2014-11-20"]))

history = Economics(start_date="2012-01-01", end_date="2025-12-31", point_in_time=True)

inflation = history.get_inflation_rate(countries="United States")["United States"]
inflation.index = pd.to_datetime(inflation.index.astype(str))

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-02", end_date="2025-12-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

releases = surprise.to_frame("surprise").join(prices.astype(float).pct_change().rename("S&P 500"), how="inner")
releases["inflation above 3%"] = [inflation[inflation.index < day].iloc[-1] > 0.03 for day in releases.index]
releases["release"] = pd.cut(releases["surprise"], [-1, -0.01, 0.01, 1], labels=["Cooler", "As expected", "Hotter"])

average = releases.groupby(["inflation above 3%", "release"])["S&P 500"].mean().round(4)
```
{% endcapture %}
{% include ft-chart.html id="cpx-stocks" src="/assets/data/article-charts.json" label="Average change in the S&P 500 on CPI days, by core CPI against the consensus, April 2013 to October 2025" code=code_stocks mcp="Using the US economic calendar, what were the expected and actual monthly changes in core CPI for each release from June 2022 to December 2022, and what was the daily return of the S&P 500 on each of those days?" %}

**With inflation above 3%, the S&P 500 fell about half a percent on the average hot figure and rose about 1% on the average cool one.** With lower inflation the surprise made no clear difference, and what little there was could simply be chance.

In 2022 that also meant shares and bonds fell on the same day. On most hot figures of that year the 2-year yield rose and the S&P 500 fell, which fits the turn that [the correlation between stocks and bonds](/articles/stock-bond-correlation) took in 2022. On those days both parts of a portfolio of shares and bonds lost money.

## A Few Days of 2022 Carried the Stock Result

The first caveat is how few days the result for shares rests on. With inflation above 3% there were only 25 hot or cool figures, and the largest moves came in 2022:

{% capture code_releases %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(api_key="FINANCIAL_MODELING_PREP_KEY")

calendar = economics.get_economic_calendar(start_date="2021-06-01", end_date="2024-07-31", countries="United States", events="Core Inflation Rate MoM", impact=["High", "Medium", "Low"])
calendar.index = pd.to_datetime(calendar.index.astype(str)).normalize()
calendar = calendar[calendar["Event"].str.startswith("Core Inflation Rate MoM")]
surprise = ((calendar["Actual"] - calendar["Estimate"]) * 100).round(2).dropna()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-06-01", end_date="2024-07-31", benchmark_ticker=None)

prices = toolkit.get_historical_data(period="daily")["Adj Close"]
prices.index = pd.to_datetime(prices.index.astype(str))

releases = surprise.to_frame("surprise").join(prices.astype(float).pct_change().rename("S&P 500"), how="inner")
releases["release"] = pd.cut(releases["surprise"], [-1, -0.01, 0.01, 1], labels=["Cooler", "As expected", "Hotter"])

# the gap between hot and cool prints, with and without 2022
for name, sample in [("all", releases), ("without 2022", releases[releases.index.year != 2022])]:
    by_release = sample.groupby("release")["S&P 500"].mean()
    print(name, round(by_release["Hotter"] - by_release["Cooler"], 4))
```
{% endcapture %}
{% include ft-chart.html id="cpx-releases" src="/assets/data/article-charts.json" label="Change in the S&P 500 on each CPI release day, June 2021 to July 2024" code=code_releases mcp="Using the US economic calendar, what were the expected and actual monthly changes in core CPI for each release in 2022, and what was the daily return of the S&P 500 on each release day?" %}

**Without 2022 most of the reaction of shares disappears, while the reaction of bonds stays.** The best day came in November 2022, when core prices rose less than expected and the S&P 500 gained 5.5%. In 2022 the Fed raised its rate seven times, so the market cared about every figure. The reaction of shares belongs to that one year more than to high inflation in general.

The second caveat is the measure of a surprise. The forecast and the actual figure are both rounded to a tenth of a point, so a small miss counts the same as a large one, and a daily close also catches other news, such as a Fed decision on the same day. Leaving those days out changes very little.

The third is the long history. Before 2013 there are no forecasts, so the earlier decades only show how large the moves were on CPI days, not whether they went the way of the surprise. Over whole years inflation did matter a great deal to shares: in years when it ran above 6%, [US shares lost money after inflation](/articles/stocks-during-inflation) on average.

## What This Means for a Stock and Bond Portfolio

From 2013 to 2025 the bond market reacted to inflation news the way the textbook says: a hotter CPI figure than expected pushed up Treasury yields on the day, and a cooler one pulled them down, most of all when inflation was above 3%. **Shares reacted to the surprise only when inflation was high, and most of that reaction came in a single year, 2022.**

For an investor that means two things. The CPI day is first of all a day for the bond market, and its effect grows with the level of inflation and how hard the Fed is pushing back. And when inflation is high and the Fed is raising rates as fast as in 2022, a hot figure can take both shares and bonds down on the same day, so bonds did not make up for the loss on shares then.

[^fs]: [Eugene F. Fama and G. William Schwert, Asset Returns and Inflation, Journal of Financial Economics 5(2), 1977](https://doi.org/10.1016/0304-405X(77)90014-9){:target="_blank"}
[^schwert]: [G. William Schwert, The Adjustment of Stock Prices to Information about Inflation, Journal of Finance 36(1), 1981](https://doi.org/10.1111/j.1540-6261.1981.tb03531.x){:target="_blank"}
[^bhj]: [John H. Boyd, Jian Hu and Ravi Jagannathan, The Stock Market's Reaction to Unemployment News: Why Bad News Is Usually Good for Stocks, Journal of Finance 60(2), 2005](https://doi.org/10.1111/j.1540-6261.2005.00742.x){:target="_blank"}

### Data and method

**Source:** the US consumer price index of the Bureau of Labor Statistics as first published, with the day of each release, from FRED's real-time archive (ALFRED), from 1960 to 2025. The economists' consensus and the reported monthly change in core CPI from the economic calendar of FinancialModelingPrep, from April 2013 to October 2025. Daily S&P 500 prices via FinancialModelingPrep from 1960 and daily Treasury par yields of the US Treasury from 1990. All data to 31 December 2025.

**How the series is built:** a CPI day is the trading day of a release; seven of the 791 releases from 1960 to 2025 fell on a day without trading and are left out. A release is hotter than expected when core CPI rose more in the month than the consensus, and cooler when it rose less, both rounded to a tenth of a point. The inflation rate used for the split is the yearly CPI inflation last published before the release day.

**What I did to it:** returns are S&P 500 price changes from the previous close, without dividends; yield changes are in basis points from the previous day. One calendar record (20 November 2014) shows the headline estimate in the core field and is left out. The December 2025 release has no monthly change, because the October prices were not collected during the government shutdown, so the test ends with the release of 24 October 2025. That leaves 140 releases, 37 of them with inflation above 3%.

**Limits:** the 3% line is mine, chosen as a round number above the Fed's 2% target. With inflation above 3% the gap between hot and cool prints is too large to be chance for both yields (t-values 6.3 for the 2-year and 4.5 for the 10-year). With inflation at or below 3% it is borderline for the 2-year (t-value 2.0) and clearer for the 10-year (2.6). For the S&P 500 it could be chance with inflation at or below 3% (t-value 1.3) and is borderline above it (t-value -2.1). With the headline CPI surprise instead of core, the result with inflation above 3% is about the same, but with lower inflation the small reaction of the 2-year yield disappears. Without 2022 the gap between hot and cool releases shrinks from 1.6 to 0.4 percentage points for the S&P 500, while the 2-year yield still moved about 19 basis points more on a hot release than on a cool one. A daily close also catches other news. Nine releases fell on the day of a Fed decision, and leaving them out changes the averages by less than a tenth of a percentage point. The period of high inflation is one episode, 2021 to 2024.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the CPI as first published and the economic calendar in its [economics module](/projects/financetoolkit/docs/economics), the Treasury yields in its fixed income module and the index prices through the Toolkit class. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Refet Gürkaynak, Brian Sack and Eric Swanson, [The Sensitivity of Long-Term Interest Rates to Economic News: Evidence and Implications for Macroeconomic Models](https://doi.org/10.1257/0002828053828446){:target="_blank"} (American Economic Review, 2005), on how far out the yield curve macro news reaches. Michael Fleming and Eli Remolona, [Price Formation and Liquidity in the U.S. Treasury Market: The Response to Public Information](https://doi.org/10.1111/0022-1082.00172){:target="_blank"} (Journal of Finance, 1999), on the minutes after an announcement. For the day before a Fed decision, see [the pre-FOMC announcement drift](/articles/pre-fomc-announcement-drift).

{% include ft-charts-script.html %}
