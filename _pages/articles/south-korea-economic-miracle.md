---
title: "South Korea's Economic Miracle: As Poor as Ghana in 1960"
seo_title: "South Korea's Economic Miracle Explained: From Poverty to the OECD"
date: 2037-03-24 15:00:00 +0100
last_modified_at: 2037-03-24
permalink: /articles/south-korea-economic-miracle
excerpt: "In 1960 South Korea produced about as much per person as Ghana. By 1996 it produced fourteen times as much and joined the club of rich countries, the OECD."
description: "South Korea's economic miracle in data: output per person grew fourteen-fold from 1960 to 1996 on exports, foreign money and heavy industry, and nearly matched Japan's by 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After the Korean War the South was a poor farming country that lived on American aid. A military government bet everything on selling to the world, and a generation later the country sat at the table of the rich."
cover:
  image: /assets/images/articles/south-korea-economic-miracle/cover.jpg
  alt: "A black and white photo of a large oil tanker under construction in a dock of the Ulsan shipyard in December 1976, with a barge and a tugboat in the water to the left and cranes along the quay."
  credit: "The Hyundai shipyard at Ulsan, 6 December 1976, Government of the Republic of Korea, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:%EC%9A%B8%EC%82%B0_%ED%98%84%EB%8C%80%EC%A1%B0%EC%84%A0%EC%86%8C_%EC%A0%84%EA%B2%BD_1976.jpg"
  position: "50% 50%"
  creator: "Government of the Republic of Korea"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

Before dawn on 16 May 1961 a few thousand soldiers crossed the Han River bridges into Seoul and took over the government. Their leader, Major General Park Chung-hee, ran a country that the Korean War had left in ruins eight years earlier. Most South Koreans worked on small farms, the country sold almost nothing abroad, and American aid paid for much of what it bought. The North, with the coal, the power plants and the heavy industry of the peninsula, looked like the side with the better chances.

How did that country become a member of the club of rich nations, the OECD, in a single generation? It turned itself into an exporter. Park's government pushed firms to sell abroad, borrowed heavily to pay for the machines they needed and later steered them into steel, ships and chemicals. Output per person grew about fourteen-fold between 1960 and 1996. I follow it in the Global Macro Database, yearly from 1950.

## In 1960 South Korea Was About as Poor as Ghana

The Korean War of 1950 to 1953 killed more than a million Koreans and destroyed much of what industry the South had. The government of Syngman Rhee that followed lived on American aid and protected the few factories that turned that aid into flour, sugar and cotton cloth for the home market. Growth was slow, corruption was everywhere, and in April 1960 student protests drove Rhee from office. A year later the army took over. Compared with other poor countries the South did not stand out in any way:

{% capture code_start %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1950-01-01", end_date="1975-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["South Korea", "Ghana", "Philippines"], usd=True)
```
{% endcapture %}
{% include ft-chart.html id="skm-start" src="/assets/data/article-charts.json" label="Real GDP per person of South Korea, Ghana and the Philippines in US dollars at constant prices, yearly from 1950 to 1975" code=code_start mcp="According to the Global Macro Database, what was the real GDP per person in US dollars at constant prices of South Korea, Ghana and the Philippines in each year from 1950 to 1975?" %}

**In 1960 South Korea produced about $1,000 per person a year, a little less than Ghana and the Philippines.**

Ghana had become independent in 1957 as one of the richest countries in Africa, with cocoa that sold all over the world. Fifteen years later its output per person was lower than in 1960, while South Korea's had almost tripled. The two started from about the same place. Next to that, South Korea had some things going for it that these numbers don't show: a land reform around 1950 that had given most farmers their own land, and far more children in school than in most poor countries.[^wb]

## Park Turned the Country Toward Exports

Park's first five-year plan of 1962 still looked inward, at power plants, fertiliser and cement for the home market. It soon ran short of dollars to pay for the machines and the oil. The government changed course in 1964. It almost halved the value of the won against the dollar, which made Korean goods cheap abroad, and it gave exporters cheap loans, tax breaks and the right to import parts duty-free. Every month Park chaired a meeting with officials and business leaders on how the export targets were going, and firms that met them got more credit. The first exports were simple things made by hand, such as wigs, plywood, cotton shirts and shoes:

{% capture code_trade %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1996-12-31")

exports = economics.get_exports_to_gdp_ratio(countries="South Korea")
imports = economics.get_imports_to_gdp_ratio(countries="South Korea")
```
{% endcapture %}
{% include ft-chart.html id="skm-trade" src="/assets/data/article-charts.json" label="Exports and imports of goods and services of South Korea as a share of GDP, yearly from 1955 to 1996" code=code_trade mcp="According to the Global Macro Database, what were the exports and the imports of goods and services of South Korea as a percentage of GDP in each year from 1955 to 1996?" %}

