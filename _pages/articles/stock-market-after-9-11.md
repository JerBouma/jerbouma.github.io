---
title: "The Stock Market After 9/11: Down 11.6%, Back in 19 Sessions"
seo_title: "Stock Market After 9/11: How Far It Fell and When It Recovered"
date: 2032-06-08 15:00:00 +0200
last_modified_at: 2030-05-07
permalink: /articles/stock-market-after-9-11
excerpt: "Wall Street stayed shut for four trading days after the attacks of 11 September 2001, and when it opened again the fall was over within a month, inside a much longer decline."
description: "The stock market after 9/11: the Dow fell 7.1% on 17 September 2001 and the S&P 500 11.6% in five sessions. It recovered in 19 sessions, while the Fed cut rates to 1.75%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For four trading days after the attacks of 11 September 2001 the American stock exchanges stayed closed, while the rest of the world kept trading and the economy was already weakening. What happened when they opened again?"
cover:
  image: /assets/images/articles/stock-market-after-9-11/cover.jpg
  alt: "The stone front of the New York Stock Exchange with its six tall columns lit in red, white and blue as an American flag, seen from Wall Street, with a decorated tree and people behind barriers in the street below."
  credit: "The New York Stock Exchange in November 2001, Norbert Aepli, CC BY 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:2001-Nov_New_York_NYSE.jpg"
  position: "50% 30%"
  creator: "Norbert Aepli"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

In the late summer of 2001 American shareholders were already having a bad time. The internet bubble had burst the year before, companies that had raised money on a promise were running out of it, and the economy had started to shrink. Then, on the morning of Tuesday 11 September, two hijacked aeroplanes flew into the towers of the World Trade Center, a few hundred metres from the New York Stock Exchange, shortly before the opening bell.

The exchanges did not open that day, nor for the rest of the week. When they did, prices fell hard. How much of what followed came from the attacks, and how much from a decline that was already there? I follow the episode with daily index and share prices from 2000 to 2002, the policy rates and exchange rates of the Bank for International Settlements, and American unemployment and growth figures from the OECD.

## Europe Was Trading When the Towers Were Hit

When the first aeroplane struck, it was early afternoon in Europe, and the exchanges there were open. Traders in London and Frankfurt watched the news on their screens while New York stayed dark, and they had to put a price on the news straight away:

{% capture code_europe %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^FTSE", "^GDAXI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-09-03", end_date="2001-10-31", benchmark_ticker=None)

europe = toolkit.get_historical_data()["Close"]
europe.index = europe.index.astype(str)

indexed = europe / europe.loc["2001-09-10"] * 100
on_the_day = europe.loc["2001-09-11"] / europe.loc["2001-09-10"] - 1
by_friday = europe.loc["2001-09-14"] / europe.loc["2001-09-10"] - 1

economics = Economics(start_date="2001-09-03", end_date="2001-10-31")

# euros, yen and Swiss francs per dollar
dollar = economics.get_exchange_rates(countries=["Euro Area", "Japan", "Switzerland"], period="daily")
dollar.index = dollar.index.astype(str)
dollar_indexed = dollar / dollar.loc["2001-09-10"] * 100
```
{% endcapture %}
{% include ft-chart.html id="s11-europe" src="/assets/data/article-charts.json" label="FTSE 100, DAX and S&P 500, daily, 3 September to 31 October 2001, 10 September 2001 = 100, and euros, yen and Swiss francs per dollar" code=code_europe mcp="What were the daily closes of the FTSE 100 (^FTSE) and the DAX (^GDAXI) from 7 September to 12 October 2001, and how far did each fall on 11 September and between 10 and 21 September?" %}

**London closed the day almost 6% lower and Frankfurt more than 8%, four trading days before New York could react at all.**

The currency market never closed either, and investors moved out of the currency of the country that had been attacked. The dollar fell furthest against the Swiss franc, the traditional refuge in Europe, followed by the yen. By the end of October the dollar bought about as many euros as before the attacks, and slightly more yen.

## The Fed Kept the Money Moving

In the first days the danger was in the plumbing of the financial system more than in share prices. Banks and brokers in lower Manhattan had been forced out of their offices or lost their phone and data lines, and could not send the payments they owed. The banks waiting for that money then could not pay others in turn. The Federal Reserve stepped in as lender, and on the day after the attacks it lent more than two hundred times as much through its discount window as on an ordinary day in the month before.[^ferguson] It also set up swap lines with the European Central Bank and the Bank of England, so that banks abroad could get hold of dollars. A central bank can lend like this in the currency it issues. That is what [Mexico could not do when its dollar reserves ran out in 1994](/articles/tequila-crisis-1994).

On the morning the markets reopened, the Fed cut its target rate, the interest rate it steers, by half a percentage point, and the European Central Bank did the same that day, 'in concert' with it.[^fed][^ecb] The Fed had already cut seven times that year because the economy was weakening, and its last two cuts before the attacks had been a quarter of a point each. The attacks made it move faster again:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2001-01-01", end_date="2001-12-31")

rates = economics.get_central_bank_policy_rate(period="daily")
rates.index = rates.index.astype(str)
rates = rates[["United States", "Euro Area", "United Kingdom"]].ffill()

# the days on which a rate changed, per central bank
changes = {country: rates[country][rates[country].diff() != 0] for country in rates.columns}
cut_after_attacks = rates.loc["2001-09-10", "United States"] - rates.loc["2001-12-31", "United States"]

# the Financial Stress Index of the Office of Financial Research
stress = economics.get_ofr_financial_stress_index()
stress.index = stress.index.astype(str)
stress = stress["Financial Stress Index"]
```
{% endcapture %}
{% include ft-chart.html id="s11-rates" src="/assets/data/article-charts.json" label="Policy rates of the Federal Reserve, the European Central Bank and the Bank of England, daily, 2 January to 31 December 2001, and the OFR Financial Stress Index" code=code_rates mcp="What were the central bank policy rates of the United States, the euro area and the United Kingdom on each day from 1 August to 31 December 2001 according to the BIS, and on which days did each rate change?" %}

**By December the Fed's rate was half of what it had been on the day before the attacks.**

The European Central Bank and the Bank of England cut too, though by less. Next to that, the strain in markets faded over the same weeks. The Financial Stress Index of the Office of Financial Research combines yield spreads (the extra interest riskier borrowers pay), volatility and funding costs into one number, with zero as the average. It reached its highest level of 2001 at the end of the week the markets reopened and was back below its level of 10 September by early November. The data can't tell whether the central banks caused that or the news simply stopped getting worse, because both happened in the same weeks.

## Wall Street Reopened to Its Worst Week in Years

Bond and futures trading came back on Thursday 13 September, and on Monday 17 September all American securities markets resumed trading, 'without incident' as the chairman of the Securities and Exchange Commission told the Senate that week.[^sec] The selling started straight away. The Dow Jones Industrial Average lost more points that day than on any day before it, and prices kept falling for the rest of the week:

{% capture code_reopening %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC", "^DJI", "^VIX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-08-01", end_date="2001-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

# the exchanges were closed from 11 to 14 September
closed = ["2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14"]
close = close.drop(index=closed, errors="ignore")

before = close.loc["2001-09-10"]
indexed = close[["^GSPC", "^DJI"]] / before[["^GSPC", "^DJI"]] * 100

first_day = close.loc["2001-09-17"] / before - 1
five_sessions = close.loc["2001-09-21"] / before - 1

# the first close at or above that of 10 September, per index
reopened = close.loc["2001-09-17":, ["^GSPC", "^DJI"]]
back = (reopened >= before[["^GSPC", "^DJI"]]).idxmax()
sessions = {ticker: len(reopened.loc[:day]) for ticker, day in back.items()}
```
{% endcapture %}
{% include ft-chart.html id="s11-reopening" src="/assets/data/article-charts.json" label="S&P 500 and Dow Jones Industrial Average, daily, 1 August to 31 December 2001, 10 September 2001 = 100, and the VIX" code=code_reopening mcp="What were the daily closes of the S&P 500 (^GSPC), the Dow Jones Industrial Average (^DJI) and the VIX (^VIX) from 4 September to 12 November 2001, how far did each index fall from 10 September to 21 September, and on which day did each first close above its level of 10 September again?" %}

**After one week the S&P 500, the index of large American companies, was about an eighth below its level of the day before the attacks.**

It was the index's largest fall over five trading days since August 1998, the month in which Russia defaulted on its debt. The VIX, which measures how much movement option prices expect over the next month and is often called the fear gauge, reached its highest level of the year in that same week.

Then the selling stopped as quickly as it had started. Within a month the S&P 500 was back above its close of 10 September, and the VIX had first dropped below its level of that day even sooner. The Dow, which holds only 30 companies, Boeing among them, took until early November.

## Airlines Lost What Defence Contractors Gained

An index of 500 companies hides how differently the attacks hit them. American airspace had been closed to civilian flights for days, and nobody knew how many passengers would get back on an aeroplane. Defence companies, on the other hand, could expect the government to spend more on its military. Investors drew that line on the first morning:

{% capture code_sectors %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# Southwest Airlines, Alaska Air, Boeing, Lockheed Martin, Northrop Grumman, General Dynamics
toolkit = Toolkit(["LUV", "ALK", "BA", "LMT", "NOC", "GD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-08-01", end_date="2001-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)
close = close.drop(index=["2001-09-11", "2001-09-12", "2001-09-13", "2001-09-14"], errors="ignore")

indexed = close / close.loc["2001-09-10"] * 100

first_day = close.loc["2001-09-17"] / close.loc["2001-09-10"] - 1
year_end = close.loc["2001-12-31"] / close.loc["2001-09-10"] - 1

airlines_first_day = first_day[["LUV", "ALK"]].mean()
defence_first_day = first_day[["LMT", "NOC", "GD"]].mean()
```
{% endcapture %}
{% include ft-chart.html id="s11-sectors" src="/assets/data/article-charts.json" label="Share prices of Southwest Airlines, Alaska Air, Boeing, Lockheed Martin, Northrop Grumman and General Dynamics, daily, 1 August to 31 December 2001, 10 September 2001 = 100" code=code_sectors mcp="What were the daily closing prices of Southwest Airlines (LUV), Alaska Air (ALK), Boeing (BA), Lockheed Martin (LMT), Northrop Grumman (NOC) and General Dynamics (GD) from 10 September to 31 December 2001, and how much did each change on 17 September and by 31 December compared with 10 September?" %}

**On the first day of trading the two airlines lost about a quarter of their value, while the three defence contractors rose by more than a tenth on average.**

Boeing, which builds the aircraft the airlines order, fell sharply too, though less than its customers. Not all of that first reaction lasted. Southwest Airlines ended the year above its price of 10 September, while Boeing was still below it. All three defence contractors were still above theirs.

Congress moved fast for the airlines. Eleven days after the attacks the President signed a law that gave them up to $15 billion in compensation and loan guarantees.[^congress]

## The Bear Market Had Started Long Before

The fall after the attacks was over within a month, yet the autumn of 2001 felt terrible for shareholders because of what came before and after it. The S&P 500 had set its record in March 2000, at the height of the internet bubble, and by the day before the attacks it had already lost more than a quarter of its value. The economy was in trouble too:

{% capture code_bear %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", benchmark_ticker=None)

since_2000 = toolkit.get_historical_data()["Close"].squeeze().dropna()
since_2000.index = since_2000.index.astype(str)

# the first tab runs to 2002, the second to the end of 2025
close = since_2000.loc[:"2002-12-31"]

record = close.max()
below_record = close["2001-09-10"] / record - 1
high_after = close.loc["2001-09-21":].max()
low = close.min()
low_on_10_september = low / close["2001-09-10"] - 1

# where the index stood at the end of 2025, and the first close above the record of 2000
end_2025 = since_2000["2025-12-31"]
times_10_september = end_2025 / close["2001-09-10"]
back_above_record = since_2000[since_2000 > record].index[0]

economics = Economics(start_date="2000-01-01", end_date="2002-12-31")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="monthly")
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
```
{% endcapture %}
{% include ft-chart.html id="s11-bear" src="/assets/data/article-charts.json" label="S&P 500, daily, 3 January 2000 to 31 December 2002 and to 31 December 2025, the unemployment rate of the United States per month and real GDP growth per quarter" code=code_bear mcp="What was the daily close of the S&P 500 (^GSPC) from January 2000 to December 2002, on which days were its highest and lowest close, on which day did it first close above its record of 2000 again and what was its close on 31 December 2025, and what were the monthly unemployment rate and the quarterly real GDP growth of the United States over those years according to the OECD?" %}

**The rebound lasted until the new year, and then the old fall resumed.**

Unemployment had been rising since the end of 2000, and output had shrunk in the first quarter of 2001. It shrank again in the quarter of the attacks and grew a little in the quarter after, while more people lost their jobs into the winter. After the collapse of Enron at the end of 2001, a string of accounting scandals in 2002, with WorldCom the largest, hit confidence in what companies reported, and share prices fell further. By October 2002 the index had lost about half its value since the record, and well below its low of September 2001.

Over the longer run the index did make it back. It passed its record of 2000 in 2007, lost it again in the financial crisis of 2008 and stayed above it only from 2013. At the end of December 2025 it stood at more than six times its close of the day before the attacks, without counting dividends.

## Then and Now: Madrid and London Kept Trading

Two later attacks on European capitals offer the same test, but with the exchange open. In March 2004 bombs exploded on commuter trains in Madrid, and in July 2005 on the London Underground and a bus. Both exchanges stayed open through the day:

{% capture code_later %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit


def closes(ticker, start, end):
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None)
    close = toolkit.get_historical_data()["Close"].squeeze().dropna()
    close.index = close.index.astype(str)
    return close


def path(close, day_before, sessions=40):
    start = close.index.get_loc(day_before)
    window = close.iloc[start : start + sessions + 1]
    return pd.Series((window / window.iloc[0] * 100).to_numpy())


new_york = closes("^GSPC", "2001-08-01", "2001-12-31")
madrid = closes("^IBEX", "2004-02-01", "2004-06-30")
london = closes("^FTSE", "2005-06-01", "2005-10-31")

by_session = pd.DataFrame({
    "S&P 500 (2001)": path(new_york, "2001-09-10"),
    "IBEX 35 (2004)": path(madrid, "2004-03-10"),
    "FTSE 100 (2005)": path(london, "2005-07-06"),
})

# the first trading day on which each index was back at 100
back = {name: int((series.iloc[1:] >= 100).idxmax()) for name, series in by_session.items()}
```
{% endcapture %}
{% include ft-chart.html id="s11-later" src="/assets/data/article-charts.json" label="S&P 500 from 10 September 2001, IBEX 35 from 10 March 2004 and FTSE 100 from 6 July 2005 over the next 40 trading days, last close before the attack = 100" code=code_later mcp="What were the daily closes of the IBEX 35 (^IBEX) from 10 March to 7 May 2004 and of the FTSE 100 (^FTSE) from 6 July to 1 September 2005, how far did each fall on 11 March 2004 and 7 July 2005, and on which day did each first close above its level of the day before the attack again?" %}

**Each later attack moved prices less than the one in New York, and London had made up its loss by the next day.**

Madrid needed about a month, the same time as New York in 2001, but something else played a part there. The market's lowest point came the day after a general election in which the government lost power, so part of that fall belongs to politics. My reading is that investors had learned from 2001 that such an attack does little to the profits of most companies, but three episodes can't prove that.

What I would watch after a shock of this kind is therefore what it does to earnings and to credit. On the first day, the gap between the industries that lose and those that gain shows where the damage is. Measures of financial stress and the central bank's lending show whether the payment system holds. The level of the index a month later mostly reflects the trend it was already on, which in 2001 pointed down and in 2005 pointed up. A caution belongs with that. None of these three attacks did much damage to the economy itself. After Pearl Harbor in 1941, which drew the United States into four years of war, the index needed about ten months to get back.

[^ferguson]: [Roger Ferguson, September 11, the Federal Reserve, and the Financial System, 5 February 2003](https://www.federalreserve.gov/boarddocs/speeches/2003/20030205/default.htm){:target="_blank"}
[^fed]: [Federal Reserve, statement of 17 September 2001](https://www.federalreserve.gov/boarddocs/press/general/2001/20010917/){:target="_blank"}
[^ecb]: [European Central Bank, press release of 17 September 2001](https://www.ecb.europa.eu/press/pr/date/2001/html/pr010917.en.html){:target="_blank"}
[^sec]: [Harvey Pitt, testimony to the Senate Banking Committee, 20 September 2001](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}
[^congress]: [Air Transportation Safety and System Stabilization Act, Public Law 107-42](https://www.congress.gov/107/plaws/publ42/PLAW-107publ42.htm){:target="_blank"}

### Data and method

**Source:** daily closing levels of the S&P 500, the Dow Jones Industrial Average, the VIX, the FTSE 100, the DAX and the IBEX 35 and daily closing prices of six American companies, through FinancialModelingPrep, with the S&P 500 up to 31 December 2025 for the second tab of the bear market chart; the [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} and [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements; the [Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/){:target="_blank"} of the Office of Financial Research; and the monthly unemployment rate and quarterly real GDP growth of the United States from the OECD. The dates and amounts of the central banks' actions come from the sources in the notes.

**How the series is built:** the indices are price indices without dividends. The S&P 500 before 1957 is the daily series of its predecessor with 90 companies, which I used for 1941. The BIS records a policy rate on the day a change took effect. The Financial Stress Index starts in 2000 and has no value for 11 to 14 September 2001.

**What I did to it:** I set every index, share price and exchange rate to 100 at its close of 10 September 2001 and left the four closed days empty for the American series. I counted sessions from the first day of trading after each attack to the first close at or above the last close before it. The airline and defence figures are simple averages of two and three share prices. For Madrid and London I used the same count from the closes of 10 March 2004 and 6 July 2005.

**Limits:** closing prices miss what happened within the day, such as the low of the FTSE 100 on 7 July 2005. The six companies are those with a price record over the whole period, and the larger airlines of 2001 are missing because their old shares no longer exist, so the airline losses shown are on the mild side. The GDP figures are the revised ones. The comparison of three attacks says nothing about how often such a recovery holds.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Roger Ferguson, "[September 11, the Federal Reserve, and the Financial System](https://www.federalreserve.gov/boarddocs/speeches/2003/20030205/default.htm){:target="_blank"}" (speech at Vanderbilt University, 5 February 2003), by the Federal Reserve's vice chairman of that time. James McAndrews and Simon Potter, "[Liquidity Effects of the Events of September 11, 2001](https://www.newyorkfed.org/research/epr/02v08n2/0211mcan.html){:target="_blank"}" (Federal Reserve Bank of New York Economic Policy Review, volume 8, number 2, November 2002), on how payments between banks broke down and were restored. Harvey Pitt, "[The Condition of the U.S. Financial Markets Following the Recent Terrorist Attacks](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}" (testimony to the Senate Banking Committee, 20 September 2001).

{% include ft-charts-script.html %}
