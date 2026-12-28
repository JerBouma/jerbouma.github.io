---
title: "Malaysia's 1998 Capital Controls: Fixing the Ringgit"
seo_title: "Malaysia Capital Controls 1998: Did They Work?"
date: 2036-01-29 15:00:00 +0100
last_modified_at: 2036-01-29
permalink: /articles/malaysia-capital-controls-1998
excerpt: "In September 1998 Malaysia turned down the IMF's route, fixed the ringgit at 3.80 to the dollar and kept foreign money from leaving. Interest rates halved within a year, but South Korea, which took the IMF's loan, recovered faster."
description: "Malaysia's capital controls of 1998: why Mahathir fixed the ringgit and locked in foreign money, what happened to rates, shares and growth, and whether the controls worked."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A year into the Asian financial crisis, Malaysia's prime minister decided that the markets had done enough damage. He shut the door on money leaving the country, while the IMF and most economists warned that investors would not come back."
cover:
  image: /assets/images/articles/malaysia-capital-controls-1998/cover.jpg
  alt: "Kuala Lumpur seen from a tower in August 1998: white office and apartment blocks, a highway running through green parkland, a half-built tower with red cranes in front and hills under a grey sky behind."
  credit: "Kuala Lumpur, August 1998, photo by wanghongliu, CC BY-SA 3.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:1998%E5%B9%B4_%E9%A9%AC%E6%9D%A5%E8%A5%BF%E4%BA%9A%E9%A6%96%E9%83%BD%E5%90%89%E9%9A%86%E5%9D%A1_Kuala_Lumpur,_Malaysia_-_panoramio.jpg"
  position: "50% 70%"
  creator: "wanghongliu"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

On the evening of 1 September 1998 Malaysia's central bank, Bank Negara Malaysia, announced that ringgit held abroad had to come home within a month or would no longer be accepted, and that foreign investors who sold Malaysian shares had to leave the money in the country for a year.[^controls] The next morning the ringgit was fixed at 3.80 to the US dollar. That same day Prime Minister Mahathir Mohamad dismissed his deputy and finance minister, Anwar Ibrahim, who had spent the previous year running the economy the way the IMF would have wanted.

Why would a country that had grown rich on foreign investment shut the door on foreign money? Mahathir blamed speculators for the crisis, and he wanted to cut interest rates without the ringgit falling further. The controls did give him that: interest rates halved within a year while the ringgit stayed fixed, and the economy grew again in 1999. But South Korea, which went to the IMF, recovered faster, so the data can't tell whether the controls made the difference. I follow the episode in the daily exchange rates and policy rates of the Bank for International Settlements, share prices of the Kuala Lumpur exchange and the yearly output series of the Global Macro Database, from 1996 to 2004, and set it next to Argentina, which brought in its own controls on 1 September 2019.

## The Ringgit Lost Almost Half Its Value

The crisis started in Thailand. On 2 July 1997 the Thai central bank stopped defending the baht, and within weeks investors were pulling money out of every economy in the region that looked like it, a story told in more detail in [the Asian financial crisis of 1997](/articles/asian-financial-crisis-1997). Malaysia had borrowed less abroad than Thailand, but its banks had lent heavily for property and shares, and foreign investors owned a large part of its stock market. Mahathir saw it as an attack on the country. At the IMF and World Bank meetings in Hong Kong in September 1997 he called currency trading "unnecessary, unproductive and totally immoral", and he named George Soros as one of the speculators he held responsible.[^soros] The ringgit kept falling through the autumn:

{% capture code_ringgit %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2025-12-31")

ringgit = economics.get_exchange_rates(countries=["Malaysia"], period="daily")
```
{% endcapture %}
{% include ft-chart.html id="mcc-ringgit" src="/assets/data/article-charts.json" label="Malaysian ringgit per US dollar, daily from 1996 to 2000 and monthly averages from 1996 to 2025" code=code_ringgit mcp="How many Malaysian ringgit did one US dollar cost on each trading day from January 1996 to December 2000, on which day was it highest, and what was the average rate in December 2025?" %}

**From the summer of 1997 to January 1998 the ringgit lost almost half of its value against the dollar.**

For a company that had borrowed in dollars, that meant its debt had almost doubled in ringgit. The ringgit then recovered part of the way, and by late August 1998 a dollar cost about 4.20. The rate of 3.80 that Mahathir chose was therefore about a tenth stronger than the market rate of the day before, which told everyone that the government meant to defend it.

It held it for almost seven years. On 21 July 2005, the day China loosened the yuan's tie to the dollar, Malaysia let the ringgit float again. It was at its strongest in 2011, at about three to the dollar, and in early 2024 it was weaker than at any point in the crisis. In December 2025 a dollar cost about 4.09 ringgit on average.

## Shares Lost Four Fifths of Their Value

For a year the government tried the textbook answer. In December 1997 Anwar cut government spending and announced that big projects would wait, and Bank Negara raised its interest rate to 11% in early 1998 to keep money in the country. The IMF did not have to ask for any of it, and Malaysia never borrowed from the IMF. The higher rates did not stop the selling. Foreign investors kept leaving, and part of the trade in Malaysian shares and ringgit had moved to Singapore, out of reach of Malaysian rules:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["^KLSE", "^KS11", "^SET.BK"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1996-01-01", end_date="2000-12-31")

closes = toolkit.get_historical_data()["Close"]
closes.index = closes.index.to_timestamp()

# the Kuala Lumpur Composite at the close of each week
weekly = closes["^KLSE"].resample("W-FRI").last()

# three markets at month ends, August 1998 = 100
monthly = closes.resample("ME").last().loc["1998-08":"1999-12"]
rebased = monthly / monthly.loc["1998-08-31"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mcc-shares" src="/assets/data/article-charts.json" label="Kuala Lumpur Composite Index, weekly from 1996 to 2000, and share indices of Malaysia, South Korea and Thailand from August 1998 to December 1999, August 1998 = 100" code=code_shares mcp="What was the closing value of the Kuala Lumpur Composite Index (^KLSE) at the end of each week from January 1996 to December 2000, on which day between 1997 and 1998 was it lowest, and how did ^KLSE, ^KS11 and ^SET.BK move from the end of August 1998 to the end of December 1999?" %}

**From its high in February 1997 to the day the controls were announced, Malaysia's main share index lost about four fifths of its value.**

The fall hurt far beyond the stock exchange. Malaysian companies had used shares as security for their loans, so falling prices left banks with bad debts, and the banks lent less. By the middle of 1998 the economy was shrinking fast. By then Mahathir and Anwar disagreed openly. Anwar wanted to keep rates high and let weak companies fail, while Mahathir wanted lower rates and help for the companies, some of them run by people close to his party. On the day of the controls the index stood at its lowest point of the crisis.

## The Controls Bought Room to Cut Rates

The controls were narrower than the word suggests. Malaysians and foreigners could still pay for imports and exports, and companies that had built factories in Malaysia could still send their profits home. The rules were aimed at money that could leave quickly: ringgit held in Singapore, which speculators had borrowed to bet against the currency, and foreign money in shares and bonds. Trade in Malaysian shares on Singapore's over-the-counter market was frozen on 4 September. Anwar was arrested on 20 September and later jailed.[^anwar] With the money unable to leave, the central bank could cut rates without fear for the ringgit:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2000-12-31")

rates = economics.get_central_bank_policy_rate(countries=["Malaysia"])
rates.index = rates.index.to_timestamp()

# the rate at the end of each month
rates = rates.resample("ME").last()
```
{% endcapture %}
{% include ft-chart.html id="mcc-rates" src="/assets/data/article-charts.json" label="Policy rate of Bank Negara Malaysia at the end of each month, 1997 to 2000" code=code_rates mcp="What was the central bank policy rate of Malaysia at the end of each month from January 1997 to December 2000, and when was it highest?" %}

**Malaysia's policy rate came down from 11% in the summer of 1998 to 5.5% a year later.**

The first cut came in August, a few weeks before the controls, so the controls did not start the cuts. What they did was let them continue without a run on the currency. Investors paid for it in another way. The index provider MSCI dropped Malaysia from its indices that autumn, so funds that followed them had to sell, and Malaysia only came back into its emerging markets index in June 2000.[^msci] In February 1999 the government replaced the one-year lock with a tax on the profits that foreign investors took out of the country, which was lower the longer they had stayed.[^levy]

## Malaysia Recovered, but So Did Its Neighbours

The IMF and many economists had warned that the controls would scare off foreign investors for years and deepen the recession. In the output figures that did not happen. Malaysia's economy grew again in 1999, faster than Thailand's and slower than South Korea's, the two neighbours that had followed the IMF:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1996-01-01", end_date="2004-12-31")

countries = ["Malaysia", "Thailand", "South Korea"]
gdp = economics.get_gross_domestic_product(inflation_adjusted=True, countries=countries)
growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=countries, growth=True)
gdp.index = gdp.index.astype(str)

