---
title: "Takahashi Korekiyo's Reflation: How Japan Left the Depression"
seo_title: "Takahashi Korekiyo's Reflation of 1932: Japan's Recovery in Data"
date: 2029-02-20 15:00:00 +0100
last_modified_at: 2029-02-20
permalink: /articles/takahashi-korekiyo-reflation
excerpt: "Japan left gold on 13 December 1931, let the yen lose 42.1% against the dollar and borrowed from its own central bank. Output per person was above its level of 1929 by 1933, when the United States was 28.6% below it."
description: "Takahashi Korekiyo's reflation in data: the yen lost 42.1% against the dollar in 1932, output per person passed its 1929 level in 1933 and debt grew 60.7% in five years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Two years on the gold standard gave Japan falling prices and falling exports. A finance minister of 77 reversed the policy in a few months, and the hard part turned out to be stopping."
key_points:
  - "Consumer prices in Japan fell 21.1% between 1929 and 1931, the two years on the gold standard, and rose 8.2% in 1932, the first year off it."
  - "The yen lost 42.1% against the dollar between 1930 and 1932, and real GDP per person passed its level of 1929 in 1933, when the United States was 28.6% below it."
  - "Government debt grew 60.7% between 1931 and 1936 with the Bank of Japan taking the new bonds, and after the murder of Takahashi in February 1936 prices rose 53.6% in four years."
cover:
  image: /assets/images/articles/takahashi-korekiyo-reflation/cover.jpg
  alt: "Black and white photograph from 1932 of five Japanese ministers seated around a round table with telephones on it, four in dark suits and the bearded Takahashi Korekiyo in a kimono."
  credit: "Five ministers meet on relief for farmers and industry at the prime minister's residence in Tokyo, 17 June 1932, with finance minister Takahashi Korekiyo fourth from the left. Agence de presse Meurisse, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Japanese_cabinet_ministers_meeting_on_the_rural_and_commercial_crisis.jpg"
  position: "50% 45%"
  creator: "Agence de presse Meurisse"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 13 December 1931 Takahashi Korekiyo became finance minister of Japan for the fifth time and stopped the export of gold on the same day. He was 77, and consumer prices had fallen 21.1% in the two years before.

How did Japan get out of the Depression before the other large economies? It let the yen fall 42.1% against the dollar, cut interest rates and had the central bank lend to the government, all within a year. Real GDP per person was above its level of 1929 by 1933, when the United States was 28.6% below it. The three measures worked through prices, since debts are fixed in yen and become lighter when the price level rises again. The weak point was that nobody except the minister himself limited how much the government could borrow from the central bank. I follow prices, the yen, exports, output, debt and money from 1925 to 1940 with the yearly series of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"}.

## Prices Fell 21.1% in Two Years on Gold

Japan went back to the gold standard years after the United States and Britain. Finance minister Inoue Junnosuke cut the budget first and lifted the ban on gold exports in January 1930, at the parity of before the war of 49.845 US cents per yen. That rate was above the rate the yen had traded at, so Japanese goods became dearer abroad just when world trade started to shrink. Britain [had gone back at its old parity in 1925](/articles/churchill-gold-standard-1925), with the same effect on its exports. The consumer price level, with the change per year on the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1936-12-31")

# the index is a small number in these years: read it with eight decimals
prices = economics.get_consumer_price_index(period="yearly", rounding=8)["Japan"].astype(float)
prices.index = prices.index.astype(str)

level = (prices / prices.loc["1929"] * 100).loc["1925":"1936"]
change = prices.pct_change().loc["1925":"1936"]

