---
title: "Volkswagen's Dieselgate: Shares Lost a Third in Two Days"
seo_title: "Volkswagen Dieselgate: What It Did to the Stock and Profits"
date: 2027-05-04 15:00:00 +0200
last_modified_at: 2027-05-04
permalink: /articles/volkswagen-dieselgate-2015
excerpt: "Volkswagen sold millions of diesel cars that were only clean when somebody was testing them. It took a small university study to bring that out."
description: "Dieselgate in numbers: Volkswagen's shares fell 34.7% in two days in September 2015, diesel charges hit €29.0 billion and the dividend fell to €0.17."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Volkswagen advertised its diesel cars as clean, and in the official tests they were. Then a few American engineers measured them on the road."
cover:
  image: /assets/images/articles/volkswagen-dieselgate-2015/cover.jpg
  alt: "The red brick power station of the Volkswagen plant in Wolfsburg with four tall chimneys against a clear blue sky, with weeping willows on a grass bank in front."
  credit: "Wolfsburg Volkswagen Plant, Jorge Franganillo, June 2025, CC BY 4.0 (Wikimedia Commons), cropped"
  link: "https://commons.wikimedia.org/wiki/File:Wolfsburg_Volkswagen_Plant.jpg"
  position: "50% 45%"
  creator: "Jorge Franganillo"
  license: "https://creativecommons.org/licenses/by/4.0/"
---

