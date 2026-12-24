---
title: "Lockheed Martin's 1995 Merger: Shares Fell 72% in Two Years"
seo_title: "Lockheed Martin's 1995 Merger, 1993 to 2025"
date: 2034-08-29 15:00:00 +0200
last_modified_at: 2034-08-29
permalink: /articles/lockheed-martin-merger-1995
excerpt: "Lockheed and Martin Marietta merged in 1995 and bought Loral a year later. Debt tripled, revenue stopped growing, and from March 1998 to March 2000 the shares lost 72% while the S&P 500 kept rising."
description: "How the 1995 merger of Lockheed and Martin Marietta, the Loral deal and the failures of 1999 changed Lockheed Martin's revenue, debt, margins and share price, with data to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "After the Cold War the Pentagon told its suppliers that it would buy far less and would not save them all. Lockheed and Martin Marietta answered by becoming one company, and then kept buying."
cover:
  image: /assets/images/articles/lockheed-martin-merger-1995/cover.jpg
  alt: "A Titan IVB rocket lifts off at night between four lightning towers, lit from below by a wide cloud of glowing exhaust smoke."
  credit: "Titan IVB-Centaur launch from Cape Canaveral, 15 October 1997, NASA, public domain (via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Titan_IVB-Centaur_leaves_Launch_Pad_40_with_Cassini-Huygens_on_Board.jpg"
  position: "50% 45%"
  creator: "NASA"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1993 the American defence secretary, Les Aspin, and his deputy William Perry invited the heads of the largest weapons makers to dinner at the Pentagon. Their message was that the defence budget would keep falling after the end of the Cold War, and that the government would not step in if some of them went out of business. Norman Augustine, who ran Martin Marietta, later called it the "Last Supper".[^supper] A year later, on 30 August 1994, his company and Lockheed agreed to merge in a swap of shares worth more than $10 billion. Together they had about $23 billion of yearly sales and 170,000 employees.[^deal]

Did becoming the largest defence contractor in the world pay off for its owners? In the first five years it did not. Lockheed Martin bought Loral's defence business a year after the merger, tripled its debt, failed with a second large deal and then ran into problems on its rockets and planes. From their peak in March 1998 to March 2000 the shares lost 72%, while the S&P 500 kept rising. The savings from a merger only reach the owners if the combined company also delivers what it promised its customers. The figures are Lockheed Martin's yearly accounts from 1993 to 2025 and its share price against General Dynamics and the S&P 500 from the day the merger was completed to the end of 2025.

## Revenue Barely Grew After the Merger

The deal was completed on 15 March 1995. Daniel Tellep of Lockheed became chairman and chief executive, with Augustine as president until he took over from Tellep. The new company built the F-16 and the C-130 transport plane, the Trident missiles for the navy's submarines, the Titan rockets that put the Air Force's satellites in orbit, and a long list of electronics. In its first year it took $690 million of charges for the merger and for closing plants and offices it no longer needed.[^k96]

Joining two companies adds their sales together, but it does not make them grow. With the two companies counted together from 1993, the step from before to after the merger is flat:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# revenue in billions of US dollars, calendar years
revenue = income.loc["Revenue", "1993":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="lmc-revenue" src="/assets/data/article-charts.json" label="Revenue of Lockheed Martin, 1993 to 2001 and 1993 to 2025" code=code_revenue mcp="What was the yearly revenue of Lockheed Martin (LMT) from 1993 to 2025, from FinancialModelingPrep?" %}

**In 2000 Lockheed Martin's revenue was only about a tenth higher than in 1994, even after buying Loral.** The jump in 1996 is Loral, and the decline after 1997 comes partly from the businesses Lockheed Martin sold, among them the units that became L-3 Communications. The rest is the Pentagon buying less, which was the reason for the merger in the first place. The new company could save money by closing plants, but it could not make the government order more.

That changed after 2001, when Lockheed Martin won the contract for the Joint Strike Fighter, the plane that became the F-35. In 2025 its revenue was $75 billion, more than three times that of the two companies together in 1994.

## Loral Tripled the Debt

