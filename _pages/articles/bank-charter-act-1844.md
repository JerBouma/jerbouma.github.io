---
title: "The Bank Charter Act of 1844: A Rule Suspended Three Times"
seo_title: "Bank Charter Act 1844: Peel's Act and Its Three Suspensions"
date: 2035-11-06 15:00:00 +0100
last_modified_at: 2035-11-06
permalink: /articles/bank-charter-act-1844
excerpt: "Peel's Act of 1844 capped the notes the Bank of England could print without gold. In 1847, 1857 and 1866 the government told the Bank it could break that cap, and twice the promise was enough."
description: "The Bank Charter Act of 1844 tied Bank of England notes to gold. Why it was suspended in 1847, 1857 and 1866, and how Bank Rate became the Bank's defence."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Robert Peel's government wanted a pound that could never again be printed into a crisis. The law it wrote stood until the First World War, apart from two autumns and a spring when ministers wrote to the Bank of England that it could ignore it."
cover:
  image: /assets/images/articles/bank-charter-act-1844/cover.jpg
  alt: "Painted portrait of Sir Robert Peel standing in a dark coat, white waistcoat and grey trousers, one hand on his hip and the other on a table covered with a red cloth, against a dark curtain."
  credit: "Sir Robert Peel, 2nd Bt, by Henry William Pickersgill, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Sir_Robert_Peel,_2nd_Bt_by_Henry_William_Pickersgill.jpg"
  position: "50% 25%"
  creator: "Henry William Pickersgill"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 October 1847, in the middle of a panic in the City of London, the Prime Minister and the Chancellor of the Exchequer sent a letter to the Governor of the Bank of England. If the Bank had to lend more than the law allowed, they wrote, the government would ask Parliament to cover it. The law in question was only three years old. Within days the panic was over, and the Bank never had to break the law at all.[^bu1847]

That law was the Bank Charter Act of 1844, Peel's Act, and the same letter was sent twice more, in 1857 and in 1866. A rule written to prevent crises had to be set aside in each of the three big ones that followed, because it capped the notes the Bank could print without gold, and in a panic notes were what everyone wanted. The cap also changed how the Bank behaved in quieter years: it began to move its interest rate, Bank Rate, far more often than it ever had, because it had no other way left to protect its gold. I follow it in the Bank of England's own list of changes in Bank Rate since 1694 and in its millennium dataset of British economic history, 1844 to 1870.

## Peel Capped the Notes and Left Credit Free

The Act came out of a long argument. Britain had gone through banking panics in 1825 and again in the late 1830s, and one group of economists and bankers, the Currency School led by the banker Lord Overstone, blamed them on paper money. In their view banks had printed too many notes in the good years and had to pull them back in the bad ones. If every note beyond a fixed amount had to be backed by gold, money would rise and fall with the gold in the country, as it would under a pure gold coinage, and the swings would stop. The Banking School, with the economist Thomas Tooke, answered that notes were only one way of paying: deposits, cheques and bills of exchange did the same job, and capping notes would not stop a boom built on those.

Robert Peel, the Prime Minister, sided with the Currency School. The Act of July 1844 split the Bank of England in two. An Issue Department could print £14 million of notes against government debt and not a pound more without gold to match it.[^act] A Banking Department did ordinary banking, lending and taking deposits, and had to hold the Bank's notes as its reserve like any other bank. No new bank was allowed to issue notes of its own. Money of the other kind, the deposits at banks, grew far faster than notes and coin in the years that followed:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="2025-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
money = millennium[["Monetary base", "Broad Money"]].loc["1844":"1870"]

