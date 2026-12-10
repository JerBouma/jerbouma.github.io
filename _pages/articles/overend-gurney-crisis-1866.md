---
title: "Overend Gurney 1866 and the Lender of Last Resort"
date: 2028-05-09 15:00:00 +0200
last_modified_at: 2026-12-10
permalink: /articles/overend-gurney-crisis-1866
excerpt: "On 10 May 1866 London's largest discount house stopped payment. The Bank of England refused to save it, lent more than £4 million to the rest of the City in one day and kept Bank Rate at 10% for three months."
description: "The Overend Gurney crisis of 1866: the Bank of England let the discount house fail, lent £4 million in a day and held Bank Rate at 10% for three months."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "The Bank of England let London's largest discount house fail and then lent to everyone else at a price nobody wanted to pay for long. Walter Bagehot made a rule of it that later panics are judged against."
key_points:
  - "Overend, Gurney and Company suspended payment on 10 May 1866 with a balance sheet of about £20 million, which is 1.9% of British GDP in that year, after the Bank of England had refused to help it."
  - "The Bank lent more than £4 million on 11 May and held Bank Rate at 10% from 12 May to 16 August 1866. Broad money fell 11.4% between 1866 and 1868, and real GDP grew in every year."
  - "The Global Macro Database marks six banking crisis years in Britain from 1811 to 1866 and three in the 48 years after, but Bagehot's rule is only one of the explanations for that."
cover:
  image: /assets/images/articles/overend-gurney-crisis-1866/cover.jpg
  alt: "A wood engraving of a crowd of men in top hats, women and policemen pressing towards the closed door of the banking house of Overend, Gurney and Company in London on 11 May 1866."
  credit: "In front of the London banking house Overend, Gurney and Company on 11 May 1866, wood engraving from Die Gartenlaube (1866), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Die_Gartenlaube_(1866)_b_381.jpg"
  position: "50% 40%"
  creator: "Die Gartenlaube"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At half past three on Thursday 10 May 1866 a notice on the door of Overend, Gurney and Company in Lombard Street said that the house had suspended payment. It was the largest discount house in London, with a balance sheet of about £20 million, which is 1.9% of the British GDP of that year. The next day the Bank of England lent more than £4 million to the rest of the City, and on 12 May it raised Bank Rate to 10%, where it stayed for three months.

What did the failure do to Britain, and why is it remembered as the start of the lender of last resort? The Bank refused to save Overend Gurney, which was insolvent, and then lent to every sound bank and broker that asked, at a high price. Share prices fell 3.5% in 1866, broad money shrank 11.4% in the two years after, and the economy grew in every year. Walter Bagehot turned what the Bank had done into a rule, and later panics are judged against it, because it says who gets help and who is left to fail. I use the Bank of England's millennium dataset for Britain from 1855 to 1875 and from 2003 to 2016, and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for the banking crisis years from 1800 to 2016.

## Investment Had Risen 50% in Five Years

Overend Gurney made its name with bills of exchange, the short-term promises to pay that merchants used among each other. It bought them at a discount with money that banks left with it at call, and by the 1850s it held deposits equal to those of its three main competitors together. That is a safe business for as long as the bills are short and good. From 1859 a new generation of partners used the same deposits for long loans to shipping lines, ironworks, railways and plantations, in years when the whole country was investing. Real investment and share prices, both against their level of 1860:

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

**Real investment in Britain was 50% higher in 1865 than in 1860, and share prices were 31.6% higher.** Much of it went into railways and ships, and a good part was paid for by new finance companies, which could be set up with limited liability from 1862. Overend Gurney lent in the same boom with less care than most.

The Bank of England's own [account of the failure](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"} lists £3.5 million of such loans that were valued at £0.7 million in 1865. It also says the house lost about £500,000 a year from late 1860, against a profit of £200,000 on its bills.

In July 1865 the partners sold the business to a new limited company, with shares of £50 on which buyers paid £15. The prospectus did not mention the bad loans, and the firm was insolvent by £4 million to £5 million.

Buyers did not know that, and the shares traded above £25 in October 1865. They stood at £12.25 just before the end.

## Bank Rate Stood at 10% for Three Months

Money was already dear in the spring of 1866. Cotton prices had fallen, a war in Central Europe was expected, and Bank Rate went to 7% on 3 May and to 8% on 8 May. On 9 May a court ruled that Overend Gurney could not collect a debt from the Mid-Wales Railway, depositors ran, and the partners asked the Bank of England for help. A committee under the former governor Kirkman Hodgson looked at the books, and the Bank refused.

