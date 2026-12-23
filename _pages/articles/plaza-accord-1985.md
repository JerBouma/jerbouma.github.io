---
title: "The Plaza Accord: How the Dollar Lost Half Its Value"
seo_title: "What Was the Plaza Accord? The Dollar's 50% Fall Explained"
date: 2029-08-14 15:00:00 +0200
last_modified_at: 2028-06-20
permalink: /articles/plaza-accord-1985
excerpt: "In 1985 five countries agreed to bring the dollar down. It fell much further than they wanted, and Japan's answer to its strong yen helped feed a boom in Tokyo that ended in a crash."
description: "What was the Plaza Accord? After 22 September 1985 the dollar fell 49.8% against the yen and 45.2% against the D-mark, and the Nikkei tripled before losing 63.2%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "On a Sunday in September 1985 five finance ministers met in a New York hotel and agreed that the dollar was too expensive. What followed went much further than they had planned, and Japan felt it more than anyone."
cover:
  image: /assets/images/articles/plaza-accord-1985/cover.jpg
  alt: "The white facade and green roof of the Plaza Hotel in New York seen across the Pond in Central Park, with office towers behind it and trees in spring leaf in front."
  credit: "The Plaza Hotel seen from Central Park, New York, May 2020, photo by Cheburashka007, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Plaza_Hotel_viewed_from_Central_Park.jpg"
  position: "50% 55%"
  creator: "Cheburashka007"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In the first half of the 1980s the dollar only seemed to go up. The Federal Reserve under Paul Volcker had raised interest rates very high to break the inflation of the 1970s, and the government of Ronald Reagan borrowed heavily, so money from all over the world flowed into dollars. At least that is the usual explanation, which the exchange rates themselves can't prove. Whatever the cause, the strong dollar made American goods expensive abroad and imports cheap at home.

On Sunday 22 September 1985 the finance ministers and central bank governors of the United States, Japan, West Germany, France and the United Kingdom met at the Plaza Hotel in New York to do something about it. This is the story of what they agreed, why the dollar then fell much further than they wanted, and how the strong yen that followed changed Japan. I follow it from 1980 to 1992 with the daily exchange rates and policy rates of the Bank for International Settlements, the yearly figures of the Global Macro Database and the daily closes of the Nikkei 225.

## American Factories Paid for the Strong Dollar

A useful way to see how expensive a currency has become is the real effective exchange rate. It measures a currency against those of the country's trading partners, after allowing for differences in inflation, so a higher value means the country's goods have become dearer abroad. For the United States it rose by about two-fifths between 1980 and 1985, and most of that rise was against Europe. Early in 1985 a dollar bought twice as many D-marks as it had five years before:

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

**By 1985 the United States was buying far more from the rest of the world than it sold to it.** Its current account, the balance of a country's trade and income with the rest of the world, had been in small surplus in 1980 and was in a deficit close to 3% of GDP five years later. Japan and West Germany ran large surpluses on the other side. American manufacturers lost sales to imports and asked Congress for tariffs on Japanese goods. James Baker, who became Treasury Secretary early in 1985, offered a cheaper dollar as an alternative to tariffs.

The dollar had in fact already started to fall by the time the ministers met. From its high in February it had lost about a sixth of its value in D-marks. The economist Jeffrey Frankel reads the accord as shorthand for a change in American policy that began when Baker took over at the Treasury, with the meeting in September as its most visible moment.[^frankel]

## One Careful Sentence Sent the Dollar Down

Most of the statement the five released that Sunday was about the economic policies each of them would follow. One sentence mattered for the markets: "some further orderly appreciation of the main non-dollar currencies against the dollar is desirable". In plain words, they wanted the dollar to fall. The five would also "stand ready to cooperate more closely to encourage this when to do so would be helpful", which in practice meant that their central banks would sell dollars together.[^plaza] The markets took the hint at once, and on the Monday the dollar had its worst day against the yen in at least ten years:

{% capture code_dollar %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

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

# where it stands: yen per dollar at the end of each month, 1985 to 2025
month_end = yen.loc["1985-01-02":"2025-12-31"].groupby(yen.loc["1985-01-02":"2025-12-31"].index.str[:7]).last()
since_the_plaza = yen.loc["2025-12-31"] / yen.loc["1985-09-20"] - 1
```
{% endcapture %}
{% include ft-chart.html id="plz-dollar" src="/assets/data/article-charts.json" label="Yen and D-marks per US dollar from January 1985 to December 1988, and yen per US dollar from 1985 to 2025" code=code_dollar mcp="What were the daily BIS exchange rates of Japan and Germany against the US dollar from 2 January 1985 to 30 December 1988, with the German series multiplied by 1.95583 to get D-marks, by how much did each change on 23 September 1985 against 20 September 1985, by how much between 20 September 1985 and 31 December 1987, and what was the yen per US dollar at the end of each month from January 1985 to December 2025?" %}

**By the end of 1987 a dollar bought only half as many yen as on the Friday before the meeting.** Against the D-mark it lost almost as much. The fall went on for so long that the governments began to worry about it. In February 1987 they met again, now with Canada, at the Louvre in Paris, and declared that they wanted to "foster stability of exchange rates around current levels".[^louvre] The market paid little attention, and over the rest of that year the dollar lost about a fifth of its value in yen. Governments had been able to speed up a fall that was already under way, but when they tried to stop it a year and a half later, the market did not follow them.

The yen kept gaining long after that. At its strongest, late in 2011, a dollar bought only about 76 yen. It weakened again in the years after, and in December 2025 a dollar cost about 157 yen, still about a third less than on the Friday before the Plaza meeting.

## Imports Got Dearer Before They Got Fewer

A cheaper dollar was meant to shrink the American deficit, as Americans would buy fewer foreign goods and sell more of their own:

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

**For two years the weaker dollar made the deficit larger.** Economists call this the J-curve. Many imports are priced in foreign currency and ordered months ahead. At first a weaker dollar simply makes the same goods more expensive, and people and companies only buy less of them a year or two later. By 1990 the deficit was less than half the size it had been in 1987.

Japan felt the other side of this much sooner. Its exporters received far fewer yen for every car or television they sold abroad, and within three years exports shrank by almost a third as a share of Japan's economy. Germany, whose currency had risen almost as much, kept adding to its surplus until the end of the decade, which shows that the exchange rate was only one of the forces at work. The same argument about a surplus country and its currency came back two decades later, after [China joined the World Trade Organization](/articles/china-wto-accession).

## Japan Answered the Strong Yen With Cheap Money

In Japan the strong yen got a name of its own, *endaka*, and the companies that lived off exports felt it within months. Growth slowed sharply in 1986, and in one quarter of that year the economy shrank:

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

**The Bank of Japan cut its rate in half in about a year, and then left it there for more than two years.** The discount rate, the rate at which the central bank lent to commercial banks, had been 5% since 1983. It came down in five steps from early 1986, and the last cut came the day after the Louvre meeting, where Japan had promised to support spending at home. By the middle of 1987 the economy was growing quickly again, but the rate stayed at its low until the spring of 1989.

Raising it earlier would have pushed the yen up further, which was the one thing the Louvre agreement was meant to prevent. Economists at the Bank of Japan later looked back at how the bubble of these years came about and what monetary policy had to do with it.[^boj] My own reading of the dates is that the exchange rate tied the bank's hands for longer than the economy needed.

## Cheap Money Found Its Way Into Tokyo's Shares

With the economy growing again and borrowing cheap, money went into shares and land. Most of the rise in share prices came in the years the rate stayed at its low:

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

**On the last trading day of 1989 the Nikkei 225 stood about three times as high as on the Friday before the Plaza meeting.** From the spring of 1989 the Bank of Japan raised its rate again, several times in little more than a year, and the market turned. In less than three years the index lost more than 60% of its value and gave back nearly all of its gain since the Plaza meeting.

Whether the accord caused the bubble is disputed, and these series can't settle it. They show a sequence: the yen rose, growth stalled, the rate was halved and held, and share prices soared. Maurice Obstfeld, who studied the yen over these years, puts the weight on monetary policy and on the long-run forces behind the real exchange rate.[^obstfeld] Germany's case supports that view. The D-mark rose almost as much as the yen, but the German central bank started to raise its rate in the summer of 1988, almost a year before the Bank of Japan did. The strong yen put the pressure on Japan, but keeping money that cheap for that long was Japan's own choice.

## Then and Now: In 2000 the Same Tool Moved the Euro for a Month

Fifteen years later to the day, central banks tried the same thing the other way around. The euro had been launched at the start of 1999 and had lost more than a quarter of its value against the dollar since then. On 22 September 2000 the European Central Bank announced that the monetary authorities of the United States and Japan had joined it "in concerted intervention in exchange markets" to support the euro.[^ecb] The euro jumped that day, but within weeks the gain was gone:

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

**Five weeks later the euro was cheaper than before the central banks stepped in.** On the day itself the euro rose by about as much as the dollar had fallen on the Monday after the Plaza meeting, so the buying and selling itself was not what made the difference. In 1985 the dollar had been falling for seven months, American policy had changed and the Bank of Japan and the Bundesbank, West Germany's central bank, were willing to let their currencies rise. In 2000 the central banks bought a currency that the market was selling, and nothing else changed that week. The euro did recover, but in the summer of 2001 it was back close to its low of 2000, and it only passed one dollar again a year after that.

So when governments step into a currency market, I would look at two things besides the first day. One is where the currency stands compared with its high or low of the months before, which shows whether they push with the market or against it. The other is the interest rate of the country whose currency has to rise, because that is where the cost of a successful intervention ends up, as Japan found out after 1985.

[^frankel]: [Jeffrey Frankel, The Plaza Accord, 30 Years Later, NBER Working Paper 21813, 2015](https://ideas.repec.org/p/nbr/nberwo/21813.html){:target="_blank"}
[^plaza]: [Announcement of the G5 ministers and governors, 22 September 1985](https://www.g7.utoronto.ca/finance/fm850922.htm){:target="_blank"}
[^louvre]: [Statement of the G6 ministers and governors at the Louvre, 22 February 1987](https://www.g7.utoronto.ca/finance/fm870222.htm){:target="_blank"}
[^boj]: [Okina, Shirakawa and Shiratsuka, The Asset Price Bubble and Monetary Policy, Bank of Japan, 2001](https://www.imes.boj.or.jp/research/abstracts/english/me19-s1-14.html){:target="_blank"}
[^obstfeld]: [Maurice Obstfeld, Time of Troubles: The Yen and Japan's Economy, 1985-2008, NBER Working Paper 14816, 2009](https://ideas.repec.org/p/nbr/nberwo/14816.html){:target="_blank"}
[^ecb]: [European Central Bank, press release of 22 September 2000](https://www.ecb.europa.eu/press/pr/date/2000/html/pr000922.en.html){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and the daily central bank policy rates of the Bank for International Settlements, 1975 to 2002, and for the yen to 31 December 2025; the yearly real effective exchange rate, current account balance and exports as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 1980 to 1991; quarterly real GDP growth of Japan from the OECD, 1984 to 1989; and daily closes of the Nikkei 225 via FinancialModelingPrep, 1985 to 1992.

**How the series is built:** an exchange rate is the number of yen or D-marks a dollar buys on each trading day, so a falling line is a weaker dollar. The Bank for International Settlements expresses the German series before 1999 in euros at the fixed conversion rate. The real effective exchange rate is a yearly average against trading partners, weighted by trade and adjusted for inflation. The policy rate of Japan in these years is the official discount rate. The Nikkei 225 is a price-weighted index without dividends.

**What I did to it:** I multiplied the German series by 1.95583 to get D-marks per dollar, took the inverse of the euro series to get dollars per euro, rebased the real effective exchange rates to 1980 and the two currencies to 20 September 1985, took the last daily rate of each month for the yen from 1985 to 2025, and measured each close of the Nikkei 225 against the highest close since 4 January 1985. For the comparison of 1985 and 2000 each line is the currency divided by its last close before the intervention, 20 September 1985 and 21 September 2000.

**Limits:** the exchange rates are one daily quote, so the first-day moves depend on the hour at which the source measures them, and Tokyo was closed on 23 September 1985. The yearly series can't show the months around the meeting. Germany is West Germany until 1990. The series give the timing and size of the moves. How much of the dollar's fall is due to the accord, and how much of Japan's boom is due to the yen, comes from the sources in the notes and from my own reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeffrey Frankel, "[The Plaza Accord, 30 Years Later](https://ideas.repec.org/p/nbr/nberwo/21813.html){:target="_blank"}" (NBER Working Paper 21813, 2015), on what the accord was and why it worked. Maurice Obstfeld, "[Time of Troubles: The Yen and Japan's Economy, 1985-2008](https://ideas.repec.org/p/nbr/nberwo/14816.html){:target="_blank"}" (NBER Working Paper 14816, 2009), on the yen, monetary policy and the real exchange rate. Kunio Okina, Masaaki Shirakawa and Shigenori Shiratsuka, "[The Asset Price Bubble and Monetary Policy: Japan's Experience in the Late 1980s and the Lessons](https://www.imes.boj.or.jp/research/abstracts/english/me19-s1-14.html){:target="_blank"}" (Monetary and Economic Studies, vol. 19, no. S-1, 2001), on how the bubble came about.

{% include ft-charts-script.html %}
