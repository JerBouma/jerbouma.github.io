---
title: "The Greek Debt Crisis Explained: A €110 Billion Loan in 2010"
seo_title: "The Greek Debt Crisis Explained: The 2010 Bailout in Numbers"
date: 2029-09-11 15:00:00 +0200
last_modified_at: 2029-09-11
permalink: /articles/greek-debt-crisis-2010
excerpt: "On 2 May 2010 the euro area and the IMF agreed to lend Greece €110 billion. Spending was cut 29.4%, output fell 27.0%, and the debt went from 147.9% of GDP in 2010 to 180.4% in 2013."
description: "The Greek debt crisis explained: a deficit of 15.4% of GDP, a €110 billion loan on 2 May 2010, output down 27.0% and debt up to 180.4% of GDP by 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A debt ratio has two halves, the debt and the economy that carries it. Greece's lenders asked for cuts that worked on the first half, and it was the second half that moved most."
key_points:
  - "On 2 May 2010 the euro area and the IMF agreed to lend Greece €110 billion, after the deficit of 2009 came out at 15.4% of GDP where 3.7% had been forecast and the yield gap to Germany reached 4.77 percentage points."
  - "Government spending fell 29.4% between 2009 and 2014 and real GDP 27.0% between 2008 and 2013. Unemployment reached 28.3% in July 2013."
  - "The debt rose from 128.5% of GDP in 2009 to 180.4% in 2013 while the debt in euros grew 6.7%, because GDP in euros fell 24.0%."
cover:
  image: /assets/images/articles/greek-debt-crisis-2010/cover.jpg
  alt: "The pale stone front of the Bank of Greece in Athens, five storeys high, with the flags of the European Union and Greece above a marble entrance with columns."
  credit: "Main building of the Bank of Greece, Athens, 27 April 2008, by Dimboukas, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Main_building_of_the_bank_of_Greece_2008.jpg"
  position: "50% 45%"
  creator: "Dimboukas"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 2 May 2010 the countries of the euro area and the International Monetary Fund agreed to lend Greece €110 billion over three years, €80 billion from the euro countries and €30 billion from the fund. Greece produced €223.6 billion in that year, so the loan was about half of its GDP.

Why did a member of the euro need it, and did it work? The deficit of 2009 turned out to be 15.4% of GDP where 3.7% had been forecast, investors stopped lending, and the loan took their place. It did not bring the debt down. The cuts that came with the loan went together with a fall in output of 27.0%, and the debt rose from 147.9% of GDP in 2010 to 180.4% in 2013. A debt ratio is debt divided by GDP, and a plan that lowers the deficit can raise the ratio when GDP falls faster. I follow Greece from 2000 to 2018 with the yearly government accounts of the Global Macro Database and the monthly yields and unemployment rates of the OECD.

## The Deficit of 2009 Was 15.4% of GDP, Where 3.7% Was Forecast

The budget figure for 2009 was wrong by 11.7% of GDP. The budget balance is what the government collects minus what it spends, as a share of GDP, and the euro's rules set a ceiling of 3% for the deficit. The budget balance of Greece, Portugal and Germany from 2000 to 2010, with what Greece as a whole borrowed abroad in the second tab:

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

