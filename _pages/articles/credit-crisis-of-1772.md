---
title: "The Credit Crisis of 1772 and the Fall of the Ayr Bank"
date: 2028-11-28 15:00:00 +0100
last_modified_at: 2028-11-28
permalink: /articles/credit-crisis-of-1772
excerpt: "On 10 June 1772 a London banker fled after losing on East India stock. Two weeks later the Ayr Bank stopped payment with a balance sheet of £1.24 million, 0.9% of British GDP, built in little more than two years."
description: "The credit crisis of 1772: a London banker fled, the Ayr Bank stopped payment with a balance sheet of 0.9% of British GDP, and real GDP fell 2.6% that year."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A Scottish bank lent for years with money it had to keep borrowing again in London, under a law that kept every lender at 5%. Adam Smith watched it fail and wrote it into 'The Wealth of Nations'."
key_points:
  - "The Ayr Bank stopped paying coin for its notes on 24 June 1772 with a balance sheet of £1.24 million, which is 0.9% of the British GDP of that year and about 12 times its paid-up capital."
  - "Bank Rate stood at 5% from April 1719 to June 1822, the most the usury laws allowed, and the yield on consols was 3.4% in 1771, 1772 and 1773. The Ayr Bank then borrowed about £450,000 at 12% to 14%."
  - "Real GDP fell 2.6% in 1772 and exports fell 10.8% between 1771 and 1773, but output also fell in five of the twelve years before, so the yearly data cannot say how much of it the panic caused."
cover:
  image: /assets/images/articles/credit-crisis-of-1772/cover.jpg
  alt: "A coloured print of Leadenhall Street in London, with the stone front of East India House on the right, a row of brick houses, a loaded cart and a coach with horses in the street."
  credit: "The house occupied by the East India Company in Leadenhall Street, as refaced in 1726, print after a drawing by Thomas Malton of 1800, Rijksmuseum, CC0 (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Gezicht_op_de_Leadenhall_Street,_met_rechts_het_East_India_House,_te_Londen_The_house_occupied_by_the_East_India_Company_in_Leadenhall_Street,_as_refaced_in_1726_(titel_op_object),_RP-P-2018-2131.jpg"
  position: "50% 60%"
  creator: "William Griggs, after Thomas Malton"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 10 June 1772 Alexander Fordyce, the leading partner of the London bank of Neale, James, Fordyce and Down, fled from his creditors after his speculations in East India stock had gone wrong. Two weeks later, on 24 June, the Ayr Bank in Scotland stopped paying coin for its notes. It had built a balance sheet of £1.24 million in little more than two years, which is 0.9% of the British GDP of that year and about 12 times its paid-up capital.

How did one banker's flight in London bring down a bank in the south-west of Scotland, and what did the credit crisis of 1772 cost Britain? The Ayr Bank had made loans for years with money that it borrowed in London on bills, which it had to keep renewing, and when the London houses failed it could not borrow again. Real GDP fell 2.6% in 1772, exports fell 10.8% between 1771 and 1773, and share prices fell 7.5% in 1773. The episode shows what happens to a bank that funds long loans with short debt once the lenders stop renewing, and it happened in a country where the law kept the price of credit at 5%, so that nobody could pay more to keep a lender. I use the Bank of England's millennium dataset for Britain from 1700 to 1800.

## Exports Rose 20% in 1771 on Borrowed Money

After the Seven Years' War ended in 1763, trade with the American colonies grew quickly, and Glasgow became the main port for their tobacco. Merchants paid each other with bills of exchange, which are promises to pay a sum at a later date and which a bank would buy at a discount. Export and import volumes show how fast that trade grew just before the crisis:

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

**Export volumes were 20% higher in 1771 than in 1770, the largest rise in a single year between 1765 and 1780.** Goods went to the colonies on credit, and the merchants who shipped them borrowed on bills until they were paid. In Scotland that credit was scarce. The Edinburgh banks had cut their lending in 1768 and 1769, and landowners and merchants in the south-west complained that improvements had stopped for want of money.

The Ayr Bank, formally Douglas, Heron and Company, was set up on 6 November 1769 to give them that money. Its 136 founding partners included the Dukes of Queensberry and Buccleuch, and by 1772 there were 237 of them, each liable for all of its debts. Adam Smith, who had been tutor to the Duke of Buccleuch, wrote in 'The Wealth of Nations' that the bank 'was more liberal than any other had ever been, both in granting cash-accounts, and in discounting bills of exchange'.

Its balance sheet on the day it stopped shows how it was paid for. The bank had lent about £828,000 at its branches and agencies, against deposits of £300,000 and notes in circulation of £224,000. The largest item was £600,000 of drafts on its correspondents in London.

That last item was the weak one. When a bill on London fell due, the bank drew a new one to pay it, with interest and commission on top. Smith knew the practice from traders close to bankruptcy as 'the well known shift of drawing and redrawing'. He put what the bank paid for it at upwards of 8% a year, on money that it lent out at 5%, and it could go on only for as long as someone in London accepted the next bill.

## Share Prices Fell 7.5%, a Year After the Panic

