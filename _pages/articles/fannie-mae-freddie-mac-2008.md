---
title: "Fannie Mae and Freddie Mac: Seized by Washington in a Weekend"
seo_title: "Fannie Mae and Freddie Mac in 2008: The Conservatorship"
date: 2031-04-29 15:00:00 +0200
last_modified_at: 2031-12-23
permalink: /articles/fannie-mae-freddie-mac-2008
excerpt: "On 7 September 2008 the US government took control of Fannie Mae and Freddie Mac. The next day their shares lost most of what was left, and the Treasury later collected far more in dividends than it had put in."
description: "Fannie Mae and Freddie Mac in 2008: the losses on mortgage guarantees, the conservatorship of 7 September, shares down 90% in a day and the Treasury's net worth sweep."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Two listed companies stood behind about half of America's home loans, with shareholders who took the profits and a government that everyone assumed would never let them fail. In 2008 that assumption was tested."
cover:
  image: /assets/images/articles/fannie-mae-freddie-mac-2008/cover.jpg
  alt: "Colonial-style red brick building with a grey slate roof, dormer windows and a white cupola with a weather vane, behind a row of trees under a cloudy blue sky."
  credit: "Federal National Mortgage Association, or Fannie Mae, headquarters building in Washington, D.C., Carol M. Highsmith, public domain (Library of Congress, Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Federal_National_Mortgage_Association,_or_%22Fannie_Mae,%22_headquarters_building_in_Washington,_D.C_LCCN2011632166.tif"
  position: "50% 60%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Sunday 7 September 2008 James Lockhart, the head of the new Federal Housing Finance Agency, told reporters in Washington that Fannie Mae and Freddie Mac had been placed into conservatorship. The agency would run both companies, their chief executives were replaced and the dividends on their shares stopped. Between them, Lockhart said, the two had $5.4 trillion of mortgage-backed securities and debt outstanding.[^fhfa]

What happens to the shareholders of a company that is too important to fail? For Fannie Mae and Freddie Mac the answer came the next morning, when their shares lost most of what was left of their value. Both companies survived and the Treasury later got back more than it had put in, while the shareholders kept only a sliver of two companies that the government controlled. For anyone who owns shares in a company with a public mission, their story shows how little a government promise is worth to the shareholders. The figures are the accounts of both companies from 2000 to 2025 and their share prices against the S&P 500 from the end of 2006.

## Profits Built on a Promise Nobody Had Written Down

Fannie Mae was set up by the federal government in 1938, during the Great Depression, to buy home loans from banks so that the banks could lend again. It was turned into a company owned by private shareholders in 1968, and Freddie Mac was created two years later to do the same work. Neither of them lends to home buyers. They buy mortgages from banks, bundle them into securities and guarantee investors that they will be paid, for a small yearly fee. Next to that they kept a large portfolio of mortgages and mortgage securities themselves, paid for with debt.

