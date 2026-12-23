---
title: "The Forward Premium Puzzle Is Mostly a 1980s Story"
seo_title: "Forward Premium Puzzle: Interest Parity Tested Since 1980"
date: 2029-05-29 15:00:00 +0200
last_modified_at: 2027-08-26
permalink: /articles/forward-premium-puzzle
excerpt: "A currency with a high interest rate should fall by as much as it pays extra. From 1980 to 2025 nine major currencies tended to rise instead, but almost all of that comes from the 1980s."
description: "The forward premium puzzle tested on nine major currencies from 1980 to 2025: high-rate currencies rose where uncovered interest parity says they should fall, and without the 1980s they did neither."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Forward exchange rates are calculated from interest rates, and the theory says they are also a forecast. They point the wrong way about as often as the right way."
key_points:
  - "The theory says a currency that pays more interest falls by the extra it pays. From 1980 to 2025 nine major currencies tended to rise instead."
  - "Almost all of that comes from the 1980s and one large swing of the dollar. Since 1990 a higher rate has said nothing about where these currencies went over the next few months."
  - "Over ten years, and in countries with high inflation, currencies with a high rate did fall. As a forecast, the forward rate did worse than assuming no change."
cover:
  image: /assets/images/articles/forward-premium-puzzle/cover.jpg
  alt: "Painting of a richly dressed young man who holds out his hand to an old fortune teller, while the young women around him reach for his purse and chain."
  credit: "The Fortune-Teller, Georges de La Tour, probably 1630s, The Metropolitan Museum of Art, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Fortune-Teller_MET_DT36.jpg"
  position: "50% 40%"
  creator: "Georges de La Tour"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In December 1980, three-month money paid almost 19% a year in the United States and about 10% in Germany. For money in the two countries to earn the same, the dollar had to lose about 7% against the mark over the next year. It gained 15%.

Was that an exception? The theory says a currency with a high interest rate falls by about as much as it pays extra, so that no country is the better place to keep your money. For nine major currencies from 1980 to 2025 the opposite happened on average: the one that paid more tended to rise. Economists call this the forward premium puzzle. Most of it comes from the 1980s, and since 1990 a higher rate has told you nothing about where these currencies went next.

It matters for everyone who hedges a currency, because the forward rate in a hedging contract, the exchange rate fixed today for a later date, is often read as the market's forecast. The puzzle is about moves over a few months in major currencies. Over ten years, and in countries with high inflation, currencies with a high interest rate did tend to fall. I use exchange rates and central bank policy rates of the Bank for International Settlements (BIS) and interbank rates and bond yields of the OECD, up to the end of 2025.

## Interest Rates Set the Forward Rate

A bank that sells dollars for delivery in a year can buy them today, put them in a deposit and borrow the marks to pay for them. The forward rate it quotes is therefore today's rate adjusted for the gap between the two interest rates. If the forward rate didn't make the currency with the higher rate cheaper than it is today, anyone could lock in the difference without risk.

The theory adds one step. If investors don't mind the risk, they only keep money in the low-rate currency when they expect it to rise by the gap. This is called uncovered interest parity, and it turns the forward rate into a forecast. Irving Fisher wrote the logic down in 1896 and [tested it on American bonds](https://archive.org/details/appreciationinte00fish){:target="_blank"} that paid in gold or in paper dollars. From 1870, the paper dollar gained on gold more than twice as fast as the difference between the two yields implied.

The first check is whether three currencies followed the path that their interest rates pointed to:

{% capture code_paths %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
fx.index, policy.index, interbank.index = fx.index.astype(str), policy.index.astype(str), interbank.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, policy = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx.where(fx > 0), policy))
policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])

nine = ["Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand"]

# three-month interbank rates, and the policy rate where there is none yet
rates = policy.copy()
for country in [*nine, "United States"]:
    rates[country] = interbank[country].reindex(rates.index).fillna(policy[country])

# the value of each currency in US dollars, in logs
value = -np.log(fx)
value["United States"] = 0.0

paths = {}
for country in ["Germany", "Japan", "New Zealand"]:
    # the gap at the end of the month before, as a change per month
    gap = (np.log1p(rates[country]) - np.log1p(rates["United States"])).shift(1).loc["1980-01":"2025-12"] / 12
    implied = -pd.concat([pd.Series({"1979-12": 0.0}), gap]).cumsum()
    actual = value[country].loc["1979-12":"2025-12"] - value[country]["1979-12"]
    paths[country] = pd.DataFrame({"Actual": 100 * np.exp(actual), "Implied by interest": 100 * np.exp(implied)})

