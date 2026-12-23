---
title: "Whatever It Takes: What Draghi's 2012 Speech Meant"
seo_title: "Whatever It Takes: Meaning of Draghi's 2012 Euro Speech"
date: 2029-02-06 15:00:00 +0100
last_modified_at: 2028-02-15
permalink: /articles/whatever-it-takes-draghi
excerpt: "In 2012 investors feared the euro would break apart, and one sentence from the European Central Bank changed their minds without the bank buying a single bond under its promise."
description: "What Draghi meant by 'whatever it takes' on 26 July 2012: Spain's ten-year yield fell from 6.8% to 1.8% by December 2014 while its debt rose 15 points of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 2012 investors were asking whether the euro would hold together. Then the president of the European Central Bank spoke at a conference in London."
cover:
  image: /assets/images/articles/whatever-it-takes-draghi/cover.jpg
  alt: "A large three-storey mansion of pale stone with a columned portico, seen from the street behind iron railings under a blue sky: Lancaster House in London."
  credit: "Lancaster House in London, where Mario Draghi spoke at the Global Investment Conference on 26 July 2012, photographed in April 2006, Gryffindor, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Lancaster_House_London_April_2006_032.jpg"
  position: "50% 45%"
  creator: "Gryffindor"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

By the summer of 2012 the euro had been in trouble for more than two years. Greece, Ireland and Portugal had lost access to the bond market in 2010 and 2011 and were living on loans from the other euro countries and the IMF. In March 2012 the holders of Greek government bonds had been made to accept less than they were owed. Then the worry moved to the two large economies of the south, Italy and Spain, and with them to the question of whether the euro would survive at all.

On 26 July 2012 Mario Draghi, who had been president of the European Central Bank (ECB) for less than a year, told a room of investors in London that the bank would do 'whatever it takes' to preserve the euro. What did he mean by it, and why did markets believe him?

## The Crisis Reached Spain and Italy

Within the euro area the clearest sign of that worry is the price a government pays to borrow, which is the yield on its government bonds. The measure used here is the gap with Germany: a country's ten-year yield minus the German yield in the same month. Before the crisis the gap was a fraction of a percentage point. The yields of Spain, Italy and Germany, and the gaps between them, from 2008 to 2015:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2015-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)

# the gap with Germany, and the month in which it was largest
gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)
highest_month = gap.idxmax()
highest_gap = gap.max()
```
{% endcapture %}
{% include ft-chart.html id="wit-yields" src="/assets/data/article-charts.json" label="Ten-year government bond yields of Italy, Spain and Germany, monthly, 2008 to 2015, and the gap with Germany" code=code_yields mcp="What was the monthly ten-year government bond yield of Germany, Italy and Spain from January 2008 to December 2015, and in which month was the gap of Italy and of Spain with the German yield the largest?" %}

Investors started selling Italy's bonds in the second half of 2011. Spain followed in the spring of 2012, when its banks' losses on property loans became a cost for the government, which had to stand behind them.

**By July 2012 Spain paid more than five percentage points above Germany to borrow for ten years, and Italy almost as much.**

That same month the ECB cut its main interest rate to the lowest level since the euro started. The cut reached Germany, but it did not reach Spain or Italy. One central bank set one rate for the whole currency, yet companies and governments in the south paid far more for their money than those in the north.

Investors asked for that gap to cover two risks. The first was that a government would not pay in full, as had just happened in Greece. The second was that a country would leave the euro and repay in a new and weaker currency of its own. Both risks grew with the yield itself, since a government that has to renew its debt at 7% can get into trouble that it would avoid at 3%. In 1994 [Mexico's peg broke](/articles/tequila-crisis-1994) when its central bank ran out of dollars. Spain and Italy borrowed in euros but could not print them, so in the bond market they looked rather like a country with a fixed exchange rate and no reserves of its own.

## A Few Sentences in London

The week before the speech was the worst of the year for the markets of the south. Spanish and Italian shares and the euro itself all closed at their lowest level of 2012 two days before Draghi spoke. The share indices of Spain, Italy and Germany and the euro over that summer:

{% capture code_speech %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^IBEX", "FTSEMIB.MI", "^GDAXI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-02", end_date="2012-12-31", benchmark_ticker=None)

closes = toolkit.get_historical_data()["Close"]
closes.index = closes.index.astype(str)

# the change on each day, and the closes with 25 July 2012 = 100
daily_change = closes.pct_change()
rebased = closes.loc["2012-06-01":"2012-09-28"] / closes.loc["2012-07-25"] * 100

economics = Economics(start_date="2012-01-01", end_date="2012-12-31")

# the BIS gives euros per US dollar, so turn it around
euro = economics.get_exchange_rates(period="daily")["Euro Area"].dropna()
euro.index = euro.index.astype(str)
dollars_per_euro = 1 / euro
```
{% endcapture %}
{% include ft-chart.html id="wit-speech" src="/assets/data/article-charts.json" label="Share indices of Spain, Italy and Germany and US dollars per euro, daily, June to September 2012" code=code_speech mcp="What were the daily closes of the IBEX 35, the FTSE MIB and the DAX from 16 July to 10 August 2012, on which day of 2012 did each index close lowest, and how many US dollars did a euro cost on those days according to the BIS?" %}

