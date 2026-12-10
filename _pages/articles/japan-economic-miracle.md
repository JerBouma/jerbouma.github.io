---
title: "Japan's Economic Miracle: 9% Growth a Year for 18 Years"
date: 2028-12-12 15:00:00 +0100
last_modified_at: 2028-12-12
permalink: /articles/japan-economic-miracle
excerpt: "Japan's real GDP grew 9.0% a year from 1955 to 1973. A plan of 1960 to double national income in ten years was beaten with room to spare: output ended 2.6 times as large. After 1973 growth fell to 4.1% a year."
description: "Japan's economic miracle in data: real GDP grew 9.0% a year from 1955 to 1973 on investment of 37.7% of GDP, and slowed to 4.1% a year after the oil shock of 1973."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "No large economy had grown this fast for this long. Most of the money went into machines and buildings at home, far more than exports brought in, and the growth halved from one year to the next."
key_points:
  - "Japan's real GDP grew 9.0% a year between 1955 and 1973 and was 4.7 times as large at the end, against 5.0% a year in West Germany and 3.9% in the United States."
  - "Investment averaged 37.7% of Japan's GDP over those years, against 23.0% in the United States, while exports stayed between 8.5% and 11.0% of GDP."
  - "From 1973 to 1990 growth was 4.1% a year: output fell 1.2% in 1974, consumer prices rose 23.2%, and each point of growth took twice as much investment as before."
cover:
  image: /assets/images/articles/japan-economic-miracle/cover.jpg
  alt: "The white and blue rounded nose of an early Shinkansen bullet train with one headlight on, standing at a platform of Nagoya Station in April 1970, with a few passengers waiting on the right."
  credit: "A 0 series Shinkansen at Nagoya Station, April 1970, photo by foundin_a_attic, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Japan_bullet_train_apr_1970_j.n.r_(31792065634).jpg"
  position: "50% 55%"
  creator: "foundin_a_attic"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 27 December 1960 the cabinet of Hayato Ikeda adopted the [National Income Doubling Plan](https://www.archives.go.jp/exhibition/permanent_exhibition/pdf/doc191.pdf){:target="_blank"}, which set out to double Japan's national product within ten years. Doubling in ten years takes growth of 7.2% a year. In the ten years to 1970 the economy grew 10.1% a year, and real GDP ended 2.6 times as large as in 1960.

How did Japan grow that fast for that long, and why did it stop? Between 1955 and 1973 real GDP grew 9.0% a year, faster than any other of the 20 largest economies of those years, and the growth was bought with investment. On average 37.7% of output went into machines, buildings and roads, against 23.0% in the United States, while exports stayed around a tenth of GDP. After 1973 growth was 4.1% a year. The episode matters because most fast-growing economies since have used the same recipe, and each of them had to find out how long a country can put that share of its income into new capital before the next factory earns less than the last one. I use the yearly series of the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} from 1950 to 1990, the Nikkei 225 from 1965 to 1980, and China to 2019 for the comparison at the end.

## Output Grew 9.0% a Year for 18 Years

The rebuilding after the war was over by the middle of the 1950s. The government's [Economic White Paper of 1956](https://www5.cao.go.jp/keizai3/keizaiwp/wp-je56/wp-je56-010501.html){:target="_blank"} said so in a sentence that became famous, "it is no longer the postwar period", and meant it as a warning that the easy growth of repairing what was destroyed had been used up. What followed was faster. Real GDP, which is output with the rise in prices taken out, next to the two other large economies of those years:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1940-01-01", end_date="1990-12-31")

gdp = economics.get_gross_domestic_product()
deflator = economics.get_gross_domestic_product_deflator()

# real GDP is GDP in the money of each year divided by the deflator
real = (gdp / deflator)[["Japan", "Germany", "United States"]]
real.index = real.index.astype(str)

data = (real / real.loc["1955"] * 100).loc["1950":"1990"]
yearly_growth = real.pct_change().loc["1950":"1990", "Japan"]

growth_1955_to_1973 = (real.loc["1973"] / real.loc["1955"]) ** (1 / 18) - 1
growth_1960_to_1970 = (real.loc["1970"] / real.loc["1960"]) ** (1 / 10) - 1
times_as_large = real.loc["1973"] / real.loc["1955"]

