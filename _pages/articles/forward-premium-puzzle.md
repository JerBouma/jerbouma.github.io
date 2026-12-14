---
title: "The Forward Premium Puzzle Is Mostly a 1980s Story"
seo_title: "Forward Premium Puzzle: Interest Parity Tested Since 1980"
date: 2027-08-26 15:00:00 +0200
last_modified_at: 2027-08-26
permalink: /articles/forward-premium-puzzle
excerpt: "A currency with a high interest rate should fall by as much as it pays extra. From 1980 to 2025 nine major currencies rose by 0.6 points instead for each point, but without the 1980s the effect is zero."
description: "The forward premium puzzle tested on nine currencies, 1980 to 2025: a slope of -0.6 where uncovered interest parity predicts 1, and zero without the 1980s."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, Tested on Data]
share: true
series: ideas
standfirst: "Forward exchange rates are calculated from interest rates, and the theory says they are also a forecast. They point the wrong way about as often as the right way."
key_points:
  - "For each point of extra interest, nine major currencies should have lost 1 point a year against the dollar. From 1980 to 2025 they gained 0.6 points on average."
  - "The 1980s carry that result, with a gain of 2.3 points. Since 1990 the effect is zero, but exchange rates move so much that 36 years of data can't rule out the predicted loss of 1 point."
  - "Over 26 years, 24 currencies lost 0.8 points a year for each point of extra interest. Without Turkey it was 0.5, and among the nine major ones 0.1."
cover:
  image: /assets/images/articles/forward-premium-puzzle/cover.jpg
  alt: "Painting of a richly dressed young man who holds out his hand to an old fortune teller, while the young women around him reach for his purse and chain."
  credit: "The Fortune-Teller, Georges de La Tour, probably 1630s, The Metropolitan Museum of Art, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:The_Fortune-Teller_MET_DT36.jpg"
  position: "50% 40%"
  creator: "Georges de La Tour"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In December 1980, three-month money paid 18.7% a year in the United States and 10.2% in Germany. With those rates the dollar had to lose 7% against the mark in a year for both to pay the same. It gained 15%.

Is that an exception? In theory a currency with a high interest rate falls by as much as it pays extra. From 1980 to 2025, nine major currencies should have lost 1 point a year against the dollar for each point of extra interest, and on average they gained 0.6. Economists call this the forward premium puzzle, and most of it comes from the 1980s: since 1990 the number is zero.

It matters for everyone who hedges a currency, because the forward rate in the contract is often read as the market's forecast. The puzzle is about changes over a few months in major currencies. Over ten years, and in countries with high inflation, currencies with a high interest rate did tend to fall. I use exchange rates and policy rates of the Bank for International Settlements (BIS) and interbank rates and bond yields of the OECD, up to the end of 2025.

## Interest Rates Set the Forward Rate

A bank that sells dollars for delivery in a year can buy them at once, put them in a deposit and borrow the marks to pay for them. The forward rate it quotes is therefore the spot rate adjusted for the gap between two interest rates. If the currency with the higher rate didn't trade at a discount in the forward market, everybody could lock in the difference without risk.

The second step is the theory. If investors don't mind the risk, they only leave money in the low-rate currency when they expect it to rise by the gap. This is uncovered interest parity, and it makes the forward rate a forecast. Irving Fisher wrote the logic down in 1896 and [tested it on American bonds](https://archive.org/details/appreciationinte00fish){:target="_blank"}. In January 1870 investors could choose between bonds that paid in gold and bonds that paid in paper dollars. The yields implied that paper would gain 0.8% a year against gold until 1879, and it gained 2.1%.

The same comparison for three currencies, with the path that interest rates implied next to the one the currency took:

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

**By February 1985 the mark had lost 48% against the dollar, where the interest rates implied a gain of 19%.** The yen did rise over the whole period, to 153 in December 2025, but that is less than half of the 357 that its low rates pointed to. The New Zealand dollar should have lost three quarters of its value and lost 41%. The mark and euro ended 4% higher, where 45% was implied. Over 46 years the direction was right for all three, but none of them moved as far as the interest rates said.

## All Nine Currencies Had the Wrong Sign

