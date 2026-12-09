---
title: "The Fed-Treasury Accord of 1951 Ended the 2.5% Yield Cap"
seo_title: "Fed-Treasury Accord 1951: The End of the 2.5% Yield Cap"
date: 2028-02-27 09:00:00 +0100
last_modified_at: 2028-02-27
permalink: /articles/fed-treasury-accord-1951
excerpt: "On 4 March 1951 the Federal Reserve stopped holding long Treasury yields at 2.5%. Under the cap consumer prices had risen 59.6% in 107 months, and a bondholder had lost 3.3 percentage points a year after inflation."
description: "The Fed-Treasury Accord of 4 March 1951 ended nine years of a 2.5% cap on US bond yields. Prices rose 59.6% under the cap, and yields rose 28 basis points after it."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For nine years the Federal Reserve stood ready to buy any long government bond before its yield could rise above 2.5%. One sentence in March 1951 ended that."
key_points:
  - "From April 1942 to February 1951 consumer prices in the United States rose 59.6% while the long government yield averaged 2.37%, which is 3.3 percentage points a year below inflation."
  - "In the four months after the Accord of 4 March 1951 the Aaa corporate bond yield rose 28 basis points, to 2.94% from 2.66%. Under the cap it had moved within 40 basis points for 107 months."
  - "From March 1951 to December 1960 the yield after inflation averaged 1.2%. A freeze on wages and prices started five weeks before the Accord, so the data cannot split the fall in inflation between the two."
cover:
  image: /assets/images/articles/fed-treasury-accord-1951/cover.jpg
  alt: "Front of the United States Treasury building in Washington, a row of tall stone columns under a triangular pediment, with a bronze statue on a pedestal and an iron fence in front of it."
  credit: "U.S. Treasury Department Building, Washington, D.C., Carol M. Highsmith, Library of Congress, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:U.S._Treasury_Department_Building,_Washington,_D.C_LCCN2011635063.jpg"
  position: "50% 45%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 4 March 1951 the United States Treasury and the Federal Reserve announced in one sentence that they had "reached full accord" on debt management and monetary policy. For nine years before that day the Fed had kept the yield on long government bonds at or below 2.5%, and over those years consumer prices had risen 59.6%.

What did the cap cost, and what changed when it went? Somebody who lent to the government under the cap was paid 2.37% a year on average and lost 3.3 percentage points a year after inflation. When the Fed let go, bond yields rose 28 basis points, or 0.28 percentage points, in four months, which was a large move for a market that had barely moved in nine years and a small one against what had been predicted. A central bank that caps a yield has to buy every bond offered at that price and pays for it with new money, so it cannot decide how much money there is. I follow the cap and its end in Robert Shiller's monthly data for the United States, Moody's corporate bond yields from 1919 and the daily policy rates of the Bank for International Settlements, which start in July 1954.

## For 107 Months the Aaa Yield Stayed Within 40 Basis Points

The cap came with the war. In April 1942 the Fed committed itself to a rate of 3/8% on Treasury bills, and in practice it also held a ceiling of 2.5% on long government bonds, so that the Treasury could borrow for the war at a known cost. The bill rate was let go in the summer of 1947. The 2.5% on long bonds stayed, because the Treasury insisted on it. The long government yield and the yield on the best corporate bonds, rated Aaa by Moody's, from 1941 to 1955:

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

**From April 1942 to February 1951, 107 months, the Aaa yield stayed between 2.46% and 2.86%, a band of 40 basis points.** In the 107 months before April 1942 it had moved between 2.71% and 4.63%. The government yield in Shiller's series stayed between 2.19% and 2.58%.

The cap did not apply to corporate bonds. They are priced as a government bond plus a premium for the risk that the company fails, so a ceiling on the government yield held the rest of the market in place as well. That is what made the cap matter outside the Treasury. A life insurer or a bank that wanted out of any long bond could sell its government bonds to the Fed at a known price, which made a 25-year bond about as good as cash.

Holding that price was simple. The Fed bought whatever was offered and paid by crediting the selling bank with reserves, the money that banks hold at the central bank and lend against. Whoever fixes a price has to supply any amount the market asks for at that price. It is the same bind as a fixed exchange rate, which ended for [the Mexican peso with the loss of half its value in 80 days after its band broke in December 1994](/articles/tequila-crisis-1994). Under a yield cap the central bank does not run out of anything, because it can create its own money without limit. What it loses is control over how much of that money there is.

## Prices Rose 59.6% While the Yield Averaged 2.37%

The cost of the cap fell on the people who held the bonds. Inflation is measured here as the change in consumer prices on the same month a year earlier, and the yield after inflation is the bond yield minus that change. Both from 1945 to 1955:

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

**Between April 1942 and February 1951 consumer prices rose 59.6%, and the government yield averaged 2.37%.** Inflation averaged 5.6% over those months, so the yield after inflation averaged -3.3%, and it was below zero in 68 of the 107 months.