The panic started in London. Fordyce had lost more on East India stock than his bank could pay, other houses stopped in the days after, and by 22 June, as the Scots Magazine put it, 'a universal bankruptcy was expected, and the stoppage of every banker looked for'. The yearly index of share prices hardly registers it:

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

**Share prices were 2.1% higher on average in 1772 than in 1771 and fell 7.5% in 1773, and 17 other years of the 18th century had a larger fall.** The index follows a few large companies, of which the East India Company was one, and none of them failed in June 1772. The panic was in the bills that merchants and private bankers had signed for each other, and those have no price index.

The Bank of England is the reason it did not go further in London. It quickly advanced credit to selected bankers and helped a group of City men to carry Glyn and Hallifax, an important private bank that had stopped, until it could pay again.

For the Ayr Bank that came too late. With the failure of so many London houses, about £180,000 of the bills it held were refused, and it could not draw new ones. Its notes came back as well, and in the words of a contemporary 'the common people ran in crowds to draw specie for their notes'. The two public banks in Edinburgh turned down a request for £20,000 each, and on 24 June it stopped paying. By the end of 1772 the crisis had reached Amsterdam, where the house of Clifford and Sons failed.

The fall in shares came in 1773, the year in which the East India Company itself needed a loan from the state. By 1775 the index was back at 99.4, with 1771 at 100.

## Bank Rate Stayed at 5%, as It Did From 1719 to 1822

