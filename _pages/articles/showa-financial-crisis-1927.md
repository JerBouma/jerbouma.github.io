---
title: "The Showa Financial Crisis of 1927: Japan's Bank Panic"
seo_title: "Showa Financial Crisis of 1927: How Japan's Bank Panic Began"
date: 2036-12-02 15:00:00 +0100
last_modified_at: 2036-12-02
permalink: /articles/showa-financial-crisis-1927
excerpt: "In March 1927 Japan's finance minister told parliament that a Tokyo bank had failed when it had not. Within six weeks dozens of banks had closed and every bank in the country shut for two days, yet output grew by about 8% the year after."
description: "The Showa financial crisis of 1927: how a slip by Japan's finance minister set off bank runs, why the bad loans went back to the war boom and the 1923 earthquake, and what followed."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "On a spring afternoon in 1927 Japan's finance minister answered a question in parliament with news that was not yet true. The bank he named closed the next morning, and the doubts did not stop there."
cover:
  image: /assets/images/articles/showa-financial-crisis-1927/cover.jpg
  alt: "A crowd of men and women in coats and hats queues along a railing outside a brick bank building with barred windows, watched by a police officer, in a black and white photograph."
  credit: "Run on the Tokyo Nakano Bank during the Showa financial crisis, 1927, Asahi Shimbun, public domain in Japan (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Bank_run_at_T%C5%8Dky%C5%8D_Nakano_Bank_in_Sh%C5%8Dwa_financial_crisis_-_1927_-_Asahi_Shinbun.png"
  position: "50% 55%"
  creator: "Asahi Shimbun"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 14 March 1927 Kataoka Naoharu, Japan's finance minister, stood in the budget committee of the lower house and said that the Tokyo Watanabe Bank had failed around noon that day. It had not: the bank had found the money it needed that afternoon, and the news had not reached him.[^takeda] By the evening his own ministry knew the words could not be taken back, and the bank stayed closed the next morning so that it would not be run. Depositors at other small banks in Tokyo began to queue for their money, like the crowd on the cover of this article outside the Tokyo Nakano Bank.

Did one careless sentence bring down Japan's banks? It started the first runs. The bad loans behind them had been there for years, left over from the boom of the First World War and from the great earthquake of 1923, and the panic only spread across the country in April, when the largest of those loans went bad. The crisis closed dozens of banks and changed Japanese banking for good, yet the economy hardly paused. I follow it in the yearly series of the Global Macro Database for Japan, from 1914 to 1932, with output run on to 2025.

## Ten Years of Bad Loans

The First World War was a windfall for Japan. Europe stopped selling to Asia and needed ships and goods of its own, so Japanese trading houses, shipyards and mills grew at a pace they had never known. Many small banks lent freely to the firms of their own directors, and prices more than doubled. Then the boom ended in the crash of 1920, when the prices of silk, rice and shares fell and the war orders were gone. Prices kept falling for most of the decade:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1914-01-01", end_date="1932-12-31")

inflation = economics.get_inflation_rate(countries=["Japan"], period="yearly")