# the example of 1981: what the interest rates implied for the dollar in marks, and what it did
implied_1981 = (1 + rates["Germany"]["1980-12"]) / (1 + rates["United States"]["1980-12"]) - 1
dollar_1981 = fx["Germany"]["1981-12"] / fx["Germany"]["1980-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="uip-paths" src="/assets/data/article-charts.json" label="Value of the mark and euro, the yen and the New Zealand dollar in US dollars and the path implied by interest rates, December 1979 to December 2025" code=code_paths mcp="What were the short-term interest rates of Germany and the United States at the end of each year from 1979 to 1989, and the exchange rate of Germany per US dollar at the same dates?" %}

**By February 1985 the mark had lost almost half of its value against the dollar, where the interest rates pointed to a gain of about a fifth.** Over the whole 46 years all three moved in the direction that their rates pointed to, but none went as far. The yen, for example, rose by much less than its low rates implied.

## All Nine Currencies Had the Wrong Sign

One currency is one history, so economists run a regression, a statistical fit, over all of them. It compares the change of each currency over the next three months with its interest gap at the start, and gives one number: how much of the extra interest the currency gave back by falling. The theory says all of it, which is a value of 1. A value below zero is the wrong sign: the currency rose when it should have fallen. The test is usually traced to [a paper by Eugene Fama from 1984](https://ideas.repec.org/a/eee/moneco/v14y1984i3p319-338.html){:target="_blank"}. This is how much each of the nine gave back against the dollar:

{% capture code_slopes %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
fx.index, policy.index, interbank.index = fx.index.astype(str), policy.index.astype(str), interbank.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, policy = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx.where(fx > 0), policy))
policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])

nine = ["Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand"]

# three-month interbank rates, and the policy rate where there is none yet
rates = policy.copy()
for country in [*nine, "United States"]:
    rates[country] = interbank[country].reindex(rates.index).fillna(policy[country])

# the value of each currency in US dollars, in logs
value = -np.log(fx)
value["United States"] = 0.0


def pairs(rates, currencies, months, base="United States"):
    """Extra interest against the base country, and the fall of the currency per year in the months after."""
    gap = np.log1p(rates[currencies]).sub(np.log1p(rates[base]), axis=0)
    relative = value[currencies].sub(value[base], axis=0)
    return gap, -(relative.shift(-months) - relative) * 12 / months


def slope(gap, fall, start, end, months=3):
    """Slope with a constant per currency, its standard error and the R²."""
    x, y = gap.loc[start:end], fall.loc[start:end]
    known = x.notna() & y.notna()
    x, y = x.where(known), y.where(known)
    x, y = x - x.mean(), y - y.mean()
    size = (x**2).sum().sum()
    b = (x * y).sum().sum() / size
    # the error allows for periods that overlap and for shocks that hit all currencies
    score = (x * (y - b * x)).sum(axis=1).to_numpy()
    lags = 8 if months == 3 else int(months * 1.5)
    spread = (score**2).sum()
    for k in range(1, lags + 1):
        spread += 2 * (1 - k / (lags + 1)) * (score[k:] * score[:-k]).sum()
    return b, spread**0.5 / size, x.stack().corr(y.stack()) ** 2


gap, fall = pairs(rates, nine, 3)
periods = {"1980 to 2025": ("1979-12", "2025-09"), "The 1980s": ("1979-12", "1989-11"), "Since 1990": ("1989-12", "2025-09")}

