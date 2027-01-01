---
title: "The 1973 Productivity Slowdown: When US Growth Halved"
seo_title: "The 1973 Productivity Slowdown: Why US Growth Halved"
date: 2037-12-29 15:00:00 +0100
last_modified_at: 2037-12-29
permalink: /articles/productivity-slowdown-1973
excerpt: "From 1948 to 1973 what an American worker produced in an hour doubled. After 1973 its growth fell from 2.8% a year to 1.4%, and economists spent two decades looking for the reason."
description: "Why US productivity growth halved after 1973: output per hour from 1948 to 1995, the oil shocks, total factor productivity and the explanations economists gave."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For a quarter of a century after the Second World War, American workers got more productive every year at a pace nobody questioned. Then, around the first oil shock, that pace broke, and it didn't come back."
cover:
  image: /assets/images/articles/productivity-slowdown-1973/cover.jpg
  alt: "Blast furnaces, pipes and sheds of a steel mill on the Calumet River in Chicago in May 1973, with smoke hanging over the works, glowing fires near the water and the river in the foreground."
  credit: "Steel mill on the Calumet River, Chicago, May 1973, by Paul Sequeira for the Environmental Protection Agency's DOCUMERICA project, public domain (National Archives via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:STEEL_MILL_ON_THE_CALUMET_RIVER_-_NARA_-_547060.jpg"
  position: "50% 45%"
  creator: "Paul Sequeira"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In October 1973, during the war between Israel and its Arab neighbours, the Arab oil producers stopped shipping oil to the United States. By the time the embargo was lifted in March 1974, the price of oil had quadrupled.[^embargo] Americans queued for petrol, and the economy went into a recession that lasted until the spring of 1975. What few people noticed at the time was that something else had broken as well: the steady rise in what an American worker produced in an hour.