# real GDP with 1996 = 100
output = gdp / gdp.loc["1996"] * 100
```
{% endcapture %}
{% include ft-chart.html id="mcc-gdp" src="/assets/data/article-charts.json" label="Real GDP of Malaysia, Thailand and South Korea from 1996 to 2004, 1996 = 100, and yearly growth from 1997 to 2000" code=code_gdp mcp="What was the inflation-adjusted gross domestic product of Malaysia, Thailand and South Korea in each year from 1996 to 2004, with 1996 set to 100, and what was their real growth in each year from 1997 to 2000?" %}

**In 1998 Malaysia's economy shrank by about 7%, as much as Thailand's, and South Korea, with an IMF programme, came back faster than both.**

Shares tell the same story. From the end of August 1998 to the end of 1999 the Kuala Lumpur index more than doubled, but so did the share indices of South Korea and Thailand. Most of the recovery was the region's: by the end of 1998 the panic had passed, the Federal Reserve had cut interest rates three times that autumn and the money came back to all of Asia.

The economists who studied the controls do not agree either. Ethan Kaplan and Dani Rodrik argued that the controls gave Malaysia a faster recovery and smaller falls in jobs and wages than an IMF programme would have.[^kaplan] A later IMF study concluded that the controls "neither yielded major benefits nor were costly".[^imf] Simon Johnson and Todd Mitton found that the controls mainly helped the shares of companies with ties to Mahathir. My reading is that the controls worked in the narrow sense: they let Malaysia cut rates in a falling market without losing the currency. The data cannot show that it recovered faster because of them.

## Then and Now: Argentina's Controls Did Not Hold the Peso

On 1 September 2019, exactly 21 years later, Argentina brought in capital controls of its own. The government of Mauricio Macri had lost the primary election in August, and the peso fell by about a fifth in a few days. From then on companies needed the central bank's approval to buy dollars, and people could buy no more than $10,000 a month, a limit cut to $200 after the October election.[^argentina] Counted from the month before each country's controls, the two went very different ways:

{% capture code_argentina %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1997-01-01", end_date="2021-12-31")

countries = ["Malaysia", "Argentina"]
rates = economics.get_exchange_rates(countries=countries, period="daily")
inflation = economics.get_inflation_rate(countries=countries, period="monthly")
rates.index = rates.index.to_timestamp()
inflation.index = inflation.index.astype(str)

# the price of a dollar by months from the August before the controls, month 0 = 100
monthly = rates.resample("ME").mean()
malaysia = monthly.loc["1998-08":"2000-08", "Malaysia"]
argentina = monthly.loc["2019-08":"2021-08", "Argentina"]
dollar = pd.DataFrame(
    {"Malaysia": (malaysia / malaysia.iloc[0] * 100).values, "Argentina": (argentina / argentina.iloc[0] * 100).values},
    index=range(25),
)

prices = pd.DataFrame(
    {"Malaysia": inflation.loc["1998-08":"2000-08", "Malaysia"].values, "Argentina": inflation.loc["2019-08":"2021-08", "Argentina"].values},
    index=range(25),
)
```
{% endcapture %}
{% include ft-chart.html id="mcc-argentina" src="/assets/data/article-charts.json" label="Price of a US dollar and inflation in Malaysia from August 1998 and in Argentina from August 2019, by months from the August before the controls" code=code_argentina mcp="What was the monthly average exchange rate against the US dollar of Malaysia from August 1998 to August 2000 and of Argentina from August 2019 to August 2021, with the first month set to 100, and what was the monthly inflation rate of both countries over the same months?" %}

**Two years after its controls, a dollar cost Argentines almost twice as many pesos at the official rate, while the ringgit stayed at its fixed rate.**

The controls were much alike, but the two countries were not. Malaysia earned more abroad than it spent, its inflation was about 6% at its highest, and the rate it fixed was stronger than the market's. Argentina had inflation of about 50% when it started, and as long as prices kept rising that fast the central bank had to keep letting the peso slide. A dollar on the street soon cost far more than at the official rate. Argentina's government lifted most of the controls for individuals in April 2025.[^cepo]

Both cases suggest that controls buy a government time, and that the time only helps when the rest of its policy can keep the currency at its rate. The figures I would watch are inflation against the country's trading partners, the current account, and the gap between the official exchange rate and the one in the street, which widens as soon as money finds a way around the controls.