In 2013 a small team of engineers from West Virginia University drove three diesel cars [around southern California and up to Seattle](https://magazine-archive.wvu.edu/stories/2016/04/19/double-exposure){:target="_blank"}, measuring what came out of the exhaust along the way. The group that paid for the study, the International Council on Clean Transportation, expected good news: American limits were the strictest in the world, so diesel cars sold there had to be very clean. The BMW on the trip mostly was. The two Volkswagens, a Jetta and a Passat, [gave off far more nitrogen oxides than the law allowed](https://www.sbs.com.au/news/article/vws-clean-diesel-strategy-unraveled-by-outside-emissions-tests/m6qzj9bai){:target="_blank"}.

Volkswagen was one of the largest carmakers in the world, and for years its commercials had told Americans about its 'clean diesel'. The study had cost $70,000. This is the story of what it set in motion, and of what happens to a company when millions of customers find out that they were cheated.

## Volkswagen Ran Out of Explanations

The researchers published their results in the spring of 2014 and the regulators in California started asking questions. Volkswagen [spoke of technical issues and unexpected conditions on the road](https://www.sbs.com.au/news/article/vws-clean-diesel-strategy-unraveled-by-outside-emissions-tests/m6qzj9bai){:target="_blank"}, and at the end of that year it recalled its American diesels for a repair. California tested the repaired cars itself and found that they were still too dirty. Only when the regulators threatened to keep the new 2016 models off the market did Volkswagen admit what was going on. Software in the engine [recognised an official test](https://www.epa.gov/archive/epa/newsreleases/epa-california-notify-volkswagen-clean-air-act-violations-carmaker-allegedly-used.html){:target="_blank"} and switched the emission controls fully on, and on the road the same cars gave off up to 40 times the permitted amount.

Why would a carmaker do this? Volkswagen's own account is that the decision was made in 2006 [below the level of its management board](https://annualreport2018.volkswagenag.com/group-management-report/diesel-issue.html){:target="_blank"}, when the engine was being developed. The same account says that the directors who heard of it in the summer of 2015 expected a settlement like those of other carmakers before them, at a cost the company could carry. The US Environmental Protection Agency (EPA) made the case public instead, on Friday 18 September, when the stock exchange in Frankfurt had already closed for the weekend. The shares of Volkswagen and BMW and the German stock index, the DAX, in the months around that day:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-09-01", end_date="2015-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# all set to 100 on Friday 18 September 2015, the last close before the EPA notice reached the market
rebased = prices / prices.loc["2015-09-18"] * 100
rebased["Volkswagen divided by the DAX"] = rebased["VOW3.DE"] / rebased["Benchmark"] * 100

first_day = prices["VOW3.DE"].loc["2015-09-21"] / prices["VOW3.DE"].loc["2015-09-18"] - 1
two_days = rebased.loc["2015-09-22"] - 100
lowest = rebased["VOW3.DE"].agg(["min", "idxmin"])
```
{% endcapture %}
{% include ft-chart.html id="vw-days" src="/assets/data/article-charts.json" label="Share price of Volkswagen, BMW and the DAX, daily closing prices with 18 September 2015 set to 100, September to December 2015, and Volkswagen divided by the index" code=code_days mcp="What were the daily closing prices of Volkswagen preference shares (VOW3.DE), BMW (BMW.DE) and the DAX (^GDAXI) from 1 September to 31 December 2015, how much did Volkswagen fall on 21 and 22 September 2015 against its close of 18 September, and when did it close lowest?" %}

**On Monday the shares lost almost a fifth of their value, and on Tuesday they lost another fifth.**

The second fall came with a second piece of news. The EPA had written about roughly half a million cars in the United States, and on Tuesday Volkswagen itself said that [11 million cars around the world](https://www.bbc.com/news/business-34325005){:target="_blank"} had the software, [most of them in Europe](https://www.bbc.com/news/business-34324772){:target="_blank"}. From then on nobody could say what this would cost. BMW fell as well that week, although it was not part of the case. My guess is that investors wondered whose diesels would be next, since California was already [looking at other manufacturers](https://www.bbc.com/news/business-34324772){:target="_blank"}.

## The Chief Executive Was Gone by Wednesday

Germans were shocked. Volkswagen was the country's mightiest carmaker, and its customers had [paid extra for what they thought was a greener car](https://www.bbc.com/news/business-34325005){:target="_blank"}. Michael Horn, who ran the American business, said the company had "totally screwed up". Martin Winterkorn, who had led Volkswagen since 2007 and was the best paid chief executive in Germany, said in a video that he was "endlessly sorry".

**A day after that apology Winterkorn resigned, [saying that he was not aware of any wrongdoing on his part](https://www.cbc.ca/lite/story/1.3239916){:target="_blank"}.**

Before the scandal, the extension of his contract that same week had been seen as a formality. The board gave the job to [Matthias Müller, the head of Porsche](https://newsroom.porsche.com/en/company/matthias-mueller-porsche-volkswagen-ceo-11435.html){:target="_blank"}, which is part of the same group, and he called winning back trust [his most urgent task](https://www.bbc.com/news/business-34324772){:target="_blank"}.

There was also harm that no share price shows. Nitrogen oxides help to form smog and fine dust, which make people ill. Researchers estimated that the extra exhaust of the American cars alone would lead to [about sixty early deaths](https://iopscience.iop.org/article/10.1088/1748-9326/10/11/114005){:target="_blank"}, and far more of these cars were driving around in Europe.

## America Sent the Largest Part of the Bill

Volkswagen's first estimate of the damage, made within days, was [€6.5 billion](https://www.bbc.com/news/business-34325005){:target="_blank"}. By the time it closed its books for 2015 it needed more than twice as much for that year alone. Its operating income, which is the profit from the business before interest and tax, and its net income:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"], "2010":"2019"] / 1e9

operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
operating_income_2015_to_2018 = income.loc["Operating Income", "2015":"2018"].sum()
```
{% endcapture %}
{% include ft-chart.html id="vw-income" src="/assets/data/article-charts.json" label="Operating income, net income and revenue of Volkswagen per year in billions of euros, 2010 to 2019" code=code_income mcp="What were the revenue, operating income and net income of Volkswagen (VOW3.DE) in euros in each year from 2010 to 2019, and what was the sum of its operating income from 2015 to 2018?" %}

**The diesel charges came to about €29 billion over four years, close to everything Volkswagen reported as operating profit in those same years.**

They turned 2015 into [the largest loss in the company's history](https://fortune.com/2016/04/22/volkswagen-diesel-dividend/){:target="_blank"}. Without them it would have been a year much like the one before.

More than half of that money went to the United States, which had fewer than one in twenty of the cars. In the summer of 2016 Volkswagen agreed to spend [up to $14.7 billion](https://19january2017snapshot.epa.gov/enforcement/reference-news-release-volkswagen-spend-147-billion-settle-allegations-cheating_.html){:target="_blank"} there, to buy the cars back or repair them, compensate their owners and pay for cleaner transport. Half a year later it [agreed to plead guilty](https://www.epa.gov/archive/epa/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties.html){:target="_blank"} to criminal charges, which also covered lying to the investigators, and paid billions more in penalties. A European owner was mostly offered [a technical fix](https://annualreport2018.volkswagenag.com/group-management-report/diesel-issue.html){:target="_blank"}, and Volkswagen kept to the position that its software had only been illegal under American law.

## Customers Kept Buying the Cars

The fear behind the fall of the shares was that people would walk away from the brand. In 2015 Volkswagen did sell slightly fewer cars than the year before, but in 2016 it sold [more than it ever had](https://annualreport2016.volkswagenag.com/group-management-report/business-development/deliveries.html){:target="_blank"}. Its American sales suffered, but North America took fewer than one in ten of its cars. China was by far its largest market, and there demand grew quickly.

With money still coming in from sales, the company could carry the bill itself. Its shareholders noticed all the same, because Volkswagen cut the dividend to keep the cash. What it paid out per preference share, the type of share that most investors hold:

{% capture code_dividend %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2019-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

dividends = toolkit.get_historical_data()["Dividends"]["VOW3.DE"]
dividends.index = dividends.index.to_timestamp()

per_year = dividends[dividends > 0].groupby(dividends[dividends > 0].index.year).sum()
```
{% endcapture %}
{% include ft-chart.html id="vw-dividend" src="/assets/data/article-charts.json" label="Dividend per Volkswagen preference share in euros, by the year in which it was paid, 2010 to 2019" code=code_dividend mcp="What dividends per share did Volkswagen preference shares (VOW3.DE) pay in each year from 2010 to 2019?" %}

**The payment went from almost five euros to 17 cents.**

Three years later it was back at the old amount. A board that expects another bill of the same size would probably not do that, so I take it that Volkswagen thought the worst was over. Trust took longer. In its report for 2018 the company still wrote that customers in Western Europe [had not fully regained their confidence](https://annualreport2018.volkswagenag.com/group-management-report/business-development/deliveries.html){:target="_blank"}.

## Investors Returned Before the Bill Was Settled

Volkswagen, BMW and the DAX again, now from 2014 to 2019, with the years up to 2025 in the second tab:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["VOW3.DE", "BMW.DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2025-12-31", benchmark_ticker="^GDAXI", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.to_timestamp()

# all set to 100 on 18 September 2015, then the last close of each week
rebased = prices / prices.loc["2015-09-18"] * 100
weekly = rebased.loc[:"2019-12-31"].resample("W-FRI").last()
weekly_to_2025 = rebased.resample("W-FRI").last()

back_above_100 = rebased["VOW3.DE"].loc["2015-10-02":][rebased["VOW3.DE"].loc["2015-10-02":] >= 100].index[0]
end_of_each_year = rebased.groupby(rebased.index.year).last() - 100
last_above_100 = rebased["VOW3.DE"][rebased["VOW3.DE"] >= 100].index[-1]

income = toolkit.get_income_statement().loc["VOW3.DE"]
in_2025 = income.loc[["Revenue", "Operating Income"], "2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vw-years" src="/assets/data/article-charts.json" label="Share price of Volkswagen, BMW and the DAX, weekly closing prices with 18 September 2015 set to 100, January 2014 to December 2019 and January 2014 to December 2025" code=code_years mcp="What were the weekly closing prices of Volkswagen preference shares (VOW3.DE), BMW (BMW.DE) and the DAX (^GDAXI) from January 2014 to 30 December 2025, how far were they above or below their close of 18 September 2015 at the end of each year from 2015 to 2025, on which day did Volkswagen last close at or above its close of 18 September 2015, and what were the revenue and operating income of Volkswagen in 2025?" %}

**Late in 2017 Volkswagen's shares were back where they had been before that Friday in September.**

I read this as investors changing their minds about one thing. In the first weeks the bill had no upper limit, and once there were amounts on paper and the cars kept selling, it became a large cost that would end. Prices alone can't prove that. The index is not a fair comparison either, because the DAX counts dividends and the two share prices don't, so I look at BMW.

By then diesel as a whole was under pressure. Early in 2018 a German court ruled that [cities could ban older diesel cars](https://www.bbc.com/news/business-43211946){:target="_blank"} from their most polluted streets, and later that year a stricter European emissions test [held up deliveries](https://annualreport2018.volkswagenag.com/group-management-report/business-development/deliveries.html){:target="_blank"}. Both companies lost ground in that year. At the end of 2019 Volkswagen was somewhat above its old level and BMW below it, so the shares of the company that had cheated did better than those of the one that had no part in the EPA's case.

It did not stay that way. Volkswagen's shares were last at their old level early in 2022, and in December 2025 they were more than a third below it, while BMW was somewhat above. Volkswagen's operating profit for 2025 was less than half that of the year before, which it puts down to [American import tariffs, a change of plans at Porsche, exchange rates and prices](https://www.volkswagen-group.com/en/press-releases/volkswagen-group-strengthens-financial-resilience-in-2025-strong-fourth-quarter-in-a-challenging-environment-20202){:target="_blank"}. The diesel scandal is not on that list.

## Then and Now: Mitsubishi Motors Needed a Rescuer

Seven months after Volkswagen's confession, the president of Mitsubishi Motors [bowed in apology](https://fortune.com/2016/04/20/mitsubishi-fuel-economy-tests/){:target="_blank"} at a news conference in Tokyo. His company had made its small cars look more economical than they were. Most of them were built for Nissan, which had [found the difference itself](https://www.insurancejournal.com/news/international/2016/04/27/406621.htm){:target="_blank"} while it worked on the next model. Managers had raised the fuel economy targets for these cars, and within a week it turned out that the improper testing went back 25 years. Mitsubishi Motors' shares against the Japanese stock index, and its profit per financial year:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7211.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-01", end_date="2017-03-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 19 April 2016, the last close before the admission of 20 April
rebased = prices.loc["2016-04-01":] / prices.loc["2016-04-19"] * 100
lowest = rebased["7211.T"].agg(["min", "idxmin"])
end_of_march_2017 = rebased.loc["2017-03-31"]

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income", "Net Income"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="vw-then-now" src="/assets/data/article-charts.json" label="Share price of Mitsubishi Motors and the Nikkei 225, daily closing prices with 19 April 2016 set to 100, April 2016 to March 2017, and operating income and net income of Mitsubishi Motors per financial year to March in billions of yen, 2014 to 2017" code=code_then_now mcp="What were the daily closing prices of Mitsubishi Motors (7211.T) and the Nikkei 225 (^N225) from 1 April 2016 to 31 March 2017, how far below its close of 19 April 2016 did Mitsubishi Motors close at its lowest, and what were its operating income and net income in its financial years to March 2014 to March 2017?" %}

**In one week the shares lost half their value.**

This company had far less to fall back on. It had already been through [a scandal over hidden defects](https://fortune.com/2016/04/20/mitsubishi-fuel-economy-tests/){:target="_blank"} in the early 2000s, after which other Mitsubishi companies had to bail it out, and its president said that this case [could affect its existence](https://www.insurancejournal.com/news/international/2016/04/27/406621.htm){:target="_blank"}. Three weeks after the apology Nissan, the customer that had been misled, [agreed to buy a third of the company](https://global.nissannews.com/en/releases/160512-02-e){:target="_blank"}. It paid the average price of the weeks after the news, so it got its stake for little more than half of what the shares had cost before. Nissan's chief executive, Carlos Ghosn, [was named chairman](https://fortune.com/2016/10/20/nissan-mitsubishi-takeover/){:target="_blank"} that autumn. The financial year ended in a net loss of almost three times the profit of the year before.

Both companies cheated on a test that buyers and regulators relied on. Volkswagen earned enough to pay for it over several years, while Mitsubishi Motors needed the money of a new largest shareholder. After a scandal like this at a carmaker, I would look at how many years of profit the bill adds up to and at whether people still buy the cars in the months after. Neither tells you what the shares are worth.

I wrote about another company that had to pay a bill of unknown size from a weakened position in [how the 737 MAX grounding left Boeing five years without a profit](/articles/boeing-737-max-grounding).

### Data and method

**Source:** the daily closing prices of Volkswagen's preference shares, BMW and the DAX on Xetra and of Mitsubishi Motors and the Nikkei 225 in Tokyo, Volkswagen's dividends per share, and the annual statements of Volkswagen for 2010 to 2019 and of Mitsubishi Motors for its financial years to March 2014 to March 2017, all from FinancialModelingPrep. For where things stood in December 2025, the prices of Volkswagen, BMW and the DAX run to 30 December 2025, with Volkswagen's revenue and operating income of 2025 from the same source. The notice of violation is from the [EPA's release of 18 September 2015](https://www.epa.gov/archive/epa/newsreleases/epa-california-notify-volkswagen-clean-air-act-violations-carmaker-allegedly-used.html){:target="_blank"}. Volkswagen's own figures come from its annual reports: the [key events](https://annualreport2016.volkswagenag.com/notes/basis-of-presentation/key-events.html){:target="_blank"} (the 11 million vehicles), the [results of operations for 2016](https://annualreport2016.volkswagenag.com/group-management-report/results-of-operations.html){:target="_blank"} (the diesel charges of 2015 and 2016 and the operating result before special items), the diesel charges of [2017](https://annualreport2017.volkswagenag.com/group-management-report/diesel-issue/operating-result.html){:target="_blank"} and [2018](https://annualreport2018.volkswagenag.com/group-management-report/diesel-issue.html){:target="_blank"}, and the [deliveries of 2016](https://annualreport2016.volkswagenag.com/group-management-report/business-development/deliveries.html){:target="_blank"}. The change of chief executive is from [Porsche's release of 25 September 2015](https://newsroom.porsche.com/en/company/matthias-mueller-porsche-volkswagen-ceo-11435.html){:target="_blank"}. The US settlements are from the EPA releases of [28 June 2016](https://19january2017snapshot.epa.gov/enforcement/reference-news-release-volkswagen-spend-147-billion-settle-allegations-cheating_.html){:target="_blank"} and [11 January 2017](https://www.epa.gov/archive/epa/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties.html){:target="_blank"}. Mitsubishi Motors' admission is from [Fortune's report of 20 April 2016](https://fortune.com/2016/04/20/mitsubishi-fuel-economy-tests/){:target="_blank"}, the terms of Nissan's purchase from [Nissan's release of 12 May 2016](https://global.nissannews.com/en/releases/160512-02-e){:target="_blank"} and its completion from [Fortune's report of 20 October 2016](https://fortune.com/2016/10/20/nissan-mitsubishi-takeover/){:target="_blank"}.

**How the series is built:** the share prices are in euros and yen, adjusted for splits and without dividends. The DAX is a total return index, which adds the dividends of its members back in; the Nikkei 225 is a price index. Volkswagen reports per calendar year and Mitsubishi Motors per financial year to 31 March.

**What I did to it:** each set of lines is set to 100 on the last close before the event, which is 18 September 2015 for Volkswagen and BMW and 19 April 2016 for Mitsubishi Motors. The ratio to the index is the rebased Volkswagen line divided by the rebased DAX, times 100. The €29.0 billion is the sum of Volkswagen's diesel special items in its operating result for 2015 to 2018, and the operating margin is operating income divided by revenue. Dividends are grouped by the year in which they were paid.

**Limits:** Volkswagen's preference shares are one of its two listed share classes, and the ordinary shares are mostly held by Porsche SE, Lower Saxony and Qatar, so they trade less. The diesel charges are Volkswagen's own figures and not a line in the statements. The reasons I give for the moves of the share prices are readings that these numbers can't test.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Gregory J. Thompson, Daniel K. Carder, Marc C. Besch, Arvind Thiruvengadam and Hemanth K. Kappanna, "[In-Use Emissions Testing of Light-Duty Diesel Vehicles in the United States](https://theicct.org/wp-content/uploads/2021/06/WVU_LDDV_in-use_ICCT_Report_Final_may2014.pdf){:target="_blank"}" (West Virginia University for the International Council on Clean Transportation, 2014), the road tests that first found the gap. Steven R. H. Barrett, Raymond L. Speth, Sebastian D. Eastham and others, "[Impact of the Volkswagen emissions control defeat device on US public health](https://iopscience.iop.org/article/10.1088/1748-9326/10/11/114005){:target="_blank"}" (Environmental Research Letters, 2015). US Environmental Protection Agency, "[Volkswagen Agrees to Plead Guilty, Pay $4.3 Billion in Criminal and Civil Penalties](https://www.epa.gov/archive/epa/newsreleases/volkswagen-agrees-plead-guilty-pay-43-billion-criminal-and-civil-penalties.html){:target="_blank"}" (11 January 2017).

{% include ft-charts-script.html %}
