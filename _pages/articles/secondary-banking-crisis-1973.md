---
title: "Britain's Secondary Banking Crisis of 1973 and the Lifeboat"
seo_title: "Secondary Banking Crisis 1973: Fringe Banks and the Lifeboat"
date: 2034-07-04 15:00:00 +0200
last_modified_at: 2034-07-04
permalink: /articles/secondary-banking-crisis-1973
excerpt: "Britain's fringe banks borrowed short and lent on property. When the money stopped in late 1973, the Bank of England and the clearing banks lent almost £1.3 billion to keep the run from spreading."
description: "The secondary banking crisis of 1973 in data: lending grew 35% in 1972, rates hit 13% and the Bank of England's lifeboat lent up to £1.3 billion to 26 fringe banks."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the early 1970s dozens of small lenders in London took money for a few weeks at a time and lent it out for years on offices and building land. In the winter of 1973 that money stopped coming."
cover:
  image: /assets/images/articles/secondary-banking-crisis-1973/cover.jpg
  alt: "Faded colour photograph of Ludgate Hill in London seen from the steps of St Paul's Cathedral in September 1973, with the statue of Queen Anne, new office blocks on both sides, a church spire and a building crane in the haze behind."
  credit: "London, September 1973, view from St Paul's on a foggy Sunday, family photos of Infrogmation, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:London_September_1973_-_View_from_St_Paul%27s_on_a_Foggy_Sunday.jpg"
  position: "50% 45%"
  creator: "Family photos of Infrogmation"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At the end of November 1973 London and County Securities, a listed lender with about £60 million of deposits, could no longer renew the money it had borrowed in the London money markets. Within weeks a whole group of similar firms was in the same position. On 28 December the Bank of England and the English and Scottish clearing banks met for the first time as a Control Committee under the Bank's Deputy Governor, the group that became known as the lifeboat.[^boe]

How did a boom in property lending turn into a run on a whole class of lenders, and why did it not reach the large banks? These firms, the secondary or fringe banks, borrowed for weeks and lent for years, mostly on property. When interest rates went to 13% and property stopped rising, the companies and banks that had lent to them took their money back. The lifeboat lent it back to them, at most almost £1.3 billion, and the run stayed outside the banking system proper, although eight of the 26 firms it supported failed anyway. I follow it in the Bank of England's millennium dataset and in series of the OECD and the Bank for International Settlements, from 1963 to 1977.

## Lending Grew by a Third in a Single Year

For most of the 1960s the Bank of England kept a ceiling on how much each bank could lend. That left room for firms that were not banks, and so not under the ceiling, to lend to the borrowers the banks had to turn away, often at high rates. Many of them held a certificate from the Board of Trade under section 123 of the Companies Act 1967, which only freed them from the moneylending laws but gave the impression that the government had recognised them as banks. Nobody supervised them. In 1971 the Bank dropped the ceilings, in a policy it called competition and credit control, and expected the fringe to shrink once the real banks could compete again.[^boe] Instead lending of every kind took off:

{% capture code_credit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1980-12-31", rounding=None)

credit = economics.get_millennium_of_macroeconomic_data(series=["Credit", "Broad Money"])
credit.index = credit.index.astype(str)

# growth over each year
growth = credit.pct_change().loc["1963":"1980"]
average_1963_to_1970 = growth.loc["1963":"1970", "Credit"].mean()
```
{% endcapture %}
{% include ft-chart.html id="sec-credit" src="/assets/data/article-charts.json" label="Growth of bank credit and broad money in the United Kingdom, 1963 to 1980" code=code_credit mcp="By how much did credit and broad money in the United Kingdom grow in each year from 1963 to 1980 according to the Bank of England's millennium of macroeconomic data?" %}

**Lending to households and companies grew 35% in 1972, more than three times its usual pace of the 1960s.**

The government wanted that. From the middle of 1971 it was trying to bring down unemployment, and cheap, plentiful credit was meant to get companies investing. They hardly did, so the banks had money left over, and they lent much of it on in the money markets, the market where banks, companies and pension funds lend to each other for days or weeks. The fringe banks found they could take large sums there for only a little more than a bank paid.[^boe]

## Property Was the Hedge Everyone Wanted

Where the money went was property. Planning rules of the late 1960s had stopped many new office projects, so by the early 1970s offices in London were scarce and rents rose fast. With inflation rising, people treated property as the safest place for their money, a belief the Bank of England later said "was adhered to in some quarters with blind assurance".[^boe] The clearing banks were asked from August 1972 to hold back on lending to property developers, which left more of that business to the fringe. Homes, for which the data goes back far enough, give an idea of the boom:

{% capture code_houses %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1968-01-01", end_date="1978-12-31", rounding=None)

nominal = economics.get_house_prices(countries="United Kingdom", quarterly=True)
real = economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)
nominal.index = nominal.index.astype(str)
real.index = real.index.astype(str)

# the average of 1970 is 100
nominal = nominal / nominal.loc["1970Q1":"1970Q4"].mean() * 100
real = real / real.loc["1970Q1":"1970Q4"].mean() * 100
rise_1971_to_1973 = nominal.loc["1973Q4"] / nominal.loc["1971Q4"] - 1
fall_after_inflation = real.loc["1977Q2"] / real.loc["1973Q3"] - 1
```
{% endcapture %}
{% include ft-chart.html id="sec-houses" src="/assets/data/article-charts.json" label="House prices in the United Kingdom in money and after inflation, 1968 to 1978, average of 1970 at 100" code=code_houses mcp="What were the house prices of the United Kingdom in each quarter from 1968 to 1978, nominal and adjusted for inflation, according to the OECD?" %}

**House prices rose by four fifths in the two years to the end of 1973.**

Offices and building land went up faster still, and their prices depended on what a developer could borrow and what tenants would pay later. Both turned against them in a short time. In December 1972 the government froze business rents as part of its fight against inflation, and in 1973 the cost of borrowing went up steeply. Prices of homes never really fell in money afterwards. After inflation they lost about a third by the middle of 1977, a fall I look at more closely in the [history of UK house prices](/articles/uk-house-prices-history).

## At 13% the Deposits Stopped Rolling Over

The first half of 1973 was one long currency crisis, and from May the pound began to fall. To defend it and to slow the growth of money, the Bank of England raised its rate in big steps, then called minimum lending rate:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1977-12-31", rounding=None)

rate = economics.get_central_bank_policy_rate(countries="United Kingdom")["United Kingdom"]

# the rate at the end of each month
rate.index = rate.index.to_timestamp()
rate = rate.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="sec-rate" src="/assets/data/article-charts.json" label="Bank Rate and minimum lending rate in the United Kingdom at the end of each month, 1970 to 1977" code=code_rate mcp="What was the central bank policy rate of the United Kingdom at the end of each month from 1970 to 1977 according to the Bank for International Settlements?" %}

**In July 1973 the rate went from 7.5% to 11.5% within a week, and in November to 13%.**

For a lender that had to find new money every few weeks, that was the cost of every loan going up at once, while the property behind the loans was suddenly worth less. London and County was the first to break. It had held a section 123 certificate since 1967, its troubles had been in the newspapers for months, and a respected City banker who had joined to strengthen it resigned within five months. In the House of Commons on 3 December Geoffrey Howe, the minister for trade and consumer affairs, said that "the House must be concerned about the position of the small depositors".[^howe] The bigger worry was the professional lenders in the money markets, who started to pull their money from every firm that looked like London and County. As the Bank put it, "the problem was to avoid a widening circle of collapse through the contagion of fear."[^boe]

