---
title: "The Great Inflation: US Prices Tripled From 1965 to 1982"
seo_title: "What Caused Inflation in the 1970s? The Great Inflation in Data"
date: 2031-04-15 15:00:00 +0200
last_modified_at: 2029-07-31
permalink: /articles/great-inflation-1970s
excerpt: "In 1965 American prices had hardly moved for years. Over the next seventeen years they tripled, in three waves, while central banks kept money cheap."
description: "What caused inflation in the 1970s: US inflation rose from 1.0% in 1965 to 14.8% in 1980 in three waves, with policy rates below inflation in seven countries."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The oil crises of the 1970s are often blamed for the decade's inflation. The story starts years earlier, and it took a deep recession to end it."
cover:
  image: /assets/images/articles/great-inflation-1970s/cover.jpg
  alt: "Black-and-white photograph of Arthur Burns, pipe in his mouth, talking with a smiling Nelson Rockefeller, who holds a sheaf of papers, in a corridor of the White House."
  credit: "Vice President Nelson Rockefeller and Federal Reserve chairman Arthur Burns outside the Cabinet Room, 13 May 1975, White House Photographic Office, public domain (US National Archives via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Photograph_of_Vice_President_Nelson_A._Rockefeller_and_Chairman_of_the_Federal_Reserve_Board_Arthur_Burns_Talking_outside_of_the_Cabinet_Room_-_NARA_-_7582446.jpg"
  position: "50% 30%"
  creator: "White House Photographic Office"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1965 Americans had not had to think about prices for years. Prices had been rising about one percent a year since 1960, the economy was growing and Washington was spending more, both on the war in Vietnam and on the Great Society programmes at home. Over the next seventeen years that calm disappeared, first in the United States and soon in every large economy. It took a deep recession in the early 1980s to bring it back.

The usual story puts the blame on oil, and the two oil crises of 1973 and 1979 certainly made things worse. This is the longer story of how inflation got going before oil had anything to do with it, why central banks let it run and who ended up paying for it.

## It Began Before the Oil Crisis

The Great Inflation is usually dated from 1965 to 1982.[^fedgi] By the late 1960s fewer than 4% of American workers were out of a job, and with the war and the new programmes to pay for, demand kept running ahead of what the economy could produce. Prices showed it within a few years, and the rise came in waves:

{% capture code_waves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="2025-12-31")

countries = ["United States", "United Kingdom", "Japan", "Germany"]

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries=countries, period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index.pct_change(12).loc["1960-01":"1985-12"]

# the United States up to December 2025
since_1960 = index["United States"].pct_change(12).loc["1960-01":"2025-12"]
high_after_1985 = since_1960.loc["1986-01":].idxmax(), since_1960.loc["1986-01":].max()
december_2025 = since_1960.loc["2025-12"]

