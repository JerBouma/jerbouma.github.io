---
title: "Negative Interest Rates: Why Lenders Paid Germany to Borrow"
seo_title: "Why Negative Interest Rates Happened: Bond Yields Below Zero"
date: 2030-09-17 15:00:00 +0200
last_modified_at: 2029-03-13
permalink: /articles/negative-bond-yields
excerpt: "For eight years banks in Europe and Japan paid to keep money at the central bank, and investors paid Germany to borrow theirs. Then prices started to rise."
description: "Why negative interest rates happened: five central banks went below zero, Germany's whole yield curve followed in August 2019, and one bond lost 23.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For eight years lending money at a loss was normal in large parts of Europe and in Japan. How did that come about, and what happened to the lenders when it ended?"
cover:
  image: /assets/images/articles/negative-bond-yields/cover.jpg
  alt: "The grey stone main building of the Bank of Japan in Tokyo, with columns and a green copper roof, seen across a paved courtyard with office towers behind it."
  credit: "Bank of Japan building, Tokyo, photo by Syced, 16 August 2026, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_Japan_building_(14490).jpg"
  position: "50% 45%"
  creator: "Syced"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In August 2019 Germany could borrow money for thirty years and pay back less than it had received. On 7 August the yield on its government bonds, the return a buyer gets by holding one to the end, was below zero for every term from one year to thirty. Whoever lent to the German state on those terms and held the bond to the end knew from the first day that the money coming back would be less than the money paid in.

For most of history that would have sounded absurd, since a lender who would get back less than they lent could simply keep the cash and lose nothing. Yet for close to eight years it was normal in large parts of Europe and in Japan, first for banks that left money at the central bank and later for investors in government bonds. This is the story of how a charge on overnight money spread to loans of thirty years, why lenders went along with it, and what happened to them when prices started to rise again. I follow it from 2011 to 2022 with the policy rates of the central banks involved, the 10-year yields of 46 countries and the daily German yield curve.

## Central Banks Started to Charge for Deposits

It started in Denmark in the summer of 2012, while the euro area was in the middle of its debt crisis and investors worried whether Greece, Spain or Italy could pay their debts. Denmark ties its krone to the euro, so when the European Central Bank cut its rates that July, the Danish central bank followed and set its own deposit rate below zero.[^dn] Within four years four more central banks had done the same:

{% capture code_policy %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")
fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31")

# the policy rates in the BIS dataset
policy = economics.get_central_bank_policy_rate(period="daily")
policy.index = policy.index.astype(str)

# the rate on the deposit facility of the European Central Bank
ecb = fixed_income.get_european_central_bank_rates()
ecb.index = ecb.index.astype(str)
deposit = ecb["Deposit"].dropna()

rates = pd.DataFrame(
    {
        "Euro area (deposit facility)": deposit,
        "Switzerland": policy["Switzerland"],
        "Japan": policy["Japan"],
        "Denmark": policy["Denmark"],
        "Sweden": policy["Sweden"],
    }
)
rates = rates.loc[rates.index.isin(policy.index)].ffill().loc["2011-01-03":"2024-12-31"]

# the first and the last day below zero, and the lowest rate
below_zero = {name: (rates[name][rates[name] < 0].index[0], rates[name][rates[name] < 0].index[-1]) for name in rates}
lowest = rates.min()

# consumer prices of the euro area against the same month a year before
prices = economics.get_consumer_price_index(countries="Euro Area")["Euro Area"].dropna()
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12).loc["2014-01":"2015-03"]
```
{% endcapture %}
{% include ft-chart.html id="nby-policy" src="/assets/data/article-charts.json" label="Central bank policy rates of the euro area, Switzerland, Japan, Denmark and Sweden from 2011 to 2024" code=code_policy mcp="What was the central bank policy rate of Switzerland, Japan, Denmark and Sweden on each day from 3 January 2011 to 31 December 2024 according to the BIS, and what was the rate on the deposit facility of the European Central Bank over the same period?" %}

**For the euro area, Sweden and Japan the reason was prices that hardly rose, and for Denmark and Switzerland a currency that too many people wanted to hold.**

In the euro area consumer prices were lower at the start of 2015 than a year before, far from the European Central Bank's aim of just under 2%. A central bank cuts its rate when prices rise too slowly, and with the rate already at zero the only way left was down. Switzerland had a different problem. It had promised that a euro would never cost fewer than 1.20 francs, and in uncertain years investors kept buying francs as a safe place for their money.[^snb] Charging for francs left at the central bank made holding them less attractive. That was the opposite of the problem Mexico had in its [peso crisis of 1994](/articles/tequila-crisis-1994), where the central bank ran out of dollars to defend its currency.

Why didn't the banks simply take their money out in banknotes? For a bank with billions to store that has a price too. In the European Central Bank's own words, "holding cash is not cost-free either − not least since the bank needs a very safe storage facility to warehouse the banknotes".[^cash] So the banks paid the charge, and in the euro area they kept paying it for eight years.

## The Charge Spread to Ten-Year Loans

A charge on money left overnight is still a long way from paying to lend to a government for ten years. That came in steps over the next few years, first in Switzerland and then in Japan and Germany:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

# the yield on 10-year government bonds, monthly average
long_rates = economics.get_long_term_interest_rate()

three = long_rates[["Germany", "Switzerland", "Japan"]].loc["2010-01":"2022-12"]
months_below_zero = (three < 0).sum()

# every run of months above and below zero, with its lowest or highest yield
econometrics = Econometrics(data=three, rounding=4)

runs = econometrics.get_streaks(level=0, runs=True)

# all countries of the dataset, without the euro area aggregates
countries = long_rates.drop(columns=["Euro Area", "EA20"]).loc["2014-01":"2022-12"]
countries_below_zero = (countries < 0).sum(axis=1)

months_per_country = (countries < 0).sum().sort_values(ascending=False)
months_per_country = months_per_country[months_per_country > 0]

# the German yield up to the end of 2025
germany_to_2025 = long_rates[["Germany"]].loc["2010-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="nby-yields" src="/assets/data/article-charts.json" label="10-year government bond yields of Germany, Switzerland and Japan from 2010 to 2022, the number of countries with a 10-year yield below zero per month the number of months per country, and the German yield from 2010 to 2025" code=code_yields mcp="What was the monthly long-term interest rate of Germany, Switzerland and Japan in the OECD data from January 2010 to December 2022, what were the runs of months in which each was below zero, and what was the German long-term interest rate up to December 2025?" %}

**Outside Europe only Japan saw its 10-year yield go below zero.**

Switzerland went furthest and stayed below zero longest, close to six years in all. At the deepest point, in the summer of 2019, fifteen countries could borrow for ten years at a negative yield, from France and Ireland to Slovakia and Latvia. The United States and the United Kingdom never got there, and neither did their central banks, which kept their own rates above zero.

## Germany Was Paid to Borrow

In Germany the negative yields started with the shortest loans, and the first of them came from fear. Late in 2011, with the debt crisis at its height, investors were willing to pay for a one-year German bond because it was the safest place for euros they could find. The longer maturities, meaning loans that run for more years, followed one by one over the next eight years, the 30-year bond last of all:

{% capture code_curve %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31")

# the Bundesbank's zero-coupon yields for 1 to 30 years
curve = fixed_income.get_government_bond_yield_curve(countries="Germany")
curve.columns = curve.columns.get_level_values(-1)
curve.index = curve.index.astype(str)
curve = curve.dropna(how="all")

three_days = curve.loc[["2014-01-02", "2019-08-07", "2020-03-09"]].T

# the number of the 30 maturities with a yield below zero on each day
maturities_below_zero = (curve < 0).sum(axis=1).loc["2011-01-03":"2022-12-30"]

# the first and the last day below zero for a maturity
first_and_last = {m: (curve[m][curve[m] < 0].index[0], curve[m][curve[m] < 0].index[-1]) for m in ["1Y", "2Y", "5Y", "10Y", "30Y"]}

# the days on which the whole curve was below zero
whole_curve = (curve < 0).all(axis=1)
days = whole_curve.sum()
```
{% endcapture %}
{% include ft-chart.html id="nby-curve" src="/assets/data/article-charts.json" label="German government bond yields for maturities of 1 to 30 years on 2 January 2014, 7 August 2019 and 9 March 2020, and the number of maturities with a yield below zero from 2011 to 2022" code=code_curve mcp="What was the government bond yield curve of Germany for maturities of 1 to 30 years on 2 January 2014, 7 August 2019 and 9 March 2020, according to the Bundesbank?" %}