In a later panic the first thing to look at would be the rate at which the central bank lends. In 1772 that rate could not move. The usury laws set 5% as the most that any lender could charge, and Bank Rate, the rate at which the Bank of England discounted bills, was already there. Bank Rate and the yield on government bonds over the whole century:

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
```
{% endcapture %}
{% include ft-chart.html id="c72-rates" src="/assets/data/article-charts.json" label="The yearly average of Bank Rate and the yield on consols in Britain, 1700 to 1800" code=code_rates mcp="What were the calendar year average of Bank Rate and the consols yield of the United Kingdom in each year from 1700 to 1800 according to the Bank of England's millennium of macroeconomic data?" %}

**Bank Rate stood at 5% from April 1719 to June 1822, and the yield on consols was 3.4% in 1771, in 1772 and in 1773.** Consols are government bonds without a maturity date, and their yield says what the state paid to borrow. It did not move in the crisis, so lenders never doubted the government. A private borrower at the ceiling paid 1.6 percentage points more than the state, in the panic as in the year before it.

With the price fixed, the Bank of England could only decide who got credit and on what terms. It offered the Ayr Bank to double its discount facility to £300,000, on the condition that the bank reduced its note issue by £50,000 every six months and that its richest partners gave their personal bonds and mortgages on their estates. The partners refused.

Over the summer of 1772 the bank instead raised about £450,000 in London by selling life annuities, which fell outside the usury laws, at 12% to 14% a year. So a bank in trouble paid more than twice the legal maximum for credit, and the annuities cost it at least £33,000 a year more than it earned in interest.

The annuities kept the bank open for another year. On 12 August 1773 it closed for good, and the partners spent decades paying. The loss usually quoted is £663,397, or 0.5% of the GDP of 1772. Every creditor was paid in full, because the partners were liable without limit, and more than half of them ended up insolvent.

Smith drew two lessons from it in 1776. A bank should discount real bills, which a merchant draws on a buyer for goods sold, and not bills that only renew an older debt. And he wanted to keep the ceiling on interest, a little above the lowest market rate, so that money would go to 'sober people' and not to 'prodigals and projectors' who are willing to pay anything.

## Real GDP Fell 2.6% in 1772 and 2.2% in 1774

Merchants who could not discount their bills stopped buying, and the trade chart above has the result. Export volumes fell 10.8% between 1771 and 1773, and imports fell 11.8% in 1773 alone. Output and jobs in the same years:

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

**Real GDP fell 2.6% in 1772, grew 1.8% in 1773 and fell 2.2% in 1774, which left it 3.0% below the level of 1771.** It was back at that level in 1775. The unemployment rate rose from 3.6% in 1771 to 4.3% in 1772 and 4.6% in 1774.

A note of caution is due here. Output in the 18th century depended on the harvest, and real GDP had also fallen in five of the twelve years from 1760 to 1771, when growth averaged 0.9% a year. A fall of 2.6% in one year was nothing unusual, so the yearly data shows the timing and cannot say how much of it the panic caused.

The consequences that lasted were outside Britain. The East India Company owed money to the Bank of England and to the government and could not pay. In 1773 Parliament [lent it money raised with Exchequer bills](https://www.legislation.gov.uk/apgb/Geo3/13/64/contents){:target="_blank"} and [allowed it to export its unsold tea free of duty](https://www.legislation.gov.uk/apgb/Geo3/13/44/contents){:target="_blank"}, the act that colonists in Boston answered by throwing the tea into the harbour in December of that year.

The colonies, which had bought on British credit, were left with the debts. The Federal Reserve Bank of New York's [account of the crisis](https://libertystreeteconomics.newyorkfed.org/2014/03/crisis-chronicles-the-credit-and-commercial-crisis-of-1772/){:target="_blank"} describes Virginia as hit hardest, because it owed the most and because tobacco prices fell so low that a crop often did not cover the planter's debts.

## Then and Now: In 1793 the Treasury Lent £2.2 Million at the Same 5%

Twenty-one years later credit seized up again under the same ceiling. In the first months of 1793 country banks failed across England, their notes were refused, and merchants could not get bills discounted in London. The Bank of England was not willing to lend on the security of goods, and this time the government did. Share prices, the consol yield and unemployment around both years:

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

**Share prices fell 12.9% in 1793, against 7.5% in 1773, and the consol yield rose from 3.3% in 1792 to 4.0%, where it had stayed at 3.4% in 1772.** Unemployment went from 3.8% in 1792 to 5.4% in 1793 and 7.7% in 1794. Most of that difference is the war with France, which began in February 1793 and made the government a large borrower. In 1772 the state was at peace and its credit was never in question.

The response was different. A committee of the House of Commons found that the lack of credit had 'already affected houses of undoubted solidity', and Parliament authorised £5 million of Exchequer bills, which commissioners lent to merchants at 5% against goods or personal bonds worth twice the loan. The act received royal assent on 9 May 1793. A borrower could sell the bills or have the Bank of England discount them for notes.

Only £2,202,000 was issued, 1.1% of the GDP of 1793. Henry Thornton, a banker who sat in Parliament, wrote afterwards that 'the very expectation of a supply of Exchequer bills' had 'created an idea of general solvency', and that 'no part of the sum lent was lost'.

My reading is that both episodes show the same gap. With the rate fixed at 5%, a lender in a panic could not be paid for the risk, so credit was refused instead of repriced, and a sound borrower was turned away with the unsound one. In 1772 the Bank filled that gap for a few London bankers and offered the Ayr Bank terms it would not take. In 1793 the state filled it for anyone with good security, the reasoning that also applied two centuries later, when [loans from the United States and the IMF kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

This is why I would look at two things when a bank grows as fast as the Ayr Bank did. The first is how much of its funding has to be renewed within months, which was £600,000 of £1.24 million in June 1772. The second is what it pays for new money when the ordinary lenders say no, which was 12% to 14% against a legal 5%. The reading has a limit. The annuity rate is known only because the bank's papers survived, and in most panics of that century nobody recorded what the refused borrowers went on to pay.


### Data and method

**Source:** all series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1700 to 1800.

**How the series is built:** the dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year. Trade volumes come from the customs ledgers, which valued goods at fixed official prices. Real GDP and the unemployment rate for the 18th century are reconstructions, and the share price index follows a few large companies in London.

**What I did to it:** I set export and import volumes to 100 in 1770 and share prices to 100 in 1771, and put share prices, the consol yield and unemployment of 1767 to 1775 next to those of 1788 to 1796 by their distance in years to 1772 and 1793, with share prices at 100 in the year before each crisis. The gap between Bank Rate and consols is one minus the other. The 0.9% of GDP is the Ayr Bank's balance sheet of £1,237,043 against the nominal GDP of 1772 in the dataset, £136 million, and the 1.1% is £2,202,000 against the £202 million of 1793. The dataset's GDP is for the United Kingdom in its later borders, so both shares are slightly lower than they would be for Great Britain alone.

**Limits:** yearly data cannot show the weeks of June 1772. The dates, the balance sheet of the Ayr Bank, the Bank of England's offer, the annuities and the losses are from Kosmetatos (2014) below and are not in the dataset, and his own total from the accounts of 1816 is £657,206, a little under the £663,397 usually quoted. The quotes of Smith are from Book II, chapters 2 and 4, of 'The Wealth of Nations'. The dates between which Bank Rate stood at 5% are from the Bank's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xlsx){:target="_blank"}. The figures and quotes for 1793 are from Lacker (2024) below.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Paul Kosmetatos, "[The winding up of the Ayr Bank, 1772-1816](http://www.econsoc.hist.cam.ac.uk/docs/CWPESHnumber19April2014.pdf){:target="_blank"}" (Cambridge Working Papers in Economic and Social History 19, 2014), with the bank's balance sheet of June 1772 and the accounts of its liquidation, and his "[Last resort lending before Henry Thornton?](https://academic.oup.com/ereh/article/23/3/299/5045992){:target="_blank"}" (European Review of Economic History, 2019) on what the Bank of England did in 1763 and in 1772 to 1773. Adam Smith, "[An Inquiry into the Nature and Causes of the Wealth of Nations](https://www.gutenberg.org/ebooks/3300){:target="_blank"}" (1776), of which Book II, chapter 2, has the Ayr Bank without naming it. Richard B. Sheridan, "[The British Credit Crisis of 1772 and the American Colonies](https://doi.org/10.1017/S0022050700110411){:target="_blank"}" (Journal of Economic History, 1960), on the debts of the colonies. Jeffrey M. Lacker, "[Last-Resort Lending: Classical Thought vs. Modern Federal Reserve Practice](https://www.mercatus.org/media/176236/download){:target="_blank"}" (Mercatus Center, 2024), of which section 7 covers the Exchequer bills of 1793.

{% include ft-charts-script.html %}
