---
title: "Japan's Yield Curve Control Held the 10-Year Yield Near Zero"
seo_title: "Yield Curve Control in Japan Explained: 2016 to 2024"
date: 2028-03-28 15:00:00 +0200
last_modified_at: 2026-12-10
permalink: /articles/yield-curve-control-japan
excerpt: "From 21 September 2016 to 19 December 2022 Japan's 10-year yield closed within 0.29 percentage points of zero on all 1,524 trading days, while the US yield moved between 0.52% and 4.25%. In 2022 the yen lost 23.3% against the dollar."
description: "Yield curve control in Japan explained: the Bank of Japan held the 10-year yield within 0.29 points of zero for 1,524 trading days, and the yen fell 23.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Central banks usually set the rate for one night and leave longer rates to the market. In 2016 the Bank of Japan also named the 10-year yield, and it held that yield for seven and a half years."
key_points:
  - "From 21 September 2016 to 19 December 2022 Japan's 10-year yield closed between -0.29% and 0.29% on all 1,524 trading days, while the US 10-year yield moved between 0.52% and 4.25%."
  - "With a yield target the Bank of Japan's assets grew by ¥32.2 trillion a year from 2017 to 2019, against ¥84.1 trillion a year from 2014 to 2016."
  - "The cap was tested in 2022, when the yen lost 23.3% against the dollar between 4 January and 21 October. The Bank raised its limit to 0.5% on 20 December 2022 and to 1.0% on 28 July 2023, and dropped the target on 19 March 2024."
cover:
  image: /assets/images/articles/yield-curve-control-japan/cover.jpg
  alt: "Office towers of the Marunouchi and Otemachi districts of Tokyo behind a row of pine trees, seen across the gravel plaza in front of the Imperial Palace on a clear day."
  credit: "Skyscrapers in Chiyoda-ku, Tokyo, view from Imperial Palace Plaza, Samuele Schirò, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Skyscrapers_in_Chiyoda-ku,_Tokyo,_view_from_Imperial_Palace_Plaza_(2015-05-17_by_Samuele_Schir%C3%B2_@Pixabay_1189079).jpg"
  position: "50% 45%"
  creator: "Samuele Schirò"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 21 September 2016 the Bank of Japan announced that it would buy government bonds so that the 10-year yield stayed at around 0%. From that day to 19 December 2022 the yield closed between -0.29% and 0.29% on every one of 1,524 trading days, while the 10-year yield of the United States moved between 0.52% and 4.25%.

How does a central bank hold a market price for six years, and what does it cost? For most of that time it cost little. The promise to buy any amount did the work, and the Bank bought less than half of what it had bought before. The bill came in 2022, when yields rose in the rest of the world and the pressure moved from the bond to the currency: the yen lost 23.3% against the dollar in under ten months. A yield target is a fixed price, and a fixed price holds for as long as the market believes that the central bank wants it more than anything else it wants. I follow the policy, known as yield curve control, in the daily bond yields of Japan's Ministry of Finance from 2012 to 2024, the Bank of Japan's balance sheet and the daily exchange rates of the Bank for International Settlements.

## The 10-Year Yield Stayed Within 0.29 Points of Zero for 1,524 Days

Under yield curve control the Bank set two rates. The first was the usual kind, a rate of -0.1% on part of the money that banks hold at the central bank. The second was new, a yield of around 0% on the 10-year government bond. To hold it the Bank offered to buy bonds at a yield it named itself, in whatever amount the market wanted to sell. The 10-year yield and the policy rate from 2012 to 2024:

{% capture code_yield %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2012-01-01", end_date="2024-12-31")

ten_year = economics.get_long_term_interest_rate(countries=["Japan", "United States"], period="daily")
ten_year.index = ten_year.index.astype(str)
japan = ten_year["Japan"].dropna()
united_states = ten_year["United States"].dropna()

policy_rate = economics.get_central_bank_policy_rate(countries="Japan", period="daily")
policy_rate.index = policy_rate.index.astype(str)

chart = pd.DataFrame({"10-year yield": japan, "Policy rate": policy_rate["Japan"]}).dropna(subset=["10-year yield"])

# 21 September 2016 to 19 December 2022, the last day of the limit of 0.25%
cap = japan.loc["2016-09-21":"2022-12-19"]
trading_days = len(cap)
lowest_and_highest = cap.agg(["min", "idxmin", "max", "idxmax"])
days_above_0_25 = (cap > 0.0025).sum()

# the first range, of about 0.1 percentage points on either side
first_range = japan.loc["2016-09-21":"2018-07-30"]
first_range_low_high_days = first_range.agg(["min", "max", "count"])
days_beyond_0_1 = (first_range.abs() > 0.001).sum()

# the US 10-year yield over the same period
us_low_and_high = united_states.loc["2016-09-21":"2022-12-19"].agg(["min", "idxmin", "max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="ycc-yield" src="/assets/data/article-charts.json" label="Japan's 10-year government bond yield and policy rate, daily, 4 January 2012 to 30 December 2024" code=code_yield mcp="What was Japan's daily 10-year government bond yield from 21 September 2016 to 19 December 2022, and on which days was it lowest and highest?" %}

**From 21 September 2016 to 19 December 2022 the 10-year yield closed between -0.29% and 0.29% on all 1,524 trading days.** At the start of 2012 it had been 1.00%. Over the same six years the US yield covered a range of 3.73 percentage points, more than six times as wide.

The Bank widened the room around zero along the way. At first it allowed about 0.1 percentage points on either side, and the yield stayed inside that on all but three of the first 456 trading days. From 31 July 2018 it was about double that, and from 19 March 2021 the Bank put the range in writing at 0.25 points.

The target worked in both directions. The low of -0.29% came on 29 August 2019, when yields fell around the world, and the Bank let the yield close below -0.2%, the lower end of its range at the time, on 34 days. The high came on 21 September 2022. In that year the yield closed above 0.25% on 71 days, by 4 basis points at most, a basis point being 0.01 percentage points.

The 10-year government yield is the rate from which mortgages, corporate bonds and bank loans in a country are priced. By fixing it the Bank kept Japanese borrowing costs where they were while they rose by several points elsewhere.

## Before the Cap the 30-Year Yield Had Fallen to 0.04%

The target began as a floor. Since 4 April 2013 the Bank had been buying government bonds in fixed amounts, about ¥50 trillion a year at first and about ¥80 trillion from October 2014. On 29 January 2016 it added the negative rate of -0.1%. Yields on 2-, 10- and 30-year bonds around the two decisions of 2016:

{% capture code_curve %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2015-01-01", end_date="2017-12-31")

curve = fixedincome.get_government_bond_yield_curve(countries="Japan")
curve = curve["Japan"]
curve.index = curve.index.astype(str)

chart = curve[["2Y", "10Y", "30Y"]]

# the fall of 2016 and the rise after 21 September 2016
days = curve.loc[["2016-01-04", "2016-01-28", "2016-07-06", "2016-07-27", "2016-09-20", "2016-12-30", "2017-12-29"], ["2Y", "10Y", "30Y"]]
lows_of_2016 = curve.loc["2016-01-01":"2016-12-31", ["2Y", "10Y", "30Y"]].agg(["min", "idxmin"])

# what lending for 30 years paid over lending for 2 years
spread = curve["30Y"] - curve["2Y"]
spread_on_days = spread.loc[["2016-01-28", "2016-06-28", "2016-09-20", "2017-12-29"]]
```
{% endcapture %}
{% include ft-chart.html id="ycc-curve" src="/assets/data/article-charts.json" label="Yields of Japanese government bonds with 2, 10 and 30 years to maturity, daily, 5 January 2015 to 29 December 2017" code=code_curve mcp="What were the yields of Japanese government bonds with 2, 10 and 30 years to maturity on 4 January 2016, 6 July 2016, 20 September 2016 and 30 December 2016, from the government bond yield curve of Japan?" %}

**The 30-year yield fell to 0.04% on 6 July 2016 from 1.28% on 4 January, and the 10-year yield reached -0.30% on 27 July.** Lending to the government for 30 years paid 1.23 percentage points more than lending for two years on the day before the negative rate was announced. Five months later, on 28 June, it paid 0.34 points more.

That was more than the Bank had wanted. A bank earns the difference between what it pays on deposits and what it receives on loans, and that difference shrinks when long rates fall towards short ones. Life insurers and pension funds have made promises decades ahead and need long bonds that pay something. The Bank's own assessment of 21 September 2016 said that an excessive decline in long rates "lowers the rates of return on insurance and pension products".

On the day before the announcement the 10-year yield was -0.06%, so "around zero" lay above the market. The 30-year yield was 0.50% that day and 0.80% at the end of 2017, with the 2-year yield negative throughout. Yields rose in other countries too in late 2016, so I can't put all of that rise down to the Bank. What the data does show is that the long end came off its lows once the Bank named a level for the 10-year yield.

## With a Yield Target the Bank Bought Less Than Half as Much

Up to September 2016 the Bank fixed an amount and the market set the price. After it the Bank fixed the price, and the amount became whatever the market offered. When investors believe the price will hold, few of them sell at it, and the central bank has little to buy. The change in the Bank's total assets over twelve months, with the level in the second tab:

{% capture code_balance %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1998-01-01", end_date="2024-12-31")

balance_sheet = economics.get_central_bank_balance_sheet(countries="Japan")
assets = balance_sheet["Japan"].dropna() / 1e6  # millions of yen to trillions of yen
assets.index = assets.index.astype(str)

change_over_12_months = assets.diff(12)
chart = pd.DataFrame({"Total assets": assets, "Change over 12 months": change_over_12_months}).loc["2012-01":"2024-12"]

# growth per calendar year, before and under the yield target
before = change_over_12_months.loc[["2014-12", "2015-12", "2016-12"]].mean()
under_the_target = change_over_12_months.loc[["2017-12", "2018-12", "2019-12"]].mean()

# total assets against the size of the economy
gdp = economics.get_gross_domestic_product(countries="Japan")
gdp = gdp["Japan"].dropna() / 1e6
gdp.index = gdp.index.astype(str)
share_september_2016 = assets.loc["2016-09"] / gdp.loc["2016"]
share_december_2023 = assets.loc["2023-12"] / gdp.loc["2023"]

# the largest rise in a single month since the series starts in April 1998
largest_monthly_rises = assets.diff().sort_values().tail(3)
```
{% endcapture %}
{% include ft-chart.html id="ycc-balance" src="/assets/data/article-charts.json" label="Total assets of the Bank of Japan and their change over twelve months, end of month, January 2012 to December 2024, trillions of yen" code=code_balance mcp="What were the total assets of the Bank of Japan at the end of each year from 2013 to 2024, from the central bank balance sheet data, and by how much did they change in each year?" %}

**The Bank's assets grew by ¥32.2 trillion a year on average from 2017 to 2019, against ¥84.1 trillion a year from 2014 to 2016.** The statement of September 2016 kept ¥80 trillion a year as a guide. Actual growth was ¥44.9 trillion in 2017 and ¥21.0 trillion in 2019.

The balance sheet kept growing all the same, because the Bank never sold. Total assets were ¥456.8 trillion in September 2016, which was 82% of that year's gross domestic product, and ¥750.0 trillion in December 2023, or 122%. A yield target makes each year cheaper for as long as it is believed, and the stock of bonds that the central bank owns goes on rising while it lasts.

## The Yen Lost 23.3% While the Yield Stood Still

The test came from abroad. In 2022 inflation rose in most rich countries and their central banks raised rates, while Japan [held its policy rate at -0.1% through the whole inflation shock](/articles/macroeconomic-indicators-finance-toolkit). The two 10-year yields from 2021 to 2024, with the yen in the second tab:

{% capture code_yen %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1980-01-01", end_date="2024-12-31")

ten_year = economics.get_long_term_interest_rate(countries=["Japan", "United States"], period="daily")
ten_year.index = ten_year.index.astype(str)

yen = economics.get_exchange_rates(countries="Japan", period="daily")
yen = yen["Japan"].dropna()
yen.index = yen.index.astype(str)

daily = pd.DataFrame({"United States": ten_year["United States"], "Japan": ten_year["Japan"], "Yen per US dollar": yen}).dropna()
daily["Gap"] = daily["United States"] - daily["Japan"]
chart = daily.loc["2021-01-04":"2024-12-30"]

# from the first trading day of 2022 to the yen's weakest day of that year
start, low = daily.loc["2022-01-04"], daily.loc["2022-10-21"]
loss_of_the_yen = start["Yen per US dollar"] / low["Yen per US dollar"] - 1
widening = low[["United States", "Japan", "Gap"]] - start[["United States", "Japan", "Gap"]]

# the last day before 2022 on which the yen was as weak
earlier = yen.loc[:"2021-12-31"]
last_time_as_weak = earlier[earlier >= low["Yen per US dollar"]].index[-1]

# the yen and the gap in yields over 2022, up to the last day of the limit of 0.25%
in_2022 = daily.loc["2022-01-04":"2022-12-19", ["Gap", "Yen per US dollar"]]
correlation, days = in_2022.corr().iloc[0, 1], len(in_2022)

# the yen on the day the limit was raised to 0.5%
gain_on_20_december_2022 = yen.loc["2022-12-19"] / yen.loc["2022-12-20"] - 1

# consumer price inflation in Japan
inflation = economics.get_inflation_rate(countries="Japan")
inflation = inflation["Japan"].dropna()
inflation.index = inflation.index.astype(str)
average_to_march_2022 = inflation.loc["2016-09":"2022-03"].mean()
months_above_2_percent = (inflation.loc["2022-04":"2024-12"] > 0.02).sum()
highest = inflation.loc["2016-09":"2024-12"].agg(["max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="ycc-yen" src="/assets/data/article-charts.json" label="10-year government bond yields of the United States and Japan and the yen per US dollar, daily, 4 January 2021 to 30 December 2024" code=code_yen mcp="What was the yen per US dollar exchange rate of Japan on 4 January 2022 and on 21 October 2022 in the daily exchange rates of the Bank for International Settlements, and what was its highest level in 2022?" %}

**Between 4 January and 21 October 2022 the yen went to 151.69 per dollar from 116.30, a loss of 23.3% of its value in dollars.** It had not been that weak since June 1990.

Over those months the gap between the two yields widened to 3.95 percentage points from 1.56. Nearly all of it came from one side, because the US yield rose 2.55 points and the Japanese yield 0.16. An investor could borrow yen at almost nothing and hold dollars at a much higher yield, and the more the US yield rose, the more that trade paid.

On the 225 trading days from 4 January to 19 December 2022 the correlation between the gap and the yen per dollar was 0.96. Both series rose through the year, which by itself makes that number high, so it shows that the two moved together and leaves the cause open.

A weaker yen makes imports dearer, and Japan buys most of its energy abroad. Consumer price inflation had averaged 0.4% from September 2016 to March 2022. It was above 2% in every one of the 33 months from April 2022 to December 2024, and reached 4.3% in January 2023. On 22 September 2022 the Ministry of Finance bought yen in the currency market, which it had not done since 1998. So the government was selling dollars to support the yen in the same weeks that the central bank was creating yen to hold the bond.

## The Bank Let Go in Three Steps Over 15 Months

The Bank gave up the target in stages. It raised the limit twice, each time to a level above where the market was pushing, and dropped it once it no longer mattered. The 10-year yield against the highest yield the Bank allowed, with the yields per maturity in the second tab:

{% capture code_exit %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1998-01-01", end_date="2024-12-31")

ten_year = economics.get_long_term_interest_rate(countries="Japan", period="daily")
ten_year = ten_year["Japan"].dropna()
ten_year.index = ten_year.index.astype(str)

# the highest 10-year yield the Bank of Japan allowed, from its statements
limit = pd.Series(float("nan"), index=ten_year.index)
limit.loc["2021-03-19":] = 0.0025
limit.loc["2022-12-20":] = 0.005
limit.loc["2023-07-28":] = 0.01
limit.loc["2024-03-19":] = float("nan")

chart = pd.DataFrame({"10-year yield": ten_year, "Upper limit": limit}).loc["2022-01-04":"2024-12-30"]

# the three steps
around_the_steps = ten_year.loc[["2022-12-19", "2022-12-20", "2023-07-27", "2023-07-28", "2024-03-18", "2024-03-19", "2024-12-30"]]
daily_change = ten_year.diff()
last_rise_this_large = daily_change.loc[:"2022-12-19"][daily_change.loc[:"2022-12-19"] >= 0.00149].index[-1]
at_the_limit = ten_year.loc["2022-12-20":"2023-07-27"]
days_at_or_above_0_5 = (at_the_limit >= 0.005).sum()
highest_under_the_last_limit = ten_year.loc["2023-07-28":"2024-03-18"].agg(["max", "idxmax"])
last_time_this_high = ten_year.loc[:"2023-10-31"][ten_year.loc[:"2023-10-31"] >= 0.0096].index[-1]

# the yields per maturity on the last day of the limit of 0.25%
fixedincome = FixedIncome(start_date="2012-01-01", end_date="2024-12-31")

curve = fixedincome.get_government_bond_yield_curve(countries="Japan")
curve = curve["Japan"]
curve.index = curve.index.astype(str)
per_maturity = curve.loc[["2022-12-19", "2024-12-30"], ["1Y", "2Y", "3Y", "4Y", "5Y", "6Y", "7Y", "8Y", "9Y", "10Y", "15Y", "20Y"]].T
nine_above_ten = curve["9Y"] > curve["10Y"]
days_in_2022, days_before_2022 = nine_above_ten.loc["2022-01-01":"2022-12-19"].sum(), nine_above_ten.loc[:"2021-12-31"].sum()

# the Bank of Japan's total assets in January 2023
balance_sheet = economics.get_central_bank_balance_sheet(countries="Japan")
assets = balance_sheet["Japan"].dropna() / 1e6
assets.index = assets.index.astype(str)
rise_in_january_2023 = assets.loc["2023-01"] - assets.loc["2022-12"]
```
{% endcapture %}
{% include ft-chart.html id="ycc-exit" src="/assets/data/article-charts.json" label="Japan's 10-year government bond yield and the Bank of Japan's upper limit for it, daily, 4 January 2022 to 30 December 2024, and the yield per maturity on 19 December 2022 and 30 December 2024" code=code_exit mcp="What was Japan's daily 10-year government bond yield from 12 December 2022 to 31 January 2023, and by how much did it change on 20 December 2022?" %}

**On 20 December 2022 the Bank raised its limit to 0.5%, and the 10-year yield rose 15 basis points that day, to 0.43% from 0.28%.** It was the largest rise in one day since August 2003. The yen gained 2.9% against the dollar the same day.

The reason the Bank gave was that the bond market had stopped working properly, and the second tab shows what it meant. On 19 December 2022 a 9-year bond yielded 0.29%, a 10-year bond 0.28% and a 15-year bond 0.86%. The Bank was pricing the bonds around ten years and the market was pricing the rest. A 9-year yield above the 10-year yield occurred on 37 trading days in 2022 and on none from 2012 to 2021. A yield curve with a dent in it is of little use as the reference for corporate bonds and loans, which was the point of having a 10-year yield in the first place.

The market went straight on to test the new limit. The yield closed at or above 0.5% on 39 days up to 9 March 2023, and the Bank's assets rose by ¥29.9 trillion in January 2023 alone, the largest rise in a single month since the series starts in April 1998.

On 28 July 2023 the Bank said it would buy at 1.0% and treat 0.5% as a reference. The yield reached 0.96% on 1 November 2023, the highest since April 2012, and never touched 1.0%.

On 19 March 2024 the Bank dropped the target together with the negative policy rate. The 10-year yield closed at 0.74% that day, 3 basis points lower than the day before, because a limit of 1.0% had nothing left to hold back. At the end of December 2024 the yield was 1.11%.

## Then and Now: Australia's Yield Target Went in Three Days

One other central bank tried the same thing in these years, and its exit shows what the Bank of Japan avoided. On 19 March 2020 the Reserve Bank of Australia set a target of around 0.25% for the 3-year government bond yield, the same level as its policy rate, and on 3 November 2020 it lowered both to 0.1%. The target was meant to back up a forecast, namely that the policy rate would stay where it was for about three years. Australian 2- and 3-year yields and the policy rate in 2020 and 2021:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2019-01-01", end_date="2022-12-31")

curve = fixedincome.get_government_bond_yield_curve(countries="Australia")
curve = curve["Australia"]
curve.index = curve.index.astype(str)

economics = Economics(start_date="2019-01-01", end_date="2022-12-31")

cash_rate = economics.get_central_bank_policy_rate(countries="Australia", period="daily")
cash_rate = cash_rate["Australia"].dropna()
cash_rate.index = cash_rate.index.astype(str)

australia = pd.DataFrame({"3-year yield": curve["3Y"], "2-year yield": curve["2Y"], "Cash rate target": cash_rate})
australia = australia.dropna(subset=["3-year yield", "2-year yield"])
australia["Cash rate target"] = australia["Cash rate target"].ffill()
chart = australia.loc["2020-01-02":"2021-12-31"]

# the target of 0.1% up to the day before the inflation figure of 27 October 2021
quiet = australia.loc["2020-11-03":"2021-10-26", "2-year yield"]
quiet_low_high_days = quiet.agg(["min", "max", "count"])

# the three trading days after it
last_days = australia.loc["2021-10-26":"2021-11-02"]
rise = australia.loc["2021-10-29"] - australia.loc["2021-10-26"]

# the first rise of the cash rate target after that
first_rise = cash_rate.loc["2021-11-03":][cash_rate.loc["2021-11-03":] > 0.001].index[0]
```
{% endcapture %}
{% include ft-chart.html id="ycc-then-now" src="/assets/data/article-charts.json" label="Yields of Australian government bonds with 2 and 3 years to maturity and the Reserve Bank of Australia's cash rate target, daily, 2 January 2020 to 31 December 2021" code=code_then_now mcp="What were the yields of Australian government bonds with 2 and 3 years to maturity on each day from 20 October 2021 to 5 November 2021, from the government bond yield curve of Australia?" %}

**Between 26 and 29 October 2021 the Australian 2-year yield rose to 0.68% from 0.14%, which is 54 basis points in three trading days.** In the 247 trading days before that, from 3 November 2020, it had stayed between 0.00% and 0.20%.

The target applied to one bond, which matured in April 2024 and by then had two and a half years left. On 27 October 2021 inflation came in higher than expected, and the market concluded that the policy rate would rise well before 2024. The Reserve Bank did not buy. Its own review of the episode puts the yield of that bond at 0.77% two days later, against a target of 0.1%. On 2 November the target was dropped. The policy rate went up from 4 May 2022. The review called the exit "disorderly" and wrote that it "caused some reputational damage to the Bank".

The two targets were built differently. Australia's was tied to a date and to a forecast for the policy rate, so there was nothing to adjust when the forecast stopped being believed. Japan's was a level, and the Bank could move a level. It moved it twice before the market forced it to, and by the time it let go the limit stood above the yield.

Both targets held with little buying for as long as inflation was below what the central bank aimed for. Japan's was gone within two years of inflation passing 2%, and Australia's within a week of one inflation figure. So for a capped bond market I would watch the yields of the maturities next to the capped one, where the dent shows first, next to what the central bank buys per month and the exchange rate. Japan's six quiet years say little about whether a cap can hold, because inflation did not test it until 2022. When it did, the cost showed up in the yen before it showed up in the bond, and the Bank went on paying it for 15 months before the cap went.


### Data and method

**Source:** the Japanese Ministry of Finance's daily [interest rates of Japanese government bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"}, 1 to 40 years, 4 January 2012 to 30 December 2024, with the daily changes back to 1998. The U.S. Treasury's daily [par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} for the US 10-year yield. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} and [US dollar exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements. The Bank of Japan's total assets at the end of each month from the [Bank of Japan Accounts](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"}, April 1998 to December 2024. Japan's consumer price index from the Statistics Bureau of Japan, and for Australia the Reserve Bank of Australia's [government bond yields](https://www.rba.gov.au/statistics/tables/){:target="_blank"} (table F2), 2 January 2020 to 31 December 2021.

**How the series is built:** the Ministry of Finance's rates are yields at the close of each trading day for a bond with exactly that maturity, read from a curve through the prices of all government bonds. The Reserve Bank of Australia's 2- and 3-year yields are read in the same way between the bonds on either side of that maturity. The policy rate of Japan in the BIS series has no value from 4 April 2013 to 20 September 2016, the years in which the Bank steered the amount of money and named no rate. It is -0.1% from 21 September 2016 and the middle of the range of 0% to 0.1% from 21 March 2024. Total assets of the Bank of Japan hold government bonds, loans to banks and its other assets together.

**What I did to it:** I count the cap in its narrow form from 21 September 2016 to 19 December 2022, the last day of the limit of 0.25%, which is 1,524 trading days in Japan. The gap in yields is the US 10-year yield minus the Japanese one on days when both bond markets and the currency market were open. The loss of the yen is the change in the number of dollars one yen buys. Total assets are converted from millions to trillions of yen, their yearly growth is the change from December to December, and the share of the economy divides them by the nominal gross domestic product of that calendar year. Inflation is the change in consumer prices on the same month a year earlier. The upper limit in the fifth chart is my own series of the levels in the Bank of Japan's statements.

**Limits:** the 10-year rate of the Ministry of Finance comes from a fitted curve, so it stood up to 4 basis points above the 0.25% at which the Bank bought one named bond. Total assets hold more than bonds: loans to banks grew in 2020 and were repaid in 2022, which is why I compare 2017 to 2019 with 2014 to 2016 and leave the later years out of the average. The correlation of 0.96 is between the daily levels of two series that both rose during 2022. The Australian target applied to the bond of April 2024 and not to a fixed maturity, so the 2-year yield here is the nearest series and stands a little below what that bond yielded in the last days. The decisions, dates and quotes come from the two central banks' own documents, and the date of the yen purchase from the Ministry of Finance's record of its interventions.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of Japan, "[New Framework for Strengthening Monetary Easing: Quantitative and Qualitative Monetary Easing with Yield Curve Control](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921a.pdf){:target="_blank"}" (21 September 2016), the decision itself, and the "[Comprehensive Assessment](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921b.pdf){:target="_blank"}" published with it, which explains why the Bank wanted long yields higher. Bank of Japan, "[Changes in the Monetary Policy Framework](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}" (19 March 2024), the decision that dropped the target. Reserve Bank of Australia, "[Review of the Yield Target](https://www.rba.gov.au/monetary-policy/reviews/yield-target/){:target="_blank"}" (June 2022), the bank's own account of its exit.

{% include ft-charts-script.html %}
