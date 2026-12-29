---
title: "Graham's Defensive Investor Rules Tested: Almost None Passed"
seo_title: "Graham's Defensive Investor Criteria Tested on the S&P 500"
date: 2036-05-27 15:00:00 +0200
last_modified_at: 2036-05-27
permalink: /articles/graham-defensive-investor-criteria
excerpt: "From 2010 to 2025, at most three S&P 500 companies a year passed all seven of Benjamin Graham's tests for the defensive investor. The companies that met at least five earned about 12.5% a year, close to the 12.9% of the average company, and fell further in the crashes."
description: "Benjamin Graham's seven criteria for the defensive investor tested on S&P 500 companies from 2010 to 2025: almost none passed, and the near-passers earned the average."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "Benjamin Graham wrote seven rules for the investor who wants sound companies at a fair price without studying them in depth. From 2010 to 2025, how many large US companies passed them, and what did the ones that came closest earn?"
key_points:
  - "From 2010 to 2025, no more than three of the roughly 300 to 375 S&P 500 companies tested each September passed all seven of Graham's tests, and in seven of those years none did. Graham found five of the 30 Dow companies passing in the early 1970s; in September 2025 none did."
  - "The balance sheet rule, current assets of at least twice the bills due within a year and long-term debt no larger than what is left, was the test that most often stood between a company and a full pass. Coca-Cola, Procter & Gamble and PepsiCo failed it every year."
  - "The companies that met at least five of the seven earned about 12.5% a year, against 12.9% for the average company, and they fell further in the pandemic crash of 2020."
cover:
  image: /assets/images/articles/graham-defensive-investor-criteria/cover.jpg
  alt: "Marble figures of the pediment of the New York Stock Exchange: a robed woman with outstretched arms in the centre, flanked by a kneeling child, a bent-over worker and a hooded woman, under a carved cornice."
  credit: "Integrity Protecting the Works of Man, pediment of the New York Stock Exchange by John Quincy Adams Ward, central detail, JohnWBarber, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:NewYorkStockExchangePedimentDetailCentral.JPG"
  position: "50% 45%"
  creator: "JohnWBarber"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

When Benjamin Graham revised The Intelligent Investor for its 1973 edition, he set out seven tests for the shares of an investor who doesn't want to study companies in depth, and then tried them on the 30 companies of the Dow Jones Industrial Average. "Only five of them would meet all our requirements," he wrote: American Can, AT&T, Anaconda, Swift and Woolworth.[^graham] Run on the 30 companies of the Dow at the end of September 2025, the same tests pass none of them.

How did his rules hold up on large US companies from 2010 to 2025? Almost no company passed all seven, mostly because of a balance sheet rule that few large companies of these years met. The companies that came closest, meeting at least five of the seven, earned about what the average company earned and fell further in the two big falls of those years. I use the members of the S&P 500 each September outside financials, real estate and utilities, including those that left the index later, with their financial statements and share prices. This tests Graham's seven rules on large US companies over 15 years. It doesn't test whether buying sound companies at a modest price pays over a lifetime, which is what Graham argued.

## Almost No Large Company Passed All Seven

Graham's seven tests ask for an adequate size, a strong financial condition, a profit in each of the last ten years, a dividend in each of the last twenty, earnings per share up by at least a third over ten years, and a price of at most 15 times the average earnings of the last three years and at most about 1.5 times the book value. The first five check that a company is sound, the last two that its shares are not too expensive. Every September I tested each member on its last fiscal year, with the two price tests at the share price of that month:

{% capture code_count %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: Graham's seven criteria for the defensive investor, the inputs of the two price tests and the sector
criteria, inputs, sectors, prices = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_graham_criteria())
    income, balance = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
    inputs.append(pd.concat([income.loc[(slice(None), ["EPS Diluted", "Weighted Average Shares Diluted"]), :],
                             balance.loc[(slice(None), ["Total Current Assets", "Total Shareholder Equity"]), :]]))
    sectors.append(toolkit.get_profile().loc["Sector"])
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history[["Adj Close", "Close"]])
criteria, inputs, sectors = pd.concat(criteria), pd.concat(inputs), pd.concat(sectors)
prices = pd.concat(prices, axis=1)
returns = prices["Adj Close"].pct_change(fill_method=None).loc[:"2025-12"]
close = prices["Close"]

