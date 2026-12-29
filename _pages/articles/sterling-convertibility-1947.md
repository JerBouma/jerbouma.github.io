---
title: "Sterling Convertibility in 1947: The Pound's Five Free Weeks"
seo_title: "1947 Sterling Convertibility Crisis: Why It Lasted Five Weeks"
date: 2036-07-15 15:00:00 +0200
last_modified_at: 2036-07-15
permalink: /articles/sterling-convertibility-1947
excerpt: "In July 1947 Britain let foreigners swap the pounds they earned for dollars, as the American loan required. Five weeks later it stopped: in five days of August alone about $176 million had gone."
description: "The 1947 sterling convertibility crisis explained: why Britain made the pound convertible on 15 July 1947, how the American loan drained away and why it was suspended."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain ended the Second World War with half its export trade gone and a loan from Washington that came with one condition. In the summer of 1947 that condition came due, and the money ran out within weeks."
cover:
  image: /assets/images/articles/sterling-convertibility-1947/cover.jpg
  alt: "Clement Attlee in a dark coat and hat walks across an airfield at night with a woman in a fur coat and a group of men in overcoats, past the tail of a large propeller aircraft, during a visit to the Netherlands in November 1947."
  credit: "Attlee in ons land, 3 November 1947, Bram Wisman / Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Attlee_in_ons_land,_Bestanddeelnr_902-4360.jpg"
  position: "50% 45%"
  creator: "Bram Wisman / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On the evening of 20 August 1947 Hugh Dalton, the Chancellor of the Exchequer, went on the BBC to say that the pound could no longer be exchanged freely for dollars. Parliament had gone home for the summer a week earlier, and the Treasury order took effect the next morning.[^suspend] The freedom he ended was only five weeks old. Since 15 July, anyone abroad who earned pounds in trade with Britain could turn them into dollars at $4.03 each, a promise Britain had made to get its loan from the United States.

Why did the convertible pound last only five weeks? Because far more pounds were held abroad than Britain had dollars to pay for them, and once the door was open, holders all over the world went through it at the same time. The exchange rate stayed at $4.03 the whole time while the dollars behind it drained away, and with too few reserves the only way to defend a fixed rate was to close the door again. I follow it in the Bank of England's millennium dataset of British economic history and the long-run exchange rates of the Global Macro Database, 1935 to 1955.

## The War Left Britain Selling Half of What It Used To

Britain paid for the Second World War by selling what it owned abroad, by borrowing from the countries of its empire and, from 1941, with American goods under Lend-Lease, which it did not have to pay for. Factories that had made textiles and machines for export made aircraft and shells instead. On 21 August 1945, a week after Japan's surrender was announced, President Truman ordered Lend-Lease to stop.[^lendlease] Britain still had to import food, fuel and raw materials, and it had very little to sell in return:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2016-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
trade = millennium[["Export volumes", "Import volumes"]].loc["1935":"1955"].astype(float)

