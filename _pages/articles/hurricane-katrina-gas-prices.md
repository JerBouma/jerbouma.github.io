---
title: "Hurricane Katrina and Gas Prices: Natural Gas Hit a Record"
seo_title: "Hurricane Katrina Gas Prices: What the 2005 Storm Did to Energy"
date: 2034-07-25 15:00:00 +0200
last_modified_at: 2034-07-25
permalink: /articles/hurricane-katrina-gas-prices
excerpt: "After Hurricane Katrina in August 2005 crude oil rose by only 6%, but gasoline futures gained 30% in four trading days and US natural gas reached its highest monthly price on record that October."
description: "Hurricane Katrina and gas prices in data: crude oil rose 6%, gasoline futures 30% in four days, and US natural gas hit a record $13.52 in October 2005."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Katrina shut the oil platforms, refineries and gas fields of the Gulf of Mexico at the same time. What happened to each price depended on whether the missing supply could be found somewhere else."
cover:
  image: /assets/images/articles/hurricane-katrina-gas-prices/cover.jpg
  alt: "Aerial photograph of a refinery tank farm standing in dark floodwater, with a large white storage tank in the foreground, pipework and smaller tanks behind it."
  credit: "Murphy Oil refinery, Meraux, Louisiana, 26 September 2005, US Coast Guard, public domain (National Archives via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Pollution_-_ESU_St._Louis_Response_-_Murphy_Oil_-_26-HK-244-77_-_DPLA_-_855c27e65c39c5ddedf507c4df33edcb.JPG"
  position: "50% 50%"
  creator: "U.S. Coast Guard"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the morning of 29 August 2005 Hurricane Katrina came ashore in southeast Louisiana and then in Mississippi. The levees of New Orleans broke, much of the city flooded, and more than a thousand people died along the coast. The storm also passed straight through the centre of the American energy industry. The oil and gas platforms in the Gulf of Mexico had been evacuated, and the refineries along the Mississippi below Baton Rouge stood in water or had no power. A month later Hurricane Rita came ashore further west, near the refineries of Port Arthur and Lake Charles.

What did the two storms do to energy prices? Less than you might expect for crude oil, which rose only a little and fell back within a week. Gasoline jumped by almost a third in four trading days, and natural gas kept rising into the autumn, to its highest monthly price on record. The difference came from what could be replaced: oil from emergency stocks, gasoline only once the refineries came back, and natural gas hardly at all. This is that story, told with daily New York futures prices, the World Bank's monthly commodity prices and US consumer prices from 2003 to 2007, next to Hurricane Harvey in 2017.

## Crude Oil Rose 6%, Gasoline 30%

Within days of the storm the industry counted the damage. Refineries with nearly 2 million barrels a day of capacity were shut, next to the platforms out at sea.[^eia2006] On 2 September the members of the International Energy Agency agreed to put an extra 60 million barrels of oil and gasoline on the market over the next month.[^iea] The United States also lent crude oil from its strategic reserve to refiners that were short of it. Oil and gasoline went very different ways:

{% capture code_futures %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CLUSD", "RBUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-08-01", end_date="2005-10-31", benchmark_ticker=None)

futures = toolkit.get_historical_data()["Close"]
futures.index = futures.index.astype(str)
# Labor Day: the exchange was closed and the series repeats the close of 2 September
futures = futures.drop(index="2005-09-05", errors="ignore")

# the last close before Katrina came ashore = 100
rebased = futures / futures.loc["2005-08-26"] * 100

oil_peak = rebased["CLUSD"].max() - 100
gasoline_peak = rebased["RBUSD"].max() - 100
```
{% endcapture %}
{% include ft-chart.html id="hk-futures" src="/assets/data/article-charts.json" label="Crude oil and gasoline futures by trading day, 1 August to 31 October 2005, 26 August 2005 = 100" code=code_futures mcp="What were the daily closing prices of crude oil futures (CLUSD) and gasoline futures (RBUSD) from 1 August to 31 October 2005, and by how much did each rise from 26 August 2005 to its highest close in the weeks after?" %}

**Crude oil futures rose by 6% at most and were back below their level before the storm within a week. Gasoline futures gained 30% in four trading days.**

The oil that the Gulf could no longer pump was replaced from stocks, and refineries elsewhere in the world could keep running. The refineries themselves could not be replaced so quickly, and gasoline is what they make. At the pump, the average price in the United States rose more in the week after Katrina than in any week since the government's weekly survey began in 1990.[^pump] Gasoline futures fell back below their level of 26 August by the middle of September, as the refineries restarted. Rita then closed the refineries of Texas and western Louisiana, and at the peak, in late September, almost 29% of American refining capacity was shut.[^eia2006] Gasoline rose again, but far less than after Katrina.

## Natural Gas Reached a Record in October

Natural gas had been rising before the storms. In the first seven months of 2005 the price at Henry Hub in Louisiana, where the main pipelines meet, averaged about $6.80 per million British thermal units. In August, still before Katrina reached land, it was close to $10. Then the two storms took out a large part of the Gulf's gas fields. The production they shut in over the following months came to about a fifth of a normal year's output of the federal offshore fields.[^eia2006] Prices kept going:

{% capture code_natural_gas %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

natural_gas = economics.get_commodity_prices(commodity="Natural gas US")["Natural gas US"]
natural_gas.index = natural_gas.index.astype(str)

to_2007 = natural_gas.loc["2004-01":"2007-12"]
to_2025 = natural_gas.loc["2004-01":"2025-12"]
record_month = natural_gas.idxmax()

real = economics.get_commodity_prices(commodity="Natural gas US", deflate_with="United States")["Natural gas US"]
real.index = real.index.astype(str)
december_2025_against_october_2005 = real.loc["2025-12"] / real.loc["2005-10"] - 1
```
{% endcapture %}
{% include ft-chart.html id="hk-natural-gas" src="/assets/data/article-charts.json" label="US natural gas price at Henry Hub by month, 2004 to 2007 and 2004 to 2025" code=code_natural_gas mcp="In the World Bank commodity price data, what was the monthly US natural gas price (Henry Hub) from January 2004 to December 2025, which month was the highest since 1960, and how did December 2025 compare with October 2005 after US inflation?" %}

**In October 2005 US natural gas cost $13.52 per million British thermal units, the highest monthly price in the World Bank's records back to 1960.**

Natural gas had nowhere else to come from. Oil can be shipped across the world in tankers, but in 2005 the United States could import gas only by pipeline from Canada or through a handful of terminals for liquefied gas. There was no emergency reserve to release either. And the storms came just as utilities were filling their storage for the winter. My reading is that the price had to rise until enough buyers, mostly factories and power stations, stopped using gas. The data shows the timing, not the cause. The price stayed high until the end of the year and was back near $7.50 by February 2006.

The shortage was over within months. The price came near the record once more in June 2008, before the financial crisis, and after that shale gas from wells drilled onshore changed the market: from 2009 to 2025 no month reached $9. In December 2025 natural gas cost $4.25, which after inflation is about a fifth of the price of October 2005.

## Energy Bills Pushed Inflation Near 5%

Households felt both storms in the price index. The energy part of US consumer prices covers fuel for the car, heating oil and the gas and electricity bills of a home. In the twelve months to September 2005 it rose by more than a third:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="2003-01-01", end_date="2007-12-31")

energy = economics.get_inflation_rate(countries="United States", period="monthly", measure="energy")["United States"]
all_items = economics.get_inflation_rate(countries="United States", period="monthly")["United States"]
core = economics.get_inflation_rate(countries="United States", period="monthly", measure="core")["United States"]