TESTS = ["Adequate Size", "Strong Financial Condition", "Earnings Stability", "Dividend Record", "Earnings Growth",
         "Moderate Price to Earnings", "Moderate Price to Assets"]

def tested(year):
    # the members outside financials, real estate and utilities, with the criteria of the fiscal year before
    # and Graham's two price tests at the share price at the end of September
    label, formed = pd.Period(str(year - 1), "Y"), pd.Period(f"{year}-09", "M")
    row = lambda table, name, period=label: table.xs(name, level=1)[period]
    names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t in sectors.index
             and sectors[t] not in ("Financial Services", "Real Estate", "Utilities") and row(inputs, "Total Current Assets").get(t, 0) > 0]
    frame = pd.DataFrame({name: row(criteria, name).reindex(names) for name in TESTS})
    recent = sum(row(inputs, "EPS Diluted", label - j).reindex(names) for j in range(3)) / 3
    book = (row(inputs, "Total Shareholder Equity") / row(inputs, "Weighted Average Shares Diluted")).reindex(names)
    price = close.loc[formed].reindex(names)
    frame["Moderate Price to Earnings"] = ((recent > 0) & (price <= 15 * recent)).astype(float)
    frame["Moderate Price to Assets"] = ((recent > 0) & (book > 0) & ((price / recent) * (price / book) <= 22.5)).astype(float)
    return frame

# every September: how many members met all seven, at least six and at least five of the criteria
counts = {}
for year in range(2010, 2026):
    met = tested(year).fillna(0).sum(axis=1)
    counts[year] = {"All seven": (met == 7).sum(), "At least six": (met >= 6).sum(), "At least five": (met >= 5).sum(), "Tested": len(met)}
