---
title: "How One Trader Sank Barings, a 233-Year-Old Bank"
seo_title: "Barings Bank Collapse of 1995: What Happened"
date: 2035-12-18 15:00:00 +0100
last_modified_at: 2035-12-18
permalink: /articles/barings-collapse-1995
excerpt: "In February 1995 one trader's hidden bets on Japanese shares and bonds left Barings with losses of £827 million, more than twice its capital. The Nikkei had fallen by only about a tenth."
description: "The Barings bank collapse of 1995 in data: how Nick Leeson's hidden bets on the Nikkei and Japanese bonds lost £827 million, twice the bank's capital."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Risk & Derivatives, History]
share: true
series: history
standfirst: "London thought its office in Singapore was making easy money from tiny price differences between two exchanges. Then a trader stopped coming in to work."
cover:
  image: /assets/images/articles/barings-collapse-1995/cover.jpg
  alt: "Thick clouds of smoke from fires rise over the city of Kobe across the harbour, lit orange by a low sun, with the dark outlines of container cranes and the port in the foreground."
  credit: "Fires after the Great Hanshin earthquake seen from Port Island, Kobe, January 1995, City of Kobe, CC BY 2.1 JP (Wikimedia Commons, resized)"
  link: "https://commons.wikimedia.org/wiki/File:Fire_of_Great_Hanshin_earthquake_Seen_from_Portisland.jpg"
  position: "50% 45%"
  creator: "City of Kobe"
  license: "https://creativecommons.org/licenses/by/2.1/jp/deed.en"
---

On the afternoon of Thursday 23 February 1995 Nick Leeson walked out of the Singapore office of Barings and did not come back. A colleague from London had been trying for days to get an explanation from him for money that did not add up. That evening Leeson and his wife left for Kuala Lumpur, and the next day he faxed a letter saying he was sorry, his health was deteriorating and he wished to resign. In the early hours of Friday the group treasurer, just arrived from Tokyo, looked at a printout and found "an error account with goodness knows how many transactions on it, all of them seemingly standing at enormous losses".[^bobs]

How could one trader in Singapore bring down Barings, the oldest merchant bank in the City of London, in business since 1762? The answer is the size of what he had hidden. The Japanese stock market fell by only about a tenth between the Kobe earthquake in January and the last trading day before the collapse, but his positions were so large that, once they were closed, the losses came to more than twice the capital of the whole group. I follow it in the inquiry of the Bank of England's Board of Banking Supervision and in the daily closes of the Nikkei 225, from the autumn of 1994 to the summer of 1995.

## A Star Trader With a Secret Account

Leeson moved to Singapore in 1992 and was soon running a small Barings subsidiary there, which traded futures on the Singapore exchange, SIMEX. He was its head trader and also in charge of its back office, so the person who made the trades was the same person who recorded and settled them. In July 1992 an account numbered 88888 was opened as an error account, the kind every broker keeps for trades that go wrong. Leeson used it to park losses and, later, to take large positions of his own.[^bobs]

London believed his office earned its profits from 'switching': buying a Nikkei futures contract on one exchange and selling the same contract in Osaka at a slightly higher price, which carries almost no risk. The reported profits were large, and Leeson was seen as a star. In reality the trades were not matched, and the losses in account 88888 grew every year. At the end of 1994 they stood at £208 million, while the draft accounts gave the whole group shareholders' funds of £354 million.[^bobs]

**At the end of 1994 the hidden losses were already worth about three fifths of Barings' capital.**

The inquiry thought that a loss of that size, if found at the time, might not have sunk the bank, although it would have left it in serious trouble.[^bobs] What made it fatal was what happened in the next two months.

## He Was Paid to Bet on a Calm Market

Next to his futures, Leeson had sold options on the Nikkei since the end of 1992, which his office was not allowed to do for its own account. From 1994 he did it mostly by writing straddles: a call option and a put option sold together at the same strike price. The seller pockets the premium as long as the index stays close to that price, and loses more the further it moves, up or down. The inquiry called it "one of the most aggressive techniques used for shorting volatility".[^bobs] Volatility is simply how much a price moves from day to day, and in the autumn of 1994 the Nikkei moved very little.

