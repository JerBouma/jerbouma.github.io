---
title: "Japan's Economic Miracle: 9% Growth a Year for 18 Years"
date: 2033-04-19 15:00:00 +0200
last_modified_at: 2030-12-03
permalink: /articles/japan-economic-miracle
excerpt: "For almost two decades after the war Japan grew faster than any other large economy, mostly by building at home, until the fast years ended in 1973."
description: "Japan's economic miracle in data: real GDP grew 9.0% a year from 1955 to 1973 on investment of 37.7% of GDP, and slowed to 4.1% a year after the oil shock of 1973."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1960 Japan's government set out to double the nation's income in ten years. This is how the country got there, what paid for it and why it stopped."
cover:
  image: /assets/images/articles/japan-economic-miracle/cover.jpg
  alt: "The white and blue rounded nose of an early Shinkansen bullet train with one headlight on, standing at a platform of Nagoya Station in April 1970, with a few passengers waiting on the right."
  credit: "A 0 series Shinkansen at Nagoya Station, April 1970, photo by foundin_a_attic, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Japan_bullet_train_apr_1970_j.n.r_(31792065634).jpg"
  position: "50% 55%"
  creator: "foundin_a_attic"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

In the summer of 1960 Tokyo had just seen the largest street protests since the war, against the renewed security treaty with the United States. The prime minister who had pushed the treaty through had resigned. His successor, Hayato Ikeda, put a very different goal in front of the country. At the end of that year his cabinet adopted the National Income Doubling Plan, which set out to double Japan's national product within ten years.[^ikeda]

Doubling in a decade takes growth of about 7% a year. Japan was still far poorer than the United States, with a large part of its people working on farms. This is the story of how Japan beat that goal, where the money for it came from, and why the fast years ended in 1973 and did not come back. The figures are the yearly series of the Global Macro Database, with the Nikkei 225 for the stock market and China for a comparison at the end.

## The Postwar Years Were Over

By the middle of the 1950s the rebuilding after the war was done. The government's Economic White Paper of 1956 said so in a sentence that became famous, "it is no longer the postwar period", and meant it as a warning. The easy growth of repairing what had been destroyed was used up, and growth from then on would have to come from something new.[^whitepaper] Real GDP is output with the rise in prices taken out. Measured that way, growth did not slow down:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2025-12-31")

gdp = economics.get_gross_domestic_product()
deflator = economics.get_gross_domestic_product_deflator()

# real GDP is GDP in the money of each year divided by the deflator
real = (gdp / deflator)[["Japan", "Germany", "United States"]]
real.index = real.index.astype(str)

data = (real / real.loc["1955"] * 100).loc["1950":"1990"]
yearly_growth = real.pct_change().loc["1950":"1990", "Japan"]
yearly_growth_to_2025 = real.pct_change().loc["1950":"2025", "Japan"]
growth_1990_to_2025 = (real.loc["2025"] / real.loc["1990"]) ** (1 / 35) - 1

growth_1955_to_1973 = (real.loc["1973"] / real.loc["1955"]) ** (1 / 18) - 1
growth_1960_to_1970 = (real.loc["1970"] / real.loc["1960"]) ** (1 / 10) - 1
times_as_large = real.loc["1973"] / real.loc["1955"]

