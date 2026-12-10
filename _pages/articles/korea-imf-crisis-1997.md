---
title: "Korea's 1997 IMF Crisis: The Won Lost Half Its Value"
seo_title: "Korea IMF Crisis 1997: Why the Won Fell by Half"
date: 2028-11-07 15:00:00 +0100
last_modified_at: 2028-11-07
permalink: /articles/korea-imf-crisis-1997
excerpt: "Between 31 October and 23 December 1997 the South Korean won lost 50.5% of its value against the dollar. The reserves covered 2.3 months of imports while about $100 billion of foreign debt fell due within a year."
description: "The Korea IMF crisis of 1997 in data: the won lost 50.5% in 36 trading days, interest rates reached 23.1%, GDP fell 6.7% in a quarter and unemployment hit 8.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "South Korea had grown by almost 9% a year and still ran out of dollars within weeks. The data shows how little stood behind the won, what the IMF programme cost and how fast the country was out of it."
key_points:
  - "A dollar cost 970 won on 31 October 1997 and 1,960 won on 23 December, so the won lost 50.5% of its dollar value in 36 trading days."
  - "Reserves were $34.2 billion at the end of 1996, or 2.3 months of imports, while about $100 billion of foreign debt fell due within a year. The IMF approved a credit of about $21 billion on 4 December 1997."
  - "Real GDP fell 6.7% in the first quarter of 1998 and unemployment rose from 2.4% to 8.2%. Output was back above its old level in the second quarter of 1999, but unemployment was 4.3% at the end of 2000."
cover:
  image: /assets/images/articles/korea-imf-crisis-1997/cover.jpg
  alt: "The pale stone main building of the Bank of Korea in Seoul, with a columned porch and a small dome on the roof, and glass office towers behind it under a blue sky."
  credit: "The Bank of Korea's old main building in Seoul, 3 January 2007, photo by Kaflan, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_Korea_20070103.jpg"
  position: "50% 45%"
  creator: "Kaflan"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 23 December 1997 a US dollar cost 1,960 South Korean won. On 31 October it had cost 970, so in 36 trading days the won lost 50.5% of its value against the dollar.

Why did a country that had grown 8.8% a year from 1990 to 1996 run out of dollars? Its banks and companies had borrowed about $100 billion abroad that fell due within a year, and the reserves at the end of 1996 were $34.2 billion. When foreign banks stopped renewing those loans, the central bank could not supply the dollars to repay them, and on 4 December 1997 the International Monetary Fund approved a credit of about $21 billion. The episode shows that a country with a small trade deficit and almost no government debt can still be brought down by the maturity of what it owes abroad. I follow it from 1990 to 2001 with the daily exchange rates of the Bank for International Settlements, the OECD's monthly and quarterly series, the World Bank's reserve data and the Global Macro Database.

## The Won Lost 50.5% in 36 Trading Days

Before 1997 the won was a managed currency that moved little: between January 1990 and June 1997 a dollar cost between 683.5 and 898.0 won. Won per dollar from 1996 to 1999, with the months of the fall in the second tab and the won next to the Thai baht and the Indonesian rupiah in the third:

{% capture code_won %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2001-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes won per dollar, so a higher number is a weaker won
won = rates["South Korea"].dropna()

four_years = won.loc["1996-01-02":"1999-12-30"]
the_fall = won.loc["1997-10-01":"1998-03-31"]

# the share of its dollar value that the won lost between 31 October and 23 December 1997
loss = 1 - won.loc["1997-10-31"] / won.loc["1997-12-23"]
trading_days = list(won.index).index("1997-12-23") - list(won.index).index("1997-10-31")
largest_moves = won.pct_change().abs().nlargest(5)

# the dollar value of the won, the baht and the rupiah with 30 June 1997 at 100
neighbours = 1 / rates[["South Korea", "Thailand", "Indonesia"]]
neighbours = neighbours.loc["1997-01-02":"1998-12-31"].dropna(how="all").ffill()
neighbours = neighbours / neighbours.loc["1997-06-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="kr-won" src="/assets/data/article-charts.json" label="Won per US dollar, daily from 1996 to 1999 and from October 1997 to March 1998, and the dollar value of the won, the Thai baht and the Indonesian rupiah in 1997 and 1998" code=code_won mcp="What was the daily BIS exchange rate of South Korea against the US dollar from 1 October 1997 to 31 March 1998, on which day was it highest, and how did the exchange rates of South Korea, Thailand and Indonesia against the US dollar change between 30 June 1997 and 31 December 1998?" %}

**A dollar cost 970.0 won on 31 October 1997 and 1,960.0 won on 23 December, which means a won bought 50.5% fewer dollars.** Thirteen trading days of that December saw a move of more than 5%, in either direction. The largest was on 29 December, when the dollar fell 21.9% against the won, the largest one-day move of the series from 1985 to 2010.

The third tab shows that Korea came late to a crisis that was already running. Thailand had let the baht float on 2 July 1997, and by the end of October the baht had lost 37.9% of its dollar value and the rupiah 33.2%. The won had lost 8.2%. Two months later it was as low as the baht: at their lowest points the won stood at 45.4% of its value of 30 June 1997 and the baht at 44.8%. Foreign lenders who had lost money in Bangkok and Jakarta looked at what Korean banks owed them, and the next section shows what they saw.

## Reserves Covered 2.3 Months of Imports

Korea did not look like a country in trouble by the usual measures. The government's debt was 7.8% of GDP in 1996, and the weak spot was abroad. The current account, the country's balance with the rest of the world on trade and income, with the reserves in the second tab and the months of imports they paid for in the third:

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

**At the end of 1996 the reserves were $34.2 billion, enough to pay for 2.3 months of imports.** The current account deficit of that year was 3.9% of GDP, the largest of the decade, against an average of 1.5% from 1990 to 1996. That was a real deterioration, but Mexico had run a deficit of 5.4% before [the peso lost half its value in 1994](/articles/tequila-crisis-1994), and Korea's was back at 1.7% in 1997.

The number that mattered is not in these series. In its [letter of intent to the IMF](https://www.imf.org/external/np/loi/120397.htm){:target="_blank"} of 3 December 1997 the Korean government put the short-term foreign debt at an estimated $100 billion at the end of September, counting what Korean banks had borrowed through their branches abroad. Most of it was owed by banks, which had borrowed dollars for months and lent them on for years to the large industrial groups. Such a balance sheet works as long as each loan is renewed when it falls due. Several of those groups failed during 1997, the lenders had just lost money elsewhere in Asia, and the letter says the banks were having "substantial difficulties" in rolling over the debt. Reserves of a third of that amount do not last long when the loans are called in.

## The Programme Took Interest Rates to 23.1%

On 4 December 1997 the IMF [approved a stand-by credit](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr9755){:target="_blank"} of 15.5 billion special drawing rights, about $21 billion. The World Bank was ready to add up to $10 billion and the Asian Development Bank up to $4 billion, and a group of countries stood behind that with more than $20 billion, which brings the total above $55 billion. In return Korea promised to close insolvent banks, open its financial markets and, in the words of the letter, to let money market rates "rise sufficiently" to stabilise the currency. The short-term interest rate, with share prices in the second tab and consumer price inflation in the third:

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

**The short-term interest rate averaged 13.8% in October 1997 and 23.1% in January 1998.** It stayed above 20% until April. For a lender in won that was a reason to stay. For Korean companies, which had financed their growth with debt, it was a bill that many could not pay on top of dollar loans that had doubled in won.

The first agreement did not stop the fall. The won went from 1,163.0 per dollar on 4 December to 1,960.0 on the 23rd, because the foreign banks went on calling in their loans. That changed on 24 December. The IMF [brought forward a payment](https://www.imf.org/en/News/Articles/2015/09/29/18/03/nb9732){:target="_blank"} of about $2 billion, and at a meeting at the Federal Reserve Bank of New York the American banks with the largest claims on Korean banks [agreed to roll over their short-term loans](https://www.federalreservehistory.org/essays/asian-financial-crisis){:target="_blank"}. On 29 December a dollar cost 1,430.0 won. My reading is that the rollover did what the credit alone could not, since it removed the reason to sell. The data shows the timing and does not prove that.

Share prices show the cost for owners. With June 1997 at 100 the index stood at 40.8 in September 1998, a fall of 59.2% in won and far more in dollars. Inflation went from 4.2% in October 1997 to 9.5% in February 1998, which is mild for a currency that had halved, and it was below 1% a year later.

## Output Fell 6.7% in One Quarter

High interest rates, banks that stopped lending and imports at twice the price reached the rest of the economy within a few months. Real GDP growth on the previous quarter, with the unemployment rate in the second tab:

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

**Real GDP fell 6.7% in the first quarter of 1998, between a fall of 0.6% in the quarter before and one of 0.8% in the quarter after.** By the second quarter of 1998 output was 8.0% below its level of the third quarter of 1997. Over the calendar year 1998 the economy shrank 4.9%, after growth of 6.3% in 1997.

Unemployment is the part that Koreans remember the episode for. From January 1990 to October 1997 the rate had averaged 2.4%. It was 8.2% in July 1998, nine months after the won began to fall, and it came down far more slowly than output recovered.

## Imports Fell by a Third and the Dollars Came Back

The recovery started in the accounts that had caused the trouble. Exports and imports in dollars from 1993 to 2001, with the current account in the second tab and the reserves in the third:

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

**Imports fell 33.0% in 1998, from $166.9 billion to $111.8 billion, and the current account went from a deficit of 1.7% of GDP to a surplus of 10.3%.** Exports did not do it: in dollars they fell 5.7% that year, because a cheaper won also meant lower dollar prices for the same goods. The surplus came from a country that stopped buying. Companies cut investment, households cut spending, and whatever was imported cost far more in won.

That surplus is what rebuilt the reserves. They were $20.5 billion at the end of 1997, $52.1 billion a year later and $102.9 billion at the end of 2001.

Output passed its level of the third quarter of 1997 in the second quarter of 1999, and the economy grew 11.6% that year. In August 2001 the IMF announced the [early repayment of the last instalment](https://www.imf.org/en/News/Articles/2015/09/29/18/03/nb0182){:target="_blank"} of what Korea had drawn. Two things did not come back. A dollar cost 1,132.1 won at the end of 1999, where it had cost 890.0 in June 1997, and unemployment was 4.3% in December 2000, almost twice the rate of before.

## Then and Now: In 2008 the Won Fell 29.7% Without a Programme

Eleven years later foreign banks pulled dollars out of Korea again. After Lehman Brothers filed for bankruptcy on 15 September 2008, Korean banks that had borrowed short-term dollars abroad could not renew them, the same mechanism as in 1997. The dollar value of the won around both dates, with unemployment in the second tab and growth in the third:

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

**A dollar cost 1,112.5 won on 12 September 2008 and 1,583.0 on 2 March 2009, so the won lost 29.7% of its dollar value, against 50.5% in 1997.**

It also took 118 trading days to get there, where 1997 took 36, and 320 trading days after the start the won was back at 96.1% of its starting value. At the same point after October 1997 it stood at 82.5%.

The reserves explain most of the difference. Korea had $262.5 billion at the end of 2007, or 6.9 months of imports, and it spent a good part of them: at the end of 2008 it had $201.5 billion.

On 29 October 2008 the Federal Reserve [opened a swap line](https://www.federalreserve.gov/newsevents/pressreleases/monetary20081029b.htm){:target="_blank"} of up to $30 billion with the Bank of Korea, and the next day the dollar fell 9.7% against the won, the largest such move since December 1997. With dollars at hand the Bank of Korea could also do the opposite of 1997 with its interest rate, which it cut from 5.25% to 2% between October 2008 and February 2009.

The economy shows what that was worth. GDP fell 3.4% in the fourth quarter of 2008 and grew again in every quarter after it. Unemployment was 3.2% in September 2008 and 3.6% a year later. The comparison is not clean, because in 2008 world trade collapsed and in 1997 Korea's export markets outside Asia were growing. But the weak point was the same in both years, and it is the one I would watch in any country whose banks borrow abroad: the foreign debt that falls due within a year, set against the reserves. A deficit says how much a country needs to borrow each year. That ratio says what happens when lenders want their money back, and in 1997 Korea's reserves of $34.2 billion were about a third of the $100 billion that fell due.

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1985 to 2010; the OECD's monthly short-term interest rate, share price index, consumer price index and unemployment rate and its quarterly real GDP growth, 1990 to 2010; the World Bank's total reserves including gold and reserves in months of imports, which come from the IMF's International Financial Statistics, 1990 to 2010; and the current account, exports, imports, real GDP and government debt of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1990 to 2010.

**How the series is built:** the exchange rate is one quote of won per dollar for each trading day. The short-term interest rate and the share price index are monthly averages. GDP growth is the change of seasonally adjusted real GDP on the quarter before, not annualised. Reserves are the total at the end of the year.

**What I did to it:** I took the inverse of the exchange rate where I needed the dollar value of the won, the baht and the rupiah and rebased it to 30 June 1997, 31 October 1997 and 12 September 2008. Days without a quote in one of the three currencies carry the previous one. I rebased share prices to June 1997, calculated inflation as the change of the index on the same month a year earlier, built the level of output from the quarterly growth rates with the third quarter of 1997 at 100, and converted reserves, exports and imports from millions of dollars to dollars.

**Limits:** reserves on one day a year hide how low they were in December 1997, and the total counts money that could not be used at once. Short-term foreign debt is not in these datasets: the $100 billion is the estimate in Korea's letter of intent of 3 December 1997. The amounts of the credits and the events of 24 December 1997 come from the sources linked in the text. Monthly averages of the interest rate are lower than the highest daily rates. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Steven Radelet and Jeffrey Sachs, "[The Onset of the East Asian Financial Crisis](https://ideas.repec.org/p/nbr/nberwo/6680.html){:target="_blank"}" (NBER Working Paper 6680, 1998), an early diagnosis that puts the withdrawal of short-term foreign loans at the centre. Ajai Chopra, Kenneth Kang, Meral Karasulu, Hong Liang, Henry Ma and Anthony Richards, "[From Crisis to Recovery in Korea: Strategy, Achievements, and Lessons](https://ideas.repec.org/p/imf/imfwpa/2001-154.html){:target="_blank"}" (IMF Working Paper 01/154, 2001), the IMF staff's own review of the programme. Korea's [letter of intent of 3 December 1997](https://www.imf.org/external/np/loi/120397.htm){:target="_blank"}, with the full list of what the government promised.

{% include ft-charts-script.html %}
