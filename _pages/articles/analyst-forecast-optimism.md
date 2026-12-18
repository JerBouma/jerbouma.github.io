---
title: "Are Analysts Too Optimistic? 26 Years of S&P 500 Earnings"
seo_title: "Analyst Forecast Bias Tested on S&P 500 Earnings Since 2000"
date: 2028-04-13 15:00:00 +0200
last_modified_at: 2028-04-13
permalink: /articles/analyst-forecast-optimism
excerpt: "From 2000 to 2025, about 70% of S&P 500 earnings reports beat the analyst consensus of the day before. Price targets a year out pointed the other way: they implied a 17% rise, and only 38% were reached."
description: "Analyst forecast bias tested on 40,900 S&P 500 earnings reports from 2000 to 2025: forecasts a year out ran too high, the consensus at the report too low."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Analysts are known for being too optimistic about the companies they follow. Yet most companies beat their forecasts. I looked at 26 years of S&P 500 earnings reports and four years of price targets to see how both can be true."
key_points:
  - "From 2000 to 2025, about 70% of the earnings reports of S&P 500 companies beat the analyst consensus just before the report. That rose from about 59% in 2000 to 77% in 2025, while the share of misses stayed near a fifth."
  - "A beat by one cent was almost three times as common as a miss by one cent, the mark of a forecast set where companies can clear it."
  - "A year out, analysts were too high: price targets published from 2021 to 2024 implied a 17% rise on average, the shares returned about 11%, and only 38% of targets were reached. In the downturn of 2008 and 2009 even the last consensus was too high, with about a third of reports missing it."
cover:
  image: /assets/images/articles/analyst-forecast-optimism/cover.jpg
  alt: "Painting of a young woman in a white turban reading the palm of a young man in a plumed hat and a gold doublet, while she quietly slips the ring off his finger."
  credit: "Good Luck (The Fortune Teller), Caravaggio, about 1594, Musei Capitolini, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Caravaggio_(Michelangelo_Merisi)_-_Good_Luck_-_Google_Art_Project.jpg"
  position: "50% 30%"
  creator: "Caravaggio"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

From 2000 to 2025, about seven in ten earnings reports of S&P 500 companies came in above what analysts expected the day before. In 2025 it was 77%. For a group that is known for being too optimistic, that is a strange record.

Are analysts too optimistic? A year ahead, they were. Price targets published from 2021 to 2024 implied an average rise of 17% for the shares, and the shares returned about 11%. By the time the earnings came out, the consensus was low enough that most companies beat it. This matters for anyone who reads a beat as good news, or who uses the consensus as the expected outcome in a valuation, because the number means something different a year out than it does the day before the report.

The textbook claim holds: analysts' forecasts are too high on average when they are made far ahead. What this test adds is how that changes as the report gets closer. I use 40,900 quarterly earnings reports of the companies that were in the S&P 500 at the time, including those that left the index later, and 18,900 price targets for the same companies.

## Forecasts Start High and Are Walked Down

The idea has a name in the accounting research: the walk-down. Scott Richardson, Siew Hong Teoh and Peter Wysocki found in 2004 that "analysts first issue optimistic earnings forecasts and then 'walk down' their estimates to a level that firms can beat at the official earnings announcement".[^richardson] Both sides gain from it. The analyst keeps access to management, and the company gets to report a beat. Richardson and his co-authors found the walk-down strongest where companies or their insiders were about to sell shares after the report.

The consensus here is the average forecast of earnings per share of the analysts who follow a company, taken just before the report. If the walk-down holds, it should end below the result more often than above it, and that is what happened in every year since 2000:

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

**Over the 26 years, about 70% of reports beat the consensus, 10% matched it and 20% missed it.** The share of beats grew from about 59% in 2000 to 77% in 2025.

The misses hardly moved. They stayed close to a fifth of reports in good years and bad, apart from the sharp downturns. What changed is the matches: almost a quarter of reports landed exactly on the consensus in 2000, and only about 4% in 2025. Those reports turned into beats. My reading is that companies got better at guiding the consensus to a number just below what they expected to report. The data shows the shift, not who made it.

