---
title: "Does the Piotroski F-Score Work on Large Companies?"
seo_title: "Piotroski F-Score Tested on S&P 500 Value Stocks Since 1990"
date: 2031-08-26 15:00:00 +0200
last_modified_at: 2028-05-25
permalink: /articles/piotroski-f-score-test
excerpt: "Among the cheapest S&P 500 companies, almost 9 in 10 with a high Piotroski F-Score made a profit the next year, against about half of those with a low score. Their shares did no better."
description: "The Piotroski F-Score tested on cheap S&P 500 companies from 1990 to 2025: it sorted next year's profits well, but high scores earned no more than low ones."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Joseph Piotroski's nine-point score from 2000 is one of the best-known value screens. I tested whether it separated the winners from the losers among the cheapest large US companies."
key_points:
  - "Among the cheapest fifth of S&P 500 companies from 1990 to 2025, almost 9 in 10 with a high F-Score made a profit the next year, against about half of those with a low score."
  - "The shares did not follow: cheap companies with a high score earned about 2% a year less than the average member and those with a low score about the same, a gap that could simply be chance."
  - "Piotroski found his result mainly in small and medium companies. Among the largest third in his own data, high scores beat low ones by about 15 percentage points a year on average, but the typical (median) high score was only 2 points ahead of the typical low one. He called that difference weak."
cover:
  image: /assets/images/articles/piotroski-f-score-test/cover.jpg
  alt: "A painting of two women sifting grain in a farmhouse, one kneeling with a large sieve in her hands while the other sits beside a pile of sacks and a boy looks into a wooden box."
  credit: "The Wheat Sifters, Gustave Courbet, 1854, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Gustave_Courbet_014.jpg"
  position: "50% 45%"
  creator: "Gustave Courbet"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 2009, a few weeks after the stock market hit its low in the financial crisis, the cheap S&P 500 companies with the weakest accounts were the ones to own. Over the next year their shares returned over 50 percentage points more than the average member of the index.

That was an extreme year. The Piotroski F-Score is a well-known way to sort cheap shares into strong and weak companies by their annual accounts, and over the whole period the weak ones also came out slightly ahead. Among large US companies it did pick out the stronger accounts, as the cheap companies with a high score were far more likely to make a profit the next year. Their shares did no better. From 1990 to 2025 the cheap companies with a high score earned about 2% a year less than the average member, while those with a low score earned about as much as that average. A gap of that size could simply be chance.

Piotroski himself found that buying the high scores and selling the low ones earned 23% a year in US value stocks, meaning cheap shares, from 1976 to 1996, mainly in small and medium companies that few analysts follow. That makes the S&P 500 the hardest place to find such a result, and this test says nothing about small companies. I used the members of the S&P 500 from 1990 onwards, including the companies that later left the index, and left out banks, insurers and real estate companies.

## Large Companies Rarely Score Low

Joseph Piotroski, an accounting professor, built the score from nine plain signals in the annual accounts.[^piotroski] A company earns a point for each one it passes, such as making a profit, having less long-term debt than a year earlier or issuing no new shares, so the score runs from 0 to 9. He used it only on value stocks, the fifth of companies whose shares are cheapest compared with the book value, which is what the company is worth according to its own accounts. Such companies are often cheap because something is going wrong.

Among large companies the score bunches in the middle, and very low scores hardly exist:

{% capture code_scores %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Piotroski F-Score with its nine criteria, the price-to-book ratio, the sector and the daily returns
criteria, ratios, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_piotroski_score())
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
criteria = pd.concat(criteria)
criteria = criteria[~criteria.index.duplicated()]
criteria.columns = [int(str(year)) for year in criteria.columns]
score = criteria.xs("Piotroski Score", level=1)
profitable = criteria.xs("Return on Assets Criteria", level=1)
improving = criteria.xs("Change in Return on Assets Criteria", level=1)
ratios = pd.concat(ratios)
ratios = ratios[~ratios.index.duplicated()]
ratios.columns = [int(str(year)) for year in ratios.columns]
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2024):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
            continue
        if criteria.loc[ticker][year].isna().any() or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "F": score.at[ticker, year], "PB": ratios.at[ticker, year] if ticker in ratios.index else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market,
            "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
            "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=["Low", "Middle", "High"])

