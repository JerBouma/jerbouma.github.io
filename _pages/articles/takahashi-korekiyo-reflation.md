---
title: "Takahashi Korekiyo's Reflation: How Japan Left the Depression"
seo_title: "Takahashi Korekiyo's Reflation of 1932: Japan's Recovery in Data"
date: 2033-07-26 15:00:00 +0200
last_modified_at: 2031-04-22
permalink: /articles/takahashi-korekiyo-reflation
excerpt: "In 1931 a finance minister of 77 took Japan off gold and out of the Depression before any other large economy, with a central bank that lent to the government and only Takahashi himself to limit how much."
description: "Takahashi Korekiyo's reflation in data: the yen lost 42.1% against the dollar in 1932, output per person passed its 1929 level in 1933 and debt grew 60.7% in five years."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Late in 1931 Japan had spent two years on the gold standard, with falling prices, ruined farmers and money leaving the country. Then an old finance minister came back to office."
cover:
  image: /assets/images/articles/takahashi-korekiyo-reflation/cover.jpg
  alt: "Black and white photograph from 1932 of five Japanese ministers seated around a round table with telephones on it, four in dark suits and the bearded Takahashi Korekiyo in a kimono."
  credit: "Five ministers meet on relief for farmers and industry at the prime minister's residence in Tokyo, 17 June 1932, with finance minister Takahashi Korekiyo fourth from the left. Agence de presse Meurisse, Bibliothèque nationale de France, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Japanese_cabinet_ministers_meeting_on_the_rural_and_commercial_crisis.jpg"
  position: "50% 45%"
  creator: "Agence de presse Meurisse"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 1931 Japan was two years into a deep slump. Prices had fallen steeply for two years and farmers could not pay back what they had borrowed. Since the autumn, money had also been leaving the country week after week. On 13 December the government fell, and Takahashi Korekiyo, a man of 77 who had held the post four times before, became finance minister again. On his first day he stopped the export of gold.

What followed is one of the few stories of the Great Depression in which a country got out early, and also one with a dark ending. Takahashi let the currency fall, cut interest rates and had the central bank lend to the government, all within his first year. What did each of those steps do, and what happened when the man who controlled them was gone? I follow prices, the yen, output, debt and money in Japan from 1925 to 1940 with the yearly series of the Global Macro Database.

## A Return to Gold at the Old Rate

Japan went back to the gold standard, under which a currency can be swapped for a fixed amount of gold, years after the United States and Britain. Finance minister Inoue Junnosuke cut government spending first and then, in January 1930, tied the yen to gold again at the rate it had before the First World War. That rate was higher than the yen had been worth in the years before, so Japanese goods became dearer abroad just when world trade started to shrink. Britain [had made the same choice in 1925](/articles/churchill-gold-standard-1925), with the same effect on its exports. Prices in the shops answered within the year:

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

**In two years on gold, prices in Japan fell by about a fifth.**

Japanese historians call this the Showa Depression, after the reign of the emperor. A fall in prices like that moves wealth from the people who owe money to the people who are owed it. A farmer who had borrowed against his land in 1929 still owed the same number of yen two years later, but his rice and his silk now fetched far fewer of them.

The end came from outside. In September 1931 [Britain left the gold standard](/articles/britain-leaves-gold-standard-1931), and investors started to sell yen for dollars, since they expected Japan to follow and the yen to lose value. Inoue said Japan would stay on gold, and the Bank of Japan raised its interest rate twice that autumn to keep the money in the country. The money kept leaving until the government fell.

## Takahashi Let the Yen Fall

Takahashi took the opposite course. With gold no longer leaving the country, nothing held the yen up, and he did not try. From then on the market set its price:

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

**Within a year the yen lost about two fifths of its value against the dollar.**

At its low, late in 1932, a yen bought about 20 American cents. At the old gold rate it had been worth almost 50. The government then decided that the yen had fallen far enough. From the spring of 1933 the official exchange bank, the Yokohama Specie Bank, quoted the yen in pounds, which in effect tied it to sterling at the new and much lower rate.

For exporters this was a gift. Japanese cotton cloth and other goods became cheap abroad, and exports in yen passed their level of 1929 within three years. Part of that rise is simply the exchange rate, since the same bale of cloth sold abroad now brought home more yen, and the data can't tell how much was more goods and how much a better price.

## Japan Was the First to Recover

The recovery started almost at once. Output per person, the amount the economy produces for each inhabitant after taking out the rise in prices, tells it best:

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

**By 1933 Japanese output per person was back above its level of 1929, while American output per person was still more than a quarter below its own.**

Britain needed a year longer and Germany three. Broadly, the countries that gave up gold early recovered sooner. Britain left in 1931, three months before Japan, and the United States in 1933. France held on to gold until 1936 and had the worst decade of them all. What happens when a recovery like this is cut short too early showed later in [the American recession of 1937](/articles/recession-of-1937).