The occasion was an investment conference at Lancaster House, and the ECB published his remarks word for word. Two sentences from them were quoted everywhere: 'Within our mandate, the ECB is ready to do whatever it takes to preserve the euro. And believe me, it will be enough.' The explanation came at the end. The extra interest that some governments paid, he said, had 'more and more' to do with convertibility, the fear that a euro in one country would stop being worth a euro in another. In so far as that fear kept the bank's interest rate from reaching those countries, dealing with it came 'within our mandate'.[^speech]

**Spanish shares had their best day of the year, and the euro rose with them.**

So the meaning of 'whatever it takes' lay in the argument around it. A central bank in the euro area is not allowed to finance governments, but it is responsible for its interest rate reaching the whole currency area. Draghi placed the fear of a break-up of the euro under that second task, which gave the bank a reason to act that stayed within its rules.

At that moment there was nothing behind the words. When the bank met a week later it only said it might buy bonds, and the markets fell back. The tool came at the start of September and was called Outright Monetary Transactions (OMT). The bank could buy the shorter-term bonds of a country under pressure, with 'no ex ante quantitative limits' (no limit set in advance), as long as that country had first agreed a programme with the euro area's rescue fund.[^omt]

## A Promise Nobody Had to Test

A government bond yield in the euro area can be split into two parts. The German yield follows the ECB's rate and the outlook for the whole currency area, and the gap on top of it belongs to the country. The ten-year yields of Spain and Italy as the sum of those two parts:

{% capture code_split %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2014-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)
yields.index = yields.index.astype(str)
gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

# the fall in each yield from July 2012 to December 2014, and the part that came from the gap
fall = yields.loc["2012-07"] - yields.loc["2014-12"]
fall_in_gap = gap.loc["2012-07"] - gap.loc["2014-12"]
share_from_gap = fall_in_gap / fall[["Italy", "Spain"]]
```
{% endcapture %}
{% include ft-chart.html id="wit-split" src="/assets/data/article-charts.json" label="Ten-year yields of Spain and Italy split into the German yield and the gap with Germany, monthly, 2010 to 2014" code=code_split mcp="By how many percentage points did the ten-year government bond yields of Spain, Italy and Germany fall between July 2012 and December 2014, and how much of the fall in the Spanish and Italian yield was a smaller gap with the German yield?" %}

**In the two and a half years after the speech Spain's ten-year yield fell by about five percentage points, and almost all of that came from its gap with Germany.**

Italy's yield followed the same path. Much of the fall came in the first months, before the German yield had moved at all, and no bond was bought to get there. No country ever asked for the programme, and ten years later Isabel Schnabel of the ECB's Executive Board described it as an instrument 'which was never used'.[^schnabel] Carlo Altavilla, Domenico Giannone and Michele Lenza looked at the hours around the announcements and estimate that they lowered the two-year yields of Italy and Spain by about two percentage points, while those of Germany and France did not move.[^altavilla]

A promise can do that when it protects against a run, in which investors sell because they expect others to sell. An investor who expects others to sell Spanish bonds sells first, and the higher yield that follows makes the debt harder to carry, which proves the sellers right. A buyer without a limit breaks that circle, because nobody can expect prices to fall below the level the central bank defends. What was left of the gap after 2012 paid for the other risk, that of a government that cannot pay. The data does not label the two parts, so how the gap of 2012 was divided between them is my reading and that of the studies cited.

## The Debt Kept Rising

If the yields had come down because the public finances got better, the debt figures would show it. Government debt as a share of the economy in the three countries, and the interest paid on it:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2007-01-01", end_date="2015-12-31")

debt = economics.get_government_debt_to_gdp_ratio(countries=["Germany", "Italy", "Spain"])

# the average interest rate on the debt, and that rate minus nominal GDP growth
dynamics = economics.get_government_debt_dynamics(countries=["Italy", "Spain"])
interest_rate = dynamics.xs("Effective Interest Rate", axis=1, level=1)
rate_minus_growth = dynamics.xs("Interest-Growth Differential", axis=1, level=1)
```
{% endcapture %}
{% include ft-chart.html id="wit-debt" src="/assets/data/article-charts.json" label="Government debt as a share of GDP of Italy, Spain and Germany, the average interest rate on the debt and that rate minus nominal GDP growth, 2007 to 2015" code=code_debt mcp="What was the government debt to GDP ratio of Italy, Spain and Germany in each year from 2007 to 2015, and what were the effective interest rate on the debt and the interest-growth differential of Italy and Spain in those years?" %}