counts = pd.DataFrame(counts).T
```
{% endcapture %}
{% include ft-chart.html id="gdi-count" src="/assets/data/article-charts.json" label="Number of S&P 500 members outside financials, real estate and utilities that met all seven, at least six and at least five of Benjamin Graham's criteria for the defensive investor every September from 2010 to 2025" code=code_count mcp="Which of Benjamin Graham's seven criteria for the defensive investor did Coca-Cola, Johnson & Johnson, Procter & Gamble, Nucor and Lennar meet in every fiscal year from 2010 to 2024?" %}

**In no September from 2010 to 2025 did more than three of the roughly 300 to 375 companies tested pass all seven, and in seven of those years none did.** The few that passed were oil service companies, Helmerich & Payne and Halliburton, before 2020, and the steelmaker Nucor and the housebuilders Lennar and D.R. Horton after it, in years when their profits were high and their shares cheap. A looser group, the companies that met at least five of the seven, held between about 25 and 60 companies a year.

That is a long way from what Graham found. In his test five of the 30 Dow companies passed. In September 2025 the best of the Dow was Verizon, with six.

## The Balance Sheet Rule Blocked the Most Companies

Graham's strong financial condition has two parts. Current assets, such as cash, receivables and inventory, must be at least twice the current liabilities, the bills due within a year, and the long-term debt must be no larger than what is left after paying those bills, the working capital. Fewer companies passed it as the years went on:

{% capture code_criteria %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: Graham's seven criteria for the defensive investor, the inputs of the two price tests and the sector
criteria, inputs, sectors, prices = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_graham_criteria())
    income, balance = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
    inputs.append(pd.concat([income.loc[(slice(None), ["EPS Diluted", "Weighted Average Shares Diluted"]), :],
                             balance.loc[(slice(None), ["Total Current Assets", "Total Shareholder Equity"]), :]]))
    sectors.append(toolkit.get_profile().loc["Sector"])
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history[["Adj Close", "Close"]])
criteria, inputs, sectors = pd.concat(criteria), pd.concat(inputs), pd.concat(sectors)
prices = pd.concat(prices, axis=1)
returns = prices["Adj Close"].pct_change(fill_method=None).loc[:"2025-12"]
close = prices["Close"]

TESTS = ["Adequate Size", "Strong Financial Condition", "Earnings Stability", "Dividend Record", "Earnings Growth",
         "Moderate Price to Earnings", "Moderate Price to Assets"]

def tested(year):
    # the members outside financials, real estate and utilities, with the criteria of the fiscal year before
    # and Graham's two price tests at the share price at the end of September
    label, formed = pd.Period(str(year - 1), "Y"), pd.Period(f"{year}-09", "M")
    row = lambda table, name, period=label: table.xs(name, level=1)[period]
    names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t in sectors.index
             and sectors[t] not in ("Financial Services", "Real Estate", "Utilities") and row(inputs, "Total Current Assets").get(t, 0) > 0]
    frame = pd.DataFrame({name: row(criteria, name).reindex(names) for name in TESTS})
    recent = sum(row(inputs, "EPS Diluted", label - j).reindex(names) for j in range(3)) / 3
    book = (row(inputs, "Total Shareholder Equity") / row(inputs, "Weighted Average Shares Diluted")).reindex(names)
    price = close.loc[formed].reindex(names)
    frame["Moderate Price to Earnings"] = ((recent > 0) & (price <= 15 * recent)).astype(float)
    frame["Moderate Price to Assets"] = ((recent > 0) & (book > 0) & ((price / recent) * (price / book) <= 22.5)).astype(float)
    return frame

# the share of the members tested that passed each criterion, in September 2010 and September 2025
passed = pd.DataFrame({f"September {year}": tested(year).fillna(0).mean() for year in (2010, 2025)})
```
{% endcapture %}
{% include ft-chart.html id="gdi-criteria" src="/assets/data/article-charts.json" label="Share of S&P 500 members outside financials, real estate and utilities that passed each of Benjamin Graham's seven criteria for the defensive investor in September 2010 and September 2025" code=code_criteria mcp="What were the current ratio, the long-term debt and the working capital of Coca-Cola, Johnson & Johnson, Procter & Gamble, PepsiCo and McDonald's in every fiscal year from 2010 to 2024?" %}

**About three in ten companies passed the balance sheet test in 2010, and about one in seven in 2025.** It was also the test that most often stood alone in the way: over the 16 years, a company met the six other tests but failed this one 116 times, against 29 times for the next, the combined price test. Coca-Cola, Procter & Gamble, PepsiCo and McDonald's, shares a defensive investor would think of first, failed it in every year from 2009 to 2024, and Johnson & Johnson in most of them. They collect from customers fast, pay their suppliers later, borrow for the long term and buy back shares, so their current assets are well below twice their short-term bills. That is my reading of why they fail, and it doesn't make these companies weak.

Both parts of the rule bite. In 2025 fewer than a quarter of the companies had a current ratio of two, and about a fifth had less long-term debt than working capital. The combined price test, on earnings and book value together, was passed by even fewer companies, about one in eight in 2025. But most of those companies failed other tests as well, which is why it stood alone in the way far less often.

## The Near-Passers Earned the Average

With so few companies passing all seven, the closest test of the rules' returns is the group that met at least five. Every September I held those companies for a year with equal weights, against the average company tested:

{% capture code_growth %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: Graham's seven criteria for the defensive investor, the inputs of the two price tests and the sector
criteria, inputs, sectors, prices = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_graham_criteria())
    income, balance = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
    inputs.append(pd.concat([income.loc[(slice(None), ["EPS Diluted", "Weighted Average Shares Diluted"]), :],
                             balance.loc[(slice(None), ["Total Current Assets", "Total Shareholder Equity"]), :]]))
    sectors.append(toolkit.get_profile().loc["Sector"])
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history[["Adj Close", "Close"]])
criteria, inputs, sectors = pd.concat(criteria), pd.concat(inputs), pd.concat(sectors)
prices = pd.concat(prices, axis=1)
returns = prices["Adj Close"].pct_change(fill_method=None).loc[:"2025-12"]
close = prices["Close"]

