---
title: "Are Analysts Too Optimistic? 26 Years of S&P 500 Earnings"
seo_title: "Analyst Forecast Bias Tested on S&P 500 Earnings Since 2000"
date: 2031-04-22 15:00:00 +0200
last_modified_at: 2028-04-13
permalink: /articles/analyst-forecast-optimism
excerpt: "About seven in ten S&P 500 earnings reports beat what analysts expected just before the report. A year ahead, the same analysts were too optimistic: their price targets promised about twice the return the shares delivered."
description: "Are analysts too optimistic? Tested on S&P 500 earnings reports from 2000 to 2025: forecasts a year ahead ran too high, the forecast just before the report too low."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Analysts are known for being too optimistic, yet most companies beat their forecasts. I looked at 26 years of S&P 500 earnings reports and four years of price targets to see how both can be true."
key_points:
  - "From 2000 to 2025, about seven in ten earnings reports of S&P 500 companies beat the analyst forecast made just before the report, and about a fifth missed it."
  - "Companies beat the forecast by a single cent almost three times as often as they missed it by a cent: the forecast was set where companies could clear it."
  - "A year ahead, analysts were too optimistic: their price targets promised about twice the return the shares delivered. In the crash of 2008 and 2009 about a third of reports missed even the last forecast."
cover:
  image: /assets/images/articles/analyst-forecast-optimism/cover.jpg
  alt: "Painting of a young woman in a white turban reading the palm of a young man in a plumed hat and a gold doublet, while she quietly slips the ring off his finger."
  credit: "Good Luck (The Fortune Teller), Caravaggio, about 1594, Musei Capitolini, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Caravaggio_(Michelangelo_Merisi)_-_Good_Luck_-_Google_Art_Project.jpg"
  position: "50% 30%"
  creator: "Caravaggio"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2000 to 2025, about seven in ten earnings reports of S&P 500 companies came in above what analysts expected just before the report. That is odd for a group of forecasters that is known for being too optimistic.

Are analysts too optimistic, then? A year ahead, they were: their price targets promised about twice the return the shares delivered. By the time the earnings came out, they had lowered their forecasts far enough that most companies beat them. This matters for anyone who reads a beat as good news, or who uses the analyst forecast as the expected outcome in a valuation, because the forecast means something different a year ahead than just before the report.

So the textbook claim holds: forecasts made far ahead are too high on average. What this test adds is how that changes as the report gets closer. I use more than 40,000 quarterly earnings reports of the companies that were in the S&P 500 at the time, including those that left the index later, and the analysts' price targets for the same companies.

## Most Reports Beat the Last Forecast

The idea has a name in the accounting research: the walk-down. Scott Richardson, Siew Hong Teoh and Peter Wysocki found in 2004 that "analysts first issue optimistic earnings forecasts and then 'walk down' their estimates to a level that firms can beat at the official earnings announcement".[^richardson] Both sides gain from this. The analyst keeps access to management, and the company gets to report a beat. Richardson and his co-authors found the walk-down strongest where companies or their insiders were about to sell shares after the report.

The consensus is the average forecast of earnings per share of the analysts who follow a company, and here it is the one taken just before the report. If the walk-down holds, the consensus should end below the result more often than above it, and that is what happened in every year since 2000:

{% capture code_beats %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings report with the analyst consensus just before it
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# reports of members (at the month-end before) from 2000 to 2025, with a consensus
reports = surprises[(surprises["Date"] >= "2000-01-01") & surprises["EPS"].notna() & surprises["Estimated EPS"].notna()]
reports = reports[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(reports["Ticker"], reports["Date"])]]

# both numbers rounded to the cent, as they are reported and quoted
reports["Cents"] = np.round(reports["EPS"] * 100) - np.round(reports["Estimated EPS"] * 100)
year = reports["Date"].dt.year

