---
title: "The Greek Debt Crisis Explained: A €110 Billion Loan in 2010"
seo_title: "The Greek Debt Crisis Explained: The 2010 Bailout in Numbers"
date: 2031-06-17 15:00:00 +0200
last_modified_at: 2029-09-11
permalink: /articles/greek-debt-crisis-2010
excerpt: "In 2010 Europe and the IMF lent Greece €110 billion when investors would no longer lend to it, and the debt the loan was meant to bring down kept growing for years compared with the economy."
description: "The Greek debt crisis explained: a deficit of 15.4% of GDP, a €110 billion loan on 2 May 2010, output down 27.0% and debt up to 180.4% of GDP by 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 2009 a new Greek government opened the books and found a far larger hole in the budget than the country had been told about. Within months investors stopped lending to it."
cover:
  image: /assets/images/articles/greek-debt-crisis-2010/cover.jpg
  alt: "The pale stone front of the Bank of Greece in Athens, five storeys high, with the flags of the European Union and Greece above a marble entrance with columns."
  credit: "Main building of the Bank of Greece, Athens, 27 April 2008, by Dimboukas, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Main_building_of_the_bank_of_Greece_2008.jpg"
  position: "50% 45%"
  creator: "Dimboukas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the autumn of 2009 the world was climbing out of the financial crisis that had followed the collapse of Lehman Brothers a year earlier. Greece had just held an election, and in October the new government told Eurostat, the EU's statistics office, that the budget for that year was in far worse shape than anyone had been told. Half a year later investors would no longer lend to Greece, and the countries of the euro area and the International Monetary Fund agreed to lend Greece €110 billion over three years, about half of what the country produced in a year.

The loan came with a programme of cuts that was meant to bring the deficit and the debt under control. This is the story of what that programme did to Greece, and of why the debt it was meant to shrink kept growing for years compared with the economy.

## The New Government Opened the Books

Under the rules of the euro a government's deficit, the gap between what it spends and what it collects, should not be more than 3% of GDP. How the Greek budget compared with those of Portugal and Germany in the years before the crisis, and how much the country borrowed abroad:

{% capture code_deficit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")

# the general government budget balance as a share of GDP (negative is a deficit)
balance = economics.get_government_deficit_to_gdp_ratio(countries=["Greece", "Portugal", "Germany"])
balance.index = balance.index.astype(str)
balance = balance.loc["2000":"2010"]

average_2000_to_2007 = balance.loc["2000":"2007", "Greece"].mean()

# what the whole country earned abroad minus what it spent there
current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Greece"])
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["2000":"2010"]
```
{% endcapture %}
{% include ft-chart.html id="hel-deficit" src="/assets/data/article-charts.json" label="Budget balance of Greece, Portugal and Germany as a share of GDP, 2000 to 2010, and the current account balance of Greece" code=code_deficit mcp="What was the government deficit to GDP ratio of Greece, Portugal and Germany in each year from 2000 to 2010, and the current account balance to GDP ratio of Greece in the same years, according to the Global Macro Database?" %}

**The deficit for 2009 turned out to be about four times what Athens had reported in the spring.**

The European Commission's report on the revision put it down to the economic crisis, slippages in the budget in an election year and accounting decisions, and called the figures an illustration of the poor quality of Greek statistics.[^ec] Greek deficit figures had been revised upwards before, in 2004, and later counts raised the figure for 2009 further still.

The deficit of 2009 came at the end of a long run. Greece ran deficits above the ceiling all through the boom years, when a growing economy should have made the budget easy to balance. What made that dangerous was that the country as a whole spent far more abroad than it earned there, so the money that paid for the deficits came from foreign lenders, and they could stop.

## Investors Stopped Lending

The yield on a 10-year government bond is what an investor earns by buying it at the price of the day, and the gap to the German yield is the extra return asked for lending to Greece instead of Germany in the same currency. What investors asked from Greece and from Germany, from 2008 to early 2012:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")

yields = economics.get_long_term_interest_rate(countries=["Greece", "Germany"], period="monthly")
yields.index = yields.index.astype(str)

# the Greek yield minus the German yield, in percentage points
gap = (yields["Greece"] - yields["Germany"]) * 100
average_gap_2003_to_2007 = gap.loc["2003-01":"2007-12"].mean()

yields = yields.loc["2008-01":"2012-02"]
gap = gap.loc["2008-01":"2012-02"]
```
{% endcapture %}
{% include ft-chart.html id="hel-yields" src="/assets/data/article-charts.json" label="10-year government bond yields of Greece and Germany, monthly from January 2008 to February 2012, and the gap between them" code=code_yields mcp="What was the monthly long-term interest rate of Greece and Germany from January 2008 to February 2012, what was the gap between the two in April 2010 and in February 2012, and what was the average gap from 2003 to 2007?" %}

**By April 2010 Greece had to pay almost 5 percentage points more than Germany to borrow for ten years, where for years the two had borrowed at almost the same rate.**

Investors started selling Greek bonds right after the revision. Fitch, a credit rating agency, cut its rating of Greece, and markets that were already nervous after the debt troubles of Dubai sold off further. At first Athens wanted a European answer. In December 2009 it ruled out asking the IMF for help, and euro area officials let it be known that the fund's money was not "appropriate or welcome".[^imf13] Greece froze public sector pay and promised to cut the deficit year by year, and in March 2010 it still managed to borrow twice, but by the second time far fewer foreign buyers showed up. With large bonds coming due in May, the euro area decided in April that the IMF should take part after all. The fund, the Commission and the European Central Bank, soon known as the Troika, agreed the programme early in May. Measured against Greece's quota, the size of its stake in the fund, the IMF's part was the largest loan it had ever granted.[^imf10]

Why lend more to a country with too much debt, instead of writing part of it off? The IMF's evaluation says that a restructuring was considered and ruled out by the euro area. Some partners feared it would reward bad behaviour. Greek banks held the bonds, and banks across Europe held Greek bonds and those of other weak countries, at a time when there was no rescue fund yet to stop the damage spreading. The loan bought time to build one.

It did not bring the investors back. The gap kept widening, and by early 2012 it was more than 25 points, just before private bondholders swapped their bonds for new ones worth less. The IMF's own verdict a year later was that "market confidence was not restored".

## The Cuts Met a Shrinking Economy

The programme asked for spending cuts and tax increases large enough to bring the deficit under 3% by 2014, and the first measures lowered the pay of civil servants and pensions. What the government spent and collected, and what happened to output:

{% capture code_budget %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")


def yearly(frame):
    frame.index = frame.index.astype(str)
    return frame["Greece"]


spending_share = yearly(economics.get_government_expenditure_to_gdp_ratio(countries=["Greece"]))
revenue_share = yearly(economics.get_government_revenue_to_gdp_ratio(countries=["Greece"]))

# GDP in billions of euros, and spending and revenue in euros from their shares
gdp = yearly(economics.get_gross_domestic_product(countries=["Greece"])) / 1000
spending = (spending_share * gdp).loc["2005":"2018"]
revenue = (revenue_share * gdp).loc["2005":"2018"]

spending_2009_to_2014 = spending.loc["2014"] / spending.loc["2009"] - 1
revenue_2009_to_2014 = revenue.loc["2014"] / revenue.loc["2009"] - 1

# the budget balance before interest, as a share of GDP
dynamics = economics.get_government_debt_dynamics(countries=["Greece"])
dynamics.index = dynamics.index.astype(str)
primary_balance = dynamics["Greece"]["Primary Balance"].loc["2005":"2018"]

# output at constant prices, with its highest year at 100
real_gdp = yearly(economics.get_gross_domestic_product(countries=["Greece"], inflation_adjusted=True))
real_gdp = (real_gdp / real_gdp.loc["2008"] * 100).loc["2005":"2018"]
```
{% endcapture %}
{% include ft-chart.html id="hel-budget" src="/assets/data/article-charts.json" label="Government spending and revenue of Greece in billions of euros and as a share of GDP, the primary balance and real GDP, 2005 to 2018" code=code_budget mcp="What were the government expenditure and revenue to GDP ratios, the gross domestic product in euros, the real gross domestic product and the primary balance from the government debt dynamics of Greece in each year from 2005 to 2018, and by how much did real GDP change between 2008 and 2013?" %}

**Greece cut its government spending in euros by almost a third, and over much the same years the economy shrank by about a quarter.**

The balance before interest, which leaves out the interest on old debt, went from a deep deficit to a small surplus, so the government did cut deeply. Against the size of the economy the cuts are hard to see, because the economy shrank nearly as fast as the budget.

The programme had not expected a fall this deep. It had assumed that every euro of cuts would cost only half a euro of output, and the IMF later admitted that this had been too low. A caution is due here. Foreign credit to Greek banks and companies dried up in the same years, and the banks lost almost a third of their deposits, so the cuts are not the only cause of the fall.[^imf13] The data shows the two moving together and cannot split them.

## A Ratio With Two Halves

The point of all this was a lower debt ratio: the debt at the end of a year divided by the GDP of that year. The ratio can therefore change because the debt changes or because GDP does. Greek debt against the size of the economy, from the early years of the euro to 2025:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31")


def yearly(frame):
    frame.index = frame.index.astype(str)
    return frame["Greece"]


# the ratio to 2025 for the second tab, and 2000 to 2018 for the first
debt_ratio_2025 = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Greece"])).loc["2000":"2025"]
debt_ratio = debt_ratio_2025.loc["2000":"2018"]

# both halves of the ratio in billions of euros
debt = yearly(economics.get_government_debt(countries=["Greece"])).loc["2000":"2018"] / 1000
gdp = yearly(economics.get_gross_domestic_product(countries=["Greece"])).loc["2000":"2018"] / 1000

debt_2009_to_2013 = debt.loc["2013"] / debt.loc["2009"] - 1
gdp_2009_to_2013 = gdp.loc["2013"] / gdp.loc["2009"] - 1

# the debt of 2013 over the GDP of 2009: the ratio had GDP not fallen
ratio_with_gdp_of_2009 = debt.loc["2013"] / gdp.loc["2009"]

# where it stands: debt and GDP in 2025 against 2019
debt_2025 = yearly(economics.get_government_debt(countries=["Greece"])) / 1000
gdp_2025 = yearly(economics.get_gross_domestic_product(countries=["Greece"])) / 1000
debt_2019_to_2025 = debt_2025.loc["2025"] / debt_2025.loc["2019"] - 1
gdp_2019_to_2025 = gdp_2025.loc["2025"] / gdp_2025.loc["2019"] - 1

# the average interest rate on the debt next to the growth of GDP in euros
dynamics = economics.get_government_debt_dynamics(countries=["Greece"])
dynamics.index = dynamics.index.astype(str)
rates = dynamics["Greece"][["Effective Interest Rate", "Nominal GDP Growth"]].loc["2000":"2018"]

average_2001_to_2007 = rates.loc["2001":"2007"].mean()
average_2010_to_2013 = rates.loc["2010":"2013"].mean()

# the primary balance that would have kept the ratio where it was
needed_2010_to_2013 = dynamics["Greece"]["Debt-Stabilizing Primary Balance"].loc["2010":"2013"]
```
{% endcapture %}
{% include ft-chart.html id="hel-debt" src="/assets/data/article-charts.json" label="Government debt of Greece as a share of GDP, 2000 to 2018 and 2000 to 2025, debt and GDP in billions of euros, and the average interest rate on the debt next to the growth of GDP, 2000 to 2018" code=code_debt mcp="What were the government debt to GDP ratio, the government debt and the gross domestic product of Greece in each year from 2000 to 2025, and the effective interest rate and nominal GDP growth from its government debt dynamics, with their averages over 2001 to 2007 and over 2010 to 2013?" %}

**Between 2009 and 2013 the debt in euros barely grew, while the economy it is measured against shrank by about a quarter.**

So the ratio rose to about 180% of GDP. The debt itself was held down by the bond swap of 2012, the very restructuring the euro area had ruled out two years earlier. By then many private investors had been repaid, and much of the debt had moved to official lenders, which is why the IMF concluded that the delay left taxpayers on the hook.

The arithmetic behind it works like this. Even without a surplus before interest, a debt ratio stays where it is as long as the economy grows as fast as the interest rate on the debt. Before the crisis the Greek economy grew faster in euros than the interest rate on the debt, which is how deficits above the ceiling left the ratio roughly flat. In the crisis years the economy shrank, and no surplus Greece could realistically run would have held the ratio.

The same arithmetic later worked the other way. In 2020, the year the pandemic closed much of the economy, the ratio rose again, to above 200%, and then it fell every year. In 2025 it was 146% of GDP: the debt was only a little larger than in 2019, while GDP in euros had grown by about a third.

## A Quarter of the Workforce Without a Job

The unemployment rate is the share of people who want work and have none. How it moved in Greece and in Germany:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")

unemployment = economics.get_unemployment_rate(countries=["Greece", "Germany"], period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["2008-01":"2018-12"]

highest = unemployment["Greece"].max()
months_at_25_or_more = (unemployment["Greece"] >= 0.25).sum()

# the pay bill per unit of output: the average of each year, with 2010 at 100
labour_costs = economics.get_unit_labour_costs(countries=["Greece"])
labour_costs.index = labour_costs.index.astype(str)
labour_costs = labour_costs["Greece"].groupby(labour_costs.index.str[:4]).mean()
labour_costs = (labour_costs / labour_costs.loc["2010"] * 100).loc["2005":"2018"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Greece"])
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["2005":"2018"]
```
{% endcapture %}
{% include ft-chart.html id="hel-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of Greece and Germany, monthly from January 2008 to December 2018, unit labour costs of Greece and its current account balance, 2005 to 2018" code=code_jobs mcp="What was the monthly unemployment rate of Greece and Germany from January 2008 to December 2018 and its highest value, and what were the unit labour costs and the current account balance to GDP ratio of Greece in each year from 2005 to 2018?" %}

**In the summer of 2013 more than a quarter of Greeks who wanted a job could not find one.**

Germany, with the same currency and the same central bank, had about one in twenty out of work at the time. Inside the euro Greece could not make its goods cheaper by letting a currency fall, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). The IMF had put Greece's gap in competitiveness, how much too expensive it was compared with other countries, at 20% to 30%, and expected falling wages to close it. Yet labour costs per unit of output kept rising until 2012 and only then came down. What did adjust was the deficit with the rest of the world, which almost disappeared. My reading is that this came more from a country that could afford fewer imports than from one that sold more abroad, and the balance alone cannot show which.

## Then and Now: Portugal Took the Same Medicine and Recovered

A year later the same lenders applied the same design to Portugal. In May 2011 it agreed a programme of €78 billion over three years, with the deficit to be under 3% of GDP by 2013.[^imf11] How the two economies fared in the years after:

{% capture code_portugal %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")

# real GDP as an index from the quarterly growth rates, first quarter of 2008 = 100
growth = economics.get_gross_domestic_product_growth(countries=["Portugal", "Greece"])
growth.index = growth.index.astype(str)
output = (1 + growth[["Portugal", "Greece"]]).cumprod()
output = (output / output.loc["2008Q1"] * 100).loc["2008Q1":"2019Q4"]

lowest_quarter = output.idxmin()
lowest_level = output.min()

debt_ratio = economics.get_government_debt_to_gdp_ratio(countries=["Portugal", "Greece"])
debt_ratio.index = debt_ratio.index.astype(str)
debt_ratio = debt_ratio.loc["2008":"2019"]

yields = economics.get_long_term_interest_rate(countries=["Portugal", "Germany"], period="monthly")
yields.index = yields.index.astype(str)
yields = yields.loc["2008-01":"2019-12"]
```
{% endcapture %}
{% include ft-chart.html id="hel-portugal" src="/assets/data/article-charts.json" label="Real GDP of Portugal and Greece, quarterly from 2008 to 2019, their government debt as a share of GDP and the 10-year yield of Portugal and Germany" code=code_portugal mcp="What was the quarterly real GDP growth of Portugal and Greece from the first quarter of 2008 to the fourth quarter of 2019, their government debt to GDP ratio in each year from 2008 to 2019, and the monthly long-term interest rate of Portugal and Germany from January 2008 to December 2019?" %}

**Portugal's economy shrank by about a tenth and was back at its old size by the end of 2017, while Greece's was still almost a quarter smaller at the end of 2019.**

The debt ratios followed output. Portugal's programme also raised its ratio at first, and it started to fall once the economy grew again. The bond market came back as well, and by 2019 Portugal borrowed for ten years at almost nothing.

Why did the same design give two outcomes? Portugal started with a much smaller debt than Greece, and its output fell a third as far, so the bottom half of its ratio, GDP, held up. That is my reading of two cases. The data shows two paths and does not prove what separated them. For a country in a programme of this kind I would watch the interest rate on its debt next to the growth of its economy in the currency of the debt, because the gap between the two decides whether a given surplus lowers the ratio. I would also watch unemployment, because it shows what the surplus costs. The finding would not hold for a country that can let its currency fall, where part of the adjustment comes through prices abroad instead of output at home.


[^ec]: [European Commission, report on Greek government deficit and debt statistics, January 2010](https://ec.europa.eu/eurostat/documents/4187653/6404656/COM_2010_report_greek/c8523cfa-d3c1-4954-8ea1-64bb11e59b3a){:target="_blank"}
[^imf13]: [IMF, Greece: Ex Post Evaluation of Exceptional Access under the 2010 Stand-By Arrangement, 2013](https://www.imf.org/external/pubs/ft/scr/2013/cr13156.pdf){:target="_blank"}
[^imf10]: [IMF, press release on the loan to Greece, 2 May 2010](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr10176){:target="_blank"}
[^imf11]: [IMF, press release on the loan to Portugal, May 2011](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr11190){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the yearly budget balance, spending, revenue, debt, GDP and current account of Greece, Portugal and Germany, 2000 to 2019, and the debt and GDP of Greece to 2025; the IMF's government finance statistics for the interest paid by the Greek government; and the OECD for the monthly 10-year yields and unemployment rates, the quarterly growth of real GDP and unit labour costs, 2003 to 2019. The amounts and conditions of the loans come from the press releases of the IMF and the reports listed under Sources.

**How the series is built:** the government figures are for general government (central and local government and social security together), as they stand after all revisions. Yields and unemployment rates are monthly averages. The debt dynamics take the interest paid in a year over the debt at the end of the year before as the average interest rate, and the budget balance plus interest as the primary balance.

**What I did to it:** I multiplied spending and revenue as shares of GDP by GDP in euros to get both in billions of euros, took the Greek yield minus the German yield as the gap, rebased real GDP to 2008 for the yearly series and to the first quarter of 2008 for the quarterly index I built from the growth rates, and averaged the four quarters of unit labour costs in each year with 2010 at 100. The debt of 2013 over the GDP of 2009 gives the ratio without the fall in GDP.

**Limits:** the split of the rise in the debt ratio into debt and GDP is arithmetic. It does not say what GDP would have been with smaller cuts or with a default in 2010. Greek government figures were revised several times and the series here is the last version, which no one had in 2010. Spending includes support for banks, which lifts 2013. Monthly yields hide the worst days.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Greece: Ex Post Evaluation of Exceptional Access under the 2010 Stand-By Arrangement](https://www.imf.org/external/pubs/ft/scr/2013/cr13156.pdf){:target="_blank"}" (IMF Country Report 13/156, 2013), the fund's review of its own programme. Olivier Blanchard and Daniel Leigh, "[Growth Forecast Errors and Fiscal Multipliers](https://www.imf.org/external/pubs/ft/wp/2013/wp1301.pdf){:target="_blank"}" (IMF Working Paper 13/1, 2013), which finds that countries with larger planned cuts grew less than forecast. Pierre-Olivier Gourinchas, Thomas Philippon and Dimitri Vayanos, "[The Analytics of the Greek Crisis](https://ideas.repec.org/h/nbr/nberch/13780.html){:target="_blank"}" (NBER Macroeconomics Annual 2016, volume 31), which compares the Greek fall in output with other crises and weighs its causes.

{% include ft-charts-script.html %}
