---
title: "India's Demonetisation: What Cancelling 86% of Cash Did"
seo_title: "India's 2016 Demonetisation: What It Did to Cash and Growth"
date: 2035-03-13 15:00:00 +0100
last_modified_at: 2035-03-13
permalink: /articles/india-demonetisation-2016
excerpt: "In November 2016 India cancelled 86% of its cash overnight. Cash held by the public fell by a fifth by March 2017, and by March 2020 it was as large against GDP as before."
description: "India's 2016 demonetisation: what cancelling 86% of the cash did to the money people held, to growth and to prices, and how fast the cash came back."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "On a Tuesday evening in November 2016, India's prime minister told the country that most of its banknotes could no longer be spent from midnight. For weeks after, the queue at the bank was part of daily life."
cover:
  image: /assets/images/articles/india-demonetisation-2016/cover.jpg
  alt: "A queue of men and women in saris, shirts and a white mundu waiting outside a bank's cash machine in Paravur, Kerala, in November 2016, with parked scooters in the foreground."
  credit: "People queueing at a cash machine in Paravur, Kerala, November 2016, Arunvrparavur, CC BY-SA 4.0 (cropped, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:People_gathered_at_SBI_ATM_in_Paravur_near_Kollam_city_in_Kerala_due_to_Indian_currency_demonetisation,_Nov_2016.jpg"
  position: "50% 35%"
  creator: "Arunvrparavur"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At eight in the evening of 8 November 2016, Prime Minister Narendra Modi went on national television and announced that the 500 and 1,000-rupee notes would stop being legal tender at midnight. Those two notes made up about 86% of the value of all the cash in India.[^rbi17] People could pay the old notes into a bank account until 30 December, but the cash machines stayed shut the next day to be refitted for the new notes, and banks could hand out only a little new money per person each week.[^rbi16] From 10 November, when the old notes could first be paid in, the queues started, and in many towns they lasted for weeks.

What does a country do when most of its cash is cancelled overnight? In India it stopped spending for a while and then put almost all the old notes into the bank. Cash held by the public fell by about a fifth over the year to March 2017 and growth slowed for a few quarters, but by March 2020 India held as much cash against the size of its economy as before. That matters because India paid for most things in cash, so the episode is about the closest thing to a test of what happens when the cash goes. I follow it in the Global Macro Database's money and GDP figures, the OECD's quarterly national accounts and India's monthly consumer prices, 2005 to 2025.

## A Fifth of the Cash Was Gone by March

The government and the Reserve Bank gave three reasons: to wipe out black money, wealth hidden from the tax authorities and held in cash, to remove counterfeit notes, and to stop fake notes paying for terrorism.[^rbi16] Withdrawals were capped, and the new notes reached the banks only slowly. Next to that, the new 2,000-rupee note was hard to use for small purchases, because few shops had the change for it. By the end of India's financial year, in March 2017, the cash in people's hands had still not recovered:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2010-01-01", end_date="2019-12-31")

# M0 of India: currency with the public, year 2016 = the fiscal year to March 2017
cash = economics.get_money_supply(countries=["India"], measure="M0")

