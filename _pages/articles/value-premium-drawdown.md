---
title: "The Value Premium and Its Long Drought"
seo_title: "Value Premium Drawdown: Cheap Stocks vs Expensive Since 1926"
date: 2027-01-14 15:00:00 +0100
last_modified_at: 2027-01-14
permalink: /articles/value-premium-drawdown
excerpt: "One dollar in the US value premium of June 1926 was worth $50.35 at the end of 2006 and $21.21 in September 2020, a fall of 57.9% in almost 14 years. Over the 99 years to the end of 2025 cheap shares beat expensive ones by 4.2% a year."
description: "Cheap US shares beat expensive ones by 4.2% a year from 1926 to 2025. The drawdown of the value premium between 2006 and 2020 was 57.9%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "Shares that are cheap against their book value beat expensive ones for 80 years, which a whole style of investing was built on, and then trailed them for almost 14 years."
key_points:
  - "Between July 1926 and December 2025 US shares with a high book value for the price returned 4.2% a year more than shares with a low one, a difference too large to be chance."
  - "From its high of December 2006 to September 2020 that premium lost 57.9%, deeper and longer than any earlier fall, and at the end of 2025 it was still 36.3% below the high. Cheap shares returned 3.6% a year in those 165 months and expensive ones 10.7%."
  - "In the 35 years after the sample of Fama and French the premium was 2.2% a year. That could simply be chance, and so could the difference with the 5.1% in their sample."
cover:
  image: /assets/images/articles/value-premium-drawdown/cover.jpg
  alt: "Black-and-white photograph of six women in kimonos bending over a low table covered with folded cloth at a rummage sale in Tokyo, with patterned kimonos hanging on a line behind them."
  credit: "Rummage sale, Tokyo, Bain News Service, no known copyright restrictions (Library of Congress, George Grantham Bain Collection)"
  link: "https://commons.wikimedia.org/wiki/File:Rummage_sale,_Tokyo_LCCN2014713235.jpg"
  position: "50% 10%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Between July 1926 and December 2025 US shares with a high book value for their price returned 4.2% a year more than shares with a low one. This is the value premium of the textbooks, and it came with long losses: one dollar put into it at the end of June 1926 was worth $50.35 at the end of December 2006 and $21.21 in September 2020, a fall of 57.9% in almost 14 years.

Did the value premium disappear after 2006? The data to the end of 2025 can't settle that. In the 35 years after the sample of the article that made the premium famous it was 2.2% a year, which could simply be chance, and so could the difference with the higher average in that sample. Value is a building block of factor funds and style benchmarks, and both assume a premium that took 80 years to earn and was under water for the 19 years after.

Cheap shares still made money during the fall, only much less than expensive ones. The test covers one definition of cheap, book value against price, and portfolios on paper before costs, so it doesn't show what a value fund earned. I use the daily returns of Kenneth French's six portfolios formed on size and book-to-market from July 1926 to December 2025, and his value factor for the developed markets outside the United States from July 1990.

## Cheap Shares Beat Expensive Ones by 4.2% a Year