The panic of Friday 11 May was about everyone else. Banks called in their money from the other discount houses, and those could only find cash by taking their bills to the Bank. That evening the governor wrote to the Chancellor of the Exchequer, William Gladstone, that the Bank had lent more than £4 million during the day, 'an unprecedented sum to lend in one day', and that its reserve had fallen from £5.7 million to about £3 million. Gladstone answered the same night. The Bank could issue notes beyond the limit of the Bank Charter Act of 1844 if it had to, on the condition that it charged no less than 10%. The yearly average of Bank Rate shows how that year compares with the ones around it:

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

**Bank Rate went to 10% on Saturday 12 May 1866 and stayed there until 16 August, which puts its average over the year at 6.94%, against 4.22% for the whole of 1855 to 1875.** It had been at 10% only once before, in November 1857. At that price the Bank lent to anyone with good bills. Between 10 and 12 May its advances tripled and its cash reserve fell by 85%, and it never had to print the extra notes that Gladstone's letter allowed. It was enough that everyone knew the Bank could go on lending.

Lenders did not doubt the government, and they doubted sound companies only for a while. The second tab has the yield on consols, the government bonds without a maturity date, at 3.43% in 1866. The gap between corporate bonds and consols widened from 0.81 percentage points in 1865 to 1.06 in 1867, and it was back at 0.79 in 1870.

## Broad Money Fell 11.4% and the Economy Kept Growing

The panic was over within days, and its cost came in the two years after. A number of banks and companies failed in its wake, and the ones that survived lent less. Broad money, which is the notes and coin held by the public together with the deposits at banks, shows how much credit went with them. That series, with unemployment and growth on the other tabs:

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

**Broad money fell 11.4% between 1866 and 1868, from £532 million to £471 million, and passed the level of 1866 again in 1869.** A fall like that means deposits disappeared, either in banks that failed or because the others called in loans. The first chart has the same years for investment, which was 14.6% lower in 1868 than in 1865 and did not pass that level until 1871.

Jobs went with it, and the unemployment rate rose from 3.0% in 1865 to 5.0% in 1868.

Output held up better. Real GDP grew 1.3% in 1866 and 0.7% in 1867, against an average of 2.1% a year between 1855 and 1865, so the economy slowed without shrinking. Share prices were 6.6% lower in 1867 than in 1865 and above that level again in 1869.

The Bank of England's account calls the effects on the economy limited, and one reason it gives is that Overend Gurney had lent to few productive firms. Its shareholders did worse than the country. The liquidators called up a further £25 on every share, and the shareholders lost the court case in which they claimed that the prospectus was fraudulent.

## Six Crisis Years in 56 Years, Then Three in the Next 48

In May 1866 the Bank had acted without a policy. A few months later the governor, Henry Holland, told its shareholders that 'we would not flinch from the duty which we conceived was imposed upon us of supporting the banking community'. Walter Bagehot, the editor of The Economist, wrote that the Bank had accepted that duty for the next panic too. Thomson Hankey, a director and former governor, called this 'the most mischievous doctrine ever broached in the monetary or Banking world', because banks that can count on help will take more risk.

Bagehot answered in 'Lombard Street' in 1873 with two rules for a panic. Loans 'should only be made at a very high rate of interest', and at that rate they should be made 'on all good banking securities, and as largely as the public ask for them'. The high rate keeps away those who do not need the money. Lending on everything that counts as good security in ordinary times tells sound firms that they will not be turned away, and an insolvent house like Overend Gurney gets nothing. Whether banking became safer afterwards can be checked against the years that the Global Macro Database marks as a banking crisis in the United Kingdom:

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

**The database marks six crisis years in the 56 years from 1811 to 1866, three in the 48 years after, and then none for 58 years.** Up to 1866 they came about once a decade: 1811, 1825, 1837, 1847, 1857 and 1866. After it the database has 1878, when the City of Glasgow Bank failed, 1890, when Baring Brothers was carried by a guarantee fund that the Bank organised, and 1914. In 1878 and in 1890 Bank Rate did not go above 6%, and the Bank Charter Act stayed in force.

A note of caution is due here. Bagehot's rule is one explanation for the calmer decades, and economic historians give others. British banks merged into a few large ones with many branches, and after 1866 investors were wary of bank shares on which more money could be called up. The data shows the timing and not the cause.

## Then and Now: In 2008 the Balance Sheet Doubled and the Rate Fell