# in trillions of rupees
cash = cash / 1_000_000
```
{% endcapture %}
{% include ft-chart.html id="dmn-cash" src="/assets/data/article-charts.json" label="Cash held by the public in India at the end of each fiscal year, 2010-11 to 2019-20" code=code_cash mcp="Using the Global Macro Database, what was the M0 money supply of India in each year from 2010 to 2019, and by how much did it change in 2016?" %}

**Cash held by the public fell to about 12.6 trillion rupees in March 2017, from 16 trillion a year before.**

The worst of it came earlier than this. The Reserve Bank of India had put about 5.5 trillion rupees of new notes into circulation by the end of December, against about 15.4 trillion in old notes that had been cancelled.[^rbi17][^rbi18] For a month or two India ran on about half of its usual cash, while shopkeepers, farmers and day labourers who had never needed a bank account had to queue to use one. By March 2018 the cash held by the public was already larger than it had been in March 2016.

## Almost Every Old Note Came Back

The idea behind the black money aim was that people who held untaxed cash would not dare to pay it into a bank, so part of the old notes would never come back. It hardly worked out that way. In its annual report for 2017-18 the Reserve Bank said that it had received back 99.3% of the value of the old notes.[^rbi18] Either there was far less black money in cash than the government expected, or its owners found ways to pay it in.

The deposits did leave a record, and the tax authorities could follow up on the ones that did not fit someone's income. Next to that, the shortage pushed many people to pay by phone or card for the first time. As a way to wipe out untaxed cash, however, it caught very little, and the cost of the shortage had been paid by then.

## Growth Slowed for a Year, Later Than the Queues

In the official figures, growth held up in the quarter of the queues and fell in the quarter after. Growth here is real GDP, output adjusted for inflation, on the same quarter a year before:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2014-01-01", end_date="2019-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["India"], year_over_year=True)
```
{% endcapture %}
{% include ft-chart.html id="dmn-growth" src="/assets/data/article-charts.json" label="Real GDP growth of India on the same quarter a year before, 2014 to 2019" code=code_growth mcp="What was the quarterly real GDP growth of India on the same quarter a year before from 2014 to 2019, and how much did it slow from the fourth quarter of 2016 to the first quarter of 2017?" %}

**Growth fell from almost 9% at the end of 2016 to about 6% in the first quarter of 2017, and stayed there for the rest of the year.**

The quarter of the queues itself, October to December 2016, hardly shows a fall. Part of the reason may be how India measures its informal economy, the small shops, farms and workshops that were hit hardest: much of it is estimated from data on the formal economy, which kept going with cheques and bank transfers. A study by Gabriel Chodorow-Reich, Gita Gopinath, Prachi Mishra and Abhinav Narayanan measured the effect another way, by comparing districts that had less new cash with districts that had more. It found that employment and output, the latter estimated from the lights visible at night from space, were at least 2 percentage points lower in that quarter because of the cash shortage, and that the effect faded within a few months.[^nber]

From the middle of 2017 the official figures carry a second change. On 1 July 2017 India replaced most of its taxes on goods and services with a single goods and services tax (GST), so the slow growth of the second half of that year can't be given to the cash shortage alone.

## Prices Rose More Slowly

Prices rose more slowly in the months after. Inflation is the rise in consumer prices on the same month a year before, and the Reserve Bank had just been given a target of 4% for it:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2018-12-31")

inflation = economics.get_inflation_rate(countries=["India"], period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="dmn-inflation" src="/assets/data/article-charts.json" label="Inflation over 12 months in India, monthly, 2015 to 2018" code=code_inflation mcp="What was the monthly inflation rate over 12 months of India from January 2015 to December 2018, and in which month was it lowest?" %}

**Inflation fell to 1.5% in June 2017, the lowest in these four years.**

Food is the likely place to look, since fruit, vegetables and grain are mostly sold for cash in India. But a good harvest after the monsoon of 2016 pushed food prices down too, so not all of the fall is the cash shortage. That is my reading of the timing. The data shows when prices slowed, not the reason. By the end of 2017 inflation was back at about 5%.

## Then and Now: The 2,000-Rupee Note Went Quietly

By March 2020 the cash was back to its old size against the economy. Cash held by the public as a share of GDP takes out the growth of output and of prices:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2005-01-01", end_date="2024-12-31")