inflation = pd.DataFrame({"Energy": energy, "All items": all_items, "Core": core})
inflation.index = inflation.index.astype(str)

september_2005 = inflation.loc["2005-09"]
```
{% endcapture %}
{% include ft-chart.html id="hk-inflation" src="/assets/data/article-charts.json" label="US inflation, energy and all items, by month, 2003 to 2007" code=code_inflation mcp="What was the US inflation rate over 12 months for energy, for all items and for core prices (less food and energy) each month from January 2003 to December 2007, and what were they in September 2005?" %}

**In September 2005 overall US inflation reached 4.7%, while prices without food and energy rose by only 2%.**

For the Federal Reserve the question was whether to look through the jump. It met on 20 September, three weeks after Katrina and days before Rita, and raised its rate by a quarter point to 3.75%, as it had at every meeting since the middle of 2004. Its statement said that output "appeared poised to continue growing at a good pace before the tragic toll of Hurricane Katrina", and that the storm would set back spending, production and employment only "in the near term".[^fomc] Core inflation of about 2% made that an easy call. A year later energy prices were falling, and in October 2006 energy cost about a tenth less than twelve months before.

## Then and Now: After Harvey, Natural Gas Hardly Moved

Twelve years later another storm hit the same industry. Hurricane Harvey came ashore in Texas on the night of 25 August 2017 and then stalled over Houston for days, with record rain. Refineries along the coast shut or slowed down, and in the week after landfall the Gulf Coast refineries processed about a third less crude oil than the week before.[^harvey] Measured from the last close before each storm reached land, the two fuels tell different stories:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit


def after_landfall(start: str, end: str, last_close: str, holiday: str) -> pd.DataFrame:
    """Gasoline and natural gas futures by trading days from the last close before landfall = 100."""
    toolkit = Toolkit(["RBUSD", "NGUSD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker=None)
    futures = toolkit.get_historical_data()["Close"]
    futures.index = futures.index.astype(str)
    futures = futures.drop(index=holiday, errors="ignore").loc[last_close:].iloc[:31]
    return (futures / futures.iloc[0] * 100).reset_index(drop=True)


katrina = after_landfall("2005-08-01", "2005-11-30", "2005-08-26", "2005-09-05")
harvey = after_landfall("2017-08-01", "2017-11-30", "2017-08-25", "2017-09-04")

gasoline = pd.DataFrame({"Katrina, 2005": katrina["RBUSD"], "Harvey, 2017": harvey["RBUSD"]})
natural_gas = pd.DataFrame({"Katrina, 2005": katrina["NGUSD"], "Harvey, 2017": harvey["NGUSD"]})

largest_rise = pd.DataFrame({"Gasoline": gasoline.max() - 100, "Natural gas": natural_gas.max() - 100})
```
{% endcapture %}
{% include ft-chart.html id="hk-then-now" src="/assets/data/article-charts.json" label="Gasoline and natural gas futures by trading day after Katrina (2005) and Harvey (2017), last close before landfall = 100" code=code_then_now mcp="What were the daily closing prices of gasoline futures (RBUSD) and natural gas futures (NGUSD) for 30 trading days after 26 August 2005 and after 25 August 2017, and what was the largest rise of each from those two dates?" %}

**After Harvey gasoline futures rose by about 15% in a week, half as much as after Katrina, and natural gas by less than a tenth, against 45% in 2005.**

Gasoline still depended on the refineries of the Gulf Coast, so it reacted in the same way, only less. Natural gas had moved away. In 1997 the Gulf of Mexico produced about a quarter of all American gas, and by 2018 only 4%, because drilling for shale gas onshore had become cheaper than drilling offshore.[^gulf] A storm in the Gulf could no longer take out a large share of supply. When a hurricane heads for the Gulf, the question from 2005 is where the missing supply could come from. For gasoline that is the refining capacity along the coast. For natural gas it was the Gulf's share of production, and that is the number that changed.

