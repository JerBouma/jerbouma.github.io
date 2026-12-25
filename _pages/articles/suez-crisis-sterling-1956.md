---
title: "The Suez Crisis of 1956: A Run on the Pound Forced a Retreat"
seo_title: "Suez Crisis 1956: How a Run on the Pound Forced Britain Out"
date: 2035-08-28 15:00:00 +0200
last_modified_at: 2035-08-28
permalink: /articles/suez-crisis-sterling-1956
excerpt: "In November 1956 Britain lost $279 million of its reserves defending the pound at $2.80, and Washington would not let it borrow from the IMF until it agreed to pull its troops out of Egypt. Within weeks the invasion was over."
description: "Suez crisis 1956: how a run on the pound, not a trade deficit, stopped Britain's invasion of Egypt, and why the IMF loan came once it agreed to leave."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Britain went to war over the Suez Canal with an army that could take it and a currency that could not hold out on its own. The country that decided how long the pound would last was its closest ally."
cover:
  image: /assets/images/articles/suez-crisis-sterling-1956/cover.jpg
  alt: "Aerial photograph of thick black smoke rising from burning oil tanks beside the harbour of Port Said, with warships on the sea behind the town."
  credit: "Smoke rises from oil tanks beside the Suez Canal hit during the Anglo-French assault on Port Said, 5 November 1956, Fleet Air Arm official photographer, Imperial War Museums MH 23509, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Port_Said_from_air.jpg"
  position: "50% 50%"
  creator: "Fleet Air Arm official photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the morning of 6 November 1956, British marines were coming ashore at Port Said, where paratroopers had landed the day before at the northern end of the Suez Canal. In London the Cabinet met to decide whether to go on. Harold Macmillan, the Chancellor of the Exchequer, had to tell his colleagues that the pound was losing reserves fast and, as he later wrote, that the United States would not support a British loan from the International Monetary Fund "until we had agreed to the cease-fire".[^boughton] That evening the Prime Minister, Anthony Eden, announced the ceasefire.

How could a run on its currency stop a country that was winning the fighting? Britain had promised to keep the pound at $2.80, and it could only do that while it had dollars to sell. The money that could refill its reserves had to come through the IMF, and in the IMF nothing large could pass without the Americans. I follow the pound through the crisis in the daily exchange rates of the Bank for International Settlements, with the current account from the Bank of England's millennium dataset and Bank Rate, and close with a later episode where the US Treasury itself bought another country's currency.

## A Canal Taken and a Pound That Could Not Move

On 26 July 1956 the Egyptian President, Gamal Abdel Nasser, nationalised the Suez Canal Company, which had run the canal for almost a century. The canal was the shortest route between Europe and Asia and carried much of Europe's oil from the Gulf, and for Eden it was "our back door to the East". Britain, France and Israel soon began to plan a war to take it back, while their diplomats talked.

The pound was not free to react to any of this. Under the Bretton Woods system the pound had been set at $2.80 since 1949, and the Bank of England had promised to keep it between $2.78 and $2.82. Whenever more people wanted to sell pounds than to buy them, the Bank bought the pounds with its own dollars and gold. Britain also published its reserves every month, and since the late 1940s the government had aimed to keep at least $2 billion. Everybody in the market knew that a fall through that floor would mean the pound was about to be devalued or let go.[^boughton]

So the pressure showed up in the reserves and hardly at all in the price:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1956-01-01", end_date="1957-12-31")

# dollars per pound: the BIS price of a dollar in pounds, turned around
pound = economics.get_exchange_rates(countries=["United Kingdom"], period="daily", transform="reciprocal", rounding=6)

economics_long = Economics(start_date="1957-01-01", end_date="2025-12-31")