# the size of the economies in dollars of each year
dollars = economics.get_gross_domestic_product(usd=True)
dollars.index = dollars.index.astype(str)
japan_to_united_states = dollars["Japan"] / dollars["United States"]
```
{% endcapture %}
{% include ft-chart.html id="jem-growth" src="/assets/data/article-charts.json" label="Real GDP of Japan, West Germany and the United States, yearly, 1950 to 1990, with 1955 at 100, and the yearly growth of Japan's real GDP" code=code_growth mcp="What were the gross domestic product and the GDP deflator of Japan, Germany and the United States in each year from 1950 to 1990 according to the Global Macro Database, and how fast did real GDP grow in each year?" %}

**Japan's real GDP grew 9.0% a year between 1955 and 1973 and was 4.7 times as large at the end.** West Germany, which had a miracle of its own, grew 5.0% a year and ended 2.4 times as large, and the United States grew 3.9% a year and doubled. The second tab shows how steady it was. Growth was 10% or more in eight of the 18 years after 1955, and the slowest year, 1971, came to 4.4%, which is more than the American average. Japan's output did not fall in a single year between 1947 and 1973.

The population grew 1.1% a year, so most of this reached the people living there. Output per person grew 7.9% a year and was 3.9 times as large in 1973 as in 1955. Measured in dollars at the exchange rate of each year, Japan's economy was 5.9% of the American one in 1955 and 31.4% in 1973, and in 1968 it passed West Germany's, $158.9 billion against $157.3 billion.

Four smaller economies in the database grew faster over the same 18 years. Taiwan and Singapore both grew 9.3% a year, and Iran and Saudi Arabia did it on oil. Among the 20 largest economies of 1973 for which the database has figures, the next after Japan were Mexico with 6.5% a year and Spain with 6.3%.

## Investment Took 38% of Output and Exports a Tenth

Japan is remembered for what it sold abroad, the transistor radios, the ships and later the cars. The national accounts tell it differently. Investment is the part of output that is not consumed and goes into machines, buildings, roads and houses, and no large economy had ever put as much of its income into it:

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

**Investment averaged 37.7% of Japan's GDP between 1955 and 1973, against 31.4% in West Germany and 23.0% in the United States.** It was 26.1% in 1955, passed 40% in 1961 and reached its high of 43.2% in 1970. A country can only invest what it does not consume or borrow abroad, and Japan borrowed little. Much of the money came from households, which saved 11.9% of their income in 1955 and 20.4% in 1973 according to [Horioka's figures from the national accounts](https://www.iser.osaka-u.ac.jp/static/resources/docs/dp/2024/DP1264.pdf){:target="_blank"}, and it reached the factories through the banks.

Exports are on the second tab, and they are small. They stayed between 8.5% and 11.0% of GDP in every year from 1955 to 1973, below West Germany's average of 13.4%. That does not make them unimportant. A country without oil, iron ore or much farmland has to pay for what it imports, and the yen was fixed at 360 per dollar, so exports had to grow as fast as the economy did. They did that and no more, which means the customers for most of what the new factories made were Japanese.

The investment was also unusually productive. Dividing the share of GDP that is invested by the growth rate gives a rough price of growth. In Japan each point of growth took 4.2 points of GDP in investment between 1956 and 1973, against 5.9 in the United States and 6.3 in West Germany. My reading is that this was the advantage of being behind. The machines and methods already existed elsewhere and could be bought or licensed, and every worker who left a rice field for a factory produced several times as much as before. In the [population census](https://www.stat.go.jp/english/data/kokusei/2005/poj/pdf/2005ch05.pdf){:target="_blank"} farming, forestry and fishing employed 41.1% of working people in 1955 and 13.8% in 1975. The data shows how much was invested and how fast output grew, and the reasons are taken from the literature at the end of this article.

## After 1973 Growth Fell to 4.1% a Year

Three things ended within two years. The first was the fixed yen. It had stood at 360 per dollar since 25 April 1949, was revalued to 308 on 18 December 1971 after the United States [closed the gold window](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}, and [floated from 14 February 1973](https://www.mof.go.jp/english/pri/publication/policy_1972-1990/Chapter1-3.pdf){:target="_blank"}. The second was stable prices. Consumer prices were already rising 11.6% in 1973, a year of easy money and a boom in land. The third was cheap oil. Japan [imported 99.7% of its oil](https://www.mlit.go.jp/english/white-paper/unyu-whitepaper/1974/1974020501.html){:target="_blank"}, and the price quadrupled in [the oil crisis that began in October 1973](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}. The Bank of Japan raised its [discount rate](https://www.boj.or.jp/en/statistics/boj/other/discount/discount.htm){:target="_blank"} five times that year, to 9% on 22 December. Prices, the yen and the stock market around the break:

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

**From 1973 to 1990 Japan's real GDP grew 4.1% a year, less than half the 9.0% of the 18 years before.** Consumer prices rose 23.2% in 1974, twice the American rate, and output fell 1.2%, the only year between 1947 and 1990 in which it fell. The best year after that was 1988, with 7.1%.

Every rich economy slowed after 1973, which is the argument for blaming oil. West Germany went from 5.0% a year to 2.4% and the United States from 3.9% to 3.0%. Japan lost 4.9 percentage points, far more than either, and remained the fastest of the three. Investment hardly changed. It averaged 34.9% of GDP between 1974 and 1990, almost as much as before, and each point of growth took 8.5 points of GDP in investment, twice the 4.2 of the years to 1973. The country kept building, and each new factory, road or office added half as much output as it used to.

Share prices had seen the end of something before the oil stopped. On the third tab the Nikkei 225 goes from 1,257.72 on 5 January 1965 to a high of 5,359.74 on 24 January 1973, 4.3 times as much in eight years, after rising 91.9% in 1972 alone. That high came three weeks before the yen floated and nine months before the oil crisis. The index then fell 37.4% to 3,355.13 on 9 October 1974 and closed above its high again on 28 March 1978.

I read the oil crisis as the event that set the date, and I think the slowdown would have come without it. In dollars at the exchange rate of each year, output per person in Japan was 10.9% of the American figure in 1955 and 61.1% in 1973. There was far less left to copy, and far fewer farmers left to move. A note of caution is due here, because the revaluation of the yen lifts that last figure and the data shows the timing of the break and not its cause.

## Then and Now: China Slowed After 2011 Without an Oil Shock

China repeated the recipe a generation later on a larger scale, and its slowdown had no oil crisis to explain it. Investment reached its largest share of Chinese GDP, 46.3%, in 2011, which was also the last year with growth above 9%. Both countries, counted in years from their last year of fast growth:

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

**China's real GDP grew 10.1% a year between 1993 and 2011 and 7.1% a year between 2011 and 2019, with investment at 43.8% of GDP on average in those last eight years.** The price of growth rose as it had in Japan. Each point of Chinese growth took 3.9 points of GDP in investment from 1994 to 2011 and 6.2 from 2012 to 2019.

The two slowdowns do not look alike. Japan's growth broke in one year, from 8.0% in 1973 to a fall of 1.2% in 1974, and then settled at 3.5% a year to 1981. China's growth declined in seven of the eight years after 2011 and was 6.1% in 2019, without a recession. Exports are the other difference. In the years of its fastest growth Japan never exported more than 11.0% of its GDP, while China's exports were 36.0% of GDP in 2006, five years after [it entered the World Trade Organization](/articles/china-wto-accession), and 18.5% in 2019.

China's slowdown makes it hard to keep oil as the whole explanation for Japan's. Eichengreen, Park and Shin studied fast-growing economies that slowed down and found that growth typically drops by at least 2 percentage points when income per person reaches about $17,000 in international prices of 2005. In Japan the oil crisis came on top of that. For a professional the series to watch is the investment share next to the growth rate, and the ratio between them. When that ratio keeps rising, the same growth is being bought at a higher price, and in both countries the growth rate gave way while the investment share stayed high. The ratio is a rough one, since it counts houses and roads the same as machines, and for China it rests on growth figures that are smoother than those of any other large economy.


### Data and method

**Source:** GDP, the GDP deflator, real GDP per person, population, investment and exports as a share of GDP, consumer price inflation and the yearly yen per dollar are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1946 to 1990 and for China to 2019. The Nikkei 225 is the daily and monthly close of the price index from 5 January 1965 to 30 December 1980, via FinancialModelingPrep.

**How the series is built:** the database joins the official national accounts to historical reconstructions. Germany is West Germany until 1990. Investment is gross capital formation, which includes the change in stocks, and comes out a few points above the gross fixed capital formation that Japanese sources usually quote.

**What I did to it:** real GDP is GDP in the money of each year divided by the deflator, set to 100 in 1955. Growth over a period is the compound rate between its first and last year. The investment per point of growth is the average investment share of a period divided by its average yearly growth. Dollar figures use the exchange rate of each year. For the comparison I counted the years from 1973 and from 2011.

**Limits:** yearly figures cannot show the months of 1973 and 1974. The dollar comparison with the United States moves with the exchange rate, so part of the rise to 1973 is the revaluation of the yen. Chinese growth figures have been questioned for years. The Ikeda plan, the White Paper of 1956, the dates of the yen's exchange rate, the discount rate, the share of imported oil, the household saving rate and the employment shares are not in the dataset. Their sources are linked in the text. The date of the 360 yen rate is from the Ministry of Finance's [history of postwar policy](https://www.mof.go.jp/english/pri/publication/policy_1945-1971/Part1-Chapter2.pdf){:target="_blank"}.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Edward Denison and William Chung, "How Japan's Economy Grew So Fast: The Sources of Postwar Expansion" (Brookings Institution, 1976), which splits the growth of 1953 to 1971 into capital, labour, the move out of farming and imported knowledge. Barry Eichengreen, Donghyun Park and Kwanho Shin, "[When Fast Growing Economies Slow Down: International Evidence and Implications for China](https://www.nber.org/papers/w16919){:target="_blank"}" (NBER Working Paper 16919, 2011). Charles Yuji Horioka, "[Household Saving in Japan: The Past, Present, and Future](https://www.iser.osaka-u.ac.jp/static/resources/docs/dp/2024/DP1264.pdf){:target="_blank"}" (ISER Discussion Paper 1264, Osaka University, 2024), for where the money for the investment came from.

{% include ft-charts-script.html %}
