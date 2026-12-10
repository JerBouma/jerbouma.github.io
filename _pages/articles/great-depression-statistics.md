---
title: "Great Depression Statistics: Output, Prices and Jobs"
date: 2028-05-23 15:00:00 +0200
last_modified_at: 2028-05-23
permalink: /articles/great-depression-statistics
excerpt: "Between 1929 and 1933 the output per person of the United States fell 28.6%, consumer prices fell 27.2% and unemployment went to 24.9% from 3.2%. Output was back in 1939, jobs and prices in 1943."
description: "Great Depression statistics for the United States: output per person down 28.6% from 1929 to 1933, prices down 27.2%, unemployment at 24.9%, and the recovery."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The depression of the 1930s is remembered for its unemployment. The fall in prices explains why it went so deep, and why the countries that stayed on gold fell longest."
key_points:
  - "The output per person of the United States fell 28.6% between 1929 and 1933 and passed its level of 1929 again in 1939. GDP in dollars fell 45.3%."
  - "Consumer prices fell 27.2% between September 1929 and March 1933 and the money supply fell 33.5%. Unemployment averaged 24.9% in 1933, against 3.2% in 1929."
  - "British output per person, off gold from September 1931, never fell more than 6.6% below 1929. Dutch output per person, on gold until 1936, was 30.9% below it. After 2007 prices in the United States fell in one year only, by 0.3%, and output per person fell 4.2%."
cover:
  image: /assets/images/articles/great-depression-statistics/cover.jpg
  alt: "Black-and-white photograph of a long line of men in coats, hats and caps on a New York pavement, the first of them holding out plates to two men handing out food from a doorway."
  credit: "Breadline in New York City, about February 1932, Franklin D. Roosevelt Library, National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Depression,_Breadlines-long_line_of_people_waiting_to_be_fed,_New_York_City,_in_the_absence_of_substantial_government..._-_NARA_-_196506.tif"
  position: "50% 35%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1933 the unemployment rate of the United States averaged 24.9%. Four years earlier, in 1929, it had been 3.2%.

How deep was the Great Depression, and how long did the way back take? Between 1929 and 1933 output per person fell 28.6%, consumer prices fell 27.2% and GDP measured in dollars fell 45.3%. Output per person was back at its level of 1929 in 1939, and unemployment and prices followed in 1943. Of these numbers the fall in prices matters most for understanding the rest, because a debt stays the same in dollars when prices and incomes fall, and whoever owes it has to cut spending to keep paying. I follow output, prices and jobs with the yearly figures of the Global Macro Database from 1925 to 1945 and the monthly consumer prices in Robert Shiller's data, and set the United States next to the United Kingdom, France and the Netherlands.

## Output per Person Fell 28.6% in Four Years

The fall in output took four years and was largest in the third. Real GDP per person, which is what the economy produces at constant prices divided by the population, fell 9.5% in 1930, 7.1% in 1931, 13.5% in 1932 and another 1.8% in 1933. Output per person from 1925 to 1945, with the split of GDP in dollars into volume and prices in the second tab:

{% capture code_output %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])
per_person.index = per_person.index.astype(str)
per_person = per_person["United States"].astype(float)

# output per person with 1929 at 100, and its change per year
indexed = (per_person / per_person.loc["1929"] * 100).loc["1925":"1945"]
change = per_person.pct_change().loc["1930":"1939"]
growth_1933_1937 = (per_person.loc["1937"] / per_person.loc["1933"]) ** (1 / 4) - 1

# GDP in dollars, its volume and its price level, with 1929 at 100
dollars = economics.get_gross_domestic_product(countries=["United States"])
dollars.index = dollars.index.astype(str)
volume = economics.get_gross_domestic_product(countries=["United States"], inflation_adjusted=True)
volume.index = volume.index.astype(str)

split = pd.DataFrame({
    "GDP in dollars": dollars["United States"].astype(float),
    "Real GDP": volume["United States"].astype(float),
})
split["Price level"] = split["GDP in dollars"] / split["Real GDP"]
split = split.loc["1929":"1941"]
split = split / split.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-output" src="/assets/data/article-charts.json" label="Real GDP per person of the United States, 1925 to 1945, and GDP in dollars, real GDP and the price level, 1929 to 1941, all with 1929 at 100" code=code_output mcp="According to the Global Macro Database, what was the real GDP per capita of the United States in each year from 1929 to 1939, and in which year was it first above its level of 1929 again?" %}

