---
title: "Tequila Crisis 1994: How the Peso Lost Half Its Value"
seo_title: "Tequila Crisis 1994: Mexico's Peso Devaluation Explained"
date: 2026-12-15 15:00:00 +0100
last_modified_at: 2026-12-13
permalink: /articles/tequila-crisis-1994
excerpt: "In December 1994 Mexico tried to make its currency a little cheaper. Within days it had lost control of the peso, and ordinary Mexicans paid for it in the years after."
description: "The Tequila crisis of 1994 in Mexico: the peso lost 54% of its value in 80 days, reserves fell to $6.4 billion, inflation reached 52% and real GDP fell 10.4%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1994 Mexico was held up as an example to other emerging economies. Then one evening in December 1994 its government sat down with business leaders and unions to talk about the peso."
cover:
  image: /assets/images/articles/tequila-crisis-1994/cover.jpg
  alt: "The stone building of the Bank of Mexico on a street corner in the centre of Mexico City, with pedestrians and cycle taxis on the crossing in front of it."
  credit: "The Bank of Mexico's main building in Mexico City, August 2021, ProtoplasmaKid, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Edificio_del_Banco_de_Mexico_2021.jpg"
  position: "50% 45%"
  creator: "ProtoplasmaKid"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

In late September 1994 the world's finance ministers and central bankers gathered in a Spanish castle to celebrate fifty years of the IMF and the World Bank. The [star of the evening](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"} was Pedro Aspe, the finance minister of Mexico. He told them how his country had left its debts and its high inflation behind and had opened itself up to the world, and he had good reason to be proud. A free trade agreement with the United States and Canada had started that January, and in the spring Mexico had been admitted to the OECD, the club of rich countries.

Less than three months later the peso collapsed, and at the end of January some of the people in that audience were on the telephone at night, trying to keep Mexico from going under. How could a star pupil get into trouble that quickly?

## A Year That Began With an Uprising

On New Year's Day 1994, the day the trade agreement took effect, an armed group calling itself the Zapatistas [took over towns](https://dash.harvard.edu/server/api/core/bitstreams/7312037c-a566-6bd4-e053-0100007fdf3b/content){:target="_blank"} in Chiapas, a poor state in the far south. In March Luis Donaldo Colosio, the ruling party's candidate for president, was shot dead at a public rally. Foreign investors became nervous.

That was a problem, because the country depended on them. Mexico bought far more abroad than it sold, and foreign investors lent it the difference. The government also promised to keep the peso within a narrow band against the dollar, which had helped to bring inflation down. However, Mexican prices still rose faster than American ones, so Mexican goods became more and more expensive for foreigners while imports looked cheap. Mexico's balance with the rest of the world, its real exchange rate, which shows how expensive the country had become, and its reserves of foreign currency:

{% capture code_setup %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="2000-12-31")

current_account = economics.get_current_account_balance_to_gdp_ratio(countries=["Mexico"])

real_exchange_rate = economics.get_real_effective_exchange_rate(countries=["Mexico"])
real_exchange_rate = real_exchange_rate / real_exchange_rate.loc["1990"].iloc[0] * 100

reserves = economics.get_foreign_exchange_reserves(countries=["Mexico"])

