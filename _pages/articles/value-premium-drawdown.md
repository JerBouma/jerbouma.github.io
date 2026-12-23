---
title: "The Value Premium and Its Long Drought"
seo_title: "Value Premium Drawdown: Cheap Stocks vs Expensive Since 1926"
date: 2027-04-13 15:00:00 +0200
last_modified_at: 2027-01-14
permalink: /articles/value-premium-drawdown
excerpt: "Cheap US shares beat expensive ones by about 4% a year over a century. Then the value premium lost almost three fifths of its value between 2006 and 2020, and at the end of 2025 it was still well below its high."
description: "The value premium tested on US data since 1926: cheap shares beat expensive ones by about 4% a year, then trailed them for almost 14 years after 2006."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "For 80 years, shares that are cheap against their book value beat expensive ones, and a whole style of investing was built on that. Then the cheap shares trailed for almost 14 years."
key_points:
  - "Over a century of US data, shares that are cheap against their book value beat expensive ones by about 4% a year, too much to be chance."
  - "From the end of 2006 to 2020 an investment in that lead lost almost three fifths of its value, the longest fall in the data. Cheap shares still made money in those years, but expensive ones made far more."
  - "Whether the premium is gone can't be settled yet. Since 1991 it has been small enough to be chance in the United States, while in the other developed markets it held up better."
cover:
  image: /assets/images/articles/value-premium-drawdown/cover.jpg
  alt: "Black-and-white photograph of six women in kimonos bending over a low table covered with folded cloth at a rummage sale in Tokyo, with patterned kimonos hanging on a line behind them."
  credit: "Rummage sale, Tokyo, Bain News Service, no known copyright restrictions (Library of Congress, George Grantham Bain Collection)"
  link: "https://commons.wikimedia.org/wiki/File:Rummage_sale,_Tokyo_LCCN2014713235.jpg"
  position: "50% 10%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

For most of the last century, buying cheap shares paid. Between 1926 and 2025, US shares with a high book value for their price returned about 4% a year more than shares with a low one. Book value is what the company's own accounts say it is worth, so a high book value for the price means the market pays little for what the company owns. This is the value premium of the textbooks. Then, from the end of 2006 to the autumn of 2020, an investment in that difference (buying the cheap shares and selling the expensive ones) lost almost three fifths of its value, and at the end of 2025 it had still not made that back.

Did the value premium disappear? The data to the end of 2025 can't settle that. The article that made the premium famous used data up to 1990. Since then the premium in the United States has been small enough to be chance, although outside the United States it held up better. Value is a building block of factor funds, which pick shares on a trait such as cheapness, and of style benchmarks. Both count on a premium that took 80 years to earn and has been under water, meaning below its old high, for the 19 years since.

The test covers one definition of cheap, book value against price, and portfolios on paper before costs, so it doesn't show what a value fund earned. I use the daily returns of Kenneth French's six portfolios formed on size and book-to-market from July 1926 to December 2025, and his value factor for the developed markets outside the United States from July 1990.

## Over a Century, Cheap Shares Beat Expensive Ones

