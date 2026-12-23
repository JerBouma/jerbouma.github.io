---
title: "Merck's Vioxx Withdrawal: A Quarter Gone in One Day"
seo_title: "Merck and the Vioxx Withdrawal: Lawsuits, Profit and Shares"
date: 2031-12-16 15:00:00 +0100
last_modified_at: 2032-08-10
permalink: /articles/merck-vioxx-withdrawal
excerpt: "On 30 September 2004 Merck took its painkiller Vioxx off the market worldwide, and its shares fell about 27% that day. The pill was about a tenth of its sales. The lawsuits were the larger worry, and by 2007 Merck's profit had more than halved."
description: "Merck and Vioxx from the 1999 approval through the September 2004 withdrawal, the lawsuits and the $4.85 billion settlement of 2007: net income, revenue and the share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A painkiller that arthritis patients took every day turned out to raise the risk of heart attacks. Merck could count its lost sales within a day, while the bill for the lawsuits took more than three years to arrive."
cover:
  image: /assets/images/articles/merck-vioxx-withdrawal/cover.jpg
  alt: "A pale stone courthouse of four storeys with tall windows and a wide flight of steps, framed by green trees under a blue sky."
  credit: "Brazoria County Courthouse, Angleton, Texas, photo by Patrick Feller, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Brazoria_County_Courthouse,_Angleton,_Texas_1709221404_(37034182480).jpg"
  position: "50% 85%"
  creator: "Patrick Feller"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 30 September 2004 Merck took Vioxx, its painkiller for arthritis, off the market in all of the more than 80 countries where it was sold. A trial meant to show that the pill could also prevent polyps, small growths in the colon, had found something else: after a year and a half of use, the patients on Vioxx had more heart attacks and strokes than those on a dummy pill. Merck stopped the trial early. Vioxx had sold $2.5 billion in 2003.[^withdraw]

What does a company lose when one of its best-known medicines turns out to harm people? Lost sales were the smaller part of it. Vioxx was about a tenth of Merck's revenue, yet Merck's shares lost about 27% in a single day, as investors began to reckon with thousands of lawsuits, with no limit in sight. Merck's profit more than halved over the next three years, and the shares took two years to get back to where they had been the day before. The figures are Merck's accounts from 1999 and its share price from the approval of Vioxx, both to 2025.

## A Painkiller Sold as Gentler on the Stomach

Vioxx was approved in the United States in May 1999. It belonged to a new group of painkillers, the COX-2 inhibitors, that were designed to ease the pain and swelling of arthritis without the stomach bleeding that older pills such as naproxen and ibuprofen can cause. For people who take a painkiller every day for years, that mattered a lot, and doctors prescribed it widely.

A large study of about 8,000 patients, published in November 2000, gave Merck what it wanted: fewer serious stomach problems on Vioxx than on naproxen. The same study also counted more heart attacks among the patients on Vioxx.[^vigor] Merck explained the gap by saying that naproxen protected the heart, and the drug kept selling. The shares had other troubles too. By the time of the withdrawal they had already halved from their record of November 2000. Merck had, for instance, told investors to expect no growth in earnings per share for 2002, mainly because patents on older medicines were running out, above all on the stomach drug Prilosec.[^annual]

## A Quarter of the Value Gone in One Day

The trial that ended Vioxx, called APPROVe, had enrolled about 2,600 patients. When the extra heart attacks and strokes showed up in its results, Merck withdrew the drug in every country at once. The market had not seen it coming:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MRK", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# 2004, both set to 100 at their close on 31 December 2003
year_2004 = close.loc["2003-12-31":"2004-12-31"]
year_2004 = year_2004 / year_2004.iloc[0] * 100