# the Federal Reserve's policy rate in 1994
policy_rate = economics.get_central_bank_policy_rate(period="daily")["United States"]
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["1994-01-01":"1994-12-31"].dropna()
```
{% endcapture %}
{% include ft-chart.html id="tq-setup" src="/assets/data/article-charts.json" label="Mexico's current account balance, real effective exchange rate and total reserves, 1988 to 2000" code=code_setup mcp="Using the Global Macro Database and the World Bank, what were the current account balance as a share of GDP, the real effective exchange rate and the total reserves of Mexico in each year from 1988 to 2000?" %}

**By 1994 Mexico was borrowing about 5% of everything it produced from abroad each year.**

Next to that, American interest rates were going up, which gave investors a good reason to take their money home. To keep them in, the government replaced its ordinary peso bills with tesobonos, which were paid out in pesos but followed the value of the dollar. Anyone who held them was protected if the peso fell, and the government carried that risk instead. By November they made up [half of the debt outstanding](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"}, up from a very small part in February.

Some economists said openly that the peso was too expensive. Rudiger Dornbusch of MIT warned that spring of "great damage" if it was not devalued. In November the outgoing and incoming presidents, Carlos Salinas and Ernesto Zedillo, [discussed it for hours](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"} at Salinas's home, but Aspe was firmly against it and nothing was done. Outsiders could not see how little foreign currency the central bank had left, and that included the IMF.

## One Evening Meeting Decided the Peso

Zedillo had been president for less than three weeks when the Zapatistas came out of hiding again, on Monday 19 December. Share prices fell and the peso came under pressure at once. His new finance minister, Jaime Serra Puche, had made his name negotiating the trade agreement and had little experience with financial markets.

Serra could not act on his own. Since the late 1980s the government had worked with employers and unions in a pact against inflation, and it had promised not to touch the exchange rate without asking them first. So he called them together that same evening. According to the [IMF's history of the crisis](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"}, he proposed to let the peso float freely, both groups refused, and they settled on a devaluation of 15% for the next morning. What a dollar cost in pesos before and after that meeting:

{% capture code_peso %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1994-01-01", end_date="1996-12-31")

peso = economics.get_exchange_rates(period="daily")["Mexico"].dropna()
peso.index = peso.index.astype(str)

# the share of its dollar value the peso lost since 19 December 1994
value_lost = 1 - peso.loc["1994-12-19"] / peso
```
{% endcapture %}
{% include ft-chart.html id="tq-peso" src="/assets/data/article-charts.json" label="Mexican pesos per US dollar, daily, 1994 to 1996" code=code_peso mcp="Using the BIS daily exchange rates, how many Mexican pesos did a US dollar cost on each day from 1 December 1994 to 31 March 1995, and on which day was the peso at its weakest?" %}

**The small step lasted two days, and by March the peso had lost more than half of its value.**

A devaluation of 15% told everyone that the promise could be broken, without convincing anyone that this would be the last time. The central bank kept selling dollars to hold the new line, and on Thursday the government gave up and let the peso go. Much of the money that left in those days seems to have belonged to Mexicans, and the IMF's historian thinks that people who had heard about the plan on Monday evening were probably among the first to move. Serra was replaced before the year was over.