Augustine did not wait for the savings to come in. In January 1996 Lockheed Martin agreed to buy the defence electronics business of Loral, a company built up by Bernard Schwartz through takeovers of its own, for $9.1 billion including Loral's debt.[^k96] It paid $38 a share in cash in April and borrowed almost all of it:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2001-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement()
cash_flow = toolkit.get_cash_flow_statement()

# billions of US dollars at the end of each year
debt = balance.loc["Total Debt", "1993":"2001"] / 1e9
free_cash_flow = cash_flow.loc["Free Cash Flow", "1993":"2001"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="lmc-debt" src="/assets/data/article-charts.json" label="Total debt and free cash flow of Lockheed Martin, 1993 to 2001" code=code_debt mcp="What were the yearly total debt and free cash flow of Lockheed Martin (LMT) from 1993 to 2001, from FinancialModelingPrep?" %}

**Lockheed Martin's debt rose from under $4 billion at the end of 1995 to almost $11.5 billion a year later.** Against a free cash flow of about $1 billion a year, the cash left after running the business and investing in it, that was more than ten years of cash. The debt stayed above $10 billion until 2000, which left little room when the cash flow dropped.

In July 1997 Lockheed Martin went further and agreed to buy Northrop Grumman, the maker of the B-2 bomber. This time the Pentagon, which had pushed for the mergers, said no. The Justice Department sued to block it in March 1998, the largest merger the federal government had ever challenged, and in July Lockheed Martin gave it up.[^northrop]

## Rockets Failed and the Margin Fell

The next problems came from the programmes themselves. A Titan IV rocket blew up over Cape Canaveral in August 1998, and in April 1999 two more left military satellites in useless orbits. The new C-130J transport plane cost more to build than planned and was delivered late. On 9 June 1999 Lockheed Martin warned that it would make a loss in the second quarter and cut its profit outlook for that year and the next.[^warning] Its chief executive, Vance Coffman, who had taken over from Augustine in 1997, said that "our forecasts about some key programs have not been realized".

Those problems show up in how much of each dollar of revenue was left as operating profit:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LMT"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1992-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# operating income as a share of revenue
operating_margin = income.loc["Operating Income", "1993":"2025"] / income.loc["Revenue", "1993":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="lmc-margin" src="/assets/data/article-charts.json" label="Operating margin of Lockheed Martin, 1993 to 2002 and 1993 to 2025" code=code_margin mcp="What was the yearly operating margin of Lockheed Martin (LMT), operating income divided by revenue, from 1993 to 2025, from FinancialModelingPrep?" %}

**Lockheed Martin's operating margin reached 9% in 1998 and fell to about 6.5% in 1999 and 2000, below where it had been before the merger.** The savings from the merger had lifted the margin from 1996 to 1998, and the overruns of 1999 undid them. For a contractor paid on fixed prices, a programme that runs over budget comes straight out of profit.

The margin recovered only slowly. It took until 2007 to pass 10%, and in 2025 it was 10.3%, after losses on a classified aircraft programme had pulled it down in 2024.

## Shares Lost 72% in Two Years

The share price had followed the plan up to 1998. From the day the merger was completed to its peak in March 1998, it more than doubled, slightly ahead of the market. After that it went the other way:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LMT", "GD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1995-03-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["LMT", "GD", "Benchmark"]]

# all = 100 on 15 March 1995, the day the merger was completed
close = close.loc["1995-03-15":]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="lmc-price" src="/assets/data/article-charts.json" label="Share price of Lockheed Martin against General Dynamics and the S&P 500, 15 March 1995 = 100, 1995 to 2002 and 1995 to 2025" code=code_price mcp="What were the daily closing prices of Lockheed Martin (LMT), General Dynamics (GD) and the S&P 500 (^GSPC) from Yahoo Finance from 15 March 1995 to 31 December 2025, rebased to 100 on 15 March 1995?" %}

**From March 1998 to March 2000 Lockheed Martin's shares lost 72%, and at the low they stood a third below their price on the day of the merger.** The S&P 500 had almost tripled over the same five years, and General Dynamics, a smaller defence contractor with the same customer, was still well above its 1995 level. So defence shares as a group held up, and the fall was Lockheed Martin's own. The warning of June 1999 alone took 14% off the shares in a day. In January 2000 the company halved its dividend to pay down debt, and Coffman called that "prudent".[^dividend]