pound_long = economics_long.get_exchange_rates(countries=["United Kingdom"], period="monthly", transform="reciprocal", rounding=6)
```
{% endcapture %}
{% include ft-chart.html id="suz-pound" src="/assets/data/article-charts.json" label="US dollars per pound, daily from 1956 to 1957 with the $2.80 parity and the $2.78 floor, and monthly from January 1957 to December 2025" code=code_pound mcp="According to the Bank for International Settlements, what was the exchange rate of the British pound in US dollars on each trading day from January 1956 to December 1957, and in each month from January 1957 to December 2025?" %}

**Through the whole crisis the pound stayed within about a cent of $2.79, close to the floor the Bank of England had promised to defend.**

A pound pinned near its floor gave speculators a one-way bet. If the Bank held, they lost a cent or two, and if it gave up, they gained far more. Holders of pounds abroad sold, and traders who had to pay in pounds paid as late as they could. Klug and Smith, who rebuilt the daily reserves and forward rates of 1956, find that the market had stopped believing in the floor as early as July.[^klug]

The $2.80 held for another eleven years, until the [devaluation of 1967](/articles/pound-devaluation-1967), and in June 1972 the pound was let float. In December 2025 a pound bought about $1.34.

## Britain Was Earning More Than It Spent

A run on a currency usually starts with a country that spends more abroad than it earns. Britain in 1956 did the opposite, as the Bank of England's figures show:

{% capture code_current %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1946-01-01", end_date="1965-12-31")

current_account = economics.get_millennium_of_macroeconomic_data(series="Current account (as a % of nominal GDP)")
current_account = current_account.loc["1950":"1962"]
```
{% endcapture %}
{% include ft-chart.html id="suz-current" src="/assets/data/article-charts.json" label="Current account of the United Kingdom as a share of GDP, yearly from 1950 to 1962" code=code_current mcp="In the Bank of England millennium dataset, what was the current account of the United Kingdom as a share of nominal GDP in each year from 1950 to 1962?" %}

**In 1956 Britain earned about 1% of its GDP more from the rest of the world than it spent there, and it did so again in 1957.**

The run did not come from trade. The pound was the money of the sterling area, and banks, firms and governments from Australia to Kuwait kept their reserves in London. Britain was on its way to making the pound fully convertible, and its controls on moving money out were full of holes. James Boughton, the IMF's historian, calls it "almost purely a speculative attack on a stable currency", a financial and not an economic crisis.[^boughton] Holders of pounds sold because they no longer trusted a government at war with Egypt, and at odds with Washington, to keep its word on $2.80.

Next to that came oil. Egypt had blocked the canal by sinking ships in it, and the government feared having to pay for far more oil in scarce dollars while it stayed closed.

## Washington Said No Until Britain Agreed to Leave

Macmillan had counted on American help. He had met the US Treasury Secretary, George Humphrey, in Washington in September, and came home believing that money would be there after the American presidential election of 6 November. Humphrey had promised nothing.[^boughton]

Israel attacked Egypt at the end of October, and Britain and France began to bomb Egyptian airfields two days later, saying they had come to separate the two sides. President Eisenhower, a week before his own re-election, had not been told. On 2 November the United Nations General Assembly passed an American resolution calling for a ceasefire and the withdrawal of all forces, and the selling of pounds turned into a stampede. When Britain asked about drawing on its IMF quota, the answer from Washington was that it would get no support until it stopped fighting.

Macmillan always denied that money was the decisive reason for the ceasefire. Boughton finds no other explanation that fits the evidence. How Washington's answer reached the Cabinet is less clear, because the records don't back Macmillan's own account of his phone calls to New York and Washington.[^boughton]

The ceasefire turned out not to be enough. The Americans wanted every British and French soldier out of Egypt, and they kept the money back until Britain promised it. In late November Humphrey would only say that the United States would support Britain when it was "conforming to rather than defying the United Nations".[^boughton] Macmillan was due to tell Parliament in early December how much the reserves had lost in November, and without help that figure would show them below the floor. On 3 December the Cabinet gave in and promised to have all its troops out before Christmas.

## The Largest Loan the IMF Had Made