TESTS = ["Adequate Size", "Strong Financial Condition", "Earnings Stability", "Dividend Record", "Earnings Growth",
         "Moderate Price to Earnings", "Moderate Price to Assets"]

def tested(year):
    # the members outside financials, real estate and utilities, with the criteria of the fiscal year before
    # and Graham's two price tests at the share price at the end of September
    label, formed = pd.Period(str(year - 1), "Y"), pd.Period(f"{year}-09", "M")
    row = lambda table, name, period=label: table.xs(name, level=1)[period]
    names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t in sectors.index
             and sectors[t] not in ("Financial Services", "Real Estate", "Utilities") and row(inputs, "Total Current Assets").get(t, 0) > 0]
    frame = pd.DataFrame({name: row(criteria, name).reindex(names) for name in TESTS})
    recent = sum(row(inputs, "EPS Diluted", label - j).reindex(names) for j in range(3)) / 3
    book = (row(inputs, "Total Shareholder Equity") / row(inputs, "Weighted Average Shares Diluted")).reindex(names)
    price = close.loc[formed].reindex(names)
    frame["Moderate Price to Earnings"] = ((recent > 0) & (price <= 15 * recent)).astype(float)
    frame["Moderate Price to Assets"] = ((recent > 0) & (book > 0) & ((price / recent) * (price / book) <= 22.5)).astype(float)
    return frame

# every September the members that met at least five criteria, held for a year with equal weights, against every member tested
group, average = [], []
for year in range(2010, 2026):
    formed = pd.Period(f"{year}-09", "M")
    hold = returns.loc[formed + 1 : formed + 12]
    met = tested(year).fillna(0).sum(axis=1)
    group.append(hold[list(met[met >= 5].index)].mean(axis=1))
    average.append(hold[list(met.index)].mean(axis=1))
