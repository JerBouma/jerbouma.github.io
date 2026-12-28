---
title: "Price-to-Book Tested: Every Value Ratio Lost After 2007"
seo_title: "Price-to-Book and Stock Returns, Tested Since 1926"
date: 2036-03-04 15:00:00 +0100
last_modified_at: 2036-03-04
permalink: /articles/price-to-book-returns
excerpt: "From 1926 to 2025 the US shares that were cheapest on price to book earned 2.8% a year more than the most expensive. From 2007 they earned about 4% a year less, and so did the cheapest shares on earnings and on cash flow. Counting R&D as an asset narrowed the loss only a little."
description: "Price-to-book and stock returns tested on US data since 1926: cheap shares won for 80 years, then lost after 2007, together with price to earnings and cash flow."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Book value leaves out research, brands and software, which is where many of the largest companies put their money. If that is why cheap shares on price to book stopped beating expensive ones, other value ratios should have held up."
key_points:
  - "From 1926 to 2025 the cheapest 30% of US shares on price to book earned 2.8% a year more than the most expensive 30%, weighted by market value. From 2007 to 2025 they earned 4.2% a year less."
  - "The cheapest shares on earnings and on cash flow lost about as much after 2007, 3.1% and 3.9% a year. In the S&P 500, counting R&D as an asset cut the loss from about 3% to 2% a year."
  - "At the end of 2025 the most expensive 30% were valued at about ten times the price to book of the cheapest 30%, against about five times in a typical year since 1926. A ratio like that can stay wide for years."
cover:
  image: /assets/images/articles/price-to-book-returns/cover.jpg
  alt: "Black-and-white photograph of a small office around 1915, with a young woman typing at a desk and a man in a suit writing in a ledger at a standing desk next to an adding machine."
  credit: "Accountant's Office, National Photo Company Collection, between 1910 and 1920, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Accountant%27s_Office_LCCN2016824374.jpg"
  position: "50% 45%"
  creator: "National Photo Company"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 2025, the most expensive 30% of US shares were valued at almost 12 times their book value, the equity in their own accounts. The cheapest 30% were valued at about 1.2 times. That is a gap of ten times, where in a typical year since 1926 it was about five.

Do shares that are cheap on price to book earn more? Over the long run they did, as the textbook says: from 1926 to 2025 the cheapest 30% of US shares earned 2.8% a year more than the most expensive 30%. From 2007 to 2025 they earned 4.2% a year less. A common explanation is that book value misses what modern companies invest in, such as research, software and brands, which the accounts write off as costs. But the cheapest shares on earnings and on cash flow lost about as much, and counting research as an asset changed the result only a little. This tests one ratio as a signal for groups of shares, not whether a single company is cheap. I use Kenneth French's US portfolios from 1926 to 2025 and the members of the S&P 500 from 1991 to 2025.

## Cheap Shares on Book Value Won for Eight Decades

Price to book is the market value of a company divided by its book value: what shareholders would have left, according to the accounts, if all assets were sold and all debts paid. Benjamin Graham and David Dodd already compared share prices with book value in Security Analysis in 1934. Barr Rosenberg, Kenneth Reid and Ronald Lanstein showed in 1985 that buying shares with a high book value against their price and selling those with a low one earned a return the market model couldn't explain.[^rrl] Eugene Fama and Kenneth French made it standard in 1992: "two easily measured variables, size and book-to-market equity, combine to capture the cross-sectional variation in average stock returns".[^ff]

Weighted by market value, so that the large companies count most, the cheap group kept pulling ahead until 2006:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's US portfolios formed on book-to-market, value-weighted, monthly
book = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", period="monthly").loc[:"2025-12"]

