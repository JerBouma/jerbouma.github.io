---
title: "Exxon Valdez: The Shares Fell 6% and Were Back in a Month"
seo_title: "Exxon Valdez 1989: What the Oil Spill Did to Exxon's Stock"
date: 2027-03-23 15:00:00 +0100
last_modified_at: 2027-03-23
permalink: /articles/exxon-valdez-1989
excerpt: "In 1989 a tanker tore open on a reef in Alaska and covered a wild coast in oil. Exxon's shareholders were over it within weeks, and the fishermen of the sound waited almost twenty years for the courts."
description: "The Exxon Valdez oil spill of 1989 in numbers: Exxon's shares fell at most 6.2% and were back in 20 trading days, while 1989 net income fell 33% to $3.51 billion."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A tanker ran aground in Alaska on the night before Good Friday. The oil, the anger and the lawsuits that followed reached investors in New York in a very different way than they reached the fishing towns on the coast."
cover:
  image: /assets/images/articles/exxon-valdez-1989/cover.jpg
  alt: "Aerial view of the grounded tanker Exxon Valdez with a second tanker moored alongside, surrounded by a grey sheen of oil and a line of floating boom on the water."
  credit: "Aerial view of the Exxon Valdez oil spill, Exxon Valdez Oil Spill Trustee Council, 1989, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Exxon_Valdez_Aerial.jpg"
  position: "50% 50%"
  creator: "Exxon Valdez Oil Spill Trustee Council"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the late evening of 23 March 1989 the Exxon Valdez left the port of Valdez in Alaska, where the pipeline from the northern oil fields ends, with its tanks full of crude for the rest of the United States. There was ice in the shipping lane, so the captain steered around it, which was a normal thing to do. He then went down to his cabin and left the third mate to turn the ship back. [The turn came too late](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"}, and shortly after midnight, on Good Friday, the tanker ran onto Bligh Reef and tore open.

About 11 million gallons of oil ran into Prince William Sound, a remote stretch of sea and islands where the towns depended on fishing. It was the largest spill the country had seen. Exxon was the largest energy company in the country, and everybody could see that it would have to pay. What nobody could say was how much, or for how long. This is the story of how investors dealt with that question, and of how long the answer took for the people on the coast.

## Nobody Was Ready for the Oil

The first days went badly. A [report to President Bush](https://www.epa.gov/archive/epa/aboutepa/exxon-valdez-oil-spill-report-president-executive-summary.html){:target="_blank"} concluded two months later that getting equipment to the ship had been unreasonably slow, and that the equipment couldn't cope once it was there. It blamed more than one party: Exxon, the company that ran the pipeline terminal, the state of Alaska and the federal government had all been unprepared for a spill of this size. Meanwhile the slick spread along the coast, and an estimated [250,000 seabirds](https://darrp.noaa.gov/oil-spills/exxon-valdez){:target="_blank"} died, next to thousands of sea otters and the eggs of salmon and herring.

**The anger at Exxon spread far beyond Alaska.**

The captain, Joseph Hazelwood, had been treated for alcohol abuse, and [his superiors knew it](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"}. Whether he was drunk that night was disputed, and a criminal court later [acquitted him of that charge](https://www.insurancejournal.com/news/national/2008/02/27/87711.htm){:target="_blank"}. Environmental groups called for a boycott, and [thousands of customers sent back their Exxon credit cards](https://multinationalmonitor.org/hyper/issues/1989/05/front.html){:target="_blank"}. Some of the owners were angry as well. Large public pension funds, those of New York City among them, pressed the company until it agreed to [appoint an environmentalist to its board](https://www.csmonitor.com/1989/0623/fexo.html){:target="_blank"}. At the annual meeting in May a speaker said that shareholders would be willing to give something up for a better clean-up, and others in the room shouted "No! No!".

## Investors Had a Long Weekend to Think

The New York Stock Exchange is closed on Good Friday, so investors had three days to read the news before they could sell. Exxon's share price and the S&P 500, the index of large American companies, in the months around the spill:

{% capture code_spill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-01-01", end_date="1989-06-30", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

history = toolkit.get_historical_data()
prices = history["Close"]
prices.index = prices.index.astype(str)

# both set to 100 on the last close before the spill, 24 March 1989 was Good Friday
rebased = prices.loc["1989-03-01":] / prices.loc["1989-03-23"] * 100
lowest = rebased["XOM"].loc["1989-03-23":].agg(["min", "idxmin"])
first_close_back = rebased.loc["1989-03-28":][rebased.loc["1989-03-28":, "XOM"] >= 100].index[0]

# shares traded per day, in the shares that exist after the splits of 1997 and 2001
volume = history["Volume"]["XOM"]
volume.index = volume.index.astype(str)
busiest_day = volume.loc["1989-03-27":"1989-04-07"].max() / volume.loc["1989-01-03":"1989-03-23"].median()

# market value lost at the low: 1,281 million shares of 1989, four shares after the splits of 1997 and 2001
value_lost = (prices.loc["1989-03-23", "XOM"] - prices.loc["1989-04-11", "XOM"]) * 4 * 1_281_000_000
```
{% endcapture %}
{% include ft-chart.html id="xv-spill" src="/assets/data/article-charts.json" label="Share price of Exxon and the S&P 500, daily closing prices with 23 March 1989 set to 100, and shares of Exxon traded per day, 1 March to 30 June 1989" code=code_spill mcp="What were the daily closing prices and the daily volume of Exxon (XOM) and the S&P 500 (^GSPC) from 1 March to 30 June 1989, and how far below its close of 23 March 1989 did Exxon close at its lowest?" %}

**On the first day of trading the shares closed exactly where they had been before the spill.**

What followed was a slow slide of a few weeks, without a rush for the exit, and it ended about 6% lower. By the third week of April the loss was made good. That flatters Exxon a little, because the rest of the market was rising and the shares lagged behind it well into the summer.

Why so calm? [Patten and Nance (1998)](https://bearworks.missouristate.edu/articles-cob/1176){:target="_blank"} found that the shares of other oil companies did better than the market in the weeks after the spill. My reading is that investors saw an accident that would cost Exxon money once, and a worry about supply for the whole industry, which supports the price of the oil that Exxon sells. The share prices fit with that, but they can't prove it.

## The Bill Arrived Over the Summer

The clean-up of the beaches went on for months, and in July Exxon told its shareholders what that did to the accounts: [most of the profit of the second quarter was gone](https://www.upi.com/Archives/1989/07/25/Exxon-to-write-off-nearly-400-million-in-spill-costs/5038617342400/){:target="_blank"}. Early the next year, in the same week that a grand jury [charged the company with crimes](https://www.ogj.com/general-interest/hse/article/17213920/exxon-bp-grapple-with-oil-spill-problems){:target="_blank"} over the spill, it set aside more. The profit of Exxon before and after:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1994-12-31", enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Total Other Income Expenses", "Income Before Tax", "Net Income"], "1985":"1994"] / 1e9

change_in_1989 = income["1989"] / income["1988"] - 1
net_income_without_provision = income.loc["Net Income", "1989"] + 1.68
```
{% endcapture %}
{% include ft-chart.html id="xv-profit" src="/assets/data/article-charts.json" label="Operating income, other income and expenses, and net income of Exxon per year in billions of US dollars, 1985 to 1994" code=code_profit mcp="What were the revenue, operating income, total other income and expenses, income before tax and net income of Exxon (XOM) in each year from 1985 to 1994?" %}

**The spill took about a third of the profit of 1989, and a year later most of it was back.**

The chart also helps to explain the calm of the spring. Operating income, what Exxon earned with its oil wells, refineries and petrol stations before the special items, hardly changed. The damage sat in one line below it, for one year. Exxon even [raised its dividend](https://www.upi.com/Archives/1989/10/23/Exxon-earnings-drop-94-percent/2515625118400/){:target="_blank"} later that year, which is about the clearest way a board can tell shareholders that it isn't worried.

At their lowest point in April the shares had lost about $3.5 billion in value, roughly twice what Exxon ended up setting aside for the year. So investors had allowed for more than the first bill. What they couldn't look up anywhere was the part that still had to go through the courts.

## Cordova Waited for the Courts

The governments were done first. In 1991 Exxon [pleaded guilty and settled](https://www.upi.com/Archives/1991/10/08/Exxon-pleads-guilty-judge-accepts-1-billion-settlement/7997686894400/){:target="_blank"} with the United States and Alaska, and most of the money went to restoring the sound. Washington had changed the rules by then too: after the Oil Pollution Act of 1990, new tankers [had to have a double hull](https://response.restoration.noaa.gov/node/1825){:target="_blank"}, so that a rock has to get through two layers of steel instead of one.

The fishermen, native Alaskans and landowners had a case of their own. In September 1994 a jury in Anchorage awarded them $5 billion in punitive damages, money meant to punish Exxon on top of the losses it had to make good. Their lawyer said it would let people "[make a new start on their lives](https://www.deseret.com/1994/9/17/19131402/exxon-ordered-to-pay-5-billion-in-damages/){:target="_blank"}". Exxon's lawyers announced an appeal, and the shares went up within minutes.

**The new start stayed in the courts for another fourteen years.**

In Cordova, a fishing town on the sound, the herring had collapsed a few years after the spill and [did not come back](https://www.insurancejournal.com/news/national/2008/02/27/87711.htm){:target="_blank"}. Local researchers blamed the oil, which Exxon disputed. People there told reporters about broken marriages, drinking and suicides, and about the waiting. The appeals court first halved the award. Then, in the summer of 2008, the [Supreme Court](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"} ruled that the punishment could be no larger than the damages themselves, which left about a tenth of what the jury had wanted. The mayor of Cordova called it "[a slap on the wrist](https://www.csmonitor.com/USA/Justice/2008/0627/p03s06-usju.html){:target="_blank"}". Exxon's answer was that it had already spent billions on the clean-up, fines and compensation, and that further punishment wasn't needed.

## In the Shares the Spill Soon Faded

How did investors do who simply kept their shares through all those years? Exxon against the S&P 500, with dividends reinvested and the day before the spill as the starting point:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["XOM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1988-01-01", end_date="1994-12-31", benchmark_ticker="^SP500TR", enforce_source="FinancialModelingPrep")

history = toolkit.get_historical_data()

# Exxon with dividends reinvested (Adj Close) against the S&P 500 total return index
total = history["Adj Close"]
total.index = total.index.astype(str)
rebased = total / total.loc["1989-03-23"] * 100

# the return of Exxon divided by that of the index: below 100 means Exxon did worse since 23 March 1989
relative = rebased["XOM"] / rebased["Benchmark"] * 100

lowest = relative.loc["1989-03-23":].agg(["min", "idxmin"])
highest = relative.loc["1989-03-23":].agg(["max", "idxmax"])

# the day of the punitive damages verdict, 16 September 1994
verdict_day = history["Close"]["XOM"].pct_change().loc["1994-09-16"]

# the same ratio to the end of 2025, on Yahoo Finance prices
longer = Toolkit(["XOM"], start_date="1988-01-01", end_date="2025-12-31", benchmark_ticker="^SP500TR", enforce_source="YahooFinance")
long_total = longer.get_historical_data()["Adj Close"][["XOM", "Benchmark"]].dropna()
long_total.index = long_total.index.astype(str)
long_rebased = long_total / long_total.loc["1989-03-23"] * 100
long_relative = long_rebased["XOM"] / long_rebased["Benchmark"] * 100
month_ends = long_relative.groupby(long_relative.index.str[:7]).last()
```
{% endcapture %}
{% include ft-chart.html id="xv-years" src="/assets/data/article-charts.json" label="Total return of Exxon and the S&P 500, daily with dividends reinvested and 23 March 1989 set to 100, 4 January 1988 to 30 December 1994, and the return of Exxon divided by that of the index, also at month ends to December 2025" code=code_years mcp="Using Yahoo Finance, what were the daily adjusted closing prices of Exxon (XOM) and the daily closes of the S&P 500 Total Return index (^SP500TR) from 4 January 1988 to 31 December 2025 when 23 March 1989 is set to 100, and how far was Exxon ahead of or behind the index at the end of 1994, 2008 and 2025?" %}

**By the end of 1994, a few months after the verdict, Exxon's shareholders were only a little worse off than if they had bought the index.**

The second tab shows how they got there. Through the summer of 1989 Exxon fell further and further behind a rising market, and then it slowly caught up. In August 1990 Iraq invaded Kuwait and the oil price shot up, which is good news for a company that owns a lot of oil, and for a while Exxon was even ahead.

The third tab carries on from there. Exxon merged with Mobil in 1999, and when the Supreme Court ruled in 2008, after years of rising oil prices, the company was far ahead of the market. It lost that lead in the years after, for example when the [oil price collapsed in 2014](/articles/oil-price-crash-2014) and when the pandemic kept people at home in 2020. In December 2025 an investor who had held Exxon since the day before the spill had about a quarter less than one who had bought the index. I would not blame the Exxon Valdez for that gap, since so much else happened to the oil price in between.

## Then and Now: Vale Lost a Quarter in a Day

Thirty years later investors did run. On a Friday in January 2019 a dam that held back mining waste gave way above Brumadinho, in the Brazilian state of Minas Gerais. Workers of the mining company Vale [were having lunch](https://komonews.com/news/nation-world/death-toll-in-brazil-mine-disaster-increases-to-34){:target="_blank"} when the mud reached them, and 270 people died. The stock exchange in São Paulo happened to be closed that day as well, and over the weekend Vale's board suspended the dividend. The shares and the profit of the years around it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VALE3.SA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2020-12-31", benchmark_ticker="^BVSP", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on the last close in Sao Paulo before the dam failed
rebased = prices / prices.loc["2019-01-24"] * 100
first_close_back = rebased.loc["2019-01-28":][rebased.loc["2019-01-28":, "VALE3.SA"] >= 100].index[0]

# Vale reports in US dollars
income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2016":"2020"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="xv-then-now" src="/assets/data/article-charts.json" label="Share price of Vale and the Ibovespa, daily closing prices with 24 January 2019 set to 100, January 2019 to December 2020, and operating income and net income of Vale per year in billions of US dollars, 2016 to 2020" code=code_then_now mcp="What were the daily closing prices of Vale (VALE3.SA) in Brazilian reais and of the Ibovespa (^BVSP) from 2 January 2019 to 30 December 2020, how far did Vale fall between 24 and 28 January 2019, and what were its operating income and net income in US dollars in each year from 2016 to 2020?" %}

**Vale's shares needed about a year to get back to where they had been, where Exxon's had needed a month.**

The human loss was of another order, and so was the threat to the business. It was also the second time. Little more than three years earlier a dam of a company that Vale owned together with BHP had collapsed in the same state, and Vale's chief executive had taken the job [with a vow that it would never happen again](https://www.mining.com/web/from-mining-savior-to-homicide-charges-the-fall-of-vales-chief/){:target="_blank"}. He left within weeks and was later charged with homicide. Where Exxon had still made a good profit in the year of the spill, Vale made a loss. And it took two years before the company signed a settlement with the state.

After a disaster like this I would put the first estimate of the costs next to a normal year's profit, and look at what the board does with the dividend. In both cases that said a lot within a few months. The courts are another matter, as the fishermen of Cordova found out. A share price can tell you what investors think a disaster will cost the company. It says very little about what the same disaster costs the people who live next to it.

### Data and method

**Source:** the daily closing prices of Exxon and the S&P 500 from 1985 to 1994, Exxon's prices with dividends and the S&P 500 Total Return index from 1988 to 1994, the prices of Vale and the Ibovespa for 2019 and 2020, and the annual income statements of Exxon for 1985 to 1994 and of Vale for 2016 to 2020, all from FinancialModelingPrep, and Exxon's adjusted prices and the S&P 500 Total Return index from 1988 to 2025 from Yahoo Finance. The Valdez provision of $1.68 billion and the dividends of 1989 come from the financial summary in [Exxon's annual report for 1993](https://investor.exxonmobil.com/sec-filings/all-sec-filings/content/0000950131-94-000308/EX-13.txt){:target="_blank"}, the provision of early 1990 from the [Oil & Gas Journal of 5 March 1990](https://www.ogj.com/general-interest/hse/article/17213920/exxon-bp-grapple-with-oil-spill-problems){:target="_blank"}, the dividend increase from [UPI of 23 October 1989](https://www.upi.com/Archives/1989/10/23/Exxon-earnings-drop-94-percent/2515625118400/){:target="_blank"}, and the lack of a charge in 1994 from [Exxon's annual report for 1994](https://investor.exxonmobil.com/sec-filings/all-sec-filings/content/0000950109-95-000647/EX-13.txt){:target="_blank"}. The spill volume is [NOAA's](https://response.restoration.noaa.gov/exxonvaldez){:target="_blank"}, and the court steps are taken from the Supreme Court's opinion and [a commentary on the Ninth Circuit's decision](https://supreme.findlaw.com/legal-commentary/the-federal-appeals-court-decision-setting-the-final-damages-amount-for-the-exxon-valdez-oil-spill.html){:target="_blank"}. Vale's figures come from its [annual report on Form 20-F for 2019](https://www.sec.gov/Archives/edgar/data/917851/000104746920002065/a2240808z20-f.htm){:target="_blank"}, its [report on the settlement of 4 February 2021](https://www.sec.gov/Archives/edgar/data/917851/000110465921011997/tm214989d3_6k.htm){:target="_blank"} and its [financial statements for 2020](https://www.sec.gov/Archives/edgar/data/917851/000110465921028428/tm212148d1_6k.htm){:target="_blank"}.

**How the series is built:** the share prices are adjusted for later share splits, and the price charts leave dividends out. Exxon's total return reinvests each dividend on the day the shares went ex-dividend, and the S&P 500 Total Return index does the same for the companies in the index. Its data starts on 4 January 1988. Both companies report per calendar year, and Vale reports in US dollars.

**What I did to it:** each pair of lines is set to 100 on the last close before the event, which is 23 March 1989 for Exxon and 24 January 2019 for Vale. The ratio to the index is the rebased line of the company divided by the rebased index, times 100. The market value of Exxon is the weighted number of shares of 1989 in the statements, divided by four for the splits of 1997 and 2001, times the close of 23 March 1989 in dollars of the time.

**Limits:** the prices of 1989 are rounded to whole cents after the split adjustment, about 0.1% of the price. Exxon's provision is after tax, and the statements show the spill only inside the wider line of other income and expenses, so the pre-tax cost can't be read from them. The reasons I give for the calm in 1989 are readings that these numbers can't test. Sources differ on the second-quarter charge of 1989, which UPI gave as $850 million in July and as $880 million in October.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Supreme Court of the United States, "[Exxon Shipping Co. v. Baker](https://www.law.cornell.edu/supct/html/07-219.ZO.html){:target="_blank"}" (554 U.S. 471, 25 June 2008), with the history of the case. Dennis Patten and Jeffrey Nance, "[Regulatory cost effects in a good news environment: The intra-industry reaction to the Alaskan oil spill](https://bearworks.missouristate.edu/articles-cob/1176){:target="_blank"}" (*Journal of Accounting and Public Policy*, 1998). Bruce Herbst, John Marshall and John Wingender, "[An analysis of the stock market's response to the Exxon Valdez disaster](https://ideas.repec.org/a/eee/glofin/v7y1996i1p101-114.html){:target="_blank"}" (*Global Finance Journal*, 1996).

{% include ft-charts-script.html %}
