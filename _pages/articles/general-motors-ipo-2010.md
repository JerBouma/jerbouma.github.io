---
title: "GM's 2010 IPO: A $20 Billion Sale, Then Years Below $33"
seo_title: "General Motors' 2010 IPO After Bankruptcy: Shares and Profits"
date: 2031-05-20 15:00:00 +0200
last_modified_at: 2032-01-13
permalink: /articles/general-motors-ipo-2010
excerpt: "Seventeen months after its bankruptcy, General Motors sold shares at $33 in one of the largest stock market listings in US history. Twenty months later they were down 43%, and by the end of 2025 they had risen about 150% against almost 500% for the S&P 500."
description: "General Motors after bankruptcy: the 2010 IPO at $33, the Treasury's exit at a $10 billion loss, profits, buybacks and a share price that lagged the S&P 500."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the summer of 2009 General Motors came out of bankruptcy owned mostly by the US government. Little more than a year later it was back on the stock market, and investors queued for its shares."
cover:
  image: /assets/images/articles/general-motors-ipo-2010/cover.jpg
  alt: "A worker in a checked shirt bends over the bare chassis of a car on an assembly line, with the engine and wheels in place but no body, in a factory hall with tyres stacked on racks behind him."
  credit: "Installing the transmission on the Cadillac assembly line in Detroit, photo by Joe Clark, June 1973, US National Archives, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:INSTALLING_TRANSMISSION_ON_THE_CADILLAC_ASSEMBLY_LINE_-_NARA_-_549720.jpg"
  position: "50% 55%"
  creator: "Joe Clark"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the evening of 17 November 2010 General Motors priced its new shares at $33, at the top of a range it had raised the day before. Together with a block of preferred shares, the sale brought in more than $20 billion, one of the largest stock market listings in American history.[^ipoprice] Seventeen months earlier the same company had filed for bankruptcy.

What did the bankruptcy change, and did the investors who bought in 2010 get their money's worth? The bankruptcy wiped out the old shareholders and left most of the debts behind, so the new GM started out with a clean balance sheet and made money almost every year. The shares did far less well than the company: from the listing to the end of 2025 they rose by about 150%, while the S&P 500 rose by almost 500%. For anyone who looks at a company coming out of bankruptcy, GM shows that a clean balance sheet changes the risk of a business more than its value. The figures are GM's yearly accounts from 2008 to 2025 and its share price against the S&P 500 from the listing to the end of 2025.

## Forty Days That Wiped Out the Debts

By the end of 2008 General Motors was running out of cash. Car sales in the United States had collapsed in the financial crisis, and GM carried decades of pension and healthcare promises to its workers and retirees on top of its debts. In December 2008 the Bush administration lent it money from the bank rescue fund, and in the spring of 2009 the Obama administration's car task force pushed out its chief executive, Rick Wagoner, and asked for a deeper restructuring. Ford, which had borrowed heavily in 2006 while it still could, [came through without a bailout](/articles/ford-2006-loan).

On 1 June 2009 GM filed for Chapter 11, the part of American bankruptcy law that lets a company keep running while its debts are sorted out. GM's bankruptcy was a sale: a new company bought the brands, factories and contracts worth keeping, and the old one, renamed Motors Liquidation Company, kept most of the debts and the plants that were to close. The new General Motors left bankruptcy on 10 July 2009, forty days later. The US Treasury owned most of it, and the rest went to the trust that pays the healthcare of retired union workers, the Canadian and Ontario governments and the bondholders of the old GM. The old shareholders got nothing.

The old company went in owing far more than it owned, and the new one came out with money of its own:

{% capture code_balance %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2012-12-31", enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total equity and total debt at the end of each year in billions of dollars, 2008 to 2012
equity_and_debt = (balance[["Total Equity", "Total Debt"]] / 1e9).loc["2008":"2012"]
```
{% endcapture %}
{% include ft-chart.html id="gmi-balance" src="/assets/data/article-charts.json" label="Total equity and total debt of General Motors at the end of each year in billions of dollars, 2008 to 2012" code=code_balance mcp="What were the total equity and total debt of General Motors (GM) at the end of each year from 2008 to 2012, from FinancialModelingPrep?" %}

**At the end of 2008 the old GM owed about $85 billion more than it owned; a year later the new GM had $22 billion of equity.** Its debt had fallen to about a third. Next to that, the new company had fewer brands, fewer plants and a healthcare fund for retirees that the union trust took over. For an investor, that is what the bankruptcy did. The car business that came out of it was much the same one, and the claims on it had been rewritten.

## Back on the Market, Then Below the Offer Price

The listing was the government's way out. With the shares it sold in the offering, the Treasury's stake fell from about three fifths of GM to about a third.[^ipo] The day after, the shares closed at $34.19, a little above the offer price.

The good start lasted only a few months:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-11-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["GM", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# GM = 100 at its offer price of $33, the S&P 500 = 100 at its close on 17 November 2010
gm = close["GM"].loc["2010-11-18":] / 33 * 100
sp500 = close["Benchmark"].loc["2010-11-18":] / close.loc["2010-11-17", "Benchmark"] * 100
to_2013 = gm.loc[:"2013-12-31"], sp500.loc[:"2013-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="gmi-price" src="/assets/data/article-charts.json" label="Share price of General Motors against the S&P 500 with the offer price of $33 and the S&P 500 of 17 November 2010 set to 100, 2010 to 2013 and 2010 to 2025" code=code_price mcp="What were the closing prices of General Motors (GM) and the S&P 500 (^GSPC) on 17 November 2010, 25 July 2012, 9 December 2013 and at the end of each year from 2010 to 2025, from FinancialModelingPrep?" %}

**On 25 July 2012 GM closed at $18.80, 43% below the price at which it had listed.** Investors worried about Europe, where GM lost money with Opel every year, and about how many shares the Treasury still had to sell. The shares only got back above $33 in May 2013.

The Treasury kept selling all the same, and it sold its last shares on 9 December 2013, about $10 billion short of what it had put in.[^exit][^cnbc] On that day the investors who had bought in the listing were about a quarter up, while the S&P 500 had risen by more than half.

## Profits That Investors Paid Little For

Apart from 2017, the year it sold Opel and wrote down its tax assets after the US tax reform, the new GM made a profit every year. From 2010 to 2025 it earned about $6 billion in an average year, on revenue of $120 to $190 billion:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# net income and revenue in billions of dollars, 2010 to 2025
profit = (income[["Net Income", "Revenue"]] / 1e9).loc["2010":"2025"]

# 2017 is left out of the chart: the database figure does not match GM's reported loss
profit.loc["2017", "Net Income"] = float("nan")
```
{% endcapture %}
{% include ft-chart.html id="gmi-profit" src="/assets/data/article-charts.json" label="Net income and revenue of General Motors in billions of dollars, 2010 to 2025" code=code_profit mcp="What were the revenue and net income of General Motors (GM) for each year from 2010 to 2025, from FinancialModelingPrep?" %}

**For most of these years the market valued GM at less than ten times its profit of the year.** For a company that made a profit in almost every year, that is a low price, and it says more about the industry than about GM. Car sales follow the economy, a new model or a switch to electric cars costs billions before it sells a single car, and the big American carmakers have a long record of losing money in recessions. My reading is that investors priced GM as a business whose profits would not last, even while they did.

The balance sheet also grew a second kind of debt. In 2010 GM bought a car lender, AmeriCredit, and built it into GM Financial, which lends to the buyers of its cars. Its borrowing explains most of the rise in total debt from about $11 billion in 2010 to $130 billion in 2025. That is the borrowing of a lender, backed by the car loans it makes, and it makes GM's accounts harder to read than those of a carmaker without a bank of its own.

In 2025 GM earned about $3 billion, less than half of what it made in 2024, and at the end of that year its shares stood at about two and a half times the offer price of 2010.

## Buying Back the Shares the State Had Sold

With profits coming in and its shares cheap, GM began to buy them back. The first large programme came in 2015, after an investor pushed for one, and the largest in late 2023, a $10 billion buyback announced after a strike by the union had ended:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# weighted average diluted shares in millions, 2010 to 2025
shares = (income["Weighted Average Shares Diluted"] / 1e6).loc["2010":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="gmi-shares" src="/assets/data/article-charts.json" label="Weighted average diluted shares of General Motors in millions, 2010 to 2025" code=code_shares mcp="What was the weighted average number of diluted shares of General Motors (GM) for each year from 2010 to 2025, from FinancialModelingPrep?" %}

**From 2014 to 2025 the number of GM shares fell by more than 40%, from about 1.7 billion to under 1 billion.** Profit in 2023 was about the same as in 2015, but it was split over about a sixth fewer shares, so each share earned more. A buyback at a low price helps the shareholders who stay. It also means that the company's cash went to its own shares rather than to its factories, at a time when it was spending heavily on electric cars.

## Then and Now: Hertz

Hertz, the car rental company, filed for Chapter 11 in May 2020, when the pandemic emptied the airports and its fleet of cars lost value. Unlike GM's old shareholders, those of Hertz got money out of the bankruptcy when it ended in the summer of 2021, because used car prices had soared in the meantime and the company was worth more than its debts. Its new owners brought the shares back to Nasdaq on 9 November 2021, selling part of their own at $29 each.[^hertz][^fortune] On the first day they closed below that price.

Investors who bought at $29 lost money almost from the start, while the market rose:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HTZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-11-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["HTZ", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# Hertz = 100 at its listing price of $29, the S&P 500 = 100 at its close on 8 November 2021
hertz = close["HTZ"].loc["2021-11-09":] / 29 * 100
sp500 = close["Benchmark"].loc["2021-11-09":] / close.loc["2021-11-08", "Benchmark"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gmi-then-now" src="/assets/data/article-charts.json" label="Share price of Hertz against the S&P 500 with the listing price of $29 and the S&P 500 of 8 November 2021 set to 100, to 31 December 2025" code=code_then_now mcp="What were the closing prices of Hertz (HTZ) and the S&P 500 (^GSPC) on 8 and 9 November 2021 and at the end of each year from 2021 to 2025, from FinancialModelingPrep?" %}

**At the end of 2025 Hertz shares stood at $5.14, more than 80% below the price at which they had listed, while the S&P 500 had risen by almost half.** A large order for electric cars turned into a loss when their resale value fell and repairs proved expensive, and in 2024 Hertz lost about $2.9 billion. As at GM, the price paid at the listing assumed that the good years would last.

For a company that comes back to the stock market after bankruptcy, the figures I would watch are the share of the company that its sellers still hold, which tells how many shares are still to come, and profit across a full cycle rather than in the first good year. GM's investors of 2010 got a sound company, and the S&P 500 left them far behind all the same.

[^ipoprice]: [Renaissance Capital, "General Motors prices IPO at $33; high end of revised range", 17 November 2010](https://www.renaissancecapital.com/IPO-Center/News/8697/General-Motors-prices-IPO-at-33){:target="_blank"}
[^ipo]: [US Treasury, "Treasury Announces Pricing of Public Offering of General Motors Common Stock", 17 November 2010](https://home.treasury.gov/news/press-releases/tg959){:target="_blank"}
[^exit]: [US Treasury, "Treasury Sells Final Shares of GM Common Stock", 9 December 2013](https://home.treasury.gov/news/press-releases/jl2236){:target="_blank"}
[^cnbc]: [CNBC, "Government sells the last of its GM stake: Treasury", 9 December 2013](https://www.cnbc.com/2013/12/09/government-sells-the-last-of-its-gm-stake-treasury.html){:target="_blank"}
[^hertz]: [Hertz Global Holdings and The Hertz Corporation, Form 10-K for 2021](https://www.sec.gov/Archives/edgar/data/1657853/000165785322000012/htz-20211231.htm){:target="_blank"}
[^fortune]: [Fortune, "Tom Brady tweets 'to the moooooon' as Hertz prepares to go public again", 9 November 2021](https://fortune.com/2021/11/09/tom-brady-tweets-to-the-moooooon-as-hertz-prepares-to-go-public-again/){:target="_blank"}

### Data and method

**Source:** the yearly accounts of General Motors for 2008 to 2025 and of Hertz for 2019 to 2025, and the daily closing prices of GM from 18 November 2010, of Hertz from 9 November 2021 and of the S&P 500 (^GSPC), all to 31 December 2025, are from FinancialModelingPrep. The bankruptcy, the listing, the Treasury's sales and Hertz's listing follow the sources above: the Treasury owned 60.8% of the new GM, sold about 359 million shares in the listing and recovered about $39 billion of the $49.5 billion it had put in.

**How the series is built:** GM's fiscal year is the calendar year. The accounts for 2008 are those of the old General Motors and from 2009 those of the company that bought its business on 10 July 2009; net income for 2009 ($104.7 billion) is dominated by the gain from the bankruptcy and is left out of the charts. For 2017 FinancialModelingPrep shows a net income of $0.02 billion, while GM reported a net loss of about $3.9 billion including the loss on Opel; the article does not use the 2017 figure. Total debt includes the borrowing of GM Financial and leaves out pension obligations. Shares are the weighted average number of diluted shares for the year.

**What I did to it:** GM is set to 100 at its offer price of $33 and the S&P 500 at its close of 17 November 2010 (1,178.6), the day the price was set; Hertz at its listing price of $29 and the S&P 500 at its close of 8 November 2021. All prices are without dividends. The price charts show the last close of each week, plus GM's low of 25 July 2012; the numbers in the text come from daily closes. GM closed below $33 on about 72% of trading days from its listing to the end of 2013. At the end of 2025 GM stood at 246.4 and the S&P 500 at 580.8; Hertz at 17.7 and the S&P 500 at 145.6. The price-to-earnings ratios are the closing price at the end of each year divided by that year's diluted earnings per share, between 4.4 and 9.9 in eleven of the fifteen years from 2010 to 2025 without 2017. Diluted shares fell from 1,687 million in 2014 to 973 million in 2025.

**Limits:** a share price moves with the market and the industry as much as with the company's own news, so the chart shows how investors fared, not what caused each move. Prices without dividends understate GM's return from 2014, when it began to pay one, and the S&P 500's over the whole period. The fall in the share count is a weighted average for each year, so it lags the buybacks.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Austan Goolsbee and Alan Krueger (2015), "[A Retrospective Look at Rescuing and Restructuring General Motors and Chrysler](https://www.nber.org/papers/w21000){:target="_blank"}", Journal of Economic Perspectives 29(2), by two economists who took part in the decisions; and Allan Eberhart, Edward Altman and Reena Aggarwal (1999), "[The Equity Performance of Firms Emerging from Bankruptcy](https://ideas.repec.org/a/bla/jfinan/v54y1999i5p1855-1868.html){:target="_blank"}", Journal of Finance 54(5), on how the shares of 131 companies did after they left Chapter 11.

{% include ft-charts-script.html %}
