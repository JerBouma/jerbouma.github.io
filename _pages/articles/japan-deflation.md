---
title: "Japan's Deflation: Fourteen Years of Falling Prices"
seo_title: "Japan's Deflation Explained: Prices, Pay and Rates, 1998 to 2012"
date: 2037-07-28 15:00:00 +0200
last_modified_at: 2037-07-28
permalink: /articles/japan-deflation
excerpt: "From 1998 to 2012 Japanese consumer prices fell in most years, about 4% in all, and the price of everything the economy made lost about a sixth. A zero interest rate could not stop it."
description: "Japan's deflation from 1998 to 2012 explained with data: consumer prices fell about 4%, the GDP deflator 16% and labour costs a fifth, while rates sat at zero."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 2001 the Japanese government admitted in writing that prices in the country were falling. They went on falling, a little each year, for more than a decade, and the central bank ran out of ways to stop them."
cover:
  image: /assets/images/articles/japan-deflation/cover.jpg
  alt: "Tokyo seen from Tokyo Tower in 2002, with two tall towers in the middle, a sea of low office and apartment blocks below them and a blue sky with thin clouds."
  credit: "From the Tokyo Tower, 2002, Guilhem Vellut, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:From_the_Tokyo_Tower_(373288418).jpg"
  position: "50% 45%"
  creator: "Guilhem Vellut"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In March 2001 the Japanese government said in its monthly report on the economy that the country was in "a mild deflationary phase".[^cao] Prices in the shops had been edging down for two years, and the Bank of Japan had already tried an interest rate of zero once. On 19 March, that same month, it went back to zero and went a step further, by setting a target for the money banks held at the central bank and supplying far more of it than they needed. It became known as quantitative easing.[^qe]

How far did prices fall, and why could a central bank with a zero interest rate not stop it? The fall was small each year but it hardly ever stopped: consumer prices were about 4% lower in 2012 than in 1998. That matters well beyond Japan, because it shows what happens when a central bank has used up its main tool and prices keep falling anyway. The story is told with consumer prices from the Statistics Bureau of Japan, the GDP deflator of the Global Macro Database, the OECD's unit labour costs and the Bank of Japan's overnight rate, 1990 to 2012, with a look at where they stood in 2025.

## Prices Fell a Little Almost Every Year

Japan came out of the burst bubble of the early 1990s with prices that had stopped rising. Then, in the autumn of 1997, some of its largest banks and brokers failed, seventy years after the bank runs of [the Showa financial crisis](/articles/showa-financial-crisis-1927). Firms cut their spending and their debts, households saved more, and from 1999 the price level started to slide:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

cpi = economics.get_consumer_price_index(countries=["Japan"], period="yearly")["Japan"]
cpi.index = cpi.index.astype(str)

