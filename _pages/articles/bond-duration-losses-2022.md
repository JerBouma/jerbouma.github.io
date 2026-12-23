---
title: "Bond Duration: Why 2022 Cost 15% and 1980 Only 2%"
seo_title: "Bond Duration and 2022: The Worst Year for Bonds Since 1872"
date: 2029-07-10 15:00:00 +0200
last_modified_at: 2027-09-09
permalink: /articles/bond-duration-losses-2022
excerpt: "A 10-year US government bond lost almost 15% in 2022, its worst year since 1872. Yields rose even more in 1980, and the bond lost only about 2%. The yield it paid at the start of the year explains the difference."
description: "Bond duration and the losses of 2022: a 10-year US bond lost almost 15%, its worst year since 1872. In 1980 yields rose more, but a yield of 10% kept the loss to about 2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "The yield on a bond decides how much income it pays and also how hard its price falls when yields go up. At the end of 2021 both worked against the holders of long bonds."
key_points:
  - "A 10-year US government bond lost almost 15% in 2022 with its coupons included, its worst year since 1872 and about twice as bad as the next worst."
  - "Yields rose even more in 1980, and the bond lost only about 2%. It paid a yield of about 10% at the start of that year, against 1.5% at the start of 2022."
  - "Holding on repairs most of the damage. A 10-year Treasury kept for nine years earned close to the yield it was bought at, while one sold after a year often missed it by a wide margin."
cover:
  image: /assets/images/articles/bond-duration-losses-2022/cover.jpg
  alt: "Engraving of a bearded man on a rock pushing down on the end of a long wooden beam, which lifts a globe as large as himself out of the clouds."
  credit: "Archimedes moves the earth with a lever, engraving from the Mechanics' Magazine, London, 1824, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Archimedes_lever.png"
  position: "50% 8%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 2022 a 10-year US government bond lost almost 15% with its coupons included, more than in any other calendar year since 1872. The American government hadn't missed a payment, and nothing in its promise had changed.

Why did 2022 cost bondholders so much? Yields went up a lot, but they had gone up even more in 1980, when the same bond lost only about 2%. The difference lies in the yield at the start of the year. A low yield pays little income and makes the price more sensitive to a rise in yields, and the measure for that sensitivity is called duration.

Government bonds are known as the safe part of a portfolio, and that is right in the sense that they pay what they promise. Duration is about the other risk: the price can move before the bond is repaid. I test it on Robert Shiller's US data from 1871 to 2025, on seven Treasuries in 2022, and on the government bonds of twelve countries. Whether bonds protect a portfolio when shares fall is a different question, with [its own answer per period](/articles/stock-bond-correlation).

## 2022 Was the Worst Year for Bonds Since 1872

The return of a bond over a year is its coupon, the yearly interest it pays, plus the change in its price. For a 10-year bond bought every December and sold a year later, a losing year used to be rare:

{% capture code_years %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


years = pd.DataFrame({"Start": level.shift(1), "End": level}).dropna()
years["Rise"] = years["End"] - years["Start"]
years["Return"] = [one_year(a, b) for a, b in zip(years["Start"], years["End"])]

# the same return after inflation
inflation = december["Consumer Price Index"].pct_change()
years["After inflation"] = (1 + years["Return"]) / (1 + inflation.loc[years.index]) - 1
worst = years.nsmallest(5, "Return")

# US shares with dividends, to compare the size of the losses
monthly = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1)
shares = (monthly.groupby(monthly.index.str[:4]).prod() - 1).loc["1872":]
shares_worse = (shares < years["Return"]["2022"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="dur-years" src="/assets/data/article-charts.json" label="Return per calendar year on a 10-year US government bond, 1872 to 2025" code=code_years mcp="Using Robert Shiller's US stock market data, what was the long interest rate and the consumer price index in December of every year from 1960 to 2025, and in which calendar year did the rate rise the most?" %}

**The loss of almost 15% in 2022 was about twice that of the next worst year, 2013.** Since 1872 the bond lost money in about one year in nine, and after inflation 2022 was the worst year as well.

Shares remain the riskier of the two. Since 1872 the US stock market lost more than this in twelve calendar years. In 2022, then, the bond had the kind of year that shares have about once in thirteen.

## Duration Explains Most of the Loss

The economist Frederick Macaulay wanted to compare the length of bonds with different coupons. The date of the last payment, the maturity, wasn't enough for that, as a high coupon returns a lot of the money early. "'Duration' is a reality of which 'maturity' is only one factor", he wrote [in 1938](https://www.nber.org/chapters/c6342.pdf){:target="_blank"}, and he proposed the average time until the payments arrive. Each payment counts in proportion to its present value, which is what it is worth today.

A small correction to that average gives the measure I use in the rest of this article, called modified duration. It says by about how many percent the price falls when the yield rises by one percentage point. In 2022 that rule was put to the test on seven US government bonds, or Treasuries, from short to long:

{% capture code_bonds %}
```python
# pip install financetoolkit
import numpy as np

from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="2021-01-01", end_date="2025-12-31")

# one Treasury per maturity: the estimate from duration and convexity, and the realised change in price
bonds = fixedincome.get_taylor_price_change(date="2022-12-30", from_date="2021-12-31", rounding=8)

# the modified duration at the start, and the estimate that uses it alone
duration = fixedincome.get_duration(date="2021-12-31", bonds=list(bonds.index), rounding=8)
bonds["Duration"] = duration["Modified Duration"].astype(float)
bonds["Duration alone"] = -bonds["Duration"] * bonds["Yield Change"].astype(float)

changes = bonds.sort_values("Maturity")[["Maturity", "Duration", "Duration alone", "Price Change", "Realised Price Change"]]

# half the money in 2-year notes and half in 30-year bonds, against one bond with the same duration
curve = fixedincome.get_treasury_rates(rounding=8).astype(float)
curve.index = curve.index.astype(str)
columns = {2: "2 Year", 3: "3 Year", 5: "5 Year", 7: "7 Year", 10: "10 Year", 20: "20 Year", 30: "30 Year"}
before, after = (curve.loc[day, list(columns.values())] for day in ("2021-12-31", "2022-12-30"))


def one_year(years):
    # a bond bought at par and sold a year later with the maturity a year shorter, at the new yield of its old maturity
    start, end = np.interp(years, list(columns), before), np.interp(years, list(columns), after)
    coupon = 100 * start / 2
    total = (bond_model.get_bond_price(100, start, years - 1, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1
    return total, bond_model.get_modified_duration(100, start, years, start, 2)


(short, short_duration), (long, long_duration) = one_year(2), one_year(30)
both, both_duration = (short + long) / 2, (short_duration + long_duration) / 2

# the maturity, in half years, whose duration is closest to that of the two together
single = min((one_year(half / 2) for half in range(4, 61)), key=lambda bond: abs(bond[1] - both_duration))
```
{% endcapture %}
{% include ft-chart.html id="dur-bonds" src="/assets/data/article-charts.json" label="Estimated and realised price changes of seven US Treasuries in 2022" code=code_bonds mcp="For the benchmark US Treasuries, what price change did duration and convexity estimate between 31 December 2021 and 30 December 2022, and what was the realised price change of each bond?" %}

**The longer the duration, the larger the loss, from about 4% for the note repaid in 2023 to 36% for the bond repaid in 2051.** The short note lost the least even though its yield rose about twice as much.

For the longest bonds, duration alone overstates the loss, because a bond becomes less sensitive as its price falls. That effect is called convexity, and with it added the estimate for the bond of 2051 comes close to what happened.

## Yields Rose More in 1980 and the Bond Lost Little

If the rise in yields were all that counted, 1980 would hold the record. Yet the bondholders of 1980 started the year with a far larger income than those of 2022:

{% capture code_rises %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


years = pd.DataFrame({"Start": level.shift(1), "End": level}).dropna()
years["Rise"] = years["End"] - years["Start"]
years["Return"] = [one_year(a, b) for a, b in zip(years["Start"], years["End"])]
years["Income"] = years["Start"]
years["Change in price"] = years["Return"] - years["Income"]
years["Duration"] = [bond_model.get_modified_duration(100, v, 10, v, 2) for v in years["Start"]]

# the six years with the largest rise in the yield
rises = years.nlargest(6, "Rise").sort_index()

# the rule of thumb for every year: the yield minus duration times the rise
rule = years["Start"] - years["Duration"] * years["Rise"]
fit = rule.corr(years["Return"]) ** 2

# the rise of one year from the starting yield of the other
swapped = {
    "Rise of 2022 from the yield of 1979": one_year(level["1979"], level["1979"] + years["Rise"]["2022"]),
    "Rise of 1980 from the yield of 2021": one_year(level["2021"], level["2021"] + years["Rise"]["1980"]),
}
```
{% endcapture %}
{% include ft-chart.html id="dur-rises" src="/assets/data/article-charts.json" label="Income and price change of a 10-year US government bond in the six years with the largest rise in yields" code=code_rises mcp="What is the modified duration and the convexity of a 10-year bond priced at par with a yield of 10.39 percent, and of one with a yield of 1.47 percent, both with two coupons a year?" %}

**The yield rose more in 1980 than in 2022, and yet the bond lost about 2% in 1980 and almost 15% in 2022.**

Most of that difference is income. A buyer in December 1979 received a yield of about 10%, and a buyer in December 2021 hardly anything. The rest comes from the price, as a bond with a low yield has a longer duration, because more of its value sits in the last payment.

Swapping the two years shows the same thing. The rise of 2022, starting from the yield at the end of 1979, would have cost the bond less than 1%. The rise of 1980, starting from the yield at the end of 2021, would have cost it about 17%. The yield at the start mattered far more than the size of the rise.

1994 is known as [a crash in the bond market](/articles/bond-market-crash-1994), when the Federal Reserve raised rates faster than investors expected. Even then, a yield of almost 6% at the start covered almost half of the fall in price.

## At the End of 2021 a Tiny Rise Was Enough for a Loss

Divide the yield by the duration and you have roughly the rise in yields that takes away a year of income. It is a simple way to see how much room a bondholder has before the year ends with a loss:

{% capture code_room %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics
from financetoolkit.fixedincome.bonds import bond_model

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

# Robert Shiller's long interest rate and consumer prices, every December
shiller = economics.get_shiller_stock_market_data(rounding=8).astype(float)
shiller.index = shiller.index.astype(str)
december = shiller[shiller.index.str.endswith("-12")]
december.index = december.index.str[:4]
level = december["Long Interest Rate"]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


room = pd.DataFrame({"Duration": [bond_model.get_modified_duration(100, v, 10, v, 2) for v in level]}, index=level.index)

# the rise in the yield, in percentage points, that takes away a year of income
room["Rise"] = 100 * level / room["Duration"]
middle = room["Rise"].median()

# a rise as large as that of 2022, counted from the yield of December 2025
repeat = one_year(level["2025"], level["2025"] + level["2022"] - level["2021"])
```
{% endcapture %}
{% include ft-chart.html id="dur-room" src="/assets/data/article-charts.json" label="Rise in the yield that takes away a year of income on a 10-year US government bond, and its modified duration, 1871 to 2025" code=code_room mcp="Using Robert Shiller's US stock market data, what was the long interest rate in December 1940, 1981, 2020, 2021 and 2025, and what is the modified duration of a 10-year par bond at each of those yields?" %}

**In December 2021 a rise in yields of less than a fifth of a percentage point was enough to wipe out the income of the next year.** In a typical year since 1871 it took about three times as much, and only at the end of 2020 was the room smaller.

Both the yield and the duration moved the wrong way during four decades of falling yields. The income went down and the duration went up, so an investor who bought the same 10-year bond every year ended up with more interest rate risk and less pay for it, without having changed anything.

This doesn't mean that a loss was bound to come. The room was also small in 1940, and the bond had only one losing year in the ten years after.

## The Starting Yield Also Separates One Country From Another

One country with one extreme year is thin evidence. The OECD has long histories of bond yields for twelve countries, so for each of them I can ask whether 2022 was also the worst year:

{% capture code_countries %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

fixedincome = FixedIncome(start_date="1950-01-01", end_date="2025-12-31")

# 10-year government bond yields of the OECD, every December
yields = fixedincome.get_government_bond_yield(period="monthly", rounding=8).astype(float)
yields.index = yields.index.astype(str)
yields = yields[yields.index.str.endswith("-12")].drop(columns=["Euro Area", "EA20"], errors="ignore")
yields.index = yields.index.str[:4]


def one_year(start, end):
    # a 10-year bond bought at par and sold a year later with nine years left, coupons twice a year
    coupon = 100 * start / 2
    return (bond_model.get_bond_price(100, start, 9, end, 2) + coupon * (1 + end / 2) + coupon) / 100 - 1


rows = {}
for country in yields:
    start, end = yields[country].shift(1), yields[country]
    known = start.notna() & end.notna()
    returns = pd.Series({year: one_year(start[year], end[year]) for year in yields.index[known]})
    # only countries with at least fifty yearly returns by 2022
    if "2022" in returns.index and len(returns.loc[:"2022"]) >= 50:
        other = returns.drop("2022")
        rows[country] = {"2022": returns["2022"], "Worst other year": other.min(), "Which year": other.idxmin(),
                         "Yield at the start": start["2022"], "Rise": end["2022"] - start["2022"]}

countries = pd.DataFrame(rows).T.sort_values("2022")
```
{% endcapture %}
{% include ft-chart.html id="dur-countries" src="/assets/data/article-charts.json" label="Loss on 10-year government bonds in 2022 and in the worst other year in twelve countries" code=code_countries mcp="What were the OECD long-term interest rates of Canada, South Africa, Germany, the United Kingdom and the United States in December 2021 and December 2022, and by how much did each rise?" %}

**For ten of the twelve countries 2022 was the worst year.** New Zealand had a worse year in 1984, and in South Africa the bond made money.

South Africa and Canada come close to an experiment, as yields rose by about the same amount in both. Canada started from a low yield and its bond lost about a tenth, while South Africa started from a yield of almost 10% and its bond gained 2%.

The largest losses were in the euro area, where several yields were around zero at the start. The twelve countries don't count as twelve separate tests, since inflation and central banks moved the same way almost everywhere in 2022, but they point in the same direction as the United States.

## Time Repairs Most of the Damage

A rise in yields hurts the price on the day and helps afterwards, because each coupon is reinvested at a higher yield. In 1952 the British actuary Frank Redington [used this idea to protect life insurers](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"}. When the average term of an insurer's investments matches that of the payments it has to make, the two effects cancel out for a small change in interest rates. He called this immunization.

To test this, I buy a 10-year Treasury every month, put its coupons into more of the same bond and sell it after one to ten years. A buyer who held on long enough should then have earned about the yield the bond had when it was bought:

{% capture code_hold %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="1971-08-01", end_date="2025-12-31")

# the zero-coupon curve of the Federal Reserve Board at the end of every month
curve = fixedincome.get_federal_reserve_yield_curve(period="monthly", rounding=8).astype(float)
months = list(curve.index.astype(str))
curve.index = months


def discount(month, times):
    known = curve.loc[month].dropna()
    return (1 + np.interp(times, [int(name[:-1]) for name in known.index], known.to_numpy())) ** -times


times = np.arange(1, 21) / 2
rows, worth, durations = {}, {}, {}
for i, month in enumerate(months):
    # the half-yearly coupon at which a 10-year bond costs par, and its Macaulay duration
    factors = discount(month, times)
    coupon = (1 - factors[-1]) / factors.sum()
    payments = np.append(np.full(19, coupon), 1 + coupon)
    durations[month] = (payments * factors * times).sum()

    # every coupon buys more of the same bond, which is sold after one to ten years
    units, rows[month], worth[month] = 1.0, {}, {}
    for half in range(1, 21):
        if i + 6 * half >= len(months):
            break
        left = np.arange(1, 21 - half) / 2
        later = discount(months[i + 6 * half], left) if half < 20 else None
        price = coupon * later.sum() + later[-1] if half < 20 else 1.0
        units *= 1 + coupon / price
        if half % 2 == 0:
            earned = 2 * ((units * price) ** (1 / half) - 1)
            rows[month][half // 2] = earned - 2 * coupon
            worth[month][half // 2] = units * price

# the average size of the difference between the return and the yield at purchase
difference = pd.DataFrame(rows).T.loc[:"2015-12"]
average = 100 * difference.abs().mean()
average_duration = pd.Series(durations).loc[:"2015-12"].mean()

# one dollar of December 2021 after four years
after_four_years = worth["2021-12"][4]

# the bond of December 1971 after ten years, before and after inflation
shiller = Economics(start_date="1971-01-01", end_date="2025-12-31").get_shiller_stock_market_data(rounding=8)
prices = shiller["Consumer Price Index"].astype(float)
prices.index = prices.index.astype(str)
inflation = (prices["1981-12"] / prices["1971-12"]) ** (1 / 10) - 1
nominal = worth["1971-12"][10] ** (1 / 10) - 1
real = (1 + nominal) / (1 + inflation) - 1
```
{% endcapture %}
{% include ft-chart.html id="dur-hold" src="/assets/data/article-charts.json" label="Average difference between the yield at purchase and the return earned on a 10-year Treasury by years held" code=code_hold mcp="What was the 10-year US Treasury zero-coupon yield on the Federal Reserve Board curve at the end of every year from 1971 to 2025?" %}

**Sold after one year, the bond missed the yield at purchase by about 6 percentage points a year on average, and held for nine years it came within a third of a point.** Theory says the return should be closest to that yield a little earlier, at the average term of the payments, which was about seven and a half years. My reading is that the bond itself causes the delay. Its average term shortens more slowly than the calendar moves, and Redington already wrote that keeping the term of the investments equal to that of the payments takes continual changes to the portfolio.

For the bond of December 2021 the repair is slow, since its coupons are so small. With all of them reinvested it was still worth about 95% of its price at the end of 2025, four years in.

## Where Duration Misleads

The first trap is to use one change in yield for a whole portfolio. In 2022 short yields rose far more than long ones, so a mix of 2-year notes and 30-year bonds lost about 3 points less than a single bond with the same duration.

The second is to think that waiting solves everything. A holder who waits for repayment gets every dollar that was promised, and inflation decides what those dollars buy. The buyer of the 10-year bond of December 1971 earned less than inflation over the ten years that followed, and lost about 2% a year in what the money could buy. Duration has nothing to say about that.

The third is to read a long duration as a mistake. For a pension fund that has to pay a fixed amount in twenty years, the long bond is the safe choice, as the present value of its payments falls together with the bond. The fund that held short bonds in 2022 had the better return, but it had also carried the risk that yields would go down.

## What This Means for a Bond Portfolio

Next to the duration of a portfolio I would always put its yield, and divide the two. The duration by itself gives the loss for each point that the yield rises. The division says how large a rise a year of income can absorb, and that is what separated 1980 from 2022.

In December 2025 the yield was about 4%, which left room for a rise of about half a point, slightly more than in a typical year. From there, a rise as large as that of 2022 would cost the bond about 10%, a smaller loss than in 2022 and larger than in any other year since 1872. The higher income softens a rise of two points and doesn't undo it.

For a risk model, the lesson is to let the sensitivity to interest rates change with the level of yields. A loss measured over the 1980s, when bonds paid far more and had a shorter duration, says little about a bond with a yield of 1.5%. The horizon belongs in the model as well, as the same price fall matters a lot to somebody who has to sell next year and little to somebody whose payments are due when the bond is repaid.

### Data and method

**Source:** [Robert Shiller's US stock market data](https://shillerdata.com/){:target="_blank"}, with the long interest rate, consumer prices, share prices and dividends per month from January 1871 to December 2025. Prices of seven US Treasuries on 31 December 2021 and 30 December 2022 from the US Treasury's FedInvest. Ten-year government bond yields of the OECD, monthly, 1953 to 2025. The [zero-coupon curve of the Federal Reserve Board](https://www.federalreserve.gov/data/nominal-yield-curve.htm){:target="_blank"} from August 1971 and the Treasury's daily par yields for 2021 and 2022.

**How the series is built:** Shiller's long interest rate is the 10-year Treasury yield from 1953, as a monthly average, and a yearly yield on long government bonds before that. The yearly return is that of a bond bought at par at the average yield of December and sold at the average yield of the next December with nine years left.

**What I did to it:** modified duration and prices use two coupons a year. The yield at the start minus the duration times the rise follows the real yearly return closely: it explains 99% of the differences between the 154 years, and the average miss is 0.3 points. In 2022 the rule gave a loss that was 3.5 points too large, because the rise was so large. In the test of one to ten years each bond is priced on the zero-coupon curve at the end of the month, for 533 purchases until December 2015, and the difference is taken without its sign. For the countries I left out the euro area as a whole.

**Limits:** the 10-year bond is a calculation and has no costs or taxes. On the yields of the last trading days it lost 16.2% in 2022. Before 1953 the yields between two Januaries are filled in on a straight line, which makes those years look calmer than they were. The purchases in the last test overlap, so they hold about five separate periods of ten years.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets and calculates the [duration](/projects/financetoolkit/docs/fixedincome/duration-metrics) of real bonds. The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Frederick Macaulay, [Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States since 1856](https://www.nber.org/chapters/c6342.pdf){:target="_blank"} (National Bureau of Economic Research, 1938), chapter II, where duration is defined. Frank Redington, [Review of the Principles of Life-Office Valuations](https://www.actuaries.org.uk/system/files/documents/pdf/0286-0340.pdf){:target="_blank"} (Journal of the Institute of Actuaries, 1952). Lawrence Fisher and Roman Weil, [Coping with the Risk of Interest-Rate Fluctuations](https://ideas.repec.org/a/ucp/jnlbus/v44y1971i4p408-31.html){:target="_blank"} (Journal of Business, 1971), on what bondholders earned with and without matching the duration to the horizon.

{% include ft-charts-script.html %}