**In 1933 the output per person of the United States was 28.6% below 1929, and it took until 1939 to pass that level again.** The recovery itself was quick. Between 1933 and 1937 output per person grew 8.7% a year, and in 1937 it stood at 99.7 with 1929 at 100.

Then output per person fell 4.1% in 1938. The Federal Reserve's own history puts that [recession of 1937 to 1938](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"} down to policy: the central bank had doubled the reserves banks had to hold, the Treasury kept incoming gold out of the money supply and a new payroll tax started in 1937.

Measured in dollars the depression was far deeper, because prices fell along with the volume. GDP in dollars was 45.3% lower in 1933 than in 1929, of which 26.3% was volume and 25.8% was the price level. That split also dates the recovery in three ways. Total real GDP was back in 1936 and output per person in 1939, since the population had grown in between. GDP in dollars took until 1941.

## Prices Fell 27.2% and Debts Stayed the Same

Consumer prices fell for three and a half years. On yearly averages they dropped 8.9% in 1931 and 10.3% in 1932. The monthly consumer price index, with the money supply in the second tab:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# monthly consumer prices with September 1929 at 100
consumer_prices = shiller["Consumer Price Index"].astype(float)
indexed = (consumer_prices / consumer_prices.loc["1929-09"] * 100).loc["1925-01":"1941-12"]
low = indexed.loc["1929-09":].agg(["min", "idxmin"])

# what a debt fixed in dollars weighed in goods at the low, and the long-term interest rate
real_debt = consumer_prices.loc["1929-09"] / consumer_prices.loc["1933-03"] - 1
long_rate = shiller["Long Interest Rate"].astype(float).loc["1929-09":"1933-03"].agg(["min", "max"])

