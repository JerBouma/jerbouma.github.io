---
title: "Japan's Yield Curve Control Held the 10-Year Yield Near Zero"
seo_title: "Yield Curve Control in Japan Explained: 2016 to 2024"
date: 2031-03-04 15:00:00 +0100
last_modified_at: 2029-07-03
permalink: /articles/yield-curve-control-japan
excerpt: "In 2016 the Bank of Japan promised to hold its 10-year bond yield near zero, and for years the promise alone did most of the work. Then inflation abroad pushed the pressure onto the yen."
description: "Yield curve control in Japan explained: the Bank of Japan held the 10-year yield within 0.29 points of zero for 1,524 trading days, and the yen fell 23.3%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Central banks usually set the rate for one night and leave longer rates to the market. In 2016 the Bank of Japan decided to name the price of a 10-year loan to the government as well."
cover:
  image: /assets/images/articles/yield-curve-control-japan/cover.jpg
  alt: "Office towers of the Marunouchi and Otemachi districts of Tokyo behind a row of pine trees, seen across the gravel plaza in front of the Imperial Palace on a clear day."
  credit: "Skyscrapers in Chiyoda-ku, Tokyo, view from Imperial Palace Plaza, Samuele Schirò, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Skyscrapers_in_Chiyoda-ku,_Tokyo,_view_from_Imperial_Palace_Plaza_(2015-05-17_by_Samuele_Schir%C3%B2_@Pixabay_1189079).jpg"
  position: "50% 45%"
  creator: "Samuele Schirò"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

For most of the years since its bubble burst in the early 1990s, Japan lived with low growth and prices that hardly rose or even fell. In 2013 the Bank of Japan set out to change that by buying government bonds on a large scale, and in early 2016 it went a step further and started to charge banks for part of the money they kept with it. Neither brought inflation to the 2% the Bank was aiming for.[^assessment] In September 2016 it tried something new. A bond's yield is the yearly return an investor earns by buying it and holding it, and the more investors pay for the bond, the lower that yield is. The Bank named the yield it wanted on the 10-year government bond.[^framework]

That raises two questions. How does a central bank hold a price in one of the largest bond markets in the world, and what does it cost to do so? This is the story of the six years in which that promise held with surprisingly little effort, and of the year in which the bill arrived.

## Long Rates Fell Further Than the Bank Wanted

In the autumn of 2014 the Bank raised its yearly bond purchases by more than half. Investors who wanted a safe return had fewer and fewer places left to find one, and over the first half of 2016 they bid up the prices of the longest bonds until these paid almost nothing:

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

**By the summer of 2016, lending to the Japanese government for 30 years paid almost nothing.**

That hurt the people the Bank needed on its side. A bank earns the difference between what it pays on deposits and what it receives on loans, and that difference shrinks when long rates fall towards short ones. Life insurers and pension funds have promised payments decades ahead and need long bonds that pay something. The Bank said so itself, in a review published with its new policy: an excessive decline in long rates "lowers the rates of return on insurance and pension products".[^assessment]

So when the Bank named its level for the 10-year yield, "around zero", it set it slightly above where the market stood. The longest yields came off their lows in the months after. Yields rose in other countries too in late 2016, so I can't put all of that down to the Bank.

## A Promise to Buy at One Price

Under the new policy, known as yield curve control (the yield curve is the line of yields from short loans to long ones), the Bank set two rates. The first was the negative rate it had introduced in January. The second was the 10-year yield. To hold it, the Bank offered to buy 10-year bonds at a yield it named itself, in whatever amount the market wanted to sell. Over the next six years, while borrowing costs elsewhere went down in the pandemic and up again after it, the Japanese yield barely moved:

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

**For six years the 10-year yield stayed so close to zero that the American one moved more than six times as much.**

The Bank widened the room around zero twice along the way, and the yield used most of that room in both directions. In the summer of 2019, when yields fell around the world, the Bank let the Japanese yield slip below its range for a while. In 2022 the yield sat at the top of its range for weeks on end, held there by the Bank's offer to buy.