# one slope per currency, and one for all nine together
per_currency = pd.DataFrame({
    label: {country: slope(gap[[country]], fall[[country]], start, end)[0] for country in nine}
    for label, (start, end) in periods.items()
})
together = {label: slope(gap, fall, start, end) for label, (start, end) in periods.items()}
```
{% endcapture %}
{% include ft-chart.html id="uip-slopes" src="/assets/data/article-charts.json" label="Fall of nine currencies against the US dollar per point of extra interest, 1980 to 2025, the 1980s and since 1990" code=code_slopes mcp="What were the short-term interest rates of the United Kingdom, Canada, Australia and the United States at the end of each year from 1986 to 2025, and their exchange rates per US dollar at the same dates?" %}

**All nine currencies tended to rise when they paid more interest than usual, so an investor earned the extra interest and about 0.6 points on top for each point of it.** That is too far from the theory to be chance. The rise itself could be chance, so the safe conclusion is that these currencies didn't fall the way they should have.

The interest gap also says almost nothing about any single quarter, as exchange rates move many times more than the gap. That is the same problem that [purchasing power parity has over short periods](/articles/purchasing-power-parity). The rise where a fall was due is an average over 46 years, and you would hardly notice it from one quarter to the next.

## The 1980s Carry the Result

In the 1980s alone, the nine currencies rose by more than twice the extra interest they paid. Since 1990 the number is zero, so a high rate told you nothing about the next few months. That doesn't prove the theory wrong for these years, as the dollar moved so much that the predicted fall could still hide in the noise. Measured over each period of ten years, the answer swings a lot:

{% capture code_time %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
fx.index, policy.index, interbank.index = fx.index.astype(str), policy.index.astype(str), interbank.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, policy = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx.where(fx > 0), policy))
policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])

nine = ["Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand"]

# three-month interbank rates, and the policy rate where there is none yet
rates = policy.copy()
for country in [*nine, "United States"]:
    rates[country] = interbank[country].reindex(rates.index).fillna(policy[country])

# the value of each currency in US dollars, in logs
value = -np.log(fx)
value["United States"] = 0.0


def pairs(rates, currencies, months, base="United States"):
    """Extra interest against the base country, and the fall of the currency per year in the months after."""
    gap = np.log1p(rates[currencies]).sub(np.log1p(rates[base]), axis=0)
    relative = value[currencies].sub(value[base], axis=0)
    return gap, -(relative.shift(-months) - relative) * 12 / months


def slope(gap, fall, start, end, months=3):
    """Slope with a constant per currency, its standard error and the R²."""
    x, y = gap.loc[start:end], fall.loc[start:end]
    known = x.notna() & y.notna()
    x, y = x.where(known), y.where(known)
    x, y = x - x.mean(), y - y.mean()
    size = (x**2).sum().sum()
    b = (x * y).sum().sum() / size
    # the error allows for periods that overlap and for shocks that hit all currencies
    score = (x * (y - b * x)).sum(axis=1).to_numpy()
    lags = 8 if months == 3 else int(months * 1.5)
    spread = (score**2).sum()
    for k in range(1, lags + 1):
        spread += 2 * (1 - k / (lags + 1)) * (score[k:] * score[:-k]).sum()
    return b, spread**0.5 / size, x.stack().corr(y.stack()) ** 2


gap, fall = pairs(rates, nine, 3)

# every period of 120 starting months, dated by the month in which its last change ends
starts = gap.loc["1979-12":"2025-09"].index
rolling = pd.Series({
    str(pd.Period(starts[i + 119], freq="M") + 3): slope(gap, fall, starts[i], starts[i + 119])[0]
    for i in range(len(starts) - 119)
})

# the same regression with other base currencies
by_base = {}
for base in ["United States", "United Kingdom", "Switzerland", "Germany", "Japan"]:
    others = [country for country in [*nine, "United States"] if country != base]
    extra, change = pairs(rates, others, 3, base)
    by_base[base] = {"1980 to 2025": slope(extra, change, "1979-12", "2025-09"), "Since 1990": slope(extra, change, "1989-12", "2025-09")}

# the sensitivity checks: policy rates only, a start in 1973, and quarters that don't overlap
policy_only = slope(*pairs(policy, nine, 3), "1979-12", "2025-09")
from_1973 = slope(gap, fall, "1973-12", "2025-09")
quarters = [slope(gap.iloc[k::3], fall.iloc[k::3], "1979-12", "2025-09")[0] for k in range(3)]
```
{% endcapture %}
{% include ft-chart.html id="uip-time" src="/assets/data/article-charts.json" label="Slope of exchange rate changes on the interest gap over ten-year periods and by base currency, 1980 to 2025" code=code_time mcp="What were the central bank policy rates of the United States, Japan and the United Kingdom at the end of each year from 1979 to 2025?" %}

