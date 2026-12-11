---
title: "Whatever It Takes: What Draghi's 2012 Speech Meant"
seo_title: "Whatever It Takes: Meaning of Draghi's 2012 Euro Speech"
date: 2028-02-15 15:00:00 +0100
last_modified_at: 2028-02-15
permalink: /articles/whatever-it-takes-draghi
excerpt: "In July 2012 Spain paid 6.8% to borrow for ten years, 5.55 percentage points more than Germany. In December 2014 it paid 1.8%, and the central bank that promised to do 'whatever it takes' had not bought a bond under that promise."
description: "What Draghi meant by 'whatever it takes' on 26 July 2012: Spain's ten-year yield fell from 6.8% to 1.8% by December 2014 while its debt rose 15 points of GDP."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "On 26 July 2012 the president of the European Central Bank promised to do 'whatever it takes' to preserve the euro. The yields of Spain and Italy came down for two and a half years, and the bank never had to buy."
key_points:
  - "Spain's ten-year yield was 6.8% in July 2012, 5.55 percentage points above Germany's. In December 2014 it was 1.8% and the gap was 1.20 points."
  - "The Spanish IBEX 35 rose 6.1% on the day of the speech, its largest daily gain of 2012, two days after its lowest close of the year."
  - "Government debt rose from 89.6% to 104.5% of GDP in Spain and from 125.9% to 134.8% in Italy between 2012 and 2014, so the yields did not fall because the debt did."
cover:
  image: /assets/images/articles/whatever-it-takes-draghi/cover.jpg
  alt: "A large three-storey mansion of pale stone with a columned portico, seen from the street behind iron railings under a blue sky: Lancaster House in London."
  credit: "Lancaster House in London, where Mario Draghi spoke at the Global Investment Conference on 26 July 2012, photographed in April 2006, Gryffindor, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Lancaster_House_London_April_2006_032.jpg"
  position: "50% 45%"
  creator: "Gryffindor"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In July 2012 the Spanish government paid 6.8% to borrow for ten years, which was 5.55 percentage points more than the German government paid. In December 2014 it paid 1.8%, and the gap with Germany was 1.20 points.

What did Mario Draghi mean by 'whatever it takes', and why did the yields come down after he said it? On 26 July 2012 the president of the European Central Bank (ECB) told investors in London that the bank would do whatever it took to preserve the euro, within its mandate. Six weeks later the bank said it could buy the bonds of a country under pressure without a limit set beforehand. It never bought one under that programme. The promise took away the reason to sell, and that matters for any borrower whose debt is renewed every year, because a yield that rises out of the worry that others will sell can make the worry come true. I follow Spain, Italy and Germany from 2008 to 2015 with the OECD's ten-year government bond yields, daily share indices and the euro's dollar rate for the weeks around the speech, and the government debt figures of the Global Macro Database.

## Spain Paid 5.55 Points More Than Germany in July 2012

In the first half of 2008, Spain paid 0.24 percentage points more than Germany to borrow for ten years, and Italy 0.49 points. The measure here is that yield gap: a country's ten-year government bond yield minus Germany's in the same month. The yields of the three countries from 2008 to 2015, with the gaps in the second tab:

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

Greece, Ireland and Portugal had lost access to the bond market in 2010 and 2011 and borrowed from the other euro countries and the IMF. In the second half of 2011 the selling reached Italy, whose gap with Germany went to 5.18 points in November. Spain followed in the spring of 2012, when the losses of its banks on property loans became a cost for the government.

**In July 2012 Spain's ten-year yield was 6.8%, a gap of 5.55 percentage points with Germany, and Italy's was 6.0%, a gap of 4.75 points.**

The ECB had lowered its main policy rate to 0.75% that same month, the lowest it had been since the euro started. The cut reached Germany, which paid 1.24% for ten years, and did not reach Madrid or Rome. One central bank set one rate for the whole euro area, and the two largest borrowers in the south paid about five times what Germany paid.