Economists still disagree about which of Takahashi's measures did the most. Some put the weight on the cheap yen, others on the government spending that came next.[^cha] Masato Shizume, an economist at the Bank of Japan, finds that markets stopped expecting prices to fall when Japan left gold, and that the news of the central bank's lending later changed those expectations little.[^shizume] My reading is that the exchange rate came first and the spending kept the recovery going, but the yearly data only shows the timing and can't separate the measures.

## The Central Bank Lent to the Government

The spending was paid for with borrowing, and the lender was new. In the summer of 1932 the government asked parliament for an extra budget, for the army in Manchuria, which Japan had occupied the year before, and for public works in the poor countryside. Takahashi announced that the Bank of Japan would buy the new government bonds directly, instead of the government selling them to banks and the public, and the Bank started doing so at the end of that year. It also cut its interest rate three times in 1932 and was allowed to print far more banknotes without gold behind them. The debt grew quickly, and the economy in yen grew with it:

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

**Government debt rose by about three fifths in five years, but the economy measured in yen grew by about two fifths, so compared with the size of the economy the debt rose only a little.**

The economy measured in yen grows with more output and with higher prices, and after 1931 both went up. On gold it had been the other way round. The government borrowed far less, but falling prices shrank the economy that the debt is measured against, so compared with the economy the debt grew faster.

The central bank's lending did not flood the country with money either. The monetary base, the notes and coins in circulation plus the money banks keep at the central bank, grew more slowly than the economy in yen while Takahashi was minister. Prices rose, but slowly enough that in 1936 they were still a little below their level of 1929. Long-term interest rates fell over the same years, much as they did in Britain, as you would expect with a yen tied to the pound.

## The Brake Was One Man

Nothing in the arrangement limited how much the government could borrow from its central bank, except the finance minister himself. For the budget of 1936 his ministry tried to cut the deficit and the new bonds, which set him against the army and the navy and their ever larger demands. On 26 February 1936 a group of young army officers broke into his home in Tokyo and murdered him, as part of an attempted coup. He was 81. Prices tell what came after:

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

**In the four years after his death prices rose by more than half.**

In the five years before, they had risen by about a fifth. In the summer of 1937 Japan went to war with China, and from then on the Bank of Japan went on buying government bonds with nobody in the cabinet left to limit the borrowing. Debt and money both more than doubled by 1940.

Shizume's verdict is that discipline under Takahashi rested on "his own capabilities and will", with no rule behind it.[^shizume-will] After the war Japan wrote that rule down. Its Finance Law of 1947 forbids the central bank to buy bonds straight from the government.

## Then and Now: In 2013 the Yen Fell as Far and Prices Barely Moved

Some seventy years later Japan again had prices that would not rise, and Takahashi became a model. In a speech in Tokyo in 2003, Ben Bernanke, then a governor of the Federal Reserve, said Takahashi had "brilliantly rescued Japan from the Great Depression".[^bernanke] In April 2013 the Bank of Japan announced it would double the monetary base in two years to bring inflation up to 2%. The yen fell almost as hard as it had in 1932:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

modern = Economics(start_date="2008-01-01", end_date="2025-12-31")
interwar = Economics(start_date="1920-01-01", end_date="1936-12-31")

yen_per_dollar = modern.get_exchange_rates(period="yearly")["Japan"].astype(float)
yen_per_dollar.index = yen_per_dollar.index.astype(str)
yen_per_dollar = yen_per_dollar.loc["2010":"2019"]

inflation = modern.get_inflation_rate(period="yearly")["Japan"].astype(float)
inflation.index = inflation.index.astype(str)
inflation_to_2025 = inflation.loc["2010":"2025"]
inflation = inflation.loc["2010":"2019"]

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
{% include ft-chart.html id="tkr-then-now" src="/assets/data/article-charts.json" label="Yen per US dollar, average of the year, 2010 to 2019, change in consumer prices in Japan on the year before, 2010 to 2019 and 2010 to 2025, and GDP in yen and the monetary base of Japan by years after 1931 and after 2012 with the start year at 100" code=code_then_now mcp="What were the yearly exchange rate against the US dollar, the gross domestic product and the M0 money supply of Japan in each year from 2012 to 2019, and the inflation rate of Japan in each year from 2010 to 2025, according to the Global Macro Database?" %}

**Between 2012 and 2015 the yen lost about a third of its value against the dollar, close to its fall of 1932.**

This time the fall in the yen moved prices far less. Inflation peaked in 2014, the year the consumption tax was raised, and was back at half a percent by 2019. The central bank also created far more money than in the 1930s. Five years after 2012 the monetary base was three and a half times as large. Under Takahashi it had grown by a little more than a third in five years.