# both series with 1844 at 100
money = money / money.loc["1844"] * 100
```
{% endcapture %}
{% include ft-chart.html id="bca-money" src="/assets/data/article-charts.json" label="Monetary base and broad money in the United Kingdom, yearly from 1844 to 1870, with 1844 at 100" code=code_money mcp="According to the Bank of England's millennium of macroeconomic data, what were the monetary base and broad money of the United Kingdom in each year from 1844 to 1870, both with 1844 at 100?" %}

**By 1870 broad money was about two and a half times its level of 1844, while notes and coin had grown by about three-quarters.**

That was the Banking School's point. The Act controlled the notes, and the money that ran Victorian trade was increasingly something else. The gold discoveries in California and Australia from the late 1840s let the note issue grow too, but credit grew faster. When credit went wrong, people wanted it turned into the one thing the Act limited.

## Bank Rate Became the Bank's Defence

Before 1844 the Bank's rate hardly ever moved. The usury laws capped interest at 5%, and the Bank kept its rate at exactly that level for more than a century, from 1719 to 1822. The laws were loosened for short-term bills in 1833, and even then the rate changed only eight times in the next ten years. In September 1844, two months after the Act, the new Banking Department cut its rate to 2.5%, the lowest it had ever been, to win business from other lenders:

{% capture code_changes %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="1870-12-31")

bank_rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = bank_rate["United Kingdom"].loc["1800-01-01":"1870-12-31"]

# a change is a day on which the rate differs from the day before
changes = rate[rate.diff() != 0].iloc[1:]
changes_per_year = changes.groupby(changes.index.year).size()
```
{% endcapture %}
{% include ft-chart.html id="bca-changes" src="/assets/data/article-charts.json" label="Number of changes in Bank Rate in each year from 1800 to 1870" code=code_changes mcp="On which days did the Bank of England change Bank Rate between 1 January 1800 and 31 December 1870, and how many changes were there in each year?" %}

**In 150 years before the Act the Bank changed its rate 16 times, and in the 26 years after it the Bank announced 170 new rates.**

The reason was the split itself. Before 1844 the Bank could meet a drain of gold by printing a little less and lending a little less, quietly, from one balance sheet. Under the Act the gold in the Issue Department belonged to the notes, and the Banking Department could only protect its reserve the way any bank could, by charging more for its loans. A higher rate slowed the lending that drained its notes, and it drew gold back from abroad. Every drain now showed up in the rate, and by the 1860s it moved more than once a month in a busy year.

## Three Panics, Three Letters

The three crises came about ten years apart and each began somewhere else. In 1847 it was the end of the [railway mania](/articles/railway-mania-1840s), with calls on railway shares coming due in a year when a failed harvest sent gold abroad to pay for grain. In 1857 it was a [panic that started in New York](/articles/panic-of-1857) and reached the merchants of Liverpool and Glasgow who had sold to America on credit. In 1866 it was the failure of [Overend, Gurney and Company](/articles/overend-gurney-crisis-1866), the largest discount house in London. Each time Bank Rate went to its highest level of the decade:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="2025-12-31")

bank_rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = bank_rate["United Kingdom"]

# the rate in force every seventh day from 7 September 1844 to 1870
weekly = rate.loc["1844-09-07":"1870-12-31"].iloc[::7]