**In half of the ten-year periods the currencies with higher rates did fall, but rarely by close to the amount the theory predicts.** After the financial crisis the number jumped far above 1. Interest rates were close to zero almost everywhere, so a gap of a few tenths of a point had to explain a large rise of the dollar. Matthieu Bussière, Menzie Chinn, Laurent Ferrara and Jonas Heipertz found the same change of sign and called it [the New Fama Puzzle](https://ideas.repec.org/p/nbr/nberwo/24342.html){:target="_blank"}.

Why the 1980s? American interest rates were high in the first half of the decade and the dollar rose until February 1985. After that both came down. My reading is that the regression mostly picks up this one large move, which all nine currencies share because they are measured against the same dollar. James Lothian and Liuren Wu, who went back two centuries, also [find the wrong sign only when the 1980s dominate the sample](https://ideas.repec.org/a/eee/jimfin/v30y2011i3p448-473.html){:target="_blank"}.

The choice of currency to measure against points the same way. Measured against the mark and later the euro, or against the yen, currencies with a higher rate did fall over the whole period, though by less than the theory says.

## Ten Years Work Better Than Three Months

Investors with a longer horizon can use bond yields instead. If a ten-year bond in one country pays 2 points more than in another, the currency of the first country should lose 2% a year for ten years. Over longer periods the currencies came closer to that:

{% capture code_horizons %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
bonds = economics.get_long_term_interest_rate(period="monthly", rounding=6).astype(float)
for data in (fx, policy, interbank, bonds):
    data.index = data.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, policy = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx.where(fx > 0), policy))
policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])

nine = ["Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand"]

# three-month interbank rates, and the policy rate where there is none yet
rates = policy.copy()
for country in [*nine, "United States"]:
    rates[country] = interbank[country].reindex(rates.index).fillna(policy[country])

# the value of each currency in US dollars, in logs
value = -np.log(fx)
value["United States"] = 0.0


def pairs(rates, currencies, months, base="United States"):
    """Extra interest against the base country, and the fall of the currency per year in the months after."""
    gap = np.log1p(rates[currencies]).sub(np.log1p(rates[base]), axis=0)
    relative = value[currencies].sub(value[base], axis=0)
    return gap, -(relative.shift(-months) - relative) * 12 / months


def slope(gap, fall, start, end, months=3):
    """Slope with a constant per currency, its standard error and the R²."""
    x, y = gap.loc[start:end], fall.loc[start:end]
    known = x.notna() & y.notna()
    x, y = x.where(known), y.where(known)
    x, y = x - x.mean(), y - y.mean()
    size = (x**2).sum().sum()
    b = (x * y).sum().sum() / size
    # the error allows for periods that overlap and for shocks that hit all currencies
    score = (x * (y - b * x)).sum(axis=1).to_numpy()
    lags = 8 if months == 3 else int(months * 1.5)
    spread = (score**2).sum()
    for k in range(1, lags + 1):
        spread += 2 * (1 - k / (lags + 1)) * (score[k:] * score[:-k]).sum()
    return b, spread**0.5 / size, x.stack().corr(y.stack()) ** 2


by_horizon, errors = {}, {}
for label, months, source in [("3 months", 3, rates), ("1 year", 12, rates), ("5 years", 60, bonds), ("10 years", 120, bonds)]:
    gap, fall = pairs(source, nine, months)
    end = str(pd.Period("2025-12", freq="M") - months)
    by_horizon[label] = {"Since 1980": slope(gap, fall, "1979-12", end, months), "Since 1990": slope(gap, fall, "1989-12", end, months)}

    # the typical forecast error over the whole horizon, with the interest gap as the forecast and with no change
    known = gap.notna() & fall.notna()
    forecast = gap.where(known).loc["1979-12":end].stack() * months / 12
    outcome = fall.where(known).loc["1979-12":end].stack() * months / 12
    errors[label] = {
        "Interest gap": ((outcome - forecast) ** 2).mean() ** 0.5,
        "No change": (outcome**2).mean() ** 0.5,
        "Right direction": (forecast * outcome > 0).mean(),
    }