The turn came with the Joint Strike Fighter. On 26 October 2001 the Pentagon chose Lockheed Martin's design over Boeing's, for what could be the largest weapons programme ever.[^jsf] By the end of 2002 the shares were about three and a half times their low of March 2000, in a year when the market fell by almost a quarter. At the end of December 2025 they closed at $484, about 19 times their price on the day of the merger, against about 14 times for the S&P 500, both without dividends.

## Then and Now: L3Harris Lagged After Its Own Merger

On 14 October 2018 Harris and L3 Technologies agreed to combine in an all-share merger of equals, completed on 29 June 2019.[^l3] L3 was the company that had started in 1997 with the units Lockheed Martin sold after the Loral deal. L3Harris then bought Aerojet Rocketdyne, a maker of rocket engines, for about $4.7 billion in July 2023:[^aerojet]

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["LHX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-10-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

# share price against the S&P 500, = 100 on 12 October 2018, the last trading day before the deal
close = toolkit.get_historical_data()["Close"][["LHX", "Benchmark"]]
close = close.loc["2018-10-12":]
rebased = close / close.iloc[0] * 100
month_end = rebased.groupby(rebased.index.asfreq("M")).last()

# total debt in billions of US dollars
statements = Toolkit(["LHX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = statements.get_balance_sheet_statement()
debt = balance.loc["Total Debt", "2018":"2024"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="lmc-lhx" src="/assets/data/article-charts.json" label="Share price of L3Harris against the S&P 500 from 12 October 2018, and its total debt from 2018 to 2024" code=code_then_now mcp="What were the daily closing prices of L3Harris (LHX) and the S&P 500 (^GSPC) from Yahoo Finance from 12 October 2018 to 31 December 2025, rebased to 100 on 12 October 2018, and the yearly total debt of L3Harris from 2018 to 2024 from FinancialModelingPrep?" %}

**By the end of 2025 L3Harris shares were up about 90% since the day before the merger was announced, while the S&P 500 had risen about 150%.** The shares led the market in the first year after the merger and fell behind from 2022. Aerojet Rocketdyne pushed debt from under $8 billion to about $14 billion, and the gap with the market did not close.

It is the same pattern as at Lockheed Martin, on a smaller scale. Both companies merged to cut costs and then made a second large purchase with borrowed money, and in both cases the shares fell behind the market once results came in below plan. For a defence contractor after a merger, I would watch the operating margin on its largest programmes and its debt against its free cash flow. At Lockheed Martin both moved the wrong way in 1999, half a year before the dividend was cut.

[^supper]: [WBUR On Point, "'The last supper': How a 1993 Pentagon dinner reshaped the defense industry", 1 March 2023](https://www.wbur.org/onpoint/2023/03/01/the-last-supper-how-a-1993-pentagon-dinner-reshaped-the-defense-industry){:target="_blank"}
[^deal]: [UPI, "Martin Marietta, Lockheed to merge", 30 August 1994](https://www.upi.com/Archives/1994/08/30/Martin-Marietta-Lockheed-to-merge/8557778219200/){:target="_blank"}
[^k96]: [Lockheed Martin, annual report on Form 10-K for 1996, with the completion of the merger, the 1995 charges and the Loral transaction (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000936468/000095010997002222/0000950109-97-002222.txt){:target="_blank"}
[^northrop]: [US Department of Justice, "Justice Department goes to court to block Lockheed Martin's purchase of Northrop Grumman", 23 March 1998](https://www.justice.gov/archive/opa/pr/1998/March/131.htm.html){:target="_blank"}
[^warning]: [Lockheed Martin, "Lockheed Martin substantially reduces earnings outlook for 1999 and 2000", 9 June 1999 (SEC filing)](https://www.sec.gov/Archives/edgar/data/936468/000092838599002002/0000928385-99-002002.txt){:target="_blank"}
[^dividend]: [Lockheed Martin, results for the fourth quarter of 1999 and the dividend reduction, 28 January 2000 (SEC filing)](https://www.sec.gov/Archives/edgar/data/936468/000092838500000119/0000928385-00-000119.txt){:target="_blank"}
[^jsf]: [CNN Money, "Lockheed awarded $200b fighter contract", 26 October 2001 (archived copy)](https://web.archive.org/web/20030204075244/http://money.cnn.com/2001/10/26/companies/strikefighter/){:target="_blank"}
[^l3]: [L3 Technologies, annual report on Form 10-K for 2018, with the terms of the merger with Harris (SEC filing)](https://www.sec.gov/Archives/edgar/data/1039101/000103910119000005/lll-123118x10k.htm){:target="_blank"}
[^aerojet]: [Defense News, "L3Harris closes purchase of Aerojet Rocketdyne", 28 July 2023](https://www.defensenews.com/air/2023/07/28/l3harris-closes-purchase-of-aerojet-rocketdyne/){:target="_blank"}

### Data and method

**Source:** yearly income statements, balance sheets and cash flow statements of Lockheed Martin (LMT) for 1993 to 2025 and balance sheets of L3Harris (LHX) for 2018 to 2024, from FinancialModelingPrep. Daily closing prices of Lockheed Martin, General Dynamics (GD), L3Harris and the S&P 500 (^GSPC) from Yahoo Finance, from March 1995 to 31 December 2025. The dates and terms of the deals are from the filings and reports in the sources.

**How the series is built:** revenue and operating income are as reported. The years 1993 and 1994 are those of Lockheed and Martin Marietta together. Loral is in the figures from April 1996 and Aerojet Rocketdyne in those of L3Harris from July 2023. Total debt is short-term borrowings plus long-term debt at the end of the year, and free cash flow is cash from operations minus capital spending. Prices are adjusted for share splits and leave dividends out. The L3Harris price is that of Harris before the merger.

**What I did to it:** the Lockheed Martin price chart is rebased to 100 on 15 March 1995, the day the merger was completed, and the L3Harris chart to 12 October 2018, the last trading day before its merger was announced. The first price tab uses weekly closes, the long tabs month-end closes. Lockheed Martin closed at $25.00 on 15 March 1995, $58.50 on 20 March 1998 (234.0, against 223.5 for the S&P 500) and $16.62 on 14 March 2000 (66.5, against 276.3 for the S&P 500 and 171.7 for General Dynamics), a fall of 71.6% from the peak. It fell 13.8% on 9 June 1999, from $40.44 to $34.88, and closed at $57.75 at the end of 2002, 247% above the low, while the S&P 500 fell 23.4% in 2002. On 31 December 2025 it closed at $483.67 (1,934.7, against 1,391.7 for the S&P 500). Revenue was $22.91 billion in 1994, $25.33 billion in 2000 (10.6% more) and $75.06 billion in 2025. Total debt was $3.73 billion at the end of 1995 and $11.48 billion at the end of 1996, against free cash flow of $0.90 billion in 1996. The operating margin was 7.8% in 1994, 9.0% in 1998, 6.5% in 1999 and 6.4% in 2000. L3Harris stood at 189.6 against 247.4 for the S&P 500 on 31 December 2025, and its total debt rose from $7.79 billion in 2022 to $13.95 billion in 2023.

**Limits:** Yahoo Finance's prices for LMT before 15 March 1995 belong to one of the two predecessors, so the price chart starts on the day of the merger. FinancialModelingPrep's net income for 1997 does not agree with its earnings per share, so net income is not used. Operating income is FinancialModelingPrep's line, which can differ from the operating profit in the annual reports. That the cost overruns, more than the debt, drove the fall in the shares is my reading of the timing. The data shows when the shares fell, and not why investors sold.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Augustine (1997), [*Reshaping an Industry: Lockheed Martin's Survival Story*](https://hbr.org/1997/05/reshaping-an-industry-lockheed-martins-survival-story){:target="_blank"}, Harvard Business Review, the merger in the words of the man who ran it; [Exxon and Mobil merge](/articles/exxon-mobil-merger-1999), on another industry that consolidated when its market shrank; and [Boeing's 737 MAX grounding](/articles/boeing-737-max-grounding), on a programme failure at another aerospace company.

{% include ft-charts-script.html %}