## Beaten by a Penny

A forecast that is simply too low would leave a smooth spread of surprises around a point a little above zero. A forecast set to be beaten leaves a gap right at zero. François Degeorge, Jayendu Patel and Richard Zeckhauser found that companies manage their earnings to clear three marks: "report positive profits, sustain recent performance, and meet analysts' expectations".[^degeorge]

Counting the surprise in cents per share shows the gap at the third mark:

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

**A beat by one cent was almost three times as common as a miss by one cent: about 10% of all reports against 4%.** Beats of one to five cents together made up about a third of all reports. Misses of the same size made up a tenth.

That shape fits the walk-down: the last forecast tends to sit a few cents under the result. For a reader of earnings news, it means a small beat is the normal outcome and says little about the quarter. A miss, even by a cent, is the rarer event and tells you more. The reaction itself is the subject of [the article on the post-earnings drift](/articles/post-earnings-announcement-drift).

## A Year Out, the Targets Were Too High

The walk-down starts from a forecast that is too high. The data has no record of where the earnings consensus stood a year before each report, so I test the start with the other forecast analysts publish a year ahead: the price target, the price they expect the share to reach in twelve months.

Mark Bradshaw, Lawrence Brown and Kelly Huang followed US price targets from 2000 to 2009 and found that "only 38 % of target prices are met" at the end of the year.[^bradshaw] The targets for S&P 500 companies from 2021 to 2024 sat well above the return that followed in most months:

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

**On average the targets implied a rise of about 17%, the shares returned about 11%, and about 38% of the targets were reached a year later.** That is the same share Bradshaw and his co-authors found ten years earlier, in a different market.

The targets hardly moved with the market. They implied a rise of 14% to 21% in each year, while the return a year later swung from a loss of about 4% for targets set in 2021, before the bear market of 2022, to a gain of about 24% for those set in 2023. In 2023 the shares beat the targets. In most other months the targets were too high. It looks as if a target of roughly 15% above the price was the starting point, whatever the market did next.

The four years were good for shares overall. A period with a long bear market would most likely have shown a wider gap, as the 2000s did in Bradshaw's sample.

## Where It Misleads: In a Downturn the Last Forecast Was Too High

The walk-down needs time and a company that knows its own numbers. When the economy turns fast, neither holds. In the quarters after Lehman Brothers collapsed in September 2008, about a third of the reports missed even the consensus of the day before:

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

**In the last quarter of 2008 and the first of 2009, about 35% of reports missed, against a fifth in an ordinary quarter.** Measured against the share price, the average consensus was too high in only three quarters of the 26 years: those two and the end of 2000, when the dot-com bubble had burst. A second, shorter jump came in the spring of 2020, when the pandemic closed much of the economy.

So the consensus is a beatable number in normal times and an optimistic one when it matters most. A risk model or a valuation that takes the consensus at face value gets a small, steady cushion in good years and loses it in the quarters where earnings fall.

Next to that, two limits of the data matter. The earnings in this test are the ones analysts forecast: usually adjusted for items the company calls one-off, and often above the earnings under accounting rules. A company can beat on that number and still report a loss. And the early years are thin. The data holds a consensus for about 270 members in 2000 and almost all 500 by 2020, so the years before 2010 lean on the companies analysts followed longest.

The sensitivity check splits the 26 years in half. From 2000 to 2012, about 64% of reports beat the consensus, and from 2013 to 2025 about 73%. The misses stayed at about 20% in both halves. The rise in beats doesn't depend on a few unusual years, and the share of misses didn't change at all.

## What This Means for an Earnings Forecast

Which forecast is too optimistic depends on when it is read. A year ahead, the price targets for S&P 500 companies implied about 17% and only 38% were reached. The day before the report, the earnings consensus was so low that about 70% of companies beat it. Both hold for the same analysts and the same companies, only at a different distance from the report.