# where it stands: the rate at the end of each year from 1844 to 2025
year_end = rate.loc["1844-01-01":"2025-12-31"].groupby(rate.loc["1844-01-01":"2025-12-31"].index.year).last()
```
{% endcapture %}
{% include ft-chart.html id="bca-rate" src="/assets/data/article-charts.json" label="Bank Rate each week from September 1844 to 1870, and at the end of each year from 1844 to 2025" code=code_rate mcp="What was Bank Rate of the Bank of England on each day from 7 September 1844 to 31 December 1870, what was its highest level in 1847, 1857 and 1866, and what was the UK policy rate at the end of each year from 1844 to 2025?" %}

**Bank Rate reached 8% in 1847 and 10% in both 1857 and 1866, and in each of those panics the Banking Department ran short of notes.**

The panics went the same way. Banks and merchants who could not sell their bills elsewhere brought them to the Bank, which paid out notes from the Banking Department's reserve. The reserve fell by the day, while millions in gold sat in the Issue Department next door, tied by law to notes already in circulation. Once people saw that the Bank itself might run out, they held on to every note they could get, and that made the shortage worse. Bagehot, the editor of The Economist, put it in one line: "Three times 'Peel's Act' has been suspended because the Banking Department was empty."[^bagehot]

Bank Rate stayed the Bank of England's main tool, and by 2025 it was set to keep inflation near a target of 2% rather than to protect a stock of gold. In December 2025 it was 3.75%, a level the Bank used often in the quiet years between the Victorian panics.

## A Promise to Break the Law Was Usually Enough

Each letter said the same thing: if the Bank lent beyond what the Act allowed, the government would ask Parliament for an act to cover it. In 1866 the Chancellor of the Exchequer told the Commons that the letter was "substantially the same as was addressed to those high officers in 1847 and 1857".[^hansard1866] What happened to Bank Rate in the weeks after each letter shows how differently the three panics ended:

{% capture code_letters %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="1870-12-31")

bank_rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = bank_rate["United Kingdom"]

letters = {"1847": "1847-10-25", "1857": "1857-11-12", "1866": "1866-05-11"}
around = {}
for year, letter in letters.items():
    day = pd.Timestamp(letter)
    window = rate.loc[day - pd.Timedelta(days=60):day + pd.Timedelta(days=120)]
    window.index = (window.index.to_timestamp() - day).days
    around[year] = window
around = pd.DataFrame(around)
```
{% endcapture %}
{% include ft-chart.html id="bca-letters" src="/assets/data/article-charts.json" label="Bank Rate from 60 days before to 120 days after the letters of 25 October 1847, 12 November 1857 and 11 May 1866" code=code_letters mcp="What was Bank Rate of the Bank of England on each day from 60 days before to 120 days after 25 October 1847, 12 November 1857 and 11 May 1866?" %}

**Only once, in 1857, did the Bank actually print more than the Act allowed, and the notes that reached the public stayed under £1 million.**

In 1847 the letter alone ended the panic. Once bankers knew the Bank could not run out of notes, they stopped hoarding them, and the rate was back at 5% within two months. In 1857 the run went on, and the Bank moved £2 million of new notes into its Banking Department. In December the Chancellor asked the Commons for a bill to cover the breach and said that at most £928,000 of those notes had ever reached the public.[^hansard1857] Here too the rate was back at 5% within two months.

In 1866 the letter calmed London, but the rate stayed at 10% for three months. My reading is that the fall of a firm as large as Overend Gurney had made foreign lenders wary of London itself, and the Bank needed a high rate for longer to hold on to its gold; the data shows how long the rate stayed up, not why. From all three Bagehot drew the lesson that the Bank should lend freely in a panic, at a high rate and against good security, so that the public would never doubt that notes were there. In the Victorian years the Act itself was never changed to allow that, and the government's promise to cover a breach took its place each time.

## Then and Now: In 1914 the Treasury Printed Its Own Notes

The fourth emergency came at the end of July 1914, when the coming war in Europe set off a scramble for cash and gold in London. Bank Rate went from 3% to 10% in three days. This time the government did more than write a letter: it extended the August bank holiday, declared a moratorium on debts and printed £1 and 10-shilling notes of the Treasury's own, outside the Act, to supplement the Bank's notes.[^bu1914] The rate came down far faster than in 1866:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1694-01-01", end_date="1914-12-31")

bank_rate = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")
rate = bank_rate["United Kingdom"]

# the days on which Bank Rate reached 10%
ten_percent = {"1866": "1866-05-12", "1914": "1914-08-01"}
around = {}
for year, first_day in ten_percent.items():
    day = pd.Timestamp(first_day)
    window = rate.loc[day - pd.Timedelta(days=30):day + pd.Timedelta(days=120)]
    window.index = (window.index.to_timestamp() - day).days
    around[year] = window