**Spain and Italy owed more, measured against the size of their economies, in the year their yields were lowest than in the year they were highest.**

In Spain the debt went from about 90% of the economy to about 105% in two years. Paul De Grauwe and Yuemei Ji found the same for the way up: much of the rise in the gaps of 2010 and 2011 could not be explained by debt or deficits, and countries with similar figures and a central bank of their own did not see it.[^degrauwe]

What did change was the arithmetic of carrying the debt. The debt ratio, debt as a share of the economy, tends to rise on its own when the average interest rate on the debt is higher than the growth of the economy in euros. In 2012 the Spanish economy shrank, and the interest rate was far above growth. By 2015 growth had overtaken it. The lower yields reached the budget slowly, since only the part of the debt that is renewed in a year gets the new rate. The speech made the debt easier to carry through the interest rate, while the debt itself kept rising.

## Then and Now: A New Promise in 2022

Ten years later the euro area faced a different test. Prices were rising faster than at any time since the euro started, after the pandemic and the war in Ukraine, and the ECB raised its rates more quickly than it had ever done. Italy owed more than it had in 2012. In July 2022, on the day of its first rate rise in eleven years, the bank approved a new tool, the Transmission Protection Instrument, under which it can buy the bonds of a country whose yields rise in a way its finances do not justify, with purchases that 'are not restricted ex ante'.[^tpi] The gaps of Italy and Spain with Germany and the ECB's rate in those years:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)
gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

# 2021 to 2023 for the first tab, the whole gap from 2008 for the third
gap_2021_2023 = gap.loc["2021-01":"2023-12"]

# the main refinancing rate of the ECB at the end of each month
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Euro Area"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.groupby(policy_rate.index.str[:7]).last().loc["2021-01":"2023-12"]

