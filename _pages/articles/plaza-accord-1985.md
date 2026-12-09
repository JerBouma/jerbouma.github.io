---
title: "The Plaza Accord: How the Dollar Lost Half Its Value"
seo_title: "What Was the Plaza Accord? The Dollar's 50% Fall Explained"
date: 2027-09-21 15:00:00 +0200
last_modified_at: 2027-09-19
permalink: /articles/plaza-accord-1985
excerpt: "On 22 September 1985 five countries agreed to bring the dollar down. A dollar cost 242.05 yen before the meeting and 121.45 yen at the end of 1987, 49.8% less. Japan cut its interest rate in half to cope, and the Nikkei tripled."
description: "What was the Plaza Accord? After 22 September 1985 the dollar fell 49.8% against the yen and 45.2% against the D-mark, and the Nikkei tripled before losing 63.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Five finance ministers met in a New York hotel on a Sunday and told the markets the dollar was too expensive. The dollar fell for more than two years, and the largest effects were on Japan's interest rate and its stock market."
key_points:
  - "A dollar cost 242.05 yen on 20 September 1985 and 121.45 yen on 31 December 1987, 49.8% less. Against the D-mark it lost 45.2% in the same 27 months."
  - "The Bank of Japan lowered its discount rate from 5% to 2.5% in five steps between January 1986 and February 1987 and left it there for 27 months. The Nikkei 225 tripled, from 12,666.95 to 38,915.87 on 29 December 1989."
  - "The accord did not start the fall and could not stop it. The dollar had already lost 17.0% against the D-mark since February 1985, and after the Louvre Accord of February 1987 it lost another 21.0% against the yen."
cover:
  image: /assets/images/articles/plaza-accord-1985/cover.jpg
  alt: "The white facade and green roof of the Plaza Hotel in New York seen across the Pond in Central Park, with office towers behind it and trees in spring leaf in front."
  credit: "The Plaza Hotel seen from Central Park, New York, May 2020, photo by Cheburashka007, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Plaza_Hotel_viewed_from_Central_Park.jpg"
  position: "50% 55%"
  creator: "Cheburashka007"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On Friday 20 September 1985 a dollar cost 242.05 yen. On Monday 23 September it cost 230.50, 4.8% less, the largest one-day fall of the dollar against the yen since at least 1975. In between, on Sunday, the finance ministers and central bank governors of the United States, Japan, West Germany, France and the United Kingdom had met in the Plaza Hotel in New York.

What did the Plaza Accord do? It was an agreement to bring the dollar down, and the dollar came down by half: at the end of 1987 it cost 121.45 yen, 49.8% less than before the meeting, and 45.2% less in D-marks. The agreement worked because it pushed the dollar in the direction it was already going, and it kept working long after the five wanted it to stop. A country whose currency rises by that much in two years has to do something for its exporters, and Japan did it with low interest rates. I follow the episode from 1980 to 1992 with the daily exchange rates and policy rates of the Bank for International Settlements, the yearly figures of the Global Macro Database and the daily closes of the Nikkei 225.

## The Dollar Had Risen 42% in Five Years

The meeting was about a dollar that had become very expensive. The real effective exchange rate measures a currency against those of the country's trading partners after inflation, and for the United States it was 41.9% higher in 1985 than in 1980. That rate for the three largest economies of the five, with the yen and the D-mark against the dollar in the other tabs:

{% capture code_rise %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

# the value of each currency against the trading partners, adjusted for inflation, with 1980 at 100
effective = economics.get_real_effective_exchange_rate(countries=["United States", "Japan", "Germany"])
effective.index = effective.index.astype(str)
effective = effective.loc["1980":"1990"]
effective = effective / effective.loc["1980"] * 100

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yen = rates["Japan"].dropna()

# the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
mark = rates["Germany"].dropna() * 1.95583

before = mark.loc["1980-01-02":"1985-09-20"]
dollar_rise = before.max() / before.iloc[0] - 1
already_lost = before.iloc[-1] / before.max() - 1
```
{% endcapture %}
{% include ft-chart.html id="plz-rise" src="/assets/data/article-charts.json" label="Real effective exchange rate of the United States, Japan and Germany from 1980 to 1990, and yen and D-marks per US dollar from 1980 to September 1985" code=code_rise mcp="What was the real effective exchange rate of the United States, Japan and Germany in each year from 1980 to 1990, and what were the daily BIS exchange rates of Japan and Germany against the US dollar from 2 January 1980 to 20 September 1985, with the German series, which the BIS gives in euros before 1999, multiplied by 1.95583 to get D-marks?" %}

Most of that rise was against Europe. A dollar bought 1.7155 D-marks on 2 January 1980 and 3.4749 on 26 February 1985, twice as many. Against the yen it moved far less, from 237.85 to 263.10 at its high of 1985. High American interest rates under Paul Volcker and a large budget deficit drew money into dollars, which is the usual explanation and one the exchange rate data can't test.

**For the United States a dollar that was 41.9% dearer against its trading partners meant a current account that went from a small surplus in 1980 to a deficit of 2.7% of GDP in 1985.** Japan had a surplus of 3.7% that year and Germany one of 2.7%. American manufacturers asked Congress for tariffs on Japanese goods, and a cheaper dollar was the alternative the Treasury under James Baker offered.

The chart also shows that the dollar had turned before the ministers met. By 20 September 1985 it had lost 17.0% against the D-mark since its high of February and 8.0% against the yen. Jeffrey Frankel [reads the accord](https://ideas.repec.org/p/nbr/nberwo/21813.html){:target="_blank"} as shorthand for a change in American policy that began when Baker became Treasury Secretary in January of that year, with the meeting in September as its most visible moment.

## The Dollar Fell by Half in 27 Months

The [announcement](https://www.g7.utoronto.ca/finance/fm850922.htm){:target="_blank"} of 22 September was one careful sentence long where it mattered: "some further orderly appreciation of the main non-dollar currencies against the dollar is desirable", and the five would "stand ready to cooperate more closely to encourage this when to do so would be helpful". That meant selling dollars together. Yen and D-marks per dollar from the start of 1985 to the end of 1988:

{% capture code_dollar %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yen = rates["Japan"].dropna()

# the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
mark = rates["Germany"].dropna() * 1.95583

dollar = pd.DataFrame({"Yen": yen, "D-mark": mark}).loc["1985-01-02":"1988-12-30"].dropna()

# the price of a dollar with the last close before the announcement at 100
indexed = dollar / dollar.loc["1985-09-20"] * 100

first_trading_day = dollar.loc["1985-09-23"] / dollar.loc["1985-09-20"] - 1
to_end_of_1987 = dollar.loc["1987-12-31"] / dollar.loc["1985-09-20"] - 1
after_louvre = dollar.loc["1987-12-31"] / dollar.loc["1987-02-20"] - 1

# the largest one-day falls of the dollar before the announcement
largest_before = pd.DataFrame({"Yen": yen, "D-mark": mark}).pct_change().loc[:"1985-09-20"].min()
```
{% endcapture %}
{% include ft-chart.html id="plz-dollar" src="/assets/data/article-charts.json" label="Yen and D-marks per US dollar from January 1985 to December 1988" code=code_dollar mcp="What were the daily BIS exchange rates of Japan and Germany against the US dollar from 2 January 1985 to 30 December 1988, with the German series multiplied by 1.95583 to get D-marks, by how much did each change on 23 September 1985 against 20 September 1985, and by how much between 20 September 1985 and 31 December 1987?" %}

On the first trading day the dollar lost 4.8% against the yen and 6.1% against the D-mark, from 2.8841 to 2.7075. Both are the largest one-day falls of the dollar in the daily series up to that day, which starts in 1975. The earlier records were 4.1% for the yen and 5.3% for the D-mark, both set in 1984.

**By 31 December 1987 a dollar cost 121.45 yen and 1.5809 D-marks, 49.8% and 45.2% less than on the Friday before the meeting.** The dollar reached half its value in yen, 120.97, on 24 November 1988. Measured against trading partners and after inflation, the dollar of 1988 was back within 1.2% of its level of 1980.

The five did not want all of that. On 22 February 1987 six countries, with Canada added, met at the Louvre in Paris and [declared](https://www.g7.utoronto.ca/finance/fm870222.htm){:target="_blank"} that they would "foster stability of exchange rates around current levels". A dollar cost 153.65 yen that week. Over the rest of 1987 it lost another 21.0% against the yen and 13.5% against the D-mark. Governments could speed up a fall that had already begun. When they tried to stop it a year and a half later, the market did not follow them.

## The Trade Gap Widened for Two More Years

The point of a cheaper dollar was a smaller American trade deficit, and at first the deficit grew. The current account balance of the three countries as a share of GDP, and their exports in the second tab:

{% capture code_current %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

countries = ["United States", "Japan", "Germany"]

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=countries)
current_account.index = current_account.index.astype(str)
current_account = current_account.loc["1980":"1991"]

exports = economics.get_exports_to_gdp_ratio(countries=countries)
exports.index = exports.index.astype(str)
exports = exports.loc["1980":"1991"]
```
{% endcapture %}
{% include ft-chart.html id="plz-current" src="/assets/data/article-charts.json" label="Current account balance and exports as a share of GDP of the United States, Japan and Germany, 1980 to 1991" code=code_current mcp="What was the current account balance as a share of GDP and the ratio of exports to GDP of the United States, Japan and Germany in each year from 1980 to 1991?" %}

**The American current account deficit went from 2.7% of GDP in 1985 to 3.3% in 1987 and only then narrowed, to 1.3% in 1990.** Economists call this the J-curve. Import contracts are priced in foreign currency, so a weaker dollar first makes the same imports more expensive, and the volumes follow a year or two later.

Japan's side of it is clearer in the second tab. Its exports were 13.6% of GDP in 1985 and 9.4% in 1988, because the same cars and televisions brought in far fewer yen. Its current account surplus peaked at 4.2% of GDP in 1986 and was 1.5% in 1990. The German surplus kept growing, to 4.6% in 1989, which shows that the exchange rate was only one of the things at work. The arguments of these years about a surplus country and its currency came back two decades later, when [China's exports rose from 20% to 36% of GDP](/articles/china-wto-accession).

## Japan Halved Its Interest Rate in 13 Months

In Japan the strong yen had a name, *endaka*, and it stopped growth within months. The Bank of Japan's discount rate, with the quarterly growth of the economy in the second tab:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

# the official discount rate of the Bank of Japan on each day
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
discount_rate = policy_rates["Japan"].dropna()

# the first increase of the German policy rate after its low of November 1987
german_rate = policy_rates["Germany"].dropna().loc["1987-11-25":"1989-12-29"]
first_german_increase = german_rate[german_rate.diff() > 0].index[0]

# the days on which the rate changed
changes = discount_rate[discount_rate.diff() != 0].loc["1983-01-01":"1990-12-31"]
discount_rate = discount_rate.loc["1985-01-01":"1990-12-31"]

# real GDP growth on the previous quarter
growth = economics.get_gross_domestic_product_growth(countries="Japan")
growth.index = growth.index.astype(str)
growth = growth.loc["1984Q1":"1989Q4"]

average_1985 = growth.loc["1985Q1":"1985Q4"].mean()
average_1986 = growth.loc["1986Q1":"1986Q4"].mean()
```
{% endcapture %}
{% include ft-chart.html id="plz-rate" src="/assets/data/article-charts.json" label="Official discount rate of the Bank of Japan from 1985 to 1990, and quarterly real GDP growth of Japan from 1984 to 1989" code=code_rate mcp="What was the central bank policy rate of Japan in the daily BIS data from 1 January 1985 to 31 December 1990 and on which days did it change, and what was the quarterly real GDP growth of Japan from the first quarter of 1984 to the fourth quarter of 1989?" %}

Japan's economy grew 1.8% a quarter on average in 1985 and 0.4% a quarter in 1986, and it shrank in the second quarter of that year. The discount rate, the rate at which the Bank of Japan lent to commercial banks, had been 5% since October 1983.

**The Bank of Japan lowered it to 2.5% in five steps between 30 January 1986 and 23 February 1987, and kept it there until 31 May 1989.** The last cut came the day after the Louvre meeting, where Japan had promised to support demand at home. The rate then stayed at 2.5% for 27 months, in an economy that grew by 2% or more a quarter from the second quarter of 1987 to the first of 1988.

Raising it earlier would have pushed the yen up further, which was the one thing the Louvre agreement was meant to prevent. Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka of the Bank of Japan [later examined](https://www.imes.boj.or.jp/research/abstracts/english/me19-s1-14.html){:target="_blank"} how the bubble of these years came about in relation to the monetary policy of the time. My reading of the dates is that the exchange rate tied the bank's hands for longer than the economy needed.

## The Nikkei Tripled and Then Lost 63%

Cheap money in a growing economy went into shares and land. The Nikkei 225 from 1985 to 1992, and in the second tab how far each close stood below the highest close up to that day:

{% capture code_nikkei %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^N225"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-04", end_date="2002-12-31", benchmark_ticker=None)

nikkei = toolkit.get_historical_data()["Close"].dropna().astype(float).sort_index()
nikkei.index = nikkei.index.astype(str)
window = nikkei.loc["1985-01-04":"1992-12-30"]

# each close as a percentage below the highest close since 4 January 1985
below_high = window / window.cummax() - 1

times_higher = window.max() / nikkei.loc["1985-09-20"]
largest_fall = below_high.min()
```
{% endcapture %}
{% include ft-chart.html id="plz-nikkei" src="/assets/data/article-charts.json" label="Nikkei 225 index from 1985 to 1992, and its distance below its highest close" code=code_nikkei mcp="What were the daily closes of the Nikkei 225 (^N225) from 4 January 1985 to 30 December 1992, how many times higher was its close of 29 December 1989 than its close of 20 September 1985, and how far did it fall between 29 December 1989 and 18 August 1992?" %}

**The Nikkei 225 closed at 12,666.95 on 20 September 1985 and at 38,915.87 on 29 December 1989, 3.1 times as high.** It stood at 19,940.50 on the day of the last rate cut and at 34,266.75 on the day of the first increase. Most of the rise therefore came in the 27 months at 2.5%.

Then the Bank of Japan raised the discount rate five times, to 6% on 30 August 1990, and the index fell to 14,309.41 on 18 August 1992, 63.2% below its high. It had given back nearly all of the gain since the Plaza meeting in under three years.

Whether the accord caused the bubble is disputed, and the series here can't settle it. They show a sequence: the yen rose, growth stopped, the rate was halved and held, and share prices tripled. Maurice Obstfeld, who [studied the yen over these years](https://ideas.repec.org/p/nbr/nberwo/14816.html){:target="_blank"}, puts the weight on monetary policy and on the long-run forces behind the real exchange rate. Germany supports that reading. The D-mark rose almost as much as the yen, and the German policy rate in the same data started to rise in June 1988, eleven months before the Japanese one. The strong yen put the pressure on Japan, and keeping the rate at 2.5% for 27 months was its own choice.

## Then and Now: In 2000 the Same Tool Moved the Euro for a Month

Fifteen years later to the day, central banks tried it in the other direction. On 22 September 2000 the European Central Bank [announced](https://www.ecb.europa.eu/press/pr/date/2000/html/pr000922.en.html){:target="_blank"} that the monetary authorities of the United States and Japan had joined it "in concerted intervention in exchange markets" to support the euro. Dollars per euro from 1999 to 2002, and in the second tab the dollar after the Plaza next to the euro after that day:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
yen = rates["Japan"].dropna()

# the BIS quotes euros per dollar, so the price of a euro in dollars is its inverse
euro = 1 / rates["Euro Area"].dropna()

first_day = euro.loc["2000-09-22"] / euro.loc["2000-09-21"] - 1
to_the_low = euro.loc["2000-10-26"] / euro.loc["2000-09-21"] - 1
since_the_start = euro.loc["2000-09-21"] / euro.loc["1999-01-04"] - 1
to_end_of_2002 = euro.loc["2002-12-31"] / euro.loc["2000-09-21"] - 1


def around(series, last_close_before, before=120, after=520):
    days = list(series.index)
    position = days.index(last_close_before)
    path = series.iloc[position - before : position + after + 1]
    return pd.Series((path / series.loc[last_close_before] * 100).to_numpy(), index=range(-before, after + 1))


# the dollar in yen around the Plaza and the euro in dollars around the purchase of 2000, last close before at 100
paths = pd.DataFrame({"Dollar in yen, 1985": around(yen, "1985-09-20"), "Euro in dollars, 2000": around(euro, "2000-09-21")})

euro = euro.loc["1999-01-04":"2002-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="plz-then-now" src="/assets/data/article-charts.json" label="US dollars per euro from 1999 to 2002, and the dollar in yen around September 1985 next to the euro in dollars around September 2000" code=code_then_now mcp="What was the daily BIS exchange rate of the euro against the US dollar from 4 January 1999 to 31 December 2002 expressed as dollars per euro, by how much did the euro change on 22 September 2000 against 21 September 2000, and what was its lowest level in October 2000?" %}

The euro had lost 27.7% against the dollar since its first trading day, from $1.1790 on 4 January 1999 to $0.8524 on 21 September 2000. On the day of the joint purchase it rose 4.3%, to $0.8890, nearly as much as the dollar had fallen on the Monday after the Plaza.

**On 26 October 2000, five weeks later, a euro cost $0.8252, 3.2% less than before the intervention.** In 1985 the dollar was 16.4% lower after 60 trading days and 36.2% lower after 250. The euro did recover, to $1.0487 at the end of 2002, but it fell back to $0.8384 in July 2001 first and only passed one dollar again on 15 July 2002.

The first-day moves were about the same size, so the selling and buying itself was not the difference. In 1985 the dollar had been falling for seven months, American policy had changed and the Bank of Japan and the Bundesbank let their currencies rise. In 2000 the central banks bought a currency that the market was selling, and nothing else changed that week. For an intervention I would therefore watch two things besides the first day. One is where the currency stood against its high or low of the months before, which shows whether the central banks are pushing with the market or against it. The other is the policy rate of the country whose currency has to rise, because that is where the cost of a successful intervention ends up.


### Data and method

**Source:** the daily US dollar exchange rates and the daily central bank policy rates of the Bank for International Settlements, 1975 to 2002; the yearly real effective exchange rate, current account balance and exports as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1980 to 1991; quarterly real GDP growth of Japan from the OECD, 1984 to 1989; and daily closes of the Nikkei 225 via FinancialModelingPrep, 1985 to 1992.

**How the series is built:** an exchange rate is the number of yen or D-marks a dollar buys on each trading day, so a falling line is a weaker dollar. The Bank for International Settlements expresses the German series before 1999 in euros at the fixed conversion rate. The real effective exchange rate is a yearly average against trading partners, weighted by trade and adjusted for inflation. The policy rate of Japan in these years is the official discount rate. The Nikkei 225 is a price-weighted index without dividends.

**What I did to it:** I multiplied the German series by 1.95583 to get D-marks per dollar, took the inverse of the euro series to get dollars per euro, rebased the real effective exchange rates to 1980 and the two currencies to 20 September 1985, and measured each close of the Nikkei 225 against the highest close since 4 January 1985. For the comparison of 1985 and 2000 each line is the currency divided by its last close before the intervention, 20 September 1985 and 21 September 2000.

**Limits:** the exchange rates are one daily quote, so the first-day moves depend on the hour at which the source measures them, and Tokyo was closed on 23 September 1985. The yearly series can't show the months around the meeting. Germany is West Germany until 1990. The series give the timing and size of the moves. How much of the dollar's fall is due to the accord, and how much of Japan's boom is due to the yen, comes from the sources named in the text and from my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Frankel, "[The Plaza Accord, 30 Years Later](https://ideas.repec.org/p/nbr/nberwo/21813.html){:target="_blank"}" (NBER Working Paper 21813, 2015), on what the accord was and why it worked. Maurice Obstfeld, "[Time of Troubles: The Yen and Japan's Economy, 1985-2008](https://ideas.repec.org/p/nbr/nberwo/14816.html){:target="_blank"}" (NBER Working Paper 14816, 2009), on the yen, monetary policy and the real exchange rate. Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka, "[The Asset Price Bubble and Monetary Policy: Japan's Experience in the Late 1980s and the Lessons](https://www.imes.boj.or.jp/research/abstracts/english/me19-s1-14.html){:target="_blank"}" (Monetary and Economic Studies, vol. 19, no. S-1, 2001), on how the bubble came about.

{% include ft-charts-script.html %}