The worst of it came after the wartime price controls lapsed in 1946, when inflation reached 19.7% in March 1947. The Fed lived with that for years. What ended its patience was the Korean War, which began in June 1950. Households and companies remembered the shortages of the last war and bought ahead, and between June 1950 and February 1951 consumer prices rose 8.0% in eight months. In January 1951 alone they rose 1.6%. Inflation on a year earlier went from just below zero to 9.4% in February 1951, the highest since July 1948, which left the bond yield 6.8 points below it.

A long war would also mean new government debt. If the market did not want that debt at 2.5%, the Fed would have to buy it. The chairman of the Fed, Thomas McCabe, told President Truman on 17 January 1951 that these purchases created bank reserves, "which were very inflationary". The Treasury had about $40 billion of 2.5% bonds outstanding and a war to pay for, and it asked for a public promise to hold the rate.

## The Aaa Yield Rose 28 Basis Points in Four Months

The dispute became public within days. On 31 January 1951 Truman received the whole Federal Open Market Committee, the Fed's policy committee, at the White House, and afterwards the administration said the committee had pledged to keep government bonds stable, which it had not done. A governor of the Fed, Marriner Eccles, gave the committee's own record of the meeting to the newspapers, which printed it on 4 February. The Fed then told the Treasury that from 19 February it would no longer hold the market where it was.

The deal was negotiated by William McChesney Martin, an assistant secretary of the Treasury, with the Fed's staff. Holders of the 2.5% bonds could exchange them for a new bond that paid 2.75% and could not be traded, which took sellers out of the market. The Fed would support the market during the exchange up to a limited amount, and after that the price was on its own. Corporate yields in the months around it:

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

**The Aaa yield rose to 2.94% in June 1951 from 2.66% in February, which is 28 basis points in four months.** The 12 basis points of March were the largest rise in a single month since the cap began, and 2.94% was the highest yield since June 1940. Baa bonds, the lowest rating that counts as investment grade, went up 33 basis points over the same four months.

Truman had expected worse. He had bought Liberty Bonds in the First World War and seen their value fall after it, and he felt the government owed the buyers of war bonds a stable price. In percentage points the rise that followed was small. For the holder of a 25-year bond with a coupon of 2.5%, 28 basis points of yield is a price fall of about 5%, which hurt but did not start a run out of government debt.

The yield kept rising after that, slowly. In June 1953 the Aaa yield was 3.40%, the highest since April 1937, and the long government yield was 3.11%. The cap had hidden a move of well under one percentage point, and for that the Fed had given up control of the money supply for nine years.

## After the Accord the Yield After Inflation Averaged 1.2%

Martin became chairman of the Fed on 2 April 1951. Wall Street's first reaction was that the Treasury had put its own man in charge, and instead he used the new freedom for the next 19 years. A daily record of the result starts in July 1954 with the federal funds rate, the rate at which banks lend reserves to each other overnight. That rate, the long yield and inflation to the end of 1960:

{% capture code_policy %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1985-12-31")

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
).loc["1954-07":"1960-12"]

lowest_and_highest = chart["Federal funds rate"].agg(["min", "idxmin", "max", "idxmax"])
average_inflation = chart["Inflation"].mean()