The lifeboat worked through the bank closest to each troubled firm, which looked at its books and reported back. A firm got support if it was still solvent, had taken a real amount of deposits from the public, and had no large shareholder that could be expected to rescue it. The money that had left the fringe had mostly gone to the clearing banks, so in effect they lent it back, at a market rate plus a margin. They shared the risk by size, and the Bank of England took a tenth. By the end of March 1974, 21 firms were being kept afloat.[^boe]

## The Lifeboat Held While Shares Lost Seven Tenths

The year that followed was a hard one for Britain's economy. The price of oil had quadrupled, a miners' strike put industry on a three-day week, and an election in February brought a new government. Property values, which peaked in the last quarter of 1973, began to tumble in the spring. Share prices had been falling since the summer of 1972:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1970-01-01", end_date="1977-12-31", rounding=None)

shares = economics.get_share_prices(countries="United Kingdom", period="monthly")["United Kingdom"]
shares.index = shares.index.astype(str)

# August 1972, the highest month, is 100
shares = shares / shares.loc["1972-08"] * 100
fall_to_low = shares.min() / 100 - 1
rebound = shares.loc["1975-06"] / shares.min()
```
{% endcapture %}
{% include ft-chart.html id="sec-shares" src="/assets/data/article-charts.json" label="Share prices in the United Kingdom, monthly, 1970 to 1977, August 1972 at 100" code=code_shares mcp="What was the share price index of the United Kingdom in each month from 1970 to 1977 according to the OECD?" %}

**By December 1974 British share prices were 70% below their level of August 1972.**

The banks were only part of that fall. Oil, inflation of 16% in 1974 and fears for company profits weighed on every share, and the data can't say how much of the fall was the banking crisis. Next to that, inside the lifeboat what had started as a shortage of cash became a question of solvency. The Stern Group, a property company, collapsed in June with debts of more than £100 million, and two large finance houses with big property loans, First National Finance Corporation and United Dominions Trust, came to depend on the support. By August the lifeboat's commitments neared £1.2 billion, about 40% of the clearing banks' own capital and reserves, and the banks refused to go further. From then on new risks were for the Bank of England alone.[^boe]

The support held. In early 1975 shares more than doubled within six months, and in March the lifeboat's lending peaked at £1,285 million. Of the 26 firms it supported, 18 kept trading in some form and eight went into receivership or liquidation, London and County among them. The Bank took on more cases by itself, such as the banking arm of Slater Walker in late 1975. The Banking Act 1979 then put every firm that took deposits from the public under the Bank's supervision and set up a fund to protect small depositors.[^act]

## Then and Now: In 1991 the Clearing Banks Said No

Fifteen years later the same thing happened on a smaller scale. In the late 1980s lending again grew by about a fifth a year, a group of small banks lent heavily on property and funded it in the wholesale markets, and the property market turned after interest rates rose to about 15% in 1989. In July 1991 the Bank of England closed the Bank of Credit and Commerce International (BCCI) for fraud. Local councils that lost money there withdrew almost all their short-term deposits from small banks, and foreign banks pulled back too. Lending growth, in the boom and after it:

{% capture code_then %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31", rounding=None)

credit = economics.get_millennium_of_macroeconomic_data(series="Credit")
credit.index = credit.index.astype(str)
growth = credit["Credit"].pct_change().loc["1980":"2000"]

# credit to households and companies against GDP, to the fourth quarter of 2025
ratio = economics.get_credit_to_gdp_ratio(countries="United Kingdom")["United Kingdom"]
ratio.index = ratio.index.astype(str)
ratio = ratio.loc["1963Q1":"2025Q4"]
```
{% endcapture %}
{% include ft-chart.html id="sec-then" src="/assets/data/article-charts.json" label="Growth of bank credit in the United Kingdom, 1980 to 2000, and credit to households and companies against GDP, 1963 to 2025" code=code_then mcp="What was the ratio of credit to the private non-financial sector to GDP in the United Kingdom in each quarter from 1963 to 2025 according to the Bank for International Settlements?" %}