The help came as soon as the promise was given. At a meeting that same day Humphrey swept aside his own doubts and told the British that if they went to the Fund at all, they should go for everything they could get. In the words of the British ambassador's report, the point was to show "beyond all doubt to the world that sterling was supported".[^boughton] So the next day Macmillan announced, in the same speech, a loss of $279 million in November, which put the reserves below the $2 billion floor, and "an immediate approach" to the IMF.

On 10 December the IMF's board agreed to a package of $1.3 billion, the largest it had ever made: an immediate drawing of $561 million and another $739 million on stand-by. The US Export-Import Bank added a loan of $500 million later that month. Britain never drew on the stand-by. As Macmillan said, the point was to put enough money "into the shop window" to make speculators give up, and it worked.[^boughton] By the middle of January 1957 the pound touched its parity of $2.80 again.

The Bank of England left its interest rate alone:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1958-12-31")

bank_rate = economics.get_central_bank_policy_rate(countries=["United Kingdom"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="suz-rate" src="/assets/data/article-charts.json" label="Bank Rate of the Bank of England, daily from January 1955 to December 1958" code=code_rate mcp="What was the central bank policy rate of the United Kingdom on each day from January 1955 to December 1958 according to the BIS, and on which dates did it change?" %}

**Bank Rate stayed at 5.5% from February 1956 until it was cut in February 1957, through the whole Suez crisis.**

In the thinking of the time, a higher rate would not have stopped a run that was about politics, and the Bank left the defence to its reserves and to the loan.[^boughton] A year later it tried the other way. When money left the pound again in the summer of 1957, Bank Rate went to 7% in September, the highest since 1921, and that autumn the reserves began to rise again.

The last British and French troops left Port Said on 22 December. Eden, ill and worn out, resigned on 9 January 1957, and Macmillan took his place. Egypt reopened the canal under its own control that April.

## Then and Now: In 2025 Washington Bought Pesos Before an Election

The same lever, used the other way round, showed up in Argentina in 2025. From the spring the peso lost more than a quarter of its value against the dollar, while President Javier Milei's party went into the midterm elections of 26 October. In October the US Treasury stepped in itself. It bought pesos in the market, which it almost never does, and agreed a $20 billion currency swap with Argentina's central bank.[^swap] In between, President Trump made the condition plain: "If he loses, we are not going to be generous with Argentina."[^trump]

What followed shows how far that kind of support reaches:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2025-01-01", end_date="2025-12-31")

peso = economics.get_exchange_rates(countries=["Argentina"], period="daily", rounding=6)
```
{% endcapture %}
{% include ft-chart.html id="suz-peso" src="/assets/data/article-charts.json" label="Argentine pesos per US dollar, daily from 2 January to 30 December 2025" code=code_peso mcp="According to the Bank for International Settlements, how many Argentine pesos did one US dollar cost on each trading day from January to December 2025, and what was the rate on 24, 27 and 28 October 2025?" %}

**A dollar cost about 1,460 pesos at the end of December 2025, only a little less than in the days before the vote.**

Milei's party won clearly, and the peso jumped in the first hours of trading on the Monday after. By the close it had given back most of that rise,[^fade] and the next day a dollar cost hardly less than before the vote. The American money bought the peso about a week, and less than two weeks after the first purchases it was back at its weakest level of the year. Neither the swap nor the vote changed for long what the market thought the peso was worth. In January 2026 the US Treasury said Argentina had repaid the swap in full.[^repaid]

In 1956 the United States kept its money back until an ally did what it wanted. In 2025 it offered the money first and said what it expected in return. In both cases the currency's defence was decided outside the country. For a professional, the figures to watch were the same both times. The first is how far the reserves are above the level the market treats as the line of defence. The second is who stands behind those reserves and on what terms, because when a peg depends on a loan, the conditions of that loan are part of the exchange rate.

[^boughton]: [James M. Boughton, "Northwest of Suez: The 1956 Crisis and the IMF", IMF Working Paper WP/00/192, December 2000](https://www.imf.org/external/pubs/ft/wp/2000/wp00192.pdf){:target="_blank"}
[^klug]: [Adam Klug and Gregor W. Smith, "Suez and Sterling, 1956", Explorations in Economic History, vol. 36, no. 3, 1999](https://ideas.repec.org/a/eee/exehis/v36y1999i3p181-203.html){:target="_blank"}
[^swap]: [Al Jazeera, "US buys Argentinian pesos, finalises $20bn currency swap, says US Treasury", 9 October 2025](https://aljazeera.com/news/2025/10/9/us-buys-argentinian-pesos-finalises-20bn-currency-swap-says-us-treasury){:target="_blank"}
[^trump]: [Al Jazeera, "'Not going to waste our time': Trump hinges US aid to Argentina on election", 14 October 2025](https://www.aljazeera.com/news/2025/10/14/not-going-to-waste-our-time-trump-hinges-us-aid-to-argentina-on-election){:target="_blank"}
[^fade]: [Buenos Aires Times (Bloomberg), "As Argentina surges back, peso shows limit to Milei euphoria", 28 October 2025](https://www.batimes.com.ar/news/economy/as-argentina-surges-back-peso-shows-limit-to-milei-euphoria.phtml){:target="_blank"}
[^repaid]: [Buenos Aires Times, "US says Argentina has 'fully repaid' pre-election currency lifeline", January 2026](https://batimes.com.ar/news/economy/us-says-argentina-has-fully-repaid-pre-election-currency-lifeline.phtml){:target="_blank"}

### Data and method

**Source:** the daily and monthly US dollar exchange rates of the pound, January 1956 to December 2025, and of the Argentine peso in 2025, and the daily Bank Rate from 1955 to 1958 are from the Bank for International Settlements. The current account of the United Kingdom from 1950 to 1962 is from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1). The reserve figures, the $2 billion floor and the amounts of the IMF package are from Boughton (2000), who takes them from the Monthly Digest of Statistics and the IMF's own records.

**How the series is built:** the BIS publishes the price of one US dollar in pounds. The monthly series is the average of each month. The current account is the balance of trade in goods and services and of income with the rest of the world, against nominal GDP of the same year. Bank Rate is the rate in force on each day.

**What I did to it:** I turned the price of a dollar in pounds around into dollars per pound, with the Toolkit's reciprocal transform, and drew the $2.80 parity and the $2.78 floor as flat lines. Nothing else is changed.

**Limits:** the exchange rate under a peg shows almost nothing of a run. The reserves show it, but the Toolkit's reserve series start in 1960, so the monthly reserve losses of 1956 come from Boughton and are not charted. The BIS series sits a fraction of a cent below $2.78 on some days early in 1956 and on most days from July to September 1957, still inside the 1% margin the IMF rules allowed. It may be taken at another time of day or in another market than the rate the Bank defended. The daily peso figure for 27 October 2025 catches the peso near the best level of that day.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the BIS series and the Bank of England's millennium dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James M. Boughton, "[Northwest of Suez: The 1956 Crisis and the IMF](https://www.imf.org/External/Pubs/FT/staffp/2001/03/boughton.htm){:target="_blank"}" (IMF Staff Papers, 2001, vol. 48, no. 3), on how the British drawing was agreed and why it was the first modern capital-account rescue. Adam Klug and Gregor W. Smith, "[Suez and Sterling, 1956](https://ideas.repec.org/a/eee/exehis/v36y1999i3p181-203.html){:target="_blank"}" (Explorations in Economic History, 1999), with the daily reserves and forward rates. James M. Boughton, "[Was Suez in 1956 the First Financial Crisis of the Twenty-First Century?](https://www.imf.org/external/pubs/ft/fandd/2001/09/boughton.htm){:target="_blank"}" (Finance & Development, September 2001), the short version that sets Suez next to Mexico in 1995.

{% include ft-charts-script.html %}