around = pd.DataFrame(around)
```
{% endcapture %}
{% include ft-chart.html id="bca-1914" src="/assets/data/article-charts.json" label="Bank Rate from 30 days before to 120 days after the day it reached 10%, 12 May 1866 and 1 August 1914" code=code_then_now mcp="What was Bank Rate of the Bank of England on each day from 30 days before to 120 days after 12 May 1866 and 1 August 1914?" %}

**In 1914 Bank Rate was back at 5% a week after it reached 10%, against three months at 10% in 1866.**

My reading is that the difference was where the notes came from. In 1866 the Bank had to keep its rate high to hold on to gold, because the notes it could print were still tied to it. In 1914 the Treasury notes were not, and by the end of the war the pound was a paper currency in all but name. It went back to gold in 1925 ([Churchill's return to gold](/articles/churchill-gold-standard-1925)) and left it again in 1931. For a panic of this kind, the series I would watch is the central bank's own rate: how high it has to go and how long it stays there. In 1847 and 1857 it was back at 5% within two months, and in 1914 within a week, once people trusted that the notes were there. In 1866 it stayed at 10% for three months.

[^bu1847]: [Bank Underground, The ghost of crises past, present and future: the Bank Charter Act goes on trial in 1847, 19 December 2016](https://bankunderground.co.uk/2016/12/19/the-ghost-of-crises-past-present-and-future-the-bank-charter-act-goes-on-trial-in-1847/){:target="_blank"}
[^act]: [Bank Charter Act 1844, section II, legislation.gov.uk](https://www.legislation.gov.uk/ukpga/Vict/7-8/32/section/II/enacted){:target="_blank"}
[^bagehot]: [Walter Bagehot, Lombard Street: A Description of the Money Market (1873), chapter II](https://www.gutenberg.org/ebooks/4359){:target="_blank"}
[^hansard1866]: [Hansard, House of Commons, Suspension of the Bank Charter Act, 11 May 1866](https://api.parliament.uk/historic-hansard/commons/1866/may/11/suspension-of-the-bank-charter-act){:target="_blank"}
[^hansard1857]: [Hansard, House of Commons, Bank Issues Indemnity Bill, 4 December 1857](https://api.parliament.uk/historic-hansard/commons/1857/dec/04/bank-issues-indemnity-bill){:target="_blank"}
[^bu1914]: [Mike Anson, David Bholat, Mark Billings, Miao Kang and Ryland Thomas, The Great War and the Bank of England as market maker of last resort, Bank Underground, 30 April 2019](https://bankunderground.co.uk/2019/04/30/the-great-war-and-the-bank-of-england-as-market-maker-of-last-resort/){:target="_blank"}

### Data and method

**Source:** the dates and levels of every change in Bank Rate come from the Bank of England's [Official Bank Rate history from 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx){:target="_blank"}. The monetary base, broad money and Bank Rate at the end of each year up to 2016 are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1). From 2017 Bank Rate at the end of each year is the December policy rate of the Bank for International Settlements.

**How the series is built:** a change is a new rate announced by the Bank. Before September 1844 the Bank's list gives only the month of each change, so the count per year is exact but the day is not. The monetary base is the notes and coin held by the public and the banks; broad money adds bank deposits. Both are yearly estimates, and broad money starts in 1844.

**What I did to it:** I turned the list of changes into the rate in force on each day and took every seventh day from 7 September 1844 for the weekly tab. For the letters and for 1914 I lined up the daily rate by days from the date of each letter (25 October 1847, 12 November 1857, 11 May 1866) and from the day the rate reached 10% (12 May 1866, 1 August 1914). The money series are rebased to 1844 = 100. For the long tab I joined the millennium series up to 2016 to the BIS rate from 2017; from 1946 to 2016, where both have it, they are the same.

**Limits:** none of these series measures the Bank's gold or the notes in its Banking Department, so the link from the drain of the reserve to the rate comes from Bagehot, Hansard and the Bank's own historians, not from the data. The money series are yearly and miss the weeks of each panic. The count of changes includes one announcement in November 1856 that repeated the rate already in force.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Bank of England's millennium dataset and the policy rates of central banks directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Walter Bagehot, "[Lombard Street: A Description of the Money Market](https://www.gutenberg.org/ebooks/4359){:target="_blank"}" (1873), the book that drew the lesson of the three suspensions. The Bank Underground series on past crises, starting with "[the Bank Charter Act goes on trial in 1847](https://bankunderground.co.uk/2016/12/19/the-ghost-of-crises-past-present-and-future-the-bank-charter-act-goes-on-trial-in-1847/){:target="_blank"}" (2016), which uses the Bank's own archive.

{% include ft-charts-script.html %}