# the size of the economies in dollars of each year
dollars = economics.get_gross_domestic_product(usd=True)
dollars.index = dollars.index.astype(str)
japan_to_united_states = dollars["Japan"] / dollars["United States"]
```
{% endcapture %}
{% include ft-chart.html id="jem-growth" src="/assets/data/article-charts.json" label="Real GDP of Japan, West Germany and the United States, yearly, 1950 to 1990, with 1955 at 100, and the yearly growth of Japan's real GDP, 1950 to 1990 and 1950 to 2025" code=code_growth mcp="What were the gross domestic product and the GDP deflator of Japan, Germany and the United States in each year from 1950 to 1990 according to the Global Macro Database, how fast did real GDP grow in each year, and how fast did Japan's real GDP grow in each year up to 2025?" %}

**For 18 years Japan's economy grew by about 9% a year, faster than any other large economy, and by 1973 it was almost five times as large as in 1955.**

West Germany had a miracle of its own in the same years and the United States was booming, but both grew far more slowly. Ikeda's goal was reached with room to spare, as output doubled within eight years instead of ten. The growth was also very steady. Output did not fall in a single year between the late 1940s and 1973, and since the population grew only slowly, most of it reached the people living there. The bullet train between Tokyo and Osaka opened in 1964, the year Tokyo held the Olympic Games, and in 1968 Japan's economy passed West Germany's in size, measured in dollars.

## Built With Savings at Home

Japan is remembered for what it sold abroad, the transistor radios, the ships and later the cars. The national accounts tell it differently. Investment is the part of output that is not consumed and goes into machines, buildings, roads and houses, and Japan put more of its income into it than any large economy had done before:

{% capture code_investment %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1990-12-31")

countries = ["Japan", "Germany", "United States"]

investment = economics.get_investment_to_gdp_ratio()
investment.index = investment.index.astype(str)
investment = investment.loc["1950":"1990", countries]

exports = economics.get_exports_to_gdp_ratio()
exports.index = exports.index.astype(str)
exports = exports.loc["1950":"1990", countries]

average_investment = investment.loc["1955":"1973"].mean()
average_exports = exports.loc["1955":"1973"].mean()

# points of GDP invested for each point of growth
gdp = economics.get_gross_domestic_product()
deflator = economics.get_gross_domestic_product_deflator()
growth = (gdp / deflator)[countries].pct_change()
growth.index = growth.index.astype(str)
investment_per_point_of_growth = pd.DataFrame(
    {
        "1956 to 1973": investment.loc["1956":"1973"].mean() / growth.loc["1956":"1973"].mean(),
        "1974 to 1990": investment.loc["1974":"1990"].mean() / growth.loc["1974":"1990"].mean(),
    }
)
```
{% endcapture %}
{% include ft-chart.html id="jem-investment" src="/assets/data/article-charts.json" label="Investment and exports as a share of GDP in Japan, West Germany and the United States, yearly, 1950 to 1990" code=code_investment mcp="What were investment and exports as a share of GDP in Japan, Germany and the United States in each year from 1950 to 1990?" %}

**In those years close to two fifths of everything Japan produced went into investment, far more than in West Germany or the United States.**

A country can only invest what it does not consume or borrow abroad, and Japan borrowed little. Much of the money came from households, which saved a growing part of their income and kept it in the banks, and the banks lent it on to the factories.[^horioka] Exports stayed small next to that, smaller as a share of the economy than West Germany's. They mattered all the same. A country without oil, iron ore or much farmland has to pay for what it imports, and with the yen fixed against the dollar, exports had to keep pace with the economy. They did that and little more, so most of what the new factories made was bought in Japan itself.

The money was also used well. Each percentage point of growth took less investment in Japan than in West Germany or the United States, and my reading is that this was the advantage of being behind. The machines and methods already existed elsewhere and could be bought or licensed, and every worker who left a rice field for a factory produced several times as much as before. In the twenty years to 1975 the share of working people in farming, forestry and fishing fell by two thirds.[^census] The data shows how much was invested and how fast output grew, and the reasons come from the literature at the end of this article.

## Within Two Years the Old Conditions Were Gone

The miracle had rested on a fixed yen, stable prices and cheap oil. In the summer of 1971 the United States stopped exchanging dollars for gold. At the end of that year the yen was revalued from its rate of 360 to the dollar, and early in 1973 it was left to float.[^yen] In 1973 money was easy and land prices boomed, and consumer prices were already rising fast. Then came the oil. Japan imported nearly all of its oil,[^imports] and in October 1973, during the war between Israel and its Arab neighbours, the Arab producers cut their supplies and the price of oil quadrupled.[^oil] The Bank of Japan raised its discount rate five times that year.[^boj] Within a year the shocks reached the shops:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1940-01-01", end_date="1990-12-31")

inflation = economics.get_inflation_rate(period="yearly")
inflation.index = inflation.index.astype(str)
inflation = inflation.loc["1955":"1990", ["Japan", "United States"]]

yen_per_dollar = economics.get_exchange_rates(period="yearly")["Japan"]
yen_per_dollar.index = yen_per_dollar.index.astype(str)
yen_per_dollar = yen_per_dollar.loc["1955":"1990"]

# growth before and after 1973
gdp = economics.get_gross_domestic_product()
deflator = economics.get_gross_domestic_product_deflator()
real = (gdp / deflator)[["Japan", "Germany", "United States"]]
real.index = real.index.astype(str)
growth_1955_to_1973 = (real.loc["1973"] / real.loc["1955"]) ** (1 / 18) - 1
growth_1973_to_1990 = (real.loc["1990"] / real.loc["1973"]) ** (1 / 17) - 1