A chart of one currency shows one history, so economists run a regression. They take the change of a currency over three months and compare it with the interest gap at the start. The slope says how many points a currency falls for each extra point of interest. The theory predicts 1, and the test is usually traced to [a paper by Eugene Fama from 1984](https://ideas.repec.org/a/eee/moneco/v14y1984i3p319-338.html){:target="_blank"}. The slopes of the nine currencies against the dollar:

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

**All nine slopes are negative from 1980 to 2025, and together they give -0.6.** A currency that paid a point more than usual tended to rise, so an investor earned the interest and 0.6 points on top. The distance to the 1 of the theory is too large to be chance. The minus sign itself could be, so the safe conclusion is that these currencies didn't fall the way they should have.

The interest gap also says very little about any single quarter. Over three months it explains 0.5% of the changes in these exchange rates. That is the same problem that [purchasing power parity has over short periods](/articles/purchasing-power-parity): the changes are many times larger than what the theory tries to explain. The wrong sign is an average over 46 years, and you would hardly notice it from one quarter to the next.

## The 1980s Carry the Result

The second tab of that chart has the 1980s, with a slope of -2.3 and all nine below zero. In the third tab, since 1990, it is zero, and four of the nine are positive, although the Canadian one only just. That doesn't prove the theory wrong for these years. The dollar moved so much that a true slope of 1 could still give this result by chance. The slope over every period of ten years, and against other base currencies in the second tab:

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

**In half of the ten-year periods the slope is positive, and in only 9% is it within half a point of the predicted 1.** It went from -5.0 for the ten years to February 2004 to 7.1 for those to August 2017, and by December 2025 it was back at -0.5. Matthieu Bussière, Menzie Chinn, Laurent Ferrara and Jonas Heipertz found the same change of sign after the financial crisis and called it [the New Fama Puzzle](https://ideas.repec.org/p/nbr/nberwo/24342.html){:target="_blank"}. The slope of 7.1 has a simple reason. Interest rates were close to zero almost everywhere, so a gap of a few tenths had to explain a large rise of the dollar.

Why the 1980s? American interest rates were high in the first half and the dollar rose until February 1985. After that both came down. My reading is that the regression mostly picks up this one large move, which all nine currencies share because they are measured against the same dollar. James Lothian and Liuren Wu, who went back two centuries, also [get negative slopes only when the 1980s dominate the sample](https://ideas.repec.org/a/eee/jimfin/v30y2011i3p448-473.html){:target="_blank"}.

The base currency points in the same direction. Measured against the mark and later the euro, the slope for the whole period is 0.3, and against the yen it is 0.6. Those are still below 1, but the sign is the one that the theory predicts.

## Ten Years Work Better Than Three Months

Investors with a longer horizon have a second test, which uses bond yields. If a ten-year bond in one country pays 2 points more than in another, its currency should lose 2% a year for ten years. The slopes from three months to ten years:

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

The slope turns positive at five years. **Over ten years a currency lost 0.3 points for each point of extra yield since 1980, and 0.7 since 1990.** Menzie Chinn and Guy Meredith reported this first, with [long-horizon slopes closer to one than to zero](https://ideas.repec.org/a/pal/imfstp/v51y2004i3p409-430.html){:target="_blank"}. Their explanation is that central banks react to the exchange rate in the short run, which blurs the relation, and that the reaction fades over the years.

I would be careful with the 0.7. The 46 years hold four separate periods of ten years, and the nine currencies share the same dollar in each of them. Next to that, a slope closer to 1 is not yet a good forecast. Over ten years, the forecast from bond yields had a typical miss of 30%, and the forecast that nothing changes one of 27%. Over one year it was 11.7% against 11.2%. The assumption of no change did better at every horizon.

## Large Gaps Do End in a Fall

The nine currencies have small gaps, mostly because their inflation was close to that of the United States. With emerging markets there is more to test. For 24 currencies, the average interest gap since the end of 1999 next to the average change against the dollar:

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

**The countries with the highest rates had the currencies that fell the most: 0.8 points a year for each point of extra interest.** The gap explains about three quarters of the differences between the 24 currencies. In Turkey the interest rate was 13.5 points above the American one on average, and the lira lost a little more than that per year. In Brazil the gap was 9.5 points and the real gave back a bit less than half of it.

How does this fit with a slope of zero? The regression in the first sections asks whether a currency falls when its gap is larger than usual. This chart asks whether countries with a high average rate have a falling currency, and that is mostly a question about inflation. A rate of 12% in a country with 10% inflation says where prices go, and over decades exchange rates follow prices. Lothian and Wu also found that large gaps predict better than small ones.

## One Country and One Decade Move the Answer

Turkey carries part of the last result. Without it, the slope over the other 23 currencies is 0.5. For the nine major currencies alone it is 0.1, so for them the averages of 26 years don't help either. The list also leaves out Argentina and Russia, where foreigners couldn't trade at the published rates for years.

For the wrong sign, the choice of decade matters the most. With policy rates in place of interbank rates the slope for the whole period goes from -0.6 to -0.5, and with a start in 1973 it is -0.5 too. With quarters that don't overlap it lies between -0.5 and -0.7, depending on the starting month. **Leaving out the 1980s moves the slope by 0.6 points, more than four times as much as any of these.**

The third trap is the crash. A slope near zero means that the currency with the high rate earns the whole gap on average. That is the [carry trade](/articles/currency-carry-trade-returns), which made 3.6% a year from 1990 to 2025 and lost 15.6% in October 2008 alone. A regression over calm years leaves out the crash for which that interest may be the payment, and in a short sample the theory then looks worse than it is.

## What This Means for a Hedging Decision

I would read the forward rate as a price. It says what a hedge costs or earns, and that is known in advance. As a forecast it did worse than no change at all for nine major currencies. If a hedge of dollars into euros costs 2% a year, then the question is whether taking away the risk is worth 2%. The forward rate gives no reason to expect that the dollar will fall by that amount.

The opposite mistake is to trust the wrong sign. A slope of -0.6 invites you to leave every high-rate currency unhedged, and it comes from one decade with one large move of the dollar. For a major currency I would use no change over a few years and part of the yield gap over ten. For a country with high inflation I would take at least half of the gap as the expected fall, and the whole gap in a stress test.

The size of the gap tells you which of the two applies. In the 24 currencies, those with a gap of up to 3 points lost 0.1% a year, against 1.3 points of extra interest. Above 3 points they lost 3.6% for a gap of 6.5. I would change my mind if the slope stayed close to 1 over several ten-year periods in a row, for different base currencies. In these 46 years that didn't happen.

### Data and method

**Source:** the Bank for International Settlements, [bilateral exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} and [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"}, and the OECD for three-month interbank rates and yields on government bonds of about ten years, all to 31 December 2025.

**How the series is built:** the nine currencies are the yen, the Swiss franc, the mark until 1998 and the euro since, the pound, the Canadian, Australian and New Zealand dollars, the Swedish krona and the Norwegian krone. Exchange rates are the last of each month. Interbank rates and bond yields are monthly averages. Where the OECD has no interbank rate yet I use the policy rate: until 2002 for Japan, 1999 for Switzerland, 1985 for the United Kingdom and 1981 for Sweden.

**What I did to it:** gaps and changes are in logs and per year. The regressions use every month as a start, with a constant for each currency and one slope for all. The standard errors, which are in the notes of the charts, allow for the overlap and for shocks that hit all currencies in the same month. A forecast error is the root of the average squared miss over the whole horizon.

**Limits:** I use the interest gap where a bank would use the quoted forward rate. The two are the same when banks can trade freely on the difference, which the BIS describes as [no longer fully the case since 2007](https://www.bis.org/publ/qtrpdf/r_qt1609e.htm){:target="_blank"}. The yield on a bond of ten years is also only close to the return of holding it. Costs are left out.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Kenneth Froot and Richard Thaler, [Anomalies: Foreign Exchange](https://www.aeaweb.org/articles?id=10.1257/jep.4.3.179){:target="_blank"} (Journal of Economic Perspectives, 1990). Menzie Chinn and Guy Meredith, [Monetary Policy and Long-Horizon Uncovered Interest Parity](https://ideas.repec.org/a/pal/imfstp/v51y2004i3p409-430.html){:target="_blank"} (IMF Staff Papers, 2004). Alain Chaboud and Jonathan Wright, [Uncovered Interest Parity: It Works, But Not For Long](https://www.federalreserve.gov/pubs/ifdp/2003/752/ifdp752.pdf){:target="_blank"} (Federal Reserve Board, 2002), who find the theory holds in the minutes around the moment interest is paid.

{% include ft-charts-script.html %}
