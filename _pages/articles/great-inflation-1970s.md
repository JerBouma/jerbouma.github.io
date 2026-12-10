---
title: "The Great Inflation: US Prices Tripled From 1965 to 1982"
seo_title: "What Caused Inflation in the 1970s? The Great Inflation in Data"
date: 2028-04-11 15:00:00 +0200
last_modified_at: 2028-04-11
permalink: /articles/great-inflation-1970s
excerpt: "US inflation was 1.0% in January 1965 and 14.8% in March 1980, and it got there in three waves that each ended higher than the one before. By December 1982 consumer prices were 3.1 times their level of 1965, and from 1973 to 1979 central banks had kept their rates below inflation on average."
description: "What caused inflation in the 1970s: US inflation rose from 1.0% in 1965 to 14.8% in 1980 in three waves, with policy rates below inflation in seven countries."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The oil shocks get the blame for the inflation of the 1970s. The data shows prices rising for eight years before the embargo, in seven countries at once, with money that cost less than inflation."
key_points:
  - "US inflation went from 1.0% in January 1965 to 14.8% in March 1980 in three waves, with highs of 6.2%, 12.3% and 14.8% and lows that rose from 2.7% to 4.9%."
  - "From January 1973 to September 1979 the central bank's policy rate averaged less than inflation in all seven of the largest market economies, by 4.1 points in the United Kingdom and 5.8 in Italy."
  - "It ended when money became expensive: from 1983 to 1989 the policy rate averaged 2.5 to 6.1 points above inflation in the same seven countries, and it was below inflation in one month out of 588."
cover:
  image: /assets/images/articles/great-inflation-1970s/cover.jpg
  alt: "Black-and-white photograph of Arthur Burns, pipe in his mouth, talking with a smiling Nelson Rockefeller, who holds a sheaf of papers, in a corridor of the White House."
  credit: "Vice President Nelson Rockefeller and Federal Reserve chairman Arthur Burns outside the Cabinet Room, 13 May 1975, White House Photographic Office, public domain (US National Archives via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Photograph_of_Vice_President_Nelson_A._Rockefeller_and_Chairman_of_the_Federal_Reserve_Board_Arthur_Burns_Talking_outside_of_the_Cabinet_Room_-_NARA_-_7582446.jpg"
  position: "50% 30%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1965 consumer prices in the United States were 1.0% higher than a year earlier, about what they had been doing since 1960. In March 1980 they were 14.8% higher, and by December 1982 the price level stood at 3.1 times that of January 1965.

What caused the inflation of the 1970s? The oil shocks of 1973 and 1979 made it worse, but they can't have started it, because US inflation had already passed 6% in 1969 and was at 7.4% in the month before the embargo. What the seven largest market economies had in common over these years was money that cost less than inflation: from January 1973 to September 1979 the central bank's rate averaged below the rise in prices in every one of them. A central bank that lets that happen for years ends up with an inflation that takes a deep recession to remove, and savers pay for it in the meantime. I follow the period from 1960 to 1990 with the OECD's monthly consumer prices, the policy rates of the Bank for International Settlements, the Global Macro Database and Robert Shiller's data on US shares and bonds.

## Three Waves, Each Higher Than the Last

The Great Inflation is usually [dated from 1965 to 1982](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}, and in the United States it came in three waves with a pause after each. The twelve-month change of consumer prices, with three other countries in the second tab:

{% capture code_waves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

countries = ["United States", "United Kingdom", "Japan", "Germany"]

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries=countries, period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index.pct_change(12).loc["1960-01":"1985-12"]

# the high of each wave in the United States and the low after it
united_states = inflation["United States"]
highs = [united_states.loc[first:last].max() for first, last in (("1968-01", "1972-06"), ("1972-06", "1976-12"), ("1976-12", "1985-12"))]
lows = [united_states.loc[first:last].min() for first, last in (("1969-12", "1973-06"), ("1974-12", "1978-06"))]
```
{% endcapture %}
{% include ft-chart.html id="gi-waves" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly from 1960 to 1985, and in the United Kingdom, Japan and Germany" code=code_waves mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United States, the United Kingdom, Japan and Germany in each month from January 1960 to December 1985, and in which months did the United States reach its highest values?" %}

**The three waves ended at 6.2% in December 1969, 12.3% in December 1974 and 14.8% in March 1980.** The pauses matter as much as the peaks. After the first wave inflation fell back to 2.7% in June 1972, and after the second to 4.9% in December 1976, so each recovery started from a higher floor than the one before. Somebody who set a wage or a price in 1977 had seen inflation come back twice, and had little reason to assume that 4.9% would hold.

The first wave owes nothing to oil. It built up from 1965 to 1969, the years of the Vietnam war and the Great Society programmes, with unemployment below 4% from 1966. The second tab shows the same pattern elsewhere with different dates. The United Kingdom peaked at 26.9% in August 1975 and Japan at 25.0% in February 1974, while Germany never got past 7.9%.

## Prices Rose Faster in All Seven Countries

That it happened everywhere at once is what makes these years stand out. The consumer price index of three countries with January 1965 at 100, and the average yearly rise in all seven over three periods in the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

countries = ["United States", "United Kingdom", "Germany", "Japan", "France", "Italy", "Canada"]

index = economics.get_consumer_price_index(countries=countries, period="monthly", oecd_source=True)
index.index = index.index.astype(str)

# the price level with January 1965 at 100
level = index.loc["1965-01":"1982-12"]
level = level / level.iloc[0] * 100

# the average yearly rise between the yearly averages of the index
yearly_index = index.groupby(index.index.str[:4]).mean()


def yearly_rise(first, last):
    return (yearly_index.loc[last] / yearly_index.loc[first]) ** (1 / (int(last) - int(first))) - 1


periods = pd.DataFrame(
    {
        "1955 to 1965": yearly_rise("1955", "1965"),
        "1965 to 1982": yearly_rise("1965", "1982"),
        "1982 to 1995": yearly_rise("1982", "1995"),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="gi-prices" src="/assets/data/article-charts.json" label="Consumer price index of the United Kingdom, the United States and Germany from January 1965 to December 1982, and the average yearly rise in consumer prices in the seven largest market economies over three periods" code=code_prices mcp="What was the OECD monthly consumer price index of the United States, the United Kingdom, Germany, Japan, France, Italy and Canada in January 1965, September 1973 and December 1982, and how many times higher were prices in December 1982 than in January 1965 in each country?" %}

**Between 1965 and 1982 consumer prices rose 6.8% a year in the United States, against 1.6% a year in the ten years before.** The other six show the same jump, from Germany at 4.4% a year to the United Kingdom at 10.5% and Italy at 10.9%. In all seven the middle period is the fastest of the three, so this was more than one country's mistake.

The price level also puts a number on the part oil can't explain. In September 1973, the month before the embargo, US prices were already 45% above their level of January 1965, and a third of the whole rise to 1982 was behind them when measured in compound terms. Inflation in that month ran between 6.3% in Germany and 14.3% in Japan. Robert Barsky and Lutz Kilian go furthest with this point: in their account the monetary expansion of the early 1970s explains the inflation, and the oil price was partly a result of it. The chart can't settle how much weight oil deserves. It does show that prices were rising fast in all seven countries before oil moved.

## From 1973 to 1979 Money Cost Less Than Inflation

So what did the seven have in common before October 1973? Their fixed exchange rates had tied them to the dollar until President Nixon [ended its convertibility into gold](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"} on 15 August 1971, and their central banks then kept interest rates low while prices rose. The real policy rate is the central bank's rate minus the rise in consumer prices over the twelve months before, which is what short-term money cost after inflation. That rate per month for three countries, and its average in all seven over three periods in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

countries = ["United States", "United Kingdom", "Germany", "Japan", "France", "Italy", "Canada"]

index = economics.get_consumer_price_index(countries=countries, period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index.pct_change(12)

# the monthly average of each central bank's policy rate
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rates = policy_rates[countries]
policy_monthly = policy_rates.groupby(policy_rates.index.str[:7]).mean()

# the policy rate minus the rise in prices over the twelve months before
real_rate = policy_monthly - inflation
real_rate_window = real_rate.loc["1960-01":"1989-12"]

periods = pd.DataFrame(
    {
        "1965 to 1972": real_rate.loc["1965-01":"1972-12"].mean(),
        "1973 to September 1979": real_rate.loc["1973-01":"1979-09"].mean(),
        "1983 to 1989": real_rate.loc["1983-01":"1989-12"].mean(),
    }
)
months_below_zero = (real_rate.loc["1973-01":"1979-09"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="gi-real" src="/assets/data/article-charts.json" label="Central bank policy rate minus consumer price inflation in the United States, the United Kingdom and Germany, monthly from 1960 to 1989, and its average in the seven largest market economies over three periods" code=code_real mcp="What was the monthly average of the daily BIS central bank policy rate minus the change on a year earlier of the OECD monthly consumer price index for the United States, the United Kingdom, Germany, Japan, France, Italy and Canada, on average over January 1965 to December 1972, January 1973 to September 1979 and January 1983 to December 1989?" %}

**From January 1973 to September 1979 the policy rate averaged less than inflation in all seven countries, by 4.1 percentage points in the United Kingdom, 4.4 in Japan and 5.8 in Italy.** In the United States, Canada and Germany the average was just below zero. Borrowing at the central bank's rate cost nothing after inflation for the better part of seven years, and in Italy the rate was below inflation in all 81 months.

The American line shows how this went in practice. The Federal Reserve did raise its rate when inflation rose, to a monthly average of 12.9% in July 1974, but it cut as soon as the economy weakened. By February 1975 the rate was 6.2% with inflation still at 11.2%, a real rate of -5.0%. Arthur Burns chaired the Federal Reserve from January 1970 to March 1978, through the second wave and the start of the third. Athanasios Orphanides has argued that policy in these years aimed at a level of output and employment that the economy could not reach, because the estimates of its capacity that were available at the time were too high. I can't test that with these series. What they do show is the outcome, which is that money was cheapest in the years when inflation was highest.

## Unemployment Rose Along With Inflation

The reasoning behind cheap money was a trade. Economists of the 1960s read the Phillips curve as a menu on which a country could have lower unemployment if it accepted somewhat higher inflation. Unemployment and inflation in the United States per year, with the misery index, the sum of the two, for three countries in the second tab:

{% capture code_misery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

countries = ["United States", "United Kingdom", "Germany"]

unemployment = economics.get_unemployment_rate(countries=countries, period="yearly")
unemployment.index = unemployment.index.astype(str)

inflation = economics.get_inflation_rate(countries=countries, period="yearly")
inflation.index = inflation.index.astype(str)

united_states = pd.DataFrame(
    {"Unemployment rate": unemployment["United States"], "Inflation": inflation["United States"]}
).loc["1960":"1990"]

averages_1960s = united_states.loc["1960":"1969"].mean()
averages_1970_1982 = united_states.loc["1970":"1982"].mean()

# the unemployment rate plus the inflation rate
misery_index = economics.get_misery_index(countries=countries)
misery_index.index = misery_index.index.astype(str)
misery_index = misery_index.loc["1960":"1990"]
```
{% endcapture %}
{% include ft-chart.html id="gi-misery" src="/assets/data/article-charts.json" label="Unemployment rate and consumer price inflation of the United States per year from 1960 to 1990, and the misery index of the United States, the United Kingdom and Germany" code=code_misery mcp="What were the yearly unemployment rate and inflation rate of the United States from 1960 to 1990 and their averages over 1960 to 1969 and 1970 to 1982, and what was the misery index of the United States, the United Kingdom and Germany in each of those years?" %}

**US unemployment averaged 4.8% from 1960 to 1969 and 6.7% from 1970 to 1982, while inflation averaged 2.3% and then 7.8%.** The trade worked for a few years. In 1969 unemployment was 3.5% with inflation at 5.4%. After that both went up together, to 8.5% and 9.1% in 1975, which the menu had no place for. Edmund Phelps and Milton Friedman had warned in the late 1960s that the trade-off would disappear once people came to expect the inflation, and the 1970s went the way they said.

The misery index adds the two up. In the United States it averaged 7.1% in the 1960s and reached 20.7% in 1980. The United Kingdom got to 28.7% in 1975 and Germany, with the lowest inflation of the seven, to 12.0% in 1982.

## Shares Lost 63% After Inflation and Bonds Paid Less Than Prices Rose

For investors the period was worse than the index in dollars suggests. The S&P Composite in dollars and after consumer prices, with December 1968 at 100, and what a buyer of a 10-year government bond was paid against the inflation that followed in the second tab:

{% capture code_investors %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the index in dollars and after consumer prices, with December 1968 at 100
shares = shiller.loc["1965-01":"1985-12", ["Price", "Real Price", "Real Total Return Price"]]
shares = shares / shares.loc["1968-12"] * 100
low = shares["Real Price"].idxmin(), shares["Real Price"].min()

# the 10-year yield in the month of purchase next to the yearly inflation of the 120 months after it
consumer_prices = shiller["Consumer Price Index"]
next_ten_years = (consumer_prices.shift(-120) / consumer_prices) ** (1 / 10) - 1
bonds = pd.DataFrame(
    {"10-year yield at purchase": shiller["Long Interest Rate"], "Inflation over the next ten years": next_ten_years}
).loc["1955-01":"1985-12"]
bonds["Difference"] = bonds["10-year yield at purchase"] - bonds["Inflation over the next ten years"]
months_below_zero = (bonds["Difference"] < 0).sum()
```
{% endcapture %}
{% include ft-chart.html id="gi-investors" src="/assets/data/article-charts.json" label="S&P Composite index in dollars and after inflation from 1965 to 1985 with December 1968 at 100, and the 10-year government bond yield at purchase next to inflation over the following ten years, 1955 to 1985" code=code_investors mcp="In Robert Shiller's US stock market data, what were the S&P Composite price, the real price and the real total return price in December 1968 and July 1982 and how much did each change between those months, and what were the long interest rate and the consumer price index in January 1965, November 1971, January 1975 and September 1981?" %}

**In July 1982 the S&P Composite stood 2.7% above its level of December 1968 in dollars and 62.6% below it after inflation.** Consumer prices had risen to 2.7 times their level in between. Dividends made up part of it, and with those reinvested the real loss comes to 34.1%. The real index was not back above its level of December 1968 until January 1992.

Company profits kept up with prices fairly well. Real earnings per share were 11.7% lower in July 1982 than in December 1968, a small part of a 62.6% fall. The rest came from the price paid for those earnings, which went from 18.5 times to 7.8 times.

Bonds gave no shelter. A buyer of a 10-year government bond in January 1965 got a yield of 4.19%, and prices rose 5.26% a year over the ten years that followed. That stayed the case for nearly every month of purchase up to June 1974, with the worst in November 1971 at 2.8 points a year below inflation. The lenders of September 1981 had learned from that. They asked 15.32%, and inflation over the next ten years came to 3.9% a year.

## Then and Now: Turkey Cut Rates While Inflation Rose

The mechanism of the 1970s, a policy rate held under a rising inflation, came back in a pure form in Turkey. The central bank's one-week repo rate next to inflation from 2019 to 2024, with the real rate and the lira in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

index = economics.get_consumer_price_index(countries=["Turkey"], period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["Turkey"].pct_change(12)

# the one-week repo rate on each day and its monthly average
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["Turkey"].dropna()
policy_monthly = policy_rate.groupby(policy_rate.index.str[:7]).mean()

# Turkish lira per US dollar
exchange_rates = economics.get_exchange_rates(period="daily")
exchange_rates.index = exchange_rates.index.astype(str)
lira = exchange_rates["Turkey"].dropna()
lira_monthly = lira.groupby(lira.index.str[:7]).mean()

turkey = pd.DataFrame({"Inflation": inflation, "Policy rate": policy_monthly, "Lira per US dollar": lira_monthly})
turkey["Real policy rate"] = turkey["Policy rate"] - turkey["Inflation"]
turkey = turkey.loc["2019-01":"2024-12"]
```
{% endcapture %}
{% include ft-chart.html id="gi-then-now" src="/assets/data/article-charts.json" label="Consumer price inflation and the central bank policy rate of Turkey, monthly from 2019 to 2024, the policy rate minus inflation, and Turkish lira per US dollar" code=code_then_now mcp="What were the change on a year earlier of the OECD monthly consumer price index of Turkey and the monthly average of its daily BIS central bank policy rate in each month from January 2019 to December 2024, in which month was inflation highest, and what was the BIS exchange rate of the Turkish lira per US dollar on 22 September 2021 and 31 December 2024?" %}

**Between September 2021 and February 2023 Turkey's central bank lowered its rate from 19% to 8.5%, and inflation went from 19.3% in August 2021 to 85.5% in October 2022.** The real policy rate fell to -74.2% in November 2022 and was below zero for 37 months in a row. A dollar cost 8.6557 lira on 22 September 2021, the day before the first cut, and 35.3616 lira on 31 December 2024.

The way out was the one the seven countries took after 1979. From June 2023 to March 2024 the central bank raised its rate from 8.5% to 50%. Inflation had a second high of 75.4% in May 2024 and was 44.4% in December 2024, by which time the real rate had been above zero for four months. The seven had done the same on a smaller scale. From 1983 to 1989 their policy rates averaged between 2.5 and 6.1 points above inflation, and in those 84 months only Japan had a single month with its rate below inflation. Central banks that answered a later inflation with rates far apart are compared in [one inflation shock and five policy responses](/articles/macroeconomic-indicators-finance-toolkit).

The series I would watch in any inflation is therefore the real policy rate, more than the rate itself. A central bank that raises its rate by less than inflation has risen is making money cheaper, whatever the announcement says, and both the 1970s and Turkey show how long that can go on. The second thing to watch is the low between two waves. In the United States that floor went from 2.7% to 4.9%, and a floor that rises from one pause to the next says the inflation isn't over. One caution belongs with this: the real rate here looks back at past inflation, so a central bank that expects prices to slow can defend a low rate for some months, but hardly for seven years.


### Data and method

**Source:** the OECD's monthly consumer price indices for the United States, the United Kingdom, Germany, Japan, France, Italy and Canada, 1955 to 1995, and for Turkey, 2018 to 2024; the central bank policy rates and US dollar exchange rates of the Bank for International Settlements, daily; yearly unemployment, inflation and the misery index from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1960 to 1990; and [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its dividends and earnings, US consumer prices and the 10-year government bond yield.

**How the series is built:** inflation per month is the change of the index on the same month a year earlier. The policy rate is the one the Bank for International Settlements records for each central bank: the effective federal funds rate for the United States, Bank Rate and later the Minimum Lending Rate for the United Kingdom, official discount or lending rates for the others, and the one-week repo rate for Turkey. Germany is West Germany. Shiller's real index divides the monthly average of the S&P Composite by consumer prices.

**What I did to it:** I averaged the daily policy rates per month and subtracted the twelve-month inflation rate to get the real rate, then averaged that over January 1965 to December 1972, January 1973 to September 1979 (the month before the Federal Reserve changed its approach) and January 1983 to December 1989. The average yearly rise in prices is the compound growth between yearly averages of the index. I rebased the consumer price index to January 1965 and the share indices to December 1968, the high of the real index. For bonds I set the yield of each month against the compound yearly rise in consumer prices over the 120 months after it.

**Limits:** an official rate is not always the rate at which money was lent, in Italy and Japan in particular, where credit was also steered with quantity controls. The real rate looks back at inflation that has already happened. The bond comparison assumes the buyer held to maturity and leaves out taxes and the reinvestment of coupons. The periods are my choice and other cut-off dates move the averages, though not their sign. The series show when prices and rates moved. That cheap money was the cause is the reading of the literature below and mine, and the data fits it without proving it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barsky and Lutz Kilian, "[Do We Really Know that Oil Caused the Great Stagflation? A Monetary Alternative](https://ideas.repec.org/p/nbr/nberwo/8389.html){:target="_blank"}" (NBER Working Paper 8389, 2001), the case that money came first and oil second. Athanasios Orphanides, "[The quest for prosperity without inflation](https://ideas.repec.org/a/eee/moneco/v50y2003i3p633-663.html){:target="_blank"}" (Journal of Monetary Economics, 2003), on policy made with estimates of the economy's capacity that were too high. Bradford DeLong, "[America's Peacetime Inflation: The 1970s](https://ideas.repec.org/h/nbr/nberch/8886.html){:target="_blank"}" (in Reducing Inflation: Motivation and Strategy, NBER, 1997), on why the memory of the Great Depression made the risk seem worth taking.

{% include ft-charts-script.html %}