# the value of $1 in the cheapest and the most expensive 30%, and the gap per year over the past ten years
value_of_one_dollar = (1 + book[["Hi 30", "Lo 30"]]).cumprod()
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
ten_year_gap = pd.Series({year: per_year(book.loc[f"{year - 9}-01":f"{year}-12", "Hi 30"]) - per_year(book.loc[f"{year - 9}-01":f"{year}-12", "Lo 30"]) for year in range(1936, 2026)})
gap = {period: per_year(book.loc[a:b, "Hi 30"]) - per_year(book.loc[a:b, "Lo 30"]) for period, (a, b) in
       {"1926 to 2025": ("1926-07", "2025-12"), "1963 to 1991": ("1963-07", "1991-12"), "1992 to 2006": ("1992-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}.items()}
```
{% endcapture %}
{% include ft-chart.html id="ptb-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the cheapest and most expensive 30 percent of US shares on price to book from 1926 to 2025, and the gap per year over ten-year windows" code=code_growth mcp="Using Kenneth French's US portfolios formed on book-to-market, value-weighted, what was the compound return per year of the Hi 30 and Lo 30 portfolios from July 1926 to December 2025, from July 1963 to December 1991, from January 1992 to December 2006 and from January 2007 to December 2025?" %}

**A dollar in the cheapest 30% at the end of June 1926 grew to about $190,000 by the end of 2025, against about $15,000 in the most expensive 30%.** The premium also held up after it became famous. In the years Fama and French studied, from 1963 to 1991, the cheap group won by 5.4% a year, and in the fifteen years after their paper by 7.5%.

After that it turned: from 2007, the year the financial crisis began, to 2025 the cheap group earned 4.2% a year less than the expensive one. Every ten-year stretch ending in 2011 or later shows a loss, the worst one, to 2020, of about 7% a year. Over the whole century the gap is still large enough not to be chance. The years after 2007 on their own are too short to tell a real reversal from a long bad run.

## Earnings and Cash Flow Lost About as Much

If book value had simply become outdated, other ways of measuring cheapness should have held up better. French also sorts shares on earnings against price and on cash flow against price, from 1951. All three ratios worked before 2007 and all three lost after it:

{% capture code_ratios %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# Kenneth French's US portfolios formed on book-to-market, earnings-to-price and cash flow-to-price, value-weighted
sorts = {name: toolkit.performance.get_fama_and_french_portfolios(portfolios, period="monthly").loc["1951-07":"2025-12"]
         for name, portfolios in {"Book": "book_to_market_10", "Earnings": "earnings_to_price_10", "Cash flow": "cashflow_to_price_10"}.items()}

# the cheapest 30% minus the most expensive 30%, return per year, in three periods
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
periods = {"1951 to 1991": ("1951-07", "1991-12"), "1992 to 2006": ("1992-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}
gaps = pd.DataFrame({name: [per_year(table.loc[a:b, "Hi 30"]) - per_year(table.loc[a:b, "Lo 30"]) for a, b in periods.values()]
                     for name, table in sorts.items()}, index=list(periods))
```
{% endcapture %}
{% include ft-chart.html id="ptb-ratios" src="/assets/data/article-charts.json" label="Return per year of the cheapest minus the most expensive 30 percent of US shares on price to book, price to earnings and price to cash flow, 1951 to 1991, 1992 to 2006 and 2007 to 2025" code=code_ratios mcp="Using Kenneth French's US portfolios formed on book-to-market, earnings-to-price and cash flow-to-price, value-weighted, what was the compound return per year of the Hi 30 minus the Lo 30 portfolio of each sort from July 1951 to December 1991, from January 1992 to December 2006 and from January 2007 to December 2025?" %}

**From 2007 to 2025 the cheapest shares on earnings lost 3.1% a year against the most expensive, and the cheapest on cash flow 3.9%, close to the 4.2% of price to book.** The three gaps moved together month by month, and the differences between them could simply be chance. Price to book did worse than earnings up to 2020 and better from 2021, when it won back almost 6% a year while the earnings ratio stayed flat.

One caution: research and advertising lower earnings as well as book value, because both are written off as costs in the year they are spent. So the earnings ratio isn't a clean test of the intangibles story. It shows that the losses after 2007 went beyond book value.

## Expensive Shares Got Far More Expensive

French's data also gives the price to book of each group at the end of every year. The distance between the cheap and the expensive group is what a value investor bets will narrow, and it grew a long way:

{% capture code_gap %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the sum of book equity over the sum of market value of each portfolio, one row per sort of June
book_to_market = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", statistic="book_to_market")

# the row of June Y holds the market values of December Y-1
book_to_market.index = book_to_market.index - 1
price_to_book = 1 / book_to_market.loc[1926:2025, ["Lo 30", "Hi 30"]]
times_more_expensive = price_to_book["Lo 30"] / price_to_book["Hi 30"]

# what cheap shares earned over expensive ones after the two earlier wide gaps
returns = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", period="monthly")
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
after = {period: per_year(returns.loc[a:b, "Hi 30"]) - per_year(returns.loc[a:b, "Lo 30"]) for period, (a, b) in {"1941 to 1950": ("1941-01", "1950-12"), "2000 to 2006": ("2000-01", "2006-12")}.items()}
```
{% endcapture %}
{% include ft-chart.html id="ptb-gap" src="/assets/data/article-charts.json" label="Price to book of the cheapest and most expensive 30 percent of US shares at the end of each year from 1926 to 2025, and how many times more expensive the expensive group was" code=code_gap mcp="Using Kenneth French's US portfolios formed on book-to-market, what was the sum of book equity over the sum of market value of the Lo 30 and Hi 30 portfolios for the sorts of June 1999, 2000, 2007, 2008, 2020 and 2026?" %}

**The expensive group was valued at about 3.5 times the price to book of the cheap group at the end of 2006, and at about ten times at the end of 2025.** Gaps that wide had come twice before: in the 1930s, during the Great Depression, when the cheapest companies traded far below their book value, and in 1999, at the height of the dot-com bubble. Both times cheap shares beat expensive ones by about 13% to 15% a year over the following years. This time the gap stayed around five times until 2013 and then widened, to 11 times at the end of 2019.

Most of the loss after 2007 fits that picture: the expensive shares became more expensive still, compared with the cheap ones. Shares move between the groups every June, so this is no exact split of the returns. Part of the higher price may reflect higher profits of the expensive companies, and the data here can't say how much.

## Counting Research as an Asset Changed Little

Baruch Lev and Anup Srivastava argued that value investing failed because the accounts treat research, software and brands as costs, so book value misses a growing part of what companies own.[^ls] Andrea Eisfeldt, Edward Kim and Dimitris Papanikolaou added such investment to book value and found a value factor that "yields substantially higher returns", also in the recent decades when the standard one lost.[^ekp]

I tried a simple version in the S&P 500. Every May I sorted the members into fifths on price to book, once with book value as reported and once with the research and development of the past five years added to it, written off over five years. Both are held for a year, every company with the same weight:

{% capture code_rd %}
```python
# pip install financetoolkit
import numpy as np
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every April, with the companies that left the index later
members = {year: set(discovery.get_index_constituents("S&P 500", date=f"{year}-04-30").index) for year in range(1991, 2026)}
tickers = sorted(set().union(*members.values()))

# price to book and total equity per fiscal year, R&D from the income statements, prices at month-ends
ratios, equity, rd, prices = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1980-01-01", end_date="2025-12-31", benchmark_ticker=None)
    ratios.append(toolkit.ratios.get_price_to_book_ratio())
    equity.append(toolkit.get_balance_sheet_statement().xs("Total Equity", level=1))
    rd.append(toolkit.get_income_statement().xs("Research and Development Expenses", level=1))
    prices.append(toolkit.get_historical_data(period="monthly")["Adj Close"])
yearly = lambda parts: pd.concat(parts).pipe(lambda t: t[~t.index.duplicated()]).rename(columns=lambda c: int(str(c)))
price_to_book, equity, rd = yearly(ratios), yearly(equity), yearly(rd).clip(lower=0).fillna(0)
returns = pd.concat(prices, axis=1).pct_change(fill_method=None)
returns = returns.loc[:, ~returns.columns.duplicated()].mask(lambda r: (r > 3) | (r < -0.95))

# book-to-market as reported, and with the R&D of the past five years as an asset, written off in straight lines
market_value = price_to_book * equity
research_capital = sum(rd.shift(k, axis=1) * (1 - k / 5) for k in range(5)).reindex_like(equity)
signals = {"Book value as reported": (1 / price_to_book).where(price_to_book > 0),
           "With R&D as an asset": ((equity + research_capital) / market_value).where(price_to_book > 0)}

# every 1 May: fifths of the members on last year's book-to-market, held for twelve months, equally weighted
per_year = lambda r: (1 + r.dropna()).prod() ** (12 / len(r.dropna())) - 1
gaps = {}
for name, signal in signals.items():
    cheap, dear = {}, {}
    for year in range(1990, 2025):
        start = pd.Period(f"{year + 1}-05", "M")
        s = signal.reindex(list(members[year + 1]))[year].dropna()
        s = s[[t for t in s.index if t in returns.columns and pd.notna(returns.loc[start - 1, t])]]
        fifth = pd.qcut(s.rank(method="first"), 5, labels=False)
        for month in pd.period_range(start, min(start + 11, pd.Period("2025-12", "M")), freq="M"):
            cheap[month] = returns.loc[month, fifth[fifth == 4].index].mean()
            dear[month] = returns.loc[month, fifth[fifth == 0].index].mean()
    cheap, dear = pd.Series(cheap), pd.Series(dear)
    gaps[name] = {period: per_year(cheap.loc[a:b]) - per_year(dear.loc[a:b]) for period, (a, b) in
                  {"1991 to 2006": ("1991-05", "2006-12"), "2007 to 2025": ("2007-01", "2025-12"), "1991 to 2025": ("1991-05", "2025-12")}.items()}
gaps = pd.DataFrame(gaps)
```
{% endcapture %}
{% include ft-chart.html id="ptb-rd" src="/assets/data/article-charts.json" label="Return per year of the cheapest minus the most expensive fifth of the S&P 500 on price to book, with book value as reported and with R&D counted as an asset, 1991 to 2025" code=code_rd mcp="For the S&P 500 members of 2024, what were the price-to-book ratio, the total equity and the research and development expenses of the five fiscal years 2020 to 2024 of Apple, Microsoft, Alphabet, Merck and Intel?" %}

**With R&D counted as an asset, the cheapest fifth trailed the most expensive by about 2% a year after 2007, where it trailed by about 3% with book value as reported.** That is a small improvement, and like the losses themselves it could simply be chance. Before 2007 the adjusted version also did a little better. In the sort of May 2025, research capital added about 15% to the book value of the members, and about a sixth of the companies moved to another fifth.

My version is simpler than that of Eisfeldt and his co-authors. It counts only research, not part of overhead spending as a stand-in for brands and organisation, and it doesn't sort within industries. Their result and mine can both hold. Mine says that adding research alone to book value doesn't bring back what price to book earned before 2007.

## Negative Book Values and Small Companies Change the Answer

Two things decide what a test of price to book finds, before any question of intangibles. The first is that the sort only works for companies with a positive book value. Companies that buy back more shares than their profits pay for, or that lose money for years, can end up with negative equity. McDonald's, Starbucks and AutoZone all reported negative book value in every fiscal year from 2019 to 2025. French leaves such companies out, and so does my S&P 500 test:

{% capture code_traps %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Toolkit

toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", benchmark_ticker=None)

# the number of companies per portfolio each month, and the returns weighted by market value and equally
firms = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", statistic="number_of_firms").loc[:"2025-12"]
value_weighted = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", period="monthly").loc[:"2025-12"]
equally_weighted = toolkit.performance.get_fama_and_french_portfolios("book_to_market_10", period="monthly", weighting="equal").loc[:"2025-12"]

# the share of companies with a book value of zero or less in every December
december = firms[firms.index.month == 12]
negative_share = december["<= 0"] / december[["<= 0", "Lo 30", "Med 40", "Hi 30"]].sum(axis=1)

# the cheapest minus the most expensive 30%, return per year, by weighting
per_year = lambda r: (1 + r).prod() ** (12 / len(r)) - 1
periods = {"1926 to 2025": ("1926-07", "2025-12"), "1963 to 1991": ("1963-07", "1991-12"), "1992 to 2006": ("1992-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}
by_weighting = pd.DataFrame({name: [per_year(table.loc[a:b, "Hi 30"]) - per_year(table.loc[a:b, "Lo 30"]) for a, b in periods.values()]
                             for name, table in {"By market value": value_weighted, "Equally": equally_weighted}.items()}, index=list(periods))
```
{% endcapture %}
{% include ft-chart.html id="ptb-traps" src="/assets/data/article-charts.json" label="Share of US listed companies with negative book value from 1926 to 2025, and the gap between cheap and expensive shares weighted by market value and equally" code=code_traps mcp="Using Kenneth French's US portfolios formed on book-to-market, how many companies were in the portfolio with a book value of zero or less and in the Lo 30, Med 40 and Hi 30 portfolios in December 1963, 1990, 2010 and 2025?" %}

**In December 2025, 289 of about 3,300 US listed companies, almost 9%, had a book value of zero or less, against fewer than 1 in 200 in the 1960s.** Some of them are large, profitable companies like these three, and none of them shows up in either group, so price to book leaves out a growing part of the market.

The second is how the companies are weighted. All numbers so far weigh them by market value, so the largest companies decide the result. With every company weighted the same, the gap was 8.9% a year from 1926 to 2025 instead of 2.8%, and after 2007 the cheap shares still came out ahead, by 1.6% a year. Most of the long-run premium sat in small companies, where trading costs are highest. That is also why the value premium in my article on [the value premium and its long drought](/articles/value-premium-drawdown), which gives small and large companies the same weight, comes out higher than the numbers here.

## What This Means for a Value Screen

Cheap shares on price to book did earn more over the long run, and the century of data says so clearly. The loss after 2007 was real and long, but it hit the cheapest shares on earnings and on cash flow almost as hard, and in a simple test counting research as an asset recovered only a small part of it. My reading is that price to book didn't break on its own. All value ratios lost while the market paid more and more for the most expensive companies, and these returns can't separate that from a change in what the ratios measure.

For a screen that means a few practical things. Price to book is one of several cheapness measures that tend to move together, and using it next to earnings and cash flow ratios lowers the risk of one accounting quirk deciding the result. Companies with negative book value need a rule of their own, because they fall out of the sort. And the distance in price to book between the expensive and the cheap group, which stood at about ten times at the end of 2025 against about five in a typical year, says more about the bet a value investor is making than the ratio of any single company. It was as wide in 1999, and it took the gap a few years to close then, but nothing in the data says when a gap will close.

[^rrl]: [Barr Rosenberg, Kenneth Reid and Ronald Lanstein, Persuasive Evidence of Market Inefficiency, Journal of Portfolio Management 11(3), 1985](https://doi.org/10.3905/jpm.1985.409007){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, The Cross-Section of Expected Stock Returns, Journal of Finance 47(2), 1992](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x){:target="_blank"}
[^ls]: [Baruch Lev and Anup Srivastava, Explaining the Recent Failure of Value Investing, Critical Finance Review, 2022](https://doi.org/10.1561/104.00000115){:target="_blank"}
[^ekp]: [Andrea L. Eisfeldt, Edward Kim and Dimitris Papanikolaou, Intangible Value, NBER Working Paper 28056, 2020](https://doi.org/10.3386/w28056){:target="_blank"}

### Data and method

**Source:** the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}: the monthly US portfolios formed on book-to-market (from July 1926), on earnings-to-price and on cash flow-to-price (from July 1951), value- and equally weighted, with the number of companies per portfolio and the sum of book equity over the sum of market value, to December 2025. For the S&P 500: the members at every month-end from 1990, including companies that left the index later, their price-to-book ratio, total equity and research and development expenses per fiscal year and their prices adjusted for splits and dividends, via FinancialModelingPrep, to 31 December 2025.

**How the series is built:** every June French sorts all shares on the NYSE, AMEX and NASDAQ on book equity of the last fiscal year of the year before over market value of that December. The cheapest group is the 30% with the highest book-to-market and the most expensive the 30% with the lowest, with breakpoints from NYSE shares. Companies with a book value of zero or less get a portfolio of their own and are in neither group. The earnings and cash flow sorts work the same way and leave out companies with negative earnings or cash flow.

**What I did to it:** I compounded the monthly returns into returns per year and took the cheapest minus the most expensive group. The price to book of a group is one over French's sum of book equity over the sum of market value, moved back a year so that it belongs to the December of its market values. In the S&P 500, every 1 May I sorted the members of the end of April with a positive book value into fifths on book-to-market of their last fiscal year and held them for twelve months, equally weighted, from monthly returns (the last group to December 2025). For the adjusted version I added the R&D of the past five years to book equity, with the oldest year counted for a fifth. Monthly returns above 300% or below -95% are left out as price errors.

**Limits:** all returns are before costs and taxes, and the gap between two groups is a paper portfolio. The statements don't reach back for every member of the S&P 500: the first sort, of May 1991, has about 150 companies, the one of May 2006 about 330 and the one of May 2025 about 470. Shares that left the S&P 500 after a takeover or a bankruptcy have no return after their last price, so the test misses their final move. The t-values of the differences, which the text describes in words, are plain ones on monthly returns: 2.7 for the century of price to book, -0.9 for 2007 to 2025, and -0.5 and -0.2 for the S&P 500 fifths after 2007 as reported and with R&D. French revises the library with new versions of the underlying database, which can move earlier figures slightly.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads French's files and the company statements directly ([performance docs](/projects/financetoolkit/docs/performance)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Eugene Fama and Kenneth French, [The Value Premium](https://doi.org/10.1093/rapstu/raaa021){:target="_blank"} (Review of Asset Pricing Studies, 2021), on what the weaker second half can and can't prove. Robert Arnott, Campbell Harvey, Vitali Kalesnik and Juhani Linnainmaa, [Reports of Value's Death May Be Greatly Exaggerated](https://doi.org/10.1080/0015198X.2020.1842704){:target="_blank"} (Financial Analysts Journal, 2021), which splits value's losses into the widening valuation gap and the rest. Baruch Lev and Anup Srivastava, [Explaining the Recent Failure of Value Investing](https://doi.org/10.1561/104.00000115){:target="_blank"} (Critical Finance Review, 2022).

{% include ft-charts-script.html %}
