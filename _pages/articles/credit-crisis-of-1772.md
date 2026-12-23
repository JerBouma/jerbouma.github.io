---
title: "The Credit Crisis of 1772 and the Fall of the Ayr Bank"
date: 2033-03-08 15:00:00 +0100
last_modified_at: 2030-11-05
permalink: /articles/credit-crisis-of-1772
excerpt: "In June 1772 a London banker fled from his debts, and two weeks later a young Scottish bank that lived on credit from London stopped paying."
description: "The credit crisis of 1772: a London banker fled, the Ayr Bank stopped payment with a balance sheet of 0.9% of British GDP, and real GDP fell 2.6% that year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A Scottish bank lent freely to landowners with money it kept borrowing again in London, under a law that held the price of credit fixed. Adam Smith watched it fail."
cover:
  image: /assets/images/articles/credit-crisis-of-1772/cover.jpg
  alt: "A coloured print of Leadenhall Street in London, with the stone front of East India House on the right, a row of brick houses, a loaded cart and a coach with horses in the street."
  credit: "The house occupied by the East India Company in Leadenhall Street, as refaced in 1726, print after a drawing by Thomas Malton of 1800, Rijksmuseum, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gezicht_op_de_Leadenhall_Street,_met_rechts_het_East_India_House,_te_Londen_The_house_occupied_by_the_East_India_Company_in_Leadenhall_Street,_as_refaced_in_1726_(titel_op_object),_RP-P-2018-2131.jpg"
  position: "50% 60%"
  creator: "William Griggs, after Thomas Malton"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the spring of 1772 Britain was doing well out of its colonies. Ships left Glasgow and London full of goods for America and came back with tobacco, and every cargo was paid for with a promise to pay later. In Scotland a new bank had spent two and a half years handing out that kind of credit to landowners and merchants who until then had found it hard to borrow. Then, in the second week of June, a banker in London ran away from his debts. This is the story of how his flight brought down a bank in the south-west of Scotland, and of why nobody could save it by simply paying more for money.

## A Bank for the Landowners of the South-West

After the Seven Years' War ended in 1763, trade with the American colonies grew quickly, and Glasgow became the main port for their tobacco. Merchants paid each other with bills of exchange, which are promises to pay a sum at a later date and which a bank would buy at a discount. Just before the crisis, Britain's overseas trade was booming:

{% capture code_trade %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

# export and import volumes with 1770 = 100
trade = pd.DataFrame(
    {
        "Exports": millennium["Export volumes"] / millennium["Export volumes"].loc["1770"] * 100,
        "Imports": millennium["Import volumes"] / millennium["Import volumes"].loc["1770"] * 100,
    }
).loc["1765":"1780"]

exports_1770_to_1771 = trade["Exports"].loc["1771"] / 100 - 1
exports_1771_to_1773 = trade["Exports"].loc["1773"] / trade["Exports"].loc["1771"] - 1
imports_1772_to_1773 = trade["Imports"].loc["1773"] / trade["Imports"].loc["1772"] - 1

# the balance sheet of the Ayr Bank, 1,237,043 pounds, against the GDP of 1772 in millions of pounds
balance_sheet_to_gdp = 1.237043 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1772"]
```
{% endcapture %}
{% include ft-chart.html id="c72-trade" src="/assets/data/article-charts.json" label="Export and import volumes of Britain, 1765 to 1780, with 1770 at 100" code=code_trade mcp="What were the export volumes and import volumes of the United Kingdom in each year from 1765 to 1780 according to the Bank of England's millennium of macroeconomic data, both rebased to 100 in 1770?" %}

**In 1771 Britain shipped about a fifth more goods abroad than the year before, much of it on credit.** The merchants who sent goods to the colonies borrowed on bills while they waited to be paid, and in Scotland that credit was scarce. The Edinburgh banks had cut their lending in the late 1760s, and landowners and merchants in the south-west complained that their improvements had stopped for want of money.

The Ayr Bank, formally Douglas, Heron and Company, was set up late in 1769 to give them that money. Its partners included the Dukes of Queensberry and Buccleuch and a large part of the Scottish landed class, and each of them was liable for all of its debts.[^kosmetatos] Adam Smith, who had been tutor to the Duke of Buccleuch, wrote that the bank "was more liberal than any other had ever been, both in granting cash-accounts, and in discounting bills of exchange".[^smith]

The money it lent so freely was not its own. Next to its deposits and its notes, the bank paid for a large part of its loans by drawing bills on bankers in London. When such a bill fell due, the bank paid it by drawing a new one, with interest and commission on top. Smith knew this from traders close to bankruptcy as "the well known shift of drawing and redrawing", and he reckoned it cost the bank more than it earned on the loans. It could go on only for as long as someone in London accepted the next bill.

## A Banker Flees and the Panic Reaches Scotland

On 10 June 1772 Alexander Fordyce, the leading partner of the London bank of Neale, James, Fordyce and Down, fled after his speculations in East India stock had gone wrong. Other houses stopped paying in the days after, and within two weeks, as the Scots Magazine put it, "a universal bankruptcy was expected, and the stoppage of every banker looked for".[^kosmetatos] London's share prices tell a different story:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

share_prices = millennium["Share prices"]

# every yearly change of the century, to rank the fall of 1773
yearly_changes = share_prices.loc["1700":"1800"].pct_change()
change_1772 = yearly_changes.loc["1772"]
change_1773 = yearly_changes.loc["1773"]
larger_falls = (yearly_changes < change_1773).sum()

# share prices with 1771 = 100
shares = (share_prices / share_prices.loc["1771"] * 100).loc["1760":"1780"]
```
{% endcapture %}
{% include ft-chart.html id="c72-shares" src="/assets/data/article-charts.json" label="Share prices in Britain, 1760 to 1780, with 1771 at 100" code=code_shares mcp="What was the share price index of the United Kingdom in each year from 1760 to 1780 according to the Bank of England's millennium of macroeconomic data, rebased to 100 in 1771?" %}

**Share prices hardly noticed the panic in the year it broke out, because the trouble was in the bills that merchants and bankers had signed for each other.** The share price index follows a few large companies, of which the East India Company was one, and none of them failed that summer.

The Bank of England is the reason the panic did not spread further in London. It quickly advanced credit to selected bankers and helped a group of City men to carry Glyn and Hallifax, an important private bank that had stopped, until it could pay again.[^lastresort]

For the Ayr Bank that help came too late. With so many London houses down, bills it had bought were refused, and it could no longer draw new ones. In Scotland its notes came back too. In the words of a contemporary, "the common people ran in crowds to draw specie for their notes", which means they wanted gold and silver for their paper. The two public banks in Edinburgh turned down the Ayr Bank's request for a loan, and on 24 June the Ayr Bank stopped paying. By the end of the year the crisis had reached Amsterdam, where the house of Clifford and Sons failed.

## A Price of Credit That Could Not Move

In a later panic the first thing to look at would be the rate at which the central bank lends. In 1772 that rate could not move. The usury laws set 5% as the most any lender could charge, and Bank Rate, the rate at which the Bank of England discounted bills, was already there. The ceiling was nothing new:

{% capture code_rates %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

rates = pd.DataFrame(
    {
        "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
        "Consols": millennium["Consols / long-term government bond yields"],
    }
).loc["1700":"1800"]

consols_1771_to_1773 = rates["Consols"].loc["1771":"1773"]

# what a private borrower at the ceiling paid above the government, in percentage points
gap_1772 = (rates["Bank Rate"] - rates["Consols"]).loc["1772"] * 100

# the millennium data ends in 2016, so continue Bank Rate with the monthly BIS policy rate, averaged per year
to_2016 = Economics(start_date="1700-01-01", end_date="2016-12-31").get_millennium_of_macroeconomic_data()
to_2016.index = to_2016.index.astype(str)

recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
monthly = recent.get_central_bank_policy_rate(period="monthly")["United Kingdom"]
monthly.index = monthly.index.astype(str)
yearly = monthly.groupby(monthly.index.str[:4]).mean()

bank_rate_to_2025 = pd.concat([to_2016["Bank Rate (%, calendar year average)"].loc["1700":"2016"], yearly.loc["2017":"2025"]])

first_year_above_5 = bank_rate_to_2025.loc["1823":][bank_rate_to_2025.loc["1823":] > 0.05].index[0]
average_2025 = bank_rate_to_2025.loc["2025"]
december_2025 = monthly.loc["2025-12"]
```
{% endcapture %}
{% include ft-chart.html id="c72-rates" src="/assets/data/article-charts.json" label="The yearly average of Bank Rate and the yield on consols in Britain, 1700 to 1800, and Bank Rate from 1700 to 2025" code=code_rates mcp="What were the calendar year average of Bank Rate and the consols yield of the United Kingdom in each year from 1700 to 1800 according to the Bank of England's millennium of macroeconomic data, and what was the monthly central bank policy rate of the United Kingdom from January 2017 to December 2025 according to the Bank for International Settlements?" %}

**Bank Rate sat at the legal maximum for a whole century, so a lender in trouble could be refused credit but never offered it at a higher price.** The yield on consols, government bonds without a maturity date, did not move in the crisis either, so nobody doubted the state.

With the price fixed, the Bank of England could only decide who got credit and on what terms. It offered the Ayr Bank twice the discounting it had before, on the condition that the bank shrank its note issue step by step and that its richest partners pledged their estates. The partners refused.[^kosmetatos]

Instead, the Ayr Bank raised money in London over that summer by selling life annuities, which pay the buyer a yearly sum for life and fell outside the usury laws. They cost the bank 12% to 14% a year. So a bank in trouble paid more than twice the legal maximum, simply because that was the only form of borrowing where the price was allowed to rise. That money kept the bank going for another year. In August 1773 it closed for good, and the partners spent decades paying its debts. Every creditor was paid in full, because the partners were liable without limit, but more than half of the partners ended up insolvent.[^kosmetatos]

The ceiling outlived the bank by half a century. Bank Rate only went below 5% again in 1822, and only in 1839 did its yearly average rise above the old maximum. In 2025 it averaged about 4.2%, a little under the level it was held at in 1772, and in December 2025 the Bank of England cut it to 3.75%.

## The Panic Reached the Colonies Through Tea and Tobacco

Merchants who could not discount their bills stopped buying. Exports fell in 1772 and again in 1773, and imports dropped in 1773. The economy as a whole had a rough few years too:

{% capture code_economy %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

real_gdp = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
economy = pd.DataFrame(
    {
        "Real GDP growth": millennium[f"{real_gdp} (growth rate)"],
        "Unemployment rate": millennium["Unemployment rate"],
    }
)

growth_1760_to_1771 = economy["Real GDP growth"].loc["1760":"1771"].mean()
years_of_falling_output = (economy["Real GDP growth"].loc["1760":"1771"] < 0).sum()
real_gdp_1771_to_1774 = millennium[real_gdp].loc["1774"] / millennium[real_gdp].loc["1771"] - 1
real_gdp_1771_to_1775 = millennium[real_gdp].loc["1775"] / millennium[real_gdp].loc["1771"] - 1

economy = economy.loc["1765":"1780"]
```
{% endcapture %}
{% include ft-chart.html id="c72-economy" src="/assets/data/article-charts.json" label="The growth of real GDP and the unemployment rate in Britain, 1765 to 1780" code=code_economy mcp="What were the growth rate of real GDP at market prices and the unemployment rate of the United Kingdom in each year from 1765 to 1780 according to the Bank of England's millennium of macroeconomic data?" %}

**Output fell in the year of the panic, but in the 18th century it often fell for other reasons.** Real GDP, the output of the economy after taking out price changes, was a few per cent lower in 1774 than in 1771 and had recovered a year later. A note of caution is due here. Output in that century depended on the harvest, and it had also fallen in five of the twelve years before 1772, so the yearly data shows when output fell but cannot say how much of the fall the panic caused.

The consequences that lasted were outside Britain. The East India Company owed money to the Bank of England and to the government and could not pay. In 1773 Parliament lent the company money, raised with Exchequer bills (short-term government IOUs), and allowed it to sell its unsold tea in America without the duty it paid in Britain.[^tea] The colonists in Boston answered the Tea Act by throwing the tea into the harbour in December of that year.

The colonies had bought on British credit and were left with the debts. Virginia was hit hardest, because it owed the most and because tobacco prices fell so low that a crop often did not cover what the planter owed.[^nyfed]

## Then and Now: In 1793 the Government Lent Where the Bank Would Not

Twenty-one years later credit seized up again under the same ceiling. In the first months of 1793 country banks failed across England, their notes were refused, and merchants could not get bills discounted in London. The Bank of England was not willing to lend on the security of goods, and this time the government stepped in. The two crises did not play out alike:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1700-01-01", end_date="1800-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

share_prices = millennium["Share prices"]
consols = millennium["Consols / long-term government bond yields"]
unemployment = millennium["Unemployment rate"]


def around(series: pd.Series, year: str, before: int = 5, after: int = 3) -> pd.Series:
    """The series from five years before a year to three years after it."""
    position = series.index.get_loc(year)
    window = series.iloc[position - before : position + after + 1]
    return window.set_axis(range(-before, after + 1))


# share prices with the year before the crisis = 100
shares = pd.DataFrame(
    {
        "1772": around(share_prices / share_prices.loc["1771"] * 100, "1772"),
        "1793": around(share_prices / share_prices.loc["1792"] * 100, "1793"),
    }
)
yields = pd.DataFrame({"1772": around(consols, "1772"), "1793": around(consols, "1793")})
jobs = pd.DataFrame({"1772": around(unemployment, "1772"), "1793": around(unemployment, "1793")})

# the Exchequer bills issued in 1793, 2.202 million pounds, against the GDP of 1793 in millions of pounds
bills_to_gdp = 2.202 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1793"]
```
{% endcapture %}
{% include ft-chart.html id="c72-1793" src="/assets/data/article-charts.json" label="Share prices, the consol yield and the unemployment rate in Britain, by years from 1772 and from 1793" code=code_then_now mcp="What were the share price index, the consols yield and the unemployment rate of the United Kingdom in each year from 1767 to 1775 and from 1788 to 1796 according to the Bank of England's millennium of macroeconomic data?" %}

**The crisis of 1793 hit share prices and jobs harder, mostly because Britain had just gone to war with France.** The war made the government a large borrower, and the yield on its bonds rose. In 1772 the state was at peace and its credit was never in question.

The response was different as well. A committee of the House of Commons found that the lack of credit had "already affected houses of undoubted solidity", and Parliament authorised Exchequer bills that commissioners lent to merchants at 5%, against goods or personal bonds worth twice the loan. Less than half of what Parliament allowed was ever issued. Henry Thornton, a banker who sat in Parliament, wrote afterwards that "the very expectation of a supply of Exchequer bills" had "created an idea of general solvency", and that "no part of the sum lent was lost".[^lacker]

My reading is that both episodes show the same gap. With the rate fixed at 5%, a lender in a panic could not be paid for the risk, so credit was refused instead of repriced, and a sound borrower was turned away with the unsound one. In 1793 the state filled that gap for anyone with good security, the same reasoning that applied two centuries later, when [loans from the United States and the IMF kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

This is why I would look at two things when a bank grows as fast as the Ayr Bank did. The first is how much of its funding has to be renewed within months, which for the Ayr Bank was about half of everything it owed. The second is what it pays for new money once the ordinary lenders say no. This reading has a limit. The annuity rate is known only because the bank's papers survived, and in most panics of that century nobody recorded what the refused borrowers went on to pay.

[^kosmetatos]: [Paul Kosmetatos, The winding up of the Ayr Bank, 1772-1816 (2014)](http://www.econsoc.hist.cam.ac.uk/docs/CWPESHnumber19April2014.pdf){:target="_blank"}
[^smith]: [Adam Smith, The Wealth of Nations (1776), Book II, chapter 2](https://www.gutenberg.org/ebooks/3300){:target="_blank"}
[^lastresort]: [Paul Kosmetatos, Last resort lending before Henry Thornton? (2019)](https://academic.oup.com/ereh/article/23/3/299/5045992){:target="_blank"}
[^tea]: [The Tea Act of 1773 (13 Geo. 3 c. 44)](https://www.legislation.gov.uk/apgb/Geo3/13/44/contents){:target="_blank"}
[^nyfed]: [Federal Reserve Bank of New York, the credit and commercial crisis of 1772 (2014)](https://libertystreeteconomics.newyorkfed.org/2014/03/crisis-chronicles-the-credit-and-commercial-crisis-of-1772/){:target="_blank"}
[^lacker]: [Jeffrey M. Lacker, Last-Resort Lending: Classical Thought vs. Modern Federal Reserve Practice (2024)](https://www.mercatus.org/media/176236/download){:target="_blank"}

### Data and method

**Source:** all series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1700 to 1800, and for Bank Rate up to 2016. For Bank Rate from 2017 to 2025 the monthly [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements.

**How the series is built:** the dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year. Trade volumes come from the customs ledgers, which valued goods at fixed official prices. Real GDP and the unemployment rate for the 18th century are reconstructions, and the share price index follows a few large companies in London.

**What I did to it:** I set export and import volumes to 100 in 1770 and share prices to 100 in 1771, and put share prices, the consol yield and unemployment of 1767 to 1775 next to those of 1788 to 1796 by their distance in years to 1772 and 1793, with share prices at 100 in the year before each crisis. For the second tab of the Bank Rate chart I continue the dataset's yearly average after 2016 with the average of the twelve monthly policy rates of each year, which gives the same 0.4% for 2016 as the dataset. The Ayr Bank's balance sheet of £1,237,043 in June 1772 is about 0.9% of the dataset's nominal GDP of that year, £136 million, and the £2,202,000 of Exchequer bills issued in 1793 about 1.1% of the £202 million of 1793. The dataset's GDP is for the United Kingdom in its later borders, so both shares are slightly lower than they would be for Great Britain alone.

**Limits:** yearly data cannot show the weeks of June 1772. The dates, the balance sheet of the Ayr Bank, the Bank of England's offer, the annuities and the losses are from Kosmetatos (2014) below and are not in the dataset, and his own total of the losses from the accounts of 1816 is £657,206, a little under the £663,397 usually quoted. The quotes of Smith are from Book II, chapters 2 and 4, of 'The Wealth of Nations'. The dates between which Bank Rate stood at 5% are from the Bank's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx){:target="_blank"}. The figures and quotes for 1793 are from Lacker (2024) below.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul Kosmetatos, "[The winding up of the Ayr Bank, 1772-1816](http://www.econsoc.hist.cam.ac.uk/docs/CWPESHnumber19April2014.pdf){:target="_blank"}" (Cambridge Working Papers in Economic and Social History 19, 2014), with the bank's balance sheet of June 1772 and the accounts of its liquidation, and his "[Last resort lending before Henry Thornton?](https://academic.oup.com/ereh/article/23/3/299/5045992){:target="_blank"}" (European Review of Economic History, 2019) on what the Bank of England did in 1763 and in 1772 to 1773. Adam Smith, "[An Inquiry into the Nature and Causes of the Wealth of Nations](https://www.gutenberg.org/ebooks/3300){:target="_blank"}" (1776), of which Book II, chapter 2, has the Ayr Bank without naming it. Richard B. Sheridan, "[The British Credit Crisis of 1772 and the American Colonies](https://doi.org/10.1017/S0022050700110411){:target="_blank"}" (Journal of Economic History, 1960), on the debts of the colonies. Jeffrey M. Lacker, "[Last-Resort Lending: Classical Thought vs. Modern Federal Reserve Practice](https://www.mercatus.org/media/176236/download){:target="_blank"}" (Mercatus Center, 2024), of which section 7 covers the Exchequer bills of 1793.

{% include ft-charts-script.html %}
