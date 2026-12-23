---
title: "Philips Turns to Health: A Third Smaller, the Shares Flat"
seo_title: "Philips' Transformation: From TVs and Lighting to Health Technology"
date: 2032-04-20 15:00:00 +0200
last_modified_at: 2032-12-14
permalink: /articles/philips-transformation
excerpt: "From 2011 Philips sold its televisions, its lighting and its kitchen appliances to become a health technology company. Revenue fell by about a third and the gross margin rose, but at the end of 2025 the shares stood only about 14% above where they were in March 2011, while the AEX had grown to about 2.6 times its level of March 2011."
description: "Philips' transformation from 2011 to 2021: selling TVs, lighting and appliances, revenue, gross margin and the share price against the AEX to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The company that started in 1891 as a maker of light bulbs in Eindhoven spent ten years selling almost everything people knew it for. What it kept was hospital equipment, and a sleep apnea business."
cover:
  image: /assets/images/articles/philips-transformation/cover.jpg
  alt: "A long, low brick factory hall with a flat roof, a row of small square windows and a covered entrance, on bare ground with trees behind it, in a sepia photograph."
  credit: "Philips light bulb factory in Eindhoven, built 1927 to 1929 to a design by D. Roosenburg, photographer unknown, Het Nieuwe Instituut, no known copyright restrictions (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Gloeilampenfabriek_Philips_-_Philips_Light_Bulb_Factory_(5709689038).jpg"
  position: "50% 60%"
  creator: "Unknown photographer"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 1 April 2011 Frans van Houten became chief executive of Philips. He took over a company that made televisions, light bulbs, shavers, coffee machines and hospital scanners, and that was about to have a bad year. Sales in Europe were weak, the television business kept losing money, and over 2011 Philips made a net loss of about €1.3 billion. Healthcare brought in about two fifths of its sales, lighting about a third, and the consumer products the rest.[^sectors]

What happens to a company that sells most of what it is known for? Over the next ten years Philips sold its televisions, its lighting and its kitchen appliances, and became a company of hospital equipment and personal care. Revenue shrank by about a third and the gross margin rose. The shares more than doubled by the spring of 2021, then a recall of breathing machines took all of that back. At the end of 2025 they stood only a little above where they had been in March 2011, while the Dutch stock market had grown to about two and a half times its level then. The figures are Philips' accounts from 2005 to 2025 and its share price in Amsterdam from March 2011 to the end of 2025.

## Out of Televisions First

Philips had made televisions for decades, but by 2011 Asian makers sold flat screens for less than Philips could make them. Van Houten did not wait for the business to recover. In April 2012 Philips moved its televisions into a joint venture with TPV Technology, a maker of screens listed in Hong Kong, and TPV took 70% of the venture and ran it.[^tv] The audio and video business followed. A sale to Funai of Japan fell through in 2013, and in 2014 the business went to Gibson, the American guitar maker. Each of these sales made Philips smaller:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_statement = toolkit.get_income_statement()

# revenue in billions of euros, 2005 to 2025
revenue = income_statement.loc["Revenue"].astype(float) / 1e9
revenue = revenue.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="phx-revenue" src="/assets/data/article-charts.json" label="Revenue of Philips in billions of euros, 2005 to 2025" code=code_revenue mcp="What was the revenue of Philips (PHIA.AS) for each year from 2005 to 2025, in euros, from FinancialModelingPrep?" %}

**Philips' revenue went from about €25 billion in 2010 to €17 billion in 2021, a third less.** Most of that drop came in steps, in the years when a sold business dropped out of the accounts. The health business Philips kept grew its sales over the same years, partly through acquisitions, but its segments changed along the way, so that growth is between the segments reported in each year. In 2021 Connected Care fell sharply after the Respironics recall.[^connected] The question was whether what remained would earn more on each euro of sales.

## The Light Bulb Maker Leaves Lighting

On 23 September 2014 Philips said it would split itself in two: a health technology company with about €15 billion of sales, and a lighting company with about €7 billion.[^split] For a company that had started in 1891 as a maker of light bulbs, this was a large step. Lighting was changing quickly as well. LED lamps last for years, so a household that switched to them bought far fewer lamps afterwards.

The lighting business was listed in Amsterdam as Philips Lighting on 27 May 2016, at €20 a share.[^ipo] It was renamed Signify in 2018, and in September 2019 Philips sold the last of its shares. Next to that, in 2021 Philips sold its kitchen appliances, from coffee machines to air fryers, to the investment firm Hillhouse for about €4.4 billion.[^da] What was left earned more on each sale:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

gross_margin = toolkit.ratios.get_gross_margin()
operating_margin = toolkit.ratios.get_operating_margin()