**The lowest point came in March 2020, when the pandemic reached Europe and lenders to Germany accepted a loss of close to 1% a year for ten years.**

The German government did borrow at these yields. In August 2019 it sold a new 30-year bond that paid no interest at all, and buyers paid about 104 for every 100 they will get back in 2050.[^auction] After that the yields moved up and down around zero, and those on the longest loans were below it on and off until the end of 2021.

## Why Lenders Accepted a Loss

Nobody buys a bond for a certain loss without a reason, and for a bank in the euro area that reason was the alternative. Money at the central bank cost 0.4% or 0.5% a year, so a German bond that lost less than that was the cheaper place to keep it:

{% capture code_why %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import FixedIncome

fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31")

curve = fixed_income.get_government_bond_yield_curve(countries="Germany")
curve.columns = curve.columns.get_level_values(-1)
curve.index = curve.index.astype(str)
curve = curve.dropna(how="all")
ten_year, nine_year = curve["10Y"], curve["9Y"]

ecb = fixed_income.get_european_central_bank_rates()
ecb.index = ecb.index.astype(str)
deposit = ecb["Deposit"].dropna()
deposit = deposit.reindex(deposit.index.union(ten_year.index)).ffill().reindex(ten_year.index)

# the 10-year yield against the deposit rate on the days it was below zero
below_zero = ten_year[ten_year < 0]
above_deposit_rate = (below_zero > deposit[below_zero.index]).sum()

# buy a 10-year zero-coupon bond, sell it a year later with nine years to run
dates = pd.to_datetime(ten_year.index)
a_year_later = dates.searchsorted(dates + pd.DateOffset(years=1))
has_sale = a_year_later < len(dates)
buy_price = np.exp(-ten_year.to_numpy()[has_sale] * 10)
sale_price = np.exp(-nine_year.to_numpy()[a_year_later[has_sale]] * 9)
one_year_return = pd.Series(sale_price / buy_price - 1, index=ten_year.index[has_sale])

# the purchases at a yield below zero, up to the end of 2021
at_negative_yield = one_year_return[[day for day in below_zero.index if day <= "2021-12-30"]]
with_a_gain = (at_negative_yield > 0).sum()

yield_and_deposit = pd.DataFrame({"German 10-year yield": ten_year, "Deposit facility rate": deposit}).loc["2014-01-02":"2022-12-30"]
one_year_return = one_year_return.loc["2014-01-02":"2021-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="nby-why" src="/assets/data/article-charts.json" label="German 10-year government bond yield and the deposit facility rate of the European Central Bank from 2014 to 2022, and the one-year return of a 10-year bond by day of purchase" code=code_why mcp="What was the 10-year and the 9-year government bond yield of Germany on each day from 2 January 2014 to 30 December 2022 according to the Bundesbank, and what was the rate on the deposit facility of the European Central Bank on those days?" %}

**On almost three in four of the days the German 10-year yield was below zero, it was still above the central bank's deposit rate.**

There is a simple way to see why. A long-term yield is roughly the short-term rate that investors expect on average over the life of the bond, plus a little extra for tying the money up. With the deposit rate below zero and no rise in sight, a negative 10-year yield was the policy rate carried forward for ten years.

As long as yields kept falling there was a second reason, because the price of a bond rises when yields fall. A buyer in early 2014 earned close to a fifth in a single year. Near the bottom that stopped working, and most purchases at a negative yield showed a loss a year later.

Other buyers did not choose on return at all. In January 2015 the European Central Bank started to buy government bonds every month, whatever they yielded.[^qe] Insurers, pension funds and banks also hold safe bonds against what they owe and to meet rules that require them to have assets they can easily sell. The data shows the yields and not who held the bonds, so how much each group counted is my reading and not something this data settles.

## Rising Prices Brought It to an End

All of this rested on one expectation, that prices and rates would stay low for years. In 2021, as economies opened up again after the pandemic, prices began to rise, and after Russia invaded Ukraine in February 2022 energy became far more expensive:

{% capture code_end %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")
fixed_income = FixedIncome(start_date="2008-01-01", end_date="2025-12-31")

# consumer prices against the same month a year before
prices = economics.get_consumer_price_index(countries=["Euro Area", "Switzerland"])
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12).loc["2014-01":"2023-12"]

curve = fixed_income.get_government_bond_yield_curve(countries="Germany")
curve.columns = curve.columns.get_level_values(-1)
curve.index = curve.index.astype(str)
curve = curve.dropna(how="all")
maturities = [int(column[:-1]) for column in curve.columns]

# a 10-year zero-coupon bond bought on 9 March 2020, valued each day at the yield for its remaining life
holding = curve.loc["2020-03-09":"2022-12-30"]
remaining = 10 - (pd.to_datetime(holding.index) - pd.Timestamp("2020-03-09")).days / 365.25
yields = [np.interp(years, maturities, holding.iloc[day].to_numpy()) for day, years in enumerate(remaining)]
value = pd.Series(np.exp(-np.array(yields) * remaining), index=holding.index)
value = value / value.iloc[0] * 100

# what the buyer paid for each 100 repaid in March 2030
price_paid = np.exp(-curve.loc["2020-03-09", "10Y"] * 10) * 100
```
{% endcapture %}
{% include ft-chart.html id="nby-end" src="/assets/data/article-charts.json" label="Change in consumer prices of the euro area and Switzerland on a year before from 2014 to 2023, and the value of a 10-year German government bond bought on 9 March 2020 up to 30 December 2022" code=code_end mcp="How did the OECD consumer price index of the euro area and of Switzerland change on the same month a year before from January 2014 to December 2023, and what was the 7-year and the 8-year government bond yield of Germany on 30 December 2022 according to the Bundesbank?" %}

**By October 2022 consumer prices in the euro area were more than a tenth higher than a year before.**

The market moved before the central banks did. In Germany the longest loans were the first to go back above zero, and by the summer of 2022 even the one-year yield was positive. The European Central Bank raised its deposit rate to zero that July, Denmark and Switzerland followed in September, and the Bank of Japan was the last of the five, in March 2024.

For the lenders this was expensive. A buyer who lent to Germany for ten years on the day of the lowest yield, in March 2020, had lost almost a quarter of the bond's value by the end of 2022. Held until 2030, the bond loses only the 8% the buyer accepted at the start. The rest was the price of having to sell, or to value the bond at market prices, after rates had risen.

## Then and Now: Switzerland Went Back to Zero

Less than three years after the last negative rate in Europe ended, the Swiss National Bank was at zero again:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

# the policy rate of the Swiss National Bank on each day
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Switzerland"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2022-01-03":"2025-12-31"]

# the days on which the rate changed
steps = policy_rate[policy_rate.diff() != 0]

# the 10-year yield and the three-month rate, monthly averages
long_rate = economics.get_long_term_interest_rate(countries="Switzerland")["Switzerland"]
long_rate.index = long_rate.index.astype(str)
long_rate = long_rate.loc["2022-01":"2025-12"]

short_rate = economics.get_short_term_interest_rate(countries="Switzerland")["Switzerland"]
short_rate.index = short_rate.index.astype(str)
short_rate = short_rate.loc["2022-01":"2025-12"]

# consumer prices against the same month a year before
prices = economics.get_consumer_price_index(countries="Switzerland")["Switzerland"].dropna()
prices.index = prices.index.astype(str)
inflation = prices.pct_change(12).loc["2022-01":"2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="nby-then-now" src="/assets/data/article-charts.json" label="Policy rate of the Swiss National Bank, the Swiss 10-year government bond yield and three-month rate, and Swiss inflation from 2022 to 2025" code=code_then_now mcp="What was the central bank policy rate of Switzerland on each day from 3 January 2022 to 31 December 2025 according to the BIS, and what were the monthly long-term and short-term interest rates of Switzerland in the OECD data over the same years?" %}

**In June 2025 the Swiss policy rate was cut back to 0%, and money market rates dipped just below it.**

Swiss prices never rose as fast as those in the euro area, and the bank stopped raising its rate in the summer of 2023. Then inflation faded, and in May 2025 prices were slightly lower than a year before. The bank cut its rate in six steps, the last one to zero.[^snb25] The ingredients were the same as in 2014: prices that hardly rose and a currency that investors buy in uncertain times. A strong franc makes imports cheaper and pushes inflation lower still. In December 2025 the rate was 0% and prices were 0.2% higher than a year before. Whether the bank goes below zero again is something this data can't tell.

Germany ended up far from that. In December 2025 its 10-year yield averaged about 2.8%, about as high as at any time since 2011.

To see the next episode coming, I would compare the yields on the shortest loans with the policy rate. In Germany the one-year yield was below zero more than two years before the deposit rate was, and in Switzerland the three-month rate went below a policy rate of 0% within a month. After that it is a matter of counting how many maturities follow, because a rise in yields costs the most in the longest bonds, and those were the last to go below zero.

[^dn]: [Danmarks Nationalbank, interest rate change of July 2012](https://www.nationalbanken.dk/media/wm2n0ae3/dnn201216563.pdf){:target="_blank"}
[^snb]: [Swiss National Bank, introduction of negative interest rates, 18 December 2014](https://www.snb.ch/en/publications/communication/press-releases/2014/pre_20141218){:target="_blank"}
[^cash]: [European Central Bank, why are interest rates negative?](https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me-more/html/why-negative-interest-rate.en.html){:target="_blank"}
[^auction]: [Deutsche Bundesbank, auction result of the 30-year federal bond, 21 August 2019](https://www.bundesbank.de/resource/blob/804334/013ad78674dd4af354b82054bc8f6b56/472B63F073F071307366337C94F8C870/2019-08-21-tenderergebnis-download.pdf){:target="_blank"}
[^qe]: [European Central Bank, expanded asset purchase programme, 22 January 2015](https://www.ecb.europa.eu/press/pr/date/2015/html/pr150122_1.en.html){:target="_blank"}
[^snb25]: [Swiss National Bank, monetary policy assessment of 19 June 2025](https://www.snb.ch/en/publications/communication/press-releases-restricted/pre_20250619_2){:target="_blank"}


### Data and method

**Source:** the key interest rates of the European Central Bank and the daily central bank policy rates of the Bank for International Settlements, 2011 to 2025; the OECD's monthly long-term interest rates for 46 countries (2010 to 2022, and for Germany to 2025), its short-term interest rate for Switzerland and its consumer price indices, 2010 to 2025; and the Deutsche Bundesbank's daily term structure of interest rates on listed federal securities, 2011 to 2022.

**How the series is built:** the OECD's long-term rate is the monthly average of the yield on government bonds with about ten years to run. The Bundesbank estimates a curve each day from the prices of federal bonds with a Svensson model and publishes zero-coupon yields for 1 to 30 years, continuously compounded. The BIS takes each central bank's own policy rate, for Denmark the rate on certificates of deposit and for Sweden the repo rate. For the euro area I used the deposit facility rate from the European Central Bank instead, because the BIS series follows the rate on the main refinancing operations, which never went below zero.

**What I did to it:** I counted the months in which a monthly yield was below zero, and the runs of such months, per country, with the euro area aggregates left out. On the German curve I counted the maturities below zero per day. The price of a zero-coupon bond is the exponential of minus its yield times its remaining life in years. The one-year return is the price of a nine-year bond a year later over the price of a 10-year bond at purchase. The bond bought on 9 March 2020 is valued each day at the curve's yield for its remaining life, interpolated in a straight line between whole years. Inflation is the consumer price index against the same month a year before.

**Limits:** monthly averages hide single days, so a country counts as below zero later and for a shorter time than its daily yields would show. The fitted German curve differs by a few basis points from the yield of a single bond, and a zero-coupon bond falls more in price than a bond with a coupon and the same life. The Japanese policy rate in the BIS series turns negative on 21 September 2016, seven months after the Bank of Japan started to charge it. The auction result and the reasons the central banks gave come from the documents in the notes.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Morten Linnemann Bech and Aytek Malkhozov, "[How have central banks implemented negative policy rates?](https://www.bis.org/publications/how-have-central-banks-implemented-negative-policy-rates){:target="_blank"}" (BIS Quarterly Review, March 2016), on how the five central banks charged the rate and how it reached money markets. Carlo Altavilla, Lorenzo Burlon, Mariassunta Giannetti and Sarah Holton, "[Is there a zero lower bound? The effects of negative policy rates on banks and firms](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2289~1a3c04db25.en.pdf){:target="_blank"}" (ECB Working Paper No 2289, 2019), on which banks passed the negative rate on to companies. Joseph Abadi, Markus Brunnermeier and Yann Koby, "[The Reversal Interest Rate](https://www.aeaweb.org/articles?id=10.1257/aer.20190150){:target="_blank"}" (American Economic Review, 2023), on the level below which a lower rate starts to reduce bank lending.

{% include ft-charts-script.html %}