fall_on_gold = prices.loc["1931"] / prices.loc["1929"] - 1
```
{% endcapture %}
{% include ft-chart.html id="tkr-prices" src="/assets/data/article-charts.json" label="Consumer price level in Japan per year with 1929 at 100, 1925 to 1936, and its change on the year before, 1925 to 1936" code=code_prices mcp="What was the yearly consumer price index of Japan from 1925 to 1936 according to the Global Macro Database, with 1929 set to 100, and by how much did it change in each year?" %}

**Consumer prices were 21.1% lower in 1931 than in 1929.** Most of that came in 1930, when they fell 18.1%. Japanese historians call these two years the Showa Depression, after the reign of the emperor.

A fall like that moves income from people who owe money to people who are owed it. A farmer who had borrowed against his land in 1929 paid the same yen back in 1931 out of a crop that fetched far fewer of them. Exports in yen were 43.2% lower in 1931 than in 1929.

The end came from outside. [Britain left the gold standard in September 1931](/articles/britain-leaves-gold-standard-1931), and investors sold yen for dollars on the expectation that Japan would follow. Inoue said the government would stay on gold, and the Bank of Japan raised its discount rate in October and again in November. The money kept leaving until the government fell in December.

## The Yen Lost 42.1% Against the Dollar

Takahashi took the opposite course on his first day. With gold exports banned the yen was free to fall, and he let it. The yen per dollar, with the yen per pound on the second tab and exports on the third:

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1936-12-31")

rates = economics.get_exchange_rates(period="yearly")[["Japan", "United Kingdom"]].astype(float)
rates.index = rates.index.astype(str)

yen_per_dollar = rates["Japan"].loc["1925":"1936"]
yen_per_pound = (rates["Japan"] / rates["United Kingdom"]).loc["1925":"1936"]

# what the yen was worth in dollars in 1932, against 1930
value_in_dollars = yen_per_dollar.loc["1930"] / yen_per_dollar.loc["1932"] - 1

exports = economics.get_exports()["Japan"].astype(float)
exports.index = exports.index.astype(str)
export_index = (exports / exports.loc["1929"] * 100).loc["1925":"1936"]
```
{% endcapture %}
{% include ft-chart.html id="tkr-yen" src="/assets/data/article-charts.json" label="Yen per US dollar and yen per pound sterling, average of the year, 1925 to 1936, and exports of Japan in yen with 1929 at 100, 1925 to 1936" code=code_yen mcp="What was the yearly exchange rate of Japan and the United Kingdom against the US dollar from 1925 to 1936 according to the Global Macro Database, and what were the exports of Japan in each of those years?" %}

**A dollar cost 3.51 yen on average in 1932 against 2.03 in 1930, so the yen was worth 42.1% less in dollars.** The fall took less than a year.

The yearly average hides the low. Masato Shizume, an economist at the Bank of Japan's research institute, gives 20 cents per yen for November 1932, against the 49.845 cents of the gold parity.

The government then decided that the yen had fallen far enough. From April 1933 the Yokohama Specie Bank, the official exchange bank, quoted the yen in sterling, which in effect pegged it to the pound. The second tab shows the level it was held at, about 17 yen per pound from 1934 against 9.88 in 1930.

Exports in yen were 2.4 times as high in 1936 as in 1931 and passed their level of 1929 in 1934. Part of that is the exchange rate itself, since the same bale of cotton cloth sold abroad brought in more yen. The series can't split that part from the larger volume.

## Output per Person Passed Its 1929 Level in 1933

The recovery started in the first year. Real GDP per person with 1929 at 100, next to four other economies, with Japanese unemployment on the second tab:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1938-12-31")

countries = ["Japan", "United States", "United Kingdom", "Germany", "France"]

gdp_per_person = economics.get_real_gross_domestic_product_per_capita()[countries].astype(float)
gdp_per_person.index = gdp_per_person.index.astype(str)

level = (gdp_per_person / gdp_per_person.loc["1929"] * 100).loc["1929":"1936"]
first_year_above_1929 = level.loc["1930":].gt(100).idxmax()

unemployment = economics.get_unemployment_rate(period="yearly")["Japan"].astype(float)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1930":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="tkr-output" src="/assets/data/article-charts.json" label="Real GDP per person with 1929 at 100 in Japan, the United States, the United Kingdom, Germany and France, 1929 to 1936, and unemployment in Japan as a share of the labour force, 1930 to 1938" code=code_output mcp="What was the real GDP per capita of Japan, the United States, the United Kingdom, Germany and France in each year from 1929 to 1936 according to the Global Macro Database, with 1929 set to 100?" %}

**Japanese real GDP per person was 9.5% below its level of 1929 in 1931 and 4.8% above it in 1933.** The United Kingdom passed its level of 1929 in 1934 and Germany in 1936. In that year American output per person was 4.6% below 1929 and French 17.6%.

Jobs followed. Unemployment in Japan was 6.8% in 1932 and 4.3% in 1936, on a count that missed many people in the countryside.