# the Nikkei 225, the price index in yen
toolkit = Toolkit(
    ["^N225"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1965-01-01",
    end_date="1980-12-31",
    benchmark_ticker=None,
)

nikkei_daily = toolkit.get_historical_data(period="daily")["Close"]
nikkei_monthly = toolkit.get_historical_data(period="monthly")["Close"]

high = nikkei_daily.loc[:"1975"].max()
low = nikkei_daily.loc["1973":"1975"].min()
fall = low / high - 1
```
{% endcapture %}
{% include ft-chart.html id="jem-after" src="/assets/data/article-charts.json" label="Consumer price inflation of Japan and the United States and the yen per dollar, yearly, 1955 to 1990, and the Nikkei 225 at the end of each month from January 1965 to December 1980" code=code_after mcp="What were the yearly inflation rate of Japan and the United States and the yearly exchange rate of the yen per dollar from 1955 to 1990, and the monthly close of the Nikkei 225 (^N225) from January 1965 to December 1980?" %}

**In 1974 consumer prices rose by almost a quarter, and Japan's output fell for the first time since the war.**

Share prices had seen the end of something before the oil crisis began. The Nikkei 225 reached its high at the start of 1973 after a year of steep gains, weeks before the yen floated and months before the war in the Middle East. By the autumn of 1974 it had lost more than a third of its value, and it took until 1978 to get back to where it had been.

## Japan Kept Building After 1973

Every rich economy slowed after 1973, which is the argument for blaming oil. Japan slowed the most of the three, even though it stayed the fastest of them. **Investment fell far less than growth did, so each new factory, road or office now added about half as much output as it used to.**

I read the oil crisis as the event that set the date, and I think the slowdown would have come without it. Measured in dollars, output per person in Japan went from about a tenth of the American level in 1955 to about three fifths in 1973. There was far less left to copy, and far fewer farmers left to move into factories. A note of caution is due here, because the stronger yen flatters that last comparison, and the data shows the timing of the break and not its cause.

The fast years did not return. Growth picked up again in the late 1980s, during the [bubble in land and shares](/articles/japan-bubble-economy-1989), and after it burst Japan's real GDP grew by less than 1% a year from 1990 to 2025. In 2025 it grew 1.1%.

## Then and Now: China Slowed After 2011 Without an Oil Shock

China followed much the same recipe a generation later, on a larger scale, with investment taking an even larger share of its output than it had in Japan. Its slowdown had no oil crisis to explain it. Investment reached its largest share of China's GDP in 2011, which was also its last year of growth above 9%. Counted from their last fast year, the two paths split at once:

{% capture code_china %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="2019-12-31")

gdp = economics.get_gross_domestic_product()
deflator = economics.get_gross_domestic_product_deflator()
real = (gdp / deflator)[["Japan", "China"]]
real.index = real.index.astype(str)
growth = real.pct_change()

investment = economics.get_investment_to_gdp_ratio()[["Japan", "China"]]
investment.index = investment.index.astype(str)


def around(series: pd.Series, year: int) -> pd.Series:
    """The series from 18 years before a year to 8 years after it."""
    window = series.loc[str(year - 18) : str(year + 8)]
    return window.set_axis(range(-18, 9))


growth_by_year = pd.DataFrame({"Japan": around(growth["Japan"], 1973), "China": around(growth["China"], 2011)})
investment_by_year = pd.DataFrame(
    {"Japan": around(investment["Japan"], 1973), "China": around(investment["China"], 2011)}
)

china_1993_to_2011 = (real["China"].loc["2011"] / real["China"].loc["1993"]) ** (1 / 18) - 1
china_2011_to_2019 = (real["China"].loc["2019"] / real["China"].loc["2011"]) ** (1 / 8) - 1
china_investment_per_point_of_growth = (
    investment["China"].loc["1994":"2011"].mean() / growth["China"].loc["1994":"2011"].mean(),
    investment["China"].loc["2012":"2019"].mean() / growth["China"].loc["2012":"2019"].mean(),
)
```
{% endcapture %}
{% include ft-chart.html id="jem-china" src="/assets/data/article-charts.json" label="Growth of real GDP and investment as a share of GDP, by years from 1973 for Japan (1955 to 1981) and from 2011 for China (1993 to 2019)" code=code_china mcp="What were the gross domestic product, the GDP deflator and investment as a share of GDP of Japan in each year from 1955 to 1981 and of China in each year from 1993 to 2019 according to the Global Macro Database?" %}

**China's growth eased from about 10% a year to about 7% while investment stayed high, so its growth became more expensive in the same way as Japan's.**

The two slowdowns do not look alike, though. Japan's growth broke in a single year, from a boom in 1973 to a fall in 1974. China's declined a little almost every year after 2011, without a recession. Exports are the other difference. Japan sold only a small part of its output abroad in its fast years, while China sold a far larger part, above all in the years after it [entered the World Trade Organization](/articles/china-wto-accession).

China's slowdown makes it hard to keep oil as the whole explanation for Japan's. Barry Eichengreen, Donghyun Park and Kwanho Shin studied fast-growing economies that slowed down and found that the slowdown typically comes once income per person reaches a certain level. In Japan the oil crisis came on top of that.

For a professional, the series to watch is the investment share next to the growth rate. When the same growth takes more and more investment, it is being bought at a higher price, and in both countries the growth rate gave way while the investment share stayed high. It is a rough measure, since it counts houses and roads the same as machines, and for China it rests on growth figures that are smoother than those of any other large economy.

[^ikeda]: [National Archives of Japan, the National Income Doubling Plan of 1960](https://www.archives.go.jp/exhibition/permanent_exhibition/pdf/doc191.pdf){:target="_blank"}
[^whitepaper]: [Economic Planning Agency, Economic White Paper of 1956](https://www5.cao.go.jp/keizai3/keizaiwp/wp-je56/wp-je56-010501.html){:target="_blank"}
[^horioka]: [Charles Yuji Horioka, household saving in Japan (ISER, 2024)](https://www.iser.osaka-u.ac.jp/static/resources/docs/dp/2024/DP1264.pdf){:target="_blank"}
[^census]: [Statistics Bureau of Japan, population census: employment by industry](https://www.stat.go.jp/english/data/kokusei/2005/poj/pdf/2005ch05.pdf){:target="_blank"}
[^yen]: [Ministry of Finance, the move to a floating yen](https://www.mof.go.jp/english/pri/publication/policy_1972-1990/Chapter1-3.pdf){:target="_blank"}
[^imports]: [Ministry of Transport, white paper of 1974 on oil imports](https://www.mlit.go.jp/english/white-paper/unyu-whitepaper/1974/1974020501.html){:target="_blank"}
[^oil]: [Federal Reserve History, the oil shock of 1973 to 1974](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}
[^boj]: [Bank of Japan, history of the discount rate](https://www.boj.or.jp/en/statistics/boj/other/discount/discount.htm){:target="_blank"}

### Data and method

**Source:** GDP, the GDP deflator, real GDP per person, population, investment and exports as a share of GDP, consumer price inflation and the yearly yen per dollar are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1946 to 1990, for China to 2019 and for Japan's growth to 2025 (the third tab of the first chart). The Nikkei 225 is the daily and monthly close of the price index from 5 January 1965 to 30 December 1980, via FinancialModelingPrep.

**How the series is built:** the database joins the official national accounts to historical reconstructions. Germany is West Germany until 1990. Investment is gross capital formation, which includes the change in stocks, and comes out a few points above the gross fixed capital formation that Japanese sources usually quote.

**What I did to it:** real GDP is GDP in the money of each year divided by the deflator, set to 100 in 1955. Growth over a period is the compound rate between its first and last year. The investment per point of growth is the average investment share of a period divided by its average yearly growth. Dollar figures use the exchange rate of each year. For the comparison I counted the years from 1973 and from 2011.

**Limits:** yearly figures cannot show the months of 1973 and 1974. The dollar comparison with the United States moves with the exchange rate, so part of the rise to 1973 is the revaluation of the yen. Chinese growth figures have been questioned for years. The Ikeda plan, the White Paper of 1956, the dates of the yen's exchange rate, the discount rate, the share of imported oil, the household saving rate and the employment shares are not in the dataset. Their sources are in the notes. The date of the 360 yen rate is from the Ministry of Finance's [history of postwar policy](https://www.mof.go.jp/english/pri/publication/policy_1945-1971/Part1-Chapter2.pdf){:target="_blank"}.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Edward Denison and William Chung, "How Japan's Economy Grew So Fast: The Sources of Postwar Expansion" (Brookings Institution, 1976), which splits the growth of 1953 to 1971 into capital, labour, the move out of farming and imported knowledge. Barry Eichengreen, Donghyun Park and Kwanho Shin, "[When Fast Growing Economies Slow Down: International Evidence and Implications for China](https://www.nber.org/papers/w16919){:target="_blank"}" (NBER Working Paper 16919, 2011). Charles Yuji Horioka, "[Household Saving in Japan: The Past, Present, and Future](https://www.iser.osaka-u.ac.jp/static/resources/docs/dp/2024/DP1264.pdf){:target="_blank"}" (ISER Discussion Paper 1264, Osaka University, 2024), for where the money for the investment came from.

{% include ft-charts-script.html %}