```
{% endcapture %}
{% include ft-chart.html id="uip-horizons" src="/assets/data/article-charts.json" label="Slope of exchange rate changes on the interest gap by horizon from three months to ten years, since 1980 and since 1990" code=code_horizons mcp="What were the long-term interest rates of Switzerland, Germany, Australia and the United States in December of each year from 1979 to 2015, and the exchange rates per US dollar ten years later?" %}

**Over ten years the currencies with higher yields did fall, by about a third of the gap since 1980 and two thirds since 1990.** Menzie Chinn and Guy Meredith reported this first, with [long-horizon results closer to the theory than to zero](https://ideas.repec.org/a/pal/imfstp/v51y2004i3p409-430.html){:target="_blank"}. Their explanation is that central banks react to the exchange rate in the short run, which blurs the relation, and that the reaction fades over the years.

I would be careful with the two thirds. The 46 years hold only four separate periods of ten years, and the nine currencies share the same dollar in each of them. Next to that, coming closer to the theory doesn't make it a good forecast. Over ten years the forecast from bond yields typically missed by about 30%, and simply assuming no change by 27%. Assuming no change did better at every horizon.

## Large Gaps Do End in a Fall

The nine major currencies have small gaps, mostly because their inflation was close to that of the United States. Emerging markets give a better test, as their gaps are much larger. The question is whether the countries with the highest rates since 1999 also had the weakest currencies:

{% capture code_averages %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1973-01-01", end_date="2025-12-31")

fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
fx.index, policy.index, interbank.index = fx.index.astype(str), policy.index.astype(str), interbank.index.astype(str)

# the last value of each month; the Bundesbank's rate until 1998 and the ECB's after it
fx, policy = (data.ffill().groupby(data.index.str[:7]).last() for data in (fx.where(fx > 0), policy))
policy["Germany"] = policy["Germany"].where(policy.index < "1999-01", policy["Euro Area"])

nine = ["Japan", "Switzerland", "Germany", "Canada", "Sweden", "Norway", "United Kingdom", "Australia", "New Zealand"]

# three-month interbank rates, and the policy rate where there is none yet
rates = policy.copy()
for country in [*nine, "United States"]:
    rates[country] = interbank[country].reindex(rates.index).fillna(policy[country])

# the value of each currency in US dollars, in logs
value = -np.log(fx)
value["United States"] = 0.0


def pairs(rates, currencies, months, base="United States"):
    """Extra interest against the base country, and the fall of the currency per year in the months after."""
    gap = np.log1p(rates[currencies]).sub(np.log1p(rates[base]), axis=0)
    relative = value[currencies].sub(value[base], axis=0)
    return gap, -(relative.shift(-months) - relative) * 12 / months


others = [
    "Brazil", "Chile", "Colombia", "Czech Republic", "Hungary", "Iceland", "India", "Indonesia", "Israel", "Mexico", "Philippines",
    "Poland", "South Africa", "South Korea", "Turkey",
]
gap, fall = pairs(rates, nine + others, 3)
gap, fall = gap.loc["1999-12":"2025-09"], fall.loc["1999-12":"2025-09"]
gap, fall = gap.where(fall.notna()), fall.where(gap.notna())

average = pd.DataFrame({"Interest gap": gap.mean(), "Change": -fall.mean()}).sort_values("Interest gap")


def fit(table):
    """Fall per point of extra interest, and the R²."""
    return -np.polyfit(table["Interest gap"], table["Change"], 1)[0], table["Interest gap"].corr(table["Change"]) ** 2


every_currency, without_turkey, major_only = fit(average), fit(average.drop("Turkey")), fit(average.loc[nine])

# the average gap until May 2012 against the fall in the years after it
early_gap, later_fall = gap.loc[:"2012-05"].mean(), fall.loc["2012-06":].mean()
in_advance = np.polyfit(early_gap, later_fall, 1)[0], early_gap.corr(later_fall) ** 2

# months with a small and with a large gap
both = pd.DataFrame({"Interest gap": gap.stack(), "Fall": fall.stack()})
small_gap = both[both["Interest gap"].between(0, 0.03, inclusive="right")].mean()
large_gap = both[both["Interest gap"] > 0.03].mean()
```
{% endcapture %}
{% include ft-chart.html id="uip-averages" src="/assets/data/article-charts.json" label="Average interest rate above the US rate and average yearly change against the dollar of 24 currencies, December 1999 to December 2025" code=code_averages mcp="What were the central bank policy rates of Turkey, Brazil, South Africa, Mexico and the United States at the end of each year from 2002 to 2025, and how did their exchange rates against the US dollar change over those years?" %}

**Across 24 currencies, the countries with the highest rates had the currencies that fell the most, giving back about four fifths of their extra interest.** In Turkey the interest rate was more than 13 points above the American one on average, and the lira lost a little more than that each year.