# gross margin and operating margin as a share of revenue, 2005 to 2025
margins = gross_margin.T.join(operating_margin.T, lsuffix=" Gross Margin", rsuffix=" Operating Margin")
margins.index = margins.index.astype(str)
margins = margins.loc["2005":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="phx-margin" src="/assets/data/article-charts.json" label="Gross margin and operating margin of Philips, 2005 to 2025" code=code_margin mcp="What were the gross margin and the operating margin of Philips (PHIA.AS) for each year from 2005 to 2025, from FinancialModelingPrep?" %}

**The gross margin rose from about 38% in 2011 to 47% in 2018.** Gross margin is what is left of each euro of sales after the cost of making the product. Scanners, patient monitors and the software and service contracts that come with them earn far more on each sale than a television or a light bulb, so the new mix pushed the margin up. That is my reading of it: the accounts show the margin, not which business earned it. The operating margin, which also takes off the costs of research, sales and the head office, rose far less: in 2018 it was only a little above its level of 2010, the year before the loss. Philips spent heavily on research and on buying smaller health companies, and every year had its share of restructuring costs.

## The Shares Doubled, Then a Recall

Investors took a while to believe in the plan. Until the split was announced, Philips' shares roughly kept pace with the AEX, the index of the largest Dutch companies. From the split announcement onwards they did better, and in April 2021 they reached a record:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["PHIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-01", end_date="2025-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["PHIA.AS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 31 March 2011, the day before Frans van Houten became chief executive
rebased = close.loc["2011-03-31":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="phx-price" src="/assets/data/article-charts.json" label="Share price of Philips against the AEX, 31 March 2011 = 100, 2011 to 2025" code=code_price mcp="What were the daily closing prices of Philips (PHIA.AS) and the AEX (^AEX) from 31 March 2011 to 31 December 2025?" %}

At that record the shares were worth more than twice what they had been ten years earlier. The AEX had almost doubled over the same years, so the lead was smaller than it looked. A little over two weeks later, on 26 April 2021, Philips said that a foam used to dampen the sound in some of its machines for sleep apnea, a condition in which breathing stops during sleep, could break down. In June it recalled millions of them, because users could breathe in particles and gases from the foam.[^recall] The machines came from Respironics, an American company Philips had bought in 2008.

**By November 2022 Philips' shares had lost about three quarters of their value from the record, and were back below where they had been when van Houten started.** A company that sells everything but its health business also gives up what used to soften a blow. When the old Philips had a bad year in one business, the others carried it. The new one had nothing else to fall back on, and in 2022 it made an operating loss. Van Houten stepped down that autumn.

In 2025 Philips' revenue was about €18 billion and its operating margin about 9%, about where it had been in 2018. At the end of the year the shares stood some 14% above their level of March 2011, while the AEX had grown to about two and a half times its level then.

## Then and Now: Johnson & Johnson Lets Go of Its Consumer Brands