The gap paid for two risks. The first was that a government would not pay in full, as had happened to the holders of Greek bonds in March 2012. The second was that a country would leave the euro and repay in a new and weaker currency of its own. Both risks grew with the yield itself, since a government that has to renew its debt at 7% gets into trouble that the same government at 3% does not. In 1994 [Mexico's peg broke](/articles/tequila-crisis-1994) when the central bank ran out of dollars. Spain and Italy borrowed in euros, but they could not print them, so they stood in the bond market like a country with a peg and no reserves of its own.

## Spanish Shares Rose 6% on the Day of the Speech

The week before the speech was the worst of the year for the markets of both countries. The share indices of Spain, Italy and Germany from June to September 2012, with the euro in the second tab:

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

The IBEX 35 fell 5.8% on 20 July and closed on 24 July at its lowest level of 2012. The FTSE MIB in Milan had its lowest close of the year on the same day, and so did the euro, at $1.2089.

Two days later Draghi spoke at the Global Investment Conference at Lancaster House in London, and the ECB published his [remarks](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"} word for word. Two sentences from them were quoted everywhere: 'Within our mandate, the ECB is ready to do whatever it takes to preserve the euro. And believe me, it will be enough.' The passage that explained them came at the end. The premia on government borrowing, he said, had 'more and more' to do with convertibility, the risk that a euro in one country would stop being worth a euro in another, and to the extent that these premia kept the bank's policy rate from reaching the economy, 'they come within our mandate'.

**The IBEX 35 rose 6.1% on 26 July 2012, its largest daily gain of that year, and the FTSE MIB rose 5.6%.** After three trading days the Spanish index was 13.3% above its close of 25 July. The euro closed at $1.2259, up from its low of two days earlier.

So the meaning of 'whatever it takes' was in the argument around it. A central bank is not allowed to finance governments, but it is responsible for its interest rate reaching the whole currency area, and Draghi had placed the fear of a break-up of the euro under that second task. The promise had no instrument behind it at that moment. On 2 August the bank [said](https://www.ecb.europa.eu/press/pressconf/2012/html/is120802.en.html){:target="_blank"} only that it 'may undertake outright open market operations', and the IBEX 35 lost 5.2% that day. The instrument came on 6 September as [Outright Monetary Transactions](https://www.ecb.europa.eu/press/pr/date/2012/html/pr120906_1.en.html){:target="_blank"}: the bank could buy government bonds with one to three years to run, with 'no ex ante quantitative limits', of a country that had first agreed a programme with the euro area's rescue fund.

## Spain's Gap Fell 4.4 Points Without a Single Purchase

A government bond yield in the euro area can be split into the German yield, which follows the policy rate and the outlook for the whole area, and the gap on top of it, which belongs to the country. The ten-year yields of Spain and Italy as the sum of those two parts:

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

**Spain's ten-year yield fell 5.01 percentage points between July 2012 and December 2014, and 4.36 points of that, or 87%, was a smaller gap with Germany.** The German yield fell by 0.65 points over the same months.

In Italy the yield fell 4.01 points to 2.0%, and 84% of it came from the gap. By December 2012 both gaps were already 1.51 points smaller, and the German yield had not fallen at all.

No bond was bought to get there. No country asked for the programme, and in June 2022 Isabel Schnabel of the ECB's Executive Board [described](https://www.ecb.europa.eu/press/key/date/2022/html/ecb.sp220614~67eda62c44.en.html){:target="_blank"} it as an instrument 'which was never used'. Carlo Altavilla, Domenico Giannone and Michele Lenza [estimate](https://www.ijcb.org/journal/ijcb16q3a1.htm){:target="_blank"} from the hours around the announcements that these lowered the two-year yields of Italy and Spain by about 2 percentage points and left those of Germany and France unchanged.

A promise can do that when the thing it insures against is a run. An investor who expects others to sell Spanish bonds sells first, and the higher yield that follows makes the debt harder to carry, which proves the sellers right. A buyer without a limit breaks that circle, because nobody can expect to sell at a lower price than the one the central bank defends. The gap that was left after 2012 paid for the first risk, that of a government that cannot pay. The data does not label the two parts, so how the 5.55 points of July 2012 divided between them is my reading and that of the studies cited.

## Spain's Debt Rose 15 Points of GDP While Its Yield Fell

If the yields had come down because public finances improved, the debt figures would show it. Government debt as a share of GDP in the three countries, with the average interest rate paid on the debt and that rate against growth in the other tabs:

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

**Spain's government debt rose from 89.6% of GDP in 2012 to 104.5% in 2014, and Italy's from 125.9% to 134.8%.** Both countries owed more in the year their yields were lowest than in the year they were highest. A model that explains the gap with the debt ratio alone gets the direction wrong for these two and a half years. Paul De Grauwe and Yuemei Ji [found](https://www.ceps.eu/ceps-publications/self-fulfilling-crises-eurozone-empirical-test/){:target="_blank"} the same for the way up: much of the rise in the gaps of 2010 and 2011 could not be explained by debt or deficits, and countries with similar figures and a central bank of their own did not see it.

What did change was the arithmetic of carrying the debt. A debt ratio rises on its own when the average interest rate on the debt is above the growth of GDP in euros, and the difference between the two says by how much. In Spain that difference was 7.3 percentage points in 2012, a year in which the economy shrank in euros. In 2014 it was 2.3 points, and in 2015 growth was above the interest rate. In Italy the difference went from 5.7 points in 2012 to 1.4 in 2015.

The lower yields reached the budget slowly, because only the part of the debt that is renewed in a year gets the new rate. Spain's average rate went from 4.2% in 2012 to 3.6% in 2014, while its ten-year yield fell by 5 points. Debt that stops growing faster than the economy is what makes a government safe to lend to. The speech brought that closer through the interest rate, while the debt itself kept rising.

## Then and Now: In 2022 the Italian Gap Stopped at 2.35 Points

Ten years later the same bank raised its rates faster than it had ever done, and Italy owed more than in 2012. On 21 July 2022 it raised its three policy rates by 0.5 percentage points and on the same day [approved](https://www.ecb.europa.eu/press/pr/date/2022/html/ecb.pr220721~973e6e7273.en.html){:target="_blank"} the Transmission Protection Instrument, under which it can buy the bonds of a country whose yields rise in a way its finances do not justify, with purchases that 'are not restricted ex ante'. The gaps of Italy and Spain with Germany from 2021 to 2023, with the policy rate in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2021-01-01", end_date="2023-12-31")

yields = economics.get_long_term_interest_rate(countries=["Germany", "Italy", "Spain"], period="monthly", rounding=6)
gap = yields[["Italy", "Spain"]].sub(yields["Germany"], axis=0)

# the main refinancing rate of the ECB at the end of each month
policy_rate = economics.get_central_bank_policy_rate(period="daily")["Euro Area"].dropna()
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.groupby(policy_rate.index.str[:7]).last()

debt = economics.get_government_debt_to_gdp_ratio(countries=["Italy", "Spain"])
```
{% endcapture %}
{% include ft-chart.html id="wit-then-now" src="/assets/data/article-charts.json" label="Ten-year yield gap of Italy and Spain with Germany, monthly, 2021 to 2023, and the policy rate of the European Central Bank" code=code_then_now mcp="What was the monthly ten-year government bond yield of Germany, Italy and Spain from January 2021 to December 2023, in which month was the Italian gap with the German yield the largest, and what was the ECB policy rate at the end of each of those months?" %}

**Italy's gap with Germany was at its largest in October 2022, at 2.35 percentage points, less than half the 5.18 points of November 2011.** In December 2023 it was 1.72 points.

Italy's government debt was 138.4% of GDP in 2022, against 125.9% in 2012. The main policy rate went from 0% to 4.5% between July 2022 and September 2023.

Italy's ten-year yield went from 1.4% in January 2022 to 4.9% in October 2023, and most of that rise was the German yield, which went from -0.1% to 2.8% over the same months.

The ECB's [annual report](https://www.ecb.europa.eu/press/annual-reports-financial-statements/annual/html/ecb.ar2023~d033c21ac2.en.html){:target="_blank"} for 2023 describes the instrument as one that can counter disorderly moves 'if the necessary conditions are fulfilled', which is how the programme of 2012 was spoken of as well. That the gap stayed small because of it is my reading. The series show that it stayed small through the fastest rate rises since the bank started in 1999.

For a country that borrows in a currency it cannot print, the series to watch are the two halves of its yield. A rise in the German half is monetary policy and comes back down with it. A rise in the gap is a judgement on the country or on the currency, and in 2012 it took a central bank to say which of the two it would not accept. The promise worked for as long as investors believed the bank could and would buy, and the Court of Justice of the European Union [ruled](https://curia.europa.eu/jcms/upload/docs/application/pdf/2015-06/cp150070en.pdf){:target="_blank"} only on 16 June 2015 that the programme was within its powers.


### Data and method

**Source:** the long-term interest rates of the OECD for the ten-year government bond yields of Germany, Italy and Spain, monthly, 2008 to 2015 and 2021 to 2023; daily closes of the IBEX 35, the FTSE MIB and the DAX in 2012 via FinancialModelingPrep; the Bank for International Settlements for the [US dollar exchange rate](https://data.bis.org/topics/XRU){:target="_blank"} of the euro, daily, 2012, and for the [policy rate](https://data.bis.org/topics/CBPOL){:target="_blank"} of the European Central Bank, 2021 to 2023; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for government debt, interest payments and nominal GDP, yearly, 2007 to 2015 and 2022.

**How the series is built:** the yields are monthly averages of daily yields on government bonds with about ten years to run. The share indices are price indices in euros, without dividends. The policy rate is the rate on the main refinancing operations on the date it took effect, so the cut the bank decided on 5 July 2012 shows from 11 July. Debt is the gross debt of the general government at the end of the year.

**What I did to it:** I subtracted the German yield from each country's yield and split the fall of each yield into the fall of that gap and the fall of the German yield. I set the share indices to 100 on 25 July 2012 and turned the exchange rate around to dollars per euro. The average interest rate on the debt is the interest paid in a year divided by the debt at the end of the year before, and I subtracted the growth of GDP in euros from it. Nothing else is adjusted.

**Limits:** monthly averages hide the worst days, so the highest yields and gaps on single days were above the ones here. The split into the German yield and the gap is arithmetic. It doesn't say why the gap moved, and the German yield may itself have been pushed down by money that left the south. Other things happened in the same months, among them the loan for Spain's banks and the agreement of June 2012 on a single bank supervisor, so the series show the timing of the fall and not its cause. The dates, quotes and decisions come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Mario Draghi, "[Verbatim of the remarks made at the Global Investment Conference in London](https://www.ecb.europa.eu/press/key/date/2012/html/sp120726.en.html){:target="_blank"}" (26 July 2012), for the speech in full. Paul De Grauwe and Yuemei Ji, "[Self-Fulfilling Crises in the Eurozone: An Empirical Test](https://www.ceps.eu/ceps-publications/self-fulfilling-crises-eurozone-empirical-test/){:target="_blank"}" (CEPS Working Document, 2012; Journal of International Money and Finance, 2013), on how far the yield gaps moved away from debt and deficits. Carlo Altavilla, Domenico Giannone and Michele Lenza, "[The Financial and Macroeconomic Effects of the OMT Announcements](https://www.ijcb.org/journal/ijcb16q3a1.htm){:target="_blank"}" (International Journal of Central Banking, 2016), for what the announcements did to yields and to the economies of Italy and Spain.

{% include ft-charts-script.html %}
