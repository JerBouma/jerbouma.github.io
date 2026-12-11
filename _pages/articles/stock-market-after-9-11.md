---
title: "The Stock Market After 9/11: Down 11.6%, Back in 19 Sessions"
seo_title: "Stock Market After 9/11: How Far It Fell and When It Recovered"
date: 2030-05-07 15:00:00 +0200
last_modified_at: 2030-05-07
permalink: /articles/stock-market-after-9-11
excerpt: "When Wall Street reopened on 17 September 2001 the Dow lost 684.81 points, or 7.1%. The S&P 500 fell 11.6% in five sessions and was back above its level of 10 September after 19, in a bear market that was 18 months old."
description: "The stock market after 9/11: the Dow fell 7.1% on 17 September 2001 and the S&P 500 11.6% in five sessions. It recovered in 19 sessions, while the Fed cut rates to 1.75%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "American stock exchanges were closed for four trading days after the attacks of 11 September 2001. How much of what followed came from the attacks, and how much from a downturn that was already there?"
key_points:
  - "The Dow Jones Industrial Average fell 684.81 points, or 7.1%, on 17 September 2001, and the S&P 500 lost 11.6% in the five sessions to 21 September."
  - "The S&P 500 closed above its level of 10 September again on 11 October, the 19th session after the reopening, and the Federal Reserve cut its target rate from 3.5% to 1.75% in four steps by 11 December."
  - "The recovery did not last: the index was already 28.5% below its record of March 2000 on 10 September, and on 9 October 2002 it closed at 776.76, another 28.9% lower."
cover:
  image: /assets/images/articles/stock-market-after-9-11/cover.jpg
  alt: "The stone front of the New York Stock Exchange with its six tall columns lit in red, white and blue as an American flag, seen from Wall Street, with a decorated tree and people behind barriers in the street below."
  credit: "The New York Stock Exchange in November 2001, Norbert Aepli, CC BY 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:2001-Nov_New_York_NYSE.jpg"
  position: "50% 30%"
  creator: "Norbert Aepli"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On Monday 17 September 2001 the Dow Jones Industrial Average fell 684.81 points, more than on any day before it. That was 7.1%, on the first day of trading after the attacks of 11 September, which had kept the American stock exchanges closed for four trading days.

What did the attacks do to the stock market? The S&P 500 lost 11.6% in the five sessions after the reopening and closed above its level of 10 September again on 11 October, the 19th session. So the fall that belongs to the attacks was undone within a month. The larger loss of those years came from somewhere else, because on 10 September the index was already 28.5% below its record of March 2000, and a year later it stood lower than on any day of that September. A shock from outside the economy moves prices for as long as it changes what companies are expected to earn, and for most companies that turned out to be weeks. I follow the episode with daily index and share prices from 2000 to 2002, the policy rates and exchange rates of the Bank for International Settlements, and American unemployment and growth figures from the OECD.

## The S&P 500 Lost 11.6% in Five Sessions

The first aeroplane hit the World Trade Center at 8.46 in the morning, 44 minutes before the opening bell, and the exchanges did not open that day. They stayed shut until the following Monday, and [on 17 September all American securities markets resumed trading](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}. The S&P 500 and the Dow from August to December 2001, both against their close of 10 September:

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

**The S&P 500 fell 4.9% on the day it reopened and 11.6% over the first five sessions, from 1,092.54 to 965.80 on 21 September.** The Dow lost 14.3% in those five sessions. For the S&P 500 it was the largest fall over five sessions since August 1998, the month of Russia's default, and before that since October 1987.

The way back took less than three weeks. From its low the index gained 13.6% in 14 sessions and closed at 1,097.43 on 11 October. The Dow, which holds 30 companies and has Boeing among them, needed until 9 November, the 40th session.

Option prices tell the same story about uncertainty. The VIX, which is the volatility of the S&P 500 over the next 30 days that option prices imply, closed at 31.84 on 10 September and at 43.74 on 20 September, its highest close of the year. On 2 October it was below its level of 10 September again.

Other shocks to the United States left less of a mark or far more. After President Kennedy was shot on 22 November 1963 the S&P 500 fell 2.8% that afternoon and had made it up at the next session. After the attack on Pearl Harbor it fell 3.8% on Monday 8 December 1941 and needed until October 1942 to get back, because that attack started four years of war for the country.

## London and Frankfurt Had Fallen 5.7% and 8.5% on the Day Itself

The 4.9% of 17 September was not news by then. When the attacks began it was early afternoon in Europe, and the exchanges there were open. Share indices in London, Frankfurt and New York from 3 September to 31 October, with the dollar in the second tab:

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

**The FTSE 100 closed 5.7% lower on 11 September and the DAX 8.5% lower, four trading days before New York could react at all.** By Friday 14 September London was 5.5% below its close of the 10th and Frankfurt 11.9%.