That debt was cheap, because investors assumed that Washington would stand behind it, even though no law said so. Shareholders took the profits of that cheap money, and the companies were allowed to hold far less capital than a bank of the same size. The two made profits for years, and then came losses, as American house prices fell from 2006 and more and more home owners stopped paying:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["FNMA", "FMCC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# net income before the dividends to the Treasury, billions of dollars
net_income = income.xs("Net Income before Deductions", level=1).T.astype(float) / 1e9
to_2013 = net_income.loc["2000":"2013"]
```
{% endcapture %}
{% include ft-chart.html id="gse-net-income" src="/assets/data/article-charts.json" label="Net income of Fannie Mae and Freddie Mac before dividends to the Treasury, 2000 to 2013 and 2000 to 2025" code=code_income mcp="What was the yearly net income before deductions of Fannie Mae (FNMA) and Freddie Mac (FMCC) from 2000 to 2025, from FinancialModelingPrep?" %}

**From 2007 to 2011 the two lost about $257 billion together, almost four times what they had earned from 2000 to 2006.** Most of it came from the guarantees. When a home owner stopped paying, Fannie Mae or Freddie Mac had to pay the investors anyway, and they had guaranteed many of the loans made at the top of the market. The losses peaked in 2008 and 2009 and only stopped in 2012, when house prices recovered. Profits came back after that, and in 2025 Fannie Mae earned about $14 billion and Freddie Mac about $11 billion.

## A Takeover Planned Over One Weekend

By the summer of 2008 investors had started to doubt that the two could carry their losses. In July Treasury Secretary Henry Paulson asked Congress for the power to lend to them or buy their shares, and on 30 July President George W. Bush signed the Housing and Economic Recovery Act, which gave him that power and created the Federal Housing Finance Agency as their new regulator.[^conservatorship] Paulson hoped that having the power would calm investors enough that he would never have to use it. Five weeks later he and the regulator decided that the two companies did not have enough capital, and over the weekend of 6 and 7 September they took control.

The terms were hard on the owners. The Treasury committed up to $100 billion to each company, an amount it raised twice in the following year, to keep their net worth from falling below zero. In return it received senior preferred shares, which came before every other shareholder, and a dividend of 10% on everything it put in. It also got warrants, which are rights to buy shares, for 79.9% of the ordinary shares at almost no cost.[^paulson][^spspa] The shares had been falling since 2007, and on the first day of trading after the announcement they nearly disappeared:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["FNMA", "FMCC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1990-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

# closing prices without dividends
close = toolkit.get_historical_data()["Close"][["FNMA", "FMCC", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# all three = 100 at the last close of 2006
rebased = close.loc["2006-12-29":] / close.loc["2006-12-29"] * 100
to_2008 = rebased.loc[:"2008-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="gse-price" src="/assets/data/article-charts.json" label="Share prices of Fannie Mae and Freddie Mac against the S&P 500 with the last close of 2006 set to 100, 2007 to 2008 and 2007 to 2025" code=code_price mcp="What were the closing prices of Fannie Mae (FNMA), Freddie Mac (FMCC) and the S&P 500 (^GSPC) on 29 December 2006, 5 September 2008, 8 September 2008 and at the end of each year from 2008 to 2025, from Yahoo Finance?" %}

**On Monday 8 September 2008 Fannie Mae's shares lost about 90% of their value and Freddie Mac's more than 80%.** Fannie Mae closed at 73 cents, against $59 at the end of 2006. The S&P 500 rose that day, because the rest of the market saw the rescue as good news. It was also good news for everyone who had lent to Fannie Mae and Freddie Mac, among them the banks and foreign central banks that held their bonds. They were all paid in full. Two years later the regulator had both shares taken off the New York Stock Exchange, and from then on they traded over the counter, at less than a dollar.

At the end of 2025 Fannie Mae's share price was about $10.70, more than three times where it had been a year earlier, after President Donald Trump said in May 2025 that he was considering selling shares in both companies to the public.[^ipo] It was still less than a fifth of its level at the end of 2006, while the S&P 500 had risen almost fivefold, and both companies were still in conservatorship.

## The Treasury Got Its Money Back, and More

The Treasury paid in what the losses required, every quarter until 2012 and once more in 2018, after a change in American tax law. In August 2012 it changed the terms. The fixed dividend of 10% was replaced by a quarterly sweep of every dollar of profit that each company made, which became known as the net worth sweep.[^sweep] It came just as the profits returned, so from then on everything the two earned went to the Treasury:

{% capture code_treasury %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["FNMA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T.astype(float)
cash_flow.index = cash_flow.index.astype(str)

# money drawn from the Treasury and dividends paid to it, cumulative, billions of dollars
drawn = (cash_flow["Net Preferred Stock Issued"] / 1e9).cumsum()
paid = (-cash_flow["Preferred Dividends Paid"].loc["2009":] / 1e9).cumsum()
```
{% endcapture %}
{% include ft-chart.html id="gse-treasury" src="/assets/data/article-charts.json" label="Fannie Mae: money drawn from the Treasury and dividends paid to it, cumulative from 2008 to 2025" code=code_treasury mcp="How much preferred stock did Fannie Mae (FNMA) issue and how much in preferred dividends did it pay each year from 2008 to 2025, from FinancialModelingPrep's cash flow statements?" %}

**Fannie Mae drew about $120 billion from the Treasury and paid it about $181 billion in dividends, most of it from 2013 to 2019.** The largest payment came in 2013, when Fannie Mae made a profit of about $84 billion, mostly because it could count tax credits again that it had written off during the losses. Freddie Mac did the same on a smaller scale. The dividends did not count as repayment, however. The Treasury's senior preferred shares stayed as large as the money it had put in, and as long as those shares came first, the ordinary shareholders could not receive anything.

Shareholders sued over the sweep for years. In September 2019 the Treasury let the two companies keep some of their profits, $25 billion for Fannie Mae and $20 billion for Freddie Mac, to start building capital, and from 2020 they paid no dividends at all.[^letter] For a shareholder that changed less than it seems, because every dollar kept was added to the Treasury's claim instead of being paid to the Treasury.

## Then and Now: NatWest

The British government rescued Royal Bank of Scotland in the autumn of 2008, in the same weeks as Washington took over Fannie Mae and Freddie Mac. It put about £45.5 billion into the bank and at its peak owned about 84% of it. Here too the old shareholders were left with a small part of a bank they no longer controlled, but in August 2015 the government began to sell its shares, and the bank, renamed NatWest, slowly returned to private hands.

NatWest against the FTSE 100, from the government's first sale to its last:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NWG.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-07-01", end_date="2025-05-30", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["NWG.L", "Benchmark"]].dropna()
close.index = close.index.astype(str)

# both = 100 on 4 August 2015, the government's first sale
rebased = close.loc["2015-08-04":] / close.loc["2015-08-04"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gse-then-now" src="/assets/data/article-charts.json" label="Share price of NatWest against the FTSE 100 with 4 August 2015 set to 100, to 30 May 2025" code=code_then_now mcp="What were the closing prices of NatWest (NWG.L) and the FTSE 100 (^FTSE) on 4 August 2015, 21 September 2020 and 30 May 2025, from FinancialModelingPrep?" %}

**From the first sale in August 2015 to the last on 30 May 2025, NatWest's share price rose by about 44%, against about 31% for the FTSE 100.** Along the way it fell to about a quarter of its 2015 level, in the autumn of 2020, when the pandemic hit the British economy.

The government got about £35 billion back in sales, dividends and fees, about £10.5 billion less than it had put in.[^natwest] The American Treasury did the reverse with Fannie Mae: it took out far more than it put in, and kept control of the company while doing so. For the shareholders of NatWest the end of state ownership meant they owned the bank's profits again. For those of Fannie Mae and Freddie Mac, that moment had still not come by the end of 2025.

When a government rescues a company it can't let fail, I would read the terms of the rescue before looking at the share price: who is paid first, whether payments count as repayment and what has to happen before ordinary shareholders see a dollar again. At Fannie Mae and Freddie Mac those terms decided almost everything the shares did after 2008.

[^fhfa]: [Federal Housing Finance Agency, statement of Director James B. Lockhart at the news conference announcing the conservatorship of Fannie Mae and Freddie Mac, 7 September 2008](https://www.fhfa.gov/node/6511){:target="_blank"}
[^conservatorship]: [Federal Housing Finance Agency, "Conservatorship"](https://www.fhfa.gov/conservatorship){:target="_blank"}
[^paulson]: [US Treasury, statement by Secretary Henry M. Paulson, Jr. on Treasury and Federal Housing Finance Agency action to protect financial markets and taxpayers, 7 September 2008](https://home.treasury.gov/news/press-releases/hp1129){:target="_blank"}
[^spspa]: [Federal Housing Finance Agency, "Senior Preferred Stock Purchase Agreements"](https://www.fhfa.gov/conservatorship/senior-preferred-stock-purchase-agreements){:target="_blank"}
[^ipo]: [The Spokesman-Review, "Trump floats a public offering for Fannie Mae, Freddie Mac", 22 May 2025](https://www.spokesman.com/stories/2025/may/22/trump-floats-a-public-offering-for-fannie-mae-fred){:target="_blank"}
[^sweep]: [US Treasury, "Treasury Department Announces Further Steps to Expedite Wind Down of Fannie Mae and Freddie Mac", 17 August 2012](https://home.treasury.gov/news/press-releases/tg1684){:target="_blank"}
[^letter]: [US Treasury, "Treasury Department and FHFA Modify Terms of Preferred Stock Purchase Agreements for Fannie Mae and Freddie Mac", 30 September 2019](https://home.treasury.gov/news/press-releases/sm786){:target="_blank"}
[^natwest]: [HM Treasury, "Government completes exit from NatWest", 30 May 2025](https://www.gov.uk/government/news/government-completes-exit-from-natwest--2){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Fannie Mae (FNMA) and Freddie Mac (FMCC) for 2000 to 2025 are from FinancialModelingPrep. Daily closing prices of both and of the S&P 500 (^GSPC) from 29 December 2006 to 31 December 2025 are from Yahoo Finance, and those of NatWest (NWG.L) and the FTSE 100 (^FTSE) from 4 August 2015 to 30 May 2025 from FinancialModelingPrep. The conservatorship, its terms, the net worth sweep, the letter agreements of 2019, the 2025 plans and the British exit from NatWest follow the sources above.

**How the series is built:** both companies have a calendar fiscal year. Net income is the figure before the dividends on the Treasury's senior preferred shares ("Net Income before Deductions"), the same measure for both companies in every year; Fannie Mae's 2004 is missing. Money drawn from the Treasury is Fannie Mae's net issuance of preferred stock in the cash flow statement, and dividends paid its preferred dividends from 2009. Freddie Mac is left out of that chart because its first draw, at the end of 2008, is missing from its series; its dividends from 2009 add up to about $120 billion.

**What I did to it:** prices are set to 100 at the last close of 2006 and, for NatWest, on 4 August 2015. All prices are without dividends. The long chart of Fannie Mae and Freddie Mac shows the last close of each week plus 5 and 8 September 2008; the numbers in the text come from daily closes. Fannie Mae closed at $59.39 on 29 December 2006, $7.04 on 5 September 2008, $0.73 on 8 September 2008 (down 89.6% that day; Freddie Mac 82.7%), $3.28 at the end of 2024 and $10.73 on 31 December 2025, when the S&P 500 stood at 482.7 against the end of 2006. Its record close was $87.81 on 18 December 2000. Net income from 2007 to 2011 was -$163.2 billion for Fannie Mae and -$94.1 billion for Freddie Mac, against $37.7 billion and $29.1 billion from 2000 to 2006; in 2025 it was $14.4 billion and $10.7 billion. Fannie Mae drew $119.8 billion and paid $181.3 billion. NatWest stood at 143.7 on 30 May 2025 and the FTSE 100 at 131.2, and NatWest's low was 27.5, on 21 September 2020.

**Limits:** the share price after 2008 says more about what investors expected from Washington than about the companies' own results, so the charts show the timing of the events, not what each one was worth. The dividends paid include the profit of 2013 that came from counting tax credits again, which was a one-off. The cash flow statement shows money in and out; it says nothing about the value of the guarantee the government gave in return, so the $181 billion paid against the $120 billion drawn is not the same as a profit for the taxpayer.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** W. Scott Frame, Andreas Fuster, Joseph Tracy and James Vickery (2015), "[The Rescue of Fannie Mae and Freddie Mac](https://www.newyorkfed.org/research/staff_reports/sr719.html){:target="_blank"}", Federal Reserve Bank of New York Staff Report 719, on why the government stepped in and what it cost; and Federal Housing Finance Agency, "[History of Fannie Mae and Freddie Mac Conservatorships](https://www.fhfa.gov/history-fannie-mae-and-freddie-mac-conservatorships){:target="_blank"}", the regulator's own record of the terms and their changes.

{% include ft-charts-script.html %}