For a professional, that changes how to read each of them. A beat is the base case: with seven in ten reports above the consensus, a company that only matches it has disappointed, and a one-cent beat carries little news. The consensus a year out is the number to haircut. Price targets ran about 5 points above the return that followed in the years from 2021 to 2024, a strong period for shares, and Bradshaw and his co-authors found a larger gap in the 2000s. And in a downturn the cushion disappears: in 2008 and 2009 even the last forecast was too high for a third of companies. A stress test that starts from the consensus should start from a lower number than the consensus.

The series to watch is the share of misses. In the 26 years it stayed near a fifth in ordinary quarters and rose to about a third in a recession. A clear rise above a quarter of reports would be a sign that earnings are falling faster than analysts can walk their forecasts down.

[^richardson]: [Richardson, Teoh and Wysocki (2004), The Walk-down to Beatable Analyst Forecasts: The Role of Equity Issuance and Insider Trading Incentives, Contemporary Accounting Research 21(4)](https://doi.org/10.1506/KHNW-PJYL-ADUB-0RP6){:target="_blank"}
[^degeorge]: [Degeorge, Patel and Zeckhauser (1999), Earnings Management to Exceed Thresholds, Journal of Business 72(1)](https://doi.org/10.1086/209601){:target="_blank"}
[^bradshaw]: [Bradshaw, Brown and Huang (2013), Do Sell-Side Analysts Exhibit Differential Target Price Forecasting Ability?, Review of Accounting Studies 18(4)](https://doi.org/10.1007/s11142-012-9216-5){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from 1999 to 2025 come from the dated index changes published by FinancialModelingPrep. For each member, its quarterly earnings reports with the reported earnings per share and the analyst consensus just before the report, its analyst price targets from April 2021, and its daily prices adjusted for splits and dividends come from the same publisher. Data to 31 December 2025.

**How the series is built.** A report counts when the company was a member at the month-end before it and the data holds both a reported number and a consensus: 40,917 reports of 691 companies from 2000 to 2025. A price target counts when it was published for a member from April 2021, where the data starts, to December 2024, so that a full year of prices follows: 18,927 targets of 535 companies.

**What I did to it.** I rounded the reported earnings and the consensus to the cent before calling a report a beat, a match or a miss, because the consensus often carries more decimals than any company reports. I averaged the price targets per month and then over the months. The return a year later is the dividend-adjusted price one year after publication over the close the day before; it includes dividends, which the target leaves out, so it flatters the shares a little. I dropped seven targets more than four times the share price as data errors. The optimism measure in the last chart's notes is the consensus minus reported earnings over the share price, as in Frankel and Lee (1998), with the top and bottom 1% capped.

**Limits.** The data has the consensus only at the time of the report, not the forecasts for the same quarter a year or six months before, so the walk-down itself is seen at its end and through price targets, not followed forecast by forecast. Price targets start in 2021, which leaves four years and one bear market. The early years of the earnings data hold fewer members than the later ones. The earnings are the adjusted earnings analysts forecast. The test covers large US companies only.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the earnings surprises, the price targets, the index members and the prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Richardson, S., Teoh, S. H., and Wysocki, P. D. (2004). [The Walk-down to Beatable Analyst Forecasts: The Role of Equity Issuance and Insider Trading Incentives](https://doi.org/10.1506/KHNW-PJYL-ADUB-0RP6){:target="_blank"}. Contemporary Accounting Research, 21(4), 885-924.
- Matsumoto, D. A. (2002). [Management's Incentives to Avoid Negative Earnings Surprises](https://doi.org/10.2308/accr.2002.77.3.483){:target="_blank"}. The Accounting Review, 77(3), 483-514.
- Bradshaw, M. T., Brown, L. D., and Huang, K. (2013). [Do Sell-Side Analysts Exhibit Differential Target Price Forecasting Ability?](https://doi.org/10.1007/s11142-012-9216-5){:target="_blank"} Review of Accounting Studies, 18(4), 930-955.

{% include ft-charts-script.html %}