beats = pd.DataFrame({
    "Beat": (reports["Cents"] > 0).groupby(year).mean(),
    "Matched": (reports["Cents"] == 0).groupby(year).mean(),
    "Missed": (reports["Cents"] < 0).groupby(year).mean(),
})
```
{% endcapture %}
{% include ft-chart.html id="afo-beats" src="/assets/data/article-charts.json" label="Share of S&P 500 earnings reports that beat, matched or missed the analyst consensus, by year, 2000 to 2025" code=code_beats mcp="For every quarterly earnings report of the S&P 500 members from 2000 to 2025 (the members at each month-end, including companies that left the index later), compare reported earnings per share with the analyst consensus, both rounded to the cent, and give per year the share of reports that beat, matched and missed it." %}

**Over the 26 years, about seven in ten reports beat the consensus and only about a fifth missed it.** The beats also became more common over time.

Apart from the sharp downturns, the share of misses hardly moved. What changed is the share of reports that landed exactly on the consensus: in 2000 almost a quarter did, and by 2025 fewer than one in twenty. They turned into beats. My reading is that companies got better at guiding the consensus to a number just below what they expected to report, although the data shows the shift and not who made it.

## Beaten by a Penny

A forecast that is simply a little too low would leave about as many small misses as small beats. A forecast set to be beaten leaves very few small misses. François Degeorge, Jayendu Patel and Richard Zeckhauser found that companies manage their earnings to clear three marks: "report positive profits, sustain recent performance, and meet analysts' expectations".[^degeorge]

The gap between reported and forecast earnings, in cents per share, shows how rarely companies fell just short of that third mark:

{% capture code_cents %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings report with the analyst consensus just before it
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# reports of members (at the month-end before) from 2000 to 2025, with a consensus
reports = surprises[(surprises["Date"] >= "2000-01-01") & surprises["EPS"].notna() & surprises["Estimated EPS"].notna()]
reports = reports[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(reports["Ticker"], reports["Date"])]]

# reported minus consensus earnings per share in cents, from 10 cents below to 10 cents above
cents = np.round(reports["EPS"] * 100) - np.round(reports["Estimated EPS"] * 100)
share = cents.value_counts(normalize=True).reindex(range(-10, 11)).fillna(0)
```
{% endcapture %}
{% include ft-chart.html id="afo-cents" src="/assets/data/article-charts.json" label="Share of S&P 500 earnings reports by surprise in cents per share, 2000 to 2025" code=code_cents mcp="For the quarterly earnings reports of the S&P 500 members from 2000 to 2025, give the share of reports by reported minus consensus earnings per share in whole cents, from 10 cents below to 10 cents above the consensus." %}

**A beat by one cent was almost three times as common as a miss by one cent.** One in ten reports beat the forecast by exactly a cent.

That fits the walk-down, as the last forecast tends to sit a few cents under the result. For a reader of earnings news, it means a small beat is the normal outcome and says little about the quarter. A miss, even by a cent, is the rarer event and tells you more. How share prices react is the subject of [the article on the post-earnings drift](/articles/post-earnings-announcement-drift).

## A Year Out, the Targets Were Too High

The walk-down starts from a forecast that is too high. The data has no record of where the earnings consensus stood a year before each report, so I test that starting point with the other forecast analysts publish a year ahead: the price target, the price they expect the share to reach in twelve months.

Mark Bradshaw, Lawrence Brown and Kelly Huang followed US price targets from 2000 to 2009 and found that "only 38 % of target prices are met" at the end of the year.[^bradshaw] The targets for S&P 500 companies run from 2021 to 2024, which takes in the bear market of 2022 and the recovery after it. In most months they promised more than the shares then delivered:

{% capture code_targets %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end from 2021
months = pd.period_range("2020-12", "2024-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="2021-01-01", end_date="2025-12-31")

# every price target with the rise it implied when it was published
targets = toolkit.get_price_target_history().reset_index()
targets.columns = ["Ticker", "Date", "Analyst Company"] + list(targets.columns[3:])
targets["Date"] = pd.to_datetime(targets["Date"].astype(str))
targets = targets[targets["Date"] <= "2024-12-31"]
targets = targets[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(targets["Ticker"], targets["Date"])]]

# the dividend-adjusted return from the close before publication to one year later
prices = toolkit.get_historical_data(period="daily")["Adj Close"]
if hasattr(prices.index, "to_timestamp"):
    prices.index = prices.index.to_timestamp()
targets = targets[targets["Ticker"].isin(prices.columns)]
start = prices.index.searchsorted(targets["Date"])
end = prices.index.searchsorted(targets["Date"] + pd.DateOffset(years=1))
keep = (start >= 1) & (end < len(prices))
targets, start, end = targets[keep].copy(), start[keep], end[keep]
column = np.array([prices.columns.get_loc(t) for t in targets["Ticker"]])
targets["Return"] = prices.to_numpy()[end, column] / prices.to_numpy()[start - 1, column] - 1
targets = targets[targets["Return"].notna() & (targets["Implied Upside"].abs() < 3)]

month = targets["Date"].dt.to_period("M")
monthly = targets.groupby(month)[["Implied Upside", "Return"]].mean()
reached = (targets["Return"] >= targets["Implied Upside"]).mean()
```
{% endcapture %}
{% include ft-chart.html id="afo-targets" src="/assets/data/article-charts.json" label="Rise implied by analyst price targets and the return of the shares in the year after, S&P 500 members, April 2021 to December 2024" code=code_targets mcp="For the price targets that analysts published for the S&P 500 members from April 2021 to December 2024, give per month the average rise the target implied over the share price when it was published, and the average return of those shares in the year after." %}

**On average a target promised a rise of about 17%, and the shares returned about half of that in the year after.** Fewer than four in ten targets were reached, the same share Bradshaw and his co-authors found for 2000 to 2009.

The targets moved far less than the returns did. Targets set in 2021 were followed by a small loss, and only those set in 2023, before shares rallied, were beaten on average. It looks as if analysts started from a rise well above zero, whatever the market did next. These were good years for shares overall, so in a period with more bad years the gap would likely have been wider.

## Where It Misleads: In a Downturn the Last Forecast Was Too High

The walk-down needs time and a company that knows its own numbers. When the economy turns fast, both are missing, and after the investment bank Lehman Brothers collapsed in September 2008 many more companies missed even the last forecast:

{% capture code_misses %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1999-12", "2025-11", freq="M")
members = {month: set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

toolkit = Toolkit(tickers, api_key=API_KEY, start_date="1998-01-01", end_date="2025-12-31")

# every earnings report with the analyst consensus just before it
surprises = toolkit.get_earnings_surprise().reset_index()
surprises.columns = ["Ticker", "Date"] + list(surprises.columns[2:])
surprises["Date"] = pd.to_datetime(surprises["Date"].astype(str))
surprises = surprises.drop_duplicates(["Ticker", "Date"])

# reports of members (at the month-end before) from 2000 to 2025, with a consensus
reports = surprises[(surprises["Date"] >= "2000-01-01") & surprises["EPS"].notna() & surprises["Estimated EPS"].notna()]
reports = reports[[t in members.get(d.to_period("M") - 1, ()) for t, d in zip(reports["Ticker"], reports["Date"])]]

# the share of reports below the consensus, both rounded to the cent, by quarter
cents = np.round(reports["EPS"] * 100) - np.round(reports["Estimated EPS"] * 100)
quarter = reports["Date"].dt.to_period("Q")
missed = (cents < 0).groupby(quarter).mean()

# the consensus minus reported earnings over the share price (Analyst Optimism), the top and bottom 1% capped
low, high = reports["Analyst Optimism"].quantile([0.01, 0.99])
optimism = reports["Analyst Optimism"].clip(low, high).groupby(quarter).mean()
```
{% endcapture %}
{% include ft-chart.html id="afo-misses" src="/assets/data/article-charts.json" label="Share of S&P 500 earnings reports that missed the analyst consensus, by quarter, 2000 to 2025" code=code_misses mcp="For the quarterly earnings reports of the S&P 500 members from 2000 to 2025, give per quarter the share of reports whose earnings per share came in below the analyst consensus, both rounded to the cent, and the average analyst optimism (consensus minus reported earnings over the share price)." %}

**At the end of 2008 and the start of 2009, about a third of reports missed the consensus, against a fifth in an ordinary quarter.** A second, shorter jump came in the spring of 2020, when the pandemic closed much of the economy.

So in normal quarters companies can beat the consensus, but when earnings fall fast it is too high. A valuation that takes it at face value gets a small, steady cushion in good years and loses it exactly when earnings fall.

Next to that, two limits of the data matter. The earnings here are the ones analysts forecast, which usually leave out costs the company calls one-off, so a company can beat that number and still report a loss. And the early years hold fewer companies, mostly the ones analysts followed longest. Splitting the period in half gives the same picture: most reports beat the forecast in both halves, more often in the second, and about a fifth missed it in each.

## What This Means for an Earnings Forecast

Whether analysts are too optimistic depends on when you read their forecast. A year ahead, their price targets promised about twice the return the shares delivered. Just before the report, their earnings forecast was low enough that about seven in ten reports beat it. Both hold for the same analysts and the same companies.

For a professional, a beat is the base case. A company that only matches the consensus has in effect disappointed, and a one-cent beat carries little news. The forecast to scale back is the one made a year ahead. And in a downturn the cushion at the report disappears as well, so a stress test should start from a lower number than the consensus.

The number to watch is the share of misses. It stayed near a fifth in ordinary quarters and rose to about a third in the crash of 2008 and 2009. A reading a little above a quarter says little, since that also happened outside recessions, for example in early 2023. A rise towards 30%, as in late 2008 and the spring of 2020, would be a sign that earnings are falling faster than analysts can walk their forecasts down.

[^richardson]: [Richardson, Teoh and Wysocki (2004), The Walk-down to Beatable Analyst Forecasts: The Role of Equity Issuance and Insider Trading Incentives, Contemporary Accounting Research 21(4)](https://doi.org/10.1506/KHNW-PJYL-ADUB-0RP6){:target="_blank"}
[^degeorge]: [Degeorge, Patel and Zeckhauser (1999), Earnings Management to Exceed Thresholds, Journal of Business 72(1)](https://doi.org/10.1086/209601){:target="_blank"}
[^bradshaw]: [Bradshaw, Brown and Huang (2013), Do Sell-Side Analysts Exhibit Differential Target Price Forecasting Ability?, Review of Accounting Studies 18(4)](https://doi.org/10.1007/s11142-012-9216-5){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from 1999 to 2025 come from the dated index changes published by FinancialModelingPrep. For each member, its quarterly earnings reports with the reported earnings per share and the analyst consensus just before the report, its analyst price targets from April 2021, and its daily prices adjusted for splits and dividends come from the same publisher. Data to 31 December 2025.

**How the series is built.** A report counts when the company was a member at the month-end before it and the data holds both a reported number and a consensus: 40,917 reports of 691 companies from 2000 to 2025. A price target counts when it was published for a member from April 2021, where the data starts, to December 2024, so that a full year of prices follows: 18,927 targets of 535 companies.

**What I did to it.** I rounded the reported earnings and the consensus to the cent before calling a report a beat, a match or a miss, because the consensus often carries more decimals than any company reports. The text gives the averages over all targets, as Bradshaw and his co-authors do, and the chart averages them per month. The return a year later is the dividend-adjusted price one year after publication over the close the day before. It includes dividends, which the target leaves out, so it flatters the shares a little. I dropped seven targets more than four times the share price as data errors. The optimism measure in the last chart's notes is the consensus minus reported earnings over the share price, as in Frankel and Lee (1998), with the top and bottom 1% capped.

**Limits.** The data has the consensus only at the time of the report, not the forecasts for the same quarter a year or six months before, so the walk-down itself is seen at its end and through price targets, not followed forecast by forecast. Price targets start in 2021, which leaves four years and one bear market. The early years of the earnings data hold fewer members than the later ones. The earnings are the adjusted earnings analysts forecast. The test covers large US companies only.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the earnings surprises, the price targets, the index members and the prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Richardson, S., Teoh, S. H., and Wysocki, P. D. (2004). [The Walk-down to Beatable Analyst Forecasts: The Role of Equity Issuance and Insider Trading Incentives](https://doi.org/10.1506/KHNW-PJYL-ADUB-0RP6){:target="_blank"}. Contemporary Accounting Research, 21(4), 885-924.
- Degeorge, F., Patel, J., and Zeckhauser, R. (1999). [Earnings Management to Exceed Thresholds](https://doi.org/10.1086/209601){:target="_blank"}. Journal of Business, 72(1), 1-33.
- Bradshaw, M. T., Brown, L. D., and Huang, K. (2013). [Do Sell-Side Analysts Exhibit Differential Target Price Forecasting Ability?](https://doi.org/10.1007/s11142-012-9216-5){:target="_blank"} Review of Accounting Studies, 18(4), 930-955.

{% include ft-charts-script.html %}
