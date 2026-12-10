---
title: "Negative Interest Rates: Why Lenders Paid Germany to Borrow"
seo_title: "Why Negative Interest Rates Happened: Bond Yields Below Zero"
date: 2028-02-01 15:00:00 +0100
last_modified_at: 2028-02-01
permalink: /articles/negative-bond-yields
excerpt: "On 7 August 2019 every German government bond yield from 1 to 30 years was below zero, and it stayed that way on 254 trading days up to December 2021. A 10-year bond bought at the lowest yield had lost 23.2% by the end of 2022."
description: "Why negative interest rates happened: five central banks went below zero, Germany's whole yield curve followed in August 2019, and one bond lost 23.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For eight years banks in the euro area paid to leave money at the central bank, and investors paid governments to borrow from them. The reasons were ordinary, and so was the way it ended."
key_points:
  - "On 7 August 2019 all 30 German maturities from 1 to 30 years had a yield below zero, and that was the case on 254 trading days up to 21 December 2021."
  - "The German 10-year yield was below zero on 802 days and above the European Central Bank's deposit rate on 585 of them, so for a bank the bond lost less than cash at the central bank did."
  - "Inflation of 10.6% in the euro area in October 2022 ended it. A 10-year bond bought at the lowest yield, -0.85% on 9 March 2020, had lost 23.2% of its value by 30 December 2022."
cover:
  image: /assets/images/articles/negative-bond-yields/cover.jpg
  alt: "The grey stone main building of the Bank of Japan in Tokyo, with columns and a green copper roof, seen across a paved courtyard with office towers behind it."
  credit: "Bank of Japan building, Tokyo, photo by Syced, 16 August 2026, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_of_Japan_building_(14490).jpg"
  position: "50% 45%"
  creator: "Syced"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 7 August 2019 every German government bond yield from 1 to 30 years was below zero. On 2 January 2014 the same curve had run from 0.12% for one year to 2.86% for 30 years. Whoever lent to Germany for 30 years in August 2019 and held the bond to the end was certain to get back less than was paid for it.

Why do negative interest rates exist, when a lender can also hold cash and lose nothing? They started at five central banks, which charged banks for the money they kept there, and holding cash is not an option for a bank or a pension fund with billions to store. From there the negative rate moved along the yield curve, because for most of those years a bond with a small negative yield lost less than a deposit at the central bank. It ended in 2022, when inflation in the euro area passed 10%. I follow it from 2011 to 2022 with the policy rates of the European Central Bank and the Bank for International Settlements, the OECD's 10-year yields for 46 countries and the Bundesbank's daily yield curve for German government bonds.

## Five Central Banks Went Below Zero, as Low as -0.75%

