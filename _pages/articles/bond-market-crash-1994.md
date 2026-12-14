---
title: "The 1994 Bond Market Crash Began With a Quarter-Point Hike"
seo_title: "1994 Bond Market Crash: How a Quarter-Point Hike Cost 16%"
date: 2027-03-16 15:00:00 +0100
last_modified_at: 2027-03-16
permalink: /articles/bond-market-crash-1994
excerpt: "Early in 1994 the Federal Reserve raised its interest rate by the smallest step it uses. Many owners of bonds had bought them with borrowed money, and it became one of the worst years bonds had known."
description: "The 1994 bond market crash explained with daily Treasury yields: a quarter-point hike, a 10-year yield up 2.24 points to 8.05% and a 15.9% loss on 30-year bonds."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Bonds were supposed to be the quiet part of the market. Then the Federal Reserve raised its interest rate for the first time in five years."
cover:
  image: /assets/images/articles/bond-market-crash-1994/cover.jpg
  alt: "The white marble front of the Eccles Building of the Federal Reserve in Washington under a blue sky, with an eagle sculpture above the entrance and a flag on the roof."
  credit: "The Eccles Building of the Federal Reserve in Washington, 2011, Federal Reserve, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  position: "50% 50%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the start of 1994 the American economy was doing well again. The recession of 1990 and 1991 was over, unemployment was coming down and prices were rising slowly. Owners of bonds had even more reason to be content, since interest rates had been falling for years, and a bond that pays a fixed interest becomes worth more when new bonds pay less.