The first day in New York was therefore mostly catching up. On 17 September, while the S&P 500 fell 4.9%, the FTSE 100 and the DAX both rose about 3%. The rest of that week was different, because all three fell together to a low on 21 September, when London was 13.4% and Frankfurt 18.9% below their level of the 10th. That second leg is the part the closure had not delayed. London was back on 5 October and Frankfurt on 11 October, the same day as New York.

The currency market never closed either. The dollar lost 6.1% against the Swiss franc between 10 and 21 September and 3.3% against the yen, and it was down 2.4% against the euro on the 17th. Investors moved out of the currency of the country that was attacked, and by the end of October the dollar bought more euros and yen than before.

## Airlines Lost a Quarter in a Day While Defence Shares Gained 13%

An index of 500 companies hides how differently the attacks hit them. American airspace was closed to civilian flights for days, and nobody knew how many passengers would come back. Six companies with a complete price record, against their close of 10 September:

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

**On 17 September the two airlines lost 26% on average and the three defence contractors gained 13%.** Southwest fell 24.1% and Alaska Air 28.6%, and Boeing, which builds the aircraft they order, 17.6%. Lockheed Martin rose 14.7% and Northrop Grumman 15.7% on the same day.

That spread of about 40 percentage points is the market deciding within one session who would earn less and who more. It did not get all of it right. Southwest ended the year 7.9% above its price of 10 September, while Boeing was still 10.8% below it. The defence contractors kept their gain, with Lockheed Martin 21.8% higher at the end of December.