Johnson & Johnson took the same step ten years later. On 12 November 2021 it said it would separate its consumer health business and keep its medicines and medical devices. The consumer business held brands from Band-Aid to Listerine and Tylenol, with about $15 billion of yearly sales. It was listed as Kenvue in May 2023, and in August 2023 Johnson & Johnson exchanged most of its remaining Kenvue shares for Johnson & Johnson shares, keeping a stake of about 9.5%.[^jnj] Investors were not quick to reward it:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["JNJ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-11-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["JNJ", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 11 November 2021, the day before the separation was announced
rebased = close.loc["2021-11-11":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="phx-then-now" src="/assets/data/article-charts.json" label="Share price of Johnson & Johnson against the S&P 500, 11 November 2021 = 100, 2021 to 2025" code=code_then_now mcp="What were the daily closing prices of Johnson & Johnson (JNJ) and the S&P 500 (^GSPC) from 11 November 2021 to 31 December 2025?" %}

**At the end of 2024 Johnson & Johnson's shares were about a tenth below where they had been before the announcement, while the S&P 500 had risen about a quarter.** They made up that fall and more in 2025, but at the end of that year they were still behind the index: about 27% above their level of November 2021, against about 47%.

Both companies gave up consumer businesses to put everything on health care, which earns more on each sale but leaves more of the profit resting on fewer products. For a company that becomes narrower by selling businesses, I would watch the gross margin of what is left, the operating margin after the costs of the change, and how much of the profit rests on one product line.

[^sectors]: [Philips, Annual Report on Form 20-F for 2011, U.S. Securities and Exchange Commission, filed 21 February 2012](https://www.sec.gov/Archives/edgar/data/313216/000119312512078390/d304051d20f.htm){:target="_blank"}
[^tv]: [Engadget, "Philips officially out of the TV business as sale to TPV Technology completes", 2 April 2012](https://www.engadget.com/2012-04-02-philips-officially-out-of-the-tv-business-as-sale-to-tpv-technol.html){:target="_blank"}
[^split]: [Philips, "Philips to split company in two", 23 September 2014 (statement as published by domain-b)](https://domain-b.com/companies/companies_p/philips/20140923_lighting.html){:target="_blank"}
[^ipo]: [Philips, "Philips Lighting IPO priced at €20.00 per ordinary share", press release, 26 May 2016](https://www.philips.com/a-w/about/news/archive/standard/news/press/2016/20160526-philips-lighting-ipo-priced-at-eur-20-per-ordinary-share.html){:target="_blank"}
[^connected]: [Philips, "Philips fourth quarter results 2021", press release, 24 January 2022](https://www.philips.com/about/news-and-insights/results-press-release/philips-fourth-quarter-results-2021){:target="_blank"}, which reports the 23% fall in Connected Care's comparable sales in 2021 and the effect of the recall.

[^da]: [Philips, "Philips to sell its Domestic Appliances business to global investment firm Hillhouse Capital", press release, 25 March 2021](https://www.philips.com/about/news-and-insights/press-release/philips-to-sell-its-domestic-appliances-business-to-global-investment-firm-hillhouse-capital){:target="_blank"}
[^recall]: [Philips, "Philips issues recall notification to mitigate potential health risks related to the sound abatement foam component in certain sleep and respiratory care devices", press release, 14 June 2021](https://www.philips.com/a-w/about/news/archive/standard/news/press/2021/20210614-philips-issues-recall-notification-to-mitigate-potential-health-risks-related-to-the-sound-abatement-foam-component-in-certain-sleep-and-respiratory-care-devices.html){:target="_blank"}
[^jnj]: [Johnson & Johnson, "Johnson & Johnson Announces Final Results of Exchange Offer and Finalizes Separation of Kenvue Inc.", press release, 23 August 2023](https://www.jnj.com/johnson-johnson-announces-final-results-of-exchange-offer-and-finalizes-separation-of-kenvue-inc){:target="_blank"}

### Data and method

**Source:** Philips' (PHIA.AS) yearly accounts for 2005 to 2025 and its daily closing prices in Amsterdam from 31 March 2011 to 31 December 2025, with the AEX (^AEX), are from FinancialModelingPrep, as are the daily closing prices of Johnson & Johnson (JNJ) and the S&P 500 (^GSPC) from 11 November 2021 to 31 December 2025. The sales, the split, the listing and the recall follow the sources above; the shares of sales by sector in 2011 come from Philips' annual report.

**How the series is built:** Philips reports in euros and its financial year is the calendar year. A business that was sold drops out of revenue in the year Philips moved it to discontinued operations: televisions from 2011, lighting from 2017 and the kitchen appliances from 2021, so each of those years is lower than the one before partly for that reason. Gross margin is gross profit over revenue; operating margin is operating income over revenue, with restructuring, write-downs and the provisions for the recall included. Prices are without dividends and as adjusted by FinancialModelingPrep for changes in the number of shares.

**What I did to it:** the share prices are set to 100 at the close of 31 March 2011 (Philips and the AEX) and of 11 November 2021 (Johnson & Johnson and the S&P 500), each with its index on the same day; the price charts show the last close of each week. Revenue was €25.42 billion in 2010, €22.58 billion in 2011, €24.52 billion in 2016, €17.78 billion in 2017, €17.16 billion in 2021 and €17.83 billion in 2025. The gross margin was 37.6% in 2010, 38.3% in 2011, 47.2% in 2018 and 45.2% in 2025; the operating margin 8.1% in 2010, 9.5% in 2018, 3.2% in 2021, -8.6% in 2022 and 9.2% in 2025. Philips' record close was €47.05 on 9 April 2021 (230.0 against 195.1 for the AEX); its lowest close after the recall was €11.23 on 3 November 2022 (54.9 against 180.8), 76% below the record; on 31 December 2025 it closed at €23.24 (113.6 against 260.2). In 2011 Healthcare had sales of €8.85 billion, Lighting €7.64 billion and Consumer Lifestyle €5.82 billion, out of €22.58 billion. Johnson & Johnson stood at 88.7 against 126.5 for the S&P 500 on 31 December 2024 and at 126.9 against 147.2 on 31 December 2025 (11 November 2021 = 100).

**Limits:** FinancialModelingPrep does not give Philips' sales by business, so the revenue chart shows the whole company and the change in its mix shows only in the margins; the sector figures for 2011 come from the annual report. Revenue mixes years before and after a sale, so the size of the drop depends on the year chosen. Prices are without dividends, which Philips paid every year, so a shareholder's total return was higher than the price alone shows. A share price moves with the market and with everything else that happens to a company, so the charts show the timing of events, not their effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([ratios docs](/projects/financetoolkit/docs/ratios)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Philips' [annual report on Form 20-F for 2011](https://www.sec.gov/Archives/edgar/data/313216/000119312512078390/d304051d20f.htm){:target="_blank"}, with the sales and results of each sector in the year van Houten started, and Johnson & Johnson's [announcement of 12 November 2021](https://www.biospace.com/johnson-and-johnson-announces-plans-to-accelerate-innovation-serve-patients-and-consumers-and-unlock-value-through-intent-to-separate-consumer-health-business){:target="_blank"}, which sets out why it split off its consumer brands.

{% include ft-charts-script.html %}
