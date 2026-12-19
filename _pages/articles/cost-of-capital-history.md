---
title: "Does the Cost of Capital Follow Interest Rates?"
seo_title: "Cost of Capital History: US WACC Since 1961"
date: 2028-07-13 15:00:00 +0200
last_modified_at: 2028-07-13
permalink: /articles/cost-of-capital-history
excerpt: "The cost of capital of US companies peaked at about 16.5% at the end of 1981 and fell to about 5% in 2020. Until 2000 it followed the Treasury yield almost point for point. After that, investors asked a higher premium on shares when rates fell, so it fell far less than rates."
description: "The weighted average cost of capital (WACC) of US companies from 1961 to 2025, tested against interest rates, with the equity risk premium, inflation and the traps."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Tested on Data]
share: true
series: ideas
standfirst: "The cost of capital is the return a company's investments must earn to pay its lenders and shareholders. I built it for US companies as a whole for every year since 1961 and set it against interest rates."
key_points:
  - "The cost of capital of US companies was about 16.5% at the end of 1981, when rates peaked, and about 5% in 2020, when they were close to zero."
  - "Until 2000 it rose about 0.9 percentage points for every point on the 10-year Treasury yield. After 2000 it rose about 0.6, because the premium investors asked on shares went up when rates fell."
  - "How much higher that premium was depends on counting buybacks: from 2008 to 2021 it averaged about 5.4% with them and about 2.4% on dividends alone, while the weaker link with rates after 2000 holds either way."
cover:
  image: /assets/images/articles/cost-of-capital-history/cover.jpg
  alt: "A colour photograph of two concrete stacks under construction at a steel mill in Utah, with workers, steel rods and timber formwork in front of snow-capped mountains."
  credit: "Andreas Feininger, Open hearth furnaces and stacks, Geneva Steel mill, Utah, November 1942, Office of War Information, Library of Congress, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Geneva_Steel_Mill_1942_by_Andreas_Feininger.jpg"
  position: "50% 40%"
  creator: "Andreas Feininger"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 1981, when the Federal Reserve under Paul Volcker had raised interest rates to a record to break inflation, US companies needed to earn about 16.5% a year on a new factory or machine to pay their lenders and shareholders what they asked. At the end of 2020, with rates close to zero in the pandemic, they needed about 5%.

Does the cost of capital follow interest rates? The textbook says it does: it is the rate on a safe bond plus a premium for risk, so it should rise and fall with rates. For four decades it did, almost point for point. From 2000 on, after the dot-com bubble burst, it followed less closely, because the premium investors asked on shares rose when rates fell, so the cost of capital fell far less than the yield on government bonds. I built the cost of capital of US companies as a whole for every year from 1961 to 2025, from the implied equity risk premium of Aswath Damodaran, Moody's corporate bond yields, the national accounts and the Federal Reserve's financial accounts.

## Rates Set the Cost of Capital for Four Decades

Franco Modigliani and Merton Miller made the cost of capital the centre of corporate finance in 1958. In their paper it is the return a new investment has to earn to be worth making: "the cut-off point for investment in the firm will in all cases be ρk and will be completely unaffected by the type of security used to finance the investment", where ρk is the return investors expect from a company of that risk.[^mm] In practice analysts measure it as the weighted average cost of capital, or WACC: the return shareholders ask and the interest lenders ask after tax, each weighted by its share of the company's value.

For the market as a whole, I took the 10-year Treasury yield plus Damodaran's implied equity risk premium for the cost of equity, and the yield on Baa-rated corporate bonds after tax for the cost of debt. Over the decades the result rose and fell with rates:

{% capture code_history %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1961-01-01", end_date="2025-12-31")

# the 10-year Treasury yield and Damodaran's implied equity risk premium at the end of each year
erp = economics.get_implied_equity_risk_premium(period="yearly")
cost_of_equity = erp["Treasury Bond Rate"] + erp["Implied Equity Risk Premium"]

# the effective tax rate of US corporations: taxes on corporate income over profits before tax
profits = economics.get_corporate_profits(period="yearly")
tax_rate = (profits["Corporate Profits"] - profits["Profits After Tax"]) / profits["Profits Before Tax"]

# the debt and the market value of the shares of US nonfinancial companies at the end of each year
balance = economics.get_corporate_balance_sheet(period="quarterly")
balance = balance[balance.index.quarter == 4]
balance.index = balance.index.year
debt_share = balance["Debt"] / (balance["Debt"] + balance["Equity"])

# Moody's Baa corporate bond yield in December, after tax
fixed_income = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa = baa[baa.index.month == 12]
baa.index = baa.index.year

years = range(1961, 2026)
cost_of_equity.index = cost_of_equity.index.year
tax_rate.index = tax_rate.index.year
cost_of_debt = baa.loc[years] * (1 - tax_rate.loc[years])
wacc = (1 - debt_share.loc[years]) * cost_of_equity.loc[years] + debt_share.loc[years] * cost_of_debt
treasury = erp["Treasury Bond Rate"].set_axis(cost_of_equity.index).loc[years]
```
{% endcapture %}
{% include ft-chart.html id="wacc-history" src="/assets/data/article-charts.json" label="Weighted average cost of capital of US nonfinancial companies with the cost of equity and the after-tax cost of debt, and against the 10-year Treasury yield, 1961 to 2025" code=code_history mcp="Build the weighted average cost of capital of US companies as a whole for every year from 1961 to 2025: the cost of equity is the 10-year Treasury yield plus Damodaran's implied equity risk premium at the end of the year, the cost of debt is the Moody's Baa corporate bond yield in December times one minus the effective tax rate of US corporations from the national accounts, and the weights are the debt and the market value of the shares of US nonfinancial corporations in the fourth quarter from the Federal Reserve's financial accounts." %}

**The cost of capital of US companies was highest at the end of 1981, at about 16.5%, and lowest at the end of 2020, at about 5%.** At the end of 2025 it was about 7.9%. The cost of equity carried most of the swings, as shares make up most of the value of US companies and their return rides on the Treasury yield.

Until the end of the 1990s the link was close. In a year when the Treasury yield rose one percentage point, the cost of capital rose about 0.9 points. The 1970s pushed both up, as inflation and then the Fed's fight against it lifted every rate, and the fall of inflation from the 1980s brought both down. That is what the textbook predicts, as a higher safe rate raises the return every other investment has to beat.

## After 2000 the Premium Moved Against Rates

After 2000 the premium investors asked on shares moved against the Treasury yield. The equity risk premium is the extra return investors expect from shares over government bonds, and over the long run US shares [did earn well above government bonds](/articles/equity-risk-premium-history). Damodaran backs it out of share prices, as the return that makes the dividends and buybacks investors can expect add up to the level of the S&P 500. Before 2000 it mostly rose and fell with the Treasury yield:

{% capture code_premium %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1961-01-01", end_date="2025-12-31")

erp = economics.get_implied_equity_risk_premium(period="yearly")
erp = erp[["Treasury Bond Rate", "Implied Equity Risk Premium"]]

# how the premium moved with the Treasury yield, before and after 2000
before = erp.loc["1961":"1999"].corr().iloc[0, 1]
after = erp.loc["2000":"2025"].corr().iloc[0, 1]
```
{% endcapture %}
{% include ft-chart.html id="wacc-premium" src="/assets/data/article-charts.json" label="10-year Treasury yield and Damodaran's implied equity risk premium of the S&P 500, 1961 to 2025" code=code_premium mcp="Give Damodaran's implied equity risk premium of the S&P 500 and the 10-year Treasury bond rate at the end of every year from 1961 to 2025, and the correlation between the two from 1961 to 1999 and from 2000 to 2025." %}

**After 2000 a one-point fall in the Treasury yield lowered the cost of capital by only about 0.6 points, against about 0.9 before.** With 26 years of data the gap between the two could partly be chance, but the years after the financial crisis of 2008 show it clearly.

From 2008 to 2021, the years of the crisis, low rates and the pandemic, the Treasury yield averaged about 2.3%, half of what it was in the 1960s. Yet investors asked a premium of about 5.4% on shares, far more than the 3.3% of the 1960s, so the cost of equity was about the same as then, at about 7.7%.

That comparison leans on how buybacks are counted, which I come back to below. My reading is that the safe rate fell for reasons that also made investors more careful, such as slow growth and the memory of 2008. The data shows that the two moved apart. It can't tell why.

That still fits the textbook, which has the cost of capital as the safe rate plus a premium and lets the premium move. After 2000 it simply moved enough to offset a large part of the fall in rates.

## A Fixed Premium Would Have Cut It Too Far

Many valuations use one equity risk premium for every year, such as a long-run average, and let only the Treasury yield move. That choice decides how closely the cost of capital follows bonds. With Damodaran's average premium from 1961 to 2025, about 4.25%, in every year:

{% capture code_fixed %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1961-01-01", end_date="2025-12-31")

erp = economics.get_implied_equity_risk_premium(period="yearly")
erp.index = erp.index.year

profits = economics.get_corporate_profits(period="yearly")
profits.index = profits.index.year
tax_rate = (profits["Corporate Profits"] - profits["Profits After Tax"]) / profits["Profits Before Tax"]

balance = economics.get_corporate_balance_sheet(period="quarterly")
balance = balance[balance.index.quarter == 4]
balance.index = balance.index.year
debt_share = balance["Debt"] / (balance["Debt"] + balance["Equity"])

fixed_income = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa = baa[baa.index.month == 12]
baa.index = baa.index.year

years = range(1961, 2026)
treasury = erp.loc[years, "Treasury Bond Rate"]
premium = erp.loc[years, "Implied Equity Risk Premium"]
cost_of_debt = baa.loc[years] * (1 - tax_rate.loc[years])
weight = debt_share.loc[years]

# the cost of capital with the implied premium of each year and with its average over 1961 to 2025
implied = (1 - weight) * (treasury + premium) + weight * cost_of_debt
fixed = (1 - weight) * (treasury + premium.mean()) + weight * cost_of_debt
```
{% endcapture %}
{% include ft-chart.html id="wacc-fixed" src="/assets/data/article-charts.json" label="Weighted average cost of capital of US nonfinancial companies with the implied equity risk premium of each year and with a fixed premium of 4.25%, 1961 to 2025" code=code_fixed mcp="Build the weighted average cost of capital of US companies as a whole for every year from 1961 to 2025, once with Damodaran's implied equity risk premium of each year and once with its average over 1961 to 2025: the cost of equity is the 10-year Treasury yield plus the premium, the cost of debt the Moody's Baa yield in December times one minus the effective tax rate of US corporations from the national accounts, and the weights the debt and the market value of the shares of US nonfinancial corporations in the fourth quarter from the Federal Reserve's financial accounts. Compare the two for 2012." %}

**With a fixed premium, the cost of capital in 2012 comes out at about 5.5% instead of 6.6%.** That is a full percentage point lower, in the year the Treasury yield was close to its low. For a company that grows its cash flows at 3% a year, a perpetuity at 5.5% is worth about 45% more than one at 6.6%, so the choice of premium alone moves a valuation by almost half.

Before 2000 the two lines are hard to tell apart, because the premium hardly moved on its own. The gap opened in the years of low rates, when the premium did the most work. A long-run average is a fair estimate when there is nothing better. It does build in the assumption that the cost of capital moves one for one with bonds, which is not how the market priced it from 2008 to 2021.

## The 1970s Were Cheap After Inflation, and Buybacks Lift the Premium

The cost of capital looks highest in the 1970s and early 1980s, but that is in money terms. A company that could raise its prices with inflation paid far less in real terms. After the inflation of each year, the cost of capital averaged about 2.7% from 1969 to 1981, and about 5.7% from 1982 to 2007:

{% capture code_traps %}
```python
# pip install financetoolkit
import pandas as pd

from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1960-01-01", end_date="2025-12-31")

erp = economics.get_implied_equity_risk_premium(period="yearly")
erp.index = erp.index.year
cost_of_equity = erp["Treasury Bond Rate"] + erp["Implied Equity Risk Premium"]

profits = economics.get_corporate_profits(period="yearly")
profits.index = profits.index.year
tax_rate = (profits["Corporate Profits"] - profits["Profits After Tax"]) / profits["Profits Before Tax"]

balance = economics.get_corporate_balance_sheet(period="quarterly")
balance = balance[balance.index.quarter == 4]
balance.index = balance.index.year
debt_share = balance["Debt"] / (balance["Debt"] + balance["Equity"])

fixed_income = FixedIncome(start_date="1960-01-01", end_date="2025-12-31", fred_api_key="...")

baa = fixed_income.get_moodys_corporate_bond_yields(period="monthly")["Baa"]
baa = baa[baa.index.month == 12]
baa.index = baa.index.year

# US consumer prices in December, and inflation from one December to the next
cpi = economics.get_consumer_price_index(period="monthly")["United States"]
cpi = cpi[cpi.index.month == 12]
cpi.index = cpi.index.year
inflation = cpi.pct_change()

years = range(1961, 2026)
cost_of_debt = baa.loc[years] * (1 - tax_rate.loc[years])
wacc = (1 - debt_share.loc[years]) * cost_of_equity.loc[years] + debt_share.loc[years] * cost_of_debt
real_wacc = (1 + wacc) / (1 + inflation.loc[years]) - 1
```
{% endcapture %}
{% include ft-chart.html id="wacc-traps" src="/assets/data/article-charts.json" label="Weighted average cost of capital of US nonfinancial companies before and after consumer price inflation, and the debt share and effective tax rate behind it, 1961 to 2025" code=code_traps mcp="Give the US consumer price inflation from December to December for every year from 1961 to 2025, and the effective tax rate of US corporations from the national accounts, taxes on corporate income over profits before tax. Also give the debt and the market value of the shares of US nonfinancial corporations in the fourth quarter of each year from the Federal Reserve's financial accounts, and the debt as a share of both." %}

**After inflation, the cost of capital from 1969 to 1981 was about half of what it was from 1982 to 2007.** In 1974, when the oil embargo had quadrupled the price of oil, inflation was even higher than the cost of capital. Rates were slow to catch up with inflation in the 1970s, and slow to follow it down in the 1980s. A valuation that discounts cash flows in money terms has to grow them with the same inflation, or the 1970s look far dearer than they were.

The weights deceive too. In this test the debt share is debt over debt plus the market value of the shares, as the WACC prescribes, and it fell from almost half in 1974 to about 15% at the end of 2025. Most of that fall came from rising share prices. In dollars, US companies owed about 26 times as much at the end of 2025 as in 1974, but their shares were worth about 145 times as much. Modigliani and Miller's point is that a lower debt share also makes the shares less risky, so the weights only work with a cost of equity measured at that same debt share. The implied premium is measured at the market's own mix, so it passes that test, while a premium borrowed from another period may not.

Next to that, there is the tax on profits. Interest is paid before tax, so a lower tax rate makes debt dearer after tax. US corporations paid about 41% of their profits in tax in 1961, and only about 15% in 2010, years before the federal rate was cut to 21% in 2018. The statutory rate a textbook uses is higher than what companies pay, and the gap makes debt look cheaper than it was.

Finally, the premium itself depends on what counts as a payout. After 1982, when the Securities and Exchange Commission gave companies a safe harbour for buying back their own shares, buybacks took over much of the role of dividends. Damodaran counts them, and the rise in his premium after 2008 comes from them. On dividends alone it fell:

{% capture code_buybacks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1961-01-01", end_date="2025-12-31")

erp = economics.get_implied_equity_risk_premium(period="yearly")
premium = erp[["Implied Equity Risk Premium", "Implied Equity Risk Premium (Dividends)"]]

# the cost of equity from 2008 to 2021 with each premium
cost_of_equity = premium.add(erp["Treasury Bond Rate"], axis=0).loc["2008":"2021"].mean()
```
{% endcapture %}
{% include ft-chart.html id="wacc-buybacks" src="/assets/data/article-charts.json" label="Damodaran's implied equity risk premium of the S&P 500 with dividends and buybacks and with dividends alone, 1961 to 2025" code=code_buybacks mcp="Give Damodaran's implied equity risk premium of the S&P 500 at the end of every year from 1961 to 2025, once with dividends and buybacks and once with dividends alone, and the 10-year Treasury bond rate. What was the average of each premium plus the Treasury rate from 2008 to 2021?" %}

**Counted with dividends alone, the premium from 2008 to 2021 averaged about 2.4% and the cost of equity about 4.7%, far below the 1960s.** The truth lies between the two lines. Companies also sold new shares, and [on balance they paid out far less than their gross buybacks](/articles/buyback-yield-history), so the premium with buybacks is too high and the one without them too low. The weaker link with rates after 2000 holds on both: on dividends alone, a one-point fall in the Treasury yield lowered the cost of equity by about 0.7 points after 2000, against about 1.2 before.

## What This Means for a Valuation

The textbook claim holds. The cost of capital is the safe rate plus a premium for risk, and over the decades it rose and fell with rates: from about 16.5% at the 1981 peak in rates to about 5% at the 2020 low. What the data adds is that the premium does not stand still. Until 2000 it moved with rates and amplified them a little, and after 2000 it offset a large part of their fall, so the cost of capital of the 2010s was far higher than the near-zero yields of those years suggested. How much higher depends on how buybacks are counted.

For an analyst, my reading is that the premium deserves as much attention as the safe rate. A cost of capital built from the Treasury yield and a fixed premium follows bonds one for one, which the market did not do from 2008 to 2021, and in those years it would have made long-dated cash flows look far more valuable. The implied premium of the moment, inflation in the cash flows as well as in the rate, market-value weights that move with share prices and the tax rate companies pay belong in the same calculation.

[^mm]: [Modigliani, F., and Miller, M. H. (1958). The Cost of Capital, Corporation Finance and the Theory of Investment. American Economic Review, 48(3), 261-297](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"}

### Data and method

**Source.** The implied equity risk premium of the S&P 500 and the 10-year Treasury yield at the end of each year come from Aswath Damodaran (NYU Stern), from 1961; the Baa corporate bond yield from Moody's via FRED, monthly; corporate profits before and after tax from the US Bureau of Economic Analysis's national income and product accounts; the debt (debt securities and loans) and the market value of the shares of US nonfinancial corporate business from the Federal Reserve's financial accounts (Z.1, table B.103), quarterly; and US consumer prices from the Bureau of Labor Statistics. Data to 31 December 2025.

**How the series is built.** The cost of equity is the Treasury yield plus the implied premium. Damodaran's premium is the return above the Treasury yield that makes the expected cash flows to shareholders of the S&P 500 (dividends and buybacks, growing for five years at the expected growth of earnings and then at the Treasury yield) equal to the index level at the end of the year. The cost of debt is the Baa yield in December times one minus the effective tax rate, the taxes on corporate income of all US corporations over their profits before tax. The weights are debt and the market value of shares in the fourth quarter.

**What I did to it.** All series are taken at the end of each year, except the tax rate, which is the average of the year. Inflation runs from December to December, and the cost of capital after inflation is (1 + cost of capital) / (1 + inflation) - 1, with the inflation that happened, not the inflation investors expected. The fixed premium is the average implied premium over 1961 to 2025, 4.25%. The links with the Treasury yield are regressions of the yearly change in the cost of equity or capital on the yearly change in the Treasury yield. From 1962 to 1999 a one-point rise in the yield came with 0.90 points on the cost of capital (t-value 27.9) and 1.18 points on the cost of equity (t-value 22.2); from 2000 to 2025 with 0.58 (t-value 1.8) and 0.68 (t-value 1.9). The difference between the two periods in the cost of equity has a t-value of -1.4. Standard errors are Newey-West with two lags. The correlation between the premium and the Treasury yield is 0.69 from 1961 to 1999 and -0.69 from 2000 to 2025. With the premium on dividends alone, a one-point change in the Treasury yield moved the cost of equity by 1.20 points from 1962 to 1999 (t-value 20.6) and by 0.70 points from 2000 to 2025 (t-value 3.2). The perpetuity example values a cash flow growing at 3% at a 5.5% and a 6.6% discount rate.

**Limits.** Damodaran counts buybacks gross, without the new shares companies sell. This is the cost of capital of US companies as a whole, with the S&P 500 standing in for the shares of all of them and Baa bonds for all their debt; a single company has its own beta, rating and tax position. The implied premium depends on Damodaran's model and on analysts' growth forecasts. The Baa yield is for long-dated bonds of medium credit quality and leaves out bank loans. The weights cover nonfinancial companies, the tax rate all corporations.

**Reproduce it.** Everything runs on the [Finance Toolkit](/projects/financetoolkit), my open-source Python library: the implied equity risk premium, the Moody's bond yields, the national accounts' corporate profits, the consumer price index and the financial accounts' balance sheet of US companies. For a single company, the Toolkit's [weighted average cost of capital](/projects/financetoolkit/docs/models/weighted-average-cost-of-capital) does the same from its statements and prices. Each chart's Python button shows the code behind it, and its MCP button a question that returns the same data from the Finance Toolkit MCP server.

**Further reading.**
- Modigliani, F., and Miller, M. H. (1958). [The Cost of Capital, Corporation Finance and the Theory of Investment](https://www.aeaweb.org/aer/top20/48.3.261-297.pdf){:target="_blank"}. American Economic Review.
- Damodaran, A. [Historical Implied Equity Risk Premiums](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/implpr.html){:target="_blank"}. NYU Stern.
- Jagannathan, R., Matsa, D. A., Meier, I., and Tarhan, V. (2016). [Why Do Firms Use High Discount Rates?](https://ideas.repec.org/a/eee/jfinec/v120y2016i3p445-463.html){:target="_blank"}. Journal of Financial Economics, 120(3), 445-463.

{% include ft-charts-script.html %}