On a Friday early in February the Federal Reserve, the American central bank, raised its interest rate by a quarter of a percentage point. By the autumn Fortune magazine was writing about [the great bond massacre](https://fortune.com/article/the-great-bond-massacre-fortune-1994){:target="_blank"}. How could such a small step do so much damage? A large part of the answer lies in what investors had been doing in the years before.

## Cheap Money Had Made Bonds Look Easy

To help the economy out of the recession, the Fed had [cut its rate time and again](https://www.richmondfed.org/publications/research/econ_focus/2015/q2/federal_reserve){:target="_blank"}, until it stood at 3% in the autumn of 1992. It then left it there for more than a year. Long-term bonds paid quite a bit more than that, and this gap was an invitation. An investor could borrow for a short period at the low rate, buy long-term bonds with the money and keep the difference. This is referred to as the carry trade.

**It worked for as long as interest rates stayed low, and almost everyone seemed to be doing it.** Hedge funds, banks and securities firms [all took part](https://www.bis.org/publications/annual-report-1995){:target="_blank"}, and some of them put up [only one or two cents](https://fortune.com/article/the-great-bond-massacre-fortune-1994){:target="_blank"} of their own for every dollar of bonds. Their buying pushed bond prices up further, which made the trade look even better. When American bonds no longer paid enough, they went looking in Europe and Latin America.

The weak spot was the borrowed money. Someone who owns a bond outright can sit out a fall in its price. Someone who borrowed nearly all of it gets a call from the lender, who wants more cash straight away.

## Greenspan Chose the Smallest Step

By the winter the economy was growing fast, and the Fed worried that inflation would follow. Nothing in the price figures showed it yet, so it would be acting [before there was a problem to point at](https://www.richmondfed.org/publications/research/econ_focus/2015/q2/federal_reserve){:target="_blank"}. Alan Greenspan, its chairman, had told Congress in January that rates were abnormally low and would have to go up at some point.

At the meeting itself several members wanted to start with half a point. Greenspan talked them out of it. "I've been around a long time watching markets behave," [he said](https://www.federalreserve.gov/monetarypolicy/files/FOMC19940204meeting.pdf){:target="_blank"}, and half a point had "a very high probability of cracking these markets". They settled on a quarter, and for the first time the committee [announced its decision straight after the meeting](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/effects-of-fomc-communications-before-policy-tightening-in-1994-and-2004-20150924.html){:target="_blank"}, in a statement of a few lines that spoke of [a "small increase"](https://www.federalreserve.gov/fomc/19940204default.htm){:target="_blank"} in short-term interest rates. The daily changes in the yield on 10-year government bonds, the interest an investor earns by buying them at that day's price:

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

**The first day was a bad one for bondholders, though they had seen days like it before.**

What made 1994 different was how often such days came back. Days with a large rise in yields were about three times as common as in 1993. The worst one came around Easter, when a [strong report on new jobs](https://www.bls.gov/news.release/history/empsit_040194.txt){:target="_blank"} came out on Good Friday and the yield had jumped by the Monday after it.

## The Selling Fed on Itself

When yields rise, the prices of existing bonds fall, and the lenders behind the carry trade started to ask for their cash. Many investors [did not have it](https://fortune.com/article/the-great-bond-massacre-fortune-1994){:target="_blank"}, so they sold bonds, which pushed prices down again and brought the next call. Yields on government bonds with 2, 10 and 30 years to run:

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

**In nine months the 10-year yield went from below 6% to above 8%.**

Homeowners played a part in this without knowing it. In the good years they had swapped their mortgages for cheaper ones in large numbers, and when rates went up they stopped. Investors who owned those mortgages were suddenly going to be repaid much later than they had planned, at a time when that was the last thing they wanted. To protect themselves they [sold government bonds](https://www.bis.org/publications/annual-report-1995){:target="_blank"}, in very large amounts.

The trouble showed up in places far from Washington. In March Askin Capital Management, a firm that had bet on complicated mortgage investments with borrowed money, [could not meet its calls](https://fortune.com/article/the-great-bond-massacre-fortune-1994){:target="_blank"} and went under. Steinhardt Partners, one of the big hedge funds, had bet on falling interest rates in Europe and lost about a third of its money by May. Insurers, who were simply large owners of bonds, saw the value of what they held shrink as well. The economist Merton Miller, who had won the Nobel prize, told Fortune: "I'll never understand why they call bonds 'fixed' income."

I can't measure in the yields how much of the rise came from forced selling. The economy also grew faster than expected that year, and the Bank for International Settlements, the bank of the central banks, [thought afterwards](https://www.bis.org/publications/annual-report-1995){:target="_blank"} that bonds had partly been catching up with that and partly correcting an excess of the year before.

The yields of that autumn turned out to be a high point. In the three decades that followed the 10-year yield did not get back to them, and it fell below 1% when the pandemic of 2020 closed much of the economy. In December 2025 it was 4.18%.

## Nobody Knew Where the Fed Would Stop

Before the first step, investors had [expected about one percentage point](https://www.federalreserve.gov/econresdata/notes/feds-notes/2015/effects-of-fomc-communications-before-policy-tightening-in-1994-and-2004-20150924.html){:target="_blank"} of increases over the coming year. The Fed ended up doing three, and it went faster as the year went on, with half a point in May and again in August, and three quarters in November. Not everyone agreed with that. Senator Paul Sarbanes [accused the Fed](https://www.richmondfed.org/publications/research/econ_focus/2015/q2/federal_reserve){:target="_blank"} in the summer of slowing the economy down "despite the absence of an inflation problem".

The yield on a 2-year government bond gives an idea of what investors were thinking, because it roughly follows the rate they expect from the Fed over those two years. This yield next to the Fed's own rate:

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

**Investors went from expecting too little to expecting too much.**

By May the 2-year yield was far above the Fed's rate, and it kept running ahead for the rest of the year. Near Christmas it was close to 8%, as if the Fed would keep going for a long time. In fact there was one more increase to come, early in 1995, which took the rate to 6%. That summer the Fed was already cutting. Part of the gap may have been a reward for risk after such a bad year, and the yield alone can't tell the two apart.

The economy came through it rather well. Growth slowed in 1995, inflation stayed low and [unemployment kept falling](https://www.richmondfed.org/publications/research/econ_focus/2015/q2/federal_reserve){:target="_blank"}, which is why the episode is remembered as a 'soft landing'.

## Orange County Could Not Wait

How bad it was for an investor depended on the bond, and even more on whether they could hold on to it. The return on three government bonds bought on the day before the first increase, with the interest they paid included:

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

**The 30-year bond had lost almost 16% by early November, and half a year later the loss was gone.**

The longer a bond runs, the longer its owner is stuck with the old, lower interest, so the 2-year note hardly suffered. For the others the rescue came from falling yields in 1995, and all their owners had to do was wait.

Orange County in California could not. Its treasurer, Robert Citron, managed one pool of money for the county and [its cities, school districts and other local bodies](https://fortune.com/2012/11/21/the-culprits-of-orange-county/){:target="_blank"}. He had borrowed more than they had put in, betting that interest rates would keep going down, and for years it earned them more than other funds did. In 1994 he did not change course. By December the pool had lost $1.64 billion and the county filed for what was then [the largest municipal bankruptcy](https://www.ppic.org/publication/when-government-fails-the-orange-county-bankruptcy/){:target="_blank"} in American history. The bill ended up with people who had never made a bet on interest rates, as the cities and schools [cut back their services](https://fortune.com/2012/11/21/the-culprits-of-orange-county/){:target="_blank"}.

In the same month Mexico ran into [a crisis of its own](/articles/tequila-crisis-1994). It had a lot of short-term debt to renew, and higher American rates had made that harder.

## Then and Now: In 2022 There Was Less Interest to Soften the Fall

In March 2022 the Fed started again with a quarter of a point. This time inflation was already there, the highest in forty years, after the pandemic and with a war in Ukraine driving up the price of energy. The Fed went [much further](https://www.federalreserve.gov/newsevents/pressreleases/monetary20221214a.htm){:target="_blank"} within the year than it had in 1994. Both episodes from the day before the first increase:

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

**The 10-year yield rose less in 2022 than in 1994, and the 10-year bond still lost more.**

The difference is in where the two started. The bond of 1994 paid almost 6% a year, which made up for part of the fall in its price. The one of 2022 paid about 2%, after more than a decade of very low interest rates, so there was little to soften the blow. A bond with a low interest also reacts more strongly when yields move, because more of what the owner gets back comes at the very end.

So when a central bank starts raising its rate, the size of the first step tells me very little. I would look at how much interest bonds pay at that moment and at how far the 2-year yield is above the central bank's rate, which are both published every day. I would also want to know how many bonds are held with borrowed money. That is the one that did the most harm to those caught out in 1994, and it is the hardest to see in advance.


### Data and method

**Source:** the daily "[par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}" of the US Department of the Treasury, 1990 to 2025, and the daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1990 to 2022.

**How the series is built:** the Treasury derives its rates each day from the closing bid prices of the most recently auctioned securities and reads the par yield at fixed maturities off the fitted curve, so they are constant maturity rates and not the yield of one bond. The policy rate is the federal funds target, and from December 2008 the midpoint of the target range.

**What I did to it:** daily changes are first differences in percentage points. The volatility multiple is a day's change divided by the standard deviation of the 252 changes before it. For the bond returns I took a bond bought at par with a coupon equal to that day's yield and two coupons a year, priced it each day at the yield for its remaining life, interpolated in a straight line between the two nearest maturities, and added accrued interest and the coupons paid, without reinvesting them. The yield chart that runs to December 2025 takes the last reading of each month.

**Limits:** a real Treasury bond trades at its own yield, which differs a little from the fitted curve, and an index of many bonds has a shorter duration than a newly issued one, so the returns here are those of three hypothetical bonds and not of the market. The 2-year yield holds a risk premium next to the expected policy rate. The role of leverage and mortgage hedging comes from the sources named in the text and can't be seen in the yields.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads both datasets directly and has the bond pricing ([Fixed Income docs](/projects/financetoolkit/docs/fixedincome), [Econometrics docs](/projects/financetoolkit/docs/econometrics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert McCauley and Claudio Borio, "[The anatomy of the bond market turbulence of 1994](https://www.bis.org/publications/working-paper-32-anatomy-bond-market-turbulence-1994){:target="_blank"}" (BIS Working Paper 32, 1995), which finds that the market's own dynamics explain the episode better than changes in the economic outlook. John Campbell, "[Some Lessons from the Yield Curve](https://www.aeaweb.org/articles?id=10.1257/jep.9.3.129){:target="_blank"}" (Journal of Economic Perspectives, 1995), on how the US bond market responded to the policy shift of spring 1994. Julia Fernald, Frank Keane and Patricia Mosser, "[Mortgage Security Hedging and the Yield Curve](https://www.newyorkfed.org/research/quarterly_review/1994v19/v19n2article5.html){:target="_blank"}" (Federal Reserve Bank of New York Quarterly Review, 1994), on how hedging of mortgage securities may have magnified the rise in long yields.

{% include ft-charts-script.html %}