# 1999 to 2025, both set to 100 on 20 May 1999, the day Vioxx was approved
since_approval = close.loc["1999-05-20":]
since_approval = since_approval / since_approval.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="vio-price" src="/assets/data/article-charts.json" label="Share price of Merck against the S&P 500 in 2004 and from 1999 to 2025" code=code_price mcp="What were the daily closing prices of Merck (MRK) and the S&P 500 (^GSPC) from 31 December 2003 to 31 December 2004, and on 20 May 1999, 9 November 2007 and 31 December 2025?" %}

**On 30 September 2004 Merck's shares fell about 27%, while the S&P 500 did not move.** Losing a tenth of its revenue does not explain a loss of a quarter of the company's value. What investors worried about that day was the question that came next: how many people had been harmed, and what Merck had known about it.

A month later, on 1 November 2004, the Wall Street Journal reported on internal Merck emails. In one of them, from March 2000, the head of research wrote that the heart problems were "clearly there".[^emails] The shares fell another 10% that day. Merck ended 2004 about 30% lower than it started, in a year in which the S&P 500 rose by almost a tenth.

## The Lawsuits Took Half the Profit

The first case reached a jury in Angleton, Texas, in August 2005. The widow of a man who had died while taking Vioxx was awarded about $253 million. Texas law cut that to about $26 million, and an appeals court overturned the verdict in 2008, but by then thousands of other cases had been filed.[^ernst] Merck chose to fight them one by one and set aside about $1.9 billion for its legal defence alone. Merck's profit went down year after year:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2007-12-31", enforce_source="FinancialModelingPrep")