Congress moved fast for the airlines. The [Air Transportation Safety and System Stabilization Act](https://www.congress.gov/107/plaws/publ42/PLAW-107publ42.htm){:target="_blank"} was signed on 22 September, eleven days after the attacks, with $5 billion in compensation and up to $10 billion in loan guarantees.

## The Fed Cut Its Rate by 1.75 Percentage Points in Under Three Months

The danger in the first days was in the payment system more than in share prices. Banks in lower Manhattan could not send the payments they owed, so other banks did not receive the money they were counting on. The Federal Reserve lent it to them. On 12 September its lending through the discount window was about $46 billion, [more than two hundred times the daily average of the month before](https://www.federalreserve.gov/boarddocs/speeches/2003/20030205/default.htm){:target="_blank"}, and it set up swap lines of up to $50 billion with the European Central Bank and $30 billion with the Bank of England so that banks abroad could get dollars. A central bank can do this in the currency it issues, which is what [Mexico could not do when its dollar reserves ran out in 1994](/articles/tequila-crisis-1994).

On the morning of 17 September the Federal Reserve also [lowered its target for the federal funds rate by 50 basis points to 3%](https://www.federalreserve.gov/boarddocs/press/general/2001/20010917/){:target="_blank"}, and the European Central Bank [cut by the same amount that day](https://www.ecb.europa.eu/press/pr/date/2001/html/pr010917.en.html){:target="_blank"}, 'in concert' with it. The policy rates of the three central banks during 2001, with a measure of financial stress in the second tab:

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

**The federal funds target went from 3.5% on 10 September to 1.75% on 11 December, in four cuts.** The European Central Bank went from 4.25% to 3.25% and the Bank of England from 5% to 4%.

The Federal Reserve had already lowered its rate seven times in 2001 before the attacks, from 6.5% in January, because the economy was weakening. What the attacks changed was the pace. The cuts of June and August had been 25 basis points each, and the three that came from 17 September were 50.

The stress in markets faded with the money and the cuts. The Financial Stress Index of the Office of Financial Research combines yield spreads, volatility and funding costs into one number, with zero as the average. It stood at 3.7 on 10 September and at 6.9 on 21 September, its highest value of 2001, and on 9 November it was below its level of 10 September again. Whether the central banks caused that or the news simply stopped getting worse can't be read from the series, because both happened in the same weeks.

## The Index Was Already 28.5% Below Its Record

Nineteen sessions is a short time, and the autumn of 2001 is remembered as a bad one for shareholders because of the 18 months before it and the year after it. The S&P 500 from 2000 to 2002, with American unemployment and growth in the other tabs:

{% capture code_bear %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2002-12-31", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].squeeze()
close.index = close.index.astype(str)

record = close.max()
below_record = close["2001-09-10"] / record - 1
high_after = close.loc["2001-09-21":].max()
low = close.min()
low_on_10_september = low / close["2001-09-10"] - 1

economics = Economics(start_date="2000-01-01", end_date="2002-12-31")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="monthly")
growth = economics.get_gross_domestic_product_growth(countries=["United States"])
```
{% endcapture %}
{% include ft-chart.html id="s11-bear" src="/assets/data/article-charts.json" label="S&P 500, daily, 3 January 2000 to 31 December 2002, the unemployment rate of the United States per month and real GDP growth per quarter" code=code_bear mcp="What was the daily close of the S&P 500 (^GSPC) from January 2000 to December 2002, on which days were its highest and lowest close, and what were the monthly unemployment rate and the quarterly real GDP growth of the United States over those years according to the OECD?" %}

**On 10 September 2001 the S&P 500 stood 28.5% below its record close of 1,527.46 of 24 March 2000.** A bear market is a fall of 20% or more from the high, and this one had been running for a year and a half when the attacks came.

The economy was in a downturn too. Unemployment had risen from 3.9% in December 2000 to 4.9% in August 2001, and output had shrunk in the first quarter. It shrank again in the third quarter, by 0.4%, and grew by 0.3% in the fourth. The quarter that followed the attacks was the better of the two, while unemployment rose further, to 5.7% in December.

For share prices the recovery of October ran on until 4 January 2002, when the index closed at 1,172.51, which was 7.3% above its level of 10 September. Then the old fall resumed. In July 2002 the index dropped below its low of 21 September 2001, and on 9 October 2002 it closed at 776.76. That was 49.1% below the record and 28.9% below the close of the day before the attacks.

On a chart of those three years September 2001 is a notch in one long decline. The attacks cost the index 11.6% for a few weeks, and the unwinding of the share prices of the late 1990s cost it about half.

## Then and Now: Madrid Took 20 Sessions and London Two

Two later attacks on European capitals give the same test with the exchange open. On 11 March 2004 bombs exploded on commuter trains in Madrid, and on 7 July 2005 on the London Underground and a bus. The share index of each country over the 40 trading days that followed, next to New York in 2001:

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

**The IBEX 35 fell 2.2% on the day of the Madrid bombings and was 7.2% lower three sessions later, and it closed above its level of 10 March again on 7 April 2004, the 20th session.** The FTSE 100 lost 1.4% on 7 July 2005 and closed above its level of the day before at the next session, the second.

Each time the fall was smaller, and the way back took about as long in Madrid and far less in London. My reading is that investors had learned from 2001 what such an attack does to company profits, which outside a few industries is little, and the three episodes can't prove that. Madrid shows that something else can ride along. The low came on Monday 15 March, the day after an election that changed the government, so part of that 7.2% belongs to politics.

What I would watch after a shock of this kind is therefore what it does to earnings and to credit. The spread between the industries that lose and those that gain shows on the first day where the damage is. Measures of financial stress and the central bank's lending show whether the payment system holds. The level of the index a month later mostly reflects the trend it was already on, which in 2001 pointed down and in 2005 pointed up. A caution belongs with that. Three attacks are a small sample, and in none of them was the damage to the economy itself large. After Pearl Harbor, where it was, the index needed ten months.

### Data and method

**Source:** daily closing levels of the S&P 500, the Dow Jones Industrial Average, the VIX, the FTSE 100, the DAX and the IBEX 35 and daily closing prices of six American companies, through FinancialModelingPrep; the [policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} and [exchange rates](https://data.bis.org/topics/XRU){:target="_blank"} of the Bank for International Settlements; the [Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/){:target="_blank"} of the Office of Financial Research; and the monthly unemployment rate and quarterly real GDP growth of the United States from the OECD. The dates and amounts of the central banks' actions come from the sources linked in the text.

**How the series is built:** the indices are price indices without dividends. The S&P 500 before 1957 is the daily series of its predecessor with 90 companies, which I used for 1941. The BIS records a policy rate on the day a change took effect. The Financial Stress Index starts in 2000 and has no value for 11 to 14 September 2001.

**What I did to it:** I set every index, share price and exchange rate to 100 at its close of 10 September 2001 and left the four closed days empty for the American series. I counted sessions from the first day of trading after each attack to the first close at or above the last close before it. The airline and defence figures are simple averages of two and three share prices. For Madrid and London I used the same count from the closes of 10 March 2004 and 6 July 2005.

**Limits:** closing prices miss what happened within the day, such as the low of the FTSE 100 on 7 July 2005. The six companies are those with a price record over the whole period, and the larger airlines of 2001 are missing because their old shares no longer exist, so the airline losses shown are on the mild side. The GDP figures are the revised ones. The comparison of three attacks says nothing about how often such a recovery holds.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Roger Ferguson, "[September 11, the Federal Reserve, and the Financial System](https://www.federalreserve.gov/boarddocs/speeches/2003/20030205/default.htm){:target="_blank"}" (speech at Vanderbilt University, 5 February 2003), by the Federal Reserve's vice chairman of that time. James McAndrews and Simon Potter, "[Liquidity Effects of the Events of September 11, 2001](https://www.newyorkfed.org/research/epr/02v08n2/0211mcan.html){:target="_blank"}" (Federal Reserve Bank of New York Economic Policy Review, volume 8, number 2, November 2002), on how payments between banks broke down and were restored. Harvey Pitt, "[The Condition of the U.S. Financial Markets Following the Recent Terrorist Attacks](https://www.sec.gov/news/testimony/092001tshlp.htm){:target="_blank"}" (testimony to the Senate Banking Committee, 20 September 2001).

{% include ft-charts-script.html %}