Benjamin Graham and David Dodd already argued in Security Analysis (1934) for buying shares below what the business is worth, and [Sanjoy Basu](https://doi.org/10.1111/j.1540-6261.1977.tb01979.x){:target="_blank"} showed in 1977 that shares with a low price for their earnings returned more than the capital asset pricing model allows. The measure used here comes from Eugene Fama and Kenneth French. In [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"} (1992) they found that the book value of a company divided by its market value explained the returns of US shares between July 1963 and December 1990 where beta did not, and in [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (1993) they turned it into a factor called HML, for high minus low.

The factor is a paper portfolio. Every June all US shares are sorted on book-to-market, and the portfolio buys the 30% with the highest ratio, the cheap or value shares, and sells the 30% with the lowest, the expensive or growth shares. It does that for small and for large companies and takes the average. The value of one dollar in that portfolio, and in the second tab its average return per decade:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market (the value-weighted returns come first in the file)
six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the value of one dollar, the average return per year with its t-value, and the average per decade
value_of_one_dollar = (1 + premium).cumprod()
average_per_year = premium.mean() * 12
t_value = premium.mean() / (premium.std() / np.sqrt(len(premium)))
per_decade = premium.groupby(premium.index.year // 10 * 10).mean() * 12
```
{% endcapture %}
{% include ft-chart.html id="vp-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the US value premium, June 1926 to December 2025, and the average return per year of the premium per decade" code=code_growth mcp="What was the compound growth rate per year of the Russell 1000 Value fund IWD and of the Russell 1000 Growth fund IWF between January 2001 and December 2025?" %}

**Over the 1,194 months cheap shares returned 4.2% a year more than expensive ones.** Over the full 99 years that difference is too large to be chance. It also came without much help from the market, because the portfolio buys as much as it sells.

The second tab shows how unevenly it arrived. The premium was 9.6% a year in the 1940s and 7.9% in both the 1970s and the 2000s. It was close to zero in the 1990s and 2.3% a year below zero in the 2010s, the only decade in the data in which expensive shares won.

## The Fall From 2006 Was the Deepest and the Longest: 57.9%

A premium of 4.2% a year with a volatility of 12.3% has to fall from time to time, and it did so from the start. How far the value of that dollar stood below its earlier high in every month, and in the second tab the return over the ten years before each month:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market (the value-weighted returns come first in the file)
six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the fall below the earlier month-end high
value_of_one_dollar = (1 + premium).cumprod()
fall_from_high = value_of_one_dollar / value_of_one_dollar.cummax() - 1

high, low = value_of_one_dollar.loc[:"2020-09"].idxmax(), fall_from_high.idxmin()
deepest_fall = fall_from_high.min()
fall_at_end = fall_from_high.iloc[-1]

# the compound return per year over the ten years before each month
ten_year_return = ((value_of_one_dollar / value_of_one_dollar.shift(120)) ** (1 / 10) - 1).dropna()
periods_below_zero = (ten_year_return < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="vp-falls" src="/assets/data/article-charts.json" label="Fall of the US value premium below its earlier high, June 1926 to December 2025, and its return per year over the ten years before each month" code=code_falls mcp="What were the returns per calendar year of the Russell 1000 Value fund IWD and of the Russell 1000 Growth fund IWF from 2007 to 2025?" %}

**From December 2006 to September 2020 the premium lost 57.9%, and at the end of December 2025 it was still 36.3% below its high.** The deepest fall before that was 43.7%, between August 1933 and March 1935, and the premium was back at its high two years later. The best-known one is the 39.9% between May 1998 and February 2000, during [the dot-com bubble](/articles/dot-com-bubble-2000), which was made up within a year.

A fall of about 40% had happened twice before, so what sets 2006 apart is mostly its length. The five deepest earlier falls took between 4 and 55 months to reach their low, and this one took 165. Mandates are often judged over ten years. In the second tab the return of the premium over ten years was below zero in 148 of the 1,075 ten-year periods in the data, and all but four of those end in April 2012 or later.

## Cheap Shares Returned 3.6% a Year and Expensive Ones 10.7%

Value shares still made money during that fall of 57.9%. The premium is a difference, so it also falls when cheap shares rise by less than expensive ones. The return of the four portfolios behind the premium and of the market, during the fall and in the 80 years before it:

{% capture code_sides %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market (the value-weighted returns come first in the file)
six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the market, from the Fama/French factors
factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").loc[:"2025-12-31"]
market = monthly(factors["Mkt-RF"] + factors["RF"])


def compound(returns):
    return (1 + returns).prod() ** (12 / len(returns)) - 1


# the compound return per year of each portfolio during the fall and in the 80 years before it
portfolios = six[["SMALL HiBM", "BIG HiBM", "SMALL LoBM", "BIG LoBM"]].assign(Market=market, Cheap=cheap, Expensive=expensive)
sides = pd.DataFrame({
    "Jan 2007 to Sep 2020": portfolios.loc["2007-01":"2020-09"].apply(compound),
    "Jul 1926 to Dec 2006": portfolios.loc["1926-07":"2006-12"].apply(compound),
})

# the same for the months after the low of September 2020
since_the_low = portfolios.loc["2020-10":].apply(compound)
```
{% endcapture %}
{% include ft-chart.html id="vp-sides" src="/assets/data/article-charts.json" label="Compound return per year of cheap and expensive US shares, small and large, and of the market, from January 2007 to September 2020 and from July 1926 to December 2006" code=code_sides mcp="What was the compound growth rate per year of the Russell 1000 Value fund IWD, the Russell 1000 Growth fund IWF and SPY between January 2007 and September 2020?" %}

**Between January 2007 and September 2020 the cheap portfolios returned 3.6% a year and the expensive ones 10.7%.** The market returned 9.2% a year in those months. Before 2007 the order was the other way around, with 14.7% a year for cheap shares against 9.5% for expensive ones.

Cheap shares returned about 11 percentage points a year less than they had before 2007, and expensive shares a little more than before, led by large expensive companies with 12.2% a year. [Robert Arnott, Campbell Harvey, Vitali Kalesnik and Juhani Linnainmaa](https://doi.org/10.1080/0015198X.2020.1842704){:target="_blank"} (2021) put most of the fall down to expensive shares getting more expensive against cheap ones, and they add that book value misses the intangible assets many of those companies are built on. That is their reading, and the returns here can't confirm it because they only show which side moved.

The order turned again after the low. From October 2020 to December 2025 the cheap portfolios returned 22.5% a year and the expensive ones 12.5%, which made up part of the fall. It is a short period, and a lead like that over five years could still be chance.

## After the 1992 Article the Premium Held for 16 More Years

A common explanation for a faded anomaly is that it was published. David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that the returns of 97 published patterns were 26% lower after the sample of the study and 58% lower after its publication. The premium before, during and after the sample of Fama and French, with the years after it split at the high of December 2006, next to the premium among small and among large companies:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market (the value-weighted returns come first in the file)
six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the premium among small and among large companies
small = six["SMALL HiBM"] - six["SMALL LoBM"]
large = six["BIG HiBM"] - six["BIG LoBM"]


def t_value(returns):
    return returns.mean() / (returns.std() / np.sqrt(len(returns)))


# before, during and after the sample of Fama and French (1992), with the years after it split at the high of 2006
periods = {}
for start, end in [("1926-07", "1963-06"), ("1963-07", "1990-12"), ("1991-01", "2006-12"), ("2007-01", "2025-12")]:
    periods[f"{start} to {end}"] = {
        "Value premium": premium.loc[start:end].mean() * 12,
        "t-value": t_value(premium.loc[start:end]),
        "Small companies": small.loc[start:end].mean() * 12,
        "Large companies": large.loc[start:end].mean() * 12,
    }
periods = pd.DataFrame(periods).T

# the whole period after the sample, with its 95% interval and its difference with the sample
after = premium.loc["1991-01":]
after_per_year, after_t_value = after.mean() * 12, t_value(after)
half_width = 1.96 * after.std() / np.sqrt(len(after)) * 12
interval = (after_per_year - half_width, after_per_year + half_width)
sample = premium.loc["1963-07":"1990-12"]
t_value_of_difference = (sample.mean() - after.mean()) / np.sqrt(sample.var() / len(sample) + after.var() / len(after))
```
{% endcapture %}
{% include ft-chart.html id="vp-periods" src="/assets/data/article-charts.json" label="Average return per year of the US value premium in four periods between July 1926 and December 2025, and the same for small and for large companies" code=code_periods mcp="What loading on the value factor HML does the Fama and French model give for the Russell 1000 Value fund IWD and the Russell 1000 Growth fund IWF, with 2001 to 2025 taken as one period?" %}

**In the 16 years after the sample of Fama and French ended, the premium was 6.8% a year, higher than the 5.1% in the sample.** It was 5.5% a year in the 37 years before their sample begins, which they had not looked at. The article did not end the premium, which held from January 1991 to December 2006 and then turned to 1.7% a year below zero between 2007 and 2025.

Taken together, the 35 years after the sample come to 2.2% a year. The premium moves so much from month to month that an average of that size could simply be chance, and the same goes for the difference with the 5.1% of the sample. The data fits a premium that is gone as well as one that never changed. Fama and French came to the same conclusion in [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"} (2021): the average was much lower in the second half of their data, and the volatility of the monthly returns kept them from rejecting that the expected premium had stayed the same.

The other two bars show that the premium was larger among small companies in every period, for example 9.5% a year against about 4% among large ones between 1991 and 2006. Over the 35 years after the sample the premium among large companies was 0.4% a year, and that is where most of the money in a value fund is.

## The Average Leans on Where the Series Stops

The result also depends on the market it is measured in, which is the sensitivity check of this article. If the fall after 2006 were something markets do in general, it should show up outside the United States too. The premium in the United States next to the developed markets outside it from July 1990, and in the second tab four markets before and after December 2006:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market (the value-weighted returns come first in the file)
six = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "6_Portfolios_2x3_daily_CSV.zip")
six = monthly(six[~six.index.duplicated(keep="first")].loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the sensitivity check: French's HML factor of three regions outside the United States, in US dollars
files = {
    "Developed ex US": "Developed_ex_US_3_Factors_Daily_CSV.zip",
    "Europe": "Europe_3_Factors_Daily_CSV.zip",
    "Japan": "Japan_3_Factors_Daily_CSV.zip",
}
regions = pd.DataFrame({"United States": premium.loc["1990-07":]})
for name, file in files.items():
    regions[name] = monthly(obtain_fama_and_french_dataset(KEN_FRENCH_URL + file).loc[:"2025-12-31"]["HML"])

value_of_one_dollar = (1 + regions).cumprod()
fall_from_high = value_of_one_dollar / value_of_one_dollar.cummax() - 1
deepest_fall = fall_from_high.min()
fall_at_end = fall_from_high.iloc[-1]

table = pd.DataFrame({
    "Jul 1990 to Dec 2006": regions.loc[:"2006-12"].mean() * 12,
    "Jan 2007 to Dec 2025": regions.loc["2007-01":].mean() * 12,
    "Jul 1990 to Dec 2025": regions.mean() * 12,
    "t-value": regions.mean() / (regions.std() / np.sqrt(len(regions))),
})

# the second check: the average of the United States with the series stopped at the high of December 2006
to_2006 = premium.loc[:"2006-12"]
to_2006_per_year = to_2006.mean() * 12
to_2006_t_value = to_2006.mean() / (to_2006.std() / np.sqrt(len(to_2006)))
```
{% endcapture %}
{% include ft-chart.html id="vp-regions" src="/assets/data/article-charts.json" label="Value of one dollar in the value premium of the United States and of the developed markets outside it, June 1990 to December 2025, and the premium in four markets before and after December 2006" code=code_regions mcp="What loading on the value factor HML does the Fama and French model of the Developed ex US region give for the EAFE value fund EFV and the EAFE growth fund EFG, with 2006 to 2025 taken as one period?" %}

**Between July 1990 and December 2025 the premium was 5.0% a year in the developed markets outside the United States, against 2.1% in the United States.** The first is too large to be chance, while the second could simply be chance. Fama and French had found the premium in 12 of 13 markets in [Value versus Growth: The International Evidence](https://doi.org/10.1111/0022-1082.00080){:target="_blank"} (1998), and outside the United States it carried on.

It was weaker there after 2006 as well, at 3.0% a year against 7.3% before, and in Europe it was only 0.7%. The developed markets outside the United States had their own fall, of 34.5% between April 2014 and September 2020, with the low in the same month as in the United States. Together they were back at their earlier high in August 2023. Europe on its own lost 50.5% and needed until December 2025 to get back. So the drought was not only an American one, but at the end of 2025 the United States was the only one of the four markets still below its high.

The end date matters too. With the series stopped at the high of December 2006 the US premium is 5.6% a year, and with 19 more years it is 4.2%, so one fall took a quarter off an average built over 80 years. Any backtest of a factor that happens to end near a high overstates what the factor paid, and nobody knows at the time that it is a high.

Next to that, nobody could hold this portfolio as it is drawn. It sells expensive shares short, changes once a year and pays no costs, and it gives small companies the same weight as large ones. A long-only value fund keeps the market's return and only the cheap half of the premium, which between 2007 and September 2020 meant 3.6% a year against 9.2% for the market.

## What This Means for a Factor Allocation

The value premium is one of the best-documented patterns in finance, with 4.2% a year over 99 years and the same pattern in the other developed markets. It also lost 57.9% over 165 months, and a factor allocation has to be sized for that loss as much as for the average. A mandate that is reviewed on ten-year returns would have seen a negative number for value in every month from 2015 to 2025.

For anyone who sets an expected return on value, the 35 years after the sample are the uncomfortable part. A premium of 2.2% a year that could be chance supports almost any view, and another 35 years like these would not settle it either. The assumption has to come from an argument about why cheap shares should pay more, as a reward for risk or as a mistake of other investors, because the returns alone can't carry it.

The series to watch is the ten-year return of the premium next to the gap in valuation between the two sides. In December 2025 that return was 1.2% a year below zero. A ten-year return that stays below zero while expensive shares stop getting more expensive would point to cheap companies doing worse as businesses, and that would be a different finding from the one in this data. The test covers one definition of cheap, book value against price, and Kenneth French's portfolios before costs. It can't say what an earnings-based or cash-flow-based measure would have done, or whether the premium of the first 80 years comes back.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and book-to-market](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html){:target="_blank"} and of the Fama/French factors (market and one-month Treasury bill) from July 1926 to December 2025, and of the Fama/French 3 factors of Developed ex US, Europe and Japan from July 1990 to December 2025.

**How the series is built:** at the end of each June French sorts all shares on the NYSE, AMEX and NASDAQ on book-to-market, the book value of the last fiscal year divided by the market value of the December before. High is the top 30% and low the bottom 30%, with the breakpoints taken from NYSE shares, and small and large are split at the median market value of the NYSE. The portfolios are value-weighted and include shares that were later delisted. The regional factors are built the same way per region, in US dollars.

**What I did to it:** I compounded the daily returns into months. The value premium is the average of the small and the large high book-to-market portfolio minus the average of the small and the large low one, which is how HML is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly premium from the end of June 1926. A fall is measured from the highest earlier month-end value. For the regions outside the United States I used French's HML factor itself, compounded from days into months.

**Limits:** the premium is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Compounding daily returns gives monthly figures that differ slightly from French's own monthly files. The t-values and intervals use plain standard errors of the monthly returns. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that applies the same comparison to value and growth funds, because the portfolios themselves are not available through the MCP server.

**Further reading:** Eugene Fama and Kenneth French, [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"} (Journal of Finance, 1992). Eugene Fama and Kenneth French, [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"} (Review of Asset Pricing Studies, 2021), on what the weaker second half can and can't prove. Josef Lakonishok, Andrei Shleifer and Robert Vishny, [Contrarian Investment, Extrapolation, and Risk](https://doi.org/10.1111/j.1540-6261.1994.tb04772.x){:target="_blank"} (Journal of Finance, 1994), for the view that the premium comes from mistakes of investors.

{% include ft-charts-script.html %}