The order of the five countries follows the order in which they gave up gold. Britain left in 1931, three months before Japan, and the United States in 1933. France stayed until 1936 and had the worst decade of the five. What tightening too early does to such a recovery showed in [the American recession of 1937](/articles/recession-of-1937).

Economists disagree about which of Takahashi's three measures did the work. Dick Nanto and Shinji Takagi put the weight on the cheaper yen, and Myung Soo Cha on government spending. Shizume finds in the commodity futures prices of the time that the expected fall in prices turned into an expected rise when Japan left gold, and that the later news about the central bank's lending to the government changed little. My reading is that the exchange rate came first and the spending kept the recovery going. The data in this article shows the timing and can't separate the three.

## Debt Grew 60.7% and the Economy 42.2%

The spending was paid for with borrowing, and the lender was new. On 3 June 1932 the government asked parliament for a supplementary budget for the army in Manchuria and for relief works in the countryside, and Takahashi announced that the Bank of Japan would take the new bonds directly. The budget passed on 18 June and the Bank started on 25 November 1932. It also cut its discount rate three times that year, and the limit on banknotes not backed by gold went to 1 billion yen from 120 million. Government debt, GDP in yen and the monetary base, with the debt ratio on the second tab and long-term interest rates on the third:

{% capture code_debt %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1920-01-01", end_date="1936-12-31")

debt = economics.get_government_debt()["Japan"].astype(float)
gdp = economics.get_gross_domestic_product()["Japan"].astype(float)
monetary_base = economics.get_money_supply()["M0"]["Japan"].astype(float)

since_1931 = pd.DataFrame({"Government debt": debt, "GDP in yen": gdp, "Monetary base": monetary_base})
since_1931.index = since_1931.index.astype(str)
since_1931 = since_1931.loc["1931":"1936"] / since_1931.loc["1931"] * 100

debt_to_gdp = economics.get_government_debt_to_gdp_ratio()["Japan"].astype(float)
debt_to_gdp.index = debt_to_gdp.index.astype(str)
debt_to_gdp = debt_to_gdp.loc["1925":"1936"]

long_rate = economics.get_long_term_interest_rate(period="yearly")[["Japan", "United Kingdom"]].astype(float)
long_rate.index = long_rate.index.astype(str)
long_rate = long_rate.loc["1925":"1936"]
```
{% endcapture %}
{% include ft-chart.html id="tkr-debt" src="/assets/data/article-charts.json" label="Government debt, GDP in yen and the monetary base of Japan with 1931 at 100, 1931 to 1936, government debt as a share of GDP, 1925 to 1936, and the long-term interest rate in Japan and the United Kingdom, 1925 to 1936" code=code_debt mcp="What were the government debt, the gross domestic product, the M0 money supply, the government debt to GDP ratio and the long-term interest rate of Japan in each year from 1931 to 1936 according to the Global Macro Database?" %}

**Government debt was 60.7% higher in 1936 than in 1931, and GDP in yen 42.2% higher.** That is why the debt ratio moved so little. It went to 60.6% of GDP from 53.6% in five years of borrowing.

Under gold the ratio had risen faster with far less borrowing. It was 37.9% in 1929, and two years of falling prices shrank the GDP it is measured against.

The monetary base grew 37.4% in those five years, less than GDP in yen. So the central bank's lending did not flood the country with money while Takahashi was minister, and consumer prices rose 20.7% between 1931 and 1936, which left them 4.7% below their level of 1929.

The long-term interest rate fell to 3.97% in 1936 from 5.92% in 1931, a fall of 195 basis points. Shizume points out that it moved with the British rate, as you would expect of a currency pegged to the pound.

## After Takahashi Prices Rose 53.6% in Four Years

The arrangement had one brake, and it was the minister. For the budget of 1936 Takahashi's ministry tried to cut the deficit and the new bond issues, which set it against the army and the navy. Consumer prices per year, with debt and the monetary base on the second tab:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1930-01-01", end_date="1940-12-31")

# the change per year from the index, read with eight decimals
prices = economics.get_consumer_price_index(period="yearly", rounding=8)["Japan"].astype(float)
prices.index = prices.index.astype(str)
inflation = prices.pct_change().loc["1932":"1940"]
rise_1936_to_1940 = prices.loc["1940"] / prices.loc["1936"] - 1

debt = economics.get_government_debt()["Japan"].astype(float)
monetary_base = economics.get_money_supply()["M0"]["Japan"].astype(float)

since_1931 = pd.DataFrame({"Government debt": debt, "Monetary base": monetary_base})
since_1931.index = since_1931.index.astype(str)
since_1931 = since_1931.loc["1931":"1940"] / since_1931.loc["1931"] * 100
```
{% endcapture %}
{% include ft-chart.html id="tkr-after" src="/assets/data/article-charts.json" label="Change in consumer prices in Japan on the year before, 1932 to 1940, and government debt and the monetary base of Japan with 1931 at 100, 1931 to 1940" code=code_after mcp="What were the yearly consumer price index, the government debt and the M0 money supply of Japan in each year from 1931 to 1940 according to the Global Macro Database, and by how much did prices rise between 1936 and 1940?" %}

On 26 February 1936 a group of army officers murdered Takahashi at his home in Tokyo. He was 81. **Consumer prices were 53.6% higher in 1940 than in 1936.** They had needed the five years from 1931 to 1936 to rise 20.7%. In July 1937 Japan went to war with China, and in 1940 prices rose 16.3% in one year.

The second tab shows what paid for it. Government debt in 1940 was 2.8 times its level of 1936 and the monetary base 2.4 times. The Bank of Japan went on taking the bonds, and nobody was left in the cabinet to limit them. Shizume's verdict is that fiscal discipline under Takahashi rested on "his own capabilities and will", with no rule behind it. After the war Japan wrote the rule down in the Finance Law of 1947, which forbids the central bank to take bonds directly from the government.

## Then and Now: The Easing of 2013 Moved the Yen as Much and Prices Far Less

On 4 April 2013 the Bank of Japan announced that it would double the monetary base in two years to reach inflation of 2%. Ben Bernanke had pointed to the precedent ten years earlier, in a speech in Tokyo on 31 May 2003, where he said that Takahashi "brilliantly rescued Japan from the Great Depression". The yen per dollar from 2010 to 2019, with inflation on the second tab and both episodes side by side on the last two:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

modern = Economics(start_date="2008-01-01", end_date="2019-12-31")
interwar = Economics(start_date="1920-01-01", end_date="1936-12-31")

yen_per_dollar = modern.get_exchange_rates(period="yearly")["Japan"].astype(float)
inflation = modern.get_inflation_rate(period="yearly")["Japan"].astype(float)

# consumer prices in 2012 against 1998
long_run = Economics(start_date="1995-01-01", end_date="2012-12-31")
prices = long_run.get_consumer_price_index(period="yearly")["Japan"].astype(float)
prices.index = prices.index.astype(str)
fall_since_1998 = prices.loc["2012"] / prices.loc["1998"] - 1


def from_start(series, start, years=5):
    """A series set to 100 in its start year, by the number of years after it."""
    series = series.astype(float)
    series.index = series.index.astype(str)
    part = series.loc[str(start) : str(start + years)]
    part = part / part.iloc[0] * 100
    part.index = range(len(part))
    return part


gdp_in_yen = pd.DataFrame(
    {
        "From 1931": from_start(interwar.get_gross_domestic_product()["Japan"], 1931),
        "From 2012": from_start(modern.get_gross_domestic_product()["Japan"], 2012),
    }
)
monetary_base = pd.DataFrame(
    {
        "From 1931": from_start(interwar.get_money_supply()["M0"]["Japan"], 1931),
        "From 2012": from_start(modern.get_money_supply()["M0"]["Japan"], 2012),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="tkr-then-now" src="/assets/data/article-charts.json" label="Yen per US dollar, average of the year, 2010 to 2019, change in consumer prices in Japan on the year before, 2010 to 2019, and GDP in yen and the monetary base of Japan by years after 1931 and after 2012 with the start year at 100" code=code_then_now mcp="What were the yearly exchange rate against the US dollar, the inflation rate, the gross domestic product and the M0 money supply of Japan in each year from 2012 to 2019 according to the Global Macro Database?" %}

**A dollar cost 121.1 yen on average in 2015 against 79.8 in 2012, so the yen was worth 34.1% less in dollars.** That is close to the 42.1% of 1932.

Prices did far less with it. Inflation was highest in 2014, at 2.8%, and that figure holds a rise of the consumption tax to 8% from 5% in April. It was 0.5% in 2019.

The last two tabs put the two policies on one scale. Five years after 1931 GDP in yen was 42.2% higher, with a monetary base that had grown 37.4%. Five years after 2012 GDP in yen was 11.8% higher, and the monetary base was 3.5 times its starting level. So the central bank of 2013 created far more money for far less growth in yen.

My reading is that the starting point explains most of the difference. In 1931 the fall in prices was two years old and had one cause, a parity that was too high, and taking the cause away let prices return. In 2012 consumer prices were 3.9% below their level of 1998, a slow fall of 14 years, and the yen floated already, so there was no single mistake to undo. The Bank of Japan went on to [cap the ten-year yield in September 2016](/articles/yield-curve-control-japan). The data shows the two outcomes next to each other and does not prove why they differ.

For a country that tries to raise its price level on purpose, three series say most. The first is the exchange rate in the first year, since that is where both episodes started. The second is the monetary base next to government debt. Under Takahashi debt grew 60.7% and the base 37.4%, and from 1936 to 1940 both more than doubled. The third is who can refuse the government a loan, which no series shows. In 1936 that was one man of 81, and in the four years after him prices rose 53.6%.


### Data and method

**Source:** all series come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: the consumer price index and inflation, the exchange rate against the US dollar, exports, GDP, real GDP per person, unemployment, government debt in yen and as a share of GDP, the monetary base (M0) and the long-term interest rate. Japan, the United States, the United Kingdom, Germany and France from 1925 to 1940, and Japan again from 2010 to 2019.

**How the series is built:** the database joins national sources and earlier historical collections into one series per country. The price index and the exchange rate are averages of the year. Real GDP per person is GDP at constant prices divided by the population. Exports and GDP in yen are at the prices of each year.

**What I did to it:** the consumer price index is read with eight decimals, since its values in these years are small numbers that lose their precision at four. Prices, exports and output per person are set to 100 in 1929, and debt, GDP in yen and the monetary base to 100 in 1931, the last full year before the change of policy. Yen per pound is yen per dollar divided by pounds per dollar. The fall of the yen is the change in what one yen bought in dollars, between the yearly averages of 1930 and 1932, and between 2012 and 2015. I compare with 1930 because the database's average for 1931, 2.38 yen per dollar, is above the gold parity that held until December of that year. In the closing comparison year 0 is 1931 or 2012 and year 5 is 1936 or 2017.

**Limits:** Japanese national accounts of the 1930s are reconstructions. The estimates of Ohkawa, Takamatsu and Yamamoto that Shizume uses show real output growing 0.7% a year in 1930 and 1931, with the whole fall in prices, where this database shows output per person falling 9.5%. Both agree on the growth after 1931. The yearly price changes are calculated from the index, since the database's inflation series gives 10.4% for 1937 where its index gives 7.8%. I left out the database's figures for the Japanese budget and for exports as a share of GDP, since their level does not fit the GDP series. Unemployment misses the people who went back to the family farm. The dates, the parity, the low of the yen in November 1932, the discount rate cuts and the note limit come from Shizume's paper and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this source directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Masato Shizume, "[The Japanese Economy during the Interwar Period: Instability in the Financial System and the Impact of the World Depression](https://www.boj.or.jp/en/research/wps_rev/rev_2009/data/rev09e02.pdf){:target="_blank"}" (Bank of Japan Review 2009-E-2, 2009), a short overview from the Bank's research institute, with the dates used here. Myung Soo Cha, "[Did Takahashi Korekiyo Rescue Japan from the Great Depression?](https://doi.org/10.1017/S002205070300175X){:target="_blank"}" (Journal of Economic History, 2003), on the part of government spending. Masahiko Shibamoto and Masato Shizume, "[Exchange Rate Adjustment, Monetary Policy and Fiscal Stimulus in Japan's Escape from the Great Depression](https://doi.org/10.1016/j.eeh.2014.02.002){:target="_blank"}" (Explorations in Economic History, 2014), a later study of the three measures. Ben Bernanke, "[Some Thoughts on Monetary Policy in Japan](https://www.federalreserve.gov/boarddocs/speeches/2003/20030531/default.htm){:target="_blank"}" (speech in Tokyo, 31 May 2003).

{% include ft-charts-script.html %}