# M0 over nominal GDP: the reciprocal of the velocity of money (year 2024 = the fiscal year to March 2025)
cash_to_gdp = economics.get_money_supply(countries=["India"], measure="M0", method="velocity", transform="reciprocal")
```
{% endcapture %}
{% include ft-chart.html id="dmn-cash-gdp" src="/assets/data/article-charts.json" label="Cash held by the public in India as a share of GDP, 2005-06 to 2019-20 and 2005-06 to 2024-25" code=code_then_now mcp="Using the Global Macro Database, what was the M0 money supply of India as a share of nominal GDP, the reciprocal of the velocity of money, in each year from 2005 to 2024?" %}

**Cash was about 12% of GDP in March 2016, 8.5% in March 2017 and back to 12% by March 2020.**

During the pandemic it rose further, as people held on to cash during the lockdown of 2020. In May 2023 the Reserve Bank withdrew the 2,000-rupee note, the one it had brought in to replace the old notes quickly in 2016. This time it did it slowly, and the note was only about a tenth of the notes in circulation.[^rbi2000] Cash against GDP eased a little that year. In March 2025 cash held by the public was 11.4% of a year's GDP, a little less than in March 2016, even with far more payments by phone than before.

The two show different ways to change a note. In 2023 the old note stayed legal tender and people had more than four months to pay it in or swap it, where in 2016 most of the cash stopped being money overnight. In my reading, what hurt in 2016 was the surprise and the weeks without enough cash. For a similar move elsewhere, I would watch how much new currency the central bank has ready against the notes it cancels, and how much of the economy still pays in cash.

[^rbi16]: [Reserve Bank of India, Withdrawal of Legal Tender Character of existing ₹500 and ₹1000 Bank Notes, press release, 8 November 2016](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=38520){:target="_blank"}
[^rbi17]: [Reserve Bank of India, Annual Report 2016-17, chapter VIII: Currency Management, 30 August 2017](https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1208){:target="_blank"}
[^rbi18]: [Reserve Bank of India, Annual Report 2017-18, 29 August 2018](https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1239){:target="_blank"}
[^nber]: [Gabriel Chodorow-Reich, Gita Gopinath, Prachi Mishra and Abhinav Narayanan, Cash and the Economy: Evidence from India's Demonetization, Harvard Kennedy School, 2018](https://www.hks.harvard.edu/centers/mrcbg/programs/growthpolicy/cash-and-economy-evidence-indias-demonetization){:target="_blank"}
[^rbi2000]: [Reserve Bank of India, ₹2000 Denomination Banknotes: Withdrawal from Circulation; Will continue as Legal Tender, 19 May 2023](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=55707){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for India's M0 money supply and nominal GDP, fiscal years 2005-06 to 2024-25; the OECD's quarterly national accounts for real GDP growth, 2014 to 2019; and India's national consumer price index, collected by the Bank for International Settlements, for monthly inflation, 2015 to 2018.

**How the series is built:** for India the database's M0 is the currency with the public, the notes and coins held outside the banks, at the end of each fiscal year, which runs from April to March: the database's year 2016 is the end of March 2017. GDP growth is real GDP on the same calendar quarter a year before. Inflation is the rise in the consumer price index over the previous 12 months.

**What I did to it:** I labelled the database's years as fiscal years (2016 as 2016-17) and showed cash in trillions of rupees. Cash as a share of GDP is the reciprocal of the velocity of money, nominal GDP over M0, so the cash at the end of March over the GDP of the fiscal year that ends then. The cash data ends with the fiscal year 2024-25, the last one to close before December 2025.

**Limits:** the yearly cash figures miss the low point of December 2016 and January 2017, so the fall they show is smaller than the shortage people lived through. Official GDP measures the informal economy partly from the formal one, so it may understate the hit of late 2016, and from July 2017 the new goods and services tax overlaps with the end of the cash shortage. How much of the slowdown and the low inflation to give to the cash shortage is my reading of the timing and of the sources cited, not something the data proves.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gabriel Chodorow-Reich, Gita Gopinath, Prachi Mishra and Abhinav Narayanan, "[Cash and the Economy: Evidence from India's Demonetization](https://www.hks.harvard.edu/centers/mrcbg/programs/growthpolicy/cash-and-economy-evidence-indias-demonetization){:target="_blank"}" (Quarterly Journal of Economics, 2020), on how districts with less new cash lost more output and jobs. The Reserve Bank of India's "[Annual Report 2016-17](https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1208){:target="_blank"}", whose chapter on currency management follows the withdrawal of the old notes and the supply of the new ones.

{% include ft-charts-script.html %}