# yearly change in consumer prices
inflation = economics.get_inflation_rate(countries=["United States"], period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1925":"1941"]

# the money supply and the monetary base with 1929 at 100
money = economics.get_money_supply(countries=["United States"])
money.index = money.index.astype(str)
money.columns = [column[0] for column in money.columns]
money = money.loc["1925":"1941", ["M2", "M0"]].astype(float)
money = money / money.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-prices" src="/assets/data/article-charts.json" label="Consumer prices of the United States, monthly, 1925 to 1941, with September 1929 at 100, and the money supply M2 and the monetary base M0 with 1929 at 100" code=code_prices mcp="According to Robert Shiller's US stock market data, what was the US consumer price index in September 1929 and in March 1933, and by how much did it fall between those two months?" %}

**In March 1933 consumer prices were 27.2% below September 1929, so a debt fixed in dollars weighed 37.3% more in goods.** For the economy as a whole the weight grew faster than that, because income in dollars fell by more than prices. A debt that stayed the same against an income that followed GDP in dollars was 83% larger as a share of that income in 1933.

Interest gave no relief either. The long-term interest rate in Shiller's data stayed between 3.3% and 3.7% through these years, and with prices falling 10% a year that is a real rate of about 14%.

The money tab shows where the fall in prices came from. The money supply M2, the currency and bank deposits held by the public, was 33.5% lower in 1933 than in 1929. The monetary base, which is the part the central bank creates, rose 20.1% over the same years. The banks account for the difference. Depositors took their money out as cash, banks that survived held on to reserves, and many banks failed, which the Federal Reserve's history describes in its [account of the depression](https://www.federalreservehistory.org/essays/great-depression){:target="_blank"}. So the central bank added money and the amount the public could spend shrank by a third all the same.

Prices took as long as jobs to come back. In December 1941 the index was 10.4% below September 1929, and the yearly average passed its level of 1929 in 1943.

## One in Four Workers Had No Job in 1933

Unemployment followed output down with little delay. The rate went to 8.7% in 1930, 15.9% in 1931 and 23.6% in 1932. The yearly unemployment rate from 1925 to 1945:

{% capture code_jobs %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True)
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"].astype(float).loc["1925":"1945"]

rise = unemployment.loc["1933"] - unemployment.loc["1929"]
years_above_14 = unemployment[unemployment > 0.14].index
first_below_1929 = unemployment[(unemployment.index > "1929") & (unemployment < unemployment.loc["1929"])].index[0]
```
{% endcapture %}
{% include ft-chart.html id="dep-jobs" src="/assets/data/article-charts.json" label="Unemployment rate of the United States, yearly average, 1925 to 1945" code=code_jobs mcp="According to the Global Macro Database, what was the yearly unemployment rate of the United States in each year from 1929 to 1943, and in which year was it highest?" %}

**The unemployment rate averaged 24.9% in 1933, which is 21.7 percentage points above the 3.2% of 1929.**

It then came down far more slowly than output went up. From 1931 to 1940 the rate was above 14% in every year. Its lowest point in that decade was 14.3% in 1937, and the recession of 1938 took it back to 19.0%.

Setting that next to the output figures shows how incomplete the recovery of 1937 was. Output per person was within 0.3% of 1929 in that year, and the unemployment rate was more than four times as high as in 1929. The economy made the same amount per head of the population with a much smaller share of the people who wanted work. The labour force had grown and each worker produced more, so getting back to the old level of output was not enough to get back to the old level of employment.

The rate fell below 10% in 1941 and below its level of 1929 in 1943, at 1.9%, when the country was at war and millions of men were in the armed forces.

## The Countries That Left Gold First Recovered First

The depression reached every industrial country, and how hard it hit each of them follows its currency. Under the gold standard a currency was worth a fixed amount of gold. A country that lost gold had to shrink its money supply and let prices and wages fall, and it could not lower interest rates on its own. The United Kingdom [left the gold standard on 21 September 1931](https://www.federalreservehistory.org/essays/banking-panics-1931-33){:target="_blank"}. The United States [suspended it on 20 April 1933](https://www.federalreservehistory.org/essays/roosevelts-gold-program){:target="_blank"}. France and the Netherlands kept their gold parity until the autumn of 1936. Output per person in the four countries, with consumer prices in the second tab:

{% capture code_world %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

countries = ["United Kingdom", "United States", "France", "Netherlands"]

# output per person with 1929 at 100
per_person = economics.get_real_gross_domestic_product_per_capita(countries=countries)
per_person.index = per_person.index.astype(str)
per_person = per_person.astype(float).loc["1929":"1939"]
per_person = per_person / per_person.loc["1929"] * 100
lowest = per_person.agg(["min", "idxmin"])

# consumer prices with 1929 at 100
prices = economics.get_consumer_price_index(countries=countries, period="yearly")
prices.index = prices.index.astype(str)
prices = prices.astype(float).loc["1929":"1939"]
prices = prices / prices.loc["1929"] * 100
```
{% endcapture %}
{% include ft-chart.html id="dep-world" src="/assets/data/article-charts.json" label="Real GDP per person and consumer prices of the United Kingdom, the United States, France and the Netherlands, 1929 to 1939, with 1929 at 100" code=code_world mcp="According to the Global Macro Database, how did the real GDP per capita of the United Kingdom, the United States, France and the Netherlands develop from 1929 to 1939 with 1929 set to 100, and in which year was each country lowest?" %}

**British output per person never fell more than 6.6% below 1929 and was above that level in 1934, while Dutch output per person was 30.9% below it in 1936.** The lows come in the same order as the exits from gold. The British low was 1932, the first full year off gold. The American low was 1933, and output per person rose 10.1% in 1934. French output per person was lowest in 1935, at 18.7% below 1929, and Dutch output per person kept falling for seven years, to a loss in 1936 that was larger than the American one.

The prices tab shows the mechanism. British consumer prices stopped falling in 1933. French prices kept falling until 1935, when they were 25.3% below 1929, and Dutch prices until 1936. As long as a country defended its parity, the deflation that had done the damage in the United States went on. A fixed exchange rate that is held too long ends with a break of some kind, which is also [how Mexico's peg to the dollar ended in December 1994](/articles/tequila-crisis-1994).

Four countries do not prove this. Britain also came into the depression with unemployment at 7.2% in 1929, against 3.2% in the United States, so it had less of a boom behind it. The pattern is the finding of Barry Eichengreen and Jeffrey Sachs, who compared the European countries of the 1930s and found that those that devalued early recovered early. The figures here agree with it.

## Then and Now: After 2007 Output Fell 4.2% and Prices Barely Fell

The financial crisis that started in 2007 began much like 1929, with falling asset prices and failing banks, and it was called the worst since the Great Depression at the time. Both episodes over the ten years after their last good year, 1929 and 2007, to 1939 and 2017:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="2024-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita(countries=["United States"])
unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly", gmdb_source=True)
prices = economics.get_consumer_price_index(countries=["United States"], period="yearly")
money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]

series = {
    "Output per person": per_person["United States"],
    "Unemployment rate": unemployment["United States"],
    "Consumer prices": prices["United States"],
    "Money supply (M2)": money["M2"],
}

# the ten years after 1929 and after 2007, levels with the starting year at 100
after = {}
for name, data in series.items():
    data = data.astype(float)
    data.index = data.index.astype(str)
    for start in ("1929", "2007"):
        years = [str(int(start) + step) for step in range(11)]
        window = data.loc[years]
        if name != "Unemployment rate":
            window = window / window.loc[start] * 100
        after[f"{name}, from {start}"] = window.to_numpy()
after = pd.DataFrame(after)
```
{% endcapture %}
{% include ft-chart.html id="dep-then-now" src="/assets/data/article-charts.json" label="Real GDP per person, unemployment rate, consumer prices and money supply of the United States over the ten years after 1929 and after 2007" code=code_then_now mcp="According to the Global Macro Database, what was the real GDP per capita and the yearly unemployment rate of the United States in each year from 2007 to 2017, and how far did real GDP per capita fall below its level of 2007?" %}

**After 2007 output per person fell 4.2% in two years and was back at its starting level in 2013, and after 1929 it fell 28.6% in four years and was back in 1939.**

Unemployment went to 9.6% in 2010 from 4.6% in 2007. That is a rise of 5.0 percentage points, against 21.7 after 1929.

The other two tabs show what was different. After 2007 consumer prices fell in one year, by 0.3% in 2009, and ten years on they were 18.2% higher. Ten years after 1929 they were 18.9% lower.

The money supply M2 was 16.4% larger two years after 2007, and four years after 1929 it was 33.5% smaller. There was no gold parity to defend, deposits were insured and the central bank bought assets on a large scale, so the bank failures of 2008 did not turn into a shrinking money supply.

Jobs took about as long to come back in both episodes. The unemployment rate was below its level of 2007 again in 2017, ten years later, at 4.4%, which was four years after output.

My reading is that the price level decides which of the two a downturn becomes. With prices stable, a fall in output of 4% is made good in a few years. When prices and incomes in dollars fall by a quarter or more, every debt grows and the fall feeds itself. That rests on two episodes in one country and the four countries of the 1930s, which is a small sample. What I would watch in a downturn that starts with failing banks is the money held by the public and the price level, more than share prices or the first fall in output. A money supply that keeps growing and prices that stay flat are the signs of 2008. The signs of 1930 are bank deposits that shrink while the central bank's own balance sheet does not, and consumer prices that fall for a second year in a row.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"} of Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen (NBER Working Paper 33714, 2025), yearly, 1925 to 1945 and 2007 to 2017: real GDP per person, GDP in dollars and at constant prices, the consumer price index, the unemployment rate and the money supply of the United States, and real GDP per person and consumer prices of the United Kingdom, France and the Netherlands. Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly, for the consumer price index and the long-term interest rate from 1925 to 1941.

**How the series is built:** the database joins national statistics and reconstructed historical series into one yearly series per country and connects the sources by their growth rates. For the 1930s that means estimates made afterwards: national accounts did not exist in 1929 and the United States had no monthly labour force survey before 1940. Shiller's consumer price index is the index of the Bureau of Labor Statistics.

**What I did to it:** I set each series at 100 in 1929, or in September 1929 for the monthly prices, and in 2007 for the comparison. The price level in the split of GDP is GDP in dollars divided by real GDP. The weight of a fixed debt in goods is the price index of September 1929 divided by that of March 1933, and its size against income is 100 divided by the index of GDP in dollars in 1933. The real interest rate is the long-term rate plus the yearly fall in consumer prices. Changes in the unemployment rate are in percentage points. Nothing else is adjusted.

**Limits:** yearly averages hide the turning points inside a year, so the lows of 1933 are those of a year and not of March 1933, when the banks were closed. The unemployment series counts people on government work programmes as unemployed, which makes the rates of 1934 to 1941 higher than a count that treats them as employed. Real GDP per person in each country's own currency compares the course of output, not living standards between countries. The dates on which countries left gold and the causes of the recession of 1937 to 1938 come from the sources linked in the text and can't be read from these series.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Barry Eichengreen and Jeffrey Sachs, "[Exchange Rates and Economic Recovery in the 1930s](https://doi.org/10.1017/S0022050700035178){:target="_blank"}" (The Journal of Economic History, 1985), on why the countries that devalued early recovered early. Christina Romer, "[What Ended the Great Depression?](https://doi.org/10.1017/S002205070001189X){:target="_blank"}" (The Journal of Economic History, 1992), which finds that nearly all of the American recovery before 1942 came from monetary expansion. Gary Richardson, "[The Great Depression](https://www.federalreservehistory.org/essays/great-depression){:target="_blank"}" (Federal Reserve History, 2013), a short account of the bank failures and of what the central bank did and did not do.

{% include ft-charts-script.html %}
