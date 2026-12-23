---
title: "Bayer's Monsanto Deal: All of Bayer Worth Less Than Monsanto"
seo_title: "Bayer's Monsanto Acquisition: Roundup Lawsuits, Losses and Shares"
date: 2032-01-27 15:00:00 +0100
last_modified_at: 2032-09-21
permalink: /articles/bayer-monsanto-acquisition
excerpt: "Bayer paid about $63 billion, or €53 billion, for Monsanto in June 2018. Two months later a jury ruled against Roundup, and by the end of 2024 the stock market valued all of Bayer at about €19 billion."
description: "Bayer's purchase of Monsanto from the 2016 agreement through the Roundup verdicts, the 2020 settlement and the write-downs: goodwill, net income and the share price to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A German maker of medicines and crop chemicals bought the world's largest seed company to become the leader in farming. With it came a weedkiller that tens of thousands of Americans said had given them cancer."
cover:
  image: /assets/images/articles/bayer-monsanto-acquisition/cover.jpg
  alt: "A farmer in a straw hat, seen from behind, walks along a furrow carrying a metal tank and spraying young crops through a hose, with trees on the horizon."
  credit: "Spraying pesticides, photo by John Messina for the US Environmental Protection Agency (DOCUMERICA), May 1972, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:SPRAYING_PESTICIDES_-_NARA_-_544246_(cropped).jpg"
  position: "50% 45%"
  creator: "John Messina"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 10 August 2018 a jury in San Francisco awarded Dewayne Johnson $289 million. Johnson was a groundskeeper at a school district north of the city, he had sprayed Monsanto's weedkillers for years, and he was dying of non-Hodgkin lymphoma. The jury found that Roundup had contributed to his cancer and that Monsanto had failed to warn him.[^johnson] It was the first of thousands of such cases to go to trial, and Monsanto had belonged to Bayer for just over two months.

What happens to a buyer that pays a record price and gets the lawsuits along with the business? For Bayer the answer showed in its market value. By the end of 2020 investors valued the whole of Bayer, its medicines included, at less than it had paid for Monsanto alone, and by the end of 2024 at about a third of that price. The figures are Bayer's accounts from 2014 to 2025 and its share price from the day before the deal was agreed to the end of 2025.

## The Largest Purchase in Bayer's History

In 2016 the companies that sell seeds and crop chemicals to farmers were merging into a few large groups. Dow and DuPont had agreed to combine, and ChemChina had made an offer for Syngenta. Bayer, the German maker of aspirin and many other medicines, also had a large crop chemicals business, and in September 2016 it agreed to buy Monsanto, the American company that sold the most seeds in the world. Monsanto also made Roundup, the best-selling weedkiller, and many of its seeds were bred to survive being sprayed with it.

Bayer offered $128 a share in cash. Competition authorities in Europe and the United States took until 2018 to approve the deal, and did so only after Bayer agreed to sell parts of its own crop business to BASF. On 7 June 2018 the purchase was completed at a total cost of about $63 billion, including Monsanto's debt.[^monsanto] Most of what Bayer bought was not factories or goods in a warehouse:

{% capture code_goodwill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance_sheet = toolkit.get_balance_sheet_statement()

# goodwill and other intangible assets in billions of euros, 2014 to 2025
intangibles = balance_sheet.loc[["Goodwill", "Intangible Assets"]].astype(float) / 1e9
intangibles = intangibles.loc[:, "2014":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="bym-goodwill" src="/assets/data/article-charts.json" label="Goodwill and other intangible assets of Bayer in billions of euros, 2014 to 2025" code=code_goodwill mcp="What were the goodwill and the intangible assets of Bayer (BAYN.DE) at the end of each year from 2014 to 2025, in euros, from FinancialModelingPrep?" %}

Intangible assets are things a company owns but cannot touch, such as patents, brands and seed varieties. Goodwill is the part of a price that is paid above the value of everything that can be named and counted. It stands for what the buyer expects the business to earn on top of that. **Bayer's goodwill and other intangible assets almost tripled in 2018, from about €26 billion to €75 billion.** When the business later earns less than the price assumed, the buyer has to write part of it off.

Bayer paid for most of the deal with borrowed money and the rest with new shares. Its debt went from about €13 billion at the end of 2017 to about €41 billion a year later.

## A Groundskeeper's Verdict

Roundup had been sold since the 1970s, and its active ingredient, glyphosate, was the most widely used weedkiller in the world. In 2015 the World Health Organization's cancer agency had called glyphosate probably carcinogenic to humans, meaning it could probably cause cancer, while the US Environmental Protection Agency kept saying that it was not likely to do so. Johnson's case was heard early because he was not expected to live long, and its verdict showed what a jury might do with the others:

{% capture code_verdicts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-06-01", end_date="2019-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["BAYN.DE", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 6 June 2018, the day before Bayer owned Monsanto
rebased = close.loc["2018-06-06":"2019-12-31"]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bym-verdicts" src="/assets/data/article-charts.json" label="Share price of Bayer against the DAX, 6 June 2018 = 100, June 2018 to December 2019" code=code_verdicts mcp="What were the daily closing prices of Bayer (BAYN.DE) and the DAX (^GDAXI) from 6 June 2018 to 31 December 2019?" %}

On the first trading day after the verdict, Bayer's shares fell about 10%, while the DAX barely moved. In March 2019 a federal jury, also in San Francisco, found that Roundup had caused the cancer of a second user, Edwin Hardeman, and the shares fell by almost the same amount again. A month later 55.5% of the votes at Bayer's annual meeting went against approving what its management board had done in 2018. Fortune called Werner Baumann, the chief executive who had led the deal, the first head of a DAX company to have a majority of investors vote against him.[^agm]

**From the last close before the first verdict to their low in June 2019, Bayer's shares lost about 44%, while the DAX lost only about 3%.** Nobody knew yet how much Bayer would pay in total. Investors had to put a price on tens of thousands of claims, and each of them could end in front of a jury.

## A Settlement and a €10.5 Billion Loss

In June 2020 Bayer agreed to pay $10.1 billion to $10.9 billion to end most of the Roundup cases. The deal covered about three quarters of roughly 125,000 claims that had been filed or were about to be filed, and it set money aside for claims that might come in the future. Bayer did not admit that Roundup causes cancer.[^roundup]

The farm business was having a hard time as well. Prices for crops were low and the pandemic hit sales, and in the autumn of 2020 Bayer wrote down the value of that business, its crop science division, by about €9.3 billion.[^impairment] Both costs landed in the same year:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# net income in billions of euros per year, 2014 to 2025
net_income = toolkit.get_income_statement().loc["Net Income"].astype(float) / 1e9
net_income = net_income.loc["2014":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="bym-profit" src="/assets/data/article-charts.json" label="Net income of Bayer in billions of euros, 2014 to 2025" code=code_profit mcp="What was the yearly net income of Bayer (BAYN.DE) from 2014 to 2025, in euros, from FinancialModelingPrep?" %}

**Bayer lost €10.5 billion in 2020, after a profit of about €4 billion the year before.** Most of the loss was the write-down and the money set aside for the lawsuits. A write-down costs no cash, but it is the company's own admission that what it bought is worth less than it paid.

The settlement did not end the story. New claims kept arriving, and juries in several states ruled against the company in some of the cases that went to trial. After two years of profit, Bayer reported a loss again in 2023, 2024 and 2025, mostly because it wrote down more of the crop business and set aside more for the lawsuits.

## The Whole of Bayer for Less Than Monsanto

In June 2023 Bill Anderson, an American who had run the drug business of Roche, became Bayer's chief executive. He cut layers of management, and in February 2024 Bayer cut its dividend from €2.40 to €0.11 a share, the legal minimum, to pay down its debt.[^dividend] The shares kept falling for most of that year:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["BAYN.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2016-09-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["BAYN.DE", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 13 September 2016, the day before the deal was agreed
rebased = close.loc["2016-09-13":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bym-price" src="/assets/data/article-charts.json" label="Share price of Bayer against the DAX, 13 September 2016 = 100, 2016 to 2025" code=code_price mcp="What were the daily closing prices of Bayer (BAYN.DE) and the DAX (^GDAXI) from 13 September 2016 to 31 December 2025?" %}

**At the end of 2024 the stock market valued all of Bayer at about €19 billion, roughly a third of the €53 billion it had paid for Monsanto.** Over the eight years from the agreement, Bayer's shares lost about four fifths of their value, while the DAX almost doubled.

In 2025 the shares almost doubled from that low. At the end of the year Bayer's market value was about €36 billion, and the shares were still about 60% below where they stood the day before the deal was agreed. Over the same years the DAX more than doubled. Bayer reported a net loss of about €3.6 billion for 2025. The data shows when the shares recovered, not why.

## Then and Now: Philips and Respironics

Philips went through the same kind of trouble with a purchase it had made much earlier. In 2008 the Dutch company bought Respironics, an American maker of machines that help people with sleep apnea breathe at night, for about $5 billion. In April 2021 Philips said that a foam inside some of these machines could break down, and in June 2021 it recalled millions of them, because particles and gases from the foam could be breathed in.[^recall] Thousands of users sued, and American regulators stepped in:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-04-01", end_date="2024-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["PHIA.AS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 23 April 2021, before Philips first reported the problem
rebased = close.loc["2021-04-23":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="bym-then-now" src="/assets/data/article-charts.json" label="Share price of Philips against the AEX, 23 April 2021 = 100, 2021 to 2024" code=code_then_now mcp="What were the daily closing prices of Philips (PHIA.AS) and the AEX (^AEX) from 23 April 2021 to 31 December 2024?" %}

**By November 2022 Philips' shares had lost about three quarters of their value, while the AEX was only a little lower than at the start.** In April 2024 Philips agreed to pay $1.1 billion to settle the personal injury claims in the United States, without admitting fault.[^cpap] Its shares rose about 29% that day. At the end of 2024 they were still at about half their level of April 2021.

Both companies bought a business for its products and later found that one of those products brought a large legal bill with it. In both cases the market priced that bill without knowing how high it could go, and the shares lost far more than the settlement later cost. For a company that has made a large purchase, I would compare the goodwill it carries for that business with the company's market value, and the number of claims with the money it has set aside for them.

[^johnson]: [PBS NewsHour (AP), "Jury awards $289 million to man who blames Roundup for cancer", 10 August 2018](https://www.pbs.org/newshour/nation/jury-awards-289-million-to-man-who-blames-roundup-for-cancer){:target="_blank"}
[^monsanto]: [BioPharm International, "Bayer Completes Monsanto Acquisition for $63 Billion", June 2018](https://www.biopharminternational.com/view/bayer-completes-monsanto-acquisition-63-billion){:target="_blank"}
[^agm]: [Fortune, "Bayer CEO's 9 Month Window to Beat Shareholder Rebuke of Monsanto Deal", 30 April 2019](https://fortune.com/2019/04/30/bayer-werner-baumann-shareholder-meeting/){:target="_blank"}
[^roundup]: [Bayer, "Bayer announces agreements to resolve major legacy Monsanto litigation", press release, 24 June 2020](https://www.bayer.com/media/en-us/bayer-announces-agreements-to-resolve-major-legacy-monsanto-litigation/){:target="_blank"}
[^impairment]: [Bayer, "Challenging third quarter – Group outlook confirmed", press release, 3 November 2020](https://www.bayer.com/media/en-us/challenging-third-quarter--group-outlook-confirmed/){:target="_blank"}
[^dividend]: [Fierce Pharma, "Another tough decision for Bayer as it plans to cut dividends to reduce debt", 20 February 2024](https://www.fiercepharma.com/pharma/another-tough-decision-bayer-it-plans-cut-dividends-reduce-debt){:target="_blank"}
[^recall]: [Philips, "Philips issues recall notification to mitigate potential health risks related to the sound abatement foam component in certain sleep and respiratory care devices", press release, 14 June 2021](https://www.philips.com/a-w/about/news/archive/standard/news/press/2021/20210614-philips-issues-recall-notification-to-mitigate-potential-health-risks-related-to-the-sound-abatement-foam-component-in-certain-sleep-and-respiratory-care-devices.html){:target="_blank"}
[^cpap]: [NPR, "Philips agrees to pay $1.1 billion over sleep apnea machine injury claims", 29 April 2024](https://www.npr.org/2024/04/29/1247774390/cpap-philips-sleep-apnea-injury-lawsuit){:target="_blank"}

### Data and method

**Source:** Bayer's (BAYN.DE) yearly accounts for 2014 to 2025 and its daily closing prices from 13 September 2016 to 30 December 2025, with the DAX (^GDAXI), are from FinancialModelingPrep, as are Philips' (PHIA.AS) daily closing prices from 23 April 2021 to 31 December 2024, with the AEX (^AEX), and the euro to dollar rate (EURUSD=X). The purchase price, the verdicts, the vote, the settlements, the write-down and the dividend follow the sources above.

**How the series is built:** Bayer reports in euros and its financial year is the calendar year. Monsanto counts from 7 June 2018. Net income is the profit after all costs, interest and tax, as reported; 2017 is lifted by Covestro, the plastics business Bayer stopped consolidating that year. Monsanto's assets are valued in dollars, so a change in the exchange rate also moves goodwill. Prices are without dividends and as adjusted by FinancialModelingPrep for changes in the number of shares, so they can differ from the prices quoted at the time. The Johnson verdict came on a Friday evening, after the close in Frankfurt, so the shares reacted on Monday 13 August 2018.

**What I did to it:** goodwill and other intangible assets were €26.42 billion at the end of 2017 and €74.90 billion at the end of 2018; total debt was €13.21 billion and €40.67 billion. Bayer fell 10.3% on 13 August 2018 (DAX -0.5%) and 9.6% on 20 March 2019 (DAX -1.6%). From its close of 10 August 2018 to its lowest close of 17 June 2019 it fell 43.7%, and the DAX 2.7%. Net income was €4.09 billion in 2019, -€10.50 billion in 2020, -€2.94 billion in 2023, -€2.55 billion in 2024 and -€3.62 billion in 2025. Market value is the closing price times the weighted average number of shares of that year (982.4 million from 2020): €47.3 billion on 30 December 2020, €19.0 billion on 30 December 2024 and €36.4 billion on 30 December 2025. The price paid, about $63 billion, is €53.4 billion at the euro to dollar rate of 7 June 2018 (1.1798). On 30 December 2024 Bayer stood at 21.0 and the DAX at 191.7, and on 30 December 2025 at 40.3 and 235.8 (13 September 2016 = 100). Philips' lowest close was on 3 November 2022, at 24.1 (23 April 2021 = 100), when the AEX stood at 92.4; Philips rose 29.4% on 29 April 2024, and on 31 December 2024 it stood at 52.3 and the AEX at 122.8. The long price charts show the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, restated in some years and not in others. Prices are without dividends, which Bayer paid every year, so a shareholder's total return was higher than the price alone shows. A share price moves with the market, crop prices and the drug business as much as with the lawsuits, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the International Agency for Research on Cancer (2017), [IARC Monographs volume 112, "Some Organophosphate Insecticides and Herbicides"](https://publications.iarc.who.int/549){:target="_blank"}, the assessment that called glyphosate probably carcinogenic, and the US Environmental Protection Agency's [page on glyphosate](https://www.epa.gov/ingredients-used-pesticide-products/glyphosate){:target="_blank"}, which sets out why it reached the opposite view.

{% include ft-charts-script.html %}