groups = pd.DataFrame({"Met five or more": pd.concat(group), "Average member": pd.concat(average)})
value_of_one_dollar = (1 + groups).cumprod()
falls = {name: (1 + groups.loc[start:end]).prod() - 1 for name, (start, end) in {"Pandemic crash, 2020": ("2020-01", "2020-03"), "Rate rises, 2022": ("2022-01", "2022-09")}.items()}
```
{% endcapture %}
{% include ft-chart.html id="gdi-growth" src="/assets/data/article-charts.json" label="Value of one dollar in the S&P 500 members that met at least five of Benjamin Graham's seven criteria and in the average member tested from 2010 to 2025, and their returns in the pandemic crash of 2020 and the rate rises of 2022" code=code_growth mcp="What was the total return of Nucor, Lennar, Verizon, Honeywell and Nike from 30 September 2010 to 31 December 2025, and how far did each fall from January to March 2020?" %}

**The companies that met at least five of the seven earned about 12.5% a year, against about 12.9% for the average company tested.** A dollar in the group grew to about $6.00 by the end of 2025, and a dollar in the average company to about $6.35. A gap that small could simply be chance.

Graham wrote for an investor who wants to avoid serious mistakes and losses, so the falls matter as much as the return. Here the group did worse. In the pandemic crash of early 2020 it lost about 35%, against 27% for the average company, and in the rate rises of 2022 it lost 25% against 22%. Its returns also swung more from month to month. In the year that held the crash, the group included department stores, an airline and a cruise line, such as Macy's, Southwest Airlines and Carnival, which were cheap on their past profits and among the shares the pandemic hit hardest. A stricter group, the companies that met at least six of the seven, did a little better than the average, by about 1 point a year, but it held as few as 3 companies in some years, too few to read much into.

## Strong Balance Sheets Did Better Than Cheap Shares

The seven tests can be split. The five quality tests find companies that are sound, and the two price tests find shares that are cheap. Held apart, each group gives a different result:

{% capture code_checks %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Discovery, Toolkit

API_KEY = "FINANCIAL_MODELING_PREP_KEY"

discovery = Discovery(api_key=API_KEY)

# the S&P 500 members at the end of every September, including the companies that left the index later
members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-09-30").index) for year in range(2010, 2026)}
tickers = sorted(set().union(*members.values()))

# per fiscal year: Graham's seven criteria for the defensive investor, the inputs of the two price tests and the sector
criteria, inputs, sectors, prices = [], [], [], []
for i in range(0, len(tickers), 40):
    toolkit = Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None)
    criteria.append(toolkit.models.get_graham_criteria())
    income, balance = toolkit.get_income_statement(), toolkit.get_balance_sheet_statement()
    inputs.append(pd.concat([income.loc[(slice(None), ["EPS Diluted", "Weighted Average Shares Diluted"]), :],
                             balance.loc[(slice(None), ["Total Current Assets", "Total Shareholder Equity"]), :]]))
    sectors.append(toolkit.get_profile().loc["Sector"])
    history = toolkit.get_historical_data(period="monthly")
    prices.append(history[["Adj Close", "Close"]])
criteria, inputs, sectors = pd.concat(criteria), pd.concat(inputs), pd.concat(sectors)
prices = pd.concat(prices, axis=1)
returns = prices["Adj Close"].pct_change(fill_method=None).loc[:"2025-12"]
close = prices["Close"]

TESTS = ["Adequate Size", "Strong Financial Condition", "Earnings Stability", "Dividend Record", "Earnings Growth",
         "Moderate Price to Earnings", "Moderate Price to Assets"]

def tested(year):
    # the members outside financials, real estate and utilities, with the criteria of the fiscal year before
    # and Graham's two price tests at the share price at the end of September
    label, formed = pd.Period(str(year - 1), "Y"), pd.Period(f"{year}-09", "M")
    row = lambda table, name, period=label: table.xs(name, level=1)[period]
    names = [t for t in members[year] if t in returns and pd.notna(returns.at[formed, t]) and t in sectors.index
             and sectors[t] not in ("Financial Services", "Real Estate", "Utilities") and row(inputs, "Total Current Assets").get(t, 0) > 0]
    frame = pd.DataFrame({name: row(criteria, name).reindex(names) for name in TESTS})
    recent = sum(row(inputs, "EPS Diluted", label - j).reindex(names) for j in range(3)) / 3
    book = (row(inputs, "Total Shareholder Equity") / row(inputs, "Weighted Average Shares Diluted")).reindex(names)
    price = close.loc[formed].reindex(names)
    frame["Moderate Price to Earnings"] = ((recent > 0) & (price <= 15 * recent)).astype(float)
    frame["Moderate Price to Assets"] = ((recent > 0) & (book > 0) & ((price / recent) * (price / book) <= 22.5)).astype(float)
    return frame

# the five quality tests and the two price tests apart, and the group of at least five weighted by market value
market_value = pd.concat([Toolkit(tickers[i : i + 40], api_key=API_KEY, start_date="1985-01-01", end_date="2025-12-31", benchmark_ticker=None).ratios.get_market_cap() for i in range(0, len(tickers), 40)])
groups = {}
for year in range(2010, 2026):
    formed = pd.Period(f"{year}-09", "M")
    hold = returns.loc[formed + 1 : formed + 12]
    frame = tested(year).fillna(0)
    met = frame.sum(axis=1)
    weights = market_value[pd.Period(str(year - 1), "Y")].reindex(met.index).clip(lower=0).fillna(0)
    by_value = lambda names: (hold[names] * weights[names]).sum(axis=1) / (hold[names].notna() * weights[names]).sum(axis=1)
    others = [name for name in TESTS[:5] if name != "Strong Financial Condition"]
    sets = {"Five quality tests": met.index[frame[TESTS[:5]].sum(axis=1) == 5], "Four quality tests": met.index[frame[others].sum(axis=1) == 4],
            "Two price tests": met.index[frame[TESTS[5:]].sum(axis=1) == 2],
            "Met at least five": met.index[met >= 5], "Average member tested": met.index}
    for name, names in sets.items():
        groups.setdefault(name, []).append(hold[list(names)].mean(axis=1))
    for name in ("Met at least five", "Average member tested"):
        groups.setdefault(f"{name} by value", []).append(by_value(list(sets[name])))
groups = pd.DataFrame({name: pd.concat(parts) for name, parts in groups.items()})
per_year = lambda r, start="2010-10", end="2025-12": (1 + r.loc[start:end]).prod() ** (12 / len(r.loc[start:end])) - 1
lead = lambda name, start="2010-10", end="2025-12", base="Average member tested": per_year(groups[name], start, end) - per_year(groups[base], start, end)
quality_and_price = {name: lead(name) for name in ("Met at least five", "Five quality tests", "Four quality tests", "Two price tests")}
checks = {"First half": lead("Met at least five", "2010-10", "2018-09"), "Second half": lead("Met at least five", "2018-10", "2025-12"),
          "Weighted by market value": lead("Met at least five by value", base="Average member tested by value")}
```
{% endcapture %}
{% include ft-chart.html id="gdi-checks" src="/assets/data/article-charts.json" label="Return per year minus the average S&P 500 member tested of the members that passed Graham's five quality tests, his two price tests or at least five of the seven, and eight checks of the test, 2010 to 2025" code=code_checks mcp="What were the price to earnings ratio, the price to book ratio and the return on equity of Nucor, Lennar, Coca-Cola, Apple and Microsoft in every fiscal year from 2010 to 2024?" %}