# both series with 1938, the last full year before the war, at 100
trade = trade / trade.loc["1938"] * 100
```
{% endcapture %}
{% include ft-chart.html id="cv47-trade" src="/assets/data/article-charts.json" label="Export and import volumes of the United Kingdom, yearly from 1935 to 1955, with 1938 at 100" code=code_trade mcp="According to the Bank of England's millennium of macroeconomic data, what were the export volumes and import volumes of the United Kingdom in each year from 1935 to 1955, both with 1938 at 100?" %}

**In 1945 Britain exported little more than half of what it had sold abroad in 1938.**

The new Labour government of Clement Attlee answered with an export drive. Cars, cloth and machinery went abroad while the same goods stayed rationed at home, and by 1946 exports were almost back at their pre-war level. That was still not enough. Imports cost more than before the war, and the income Britain used to earn on its foreign investments was largely gone with the investments themselves. The gap had to be paid in dollars, because the United States was the one country that could deliver most of what Britain needed.

## The Price of the American Loan Was a Convertible Pound

In the autumn of 1945 John Maynard Keynes led the British team to Washington to ask for help. He had hoped for a gift and came back with a loan. The United States lent $3.75 billion at 2% interest, next to $650 million to settle what remained of Lend-Lease, and Canada added another $1.25 billion a few months later.[^dalton1945] The agreement was signed on 6 December 1945 and took effect on 15 July 1946. The clause that mattered most said that a year after that date, pounds that foreigners earned in current trade with Britain had to be freely convertible into dollars.

Washington wanted that clause because it wanted the world to trade in open markets after the war, and the sterling area, the countries that kept their reserves in pounds and traded through London, was the largest block of closed trade in its way. The government of the day owed more than ever:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2016-12-31")

debt = economics.get_millennium_of_macroeconomic_data(series="UK Public sector debt (as a % of nominal GDP: measure 1)")
debt = debt.loc["1900":"1960"]
```
{% endcapture %}
{% include ft-chart.html id="cv47-debt" src="/assets/data/article-charts.json" label="Public sector debt of the United Kingdom as a share of GDP, yearly from 1900 to 1960" code=code_debt mcp="According to the Bank of England's millennium of macroeconomic data, what was UK public sector debt as a percentage of nominal GDP in each year from 1900 to 1960?" %}

**In 1946 public debt was about two and a half times the size of the British economy, the highest in the dataset.**

Most of that debt was owed in pounds to British savers and banks, and it was never at risk of being turned into dollars. The danger was in a smaller part of it, the sterling balances. These were the pounds that India, Egypt, Argentina and many other countries had built up in London by supplying Britain during the war. Their owners could not spend them freely, and they wanted to. Convertibility applied to new earnings, not to these old balances, but in practice pounds found ways from one account into another, and every pound that reached an account that could be converted was a claim on Britain's dollars.

## Five Weeks Took Most of the Loan

The year 1947 went badly before convertibility even began. In February a hard winter froze coal at the pits, power stations ran short and factories had to stop, so the export drive lost weeks of output.[^fuel] American prices rose sharply after wartime price controls ended, which meant each dollar of the loan bought less than planned. Britain drew on the loan far faster than expected, and in the year as a whole it spent more abroad than it earned:

{% capture code_current %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2016-12-31")

current_account = economics.get_millennium_of_macroeconomic_data(series="Current account (as a % of nominal GDP)")
current_account = current_account.loc["1938":"1955"]
```
{% endcapture %}
{% include ft-chart.html id="cv47-current" src="/assets/data/article-charts.json" label="Current account of the United Kingdom as a share of GDP, yearly from 1938 to 1955" code=code_current mcp="According to the Bank of England's millennium of macroeconomic data, what was the current account of the United Kingdom as a percentage of nominal GDP in each year from 1938 to 1955?" %}

**In five days of August 1947 Britain lost about $176 million of its dollars.**

A deficit of about 3% of GDP for the year was a problem, but not one that empties a country's reserves in weeks. That happened because holders of pounds all over the world acted at the same time. On 15 July fourteen countries had their pounds made freely usable for current payments.[^correspondence] Central banks and traders who held pounds swapped them for dollars while they still could. In the five days from 10 to 15 August the American ambassador in London reported a drain of $175.9 million, part of it on current account and a large part on capital account.[^drain] At that pace the rest of the loan would have been gone within weeks, and Dalton shut the door.

The yearly series hides all of this. A deficit of about 3% of GDP for the whole year looks nothing like a crisis, because the drain was a run on the pound's reserves and not a collapse in trade. The weekly figures that showed it were secret at the time and live in the government's papers, not in the economic statistics.

## The Rate Held for Two More Years

Through all five weeks the pound stayed at $4.03, and it stayed there after the suspension, with the controls back on. For two years Britain rationed dollars instead of letting the price of the pound fall. Marshall Plan aid from 1948 helped (see [the Marshall Plan](/articles/marshall-plan)), but when the American economy slowed in 1949 and the dollar drain started again, the government gave in:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1941-01-01", end_date="2025-12-31")

# the yearly rates are quoted in pounds per dollar: the inverse is dollars per pound
pound = economics.get_exchange_rates(countries="United Kingdom", period="yearly", transform="reciprocal")
pound_war_to_1960 = pound.loc["1941":"1960"]
pound_to_2025 = pound.loc["1941":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="cv47-pound" src="/assets/data/article-charts.json" label="US dollars per pound, yearly average from 1941 to 1960 and from 1941 to 2025" code=code_pound mcp="According to the Global Macro Database, how many US dollars did one British pound buy on average in each year from 1941 to 2025?" %}

**On Sunday 18 September 1949 Stafford Cripps, Dalton's successor, cut the pound from $4.03 to $2.80, about 30% in one step.**

The devaluation bought Britain room, and exports grew quickly in the years after it. Convertibility itself waited much longer. It came back for the pound and the main European currencies only at the end of 1958, and the historian Catherine Schenk writes that the failed attempt of 1947 "postponed global multilateralism for a further eleven years".[^schenk] The $2.80 rate held until the [devaluation of 1967](/articles/pound-devaluation-1967), after defending it through crises such as [Suez in 1956](/articles/suez-crisis-sterling-1956), and in 1972 the pound was let float ([the pound against the dollar since 1791](/articles/pound-to-dollar-exchange-rate-history)). In 2025 a pound bought about $1.32 on average, about a third of what it was worth in the summer of 1947.

## Then and Now: Iceland Lifted Its Controls and the Krona Moved Instead

Britain opened its currency at a fixed rate, so all the pressure came out of its reserves. Iceland showed the other way out of capital controls in 2017. It had locked its currency in late 2008, after its three large banks failed and foreign investors were stuck with billions of kronur they wanted to take out. It spent eight years settling those claims before it let the controls go, and on 14 March 2017 Icelanders, firms and pension funds could move money abroad freely again.[^iceland] The krona was left to float, so any rush for the exit would show up in its price:

{% capture code_iceland %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2016-01-01", end_date="2017-12-31")

# the BIS quotes both currencies per US dollar
rates = economics.get_exchange_rates(countries=["Iceland", "Euro Area"], period="daily")
rates = rates.dropna().astype(float)

# kronur per dollar divided by euros per dollar is kronur per euro
krona_per_euro = rates["Iceland"] / rates["Euro Area"]
```
{% endcapture %}
{% include ft-chart.html id="cv47-iceland" src="/assets/data/article-charts.json" label="Icelandic kronur per euro, daily from 4 January 2016 to 29 December 2017" code=code_iceland mcp="According to the Bank for International Settlements, how many Icelandic kronur and how many euros did one US dollar buy on each trading day from January 2016 to December 2017, and what was the krona per euro on 10 and 14 March 2017?" %}

**A euro cost about 115 kronur on the Friday before the controls went and about 119 two working days later, a fall of the krona of almost 4%.**

There was no run and no suspension. The krona swung during the rest of the year and ended 2017 about 9% weaker against the euro than on the eve of the lifting, which is the price doing the work that the reserves had to do in 1947. That is my reading; the chart shows the price, not who sold. For a country that wants to open its currency, the series I would watch are the reserves of the central bank against the money foreigners can take out at short notice, and what the exchange rate is allowed to do. In 1947 Britain had too few dollars for the pounds held abroad and a rate that was not allowed to move.

[^suspend]: [Foreign Relations of the United States, 1947, volume III, document 41: telegram from London of 20 August 1947](https://history.state.gov/historicaldocuments/frus1947v03/d41){:target="_blank"}
[^lendlease]: [Foreign Relations of the United States, 1945, volume VI, document 55: White House press release of 21 August 1945](https://history.state.gov/historicaldocuments/frus1945v06/d55){:target="_blank"}
[^dalton1945]: [Hansard, House of Commons, Anglo-American Financial and Economic Discussions, 12 December 1945](https://api.parliament.uk/historic-hansard/commons/1945/dec/12/anglo-american-financial-and-economic){:target="_blank"}; [Hansard, House of Lords, Financial Agreement with Canada, 7 March 1946](https://api.parliament.uk/historic-hansard/lords/1946/mar/07/financial-agreement-with-canada){:target="_blank"}
[^fuel]: [Hansard, House of Commons, Fuel and Power Cuts, 13 February 1947](https://api.parliament.uk/historic-hansard/commons/1947/feb/13/fuel-and-power-cuts){:target="_blank"}
[^correspondence]: [Hansard, House of Commons, Sterling Convertibility (Correspondence), 22 July 1947](https://api.parliament.uk/historic-hansard/commons/1947/jul/22/sterling-convertibility-correspondence){:target="_blank"}
[^drain]: [Foreign Relations of the United States, 1947, volume III, document 35: telegram from London of 18 August 1947](https://history.state.gov/historicaldocuments/frus1947v03/d35){:target="_blank"}
[^schenk]: [Catherine R. Schenk, The Decline of Sterling (2010), chapter 2](https://www.cambridge.org/core/books/decline-of-sterling/postwar-international-monetary-system-19451950/69F691F7435A4C564EC3B3787F53C32A){:target="_blank"}
[^iceland]: [Government of Iceland, Iceland lifts capital controls, 12 March 2017](https://www.stjornarradid.is/raduneyti/utanrikisraduneytid/utanrikisradherra/stok-raeda-utanrikirradherra/2017-03-12-Iceland-Lifts-Capital_Controls){:target="_blank"}

### Data and method

**Source:** export and import volumes, public sector debt and the current account of the United Kingdom are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1900. The yearly average exchange rate of the pound from 1941 to 2025 is from the Global Macro Database, and the daily rates of the Icelandic krona and the euro in 2016 and 2017 are the US dollar exchange rates of the Bank for International Settlements. The drain of August 1947 is from the American embassy's telegram of 18 August 1947.

**How the series is built:** export and import volumes are the amounts of goods and services traded, at constant prices. Public sector debt is the first of the dataset's two measures as a share of nominal GDP. The current account is exports, services, income and transfers received minus those paid.

**What I did to it:** I rebased both trade volumes to 1938 = 100. The pound is quoted as pounds per dollar, which I turned into dollars per pound. The BIS quotes the krona and the euro per dollar, which I divided into kronur per euro. The exchange rate starts in 1941 because the pound was fixed at $4.03 only from the first months of the war and the yearly average of 1940 is lower.

**Limits:** none of these series shows Britain's reserves, which is where the crisis happened; the World Bank's reserve series starts in 1960. They are yearly, so the five weeks are inside a single data point, and the weekly drain comes from the diplomatic record. The yearly averages of 1949 and 1967 fall between the old and the new rate.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Bank of England's millennium dataset, the Global Macro Database and the exchange rates of the Bank for International Settlements directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** Alain Naef, "[Sterling's Post-War Role and Lessons from the 1947 Convertibility Crisis](https://www.cambridge.org/core/product/17C2425080A93DFF55D3BD7A1D8EF2BC){:target="_blank"}", chapter 1 of An Exchange Rate History of the United Kingdom, 1945-1992 (2022, open access), which uses the Bank of England's own records of the drain. Catherine R. Schenk, "[The Decline of Sterling: Managing the Retreat of an International Currency, 1945-1992](https://www.cambridge.org/core/books/decline-of-sterling/postwar-international-monetary-system-19451950/69F691F7435A4C564EC3B3787F53C32A){:target="_blank"}" (2010), on the sterling balances and the road back to convertibility in 1958.

{% include ft-charts-script.html %}