[^controls]: [Bank Negara Malaysia, "Clarification on the new ECM notices", September 1998](https://www.bnm.gov.my/news-publications/all-news/clarification-on-the-new-ecm-notices-1/){:target="_blank"}
[^soros]: [The Christian Science Monitor, "Malaysia's Mahathir vs. Soros", 24 September 1997](https://www.csmonitor.com/1997/0924/092497.econ.econ.1.html){:target="_blank"}
[^anwar]: [Human Rights Watch, "Malaysia: Former Deputy Prime Minister Ibrahim Arrested", 23 October 1998](https://www.hrw.org/news/1998/10/23/malaysia-former-deputy-prime-minister-ibrahim-arrested){:target="_blank"}
[^msci]: [MSCI, press release on Malaysia in the MSCI indices, September 1998](https://www.msci.com/eqb/pressreleases/archive/pr199809a.html){:target="_blank"}
[^levy]: [Bank Negara Malaysia, "Repatriation of portfolio capital", February 1999](https://www.bnm.gov.my/news-publications/all-news/repatriation-of-portfolio-capital/){:target="_blank"}
[^kaplan]: [Ethan Kaplan and Dani Rodrik, "Did the Malaysian Capital Controls Work?", NBER Working Paper 8142, 2001](https://ideas.repec.org/p/nbr/nberwo/8142.html){:target="_blank"}
[^imf]: [Natalia Tamirisa, Simon Johnson, Kalpana Kochhar and Todd Mitton, "Malaysian Capital Controls: Macroeconomics and Institutions", IMF Working Paper 06/51, 2006](https://www.imf.org/en/publications/wp/issues/2016/12/31/malaysian-capital-controls-macroeconomics-and-institutions-18922){:target="_blank"}
[^argentina]: [Al Jazeera, "Argentina imposes currency controls to stem sharp drop in peso", 2 September 2019](https://www.aljazeera.com/economy/2019/09/02/argentina-imposes-currency-controls-to-stem-sharp-drop-in-peso/){:target="_blank"}, and [Buenos Aires Times, "US$200 limit: Central Bank tightens currency controls in wake of election", 28 October 2019](https://www.batimes.com.ar/news/economy/us200-limit-central-bank-tightens-currency-controls-in-wake-of-election.phtml){:target="_blank"}
[^cepo]: [PBS NewsHour, "Argentina secures IMF loan and ends most capital controls in key milestones for President Milei", April 2025](https://www.pbs.org/newshour/world/argentina-secures-imf-loan-and-ends-most-capital-controls-in-key-milestones-for-president-milei){:target="_blank"}

### Data and method

**Source:** the Bank for International Settlements for the daily ringgit and peso per US dollar, 1996 to 2025, the policy rate of Bank Negara Malaysia, 1997 to 2000, and the monthly consumer prices of Malaysia and Argentina; daily closes of the Kuala Lumpur Composite Index, South Korea's KOSPI and the Stock Exchange of Thailand index via FinancialModelingPrep, 1996 to 2000; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for real GDP of Malaysia, Thailand and South Korea, 1996 to 2004. The events come from the sources listed above.

**How the series is built:** the exchange rate is the market rate on each trading day, and from September 1998 to July 2005 the fixed rate. The policy rate is the BIS series for Malaysia, Bank Negara's intervention rate, at the end of each month. Share indices are prices in local currency without dividends. Real GDP is total output at constant prices, not output per person. Inflation is the change in consumer prices against the same month a year earlier.

**What I did to it:** I took the weekly closes of the Kuala Lumpur index (Fridays) for the first share tab, so that a single day's swing does not dominate the picture, and set the three indices to 100 at the end of August 1998 for the second. I set real GDP to 100 in 1996, the last year before the crisis. For the comparison with Argentina I took monthly averages of the daily rates and counted months from the August before each country's controls, 1998 for Malaysia and 2019 for Argentina, with 24 months after it.

**Limits:** the Argentine rate is the official one, and the parallel rate people paid in the street is not in the data. A share index in local currency leaves out what a foreign investor lost on the currency. Three countries are too few to say which policy worked better, and they differed in far more than their response to the crisis.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Ethan Kaplan and Dani Rodrik, "[Did the Malaysian Capital Controls Work?](https://ideas.repec.org/p/nbr/nberwo/8142.html){:target="_blank"}" (NBER Working Paper 8142, 2001), the case that they did. Simon Johnson and Todd Mitton, "[Cronyism and Capital Controls: Evidence from Malaysia](https://www.nber.org/papers/w8521){:target="_blank"}" (Journal of Financial Economics, 2003), on who gained from them.

{% include ft-charts-script.html %}