# the value fifth: the highest book-to-market ratio (one over price to book, positive book value) in each fiscal year
study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
value = study[study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)]
# the share of company-years with each score, all members and the value fifth
shares = pd.DataFrame({
    "All": study["F"].value_counts(normalize=True).reindex(range(10), fill_value=0),
    "Value": value["F"].value_counts(normalize=True).reindex(range(10), fill_value=0),
})
```
{% endcapture %}
{% include ft-chart.html id="pio-scores" src="/assets/data/article-charts.json" label="Share of S&P 500 non-financial company-years with each Piotroski F-Score, all members and the value fifth, fiscal years 1990 to 2023" code=code_scores mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the Piotroski score on the yearly accounts and the price-to-book ratio. Give the share of company-years with each score from 0 to 9, for all members and for the fifth with the lowest price to book in each year." %}

**Fewer than 1 in 200 of the cheap large companies scored 0 or 1, the range Piotroski called weak.** A company in the S&P 500 is rarely failing on every count at once. So I counted scores of 0 to 3 as low and kept his 8 or 9 as high, which still leaves only four or five companies in each group in an average year.

## The Score Did Pick the Stronger Accounts

Piotroski's idea had two steps. First, a company with good signals in its accounts is more likely to keep doing well. Second, investors are slow to notice, because cheap companies get little attention, so the share price catches up later. The first step held up well among large companies:

{% capture code_profit %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Piotroski F-Score with its nine criteria, the price-to-book ratio, the sector and the daily returns
criteria, ratios, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_piotroski_score())
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
criteria = pd.concat(criteria)
criteria = criteria[~criteria.index.duplicated()]
criteria.columns = [int(str(year)) for year in criteria.columns]
score = criteria.xs("Piotroski Score", level=1)
profitable = criteria.xs("Return on Assets Criteria", level=1)
improving = criteria.xs("Change in Return on Assets Criteria", level=1)
ratios = pd.concat(ratios)
ratios = ratios[~ratios.index.duplicated()]
ratios.columns = [int(str(year)) for year in ratios.columns]
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2024):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
            continue
        if criteria.loc[ticker][year].isna().any() or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "F": score.at[ticker, year], "PB": ratios.at[ticker, year] if ticker in ratios.index else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market,
            "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
            "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=["Low", "Middle", "High"])

# the value fifth: the highest book-to-market ratio (one over price to book, positive book value) in each fiscal year
study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
value = study[study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)]
# the share of companies with a profit and with a higher return on assets in the next fiscal year, by group
profit = pd.DataFrame({"All": study.groupby("Group", observed=True)["Profit next year"].mean(),
                       "Value": value.groupby("Group", observed=True)["Profit next year"].mean()})
better = pd.DataFrame({"All": study.groupby("Group", observed=True)["Better next year"].mean(),
                       "Value": value.groupby("Group", observed=True)["Better next year"].mean()})
```
{% endcapture %}
{% include ft-chart.html id="pio-profit" src="/assets/data/article-charts.json" label="Share of S&P 500 companies with a profit and with a higher return on assets in the year after the Piotroski F-Score, by group, fiscal years 1990 to 2023" code=code_profit mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the Piotroski score on the yearly accounts with its nine criteria. Group the companies into scores of 0 to 3, 4 to 7 and 8 or 9, and give per group the share that met the Return on Assets Criteria in the next year." %}

**Almost 9 in 10 cheap companies with a high score made a profit the following year, against about half of those with a low score.** As a check on how healthy a company's accounts are, the score works as described. The open question is whether the market already knew.

## The Shares Did Not Follow

To test the second step, I followed each company's shares for a year from 1 May after its fiscal year, when almost every annual report is out, and compared the return with dividends against the average member of the index over the same days. The cheap companies with low scores came out slightly ahead:

{% capture code_returns %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Piotroski F-Score with its nine criteria, the price-to-book ratio, the sector and the daily returns
criteria, ratios, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_piotroski_score())
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
criteria = pd.concat(criteria)
criteria = criteria[~criteria.index.duplicated()]
criteria.columns = [int(str(year)) for year in criteria.columns]
score = criteria.xs("Piotroski Score", level=1)
profitable = criteria.xs("Return on Assets Criteria", level=1)
improving = criteria.xs("Change in Return on Assets Criteria", level=1)
ratios = pd.concat(ratios)
ratios = ratios[~ratios.index.duplicated()]
ratios.columns = [int(str(year)) for year in ratios.columns]
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2024):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
            continue
        if criteria.loc[ticker][year].isna().any() or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "F": score.at[ticker, year], "PB": ratios.at[ticker, year] if ticker in ratios.index else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market,
            "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
            "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=["Low", "Middle", "High"])