How does this fit with the result of zero since 1990? The earlier test asks whether a currency falls when its gap is larger than usual for that currency. This one asks whether countries that pay a lot of interest have falling currencies, and that is mostly a question about inflation. A rate of 12% in a country with 10% inflation says where prices are going, and over decades exchange rates follow prices. Lothian and Wu also found that large gaps predict better than small ones.

## One Country and One Decade Move the Answer

Turkey carries part of that last result. Without it, the other 23 currencies gave back about half of their extra interest, and the nine major ones alone almost none. The list also leaves out Argentina and Russia, where foreigners couldn't trade at the published rates for years.

For the wrong sign, the choice of decade matters most. Using policy rates instead of interbank rates, starting in 1973 or measuring from other months each moved the result by about a tenth of a point. **Leaving out the 1980s moves it more than four times as much as any of these.**

There is also the crash. If a high-rate currency doesn't fall, an investor in it keeps the whole interest gap. That is the [carry trade](/articles/currency-carry-trade-returns), which made a few percent a year from 1990 to 2025 and lost about 16% in October 2008 alone. In a sample of calm years the theory looks worse than it is, because the crash that the extra interest may pay for is missing.

## What This Means for a Hedging Decision

I would read the forward rate as a price. It says what a hedge costs or earns, and that is known in advance. As a forecast it did worse than assuming no change at all for nine major currencies. If hedging dollars into euros costs 2% a year, the question is whether removing the risk is worth 2%. The forward rate gives no reason to expect the dollar to fall by that amount.

The opposite mistake is to trust the wrong sign. It invites you to leave every high-rate currency unhedged, yet it comes from one decade with one large move of the dollar. For a major currency I would assume no change over a few years and a fall of part of the yield gap over ten. For a country with high inflation I would take at least half of the gap as the expected fall, and the whole gap in a stress test.

The size of the gap tells you which of the two applies. Among the 24 currencies, those that paid up to 3 points more than the dollar hardly moved on average, while those that paid more lost a little over half of the gap each year. I would change my mind if currencies kept giving back close to their whole gap over several ten-year periods in a row, against different base currencies. In these 46 years that didn't happen.

### Data and method

**Source:** the Bank for International Settlements, [bilateral exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"}, and the OECD for three-month interbank rates and yields on government bonds of about ten years, all to 31 December 2025.

**How the series is built:** the nine currencies are the yen, the Swiss franc, the mark until 1998 and the euro since, the pound, the Canadian, Australian and New Zealand dollars, the Swedish krona and the Norwegian krone. Exchange rates are the last of each month. Interbank rates and bond yields are monthly averages. Where the OECD has no interbank rate yet I use the policy rate: until 2002 for Japan, 1999 for Switzerland, 1985 for the United Kingdom and 1981 for Sweden.

**What I did to it:** gaps and changes are in logs and per year. The regressions use every month as a start, with a constant for each currency and one slope for all. The standard errors, which are in the notes of the charts, allow for the overlap and for shocks that hit all currencies in the same month. A forecast error is the root of the average squared miss over the whole horizon.

**Limits:** I use the interest gap where a bank would use the quoted forward rate. The two are the same when banks can trade freely on the difference, which the BIS describes as [no longer fully the case since 2007](https://www.bis.org/publ/qtrpdf/r_qt1609e.htm){:target="_blank"}. The yield on a bond of ten years is also only close to the return of holding it. Costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kenneth Froot and Richard Thaler, [Anomalies: Foreign Exchange](https://www.aeaweb.org/articles?id=10.1257/jep.4.3.179){:target="_blank"} (Journal of Economic Perspectives, 1990). Menzie Chinn and Guy Meredith, [Monetary Policy and Long-Horizon Uncovered Interest Parity](https://ideas.repec.org/a/pal/imfstp/v51y2004i3p409-430.html){:target="_blank"} (IMF Staff Papers, 2004). Alain Chaboud and Jonathan Wright, [Uncovered Interest Parity: It Works, But Not For Long](https://www.federalreserve.gov/pubs/ifdp/2003/752/ifdp752.pdf){:target="_blank"} (Federal Reserve Board, 2002), who find the theory holds in the minutes around the moment interest is paid.

{% include ft-charts-script.html %}