My reading is that the starting point explains most of the difference. In 1931 the steep fall in prices was about two years old and had one clear cause, a gold rate that was too high. Taking that rate away let prices recover. In 2012 prices had been sliding slowly for some fourteen years and the yen already floated, so there was no single mistake to undo. The Bank of Japan went on to [cap the ten-year yield in September 2016](/articles/yield-curve-control-japan). The data puts the two outcomes next to each other and doesn't prove why they differ.

Inflation came back only when prices rose around the world. In 2022, the year energy and food became dearer after Russia's invasion of Ukraine, inflation in Japan went above 2% for the first time since the tax rise of 2014, and it stayed above it for four years. In 2025 it was 3.2%.

For a country that tries to raise its prices on purpose, I would watch three things. The first is the exchange rate in the first year, since that is where both episodes started. The second is the monetary base next to government debt. Under Takahashi the debt grew faster than the money, and in the years after him both more than doubled. The third is who can refuse the government a loan, which no series shows.

[^shizume]: [Masato Shizume, The Japanese Economy during the Interwar Period, Bank of Japan Review, 2009, section V](https://www.boj.or.jp/en/research/wps_rev/rev_2009/data/rev09e02.pdf){:target="_blank"}
[^cha]: [Myung Soo Cha, Did Takahashi Korekiyo Rescue Japan from the Great Depression?, Journal of Economic History, 2003](https://doi.org/10.1017/S002205070300175X){:target="_blank"}
[^shizume-will]: [Masato Shizume, The Japanese Economy during the Interwar Period, Bank of Japan Review, 2009, section VII](https://www.boj.or.jp/en/research/wps_rev/rev_2009/data/rev09e02.pdf){:target="_blank"}
[^bernanke]: [Ben Bernanke, Some Thoughts on Monetary Policy in Japan, speech in Tokyo, 31 May 2003](https://www.federalreserve.gov/boarddocs/speeches/2003/20030531/default.htm){:target="_blank"}

### Data and method

**Source:** all series come from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen), yearly: the consumer price index and inflation, the exchange rate against the US dollar, exports, GDP, real GDP per person, unemployment, government debt in yen and as a share of GDP, the monetary base (M0) and the long-term interest rate. Japan, the United States, the United Kingdom, Germany and France from 1925 to 1940, and Japan again from 2010 to 2019, with inflation to 2025.

**How the series is built:** the database joins national sources and earlier historical collections into one series per country. The price index and the exchange rate are averages of the year. Real GDP per person is GDP at constant prices divided by the population. Exports and GDP in yen are at the prices of each year.

**What I did to it:** the consumer price index is read with eight decimals, since its values in these years are small numbers that lose their precision at four. Prices, exports and output per person are set to 100 in 1929, and debt, GDP in yen and the monetary base to 100 in 1931, the last full year before the change of policy. Yen per pound is yen per dollar divided by pounds per dollar. The fall of the yen is the change in what one yen bought in dollars, between the yearly averages of 1930 and 1932, and between 2012 and 2015. I compare with 1930 because the database's average for 1931, 2.38 yen per dollar, is above the gold parity that held until December of that year. In the closing comparison year 0 is 1931 or 2012 and year 5 is 1936 or 2017.

**Limits:** Japanese national accounts of the 1930s are reconstructions. The estimates of Ohkawa, Takamatsu and Yamamoto that Shizume uses show real output growing 0.7% a year in 1930 and 1931, with the whole fall in prices, where this database shows output per person falling 9.5%. Both agree on the growth after 1931. The yearly price changes are calculated from the index, since the database's inflation series gives 10.4% for 1937 where its index gives 7.8%. I left out the database's figures for the Japanese budget and for exports as a share of GDP, since their level does not fit the GDP series. Unemployment misses the people who went back to the family farm. The dates, the parity, the low of the yen in November 1932, the discount rate cuts and the note limit come from Shizume's paper and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this source directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Masato Shizume, "[The Japanese Economy during the Interwar Period: Instability in the Financial System and the Impact of the World Depression](https://www.boj.or.jp/en/research/wps_rev/rev_2009/data/rev09e02.pdf){:target="_blank"}" (Bank of Japan Review 2009-E-2, 2009), a short overview from the Bank's research institute, with the dates used here. Myung Soo Cha, "[Did Takahashi Korekiyo Rescue Japan from the Great Depression?](https://doi.org/10.1017/S002205070300175X){:target="_blank"}" (Journal of Economic History, 2003), on the part of government spending. Masahiko Shibamoto and Masato Shizume, "[Exchange Rate Adjustment, Monetary Policy and Fiscal Stimulus in Japan's Escape from the Great Depression](https://doi.org/10.1016/j.eeh.2014.02.002){:target="_blank"}" (Explorations in Economic History, 2014), a later study of the three measures. Ben Bernanke, "[Some Thoughts on Monetary Policy in Japan](https://www.federalreserve.gov/boarddocs/speeches/2003/20030531/default.htm){:target="_blank"}" (speech in Tokyo, 31 May 2003).

{% include ft-charts-script.html %}