# the value fifth: the highest book-to-market ratio (one over price to book, positive book value) in each fiscal year
study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
value = study[study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)]
# the return against the average member over the year from 1 May, by group, in the value fifth and for all members
# averaged per fiscal year first, over the years that have both a low and a high score
def per_year_means(frame):
    per_year = frame.groupby(["Year", "Group"], observed=True)["Excess"].mean().unstack()
    return per_year.dropna(subset=["Low", "High"]).mean()

excess = pd.DataFrame({"All": per_year_means(study), "Value": per_year_means(value)})
```
{% endcapture %}
{% include ft-chart.html id="pio-returns" src="/assets/data/article-charts.json" label="Return against the average S&P 500 member in the year after the Piotroski F-Score, by group, value fifth and all members, fiscal years 1990 to 2023" code=code_returns mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the Piotroski score and the price-to-book ratio on the yearly accounts. In the fifth with the lowest price to book each year, give the total return over the year from 1 May of the next year minus that of the equally weighted average member, averaged per fiscal year and then over the years, for scores of 0 to 3, 4 to 7 and 8 or 9." %}

**Cheap companies with a high score earned about 2% a year less than the average member, and those with a low score about the same as the average.** Piotroski found the opposite order, with a gap of 23 points a year. Here the difference runs the wrong way and is small enough to be chance. Across all members, cheap or not, high scores did not earn more either, and again the gap could be chance.

My reading is that by the time a large company's annual report is out, what it says is already in the share price. Many analysts follow each of these companies, and a cheap company with weak results is usually cheap because of those results. The data shows the returns, not the reason for them.

## No Better After the Paper Came Out

Many patterns in share prices weaken once they are published, because investors start trading on them. David McLean and Jeffrey Pontiff showed this for a long list of such patterns.[^mclean] Piotroski's paper came out in 2000, so the years before and after it are a natural check. The gap between high and low scores swung widely from year to year, on both sides of the paper:

{% capture code_years %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Piotroski F-Score with its nine criteria, the price-to-book ratio, the sector and the daily returns
criteria, ratios, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_piotroski_score())
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
criteria = pd.concat(criteria)
criteria = criteria[~criteria.index.duplicated()]
criteria.columns = [int(str(year)) for year in criteria.columns]
score = criteria.xs("Piotroski Score", level=1)
profitable = criteria.xs("Return on Assets Criteria", level=1)
improving = criteria.xs("Change in Return on Assets Criteria", level=1)
ratios = pd.concat(ratios)
ratios = ratios[~ratios.index.duplicated()]
ratios.columns = [int(str(year)) for year in ratios.columns]
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2024):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
            continue
        if criteria.loc[ticker][year].isna().any() or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "F": score.at[ticker, year], "PB": ratios.at[ticker, year] if ticker in ratios.index else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market,
            "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
            "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=["Low", "Middle", "High"])

# the value fifth: the highest book-to-market ratio (one over price to book, positive book value) in each fiscal year
study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
value = study[study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)]
# per fiscal year, the return against the average member of the high scores minus that of the low scores, in the value fifth
per_year = value.groupby(["Year", "Group"], observed=True)["Excess"].mean().unstack()
gap = (per_year["High"] - per_year["Low"]).dropna()
before, after = gap[gap.index < 2000].mean(), gap[gap.index >= 2000].mean()
```
{% endcapture %}
{% include ft-chart.html id="pio-years" src="/assets/data/article-charts.json" label="Return of S&P 500 value companies with a high Piotroski F-Score minus those with a low score, by fiscal year, 1990 to 2023" code=code_years mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the Piotroski score and the price-to-book ratio on the yearly accounts. In the fifth with the lowest price to book each year, give per fiscal year the average total return over the year from 1 May of the next year of the companies scoring 8 or 9 minus that of those scoring 0 to 3." %}

**In no stretch of years, before the paper or after it, did high scores pull clearly ahead.** In the 1990s the low scores were ahead, though that rests on only a handful of companies, and from 2000 the two groups earned about the same. Leaving out the year of the 2009 rebound or moving the cut-offs between the groups doesn't change that: in none of these versions do the high scores come out ahead.

## Where It Misleads: A Low Score Often Marks a Bad Year That Passes

The first trap is in how the score is built. Six of its nine signals compare this year with last year, so it says more about the direction a company is going in than about how strong it is. A large company with one bad year gets a low score, and bad years often pass. Among the cheap companies with a low score, about 6 in 10 saw their return on assets, the profit compared with everything the company owns, rise the next year.

The second trap is that the low scores' small lead came from a few big winners, while their losers fell further as well:

{% capture code_spread %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at every month-end, with the companies that left the index later
months = pd.period_range("1989-12", "2025-11", freq="M")
members = {str(month): set(discovery.get_index_constituents("S&P 500", date=str(month.end_time.date())).index) for month in months}
tickers = sorted(set().union(*members.values()))

# the Piotroski F-Score with its nine criteria, the price-to-book ratio, the sector and the daily returns
criteria, ratios, sectors, returns = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_piotroski_score())
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    sectors.append(toolkit.get_profile().loc["Sector"])
    returns.append(toolkit.get_historical_data(period="daily")["Return"])
criteria = pd.concat(criteria)
criteria = criteria[~criteria.index.duplicated()]
criteria.columns = [int(str(year)) for year in criteria.columns]
score = criteria.xs("Piotroski Score", level=1)
profitable = criteria.xs("Return on Assets Criteria", level=1)
improving = criteria.xs("Change in Return on Assets Criteria", level=1)
ratios = pd.concat(ratios)
ratios = ratios[~ratios.index.duplicated()]
ratios.columns = [int(str(year)) for year in ratios.columns]
sector = pd.concat(sectors)
returns = pd.concat(returns, axis=1)
returns = returns.loc[:, ~returns.columns.duplicated()]
returns.index = returns.index.to_timestamp()
returns = returns.loc["1989-12-01":"2025-12-31"]

# price errors: a jump of more than 25% after a stale week or undone within a week, data splices, illiquid months
big = returns.abs() > 0.25
stale = (returns == 0).astype(int).shift(1).rolling(5, min_periods=1).sum() >= 3
price = (1 + returns.fillna(0)).cumprod()
undone = (price.shift(-5) / price.shift(1) - 1).abs() < 0.1
returns = returns.mask((big & stale) | (big & undone) | (returns > 1.0) | (returns < -0.95))
splice = ((returns.abs() > 0.25).sum(axis=1) >= 5) & (returns.median(axis=1).abs() < 0.03)
returns.loc[splice] = returns.loc[splice].mask(returns.loc[splice].abs() > 0.25)
month = returns.index.to_period("M")
flat = (returns == 0).groupby(month).sum() / returns.notna().groupby(month).sum() > 0.3
returns = returns.where(~flat.loc[month].set_axis(returns.index))
returns = returns.drop(columns=["EP", "GR", "MCIC", "SOV", "KMG", "SNT"], errors="ignore")  # histories of a later company with the symbol
returns.loc["1997-02-19", "VZ"] = np.nan
returns.loc["1995-05-22", "AN"] = np.nan

# the average member each day: the members at the end of the month before, equally weighted
previous = returns.index.to_period("M") - 1
member = pd.DataFrame({m: returns.columns.isin(list(members.get(str(m), set()))) for m in previous.unique()}, index=returns.columns).T
average = returns.where(member.loc[previous].to_numpy()).mean(axis=1).fillna(0)

# every score from 1 May of the next year, for members outside financial companies and real estate
rows = []
for year in range(1990, 2024):
    i = returns.index.searchsorted(pd.Timestamp(f"{year + 1}-05-01"))
    market = (1 + average.iloc[i : i + 252]).prod() - 1
    for ticker in members.get(f"{year + 1}-04", set()):
        if ticker not in score.index or ticker not in returns.columns or year not in score.columns or pd.isna(score.at[ticker, year]):
            continue
        if not isinstance(sector.get(ticker), str) or sector.get(ticker) in ["", "Financial Services", "Real Estate"]:
            continue
        if year == score.loc[ticker].first_valid_index() and year > 1990:  # the year before may be missing
            continue
        if criteria.loc[ticker][year].isna().any() or returns[ticker].iloc[max(0, i - 21) : i].notna().sum() < 10:
            continue
        rows.append({
            "Ticker": ticker, "Year": year, "F": score.at[ticker, year], "PB": ratios.at[ticker, year] if ticker in ratios.index else np.nan,
            "Excess": (1 + returns[ticker].iloc[i : i + 252].fillna(average.iloc[i : i + 252])).prod() - 1 - market,
            "Profit next year": profitable.at[ticker, year + 1] if year + 1 in profitable.columns else np.nan,
            "Better next year": improving.at[ticker, year + 1] if year + 1 in improving.columns else np.nan,
        })
study = pd.DataFrame(rows)
study["Group"] = pd.cut(study["F"], [-1, 3, 7, 9], labels=["Low", "Middle", "High"])

# the value fifth: the highest book-to-market ratio (one over price to book, positive book value) in each fiscal year
study["BM"] = np.where(study["PB"] > 0, 1 / study["PB"], np.nan)
value = study[study.groupby("Year")["BM"].transform(lambda bm: bm.rank(pct=True) > 0.8)]
# the 10th percentile, median and 90th percentile of the return against the average member in the value fifth, by group
spread = value.groupby("Group", observed=True)["Excess"].quantile([0.1, 0.5, 0.9]).unstack()
```
{% endcapture %}
{% include ft-chart.html id="pio-spread" src="/assets/data/article-charts.json" label="Spread of returns against the average S&P 500 member in the year after the Piotroski F-Score, value fifth, by group, fiscal years 1990 to 2023" code=code_spread mcp="For the S&P 500 members from 1990 to 2023, including companies that left the index later and leaving out financial companies and real estate, take the Piotroski score and the price-to-book ratio on the yearly accounts. In the fifth with the lowest price to book each year, give the 10th percentile, median and 90th percentile of the total return over the year from 1 May of the next year minus that of the equally weighted average member, for scores of 0 to 3, 4 to 7 and 8 or 9." %}

**The typical cheap company earned about the same whatever its score, but the low scores swung far wider.** That fits the textbook link between risk and return, though their small lead could also be chance, and it came from a few big winners. Most of those swings come from what happens at each company on its own. A diversified investor isn't paid for that kind of risk, because spreading the money takes it away, and four or five names a year make a concentrated bet.

Next to that, there is the data itself. The companies that failed are the ones most likely to be missing, and for the members of the early 1990s the data has prices for only about a third. Those years rest on the companies that survived, which flatters the low scores of that decade.

## What This Means for a Value Screen

For large US companies from 1990 to 2025, the F-Score did what an accounting score should do. Among the cheapest fifth, it picked out the companies whose profits held up the next year. It did not pick out shares that went on to earn more, before Piotroski's paper or after it.

That doesn't overturn his result. He found it in small and medium value stocks with few analysts, and he called the difference among his own largest companies weak. It also isn't a verdict on quality as a whole: the score measures the change in a company's accounts, while a measure of [how profitable a company is](/articles/quality-factor-returns) has its own record. My reading is that for a portfolio of large companies, the F-Score belongs in the checks on a list of [cheap stocks](/articles/value-premium-drawdown), as a flag for accounts that are getting worse. It should not change the return you expect. Anyone who wants to use it for return should first test it on the companies they actually buy, with enough names per group that a few big winners don't decide the result.

[^piotroski]: [Piotroski, J. D. (2000). Value Investing: The Use of Historical Financial Statement Information to Separate Winners from Losers. Journal of Accounting Research, 38, 1-41](https://doi.org/10.2307/2672906){:target="_blank"}
[^mclean]: [McLean, R. D., and Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance, 71(1), 5-32](https://doi.org/10.1111/jofi.12365){:target="_blank"}

### Data and method

**Source.** The members of the S&P 500 at every month-end from December 1989 to November 2025 come from the dated index changes published by FinancialModelingPrep, as do the yearly financial statements, the price-to-book ratios, the company sectors and the daily prices, adjusted for splits and dividends. Data to 31 December 2025.

**How the series is built.** The F-Score is Piotroski's nine signals on the yearly accounts, with the return on assets, the asset turnover and the accruals signal on the assets at the start of the year, as in his paper. Each score counts from 1 May of the year after the fiscal year, for a company that was a member at the end of April and has prices in the month before, so a later company that took over a symbol is not counted. Financial companies and real estate are left out, and so is each company's first scored year after 1990, because the year before it may be missing from the statements. The value fifth is the fifth with the highest book-to-market ratio (one over price to book, positive book value only) in each fiscal year. That leaves 8,951 company-years of 545 companies for fiscal years 1990 to 2023, 1,746 of them in the value fifth.

**What I did to it.** The return over the year from 1 May is set against the equally weighted average member over the same days, and a day without a price, such as after a takeover, earns the average member. The low group is a score of 0 to 3 instead of Piotroski's 0 or 1, which hardly occurs among large companies. The high group is his 8 or 9. The yearly gap is the average of the high group minus that of the low group per fiscal year, so a year with many companies counts as much as one with few. Price errors are removed as in the [lottery stocks article](/articles/lottery-stocks-skewness).

**Limits.** The test covers large US companies only, where Piotroski found the weakest result, and four or five companies per group in an average year. Many members of the 1990s have no prices or accounts in the data, so the early years rest on the survivors. Fiscal years that end before December still count from the next 1 May, so their scores are a few months older. Costs are left out, as high scores were not ahead even before costs.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the index members, the [Piotroski F-Score](/projects/financetoolkit/docs/models), the price-to-book ratio, the company profiles and the daily prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Piotroski, J. D. (2000). [Value Investing: The Use of Historical Financial Statement Information to Separate Winners from Losers](https://doi.org/10.2307/2672906){:target="_blank"}. Journal of Accounting Research, 38, 1-41.
- Piotroski, J. D., and So, E. C. (2012). [Identifying Expectation Errors in Value/Glamour Strategies: A Fundamental Analysis Approach](https://doi.org/10.1093/rfs/hhs061){:target="_blank"}. Review of Financial Studies, 25(9), 2841-2875.
- McLean, R. D., and Pontiff, J. (2016). [Does Academic Research Destroy Stock Return Predictability?](https://doi.org/10.1111/jofi.12365){:target="_blank"} Journal of Finance, 71(1), 5-32.

{% include ft-charts-script.html %}