The opposite case was the [oil price shock of 1990](/articles/oil-price-shock-1990), when crude oil itself went missing after Iraq invaded Kuwait and its price doubled. Five years after Katrina the same waters had their next disaster, [BP's Deepwater Horizon spill](/articles/bp-deepwater-horizon-2010).

[^eia2006]: [US Energy Information Administration, "The Impact of Tropical Cyclones on Gulf of Mexico Crude Oil and Natural Gas Production", June 2006](https://www.eia.gov/naturalgas/articles/hurricanesindex.php){:target="_blank"}
[^iea]: [International Energy Agency, "Contributions of IEA Member Countries to the Hurricane Katrina Oil Supply Disruption", 6 September 2005](https://www.iea.org/news/contributions-of-iea-member-countries-to-the-hurricane-katrina-oil-supply-disruption){:target="_blank"}
[^pump]: [US Energy Information Administration, "Gasoline prices: second largest one-week increase since 1990", 1 March 2011](https://www.eia.gov/todayinenergy/detail.php?id=310){:target="_blank"}
[^fomc]: [Federal Reserve, FOMC statement, 20 September 2005](https://www.federalreserve.gov/boarddocs/press/monetary/2005/20050920/default.htm){:target="_blank"}
[^harvey]: [US Energy Information Administration, "Hurricane Harvey caused U.S. Gulf Coast refinery runs to drop, gasoline prices to rise", 11 September 2017](https://www.eia.gov/todayinenergy/detail.php?id=32852){:target="_blank"}
[^gulf]: [US Energy Information Administration, "New projects expected to reverse Gulf of Mexico natural gas production declines", 26 November 2018](https://www.eia.gov/todayinenergy/detail.php?id=37593){:target="_blank"}

### Data and method

**Source:** daily closing prices of New York (NYMEX) futures for crude oil (WTI), gasoline and natural gas come from FinancialModelingPrep, for August to November 2005 and 2017. Monthly US natural gas prices come from the World Bank's Commodity Price Data (The Pink Sheet), 1960 to 2025. US consumer prices, all items, energy and core, come from the US Bureau of Labor Statistics (CPI-U), 2003 to 2007 and to 2025.

**How the series is built:** the futures prices are the daily close of the nearest contract, in dollars per barrel for crude oil, per gallon for gasoline and per million British thermal units for natural gas. The World Bank's natural gas price is the monthly average spot price at Henry Hub. Inflation is the change of the consumer price index over twelve months.

**What I did to it:** the futures are set to 100 on the last close before landfall, 26 August 2005 and 25 August 2017, and Labor Day, when the exchange was closed, is dropped from both. For the comparison with Harvey both storms are counted in trading days, 30 after landfall. The real natural gas price is deflated with US consumer prices to dollars of December 2025.

**Limits:** futures are traded wholesale prices. Spot cargoes in New York Harbor and prices at the pump moved by different amounts and on different days, and the spot price of gasoline rose much further than the futures in the first days after Katrina. Rita came four weeks after Katrina, so the monthly prices and the inflation of September and October 2005 hold both storms. Damage figures and the policy steps come from the sources, not from the data, and the reasons I give for the different moves are my reading.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Lutz Kilian, "[Not All Oil Price Shocks Are Alike: Disentangling Demand and Supply Shocks in the Crude Oil Market](https://doi.org/10.1257/aer.99.3.1053){:target="_blank"}" (American Economic Review, 2009), on why the cause of a price move matters for its effect. Lutz Kilian, "[Explaining Fluctuations in Gasoline Prices: A Joint Model of the Global Crude Oil Market and the U.S. Retail Gasoline Market](https://doi.org/10.5547/ISSN0195-6574-EJ-Vol31-No2-4){:target="_blank"}" (The Energy Journal, 2010), which looks at refinery shocks such as the hurricanes of 2005 separately from crude oil.

{% include ft-charts-script.html %}
