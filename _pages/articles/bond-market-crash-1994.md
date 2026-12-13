---
title: "The 1994 Bond Market Crash Began With a Quarter-Point Hike"
seo_title: "1994 Bond Market Crash: How a Quarter-Point Hike Cost 16%"
date: 2027-03-16 15:00:00 +0100
last_modified_at: 2027-03-16
permalink: /articles/bond-market-crash-1994
excerpt: "On 4 February 1994 the Federal Reserve raised its rate by a quarter point. Nine months later the 10-year Treasury yield was 2.24 percentage points higher, at 8.05%, and a 30-year bond had lost 15.9% with its coupons included."
description: "The 1994 bond market crash explained with daily Treasury yields: a quarter-point hike, a 10-year yield up 2.24 points to 8.05% and a 15.9% loss on 30-year bonds."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The first rate increase in five years was the smallest the Federal Reserve could make. Bond investors spent the rest of 1994 guessing how many more would follow, and they guessed too high."
key_points:
  - "The 10-year Treasury yield rose from 5.81% on 3 February 1994, the day before the first increase, to 8.05% on 7 November, which is 2.24 percentage points in nine months."
  - "On 9 May 1994 the 2-year yield was 2.51 percentage points above the federal funds target, against 1.05 points on average in 1993: investors priced in far more increases than had been made."
  - "A 30-year bond bought on 3 February 1994 had lost 15.9% by 4 November with coupons included, and the loss was gone by 9 May 1995, after yields had fallen back."
cover:
  image: /assets/images/articles/bond-market-crash-1994/cover.jpg
  alt: "The white marble front of the Eccles Building of the Federal Reserve in Washington under a blue sky, with an eagle sculpture above the entrance and a flag on the roof."
  credit: "The Eccles Building of the Federal Reserve in Washington, 2011, Federal Reserve, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  position: "50% 50%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 4 February 1994 the Federal Reserve raised its target for the federal funds rate to 3.25% from 3.00%, the first increase in five years. On 7 November the 10-year Treasury yield stood at 8.05%, which is 2.24 percentage points above its level on the day before that increase.