Benjamin Graham and David Dodd already argued in Security Analysis (1934) for buying shares below what the business is worth, and [Sanjoy Basu](https://doi.org/10.1111/j.1540-6261.1977.tb01979.x){:target="_blank"} showed in 1977 that shares with a low price for their earnings returned more than the capital asset pricing model allows. The measure used here comes from Eugene Fama and Kenneth French. In [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"} (1992) they found that the book value of a company divided by its market value explained the returns of US shares between July 1963 and December 1990 better than beta, the usual measure of market risk, and in [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"} (1993) they turned it into a factor called HML, for high minus low.

The factor is a paper portfolio. Every June all US shares are sorted on book-to-market, and the portfolio buys the 30% with the highest ratio, the cheap or value shares, and sells the 30% with the lowest, the expensive or growth shares. It does that for small and for large companies and takes the average. Over the century that portfolio made money, but in fits and starts:

{% capture code_growth %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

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
{% include ft-chart.html id="vp-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the US value premium, June 1926 to December 2025, and the average return per year of the premium per decade" code=code_growth mcp="Using Kenneth French's six US portfolios on size and book-to-market with the long-short columns, what was the average return per year of the value premium HML in each decade from July 1926 to December 2025, and what was one dollar in it worth at the end?" %}

**Over the 99 years cheap shares returned about 4% a year more than expensive ones, too much to be chance.** The portfolio buys as much as it sells, so that return came without much help from the stock market. It arrived very unevenly, though. The best decade, the 1940s, brought close to 10% a year, the 1990s almost nothing, and the 2010s were the only decade in which expensive shares won.

## The Fall After 2006 Was the Longest in the Data

The premium moves a lot from month to month, so there were falls from the very start, and the one after 2006 lasted far longer than any before:

{% capture code_falls %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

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
{% include ft-chart.html id="vp-falls" src="/assets/data/article-charts.json" label="Fall of the US value premium below its earlier high, June 1926 to December 2025, and its return per year over the ten years before each month" code=code_falls mcp="Using Kenneth French's six US portfolios on size and book-to-market with the long-short columns, how far did the value premium HML fall below its earlier high, and what were its ten worst months between July 1926 and December 2025?" %}

**From the end of 2006 to September 2020 the premium lost almost three fifths of its value, and at the end of 2025 it was still more than a third below its high.** A fall here means how far the dollar stood below the highest value it had reached before. Falls of about 40% had happened twice before, in the 1930s and during [the dot-com bubble](/articles/dot-com-bubble-2000), and both times the premium was back at its high within two years of the bottom. This one stands apart for its length, because it took almost 14 years to reach the bottom.

Investment mandates, the instructions a fund manager works under, are often judged over ten years. In every month from 2015 to 2025, the ten years before it showed a loss for the premium, while before 2012 that had happened only for a few months around 2000.

## Cheap Shares Kept Rising, Only Far More Slowly

The premium is a difference, so it also falls when cheap shares rise by less than expensive ones. That is what happened after 2006:

{% capture code_sides %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the market, from the Fama/French factors
factors = toolkit.performance.get_factor_returns(["Mkt-RF", "SMB", "HML", "RF"]).loc[:"2025-12-31"]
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
{% include ft-chart.html id="vp-sides" src="/assets/data/article-charts.json" label="Compound return per year of cheap and expensive US shares, small and large, and of the market, from January 2007 to September 2020 and from July 1926 to December 2006" code=code_sides mcp="Using Kenneth French's six US portfolios on size and book-to-market, what was the compound growth rate per year of cheap and expensive shares, small and large, between January 2007 and September 2020?" %}

**Between 2007 and September 2020 cheap shares returned about 4% a year and expensive ones about 11%.** Before 2007 the order was the other way around. Most of the change came from cheap shares, which earned far less than before, while large expensive companies did even better than in the past.

[Robert Arnott, Campbell Harvey, Vitali Kalesnik and Juhani Linnainmaa](https://doi.org/10.1080/0015198X.2020.1842704){:target="_blank"} (2021) put most of the fall down to expensive shares getting more expensive compared with cheap ones, and they add that book value misses the intangible assets, such as patents and brands, that many of those companies are built on. That is their reading, and these returns can't confirm it, because they only show which side moved.

After the low of 2020 the order turned again, and cheap shares made up part of the lost ground. Five years is short, though, and a lead over five years could still be chance.

## The Premium Outlived the Article That Made It Famous

A common explanation for why a pattern fades is that investors learn of it once it is published and trade it away. David McLean and Jeffrey Pontiff found in [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} (2016) that the returns of 97 published patterns fell by more than half after publication. Fama and French studied the years 1963 to 1990, so the question is what the premium did after that:

{% capture code_periods %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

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
{% include ft-chart.html id="vp-periods" src="/assets/data/article-charts.json" label="Average return per year of the US value premium in four periods between July 1926 and December 2025, and the same for small and for large companies" code=code_periods mcp="Using Kenneth French's six US portfolios on size and book-to-market with the long-short columns, what was the average return per year (the monthly mean times 12) of the value premium HML in 1926 to 1963, 1963 to 1990, 1991 to 2006 and 2007 to 2025?" %}

**In the 16 years after the sample of Fama and French ended, the premium was even higher than in it.** The tide turned only at the end of 2006, and from then to 2025 expensive shares won.

Taken together, the premium averaged about 2% a year in the 35 years after their sample, less than half of what the sample showed. The premium moves so much from month to month that an average of that size could simply be chance, and so could the drop from the sample. The data fits a premium that is gone as well as one that never changed. Fama and French came to the same conclusion in [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"} (2021).

The premium was also larger among small companies than among large ones in every period. Over the 35 years after the sample it was close to zero among large companies, and that is where most of the money in a value fund is.

## Where and When You Measure It Changes the Answer

If the fall after 2006 were something markets do in general, it should show up outside the United States too:

{% capture code_regions %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


# Kenneth French's six portfolios on size and book-to-market
six = monthly(toolkit.performance.get_fama_and_french_portfolios("size_book_to_market_6").loc[:"2025-12-31"])

# the value premium: the two cheap portfolios minus the two expensive ones, as in Fama and French's HML
cheap = (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
expensive = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2
premium = cheap - expensive

# the sensitivity check: French's HML factor of three regions outside the United States, in US dollars
regions = pd.DataFrame({"United States": premium.loc["1990-07":]})
for name in ["Developed ex US", "Europe", "Japan"]:
    regions[name] = toolkit.performance.get_factor_returns("HML", region=name, period="monthly")["HML"].loc["1990-07":"2025-12"]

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
{% include ft-chart.html id="vp-regions" src="/assets/data/article-charts.json" label="Value of one dollar in the value premium of the United States and of the developed markets outside it, June 1990 to December 2025, and the premium in four markets before and after December 2006" code=code_regions mcp="Using Kenneth French's monthly value factor HML, what was the average return per year (the monthly mean times 12) in the developed markets outside the United States, in Europe and in Japan from July 1990 to December 2025?" %}

**Since 1990 the premium in the developed markets outside the United States was more than twice the US one, and too large to be chance.** Fama and French had found the premium in 12 of 13 markets in [Value versus Growth: The International Evidence](https://doi.org/10.1111/0022-1082.00080){:target="_blank"} (1998), and outside the United States it carried on.

Those markets had a drought of their own. Together they fell by about a third between 2014 and 2020, with the bottom in the same month as in the United States, and Europe on its own lost about half, over a longer stretch that started in 2009. By the end of 2025, however, the United States was the only one of the four markets still below its earlier high.

The end date matters as well. If the US series stops at its high of December 2006, the premium was 5.6% a year. Add the 19 years since then and it is 4.2%, so one fall took a quarter off an average built over 80 years. A backtest, a test of a strategy on past data, that happens to end near a high overstates what a factor paid, and nobody knows at the time that it is a high.

Next to that, nobody could hold this portfolio as it is drawn. It sells expensive shares short (it borrows them and sells them), changes once a year, pays no costs and gives small companies the same weight as large ones. A value fund that only buys shares gets the market's return plus the cheap half of the premium. Between 2007 and September 2020 that added up to about 4% a year, while the market made about 9%.

## What This Means for a Factor Allocation

The value premium is one of the best-documented patterns in finance, earned over a century and found in the other developed markets as well. It also lost almost three fifths of its value between 2006 and 2020, and a factor allocation has to be sized for that loss as much as for the average. A mandate reviewed on ten-year returns would have seen a loss for value whenever it was reviewed between 2015 and 2025.

For anyone who sets an expected return on value, the years since 1991 are the uncomfortable part. A premium that could be chance supports almost any view, and another 35 years like these would not settle it either. The assumption has to come from an argument about why cheap shares should pay more, as a reward for risk or as a mistake of other investors, because the returns alone can't carry it.

The thing to watch is the ten-year return of the premium next to the gap in valuation between cheap and expensive shares. If that return stays below zero while expensive shares stop getting more expensive, that would point to cheap companies doing worse as businesses, which is not what this data shows so far. The test covers one definition of cheap, book value against price, and Kenneth French's portfolios before costs. It can't say what a measure based on earnings or cash flow would have done, or whether the premium of the first 80 years comes back.

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the daily returns of the [6 portfolios formed on size and book-to-market](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios.html){:target="_blank"} and of the Fama/French factors (market and one-month Treasury bill) from July 1926 to December 2025, and of the Fama/French 3 factors of Developed ex US, Europe and Japan from July 1990 to December 2025.

**How the series is built:** at the end of each June French sorts all shares on the NYSE, AMEX and NASDAQ on book-to-market, the book value of the last fiscal year divided by the market value of the December before. High is the top 30% and low the bottom 30%, with the breakpoints taken from NYSE shares, and small and large are split at the median market value of the NYSE. The portfolios are value-weighted and include shares that were later delisted. The regional factors are built the same way per region, in US dollars.

**What I did to it:** I compounded the daily returns into months. The value premium is the average of the small and the large high book-to-market portfolio minus the average of the small and the large low one, which is how HML is defined. Returns per year are the average monthly return times twelve, and the growth of one dollar compounds the monthly premium from the end of June 1926. A fall is measured from the highest earlier month-end value. For the regions outside the United States I used French's HML factor itself, from his monthly files.

**Limits:** the premium is a paper portfolio that sells shares short and pays no costs, taxes or borrowing fees. Compounding daily returns gives monthly figures that differ slightly from French's own monthly files. The t-values and intervals use plain standard errors of the monthly returns. French updates the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene Fama and Kenneth French, [The Cross-Section of Expected Stock Returns](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"} (Journal of Finance, 1992). Eugene Fama and Kenneth French, [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"} (Review of Asset Pricing Studies, 2021), on what the weaker second half can and can't prove. Josef Lakonishok, Andrei Shleifer and Robert Vishny, [Contrarian Investment, Extrapolation, and Risk](https://doi.org/10.1111/j.1540-6261.1994.tb04772.x){:target="_blank"} (Journal of Finance, 1994), for the view that the premium comes from mistakes of investors.

{% include ft-charts-script.html %}