**The deficit of 2009 was 15.4% of GDP, and until October of that year the government's forecast had been 3.7%.** A new government took office that month, and on 21 October it sent Eurostat a figure of 12.5%. The European Commission's [report on Greek government deficit and debt statistics](https://ec.europa.eu/eurostat/documents/4187653/6404656/COM_2010_report_greek/c8523cfa-d3c1-4954-8ea1-64bb11e59b3a){:target="_blank"} of January 2010 describes how the earlier figures had been made. Eurostat's own count on [22 April 2010](https://ec.europa.eu/eurostat/documents/2995521/5046142/2-22042010-BP-EN.PDF){:target="_blank"} came to 13.6%, with a reservation about the quality of the data, and later revisions brought it to 15.4%.

The chart shows that 2009 was the end of a long run. With every revision counted, the deficit was above the 3% ceiling in each year from 2000 to 2008 and averaged 6.5% from 2000 to 2007, which were years of fast growth. The second tab adds what made it dangerous. In 2008 the country as a whole spent 14.8% of GDP more abroad than it earned there, so the money that financed the deficit came from foreign lenders, and they could stop.

## The Yield Gap to Germany Reached 4.77 Points in April 2010

They stopped in the spring of 2010. The yield on a 10-year government bond is what an investor earns by buying it at the price of the day, and the gap to the German yield is the extra return asked for lending to Greece instead of Germany in the same currency. The two yields from January 2008 to February 2012, with the gap in the second tab:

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

**In April 2010 Greece's 10-year yield averaged 7.83% and Germany's 3.06%, a gap of 4.77 percentage points.** From 2003 to 2007 the gap had averaged 0.25 points.

For five years investors had treated a loan to Athens as nearly the same thing as a loan to Berlin, and in January 2010 the gap was already 2.76 points. At close to 8%, on a debt larger than GDP, borrowing new money to repay old bonds no longer added up.

The [agreement of 2 May 2010](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr10176){:target="_blank"} replaced the bond market with official loans for three years. It did not bring the market back. The gap was 9.10 points in December 2010 and 27.39 points in February 2012, the month before private holders exchanged their bonds for new ones worth less. The price of Greek bonds after the rescue therefore says that investors expected losses in spite of the loan. The IMF wrote in its [own evaluation](https://www.imf.org/external/pubs/ft/scr/2013/cr13156.pdf){:target="_blank"} of 2013 that "market confidence was not restored".

## Spending Was Cut 29.4% and Output Fell 27.0%

The loan came with a programme. Greece promised spending cuts and tax increases worth 11% of GDP, which were to bring the deficit below 3% by 2014, and the first measures lowered the pay of civil servants and pensions. Government spending and revenue in euros from 2005 to 2018, with both as a share of GDP, the balance before interest and real GDP in the other tabs:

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

**The government spent €128.4 billion in 2009 and €90.7 billion in 2014, which is 29.4% less, and real GDP fell 27.0% between 2008 and 2013.**

The balance before interest went from a deficit of 10.3% of GDP in 2009 to a surplus of 0.2% in 2014, so the government did what it had signed for.

Measured against GDP the cuts are hard to find. Spending was 54.8% of GDP in 2009 and 51.5% in 2014, because the economy shrank nearly as fast as the budget. Taxes went up, and revenue rose from 39.4% of GDP to 47.7%, while in euros it fell 9.0%.

The programme had not expected this. The IMF's evaluation notes that real GDP in 2012 was 17% below 2009, where the programme had projected a fall of 5.5%, and that it had assumed each euro of cuts would cost half a euro of output. A caution is due here. Foreign credit to Greek banks and companies stopped in the same years and depositors withdrew their money, so the cuts are not the only cause of the fall. The data shows the two moving together and cannot split them.

## Debt Rose to 180.4% of GDP While the Debt in Euros Grew 6.7%

The purpose of all this was a lower debt ratio. The ratio divides the debt at the end of a year by the GDP of that year, so it can be taken apart into its two halves. Debt as a share of GDP from 2000 to 2018, with debt and GDP in euros in the second tab and the interest rate on the debt next to the growth of GDP in the third:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2019-12-31")


def yearly(frame):
    frame.index = frame.index.astype(str)
    return frame["Greece"]


debt_ratio = yearly(economics.get_government_debt_to_gdp_ratio(countries=["Greece"])).loc["2000":"2018"]

# both halves of the ratio in billions of euros
debt = yearly(economics.get_government_debt(countries=["Greece"])).loc["2000":"2018"] / 1000
gdp = yearly(economics.get_gross_domestic_product(countries=["Greece"])).loc["2000":"2018"] / 1000

debt_2009_to_2013 = debt.loc["2013"] / debt.loc["2009"] - 1
gdp_2009_to_2013 = gdp.loc["2013"] / gdp.loc["2009"] - 1

# the debt of 2013 over the GDP of 2009: the ratio had GDP not fallen
ratio_with_gdp_of_2009 = debt.loc["2013"] / gdp.loc["2009"]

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
{% include ft-chart.html id="hel-debt" src="/assets/data/article-charts.json" label="Government debt of Greece as a share of GDP, debt and GDP in billions of euros, and the average interest rate on the debt next to the growth of GDP, 2000 to 2018" code=code_debt mcp="What were the government debt to GDP ratio, the government debt and the gross domestic product of Greece in each year from 2000 to 2018, and the effective interest rate and nominal GDP growth from its government debt dynamics, with their averages over 2001 to 2007 and over 2010 to 2013?" %}

**Between 2009 and 2013 the debt in euros grew 6.7%, GDP in euros fell 24.0%, and the ratio went from 128.5% to 180.4%.** This decomposition carries the article. The debt itself was held down by the exchange of March 2012, which took €51 billion off it in that year.

Had GDP stayed at the €234.3 billion of 2009, the debt of 2013 would have been 137.1% of it. Of the 51.9 percentage points by which the ratio rose, 8.6 came from more debt and the rest from a smaller economy.

The third tab shows the arithmetic year by year. A debt ratio is stable without any surplus when the economy grows as fast as the interest rate on the debt. From 2001 to 2007 Greece paid 5.2% on its debt on average and its GDP in euros grew 7.6% a year, which is how a country with deficits of 6.5% kept its ratio near 105%.

From 2010 to 2013 the average rate was 3.6% and GDP shrank 6.6% a year. Holding the ratio with that gap would have taken a primary surplus of more than 10% of GDP in each of those years.

## Unemployment Reached 28.3% in July 2013

The fall in output shows up most clearly in jobs. The unemployment rate is the share of people who want work and have none. The monthly rate of Greece and Germany from January 2008 to December 2018, with Greek labour costs and the current account in the other tabs:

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

**Unemployment was 7.3% in May 2008, 12.3% in the month before the loan and 28.3% in July 2013.** It stayed at 25% or more for 36 months in a row, from June 2012 to May 2015.

Germany's rate was 4.9% in July 2013. The two countries shared a currency and a central bank, and their unemployment rates were 23.4 percentage points apart. In December 2018 the Greek rate was 19.0%.

Inside the euro Greece could not make its goods cheaper by letting a currency fall, as [Mexico's peso did in 1994](/articles/tequila-crisis-1994). The IMF's evaluation put the gap in competitiveness at 20% to 30% and expected wages to close it. The second tab shows how far that went: labour costs per unit of output rose until 2012 and were 13.3% lower in 2018. The third tab shows the part that did adjust. The current account deficit went from 14.8% of GDP in 2008 to 1.1% in 2014. My reading is that this came more from a country that could afford fewer imports than from one that sold more abroad, and the balance alone cannot show which.

## Then and Now: Portugal's Output Fell 9.4% and Was Back by 2017

A year later the same lenders applied the same design to Portugal, and it went differently. In May 2011 Portugal agreed a programme of €78 billion over three years, of which [the IMF lent €26 billion](https://www.imf.org/en/News/Articles/2015/09/14/01/49/pr11190){:target="_blank"}, with the deficit to be under 3% of GDP by 2013. Real GDP of Portugal and Greece from the first quarter of 2008 to the fourth quarter of 2019, with the debt ratio and Portugal's yield in the other tabs:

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

**Portugal's real GDP was 9.4% below the first quarter of 2008 at its lowest, in the fourth quarter of 2012, and back above that level in the fourth quarter of 2017.** Greece's lowest quarter was the third of 2015, 28.3% down, and at the end of 2019 it was 23.0% below where it started.

The debt ratios followed output. Portugal's rose from 99.9% of GDP in 2010 to 132.5% in 2014, so its programme also raised the ratio at first, and it then fell to 116.1% in 2019 once the economy grew again. Greece's ratio was 183.2% in 2019.

The bond market came back for Portugal as well. Its 10-year yield averaged 13.85% in January 2012 and 0.41% in December 2019.

Why did the same design give two outcomes? Portugal started with a debt of 99.9% of GDP where Greece had 147.9%, and its output fell a third as far, so the denominator held. That is my reading of two cases. The data shows two paths and does not prove what separated them. For a country in a programme of this kind I would watch the average interest rate on the debt next to the growth of GDP in the currency of the debt, because the gap between the two decides whether a given surplus lowers the ratio, and unemployment, because it shows what the surplus costs. The finding would not hold for a country that can let its currency fall, where part of the adjustment comes through prices abroad instead of output at home.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the yearly budget balance, spending, revenue, debt, GDP and current account of Greece, Portugal and Germany, 2000 to 2019; the IMF's government finance statistics for the interest paid by the Greek government; and the OECD for the monthly 10-year yields and unemployment rates, the quarterly growth of real GDP and unit labour costs, 2003 to 2019. The amounts and conditions of the loans come from the press releases of the IMF and the reports linked in the text.

**How the series is built:** the government figures are for general government (central and local government and social security together), as they stand after all revisions. Yields and unemployment rates are monthly averages. The debt dynamics take the interest paid in a year over the debt at the end of the year before as the average interest rate, and the budget balance plus interest as the primary balance.

**What I did to it:** I multiplied spending and revenue as shares of GDP by GDP in euros to get both in billions of euros, took the Greek yield minus the German yield as the gap, rebased real GDP to 2008 for the yearly series and to the first quarter of 2008 for the quarterly index I built from the growth rates, and averaged the four quarters of unit labour costs in each year with 2010 at 100. The debt of 2013 over the GDP of 2009 gives the ratio without the fall in GDP.

**Limits:** the split of the rise in the debt ratio into debt and GDP is arithmetic. It does not say what GDP would have been with smaller cuts or with a default in 2010. Greek government figures were revised several times and the series here is the last version, which no one had in 2010. Spending includes support for banks, which lifts 2013. Monthly yields hide the worst days.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Greece: Ex Post Evaluation of Exceptional Access under the 2010 Stand-By Arrangement](https://www.imf.org/external/pubs/ft/scr/2013/cr13156.pdf){:target="_blank"}" (IMF Country Report 13/156, 2013), the fund's review of its own programme. Olivier Blanchard and Daniel Leigh, "[Growth Forecast Errors and Fiscal Multipliers](https://www.imf.org/external/pubs/ft/wp/2013/wp1301.pdf){:target="_blank"}" (IMF Working Paper 13/1, 2013), which finds that countries with larger planned cuts grew less than forecast. Pierre-Olivier Gourinchas, Thomas Philippon and Dimitri Vayanos, "[The Analytics of the Greek Crisis](https://ideas.repec.org/h/nbr/nberch/13780.html){:target="_blank"}" (NBER Macroeconomics Annual 2016, volume 31), which compares the Greek fall in output with other crises and weighs its causes.

{% include ft-charts-script.html %}