**The companies that passed all five quality tests earned about 1.6 percentage points a year more than the average, and those that passed both price tests about 2.2 points less.** Neither gap is large enough to rule out chance over 15 years, but the direction fits what is known about these years. Over the long run cheap shares have earned more than expensive ones, which is the value premium of Eugene Fama and Kenneth French.[^ff] From 2010 to 2025 they lagged, by about 1.5 points a year, and the price-test group leaned clearly towards cheap shares. The quality group leaned towards profitable companies, which did well in these years, as Robert Novy-Marx found they had over the decades before.[^nm]

The quality lead depended on the balance sheet test. Without it, the four other quality tests, a long record of profits and dividends, growing earnings and size, found companies that earned about the average. So the two halves of Graham's list pulled against each other, which goes a long way to explain why the combined group ended close to the average.

## Weighting by Size Turned a Tie Into a Lag

The result depends on a few choices, and one of them changes it a lot. With every company weighted by its market value, the group of at least five trailed the average company by about 4 points a year. The largest companies of these years failed the price tests: Apple, Amazon, Alphabet and Nvidia never met five of the seven, and Microsoft only from 2011 to 2013, so a portfolio built on Graham's rules held few of the shares that carried the index.

Three other checks moved the result far less. Taking the price tests at the end of each company's fiscal year, as the statements give them, instead of in September, put the group about 1 point behind. A looser balance sheet rule, with current assets of 1.5 times the current liabilities, added only a few companies and left the result close to a tie. Trading costs take off about 0.3 points a year, as about a third of the group changed each year and every trade costs 0.5%. The halves differ in sign, slightly ahead before 2018 and behind after it, so the period can tip the result either way. Next to that, fifteen years of large US companies, in a stretch when expensive growth shares led, is only one test of Graham's rules.

## What This Means for a Stock Screen

Graham's seven rules for the defensive investor were written for the companies of the early 1970s, and most of them describe a sound company. Used as a strict screen on the S&P 500 from 2010 to 2025, they found almost nothing, mostly because few large companies had current assets of twice their short-term bills and debt below their working capital. The companies that came close earned about the average, and fell more than the average when markets fell.

For a professional, Graham's list works better as a set of questions than as a pass or fail screen. The balance sheet test excluded most large companies, yet the companies that passed it with the other quality tests did a little better than the average, though that could still be chance. The price tests are a value tilt, and they earned what value earned in these years. Before using the rules as a screen, decide whether the balance sheet test fits the business being screened, check how concentrated the result is in a few cyclical industries, and judge it against an equal-weight index and a value benchmark.