# a consumer price level from the yearly inflation rate, 1920 at 100
prices = (1 + inflation).cumprod()
prices = prices / prices.loc["1920"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sho-prices" src="/assets/data/article-charts.json" label="Consumer prices in Japan, yearly from 1914 to 1932, 1920 = 100" code=code_prices mcp="What was the yearly consumer price inflation of Japan from 1914 to 1932 in the Global Macro Database, and by how much did the price level fall from 1920 to 1927?" %}

**By 1927 prices in Japan were about a fifth lower than in 1920.**

When prices fall, every debt weighs more on the borrower. The firms that had grown fastest in the war, such as the trading house Suzuki Shoten in Kobe, could not pay back what they owed, and their banks kept them going with new loans rather than admit the losses.

On 1 September 1923 the Great Kanto earthquake destroyed much of Tokyo and Yokohama. To keep firms in the ruined region alive, the Bank of Japan took their unpaid bills, the "earthquake bills", off the banks, with the government promising to cover its losses. Many of the bills came from a few firms that had grown fast in the war and were in trouble anyway. By the end of 1926 more than half had been settled, but the Bank of Taiwan, which lent Suzuki Shoten most of its money, still held by far the largest pile, most of it tied to Suzuki.[^takeda]

## A Slip in Parliament, Then a Nationwide Run

In early 1927 the government asked parliament for two laws to settle the earthquake bills at last. The opposition attacked them as a rescue paid for by taxpayers for a few merchants with friends in the government. The lower house passed them in early March, and Kataoka made his slip a few days later, while the budget committee questioned him about rescuing banks in general. Runs followed at small banks, most of them in and around Tokyo, and about a dozen closed in the next two weeks. The first wave calmed once the upper house passed the laws.

The second wave was far worse. At the end of March the Bank of Taiwan stopped lending to Suzuki Shoten, which failed within days. Banks pulled their short-term loans to the Bank of Taiwan, and the government drew up an emergency decree to let the Bank of Japan lend it up to 200 million yen. On 17 April the Privy Council, the emperor's advisers, turned the decree down, and the cabinet of Wakatsuki Reijiro resigned. The next day the Bank of Taiwan suspended business, and three days later so did the Fifteenth Bank, one of the ten largest in the country and the bank of the imperial household.[^okazaki] By then every bank in Japan faced a queue. For a crisis of that size, Japan was on its own:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1918-01-01", end_date="1935-12-31")

crises = economics.get_banking_crisis()

# the number of countries in a banking crisis each year, Japan and Taiwan apart
window = crises.loc["1918":"1935"].fillna(0)
home = window[["Japan", "Taiwan"]].sum(axis=1)
others = window.drop(columns=["Japan", "Taiwan"]).sum(axis=1)
```
{% endcapture %}
{% include ft-chart.html id="sho-crises" src="/assets/data/article-charts.json" label="Countries in a banking crisis, yearly from 1918 to 1935" code=code_crises mcp="In which years between 1918 and 1935 was each country in a banking crisis according to the Global Macro Database, and which countries were in one in 1927?" %}

**In 1927 the database marks only two places in a banking crisis: Japan and its colony Taiwan.**

The rest of the world was calm. Europe and the United States were still in the good years before the crash of 1929, and the great banking crisis of 1931, when 16 countries were in trouble at once ([how that began in Vienna](/articles/european-banking-crisis-1931)), was four years away. Japan's crisis grew out of its own bad loans, with no world slump behind it.

It was also not the first. The database marks six Japanese banking crises between 1871 and 1920, the last of them in the crash that ended the war boom. The next one did not come until 1990, when the bubble in land and shares burst ([the story of that bubble](/articles/japan-bubble-economy-1989)), and after 2001 it marks none up to 2025.

## The Central Bank Kept Paying Out

The new prime minister, Tanaka Giichi, brought back Takahashi Korekiyo as finance minister, a man who had held the post three times before. He asked the emperor for an emergency decree that let banks put off their payments, and he had every bank in the country close for two days so that the decree could be put in place.[^takeda] This time the Privy Council said yes. The Bank of Japan, meanwhile, lent day after day so that the banks could pay out, and its loans to them doubled in April. It ran so short of notes that it brought out old ones meant to be burned, and printed 200-yen notes with the back left blank. The cash went straight into circulation:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1932-12-31")

money = economics.get_money_supply(countries=["Japan"])
rate = economics.get_short_term_interest_rate(countries=["Japan"], gmdb_source=True)

# base money (M0) and broad money (M2) with 1926 at 100
money = money / money.loc["1926"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sho-money" src="/assets/data/article-charts.json" label="Base money and broad money of Japan, 1926 = 100, and the short-term interest rate, yearly from 1920 to 1932" code=code_money mcp="What were the money supply (M0 and M2) and the short-term interest rate of Japan in each year from 1920 to 1932 in the Global Macro Database?" %}

**Base money had shrunk for three years, and in 1927 it rose by about 6%.**

Walter Bagehot had written down the rule in London half a century earlier: in a panic, a central bank should lend freely against good collateral. When the banks reopened, depositors could see that the money was there, and the panic calmed.

Not everyone got their money back. The banks that had already closed kept their deposits frozen until the end of the year, and several of them never paid back much more than half.[^takeda] The panic also ended the high interest rates of the early 1920s: with the weak banks gone, the short-term rate fell from almost 9% to about 7% within two years.

## Fewer Banks, and Output Kept Growing

A bank panic is usually followed by a slump, as banks stop lending and firms stop investing. In Japan in 1927 that did not happen:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product(countries=["Japan"], inflation_adjusted=True, gmdb_source=True)

# real GDP with 1926 at 100
gdp = gdp / gdp.loc["1926"] * 100
```
{% endcapture %}
{% include ft-chart.html id="sho-output" src="/assets/data/article-charts.json" label="Real GDP of Japan, yearly from 1920 to 1932 and from 1920 to 2025, 1926 = 100" code=code_output mcp="What was the real GDP of Japan in each year from 1920 to 2025 in the Global Macro Database, with 1926 set to 100, and how did it change in 1927 and 1928?" %}

**Output still grew a little in 1927, and by about 8% in 1928.**

The money that left the small banks stayed in Japan. It went to the post office savings banks, which held almost a third more at the end of 1927, and to the large banks of the zaibatsu, the family groups that owned large parts of Japanese industry.[^takeda] The crisis left Mitsui, Mitsubishi and Sumitomo stronger than ever. Suzuki Shoten was wound up, and the firms around it, Kobe Steel among them, had to be rebuilt on their own.

The government also changed the rules. A new Bank Law, in force from 1928, made every ordinary bank a joint-stock company with at least one million yen in capital, and gave the small ones seven years to get there.[^okazaki] They merged or closed. Japan had about 1,400 ordinary banks at the end of 1926 and fewer than 800 four years later.[^takeda] The slump that did come, in 1930, had another cause: the return to the gold standard that January, which I wrote about in [the story of Takahashi's reflation](/articles/takahashi-korekiyo-reflation).

Measured from the year of the panic, the economy grew a long way. In 2025 Japan's real output was about 28 times its level of 1927.

## Then and Now: The Bank Failures of 1997 Were Followed by Years of Stagnation

Seventy years later Japan went through another bank panic, with a very different outcome. The bubble of the late 1980s had left the banks with bad loans to property developers, and for years they kept those loans on their books. In November 1997 it caught up with them. A mid-sized broker, Sanyo Securities, failed at the start of the month, the Hokkaido Takushoku Bank two weeks later, and then Yamaichi Securities, one of the four largest brokers, which had hidden losses off its books. Depositors queued at regional banks, and the finance minister and the governor of the Bank of Japan put out a joint statement that every deposit was safe.[^nakaso] Lined up from each crisis year:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="2005-12-31")

gdp = economics.get_gross_domestic_product(countries=["Japan"], inflation_adjusted=True, gmdb_source=True)
inflation = economics.get_inflation_rate(countries=["Japan"], period="yearly")

# seven years from each crisis year, with the crisis year at 100
side_gdp = pd.DataFrame(
    {
        "From 1927": (gdp.loc["1927":"1933", "Japan"] / gdp.loc["1927", "Japan"] * 100).values,
        "From 1997": (gdp.loc["1997":"2003", "Japan"] / gdp.loc["1997", "Japan"] * 100).values,
    },
    index=range(7),
)
```
{% endcapture %}
{% include ft-chart.html id="sho-then" src="/assets/data/article-charts.json" label="Real GDP and consumer prices of Japan by years from the banking crises of 1927 and 1997, crisis year = 100" code=code_then mcp="What were the real GDP and the yearly consumer price inflation of Japan from 1927 to 1933 and from 1997 to 2003 in the Global Macro Database?" %}

**A year after the panic of 1927 output was about 8% higher. A year after the failures of 1997 it was about 2% lower.**

Both times the Bank of Japan lent on a large scale, and both times the panic itself passed. The difference is in what happened to the bad loans. In 1927 the weak banks were shut or merged within a few years and their losses taken, if harshly, by depositors and owners. After 1997 many of the bad loans stayed on the books for years more, and prices drifted down for most of the next decade. Prices fell much further after 1927, but most of that came in 1930, after the return to gold. That is my reading: both paths also run into other events, the return to gold after 1927 and the Asian financial crisis after 1997, so the data shows what came after each crisis, not what caused it.

For a professional, the panic of 1927 shows how long the strain can build before anyone runs to a bank: in Japan it took most of a decade. The series I would watch are the ones that show it building: falling prices that make old debts heavier, loans that a bank keeps rolling over to a single borrower, and deposits moving from small banks to large ones.

[^takeda]: [Haruhito Takeda, "Financial Crisis", lecture 8 of Contemporary Economic History of Japan, University of Tokyo OpenCourseWare, 2004](https://ocw.u-tokyo.ac.jp/lecture_files/eco_04/8/notes/en/CEHJ-8.pdf){:target="_blank"}
[^okazaki]: [Tetsuji Okazaki and Kazuki Yokoyama, "Measuring the Extent and Implications of Director Interlocking in the Pre-war Japanese Banking Industry", ADB Institute Research Paper 39, July 2002](https://www.adb.org/sites/default/files/publication/157172/adbi-rp39.pdf){:target="_blank"}
[^nakaso]: [Hiroshi Nakaso, "The financial crisis in Japan during the 1990s: how the Bank of Japan responded and the lessons learnt", BIS Papers No 6, October 2001](https://www.bis.org/publ/bppdf/bispap06.htm){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for Japan's yearly consumer price inflation, real GDP, money supply (M0 and M2) and short-term interest rate, 1914 to 2025, and for the banking crisis years of every country in it, 1870 to 2025.

**How the series is built:** the prewar series for Japan are estimates rebuilt by economic historians from the statistics of the time. The banking crisis series marks each year of each country as a crisis year or not; it says nothing about how deep a crisis was. The counts of banks and deposits in the text come from the sources in the notes, not from the database.

**What I did to it:** I built a consumer price level from the yearly inflation rate, with 1920 at 100, and set real GDP and money to 100 in 1926, the last year before the panic. For the crises chart I counted the countries in a banking crisis each year, with Japan and its colony Taiwan apart. For the comparison with 1997 I lined up seven years from each crisis year, with the crisis year at 100.

**Limits:** yearly data cannot show the weeks of March and April 1927, and the effect of the panic on output cannot be told apart from everything else that happened in those years. The paths after 1927 and 1997 both run into other shocks, the return to gold of January 1930 and the Asian financial crisis of 1997 and 1998.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Haruhito Takeda, "[Financial Crisis](https://ocw.u-tokyo.ac.jp/lecture_files/eco_04/8/notes/en/CEHJ-8.pdf){:target="_blank"}" (University of Tokyo lecture notes, 2004), on the weeks of the panic day by day. Tetsuji Okazaki and Kazuki Yokoyama, "[Measuring the Extent and Implications of Director Interlocking in the Pre-war Japanese Banking Industry](https://www.adb.org/sites/default/files/publication/157172/adbi-rp39.pdf){:target="_blank"}" (ADB Institute, 2002), on the "organ banks" that lent to their own directors' firms. Hiroshi Nakaso, "[The financial crisis in Japan during the 1990s](https://www.bis.org/publ/bppdf/bispap06.htm){:target="_blank"}" (BIS Papers No 6, 2001), on how the Bank of Japan handled the failures of 1997.

{% include ft-charts-script.html %}