That ended on 17 January 1995, when an earthquake destroyed much of Kobe and killed more than 6,000 people:

{% capture code_moves %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["^N225"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="1994-01-01",
    end_date="1995-12-31",
    benchmark_ticker=None,
)

# the change of each day's close from the trading day before
historical = toolkit.get_historical_data()
returns = historical["Return"].squeeze()
returns.index = returns.index.astype(str)
data = returns.loc["1994-10-01":"1995-03-31"]

calm = returns.loc["1994-10-01":"1995-01-13"].abs().mean()
after_earthquake = returns.loc["1995-01-17":"1995-02-24"].abs().mean()
```
{% endcapture %}
{% include ft-chart.html id="brg-moves" src="/assets/data/article-charts.json" label="Daily change of the Nikkei 225 in percent, 3 October 1994 to 31 March 1995" code=code_moves mcp="What were the daily returns of the Nikkei 225 (^N225) from 3 October 1994 to 31 March 1995?" %}

**After the earthquake the Nikkei moved about twice as much on an average day as in the months before it.**

For a seller of straddles that is the worst case, and the inquiry wrote as much: the risk of such a position is "a sudden and unexpected move in the market", and the earthquake "caused precisely that".[^bobs] It also found that Leeson apparently did not hedge his options, and did not use a pricing model or a risk system that could tell him how exposed he was.

## The Nikkei Fell, and He Bought More

As the index fell, the sold put options turned into a large bet that it would rise again. Leeson added to that bet with futures. At New Year his account held only a small position in Nikkei futures, and by the end it held more than 61,000 contracts, on the day he left about half of all the open contracts for March on SIMEX. He also sold futures on Japanese government bonds, which lost money when bond prices rose, and they rose after the earthquake because investors expected lower interest rates. Of the losses made in 1995, the Nikkei futures caused about half and the bond futures about a third.[^bobs] He needed shares to recover and bonds to fall, and neither happened:

{% capture code_nikkei %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# Yahoo Finance, one request per window, since one request over 37 years cuts the first years
parts = []
for start, end in [("1989-01-01", "2001-12-31"), ("2002-01-01", "2013-12-31"), ("2014-01-01", "2025-12-31")]:
    toolkit = Toolkit(
        tickers=["^N225"],
        api_key="FINANCIAL_MODELING_PREP_KEY",
        start_date=start,
        end_date=end,
        benchmark_ticker=None,
        enforce_source="YahooFinance",
    )
    part = toolkit.get_historical_data()["Close"].squeeze()
    part.index = part.index.astype(str)
    parts.append(part.loc[start:end])
nikkei = pd.concat(parts)
nikkei = nikkei[~nikkei.index.duplicated()]

# the daily closes around the collapse
around_collapse = nikkei.loc["1994-11-01":"1995-07-31"]
fall_to_last_friday = nikkei.loc["1995-02-24"] / nikkei.loc["1995-01-13"] - 1

# the last close of each month, 1989 to 2025
monthly = nikkei.copy()
monthly.index = pd.to_datetime(monthly.index)
monthly = monthly.resample("ME").last()
end_of_2025 = monthly.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="brg-nikkei" src="/assets/data/article-charts.json" label="Closing level of the Nikkei 225, daily from November 1994 to July 1995 and at the end of each month from 1989 to 2025" code=code_nikkei mcp="What were the closing prices of the Nikkei 225 (^N225) from 1 November 1994 to 31 December 2025, daily up to 31 July 1995 and at the end of each month after that?" %}

**The Nikkei lost only about a tenth between the earthquake and the last trading day before the collapse.**

The warnings came in the first weeks of 1995, and they were all explained away. SIMEX wrote to ask why the office seemed to be financing a client's positions. The Bank for International Settlements phoned London about rumours that Barings could not meet its margin calls. Barings' own asset and liability committee told Leeson on 26 January not to increase his positions, and he ignored it. London kept sending money to cover his margin, because it believed every position in Singapore had an equal and opposite one in Osaka.[^bobs]

The Japanese market had its own troubles. The Nikkei was still less than half of its high of 1989, when [the bubble in Japanese shares and land burst](/articles/japan-bubble-economy-1989), and it kept falling until the summer of 1995. Only in February 2024 did it pass that high again. In December 2025 it closed the year at about 50,300, about three times its level of February 1995.

## A Weekend Without a Rescue

On Friday 24 February Peter Baring, the chairman, told the Bank of England that the firm had been the victim of a massive fraud. The Governor, Eddie George, came back from holiday, and the Bank spent the weekend trying to save it.[^bobs] The British banks were willing to put in new capital, the Chancellor told the House of Commons on Monday, "but only if it were possible to cap the potential liability of the outstanding contracts". Nobody could, because the positions were still open and nobody knew what it would cost to close them when the markets opened again. "The Governor did not recommend, and in any event, I would not have agreed, that public funds should take on those liabilities."[^clarke]

On Sunday evening Barings was placed in administration. On Monday the Nikkei fell almost 4%, and SIMEX took over the positions in highly unfavourable conditions: from Thursday to Monday alone the losses grew by more than a quarter of a billion pounds. They came to £827 million on 27 February, and to £927 million once everything was closed.[^bobs] Leeson was arrested in Frankfurt a few days later, and just over a week after the collapse the Dutch bank ING bought most of the group for a symbolic £1.[^ing]

The Bank of England had organised a rescue of the same firm once before, in [the Baring crisis of 1890](/articles/baring-crisis-1890), when the loss had a limit and other banks could see it. In 1995 the Chancellor stressed that the circumstances were "unique to Barings", and the Bank stood ready to lend to other banks so that the system kept working.[^clarke]

## Then and Now: Société Générale Took a Larger Loss and Survived

Thirteen years later another trader hid a bet far larger than Leeson's. In January 2008 Société Générale, one of France's largest banks, found that a trader on its arbitrage desk, Jérôme Kerviel, who had spent five years in the offices that check the traders, had built futures positions on European stock indices of about €50 billion and hidden them behind fictitious trades. It found them over the weekend of 19 and 20 January, closed them in the three days that followed, as stock markets in Asia and Europe fell sharply, and only then told the market.[^sg] The loss came to €4.9 billion:

{% capture code_socgen %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    tickers=["GLE.PA", "BNP.PA", "^FCHI"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2007-12-01",
    end_date="2008-02-15",
    benchmark_ticker=None,
)

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# every series with Friday 18 January 2008, before the positions were found, at 100
indexed = prices / prices.loc["2008-01-18"] * 100
data = indexed.loc["2008-01-02":"2008-02-15"]
```
{% endcapture %}
{% include ft-chart.html id="brg-socgen" src="/assets/data/article-charts.json" label="Société Générale, BNP Paribas and the CAC 40, daily closing prices from 2 January to 15 February 2008, with 18 January 2008 at 100" code=code_socgen mcp="What were the daily closing prices of Société Générale (GLE.PA), BNP Paribas (BNP.PA) and the CAC 40 (^FCHI) from 2 January to 15 February 2008, rebased to 100 on 18 January 2008?" %}

**By the day the loss was announced, Société Générale's shares were about a tenth below their level before the positions were found, and three weeks later they had done slightly better than those of BNP Paribas.**

What saved Société Générale was its size. Even after booking the loss, it ended 2007 with shareholders' equity of €27.2 billion, so the loss was less than a fifth of its capital, and the bank still reported a profit for the year. Next to that, it raised €5.5 billion of new capital from its shareholders.[^sgres] Barings had lost more than twice its capital, and it still had the positions open when the news came out.

When a bank reports a loss from one desk, the two things I would look at are the same as in 1995: the loss against the bank's capital, and whether the positions are already closed, so that the loss has a limit. Before anything goes wrong, the warning sign is a desk that reports large profits from trading it calls risk-free. Barings' Singapore office reported more profit than its business could explain. The inquiry found that the losses came from unauthorised and concealed trading, and that they were not noticed earlier because of "a serious failure of controls and managerial confusion within Barings".[^bobs] That is my reading of two cases, both of them frauds, and a loss made in the open, such as [the fall of LTCM in 1998](/articles/ltcm-collapse-1998), can play out quite differently.

[^bobs]: [Board of Banking Supervision, Report of the Inquiry into the Circumstances of the Collapse of Barings, HC 673, July 1995](https://www.gov.uk/government/publications/report-into-the-collapse-of-barings-bank){:target="_blank"}
[^clarke]: [Kenneth Clarke, statement on Barings, House of Commons, 27 February 1995, Hansard](https://api.parliament.uk/historic-hansard/commons/1995/feb/27/barings){:target="_blank"}
[^ing]: [ING, "ING's £1 deal: 30 years of UK growth", 5 March 2025](https://ing.com/news/2025/03/ings-1-deal-30-years-of-uk-growth.html){:target="_blank"}
[^sg]: [Société Générale, Explanatory note about the exceptional fraud, 27 January 2008](https://www.societegenerale.com/sites/default/files/pressrelase/08005gb.pdf){:target="_blank"}
[^sgres]: [Société Générale, Activities and results in 2007, press release, February 2008](https://www.societegenerale.com/sites/default/files/documents/R%C3%A9sultats%20financiers/2007%20EN/Societe-Generale_cdq407_gb.pdf){:target="_blank"}

### Data and method

**Source:** daily closing prices of the Nikkei 225, Société Générale, BNP Paribas and the CAC 40 from FinancialModelingPrep, and for the monthly Nikkei from January 1989 to December 2025 from Yahoo Finance, because FinancialModelingPrep has no prices of the index for 1993. The trades, positions, losses and capital of Barings are from the report of the Board of Banking Supervision of July 1995, the weekend of the collapse also from the Chancellor's statement to the House of Commons of 27 February 1995, and the fraud at Société Générale from the bank's own explanatory note and its results for 2007. Of the £619 million lost in 1995 up to 27 February, the inquiry puts £308 million on Nikkei futures and £190 million on futures on Japanese government bonds, and most of the rest on options.

**How the series is built:** the Nikkei 225 is the price index of 225 large companies on the Tokyo stock exchange, without dividends. The daily change is the change of each close from the trading day before. The share prices of Société Générale and BNP Paribas are the closes in euros on the Paris exchange as given by the data provider, which adjusts earlier prices for later share issues by the same factor on every day, so the moves in percent within the window are unchanged.

**What I did to it:** for the size of the daily moves I took the average daily change regardless of its sign, 0.5% from 3 October 1994 to 13 January 1995 and 1.1% from 17 January to 24 February 1995. The Nikkei closed at 19,331 on 13 January, the last trading day before the earthquake, at 17,472 on 24 February (a fall of 9.6%), at 16,812 on 27 February and at its low of 1995 of 14,485 on 3 July. For the long view I took the last close of each month; it was 38,916 at the end of 1989, 17,053 at the end of February 1995 and 50,339 at the end of December 2025, and the index first closed above its close of 1989 on 22 February 2024. I requested the long series in three windows of about twelve years, because one request over the whole period returns fewer early years. Where both sources have the index, their closes are the same. The bank shares and the CAC 40 are set to 100 at their close of 18 January 2008. On 24 January Société Générale closed 11.2% and the CAC 40 3.5% below that level, and on 15 February Société Générale stood at 89 and BNP Paribas at 85. The chart ends on 15 February, before the shares went ex-rights for the capital increase on 21 February.

**Limits:** the Nikkei series is the cash index, while Leeson traded futures and options on it, which moved with the index but not exactly. The losses in sterling are the inquiry's own figures, translated from yen at average exchange rates. The inquiry had little access to the records and staff in Singapore and never spoke to Leeson, so some details of the trading are its reconstruction. Two cases are too few to say how markets treat a rogue trader's loss in general.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Toolkit docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Board of Banking Supervision, "[Report of the Inquiry into the Circumstances of the Collapse of Barings](https://www.gov.uk/government/publications/report-into-the-collapse-of-barings-bank){:target="_blank"}" (1995), sections 4 and 5 on the trading and how it was hidden, and section 13 for the conclusions. Société Générale, "[Explanatory note about the exceptional fraud](https://www.societegenerale.com/sites/default/files/pressrelase/08005gb.pdf){:target="_blank"}" (2008), on how the positions were found and closed in three days.

{% include ft-charts-script.html %}