That mattered well beyond the bond market. The 10-year government yield is the rate from which mortgages, corporate bonds and bank loans in a country are priced. By fixing it, the Bank kept borrowing costs in Japan low while they rose by several percentage points elsewhere.

## Once Believed, the Promise Cost Little

The new policy changed who set what. Up to September 2016 the Bank fixed an amount and the market found the price. After it, the Bank fixed the price and the amount became whatever investors offered. When investors believe a price will hold, few of them bother to sell at it, and the central bank has little to buy:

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

**In the first three years of the yield target, the Bank's balance sheet grew by less than half as much a year as in the three years before.**

The Bank's statement of 2016 kept its old yearly amount as a guide, but it no longer had to reach it. Its balance sheet kept growing all the same, because it never sold what it had bought. By the end of 2023 the Bank's assets were worth more than a full year of Japan's economic output, against about four fifths when the target began. A yield target makes each year cheaper for as long as it is believed, but the pile of bonds at the central bank goes on rising for as long as it lasts.

## In 2022 the Pressure Moved to the Yen

The test came from abroad. In 2022 inflation rose across the rich world after the pandemic and the war in Ukraine, and the Federal Reserve and other central banks raised their rates quickly. Japan [held its own rate below zero through the whole inflation shock](/articles/macroeconomic-indicators-finance-toolkit). With the Japanese 10-year yield fixed and the American one free to rise, the gap between them widened, and the currency followed it:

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

**In under ten months the yen lost almost a quarter of its value against the dollar, and it had not been that weak in more than thirty years.**

Nearly all of the wider gap came from the American side. An investor could borrow yen at almost nothing and hold dollars at a much higher yield, and the more the US yield rose, the more that trade paid. The gap and the yen moved almost step for step through the year. Both were rising, and two series that rise at the same time can look linked even when they aren't. So this shows the timing and leaves the cause open.

For people in Japan the weak yen showed up in the shops. The country buys most of its energy abroad, and from the spring of 2022 inflation rose above the Bank's target for the first time in years. In September the Ministry of Finance sold dollars to buy yen, for the first time in 24 years.[^mof] So in the same weeks the government was spending its reserves to support the yen while the central bank was creating yen to hold the bond.

## The Bank Let Go One Step at a Time

The Bank of Japan raised its limit twice, each time to a level above where the market stood, and dropped the target once it no longer held anything back. The first move came late in 2022, when the bond market around the limit had started to bend:

{% capture code_exit %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1998-01-01", end_date="2025-12-31")

ten_year = economics.get_long_term_interest_rate(countries="Japan", period="daily")
ten_year = ten_year["Japan"].dropna()
ten_year.index = ten_year.index.astype(str)

# the highest 10-year yield the Bank of Japan allowed, from its statements
limit = pd.Series(float("nan"), index=ten_year.index)
limit.loc["2021-03-19":] = 0.0025
limit.loc["2022-12-20":] = 0.005
limit.loc["2023-07-28":] = 0.01
limit.loc["2024-03-19":] = float("nan")

chart_2025 = pd.DataFrame({"10-year yield": ten_year, "Upper limit": limit}).loc["2022-01-04":"2025-12-30"]
chart = chart_2025.loc[:"2024-12-30"]

# the three steps
around_the_steps = ten_year.loc[["2022-12-19", "2022-12-20", "2023-07-27", "2023-07-28", "2024-03-18", "2024-03-19", "2024-12-30"]]
daily_change = ten_year.diff()
last_rise_this_large = daily_change.loc[:"2022-12-19"][daily_change.loc[:"2022-12-19"] >= 0.00149].index[-1]
at_the_limit = ten_year.loc["2022-12-20":"2023-07-27"]
days_at_or_above_0_5 = (at_the_limit >= 0.005).sum()
highest_under_the_last_limit = ten_year.loc["2023-07-28":"2024-03-18"].agg(["max", "idxmax"])
last_time_this_high = ten_year.loc[:"2023-10-31"][ten_year.loc[:"2023-10-31"] >= 0.0096].index[-1]

# where it stood at the end of 2025, and when it was last that high before
end_of_2025 = ten_year.loc["2025-12-30"]
last_time_as_high_as_end_2025 = ten_year.loc[:"2024-12-31"][ten_year.loc[:"2024-12-31"] >= end_of_2025].index[-1]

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
{% include ft-chart.html id="ycc-exit" src="/assets/data/article-charts.json" label="Japan's 10-year government bond yield and the Bank of Japan's upper limit for it, daily, 4 January 2022 to 30 December 2024 and to 30 December 2025, and the yield per maturity on 19 December 2022 and 30 December 2024" code=code_exit mcp="What was Japan's daily 10-year government bond yield from 12 December 2022 to 31 January 2023, by how much did it change on 20 December 2022, and at what level did it close on 30 December 2025?" %}

**Just before Christmas 2022 the Bank raised its limit, and the yield jumped by the most in one day in almost twenty years.**

The reason the Bank gave was that the bond market had stopped working properly, in particular the relationship between yields on bonds of different maturities.[^dec2022] The Bank was setting the price of bonds around ten years and the market was setting the rest, so bonds just shorter than ten years paid more than the 10-year bond itself. That made the yield curve of little use as the reference for corporate bonds and loans, which was the point of having a 10-year yield in the first place. Investors tested the new limit straight away, and in January 2023 the Bank's balance sheet grew by more than in any month since the series begins in 1998.

In the summer of 2023 the Bank moved its limit to 1.0%.[^jul2023] The yield came close to 1.0% that autumn but never reached it. In March 2024 the Bank dropped the target together with the negative rate, and the yield hardly reacted, because there was nothing left for the limit to hold back.[^mar2024]

After that the Bank raised its rate step by step, in the summer of 2024, early in 2025 and again just before Christmas 2025, and the 10-year yield went up with it. It ended 2025 at just over 2%, its highest level in almost 27 years.

## Then and Now: Australia's Target Went in a Week

One other central bank tried a yield target in these years, and its exit shows what the Bank of Japan avoided. In March 2020, as the pandemic closed down much of the economy, the Reserve Bank of Australia set a target for the 3-year government bond yield at the same level as its own rate, and later lowered both to 0.1%. The target was there to back up a forecast that the Reserve Bank's own rate would not rise for about three years. It held for a year and a half, until one figure changed the market's mind:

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

**One higher-than-expected inflation figure in October 2021 broke Australia's target within days.**

The target applied to one bond, which matured in April 2024. When inflation came in higher than expected, the market concluded that rates would rise well before then, and the yield on that bond rose far above the target. The Reserve Bank did not buy, and it dropped the target a few days later. Its own review called the exit "disorderly" and wrote that it "caused some reputational damage to the Bank".[^rba]

The two targets were built differently. Australia's was tied to a date and a forecast, so once the forecast was no longer believed there was nothing to adjust. Japan's was a level, and a level can be moved. The Bank of Japan moved it twice before the market could break it, and when it finally let go, the limit stood above the yield.

Both targets held with little buying for as long as inflation stayed below what the central bank aimed for, and neither survived inflation for long. So for a capped bond market I would watch the yields of the maturities next to the capped one, where the strain shows first, together with how much the central bank buys each month and the exchange rate. Japan's six quiet years say little about whether such a cap can hold, because inflation did not test it until 2022. When it did, the cost showed up in the yen before it showed up in the bond.

[^framework]: [Bank of Japan, New Framework for Strengthening Monetary Easing, 21 September 2016](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921a.pdf){:target="_blank"}
[^assessment]: [Bank of Japan, Comprehensive Assessment, 21 September 2016](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921b.pdf){:target="_blank"}
[^mof]: [Ministry of Finance Japan, foreign exchange intervention operations](https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html){:target="_blank"}
[^dec2022]: [Bank of Japan, statement on monetary policy, 20 December 2022](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2022/k221220a.pdf){:target="_blank"}
[^jul2023]: [Bank of Japan, conducting yield curve control with greater flexibility, 28 July 2023](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2023/k230728a.pdf){:target="_blank"}
[^mar2024]: [Bank of Japan, Changes in the Monetary Policy Framework, 19 March 2024](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}
[^rba]: [Reserve Bank of Australia, Review of the Yield Target, June 2022](https://www.rba.gov.au/monetary-policy/reviews/yield-target/){:target="_blank"}

### Data and method

**Source:** the Japanese Ministry of Finance's daily [interest rates of Japanese government bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"}, 1 to 40 years, 4 January 2012 to 30 December 2024, up to 30 December 2025 for the second tab of the fifth chart, with the daily changes back to 1998. The U.S. Treasury's daily [par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} for the US 10-year yield. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} and [US dollar exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements. The Bank of Japan's total assets at the end of each month from the [Bank of Japan Accounts](https://www.stat-search.boj.or.jp/index_en.html){:target="_blank"}, April 1998 to December 2024. Japan's consumer price index from the Statistics Bureau of Japan, and for Australia the Reserve Bank of Australia's [government bond yields](https://www.rba.gov.au/statistics/tables/){:target="_blank"} (table F2), 2 January 2020 to 31 December 2021.

**How the series is built:** the Ministry of Finance's rates are yields at the close of each trading day for a bond with exactly that maturity, read from a curve through the prices of all government bonds. The Reserve Bank of Australia's 2- and 3-year yields are read in the same way between the bonds on either side of that maturity. The policy rate of Japan in the BIS series has no value from 4 April 2013 to 20 September 2016, the years in which the Bank steered the amount of money and named no rate. It is -0.1% from 21 September 2016 and the middle of the range of 0% to 0.1% from 21 March 2024. Total assets of the Bank of Japan hold government bonds, loans to banks and its other assets together.

**What I did to it:** I count the cap in its narrow form from 21 September 2016 to 19 December 2022, the last day of the limit of 0.25%, which is 1,524 trading days in Japan. The gap in yields is the US 10-year yield minus the Japanese one on days when both bond markets and the currency market were open. The loss of the yen is the change in the number of dollars one yen buys. Total assets are converted from millions to trillions of yen, their yearly growth is the change from December to December (¥84.1 trillion a year on average from 2014 to 2016 and ¥32.2 trillion from 2017 to 2019), and the share of the economy divides them by the nominal gross domestic product of that calendar year. Inflation is the change in consumer prices on the same month a year earlier. The upper limit in the fifth chart is my own series of the levels in the Bank of Japan's statements.

**Limits:** the 10-year rate of the Ministry of Finance comes from a fitted curve, so it stood up to 4 basis points above the 0.25% at which the Bank bought one named bond. Total assets hold more than bonds: loans to banks grew in 2020 and were repaid in 2022, which is why I compare 2017 to 2019 with 2014 to 2016 and leave the later years out of the average. The correlation of 0.96 is between the daily levels of two series that both rose during 2022. The Australian target applied to the bond of April 2024 and not to a fixed maturity, so the 2-year yield here is the nearest series and stands a little below what that bond yielded in the last days. The decisions, dates and quotes come from the two central banks' own documents, and the date of the yen purchase from the Ministry of Finance's record of its interventions.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of Japan, "[New Framework for Strengthening Monetary Easing: Quantitative and Qualitative Monetary Easing with Yield Curve Control](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921a.pdf){:target="_blank"}" (21 September 2016), the decision itself, and the "[Comprehensive Assessment](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921b.pdf){:target="_blank"}" published with it, which explains why the Bank wanted long yields higher. Bank of Japan, "[Changes in the Monetary Policy Framework](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}" (19 March 2024), the decision that dropped the target. Reserve Bank of Australia, "[Review of the Yield Target](https://www.rba.gov.au/monetary-policy/reviews/yield-target/){:target="_blank"}" (June 2022), the bank's own account of its exit.

{% include ft-charts-script.html %}
