---
title: "How Women Joined the US Labour Force: A Third to Six in Ten"
seo_title: "Women's Labor Force Participation in the US: A History"
date: 2038-01-12 15:00:00 +0100
last_modified_at: 2038-01-12
permalink: /articles/women-labor-force-participation
excerpt: "In 1948 a third of American women worked or looked for work. By 2000 it was six in ten, and without that rise the US labour force would have been about a fifth smaller."
description: "The history of women's labor force participation in the US from 1948 to 2000: marriage bars, the pill, the 1970s, what it added to the labour force and why it stalled."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For most of the twentieth century an American woman who married was expected to leave her job, and many employers made sure she did. Within two generations that expectation was gone."
cover:
  image: /assets/images/articles/women-labor-force-participation/cover.jpg
  alt: "Six women at IBM keypunch machines in a plain office with fluorescent lights and a fire extinguisher on the wall, one of them typing in the foreground."
  credit: "IBM keypunch machines in use, by born1945 on Flickr, CC BY-SA 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:IBM_Keypunch_Machines_in_use.jpg"
  position: "50% 45%"
  creator: "born1945"
  license: "https://creativecommons.org/licenses/by-sa/2.0/"
---

In the 1930s an American schoolteacher who got married could expect to lose her job. Most local school boards would not hire a married woman, and many dismissed a teacher on the day she married. Insurance companies, banks and other large offices had the same rule for their clerks. At its height this "marriage bar" covered three quarters of the school boards and more than half of all office workers.[^bars] Work, for a woman, was something you did before marriage, and perhaps again once the children had left home.

How far did that change after the Second World War, and what did it add to the economy? In 1948 about a third of American women worked or looked for work. By 2000 it was six in ten, and without that rise the US labour force would have been about a fifth smaller. It matters because an economy grows in two ways, with more hours worked and with more output from each hour, and for half a century women supplied a large part of the first. I use the Bureau of Labor Statistics' monthly labour force survey, 1948 to 2025, and Statistics Canada's for the comparison at the end.

## The Gap With Men Closed From Both Sides

The labour force participation rate is the share of people aged 16 and over who have a job or are looking for one. For women it rose in all but a handful of years after the war. The marriage bars fell away in the 1950s, when employers ran short of young single women to hire (the generation born in the low-birth years of the 1930s was small) and started taking on married women instead. Many of those were older women going back to work once their children were at school. In 1964 the Civil Rights Act made it illegal to refuse a job to someone because she was a woman. Over the same half century men's share fell, slowly and steadily:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

# the share of women and men aged 16 and over that works or looks for work, monthly, as yearly averages
women = economics.get_labour_force_participation(countries="United States", gender="women", period="monthly")
men = economics.get_labour_force_participation(countries="United States", gender="men", period="monthly")

women = women.groupby(women.index.year).mean()["United States"]
men = men.groupby(men.index.year).mean()["United States"]
```
{% endcapture %}
{% include ft-chart.html id="wlf-rates" src="/assets/data/article-charts.json" label="Labour force participation of US women and men aged 16 and over, 1948 to 2000 and 1948 to 2025" code=code_rates mcp="What was the labour force participation rate of women and of men aged 16 and over in the United States in each year from 1948 to 2025, from the BLS Current Population Survey?" %}

**Women's participation nearly doubled, from a third in 1948 to six in ten in 2000.**

Men stayed in school longer and retired earlier, so their share drifted down, while women's went up much faster. In 1948 the difference between the two was more than 50 percentage points. By 2000 it was about 15, and almost every other worker in the country was a woman.

The climb stopped in 2000, and by 2025 it had not come back. Part of the later fall is simply age: the women of the baby boom, born between 1946 and 1964, started to retire, and a retired woman counts as out of the labour force. In December 2025, 57% of American women aged 16 and over were in the labour force. Among women aged 25 to 54, who are past most schooling and not yet close to retirement, it was 78%, close to its record of the summer of 2024.

## The 1970s Were When Mothers Stayed at Work

Women aged 25 to 54 show the change best, because these are the years of marriage and young children. For them, one decade stands out:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2000-12-31")

# women aged 25 to 54, yearly averages of the monthly rate
prime = economics.get_labour_force_participation(countries="United States", gender="women", age="25-54", period="monthly")
prime = prime.groupby(prime.index.year).mean()["United States"]

# percentage points added from the first year of each decade to the first of the next
decades = {f"{start}s": (prime.loc[start + 10] - prime.loc[start]) * 100 for start in range(1950, 2000, 10)}
```
{% endcapture %}
{% include ft-chart.html id="wlf-decades" src="/assets/data/article-charts.json" label="Rise in the labour force participation of US women aged 25 to 54 by decade, 1950 to 2000" code=code_decades mcp="How much did the labour force participation rate of women aged 25 to 54 in the United States rise in each decade from 1950 to 2000, in percentage points?" %}