# 1997 = 100, the year of the bank failures
cpi_index = cpi / cpi.loc["1997"] * 100
inflation = cpi.pct_change()
```
{% endcapture %}
{% include ft-chart.html id="jdf-prices" src="/assets/data/article-charts.json" label="Consumer prices in Japan, 1990 to 2012 and 1990 to 2025" code=code_prices mcp="Using the consumer price index of the Statistics Bureau of Japan, what was the yearly average price level in Japan from 1990 to 2025, set to 100 in 1997, and in which years from 1998 to 2012 did it fall?" %}

**Consumer prices were about 4% lower in 2012 than in 1998, and in that time they rose by more than 1% only once, in 2008, when oil was at its peak.**

A fall of a few tenths of a percent a year sounds harmless, and for someone with cash in the bank it was. For a company with debts or a family with a mortgage it was a burden, because the loan stayed the same while prices and pay went down around it. People also came to expect it. A television or a car would be a little cheaper next year, so there was little reason to hurry.

It took until 2017 for the price level to get back above where it was in 1998, and the real turn came only after 2021, when energy and food prices rose around the world. In 2025 consumer prices went up 3.2%, and they were about 18% higher than in 2012.

## The Whole Economy Got Cheaper

Consumer prices are only part of the picture. The GDP deflator is the price of everything an economy produces, from haircuts to machines and office buildings, found by dividing GDP in yen by GDP after inflation. It leaves out imported goods such as oil, which made consumer prices jump in 2008, and it takes in what companies and the government buy. It fell much further:

{% capture code_deflator %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

deflator = economics.get_gross_domestic_product_deflator(countries=["Japan"])["Japan"]
cpi = economics.get_consumer_price_index(countries=["Japan"], period="yearly")["Japan"]
deflator.index = deflator.index.astype(str)
cpi.index = cpi.index.astype(str)

# both set to 100 in 1997
deflator_index = deflator / deflator.loc["1997"] * 100
cpi_index = cpi / cpi.loc["1997"] * 100
```
{% endcapture %}
{% include ft-chart.html id="jdf-deflator" src="/assets/data/article-charts.json" label="The GDP deflator and consumer prices in Japan, 1990 to 2012" code=code_deflator mcp="Using the Global Macro Database and the Statistics Bureau of Japan, what were the GDP deflator and the consumer price index of Japan from 1990 to 2012, both set to 100 in 1997?" %}

**From 1997 to 2012 the price of what Japan produced fell by about a sixth, four times as much as the prices people paid in the shops.**

For companies this was the measure that counted. Their sales and profits are earned at the prices they charge, and for most of corporate Japan those prices went down far faster than anything a household noticed in the shops. Tax revenue is earned at the same prices, which is one reason the government's debt kept growing against an economy that, measured in yen, hardly grew at all. The deflator only passed its 1997 level again in 2025.

## Employers Paid Less for Each Unit of Output

Falling prices and falling pay feed each other. A firm whose prices are going down has to cut its costs, and the largest cost is its staff. Unit labour costs measure what employers pay their workers, wages, bonuses and social charges included, for each unit they produce. In Japan they fell faster than consumer prices:

{% capture code_pay %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1985-01-01", end_date="2025-12-31")

ulc = economics.get_unit_labour_costs(countries=["Japan"])["Japan"]
ulc.index = ulc.index.astype(str)

# the yearly average of the quarters, 1997 = 100
ulc_year = ulc.groupby(ulc.index.str[:4]).mean()
ulc_index = ulc_year / ulc_year.loc["1997"] * 100
```
{% endcapture %}
{% include ft-chart.html id="jdf-pay" src="/assets/data/article-charts.json" label="Unit labour costs and consumer prices in Japan, 1990 to 2012 and 1990 to 2025" code=code_pay mcp="Using the OECD unit labour costs and the consumer price index of the Statistics Bureau of Japan, what were the yearly unit labour costs of Japan from 1990 to 2025, as the average of the quarters, and the consumer price level, both set to 100 in 1997?" %}

**By 2012 Japanese employers paid about a fifth less in labour costs for each unit of output than in 1997.**

Some of that came from people producing more, and much of it from pay. Large Japanese firms had long kept their regular staff until retirement, so instead of letting people go they held back pay and bonuses and hired new workers on short contracts. An IMF study by Martin Sommer found that over the ten years to 2009 pay in Japan, adjusted for productivity, grew more slowly than in other rich countries, and pointed to the growing share of these non-regular workers, who earn less than regular staff.[^imf] Lower pay meant less spending, which kept prices down, which kept pay down.

Labour costs turned up with prices after 2013, but more slowly. In 2025 they were about an eighth higher than in 2012 and about an eighth lower than in 1997.

## A Zero Rate Was Not Low Enough

The usual answer to weak prices is a lower interest rate, and the Bank of Japan used it up early. In February 1999 it said it would push the overnight rate between banks "as low as possible", which in practice meant zero.[^boj] It raised the rate to a quarter of a percent in the summer of 2000, when the economy looked stronger, and was back at zero within a year, this time with its target for the money banks held at the central bank:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1995-01-01", end_date="2025-12-31")

# the Bank of Japan's uncollateralized overnight call rate, daily from 1998
call = economics.get_overnight_rate(countries=["Japan"])["Japan"].dropna()
call = call.groupby(call.index.asfreq("M")).mean()

bond = economics.get_long_term_interest_rate(countries=["Japan"], period="monthly")["Japan"]
```
{% endcapture %}
{% include ft-chart.html id="jdf-rates" src="/assets/data/article-charts.json" label="The overnight call rate and the 10-year government bond yield of Japan, 1995 to 2012 and 1995 to 2025" code=code_rates mcp="What were the average uncollateralized overnight call rate of the Bank of Japan and the 10-year Japanese government bond yield in each month from 1995 to 2025?" %}

**From 2001 to 2006 the overnight rate was zero, and the 10-year government bond yield averaged about 1.4% from 1998 to 2012.**

When prices fall, even a rate of zero has a cost. A firm that borrowed at zero in 2002, with prices down by about 1% that year, paid the bank back in yen that bought more than the yen it had borrowed. After inflation that is a real cost of about 1%, and the central bank could not cut below zero to fix it. Paul Krugman had warned of exactly this trap in 1998.[^krugman] Bond buyers saw it too: they accepted a yield of about half a percent on ten-year government bonds in 2003, because they did not expect prices to rise for years.

The bank ended its money target in March 2006 and raised its rate that summer. The financial crisis of 2008 brought it back near zero. Only in January 2013 did the government and the bank agree to aim for 2% inflation, which led to the bond buying of [Abenomics](/articles/abenomics).[^joint] In December 2025 the bank raised its rate to 0.75%, and the 10-year yield averaged about 2.1% that month.

## Then and Now: China's Prices Start to Slip

A quarter of a century after Japan, China went through the start of the same thing. Its property market had been falling since 2021, leaving developers and many local governments with debts they struggled to pay, and its factories made more than the country bought. From 2023 the GDP deflator fell for three years in a row, and the IMF expected the pressure to last.[^imfcn] Set side by side, from the last year before each fall, the first years look much alike:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

deflator = economics.get_gross_domestic_product_deflator(countries=["Japan", "China"])
deflator.index = deflator.index.astype(str)

# the last year before the fall = 100: Japan 1997, China 2022
japan = deflator.loc["1997":"2012", "Japan"] / deflator.loc["1997", "Japan"] * 100
china = deflator.loc["2022":"2025", "China"] / deflator.loc["2022", "China"] * 100
```
{% endcapture %}
{% include ft-chart.html id="jdf-then" src="/assets/data/article-charts.json" label="The GDP deflator of Japan from 1997 and of China from 2022" code=code_then mcp="Using the Global Macro Database, what was the GDP deflator of Japan from 1997 to 2012 and of China from 2022 to 2025, each set to 100 in its first year?" %}

**After three years China's deflator was about 2% below its level of 2022, almost exactly where Japan's stood in 2000 compared with 1997.**

The comparison only goes so far. China's consumer prices hardly moved in those years, while Japan's were already falling by 2000, and China's economy kept growing far faster than Japan's did. What the two share is the start: a property bust that leaves borrowers paying down debt instead of spending, and prices that slip a little each year without anyone deciding they should.

For anyone who wants to see a deflation coming, the GDP deflator is the series to watch before consumer prices, together with unit labour costs and the long-term government bond yield. In Japan the deflator turned first and pay followed, and the bond market priced in years of low inflation well before the government and the central bank set a target to end it.

[^cao]: [Cabinet Office of Japan, Annual Report on Japan's Economy and Public Finance 2001-2002, Chapter 1, notes](https://www5.cao.go.jp/zenbun/wp-e/wp-je02/wp-je02bun-01-08.html){:target="_blank"}
[^qe]: [Bank of Japan, New Procedures for Money Market Operations and Monetary Easing, 19 March 2001](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2001/k010319a.htm){:target="_blank"}
[^boj]: [Bank of Japan, Unconventional Monetary Policy Measures from the Late 1990s](https://www.boj.or.jp/en/mopo/outline/bpreview/ref.htm){:target="_blank"}
[^imf]: [Martin Sommer, Why Are Japanese Wages So Sluggish?, IMF Working Paper 09/97, 2009](https://www.imf.org/en/Publications/WP/Issues/2016/12/31/Why-Are-Japanese-Wages-So-Sluggish-22906){:target="_blank"}
[^krugman]: [Paul Krugman, It's Baaack: Japan's Slump and the Return of the Liquidity Trap, Brookings Papers on Economic Activity, 1998](https://www.brookings.edu/articles/its-baaack-japans-slump-and-the-return-of-the-liquidity-trap/){:target="_blank"}
[^joint]: [Joint Statement of the Government and the Bank of Japan on Overcoming Deflation and Achieving Sustainable Economic Growth, 22 January 2013](https://www5.cao.go.jp/keizai1/joint_statement-e.html){:target="_blank"}
[^imfcn]: [IMF, Executive Board Concludes 2025 Article IV Consultation with the People's Republic of China, 18 February 2026](https://www.imf.org/en/news/articles/2026/02/18/pr-26053-china-imf-executive-board-concludes-2025-article-iv-consultation){:target="_blank"}

### Data and method

**Source:** the consumer price index of the Statistics Bureau of Japan, yearly from 1985 to 2025; the GDP deflator of Japan and China and China's consumer price inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025); the OECD's quarterly unit labour costs; the Bank of Japan's uncollateralized overnight call rate, daily from January 1998; and the 10-year government bond yield of the Japanese Ministry of Finance, monthly.

**How the series is built:** the consumer price index is the yearly average of all items. The GDP deflator is GDP in current yen divided by GDP in constant prices. Unit labour costs are the pay of employees, including bonuses and social charges, per unit of real output. The overnight call rate is the rate banks charge each other for unsecured loans until the next day.

**What I did to it:** I set consumer prices, the deflator and unit labour costs to 100 in 1997, the year of the bank failures and the last year before the deflator started to fall. For unit labour costs that is the average of the four quarters. The rates are averages of each month. For the comparison with China I set each deflator to 100 in the last year before it fell, 1997 for Japan and 2022 for China, and counted the years from there. The real rate of 2002 is the call rate minus that year's change in consumer prices.

**Limits:** the consumption tax rises of April 1997 and April 2014 lifted the price level once in those years, so the small rises of 1997 and 1998 and the jump of 2014 are partly the tax. The overnight rate in the data starts in 1998, so the cuts of the mid-1990s are not shown. Unit labour costs fall when productivity rises as well as when pay falls, so they show the cost to employers, not what a worker took home. The causes named in the text come from the sources cited; the data shows the timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul Krugman, "[It's Baaack: Japan's Slump and the Return of the Liquidity Trap](https://www.brookings.edu/articles/its-baaack-japans-slump-and-the-return-of-the-liquidity-trap/){:target="_blank"}" (Brookings Papers on Economic Activity, 1998), on why a zero rate may not be enough when people expect prices to fall. Takatoshi Ito and Frederic Mishkin, "[Two Decades of Japanese Monetary Policy and the Deflation Problem](https://www.nber.org/papers/w10878){:target="_blank"}" (NBER Working Paper 10878, 2004), on the Bank of Japan's choices from the bubble to quantitative easing. Martin Sommer, "[Why Are Japanese Wages So Sluggish?](https://www.imf.org/en/Publications/WP/Issues/2016/12/31/Why-Are-Japanese-Wages-So-Sluggish-22906){:target="_blank"}" (IMF Working Paper 09/97, 2009), on pay and non-regular work.

{% include ft-charts-script.html %}
