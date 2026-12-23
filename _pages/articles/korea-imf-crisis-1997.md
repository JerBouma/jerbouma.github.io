---
title: "Korea's 1997 IMF Crisis: The Won Lost Half Its Value"
seo_title: "Korea IMF Crisis 1997: Why the Won Fell by Half"
date: 2030-03-12 15:00:00 +0100
last_modified_at: 2028-11-07
permalink: /articles/korea-imf-crisis-1997
excerpt: "In the autumn of 1997 South Korea, one of the fastest-growing economies in the world, ran out of dollars within weeks and had to ask the IMF for help."
description: "The Korea IMF crisis of 1997 in data: the won lost 50.5% in 36 trading days, interest rates reached 23.1%, GDP fell 6.7% in a quarter and unemployment hit 8.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a generation South Korea had grown faster than almost any other country. In the autumn of 1997 its banks found out how little stood behind the won."
cover:
  image: /assets/images/articles/korea-imf-crisis-1997/cover.jpg
  alt: "The pale stone main building of the Bank of Korea in Seoul, with a columned porch and a small dome on the roof, and glass office towers behind it under a blue sky."
  credit: "The Bank of Korea's old main building in Seoul, 3 January 2007, photo by Kaflan, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_Korea_20070103.jpg"
  position: "50% 45%"
  creator: "Kaflan"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1997 South Korea had good reason to feel safe. For most of the decade its economy had grown by close to 9% a year, its companies sold ships, cars and computer chips all over the world, and its government owed very little. When a currency crisis broke out in Thailand that July and spread to its neighbours, Korea looked like a country watching from a distance.

By December the won was in free fall and the government had asked the International Monetary Fund for help. This is the story of how a country that looked so strong ran out of dollars, what the rescue cost Koreans, and why the next scare, in 2008, ended so differently.

## Korea Came Late to Asia's Crisis

Thailand let the baht float on 2 July 1997, and within weeks the Indonesian rupiah was falling as well. The won hardly moved at first. It was a managed currency, which means that the Bank of Korea kept it within a narrow range against the dollar. In the autumn it began to slide, and in December the slide turned into a collapse:

{% capture code_won %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes won per dollar, so a higher number is a weaker won
won = rates["South Korea"].dropna()

four_years = won.loc["1996-01-02":"1999-12-30"]
to_2025 = won.loc["1996-01-02":"2025-12-31"]
the_fall = won.loc["1997-10-01":"1998-03-31"]

# the share of its dollar value that the won lost between 31 October and 23 December 1997
loss = 1 - won.loc["1997-10-31"] / won.loc["1997-12-23"]
trading_days = list(won.index).index("1997-12-23") - list(won.index).index("1997-10-31")
end_of_2025 = won.loc["2025-12-31"]
largest_moves = won.pct_change().abs().nlargest(5)

# the dollar value of the won, the baht and the rupiah with 30 June 1997 at 100
neighbours = 1 / rates[["South Korea", "Thailand", "Indonesia"]]
neighbours = neighbours.loc["1997-01-02":"1998-12-31"].dropna(how="all").ffill()
neighbours = neighbours / neighbours.loc["1997-06-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="kr-won" src="/assets/data/article-charts.json" label="Won per US dollar, daily from 1996 to 1999, from 1996 to 2025 and from October 1997 to March 1998, and the dollar value of the won, the Thai baht and the Indonesian rupiah in 1997 and 1998" code=code_won mcp="What was the daily BIS exchange rate of South Korea against the US dollar from 1 October 1997 to 31 March 1998, on which day was it highest, what was it on 31 December 2025, and how did the exchange rates of South Korea, Thailand and Indonesia against the US dollar change between 30 June 1997 and 31 December 1998?" %}

**Within two months a won bought only half as many dollars as before.**

Korea came late, but it ended up in the same place. At the end of October the baht and the rupiah had already lost a third or more of their dollar value, while the won had barely started to fall. By the turn of the year the won had fallen about as far as the baht. Foreign banks that had just lost money in Bangkok and Jakarta looked again at what Korean banks owed them, and they did not like what they saw.

The won never went back to where it had been before the crisis. At the end of 2025 a dollar cost about 1,440 won, where it had cost 890 in June 1997.

## Banks Borrowed for Months and Lent for Years

By the usual measures Korea did not look like a country in trouble. The current account, the country's balance with the rest of the world on trade and income, was in deficit, and that deficit had grown in 1996. It was still smaller than Mexico's before [the peso lost half its value in 1994](/articles/tequila-crisis-1994), and in 1997 it was back near its old level. The central bank's reserves, its stock of foreign currency and gold, were also larger than ever at the end of 1996:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2001-12-31")

# the current account as a share of GDP
current_account = economics.get_current_account_balance_to_gdp_ratio(countries="South Korea")
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1990":"1997"]

# total reserves including gold at the end of the year, in millions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries="South Korea")
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1990":"1997"]

# the same reserves in months of imports
import_cover = economics.get_reserves_import_cover(countries="South Korea")
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["1990":"1997"]

# real growth and government debt before the crisis
real_gdp = economics.get_gross_domestic_product(countries="South Korea", inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
average_growth = real_gdp["South Korea"].pct_change().loc["1990":"1996"].mean()

government_debt = economics.get_government_debt_to_gdp_ratio(countries="South Korea")
government_debt.index = government_debt.index.astype(str)
government_debt_1996 = government_debt.loc["1996"]
```
{% endcapture %}
{% include ft-chart.html id="kr-reserves" src="/assets/data/article-charts.json" label="Current account of South Korea as a share of GDP, total reserves at the end of each year and reserves in months of imports, 1990 to 1997" code=code_reserves mcp="What were the current account balance of South Korea as a share of GDP, its total foreign exchange reserves at the end of the year and its reserves in months of imports in each year from 1990 to 1997?" %}

**The foreign debt that fell due within a year was about three times the reserves Korea had at the end of 1996.**

The official statistics did not show how large that debt was. In its letter to the IMF in early December the government put the short-term foreign debt at about $100 billion, counting what Korean banks had borrowed through their branches abroad.[^loi] Most of it was owed by banks. They had borrowed dollars for a few months at a time and lent them on for years to the chaebol, the large family-run groups that had built Korea's industry with borrowed money. That only works as long as every loan is renewed when it falls due. During 1997 an unusual number of chaebol went bankrupt, and the lenders who had been burnt elsewhere in Asia started to ask for their money back. Reserves that paid for little more than two months of imports could not cover that.

## The Rescue Came With Very High Interest Rates

On 4 December 1997 the IMF approved a loan of about $21 billion, with more promised by the World Bank, the Asian Development Bank and a group of governments.[^imf] In return Korea promised to close the banks that could not survive, to open its financial markets to foreigners and to let interest rates rise far enough to make holding won worthwhile again. Over the winter borrowing in won became very expensive:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2001-12-31")

# the monthly average of the three-month money market rate
short_rate = economics.get_short_term_interest_rate(countries="South Korea", period="monthly")
short_rate.index = short_rate.index.astype(str)
short_rate = short_rate.loc["1996-01":"1999-12"]

# share prices with June 1997 at 100
shares = economics.get_share_prices(countries="South Korea", period="monthly")
shares.index = shares.index.astype(str)
shares = shares / shares.loc["1997-06"] * 100
shares = shares.loc["1996-01":"1999-12"]

# the change of the OECD's monthly consumer price index on the same month a year earlier
index = economics.get_consumer_price_index(countries="South Korea", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index.pct_change(12).loc["1996-01":"1999-12"]
```
{% endcapture %}
{% include ft-chart.html id="kr-rates" src="/assets/data/article-charts.json" label="Short-term interest rate, share prices and consumer price inflation in South Korea, monthly from 1996 to 1999" code=code_rates mcp="What were the monthly short-term interest rate of South Korea, the OECD share price index of South Korea and the change on a year earlier of the OECD monthly consumer price index of South Korea from January 1996 to December 1999?" %}

**From January to April 1998, borrowing for three months cost more than 20% a year.**

The loan alone did not stop the won from falling. It kept sliding for most of December, because foreign banks went on calling in their loans. On Christmas Eve the IMF brought forward part of the money,[^nb] and at a meeting at the Federal Reserve Bank of New York the American banks with the largest loans to Korean banks agreed to roll them over instead of asking for repayment.[^fedhist] Within a week the won was far above its low. My reading is that the rollover did what the loan alone could not, since it took away the reason to sell. The timing fits, but the data can't prove it.

For a lender in won, the high interest rates were a reason to stay. For Korean companies, which had grown on borrowed money, they were a bill that many could not pay, on top of dollar loans that now cost twice as much in won. Share prices lost more than half of their value by the autumn of 1998. Prices in the shops rose faster for a few months, though far less than the fall of the won would suggest.

## Workers Paid the Largest Part

Expensive money, banks that stopped lending and imports that cost twice as much reached the rest of the economy within a few months. Companies cut investment and jobs, and the worst of it came early in 1998:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2001-12-31")

# the change of real GDP on the previous quarter
growth = economics.get_gross_domestic_product_growth(countries="South Korea")
growth.index = growth.index.astype(str)

# real GDP with the third quarter of 1997 at 100
output_level = (1 + growth.loc["1997Q4":"2000Q4"]).cumprod() * 100

growth = growth.loc["1995Q1":"2000Q4"]

# the yearly change of real GDP
real_gdp = economics.get_gross_domestic_product(countries="South Korea", inflation_adjusted=True)
real_gdp.index = real_gdp.index.astype(str)
yearly_growth = real_gdp.pct_change().loc["1996":"2000"]

# the monthly unemployment rate
unemployment = economics.get_unemployment_rate(countries="South Korea", period="monthly")
unemployment.index = unemployment.index.astype(str)
average_before = unemployment.loc["1990-01":"1997-10"].mean()
unemployment = unemployment.loc["1995-01":"2000-12"]
```
{% endcapture %}
{% include ft-chart.html id="kr-economy" src="/assets/data/article-charts.json" label="Real GDP growth of South Korea on the previous quarter and its monthly unemployment rate, 1995 to 2000" code=code_economy mcp="What was the quarterly growth of real GDP of South Korea on the previous quarter from the first quarter of 1995 to the fourth quarter of 2000, and what was its monthly unemployment rate from January 1995 to December 2000?" %}

**In the first three months of 1998 the economy shrank by almost 7%.**

Unemployment is what Koreans remember the crisis for. For most of the 1990s hardly anyone who wanted a job had been without one. By the summer of 1998 the jobless rate had more than tripled, and it came down far more slowly than output recovered.

## The Country Stopped Buying

The way out started where the trouble had started, in Korea's dealings with the rest of the world:

{% capture code_recovery %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2001-12-31")

# exports and imports of goods and services in millions of US dollars
exports = economics.get_exports(countries="South Korea", usd=True)
imports = economics.get_imports(countries="South Korea", usd=True)
trade = pd.DataFrame({"Exports": exports["South Korea"], "Imports": imports["South Korea"]})
trade.index = trade.index.astype(str)
trade = trade.loc["1993":"2001"]

change_in_1998 = trade.loc["1998"] / trade.loc["1997"] - 1

current_account = economics.get_current_account_balance_to_gdp_ratio(countries="South Korea")
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1993":"2001"]

reserves = economics.get_foreign_exchange_reserves(countries="South Korea")
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1993":"2001"]
```
{% endcapture %}
{% include ft-chart.html id="kr-recovery" src="/assets/data/article-charts.json" label="Exports and imports of South Korea in US dollars, its current account as a share of GDP and its total reserves at the end of each year, 1993 to 2001" code=code_recovery mcp="What were the exports and imports of South Korea in US dollars, its current account balance as a share of GDP and its total foreign exchange reserves at the end of the year in each year from 1993 to 2001?" %}

**Imports fell by a third in 1998, and the dollars began to come back.**

Exports did not bring those dollars back. They earned fewer dollars in 1998 than the year before, because a cheaper won also meant lower dollar prices for the same goods. The current account swung to a large surplus because the country had stopped buying. Companies cut investment, households cut spending, and whatever was imported cost far more in won. That surplus rebuilt the reserves, which by the end of 2001 were three times what they had been before the crisis.

By the middle of 1999 the economy was larger than before the crisis, and in the summer of 2001 Korea repaid the last of its IMF loans ahead of schedule.[^repay] Jobs took longer. At the end of 2000 the unemployment rate was almost twice what it had been before the crisis.

## Then and Now: In 2008 Korea Had the Dollars

Eleven years later foreign banks pulled dollars out of Korea again. After Lehman Brothers went bankrupt in September 2008, in the worst weeks of the [financial crisis](/articles/lehman-brothers-2008-financial-crisis), Korean banks that had borrowed short-term dollars abroad could not renew those loans. It was the same weak spot as in 1997. The won fell again, but more slowly and not as far:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2010-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
won = rates["South Korea"].dropna()

unemployment = economics.get_unemployment_rate(countries="South Korea", period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["South Korea"]

growth = economics.get_gross_domestic_product_growth(countries="South Korea")
growth.index = growth.index.astype(str)
growth = growth["South Korea"]


def around(series, start, before, after):
    labels = list(series.index)
    position = labels.index(start)
    path = series.iloc[position - before : position + after + 1]
    return pd.Series(path.to_numpy(), index=range(-before, after + 1))


# the dollar value of the won from 60 trading days before day 0 to 320 after, day 0 at 100
won_paths = pd.DataFrame(
    {
        "From 31 October 1997": won.loc["1997-10-31"] / around(won, "1997-10-31", 60, 320) * 100,
        "From 12 September 2008": won.loc["2008-09-12"] / around(won, "2008-09-12", 60, 320) * 100,
    }
)

unemployment_paths = pd.DataFrame(
    {
        "From October 1997": around(unemployment, "1997-10", 12, 24),
        "From September 2008": around(unemployment, "2008-09", 12, 24),
    }
)

growth_paths = pd.DataFrame(
    {
        "From the third quarter of 1997": around(growth, "1997Q3", 4, 8),
        "From the third quarter of 2008": around(growth, "2008Q3", 4, 8),
    }
)

# the reserves at the end of each year, in millions of US dollars and in months of imports
reserves = economics.get_foreign_exchange_reserves(countries="South Korea")
reserves.index = reserves.index.astype(str)
import_cover = economics.get_reserves_import_cover(countries="South Korea")
import_cover.index = import_cover.index.astype(str)

# the Bank of Korea's policy rate on the days it changed
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["South Korea"].dropna().loc["2008-01-01":"2009-12-31"]
changes = policy_rate[policy_rate.diff() != 0]
```
{% endcapture %}
{% include ft-chart.html id="kr-then-now" src="/assets/data/article-charts.json" label="Dollar value of the won, unemployment rate and real GDP growth of South Korea after October 1997 and after September 2008" code=code_then_now mcp="What was the daily BIS exchange rate of South Korea against the US dollar from 20 June 2008 to 14 December 2009, on which day was it highest, what were the total foreign exchange reserves of South Korea at the end of 2007 and 2008, and what was its monthly unemployment rate from September 2007 to September 2010?" %}

**This time the won lost less than a third of its value, and far fewer people lost their jobs.**

The difference was the reserves. At the end of 2007 Korea held almost eight times as many dollars as before the crisis of 1997, and it used a good part of them in the months after Lehman. In late October the Federal Reserve also opened a line of dollars to the Bank of Korea, and the next day the won had its best day since the end of 1997.[^swap] With dollars at hand, the Bank of Korea could do the opposite of 1997 and cut its interest rate sharply over the winter.

The comparison is not clean, because in 2008 world trade collapsed, while in 1997 Korea's customers outside Asia kept buying. But the weak point was the same both times, and it is the one I would watch in any country whose banks borrow abroad: the foreign debt that falls due within a year, set against the reserves. A deficit says how much a country needs to borrow each year. That ratio says what happens when the lenders want their money back.

[^loi]: [Korea's letter of intent to the IMF, 3 December 1997](https://www.imf.org/external/np/loi/120397.htm){:target="_blank"}
[^imf]: [IMF, press release 97/55 on the stand-by credit for Korea, 4 December 1997](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9755){:target="_blank"}
[^nb]: [IMF, news brief 97/32 on the early disbursement to Korea, 24 December 1997](https://www.imf.org/en/News/Articles/2015/09/29/18/03/nb9732){:target="_blank"}
[^fedhist]: [Federal Reserve History, the Asian financial crisis](https://www.federalreservehistory.org/essays/asian-financial-crisis){:target="_blank"}
[^repay]: [IMF, news brief 01/82 on Korea's early repayment, August 2001](https://www.imf.org/en/News/Articles/2015/09/29/18/03/nb0182){:target="_blank"}
[^swap]: [Federal Reserve, swap lines with four central banks, 29 October 2008](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081029b.htm){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1985 to 2010, and the won up to 31 December 2025 for the second tab of the first chart; the OECD's monthly short-term interest rate, share price index, consumer price index and unemployment rate and its quarterly real GDP growth, 1990 to 2010; the World Bank's total reserves including gold and reserves in months of imports, which come from the IMF's International Financial Statistics, 1990 to 2010; and the current account, exports, imports, real GDP and government debt of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2010.

**How the series is built:** the exchange rate is one quote of won per dollar for each trading day. The short-term interest rate and the share price index are monthly averages. GDP growth is the change of seasonally adjusted real GDP on the quarter before, not annualised. Reserves are the total at the end of the year.

**What I did to it:** I took the inverse of the exchange rate where I needed the dollar value of the won, the baht and the rupiah and rebased it to 30 June 1997, 31 October 1997 and 12 September 2008. Days without a quote in one of the three currencies carry the previous one. I rebased share prices to June 1997, calculated inflation as the change of the index on the same month a year earlier, built the level of output from the quarterly growth rates with the third quarter of 1997 at 100, and converted reserves, exports and imports from millions of dollars to dollars.

**Limits:** reserves on one day a year hide how low they were in December 1997, and the total counts money that could not be used at once. Short-term foreign debt is not in these datasets: the $100 billion is the estimate in Korea's letter of intent of 3 December 1997. The amounts of the credits and the events of 24 December 1997 come from the sources in the notes. Monthly averages of the interest rate are lower than the highest daily rates. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Steven Radelet and Jeffrey Sachs, "[The Onset of the East Asian Financial Crisis](https://ideas.repec.org/p/nbr/nberwo/6680.html){:target="_blank"}" (NBER Working Paper 6680, 1998), an early diagnosis that puts the withdrawal of short-term foreign loans at the centre. Ajai Chopra, Kenneth Kang, Meral Karasulu, Hong Liang, Henry Ma and Anthony Richards, "[From Crisis to Recovery in Korea: Strategy, Achievements, and Lessons](https://ideas.repec.org/p/imf/imfwpa/2001-154.html){:target="_blank"}" (IMF Working Paper 01/154, 2001), the IMF staff's own review of the programme. Korea's [letter of intent of 3 December 1997](https://www.imf.org/external/np/loi/120397.htm){:target="_blank"}, with the full list of what the government promised.

{% include ft-charts-script.html %}