# the high of each wave in the United States and the low after it
united_states = inflation["United States"]
highs = [united_states.loc[first:last].max() for first, last in (("1968-01", "1972-06"), ("1972-06", "1976-12"), ("1976-12", "1985-12"))]
lows = [united_states.loc[first:last].min() for first, last in (("1969-12", "1973-06"), ("1974-12", "1978-06"))]
```
{% endcapture %}
{% include ft-chart.html id="gi-waves" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States, monthly from 1960 to 1985, in the United Kingdom, Japan and Germany, and in the United States to December 2025" code=code_waves mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United States, the United Kingdom, Japan and Germany in each month from January 1960 to December 1985, in which months did the United States reach its highest values, and what was US inflation in each month up to December 2025?" %}

**Each wave came on top of the one before, and each lull in between was higher than the last.**

The first wave owed nothing to oil. It built up through the late 1960s and eased once the economy slowed. In August 1971 President Nixon also froze wages and prices, the first time the government had done so outside wartime.[^gold] The controls were loosened in steps, and the second wave was already building when the oil embargo of October 1973 made it far worse. That autumn Arab members of OPEC stopped selling oil to the United States and other countries that had supported Israel in its war with Egypt and Syria, and the price of a barrel ended up at four times the old level.[^embargo] The third wave followed the Iranian revolution of 1979, which set off a second oil shock.[^iran] Each time inflation fell back, it fell back to a higher level, so a worker or a company that set a wage or a price in 1977 had little reason to believe it would stay low.

Set against the decades since, those years stand out. Inflation stayed far below those levels for most of the four decades after 1982, until the reopening after the pandemic and the war in Ukraine pushed it to 9.1% in the summer of 2022. In December 2025 it was 2.7%.

## Every Large Economy Went Through It

What sets these years apart is that inflation rose everywhere at once. The United Kingdom, Japan, Germany, France, Italy and Canada all had their own governments, unions and central banks, and they still went through the same thing:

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

**In all seven countries prices rose faster between 1965 and 1982 than in the ten years before or the thirteen years after.**

American prices roughly tripled over those years, and in Britain and Italy they rose to about six times their old level. Germany, with a central bank that had made stable money its first task, did best, and yet prices there more than doubled. Much of this was underway before the oil price jumped: by the autumn of 1973 American prices were already almost 50% higher than in 1965. Robert Barsky and Lutz Kilian go furthest with this point, and in their account the oil price went up partly because of the inflation. The data can't settle how much weight oil deserves, but it does show prices rising fast everywhere before the embargo.

## Money Was Cheaper Than Inflation

So what did these countries have in common? Until 1971 their currencies were tied to the dollar, and the dollar to gold. When Nixon closed the gold window in the same speech in which he froze wages, foreign governments could no longer swap their dollars for gold, and each central bank had more room to set its own course.[^gold] The central bank's interest rate minus the rise in prices over the year before, known as the real rate, shows what they did with that freedom:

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

**For most of the 1970s, borrowing at the central bank's rate cost less than the rise in prices.**

Over the years from 1973 to the autumn of 1979 the policy rate was on average below inflation in all seven countries, and in Italy it was below inflation in every single month. The Federal Reserve did raise its rate when prices rose, but it cut again as soon as the economy weakened. Arthur Burns, who chaired it from 1970 to 1978, would later say that full employment was the first priority of the public and the government at the time.[^fedgi] Athanasios Orphanides has argued that policymakers also aimed for a level of output the economy could not reach, because the estimates they had of its capacity were too high. I can't test that with these series, but they do show the outcome: money was cheap while prices were rising fast.

The cheap money ended with Paul Volcker. He became chairman of the Federal Reserve in August 1979, with inflation above 11%, and in October the Fed stopped steering the interest rate. Instead it started limiting how fast the money that banks could lend was allowed to grow. Interest rates shot up, the economy fell into recession in 1980 and again from the summer of 1981, and unemployment rose to nearly 11%.[^fedgi] Inflation came down, and for the rest of the 1980s the seven central banks kept their rates well above it.

## The Trade That Stopped Working

The idea behind cheap money was a trade-off. Economists of the 1960s read the Phillips curve, the link between low unemployment and higher inflation, as a menu: a country could have fewer people out of work if it accepted somewhat faster price rises. American unemployment and inflation show how long that menu held, and adding the two together gives a rough measure of how badly a country was doing:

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

**For a few years the trade seemed to work, and after that both went up together.**

At the end of the 1960s unemployment was low and inflation only moderately high, about what the menu promised. Then came the mid-1970s, when both stood close to 9% in the same year, a combination the menu had no place for and that became known as stagflation. Milton Friedman and Edmund Phelps had warned in the late 1960s that this would happen: once people come to expect inflation, they build it into wages and prices, and the extra jobs disappear while the inflation stays.[^friedman] The 1970s went the way they said.

## Savers and Shareholders Paid for It

For investors the damage was larger than the share index in dollars makes it look. Taking inflation out of the S&P Composite, a broad index of American shares, shows what shareholders lost, and bond buyers can be judged by what they were paid against the inflation that followed:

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

**From the end of 1968 to the summer of 1982 American shares lost almost two-thirds of their value after inflation, not counting dividends.**

In dollars the index went sideways for fourteen years, and over the same years prices nearly tripled. Company profits kept up with inflation reasonably well. What fell was the price investors were willing to pay for those profits, since a share has a hard time competing with savings accounts and bonds that pay double-digit rates.

Next to that, bonds were no shelter. Almost everyone who bought a 10-year government bond in the decade up to 1974 was paid less than prices rose over the life of the bond. By the early 1980s lenders had learned that lesson and asked for more than 15% a year, just as inflation was about to come down.

## Then and Now: Turkey Cut Rates While Prices Soared

The mechanism of the 1970s, an interest rate held far below rising inflation, came back in a pure form in Turkey. Inflation was already high when the central bank started to cut in September 2021, and the bank kept cutting for a year and a half:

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

**Turkey's central bank lowered its rate from 19% to 8.5% while inflation rose to more than 85%.**

The lira lost most of its value against the dollar over those years. Turkey also took the same way out. From the middle of 2023 the central bank raised its rate step by step to 50%, and by the end of 2024 its rate was back above inflation. I compare central banks that answered a later inflation with very different rates in [one inflation shock and five policy responses](/articles/macroeconomic-indicators-finance-toolkit).

If I had to pick one series to watch in any inflation, it would be the real policy rate, more than the rate itself. A central bank that raises its rate by less than inflation has gone up is making money cheaper, whatever the announcement says, and both the 1970s and Turkey show how long that can go on. One caution belongs with this: the real rate here looks back at past inflation, so a central bank that expects prices to slow can defend a low rate for some months, but hardly for seven years.

[^fedgi]: [Federal Reserve History, The Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^gold]: [Federal Reserve History, Nixon ends convertibility of US dollars to gold](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}
[^embargo]: [Office of the Historian, US Department of State, Oil Embargo 1973 to 1974](https://history.state.gov/milestones/1969-1976/oil-embargo){:target="_blank"}
[^iran]: [Federal Reserve History, Oil Shock of 1978 to 79](https://www.federalreservehistory.org/essays/oil-shock-of-1978-79){:target="_blank"}
[^friedman]: [Milton Friedman, The Role of Monetary Policy, American Economic Review, 1968](https://www.jstor.org/stable/1831652){:target="_blank"}

### Data and method

**Source:** the OECD's monthly consumer price indices for the United States, the United Kingdom, Germany, Japan, France, Italy and Canada, 1955 to 1995, for the United States also up to December 2025, and for Turkey, 2018 to 2024; the central bank policy rates and US dollar exchange rates of the Bank for International Settlements, daily; yearly unemployment, inflation and the misery index from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1960 to 1990; and [Robert Shiller's monthly data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"} on the S&P Composite index, its dividends and earnings, US consumer prices and the 10-year government bond yield.

**How the series is built:** inflation per month is the change of the index on the same month a year earlier. The policy rate is the one the Bank for International Settlements records for each central bank: the effective federal funds rate for the United States, Bank Rate and later the Minimum Lending Rate for the United Kingdom, official discount or lending rates for the others, and the one-week repo rate for Turkey. Germany is West Germany. Shiller's real index divides the monthly average of the S&P Composite by consumer prices.

**What I did to it:** I averaged the daily policy rates per month and subtracted the twelve-month inflation rate to get the real rate, then averaged that over January 1965 to December 1972, January 1973 to September 1979 (the month before the Federal Reserve changed its approach) and January 1983 to December 1989. The average yearly rise in prices is the compound growth between yearly averages of the index. I rebased the consumer price index to January 1965 and the share indices to December 1968, the high of the real index. For bonds I set the yield of each month against the compound yearly rise in consumer prices over the 120 months after it.

**Limits:** an official rate is not always the rate at which money was lent, in Italy and Japan in particular, where credit was also steered with quantity controls. The real rate looks back at inflation that has already happened. The bond comparison assumes the buyer held to maturity and leaves out taxes and the reinvestment of coupons. The periods are my choice and other cut-off dates move the averages, though not their sign. The series show when prices and rates moved. That cheap money was the cause is the reading of the literature below and mine, and the data fits it without proving it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Barsky and Lutz Kilian, "[Do We Really Know that Oil Caused the Great Stagflation? A Monetary Alternative](https://ideas.repec.org/p/nbr/nberwo/8389.html){:target="_blank"}" (NBER Working Paper 8389, 2001), the case that money came first and oil second. Athanasios Orphanides, "[The quest for prosperity without inflation](https://ideas.repec.org/a/eee/moneco/v50y2003i3p633-663.html){:target="_blank"}" (Journal of Monetary Economics, 2003), on policy made with estimates of the economy's capacity that were too high. Bradford DeLong, "[America's Peacetime Inflation: The 1970s](https://ideas.repec.org/h/nbr/nberch/8886.html){:target="_blank"}" (in Reducing Inflation: Motivation and Strategy, NBER, 1997), on why the memory of the Great Depression made the risk seem worth taking.

{% include ft-charts-script.html %}
