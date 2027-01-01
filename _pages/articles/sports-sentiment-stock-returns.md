---
title: "Do Stock Markets Fall When the National Team Loses?"
seo_title: "Sports Sentiment and Stock Returns Tested: Football, 2005 to 2025"
date: 2038-09-14 15:00:00 +0200
last_modified_at: 2038-09-14
permalink: /articles/sports-sentiment-stock-returns
excerpt: "A 2007 study found that a country's stock market did 0.38% worse than expected on the day after its football team was knocked out of a big tournament. From 2005 to 2025 the fall was about a third as large, and without one Monday after the Brexit vote almost nothing was left."
description: "The football loss effect of Edmans, García and Norli tested on 122 knockout losses from 2005 to 2025: a third of the study's size, small enough to be chance."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, Tested on Data]
share: true
series: ideas
standfirst: "A well-known study found that a country's stock market fell after its national football team was knocked out of the World Cup. I tested it on the tournaments of the two decades after the study's data ended."
key_points:
  - "In the study, which covered 1973 to 2004, a national stock market did 0.38% worse than expected on the day after its team lost a knockout game, and wins made no difference."
  - "From 2005 to 2025, across 122 knockout losses of 27 national teams, the fall was 0.12%, about a third as large and small enough to be chance."
  - "Most of that came from one day: Ireland's defeat by France, followed by the second trading day after the Brexit vote. Without it the average fall was 0.05%."
cover:
  image: /assets/images/articles/sports-sentiment-stock-returns/cover.jpg
  alt: "A black-and-white photo of Dutch footballers walking off the pitch of Munich's Olympic Stadium after losing the 1974 World Cup final, with photographers on the grass and the television tower behind the stands."
  credit: "Dutch players leave the pitch after the 1974 World Cup final in Munich, Bert Verhoeff / Anefo, Nationaal Archief, CC0 (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Finale_wereldkampioenschap_voetbal_1974_in_Munchen,_West_Duitsland_tegen_Nederla,_Bestanddeelnr_927-3092.jpg"
  position: "60% 50%"
  creator: "Bert Verhoeff / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In 2007 three finance professors, Alex Edmans, Diego García and Øyvind Norli, reported in the Journal of Finance that a country's stock market fell when its national football team lost. In 39 countries from 1973 to 2004, a loss in the knockout stage of the World Cup or a continental cup was followed by a national index 0.38% lower than expected on the next trading day, and after a World Cup knockout loss one 0.49% lower.[^egn] Wins made no difference.

Did the markets keep reacting that way after the study? Much less than before. Across the World Cups, European Championships, Copa Américas and Asian Cups from 2005 to 2025, the day after a knockout loss the losing country's index did 0.12% worse than expected, about a third of the study's figure and small enough to be chance. The textbook view is that a price moves on news about a company's future profits, and a lost football match carries almost none, so it should not move an index. Psychologists find that a defeat puts fans in a worse mood, and nothing here says it doesn't, because this test only looks at national stock indices on the next day. I use international match results and the daily closing prices of the stock indices of 35 countries, to December 2025.

## The Study Found a Fall After Knockout Exits

The idea comes from psychology. Sports results change the mood of the fans, and a bad mood makes people judge their prospects more gloomily. If enough investors in a country follow their team, Edmans, García and Norli argued, a defeat should show up in the country's stock market the next day. A loss in a knockout game should hurt most, because it sends the team home at once, while after a win the attention already turns to the next round.

To measure it they used an abnormal return: the index's return on the first trading day after the match minus what the index's own previous day, the world's stock markets and the day of the week would lead you to expect. That takes out the days when all markets fell together. On that measure the losses came before lower returns in every type of game they looked at, and most after the World Cup games that decide who goes home. They also found the effect larger in small companies, which are mostly owned by investors in their own country.

## After 2004 the Fall Was a Third as Large

The years after the study are the fresh test, because nobody had looked at them when the idea was found. The four tournaments held 234 knockout games from 2005 to 2025, and 122 of the losing teams came from a country whose stock index I could follow. The losers' markets did slightly worse than expected the next day, but by far less than in the study:

{% capture code_after %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# each national team with its stock index; every index also counts in the world average
markets = {"United States": "^GSPC", "England": "^FTSE", "Germany": "^GDAXI", "France": "^FCHI", "Spain": "^IBEX",
           "Italy": "FTSEMIB.MI", "Netherlands": "^AEX", "Belgium": "^BFX", "Switzerland": "^SSMI", "Portugal": "PSI20.LS",
           "Austria": "^ATX", "Sweden": "^OMX", "Denmark": "^OMXC25", "Norway": "OSEBX.OL", "Finland": "^OMXH25",
           "Greece": "GD.AT", "Turkey": "XU100.IS", "Republic of Ireland": "^ISEQ", "Poland": "WIG20.WA", "Russia": "IMOEX.ME",
           "Brazil": "^BVSP", "Argentina": "^MERV", "Mexico": "^MXX", "Japan": "^N225", "South Korea": "^KS11",
           "Australia": "^AXJO", "China": "000001.SS", "Hong Kong": "^HSI", "Singapore": "^STI", "India": "^BSESN",
           "Malaysia": "^KLSE", "Indonesia": "^JKSE", "Israel": "TA35.TA", "New Zealand": "^NZ50", "Canada": "^GSPTSE"}
from_fmp = ["Poland", "Russia", "Argentina"]

returns = {}
for team, index in markets.items():
    # one index at a time, so no market's holidays are filled with another's trading days
    index_toolkit = Toolkit([index], api_key=API_KEY, start_date="1983-12-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep" if team in from_fmp else "YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    returns[team] = np.log(close).diff()
returns = pd.DataFrame(returns).loc["1984":"2025"]
returns = returns.mask(returns == 0)  # a repeated close is a holiday

# abnormal return: minus a fit on the index's previous day, the other markets' average and the day of the week
total, count = returns.sum(axis=1), returns.notna().sum(axis=1)
abnormal = {}
for team in markets:
    own = returns[team].dropna()
    world = ((total - returns[team].fillna(0)) / (count - returns[team].notna())).where(count > 1)
    fit = pd.DataFrame({"own lag": own.shift(1), "world lag": world.shift(1).reindex(own.index),
                        "world": world.reindex(own.index), "world lead": world.shift(-1).reindex(own.index)})
    for day in range(4):
        fit[f"day {day}"] = (own.index.dayofweek == day).astype(float)
    fit = sm.add_constant(fit).dropna()
    abnormal[team] = sm.OLS(own.loc[fit.index], fit).fit().resid

# World Cup, European Championship, Copa América and Asian Cup matches, with their stage and winner
economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

matches = economics.get_football_results(tournaments=["FIFA World Cup", "UEFA Euro", "Copa América", "AFC Asian Cup"])
matches = matches[matches["Winner"].notna() & (matches["Stage"] != "Third place")]

# each team's abnormal return on the first trading day after the match
rows = []
for _, match in matches.iterrows():
    for team in (match["Home Team"], match["Away Team"]):
        if team in abnormal:
            series = abnormal[team].dropna()
            after = series.index[series.index > match["Date"]]
            if len(after) and (after[0] - match["Date"]).days <= 5:
                rows.append({"stage": match["Stage"], "tournament": match["Tournament"], "day": after[0],
                             "result": "Win" if match["Winner"] == team else "Loss", "abnormal": series[after[0]]})
days = pd.DataFrame(rows)
days["game"] = np.where(days["stage"] == "Group", "Group games", np.where(days["tournament"] == "FIFA World Cup", "World Cup knockout", "Continental cup knockout"))
by_game = pd.concat([days[days["stage"] == "Knockout"].assign(game="Knockout games"), days]).pivot_table(index="game", columns="result", values="abnormal", aggfunc="mean")
```
{% endcapture %}
{% include ft-chart.html id="sps-after" src="/assets/data/article-charts.json" label="Average next-day abnormal return of the national stock index after a loss and after a win of the national football team, by type of game, 2005 to 2025 and in the study of 1973 to 2004" code=code_after mcp="Using the international football results of the FIFA World Cup, UEFA Euro, Copa America and AFC Asian Cup from 2005 to 2025 and the daily closing prices of each team's national stock index, such as the S&P 500 ^GSPC, FTSE 100 ^FTSE, DAX ^GDAXI, CAC 40 ^FCHI, IBEX 35 ^IBEX, Bovespa ^BVSP and Nikkei 225 ^N225, what was the average return of the losing and of the winning country's index on the first trading day after a knockout match, minus what the world's stock markets and the day of the week would lead you to expect?" %}

**From 2005 to 2025 a knockout loss came before a national index 0.12% lower than expected, against 0.38% in the study.**

The World Cup, where the study found the most, did no better: after a World Cup knockout loss the index was 0.08% lower than expected, against 0.49% in the study. The group games showed nothing, and wins again made no difference. The fall after knockout losses is small enough to be chance, With 122 losses the data also leaves little room for a fall as large as the study's: if the true fall had been 0.38%, an average as small as 0.12% would have been unlikely, although the study's own figure is an estimate with room for error too. There are three readings. The mood effect became smaller, the study's years gave it a lucky draw, or it sits in small companies that the indices here hardly hold.

## One Brexit Monday Carries Most of the Fall

An average of 122 days can rest on a few of them, and here one day stands far below all the others:

{% capture code_losses %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# each national team with its stock index; every index also counts in the world average
markets = {"United States": "^GSPC", "England": "^FTSE", "Germany": "^GDAXI", "France": "^FCHI", "Spain": "^IBEX",
           "Italy": "FTSEMIB.MI", "Netherlands": "^AEX", "Belgium": "^BFX", "Switzerland": "^SSMI", "Portugal": "PSI20.LS",
           "Austria": "^ATX", "Sweden": "^OMX", "Denmark": "^OMXC25", "Norway": "OSEBX.OL", "Finland": "^OMXH25",
           "Greece": "GD.AT", "Turkey": "XU100.IS", "Republic of Ireland": "^ISEQ", "Poland": "WIG20.WA", "Russia": "IMOEX.ME",
           "Brazil": "^BVSP", "Argentina": "^MERV", "Mexico": "^MXX", "Japan": "^N225", "South Korea": "^KS11",
           "Australia": "^AXJO", "China": "000001.SS", "Hong Kong": "^HSI", "Singapore": "^STI", "India": "^BSESN",
           "Malaysia": "^KLSE", "Indonesia": "^JKSE", "Israel": "TA35.TA", "New Zealand": "^NZ50", "Canada": "^GSPTSE"}
from_fmp = ["Poland", "Russia", "Argentina"]

returns = {}
for team, index in markets.items():
    # one index at a time, so no market's holidays are filled with another's trading days
    index_toolkit = Toolkit([index], api_key=API_KEY, start_date="1983-12-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep" if team in from_fmp else "YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    returns[team] = np.log(close).diff()
returns = pd.DataFrame(returns).loc["1984":"2025"]
returns = returns.mask(returns == 0)  # a repeated close is a holiday

# abnormal return: minus a fit on the index's previous day, the other markets' average and the day of the week
total, count = returns.sum(axis=1), returns.notna().sum(axis=1)
abnormal = {}
for team in markets:
    own = returns[team].dropna()
    world = ((total - returns[team].fillna(0)) / (count - returns[team].notna())).where(count > 1)
    fit = pd.DataFrame({"own lag": own.shift(1), "world lag": world.shift(1).reindex(own.index),
                        "world": world.reindex(own.index), "world lead": world.shift(-1).reindex(own.index)})
    for day in range(4):
        fit[f"day {day}"] = (own.index.dayofweek == day).astype(float)
    fit = sm.add_constant(fit).dropna()
    abnormal[team] = sm.OLS(own.loc[fit.index], fit).fit().resid

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

matches = economics.get_football_results(tournaments=["FIFA World Cup", "UEFA Euro", "Copa América", "AFC Asian Cup"])
knockout = matches[matches["Winner"].notna() & (matches["Stage"] == "Knockout")]

# the losing country's abnormal return on the first trading day after each knockout loss
rows = []
for _, match in knockout.iterrows():
    loser = match["Away Team"] if match["Winner"] == match["Home Team"] else match["Home Team"]
    if loser in abnormal:
        series = abnormal[loser].dropna()
        after = series.index[series.index > match["Date"]]
        if len(after) and (after[0] - match["Date"]).days <= 5:
            rows.append({"match": f"{loser} v {match['Winner']}, {match['Tournament']} {match['Date'].year}", "day": after[0], "abnormal": series[after[0]]})
losses = pd.DataFrame(rows).sort_values("abnormal")
summary = {"average": losses["abnormal"].mean(), "median": losses["abnormal"].median(),
           "average without Ireland 2016": losses.loc[~losses["match"].str.startswith("Republic of Ireland v France"), "abnormal"].mean()}
```
{% endcapture %}
{% include ft-chart.html id="sps-losses" src="/assets/data/article-charts.json" label="Next-day abnormal return of the losing country's stock index after each knockout loss of 2005 to 2025" code=code_losses mcp="Using the international football results of the FIFA World Cup, UEFA Euro, Copa America and AFC Asian Cup from 2005 to 2025 and the daily closing prices of each team's national stock index, such as the ISEQ ^ISEQ for Ireland, the Athens General GD.AT for Greece and the Bovespa ^BVSP for Brazil, which knockout losses were followed by the lowest return of the losing country's index on the next trading day, minus what the world's stock markets and the day of the week would lead you to expect, and what were the average and the median over all knockout losses?" %}

**Without the day after Ireland's loss to France at the European Championship of 2016, the average fall after a knockout loss shrinks from 0.12% to 0.05%.**

Ireland lost to France in Lyon on a Sunday in June 2016. The next morning was the second trading day after the United Kingdom had voted to leave the European Union, and the Irish index lost a further 9.9% that day.[^iex] That fall had nothing to do with football, but it counts as one of the 122 losses. On the other days there was no pattern: the index did worse than expected after 59 of the 122 losses, about half, and the median day after a loss was slightly better than expected.

## A Fall This Size Came Up by Chance One Time in Eight

Even without Ireland, a small fall could still hide in noisy daily returns, so I checked how easily chance gives an average like this. I swapped every day after a knockout loss for a random trading day of the same weekday between 2005 and 2025, the same day for all teams that lost before it, measured the average, and repeated that 5,000 times. I call each repeat a draw:

{% capture code_placebo %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

# each national team with its stock index; every index also counts in the world average
markets = {"United States": "^GSPC", "England": "^FTSE", "Germany": "^GDAXI", "France": "^FCHI", "Spain": "^IBEX",
           "Italy": "FTSEMIB.MI", "Netherlands": "^AEX", "Belgium": "^BFX", "Switzerland": "^SSMI", "Portugal": "PSI20.LS",
           "Austria": "^ATX", "Sweden": "^OMX", "Denmark": "^OMXC25", "Norway": "OSEBX.OL", "Finland": "^OMXH25",
           "Greece": "GD.AT", "Turkey": "XU100.IS", "Republic of Ireland": "^ISEQ", "Poland": "WIG20.WA", "Russia": "IMOEX.ME",
           "Brazil": "^BVSP", "Argentina": "^MERV", "Mexico": "^MXX", "Japan": "^N225", "South Korea": "^KS11",
           "Australia": "^AXJO", "China": "000001.SS", "Hong Kong": "^HSI", "Singapore": "^STI", "India": "^BSESN",
           "Malaysia": "^KLSE", "Indonesia": "^JKSE", "Israel": "TA35.TA", "New Zealand": "^NZ50", "Canada": "^GSPTSE"}
from_fmp = ["Poland", "Russia", "Argentina"]

returns = {}
for team, index in markets.items():
    # one index at a time, so no market's holidays are filled with another's trading days
    index_toolkit = Toolkit([index], api_key=API_KEY, start_date="1983-12-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep" if team in from_fmp else "YahooFinance", benchmark_ticker=None)
    close = index_toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    close.index = close.index.to_timestamp()
    returns[team] = np.log(close).diff()
returns = pd.DataFrame(returns).loc["1984":"2025"]
returns = returns.mask(returns == 0)  # a repeated close is a holiday

# abnormal return: minus a fit on the index's previous day, the other markets' average and the day of the week
total, count = returns.sum(axis=1), returns.notna().sum(axis=1)
abnormal = {}
for team in markets:
    own = returns[team].dropna()
    world = ((total - returns[team].fillna(0)) / (count - returns[team].notna())).where(count > 1)
    fit = pd.DataFrame({"own lag": own.shift(1), "world lag": world.shift(1).reindex(own.index),
                        "world": world.reindex(own.index), "world lead": world.shift(-1).reindex(own.index)})
    for day in range(4):
        fit[f"day {day}"] = (own.index.dayofweek == day).astype(float)
    fit = sm.add_constant(fit).dropna()
    abnormal[team] = sm.OLS(own.loc[fit.index], fit).fit().resid
abnormal = pd.DataFrame(abnormal)

economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

matches = economics.get_football_results(tournaments=["FIFA World Cup", "UEFA Euro", "Copa América", "AFC Asian Cup"])
knockout = matches[matches["Winner"].notna() & (matches["Stage"] == "Knockout")]

rows = []
for _, match in knockout.iterrows():
    loser = match["Away Team"] if match["Winner"] == match["Home Team"] else match["Home Team"]
    if loser in abnormal:
        series = abnormal[loser].dropna()
        after = series.index[series.index > match["Date"]]
        if len(after) and (after[0] - match["Date"]).days <= 5:
            rows.append({"team": loser, "day": after[0], "abnormal": series[after[0]]})
losses = pd.DataFrame(rows)

# swap each day after a loss for a random day of the same weekday, the same day for every team that lost before it
rng = np.random.default_rng(2007)
window = abnormal.loc["2005":"2025"]
draws = np.zeros(5000)
for day, group in losses.groupby("day"):
    pool = window[list(group["team"])].dropna()
    pool = pool[pool.index.dayofweek == day.dayofweek]
    draws += pool.values[rng.integers(len(pool), size=5000)].sum(axis=1)
draws = draws / len(losses)
share_as_low = (draws <= losses["abnormal"].mean()).mean()
```
{% endcapture %}
{% include ft-chart.html id="sps-placebo" src="/assets/data/article-charts.json" label="Average next-day abnormal return after the real knockout losses of 2005 to 2025 against 5,000 draws of random days" code=code_placebo mcp="Using the international football results of the FIFA World Cup, UEFA Euro, Copa America and AFC Asian Cup from 2005 to 2025 and the daily closing prices of each team's national stock index, such as the S&P 500 ^GSPC, FTSE 100 ^FTSE, DAX ^GDAXI and Bovespa ^BVSP, how often does the average return of the losing countries' indices on random trading days of the same weekday, minus what the world's stock markets and the day of the week would lead you to expect, come out as low as after the real knockout losses?" %}

**About one draw in eight gave an average as low as the real days after a knockout loss.**

That is too common to call the fall a real effect. It also shows why the test needs the abnormal return rather than the plain change in the index. On the plain change the indices fell 0.22% on the average day after a knockout loss, which looks like the study's effect, but they fell 0.10% on the day after a knockout win as well. Some tournaments, such as the European Championship of 2008 and the World Cup of 2022, were played while markets were falling, and on those days most indices fell together, whoever had won.

The indices are the other limit. The study used broad indices with dividends and found the largest effect in small companies, while the indices here hold mostly the largest companies of each country, which many foreign investors own. A mood effect among local investors in small companies would hardly show in them. The study itself warned that the events "do not occur with enough frequency to justify a portfolio fully dedicated to trading on them", and that "even traders who face low transaction costs would find it challenging to take advantage of the price drop".[^egn]

## What This Means for an Event Study

The football loss effect was found in a careful study, in 39 countries over 32 years. In the two decades after it, the national indices of the losing teams did only slightly worse than expected the day after a knockout loss, about a third of what the study found and small enough to be chance, and most of that came from one Monday after the Brexit vote. That is what the textbook would predict: a match result tells investors almost nothing about company profits, so it should not move an index of the largest companies in a predictable way. The test covers one trace of mood, the index of the largest companies on the next day, and after 2004 that trace was too small to measure.

For a professional, the test is a reminder of what an event study needs before its average means anything. Returns measured against the market on the same day keep a run of weak markets from looking like an effect, and teams that lose on the same day share one market move, so that day counts once. Next to that, I would always read the average alongside the median and once without its largest day, because one unrelated event, here a referendum, can carry a whole sample. The [weather effect](/articles/weather-stock-returns) and the [full moon effect](/articles/full-moon-effect) are two more mood patterns tested the same way.

[^egn]: [Alex Edmans, Diego García and Øyvind Norli, Sports Sentiment and Stock Returns, Journal of Finance, 2007](https://alexedmans.com/wp-content/uploads/2024/06/Soccer.pdf){:target="_blank"}
[^iex]: [Geoff Percival, Nearly €10bn wiped off Irish stocks after Brexit result, Irish Examiner, 28 June 2016](https://www.irishexaminer.com/business/arid-20407329.html){:target="_blank"}

### Data and method

**Source:** the results of every match of the FIFA World Cup, the UEFA European Championship, the Copa América and the AFC Asian Cup from 1984 to 2025, including penalty shoot-outs, from Mart Jürisoo's international football results dataset (CC0). The daily closing prices of 35 national stock indices from 1984 or their first year, via Yahoo Finance, and for Argentina, Poland and Russia via FinancialModelingPrep, to 31 December 2025. Every index also counts in the world average of the other markets; those of Israel, New Zealand, Norway and Singapore count only there, because their teams won or lost no match of these tournaments in the years the index covers.

**How the series is built:** the knockout stage is the last games of each tournament after the groups: from 2005, 16 at a World Cup, 7 or 15 at a European Championship, 8 at a Copa América and 8 or 15 at an Asian Cup, third-place play-offs included. A game decided on penalties counts as a win and a loss, and the third-place play-off, which sends nobody home, is then left out. Returns are daily log changes in each index's own currency, without dividends, apart from the DAX and the Bovespa, which reinvest them. A close that repeats the one before it is treated as a holiday and left out.

**What I did to it:** following the study's equation (1), I fitted each index's daily return on its own previous day, the average return of all other markets on the day before, the day itself and the day after, and dummies for Monday to Thursday, over 1984 to 2025, and used what was left over as the abnormal return. The study uses Datastream's world index in dollars instead of an average of the other markets, and adds dummies for the days after holidays. Each match is linked to the first trading day after its date, as in the study. Averages of knockout losses use standard errors clustered by trading day, and I call a result too large to be chance from a t-value of about 2; the t-values are in the charts' notes. The random draws use a fixed seed.

**Limits:** the indices hold mostly the largest companies and are price indices, where the study used broad total-return indices; I could not follow every country the study had. For 1984 to 2004 my data hold 55 knockout losses against the study's 138, too few to repeat its test in its own years. Teams without a stock index in the data, such as Uruguay, Colombia, Croatia and Morocco, count only as opponents.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the index prices ([historical data docs](/projects/financetoolkit/docs/toolkit)) and the football results. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Alex Edmans, Diego García and Øyvind Norli, [Sports Sentiment and Stock Returns](https://alexedmans.com/wp-content/uploads/2024/06/Soccer.pdf){:target="_blank"} (Journal of Finance, 2007), with the results for cricket, rugby and basketball and for small companies, and the [daylight saving time effect](/articles/daylight-saving-time-stocks), another mood pattern tested on this site.

{% include ft-charts-script.html %}