# where the long yield went once nothing held it
highest_long_yield = shiller["Long Interest Rate"].loc["1951-03":].agg(["max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="fta-policy" src="/assets/data/article-charts.json" label="Monthly average of the federal funds rate, the long-term government bond yield and consumer price inflation in the United States, July 1954 to December 1960" code=code_policy mcp="Using the daily central bank policy rates of the Bank for International Settlements, what was the average policy rate of the United States in each month from July 1954 to December 1960, and in which months was it lowest and highest?" %}

**From March 1951 to December 1960 the long government yield was 1.2 percentage points above inflation on average, against 3.3 points below it under the cap.** That is a swing of 4.5 points.

Most of it came from prices. The yield itself averaged 3.21% against 2.37% under the cap, which accounts for 0.8 of the 4.5 points. The other 3.6 points are lower inflation, which averaged 2.0% against 5.6%.

From then on the short rate moved with the economy. Its monthly average went from 0.75% in July 1954 to 3.50% in October 1957, fell to 0.57% in May 1958 during a recession, and was 4.00% in November 1959. Under the cap none of that would have been possible, because a short rate above 2.5% makes no sense next to a long bond held at 2.5%. Inflation averaged 1.5% from July 1954 to December 1960.

How much of the lower inflation was the Accord? The data shows the timing and cannot settle it. Truman froze wages and prices on 25 January 1951, five weeks before the Accord, and the buying wave of 1950 ran out by itself once the shortages did not come. Inflation was 0.8% by December 1952. My reading is that the freeze and the end of the scare explain 1951 and 1952, and that the Accord explains why the low inflation lasted through the 1950s, when the controls were long gone.

It also shows what the cap would have had to hold back later. The long yield reached 4.72% in January 1960 and 15.32% in September 1981. No central bank could have bought its way to 2.5% through that.

## Then and Now: Japan Held Its 10-Year Yield Near Zero for 75 Months

The same policy came back 65 years later under the name yield curve control. On 21 September 2016 the Bank of Japan announced that it would buy government bonds so that the 10-year yield stayed at around 0%. Japan's 10-year yield, policy rate and inflation from September 2016 to December 2024:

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

**From September 2016 to November 2022, 75 months, the monthly average of Japan's 10-year yield stayed between -0.28% and 0.25%.** For most of that time it cost bondholders little, because inflation averaged 0.4% from September 2016 to March 2022. A cap is cheap to hold as long as prices do not rise.

That changed in 2022. Japanese inflation was above 2% in every one of the 33 months from April 2022 to December 2024, and it reached 4.3% in January 2023, when the 10-year yield averaged 0.49%. That is 3.8 points below inflation, the same kind of gap the United States had in 1951 with its 6.8 points.

The way out was different. The Fed and the Treasury fought it out in public in about a month and ended the cap with one sentence, and the Bank of Japan let go in steps. It widened the range around zero to 0.5 percentage points on 20 December 2022, offered to buy at 1.0% from 28 July 2023, and ended the cap on 19 March 2024 together with its negative policy rate. The 10-year yield averaged 1.09% in December 2024, the highest of the period, with inflation at 3.6%.

In both cases the cap held without trouble until inflation passed the capped yield by several points, and then it went within about two years. For a capped bond market the series to watch is therefore the yield minus inflation, next to the amount the central bank has to buy to hold the price. Japan's 75 quiet months say little about how long a cap can last, because inflation never tested it in those months. Once it did, in 1951 and in 2022, the central bank chose the price level over the bond price.


### Data and method

**Source:** Robert Shiller's "[U.S. Stock Markets 1871-Present and CAPE Ratio](https://shillerdata.com/){:target="_blank"}", monthly: the consumer price index and the long interest rate of the United States, January 1941 to December 1960, with the highest yield up to 1985. [Moody's seasoned Aaa and Baa corporate bond yields](https://fred.stlouisfed.org/series/AAA){:target="_blank"} as republished by FRED, monthly averages, May 1933 to December 1955. The daily [central bank policy rates](https://data.bis.org/topics/CBPOL){:target="_blank"} of the Bank for International Settlements for the United States, 1 July 1954 to 31 December 1960, and the monthly rate for Japan. For Japan also the OECD's monthly long-term interest rate and the consumer price index of the Statistics Bureau of Japan, September 2016 to December 2024.

**How the series is built:** Shiller's consumer price index is the index of the US Bureau of Labor Statistics. His long interest rate is a yield on long-term government bonds, which is a yearly figure with the months filled in on a straight line before 1953 and the monthly 10-year Treasury yield after that. Moody's yields are monthly averages of long corporate bonds per rating. The policy rate of the United States in the BIS series is the federal funds rate.

**What I did to it:** inflation is the change in the consumer price index on the same month a year earlier, and the yield after inflation is the yield of a month minus that inflation. I count the cap from April 1942, when the Fed made its commitment, to February 1951, the last full month before the Accord, which is 107 months, and compare it with the 118 months from March 1951 to December 1960. The federal funds rate per month is the average of its daily quotes. Because the government yield is interpolated in these years, the months around the Accord are read from Moody's corporate yields.

**Limits:** corporate yields include a premium for credit risk that moves by itself, so the 28 basis points are an estimate of what happened to government bonds. The wartime price index measured official prices under price controls, which understates the rise during the war and overstates it in 1946. The yield after inflation looks back at the past twelve months and is not what a bondholder expected or earned. The price fall of about 5% is for a 25-year bond with a yearly coupon of 2.5% bought at 100, and applies the rise in the corporate yield to it. The meetings, letters and terms of the Accord come from the historical record and not from the data.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics), [Fixed Income docs](/projects/financetoolkit/docs/fixedincome)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Robert Hetzel and Ralph Leach, "[The Treasury-Fed Accord: A New Narrative Account](https://www.richmondfed.org/-/media/RichmondFedOrg/publications/research/economic_quarterly/2001/winter/pdf/hetzel.pdf){:target="_blank"}" (Federal Reserve Bank of Richmond Economic Quarterly, Winter 2001), the account of the meetings and letters used here, written with a participant. Jessie Romero, "[The Treasury-Fed Accord](https://www.federalreservehistory.org/essays/treasury-fed-accord){:target="_blank"}" (Federal Reserve History, 2013), a short version. Bank of Japan, "[Changes in the Monetary Policy Framework](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2024/k240319a.pdf){:target="_blank"}" (19 March 2024), the decision that ended yield curve control.

{% include ft-charts-script.html %}