Denmark was first. From 6 July 2012 its central bank [set](https://www.nationalbanken.dk/media/wm2n0ae3/dnn201216563.pdf){:target="_blank"} the rate on the certificates of deposit it sells to banks at -0.20%. The policy rates of the five central banks that went below zero:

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

The European Central Bank [followed](https://www.ecb.europa.eu/press/pr/date/2014/html/pr140605.en.html){:target="_blank"} on 11 June 2014, when the rate on its deposit facility, where banks leave money overnight, went to -0.10% from 0%. Switzerland went below zero on 18 December 2014 and Sweden on 18 February 2015. The Bank of Japan [announced](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160129a.pdf){:target="_blank"} a rate of -0.1% on part of the banks' balances on 29 January 2016, to apply from 16 February. **The lowest rate any of the five reached was -0.75%, in Denmark and in Switzerland.**

They had two different reasons. In the euro area, Sweden and Japan it was inflation below the target. Consumer prices in the euro area were 0.5% higher than a year before in May 2014 and 0.6% lower in January 2015, against an aim of just under 2%. Denmark and Switzerland had an exchange rate to hold. Denmark keeps its krone tied to the euro and gave the European Central Bank's rate cut of that week as its reason, and Switzerland [had](https://www.snb.ch/en/publications/communication/press-releases/2014/pre_20141218){:target="_blank"} a minimum exchange rate against the euro. Both had to keep money out, the opposite of the problem in [Mexico's peso crisis of 1994](/articles/tequila-crisis-1994), where a central bank ran out of dollars. A central bank that wants to keep buyers away from its currency can make holding it cost money.

The rate applied to banks and not to cash, and that is why it could go below zero at all. A bank with billions at the central bank can't move them into banknotes for nothing. In the European Central Bank's [own words](https://www.ecb.europa.eu/ecb-and-you/explainers/tell-me-more/html/why-negative-interest-rate.en.html){:target="_blank"}, "holding cash is not cost-free either − not least since the bank needs a very safe storage facility to warehouse the banknotes". So the bank accepts a small charge. The euro area's deposit rate stayed below zero for 2,968 days, until 27 July 2022.

## Germany's 10-Year Yield Averaged Below Zero in 38 Months

A negative rate for one night says nothing yet about ten years. That came later, and in steps. The 10-year yields of Germany, Switzerland and Japan, the number of countries below zero in the second tab and the months per country in the third:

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
```
{% endcapture %}
{% include ft-chart.html id="nby-yields" src="/assets/data/article-charts.json" label="10-year government bond yields of Germany, Switzerland and Japan from 2010 to 2022, the number of countries with a 10-year yield below zero per month and the number of months per country" code=code_yields mcp="What was the monthly long-term interest rate of Germany, Switzerland and Japan in the OECD data from January 2010 to December 2022, and what were the runs of months in which each was below zero?" %}

Switzerland's 10-year yield averaged below zero for the first time in January 2015, Japan's in February 2016 and Germany's in June 2016. **Between 2010 and 2022 the monthly average was below zero in 71 months for Switzerland, 38 for Germany and 24 for Japan.** All three were at their lowest in August 2019, at -0.98%, -0.65% and -0.28%.

The longest unbroken run was Switzerland's, 38 months from November 2018 to December 2021. Germany's ran for 34 months, from April 2019 to January 2022, and Japan's for 13.

It was mostly a European matter. Of the 46 countries in the OECD's series, 16 had at least one month with a 10-year yield below zero, and Japan was the only one outside Europe. In August 2019 there were 15 at once, among them France, Ireland, Slovakia and Latvia, and the same number was reached in September 2019 and October 2020. The yields of the United States and the United Kingdom never averaged below zero in any month.

## On 7 August 2019 All 30 German Maturities Were Below Zero

The 10-year yield is one point on a curve, and the curve went under from the short end. The German yield curve on three days, and the number of maturities below zero in the second tab:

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

The one-year yield was below zero for the first time on 28 December 2011, in the euro area's debt crisis, when investors paid for the safety of a German bond. The two-year yield followed on 1 June 2012, the five-year yield on 6 January 2015 and the 10-year yield on 13 June 2016. The 30-year yield was the last, on 7 August 2019.

**From that day the whole curve was below zero on 254 of the 603 trading days up to 21 December 2021.** The lowest point came in the first weeks of the pandemic. On 9 March 2020 the 10-year yield was -0.85% and the 30-year yield -0.44%, and the five-year yield, at -0.97%, was lower than both.

The German government also borrowed at these yields. On 13 July 2016 it [sold](https://www.bundesbank.de/resource/blob/701512/062df17298e3e63a855fdf5e0f5d2c3e/mL/2016-07-13-auction-result-373328-download.pdf){:target="_blank"} a 10-year bond with a coupon of 0% at an average yield of -0.05%, and on 21 August 2019 a [30-year bond](https://www.bundesbank.de/resource/blob/804334/013ad78674dd4af354b82054bc8f6b56/472B63F073F071307366337C94F8C870/2019-08-21-tenderergebnis-download.pdf){:target="_blank"} with a coupon of 0% at -0.11%.

A bond without a coupon and with a negative yield is simple to read. The buyers of the 30-year bond paid 103.61 on average and get 100 back in August 2050.

## The 10-Year Yield Beat the Deposit Rate on 585 of 802 Days

Nobody buys such a bond for the yield alone, so the question is what the alternative was. For a bank in the euro area it was the deposit facility. The German 10-year yield against that rate, and what a buyer earned over the next year in the second tab:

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

**The German 10-year yield was below zero on 802 days between 13 June 2016 and 7 March 2022, and on 585 of them it was above the deposit rate.** On those days a bank lost less on the bond than on money left at the central bank. The other 217 days, at or below the deposit rate, fell in 2019, 2020 and 2021, with the largest gap, 35 basis points below the deposit rate, on 9 March 2020.

A long yield is roughly the short rate that investors expect on average over the life of the bond, plus a premium for tying money up. With the deposit rate at -0.40% or -0.50% and no rise in sight, a 10-year yield of -0.30% fits that sum. The negative yield was the policy rate carried forward for ten years.

The second reason was the price. A bond bought on 2 January 2014 at a yield of 2.11% returned 18.4% in a year, and one bought on 7 August 2018 returned 10.2%, because yields kept falling. But that worked on the way down and not at the bottom. Of the 775 days up to the end of 2021 on which the 10-year yield was below zero, a purchase gave a gain a year later on 184.

Other buyers did not choose on return at all. The European Central Bank [announced](https://www.ecb.europa.eu/press/pr/date/2015/html/pr150122_1.en.html){:target="_blank"} on 22 January 2015 that it would buy bonds for €60 billion a month, whatever they yielded, and insurers, pension funds and banks hold safe bonds against their liabilities and for the rules on liquidity. The series show the yields and not who held the bonds, so how much each group counted is my reading and not something this data settles.

## Inflation of 10.6% Ended It, and the Bond Bought at the Low Lost 23.2%

Negative yields rested on the expectation that inflation and policy rates would stay low for years. Inflation in the euro area and Switzerland, and the value of a 10-year German bond bought on the day of the lowest yield in the second tab:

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

Between 2014 and 2019 inflation in the euro area averaged 0.9%. In December 2021 it was 5.0%, and **in October 2022 consumer prices in the euro area were 10.6% higher than a year before.** With that the expectation of low rates for years was gone.

The curve came back above zero in the reverse order, from the long end. The 30-year yield was last below zero on 21 December 2021, the 10-year yield on 7 March 2022 and the one-year yield on 31 May 2022. The central banks came after the market. The European Central Bank [took](https://www.ecb.europa.eu/press/pr/date/2022/html/ecb.mp220721~53e5bdd317.en.html){:target="_blank"} its deposit rate to 0% on 27 July 2022, Denmark and Switzerland were above zero in September, and Sweden had gone back to 0% in January 2020. The Bank of Japan [ended](https://www.boj.or.jp/en/mopo/mpmdeci/state_2024/k240319a.htm){:target="_blank"} its negative rate in March 2024, the last of the five.

What that did to a holder shows in the bond bought at the low. On 9 March 2020 a buyer paid 108.87 for a bond that repays 100 in March 2030. On 30 December 2022 the yield for its remaining life of just over seven years was 2.48%, and the bond was worth 76.83 for every 100 paid, a loss of 23.2%.

Held to the end, the loss would have been the 8.1% that the buyer agreed to at the start. The 23.2% was the price of having to sell, or to report at market value, after rates had risen.

## Then and Now: Switzerland Was Back at 0% in June 2025

Less than three years after the last negative policy rate in Europe, the Swiss National Bank was at zero again. Its policy rate from 2022 to 2025, market rates in the second tab and inflation in the third:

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

Swiss inflation peaked at 3.3% in August 2022, a third of the euro area's peak, and the policy rate went up to 1.75% in June 2023. Then prices slowed. In May 2025 they were 0.2% lower than a year before, and the bank [lowered](https://www.snb.ch/en/publications/communication/press-releases-restricted/pre_20250619_2){:target="_blank"} its rate in six steps, the last one to 0% on 20 June 2025.

**The policy rate stopped at 0%, and the market went a little further.** The three-month rate averaged below zero in every month from July to December 2025, at -0.04% to -0.06%. The 10-year yield fell to 0.18% in October 2025 and stayed above zero in every month of that year.

The ingredients were the same as in 2014, inflation near zero and a currency that investors buy in uncertain times, which makes imports cheaper and inflation lower still. What differed is that the bank did not go below zero by the end of 2025, and two years of data can't say whether that was a choice or a matter of time.

For anyone who wants to see this coming I would watch the short end of the curve against the policy rate. In Germany the one-year yield was below zero more than two years before the deposit rate was, and in Switzerland the three-month rate went below a policy rate of 0% within a month. After that it is a matter of counting how many maturities have followed, because a rise in yields costs the most in the longest bonds, and those were the last to go below zero.


### Data and method

**Source:** the key interest rates of the European Central Bank and the daily central bank policy rates of the Bank for International Settlements, 2011 to 2025; the OECD's monthly long-term interest rates for 46 countries, its short-term interest rate for Switzerland and its consumer price indices, 2010 to 2025; and the Deutsche Bundesbank's daily term structure of interest rates on listed federal securities, 2011 to 2022.

**How the series is built:** the OECD's long-term rate is the monthly average of the yield on government bonds with about ten years to run. The Bundesbank estimates a curve each day from the prices of federal bonds with a Svensson model and publishes zero-coupon yields for 1 to 30 years, continuously compounded. The BIS takes each central bank's own policy rate, for Denmark the rate on certificates of deposit and for Sweden the repo rate. For the euro area I used the deposit facility rate from the European Central Bank instead, because the BIS series follows the rate on the main refinancing operations, which never went below zero.

**What I did to it:** I counted the months in which a monthly yield was below zero, and the runs of such months, per country, with the euro area aggregates left out. On the German curve I counted the maturities below zero per day. The price of a zero-coupon bond is the exponential of minus its yield times its remaining life in years. The one-year return is the price of a nine-year bond a year later over the price of a 10-year bond at purchase. The bond bought on 9 March 2020 is valued each day at the curve's yield for its remaining life, interpolated in a straight line between whole years. Inflation is the consumer price index against the same month a year before.

**Limits:** monthly averages hide single days, so a country counts as below zero later and for a shorter time than its daily yields would show. The fitted German curve differs by a few basis points from the yield of a single bond, and a zero-coupon bond falls more in price than a bond with a coupon and the same life. The Japanese policy rate in the BIS series turns negative on 21 September 2016, seven months after the Bank of Japan started to charge it. The auction results and the reasons the central banks gave come from the documents named in the text.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Morten Linnemann Bech and Aytek Malkhozov, "[How have central banks implemented negative policy rates?](https://www.bis.org/publications/how-have-central-banks-implemented-negative-policy-rates){:target="_blank"}" (BIS Quarterly Review, March 2016), on how the five central banks charged the rate and how it reached money markets. Carlo Altavilla, Lorenzo Burlon, Mariassunta Giannetti and Sarah Holton, "[Is there a zero lower bound? The effects of negative policy rates on banks and firms](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2289~1a3c04db25.en.pdf){:target="_blank"}" (ECB Working Paper No 2289, 2019), on which banks passed the negative rate on to companies. Joseph Abadi, Markus Brunnermeier and Yann Koby, "[The Reversal Interest Rate](https://www.aeaweb.org/articles?id=10.1257/aer.20190150){:target="_blank"}" (American Economic Review, 2023), on the level below which a lower rate starts to reduce bank lending.

{% include ft-charts-script.html %}