[^graham]: [Benjamin Graham, The Intelligent Investor: A Book of Practical Counsel, 4th revised edition, Harper & Row, 1973, chapter 14 (Open Library)](https://openlibrary.org/books/OL23796800M){:target="_blank"}
[^ff]: [Eugene F. Fama and Kenneth R. French, Common Risk Factors in the Returns on Stocks and Bonds, Journal of Financial Economics 33(1), 1993](https://doi.org/10.1016/0304-405X(93)90023-5){:target="_blank"}
[^nm]: [Robert Novy-Marx, The Other Side of Value: The Gross Profitability Premium, Journal of Financial Economics 108(1), 2013](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"}

### Data and method

**Source:** the members of the S&P 500 at every month-end, including the companies that left the index later, their income statements, balance sheets and cash flow statements from 1985, their market values and sectors, and their monthly prices, both adjusted for dividends and as traded, via FinancialModelingPrep, to 31 December 2025. The members of the Dow Jones Industrial Average at the end of September 2025, via the same source; the Dow check applies the rules for industrial companies to all 30, its banks and insurers included. The US research factors (the five Fama-French factors and momentum) from the [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html){:target="_blank"}, October 2010 to December 2025.

**How the series is built:** the seven criteria are Graham's for industrial companies in chapter 14 of the 1973 edition: revenue of at least $800 million (his $100 million of 1971 in 2025 prices), current assets of at least twice the current liabilities and long-term debt no larger than the working capital, positive net income in each of the last 10 fiscal years, dividends paid in each of the last 20, an average diluted EPS over the last three years at least a third above the average of the three years ending ten years earlier, a price of at most 15 times that recent average EPS, and that multiple times the price to book value at most 22.5. The two price tests use the traded share price at the end of September and the book value per share of the last fiscal year. Fiscal years are labelled by the calendar year that holds most of them, so the year before a September sort ended in May at the latest.

**What I did to it:** every September from 2010 the members outside financials, real estate and utilities (for which Graham set other rules) with current assets on their balance sheet and a price are tested on their fiscal year before, between 286 and 375 companies a year. A criterion the statements don't reach back far enough to test counts as not met. Each group is held with equal weights from October to September, the last one to December 2025, and returns are compounded into returns per year. Monthly returns above 300% or below -95% are left out as price errors, and so are prices that stay exactly the same at two or more month-ends in a row, with the month after. The factor regressions set the monthly difference between each group and the average member against the six factors.

**Limits:** all returns are before costs and taxes. The test holds the members with statements and prices: 417 of the 500 members had a price in September 2010 and 504 of 504 in 2025, and of those, between 286 and 375 a year were outside financials, real estate and utilities. The test covers 15 years, because before 2010 the price data reaches back mostly for the members that survived, and Graham's twenty-year dividend test needs statements from 1990 for a sort in 2010. The plain t-values the text describes in words are 0.0 for the group of at least five minus the average member, 0.8 for the quality group and -0.2 for the price group. After the factors, what is left is 0.6% a year for the group of at least five, 1.5% for the quality group and 0.4% for the price group, none of them more than chance would give. The price group's exposure to the value factor is 0.43 and the quality group's to the profitability factor 0.31.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which calculates Graham's seven criteria from the statements ([Graham criteria docs](/projects/financetoolkit/docs/models/graham-criteria)) and reads the index members, the prices and Kenneth French's factors. The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Benjamin Graham, [The Intelligent Investor](https://openlibrary.org/books/OL23796800M){:target="_blank"} (Harper & Row, 1973), chapter 14 for the seven rules and how he applied them to the Dow. Robert Novy-Marx, [The Other Side of Value](https://doi.org/10.1016/j.jfineco.2013.01.003){:target="_blank"} (Journal of Financial Economics, 2013), on why profitable companies earned more. My own tests of Graham's other ideas and its neighbours: [net-net stocks](/articles/net-net-stocks-graham), [the magic formula](/articles/magic-formula-test) and [price to book](/articles/price-to-book-returns).

{% include ft-charts-script.html %}