debt = economics.get_government_debt_to_gdp_ratio(countries=["Italy", "Spain"])
```
{% endcapture %}
{% include ft-chart.html id="wit-then-now" src="/assets/data/article-charts.json" label="Ten-year yield gap of Italy and Spain with Germany, monthly, 2021 to 2023 and 2008 to 2025, and the policy rate of the European Central Bank" code=code_then_now mcp="What was the monthly ten-year government bond yield of Germany, Italy and Spain from January 2008 to December 2025, in which month between 2021 and 2023 was the Italian gap with the German yield the largest, what were the gaps of Italy and Spain in December 2025, and what was the ECB policy rate at the end of each month from 2021 to 2023?" %}

**This time Italy's gap rose to less than half of what it had been in 2011.**

Italy's yield went up by more than three points between early 2022 and the autumn of 2023, but most of that was the German half, which simply followed the ECB's rates. The gap itself stayed small through the fastest rate rises in the bank's history. That the new instrument kept it small is my reading, as the bank never had to use it either.

After 2023 the gaps kept narrowing. In December 2025 Italy paid about three quarters of a percentage point more than Germany to borrow for ten years and Spain less than half a point, for both the smallest gap since the late summer of 2008, just before the collapse of Lehman Brothers turned the financial crisis into a global one.

For a country that borrows in a currency it cannot print, the thing to watch is the two halves of its yield. A rise in the German half comes from monetary policy and comes back down with it. A rise in the gap is a judgement on the country or on the currency, and in 2012 it took a central bank to say which of the two it would not accept. The promise of 2012 worked because investors believed the bank could and would buy, even though the Court of Justice of the European Union only ruled in 2015 that the programme was within its powers.[^court]

[^speech]: [Mario Draghi, speech at the Global Investment Conference in London, 26 July 2012](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}
[^omt]: [European Central Bank, technical features of Outright Monetary Transactions, 6 September 2012](https://www.ecb.europa.eu/press/pr/date/2012/html/pr120906_1.en.html){:target="_blank"}
[^schnabel]: [Isabel Schnabel, speech of 14 June 2022](https://www.ecb.europa.eu/press/key/date/2022/html/ecb.sp220614~67eda62c44.en.html){:target="_blank"}
[^altavilla]: [Altavilla, Giannone and Lenza, The Financial and Macroeconomic Effects of the OMT Announcements, 2016](https://www.ijcb.org/journal/ijcb16q3a1.htm){:target="_blank"}
[^degrauwe]: [De Grauwe and Ji, Self-Fulfilling Crises in the Eurozone, 2012](https://www.ceps.eu/ceps-publications/self-fulfilling-crises-eurozone-empirical-test/){:target="_blank"}
[^tpi]: [European Central Bank, the Transmission Protection Instrument, 21 July 2022](https://www.ecb.europa.eu/press/pr/date/2022/html/ecb.pr220721~973e6e7273.en.html){:target="_blank"}
[^court]: [Court of Justice of the European Union, judgment on OMT, 16 June 2015](https://curia.europa.eu/jcms/upload/docs/application/pdf/2015-06/cp150070en.pdf){:target="_blank"}


### Data and method

**Source:** the long-term interest rates of the OECD for the ten-year government bond yields of Germany, Italy and Spain, monthly, 2008 to 2025; daily closes of the IBEX 35, the FTSE MIB and the DAX in 2012 via FinancialModelingPrep; the Bank for International Settlements for the [US dollar exchange rate](https://data.bis.org/topics/XRU){:target="_blank"} of the euro, daily, 2012, and for the [policy rate](https://data.bis.org/topics/CBPOL){:target="_blank"} of the European Central Bank, 2021 to 2023; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for government debt, interest payments and nominal GDP, yearly, 2007 to 2015 and 2022.

**How the series is built:** the yields are monthly averages of daily yields on government bonds with about ten years to run. The share indices are price indices in euros, without dividends. The policy rate is the rate on the main refinancing operations on the date it took effect, so the cut the bank decided on 5 July 2012 shows from 11 July. Debt is the gross debt of the general government at the end of the year.

**What I did to it:** I subtracted the German yield from each country's yield and split the fall of each yield into the fall of that gap and the fall of the German yield. I set the share indices to 100 on 25 July 2012 and turned the exchange rate around to dollars per euro. The average interest rate on the debt is the interest paid in a year divided by the debt at the end of the year before, and I subtracted the growth of GDP in euros from it. Nothing else is adjusted.

**Limits:** monthly averages hide the worst days, so the highest yields and gaps on single days were above the ones here. The split into the German yield and the gap is arithmetic. It doesn't say why the gap moved, and the German yield may itself have been pushed down by money that left the south. Other things happened in the same months, among them the loan for Spain's banks and the agreement of June 2012 on a single bank supervisor, so the series show the timing of the fall and not its cause. The dates, quotes and decisions come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mario Draghi, "[Verbatim of the remarks made at the Global Investment Conference in London](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}" (26 July 2012), for the speech in full. Paul De Grauwe and Yuemei Ji, "[Self-Fulfilling Crises in the Eurozone: An Empirical Test](https://www.ceps.eu/ceps-publications/self-fulfilling-crises-eurozone-empirical-test/){:target="_blank"}" (CEPS Working Document, 2012; Journal of International Money and Finance, 2013), on how far the yield gaps moved away from debt and deficits. Carlo Altavilla, Domenico Giannone and Michele Lenza, "[The Financial and Macroeconomic Effects of the OMT Announcements](https://www.ijcb.org/journal/ijcb16q3a1.htm){:target="_blank"}" (International Journal of Central Banking, 2016), for what the announcements did to yields and to the economies of Italy and Spain.

{% include ft-charts-script.html %}