How did a quarter of a point start what Fortune magazine called [the great bond massacre](https://fortune.com/article/the-great-bond-massacre-fortune-1994){:target="_blank"}? The first step told investors that three years of falling rates were over, and for the rest of the year they priced in more tightening than the Fed would ever deliver. A 30-year Treasury bond bought the day before the increase had lost 15.9% nine months later, coupons included. Bond prices depend on where investors think the policy rate is going, and the first change of direction moves that view much more than a quarter of a point. I follow the episode from 1993 to 1995 with the daily yield curve rates of the US Treasury and the policy rates of the Bank for International Settlements.

## The 10-Year Yield Rose 2.24 Points in Nine Months

The federal funds target had been at 3.00% since September 1992, the end of a long series of cuts. The statement of 4 February 1994 said that the Federal Open Market Committee had decided to "[increase slightly the degree of pressure on reserve positions](https://www.federalreserve.gov/fomc/19940204default.htm){:target="_blank"}", and it was [the first time the committee announced a change after its meeting](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/effects-of-fomc-communications-before-policy-tightening-in-1994-and-2004-20150924.html){:target="_blank"}. Six more increases followed, the last on 1 February 1995, and they took the target to 6.00%. Treasury yields with 2, 10 and 30 years to maturity over those years, and in the second tab up to December 2025:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")

all_yields = fixedincome.get_treasury_rates()
all_yields.index = all_yields.index.astype(str)
all_yields = all_yields.loc["1993-01-01":"2025-12-31", ["2 Year", "10 Year", "30 Year"]]

# the last reading of each month, for the chart to December 2025
month_ends = all_yields.groupby(all_yields.index.str[:7]).last()
latest = all_yields.loc["2025-12-31"]

# the first chart, 1993 to 1995
yields = all_yields.loc[:"1995-12-31"]

# the rise from the day before the first increase to each yield's highest level
before = yields.loc["1994-02-03"]
highest = yields.loc["1994-02-03":"1995-12-31"].max()
rise = highest - before

# the 10-year yield minus the 2-year yield
slope = yields["10 Year"] - yields["2 Year"]
```
{% endcapture %}
{% include ft-chart.html id="b94-yields" src="/assets/data/article-charts.json" label="US Treasury yields with 2, 10 and 30 years to maturity, 1993 to 1995 and 1993 to 2025" code=code_yields mcp="What were the daily US Treasury par yields for the 2-year, 10-year and 30-year maturities from January 1993 to December 2025, by how much did each rise between 3 February 1994 and its highest level in 1994, and where did each stand at the end of December 2025?" %}

**The 10-year yield went from 5.81% on 3 February 1994 to 8.05% on 7 November, a rise of 2.24 percentage points, or 224 basis points, in nine months.**

The yield had turned before the Fed did. Its low was 5.19% on 15 October 1993, so 62 basis points of the rise came before the first increase and the whole move from low to high was 286 basis points.

The short end moved most. The 2-year yield rose from 4.28% to 7.74% on 23 December 1994, which is 346 basis points, and the 30-year yield rose 185 basis points.

The curve therefore flattened. The 10-year yield was 153 basis points above the 2-year yield on 3 February and 15 basis points above it on 30 December. That pattern points at the cause, as a sell-off led by short maturities has more to do with the expected path of the policy rate than with inflation in the distant future.

Up to the end of 2025 the 10-year yield did not get back to the 8.05% of November 1994, and on 4 August 2020 it was down to 0.52%. In December 2025 it closed the month at 4.18%.

## Investors Priced In More Than the Fed Delivered

How much tightening did the market expect? The 2-year yield gives a rough answer, because it is close to the average policy rate that investors expect over the next two years, plus a premium for risk. Its distance to the federal funds target then shows how many increases are priced in. The target and the 2-year yield, with the gap between them in the second tab:

{% capture code_policy %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-31")

yields = fixedincome.get_treasury_rates()
yields.index = yields.index.astype(str)

economics = Economics(start_date="1990-01-01", end_date="2022-12-31")

policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.reindex(yields.index).ffill()

rates = pd.DataFrame({"Federal funds target": policy, "2-year yield": yields["2 Year"]})
rates["Gap"] = rates["2-year yield"] - rates["Federal funds target"]

# the days on which the target changed, and the gap before and during the increases
steps = policy[policy.diff() != 0].loc["1994-01-01":"1995-02-28"]
average_1993 = rates.loc["1993-01-01":"1993-12-31", "Gap"].mean()
widest = rates.loc["1994-01-01":"1995-12-31", "Gap"].agg(["idxmax", "max"])

rates = rates.loc["1993-01-01":"1995-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="b94-policy" src="/assets/data/article-charts.json" label="Federal funds target and the 2-year Treasury yield, 1993 to 1995" code=code_policy mcp="Using the BIS central bank policy rate of the United States and the daily 2-year US Treasury par yield, what was the 2-year yield minus the policy rate on average in 1993, on 3 February 1994 and on 9 May 1994, and on which dates between February 1994 and February 1995 did the policy rate change?" %}

In 1993 the 2-year yield was 105 basis points above the target on average, and on the day before the first increase the gap was 128. So investors already expected higher rates, and a quarter of a point was less than they had priced in.

**On 9 May 1994 the 2-year yield was 251 basis points above the federal funds target, with only three quarter-point increases made.** The target was 3.75% that day and the 2-year yield 6.26%.

Each increase had raised expectations of the next ones by more than its own size. The Fed moved faster after that, with half a point on 17 May and on 16 August and three quarters of a point on 15 November. The 2-year yield kept ahead of it, and at the end of 1994 the gap was 219 basis points.

The market overshot. The 2-year yield peaked at 7.74% in December 1994, and the target never went above the 6.00% it reached on 1 February 1995. Five months later the Fed made its first cut, and at the end of 1995 the 2-year yield was 32 basis points below the target. That investors expected a rate near 8% is my reading of the 2-year yield. The yield also holds a risk premium that these series can't separate from expectations, and a premium that rose in a year of losses would look the same in the chart.

## The First Day Was Ordinary and the Year Was Not

Was 4 February itself a shock? One way to judge a daily move is to divide it by the volatility of the moves before it, here the standard deviation of the 252 daily changes that preceded it. A move of two or more times that volatility is rare in a calm market. The daily changes in the 10-year yield, and the same changes in units of volatility in the second tab:

{% capture code_moves %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-31")

yields = fixedincome.get_treasury_rates()

# yields change in points, so the changes are differences and not percentages
econometrics = Econometrics(data=yields[["10 Year"]].dropna(), changes="difference")

moves = econometrics.get_move_significance()
moves.index = moves.index.astype(str)

change = moves["Return"]["10 Year"]
multiple = moves["Volatility Multiple"]["10 Year"]

# the day of the first increase, and the large moves per year
first_day = moves.loc["1994-02-04"]
rises_of_10bp = {year: (change.loc[f"{year}-01-01":f"{year}-12-31"] >= 0.001 - 1e-9).sum() for year in (1993, 1994)}
beyond_two = {year: (multiple.loc[f"{year}-01-01":f"{year}-12-31"].abs() > 2).sum() for year in (1993, 1994)}
```
{% endcapture %}
{% include ft-chart.html id="b94-moves" src="/assets/data/article-charts.json" label="Daily changes in the 10-year Treasury yield, 1993 to 1994" code=code_moves mcp="How unusual was the daily change in the 10-year US Treasury par yield on 4 February 1994 and on 4 April 1994, measured in units of its trailing one-year volatility of daily changes, and when was the last rise at least as large before 4 February 1994?" %}

On 4 February the 10-year yield rose 13 basis points, to 5.94%. That was 2.5 times the volatility of the year before and the largest rise in three months, since 1 November 1993. It was a bad day for bondholders, of a kind that came around every few months.

**The damage came from repetition, as the 10-year yield rose 10 basis points or more on 23 days in 1994, against 8 days in 1993.**

It moved more than twice its trailing volatility on 22 days, up or down, against 9 the year before. The largest move is the one recorded on 4 April.

On Friday 1 April the employment report showed [456,000 new payroll jobs in March](https://www.bls.gov/news.release/history/empsit_040194.txt){:target="_blank"}, and the Treasury's series has no reading for that Good Friday. The yield of 4 April was 39 basis points above that of 31 March, which is 7.5 times its volatility.

Between 4 February and 7 November the yield rose on 98 of 190 trading days and fell on 76, so there were plenty of days on which prices recovered.

The ten largest daily rises add up to 190 basis points, against a net rise of 224 over the whole period. An investor who waited for calm before judging the new level of yields got few chances to do so. The Bank for International Settlements gave forced selling a part in this in [its annual report on that year](https://www.bis.org/publications/annual-report-1995){:target="_blank"}: investors who had borrowed to hold bonds had to sell into falling prices to meet margin calls, and holders of mortgage securities sold Treasuries to hedge. The daily yields are in line with that account, but they can't confirm it.

## A 30-Year Bond Lost 15.9% With Coupons Included

What did the rise in yields cost? The return on a bond has two parts, the coupon income and the change in its price, and the price of a long bond falls further for the same rise in yield. I follow three Treasuries bought at par on 3 February 1994, each with a coupon equal to that day's yield, and price them every day at the Treasury yield for their remaining life. Their return with coupons included:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-31")

yields = fixedincome.get_treasury_rates()
yields.index = yields.index.astype(str)

maturities = {"3 Month": 0.25, "6 Month": 0.5, "1 Year": 1, "2 Year": 2, "3 Year": 3,
              "5 Year": 5, "7 Year": 7, "10 Year": 10, "20 Year": 20, "30 Year": 30}


def total_return(start, years, end):
    # a bond bought at par on the start date, with a coupon equal to that day's yield
    coupon = yields.loc[start, f"{years} Year"]
    result = {}
    for day in yields.loc[start:end].index:
        elapsed = (pd.Timestamp(day) - pd.Timestamp(start)).days / 365.25
        remaining = years - elapsed
        # the yield for the remaining life, between the two nearest maturities of that day
        curve = yields.loc[day, list(maturities)].dropna()
        bond_yield = np.interp(remaining, [maturities[name] for name in curve.index], curve.to_numpy(dtype=float))
        price = bond_model.get_bond_price(100, coupon, remaining, bond_yield, 2)
        accrued = bond_model.get_accrued_interest(100, coupon, remaining, 2)
        coupons_paid = int(elapsed * 2 + 1e-9) * coupon * 100 / 2
        result[day] = (price + accrued + coupons_paid) / 100 - 1
    return pd.Series(result)


returns = pd.DataFrame({f"{years}-year": total_return("1994-02-03", years, "1995-12-29") for years in (2, 10, 30)})

# the largest loss of each bond and the day it was reached
largest_loss = returns.agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="b94-returns" src="/assets/data/article-charts.json" label="Return with coupons on 2-year, 10-year and 30-year Treasuries bought on 3 February 1994, to December 1995" code=code_returns mcp="What were the US Treasury par yields for the 7-year, 10-year, 20-year and 30-year maturities on 3 February 1994, 9 May 1994, 4 November 1994, 30 December 1994 and 29 December 1995, so that I can price a 10-year and a 30-year bond bought at par on 3 February 1994 on those dates?" %}

**The 30-year bond was down 15.9% on 4 November 1994, with coupons included.** Its price had fallen 20.6% and nine months of coupon income gave 4.7 percentage points back.

The 10-year bond had its low on 9 May, 9.9% down, and ended the year 7.8% down: a price loss of 13.0% against 5.3 points of income.

The 2-year note never lost more than 1.8% and was back in profit on 29 July 1994, because a note that short repays its principal before a higher yield can do much to its price.

Losses on this scale are small next to what shares can do, but nobody holds Treasuries for that kind of risk, and many holders had borrowed against them. The best-known casualty was Orange County in California, which [filed for bankruptcy on 6 December 1994](https://www.ppic.org/publication/when-government-fails-the-orange-county-bankruptcy/){:target="_blank"} after its investment pool, built with borrowed money on the view that rates would stay low, had lost $1.64 billion. Higher dollar rates also made it harder for Mexico to roll over its short-term debt, one of the strands in [the Tequila crisis of December 1994](/articles/tequila-crisis-1994).

The losses did not last. Yields fell through 1995, to 5.58% for the 10-year at the end of December, and the 10-year bond was back at its purchase value on 3 May 1995 and the 30-year bond six days later. At the end of 1995 the two were 12.9% and 16.6% ahead. An investor who held on lost nothing over two years, and the higher yields of late 1994 were a good moment to buy. The losses that became permanent were those of investors who had to sell, because of leverage or redemptions.

## Then and Now: In 2022 Yields Rose Less and Bonds Lost More

The Fed's increases of 2022 make the comparison. The first came on 16 March 2022, again a quarter of a point, and [by 14 December the target range was 4.25% to 4.50%](https://www.federalreserve.gov/newsevents/pressreleases/monetary20221214a.htm){:target="_blank"}. Both episodes over their first 199 trading days, which for 2022 run to 30 December, with the policy rate, the 10-year yield and the return on a 10-year bond in three tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-31")

yields = fixedincome.get_treasury_rates()
yields.index = yields.index.astype(str)

economics = Economics(start_date="1990-01-01", end_date="2022-12-31")

policy = economics.get_central_bank_policy_rate(period="daily", rounding=5)["United States"].dropna()
policy.index = policy.index.astype(str)
policy = policy.reindex(yields.index).ffill()

maturities = {"3 Month": 0.25, "6 Month": 0.5, "1 Year": 1, "2 Year": 2, "3 Year": 3,
              "5 Year": 5, "7 Year": 7, "10 Year": 10, "20 Year": 20, "30 Year": 30}


def total_return(start, years, end):
    # a bond bought at par on the start date, with a coupon equal to that day's yield
    coupon = yields.loc[start, f"{years} Year"]
    result = {}
    for day in yields.loc[start:end].index:
        elapsed = (pd.Timestamp(day) - pd.Timestamp(start)).days / 365.25
        remaining = years - elapsed
        curve = yields.loc[day, list(maturities)].dropna()
        bond_yield = np.interp(remaining, [maturities[name] for name in curve.index], curve.to_numpy(dtype=float))
        price = bond_model.get_bond_price(100, coupon, remaining, bond_yield, 2)
        accrued = bond_model.get_accrued_interest(100, coupon, remaining, 2)
        coupons_paid = int(elapsed * 2 + 1e-9) * coupon * 100 / 2
        result[day] = (price + accrued + coupons_paid) / 100 - 1
    return pd.Series(result)


# the 199 trading days after the last day before each first increase
days = list(yields.index)
paths = {}
for label, start in (("1994", "1994-02-03"), ("2022", "2022-03-15")):
    span = days[days.index(start) : days.index(start) + 200]
    paths[f"Policy rate {label}"] = (policy.loc[span] - policy.loc[start]).values
    paths[f"10-year yield {label}"] = (yields.loc[span, "10 Year"] - yields.loc[start, "10 Year"]).values
    paths[f"Bond return {label}"] = total_return(start, 10, span[-1]).values
paths = pd.DataFrame(paths)

# how sensitive each 10-year bond was to its yield on the day it was bought
duration = {start: bond_model.get_modified_duration(100, yields.loc[start, "10 Year"], 10, yields.loc[start, "10 Year"], 2)
            for start in ("1994-02-03", "2022-03-15")}
```
{% endcapture %}
{% include ft-chart.html id="b94-then-now" src="/assets/data/article-charts.json" label="Policy rate, 10-year Treasury yield and 10-year bond return in the first 199 trading days after the first rate increase of 1994 and of 2022" code=code_then_now mcp="By how much did the BIS policy rate of the United States and the 10-year US Treasury par yield change between 3 February 1994 and 21 November 1994, and between 15 March 2022 and 30 December 2022?" %}

In 2022 the Fed did much more and the 10-year yield did less. The target rose 425 basis points in those 199 days, against 250 in 1994.

The 10-year yield rose 173 basis points, to 3.88% from 2.15%, against 222. In 1994 the long yield moved almost one for one with the policy rate. In 2022 it moved less than half as much.

**The 10-year bond of 2022 lost more all the same, 11.7% over the 199 days with coupons included, against 9.5% for the bond of 1994.** The price losses were close, 13.4% in 2022 and 14.1% in 1994.

The difference is in the income. A coupon of 5.81% paid 4.6 points over the period and a coupon of 2.15% paid 1.7.

A low coupon also makes a bond more sensitive to its yield: the modified duration, the percentage the price loses for a rise of one percentage point in yield, was 9.0 for the 10-year bond of March 2022 and 7.5 for the one of February 1994, which is how a smaller rise in yield produced nearly the same price loss.

So for a round of rate increases I would look at three things before the size of the first step. The first is the gap between the 2-year yield and the policy rate, which shows how much is priced in and whether that changes. The second is the level of yields at the start, which sets both the income that cushions a loss and the duration that makes it larger. The third is how much of the market is held with borrowed money. The first two can be read from the yield curve on any day, and the third could not be read from any public series in 1994.


### Data and method

**Source:** the daily "[par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}" of the US Department of the Treasury, 1990 to 2025, and the daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1990 to 2022.

**How the series is built:** the Treasury derives its rates each day from the closing bid prices of the most recently auctioned securities and reads the par yield at fixed maturities off the fitted curve, so they are constant maturity rates and not the yield of one bond. The policy rate is the federal funds target, and from December 2008 the midpoint of the target range.

**What I did to it:** daily changes are first differences in percentage points. The volatility multiple is a day's change divided by the standard deviation of the 252 changes before it. For the bond returns I took a bond bought at par with a coupon equal to that day's yield and two coupons a year, priced it each day at the yield for its remaining life, interpolated in a straight line between the two nearest maturities, and added accrued interest and the coupons paid, without reinvesting them. The yield chart that runs to December 2025 takes the last reading of each month.

**Limits:** a real Treasury bond trades at its own yield, which differs a little from the fitted curve, and an index of many bonds has a shorter duration than a newly issued one, so the returns here are those of three hypothetical bonds and not of the market. The 2-year yield holds a risk premium next to the expected policy rate. The role of leverage and mortgage hedging comes from the sources named in the text and can't be seen in the yields.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly and has the bond pricing ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert McCauley and Claudio Borio, "[The anatomy of the bond market turbulence of 1994](https://www.bis.org/publications/working-paper-32-anatomy-bond-market-turbulence-1994){:target="_blank"}" (BIS Working Paper 32, 1995), which finds that the market's own dynamics explain the episode better than changes in the economic outlook. John Campbell, "[Some Lessons from the Yield Curve](https://www.aeaweb.org/articles?id=10.1257/jep.9.3.129){:target="_blank"}" (Journal of Economic Perspectives, 1995), on how the US bond market responded to the policy shift of spring 1994. Julia Fernald, Frank Keane and Patricia Mosser, "[Mortgage Security Hedging and the Yield Curve](https://www.newyorkfed.org/research/quarterly_review/1994v19/v19n2article5.html){:target="_blank"}" (Federal Reserve Bank of New York Quarterly Review, 1994), on how hedging of mortgage securities may have magnified the rise in long yields.

{% include ft-charts-script.html %}