**The 1970s added 14 percentage points among women aged 25 to 54, more than any other decade.**

Claudia Goldin, who won the Nobel prize in economics for this work, called what happened in those years a "quiet revolution".[^quiet] Until the 1960s most women took a job as a stopgap, something to do until marriage or after the children had grown up. From the 1970s young women started to expect a career, and planned for one. They stayed in school longer, went into law, medicine and business, and married later.

The pill had a lot to do with it. It was approved in 1960, and from the late 1960s, as states lowered the age of majority, young unmarried women could get it too. Goldin and Lawrence Katz showed that this let women put off marriage and children long enough to finish a professional degree, which made the long study worth it.[^pill] The law moved the same way, and from 1978 an employer could no longer dismiss a woman because she was pregnant. In the 1990s the rise slowed to about 3 points. By then three in four women of these ages were working or looking for work.

## More Workers When Each Hour Added Less

To see what the rise added, hold women's participation at its 1948 rate and keep everything else as it was, the number of women, the number of men and men's own participation. The difference grew with every decade:

{% capture code_labour_force %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2000-12-31")

# the labour force and the population aged 16 and over, in thousands, as yearly averages
labour_force = economics.get_labour_force_participation(countries="United States", measure="labour_force", period="monthly")
labour_men = economics.get_labour_force_participation(countries="United States", gender="men", measure="labour_force", period="monthly")
population_women = economics.get_labour_force_participation(countries="United States", gender="women", measure="population", period="monthly")
women = economics.get_labour_force_participation(countries="United States", gender="women", period="monthly")

labour_force, labour_men, population_women, women = (
    series.groupby(series.index.year).mean()["United States"] for series in (labour_force, labour_men, population_women, women)
)

# the labour force with women's participation held at its 1948 rate, in millions
at_1948_rate = (population_women * women.loc[1948] + labour_men) / 1000
labour_force = labour_force / 1000
```
{% endcapture %}
{% include ft-chart.html id="wlf-labour-force" src="/assets/data/article-charts.json" label="The US labour force, 1948 to 2000, and the same with women's participation held at its 1948 rate" code=code_labour_force mcp="What was the US civilian labour force from 1948 to 2000, and how large would it have been in each year if women aged 16 and over had kept their participation rate of 1948?" %}

**By 2000 about 30 million more women were in the labour force than at the rate of 1948.**

Without them, the labour force of 2000 would have been about a fifth smaller. Over the whole half century it grew about half a percentage point a year faster than it would have at the old rate, and the most in the 1970s, when the baby boomers came of age as well. That was also the decade in which [productivity growth halved](/articles/productivity-slowdown-1973). More workers kept the economy growing at a time when each hour added less than before.

A head count is not the same as output, though. Many women worked part time, and much of their new paid work replaced work at home that was never counted in GDP, such as cooking, cleaning and looking after children. The larger gain may have been in where people worked. Chang-Tai Hsieh and his co-authors estimate that between a fifth and two fifths of the growth in output per person from 1960 to 2010 came from women and black Americans moving into jobs they had been kept out of, such as doctor, lawyer and manager.[^talent] My reading is that the extra workers mattered most in the 1970s and the better use of their talent more after that, but the data here only counts the people.

## Then and Now: Canada Kept Going After 1997

In the 1990s the United States had one of the highest participation rates for women among rich countries. Canada was a close match: the same kind of economy, the same sort of survey, and for women aged 25 to 54 almost the same rate in 1997. After that the two went their own ways:

{% capture code_canada %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1976-01-01", end_date="2025-12-31")

# women aged 25 to 54 in the United States and Canada, yearly averages of the monthly rate
prime = economics.get_labour_force_participation(countries=["United States", "Canada"], gender="women", age="25-54", period="monthly")
prime = prime.groupby(prime.index.year).mean()
```
{% endcapture %}
{% include ft-chart.html id="wlf-canada" src="/assets/data/article-charts.json" label="Labour force participation of women aged 25 to 54 in the United States and Canada, 1976 to 2025" code=code_canada mcp="What was the labour force participation rate of women aged 25 to 54 in the United States and in Canada in each year from 1976 to 2025?" %}

**In 2025 about 85% of Canadian women aged 25 to 54 were in the labour force, against 78% in the United States.**

The usual explanation is policy. In 1997 Quebec began offering childcare for $5 a day, and mothers of young children in the province went to work in much larger numbers.[^quebec] Canada also lengthened its paid parental leave to a year in 2000, while American law, from 1993, only required employers to give unpaid leave. Francine Blau and Lawrence Kahn compared the United States with 21 other rich countries between 1990 and 2010 and found that the spread of such family policies elsewhere explains about 29% of why American women fell behind.[^blau] The same policies also pushed more women into part-time work and into lower positions, so it is not a free gain.

That leaves most of the gap unexplained. It does show that American women did not stop at some natural limit around 2000, because women in a very similar economy next door went on to work more. For anyone who projects labour supply, in a pension model, a budget or an estimate of potential growth, the series to watch is the participation of women aged 25 to 54, not the rate for everyone over 16, which the ageing of the population pulls down on its own. In the United States that rate stood still for two decades, then reached a record in 2024.

[^bars]: [Claudia Goldin, "Marriage Bars: Discrimination Against Married Women Workers, 1920's to 1950's" (NBER Working Paper 2747, 1988)](https://www.nber.org/papers/w2747){:target="_blank"}
[^quiet]: [Claudia Goldin, "The Quiet Revolution That Transformed Women's Employment, Education, and Family" (American Economic Review, 96(2), 2006)](https://www.aeaweb.org/articles?id=10.1257/000282806777212350){:target="_blank"}
[^pill]: [Claudia Goldin and Lawrence F. Katz, "The Power of the Pill: Oral Contraceptives and Women's Career and Marriage Decisions" (Journal of Political Economy, 110(4), 2002)](https://www.journals.uchicago.edu/doi/10.1086/340778){:target="_blank"}
[^talent]: [Chang-Tai Hsieh, Erik Hurst, Charles I. Jones and Peter J. Klenow, "The Allocation of Talent and U.S. Economic Growth" (Econometrica, 87(5), 2019)](https://doi.org/10.3982/ECTA11427){:target="_blank"}
[^quebec]: [Michael Baker, Jonathan Gruber and Kevin Milligan, "Universal Child Care, Maternal Labor Supply, and Family Well-Being" (Journal of Political Economy, 116(4), 2008)](https://www.journals.uchicago.edu/doi/10.1086/591908){:target="_blank"}
[^blau]: [Francine D. Blau and Lawrence M. Kahn, "Female Labor Supply: Why Is the United States Falling Behind?" (American Economic Review, 103(3), 2013)](https://www.aeaweb.org/articles?id=10.1257/aer.103.3.251){:target="_blank"}

### Data and method

**Source:** the Bureau of Labor Statistics' Current Population Survey, monthly from January 1948 to December 2025: the labour force participation rate of women and of men aged 16 and over (series LNS11300002 and LNS11300001), of women aged 25 to 54 (LNS11300062), the civilian labour force (CLF16OV and LNS11000001 for men) and the civilian population of women aged 16 and over (LNU00000002). For Canada, Statistics Canada's Labour Force Survey as the OECD publishes it in its Infra-annual Labour Statistics (LRAC25FECAM156S), monthly from 1976.

**How the series is built:** the survey asks about 60,000 households each month whether their members worked or looked for work. The labour force is everyone with a job or who looked for one in the past four weeks, and the population leaves out the armed forces and people in prisons and care homes. The rates are seasonally adjusted. The October 2025 survey was not held during the shutdown of the federal government, so 2025 is an average of eleven months.

**What I did to it:** I took yearly averages of the monthly figures. The gains per decade run from one decade's first year to the next. For the labour force at the 1948 rate I multiplied the number of women aged 16 and over in each year by their participation rate of 1948, 32.7%, and added men's actual labour force. The population series is not seasonally adjusted, which doesn't matter for yearly averages.

**Limits:** the survey was redesigned in 1967 and 1994 and its population estimates are adjusted after each census, which moves the levels a little but not the trend. The counterfactual counts people, not hours or output, and it keeps men's participation as it was, although some of men's fall may itself be linked to women's rise.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Claudia Goldin, *[Understanding the Gender Gap: An Economic History of American Women](https://www.nber.org/books-and-chapters/understanding-gender-gap-economic-history-american-women){:target="_blank"}* (Oxford University Press, 1990), the history behind the marriage bars, and the [scientific background to her Nobel prize of 2023](https://www.nobelprize.org/prizes/economic-sciences/2023/advanced-information/){:target="_blank"} from the Royal Swedish Academy of Sciences, which summarises two centuries of the data.

{% include ft-charts-script.html %}