# net income in billions of dollars per year
net_income = toolkit.get_income_statement().loc["Net Income"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vio-profit" src="/assets/data/article-charts.json" label="Net income of Merck in billions of US dollars, 1999 to 2007" code=code_profit mcp="What was the yearly net income of Merck (MRK) from 1999 to 2007, from FinancialModelingPrep?" %}

**Merck's net income fell by more than half, from about $7 billion in 2003 to $3.3 billion in 2007.** The lost Vioxx sales and the legal costs explain part of it, and so does Zocor, a large cholesterol drug on which Merck lost its exclusive rights in the United States in June 2006. The last drop, in 2007, came from one-off items, above all the settlement. Merck's annual report says that the settlement and a few other special items took $1.71 a share off that year's earnings, which came to $1.49 a share.[^annual]

That settlement came on 9 November 2007. Merck agreed to pay $4.85 billion to settle the US claims over heart attacks and strokes, about 26,600 lawsuits in all, without admitting that Vioxx had caused them.[^settle] It was a large sum, close to two years of Vioxx sales at their peak. Even so, Merck's shares rose by about 2% that day, while the S&P 500 fell by more than 1%.

By then the worst was long over for shareholders. The shares reached their low in October 2005, about 40% below where they had closed the day before the withdrawal, and were back above that level by October 2006, a year before the settlement. My reading is that in the first months investors expected a bill far larger than the one that came, and that the fear faded as the cases dragged on without ruining the company. The data shows the timing, not the cause.

## Schering-Plough Doubled Merck's Sales

Merck's own laboratories did not fill the hole that Vioxx left. Its revenue stayed at about $21 to $24 billion a year from 2001 to 2008. Growth came from a merger instead: in November 2009 Merck completed the purchase of Schering-Plough, another US drug maker, and by 2010 its revenue had almost doubled:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MRK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2001-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

# revenue in billions of dollars per year
revenue = toolkit.get_income_statement().loc["Revenue"].astype(float) / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vio-revenue" src="/assets/data/article-charts.json" label="Revenue of Merck in billions of US dollars, 2001 to 2025" code=code_revenue mcp="What was the yearly revenue of Merck (MRK) from 2001 to 2025, from FinancialModelingPrep?" %}

**Merck's revenue went from about $24 billion in 2008 to $46 billion in 2010, the first full year with Schering-Plough.** It then slipped for several years and did not really climb again until 2021. In 2025 Merck's revenue was about $65 billion, almost three times its level in 2004, the year Vioxx was withdrawn.

The shares did not keep up with the market. On 31 December 2025 Merck closed at $105.26, about two and a half times its price of the day before the withdrawal. Over the same years the S&P 500 rose about sixfold, so Merck had not won back the ground it lost against the wider market in 2004. It had fallen further behind.

## Then and Now: GSK and Zantac

GSK went through a similar wait for a legal bill almost two decades later. In April 2020 the US Food and Drug Administration asked for all heartburn medicines with ranitidine, best known as Zantac, to be taken off the market, because they could contain a chemical that probably causes cancer.[^fda] Tens of thousands of users sued the companies that had sold it over the years, GSK among them. In August 2022, as the first trials came closer, investors suddenly tried to put a price on the risk:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GSK.L"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-07-01", end_date="2024-12-31", benchmark_ticker="^FTSE", enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GSK.L", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 29 July 2022
rebased = close.loc["2022-07-29":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="vio-then-now" src="/assets/data/article-charts.json" label="Share price of GSK against the FTSE 100, 29 July 2022 = 100, 2022 to 2024" code=code_then_now mcp="What were the daily closing prices of GSK (GSK.L) and the FTSE 100 (^FTSE) from 29 July 2022 to 31 December 2024?" %}

**GSK's shares lost about 15% in two days in August 2022, while the FTSE 100 hardly moved.** No court had ruled against the company. Even so, the shares stayed below the market for the next two years. In October 2024 GSK agreed to pay up to $2.2 billion to settle most of the remaining state court cases, again without admitting liability.[^gsk] In London the shares rose a few percent over that day and the next. At the end of 2024 they were still about a fifth below their level of July 2022, while the FTSE 100 was a tenth higher.

Both companies show the same mechanism. A wave of product liability cases with no known ceiling weighs on a share price far more than the lost sales do, and the settlement, when it finally comes, moves the price far less than the first shock did. For a drug maker facing mass lawsuits, I would watch the number of pending cases next to the money the company has set aside for them.

[^withdraw]: [Merck, "Merck Announces Voluntary Worldwide Withdrawal of VIOXX", 30 September 2004 (exhibit 99, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/0000064978/000129993304000969/exhibit1.htm){:target="_blank"}
[^vigor]: [Claire Bombardier and others, "Comparison of Upper Gastrointestinal Toxicity of Rofecoxib and Naproxen in Patients with Rheumatoid Arthritis", New England Journal of Medicine, 23 November 2000](https://doi.org/10.1056/NEJM200011233432103){:target="_blank"}
[^annual]: [Merck, annual report for 2001, outlook for 2002 (filed with the SEC)](https://www.sec.gov/Archives/edgar/data/64978/000095013002001788/dex13.txt){:target="_blank"} and [annual report for 2007](https://www.sec.gov/Archives/edgar/data/64978/000095012308002272/y44547e10vk.htm){:target="_blank"}
[^emails]: [NBC News and Reuters, "Report: Merck tried to bury Vioxx concerns", 1 November 2004](https://www.nbcnews.com/id/wbna6380014){:target="_blank"}
[^ernst]: [ABA Journal, "From $253M to $0: Reduced $26M Vioxx Verdict Overturned by Texas Appeals Court", May 2008](https://www.abajournal.com/news/article/from_253m_to_0_reduced_26m_vioxx_verdict_overturned_by_texas_appeals_court){:target="_blank"}
[^settle]: [Merck, "Merck Agreement to Resolve U.S. VIOXX Product Liability Lawsuits", 9 November 2007 (exhibit 99.1, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/64978/000095012307015538/y42609exv99w1.htm){:target="_blank"}
[^fda]: [US Food and Drug Administration, "FDA Requests Removal of All Ranitidine Products (Zantac) from the Market", 1 April 2020](https://www.fda.gov/news-events/press-announcements/fda-requests-removal-all-ranitidine-products-zantac-market){:target="_blank"}
[^gsk]: [GSK, "Statement: Zantac (ranitidine) litigation - settlement agreements reached", 9 October 2024 (form 6-K, filed with the SEC)](https://www.sec.gov/Archives/edgar/data/1131399/000165495424012809/a6112h.htm){:target="_blank"}

### Data and method

**Source:** Merck's (MRK) yearly accounts for 1999 to 2025 are from FinancialModelingPrep. Its daily closing prices from 1999 to 31 December 2025, with the S&P 500 (^GSPC), and GSK's (GSK.L) daily closing prices from 29 July 2022 to 31 December 2024, with the FTSE 100 (^FTSE), are from Yahoo Finance, because FinancialModelingPrep's price history of Merck starts in February 2007. Vioxx's sales, the withdrawal, the legal reserves, the settlement and GSK's Zantac settlement follow the company filings above.

**How the series is built:** Merck's financial year is the calendar year. Merck spun off Medco, its drug distribution business, in August 2003, and FinancialModelingPrep reports 2001 and later years without it ($40.36 billion of revenue in 2000, $21.20 billion in 2001), so the revenue chart starts in 2001. Schering-Plough counts from 3 November 2009. Net income is the profit after all costs, interest and tax, as reported. The 2007 figure includes the $4.85 billion pre-tax charge for the settlement. The net income chart stops at 2007, the year of the settlement. Prices are without dividends and adjusted for splits and for the spin-off of Organon in June 2021, so Merck's close of $43.01 on 29 September 2004 and $31.49 on 30 September 2004 are lower than the prices quoted at the time ($45.07 and $33.00); the changes in percent are the same.

**What I did to it:** Vioxx sold $2.5 billion in 2003, against Merck revenue of $22.49 billion (11%). Merck's shares fell 26.8% on 30 September 2004 (S&P 500 -0.02%) and 9.7% on 1 November 2004. Their record close before the withdrawal was on 29 November 2000, and from there to 29 September 2004 they fell 52.5%. On 31 December 2004 Merck stood at 69.6 and the S&P 500 at 109.0 (31 December 2003 = 100). Net income was $6.83 billion in 2003, $5.83 billion in 2004, $4.63 billion in 2005, $4.43 billion in 2006 and $3.28 billion in 2007. On 9 November 2007 Merck rose 2.1% and the S&P 500 fell 1.4%. Merck's lowest close after the withdrawal was on 7 October 2005, 42.6% below its close of 29 September 2004, and its first close above that level was on 20 October 2006. Revenue was $23.85 billion in 2008, $45.99 billion in 2010, $22.97 billion in 2004 and $64.93 billion in 2025. On 31 December 2025 Merck closed at $105.26 (2.45 times its close of 29 September 2004) and the S&P 500 at 6,845.50 (6.14 times). GSK fell 5.5% on 10 August 2022 and 10.1% on 11 August 2022 (from 1,646.8 to 1,400.0 pence, -15.0%), while the FTSE 100 changed by +0.3% and -0.6%. GSK rose 0.3% on 9 October 2024, the day the settlement was announced, and 3.2% on 10 October 2024. On 31 December 2024 GSK stood at 77.9 and the FTSE 100 at 110.1 (29 July 2022 = 100). The long price chart shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, restated in some years and not in others. Prices are without dividends, which both companies paid, so a shareholder's total return was higher than the price alone shows. A share price moves with the market and with the whole drug industry as much as with one product, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Eric Topol (2004), ["Failing the Public Health: Rofecoxib, Merck, and the FDA"](https://doi.org/10.1056/NEJMp048286){:target="_blank"}, New England Journal of Medicine, on what was known before the withdrawal, and Peter Jüni and others (2004), ["Risk of cardiovascular events and rofecoxib: cumulative meta-analysis"](https://doi.org/10.1016/S0140-6736(04)17514-4){:target="_blank"}, The Lancet, which argues that the heart risk could have been seen in the trial data by the end of 2000.

{% include ft-charts-script.html %}
