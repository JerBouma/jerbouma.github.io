---
title: "Unilever's Unification: Amsterdam Lost Most of the Trading"
seo_title: "Unilever's 2020 Unification: NV, PLC and the Move to London"
date: 2032-06-01 15:00:00 +0200
last_modified_at: 2033-01-25
permalink: /articles/unilever-unification-2020
excerpt: "For 91 years Unilever had two parent companies, one in Rotterdam and one in London. In November 2020 the Dutch one was folded into the British one. The two shares had been priced almost alike for years, but trading moved: Amsterdam's share of Unilever's trading fell from about two thirds to about a quarter."
description: "Unilever's 2020 unification under Unilever PLC: the failed Rotterdam plan of 2018, the NV and PLC price gap, trading moving from Amsterdam to London, and CRH."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Unilever needed two years and two attempts to decide where its one parent company should live. The business stayed the same either way. What changed was where the shares were traded."
cover:
  image: /assets/images/articles/unilever-unification-2020/cover.jpg
  alt: "A large curved stone office building with tall columns along its upper floors, on the bank of the Thames, seen from Blackfriars Bridge under a grey sky."
  credit: "Unilever House in London, photo by Arild Vågen, March 2014, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Unilever_House_Mars_2014_01.jpg"
  position: "50% 45%"
  creator: "Arild Vågen"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On 29 November 2020 Unilever NV, the Dutch parent of the company behind Dove, Knorr and Ben & Jerry's, ceased to exist. Its shareholders received one share of Unilever PLC, the British parent, for each NV share they held, and from the next morning Unilever had one class of shares and one head office in London.[^done] It ended a structure that went back to 1929, when the British soap maker Lever Brothers merged with the Dutch margarine maker Margarine Unie.

What changes when a company with two homes picks one of them? The same factories made the same soap the week after, and the two shares had been priced almost alike for years, so the business and the price hardly moved. What did move was the place where the shares were traded. Before Unilever became one company, about two thirds of the value of Unilever shares traded on the two exchanges changed hands in Amsterdam, and five years later about a quarter did. I use the prices of both parents in New York from 2007 to 2020, the trading in Amsterdam and London from 2015 to 2025, and, for comparison, CRH's move to New York in 2023.

## Two Parents Priced as One

The 1929 deal did not turn the two into one company. Each parent kept its own shareholders and listings. The same directors sat on both boards, and an agreement between them made sure that a shareholder of either received the same dividend and the same share of the group's value. Since 2006, when the face values printed on the two shares were made equal, one NV share and one PLC share had exactly the same claim on the group. Unilever NV was traded mostly in Amsterdam and Unilever PLC in London, and both had a listing in New York, which makes it possible to set their prices side by side in one currency and at one closing time.

At [Royal Dutch Shell](/articles/shell-unification-2005), with the same kind of structure, the prices of the two halves were often a tenth apart. Unilever's two shares stayed much closer:

{% capture code_gap %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes in New York of Unilever NV (UN) and Unilever PLC (UL), fetched three years at a time
parts = []
for year in range(2007, 2021, 3):
    toolkit = Toolkit(["UN", "UL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2020)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["UN", "UL"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# PLC's earlier prices were raised by 9/8 for the share consolidation of December 2025,
# which the NV share, delisted in 2020, never had: undo that
plc = close["UL"] * 8 / 9

# premium (or discount) of the NV share to the PLC share until the last day of NV
premium = (close["UN"] / plc - 1).loc["2007-01-01":"2020-11-27"]
```
{% endcapture %}
{% include ft-chart.html id="uln-gap" src="/assets/data/article-charts.json" label="Premium or discount of Unilever NV to Unilever PLC in New York, 2007 to November 2020" code=code_gap mcp="What were the daily closing prices of UN and UL from 1 January 2007 to 27 November 2020? Multiply the UL prices by 8/9 to undo the adjustment for the share consolidation of December 2025 and give the premium or discount of UN to UL." %}

**From 2007 to 2020 the price of the NV share was on average about 2% away from that of the PLC share, sometimes above it and sometimes below.** The widest gap came in the autumn of 2008, after the collapse of Lehman Brothers, when NV briefly cost about 9% more. In most years the two were within a few percent. My reading is that the agreement between the parents was clear enough, and both shares were traded widely enough, that investors treated them as the same thing.

## Rotterdam Was Dropped Before the Vote

The push to pick one home came out of the [Kraft Heinz bid of 2017](/articles/unilever-kraft-heinz-bid-2017), which Unilever turned down. In the review that followed, the company promised to look at its two-parent structure, and on 15 March 2018 it chose the Netherlands: the two parents would become one Dutch company, with its head office in Rotterdam and listings in London, Amsterdam and New York.[^rotterdam]

British shareholders did not want it. A Dutch company could not be in the FTSE 100, the index of the largest companies listed in London, so funds that track that index would have had to sell, and many British investors who held Unilever PLC would have ended up with shares they had not chosen. On 5 October 2018, three weeks before the shareholders were to vote, Unilever dropped the plan.[^dropped] Ten days later the Dutch government gave up its plan to abolish the tax on dividends, which had been widely read as an offer to keep Unilever and Shell in the Netherlands.[^dividend]

The price gap hardly moved through any of it. At the Rotterdam announcement NV cost about 1% more than PLC, and it cost about the same on the day the plan was dropped. Under the plan each NV and each PLC share would have become one share of the new company, so the plan gave investors no reason to price the two differently.

## London Instead, in 2020

The second attempt went the other way. On 11 June 2020 Unilever proposed to fold NV into PLC, with one head office in London. The company said one parent would give it "greater flexibility for strategic portfolio change", meaning that it would be easier to buy, sell or split off businesses with one share instead of two.[^done] This time the Dutch shareholders voted for it in September. One more obstacle came from The Hague: an opposition party proposed a tax on companies that moved their head office out of the Netherlands. Unilever said the tax would cost it about €11 billion and that it would not go ahead if it became law.[^exit] It had not become law by the time the unification went through at the end of November.

The announcement narrowed the gap between the two shares, in the year they were to become one:

{% capture code_gap_2020 %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UN", "UL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-01-01", end_date="2020-11-27", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["UN", "UL"]].dropna()

# undo the 9/8 consolidation adjustment of PLC's earlier prices, then the NV premium (or discount)
premium = close["UN"] / (close["UL"] * 8 / 9) - 1
```
{% endcapture %}
{% include ft-chart.html id="uln-gap-2020" src="/assets/data/article-charts.json" label="Premium or discount of Unilever NV to Unilever PLC in New York, daily, 2020" code=code_gap_2020 mcp="What were the daily closing prices of UN and UL from 1 January to 27 November 2020? Multiply the UL prices by 8/9 to undo the adjustment for the share consolidation of December 2025 and give the premium or discount of UN to UL." %}

**On the day of the announcement NV's discount to PLC halved, from about 5% to about 3%, and by the last day of NV it was gone.** It narrowed because PLC fell more than NV as stock markets dropped sharply that day. Once each NV share was to become one PLC share on a fixed date, a gap between the two could only last as long as investors doubted the deal would happen. My reading is that the remaining doubt came from the votes still to be held and, from July, the exit tax.

## Trading Moved to London

On 30 November 2020, the first day of the single company, Unilever also left the Euro Stoxx 50, the index of the largest companies in the euro area, because its parent was now British. Flutter Entertainment, the betting company, took its place.[^stoxx] Funds that track euro-area indices had to sell, and funds that track the FTSE 100 had to buy more, since the whole of Unilever now counted in that index, not only the PLC half. The shares stayed listed in Amsterdam, but the trading did not stay with them:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes and volumes in Amsterdam (UNA.AS) and London (ULVR.L), and the euro-sterling rate
parts = []
for year in range(2015, 2026, 3):
    toolkit = Toolkit(["UNA.AS", "ULVR.L", "EURGBP=X"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2025)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()[["Close", "Volume"]])
data = pd.concat(parts)
data = data[~data.index.duplicated()]
close, volume = data["Close"], data["Volume"]

# value traded in euros: Amsterdam in euros, London in pence converted to euros
amsterdam = (close["UNA.AS"] * volume["UNA.AS"]).dropna()
london = (close["ULVR.L"] / 100 * volume["ULVR.L"] / close["EURGBP=X"]).dropna()
both = pd.concat([amsterdam.rename("Amsterdam"), london.rename("London")], axis=1).fillna(0)
both.index = pd.to_datetime(both.index.astype(str))

# Amsterdam's share of the value traded on the two exchanges, per month
monthly = both.groupby(both.index.to_period("M")).sum()
share = monthly["Amsterdam"] / (monthly["Amsterdam"] + monthly["London"])
```
{% endcapture %}
{% include ft-chart.html id="uln-trade" src="/assets/data/article-charts.json" label="Share of the value of Unilever shares traded in Amsterdam, against Amsterdam and London together, monthly, 2015 to 2025" code=code_trade mcp="What were the daily closing prices and volumes of UNA.AS and ULVR.L, and the EURGBP=X rate, from 1 January 2015 to 31 December 2025?" %}

**Amsterdam's share of the trading in Unilever fell from about two thirds before the merger to about a quarter in 2024 and 2025.** Much of the fall came at once. In the month the two became one, when index funds on both sides had to trade, Amsterdam's share dropped from about 60% to under 40%. After a partial rebound it sank over the next three years, which fits investors who move more slowly than index funds. Dutch and European managers would have been selling down a share that had left their benchmark, the index they measure themselves against. British managers would have been buying more of a share that now counted in full in theirs. That is my reading. The data shows where the shares were traded, not who traded them.

Unilever's results showed no such shift, because the business had not moved. In 2025, the year in which it demerged (split off) its ice cream business, Unilever made about €50.5 billion of revenue at an operating margin of about 18%, close to the margin of the years before the merger. Nor did the share price take off:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Unilever and the FTSE 100 in London, fetched three years at a time
parts = []
for year in range(2020, 2026, 3):
    toolkit = Toolkit(["ULVR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2025)}-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"][["ULVR.L", "Benchmark"]])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 10 June 2020, the last close before the plan for one parent in London, set to 100
price = close.loc["2020-06-10":"2025-12-31"]
price = price / price.iloc[0] * 100

toolkit = Toolkit(["ULVR.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = toolkit.get_income_statement()
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="uln-price" src="/assets/data/article-charts.json" label="Share price of Unilever against the FTSE 100 in London, 10 June 2020 = 100, 2020 to 2021 and 2020 to 2025" code=code_price mcp="What were the closing prices of ULVR.L and the FTSE 100 (^FTSE) on 10 June 2020, 31 December 2021 and 31 December 2025, and the yearly revenue and operating margin of ULVR.L from 2017 to 2025?" %}

At the end of December 2025 Unilever's shares were about 4% above their level of the day before the London plan, with the ice cream shares its owners received counted in. The FTSE 100 was more than half higher over the same period, both without dividends. My reading is that this says more about the index than about Unilever, because the FTSE 100 of those years rose on the back of its banks, oil companies and miners. A single parent made it easier for Unilever to sell its tea business in 2022 and to demerge its ice cream business in 2025, which was the point of the exercise, but it did not make the shares any dearer.

## Then and Now: CRH Moved Its Trading to New York

CRH, the building materials company based in Dublin, made the same kind of choice in the other direction. It had one share, not two, listed in London and Dublin and traded in New York, but by 2023 most of its business was in North America. On 2 March 2023 it said it would move its primary (main) listing to New York, which meant leaving the FTSE 100.[^crhplan] The move took effect on 25 September 2023, and CRH kept a smaller listing in London.[^crh] What followed looked much like Unilever's case, with London on the losing side this time:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes and volumes of CRH in New York (CRH) and London (CRH.L), and the sterling-dollar rate
parts = []
for year in range(2022, 2026, 3):
    toolkit = Toolkit(["CRH", "CRH.L", "GBPUSD=X"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{min(year + 2, 2025)}-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()[["Close", "Volume"]])
data = pd.concat(parts)
data = data[~data.index.duplicated()]
close, volume = data["Close"], data["Volume"]

# value traded in dollars, and New York's share of New York and London together, per month
new_york = (close["CRH"] * volume["CRH"]).dropna()
london = (close["CRH.L"] / 100 * volume["CRH.L"] * close["GBPUSD=X"]).dropna()
both = pd.concat([new_york.rename("New York"), london.rename("London")], axis=1).fillna(0)
both.index = pd.to_datetime(both.index.astype(str))
monthly = both.groupby(both.index.to_period("M")).sum()
share = monthly["New York"] / (monthly["New York"] + monthly["London"])

# CRH against the S&P 500, 1 March 2023 = 100
toolkit = Toolkit(["CRH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
price = toolkit.get_historical_data()["Close"][["CRH", "Benchmark"]].loc["2023-03-01":]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="uln-then-now" src="/assets/data/article-charts.json" label="Share of CRH's trading in New York, monthly, 2022 to 2025, and its share price against the S&P 500, 1 March 2023 = 100, to 31 December 2025" code=code_then_now mcp="What were the daily closing prices and volumes of CRH and CRH.L, and the GBPUSD=X rate, from 1 January 2022 to 31 December 2025, and the closing prices of CRH and the S&P 500 (^GSPC) on 1 March 2023 and 31 December 2025?" %}

**New York's share of the trading in CRH went from a little over 40% in 2022 to more than 90% in 2025.** As at Unilever, the trading followed the main listing. Unlike at Unilever, the move also opened a door to a bigger index: on 22 December 2025 CRH joined the S&P 500.[^sp] At the end of December 2025 its shares were more than two and a half times their level of the day before the plan, while the S&P 500 was about 70% higher. That gap owes much to the American building boom of those years and cannot be put down to the listing alone.

At Unilever the business carried on as before, and the price gap between the two shares closed once the date of the swap was fixed. The lasting change was in which indices the company belonged to and where its shares were traded. At both companies it took years for that change to play out. For any company that picks a new home, I would watch which index it joins and which it leaves, and how much of its trading stays on the exchange it is leaving.

[^done]: [Unilever, "Completion of Unilever's unification", 30 November 2020, on Form 6-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/217410/000165495420012984/a8454g.htm){:target="_blank"}
[^rotterdam]: [Unilever, "Building the Unilever of the future", 15 March 2018, filed under Rule 425 (SEC filing)](https://www.sec.gov/Archives/edgar/data/110390/000110465918017906/a18-8390_27425.htm){:target="_blank"}
[^dropped]: [DutchNews.nl, "Unilever ditches plan to move to Rotterdam after shareholder pressure", 5 October 2018](https://www.dutchnews.nl/2018/10/unilever-ditches-plan-to-move-to-rotterdam-after-shareholder-pressure/){:target="_blank"}
[^dividend]: [NL Times, "Dutch government definitely not scrapping dividend tax", 16 October 2018](https://nltimes.nl/2018/10/16/dutch-government-definitely-scrapping-dividend-tax){:target="_blank"}
[^exit]: [DutchNews.nl, "Unilever takes step closer to unification but exit tax still looms", 13 October 2020](https://www.dutchnews.nl/2020/10/unilever-takes-step-closer-to-unification-but-exit-tax-still-looms){:target="_blank"}
[^stoxx]: [Yahoo Finance UK, "Unilever removed from Stoxx 50 due to UK headquarters move", 26 November 2020](https://uk.finance.yahoo.com/news/unilever-removed-from-stoxx-50-due-to-uk-headquarters-move-155810469.html){:target="_blank"}
[^crhplan]: [The Guardian (via Yahoo Finance UK), "Blow to London Stock Exchange as big FTSE 100 firm moves to New York", 2 March 2023](https://uk.finance.yahoo.com/news/building-company-crh-move-listing-115822315.html){:target="_blank"}
[^crh]: [CRH, "Transition to US primary listing complete", 25 September 2023, on Form 6-K (SEC filing)](https://www.sec.gov/Archives/edgar/data/849395/000165495423012187/a4104n.htm){:target="_blank"}
[^sp]: [S&P Dow Jones Indices, "CRH, Carvana and Comfort Systems USA set to join S&P 500", 5 December 2025](https://press.spglobal.com/2025-12-05-CRH,-Carvana-and-Comfort-Systems-USA-Set-to-Join-S-P-500-Others-to-Join-S-P-MidCap-400-and-S-P-SmallCap-600){:target="_blank"}

### Data and method

**Source:** the daily closing prices in New York of Unilever NV (UN) and Unilever PLC (UL), the daily prices and volumes of Unilever in Amsterdam (UNA.AS) and London (ULVR.L), the euro-sterling rate (EURGBP=X), the FTSE 100 (^FTSE), Unilever's yearly accounts, and CRH's prices and volumes in New York (CRH) and London (CRH.L) with the sterling-dollar rate (GBPUSD=X) and the S&P 500 (^GSPC) are from FinancialModelingPrep. The events follow the sources above.

**How the series is built:** from 2006 one NV share and one PLC share had the same claim on the group, and the New York listings of both represented one share each, so the ratio of their prices is 1 at parity. The data provider has since raised UL's earlier prices by 9/8 for Unilever's consolidation of eight new shares for every nine in December 2025, which UN, delisted in 2020, never had; I multiply UL by 8/9 to undo that, which puts the gap on the last day of NV at -0.1%. Before 2006 the two shares had different claims, so the gap starts in 2007. In Amsterdam the line is the NV share until 27 November 2020 and the PLC share after it. Value traded is the closing price times the number of shares traded on the main market of each exchange, so trades on other venues are left out, and CRH's listing in Dublin, which it left in September 2023, is not in the data.

**What I did to it:** the gap is the ratio of the NV price to the corrected PLC price minus one, shown weekly from 2007 and daily in 2020. It averaged -0.4% (2.1% in either direction) from 2007 to November 2020, reached 9.0% on 29 October 2008 and -6.1% on 18 May 2020, and was 0.8% on 14 March 2018, 1.0% on 5 October 2018, -5.2% on 10 June 2020, -2.7% on 11 June 2020 (NV -0.4%, PLC -2.9% that day) and -0.1% on 27 November 2020. Amsterdam's share of the value traded was 66.0% in 2019, 61.0% in 2020, 44.4% in 2021, 25.2% in 2024 and 25.3% in 2025. Unilever's revenue was €50.5 billion in 2025 and its operating margin, operating income over revenue, 17.9% (16.8% in 2019). On 31 December 2025 Unilever stood at 104.0 and the FTSE 100 at 156.9 (10 June 2020 = 100). New York's share of CRH's trading was 42.7% in 2022 and 92.3% in 2025; on 31 December 2025 CRH stood at 263.0 and the S&P 500 at 173.2 (1 March 2023 = 100).

**Limits:** the 8/9 correction rests on the consolidation being the only adjustment to UL's earlier prices, which the near-zero gap on NV's last day supports. London's earlier prices and volumes are also adjusted by the data provider for the consolidation and the ice cream demerger, and Amsterdam's prices switch to the new basis only in December 2025, so London's value traded can be off by up to about a tenth against Amsterdam's, which moves Amsterdam's share by at most about two percentage points. Prices are without dividends, and NV's dividends were taxed at source in the Netherlands, which can explain part of a small discount. The charts show where and when the shares were traded and priced, not why: the link to index funds is my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library. The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Kenneth Froot and Emil Dabora's [study of twin shares](https://ideas.repec.org/a/eee/jfinec/v53y1999i2p189-216.html){:target="_blank"}, which includes Unilever NV and PLC, and Unilever's [announcement of 15 March 2018](https://www.sec.gov/Archives/edgar/data/110390/000110465918017906/a18-8390_27425.htm){:target="_blank"}, which set out the first plan and why it chose one parent.

{% include ft-charts-script.html %}
