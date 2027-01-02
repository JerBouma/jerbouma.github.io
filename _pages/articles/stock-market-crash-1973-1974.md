---
title: "1973-1974 Stock Market Crash: Profits Rose, Shares Fell 48%"
date: 2033-01-04 15:00:00 +0100
last_modified_at: 2030-09-24
permalink: /articles/stock-market-crash-1973-1974
excerpt: "In 1973 and 1974 American shares lost almost half their value while the companies behind them kept earning more. After inflation, the loss took fourteen years to make good."
description: "The 1973-1974 stock market crash in data: the S&P 500 fell 48.2% while earnings rose 39.2%, the Nifty Fifty lost half, and after inflation the loss lasted until 1987."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "In 1972 American investors had a list of favourite shares that you were supposed to buy and never sell. Then came an oil embargo, a president who resigned and prices that would not stop rising."
cover:
  image: /assets/images/articles/stock-market-crash-1973-1974/cover.jpg
  alt: "Colour photograph of two office towers in lower Manhattan as dark silhouettes against a hazy orange sky, with the sun low behind them."
  credit: "Office buildings in lower Manhattan at sunset, May 1973, Chester Higgins Jr. for the Environmental Protection Agency's Documerica project, US National Archives, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:OFFICE_BUILDINGS_IN_LOWER_MANHATTAN_AT_SUNSET_-_NARA_-_548383.jpg"
  position: "50% 50%"
  creator: "Chester Higgins Jr."
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In January 1973 Richard Nixon had just started his second term as president, after a landslide win in November. The economy he governed had been through a strange couple of years. In the summer of 1971 he had stopped exchanging dollars for gold and frozen wages and prices, and the controls that followed were still in force in a looser form.[^gold] On Wall Street the mood was good. On 11 January the S&P 500, the index of the large American companies, closed at a record.

Less than two years later a large part of that value was gone, in a period in which the companies behind the index earned more than ever. This is the story of the shares everyone had wanted to own, and of why the loss lasted far longer than the fall itself.

## Fifty Shares Nobody Wanted to Sell

The favourites of the early 1970s were known as the Nifty Fifty: about 50 large growth companies such as IBM, Xerox, Polaroid, Coca-Cola, McDonald's and Walt Disney. Institutional investors held them as 'one-decision' stocks: you bought them and never had to think about selling.[^siegel] Their profits had grown year after year, and the reasoning was that for a company like that the price you pay hardly matters.

The market as a whole was not nearly as dear. A common way to judge that is to divide the price of the index by its average profits over the previous ten years, adjusted for inflation. Using ten years evens out good and bad ones. On that measure shares were dear in January 1973, though not at their dearest:

{% capture code_valuation %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Dividend", "P/E", "CAPE"]].astype(float)

# price divided by ten years of real earnings, and by twelve-month earnings
valuation = shiller.loc["1950-01":"1985-12", ["CAPE", "P/E"]]
at_record = shiller.loc["1973-01", ["CAPE", "P/E"]]
average_1881_1972 = shiller["CAPE"].loc["1881-01":"1972-12"].mean()
high_before = shiller["CAPE"].loc["1950-01":"1972-12"].agg(["max", "idxmax"])
dividend_yield = shiller["Dividend"].loc["1972-12"] / shiller["Price"].loc["1972-12"]

# the rise of the index from its low of 26 May 1970 to the record of 11 January 1973
toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
rise = sp500.loc["1973-01-11"] / sp500.loc["1970-05-26"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nf-valuation" src="/assets/data/article-charts.json" label="Cyclically adjusted price-to-earnings ratio and price-to-earnings ratio of US shares, 1950 to 1985" code=code_valuation mcp="According to Robert Shiller's US stock market data, what was the cyclically adjusted price-to-earnings ratio (CAPE) of the S&P Composite in January 1966, January 1973 and December 1974, and what was its average from 1881 to 1972?" %}

**The optimism sat in a short list of companies, far more than in the market as a whole.** Jeremy Siegel, who later went through the list kept by Morgan Guaranty Trust, found that at the end of 1972 these shares cost about 42 times their yearly earnings, more than twice as much for each dollar of profit as the index. Polaroid cost more than 90 times.

The favourites paid small dividends, so nearly all of what an investor hoped to earn had to come from growth that was still to happen, and from other investors who would go on paying for it.

## An Embargo, a Scandal and a Slow Slide

Through 1973 the Watergate scandal crept closer to the president, and share prices drifted lower. Then in October, during the Yom Kippur War and right after Nixon asked Congress for emergency aid to Israel, the Arab oil exporters stopped shipping oil to the United States.[^oil] The embargo and the production cuts that came with it nearly quadrupled the price of oil within three months. Petrol stations limited how much each customer could buy, and by the end of the year the American economy was in a recession that would last until the spring of 1975.[^nber] The index from the start of 1972 until the end of 1975:

{% capture code_fall %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2025-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

index = sp500.loc["1972-01-03":"1975-12-31"]

# the close at the end of each month up to December 2025, and the last close against the record
since_1972 = sp500.loc["1972-01-03":"2025-12-31"]
since_1972 = since_1972.groupby(since_1972.index.str[:7]).last()
times_record = sp500.loc["2025-12-31"] / sp500.loc["1973-01-11"]

# each close against the record of 11 January 1973, to the next record
below_record = (sp500 / sp500.loc["1973-01-11"] - 1).loc["1973-01-11":"1980-07-17"]
fall = sp500.loc["1974-10-03"] / sp500.loc["1973-01-11"] - 1
trading_days = days.index("1974-10-03") - days.index("1973-01-11")
first_20_percent = below_record[below_record <= -0.20].index[0]
years = sp500.groupby(sp500.index.str[:4]).last().pct_change().loc["1973":"1975"]

# every fall of 20% or more from a record close, with the years to the next record
highest = sp500.cummax()
falls = []
start, below = 0, False
for position, level in enumerate(sp500.to_numpy()):
    if level >= highest.iloc[position]:
        if below:
            low = int(sp500.iloc[start : position + 1].to_numpy().argmin()) + start
            if sp500.iloc[low] / sp500.iloc[start] - 1 <= -0.20:
                falls.append({"Record": days[start], "Low": days[low], "Next record": days[position],
                              "Fall": sp500.iloc[low] / sp500.iloc[start] - 1,
                              "Years from record to record": (pd.Timestamp(days[position]) - pd.Timestamp(days[start])).days / 365.25})
        start, below = position, False
    else:
        below = True
falls = pd.DataFrame(falls)
```
{% endcapture %}
{% include ft-chart.html id="nf-fall" src="/assets/data/article-charts.json" label="Daily close of the S&P 500, 1972 to 1975, its distance to the record close of 11 January 1973 until the next record in July 1980, and its monthly close from 1972 to 2025" code=code_fall mcp="What was the largest drawdown of the S&P 500 (^GSPC) between 11 January 1973 and 31 December 1975, on which date was its low, on which date did it first close above its close of 11 January 1973 again, and what was its close on 31 December 2025?" %}

**There was no single day of panic, only month after month of lower prices for almost two years.** By late November the index was a fifth below its record, and it kept falling through 1974. That August Nixon resigned over Watergate. The low came in early October 1974, almost half below the record, after which prices rose quickly for a few months.

The way back took far longer than the way down. The index did not close above its record of January 1973 until July 1980, seven and a half years later. The drawdown, how far a price stands below its highest earlier level, shows exactly that wait, and it is [what volatility leaves out of a fall that runs over years](/articles/risk-exposure-major-indices-finance-toolkit).

The index did climb far past that level in the end. It closed 2025 at about 57 times its record of January 1973. Prices in the shops had risen more than sevenfold over the same years, so after inflation it stood at about seven and a half times its level of January 1973.

## The Favourites Fell With Everyone Else

The idea behind the one-decision stocks was that quality would protect you. The long fall, a bear market in the jargon, put that to the test. These are the 21 shares that kept the same stock market listing:

{% capture code_shares %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

tickers = ["DIS", "AXP", "KO", "MCD", "PEP", "XRX", "BAX", "BMY", "GE", "IFF", "IBM",
           "PFE", "MRK", "MMM", "MO", "PG", "JNJ", "TXN", "HAL", "LLY", "SLB"]

companies = Toolkit(tickers, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-01", end_date="1982-12-31", benchmark_ticker=None)

shares = companies.get_historical_data()["Close"].astype(float)
shares.index = shares.index.astype(str)
shares = shares[tickers].ffill()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1972-12-01", end_date="1982-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)

# from the record close of the index to its lowest close
change = (shares.loc["1974-10-03"] / shares.loc["1973-01-11"] - 1).sort_values()
index_change = sp500.loc["1974-10-03"] / sp500.loc["1973-01-11"] - 1
summary = {"mean": change.mean(), "median": change.median(), "fell more than the index": (change < index_change).sum()}

# an equal amount in each share on 11 January 1973, never traded, next to the index
held = (shares.loc["1973-01-11":"1982-12-31"] / shares.loc["1973-01-11"]).mean(axis=1) * 100
basket = pd.DataFrame({"21 shares": held, "S&P 500": sp500.loc["1973-01-11":"1982-12-31"] / sp500.loc["1973-01-11"] * 100}).dropna()
lowest = basket.agg(["min", "idxmin"])
below_start_in_1982 = (shares.loc["1982-12-31"] < shares.loc["1973-01-11"]).sum()
```
{% endcapture %}
{% include ft-chart.html id="nf-shares" src="/assets/data/article-charts.json" label="Change in the price of 21 Nifty Fifty shares and the S&P 500 between 11 January 1973 and 3 October 1974, and the shares held in equal amounts until the end of 1982" code=code_shares mcp="How much did the share prices of Walt Disney (DIS), Coca-Cola (KO), McDonald's (MCD), IBM and Xerox (XRX) and the S&P 500 (^GSPC) change between their closes of 11 January 1973 and 3 October 1974?" %}

**Owning some of the best companies in America did not protect anyone from the fall.** Walt Disney lost about four fifths of its value. American Express, Coca-Cola, McDonald's and PepsiCo each lost about two thirds to three quarters. On average the 21 fell slightly further than the index. The one that held up best was the oil service company Schlumberger, which is easy to understand with oil at its new price.

Someone who held equal amounts of all 21 and did nothing was back where they started in the summer of 1980, in the same month as the index. Some names never did make it back in that decade: at the end of 1982 Xerox was still three quarters below its price of January 1973. Siegel followed the whole list to 1998 and found that it had nearly matched the S&P 500 over those 26 years.[^siegel] In hindsight, the group as a whole was worth roughly what had been paid for it, even if many of the single names were not.

## Profits Grew, but Investors Paid Less for Them

The unusual part of this fall is that the companies were doing well. A share price is the profit per share multiplied by what investors pay for each dollar of that profit, known as the price-to-earnings ratio or the multiple. A fall can therefore be split into those two parts. Between the record and the autumn of 1974 the two went opposite ways:

{% capture code_split %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "Consumer Price Index", "Long Interest Rate", "P/E"]].astype(float)

# price, twelve-month earnings and their ratio, with January 1973 at 100
parts = shiller.loc["1973-01":"1976-12", ["Price", "Earnings", "P/E"]]
indexed = parts / parts.loc["1973-01"] * 100
split = parts.loc["1974-09"] / parts.loc["1973-01"] - 1

# earnings after consumer prices, and the fall in earnings that followed
real_earnings = shiller["Earnings"] / shiller["Consumer Price Index"]
real_change = real_earnings.loc["1974-09"] / real_earnings.loc["1973-01"] - 1
after_peak = shiller["Earnings"].loc["1975-09"] / shiller["Earnings"].loc["1974-09"] - 1

# inflation over twelve months, the 10-year bond yield and the earnings yield of shares
rates = pd.DataFrame({
    "Inflation": shiller["Consumer Price Index"].pct_change(12),
    "Bond yield": shiller["Long Interest Rate"],
    "Earnings yield": 1 / shiller["P/E"],
}).loc["1968-01":"1982-12"]
```
{% endcapture %}
{% include ft-chart.html id="nf-split" src="/assets/data/article-charts.json" label="Price, earnings and price-to-earnings ratio of US shares from January 1973 to December 1976, and US inflation, the 10-year bond yield and the earnings yield of shares from 1968 to 1982" code=code_split mcp="According to Robert Shiller's US stock market data, what were the price, the twelve-month earnings per share and the price-to-earnings ratio of the S&P Composite in January 1973 and in September 1974?" %}

**Profits per share rose by about two fifths, and investors paid less than half as much for each dollar of them.** The whole fall, and more, came from the multiple.

Inflation is the usual explanation. The wage and price controls had slowed the rise in prices only for a while, and with oil on top of it, consumer prices were rising by more than 12% a year by late 1974.[^inflation] Bonds paid more to keep up, and investors wanted a far higher return on shares as well, which means a lower price for the same profits. Gerald Ford, who took over from Nixon, called inflation public enemy number one and launched a campaign called Whip Inflation Now, which asked Americans to spend less and save more. The Federal Reserve's own history calls it a failure.[^inflation]

Why investors demanded that much more is still argued about. Franco Modigliani and Richard Cohn argued in 1979 that it was a mistake: profits tend to grow along with inflation, but investors judged them against interest rates that already had inflation built in, and so priced shares too low.[^mc] Others see the low multiples as fair payment for the risks of that decade. The data shows the timing, with the multiple falling as inflation rose, and it can't tell those two explanations apart. The profits did give way in the end, when the recession reached the accounts in the year after the low, but by then share prices were already well on their way up.

## Inflation Took the Rest

Inflation did more damage than the fall itself. Each year of high inflation took another slice of what the money was worth:

{% capture code_real %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Consumer Price Index", "Real Price", "Real Total Return Price"]].astype(float)

# price, price after consumer prices and the same with dividends reinvested, against January 1973
since_1973 = shiller.loc["1973-01":"1992-12", ["Price", "Real Price", "Real Total Return Price"]]
since_1973 = since_1973 / since_1973.loc["1973-01"] - 1
lowest = since_1973.agg(["min", "idxmin"])
first_above = since_1973.iloc[1:].apply(lambda column: column[column > 0].index[0])
last_below = since_1973.apply(lambda column: column[column < 0].index[-1])

consumer_prices = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].loc["1973-01"]
```
{% endcapture %}
{% include ft-chart.html id="nf-real" src="/assets/data/article-charts.json" label="US shares as a percentage above or below their level of January 1973, in dollars, adjusted for consumer prices, and adjusted with dividends reinvested, 1973 to 1992" code=code_real mcp="According to Robert Shiller's US stock market data, how far did the real price of the S&P Composite fall between January 1973 and December 1974 and between January 1973 and July 1982, and in which month was it first above its level of January 1973 again?" %}

**In 1980 the index was back at its old level in dollars, while its buying power was still about half of what it had been.** Measured after inflation, it kept falling long after the bear market was over, until it stood about three fifths below the start in the summer of 1982, when prices in the shops were more than twice as high as in 1973. By then the Federal Reserve under Paul Volcker had pushed interest rates high enough to bring inflation down, at the cost of two recessions, and that August the long rise of the 1980s began.

Dividends softened it. An investor who reinvested every dividend was back at the buying power of the start in 1985, twelve years after the record. On the price alone, without dividends, it took until 1987, and the crash of that October pushed it below that level once more for a few years.

## Then and Now: After 2000 the Loss Came From Profits

The fall that looks most like it in size came after the internet bubble burst in 2000. The S&P 500 again lost about half from its record, over two and a half years instead of less than two. In their first years the two falls ran a similar course:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1927-12-30", end_date="2024-12-31", benchmark_ticker=None)

sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
sp500.index = sp500.index.astype(str)
days = list(sp500.index)

# the change since each record close, by trading day
paths = {}
for label, record in (("1973", "1973-01-11"), ("2000", "2000-03-24")):
    position = days.index(record)
    paths[label] = pd.Series((sp500.iloc[position : position + 701] / sp500.iloc[position] - 1).to_numpy())
paths = pd.DataFrame(paths)
lowest = paths.agg(["min", "idxmin"])

# the real price and the twelve-month earnings over the 180 months after each monthly high
economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller[["Price", "Earnings", "Consumer Price Index", "Real Price", "P/E", "CAPE"]].astype(float)
months = list(shiller.index)

after = {}
for label, month in (("1973", "1973-01"), ("2000", "2000-08")):
    position = months.index(month)
    after[f"Real price {label}"] = (shiller["Real Price"].iloc[position : position + 181] / shiller["Real Price"].iloc[position] - 1).to_numpy()
    after[f"Earnings {label}"] = (shiller["Earnings"].iloc[position : position + 181] / shiller["Earnings"].iloc[position] * 100).to_numpy()
after = pd.DataFrame(after)
months_to_recover = {label: int((after[f"Real price {label}"].iloc[1:] > 0).idxmax()) for label in ("1973", "2000")}

# the fall from August 2000 to February 2003 split into earnings and the multiple
split_2000 = shiller.loc["2003-02", ["Price", "Earnings", "P/E"]] / shiller.loc["2000-08", ["Price", "Earnings", "P/E"]] - 1
consumer_prices = shiller["Consumer Price Index"].loc["2003-02"] / shiller["Consumer Price Index"].loc["2000-08"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nf-then-now" src="/assets/data/article-charts.json" label="The S&P 500 after its record closes of 11 January 1973 and 24 March 2000, with its price after inflation and its earnings after each" code=code_then_now mcp="How far did the S&P 500 (^GSPC) fall from its record close of 24 March 2000 to its low of 9 October 2002, and how does that compare with its fall from 11 January 1973 to 3 October 1974?" %}

**The fall of 2000 came from the profits, where the fall of 1973 came from the price paid for them.** In the two and a half years after August 2000 the profits per share of the index fell by almost half, and investors paid about the same multiple for what was left. Inflation hardly played a part this time. Shares had also been far more expensive at the start. In 2000 the high prices were spread across the technology part of the market, while in 1972 they had sat in one short list.

After inflation the two took about equally long. Both needed about fourteen years before the index was back to the buying power it had at the old high, and after 2000 the financial crisis of 2008 came in between. Two episodes are a small sample, so I would not call it a rule. What I would take from it is to look at which route a fall is taking. The price-to-earnings ratio, read next to inflation and bond yields, shows whether investors are paying less for the same profits, as in 1974. The profits per share show whether the companies are earning less, as in 2002. Next to that, a fall that runs over years is best read after inflation.

[^gold]: [Federal Reserve History, Nixon ends convertibility of US dollars to gold and announces wage/price controls](https://www.federalreservehistory.org/essays/gold-convertibility-ends){:target="_blank"}
[^siegel]: [Jeremy Siegel, Valuing Growth Stocks: Revisiting the Nifty Fifty, AAII Journal, October 1998](https://www.aaii.com/journal/article/valuing-growth-stocks-revisiting-the-nifty-fifty){:target="_blank"}
[^oil]: [Federal Reserve History, Oil shock of 1973-74](https://www.federalreservehistory.org/essays/oil-shock-of-1973-74){:target="_blank"}
[^nber]: [NBER, US business cycle expansions and contractions](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions){:target="_blank"}
[^inflation]: [Federal Reserve History, The Great Inflation](https://www.federalreservehistory.org/essays/great-inflation){:target="_blank"}
[^mc]: [Franco Modigliani and Richard Cohn, Inflation, Rational Valuation and the Market, Financial Analysts Journal, 1979](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"}

### Data and method

**Source:** the daily closes of the S&P 500 from 30 December 1927 to 31 December 2024, and up to 31 December 2025 for the third tab of the second chart, from S&P Dow Jones Indices via FinancialModelingPrep, and the daily closing prices of 21 shares from 1 December 1972 to 31 December 1982 from the same provider. Robert Shiller's [US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, monthly, 1881 to 2015, and December 2025 for the comparison in the note of the second chart: price, earnings, dividends, consumer prices, the 10-year government bond yield, the real price, the real total return price and the cyclically adjusted price-to-earnings ratio. The valuation of the Nifty Fifty, its dividend yield and its return to 1998 come from Jeremy Siegel's study in the sources.

**How the series is built:** the S&P 500 is a price index without dividends. Shiller's price is the average of the daily closes in a month, his earnings and dividends are those of the previous twelve months, interpolated between quarterly figures, and his ten-year ratio divides the real price by the average real earnings of the previous ten years. His real total return price reinvests the dividends every month. The share prices are adjusted for later share splits and leave out dividends. The third tab of the second chart takes the last close of each month.

**What I did to it:** a fall is counted from a record close to the lowest close before the next record. The 21 shares are the Nifty Fifty names for which the provider has a daily history under the same listing from 1972: Walt Disney, American Express, Coca-Cola, McDonald's, PepsiCo, Xerox, Baxter, Bristol-Myers, General Electric, International Flavors & Fragrances, IBM, Pfizer, Merck, 3M, Philip Morris, Procter & Gamble, Johnson & Johnson, Texas Instruments, Halliburton, Eli Lilly and Schlumberger. Their average is a plain average, and the held portfolio puts an equal amount in each on 11 January 1973 and never trades. Inflation is the change in consumer prices over twelve months, and the earnings yield is the inverse of the price-to-earnings ratio. In the last chart month 0 is the month with the highest monthly average price, January 1973 and August 2000, which for 2000 is five months after the daily record.

**Limits:** there was never an official Nifty Fifty list, and the 21 shares are the ones that kept their listing, so the companies that did worst afterwards are missing. Monthly averages show smaller falls than daily closes: 43.4% against 48.2% for 1973 to 1974. The return with dividends leaves out taxes and costs. The split into earnings and multiple is an accounting identity and says nothing about cause, and the link with inflation rests on timing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jeremy Siegel, "[Valuing Growth Stocks: Revisiting the Nifty Fifty](https://www.aaii.com/journal/article/valuing-growth-stocks-revisiting-the-nifty-fifty){:target="_blank"}" (AAII Journal, 1998), which follows the 50 shares from December 1972 to August 1998 and asks what price each was worth in hindsight. Franco Modigliani and Richard Cohn, "[Inflation, Rational Valuation and the Market](https://doi.org/10.2469/faj.v35.n2.24){:target="_blank"}" (Financial Analysts Journal, 1979), which argues that investors undervalued shares in the 1970s by discounting real earnings at nominal interest rates. Eugene Fama and William Schwert, "[Asset Returns and Inflation](https://doi.org/10.1016/0304-405X(77)90014-9){:target="_blank"}" (Journal of Financial Economics, 1977), which measures how poorly shares did as a hedge against inflation.

{% include ft-charts-script.html %}