How much did US productivity growth slow after 1973, and why? It roughly halved, for more than twenty years, and economists never agreed on the reason. Output per hour had doubled between 1948 and 1973, and after that it took until 2010 to double again. It matters because output per hour is what pay and living standards grow from in the long run, though [not everyone's pay kept up with it](/articles/productivity-pay-gap). I use the Bureau of Labor Statistics' figures for the nonfarm business sector, 1948 to 2025, and the World Bank's oil prices.

## Output per Hour Grew Half as Fast After 1973

Output per hour is the value of what the business sector makes, after inflation, divided by the hours everyone in it worked. In the years after the war it rose almost every year. Factories that had made tanks and bombers went back to making cars and fridges, farm workers moved to the cities, and companies used technology that had been waiting since the 1930s. After 1973 the line falls away from its old trend:

{% capture code_level %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="1995-12-31")

# output per hour, nonfarm business sector, yearly averages with 1948 = 100
productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
productivity = productivity.groupby(productivity.index.year).mean()["United States"]
productivity = productivity / productivity.loc[1948] * 100

# the trend of 1948 to 1973, carried forward to 1995
fit = np.polyfit(np.arange(1948, 1974), np.log(productivity.loc[1948:1973]), 1)
trend = np.exp(np.polyval(fit, np.arange(1948, 1996)))

growth_before = (productivity.loc[1973] / productivity.loc[1948]) ** (1 / 25) - 1
growth_after = (productivity.loc[1995] / productivity.loc[1973]) ** (1 / 22) - 1
```
{% endcapture %}
{% include ft-chart.html id="psd-level" src="/assets/data/article-charts.json" label="US output per hour in the nonfarm business sector, 1948 to 1995, with the trend of 1948 to 1973" code=code_level mcp="What was US labour productivity (output per hour) in the nonfarm business sector in each year from 1948 to 1995, with 1948 at 100, and how fast did it grow from 1948 to 1973 and from 1973 to 1995?" %}

**Growth of output per hour fell from 2.8% a year before 1973 to 1.4% after it.**

The gap to the old line grows a little every year, which is why it took a while before anyone saw it. A bad year or two was easy to blame on the recession of 1974 and 1975. But the gap kept growing, and by 1995 output per hour was almost a quarter below where the old trend would have put it. That was income that workers, companies and the government had been counting on, in pay rises, profits and taxes.

## It Was More Than One Bad Decade

One way to check that it was more than a bad stretch around the oil shock is to look decade by decade. The 1960s, the years of the long boom under Kennedy and Johnson, were the fastest. The 1970s and 1980s came in well below both post-war decades:

{% capture code_decades %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2000-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
productivity = productivity.groupby(productivity.index.year).mean()["United States"]

# average yearly growth from the first year of each decade to the first of the next
decades = {f"{start}s": (productivity.loc[start + 10] / productivity.loc[start]) ** (1 / 10) - 1 for start in range(1950, 2000, 10)}
```
{% endcapture %}
{% include ft-chart.html id="psd-decades" src="/assets/data/article-charts.json" label="Average yearly growth of US output per hour by decade, 1950 to 2000" code=code_decades mcp="What was the average yearly growth of US labour productivity (output per hour) in the nonfarm business sector in each decade from 1950 to 2000?" %}

**The 1980s were the slowest decade, with output per hour growing about 1.6% a year.**

The 1970s look a little better than the 1980s because they include three years of the old pace before 1973. The 1990s caught up with the 1950s only thanks to their last five years, when computers and the internet lifted growth, which is where this story ends.

Economists saw the problem early. In 1979 Edward Denison of the Brookings Institution published a book that went through the sources of growth one by one to find where the 1970s had gone wrong.[^denison] When Stanley Fischer opened a symposium on the subject in 1988, he called the slowdown "the most significant macroeconomic development of the last two decades".[^fischer] Most economists agreed with him on that, but not on the cause.

## Oil Was the First Suspect

The timing pointed at oil. An economy built on cheap energy suddenly had to pay far more for it, and then again after the Iranian revolution of 1979. Factories that had been designed around cheap fuel became expensive to run, and companies spent their money on saving energy instead of producing more. Dale Jorgenson found that higher energy prices were important in explaining the slowdown, and Zvi Griliches called the oil price rises of the 1970s "the most likely direct causes".[^jorgenson][^griliches] The price, after inflation, went up like this:

{% capture code_oil %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

# the World Bank's average crude oil price, in dollars of the day and after US consumer prices
nominal = economics.get_commodity_prices(commodity="Crude oil average")["Crude oil average"]
real = economics.get_commodity_prices(commodity="Crude oil average", deflate_with="United States")["Crude oil average"]

# yearly averages, in dollars of 2025
nominal = nominal.groupby(nominal.index.year).mean()
real = real.groupby(real.index.year).mean()
real = (real / real.loc[2025] * nominal.loc[2025]).loc[1960:1995]
```
{% endcapture %}
{% include ft-chart.html id="psd-oil" src="/assets/data/article-charts.json" label="The real price of crude oil, 1960 to 1995, in US dollars of 2025" code=code_oil mcp="What was the yearly average price of crude oil (the World Bank average of Brent, Dubai and WTI) from 1960 to 1995, deflated with US consumer prices?" %}

**By 1986 oil cost about 70% less than in 1980, after inflation, and productivity growth did not pick up.**

That is the problem with oil as the whole answer. When Saudi Arabia raised its output in 1986 and the price collapsed, the extra cost of energy went away again. If oil had held productivity back, its growth should have come back in the years after. It didn't: from 1986 to 1995 output per hour grew 1.4% a year, just as slowly as in the years of expensive oil. In the same symposium Mancur Olson argued that the usual attempts to trace the slowdown to higher energy prices "cannot be right", although he did think the oil shocks had hurt productivity indirectly, through the recessions they caused.[^olson] My reading is that the oil shocks set off the slowdown but can't explain why it lasted.

## The Missing Part Was the One Nobody Could Measure

Economists then split growth into its parts. Output per hour can rise because each worker has more machines and buildings to work with, because the workforce is better educated, or because the same people and machines are used better, with new technology and better ways of working. That last part is called total factor productivity: the growth that is left after the measured inputs are counted. It is the part economists understand least. Comparing the years before and after 1973:

{% capture code_split %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="1995-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
productivity = productivity.groupby(productivity.index.year).mean()["United States"]
tfp = economics.get_total_factor_productivity(countries="United States")["United States"]
tfp.index = tfp.index.year

# average yearly growth in logarithms, so the parts add up
split = {}
for start, end in [(1948, 1973), (1973, 1995)]:
    output_per_hour = np.log(productivity.loc[end] / productivity.loc[start]) / (end - start)
    total_factor = np.log(tfp.loc[end] / tfp.loc[start]) / (end - start)
    split[f"{start} to {end}"] = {"Total factor productivity": total_factor, "Capital and skills": output_per_hour - total_factor}
```
{% endcapture %}
{% include ft-chart.html id="psd-split" src="/assets/data/article-charts.json" label="US output per hour split into total factor productivity and more capital and skills per hour, 1948 to 1973 and 1973 to 1995" code=code_split mcp="What was the average yearly growth of US nonfarm business output per hour and of total factor productivity in the private nonfarm business sector from 1948 to 1973 and from 1973 to 1995?" %}

**Total factor productivity growth fell from about 1.9% a year to 0.3%, more than the whole slowdown.**

So companies did not stop investing. Machines, buildings and a better educated workforce added at least as much to each hour after 1973 as before. What disappeared was the part that came from doing things better, and that left economists with a list of candidates, none big enough on its own.

The first was the workforce itself. In the 1970s the baby boomers left school and many more women took paid work, so for a while a larger share of workers was young and new to the job. That lowers output per hour until they have learned the work, but it should have faded by the 1980s, and the slowdown did not.

The second was regulation. The Environmental Protection Agency was set up in 1970 and the Occupational Safety and Health Administration a year later, and companies spent large sums on cleaner and safer plants. Cleaner air and fewer accidents are real gains, but they are not counted as output, so the spending shows up as lower productivity.

The third was measurement. More and more of the economy was services, from health care to banking, where output is hard to measure at all, and some economists thought part of the slowdown was simply missed output. Griliches looked at the slower growth of research and development in the late 1960s as a cause as well and concluded that it could not explain the slowdown, "at least not yet".

The last was that the great ideas had been used up for a while. Robert Gordon later argued this at length: electricity, the combustion engine, chemicals and the telephone had been spreading through the economy for half a century, and by the 1970s most of what they could do had been done. The data shows when growth slowed and which part went missing. It cannot say why, and the debate never ended with one answer.

## Then and Now: A Second Slowdown After 2004

For a while it looked as if the computer had solved the puzzle. From 1995 to 2004, with cheaper chips, the internet and companies rebuilding how they worked around them, output per hour grew about 3% a year, a little faster than before 1973. Then, a few years before the financial crisis of 2008, growth fell back to about the pace of the years after 1973. The two slowdowns side by side:

{% capture code_then_now %}
```python
# pip install financetoolkit
import numpy as np
from financetoolkit import Economics

economics = Economics(start_date="1948-01-01", end_date="2025-12-31")

productivity = economics.get_labour_productivity(countries="United States", measure="nonfarm_business")
productivity = productivity.groupby(productivity.index.year).mean()["United States"]

# 21 years from 1973 and from 2004, with the start at 100, against the pace of 1948 to 1973
after_1973 = productivity.loc[1973:1994] / productivity.loc[1973] * 100
after_2004 = productivity.loc[2004:2025] / productivity.loc[2004] * 100
old_pace = [(productivity.loc[1973] / productivity.loc[1948]) ** (year / 25) * 100 for year in range(22)]

# and where it stands: 1948 = 100 with the trend of 1948 to 1973, to 2025
index = productivity / productivity.loc[1948] * 100
fit = np.polyfit(np.arange(1948, 1974), np.log(index.loc[1948:1973]), 1)
trend = np.exp(np.polyval(fit, np.arange(1948, 2026)))
growth_2025 = productivity.loc[2025] / productivity.loc[2024] - 1
```
{% endcapture %}
{% include ft-chart.html id="psd-then-now" src="/assets/data/article-charts.json" label="US output per hour after 1973 and after 2004, and from 1948 to 2025" code=code_then_now mcp="What was US labour productivity (output per hour) in the nonfarm business sector in each year from 1948 to 2025, and how much did it rise in the 21 years after 1973 and after 2004?" %}

**In the 21 years after 2004 output per hour rose about 43%, closer to the 35% after 1973 than to the 78% of the old pace.**

The second slowdown followed the pattern of the first: the fast years ended before anyone agreed they had ended, and most of the fall was again in total factor productivity. Growth picked up after the pandemic, and in 2025 output per hour rose 2.4%, but it was about a third below the line of 1948 to 1973.

For anyone who has to assume long-run growth, in a pension, a government budget or the terminal value of a valuation, the number I would watch is output per hour over ten years or more, next to total factor productivity. A few fast years, like the late 1990s or the years after 2020, have twice looked like the return of the old pace. The years after 1973 are a reminder that the pace can drop by half and stay there for decades, without a clear reason economists agree on.

[^embargo]: [Office of the Historian, US Department of State, "Oil Embargo, 1973–1974"](https://history.state.gov/milestones/1969-1976/oil-embargo){:target="_blank"}
[^fischer]: [Stanley Fischer, "Symposium on the Slowdown in Productivity Growth" (Journal of Economic Perspectives, 2(4), 1988)](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.3){:target="_blank"}
[^denison]: [Edward F. Denison, *Accounting for Slower Economic Growth: The United States in the 1970's* (Brookings Institution, 1979)](https://www.brookings.edu/books/accounting-for-slower-economic-growth/){:target="_blank"}
[^jorgenson]: [Dale W. Jorgenson, "Productivity and Postwar U.S. Economic Growth" (Journal of Economic Perspectives, 2(4), 1988)](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.23){:target="_blank"}
[^griliches]: [Zvi Griliches, "Productivity Puzzles and R&D: Another Nonexplanation" (Journal of Economic Perspectives, 2(4), 1988)](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.9){:target="_blank"}
[^olson]: [Mancur Olson, "The Productivity Slowdown, the Oil Shocks, and the Real Cycle" (Journal of Economic Perspectives, 2(4), 1988)](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.43){:target="_blank"}

### Data and method

**Source:** output per hour of all persons in the nonfarm business sector (series OPHNFB, quarterly from 1947) and total factor productivity of the private nonfarm business sector (series MFPNFBS, yearly from 1948), both from the Bureau of Labor Statistics' Productivity and Costs and Total Factor Productivity programmes, 1948 to 2025, and the World Bank's Commodity Price Data (the Pink Sheet), monthly from 1960, deflated with the US consumer price index.

**How the series is built:** output per hour is the real value added of the nonfarm business sector, about three quarters of US GDP, divided by the hours worked in it by employees, the self-employed and unpaid family workers. Total factor productivity is real output divided by a weighted combination of hours, capital services and the education and experience of the workforce. The oil price is the average of Brent, Dubai and West Texas Intermediate.

**What I did to it:** I took yearly averages of the quarterly output per hour and set 1948 to 100. The trend is a straight line through its logarithm from 1948 to 1973, carried forward. Growth over a period is compounded. For the split into parts it is the average change in logarithms, so total factor productivity and the rest add up to output per hour. The oil price is expressed in dollars of 2025.

**Limits:** output per hour covers the nonfarm business sector and total factor productivity the private nonfarm business sector, which leaves out government enterprises, so the rest is slightly off, but not by enough to change the finding. Output in services and of new products is hard to measure, which some economists see as part of the slowdown itself.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** the [1988 symposium on the slowdown](https://www.aeaweb.org/articles?id=10.1257/jep.2.4.3){:target="_blank"} in the Journal of Economic Perspectives, 2(4), opened by Stanley Fischer, with the papers of Jorgenson and Griliches cited above. Robert J. Gordon, *[The Rise and Fall of American Growth](https://press.princeton.edu/books/hardcover/9780691147727/the-rise-and-fall-of-american-growth){:target="_blank"}* (Princeton University Press, 2016), on why growth was so fast in the decades before 1970.

{% include ft-charts-script.html %}