Jeffrey Sachs, Aaron Tornell and Andrés Velasco [argue](https://www.nber.org/papers/w5563){:target="_blank"} that the panic fed on itself. Each investor ran because the others were running, and that could only happen because the reserves were already low and the short-term dollar debt was high. I find that convincing, although yearly figures like the ones above can't prove it.

## A Rescue Put Together in One Night

In January the question was no longer what the peso was worth. Tesobonos were falling due all year, the peso cost of paying them back went up with every fall of the currency, and few investors wanted to lend Mexico the money again. Washington feared that a Mexican default would bring down other countries too. Some emerging markets were already being dragged along, which the press called the ['tequila effect'](https://dash.harvard.edu/server/api/core/bitstreams/7312037c-a566-6bd4-e053-0100007fdf3b/content){:target="_blank"}.

President Clinton first asked Congress to guarantee loans to Mexico. [Too few of its members](https://www.piie.com/publications/chapters_preview/43/6iie2717.pdf){:target="_blank"} were willing to support it, and critics called it a bailout of speculators. On the evening of 30 January the Speaker of the House, Newt Gingrich, telephoned the White House to say that the plan would not pass.

What followed is described hour by hour in the [IMF's history](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"}. Around midnight Clinton agreed to lend the money from a fund of the Treasury that did not need a vote. It was only half of what had been promised, and Stanley Fischer, the second man at the IMF, later said he feared that night that "Western civilization as we knew it was coming to an end". Early the next morning his boss, Michel Camdessus, decided to more than double the IMF's own loan, before asking the countries that would have to approve it.

**Before lunch Washington could announce a package of about $50 billion.**

Several European countries were angry about the way it was done, and some abstained when the IMF's loan [was approved](https://www.imf.org/external/np/sec/pr/1995/pr9510.htm){:target="_blank"}. They also had a point of principle, since the money made sure that investors who had taken a risk on Mexico were paid in full. In return for its loan the United States had Mexico's oil income pass through an account in New York as security. Mexico paid the Americans back [more than three years early](https://clintonwhitehouse6.archives.gov/1997/01/1997-01-15-fact-sheet-on-mexico-debt-repayment.html){:target="_blank"}.

## Ordinary Mexicans Got the Bill

The rescue saved the government from default, but it could not undo what the weaker peso did to people at home. Everything that came from abroad, or was made with parts from abroad, became far more expensive. Inflation in the years around the crisis and, in the second tab, up to the end of 2025:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1993-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Mexico"])

# the first tab: the crisis years
crisis = inflation.loc["1993":"1998"]
```
{% endcapture %}
{% include ft-chart.html id="tq-inflation" src="/assets/data/article-charts.json" label="Inflation in Mexico, monthly, 1993 to 1998 and 1993 to 2025" code=code_inflation mcp="What was the inflation rate of Mexico, as the change in consumer prices on a year earlier, in each month from January 1993 to December 2025, and what was its average from 2002 to 2025?" %}

**At the end of 1995 prices were about half as high again as a year before.**

Interest rates shot up at the same time, and that hit everyone with a loan. In the good years the banks, only just privatised, had lent freely to households and companies. Many of them [could no longer pay](https://dash.harvard.edu/server/api/core/bitstreams/7312037c-a566-6bd4-e053-0100007fdf3b/content){:target="_blank"}, and the state ended up taking over a large part of the banks' bad loans. A protest movement of indebted farmers, El Barzón, [grew rapidly](https://epress.lib.uts.edu.au/journals/index.php/portal/article/view/61){:target="_blank"} as small companies and households joined it. If a bank took a house, its leader [said in 1996](https://multinationalmonitor.org/hyper/mm0696.07.html){:target="_blank"}, the members opened the door and occupied it.

The higher prices also ate away the advantage of a cheap currency. By 2000 Mexico was as expensive for foreigners as it had been before the crisis, even though the peso had never recovered. It took until the early 2000s before inflation was low again, and from 2002 to 2025 it averaged 4.5%. In December 2025 it was 3.7%.

## Selling to the United States Pulled Mexico Out

The first half of 1995 was the worst of it. Companies let people go, and unemployment nearly doubled by the summer. Mexico's economy next to that of the United States, with unemployment and exports in the other tabs:

{% capture code_gdp %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="2000-12-31")

growth = economics.get_gross_domestic_product_growth(countries=["Mexico", "United States"])
growth.index = growth.index.astype(str)

# the level of real GDP, with the fourth quarter of 1994 set to 100
real_gdp = (1 + growth.loc["1993Q1":"1997Q4"]).cumprod()
real_gdp = real_gdp / real_gdp.loc["1994Q4"] * 100

unemployment = economics.get_unemployment_rate(countries=["Mexico"])

exports_to_gdp = economics.get_exports_to_gdp_ratio(countries=["Mexico"])
```
{% endcapture %}
{% include ft-chart.html id="tq-gdp" src="/assets/data/article-charts.json" label="Real GDP of Mexico and the United States, and Mexico's unemployment rate and exports as a share of GDP" code=code_gdp mcp="What was the quarterly real GDP growth of Mexico and the United States from 1994 to 1997, and what was the monthly unemployment rate of Mexico from 1994 to 1996?" %}

**The economy shrank by a tenth in half a year, and by the end of 1996 it had made up the loss.**

The help came from abroad. The cheap peso made Mexican products attractive at a time when the American economy was doing well, and the trade agreement kept the border open to them. The figures can't tell which of these did the most. The recovery also says little about the families with a loan they couldn't pay, since they don't show up in a figure for the whole economy.

## Then and Now: Thailand Fell Into the Same Trap

Two and a half years later it was Thailand's turn. It too was a fast-growing economy with a currency held steady against the dollar, which had made it look safe for banks and companies to [borrow abroad](https://www.federalreservehistory.org/essays/asian-financial-crisis){:target="_blank"}. In July 1997, after months of pressure, it let the baht go, and the trouble spread to Indonesia and South Korea. Both currencies from the last day before the promise was broken:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1994-01-01", end_date="1999-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# 500 trading days from the last day before the peg broke, that day = 100
peso = rates["Mexico"].dropna().loc["1994-12-19":].iloc[:501]
peso = (peso / peso.iloc[0] * 100).reset_index(drop=True)
baht = rates["Thailand"].dropna().loc["1997-07-01":].iloc[:501]
baht = (baht / baht.iloc[0] * 100).reset_index(drop=True)

# yearly inflation, for what happened to prices afterwards
inflation = economics.get_inflation_rate(countries=["Mexico", "Thailand"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="tq-then-now" src="/assets/data/article-charts.json" label="The Mexican peso and the Thai baht per US dollar in the 500 trading days after their pegs broke" code=code_then_now mcp="Using the BIS daily exchange rates, how did the Thai baht per US dollar move from 1 July 1997 to 30 June 1999, on which day was it weakest, and how does that compare with the Mexican peso from 19 December 1994 to 19 December 1996?" %}

**At their worst the two currencies had fallen almost equally far, but only the baht won part of it back.**

I think the difference lies largely in what happened to prices. Inflation in Thailand stayed far lower than it had been in Mexico, so the baht could recover, while the peso had to stay weak only to make up for prices that had risen so much.

For a country that fixes its currency I would look first at how much foreign currency it has left compared with the debts that fall due soon. Next to that, it matters how much it borrows abroad each year and whether its prices rise faster than those of its neighbours, because that is how Mexico came to depend on its lenders. Mexico itself never went back to a band. When the [oil price collapsed in 2014](/articles/oil-price-crash-2014), the peso fell a long way again, but this time there was no promise to defend.

### Data and method

**Source:** the Bank for International Settlements' daily US dollar exchange rates for the peso, 1994 to 1996, and the baht, 1997 to 1999, its policy rates for the Federal Reserve and its consumer prices for monthly inflation, 1993 to 2025; the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the current account, the real effective exchange rate, exports to GDP and yearly inflation, 1988 to 2000; the World Bank's World Development Indicators for total reserves, from the IMF's International Financial Statistics; and the OECD for quarterly real GDP growth and monthly unemployment.

**How the series is built:** the exchange rate is pesos or baht per US dollar on each trading day. Reserves are the stock at the end of each year in current dollars, gold included. Inflation is the change in the consumer price index on the same month a year earlier. GDP growth is quarter on quarter, adjusted for inflation and seasonal patterns.

**What I did to it:** the loss in a currency's value is one minus the old rate divided by the new one. I rebased the real effective exchange rate from 2015 = 100 to 1990 = 100, chained the quarterly growth rates into a level of real GDP with the fourth quarter of 1994 at 100, and set each currency to 100 on the last trading day before its peg broke. Nothing else is adjusted.

**Limits:** the reserves and the current account are yearly, so they only show where Mexico stood at the end of 1993 and 1994. The weeks in which the reserves ran out are not in them. There are no Mexican interest rates in these datasets before 1997. The events and the debt figures come from the sources cited.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** James Boughton, "[Tequila Hangover: The Mexican Peso Crisis and Its Aftermath](https://www.imf.org/external/pubs/ft/history/2012/pdf/c10.pdf){:target="_blank"}", chapter 10 of Tearing Down Walls: The International Monetary Fund 1990-1999 (IMF, 2012), for the crisis day by day from inside the IMF. Jeffrey Sachs, Aaron Tornell and Andrés Velasco, "[The Mexican Peso Crisis: Sudden Death or Death Foretold?](https://www.nber.org/papers/w5563){:target="_blank"}" (Journal of International Economics, 1996), on why low reserves and short-term dollar debt made a panic possible. Graciela Kaminsky and Carmen Reinhart, "[The Twin Crises: The Causes of Banking and Balance-of-Payments Problems](https://www.aeaweb.org/articles?id=10.1257/aer.89.3.473){:target="_blank"}" (American Economic Review, 1999), on why currency crises and banking crises so often come together.

{% include ft-charts-script.html %}
