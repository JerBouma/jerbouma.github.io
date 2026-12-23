---
title: "Overend Gurney 1866 and the Lender of Last Resort"
date: 2031-07-08 15:00:00 +0200
last_modified_at: 2029-09-25
permalink: /articles/overend-gurney-crisis-1866
excerpt: "In May 1866 the largest discount house in London stopped payment. The Bank of England let it fail and then lent to the rest of the City, at a price that set the rule for later panics."
description: "The Overend Gurney crisis of 1866: the Bank of England let the discount house fail, lent £4 million in a day and held Bank Rate at 10% for three months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the spring of 1866 the largest house in the London money market closed its doors, and the City turned to the Bank of England to see what it would do."
cover:
  image: /assets/images/articles/overend-gurney-crisis-1866/cover.jpg
  alt: "A wood engraving of a crowd of men in top hats, women and policemen pressing towards the closed door of the banking house of Overend, Gurney and Company in London on 11 May 1866."
  credit: "In front of the London banking house Overend, Gurney and Company on 11 May 1866, wood engraving from Die Gartenlaube (1866), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Die_Gartenlaube_(1866)_b_381.jpg"
  position: "50% 40%"
  creator: "Die Gartenlaube"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At half past three on a Thursday afternoon in May 1866, a notice went up on the door of Overend, Gurney and Company in Lombard Street, the street of banks in the City of London. The house had suspended payment. It was the largest discount house in London, a firm that borrowed spare money from banks and lent it to merchants, and the next morning the street outside was full of people who wanted to know whether their own bank would still open. The whole City waited for one answer, which was what the Bank of England would do. This is the story of that answer, and of why central banks are still measured against it.

## A Safe Business Turned to Long Loans

Overend Gurney made its name with bills of exchange, the short-term promises to pay that merchants used among each other. It bought those bills at a discount, for a little less than they would later pay out, with money that banks left with it and could ask back at any moment. By the 1850s it held as much of that money as its three main rivals together. That is a safe business for as long as the bills fall due soon and are paid. From 1859 a new generation of partners lent the same deposits out for years at a time, to shipping lines, ironworks, railways and plantations, while the whole country was building. Investment and share prices both climbed in the years after 1860:

{% capture code_boom %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="1875-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

# real investment and share prices with 1860 = 100
data = pd.DataFrame(
    {
        "Real investment": millennium["Real investment"] / millennium["Real investment"].loc["1860"] * 100,
        "Share prices": millennium["Share prices"] / millennium["Share prices"].loc["1860"] * 100,
    }
)

rise_1860_to_1865 = data.loc["1865"] / 100 - 1
fall_1865_to_1868 = data.loc["1868"] / data.loc["1865"] - 1

# the balance sheet of Overend Gurney, about 20 million pounds, against the GDP of 1866 in millions of pounds
balance_sheet_to_gdp = 20 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1866"]
```
{% endcapture %}
{% include ft-chart.html id="og-boom" src="/assets/data/article-charts.json" label="Real investment and share prices in the United Kingdom, 1855 to 1875, with 1860 at 100" code=code_boom mcp="What were real investment and share prices in the United Kingdom in each year from 1855 to 1875 according to the Bank of England's millennium of macroeconomic data, both rebased to 100 in 1860?" %}

**Britain was building at a pace it had rarely seen, and investment rose by half in five years.**

Much of it went into railways and ships, and a good part was paid for by new finance companies. From 1862 these could be set up with limited liability, so that their owners could lose no more than they had agreed to put in. Overend Gurney lent in the same boom with less care than most. By 1866 its balance sheet was about £20 million, close to a fiftieth of everything Britain produced in a year, and many of its long loans were worth only a fraction of what it had lent.[^demise]

The partners kept that to themselves. In the summer of 1865 they sold the business to the public as a limited company, with shares on which buyers paid only part of the price and could be asked for the rest later. The prospectus said nothing about the bad loans, although the firm was already insolvent by several million pounds, and for some months the shares traded well above what buyers had paid.

## The Bank of England Said No, Then Lent to Everyone Else

Borrowing was already expensive in the spring of 1866. Cotton prices had fallen, a war in Central Europe was expected, and the Bank of England had raised its rate twice in the first days of May. Then a court ruled that Overend Gurney could not collect a debt from the Mid-Wales Railway, depositors ran, and the partners asked the Bank for help. A committee under the former governor Kirkman Hodgson looked at the books, and the Bank refused.

The panic of the next day, Friday 11 May, was about everyone else. Banks called in their money from the other discount houses, and those could only find cash by taking their bills to the Bank. That evening the governor wrote to the Chancellor of the Exchequer, William Gladstone, that the Bank had lent more than £4 million during the day, 'an unprecedented sum to lend in one day', and that its reserve, the notes and coin it had left to lend, was running low.[^letter] Gladstone answered the same night. The Bank could issue notes beyond the limit of the Bank Charter Act of 1844, the law that tied the number of banknotes to the Bank's gold, as long as it charged no less than 10%. That was far above what the Bank usually charged:

{% capture code_rate %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="1875-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

data = pd.DataFrame(
    {
        "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
        "Consols": millennium["Consols / long-term government bond yields"],
        "Corporate bonds": millennium["Corporate bond yields"],
    }
)

average_1855_to_1875 = data["Bank Rate"].mean()

# what companies paid above the government, in percentage points
gap = (data["Corporate bonds"] - data["Consols"]) * 100
```
{% endcapture %}
{% include ft-chart.html id="og-rate" src="/assets/data/article-charts.json" label="The yearly average of Bank Rate and the yields on consols and corporate bonds in the United Kingdom, 1855 to 1875" code=code_rate mcp="What were the calendar year average of Bank Rate, the consols yield and the corporate bond yield of the United Kingdom in each year from 1855 to 1875 according to the Bank of England's millennium of macroeconomic data?" %}

**The Bank's rate stayed at 10% until the middle of August.**

It had charged that much only once before, in the panic of 1857.[^bankrate] At that price nobody borrowed who did not have to, and those who had to were not turned away. The Bank never printed the extra notes that Gladstone's letter allowed, because it was enough that everyone knew it could. Investors kept their trust in the government, whose bonds hardly moved, but they asked more from companies for a year or two.

## The City Paid for It in the Years After

The panic was over within days, but its cost came over the next two years. Several banks and finance companies failed in its wake, and those that survived lent less. Credit shrank with them, as broad money, the notes and coin held by the public together with the deposits at banks, shows:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="1875-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

gdp_growth = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"
data = pd.DataFrame(
    {
        "Broad money": millennium["Broad Money"],
        "Unemployment rate": millennium["Unemployment rate"],
        "Real GDP growth": millennium[gdp_growth],
    }
)

broad_money_1866_to_1868 = data["Broad money"].loc["1868"] / data["Broad money"].loc["1866"] - 1
growth_1855_to_1865 = data["Real GDP growth"].loc["1855":"1865"].mean()

data = data.loc["1860":"1875"]
```
{% endcapture %}
{% include ft-chart.html id="og-after" src="/assets/data/article-charts.json" label="Broad money, the unemployment rate and the growth of real GDP in the United Kingdom, 1860 to 1875" code=code_after mcp="What were broad money, the unemployment rate and the growth rate of real GDP at market prices of the United Kingdom in each year from 1860 to 1875 according to the Bank of England's millennium of macroeconomic data?" %}

**The money in people's pockets and bank accounts shrank by about a tenth in two years, and still the economy kept growing.**

Deposits shrink like that when banks fail or when the others call in their loans. Investment fell back from its peak and unemployment rose. By 1869 share prices were back above their level of 1865. The Bank of England's own account calls the damage limited, partly because Overend Gurney had lent to few productive firms. Its shareholders did far worse than the country. The liquidators asked them for the unpaid part of every share, and when they went to court claiming that the prospectus had been a fraud, they lost.

## Bagehot Turned the Bank's Choice Into a Rule

In May 1866 the Bank had acted without a stated policy. A few months later the governor, Henry Holland, told its shareholders that 'we would not flinch from the duty which we conceived was imposed upon us of supporting the banking community'. Walter Bagehot, the editor of The Economist, wrote that the Bank had now accepted that duty for the next panic too. Thomson Hankey, a director and former governor, called this 'the most mischievous doctrine ever broached in the monetary or Banking world', because banks that can count on help will take more risk.[^debate]

Bagehot answered him in 'Lombard Street' in 1873, with two rules for a panic. Loans 'should only be made at a very high rate of interest', and at that rate they should be made 'on all good banking securities, and as largely as the public ask for them'.[^bagehot] Security is what the borrower pledges and the lender keeps if the loan is not repaid. The high rate keeps away those who do not really need the money. Lending on everything that counts as good security in ordinary times tells sound firms that they will not be turned away, and an insolvent house like Overend Gurney gets nothing. To see whether banking became safer afterwards, you can look at the years that the Global Macro Database, a collection of historical economic data, marks as a banking crisis in Britain:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1800-01-01", end_date="2016-12-31")

crises = economics.get_banking_crisis(countries="United Kingdom")
crises.index = crises.index.astype(str)

crisis_years = crises.index[crises["United Kingdom"] == 1]
running_count = crises["United Kingdom"].cumsum()
```
{% endcapture %}
{% include ft-chart.html id="og-crises" src="/assets/data/article-charts.json" label="The running count of the years marked as a banking crisis in the United Kingdom, 1800 to 2016" code=code_crises mcp="Which years between 1800 and 2016 are marked as a banking crisis in the United Kingdom according to the Global Macro Database?" %}

**Before 1866 a banking crisis came about once a decade, and in the half century after it less often.**

After 1866 the database marks 1878, when the City of Glasgow Bank failed, 1890, when Baring Brothers was rescued by a guarantee fund that the Bank organised, and 1914, when the First World War broke out. Neither of the first two came with a run on the London money market like that of 1866. A note of caution is due here. Economic historians give other reasons for the calmer decades: British banks merged into a few large ones with many branches, and after 1866 investors were wary of bank shares on which more money could be called up. The data shows the timing and not the cause.

## Then and Now: In 2008 the Bank Printed and Cut

In September 2007 depositors queued outside the branches of Northern Rock, a mortgage bank that could no longer borrow from other banks, and a year later the whole banking system needed help. This time the Bank of England kept the half of Bagehot's rule about lending freely and turned the half about a high price on its head:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1855-01-01", end_date="2016-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)

balance_sheet = millennium["Bank of England Balance sheet (% of nominal GDP)"]
bank_rate = millennium["Bank Rate (%, calendar year average)"]


def around(series: pd.Series, year: str, before: int = 5, after: int = 8) -> pd.Series:
    """The series from five years before a year to eight years after it."""
    position = series.index.get_loc(year)
    window = series.iloc[position - before : position + after + 1]
    return window.set_axis(range(-before, after + 1))


balance_sheets = pd.DataFrame({"1866": around(balance_sheet, "1866"), "2008": around(balance_sheet, "2008")})
bank_rates = pd.DataFrame({"1866": around(bank_rate, "1866"), "2008": around(bank_rate, "2008")})

growth = millennium["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"]
growth_1866, growth_2009 = growth.loc["1866"], growth.loc["2009"]

# the third tab: Bank Rate from 2003 to 2025, the daily policy rate of the BIS averaged over each calendar year
recent = Economics(start_date="2003-01-01", end_date="2025-12-31")
daily = recent.get_central_bank_policy_rate(countries="United Kingdom", period="daily")["United Kingdom"].dropna().astype(float)
daily.index = pd.to_datetime(daily.index.astype(str))
calendar = daily.resample("D").ffill().loc["2003-01-01":"2025-12-31"]
bank_rate_to_2025 = calendar.groupby(calendar.index.year).mean()

highest_since_2009 = calendar.loc["2009-01-01":].max()
december_2025 = calendar.loc["2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="og-2008" src="/assets/data/article-charts.json" label="The balance sheet of the Bank of England as a share of GDP and the yearly average of Bank Rate, by years from 1866 and from 2008, and Bank Rate from 2003 to 2025" code=code_then_now mcp="What were the Bank of England's balance sheet as a share of nominal GDP and the calendar year average of Bank Rate in each year from 1861 to 1874 and from 2003 to 2016 according to the Bank of England's millennium of macroeconomic data, and what was the daily central bank policy rate of the United Kingdom from 1 January 2003 to 31 December 2025 according to the Bank for International Settlements?" %}

**After 2008 the Bank's balance sheet grew to several times its old size, while in 1866 it hardly changed.**

The balance sheet counts everything the Bank owns, including the loans it has made. In 2008 the Bank created the money that it lent, and from March 2009 it also bought government bonds with newly created money. In 1866 it lent out of the reserve it already had, so the panic changed what it held and not how much. The price went the opposite way: 10% in 1866, against half a percent after the cuts of the winter of 2008 and 2009. My reading is that the gold standard explains the difference. In 1866 a banknote was a claim on gold, so the Bank needed a high rate to draw gold to London and protect its reserve while it lent. In 2008 no gold limited how much money it could create, and the economy was shrinking, while in 1866 it had kept growing.

Bank Rate stayed at 1% or less for more than a decade after that. When prices rose quickly after the pandemic and the war in Ukraine, the Bank raised it to above 5% by the summer of 2023, and it cut again as inflation came down. In December 2025 Bank Rate stood at 3.75%.

What has survived from 1866 is lending against good security and refusing those who cannot repay. A lender of last resort, a central bank that lends when nobody else will, carries those who can repay when given time and leaves the insolvent to fail, and the same reasoning works between countries, as when [loans from the United States and the IMF kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994). So when banks are in trouble I would look at two things: the size of the central bank's balance sheet, which says how much it lends, and its rate, which says at what price. The rule has one weak spot that neither episode tests well. It assumes that sound and insolvent firms can be told apart within days, as the committee at Overend Gurney managed in a single day.

[^demise]: [Bank of England Quarterly Bulletin 2016 Q2, "The demise of Overend Gurney"](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"}
[^letter]: [Bank of England, the letters with Gladstone of 11 May 1866, in "The demise of Overend Gurney"](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"}
[^bankrate]: [Bank of England, changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}
[^debate]: [Bank of England, on the debate after 1866, in "The demise of Overend Gurney"](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"}
[^bagehot]: [Walter Bagehot, "Lombard Street" (1873), chapter VII](https://www.gutenberg.org/ebooks/4359){:target="_blank"}

### Data and method

**Source:** the British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1855 to 1875 and from 2003 to 2016, where the dataset ends. For Bank Rate up to 2025 I use the daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements, 1 January 2003 to 31 December 2025. The banking crisis years from 1800 to 2016 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** the millennium dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year, and its investment, broad money and unemployment series for the 19th century are reconstructions from several historical sources. The BIS rate is the rate on each day a change took effect. The crisis variable of the Global Macro Database takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that.

**What I did to it:** I set real investment and share prices to 100 in 1860, added up the crisis years into a running count, and put the balance sheet and Bank Rate of 1861 to 1874 next to those of 2003 to 2016 by their distance in years to 1866 and 2008. For the third tab of that chart I filled the daily BIS rate forward over every calendar day and averaged it per year, which gives the same averages as the millennium dataset from 2003 to 2016. The gap between corporate bonds and consols is one yield minus the other. Close to a fiftieth of GDP is £20 million against the nominal GDP of 1866 in the millennium dataset, £1,061 million, or 1.9%.

**Limits:** yearly data cannot show the days of May 1866. The balance sheet and losses of Overend Gurney, the lending and the reserve of the Bank in those days, the letters of 11 May and the quotes of Holland and Hankey are from the Bank of England's account of 2016 and are not in the datasets. The dates and levels of Bank Rate in 1857 and 1866 are from the Bank's list of changes in Bank Rate since 1694. The crisis years of the database say that banks failed or were rescued in a year and say nothing about how bad it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rhiannon Sowerbutts, Marco Schneebalg and Florence Hubert, "[The demise of Overend Gurney](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"}" (Bank of England Quarterly Bulletin, 2016 Q2), with the letters between the Bank and Gladstone of 11 May 1866. Marc Flandreau and Stefano Ugolini, "[Where It All Began: Lending of Last Resort and the Bank of England during the Overend-Gurney Panic of 1866](https://www.norges-bank.no/en/news-events/news-publications/Papers/Working-Papers/2011/WP-201103/){:target="_blank"}" (Norges Bank Working Paper 2011/03), on who borrowed from the Bank in May 1866 and on what security. Walter Bagehot, "[Lombard Street: A Description of the Money Market](https://www.gutenberg.org/ebooks/4359){:target="_blank"}" (1873), of which chapter VII has the two rules.

{% include ft-charts-script.html %}