**Between 1990 and 1994, 25 small banks failed in some sense.**

The Bank of England tried the lifeboat again and asked the clearing banks to keep lending to the small banks. This time they would not, perhaps because the small banks were too small to threaten them and the market was more competitive, and the Bank gave the support itself.[^small] In both episodes the warning came years before the run: lending growing far faster than the economy, much of it on property, financed with money that could leave within weeks. The measure that sums up the first part is credit against GDP. It was about 64% in late 1973 and 186% at its peak in early 2010. At the end of 2025 it stood at about 131%. The second part, how much of a lender's funding is short-term money from other institutions, doesn't show in any national series, and it is the part that turned a property slump into a run in 1973 and 1991.

[^boe]: [Bank of England, The secondary banking crisis and the Bank of England's support operations, Quarterly Bulletin, June 1978](https://www.bankofengland.co.uk/quarterly-bulletin/1978/q2/the-secondary-banking-crisis-and-the-bank-of-englands-support-operations){:target="_blank"}
[^howe]: [House of Commons, London and County Securities Limited, Hansard, 3 December 1973](https://api.parliament.uk/historic-hansard/commons/1973/dec/03/london-and-county-securities-limited){:target="_blank"}
[^act]: [Banking Act 1979, legislation.gov.uk](https://www.legislation.gov.uk/ukpga/1979/37){:target="_blank"}
[^small]: [Balluck, Galiay, Ferrara and Hoggarth, The small bank failures of the early 1990s: another story of boom and bust, Bank of England Quarterly Bulletin, 2016 Q1](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/2016/the-small-bank-failures-of-the-early-1990s-another-story-of-boom-and-bust.pdf){:target="_blank"}

### Data and method

**Source:** credit and broad money come from the Bank of England's [A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"} (Thomas and Dimsdale, version 3.1), yearly to 2016. House prices are the OECD's analytical house price indicators, quarterly from 1968. Share prices are the OECD's monthly index for the United Kingdom. The policy rate and credit against GDP come from the Bank for International Settlements, the rate daily and credit quarterly to the fourth quarter of 2025. The amounts of lifeboat support, the number of firms and the dates of the crisis come from the Bank of England's account of 1978.

**How the series is built:** credit is lending to households and companies in pounds at the end of each year, and broad money is the money they hold, mostly deposits. The policy rate is Bank Rate until the autumn of 1972 and minimum lending rate after it. The share index is an average over each month. Credit against GDP covers all lending to households and companies outside finance, from banks and from other lenders, against GDP over the past four quarters.

**What I did to it:** growth rates are the change from one year-end to the next. House prices are set to 100 at the average of 1970, and after inflation means divided by the price index of consumer spending, as the OECD does. Share prices are set to 100 in August 1972, their highest month. The policy rate is the rate at the end of each month.

**Limits:** the fringe banks lent mostly on offices, shops and development land, and there is no price index for those this far back, so house prices only show the direction of the property market. The share index fell for several reasons at once, and the data can't separate the banking crisis from oil and inflation. The amounts lent by the lifeboat are not in a dataset and are taken from the Bank of England's own account.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all four datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the data behind it.

**Further reading:** the Bank of England, "[The secondary banking crisis and the Bank of England's support operations](https://www.bankofengland.co.uk/quarterly-bulletin/1978/q2/the-secondary-banking-crisis-and-the-bank-of-englands-support-operations){:target="_blank"}" (1978), the Bank's own account with the lifeboat's lending by quarter. Andrew Logan, "[The United Kingdom's small banks' crisis of the early 1990s: what were the leading indicators of failure?](https://www.bankofengland.co.uk/working-paper/2001/the-uks-small-banks-crisis-of-the-early-1990s){:target="_blank"}" (Bank of England working paper 139, 2001), which finds that fast loan growth in the boom was the best early sign of a later failure.

{% include ft-charts-script.html %}
