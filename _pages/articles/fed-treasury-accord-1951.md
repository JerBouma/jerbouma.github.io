---
title: "The Fed-Treasury Accord of 1951 Ended the 2.5% Yield Cap"
seo_title: "Fed-Treasury Accord 1951: The End of the 2.5% Yield Cap"
date: 2030-12-10 15:00:00 +0100
last_modified_at: 2029-05-08
permalink: /articles/fed-treasury-accord-1951
excerpt: "For nine years the Federal Reserve held the interest rate on long government bonds down so the Treasury could borrow cheaply. In early 1951, with a new war and prices rising fast, it fought the White House to stop."
description: "The Fed-Treasury Accord of 4 March 1951 ended nine years of a 2.5% cap on US bond yields. Prices rose 59.6% under the cap, and yields rose 28 basis points after it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For nine years the Federal Reserve stood ready to buy any long government bond before its yield could rise above a fixed ceiling. In the winter of 1951 it went to war with the White House over that promise."
cover:
  image: /assets/images/articles/fed-treasury-accord-1951/cover.jpg
  alt: "Front of the United States Treasury building in Washington, a row of tall stone columns under a triangular pediment, with a bronze statue on a pedestal and an iron fence in front of it."
  credit: "U.S. Treasury Department Building, Washington, D.C., Carol M. Highsmith, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:U.S._Treasury_Department_Building,_Washington,_D.C_LCCN2011635063.jpg"
  position: "50% 45%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the winter of 1951 Washington was at war again. American troops had been fighting in Korea since the summer, prices in the shops were rising fast, and the Federal Reserve and the Treasury were arguing in public about what a government bond should pay. On 4 March the two announced in one sentence that they had "reached full accord" on debt management and monetary policy.[^statement]

Behind that sentence was a promise the Fed had kept since 1942: it would buy any long government bond before its yield, the interest a buyer earns at the market price, could rise above 2.5%. In other words, it would not let the price of those bonds fall. What did it cost to hold that price for nine years, who paid for it, and what happened when the Fed let go? I follow the story with Robert Shiller's monthly data for the United States, Moody's corporate bond yields and the daily policy rates of the Bank for International Settlements.

## A Wartime Promise That Outlived the War

The cap came with the war. In April 1942, at the request of the Treasury, the Fed committed itself to a low rate on short Treasury bills. In practice it also held the yield on long government bonds at 2.5%, so that the government could pay for the war at a known cost. After the war, in the summer of 1947, the Fed stopped holding down the rate on bills. The 2.5% on long bonds stayed, because the Treasury insisted on it. The long government yield and the yield on the best corporate bonds, rated Aaa by Moody's, from 1941 to 1955:

{% capture code_yields %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1871-01-01", end_date="1955-12-31")

shiller = economics.get_shiller_stock_market_data()
government = shiller["Long Interest Rate"].astype(float)
government.index = government.index.astype(str)

# Moody's yields come from FRED and need a free FRED API key, as the
# FRED_API_KEY environment variable or as FixedIncome(..., fred_api_key="...")
fixedincome = FixedIncome(start_date="1919-01-01", end_date="1955-12-31")

moodys = fixedincome.get_moodys_corporate_bond_yields(period="monthly")
aaa = moodys["Aaa"].astype(float)
aaa.index = aaa.index.astype(str)

yields = pd.DataFrame({"Long-term government yield": government, "Aaa corporate yield": aaa})
chart = yields.loc["1941-01":"1955-12"]

# the 107 months of the cap against the 107 months before it
under_the_cap = yields.loc["1942-04":"1951-02"].agg(["min", "max", "mean"])
before_the_cap = aaa.loc["1933-05":"1942-03"].agg(["min", "max"])
```
{% endcapture %}
{% include ft-chart.html id="fta-yields" src="/assets/data/article-charts.json" label="Long-term government bond yield and Moody's Aaa corporate bond yield in the United States, monthly, January 1941 to December 1955" code=code_yields mcp="What were Moody's Aaa and Baa corporate bond yields in the United States per month from April 1942 to February 1951, and what were the lowest and highest Aaa yield in that period?" %}

**While the cap held, even the yields on company bonds barely moved.**

The cap did not apply to corporate bonds. They are priced as a government bond plus a premium for the risk that the company fails, so a ceiling on the government yield held the rest of the market in place as well. A life insurer or a bank that wanted out of a long bond could sell it to the Fed at a known price, which made a 25-year government bond about as good as cash.

To hold that price, the Fed bought whatever was offered and paid by crediting the selling bank with reserves, the money that banks hold at the central bank and lend against. A central bank that fixes its exchange rate is in the same bind. That ended for [the Mexican peso with the loss of half its value in 80 days after its band broke in December 1994](/articles/tequila-crisis-1994). There is one difference: under a yield cap the central bank never runs out of anything, because it can create its own money without limit. What it gives up is control over how much of that money there is.

## Savers Paid for the Cheap Borrowing

Inflation is measured here as the rise in consumer prices on the same month a year earlier, and the yield after inflation is the bond yield minus that rise. Both from 1945 to 1955:

{% capture code_inflation %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1960-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Consumer Price Index", "Long Interest Rate"]].astype(float)
shiller.index = shiller.index.astype(str)

prices = shiller["Consumer Price Index"]
inflation = prices / prices.shift(12) - 1
yield_after_inflation = shiller["Long Interest Rate"] - inflation

chart = pd.DataFrame(
    {"Inflation": inflation, "Yield": shiller["Long Interest Rate"], "Yield after inflation": yield_after_inflation}
).loc["1945-01":"1955-12"]

# the 107 months of the cap, and the 118 months after it to the end of 1960
cap = slice("1942-04", "1951-02")
after = slice("1951-03", "1960-12")
price_rise_under_the_cap = prices.loc["1951-02"] / prices.loc["1942-04"] - 1
averages = pd.DataFrame(
    {
        "Under the cap": [shiller["Long Interest Rate"].loc[cap].mean(), inflation.loc[cap].mean(), yield_after_inflation.loc[cap].mean()],
        "After the Accord": [shiller["Long Interest Rate"].loc[after].mean(), inflation.loc[after].mean(), yield_after_inflation.loc[after].mean()],
    },
    index=["Yield", "Inflation", "Yield after inflation"],
)
months_below_zero = (yield_after_inflation.loc[cap] < 0).sum()

# the eight months after the start of the Korean War
rise_june_1950_to_february_1951 = prices.loc["1951-02"] / prices.loc["1950-06"] - 1
rise_in_january_1951 = prices.loc["1951-01"] / prices.loc["1950-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="fta-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United States and the long-term government bond yield minus inflation, monthly, January 1945 to December 1955" code=code_inflation mcp="Using Robert Shiller's monthly US stock market data, what were the consumer price index and the long interest rate in each month from April 1942 to February 1951, and by how much did consumer prices rise over that period?" %}

**Over the years of the cap prices rose by about three fifths, while the bonds paid two and a half percent a year.**

The worst of it came in 1946, when the wartime price controls were lifted and the prices held back during the war caught up within a year. The Fed lived with that, and inflation calmed down again by 1949. What ended its patience was Korea. Consumers who remembered the shortages of the last war rushed out to buy cars and other durable goods before they ran out, and prices jumped again within months.

A long war would also mean new government debt. If the market did not want that debt at 2.5%, the Fed would have to buy it. The Fed's chairman, Thomas McCabe, told President Truman in January 1951 that these purchases created reserves in the banks, "which were very inflationary".[^mccabe] The Treasury had about $40 billion of 2.5% bonds outstanding and a war to pay for, and it wanted the Fed to promise in public that the rate would hold for as long as the fighting in Korea lasted.

## A Quarrel in Public

Truman had his own reasons. He had bought Liberty Bonds in the First World War and seen their value fall after it, and he felt the government owed the buyers of war bonds a stable price.[^liberty] In January 1951 he had also just frozen wages and prices, and telling workers that their pay could not rise while letting the cost of borrowing rise, on home mortgages above all, was hard to defend.

At the end of January Truman received the whole Federal Open Market Committee, the Fed's policy committee, at the White House. Afterwards the administration announced that the committee had pledged to keep the price of government bonds stable, which it had not done. Marriner Eccles, a governor of the Fed and a former chairman, told reporters of the Washington Post and the New York Times that no such promise had been made, and within days the committee's own account of the meeting was in the newspapers. The Fed then told the Treasury that from the middle of February it would no longer hold the market where it was.

The deal was worked out by William McChesney Martin, an assistant secretary of the Treasury who had run the New York Stock Exchange in his early thirties, together with the Fed's staff, while the Treasury secretary was in hospital. Holders of the 2.5% bonds could swap them for a new bond that paid a little more and could not be sold on, which took sellers out of the market. The Fed would support prices during the swap up to a limit, and after that the market was on its own.

## The Market Let Go and Nothing Broke

Corporate bond yields in the months around the Accord:

{% capture code_accord %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome

# Moody's yields come from FRED and need a free FRED API key, as the
# FRED_API_KEY environment variable or as FixedIncome(..., fred_api_key="...")
fixedincome = FixedIncome(start_date="1919-01-01", end_date="1953-12-31")

moodys = fixedincome.get_moodys_corporate_bond_yields(period="monthly")
moodys = moodys[["Aaa", "Baa"]].astype(float)
moodys.index = moodys.index.astype(str)

chart = moodys.loc["1950-01":"1953-12"]

# the rise from the last month of the cap
rise_to_june_1951 = moodys.loc["1951-06"] - moodys.loc["1951-02"]
rise_to_june_1953 = moodys.loc["1953-06"] - moodys.loc["1951-02"]

# what 28 basis points do to the price of a 25-year bond with a coupon of 2.5%, bought at 100
price = sum(2.5 / 1.0278**year for year in range(1, 26)) + 100 / 1.0278**25
price_fall = price / 100 - 1

# how unusual was the rise of March 1951, and when was the Aaa yield last this high?
monthly_changes = moodys["Aaa"].diff()
largest_rises_under_the_cap = monthly_changes.loc["1942-04":"1951-03"].sort_values().tail(3)
last_month_at_2_94 = moodys["Aaa"].loc[:"1951-05"][moodys["Aaa"].loc[:"1951-05"] >= 0.0294].index[-1]
last_month_at_3_40 = moodys["Aaa"].loc[:"1953-05"][moodys["Aaa"].loc[:"1953-05"] >= 0.0340].index[-1]
```
{% endcapture %}
{% include ft-chart.html id="fta-accord" src="/assets/data/article-charts.json" label="Moody's Aaa and Baa corporate bond yields in the United States, monthly averages, January 1950 to December 1953" code=code_accord mcp="What were Moody's Aaa and Baa corporate bond yields in the United States per month from January 1950 to December 1953, and by how much did the Aaa yield rise between February 1951 and June 1951?" %}

**Within four months bond yields rose by about a quarter of a percentage point, to their highest in more than ten years.**

For the holder of a 25-year bond, a rise of that size meant a fall in price of about 5%. That hurt, but there was no rush out of government debt of the kind Truman had feared. Yields kept rising slowly over the next two years, and the cap turned out to have hidden a move of less than one percentage point.

## Martin Kept the Freedom

On 2 April 1951 Martin became chairman of the Fed. The first reaction, among the Fed's staff and on Wall Street, was that the Fed had won the battle and lost the war, since the Treasury had installed its own man. Martin instead defended the Fed's independence for the next 19 years. Years later he ran into Truman on a street in New York. Truman looked at him, said "traitor", and walked on.[^martin]

How the Fed used that freedom shows in the federal funds rate, the rate at which banks lend reserves to each other overnight, which has a daily record from the middle of the 1950s. That rate, the long yield and inflation from 1954:

{% capture code_policy %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

daily = economics.get_central_bank_policy_rate(countries="United States", period="daily")
daily = daily["United States"].dropna().astype(float)
daily.index = daily.index.astype(str)
federal_funds = daily.groupby(daily.index.str[:7]).mean()

shiller = economics.get_shiller_stock_market_data()
shiller = shiller[["Consumer Price Index", "Long Interest Rate"]].astype(float)
shiller.index = shiller.index.astype(str)
inflation = shiller["Consumer Price Index"] / shiller["Consumer Price Index"].shift(12) - 1

chart = pd.DataFrame(
    {"Federal funds rate": federal_funds, "Long-term government yield": shiller["Long Interest Rate"], "Inflation": inflation}
).loc["1954-07":"2025-12"]
first_tab = chart.loc[:"1960-12"]

lowest_and_highest = first_tab["Federal funds rate"].agg(["min", "idxmin", "max", "idxmax"])
average_inflation = first_tab["Inflation"].mean()

# where the long yield went once nothing held it
highest_long_yield = shiller["Long Interest Rate"].loc["1951-03":].agg(["max", "idxmax"])

# where it stood at the end of 2025
december_2025 = chart.loc["2025-12"]
yield_after_inflation_december_2025 = december_2025["Long-term government yield"] - december_2025["Inflation"]
```
{% endcapture %}
{% include ft-chart.html id="fta-policy" src="/assets/data/article-charts.json" label="Monthly average of the federal funds rate, the long-term government bond yield and consumer price inflation in the United States, July 1954 to December 1960 and to December 2025" code=code_policy mcp="Using the daily central bank policy rates of the Bank for International Settlements, what was the average policy rate of the United States in each month from July 1954 to December 2025, in which months between July 1954 and December 1960 was it lowest and highest, and what was it in December 2025?" %}

**After the Accord, bonds paid more than inflation again.**

For the rest of the 1950s the long yield was on average about one percentage point above inflation, where under the cap it had been about three points below it. Most of that swing came from lower inflation. The short-term rate, here the federal funds rate, now moved with the economy, rising in the boom of the mid-1950s and falling in the recession of 1958. Under the cap that would have been impossible, because a short rate above 2.5% makes no sense next to a long bond held at 2.5%.

How much of the lower inflation was the Accord? The data shows the timing but cannot answer that. The freeze on wages and prices began five weeks before the Accord, and the buying wave of 1950 ran out by itself once the shortages did not come. My reading is that the freeze and the end of the scare explain 1951 and 1952, and that the Accord explains why low inflation lasted through the 1950s, when the controls were long gone.

The second tab also shows what a cap would have had to hold back later. In the inflation of the late 1970s and early 1980s the long yield went far above anything seen in 1951, and no central bank could have bought its way to 2.5% through that. In December 2025 the long government yield was about 4.1% and inflation about 2.7%, so a bondholder was paid about one and a half points more than the rise in prices.

## Then and Now: Japan Held Its Yield Near Zero Until Prices Rose

The same policy came back 65 years later under the name yield curve control. In September 2016 the Bank of Japan, after years of prices that barely moved, announced that it would buy government bonds so that the 10-year yield stayed at around zero. Japan's 10-year yield, policy rate and inflation from 2016 to 2024:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2024-12-31")

ten_year = economics.get_long_term_interest_rate(countries="Japan", period="monthly")
ten_year = ten_year["Japan"].dropna().astype(float)
ten_year.index = ten_year.index.astype(str)

inflation = economics.get_inflation_rate(countries="Japan")
inflation = inflation["Japan"].dropna().astype(float)
inflation.index = inflation.index.astype(str)

policy_rate = economics.get_central_bank_policy_rate(countries="Japan", period="monthly")
policy_rate = policy_rate["Japan"].dropna().astype(float)
policy_rate.index = policy_rate.index.astype(str)

chart = pd.DataFrame({"10-year yield": ten_year, "Inflation": inflation, "Policy rate": policy_rate}).loc["2016-09":"2024-12"]

# the 75 months before the range was widened to 0.5 percentage points
narrow_range = chart["10-year yield"].loc[:"2022-11"].agg(["min", "idxmin", "max", "idxmax"])
average_inflation_to_march_2022 = chart["Inflation"].loc[:"2022-03"].mean()

yield_after_inflation = chart["10-year yield"] - chart["Inflation"]
lowest = yield_after_inflation.agg(["min", "idxmin"])
months_above_2_percent = (chart["Inflation"].loc["2022-04":] > 0.02).sum()
```
{% endcapture %}
{% include ft-chart.html id="fta-then-now" src="/assets/data/article-charts.json" label="Japan's monthly average 10-year government bond yield, policy rate and consumer price inflation, September 2016 to December 2024" code=code_then_now mcp="What was the monthly long-term interest rate of Japan from September 2016 to December 2024, in which months was it lowest and highest, and what was Japan's inflation rate in January 2023?" %}

**For six years Japan's cap cost bondholders little, because prices hardly rose.**

That changed in 2022, when dearer energy and a weaker yen pushed Japanese inflation above 2% and kept it there. Early in 2023 the gap between the 10-year yield and inflation was about four points, wide, though smaller than the one in the United States in early 1951. The way out was slower than in 1951. The Bank of Japan let go in steps, first widening the range around zero, then offering to buy only at a higher yield, and in March 2024 it ended the cap together with its negative policy rate.[^boj]

In both cases the cap ended once inflation stayed well above the capped yield. For a capped bond market the series to watch is therefore the yield minus inflation, next to the amount the central bank has to buy to hold the price. Japan's quiet years say little about how long a cap can last, because inflation never tested it. When inflation did test a cap, in 1951 and in 2022, the central bank chose to fight rising prices rather than keep holding up bond prices.

[^statement]: [Jessie Romero, "The Treasury-Fed Accord" (Federal Reserve History)](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}
[^mccabe]: [Hetzel and Leach, "The Treasury-Fed Accord: A New Narrative Account", p. 42, McCabe's memorandum of the meeting of 17 January 1951](https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/economic_quarterly/2001/winter/pdf/hetzel.pdf){:target="_blank"}
[^liberty]: [Hetzel and Leach, p. 40, on Truman and the Liberty Bonds](https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/economic_quarterly/2001/winter/pdf/hetzel.pdf){:target="_blank"}
[^martin]: [Hetzel and Leach, p. 52, on Martin's appointment and his meeting with Truman](https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/economic_quarterly/2001/winter/pdf/hetzel.pdf){:target="_blank"}
[^boj]: [Bank of Japan, "Changes in the Monetary Policy Framework", 19 March 2024](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}

### Data and method

**Source:** Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly: the consumer price index and the long interest rate of the United States, January 1941 to December 1960, and up to December 2025 for the second tab of the federal funds chart. [Moody's seasoned Aaa and Baa corporate bond yields](https://fred.stlouisfed.org/series/AAA){:target="_blank"} as republished by FRED, monthly averages, May 1933 to December 1955. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1 July 1954 to 31 December 1960, and up to 31 December 2025 for the second tab of the federal funds chart, and the monthly rate for Japan. For Japan also the OECD's monthly long-term interest rate and the consumer price index of the Statistics Bureau of Japan, September 2016 to December 2024.

**How the series is built:** Shiller's consumer price index is the index of the US Bureau of Labor Statistics. His long interest rate is a yield on long-term government bonds, which is a yearly figure with the months filled in on a straight line before 1953 and the monthly 10-year Treasury yield after that. Moody's yields are monthly averages of long corporate bonds per rating. The policy rate of the United States in the BIS series is the federal funds rate.

**What I did to it:** inflation is the change in the consumer price index on the same month a year earlier, and the yield after inflation is the yield of a month minus that inflation. I count the cap from April 1942, when the Fed made its commitment, to February 1951, the last full month before the Accord, which is 107 months, and compare it with the 118 months from March 1951 to December 1960. The federal funds rate per month is the average of its daily quotes. Because the government yield is interpolated in these years, the months around the Accord are read from Moody's corporate yields.

**Limits:** corporate yields include a premium for credit risk that moves by itself, so the 28 basis points are an estimate of what happened to government bonds. The wartime price index measured official prices under price controls, which understates the rise during the war and overstates it in 1946. The yield after inflation looks back at the past twelve months and is not what a bondholder expected or earned. The price fall of about 5% is for a 25-year bond with a yearly coupon of 2.5% bought at 100, and applies the rise in the corporate yield to it. The meetings, letters and terms of the Accord come from the historical record and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Hetzel and Ralph Leach, "[The Treasury-Fed Accord: A New Narrative Account](https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/economic_quarterly/2001/winter/pdf/hetzel.pdf){:target="_blank"}" (Federal Reserve Bank of Richmond Economic Quarterly, Winter 2001), the account of the meetings and letters used here, written with a participant. Jessie Romero, "[The Treasury-Fed Accord](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}" (Federal Reserve History, 2013), a short version. Bank of Japan, "[Changes in the Monetary Policy Framework](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}" (19 March 2024), the decision that ended yield curve control.

{% include ft-charts-script.html %}