In September 2007 depositors queued outside the branches of Northern Rock, a run that has often been compared with the panic of 1866, and a year later the whole banking system needed help. The Bank of England followed one half of Bagehot's rule and reversed the other. Its balance sheet against GDP in the years around both crises, with Bank Rate on the second tab:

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
```
{% endcapture %}
{% include ft-chart.html id="og-2008" src="/assets/data/article-charts.json" label="The balance sheet of the Bank of England as a share of GDP and the yearly average of Bank Rate, by years from 1866 and from 2008" code=code_then_now mcp="What were the Bank of England's balance sheet as a share of nominal GDP and the calendar year average of Bank Rate in each year from 1861 to 1874 and from 2003 to 2016 according to the Bank of England's millennium of macroeconomic data?" %}

**The Bank's balance sheet went from 5.3% of GDP in 2007 to 10.8% in 2009 and to 24.1% in 2013.** In 2008 the Bank created the money that it lent, and from March 2009 it also bought government bonds with new reserves, so the balance sheet kept growing long after the panic.

In 1866 it stayed between 6.1% and 6.7% of GDP from 1865 to 1867. The Bank lent out of the reserve it already had, so the panic changed what it held and hardly changed its size.

The rate moved the other way. Bank Rate averaged 6.94% in 1866 and 0.64% in 2009, after the Bank had cut it from 5% to 0.5% between October 2008 and March 2009.

My reading is that the gold standard explains the difference. In 1866 a banknote was a claim on gold, so the Bank needed a high rate to draw gold to London and to protect its reserve while it lent. In 2008 nothing limited the reserves it could create, and the economy was shrinking, with real GDP down 4.3% in 2009 where it grew 1.3% in 1866.

What stayed from 1866 is the lending on good security and the refusal. A lender of last resort carries those who can repay when given time and leaves the insolvent to fail, and the same reasoning works between countries, as it did when [loans from the United States and the IMF kept Mexico paying in the Tequila crisis of 1994](/articles/tequila-crisis-1994). This is why I would look at two series when banks are in trouble: the size of the central bank's balance sheet, which says how much it lends, and its rate, which says at what price. In 1866 the help came at 10% and left the balance sheet where it was, and in 2008 it came at 0.5% and made the balance sheet more than four times as large. The rule has a weak spot that neither episode tests well. It assumes that sound and insolvent firms can be told apart within days, as the committee at Overend Gurney managed to do within a day.


### Data and method

**Source:** the British series are from the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (Thomas and Dimsdale, version 3.1), yearly from 1855 to 1875 and from 2003 to 2016, where the dataset ends. The banking crisis years from 1800 to 2016 are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025).

**How the series is built:** the millennium dataset gives one value per year. Its Bank Rate series used here is the average over the calendar year, and its investment, broad money and unemployment series for the 19th century are reconstructions from several historical sources. The crisis variable of the Global Macro Database takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that.

**What I did to it:** I set real investment and share prices to 100 in 1860, added up the crisis years into a running count, and put the balance sheet and Bank Rate of 1861 to 1874 next to those of 2003 to 2016 by their distance in years to 1866 and 2008. The gap between corporate bonds and consols is one yield minus the other. The 1.9% of GDP is £20 million against the nominal GDP of 1866 in the millennium dataset, £1,061 million.

**Limits:** yearly data cannot show the days of May 1866. The balance sheet and losses of Overend Gurney, the lending and the reserve of the Bank in those days, the letters of 11 May and the quotes of Holland and Hankey are from the Bank of England's account of 2016 and are not in the datasets. The dates and levels of Bank Rate are from the Bank's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}. The crisis years of the database say that banks failed or were rescued in a year and say nothing about how bad it was.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the millennium dataset and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Rhiannon Sowerbutts, Marco Schneebalg and Florence Hubert, "[The demise of Overend Gurney](https://www.bankofengland.co.uk/quarterly-bulletin/2016/q2/the-demise-of-overend-gurney){:target="_blank"}" (Bank of England Quarterly Bulletin, 2016 Q2), with the letters between the Bank and Gladstone of 11 May 1866. Marc Flandreau and Stefano Ugolini, "[Where It All Began: Lending of Last Resort and the Bank of England during the Overend-Gurney Panic of 1866](https://www.norges-bank.no/en/news-events/news-publications/Papers/Working-Papers/2011/WP-201103/){:target="_blank"}" (Norges Bank Working Paper 2011/03), on who borrowed from the Bank in May 1866 and on what security. Walter Bagehot, "[Lombard Street: A Description of the Money Market](https://www.gutenberg.org/ebooks/4359){:target="_blank"}" (1873), of which chapter VII has the two rules.

{% include ft-charts-script.html %}