**Exports went from about 3% of South Korea's output in 1960 to about a quarter in 1976.**

Until the mid-1980s the country bought more abroad than it sold. The difference was paid with foreign money. In June 1965 Park signed a treaty with Japan, the former colonial ruler, against fierce protests at home, and Japan paid $300 million in grants and $200 million in government loans, with another $300 million of commercial loans on top.[^treaty] Part of it built the steel works at Pohang. Korean troops in the Vietnam War brought in dollars as well, and from the late 1960s Korean firms borrowed abroad on a large scale, with the government standing behind the loans. That made the boom possible, and it also left the country with a large foreign debt.

## The Factories Were Built With Borrowed Money

In January 1973 Park announced a drive into heavy and chemical industry: steel, ships, machinery, electronics, chemicals and metals. He wanted an arms industry of his own, as the United States was pulling troops out of Asia, and factories that would make more per worker than wigs did. The state chose the industries and in most of them the firms, the family groups known as chaebol, such as Hyundai, Samsung and Daewoo. The banks, all owned by the government since 1961, lent to them at rates below inflation. Hyundai, a building firm with no experience of ships, built its shipyard at Ulsan and its first tankers at the same time. The money went into factories at a pace few countries have matched:

{% capture code_invest %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1955-01-01", end_date="1996-12-31")

investment = economics.get_investment_to_gdp_ratio(countries="South Korea")
```
{% endcapture %}
{% include ft-chart.html id="skm-invest" src="/assets/data/article-charts.json" label="Investment of South Korea as a share of GDP, yearly from 1955 to 1996" code=code_invest mcp="According to the Global Macro Database, what was the investment of South Korea as a percentage of GDP in each year from 1955 to 1996?" %}

**Investment went from about a tenth of South Korea's output in 1960 to about a third by the late 1970s.**

Workers paid a large part of the price. Park ruled as a dictator, and from 1972 with a constitution that let him stay in office for life. Unions were kept weak and wages low. In November 1970 Jeon Tae-il, a 22-year-old tailor in Seoul's Peace Market, set himself on fire in protest against shifts of fifteen hours for teenage girls who sewed clothes for export.[^jeon] The heavy industry drive also went too far. By 1979 there was too much capacity, inflation was high and the oil price doubled again. In October Park was shot dead by his own intelligence chief, and in 1980 the economy shrank for the first time in two decades. How much the drive itself did for growth is a question economists disagree on, and these series show the timing and the scale, not the cause.

## By 1996 South Korea Was a Rich Country

The new military government of Chun Doo-hwan cut back the drive, brought inflation down and let the plants of the 1970s pay off, as the ships, the steel and later the cars and computer chips found buyers abroad. In June 1987 weeks of protests forced the government to allow a free presidential election, and wages, held down for so long, rose quickly from then on, without stopping the growth. Measured against Japan, the country Korea most wanted to catch, the gap closed year after year:

{% capture code_catchup %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["South Korea", "Japan", "United States"], usd=True)
per_person_to_1996 = per_person.loc["1960":"1996"]
per_person_to_2025 = per_person.loc["1960":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="skm-catchup" src="/assets/data/article-charts.json" label="Real GDP per person of South Korea, Japan and the United States in US dollars at constant prices, yearly from 1960 to 1996 and from 1960 to 2025" code=code_catchup mcp="According to the Global Macro Database, what was the real GDP per person in US dollars at constant prices of South Korea, Japan and the United States in each year from 1960 to 2025?" %}

**South Korea's output per person went from about a sixth of Japan's in 1960 to almost half in 1996.**

In December 1996 South Korea joined the Organisation for Economic Co-operation and Development, the club of the rich industrial countries, as its 29th member. A year later it was in the middle of the Asian financial crisis and asked the IMF for help, a story of its own (see [how Korea ran out of dollars in 1997](/articles/korea-imf-crisis-1997)). The chaebol had borrowed too much and the banks had lent without looking, which is the other side of the model that built the country. The setback lasted a year. In 2025 South Korea produced about $37,400 per person, about 36 times its level of 1960 and almost as much as Japan. Japan's own fast years had ended in 1973 (see [Japan's economic miracle](/articles/japan-economic-miracle)), and Korea used the decades after to close the rest of the gap.

## Then and Now: Bangladesh Took the Same Road More Slowly

The Korean model also travelled. In 1978 a Bangladeshi firm, Desh Garments, sent about 130 workers to Daewoo's factory in Busan to learn the trade. Within a few years most of them had left to set up garment firms of their own, and Bangladesh grew into one of the world's largest makers of clothes. It is the same first step Korea took in the 1960s, cheap labour sewing for foreign buyers. Set side by side from their starts, Korea's first plan in 1962 and the Desh workers in 1978, the two paths look like this:

{% capture code_bangladesh %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["South Korea", "Bangladesh"], usd=True)
exports = economics.get_exports_to_gdp_ratio(countries=["South Korea", "Bangladesh"])

# real GDP per person as a multiple of the first year, 47 years from each start
korea = per_person["South Korea"].loc["1962":"2009"] / per_person["South Korea"].loc["1962"]
bangladesh = per_person["Bangladesh"].loc["1978":"2025"] / per_person["Bangladesh"].loc["1978"]
korea_exports = exports["South Korea"].loc["1962":"2009"]
bangladesh_exports = exports["Bangladesh"].loc["1978":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="skm-bangladesh" src="/assets/data/article-charts.json" label="Real GDP per person as a multiple of the first year and exports as a share of GDP, South Korea from 1962 to 2009 and Bangladesh from 1978 to 2025" code=code_bangladesh mcp="According to the Global Macro Database, what were the real GDP per person in US dollars at constant prices and the exports as a percentage of GDP of South Korea from 1962 to 2009 and of Bangladesh from 1978 to 2025?" %}

**After 47 years South Korea produced about 23 times as much per person as at its start, and Bangladesh almost five times as much.**

Bangladesh did well by most standards, with output per person growing by more than 3% a year for almost half a century. But its exports never went beyond about a fifth of its output, and they stayed mostly clothes, while Korea moved on to ships, cars and chips within twenty years. My reading is that the second step made the difference: a garment industry earns the first dollars, and growth at Korea's pace needs the next industries that earn more per worker. For a country on this road, the series I would watch are exports as a share of output and what those exports are, more than the growth rate of any single year.

[^wb]: [World Bank, The East Asian Miracle: Economic Growth and Public Policy, 1993](https://documents.worldbank.org/en/publication/documents-reports/documentdetail/975081468244550798/main-report){:target="_blank"}
[^treaty]: [Korea JoongAng Daily, 50 years after Korea-Japan pact, some issues won't go away, 22 June 2015](https://www.koreajoongangdaily.com/korea/50-years-after-koreajapan-pact-some-issues-wont-go-away/11433878){:target="_blank"}
[^jeon]: [Andrei Lankov, The Korea Times, Labor activist Chon Tae-il's death: a wake-up call, 23 January 2011](https://www.koreatimes.co.kr/southkorea/20110123/century-labor-activist-chon-tae-ils-death-a-wake-up-call){:target="_blank"}

### Data and method

**Source:** real GDP per person, exports, imports and investment are from the Global Macro Database (Müller, Xu, Lehbib and Chen, 2025), yearly, for South Korea, Ghana, the Philippines, Japan, the United States and Bangladesh from 1950 to 2025.

**How the series is built:** real GDP per person is GDP at constant prices divided by the population, converted to US dollars by the database. Exports and imports are of goods and services, and investment is gross capital formation (factories, machines, buildings and stocks), each as a share of nominal GDP.

**What I did to it:** nothing beyond selecting the years, except in the last chart, where real GDP per person is divided by its level in the first year and both countries are lined up by years from their start, 1962 for South Korea and 1978 for Bangladesh, over 47 years.

**Limits:** levels in US dollars at market exchange rates understate how much a dollar bought in a poor country, so the comparison of levels between countries is rough, and the growth of each country's line is more reliable. Estimates for the 1950s are less certain than later ones. These series show when and how fast South Korea grew, not which policy caused how much of it.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** World Bank, "[The East Asian Miracle: Economic Growth and Public Policy](https://documents.worldbank.org/en/publication/documents-reports/documentdetail/975081468244550798/main-report){:target="_blank"}" (1993), the long study of how eight East Asian economies grew so fast, and how much of it came from government policy. Dani Rodrik, "[Getting Interventions Right: How South Korea and Taiwan Grew Rich](https://www.nber.org/papers/w4964){:target="_blank"}", Economic Policy (1995), on why the investment boom of the 1960s, more than exports alone, drove the growth.

{% include ft-charts-script.html %}
