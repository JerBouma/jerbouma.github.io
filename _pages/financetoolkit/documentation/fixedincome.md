---
title: Fixed Income
seo_title: "Bond and Fixed Income Analytics in Python | Finance Toolkit"
seo_title_suffix: false
excerpt: The Fixed Income module contains a wide variety of fixed income related calculations such as the Effective Yield, the Macaulay Duration, the Modified Duration Convexity, the Yield to Maturity and models such as Black and Bachelier to valuate derivative instruments such as Swaptions.
description: "Calculate bond yields, duration and convexity, fit yield curves and read Treasury, corporate and policy rates in Python with the Finance Toolkit."
author_profile: false
permalink: /projects/financetoolkit/docs/fixedincome
classes: wide-sidebar
layout: single
redirect_from:
    - /fixedincome
    - /projects/financetoolkit/fixed-income-notebook
    - /projects/financetoolkit/fixed-income-module
sidebar:
    nav: "financetoolkit-docs-fixedincome"
---

The Fixed Income module values bonds and shows how sensitive they are to interest rates, with the [Yield to Maturity](/projects/financetoolkit/docs/fixedincome/yield-to-maturity), [Macaulay Duration](/projects/financetoolkit/docs/fixedincome/macaulay-duration), Modified Duration and Convexity. Next to that, it has [Treasury yields](/projects/financetoolkit/docs/fixedincome/u-s-treasury-par-yield-curve), corporate bond spreads and policy rates, and the Black and Bachelier models for swaptions and other derivatives.

{% include ft-docs-start.html key="partly" %}

{% include financetoolkit-getting-started/fixed-income.md %}

## collect_bond_statistics
Collect the statistics of individual bonds from their market price: the yield to maturity, current yield, the Macaulay, modified, effective and dollar duration, DV01 and convexity, plus the present value on the Treasury zero-coupon curve and the Z-spread over it.

Bond statistics describe what a bond yields at its market price and how its price responds to a change in yields. They cover US Treasuries, priced daily by the U.S. Treasury in FedInvest, and US corporate bonds, taken from the holdings of bond ETFs. Without a choice of bonds the statistics are those of the benchmark Treasuries: the note or bond maturing closest to 2, 3, 5, 7, 10, 20 and 30 years after the price date, which is the latest issue of that maturity or one that matures a few months earlier.

The fields are the years to maturity, accrued interest, yield to maturity (compounded twice a year), current yield, Macaulay, modified, effective and dollar duration, DV01 (per 100 of par), convexity, present value and Z-spread.

The sums run over the remaining payment times t in years, with coupons of $$\frac{100 \cdot \text{Coupon}}{2}$$ and the principal repaid with the last coupon. The formula for the bond statistics is as follows:

$$
\text{PV}_{t} = \frac{\text{Cash Flow}_{t}}{\left(1 + \frac{\text{YTM}}{2}\right)^{2 \cdot t}}
$$

$$
\text{Dirty Price} = \sum \text{PV}_{t}
$$

$$
\text{Macaulay Duration} = \frac{\sum \left(t \cdot \text{PV}_{t}\right)}{\text{Dirty Price}}
$$

$$
\text{Effective Duration} = \frac{\text{Dirty Price}(\text{YTM} - 0.01) - \text{Dirty Price}(\text{YTM} + 0.01)}{2 \cdot \text{Dirty Price} \cdot 0.01}
$$

$$
\text{DV}_{01} = \frac{\text{Price}(\text{YTM} - 0.0001) - \text{Price}(\text{YTM} + 0.0001)}{2}
$$

$$
\text{Convexity} = \frac{\text{Dirty Price}(\text{YTM} + 0.0001) + \text{Dirty Price}(\text{YTM} - 0.0001) - 2 \cdot \text{Dirty Price}}{\text{Dirty Price} \cdot 0.0001^{2}}
$$

$$
\text{Price} = \sum \left(\frac{\text{Cash Flow}_{t}}{\left(1 + \frac{\text{Spot Rate}_{t} + \text{Z Spread}}{2}\right)^{2 \cdot t}}\right) - \text{Accrued Interest}
$$

Where the Dirty Price is the Price plus the Accrued Interest, the Z Spread is the spread that solves the equation of the Price and $$\text{DV}_{01}$$ is the DV01. The Present Value is the right-hand side of that equation with a Z Spread of 0, and the Current Yield is the annual coupon divided by the price, the Modified Duration Macaulay's duration divided by 1 + YTM / 2 and the Dollar Duration the Modified Duration times the Dirty Price, divided by 100. Spot $$\text{Rate}_{t}$$ is the Treasury zero-coupon rate, restated from annual to semi-annual compounding, interpolated linearly between the bills and the half-yearly coupon dates of the bootstrap, on which every par bond of the par yield curve prices at par.

TIPS are priced on their inflation-adjusted principal, so their yield is a real yield and they have no present value or Z-spread on the nominal curve.

**Also known as:** bond data, fixed income statistics, bond analytics.

**References:**

- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.convexity](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [BondFunctions.zSpread](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, a list or a
comma-separated string. Treasuries (CUSIPs starting with 912) come from
FedInvest, other bonds from the bond ETF holdings. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple", to select its bonds from the bond ETF holdings. Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs whose holdings to select
bonds from, see the bond universe. Defaults to None, which reads LQD, IGSB
and USHY when bonds other than Treasuries or an issuer are given.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD). The
bond ETF holdings are always the latest. Defaults to None, the latest day
with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond, indexed by CUSIP (Treasuries) or ISIN, with the
Issuer, Security Type, Coupon, Maturity, Price, Price Date and the statistics.

**Notes:**

- Treasuries come from the Treasury's daily FedInvest prices (as in the Treasury securities), corporate bonds
from the holdings of bond ETFs (as in the bond universe). With only a maturity range the statistics are
those of every bill, note and bond maturing within it. Floating rate notes are left out.
- Spot $$\text{Rate}_{t}$$ is the zero-coupon rate of the zero coupon curve and the bill yield that of
the bond equivalent yield.
- For a bond described by its coupon, maturity and yield or price, the bond analytics gives these statistics
(apart from the curve measures, which `bond_model.get_bond_price_from_curve` and `bond_model.get_z_spread`
give).
- Bills pay no coupon and their yield is the bond-equivalent yield, simple interest up to half a year, so their
durations and convexity follow from that pricing: a modified duration of $$\frac{t}{1 + \text{YTM} \cdot t}$$ up to half a year
rather than $$\frac{t}{1 + \frac{\text{YTM}}{2}}$$.
- The fields of the bond statistics:
- Years to Maturity: counted on the bond's actual coupon dates, in actual days
for Treasuries (actual/actual) and on the 30/360 Bond Basis for corporate
bonds; a bill counts its days on the year following the price date (365 or 366 days).
- Accrued Interest: the coupon earned since the previous coupon date.
- Yield to Maturity: the rate that discounts the coupons and principal to the
price plus the accrued interest, compounded twice a year.
- Current Yield: the annual coupon divided by the price.
- Macaulay's Duration: the weighted average time to receive the cash flows.
- Modified Duration: Macaulay's duration divided by 1 + YTM / 2.
- Effective Duration: the price change of a 1% move in the yield up and down.
- Dollar Duration: the modified duration times the full price, divided by 100.
- DV01: the price change, per 100 of par, of a one basis point move in the yield.
- Convexity: the second derivative of the price to the yield, divided by the price.
- Present Value: the clean price of the cash flows discounted with the Treasury
zero-coupon curve of the price date.
- Z-Spread: the spread over that zero-coupon curve that prices the bond at its
market price.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

statistics = fixedincome.collect_bond_statistics(date="2026-11-05")

statistics.iloc[[0, 2, 4, 6]].loc[:, "Maturity":].T
```

Which returns:

|                     | 91282CRU7   | 91282CRT0   | 91282CRF0   | 912810UW6   |
|:--------------------|:------------|:------------|:------------|:------------|
| Maturity            | 2028-10-31  | 2031-10-31  | 2036-08-15  | 2056-08-15  |
| Price               | 100.3125    | 100.6875    | 98.4375     | 98.125      |
| Price Date          | 2026-11-05  | 2026-11-05  | 2026-11-05  | 2026-11-05  |
| Years to Maturity   | 1.9862      | 4.9862      | 9.7772      | 29.7772     |
| Accrued Interest    | 0.0639      | 0.0656      | 1.0306      | 1.142       |
| Yield to Maturity   | 0.0446      | 0.0459      | 0.0483      | 0.0525      |
| Current Yield       | 0.0461      | 0.0472      | 0.047       | 0.0522      |
| Macaulay's Duration | 1.9195      | 4.4973      | 7.8771      | 15.2706     |
| Modified Duration   | 1.8777      | 4.3963      | 7.6914      | 14.8801     |
| Effective Duration  | 1.8779      | 4.3985      | 7.7036      | 15.0246     |
| Dollar Duration     | 1.8847      | 4.4294      | 7.6505      | 14.7715     |
| DV01                | 0.0188      | 0.0443      | 0.0765      | 0.1477      |
| Convexity           | 4.5145      | 22.7527     | 71.6857     | 333.2043    |
| Present Value       | 100.3147    | 100.7083    | 98.4039     | 98.098      |
| Z-Spread            | 0.0         | 0.0         | 0.0         | 0.0         |

---

## get_present_value
Calculate the present value of individual bonds: what their coupons and principal are worth when discounted with the Treasury zero-coupon curve of the price date, next to the price they trade at.

The present value of a bond is what its coupons and principal are worth when each is discounted at the Treasury zero-coupon rate of its own payment date. For a Treasury the present value and the market price differ by how far the issue trades off the curve. For a corporate bond the present value is the price it would have without any credit or liquidity risk, and the gap with its price is what the Z-spread measures. It answers what a bond is worth on the risk-free curve, the starting point for asking why it trades where it does.

The present value is the clean price: the remaining coupons and the face value discounted on the Treasury zero-coupon curve, less the accrued interest. The formula for the present value is as follows:

$$
\text{Dirty Price} = \sum_{i=1}^{n} \frac{C}{\left(1 + \frac{s(t_{i})}{2}\right)^{2 \cdot t_{i}}} + \frac{F}{\left(1 + \frac{s(t_{n})}{2}\right)^{2 \cdot t_{n}}}
$$

$$
\text{Accrued Interest} = C \cdot a
$$

$$
\text{Present Value} = \text{Dirty Price} - \text{Accrued Interest}
$$

Where C is the half-yearly coupon (100 * coupon / 2), F the face value of 100, n the number of remaining coupons, $$t_{i}$$ the time of the i-th payment in years on the bond's coupon dates, a the elapsed fraction of the current coupon period (0 on a coupon date) and $$s_{t}$$ the zero-coupon rate at t years from the zero coupon curve on the price date, on semi-annual compounding.

A corporate bond trades below its present value, as investors want compensation for default and illiquidity; the larger the gap, the more the market charges for the issuer's risk. A Treasury that trades above its present value is in demand (often the most recently auctioned issue, or one that is cheap to deliver into a futures contract), one that trades below it is cheap against the curve, which relative value traders look for. Compare the present value with the price shown next to it, and the gap across bonds of the same issuer.

**Also known as:** PV, theoretical price.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- library | Referenced against QuantLib's [DiscountingBondEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_discounting_bond_engine.html){:target="_blank"}
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and Present Value (per 100 of par).

**Notes:**

- The bonds are selected as in the bond statistics: Treasuries by CUSIP from FedInvest, other bonds from
the bond ETF holdings and, without bonds or an issuer, the benchmark Treasuries.
- To price terms of your own, use `bond_model.get_bond_price` (at one yield) or
`bond_model.get_bond_price_from_curve` (on a curve).
- Related measures: the Z-spread.
- The zero-coupon rates are restated from annual to semi-annual compounding and interpolated linearly between
the bills and the half-yearly coupon dates of the bootstrap. Each payment is discounted at its own rate rather
than at one yield, so the price reflects the shape of the curve. TIPS are left out, since their
inflation-linked payments can't be discounted on the nominal curve.
- The present value depends on the curve: the zero-coupon curve is bootstrapped from par yields of the most
recently auctioned Treasuries and interpolated between them, so a bond whose payments fall between nodes is
valued with interpolated rates, and small differences of a few cents per 100 can come from the curve rather
than from the bond. Calls, puts and sinking funds are ignored, so a callable bond's present value is that of a
bond that runs to maturity, too high when the call is likely. The yield to maturity, the Z-spread and the
duration of the same module build on the same cash flows.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

present_values = fixedincome.get_present_value(date="2026-11-05")

present_values[["Coupon", "Maturity", "Price", "Present Value"]]
```

Which returns:

|           |   Coupon | Maturity   |    Price |   Present Value |
|:----------|---------:|:-----------|---------:|----------------:|
| 91282CRU7 |   0.0462 | 2028-10-31 | 100.312  |        100.315  |
| 91282CLR0 |   0.0412 | 2029-10-31 |  98.875  |         98.8812 |
| 91282CRT0 |   0.0475 | 2031-10-31 | 100.688  |        100.708  |
| 91282CRV5 |   0.0488 | 2033-10-31 | 101.062  |        101.04   |
| 91282CRF0 |   0.0462 | 2036-08-15 |  98.4375 |         98.4039 |
| 912810RU4 |   0.0288 | 2046-11-15 |  70.0312 |         69.9481 |
| 912810UW6 |   0.0512 | 2056-08-15 |  98.125  |         98.098  |

---

## get_duration
Calculate the duration of individual bonds at their yield to maturity: how sensitive the price of each bond is to a change in its yield, or how long on average its cash flows take to arrive.

Duration sums up the interest rate risk of a bond in one number. A bond's price is the present value of its coupons and principal, so when yields rise the price falls, and it falls further the later the cash flows arrive. Duration measures that lateness, or equivalently the sensitivity of the price to the yield, which makes bonds with different coupons and maturities comparable and lets a portfolio's interest rate risk be added up and hedged. All duration measures here are taken at the bond's yield to maturity, the one rate that discounts its cash flows to its market price, compounded twice a year (the bond-equivalent yield the Treasury and US corporate bond markets quote). Every duration is a first-order measure: it treats the price-yield relation as a straight line, so it understates the price for large yield moves in either direction, which convexity corrects, and it assumes the cash flows are fixed.

The Macaulay Duration is the weighted average time until the bond's cash flows arrive, each weighted by its present value as a share of the price. Macaulay (1938) introduced it to compare the length of bonds with different coupons, as the maturity alone ignores that a high coupon returns much of the money early.

The formula for the Macaulay Duration starts by discounting every remaining cash flow $$\text{CF}_{t}$$, paid t years from today, at the yield to maturity YTM, compounded twice a year:

$$
\text{PV}_{t} = \frac{\text{CF}_{t}}{\left(1 + \frac{\text{YTM}}{2}\right)^{2 \cdot t}}
$$

These present values add up to the dirty price, the market price plus the accrued interest:

$$
\text{Dirty Price} = \sum \text{PV}_{t}
$$

The Macaulay Duration is then the average payment time t, weighted by each cash flow's share of that price:

$$
\text{Macaulay Duration} = \frac{\sum \left(t \cdot \text{PV}_{t}\right)}{\text{Dirty Price}}
$$

Where the cash flows $$\text{CF}_{t}$$ are the coupons, 100 times the annual coupon rate divided by 2 per half year, and the principal of 100 repaid with the last coupon, on the bond's actual coupon dates. It is measured in years and never exceeds the maturity: a zero-coupon bond's Macaulay Duration equals its maturity, and the higher the coupon, the shorter the duration.

A Macaulay Duration of 8 means the cash flows arrive on average 8 years out. The higher it is, the more the price moves with the yield (the Modified Duration measures by how much), and a higher coupon shortens it. It is also the holding period over which a parallel shift in yields leaves the bond's return about unchanged, which is why it is the target of immunisation.

The Modified Duration is the percentage change in the bond's price for a change in its yield. Hicks (1939) showed that the elasticity of the price with respect to one plus the yield equals the Macaulay Duration; dividing that by one plus the per-period yield gives the derivative with respect to the yield itself, which turns the Macaulay Duration from a time into a price sensitivity.

The formula for the Modified Duration divides the Macaulay Duration, the present-value weighted average time until the cash flows arrive, by one plus the per-period yield, the yield to maturity YTM, compounded twice a year, divided by the two coupon periods of a year:

$$
\text{Modified Duration} = \frac{\text{Macaulay Duration}}{1 + \frac{\text{YTM}}{2}}
$$

This equals minus the derivative of the dirty price with respect to the yield, divided by the dirty price. Modified duration is the first estimate of interest rate risk: a Modified Duration of 7 means the price falls by about 7% if the yield rises by one percentage point, and rises by about as much if it falls. The estimate worsens for larger moves, and it holds only for a bond whose cash flows do not change with the yield.

The Effective Duration measures the same percentage sensitivity by repricing the bond with its yield shifted down and up, rather than from the formula of a fixed set of cash flows (Fabozzi, 2007). Here the bond's own fixed cash flows are repriced at the shifted yield to maturity. For a bond whose cash flows depend on rates, such as a callable bond or a mortgage-backed security, the effective duration is instead found by repricing with a model of the embedded option, which this measure does not include.

The formula for the Effective Duration is as follows:

$$
\text{Effective Duration} = \frac{\text{Dirty Price}(\text{YTM} - 0.01) - \text{Dirty Price}(\text{YTM} + 0.01)}{2 \cdot \text{Dirty Price} \cdot 0.01}
$$

Where Dirty Price is the price plus the accrued interest, Dirty Price(YTM - 0.01) and Dirty Price(YTM + 0.01) the dirty prices with the yield to maturity YTM, compounded twice a year, lowered and raised by one percentage point, and 0.01 that shift. Shifting the yield in both directions cancels most of the curvature of the price-yield relation, so for a bond with fixed cash flows the Effective Duration lies close to the Modified Duration; the gap grows with the convexity of the bond. It reads the same way: an Effective Duration of 7 means a price change of about 7% for a one percentage point move in the yield.

The Dollar Duration is the price change, in currency per 100 of face value, for a one percentage point change in the yield (Fabozzi, 2007). Where the other measures are percentages of the price, it is an amount, so the Dollar Durations of positions add up to the interest rate risk of a portfolio and size a hedge.

The formula for the Dollar Duration is as follows:

$$
\text{Dollar Duration} = \frac{\text{Modified Duration} \cdot \text{Dirty Price}}{100}
$$

Where the Modified Duration is the percentage price change for a change in the yield to maturity, compounded twice a year, and the Dirty Price the price plus the accrued interest per 100 of face value. A Dollar Duration of 7 means the price of 100 of face value changes by about 7 for a one percentage point move in the yield; one hundredth of it is the price value of a basis point (PVBP), close to the DV01. Like the Modified Duration it is a first-order estimate that worsens for larger moves.

**Also known as:**

- Macaulay Duration: Macaulay's duration, weighted average time to cash flows
- Modified Duration: adjusted duration, volatility of a bond
- Effective Duration: approximate modified duration
- Dollar Duration: money duration

**References:**

- paper | Macaulay Duration: Macaulay, F.R. (1938). "Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States Since 1856." National Bureau of Economic Research.
- paper | Modified Duration: Hicks, J.R. (1939). "Value and Capital." Oxford University Press.
- paper | Effective Duration, Dollar Duration: Fabozzi, F.J. (2007). "Fixed Income Analysis." 2nd edition, CFA Institute Investment Series, Wiley.
- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"} (Modified Duration, Macaulay Duration)

**Args:**

- <u>method (str, optional):</u> The duration measure. Options are: "modified" (Modified Duration, the
percentage sensitivity), "macaulay" (Macaulay Duration, the weighted average time),
"effective" (Effective Duration, from repricing at shifted yields), "dollar" (Dollar Duration,
per 100 of face value). Defaults to "modified".
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and the duration (in years, or per 100 of par for the dollar
duration).

**Notes:**

- The bonds are selected as in the bond statistics, and the yield to maturity is that of
the yield to maturity, compounded twice a year. The time t of each cash flow is in years on the bond's
actual coupon dates.
- A Treasury bill pays once, at maturity, and is priced on its bond-equivalent yield, simple interest up to
half a year, rather than as a semi-annual bond: its Macaulay Duration is its maturity t (days to maturity
divided by the 365 or 366 days following the price date) and its Modified
Duration $$\frac{t}{1 + \text{YTM} \cdot t}$$ up to half a year.
- The Macaulay Duration is returned in the column "Macaulay's Duration".
- The Effective Duration shifts the yield to maturity by 0.01 down and up. It reprices the fixed cash flows,
so for a callable bond it does not include the embedded option, which needs a model that values the option.
- The convexity is the second-order correction; the DV01 is part of
the bond statistics. For a bond described by its terms, use the bond analytics.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

durations = fixedincome.get_duration(date="2026-11-05")

durations[["Security Type", "Coupon", "Maturity", "Price", "Modified Duration"]]
```

Which returns:

|           | Security Type   |   Coupon | Maturity   |    Price |   Modified Duration |
|:----------|:----------------|---------:|:-----------|---------:|--------------------:|
| 91282CRU7 | Note            |   0.0462 | 2028-10-31 | 100.312  |              1.8777 |
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875  |              2.7748 |
| 91282CRT0 | Note            |   0.0475 | 2031-10-31 | 100.688  |              4.3963 |
| 91282CRV5 | Note            |   0.0488 | 2033-10-31 | 101.062  |              5.8687 |
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 |  98.4375 |              7.6914 |
| 912810RU4 | Bond            |   0.0288 | 2046-11-15 |  70.0312 |             13.6289 |
| 912810UW6 | Bond            |   0.0512 | 2056-08-15 |  98.125  |             14.8801 |

---

## get_convexity
Calculate the convexity of individual bonds at their yield to maturity: how much the duration of each bond changes with its yield, the curvature of the price-yield relation that duration leaves out.

Convexity is the second-order measure of a bond's interest rate risk. Duration treats the relation between the price and the yield as a straight line, while the true relation curves upwards: when yields fall the price rises by more than duration predicts, and when yields rise it falls by less. Convexity measures that curvature, so a bond with more convexity gains more and loses less for the same move in yields, and the duration of a portfolio holds over a wider range of yields. Redington (1952) made it the second condition of immunisation: assets whose convexity exceeds that of the liabilities they match keep their surplus for a small parallel shift in either direction. Convexity grows with the maturity and is larger for low coupons and low yields, as more of the value sits in distant cash flows.

The convexity is measured at the bond's yield to maturity, compounded twice a year, by repricing the bond one basis point below and above it, which is the effective convexity of Fabozzi (2007) and equals the second derivative of the price to the yield divided by the price for a bond with fixed cash flows. The formula is as follows:

$$
\text{Convexity} = \frac{\text{Dirty Price}(\text{YTM} + 0.0001) + \text{Dirty Price}(\text{YTM} - 0.0001) - 2 \cdot \text{Dirty Price}}{\text{Dirty Price} \cdot 0.0001^{2}}
$$

Where Dirty Price is the market price plus the accrued interest per 100 of face value and Dirty Price(YTM + 0.0001) and Dirty Price(YTM - 0.0001) the dirty prices with the yield to maturity YTM raised and lowered by one basis point. It is the second term of the Taylor estimate of the price change for a change $$\Delta y$$ in the yield:

$$
\text{Price Change} = -\text{Modified Duration} \cdot \Delta y + 0.5 \cdot \text{Convexity} \cdot \Delta y^{2}
$$

A Convexity of 80 adds $$0.5 \cdot 80 \cdot 0.01^{2} = 0.4$$% to the price change of a one percentage point move in either direction, on top of what the Modified Duration gives.

**Also known as:** bond convexity, effective convexity, second-order price sensitivity.

**References:**

- paper | Redington, F.M. (1952). "Review of the Principles of Life-office Valuations." Journal of the Institute of Actuaries, 78(3), 286-340.
- paper | Fabozzi, F.J. (2007). "Fixed Income Analysis." 2nd edition, CFA Institute Investment Series, Wiley.
- library | Referenced against QuantLib's [BondFunctions.convexity](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and Convexity (in years squared).

**Notes:**

- The bonds are selected as in the bond statistics, and the yield to maturity is that of
the yield to maturity, compounded twice a year.
- A Treasury bill pays once, at maturity, and is priced on its bond-equivalent yield, simple interest up to
half a year, so its convexity follows from that pricing: $$\frac{2 \cdot t^{2}}{(1 + \text{YTM} \cdot t)^{2}}$$ up to half a year.
- The convexity agrees with QuantLib's analytical BondFunctions.convexity to within about 1e-5 of its value;
the difference is that of the one basis point repricing.
- Related measures: the duration, the Taylor price change. For a bond described by its coupon, maturity and
yield or price, use the bond analytics.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

convexity = fixedincome.get_convexity(date="2026-11-05")

convexity[["Security Type", "Coupon", "Maturity", "Price", "Convexity"]]
```

Which returns:

|           | Security Type   |   Coupon | Maturity   |    Price |   Convexity |
|:----------|:----------------|---------:|:-----------|---------:|------------:|
| 91282CRU7 | Note            |   0.0462 | 2028-10-31 | 100.312  |      4.5145 |
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875  |      9.2977 |
| 91282CRT0 | Note            |   0.0475 | 2031-10-31 | 100.688  |     22.7527 |
| 91282CRV5 | Note            |   0.0488 | 2033-10-31 | 101.062  |     40.7069 |
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 |  98.4375 |     71.6857 |
| 912810RU4 | Bond            |   0.0288 | 2046-11-15 |  70.0312 |    241.459  |
| 912810UW6 | Bond            |   0.0512 | 2056-08-15 |  98.125  |    333.204  |

---

## get_yield_to_maturity
Calculate the yield to maturity of individual bonds from their market price: the internal rate of return of the bond, the discount rate that equates the present value of the bond's cash flows to its price.

The yield to maturity (YTM) is the internal rate of return of a bond: the one discount rate that equates the present value of its coupons and principal to the price an investor pays. It is the return of a bond bought at this price and held to maturity, if every coupon is reinvested at the same yield and the issuer pays in full. The yield is a nominal annual rate compounded twice a year (bond-equivalent), as the Treasury and US corporate bond markets quote it.

The formula for the yield to maturity is as follows, solved for YTM:

$$
\text{Price} + C \cdot a = \sum_{i=1}^{n} \frac{C}{\left(1 + \frac{\text{YTM}}{2}\right)^{2 \cdot t_{i}}} + \frac{F}{\left(1 + \frac{\text{YTM}}{2}\right)^{2 \cdot t_{n}}}
$$

Where C is the half-yearly coupon (100 * coupon / 2), F the face value of 100, n the number of remaining coupons, $$t_{i}$$ the time of the i-th payment in years on the bond's coupon dates and a the elapsed fraction of the current coupon period (0 on a coupon date). The elapsed fraction is counted in actual days for Treasuries (actual/actual) and on the 30/360 Bond Basis for corporate bonds.

The yield to maturity puts bonds of different prices and coupons on one rate, but it is one average rate for all cash flows: bonds with the same maturity but different coupons have different yields even when both are priced in line with the same spot curve, which the Z-spread accounts for. For callable bonds the yield to worst is quoted instead.

**Also known as:** YTM, bond return to maturity, redemption yield.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- library | Referenced against QuantLib's [BondFunctions.yield](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and Yield to Maturity (decimal).

**Notes:**

- The yield is solved with the secant method. For a bill it is the bond-equivalent yield of its discount price
(as in the bond equivalent yield), for TIPS the real yield.
- The bonds are selected as in the bond statistics. For a bond described by its terms, use
the bond analytics with a price, and for the yield to worst of a call schedule
`bond_model.get_yield_to_worst`.
- Related measures: the Z-spread.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

yields = fixedincome.get_yield_to_maturity(date="2026-11-05")

yields[["Security Type", "Coupon", "Maturity", "Price", "Yield to Maturity"]]
```

Which returns:

| Bond      | Security Type   |   Coupon | Maturity   |    Price |   Yield to Maturity |
|:----------|:----------------|---------:|:-----------|---------:|--------------------:|
| 91282CRU7 | Note            |   0.0462 | 2028-10-31 | 100.312  |              0.0446 |
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875  |              0.0453 |
| 91282CRT0 | Note            |   0.0475 | 2031-10-31 | 100.688  |              0.0459 |
| 91282CRV5 | Note            |   0.0488 | 2033-10-31 | 101.062  |              0.0469 |
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 |  98.4375 |              0.0483 |
| 912810RU4 | Bond            |   0.0288 | 2046-11-15 |  70.0312 |              0.0533 |
| 912810UW6 | Bond            |   0.0512 | 2056-08-15 |  98.125  |              0.0525 |

---

## get_z_spread
Calculate the zero-volatility spread (Z-spread) of individual bonds over the Treasury zero-coupon curve: the constant spread that, when added uniformly to every point of the curve, makes the present value of the bond's cash flows equal to its price.

The zero-volatility spread (Z-spread) is the constant spread that, added to every point of the Treasury zero-coupon curve, discounts a bond's cash flows to its price. Unlike a simple yield spread (the bond's yield to maturity minus a Treasury yield of the same maturity, the G-spread), it is measured against the entire curve rather than a single point, so it discounts every cash flow at the rate of its own maturity. For a Treasury it shows how far the issue trades off the curve.

The formula for the Z-spread is as follows, solved for the Z-Spread with the secant method:

$$
\text{Price} = \sum \left(\frac{\text{Cash Flow}_{t}}{\left(1 + \frac{\text{Spot Rate}_{t} + \text{Z Spread}}{2}\right)^{2 \cdot t}}\right) - \text{Accrued Interest}
$$

Where each coupon is $$\frac{100 \cdot \text{Coupon}}{2}$$, the principal is repaid with the last coupon, t is each remaining payment time in years on the bond's actual coupon dates and Spot $$\text{Rate}_{t}$$ is the Treasury zero-coupon rate of the price date, restated from annual to semi-annual compounding, interpolated linearly between the bills and the half-yearly coupon dates of the bootstrap and held flat beyond its first and last maturity.

For a bond with an embedded option the Z-spread includes the option's value, which an option-adjusted spread removes. TIPS have no Z-spread on the nominal curve.

**Also known as:** zero-volatility spread, static spread.

**References:**

- library | Shares similar logic as QuantLib's [BondFunctions.zSpread](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and Z-Spread (decimal, compounded twice a year).

**Notes:**

- The G-spread is part of the bond universe and Spot $$\text{Rate}_{t}$$ the zero-coupon rate of the zero coupon curve.
- The bonds are selected as in the bond statistics. For terms of your own, use `bond_model.get_z_spread`.
- The ICE BofA option-adjusted spreads of bond indices are in the ICE BofA option-adjusted spread, and
`short_rate_model.get_option_adjusted_spread` calculates one for a call schedule of your own.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(api_key="FINANCIAL_MODELING_PREP_KEY")

z_spreads = fixedincome.get_z_spread(
    issuer="Apple", maturity_start="2030-01-01", maturity_end="2035-12-31"
)

z_spreads[["Issuer", "Coupon", "Maturity", "Price", "Price Date", "Z-Spread"]]
```

Which returns:

|              | Issuer    |   Coupon | Maturity   |   Price | Price Date   |   Z-Spread |
|:-------------|:----------|---------:|:-----------|--------:|:-------------|-----------:|
| US037833EU05 | APPLE INC |   0.0415 | 2030-05-10 |  97.47  | 2026-11-20   |     0.0029 |
| US037833DU14 | APPLE INC |   0.0165 | 2030-05-11 |  89.625 | 2026-11-20   |     0.0027 |
| US037833EZ91 | APPLE INC |   0.042  | 2030-05-12 |  97.865 | 2026-11-20   |     0.0021 |
| US037833DY36 | APPLE INC |   0.0125 | 2030-08-20 |  87.44  | 2026-11-20   |     0.0029 |
| US037833ED89 | APPLE INC |   0.0165 | 2031-02-08 |  87.36  | 2026-11-20   |     0.0032 |
| US037833EJ59 | APPLE INC |   0.017  | 2031-08-05 |  86.265 | 2026-11-20   |     0.0031 |
| US037833FG02 | APPLE INC |   0.049  | 2031-11-09 |  99.495 | 2026-11-20   |     0.0031 |
| US037833FA32 | APPLE INC |   0.045  | 2032-05-12 |  97.5   | 2026-11-20   |     0.003  |
| US037833EP10 | APPLE INC |   0.0335 | 2032-08-08 |  91.8   | 2026-11-20   |     0.0027 |
| US037833EV87 | APPLE INC |   0.043  | 2033-05-10 |  95.59  | 2026-11-20   |     0.0033 |
| US037833FH84 | APPLE INC |   0.051  | 2033-11-09 |  98.93  | 2026-11-20   |     0.0049 |
| US037833FB15 | APPLE INC |   0.0475 | 2035-05-12 |  96.88  | 2026-11-20   |     0.0035 |

---

## get_key_rate_duration
Calculate the key rate durations of individual bonds on the Treasury zero-coupon curve: the price sensitivity to a shock at a single maturity ("key rate") of the curve while every other point is held fixed.

Key rate durations measure the price sensitivity of a bond to a shock at a single maturity ("key rate") of the zero-coupon curve while every other point is held fixed. Whereas the effective duration assumes the entire curve shifts in parallel, key rate durations show which segment of the curve a bond's price is exposed to. Because cash flows are discounted using linear interpolation between the curve's maturities, a shock at an inner maturity tapers off towards its neighbours and has no effect beyond them. The curve is held flat beyond its first and last maturities, so a shock at the first maturity moves every cash flow paid before it in full (and a shock at the last maturity every cash flow paid after it).

The formula for the key rate duration is as follows:

$$
\text{Dirty Price} = \sum \left(\frac{\text{Cash Flow}_{t}}{\left(1 + \frac{\text{Spot Rate}_{t}}{2}\right)^{2 \cdot t}}\right)
$$

$$
\text{Key Rate Duration} = -\frac{\text{Dirty Price}(\text{Key Rate} + \Delta y) - \text{Dirty Price}(\text{Key Rate} - \Delta y)}{2 \cdot \text{Dirty Price} \cdot \Delta y}
$$

Where each coupon is $$\frac{100 \cdot \text{Coupon}}{2}$$, the principal is repaid with the last coupon, t is each remaining payment time in years on the bond's actual coupon dates, Spot $$\text{Rate}_{t}$$ is the Treasury zero-coupon rate of the price date, restated from annual to semi-annual compounding and interpolated linearly between the maturities the Treasury quotes (the key rates), and $$\Delta y$$ is the shock applied to the key rate only.

Summing the key rate durations across every maturity of the curve approximately reproduces the bond's effective (parallel-shift) duration on the curve. A barbell and a bullet with the same duration have very different key rate profiles and react differently when the curve steepens or flattens, which is why key rate durations are hedged with instruments at each key maturity. The profile also depends on which maturities the curve contains: the same bond shows different key rate durations on a curve with more or fewer points.

**Also known as:** partial duration, rate-specific duration, curve risk.

**References:**

- paper | Ho, T.S.Y. (1992). "Key Rate Durations: Measures of Interest Rate Risks." The Journal of Fixed Income, 2(2), 29-44.
- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>key_rate_maturity (float &#124; str &#124; list &#124; None, optional):</u> The maturities of the Treasury
curve to shock, in years or as labels such as '2Y' (one of the curve's maturities:
1M, 1.5M, 2M, 3M, 4M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y and 30Y). Defaults to None,
which shocks every maturity of the curve.
- <u>yield_change (float, optional):</u> The shock to each key rate (decimal). Defaults to 0.0001.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and a key rate duration per key rate maturity (in years).

**Notes:**

- The shock $$\Delta y$$ is 1 basis point by default, and Spot $$\text{Rate}_{t}$$ is the zero-coupon rate of
the zero coupon curve.
- The bonds are selected as in the bond statistics; TIPS have no key rate durations on the nominal curve.
For terms or a curve of your own, use `bond_model.get_key_rate_duration`.
- Related measures: the duration (the effective duration), the bucketed delta.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

key_rates = fixedincome.get_key_rate_duration(
    key_rate_maturity=["2Y", "5Y", "10Y", "30Y"], date="2026-11-05"
)

key_rates[["Coupon", "Maturity", "2Y", "5Y", "10Y", "30Y"]]
```

Which returns:

|           |   Coupon | Maturity   |     2Y |     5Y |    10Y |    30Y |
|:----------|---------:|:-----------|-------:|-------:|-------:|-------:|
| 91282CRU7 |   0.0462 | 2028-10-31 | 1.8043 | 0      | 0      | 0      |
| 91282CLR0 |   0.0412 | 2029-10-31 | 0.1101 | 0      | 0      | 0      |
| 91282CRT0 |   0.0475 | 2031-10-31 | 0.0842 | 4.0372 | 0      | 0      |
| 91282CRV5 |   0.0488 | 2033-10-31 | 0.0861 | 0.4068 | 0      | 0      |
| 91282CRF0 |   0.0462 | 2036-08-15 | 0.083  | 0.3598 | 5.9559 | 0      |
| 912810RU4 |   0.0288 | 2046-11-15 | 0.072  | 0.3122 | 1.6649 | 0.0255 |
| 912810UW6 |   0.0512 | 2056-08-15 | 0.0922 | 0.3998 | 2.1327 | 7.5183 |

---

## get_bucketed_delta
Calculate the bucketed delta of individual bonds on the Treasury curve: the change in each bond's present value, per 100 of par, when one maturity of the curve rises by a basis point, for every maturity the Treasury quotes.

The bucketed delta of a bond is the change in its present value when one maturity of the curve rises by a basis point, one bucket at a time. Where key rate durations shock a zero-coupon rate with a tent around it, these deltas move the par yields of the quoted maturities or the forward rates between them.

For the par-rate delta one par yield of the Treasury par curve rises by a basis point and the zero-coupon curve is bootstrapped again, so the deltas are the sensitivities to the notes and bonds of each maturity: a par bond maturing at a quoted maturity has a delta to that maturity only. They follow from the chain rule through the par-to-zero Jacobian of the bootstrap:

$$
\text{PV} = \text{SUM}\left(\text{CF}_{t} \cdot (1 + \text{Zero Rate}_{t})^{-t}\right)
$$

$$
\text{Par Rate} \;\Delta(i) = \sum_{j}\left(\frac{\frac{\text{dPV}}{\text{dZero Rate}(j)} \cdot \text{dZero Rate}(j)}{\text{dPar Yield}(i)}\right) \cdot 0.0001
$$

For the forward-rate $$\delta$$ the continuously compounded instantaneous forward rate between two neighbouring quoted maturities rises by a basis point, which moves every discount factor beyond it as well:

$$
\text{Forward Rate Delta}(i) = \text{SUM}\left(\text{CF}_{t} \cdot (1 + \text{Zero Rate}_{t})^{-t} \cdot -\text{Overlap}(t, i)\right) \cdot 0.0001
$$

Where $$\text{CF}_{t}$$ are the bond's coupons ($$\frac{100 \cdot \text{Coupon}}{2}$$) and principal on its actual coupon dates, Zero $$\text{Rate}_{t}$$ is the Treasury zero-coupon curve of the price date (annually compounded, bootstrapped from the par yields with the zero rate of every coupon date and interpolated linearly), and $$\text{Overlap}(t, i)$$ is the part of the bucket of maturity i (from the previous quoted maturity to i, the first from today and the last without an end) before t. The par yields are bond-equivalent yields, compounded twice a year beyond a year.

The deltas are per +1 basis point, in dollars per 100 of par, negative for a long position. Summed over the maturities they give the change for a parallel shift of the par curve (par) or of the continuously compounded zero rates (forward).

**Also known as:** bucketed PV01, par-rate risk, forward-rate risk, DV01 ladder, partial DV01.

**References:**

- library | Shares similar logic as rateslib's [Solver.delta](https://rateslib.com/py/en/3.0.x/api/rateslib.solver.Solver.html#rateslib.solver.Solver.delta){:target="_blank"} (par)
- library | Shares similar logic as FinancePy's [par_rate_risk_report](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/market/curves/ibor_curve_risk_engine.py#L25){:target="_blank"} (par)
- library | Shares similar logic as FinancePy's [forward_rate_risk_report](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/market/curves/ibor_curve_risk_engine.py#L84){:target="_blank"} (forward)

**Args:**

- <u>method (Literal["par", "forward"], optional):</u> The delta. Options are: "par" (the par-rate
delta), "forward" (the forward-rate delta). Defaults to "par".
- <u>bump (float, optional):</u> The move of a rate up and down in the differences (decimal).
Defaults to 0.0001.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and a delta per maturity of the Treasury curve.

**Notes:**

- The bump of the differences is 1 basis point by default; the deltas are always per +1 basis point.
- The zero-coupon curve is calculated as in the zero coupon curve. The par-rate delta is that of
`curve_risk_model.get_par_rate_delta`, the forward-rate delta that of `curve_risk_model.get_forward_rate_delta`.
- The bonds are discounted on the Treasury curve without a spread and selected as in the bond statistics;
TIPS have no delta on the nominal curve. For cash flows or a curve of your own, use `curve_risk_model`.
- Related measures: the key rate duration.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

deltas = fixedincome.get_bucketed_delta(date="2026-11-05")

deltas[["Maturity", "2Y", "3Y", "5Y", "7Y", "10Y", "20Y", "30Y"]]
```

Which returns:

|           | Maturity   |      2Y |      3Y |      5Y |      7Y |     10Y |     20Y |     30Y |
|:----------|:-----------|--------:|--------:|--------:|--------:|--------:|--------:|--------:|
| 91282CRU7 | 2028-10-31 | -0.0186 |  0      |  0      |  0      |  0      |  0      |  0      |
| 91282CLR0 | 2029-10-31 | -0.0003 | -0.0272 |  0      |  0      |  0      |  0      |  0      |
| 91282CRT0 | 2031-10-31 |  0      | -0.0004 | -0.044  |  0      |  0      |  0      |  0      |
| 91282CRV5 | 2033-10-31 |  0      | -0.0001 | -0.0005 | -0.0589 |  0      |  0      |  0      |
| 91282CRF0 | 2036-08-15 |  0      |  0.0001 |  0.0001 | -0.0054 | -0.0718 |  0      |  0      |
| 912810RU4 | 2046-11-15 |  0.0002 |  0.0005 |  0.001  |  0.0019 |  0.0097 | -0.1131 | -0.0003 |
| 912810UW6 | 2056-08-15 |  0      |  0      |  0      |  0.0001 |  0.0003 | -0.0024 | -0.1471 |

---

## get_rate_shift_ladder
Calculate the parallel shift ladder of individual bonds on the Treasury zero-coupon curve: the profit or loss, per 100 of par, when the whole curve shifts up or down by each of a range of amounts, with the bond's delta and gamma to the shift.

A parallel shift ladder shows the profit or loss of a bond when the whole zero-coupon curve shifts up or down by each of a range of amounts. Where duration and convexity extrapolate from today's curve, the ladder reprices the bond at every shift, so it shows the full, asymmetric response to large moves.

The formula for the parallel shift ladder is as follows:

$$
\text{PV}(\text{Shift}) = \sum \left(\text{CF}_{t} \cdot (1 + \text{Zero Rate}_{t} + \text{Shift})^{-t}\right)
$$

$$
\text{PL}(\text{Shift}) = \text{PV}(\text{Shift}) - \text{PV}(0)
$$

$$
\Delta = \frac{\text{PV}(h) - \text{PV}(-h)}{2 \cdot h}
$$

$$
\Gamma = \frac{\text{PV}(h) - 2 \cdot \text{PV}(0) + \text{PV}(-h)}{h^{2}}
$$

Where $$\text{CF}_{t}$$ are the bond's coupons ($$\frac{100 \cdot \text{Coupon}}{2}$$) and principal on its actual coupon dates, Zero $$\text{Rate}_{t}$$ is the Treasury zero-coupon curve of the price date (annually compounded, interpolated linearly), so Shift moves annually compounded zero rates, PL(Shift) is the profit and loss and h is 1 basis point.

Delta and Gamma are per unit of rate, so PL(Shift) ≈ Delta * Shift + 0.5 * Gamma * Shift^2 with Shift as a decimal: a Delta of -700 loses 0.07 for a 1 basis point rise.

**Also known as:** parallel shift report, scenario ladder, PV ladder, dollar gamma.

**References:**

- library | Shares similar logic as FinancePy's [parallel_shift_ladder_report](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/market/curves/ibor_curve_risk_engine.py#L291){:target="_blank"}

**Args:**

- <u>shifts (list[float] &#124; str &#124; None, optional):</u> The parallel shifts (decimals), e.g.
[-0.01, 0.01]; a shift of 0 (today's curve, the P&L of which is 0) and repeated
shifts are left out. Defaults to None, -200, -100, -50, -25, 25, 50, 100 and 200
basis points.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD).
Defaults to None, the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date, the P&L of every shift (labelled in basis points, such as '-100bp')
and the Delta and Gamma.

**Notes:**

- The zero-coupon curve is calculated as in the zero coupon curve.
- The bonds are discounted on the Treasury curve without a spread and selected as in the bond statistics;
TIPS have no ladder on the nominal curve. For cash flows or a curve of your own, and the delta and gamma
at every shift, use `curve_risk_model.get_parallel_shift_ladder`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

ladder = fixedincome.get_rate_shift_ladder(date="2026-11-05")

ladder[["Maturity", "-200bp", "-50bp", "+50bp", "+200bp", "Delta", "Gamma"]]
```

Which returns:

|           | Maturity   |   -200bp |   -50bp |   +50bp |   +200bp |     Delta |     Gamma |
|:----------|:-----------|---------:|--------:|--------:|---------:|----------:|----------:|
| 91282CRU7 | 2028-10-31 |   3.7943 |  0.9284 | -0.9153 |  -3.5854 |  -184.36  |   521.782 |
| 91282CLR0 | 2029-10-31 |   5.5767 |  1.3548 | -1.3296 |  -5.1732 |  -268.428 |  1007.8   |
| 91282CRT0 | 2031-10-31 |   9.1613 |  2.1953 | -2.1354 |  -8.2008 |  -433.002 |  2397.28  |
| 91282CRV5 | 2033-10-31 |  12.4756 |  2.9498 | -2.8448 | -10.791  |  -579.318 |  4200.65  |
| 91282CRF0 | 2036-08-15 |  16.4436 |  3.8178 | -3.6394 | -13.579  |  -745.4   |  7130.76  |
| 912810RU4 | 2046-11-15 |  22.4745 |  4.8882 | -4.4764 | -15.7994 |  -935.114 | 16459.8   |
| 912810UW6 | 2056-08-15 |  35.7437 |  7.4714 | -6.6913 | -22.9696 | -1412.9   | 31157.5   |

---

## get_taylor_price_change
Estimate the percentage change in the price of individual bonds for a change in their yield, using a second-order Taylor series expansion that combines modified duration and convexity.

The duration-convexity approximation estimates how much a bond's price changes for a change in its yield with a second-order Taylor series. Modified duration alone only captures the first-order (linear) relationship between a bond's price and its yield, which understates the price increase for a yield decrease and overstates the price decrease for a yield increase because the true price-yield relationship is curved (convex), not linear. Adding a convexity term corrects for this and produces a substantially more accurate estimate, especially for larger yield changes.

The formula for the price change is as follows:

$$
\text{Modified Duration} = \frac{\frac{\sum \left(t \cdot \text{PV}_{t}\right)}{\text{Dirty Price}}}{1 + \frac{\text{YTM}}{2}}
$$

$$
\text{Convexity} = \frac{\text{Dirty Price}(\text{YTM} + 0.0001) + \text{Dirty Price}(\text{YTM} - 0.0001) - 2 \cdot \text{Dirty Price}}{\text{Dirty Price} \cdot 0.0001^{2}}
$$

$$
\text{Price Change} = -\text{Modified Duration} \cdot \Delta y + 0.5 \cdot \text{Convexity} \cdot \Delta y^{2}
$$

Where YTM is the bond's yield to maturity at its market price, compounded twice a year, Delta y is the yield change and Price Change is the approximate change of the full (dirty) price as a decimal.

The estimate can be compared with what happened. Each Treasury's own change in yield between an earlier day and the price date then sets the yield change, and the realised change of its market price sits next to the estimate:

$$
\text{Yield Change} = \operatorname{YTM}(\text{date}) - \operatorname{YTM}(\text{from\_date})
$$

$$
\text{Price Change} = \text{the Taylor estimate above},\;\; \text{with the modified duration},\;\; \text{convexity and YTM of}\; \text{from\_date} \;\text{and} \;\Delta y = \text{Yield Change}
$$

$$
\text{Realised Price Change} = \frac{\operatorname{Price}(\text{date})}{\operatorname{Price}(\text{from\_date})} - 1,\;\; \text{on the clean FedInvest prices}
$$

The Taylor estimate holds the time to maturity fixed, while the realised change also includes the pull of the price towards par over the period and is measured on the clean price, so the two differ slightly even for a small yield change; over a few days the difference is mostly the approximation itself.

**Also known as:** duration-convexity approximation, second-order price approximation, realised bond price change.

**References:**

- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.convexity](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}

**Args:**

- <u>yield_change (float &#124; None, optional):</u> The change in the yield to maturity (decimal),
negative for a fall. Defaults to None, which is 0.01, or each bond's own yield change
since from_date when that is given.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> CUSIPs or ISINs, see
the bond statistics. Defaults to None.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Part of an issuer's name, such as
"Apple". Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to select bonds from,
see the bond universe. Defaults to None.
- <u>maturity_start (str &#124; None, optional):</u> The earliest maturity (YYYY-MM-DD).
Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> The latest maturity (YYYY-MM-DD). Defaults
to None.
- <u>date (str &#124; None, optional):</u> The day of the Treasury prices (YYYY-MM-DD); a weekend or
holiday uses the business day before it. Defaults to None, the latest day with prices.
- <u>from_date (str &#124; None, optional):</u> The day (YYYY-MM-DD) to measure each Treasury's yield
and price change from, up to `date`; a weekend or holiday uses the business day before
it. Defaults to None, which estimates the price change for yield_change instead.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond with the Issuer, Security Type, Coupon, Maturity,
Price, Price Date and Price Change (decimal); with a from_date the From Price and
From Date before the Price and Price Date, followed by the Yield Change, Price Change
and Realised Price Change, all decimals.

**Notes:**

- With a `from_date`, each benchmark Treasury gets its own yield change between the two days,
and the Realised Price Change next to the estimated Price Change shows how well the Taylor
expansion tracked the actual move.
- The modified duration is calculated as in the duration and the YTM as in the yield to maturity. $$\Delta y$$ is
0.01 by default.
- With a `from_date`, the yield change is each bond's own change in yield from that day to the price date. The
Treasuries are selected on `from_date` (so the benchmark Treasuries are those that already traded then) and
priced again on the price date (date). Only Treasuries have prices on earlier days, so other bonds are
left out.
- The bonds are selected as in the bond statistics. For a bond described by its terms, use
the bond analytics with a `yield_change`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

price_changes = fixedincome.get_taylor_price_change(yield_change=0.01, date="2026-11-05")

price_changes[["Security Type", "Coupon", "Maturity", "Price", "Price Change"]]
```

Which returns:

|           | Security Type   |   Coupon | Maturity   |    Price |   Price Change |
|:----------|:----------------|---------:|:-----------|---------:|---------------:|
| 91282CRU7 | Note            |   0.0462 | 2028-10-31 | 100.312  |        -0.0186 |
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875  |        -0.0273 |
| 91282CRT0 | Note            |   0.0475 | 2031-10-31 | 100.688  |        -0.0428 |
| 91282CRV5 | Note            |   0.0488 | 2033-10-31 | 101.062  |        -0.0567 |
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 |  98.4375 |        -0.0733 |
| 912810RU4 | Bond            |   0.0288 | 2046-11-15 |  70.0312 |        -0.1242 |
| 912810UW6 | Bond            |   0.0512 | 2056-08-15 |  98.125  |        -0.1321 |

---

## get_bond_equivalent_yield
Calculate the bond-equivalent yield (BEY) of every Treasury bill from its price: the return of the bill on a basis comparable to coupon-bearing notes and bonds.

The bond-equivalent yield (BEY) restates the yield of a Treasury bill on a basis that is comparable to coupon-bearing notes and bonds. Bills are quoted on a discount-yield basis, which understates the return an investor earns because it is computed on face value rather than the (lower) purchase price, and uses a 360-day rather than a full year. The prices are the U.S. Treasury's daily FedInvest prices.

The formula for the bond-equivalent yield is as follows:

$$
\text{Discount Yield} = \frac{\frac{100 - \text{Price}}{100} \cdot 360}{\text{Days to Maturity}}
$$

$$
\text{BEY} = \frac{y \cdot \text{Discount Yield}}{360 - \text{Days to Maturity} \cdot \text{Discount Yield}} \quad \text{if } \text{Days to Maturity} \leq \frac{y}{2}
$$

$$
\text{BEY} = \frac{-2 \cdot t + 2 \cdot \sqrt{t^{2} - (2 \cdot t - 1) \cdot \left(1 - \frac{100}{\text{Price}}\right)}}{2 \cdot t - 1} \quad \text{if } \text{Days to Maturity} > \frac{y}{2}
$$

$$
t = \frac{\text{Days to Maturity}}{y}
$$

Where y is the number of days in the year following the price date: 366 when it contains a 29 February, else 365, as the Treasury counts it for its daily bill rates.

The bond-equivalent yield is the figure to set against a coupon yield or a Treasury note, since it puts a bill on the same basis. It is above the discount yield quoted for the bill, and the gap grows with the days to maturity, with the semi-annual solution taking over beyond half a year. A value below the discount yield would point to a price or day-count problem in the input.

**Also known as:** BEY, coupon-equivalent yield, investment rate, T-bill yield.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)

**Args:**

- <u>bonds (list[str] &#124; str &#124; None, optional):</u> The CUSIPs (or US ISINs) of the bills,
a list or a comma-separated string. Defaults to None, every bill.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD). Defaults to None,
the latest day with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bill, indexed by CUSIP, with the Maturity, Days to
Maturity, Price, Discount Yield, Bond-Equivalent Yield and Price Date.

**Notes:**

- The prices come from the Treasury securities. To convert a discount yield of your own, use
`bond_model.get_bond_equivalent_yield`.
- A bill with half a year or less remaining takes the simple restatement onto the purchase price and a full
year. Beyond that an equivalent coupon-bearing note would have paid a coupon at the six month point, so the
U.S. Treasury's semi-annually compounded solution (31 CFR 356, Appendix B) is used instead. Applying the
simple formula to a 52-week bill instead overstates its yield, by about 4 to 7 basis points at discount yields
of 4 to 5% (4.2265% instead of 4.1829% at a 4% discount yield).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

bills = fixedincome.get_bond_equivalent_yield(date="2026-11-05")

bills.iloc[::4, :-1]
```

Which returns:

| CUSIP     | Maturity   |   Days to Maturity |   Price |   Discount Yield |   Bond-Equivalent Yield |
|:----------|:-----------|-------------------:|--------:|-----------------:|------------------------:|
| 912797VW4 | 2026-11-10 |                  5 | 99.9576 |           0.0306 |                  0.031  |
| 912797VY0 | 2026-11-24 |                 19 | 99.8075 |           0.0365 |                  0.0371 |
| 912797WE3 | 2026-12-08 |                 33 | 99.6551 |           0.0376 |                  0.0383 |
| 912797WG8 | 2026-12-22 |                 47 | 99.4978 |           0.0385 |                  0.0392 |
| 912797WN3 | 2027-01-05 |                 61 | 99.3367 |           0.0391 |                  0.04   |
| 912797WQ6 | 2027-01-19 |                 75 | 99.1819 |           0.0393 |                  0.0401 |
| 912797WS2 | 2027-02-02 |                 89 | 99.0271 |           0.0394 |                  0.0403 |
| 912797WZ6 | 2027-02-16 |                103 | 98.8582 |           0.0399 |                  0.0409 |
| 912797XB8 | 2027-03-02 |                117 | 98.6982 |           0.0401 |                  0.0411 |
| 912797WL7 | 2027-03-25 |                140 | 98.4401 |           0.0401 |                  0.0413 |
| 912797WV5 | 2027-04-22 |                168 | 98.1073 |           0.0406 |                  0.0419 |
| 912797VF1 | 2027-06-10 |                217 | 97.57   |           0.0403 |                  0.0418 |
| 912797WJ2 | 2027-09-30 |                329 | 96.2827 |           0.0407 |                  0.0424 |

---

## get_bond_analytics
Calculate the price, yield, durations, DV01 and convexity of bonds described by their terms: what a bond with a given coupon and maturity is worth at a yield, or yields at a price, and how its price responds to a change in that yield.

A fixed-rate bond is described by its coupon rate, its years to maturity and how often it pays, and priced by discounting its coupons and principal at one rate, the yield to maturity. Given the yield, that gives the price; given the price, the yield is the rate that discounts the cash flows to it.

From the same discounting follow the measures of interest rate risk: the Macaulay Duration, the average time until the cash flows arrive, the Modified and Effective Duration, the percentage price change for a change in the yield, the Dollar Duration and DV01, that change as an amount, and the Convexity, how much the duration itself changes with the yield.

The sums run over the remaining payment times t in years, with m coupons a year of Par Value * Coupon / m and the principal repaid with the last coupon, all discounted at the yield to maturity YTM compounded m times a year. The formula for the bond analytics is as follows:

$$
\text{PV}_{t} = \frac{\text{Cash Flow}_{t}}{\left(1 + \frac{\text{YTM}}{m}\right)^{m \cdot t}}
$$

$$
\text{Dirty Price} = \sum \text{PV}_{t}
$$

$$
\text{Macaulay Duration} = \frac{\sum \left(t \cdot \text{PV}_{t}\right)}{\text{Dirty Price}}
$$

$$
\text{Effective Duration} = \frac{\text{Dirty Price}(\text{YTM} - 0.01) - \text{Dirty Price}(\text{YTM} + 0.01)}{2 \cdot \text{Dirty Price} \cdot 0.01}
$$

$$
\text{DV}_{01} = \frac{\text{Price}(\text{YTM} - 0.0001) - \text{Price}(\text{YTM} + 0.0001)}{2}
$$

$$
\text{Convexity} = \frac{\text{Dirty Price}(\text{YTM} + 0.0001) + \text{Dirty Price}(\text{YTM} - 0.0001) - 2 \cdot \text{Dirty Price}}{\text{Dirty Price} \cdot 0.0001^{2}}
$$

$$
\text{Price Change} = -\text{Modified Duration} \cdot \Delta y + 0.5 \cdot \text{Convexity} \cdot \Delta y^{2}
$$

Where the Dirty Price is the Price plus the Accrued Interest, the Modified Duration is the Macaulay Duration divided by $$1 + \frac{\text{YTM}}{m}$$ and the Dollar Duration the Modified Duration times the Dirty Price divided by 100. $$\text{DV}_{01}$$ is the DV01, $$\Delta y$$ the yield change and the Price Change the estimated change of the dirty price as a decimal. A maturity that is not a whole number of coupon periods places today inside a coupon period: the coupon schedule runs back from maturity, the next coupon is paid after the remaining part of the period and the Accrued Interest is the coupon earned over the part that has passed. Given a price, the yield to maturity is the YTM at which the first two lines give that price, solved with the secant method.

The duration columns are sensitivities to the yield, in years, so a modified duration of 8 means a price change of about 8% for a one-point change in yield. Convexity adds the curvature that the duration leaves out, and the Price Change row combines the two for the yield change given, so it is an estimate for that move and not an exact price for a large one.

**Also known as:** bond calculator, price-yield calculator.

**References:**

- paper | Macaulay Duration: Macaulay, F.R. (1938). "Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States Since 1856." National Bureau of Economic Research.
- paper | Modified Duration: Hicks, J.R. (1939). "Value and Capital." Oxford University Press.
- paper | Convexity: Redington, F.M. (1952). "Review of the Principles of Life-office Valuations." Journal of the Institute of Actuaries, 78(3), 286-340.
- paper | Effective Duration, Dollar Duration: Fabozzi, F.J. (2007). "Fixed Income Analysis." 2nd edition, CFA Institute Investment Series, Wiley.
- library | Referenced against QuantLib's [BondFunctions.cleanPrice](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.yield](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"} (Modified Duration, Macaulay Duration)
- library | Referenced against QuantLib's [BondFunctions.convexity](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}

**Args:**

- <u>coupon_rate (float &#124; list[float] &#124; None, optional):</u> The annual coupon rate (decimal, 0.04 for 4%), 0 for a
zero-coupon bond. Required. Defaults to None.
- <u>years_to_maturity (float &#124; list[float] &#124; None, optional):</u> The years until the bond matures, above 0.
Required. Defaults to None.
- <u>yield_to_maturity (float &#124; list[float] &#124; None, optional):</u> The yield to maturity (decimal), compounded
frequency times a year. Pass it or a price. Defaults to None.
- <u>price (float &#124; list[float] &#124; None, optional):</u> The clean (quoted) price per 100 of par, to solve the yield
to maturity from. Pass it or a yield_to_maturity. Defaults to None.
- <u>frequency (int &#124; list[int], optional):</u> The number of coupon payments a year, which is also the
compounding of the yield. Defaults to 2, the semi-annual bond-equivalent convention of US Treasuries
and corporate bonds.
- <u>par_value (float &#124; list[float], optional):</u> The face value, the currency of the Dollar Duration and DV01.
Defaults to 100.
- <u>yield_change (float &#124; None, optional):</u> The change in the yield to maturity (decimal, 0.01 for one
percentage point, negative for a fall) to estimate the price change for. Defaults to None, which
leaves out the Price Change.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond, indexed by Bond (1, 2, ...), with the Coupon, Years to Maturity,
Frequency, Par Value, Price and Accrued Interest (per 100 of par), Yield to Maturity (decimal), Macaulay's
Duration, Modified Duration and Effective Duration (in years), Dollar Duration and DV01 (per Par Value of
face), Convexity and, with a yield_change, the Price Change (decimal).

**Notes:**

- Several bonds go in as lists of equal length, one value per bond; a single value applies to every bond.
- The bond is priced on a coupon date when the years to maturity are a whole number of coupon periods, so
the price is then also the dirty price. The periods are of equal length (a 30/360-style count).
- The DV01 is the symmetric one basis point repricing, Modified Duration * Dirty Price / 10,000. QuantLib's
BondFunctions.basisPointValue is the price change of a one basis point rise alone, which is smaller by the
convexity term 0.5 * Convexity * 0.0001^2 * Dirty Price.
- A price that no yield gives (such as one far above the sum of the cash flows) leaves the yield and the
measures of that bond empty, with a warning.
- For real bonds priced in the market, use the bond statistics, the duration and the convexity.
- The Macaulay Duration weighs each payment time by its present value as a share of the price; Macaulay (1938)
introduced it to compare bonds with different coupons. Hicks (1939) showed that it is also the elasticity of
the price with respect to one plus the yield, and divided by one plus the per-period yield it becomes the
Modified Duration.
- The Effective Duration reprices the bond at a yield one percentage point lower and higher. The curvature that
the Convexity measures makes the price rise more when yields fall than it falls when they rise (Redington,
1952). With a yield change, the Taylor estimate of the price change combines the Modified Duration and
Convexity.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

analytics = fixedincome.get_bond_analytics(
    coupon_rate=[0, 0.04, 0.04, 0.06],
    years_to_maturity=10,
    yield_to_maturity=[0.045, 0.04, 0.045, 0.045],
    yield_change=0.01,
)

analytics.T
```

Which returns:

|                     |        1 |        2 |        3 |        4 |
|:--------------------|---------:|---------:|---------:|---------:|
| Coupon              |   0      |   0.04   |   0.04   |   0.06   |
| Years to Maturity   |  10      |  10      |  10      |  10      |
| Frequency           |   2      |   2      |   2      |   2      |
| Par Value           | 100      | 100      | 100      | 100      |
| Price               |  64.0816 | 100      |  96.0091 | 111.973  |
| Accrued Interest    |   0      |   0      |   0      |   0      |
| Yield to Maturity   |   0.045  |   0.04   |   0.045  |   0.045  |
| Macaulay's Duration |  10      |   8.3392 |   8.2978 |   7.8107 |
| Modified Duration   |   9.78   |   8.1757 |   8.1152 |   7.6388 |
| Effective Duration  |   9.798  |   8.1895 |   8.1287 |   7.6511 |
| Dollar Duration     |   6.2672 |   8.1757 |   7.7913 |   8.5534 |
| DV01                |   0.0627 |   0.0818 |   0.0779 |   0.0855 |
| Convexity           | 100.43   |  78.8979 |  78.0053 |  71.5885 |
| Price Change        |  -0.0928 |  -0.0778 |  -0.0773 |  -0.0728 |

---

## get_dedicated_portfolio
Find the cheapest portfolio of US Treasuries that pays a series of future amounts on time: how much of which bill, note and bond to buy today for pensions, tuition fees or a yearly income, without selling a bond or adding money later.

An amount that is due in the future can be paid with a bond that matures just before it. Every bond also pays coupons on the way, which cover a part of the earlier amounts, so many combinations work. A dedicated portfolio is the one of them that costs the least today. Pension funds and insurers match what they have to pay this way, a city or company sets the money for its own debt aside with it (defeasance), and for the same amount every year the result is a bond ladder.

As no bond is sold before it matures, a change in interest rates does not affect whether the amounts are paid. Only the interest on cash that waits for the next amount is unknown, which is why none is counted on by default.

The formula for the dedicated portfolio is as follows:

$$
\text{Cost} = \sum \left(\text{Bonds}_{j} \cdot (\text{Price}_{j} + \text{Accrued Interest}_{j})\right) + \text{Cash}_{0}
$$

$$
\text{Cash}_{t} = \text{Cash}_{t-1} \cdot (1 + r)^{\text{Years}_{t} - \text{Years}_{t-1}} + \sum \left(\text{Bonds}_{j} \cdot \text{Payments}_{j,t}\right) - \text{Liability}_{t}
$$

Where the Cost is as low as possible while no $$\text{Bonds}_{j}$$, the amount bought of bond j in units of 100 of par, and no $$\text{Cash}_{t}$$, what is left after the liability on date t, is below zero. $$\text{Payments}_{j,t}$$ is what 100 of par of bond j has paid since the previous liability and r is the reinvestment rate.

Compare the total cost with the sum of the liabilities: the difference is the interest the portfolio earns. The weights show where the money goes. For the same amount every year the later bonds weigh more, because their coupons already pay a part of the earlier amounts.

**Also known as:** cash flow matching, bond dedication, bond ladder, liability-driven investing, LDI, defeasance.

**References:**

- paper | Cornuejols, G. and Tütüncü, R. (2006). "Optimization Methods in Finance." Cambridge University Press.
- library | Referenced against AMPL's [Bond dedication](https://ampl.com/colab/notebooks/optimization-methods-in-finance-chapter-3.html){:target="_blank"} (example 3.1 of the second edition)
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)

**Args:**

- <u>liabilities (dict[str, float] &#124; pd.Series &#124; None, optional):</u> The amounts to pay by the date they are due
(YYYY-MM-DD), such as {"2028-12-31": 30000, "2029-12-31": 30000}. Defaults to None, 10,000 a year for
the next ten years, counted from the date of the prices.
- <u>reinvestment_rate (float, optional):</u> The annual rate that cash earns until it is needed, as a decimal.
Defaults to 0, so the portfolio does not depend on future interest rates.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of Treasury to choose from, or several (a list
or a comma-separated string). Options are: "Bill", "Note", "Bond", None (all three). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> The CUSIPs (or US ISINs) to choose from, a list or a
comma-separated string. Defaults to None, every Treasury bill, note and bond.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD). Defaults to None, the latest day with
prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which
uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per Treasury to buy, indexed by CUSIP, with the Security Type, Coupon, Maturity,
Price, Accrued Interest, Par Amount, Cost, Weight (the share of the total cost) and Price Date, sorted by
maturity. A row Cash follows when amounts are due before the first Treasury pays, or when cash is
cheaper than the Treasuries, as with negative yields.

**Notes:**

- The par amounts are rounded up to 100, the smallest amount of a Treasury, so the liabilities stay covered.
- TIPS and floating rate notes are left out, because what they pay is not known today.
- A payment that falls on a weekend or holiday arrives on the next business day. Leave a few days between the
maturity of the bonds and a liability that cannot wait by giving an earlier date for it.
- Taxes and the costs of trading are not part of the cost.
- For bonds of your own use `dedication_model.get_dedicated_portfolio`.
- Related measures: the dedicated cash flows, the Treasury securities.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_dedicated_portfolio(
    liabilities={"2028-12-31": 30000, "2029-12-31": 30000, "2030-12-31": 30000, "2031-12-31": 30000},
    bonds=["912797WN3", "91282CRU7", "91282CLR0", "91282CRT0"],
    date="2026-11-05",
)
```

Which returns:

| CUSIP     | Security Type   |   Coupon | Maturity   |   Price |   Accrued Interest |   Par Amount |    Cost |   Weight | Price Date   |
|:----------|:----------------|---------:|:-----------|--------:|-------------------:|-------------:|--------:|---------:|:-------------|
| 91282CRU7 | Note            |   0.0462 | 2028-10-31 | 100.312 |             0.0639 |        20900 | 20978.7 |   0.2009 | 2026-11-05   |
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875 |             0.057  |        55100 | 54511.5 |   0.5221 | 2026-11-05   |
| 91282CRT0 | Note            |   0.0475 | 2031-10-31 | 100.688 |             0.0656 |        28700 | 28916.1 |   0.277  | 2026-11-05   |

---

## get_dedicated_cash_flows
Follow the money of a dedicated portfolio of US Treasuries from one future amount to the next: what the bonds pay before each of them, what is left after it, and what one more dollar on that date would cost today.

A dedicated portfolio (see the dedicated portfolio of the same module) is the cheapest set of Treasuries whose coupons and principal pay a series of amounts on time. This table shows that it does. The cash is never below zero and is close to zero after most of the amounts, since money that waits earns less than money in a bond.

The formula for the dedicated cash flows is as follows:

$$
\text{Reinvestment Income}_{t} = \text{Cash}_{t-1} \cdot \left((1 + r)^{\text{Years}_{t} - \text{Years}_{t-1}} - 1\right) + \sum \left(\text{CF}_{s} \cdot \left((1 + r)^{\text{Years}_{t} - s} - 1\right)\right)
$$

$$
\text{Cash}_{t} = \text{Cash}_{t-1} + \sum \text{CF}_{s} + \text{Reinvestment Income}_{t} - \text{Liability}_{t}
$$

Where $$\text{CF}_{s}$$ is what the bonds pay s years after the date of the prices, for every s after the previous liability and up to liability t, and r is the reinvestment rate.

The discount factor is what one more dollar on that date adds to the cost of the cheapest portfolio, so it shows which amounts are expensive to pay. It normally falls from one date to the next. It stays the same when the money for a date waits as cash, usually because no bond matures in between.

**Also known as:** cash flow matching, bond ladder cash flows, liability schedule, defeasance schedule.

**References:**

- paper | Cornuejols, G. and Tütüncü, R. (2006). "Optimization Methods in Finance." Cambridge University Press.
- library | Referenced against AMPL's [Bond dedication](https://ampl.com/colab/notebooks/optimization-methods-in-finance-chapter-3.html){:target="_blank"} (example 3.1 of the second edition)
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)

**Args:**

- <u>liabilities (dict[str, float] &#124; pd.Series &#124; None, optional):</u> The amounts to pay by the date they are due
(YYYY-MM-DD), such as {"2028-12-31": 30000, "2029-12-31": 30000}. Defaults to None, 10,000 a year for
the next ten years, counted from the date of the prices.
- <u>reinvestment_rate (float, optional):</u> The annual rate that cash earns until it is needed, as a decimal.
Defaults to 0, so the portfolio does not depend on future interest rates.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of Treasury to choose from, or several (a list
or a comma-separated string). Options are: "Bill", "Note", "Bond", None (all three). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> The CUSIPs (or US ISINs) to choose from, a list or a
comma-separated string. Defaults to None, every Treasury bill, note and bond.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD). Defaults to None, the latest day with
prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which
uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: By the date of each liability the Bond Payments since the one before, the Reinvestment Income,
the Liability, the Cash left after it and the Discount Factor.

**Notes:**

- The par amounts are rounded up to 100, which leaves a small amount of cash after each liability.
- The discount factors belong to the portfolio before this rounding. Multiplied with the liabilities they add up
to its cost.
- Related measures: the dedicated portfolio, the Treasury securities.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_dedicated_cash_flows(
    liabilities={"2028-12-31": 30000, "2029-12-31": 30000, "2030-12-31": 30000, "2031-12-31": 30000},
    bonds=["912797WN3", "91282CRU7", "91282CLR0", "91282CRT0"],
    date="2026-11-05",
)
```

Which returns:

| Date       |   Bond Payments |   Reinvestment Income |   Liability |      Cash |   Discount Factor |
|:-----------|----------------:|----------------------:|------------:|----------:|------------------:|
| 2028-12-31 |        30105.5  |                     0 |       30000 |   105.5   |            0.9188 |
| 2029-12-31 |        58736.1  |                     0 |       30000 | 28841.6   |            0.8773 |
| 2030-12-31 |         1363.25 |                     0 |       30000 |   204.875 |            0.8773 |
| 2031-12-31 |        30063.2  |                     0 |       30000 |   268.125 |            0.799  |

---

## get_immunized_portfolio
Find the US Treasuries that keep up with the value of a series of future amounts when interest rates change: how much of which bill, note and bond to buy today, matched to the amounts by duration and convexity.

What a future amount is worth today falls when rates rise and goes up when they fall. Bonds with the same value and the same duration gain or lose about as much, so the money for the amount is still there, whatever the rates do. That is what immunization means. Banks, insurers and pension funds use it for liabilities that no bond pays on the exact date. It takes only a few bonds of any maturity, where a dedicated portfolio needs bonds that mature before every amount, and in return it has to be rebalanced from time to time.

The formula for the immunized portfolio is as follows:

$$
\text{Portfolio Convexity} = \sum \left(\text{Weight}_{j} \cdot \text{Convexity}_{j}\right)
$$

$$
\text{Portfolio Convexity} \geq \text{Liability Convexity}
$$

$$
\sum \left(\text{Weight}_{j} \cdot \text{Duration}_{j}\right) = \text{Liability Duration}
$$

$$
\sum \text{Weight}_{j} = 1
$$

Where the Portfolio Convexity is as low as possible and $$\text{Weight}_{j}$$ is the value of bond j on the Treasury zero-coupon curve as a share of the value of the liabilities. The Fisher-Weil duration is the average time until the payments and the convexity the average of that time squared, both weighted with the value of each payment on the curve.

With at least the convexity of the liabilities the bonds do not fall behind when all rates move up or down together. Much more of it means that the payments are spread out further than the amounts, which goes wrong when short and long rates move differently. The portfolio therefore has the lowest convexity that is enough. Among the portfolios with that convexity it is the cheapest one.

**Also known as:** duration matching, Redington immunization, asset-liability matching, liability-driven investing, LDI, asset-liability management, ALM.

**References:**

- paper | Redington, F.M. (1952). "Review of the Principles of Life-Office Valuations." Journal of the Institute of Actuaries, 78(3), 286-340.
- paper | Fisher, L. and Weil, R.L. (1971). "Coping with the Risk of Interest-Rate Fluctuations." The Journal of Business, 44(4), 408-431.
- paper | Zenios, S.A. (2007). "Practical Financial Optimization." Blackwell.
- library | Referenced against Y.K. Kwok's [Duration and immunization](https://www.math.hkust.edu.hk/~maykwok/Web_ppt/Duration/tsld016.htm){:target="_blank"} (example 3.10 of Luenberger's Investment Science)
- library | Referenced against GAMSPy model library's [Immunization](https://gamspy.readthedocs.io/en/latest/examples/model_lib/Immunization.html){:target="_blank"} (Consiglio, Nielsen and Zenios, section 4.4)
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | U.S. Department of the Treasury, [Daily Treasury par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}

**Args:**

- <u>liabilities (dict[str, float] &#124; pd.Series &#124; None, optional):</u> The amounts to pay by the date they are due
(YYYY-MM-DD), such as {"2036-12-31": 100000}. Defaults to None, 10,000 a year for the next ten years,
counted from the date of the prices.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of Treasury to choose from, or several (a list
or a comma-separated string). Options are: "Bill", "Note", "Bond", None (all three). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> The CUSIPs (or US ISINs) to choose from, a list or a
comma-separated string. Defaults to None, every Treasury bill, note and bond.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD). Defaults to None, the latest day with
prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which
uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per Treasury to buy, indexed by CUSIP, with the Security Type, Coupon, Maturity,
Price, Accrued Interest, Duration, Convexity, Par Amount, Cost, Weight (the share of the total cost) and
Price Date, sorted by maturity.

**Notes:**

- The par amounts are rounded up to 100, the smallest amount of a Treasury, so the bonds are worth slightly more
than the liabilities.
- The durations of the bonds and the liabilities move apart as time passes and rates change, so the portfolio
has to be solved for again from time to time. The immunized surplus shows both after a change of the rates.
- Only a move of all rates by the same amount is covered. The dedicated portfolio does not depend on the rates
at all, but needs bonds that mature before every amount.
- TIPS and floating rate notes are left out, because what they pay is not known today.
- For bonds or a curve of your own use `immunization_model.get_immunized_portfolio`.
- Related measures: the immunized surplus, the dedicated portfolio, the duration, the convexity.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_immunized_portfolio(liabilities={"2036-12-31": 100000}, date="2026-11-05")
```

Which returns:

| CUSIP     | Security Type   |   Coupon | Maturity   |   Price |   Accrued Interest |   Duration |   Convexity |   Par Amount |    Cost |   Weight | Price Date   |
|:----------|:----------------|---------:|:-----------|--------:|-------------------:|-----------:|------------:|-------------:|--------:|---------:|:-------------|
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 | 98.4375 |             1.0306 |     7.8676 |     71.1491 |        37900 | 37698.4 |   0.6147 | 2026-11-05   |
| 912810RU4 | Bond            |   0.0288 | 2046-11-15 | 70.0312 |             1.3594 |    13.8286 |    243.226  |        33100 | 23630.3 |   0.3853 | 2026-11-05   |

---

## get_immunized_surplus
Test an immunized portfolio of US Treasuries: what its bonds and the future amounts they are for are worth when all interest rates rise or fall by the same amount at once, and what is left.

An immunized portfolio (see the immunized portfolio of the same module) has the value, the duration and at least the convexity of a series of future amounts, so the surplus should stay close to zero or above it for every shift. For a single amount it grows with the size of the shift in both directions.

The formula for the immunized surplus is as follows:

$$
\text{Value}_{h} = \sum \left(\text{CF}_{t} \cdot P_{t} \cdot e^{-h \cdot t}\right)
$$

$$
\text{Surplus}_{h} = \text{Bond Value}_{h} - \text{Liability Value}_{h}
$$

Where $$\text{CF}_{t}$$ is what the bonds pay, or what is due, t years from the date of the prices, $$P_{t}$$ the discount factor of the Treasury zero-coupon curve and h the shift of the continuously compounded zero rates.

The two durations are equal for the rates of today. How far they are apart after a shift tells how soon the portfolio has to be rebalanced. The longer duration is the side that gains more when rates fall further.

**Also known as:** immunization test, duration gap analysis, asset-liability stress test, interest rate stress test.

**References:**

- paper | Redington, F.M. (1952). "Review of the Principles of Life-Office Valuations." Journal of the Institute of Actuaries, 78(3), 286-340.
- paper | Luenberger, D.G. (1998). "Investment Science." Oxford University Press.
- library | Referenced against Y.K. Kwok's [Duration and immunization](https://www.math.hkust.edu.hk/~maykwok/Web_ppt/Duration/Duration.pdf){:target="_blank"} (table of example 3.10 of Luenberger's Investment Science)
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | U.S. Department of the Treasury, [Daily Treasury par yield curve rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"}

**Args:**

- <u>liabilities (dict[str, float] &#124; pd.Series &#124; None, optional):</u> The amounts to pay by the date they are due
(YYYY-MM-DD), such as {"2036-12-31": 100000}. Defaults to None, 10,000 a year for the next ten years,
counted from the date of the prices.
- <u>shifts (list[float] &#124; str &#124; None, optional):</u> The shifts of the zero rates as decimals, e.g. [-0.01, 0.01].
Defaults to None, -200, -100, -50, -25, 0, 25, 50, 100 and 200 basis points.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of Treasury to choose from, or several (a list
or a comma-separated string). Options are: "Bill", "Note", "Bond", None (all three). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> The CUSIPs (or US ISINs) to choose from, a list or a
comma-separated string. Defaults to None, every Treasury bill, note and bond.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD). Defaults to None, the latest day with
prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None, which
uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per shift (labelled in basis points, such as '-100bp') with the Bond Value, the
Liability Value, the Surplus, the Bond Duration and the Liability Duration.

**Notes:**

- The bonds are valued on the Treasury zero-coupon curve, like the liabilities, so their value for no shift
differs slightly from the cost of the portfolio.
- The par amounts are rounded up to 100, which leaves a small surplus for no shift.
- Related measures: the immunized portfolio, the rate shift ladder, the dedicated cash flows.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_immunized_surplus(liabilities={"2036-12-31": 100000}, date="2026-11-05")
```

Which returns:

| Rate Shift   |   Bond Value |   Liability Value |   Surplus |   Bond Duration |   Liability Duration |
|:-------------|-------------:|------------------:|----------:|----------------:|---------------------:|
| -200bp       |      75597.6 |           74980.4 |  617.28   |         10.8606 |              10.1616 |
| -100bp       |      67937.4 |           67735.5 |  201.98   |         10.5081 |              10.1616 |
| -50bp        |      64488.1 |           64379.9 |  108.236  |         10.3346 |              10.1616 |
| -25bp        |      62850.1 |           62765   |   85.1154 |         10.2485 |              10.1616 |
| 0bp          |      61266.8 |           61190.6 |   76.2356 |         10.1629 |              10.1616 |
| +25bp        |      59736.2 |           59655.7 |   80.4871 |         10.0779 |              10.1616 |
| +50bp        |      58256.1 |           58159.3 |   96.8264 |          9.9933 |              10.1616 |
| +100bp       |      55440   |           55278.1 |  161.899  |          9.8259 |              10.1616 |
| +200bp       |      50334.6 |           49936.9 |  397.646  |          9.4975 |              10.1616 |
| CUSIP     | Security Type   |   Coupon | Maturity   |    Price |   Accrued Interest |   Duration |   Convexity |   Par Amount |    Cost |   Weight | Price Date   |
|:----------|:----------------|---------:|:-----------|---------:|-------------------:|-----------:|------------:|-------------:|--------:|---------:|:-------------|
| 91282CLR0 | Note            |   0.0412 | 2029-10-31 |  98.875  |             0.057  |     2.8398 |      8.319  |        36400 | 36011.2 |   0.4601 | 2026-11-05   |
| 91282CRV5 | Note            |   0.0488 | 2033-10-31 | 101.062  |             0.0673 |     6.0059 |     39.6525 |        16100 | 16281.9 |   0.208  | 2026-11-05   |
| 91282CPZ8 | Note            |   0.0412 | 2036-02-15 |  94.9062 |             0.9192 |     7.6766 |     66.6166 |        27100 | 25968.7 |   0.3318 | 2026-11-05   |

---

## get_ice_bofa_option_adjusted_spread
Retrieve the ICE BofA Option-Adjusted Spreads (OASs): the extra yield that US corporate bonds of a given maturity or rating category pay over a spot Treasury curve once their embedded options are taken out, the compensation investors demand for credit risk.

The ICE BofA Option-Adjusted Spreads (OASs) are the spreads of the ICE BofA US corporate bond indices over the spot Treasury curve, per maturity and per rating category. They measure the extra yield investors demand for the credit risk of corporate bonds once the embedded options are taken out.

ICE Data Indices calculates the ICE BofA Option-Adjusted Spreads and FRED (Federal Reserve Bank of St. Louis) republishes them. The spreads are semi-annually compounded, as decimals.

The Option-Adjusted Spread (OAS) of a bond is the constant spread over the Treasury curve at which a model of its embedded options, discounting its possible cash flows, reproduces the bond's market price.

A spread is the corporate credit compensation over Treasuries in that rating or maturity bucket, so a wider value means investors ask more for that risk. It is not the yield gap of any one bond, and the buckets' members change, so a jump can come from a changed index as well as from a changed market. Compare the buckets with each other and over time rather than reading a single level as cheap or expensive.

**References:**

- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate and High Yield Index Option-Adjusted Spread by rating](https://fred.stlouisfed.org/series/BAMLC0A4CBBB){:target="_blank"} (BAMLC0A1CAAA, BAMLC0A2CAA, BAMLC0A3CA, BAMLC0A4CBBB, BAMLH0A1HYBB, BAMLH0A2HYB, BAMLH0A3HYC)
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate Index Option-Adjusted Spread by maturity](https://fred.stlouisfed.org/series/BAMLC1A0C13Y){:target="_blank"} (BAMLC1A0C13Y, BAMLC2A0C35Y, BAMLC3A0C57Y, BAMLC4A0C710Y, BAMLC7A0C1015Y, BAMLC8A0C15PY)

**Args:**

- <u>maturity (bool, optional):</u> Whether to return the maturity option adjusted spread or the rating option adjusted spread.
Defaults to True (by maturity).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED. A
`start_date` earlier than that returns fewer rows rather than an error, and the example
below falls out of that window over time. Go to the ICE source directly for longer
histories.

- ICE adds the option-adjusted spread to the semi-annually compounded forward rates of the Treasury curve (ICE
Bond Index Methodologies), so it is a semi-annually compounded spread. The option-adjusted spread of an
index is the average of the spreads of its bonds, weighted by their market value.

**Returns:**

pd.DataFrame: A DataFrame containing the Option Adjusted Spread as decimal fractions, like
every other rate. The FRED series are published in percent and are divided by 100 here, so
a 0.77% (77 basis point) spread is returned as 0.0077.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    start_date='2024-01-01',
    end_date='2024-01-15',
)

fixedincome.get_ice_bofa_option_adjusted_spread()
```

Which returns:

| Date       |   1-3 Years |   3-5 Years |   5-7 Years |   7-10 Years |   10-15 Years |   15+ Years |
|:-----------|------------:|------------:|------------:|-------------:|--------------:|------------:|
| 2024-01-01 |             |             |             |              |               |             |
| 2024-01-02 |      0.0078 |      0.0095 |      0.0109 |       0.0128 |        0.0133 |      0.0119 |
| 2024-01-03 |      0.008  |      0.0098 |      0.0113 |       0.0133 |        0.0136 |      0.0122 |
| 2024-01-04 |      0.008  |      0.0098 |      0.0112 |       0.0133 |        0.0135 |      0.0122 |
| 2024-01-05 |      0.008  |      0.0098 |      0.0112 |       0.0132 |        0.0134 |      0.0121 |
| 2024-01-08 |      0.0079 |      0.0098 |      0.0112 |       0.0132 |        0.0134 |      0.012  |
| 2024-01-09 |      0.0078 |      0.0096 |      0.011  |       0.013  |        0.0131 |      0.0117 |
| 2024-01-10 |      0.0077 |      0.0094 |      0.0108 |       0.0128 |        0.0128 |      0.0113 |
| 2024-01-11 |      0.0075 |      0.0094 |      0.0107 |       0.0128 |        0.0127 |      0.0113 |
| 2024-01-12 |      0.0074 |      0.0094 |      0.0107 |       0.0128 |        0.0126 |      0.0112 |
| 2024-01-15 |      0.0074 |      0.0094 |      0.0107 |       0.0128 |        0.0125 |      0.0111 |

---

## get_ice_bofa_effective_yield
Retrieve the effective yield of the ICE BofA Indices: the yield that US corporate bonds of a given maturity or rating category pay, an index of the cost of corporate borrowing.

The effective yield of an ICE BofA index is the yield of the US corporate bonds of a given maturity or rating category as a whole, an index of the cost of corporate borrowing. It answers what companies of a given credit quality pay to borrow in the bond market, and what an investor locks in by buying the market today, before defaults.

ICE Data Indices calculates the ICE BofA effective yields and FRED (Federal Reserve Bank of St. Louis) republishes them.

The formula for the effective yield is as follows:

$$
\text{Effective Yield} = \sum_{i=1}^{N} w_{i} \cdot y_{i}
$$

Where $$y_{i}$$ is the yield of each of the N bonds in the index and $$w_{i}$$ its weight by market capitalisation, so it is an index-level yield of the corporate bond market segment rather than a statistic derived from any single bond's coupon. The yields are decimals and compound semi-annually, like Treasury yields.

The effective yield moves with Treasury yields and with credit spreads: the option-adjusted spread of the same indices is the part above Treasuries, so a rise in the effective yield with an unchanged spread is a rate move, and one with a widening spread is a credit move. The higher the rating, the closer the yield to Treasuries; the gap between BBB and BB marks the step from investment grade to high yield, which many investors cannot cross.

**Also known as:** ICE BofA corporate bond yield, credit yield.

**References:**

- paper | [ICE Data Indices, Bond Index Methodologies (downloadable from the index platform)](https://indices.ice.com/){:target="_blank"}
- paper | Elton, E.J., Gruber, M.J., Agrawal, D. and Mann, C. (2001). "Explaining the Rate Spread on Corporate Bonds." The Journal of Finance, 56(1), 247-277. [https://doi.org/10.1111/0022-1082.00324](https://doi.org/10.1111/0022-1082.00324){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate and High Yield Index Effective Yield by rating](https://fred.stlouisfed.org/series/BAMLC0A4CBBBEY){:target="_blank"} (BAMLC0A1CAAAEY, BAMLC0A2CAAEY, BAMLC0A3CAEY, BAMLC0A4CBBBEY, BAMLH0A1HYBBEY, BAMLH0A2HYBEY, BAMLH0A3HYCEY)
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate Index Effective Yield by maturity](https://fred.stlouisfed.org/series/BAMLC1A0C13YEY){:target="_blank"} (BAMLC1A0C13YEY, BAMLC2A0C35YEY, BAMLC3A0C57YEY, BAMLC4A0C710YEY, BAMLC7A0C1015YEY, BAMLC8A0C15PYEY)

**Args:**

- <u>maturity (bool, optional):</u> Whether to return the maturity effective yield or the rating effective yield.
Defaults to True (by maturity).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED. A
`start_date` earlier than that returns fewer rows rather than an error, and the example
below falls out of that window over time. Go to the ICE source directly for longer
histories.
- When the last calendar day of the month takes place on the weekend, weekend observations will occur as a
result of month ending accrued interest adjustments.
- The FRED series are published in percent and are converted to decimals, so a 5.40% BBB index yield is
returned as 0.054.
- For the yield of a single bond, see the "Yield to Maturity" of the bond statistics.
- A yield is not an expected return: defaults and downgrades take part of it, the more so the lower the rating,
and Elton, Gruber, Agrawal and Mann (2001) find that expected default losses explain only a small part of
corporate spreads, with taxes and a risk premium making up most of the rest. For callable bonds, common in
high yield, the yield to worst of the same indices is the more conservative figure. The index changes
composition every month as bonds enter and leave, so a change in yield can come from a change in its maturity
or rating mix.
- The ICE BofA investment grade indices hold US dollar corporate bonds publicly issued in the US domestic market
with an investment grade rating, based on the average of Moody's, S&P and Fitch, at least one year to final
maturity, a fixed coupon schedule and a minimum amount outstanding; the high yield indices those rated below
investment grade. The ICE BofA maturity indices split the investment grade index by remaining maturity (1-3,
3-5, 5-7, 7-10, 10-15 and more than 15 years), the rating indices by rating (AAA, AA, A and BBB, and for high
yield BB, B and CCC and lower).
- ICE states the yield of each bond in conventional terms, compounded at the bond's coupon frequency (ICE Bond
Index Methodologies): twice a year for the US indices, so their effective yields compound semi-annually like
Treasury yields.

**Returns:**

pd.DataFrame: A DataFrame containing the ICE BofA Effective Yield

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    start_date='2024-01-01',
    end_date='2024-01-15',
)

fixedincome.get_ice_bofa_effective_yield(maturity=False)
```

Which returns:

| Date       |      AAA |       AA |        A |      BBB |       BB |        B |      CCC |
|:-----------|---------:|---------:|---------:|---------:|---------:|---------:|---------:|
| 2024-01-01 |          |          |          |          |          |          |          |
| 2024-01-02 |   0.0459 |   0.0473 |   0.0509 |   0.0543 |   0.0622 |   0.0763 |   0.1333 |
| 2024-01-03 |   0.0459 |   0.0474 |   0.051  |   0.0544 |   0.0634 |   0.0779 |   0.1358 |
| 2024-01-04 |   0.0466 |   0.0481 |   0.0518 |   0.0551 |   0.0639 |   0.0784 |   0.1367 |
| 2024-01-05 |   0.047  |   0.0485 |   0.0521 |   0.0554 |   0.0641 |   0.0787 |   0.137  |
| 2024-01-08 |   0.0465 |   0.0481 |   0.0517 |   0.055  |   0.0633 |   0.0776 |   0.1365 |
| 2024-01-09 |   0.0464 |   0.048  |   0.0516 |   0.0548 |   0.0629 |   0.0771 |   0.1359 |
| 2024-01-10 |   0.0464 |   0.048  |   0.0515 |   0.0547 |   0.0622 |   0.0762 |   0.1351 |
| 2024-01-11 |   0.0456 |   0.0472 |   0.0507 |   0.054  |   0.0619 |   0.076  |   0.1344 |
| 2024-01-12 |   0.0451 |   0.0467 |   0.0502 |   0.0534 |   0.0613 |   0.0753 |   0.1338 |
| 2024-01-15 |   0.0451 |   0.0467 |   0.0501 |   0.0533 |   0.0611 |   0.0751 |   0.1328 |

---

## get_ice_bofa_total_return
Retrieve the total return of the ICE BofA Indices: the gain of holding US corporate bonds of a given maturity or rating category, coupons and price changes included.

The total return of an ICE BofA index is the gain of holding the US corporate bonds of a given maturity or rating category, coupons and price changes included, as an index value. It answers what an investor in the corporate bond market earned, the number to compare with the returns of stocks, Treasuries or a bond fund.

ICE Data Indices calculates the ICE BofA total return indices and FRED (Federal Reserve Bank of St. Louis) republishes them.

The formula for the total return index is as follows:

$$
\text{Index}_{t} = \text{Index}_{t-1} \cdot (1 + \text{Return}_{t})
$$

Where $$\text{Return}_{t}$$ is the total return of the bonds in the index on day t: the change in their prices plus the coupons and accrued interest earned, weighted by market value. The return over any period is the ratio of the index values at its end and start minus 1.

For a bond index the total return combines the coupons with the changes in the bonds' prices. Over long periods the coupons dominate; over months the price changes do, which come from moves in Treasury yields (a longer maturity index reacts more, through its duration) and in credit spreads (a lower rated index reacts more). Compare the rating indices with each other to see the reward for credit risk, and with Treasury returns of the same duration to separate it from the interest rate effect.

**References:**

- paper | [ICE Data Indices, Bond Index Methodologies (downloadable from the index platform)](https://indices.ice.com/){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate and High Yield Index Total Return Index Value by rating](https://fred.stlouisfed.org/series/BAMLCC0A4BBBTRIV){:target="_blank"} (BAMLCC0A1AAATRIV, BAMLCC0A2AATRIV, BAMLCC0A3ATRIV, BAMLCC0A4BBBTRIV, BAMLHYH0A1BBTRIV, BAMLHYH0A2BTRIV, BAMLHYH0A3CMTRIV)
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate Index Total Return Index Value by maturity](https://fred.stlouisfed.org/series/BAMLCC1A013YTRIV){:target="_blank"} (BAMLCC1A013YTRIV, BAMLCC2A035YTRIV, BAMLCC3A057YTRIV, BAMLCC4A0710YTRIV, BAMLCC7A01015YTRIV, BAMLCC8A015PYTRIV)

**Args:**

- <u>maturity (bool, optional):</u> Whether to return the maturity total return or the rating total return.
Defaults to True (by maturity).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED. A
`start_date` earlier than that returns fewer rows rather than an error, and the example
below falls out of that window over time. Go to the ICE source directly for longer
histories.
- When the last calendar day of the month takes place on the weekend, weekend observations will occur as a
result of month ending accrued interest adjustments.
- An ICE BofA index is not investable at no cost: a fund that tracks it pays transaction costs and fees, and
corporate bonds are expensive to trade, so fund returns fall short of the index. Bonds leave the index when
they are downgraded out of their rating category or fall below a year to maturity, so a rating index sells its
fallen angels after their price has already dropped, which lowers its return compared with holding the bonds.
The index values are levels, comparable only as returns over the same dates.
- The ICE BofA investment grade indices hold US dollar corporate bonds publicly issued in the US domestic market
with an investment grade rating, based on the average of Moody's, S&P and Fitch, at least one year to final
maturity, a fixed coupon schedule and a minimum amount outstanding; the high yield indices hold those rated
below investment grade, by rating category. The bonds are weighted by their market value and the index is
rebalanced at the end of every month, with coupons received during the month held as cash until then. The
maturity indices split the investment grade index by remaining maturity (1-3, 3-5, 5-7, 7-10, 10-15 and more
than 15 years), the rating indices split it by rating (AAA, AA, A and BBB, and for high yield BB, B and CCC and
lower).

**Returns:**

pd.DataFrame: A DataFrame containing the ICE BofA Total Return, as an index level rather
than a rate of return. It is not rescaled, since the FRED series' unit is already an index.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    start_date='2024-01-01',
    end_date='2024-01-15',
)

fixedincome.get_ice_bofa_total_return(maturity=True)
```

Which returns:

| Date       |   1-3 Years |   3-5 Years |   5-7 Years |   7-10 Years |   10-15 Years |   15+ Years |
|:-----------|------------:|------------:|------------:|-------------:|--------------:|------------:|
| 2024-01-01 |             |             |             |              |               |             |
| 2024-01-02 |     1912.73 |     2484.25 |      807.62 |       584.32 |       4193.7  |     4343.71 |
| 2024-01-03 |     1912.18 |     2483.95 |      807.54 |       583.84 |       4194.39 |     4339.07 |
| 2024-01-04 |     1910.86 |     2477.9  |      804.35 |       580.42 |       4163.24 |     4289.24 |
| 2024-01-05 |     1910.86 |     2475.75 |      802.82 |       578.73 |       4148.31 |     4262.52 |
| 2024-01-08 |     1912.48 |     2480.39 |      804.97 |       580.71 |       4167.04 |     4302.16 |
| 2024-01-09 |     1913.5  |     2482.27 |      805.72 |       581.26 |       4173.04 |     4303.34 |
| 2024-01-10 |     1914.12 |     2483.6  |      806.21 |       581.29 |       4175.16 |     4304.82 |
| 2024-01-11 |     1918.28 |     2492.25 |      809.94 |       583.92 |       4200.49 |     4330.72 |
| 2024-01-12 |     1922.1  |     2498.89 |      812.41 |       585.2  |       4213.47 |     4338.43 |
| 2024-01-15 |     1922.67 |     2499.76 |      812.67 |       585.41 |       4215.34 |     4340.24 |

---

## get_ice_bofa_yield_to_worst
Retrieve the semi-annual yield to worst of the ICE BofA Indices: the lowest yield US corporate bonds of a given maturity or rating category pay if their issuers redeem them at the least favourable moment for investors.

The yield to worst of an ICE BofA index is the lowest yield the US corporate bonds of a given maturity or rating category pay, short of a default, if their issuers redeem them at the least favourable moment for investors. It answers what an investor can count on at the least, given that issuers call their bonds when refinancing is cheaper.

ICE Data Indices calculates the ICE BofA yields to worst and FRED (Federal Reserve Bank of St. Louis) republishes them.

The formula for the yield to worst of a bond is as follows:

$$
\text{Yield to Worst} = \min\left(\text{Yield to Maturity}, \text{Yield to Call}\right)
$$

Where the Yield to Call is the yield if the issuer redeems the bond at each date and price its call schedule allows, the lowest of them counting. The index yield to worst is the market-value weighted average over the bonds in the index.

US corporate bonds pay their coupons twice a year, and the series state every index in the same semi-annual terms, so the yields are compounded twice a year, as decimals.

For an index of mostly non-callable bonds, as investment grade indices largely are, the yield to worst is almost the same as the effective yield. For high yield, where most bonds are callable, it is lower, as a bond trading above its call price is expected to be called and its yield is capped there; the gap widens when yields fall and bonds rise above their call prices. Compare the yield to worst with the effective yield of the same index to see how much call risk the index carries, and with the yield of Treasuries of a similar maturity for the credit spread.

**References:**

- paper | [ICE Data Indices, Bond Index Methodologies (downloadable from the index platform)](https://indices.ice.com/){:target="_blank"}
- paper | Elton, E.J., Gruber, M.J., Agrawal, D. and Mann, C. (2001). "Explaining the Rate Spread on Corporate Bonds." The Journal of Finance, 56(1), 247-277. [https://doi.org/10.1111/0022-1082.00324](https://doi.org/10.1111/0022-1082.00324){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate and High Yield Index Semi-Annual Yield to Worst by rating](https://fred.stlouisfed.org/series/BAMLC0A4CBBBSYTW){:target="_blank"} (BAMLC0A1CAAASYTW, BAMLC0A2CAASYTW, BAMLC0A3CASYTW, BAMLC0A4CBBBSYTW, BAMLH0A1HYBBSYTW, BAMLH0A2HYBSYTW, BAMLH0A3HYCSYTW)
- source | FRED (Federal Reserve Bank of St. Louis), [ICE BofA US Corporate Index Semi-Annual Yield to Worst by maturity](https://fred.stlouisfed.org/series/BAMLC1A0C13YSYTW){:target="_blank"} (BAMLC1A0C13YSYTW, BAMLC2A0C35YSYTW, BAMLC3A0C57YSYTW, BAMLC4A0C710YSYTW, BAMLC7A0C1015YSYTW, BAMLC8A0C15PYSYTW)

**Args:**

- <u>maturity (bool, optional):</u> Whether to return the maturity yield to worst or the rating yield to worst.
Defaults to True (by maturity).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED. A
`start_date` earlier than that returns fewer rows rather than an error, and the example
below falls out of that window over time. Go to the ICE source directly for longer
histories.
- When the last calendar day of the month takes place on the weekend, weekend observations will occur as a
result of month ending accrued interest adjustments.
- The yield to worst assumes the issuer acts at the worst moment for the investor and that the bond does not
default, so for low rated bonds it still overstates what investors receive on average. Calls depend on future
rates, which the yield to worst replaces with a single worst case; the option-adjusted spread of the same
indices values the call option with a model instead. Elton, Gruber, Agrawal and Mann (2001) show that most of
the spread over Treasuries is not compensation for expected defaults, which a yield does not show.
- The ICE BofA investment grade indices hold US dollar corporate bonds publicly issued in the US domestic market
with an investment grade rating, based on the average of Moody's, S&P and Fitch, and the high yield indices
those rated below investment grade; the maturity indices split the investment grade index by remaining maturity,
the rating indices by rating.

**Returns:**

pd.DataFrame: A DataFrame containing the ICE BofA Yield to Worst. The FRED series are
published in percent and are converted to decimals here, so 5.42% is returned as 0.0542.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    start_date='2024-01-01',
    end_date='2024-01-15',
)

fixedincome.get_ice_bofa_yield_to_worst(maturity=False)
```

Which returns:

| Date       |      AAA |       AA |        A |      BBB |       BB |        B |      CCC |
|:-----------|---------:|---------:|---------:|---------:|---------:|---------:|---------:|
| 2024-01-01 |          |          |          |          |          |          |          |
| 2024-01-02 |   0.046  |   0.0475 |   0.0506 |   0.0546 |   0.0652 |   0.0796 |   0.1329 |
| 2024-01-03 |   0.0461 |   0.0475 |   0.0507 |   0.0547 |   0.0662 |   0.081  |   0.1353 |
| 2024-01-04 |   0.0468 |   0.0483 |   0.0515 |   0.0554 |   0.0665 |   0.0814 |   0.136  |
| 2024-01-05 |   0.0471 |   0.0486 |   0.0518 |   0.0557 |   0.0667 |   0.0816 |   0.1362 |
| 2024-01-08 |   0.0466 |   0.0482 |   0.0514 |   0.0553 |   0.066  |   0.0806 |   0.1359 |
| 2024-01-09 |   0.0465 |   0.0481 |   0.0513 |   0.0551 |   0.0656 |   0.0803 |   0.1353 |
| 2024-01-10 |   0.0465 |   0.0481 |   0.0512 |   0.0551 |   0.065  |   0.0795 |   0.1345 |
| 2024-01-11 |   0.0458 |   0.0473 |   0.0504 |   0.0543 |   0.0648 |   0.0793 |   0.134  |
| 2024-01-12 |   0.0453 |   0.0468 |   0.0499 |   0.0537 |   0.0642 |   0.0786 |   0.1335 |
| 2024-01-15 |   0.0452 |   0.0468 |   0.0498 |   0.0537 |   0.064  |   0.0784 |   0.1325 |

---

## get_hqm_corporate_bond_yield_curve
Retrieve the High Quality Market (HQM) corporate bond yield curve of the U.S. Department of the Treasury: the yields of high quality (AAA, AA and A rated) US corporate bonds by maturity, from 6 months to 100 years, monthly from 1984.

The High Quality Market (HQM) corporate bond yield curve is the curve of yields of high quality (AAA, AA and A rated) US corporate bonds by maturity, from 6 months to 100 years. The Treasury builds it for discounting long-dated liabilities, which is why it is the prescribed discount curve for US corporate pension obligations, and its long history makes it a natural basis for modelling how corporate yields and spreads move.

The U.S. Department of the Treasury publishes the HQM curve monthly from 1984.

There are two curves. Spot rates are zero-coupon yields, the rate to discount a single payment at that maturity, for 17 maturities. Par yields are the coupons a bond priced at par would pay, for 2, 5, 10 and 30 years, comparable to the Treasury par yield curve. Both are semi-annual bond-equivalent rates, compounded twice a year, as the Treasury publishes them, and every value is the average over the month.

Read a point on the curve as the yield on high quality corporate debt at that maturity, not as the yield of one traded bond, so it is the discount rate for long corporate liabilities rather than a price to trade at. Its shape shows how much more the market asks for a longer horizon, and its level moves with Treasury yields as well as with credit, so compare it with the Treasury par curve at the same maturity to tell the two apart.

**Also known as:** HQM curve, corporate bond yield curve, pension discount curve, AA corporate curve.

**References:**

- source | U.S. Department of the Treasury, [HQM Corporate Bond Yield Curve spot rates and par yields](https://home.treasury.gov/data/treasury-coupon-issues-and-corporate-bond-yield-curves){:target="_blank"} (`hqm_YY_YY.xls`, `hqm_qh_pars.xls`)
- source | FRED (Federal Reserve Bank of St. Louis), [High Quality Market (HQM) Corporate Bond Spot Rates and Par Yields](https://fred.stlouisfed.org/series/HQMCB10YR){:target="_blank"} (HQMCB6MT to HQMCB100YR, HQMCB2YRP to HQMCB30YRP)

**Args:**

- <u>rate (str, optional):</u> The curve. Options are: "spot" (the spot rates), "par" (the par
yields). Defaults to "spot".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The monthly average rates, indexed by month with a column per maturity.

**Notes:**

- Without a FRED API key the curve comes from the Treasury's own HQM files, which gives the same figures.
When a FRED API key is set (the `fred_api_key` parameter of the FixedIncome class), it comes from FRED,
which republishes the Treasury's curve.
- The rates are returned as decimal fractions (0.0558 for 5.58%).
- Related measures: the Treasury rates (the Treasury par yield curve), the HQM corporate bond spread.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-03-01', end_date='2026-08-31')

fixedincome.get_hqm_corporate_bond_yield_curve()[['1Y', '5Y', '10Y', '30Y', '100Y']]
```

Which returns:

|         |     1Y |     5Y |    10Y |    30Y |   100Y |
|:--------|-------:|-------:|-------:|-------:|-------:|
| 2026-03 | 0.0406 | 0.0447 | 0.0514 | 0.0614 | 0.0653 |
| 2026-04 | 0.0408 | 0.0449 | 0.0513 | 0.0612 | 0.065  |
| 2026-05 | 0.0414 | 0.0467 | 0.0528 | 0.0622 | 0.0656 |
| 2026-06 | 0.0422 | 0.0472 | 0.0527 | 0.0611 | 0.0641 |
| 2026-07 | 0.0433 | 0.0488 | 0.0545 | 0.0643 | 0.0677 |
| 2026-08 | 0.0431 | 0.0497 | 0.0558 | 0.0665 | 0.0702 |

---

## get_hqm_corporate_bond_spread
Compute the credit spread of high quality US corporate bonds per maturity: the Treasury's High Quality Market (HQM) corporate par yield minus the Treasury constant maturity yield, at 2, 5, 10 and 30 years, monthly.

The HQM corporate bond spread is the credit spread of high quality US corporate bonds per maturity: the par yield of the U.S. Treasury's High Quality Market (HQM) corporate bond yield curve minus the Treasury constant maturity yield, at 2, 5, 10 and 30 years. Both legs are par yields averaged over the month, so they are directly comparable. The spread is what investors demand for the default and liquidity risk of investment grade companies, and its shape across maturities shows how that compensation changes with time.

Unlike the ICE BofA option-adjusted spreads, of which FRED only carries the last three years, this spread covers decades, long enough to calibrate how credit spreads behave through several business cycles.

The formula for the HQM spread is as follows, for the maturities T of 2, 5, 10 and 30 years, with both yields monthly averages:

$$
\text{HQM Spread}(T) = \text{HQM Corporate Par Yield}(T) - \text{Treasury Constant Maturity Yield}(T)
$$

Read the spread as the credit compensation for investment grade companies at each maturity, so a wider value means more is asked for default and liquidity risk at that horizon. Because it subtracts a Treasury yield of the same maturity, a move in both yields that leaves the spread unchanged is a rate move and not a credit move. Read the shape across maturities as well as the level, since the compensation may rise more steeply at one horizon than at another.

**Also known as:** corporate credit spread curve, credit spread term structure, investment grade spread.

**References:**

- source | U.S. Department of the Treasury, [HQM Corporate Bond Yield Curve par yields](https://home.treasury.gov/data/treasury-coupon-issues-and-corporate-bond-yield-curves){:target="_blank"} (`hqm_qh_pars.xls`)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | FRED (Federal Reserve Bank of St. Louis), [High Quality Market (HQM) Corporate Bond Par Yields](https://fred.stlouisfed.org/series/HQMCB10YRP){:target="_blank"} (HQMCB2YRP, HQMCB5YRP, HQMCB10YRP, HQMCB30YRP)
- source | FRED (Federal Reserve Bank of St. Louis), [Market Yield on U.S. Treasury Securities at Constant Maturity](https://fred.stlouisfed.org/series/GS10){:target="_blank"} (GS2, GS5, GS10, GS30)

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The monthly spreads, indexed by month with a column per maturity.

**Notes:**

- Without a FRED API key both legs come from the Treasury, the HQM par yields from its HQM files and the
Treasury yields as the monthly averages of its daily par yield curve, rounded to two decimals in percent as
the Federal Reserve's H.15 release publishes them. That curve starts in 1990 and has no 30-year yield from
February 2002 to February 2006, so the spread without a FRED API key starts in 1990 and leaves those
30-year months empty.
- When a FRED API key is set (the `fred_api_key` parameter of the FixedIncome class), the Treasury yields are
FRED's constant maturity series, from 1984.
- The spreads are returned as decimal fractions (0.0079 for 0.79 percentage points).
- Related measures: the ICE BofA option-adjusted spread, the HQM corporate bond yield curve.
- Both yields are semi-annual bond-equivalent par yields, compounded twice a year, so the spread is a difference
of semi-annually compounded rates.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-03-01', end_date='2026-08-31')

fixedincome.get_hqm_corporate_bond_spread()
```

Which returns:

|         |     2Y |     5Y |    10Y |    30Y |
|:--------|-------:|-------:|-------:|-------:|
| 2026-03 | 0.0048 | 0.006  | 0.0078 | 0.0091 |
| 2026-04 | 0.0042 | 0.0053 | 0.0071 | 0.0084 |
| 2026-05 | 0.0037 | 0.005  | 0.007  | 0.0082 |
| 2026-06 | 0.0035 | 0.0049 | 0.0071 | 0.0083 |
| 2026-07 | 0.0035 | 0.0053 | 0.0075 | 0.0092 |
| 2026-08 | 0.0036 | 0.0056 | 0.0079 | 0.0095 |

---

## get_corporate_bond_yields
Retrieve the yields of corporate bonds of a variety of countries, by rating where the source splits them, monthly and with long histories: the input for a credit spread factor outside the United States, where corporate bond indices by rating (iBoxx, ICE BofA) are licensed data.

Corporate bond yields are what companies pay to borrow in the bond market.

The central banks of several countries publish them freely, by rating where they split them and with long histories, which makes them the input for a credit spread factor outside the United States, where corporate bond indices by rating (iBoxx, ICE BofA) are licensed data.

The yields cover Germany (all ratings together), Australia (A and BBB) and the United States (Moody's Aaa and Baa).

The yields can also be expressed as spreads over government bonds: for Germany over the yield on public debt securities outstanding (from 1956), for Australia over the Australian government bond yield of the same tenor (end of month, interpolated between 5 and 10 years for 7 years, from 2013), and for the United States over the 10-year Treasury yield.

Yields are what companies pay on their debt, and a spread over the government yield is the credit compensation on top of it. A rise in the spread with the government yield unchanged means the market charges more for corporate risk, while a rise in both is a move in rates. Judge each country against its own history, since the series differ in rating, tenor and averaging.

**Also known as:** corporate credit spread, corporate bond yield by rating, euro credit spread, BBB spread.

**References:**

- source | Deutsche Bundesbank, [Yields on debt securities outstanding issued by non-MFI corporations and by the public sector](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS/`M.I.UMR.RD.EUR.X2000.B.A.A.R.A.A._Z._Z.A`, BBSIS/`M.I.UMR.RD.EUR.S13.B.A.A.R.A.A._Z._Z.A`)
- source | Reserve Bank of Australia, [Aggregate Measures of Australian Corporate Bond Yields](https://www.rba.gov.au/statistics/tables/csv/f3-data.csv){:target="_blank"} (F3, FNFYA3M to FNFYBBB10M)
- source | Reserve Bank of Australia, [Capital Market Yields - Government Bonds](https://www.rba.gov.au/statistics/tables/csv/f2-data.csv){:target="_blank"} (F2, FCMYGBAG2D to FCMYGBAG10D)
- source | FRED (Federal Reserve Bank of St. Louis), [Moody's Seasoned Aaa and Baa Corporate Bond Yields](https://fred.stlouisfed.org/series/BAA){:target="_blank"} (AAA, BAA, DAAA, DBAA)
- source | FRED (Federal Reserve Bank of St. Louis), [Moody's Seasoned Aaa and Baa Corporate Bond Yields Relative to Yield on 10-Year Treasury Constant Maturity](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"} (AAA10Y, BAA10Y, GS10)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from
"Germany", "Australia" and "United States". Defaults to None, which
retrieves every country available, the United States only with a FRED API
key.
- <u>spread (bool, optional):</u> Whether to return the spread over government bonds
instead of the yield. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The yields (or spreads) as decimals, indexed by month with a column
per country and rating.

**Notes:**

- The United States requires a FRED API key (the `fred_api_key` of the FixedIncome class); see
the Moody's corporate bond yields for daily data.
- The yields are decimal fractions (0.0446 for 4.46%), with one column per country and rating.
- The corporate bond yields of each country:
- Germany: the average yield on debt securities outstanding of non-MFI corporations
the Bundesbank publishes monthly from 1957 (monthly averages), all ratings
together ("All ratings").
- Australia: the yields of non-financial corporate bonds rated A and BBB with a
target tenor of 3, 5, 7 and 10 years the Reserve Bank of Australia publishes from
2005 (end of month), e.g. "BBB 10Y".
- United States: Moody's seasoned Aaa and Baa corporate bond yields, from 1919.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-03-01', end_date='2026-08-31')

corporate_bond_yields = fixedincome.get_corporate_bond_yields(
    countries=['Germany', 'Australia'], spread=True
)

corporate_bond_yields.loc[
    :, (slice(None), ['All ratings', 'A 5Y', 'BBB 5Y', 'BBB 10Y'])
].droplevel(0, axis=1)
```

Which returns:

|         |   All ratings |   A 5Y |   BBB 5Y |   BBB 10Y |
|:--------|--------------:|-------:|---------:|----------:|
| 2026-03 |        0.01   | 0.0097 |   0.0123 |    0.0114 |
| 2026-04 |        0.0091 | 0.0085 |   0.011  |    0.01   |
| 2026-05 |        0.0086 | 0.0089 |   0.011  |    0.0097 |
| 2026-06 |        0.0084 | 0.0086 |   0.0103 |    0.0088 |
| 2026-07 |        0.0085 | 0.0085 |   0.0102 |    0.0086 |
| 2026-08 |        0.0085 | 0.0083 |   0.0099 |    0.0084 |

---

## get_rating_transition_matrix
Retrieve the rating transition matrix of a credit rating agency: for every rating at the start of a period, the share of ratings that ended the period in each rating category, in default or withdrawn, which shows how likely a rating is to be upgraded, downgraded or to default.

A rating transition matrix shows, for every rating at the start of a period, the share of ratings that ended the period in each rating category, in default or withdrawn: how likely a rating is to be upgraded, downgraded or to default. It is the input of rating migration and default models, such as the Jarrow-Lando-Turnbull model.

By default the matrix is withdrawal-adjusted: ratings withdrawn during the period are left out, so each row sums to 1. The matrix compares the rating at the start of the period with the rating at its end, so a default that was followed by a new rating within the period (as after a distressed exchange) shows as that new rating; the default rates count every default within the period and are the measure to calibrate default rates on.

The formula for the transition probabilities is as follows:

$$
\text{Transition Probability}_{i,j} = \frac{\text{Count}_{i,j}}{\sum \text{Count}_{i,k}}
$$

Where i is the rating at the start, j the category at the end and the sum runs over every end category k: the ratings and default, plus withdrawals only when they are kept.

A single year's matrix rests on few observations in the top and bottom rows: an AAA row with few issuers can be 100% stable one year and show a downgrade the next. The average over many years, or a longer horizon, rests on more observations, and how far the latest year deviates from it shows how unusual that year is.

**Also known as:** rating migration matrix, credit migration matrix, transition probabilities.

**References:**

- paper | Jarrow, R.A., Lando, D. and Turnbull, S.M. (1997). "A Markov Model for the Term Structure of Credit Risk Spreads." The Review of Financial Studies, 10(2), 481-523.
- source | ESMA, [Central Repository (CEREP), rating transition matrices](https://registers.esma.europa.eu/cerep-publication/){:target="_blank"} (Transition-Matrix)

**Args:**

- <u>agency (str, optional):</u> The rating agency, e.g. "S&P", "Moody's", "Fitch",
"DBRS", "Scope" or "Kroll", or the CEREP code of any registered agency.
Defaults to "S&P".
- <u>rating_type (str, optional):</u> The rated instruments. Options are: "corporate" (companies),
"sovereign" (governments), "structured_finance" (structured finance products),
"covered_bonds" (covered bonds). Defaults to "corporate".
- <u>year (int &#124; None, optional):</u> The first year of the period. Defaults to None,
which takes the latest year published.
- <u>horizon (int, optional):</u> The length of the period in years, from 1 January of
year. Defaults to 1.
- <u>probabilities (bool, optional):</u> Whether to return the share of ratings per row
instead of the number. Defaults to True.
- <u>include_withdrawals (bool, optional):</u> Whether to keep the ratings withdrawn
during the period as a "Withdrawals" column. Defaults to False.
- <u>region (str &#124; None, optional):</u> The area of the rated entities. Options are: "Africa",
"America", "Asia", "Europe", "EU members", "International", "Oceania", None (all of
them). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The transition matrix, with a row per rating at the start of the
period and a column per rating at its end.

**Notes:**

- The withdrawals can be kept as a separate "Withdrawals" column, and the counts can be returned instead of
the probabilities.
- Related measures: the default rates.
- The rating transition matrices come from CEREP, the central repository where every credit rating agency
registered in the European Union reports its ratings to ESMA, published twice a year with periods from 1989. It
covers the global ratings of agencies such as S&P, Moody's, Fitch, DBRS and Scope, for corporates
(non-financial, financial and insurance), sovereigns, structured finance and covered bonds, in each agency's own
rating scale.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date="2025-12-31")

transition_matrix = fixedincome.get_rating_transition_matrix(agency='S&P', year=2025)

transition_matrix.loc['AAA':'CCC', ['AAA', 'AA', 'A', 'BBB', 'BB', 'B', 'CCC', 'D']]
```

Which returns:

| From Rating   |   AAA |     AA |      A |    BBB |     BB |      B |    CCC |      D |
|:--------------|------:|-------:|-------:|-------:|-------:|-------:|-------:|-------:|
| AAA           |     1 | 0      | 0      | 0      | 0      | 0      | 0      | 0      |
| AA            |     0 | 0.9518 | 0.0482 | 0      | 0      | 0      | 0      | 0      |
| A             |     0 | 0.0135 | 0.9646 | 0.0219 | 0      | 0      | 0      | 0      |
| BBB           |     0 | 0.0006 | 0.0355 | 0.9563 | 0.007  | 0.0006 | 0      | 0      |
| BB            |     0 | 0      | 0      | 0.0353 | 0.9283 | 0.0353 | 0.0011 | 0      |
| B             |     0 | 0      | 0      | 0      | 0.0387 | 0.9001 | 0.0558 | 0.0023 |
| CCC           |     0 | 0      | 0      | 0      | 0      | 0.18   | 0.76   | 0.03   |

---

## get_default_rates
Retrieve the one-year default rates per rating of a credit rating agency, year by year from 1989: the share of the ratings outstanding at the start of each year that defaulted within it.

The one-year default rate of a rating is the share of the ratings outstanding at the start of a year that defaulted within it. The history of default rates per rating calibrates the default intensity of credit risk models and shows how defaults vary from year to year.

The default rates come from CEREP, the central repository where every credit rating agency registered in the European Union reports its ratings to ESMA, in each agency's own rating scale (AAA to C for S&P and Fitch, Aaa to C for Moody's), year by year from 1989.

Default rates rise steeply down the rating scale, from close to zero for investment grade to tens of percent a year for CCC, and a probability of default calibrated on the calm years of the history is lower than one calibrated on its worst years. Rates for the top ratings rest on very few defaults.

The rate is the share of a rating's issuers that defaulted within one year, a frequency across many companies and not the probability for any one of them. A high value in a single year marks a bad year for that rating, so judge a rating by its average across the years rather than by one of them.

**Also known as:** default frequency, annual default rate by rating, historical default rates.

**References:**

- source | ESMA, [Central Repository (CEREP), default rates](https://registers.esma.europa.eu/cerep-publication/){:target="_blank"} (Default-Rate)

**Args:**

- <u>agency (str, optional):</u> The rating agency, e.g. "S&P", "Moody's", "Fitch",
"DBRS", "Scope" or "Kroll", or the CEREP code of any registered agency.
Defaults to "S&P".
- <u>rating_type (str, optional):</u> The rated instruments. Options are: "corporate" (companies),
"sovereign" (governments), "structured_finance" (structured finance products),
"covered_bonds" (covered bonds). Defaults to "corporate".
- <u>region (str &#124; None, optional):</u> The area of the rated entities. Options are: "Africa",
"America", "Asia", "Europe", "EU members", "International", "Oceania", None (all of
them). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The default rates as decimals, indexed by year with a column per
rating.

**Notes:**

- Only the years between the start and end date are retrieved, one request per year. CEREP answers slowly
(up to half a minute per year), so a long history takes a few minutes the first time; each year is cached
afterwards.
- The years before an agency reported to CEREP read as zero defaults and are left out, so the history starts
at the first year with a default.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2018-01-01', end_date='2025-12-31')

default_rates = fixedincome.get_default_rates(agency='S&P')

default_rates[['BBB', 'BB', 'B', 'CCC']]
```

Which returns:

|      |    BBB |     BB |      B |    CCC |
|:-----|-------:|-------:|-------:|-------:|
| 2018 | 0      | 0      | 0.0094 | 0.2617 |
| 2019 | 0.0016 | 0      | 0.0182 | 0.3534 |
| 2020 | 0      | 0.0097 | 0.038  | 0.4661 |
| 2021 | 0      | 0      | 0.0039 | 0.0895 |
| 2022 | 0      | 0.0046 | 0.0115 | 0.1402 |
| 2023 | 0.0006 | 0.001  | 0.0138 | 0.3116 |
| 2024 | 0      | 0.0021 | 0.0188 | 0.2852 |
| 2025 | 0      | 0.0011 | 0.0146 | 0.252  |

---

## get_implied_default_probability
Calculate the default probabilities that credit spreads imply: how likely the market prices a default of an issuer of each rating within each horizon.

An implied default probability is the likelihood of default that the market prices into credit spreads. Investors in a corporate bond are compensated for the loss they expect from a default, so with a constant default intensity (hazard rate) λ and a share R recovered on default the spread s is about λ (1 - R), the "credit triangle":

λ = s / (1 - R), P(default within t years) = 1 - e^(-λt)

The spreads are the ICE BofA option-adjusted spreads of the US corporate bond indices per rating (AAA to CCC), semi-annually compounded spreads over the Treasury curve, and the hazard rate is a continuously compounded intensity.

Spreads also pay for liquidity and for the uncertainty of the losses, so these risk-neutral probabilities are higher than the default rates that are observed historically; the gap is the credit risk premium.

The probability is what the spread implies under the assumed recovery and piecewise flat hazard rates, so it is the market's price for default and not a forecast of it, and a different recovery share moves it directly. A value above the historical default rate of the same rating is expected, since the spread also pays for liquidity and risk.

**Also known as:** implied default probability, hazard rate, credit triangle, risk-neutral default probability.

**References:**

- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 24.

**Args:**

- <u>ratings (list[str] &#124; str &#124; None, optional):</u> The ratings: "AAA", "AA", "A", "BBB",
"BB", "B" or "CCC", as a list or a comma-separated string. Defaults to None,
every rating.
- <u>recovery_rate (float, optional):</u> The share of the face value recovered on
default, the scenario the probabilities assume. Defaults to 0.4, about the
average recovery of senior unsecured bonds.
- <u>horizons (list[float] &#124; str &#124; None, optional):</u> The horizons in years, as a list or
a comma-separated string. Defaults to None, which uses 1, 3, 5 and 10 years.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Spread, the Hazard Rate and the default probability per horizon
as decimals, with a row per rating.

**Notes:**

- The spreads are the latest up to the end date, which need a FRED API key.
- For a spread of your own, use `short_rate_model.get_implied_default_probability`.
- Related measures: the default rates, the survival curve.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date="2026-11-05", fred_api_key="your_fred_api_key")

fixedincome.get_implied_default_probability()
```

Which returns:

| Rating   |   Spread |   Hazard Rate |   1Y Default Probability |   3Y Default Probability |   5Y Default Probability |   10Y Default Probability |
|:---------|---------:|--------------:|-------------------------:|-------------------------:|-------------------------:|--------------------------:|
| AAA      |   0.0048 |        0.008  |                   0.008  |                   0.0237 |                   0.0392 |                    0.0769 |
| AA       |   0.0069 |        0.0115 |                   0.0114 |                   0.0339 |                   0.0559 |                    0.1086 |
| A        |   0.0077 |        0.0128 |                   0.0128 |                   0.0378 |                   0.0622 |                    0.1204 |
| BBB      |   0.0116 |        0.0193 |                   0.0191 |                   0.0564 |                   0.0921 |                    0.1758 |
| BB       |   0.0213 |        0.0355 |                   0.0349 |                   0.101  |                   0.1626 |                    0.2988 |
| B        |   0.0367 |        0.0612 |                   0.0593 |                   0.1676 |                   0.2635 |                    0.4576 |
| CCC      |   0.132  |        0.22   |                   0.1975 |                   0.4831 |                   0.6671 |                    0.8892 |

---

## get_survival_curve
Bootstrap survival curves, the probability that a US corporate issuer has not defaulted after each horizon, from the ICE BofA option-adjusted spreads.

A survival curve gives the probability that an issuer has not defaulted after each horizon. Here the default time follows a hazard rate that is piecewise flat: constant between the maturities of the spreads it is bootstrapped from and held at its last value beyond them (Jarrow and Turnbull, 1995; O'Kane, 2008, ch. 7), bootstrapped from the ICE BofA option-adjusted spreads of US corporate bonds.

Each spread is read as a bond that trades at par: its coupon is the par yield of the Treasury zero-coupon curve plus the spread. The hazard rate up to its maturity is solved, in maturity order with the earlier ones fixed, so that the bond priced on the Treasury curve with that default risk is worth par again, every coupon and the principal paid only on survival and the recovery rate times the face value paid at default.

The formula for the survival curve is as follows:

$$
D_{s,t} = P_{t} \cdot \left(1 + \frac{s_{i}}{2}\right)^{-2 \cdot t}
$$

$$
c_{i} = \frac{2 \cdot (1 - D_{s}(T_{i}))}{\sum D_{s}(t_{k})}
$$

$$
\frac{c_{i}}{2} \cdot \sum \left(P(t_{k}) \cdot Q(t_{k})\right) + P(T_{i}) \cdot Q(T_{i}) + R \cdot \text{Integral}(0, T_{i}, P_{t} \cdot \lambda_{t} \cdot Q_{t}) = 1
$$

$$
Q_{t} = \exp\left(-\sum_{j=1}^{i} \lambda_{j} \cdot \max\left(\min\left(t, T_{j}\right) - T_{j-1}, 0\right)\right)
$$

Where the par pricing condition, the equation equal to 1, is solved for the hazard rate $$\lambda_{i}$$ up to $$T_{i}$$ with the earlier ones fixed, $$D_{s}$$ is the discount factor of the spread curve, $$c_{i}$$ the par coupon, $$\text{Integral}(a, b, f)$$ the integral of f over t from a to b (lambda(t) * Q(t) * dt = -dQ(t)), $$s_{i}$$ is the option-adjusted spread of maturity $$T_{i}$$, compounded twice a year as ICE adds it to the semi-annual Treasury rates (an option-adjusted spread is a Z-spread once the call options are taken out), $$P_{t} = (1 + r_{t})^{-t}$$ the discount factor of the annually compounded US Treasury zero-coupon curve, $$t_{k}$$ the semi-annual coupon dates and R the recovery rate.

Spreads also pay for liquidity and the uncertainty of losses, so these risk-neutral survival probabilities are below those of the default rates observed.

**Also known as:** hazard rate curve, default probability term structure.

**References:**

- paper | Jarrow, R.A. and Turnbull, S.M. (1995). "Pricing Derivatives on Financial Securities Subject to Credit Risk." The Journal of Finance, 50(1), 53-85.
- paper | O'Kane, D. (2008). "Modelling Single-name and Multi-name Credit Derivatives." Wiley, ch. 3 and 7.
- paper | Markit (2009). "ISDA CDS Standard Model."
- library | Referenced against QuantLib's [HazardRateCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_interpolated_hazard_rate_curve.html){:target="_blank"}
- library | Referenced against QuantLib's [RiskyBondEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_risky_bond_engine.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [PiecewiseFlatHazardRate](https://www.quantlib.org/reference/class_quant_lib_1_1_piecewise_default_curve.html){:target="_blank"}

**Args:**

- <u>maturity (bool, optional):</u> Whether to bootstrap one curve from the maturity buckets
of the US Corporate Index, or a flat curve per rating. Defaults to True (by
maturity).
- <u>ratings (list[str] &#124; str &#124; None, optional):</u> The ratings: "AAA", "AA", "A", "BBB",
"BB", "B" or "CCC", as a list or a comma-separated string; giving them returns
the curves by rating. Defaults to None, every rating when maturity is False.
- <u>recovery_rate (float, optional):</u> The share of the face value recovered on
default. Defaults to 0.4, about the average recovery of senior unsecured bonds
and the ISDA standard.
- <u>horizons (list[float] &#124; str &#124; None, optional):</u> The horizons in years or as labels
such as "6M", as a list or a comma-separated string. Defaults to None, which
uses 1, 2, 3, 5, 7, 10, 15, 20 and 30 years.
- <u>hazard_rates (bool, optional):</u> Whether to return the hazard rate in force at each
horizon (continuous, per year) instead of the survival probability. Defaults
to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the FixedIncome rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The survival probabilities (or hazard rates) as decimals, with a row
per horizon and a column per curve: Corporate by maturity, or the ratings.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED,
so the end date must lie within them. The hazard rate between two maturities is a
forward rate of default: where the spreads flatten between two buckets, it falls
below the hazard rate of the bucket before.
- The spreads are the latest up to the end date, and the Treasury curve, as in the zero coupon curve, the
one of the same day (or the last day before it).
- Related measures: the implied default probability (the credit triangle), the default rates,
the credit default swap spread.
- By maturity, the curve is bootstrapped from the six maturity buckets of the ICE BofA US Corporate Index
(investment grade), each taken at its middle: 2, 4, 6, 8.5 and 12.5 years, and 20 years for 15+ years. By
rating, each rating index (AAA to CCC and lower) has a single spread and so a flat hazard rate, bootstrapped
from a par bond of 7 years; the hazard rate moves by less than 0.2% between 5 and 10 years.
- The default integral of the survival curve is exact on the grid of the curve, hazard rate and coupon dates (ISDA
CDS Standard Model). The credit triangle λ ≈ s / (1 - R) is its first-order version.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date="2026-11-05", fred_api_key="your_fred_api_key")

fixedincome.get_survival_curve(maturity=False)
```

Which returns:

| Maturity   |    AAA |     AA |      A |    BBB |     BB |      B |    CCC |
|:-----------|-------:|-------:|-------:|-------:|-------:|-------:|-------:|
| 1Y         | 0.9921 | 0.9887 | 0.9873 | 0.981  | 0.9656 | 0.9418 | 0.8124 |
| 2Y         | 0.9842 | 0.9774 | 0.9749 | 0.9624 | 0.9323 | 0.887  | 0.66   |
| 3Y         | 0.9764 | 0.9663 | 0.9625 | 0.9442 | 0.9003 | 0.8353 | 0.5361 |
| 5Y         | 0.961  | 0.9445 | 0.9383 | 0.9087 | 0.8394 | 0.7409 | 0.3538 |
| 7Y         | 0.9459 | 0.9232 | 0.9147 | 0.8745 | 0.7826 | 0.6572 | 0.2335 |
| 10Y        | 0.9236 | 0.8921 | 0.8805 | 0.8257 | 0.7045 | 0.549  | 0.1252 |
| 15Y        | 0.8876 | 0.8427 | 0.8261 | 0.7503 | 0.5913 | 0.4067 | 0.0443 |
| 20Y        | 0.8531 | 0.7959 | 0.7752 | 0.6818 | 0.4963 | 0.3014 | 0.0157 |
| 30Y        | 0.7879 | 0.7101 | 0.6825 | 0.563  | 0.3497 | 0.1654 | 0.002  |

---

## get_credit_default_swap_spread
Calculate the CDS-equivalent spreads of US corporate credit: the spread a protection buyer would pay each year to insure against a default of an issuer with that credit, by maturity or by rating.

A credit default swap (CDS) insures against the default of an issuer: the protection buyer pays a spread each year, and receives the loss on default. The CDS-equivalent spreads are the par spreads of credit default swaps on the survival curves the ICE BofA option-adjusted spreads imply, which turns the spreads of US corporate bonds into CDS spreads.

The formula for the CDS spread is as follows:

$$
\text{RPV}_{01} = \sum \left(\tau_{k} \cdot P(t_{k}) \cdot Q(t_{k})\right) + \frac{365}{360} \cdot \sum \text{Integral}(t_{k-1}, t_{k}, (t - t_{k-1}) \cdot P_{t} \cdot \lambda_{t} \cdot Q_{t})
$$

$$
\text{Protection Leg} = (1 - R) \cdot \text{Integral}(0, T, P_{t} \cdot \lambda_{t} \cdot Q_{t})
$$

$$
\text{CDS Spread} = \frac{\text{Protection Leg}}{\text{RPV}_{01}}
$$

Where $$\text{RPV}_{01}$$ is the risky annuity (RPV01), $$\text{Integral}(a, b, f)$$ the integral of f over t from a to b, $$\lambda_{t}$$ the hazard rate (lambda(t) * Q(t) * dt = -dQ(t)), $$\tau_{k}$$ the ACT/360 accrual of the k-th quarter, $$P_{t} = (1 + r_{t})^{-t}$$ the discount factor of the annually compounded US Treasury zero-coupon curve, $$Q_{t}$$ the survival probability of the piecewise flat hazard rate curve and R the recovery rate. The spread is a simple annual rate on that ACT/360 accrual.

The gap between a CDS-equivalent spread and the bond spread at the same maturity is a model basis: a bond loses its price less the recovery at default while a CDS pays the face value less the recovery, and the CDS premium stops at default. Traded CDS spreads also differ by the liquidity of each market, the cheapest-to-deliver option and the funding of the bonds.

**Also known as:** CDS spread, CDS-equivalent spread, credit default swap premium, bond-implied CDS spread.

**References:**

- paper | O'Kane, D. (2008). "Modelling Single-name and Multi-name Credit Derivatives." Wiley, ch. 5 to 7.
- paper | Markit (2009). "ISDA CDS Standard Model."
- paper | Hull, J.C. and White, A. (2000). "Valuing Credit Default Swaps I: No Counterparty Default Risk." The Journal of Derivatives, 8(1), 29-40.
- library | Referenced against QuantLib's [CreditDefaultSwap](https://www.quantlib.org/reference/class_quant_lib_1_1_credit_default_swap.html){:target="_blank"}
- library | Referenced against QuantLib's [IsdaCdsEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_isda_cds_engine.html){:target="_blank"}
- library | Shares similar logic as FinancePy's [CDS](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/credit/cds.py#L262){:target="_blank"}

**Args:**

- <u>maturity (bool, optional):</u> Whether to use the survival curve of the maturity
buckets of the US Corporate Index, or one per rating. Defaults to True (by
maturity).
- <u>ratings (list[str] &#124; str &#124; None, optional):</u> The ratings: "AAA", "AA", "A", "BBB",
"BB", "B" or "CCC", as a list or a comma-separated string; giving them returns
the spreads by rating. Defaults to None, every rating when maturity is False.
- <u>recovery_rate (float, optional):</u> The share of the face value recovered on
default, for the bonds and the swaps alike. Defaults to 0.4, the ISDA standard
for senior unsecured debt.
- <u>tenors (list[float] &#124; str &#124; None, optional):</u> The tenors of the swaps in years or as
labels such as "6M", as a list or a comma-separated string. Defaults to None,
which uses 1, 3, 5, 7 and 10 years.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the FixedIncome rounding.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The par CDS spreads as decimals (0.01 for 100 basis points), with a
row per tenor and a column per curve: Corporate by maturity, or the ratings.

**Notes:**

ICE licenses only the most recent three years of every ICE BofA series to FRED,
so the end date must lie within them.
- The survival curves are calculated as in the survival curve.
- For a single name with spreads or hazard rates of your own, use `cds_model.get_credit_default_swap` and
`cds_model.get_cds_implied_hazard_rates`.
- The integrals are exact on the grid of the curve, hazard rate and premium dates, as in the standard model. The
spreads are discounted on the Treasury curve, the curve the option-adjusted spreads are measured over, rather
than the swap curve dealers use, and the protection starts today without the standard model's step-in day.
- The credit default swaps follow the ISDA CDS Standard Model: the premium is paid quarterly on an ACT/360 basis,
the premium accrued since the last payment is paid on default, and the protection pays ($$1 - R$$) of the
notional at the time of default. The par spread is the premium at which both legs are worth the same.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date="2026-11-05", fred_api_key="your_fred_api_key")

fixedincome.get_credit_default_swap_spread()
```

Which returns:

| Maturity   |   Corporate |
|:-----------|------------:|
| 1Y         |      0.0061 |
| 3Y         |      0.0075 |
| 5Y         |      0.0091 |
| 7Y         |      0.0104 |
| 10Y        |      0.011  |

---

## get_moodys_corporate_bond_yields
Retrieve Moody's seasoned corporate bond yields for Aaa (the highest rating) and Baa (the lowest investment grade rating) US corporate bonds: what the safest and the riskiest investment grade companies pay to borrow, daily from 1986 and monthly from 1919.

Moody's seasoned corporate bond yields are the yields of US corporate bonds rated Aaa (the highest rating) and Baa (the lowest investment grade rating). They show what the safest and the riskiest investment grade companies pay to borrow, daily from 1986 and monthly from 1919.

Moody's publishes the yields and FRED (Federal Reserve Bank of St. Louis) republishes them.

The yields can also be expressed as spreads over the 10-year Treasury yield, together with the Baa minus Aaa spread, a measure of default risk close to the default spread of Fama and French (1989), which they find is high when business conditions are poor. Monthly spreads start in 1953, when the monthly 10-year Treasury yield does.

The formula for the spreads is as follows:

$$
\text{Aaa} = \text{Aaa Yield} - \text{Treasury Yield}_{10}
$$

$$
\text{Baa} = \text{Baa Yield} - \text{Treasury Yield}_{10}
$$

$$
\text{Baa} - \text{Aaa} = \text{Baa Yield} - \text{Aaa Yield}
$$

Where $$\text{Treasury Yield}_{10}$$ is the 10-year Treasury yield. Monthly spreads subtract the monthly average 10-year Treasury constant maturity yield; daily spreads are the ones FRED publishes against the daily 10-year yield.

Read the Aaa and Baa yields as what the safest and the riskiest investment grade companies pay to borrow, and the Baa minus Aaa gap as the extra compensation for default risk inside investment grade. A widening gap with the Treasury yield unchanged means the market asks more for the risk of the lower rated group, though the gap also carries some liquidity, so read it against its own history rather than against a fixed level.

**Also known as:** Moody's Aaa, Moody's Baa, Moody's seasoned corporate bond yields.

**References:**

- paper | Fama, E.F. and French, K.R. (1989). "Business Conditions and Expected Returns on Stocks and Bonds." Journal of Financial Economics, 25(1), 23-49.
- source | FRED (Federal Reserve Bank of St. Louis), [Moody's Seasoned Aaa and Baa Corporate Bond Yields](https://fred.stlouisfed.org/series/DBAA){:target="_blank"} (DAAA, DBAA, AAA, BAA)
- source | FRED (Federal Reserve Bank of St. Louis), [Moody's Seasoned Aaa and Baa Corporate Bond Yields Relative to Yield on 10-Year Treasury Constant Maturity](https://fred.stlouisfed.org/series/BAA10Y){:target="_blank"} (AAA10Y, BAA10Y)
- source | FRED (Federal Reserve Bank of St. Louis), [Market Yield on U.S. Treasury Securities at 10-Year Constant Maturity](https://fred.stlouisfed.org/series/GS10){:target="_blank"} (GS10)

**Args:**

- <u>period (str, optional):</u> The frequency of the data. Options are: "daily" (daily),
"weekly" (the last day of every week), "monthly" (monthly averages), "quarterly"
and "yearly" (the averages of the monthly averages of the complete quarters and
years). Defaults to "daily".
- <u>spread (bool, optional):</u> Whether to return the spreads over the 10-year Treasury
yield instead of the yields. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The "Aaa" and "Baa" yields, or as spreads the "Aaa", "Baa" and
"Baa - Aaa" spreads.

**Notes:**

- Monthly values are the averages over the month, as Moody's publishes them; weekly values are the yields on
the last day of each week (weeks end on Friday).
- The spread of Baa over Aaa yields is the "Baa - Aaa" column.
- The data comes from FRED, so a free FRED API key is required. The yields and spreads are returned as decimal
fractions (0.0675 for 6.75%).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-03-01', end_date='2026-08-31')

fixedincome.get_moodys_corporate_bond_yields(period='monthly', spread=True)
```

Which returns:

|         |    Aaa |    Baa |   Baa - Aaa |
|:--------|-------:|-------:|------------:|
| 2026-03 | 0.0123 | 0.0179 |      0.0056 |
| 2026-04 | 0.011  | 0.0171 |      0.0061 |
| 2026-05 | 0.0108 | 0.0162 |      0.0054 |
| 2026-06 | 0.0105 | 0.0153 |      0.0048 |
| 2026-07 | 0.0116 | 0.0159 |      0.0043 |
| 2026-08 | 0.012  | 0.0164 |      0.0044 |

---

## get_excess_bond_premium
Retrieve the credit spread of Gilchrist and Zakrajšek (2012) and its excess bond premium, monthly from 1973, as the Federal Reserve Board updates them.

The GZ credit spread of Gilchrist and Zakrajšek (2012) is the average spread of US corporate bonds over Treasuries with the same cash flows, built bond by bond from the secondary market. The excess bond premium is the part of that spread that expected defaults do not explain: a measure of investors' appetite for credit risk, which Gilchrist and Zakrajšek (2012) find predicts economic activity. It answers whether credit is expensive because defaults are expected or because lenders have pulled back, and the second is the one that foreshadows recessions.

Gilchrist and Zakrajšek build the spread from the prices of senior unsecured bonds of US non-financial companies. Each bond's spread is its yield minus the yield of a synthetic Treasury security with exactly the same cash flows, priced off the Treasury zero-coupon curve, so the spread is free of differences in maturity and coupon:

$$
S_{i,t} = y_{i,t} - y_{i,t}^{f}
$$

$$
\text{GZ Spread}_{t} = \operatorname{mean}\left(S_{i,t}\right)
$$

Where $$y_{i,t}$$ is the yield of bond i in month t and $$y_{i,t}^{f}$$ that of its synthetic Treasury. To split the spread, they regress the log spread of every bond on the issuer's distance to default (from the Merton model, a measure of the expected default risk) and the bond's characteristics $$Z_{i,t}$$ (such as its duration, amount outstanding, coupon, age and whether it is callable), and the excess bond premium is the average gap between the spreads and the spreads that regression predicts:

$$
\ln\left(S_{i,t}\right) = \beta \cdot \text{DD}_{i,t} + \gamma^{T} \cdot Z_{i,t} + \epsilon_{i,t}
$$

$$
\text{Fitted S}_{i,t} = \exp\left(\beta \cdot \text{DD}_{i,t} + \gamma^{T} \cdot Z_{i,t} + \frac{\sigma^{2}}{2}\right)
$$

$$
\text{EBP}_{t} = \operatorname{mean}\left(S_{i,t} - \text{Fitted S}_{i,t}\right)
$$

Where $$\sigma$$ is the standard deviation of the regression errors $$\epsilon$$. The spread and premium are decimals, the recession probability that comes with them a fraction.

A rising premium means investors demand more for credit risk than default expectations justify, a sign that the risk-bearing capacity of lenders is shrinking; Gilchrist and Zakrajšek find that it predicts lower employment and output and has more predictive power than the GZ spread as a whole. A premium near zero is normal and a negative one points to loose credit conditions. The recession probability puts the premium on a scale that is easier to read, and the financial stress index measures stress across all markets.

**Also known as:** GZ spread, Gilchrist-Zakrajšek spread, EBP.

**References:**

- paper | Gilchrist, S., & Zakrajšek, E. (2012). Credit Spreads and Business Cycle Fluctuations. American Economic Review, 102(4), 1692-1720. [https://doi.org/10.1257/aer.102.4.1692](https://doi.org/10.1257/aer.102.4.1692){:target="_blank"}
- paper | Favara, G., Gilchrist, S., Lewis, K.F. and Zakrajšek, E. (2016). Federal Reserve Board, Updating the Recession Risk and the Excess Bond Premium: [https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html){:target="_blank"}
- source | Federal Reserve Board, [GZ credit spread and excess bond premium](https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv){:target="_blank"} (`ebp_csv`)

**Args:**

- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The "GZ Credit Spread", "Excess Bond Premium" and "Recession
Probability", indexed by month.

**Notes:**

- The recession probability is the Recession Probability column.
- The spread and premium are returned as decimal fractions (0.0084 for 0.84 percentage points) and the
probability as a fraction (0.108 for 10.8%).
- The excess bond premium is an estimate, so its values depend on the model and on the sample of bonds. It
covers US non-financial companies only, so stress among banks or abroad shows only through its effect on US
corporate bonds. The premium is a residual, so it absorbs anything the model leaves out, such as liquidity in
the bond market, not only risk appetite.
- The Federal Reserve Board updates the excess bond premium monthly from 1973, with the probability of a recession
over the next twelve months that a probit model of the premium and other financial indicators implies (Favara,
Gilchrist, Lewis and Zakrajšek, 2016).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-02-01', end_date='2026-07-31')

fixedincome.get_excess_bond_premium()
```

Which returns:

| date    |   GZ Credit Spread |   Excess Bond Premium |   Recession Probability |
|:--------|-------------------:|----------------------:|------------------------:|
| 2026-02 |             0.0097 |               -0.0026 |                  0.1222 |
| 2026-03 |             0.0103 |               -0.0026 |                  0.1208 |
| 2026-04 |             0.0092 |               -0.002  |                  0.1374 |
| 2026-05 |             0.0083 |               -0.0037 |                  0.0951 |
| 2026-06 |             0.0086 |               -0.0028 |                  0.1152 |
| 2026-07 |             0.0084 |               -0.0031 |                  0.1093 |

---

## get_corporate_borrowing_cost
Retrieve the composite cost of borrowing for non-financial corporations the European Central Bank publishes monthly from 2003, for the euro area and every member: the average interest rate on new bank loans to companies across maturities and loan sizes.

The composite cost of borrowing for non-financial corporations is the average interest rate on new bank loans to companies across maturities and loan sizes. It answers what companies pay for bank credit, a large source of debt financing in the euro area, and so how the ECB's policy rates pass through to the economy.

The European Central Bank publishes the cost of borrowing monthly from 2003 for the euro area and every member.

The formula for the composite cost of borrowing is as follows:

$$
\text{Cost of Borrowing} = \sum_{k=1}^{K} w_{k} \cdot r_{k}
$$

Where $$r_{k}$$ is the rate on new loans of category k (short and long rate fixation, small and large loans) and $$w_{k}$$ its share of the new business volume. It is an annualised agreed rate: the rate the bank and the company agree on, converted to a rate compounded once a year, as a decimal.

A rising cost of borrowing tightens financing for companies and usually follows the policy rates and the Euribor with a lag, as loans reprice. The gap between member states shows fragmentation: in the euro area debt crisis companies in some countries paid far more than in others for the same policy rate. Compare it with the Euribor and the ECB's policy rates to see how much of a change passed through, and with the corporate bond yields of the ICE BofA indices, as large companies can borrow in the bond market instead.

**Also known as:** cost of borrowing for corporations, euro area lending rate, corporate credit cost.

**References:**

- paper | [European Central Bank, Composite cost of borrowing indicators](https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/bank_interest_rates/composite_cost_of_borrowing/html/index.en.html){:target="_blank"}
- source | European Central Bank, [Composite cost of borrowing indicator for new loans to non-financial corporations](https://data.ecb.europa.eu/data/datasets/MIR){:target="_blank"} (MIR/M..B.A2I.AM.R.A.2240.EUR.N)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to include, e.g.
'Euro Area' or ['Germany', 'Italy']. Defaults to None, which returns all of them.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The rate, indexed by month with a column per country.

**Notes:**

- The rate is a decimal fraction (0.0377 for 3.77%).
- The cost of borrowing covers new business only, so it moves faster than the average rate companies pay on
their existing debt. The agreed rate leaves out fees and other charges of the loan, so the total cost of a
loan is higher. A change in the mix of loans, such as more short-term borrowing when short rates are low,
moves the composite without any change in the price of a given loan. It is unlike euro area corporate bond
indices, which are licensed data, in that it is freely available.
- The ECB builds the composite cost of borrowing from its MFI interest rate statistics: the banks of every member
report the rates on the new loans they grant each month, by maturity and size, and the composite weighs the
rates of these loan categories by their new business volumes into one rate per country.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-03-01', end_date='2026-08-31')

fixedincome.get_corporate_borrowing_cost(
    countries=['Euro Area', 'Germany', 'France', 'Italy', 'Spain']
)
```

Which returns:

|         |   Euro Area |   Germany |   France |   Italy |   Spain |
|:--------|------------:|----------:|---------:|--------:|--------:|
| 2026-03 |      0.0358 |    0.0381 |   0.035  |  0.0349 |  0.0328 |
| 2026-04 |      0.0362 |    0.0378 |   0.0353 |  0.0365 |  0.0345 |
| 2026-05 |      0.0363 |    0.0372 |   0.0352 |  0.0377 |  0.0351 |
| 2026-06 |      0.0379 |    0.04   |   0.0367 |  0.0377 |  0.0355 |
| 2026-07 |      0.038  |    0.0398 |   0.0363 |  0.0386 |  0.037  |
| 2026-08 |      0.0377 |    0.0388 |   0.037  |  0.0385 |  0.0363 |

---

## get_financial_stress_index
Retrieve the Composite Indicator of Systemic Stress (CISS) the European Central Bank publishes daily for the euro area, its largest members, the United Kingdom, the United States and China, back to 1980 for some.

The Composite Indicator of Systemic Stress (CISS) is an index of financial stress (Hollo, Kremer and Lo Duca, 2012). It answers how stressed the financial system is as a whole, rather than one market, and so whether a sell-off is a market correction or a systemic event that threatens lending and growth.

The European Central Bank publishes the CISS daily for the euro area, its largest members, the United Kingdom, the United States and China, back to 1980 for some.

A rising CISS means stress is building and spreading across markets. It peaked in 2008 and in the euro area debt crisis. Hollo, Kremer and Lo Duca find that high readings go with a weakening of economic activity, which makes it a gauge of when financial conditions turn from a market matter into a macroeconomic one. Compare countries to see where stress starts and how it spreads, and read it with the excess bond premium, which measures stress in the US corporate bond market alone.

The ranking against its own history makes the CISS a relative measure: a value of 0.5 means stress is high compared with the past of the series, not that half of a crisis has occurred, and a new extreme can only push it towards 1.

**Also known as:** CISS, Composite Indicator of Systemic Stress, financial stress index.

**References:**

- paper | Hollo, D., Kremer, M., & Lo Duca, M. (2012). CISS - A Composite Indicator of Systemic Stress in the Financial System. ECB Working Paper No. 1426. [https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf](https://www.ecb.europa.eu/pub/pdf/scpwps/ecbwp1426.pdf){:target="_blank"}
- source | European Central Bank, [Composite Indicator of Systemic Stress](https://data.ecb.europa.eu/data/datasets/CISS){:target="_blank"} (CISS/D..Z0Z.4F.EC.SS_CIN.IDX)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The areas to include, e.g. 'Euro Area'
or ['United States', 'United Kingdom']. Defaults to None, which returns all of them.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly",
"monthly". Defaults to "daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The index, indexed by date with a column per area.

**Notes:**

- Weekly and monthly periods take the index on the last day of each period.
- The CISS combines stress in five segments of the financial system: money markets, bond markets, equity
markets, financial intermediaries and foreign exchange markets. Each segment is measured by a few market
indicators, such as realized volatilities, spreads and the largest losses over a window, each turned into a
number between 0 and 1 by its rank in its own history (its empirical distribution function), so that the
indicators are comparable. The segments are then combined as in portfolio theory, weighting them by their
correlations over time: when the segments are stressed at the same time, the index rises far more than when
one segment is stressed alone. The result is a number between 0 (calm) and 1 (crisis).
- The CISS measures stress in prices, not in balance sheets, so a build-up of risk in quiet markets shows as low
stress until prices react.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-04-01', end_date='2026-09-30')

fixedincome.get_financial_stress_index(
    countries=['Euro Area', 'United States', 'United Kingdom', 'China'], period='monthly'
)
```

Which returns:

|         |   Euro Area |   United States |   United Kingdom |   China |
|:--------|------------:|----------------:|-----------------:|--------:|
| 2026-04 |      0.004  |          0.0134 |           0.0222 |  0.0199 |
| 2026-05 |      0.0058 |          0.0069 |           0.0309 |  0.0059 |
| 2026-06 |      0.0098 |          0.0095 |           0.0072 |  0.0308 |
| 2026-07 |      0.0129 |          0.0493 |           0.0075 |  0.0209 |
| 2026-08 |      0.0205 |          0.0194 |           0.0011 |  0.0072 |
| 2026-09 |      0.0133 |          0.0091 |           0.0122 |  0.0015 |

---

## get_forward_rate
Calculate the implied forward rates between pairs of maturities of a country's zero-coupon (spot) yield curve on a day: the interest rate, implied by that day's curve, for a loan that starts at a future date.

A forward rate is the interest rate, implied by today's zero-coupon curve, for a loan that starts at a future date and ends at a later one. Borrowing for the long maturity, or for the near maturity and then again at the forward rate, must cost the same. The forward rate follows from this no-arbitrage pricing rather than being a forecast of future rates, and it contains a term premium. It answers what rate can be locked in today for a future period, the rate behind forward rate agreements, rate futures and the pricing of floating-rate cash flows.

The formula for the forward rate is as follows:

$$
\text{Forward Rate} = \left(\frac{(1 + r_{2})^{t_{2}}}{(1 + r_{1})^{t_{1}}}\right)^{1/(t_{2} - t_{1})} - 1
$$

Where $$r_{1}$$ is the zero-coupon rate at the near maturity $$t_{1}$$ and $$r_{2}$$ the zero-coupon rate at the far maturity $$t_{2}$$, in years, both read from the country's curve on the date with the chosen interpolation. The zero-coupon curve is bootstrapped from the country's government bond par yields and annually compounded, so the forward rate is annually compounded as well, as a decimal. The table holds every pair of a near maturity (rows, 1 to 5 years by default) and a later far maturity (columns, 5 to 10 years by default).

When the curve rises, the forward rates lie above the spot rates, and when it falls, below them: a 5-year rate 5 years ahead well above today's 5-year rate means the curve prices in higher rates or a sizeable term premium. Forwards far ahead, such as the 5-year rate 5 years ahead, look past the near-term path of policy and so are read as a gauge of long-run rate and inflation expectations. Fama (1984) finds that forward rates do carry information about future spot rates, but that they also contain term premiums that vary over time, so a forward rate is a biased forecast.

**Also known as:** implied forward rate, forward-forward rate.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 4.
- paper | Fama, E.F. (1984). "The Information in the Term Structure." Journal of Financial Economics, 13(4), 509-528. [https://doi.org/10.1016/0304-405X(84)90013-8](https://doi.org/10.1016/0304-405X(84)90013-8){:target="_blank"}
- library | Referenced against QuantLib's [YieldTermStructure.forwardRate](https://www.quantlib.org/reference/class_quant_lib_1_1_yield_term_structure.html){:target="_blank"}
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | European Central Bank, [Euro area yield curve, spot rates of all central government bonds](https://data.ecb.europa.eu/data/datasets/YC){:target="_blank"} (YC/B.U2.EUR.4F.G_N_C.SV_C_YM, SR_3M to SR_30Y)
- source | Deutsche Bundesbank, [Term structure of interest rates on listed Federal securities](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604, R01XX to R30XX)
- source | Bank of England, [5, 10 and 20 year nominal par yields](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSNPY, IUDMNPY, IUDLNPY)
- source | Japan Ministry of Finance, [Interest Rate of Japanese Government Bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"} (jgbcme)
- source | Bank of Canada, [Treasury bill and benchmark bond yields](https://www.bankofcanada.ca/rates/interest-rates/canadian-bonds/){:target="_blank"} (V80691342 to V80691346, BD.CDN.2YR.DQ.YLD to BD.CDN.LONG.DQ.YLD)
- source | Sveriges Riksbank, [Swedish treasury bills and government bonds](https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/){:target="_blank"} (SETB1MBENCHC to SETB12MBENCH, SEGVB2YC to SEGVB10YC)
- source | Norges Bank, [Generic government bond yields](https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B..GBON){:target="_blank"} (GOVT_GENERIC_RATES)
- source | Reserve Bank of Australia, [Capital Market Yields - Government Bonds](https://www.rba.gov.au/statistics/tables/csv/f2-data.csv){:target="_blank"} (F2, FCMYGBAG2D to FCMYGBAG10D)

**Args:**

- <u>near_maturity (float &#124; str &#124; list &#124; None, optional):</u> The nearer maturity (or
maturities), in years or as labels such as '6M'. Defaults to None, 1 to 5 years.
- <u>far_maturity (float &#124; str &#124; list &#124; None, optional):</u> The further maturity (or
maturities), in years or as labels such as '10Y'. Defaults to None, 5 to 10 years.
A forward rate with a maturity beyond the shortest or longest the curve quotes that
day is NaN, with a warning.
- <u>country (str, optional):</u> The country, see the zero coupon curve. Defaults to
"United States".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD), or the last day
before it with a curve. Defaults to None, the end date.
- <u>interpolation (str, optional):</u> How the zero-coupon curve is read between its maturities, see
the zero coupon curve. Options are: "linear_par" (linear annually compounded zero rates on every
coupon date), "linear_zero" (linear zero rates), "log_linear" (linear log discount factors),
"natural_cubic" (a natural cubic spline), "monotone_cubic" (a monotone cubic spline), "monotone_convex"
(Hagan and West's monotone convex method). Defaults to "linear_par".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The forward rate (decimal, annually compounded) for each combination
of near (rows) and far maturity (columns). Combinations where the far maturity is
not greater than the near maturity are NaN.

**Notes:**

- The curve is the zero coupon curve. By default (linear par interpolation) it holds
the zero rate of every coupon date the bootstrap solves for, not only those of the quoted maturities, and is
linear between them; another interpolation bootstraps the curve with that interpolation.
- For a curve of your own, use `yieldcurve_model.get_forward_rate`.
- Forward rates amplify the shape of the curve and its errors: small kinks in the zero-coupon rates become large
swings in the forwards between them, so the interpolation matters, and a linear interpolation of zero rates
gives forwards that jump at every node. Par yields are available for few maturities in some countries, so long
forwards rest on few points. The forwards of government curves include the convenience of government bonds and
differ from those of swap curves. The instantaneous forward curve, the par yield, the zero-coupon curve and
the term premium of the same module, and the forward rate agreement of the swaps module, build on the same
curves.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_forward_rate(
    near_maturity=[1, 2, 5], far_maturity=[5, 10, 30], date="2026-11-05"
)
```

Which returns:

|   Near Maturity |        5 |     10 |     30 |
|----------------:|---------:|-------:|-------:|
|               1 |   0.0473 | 0.0501 | 0.0548 |
|               2 |   0.0474 | 0.0505 | 0.0551 |
|               5 |          | 0.0524 | 0.056  |

---

## get_par_yield
Calculate the par yields of any maturity from a country's zero-coupon (spot) yield curve on a day: the coupon rate a newly issued bond of each maturity needs so that, discounted with the spot curve, its price equals par.

A par yield is the coupon rate a newly issued bond of a given maturity needs so that, discounted with the zero-coupon (spot) curve, its price equals par. The government bond yield curve quotes par yields at its own maturities only. From the zero-coupon rates of every coupon date the bootstrap solves for follows the par yield of any maturity in between (such as 4 or 15 years): a maturity on a coupon date reprices the par yield the bootstrap assumed there, and a maturity between coupon dates is interpolated on the zero-coupon rates.

The formula for the par yield is as follows, over the remaining coupons $$i = 1$$ to n:

$$
\text{DF}_{t} = \frac{1}{\left(1 + \frac{\text{Spot Rate}\left(\frac{t}{\text{Frequency}}\right)}{\text{Frequency}}\right)^{t}}
$$

$$
\text{Par Yield} = \frac{\text{Frequency} \cdot (1 - \text{DF}(t_{n}))}{\sum_{i=1}^{n} \text{DF}(t_{i}) - a}
$$

Where DF(t) is the discount factor of a cash flow after t coupon periods, Spot Rate(τ) is the zero-coupon rate at τ years, restated from annual compounding to the country's coupon frequency (twice a year, once for Sweden and Norway) and interpolated linearly between the bills and the coupon dates of the bootstrap (or read with another interpolation), a is the elapsed fraction of the current coupon period (0 on a coupon date) and $$t_{i} = i - a$$ is the time of the i-th coupon in periods.

The par yield is a nominal annual coupon rate paid at the coupon frequency, like the government bond yield curve.

A par yield is a coupon, not a return: on an upward sloping spot curve it lies below the spot rate of the same maturity, because it averages the lower rates before it, and above it on a falling curve. A par yield between two quoted maturities is interpolated from the bootstrap, so compare it with the quoted neighbours before reading it as a traded rate.

**Also known as:** par rate, par coupon rate.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 4.
- library | Referenced against QuantLib's [Bond.cleanPrice](https://www.quantlib.org/reference/class_quant_lib_1_1_bond.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.atmRate](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | European Central Bank, [Euro area yield curve, spot rates of all central government bonds](https://data.ecb.europa.eu/data/datasets/YC){:target="_blank"} (YC/B.U2.EUR.4F.G_N_C.SV_C_YM, SR_3M to SR_30Y)
- source | Deutsche Bundesbank, [Term structure of interest rates on listed Federal securities](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604, R01XX to R30XX)
- source | Bank of England, [5, 10 and 20 year nominal par yields](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSNPY, IUDMNPY, IUDLNPY)
- source | Japan Ministry of Finance, [Interest Rate of Japanese Government Bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"} (jgbcme)
- source | Bank of Canada, [Treasury bill and benchmark bond yields](https://www.bankofcanada.ca/rates/interest-rates/canadian-bonds/){:target="_blank"} (V80691342 to V80691346, BD.CDN.2YR.DQ.YLD to BD.CDN.LONG.DQ.YLD)
- source | Sveriges Riksbank, [Swedish treasury bills and government bonds](https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/){:target="_blank"} (SETB1MBENCHC to SETB12MBENCH, SEGVB2YC to SEGVB10YC)
- source | Norges Bank, [Generic government bond yields](https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B..GBON){:target="_blank"} (GOVT_GENERIC_RATES)
- source | Reserve Bank of Australia, [Capital Market Yields - Government Bonds](https://www.rba.gov.au/statistics/tables/csv/f2-data.csv){:target="_blank"} (F2, FCMYGBAG2D to FCMYGBAG10D)

**Args:**

- <u>years_to_maturity (float &#124; str &#124; list &#124; None, optional):</u> The maturities, in years
or as labels such as '15Y'. Defaults to None, 1 to 30 years. A maturity beyond
the shortest or longest the curve quotes that day is NaN, with a warning.
- <u>country (str, optional):</u> The country, see the zero coupon curve. Defaults to
"United States".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD), or the last day
before it with a curve. Defaults to None, the end date.
- <u>interpolation (str, optional):</u> How the zero-coupon curve is read between its maturities, see
the zero coupon curve. Options are: "linear_par" (linear annually compounded zero rates on every
coupon date), "linear_zero" (linear zero rates), "log_linear" (linear log discount factors),
"natural_cubic" (a natural cubic spline), "monotone_cubic" (a monotone cubic spline), "monotone_convex"
(Hagan and West's monotone convex method). Defaults to "linear_par".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.Series: The par yield (decimal) by maturity in years.

**Notes:**

- The zero-coupon curve is calculated as in the zero coupon curve. With an interpolation other than linear par the
zero-coupon curve is bootstrapped with that interpolation, so every quoted par yield reprices exactly and
the maturities in between follow the interpolation.
- For a curve of your own, use `yieldcurve_model.get_par_yield`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_par_yield(years_to_maturity=[1, 4, 8, 15, 25], date="2026-11-05")
```

Which returns:

|   Years to Maturity |   Par Yield |
|--------------------:|------------:|
|                   1 |      0.0428 |
|                   4 |      0.0456 |
|                   8 |      0.0475 |
|                  15 |      0.0505 |
|                  25 |      0.0526 |

---

## get_instantaneous_forward_curve
Calculate the instantaneous forward curve of a country's zero-coupon curve on a day: at every maturity t, the rate the curve implies for borrowing over an infinitesimal period starting at t.

The instantaneous forward rate is, at every maturity t, the rate the zero-coupon curve implies for borrowing over an infinitesimal period starting at t. Where a zero rate averages the forward rates up to its maturity, the instantaneous forward shows each part of the curve on its own, and it is the curve the Heath-Jarrow-Morton and Hull-White models start from.

The formula for the instantaneous forward rate is as follows:

$$
f_{t} = -\frac{P_{d,t}}{P_{t}}
$$

$$
f_{t} = r_{t} + t \cdot r_{d,t}
$$

$$
r_{t} = \frac{\text{Integral}(0, t, f(s))}{t}
$$

Where $$P_{d,t}$$ and $$r_{d,t}$$ are the derivatives of $$P_{t}$$ and $$r_{t}$$ in t, Integral(0, t, $$f(s)$$) the integral of $$f(s)$$ over s from 0 to t, $$P_{t}$$ is the discount factor and $$r_{t}$$ the continuously compounded zero rate of maturity t, read from the zero-coupon curve (bootstrapped from the par yields) with the interpolation. The instantaneous forward rate is continuously compounded, as it is defined.

As the forward rate is the slope of r(t) t, it shows every kink of the interpolation: it jumps at every maturity of the linear zero and linear par interpolations and is flat between those of the log-linear one. Hagan and West's (2006) monotone convex method gives a continuous forward curve that keeps the discrete forwards between the maturities and does not oscillate.

**Also known as:** instantaneous forward rate curve, short forward curve.

**References:**

- paper | Hagan, P.S. and West, G. (2006). "Interpolation Methods for Curve Construction." Applied Mathematical Finance, 13(2), 89-129.
- paper | Hagan, P.S. and West, G. (2008). "Methods for Constructing a Yield Curve." Wilmott Magazine, May, 70-81.
- paper | Heath, D., Jarrow, R. and Morton, A. (1992). "Bond Pricing and the Term Structure of Interest Rates: A New Methodology for Contingent Claims Valuation." Econometrica, 60(1), 77-105.
- paper | Hull, J. and White, A. (1990). "Pricing Interest-Rate-Derivative Securities." The Review of Financial Studies, 3(4), 573-592.
- library | Referenced against QuantLib's [ZeroCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_interpolated_zero_curve.html){:target="_blank"} (linear_zero)
- library | Referenced against QuantLib's [DiscountCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_interpolated_discount_curve.html){:target="_blank"} (log_linear)
- library | Referenced against QuantLib's [NaturalCubicZeroCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_interpolated_zero_curve.html){:target="_blank"} (natural_cubic)
- library | Referenced against QuantLib's [MonotonicCubicZeroCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_interpolated_zero_curve.html){:target="_blank"} (monotone_cubic)
- library | Referenced against QuantLib's [PiecewiseYieldCurve with ConvexMonotone](https://www.quantlib.org/reference/class_quant_lib_1_1_convex_monotone.html){:target="_blank"} (monotone_convex)

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities, in years or as
labels such as '6M' (a list or a comma-separated string). Defaults to None,
3 and 6 months and 1 to 30 years. A maturity beyond the shortest or longest
the curve quotes that day is NaN, with a warning.
- <u>country (str, optional):</u> The country, see the zero coupon curve. Defaults to
"United States".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD), or the last day
before it with a curve. Defaults to None, the end date.
- <u>interpolation (str, optional):</u> How the zero-coupon curve is read between its maturities, see
the zero coupon curve. Options are: "linear_par" (linear annually compounded zero rates on every
coupon date), "linear_zero" (linear zero rates), "log_linear" (linear log discount factors),
"natural_cubic" (a natural cubic spline), "monotone_cubic" (a monotone cubic spline), "monotone_convex"
(Hagan and West's monotone convex method). Defaults to "monotone_convex".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Instantaneous Forward Rate (continuously compounded) and the Zero
Rate (annually compounded, as the zero coupon curve) by maturity in years.

**Notes:**

- The zero-coupon curve is calculated as in the zero coupon curve.
- The default interpolation is the monotone convex method, for its continuous forward curve (the other curve
methods default to linear par, the curve of the zero coupon curve).
- At a maturity of the curve itself the forward is that of the interval that starts there; beyond the last
maturity the zero rate, and so the forward, is held at the last zero rate.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_instantaneous_forward_curve(maturities=[0.5, 1, 2, 5, 10, 20, 30], date="2026-11-05")
```

Which returns:

|   Maturity |   Instantaneous Forward Rate |   Zero Rate |
|-----------:|-----------------------------:|------------:|
|        0.5 |                       0.0421 |      0.0423 |
|        1   |                       0.0441 |      0.0433 |
|        2   |                       0.0461 |      0.0451 |
|        5   |                       0.048  |      0.0465 |
|       10   |                       0.0536 |      0.0494 |
|       20   |                       0.0549 |      0.0552 |
|       30   |                       0.0485 |      0.0541 |

---

## get_smith_wilson_curve
Extend a country's government bond yield curve to any maturity with the Smith-Wilson method (Smith and Wilson, 2001): the risk-free curve that prices every bill and par bond of the curve exactly and, beyond its last liquid point, converges to an ultimate forward rate (UFR), as EIOPA builds the Solvency II risk-free rate term structures.

The Smith-Wilson method (Smith and Wilson, 2001) extends a yield curve to any maturity. It builds the risk-free curve that prices every bill and par bond of the curve exactly and, beyond its last liquid point, converges to an ultimate forward rate (UFR). EIOPA builds the Solvency II risk-free rate term structures this way, since the liabilities insurers and pension funds discount with such a curve can run beyond the maturities of a liquid market.

The formula for the Smith-Wilson curve is as follows:

$$
P_{t} = \exp\left(-\omega \cdot t\right) + \sum_{j=1}^{N} \zeta_{j} \cdot W(t, u_{j})
$$

$$
W(t, u) = \exp\left(-\omega \cdot (t + u)\right) \cdot \left(\alpha \cdot \min\left(t, u\right) - 0.5 \cdot \exp\left(-\alpha \cdot \max\left(t, u\right)\right) \cdot \left(\exp\left(\alpha \cdot \min\left(t, u\right)\right) - \exp\left(-\alpha \cdot \min\left(t, u\right)\right)\right)\right)
$$

$$
\zeta = C' \cdot (C \cdot W \cdot C')^{-1} \cdot (m - C \cdot \mu)
$$

$$
\omega = \ln\left(1 + \text{UFR}\right)
$$

Where $$\zeta$$ is the vector of the N coefficients $$\zeta_{j}$$, W the matrix of $$W(u_{j}, u_{k})$$, $$\mu$$ the vector of the discount factors $$\exp\left(-\omega \cdot u_{j}\right)$$ at the ultimate forward rate, $$C'$$ the transpose of C, $$\alpha$$ the convergence speed, $$u_{j}$$ are the cash flow times of the instruments, C their cash flows and m their prices. The instruments are the curve's quotes of the day up to the last liquid point: the bills (a year or less) as zero-coupon bonds whose price follows from their yield in the country's quote convention, and the longer maturities as par bonds paying their par yield in coupons twice a year (once for Sweden and Norway) at a price of par. The Euro Area and German curves are zero-coupon curves, so every maturity is a zero-coupon bond.

The convergence speed α, EIOPA's alpha, sets how fast the forward rate converges to the UFR. EIOPA sets it as the smallest alpha of at least 0.05 for which the instantaneous forward rate at the convergence point lies within a basis point of ω, with the convergence point at the later of 60 years and the last liquid point plus 40 years.

The zero rates are annually compounded, as EIOPA publishes them, and the instantaneous forward rate is continuously compounded, so it converges to $$\ln\left(1 + \text{UFR}\right)$$.

Read the rates beyond the last liquid point as a convention set by the ultimate forward rate, not as market prices: past that point the curve drifts towards the UFR, so a long-maturity rate mostly reflects the assumed UFR and the speed of convergence. Inside the liquid maturities the curve reprices the quoted instruments exactly, so a gap to a quote there points to the inputs rather than to the method.

**Also known as:** Smith-Wilson extrapolation, Smith-Wilson method.

**References:**

- paper | Smith, A. and Wilson, T. (2001). "Fitting Yield Curves with Long Term Constraints." Research Notes, Bacon and Woodrow.
- paper | EIOPA (2022). "Technical Documentation of the Methodology to Derive EIOPA's Risk-Free Interest Rate Term Structures." EIOPA-BoS-22/409.
- library | Referenced against rateslib's [SmithWilsonCurve](https://rateslib.com/py/en/3.0.x/api/rateslib.curves.SmithWilsonCurve.html){:target="_blank"}

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities, in years or as
labels such as '50Y' (a list or a comma-separated string). Defaults to None,
1, 2, 3, 5, 7, 10, 20, 30, 40, 50, 60, 80, 100 and 150 years.
- <u>country (str, optional):</u> The country, see the zero coupon curve. Defaults to
"United States".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD), or the last day
before it with a curve. Defaults to None, the end date.
- <u>ultimate_forward_rate (float, optional):</u> The UFR, annually compounded (decimal);
EIOPA publishes it every year per currency. Defaults to 0.033.
- <u>convergence_speed (float &#124; None, optional):</u> The speed α of convergence to the UFR,
EIOPA's alpha, above 0. Defaults to None, EIOPA's convergence criterion.
- <u>last_liquid_point (float &#124; None, optional):</u> The longest maturity, in years, whose
quote the curve keeps. Defaults to None, the longest maturity of the curve.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Zero Rate (annually compounded), the Discount Factor and the
Instantaneous Forward Rate (continuously compounded) by maturity in years, and the
Alpha of the curve.

**Notes:**

- By default alpha is set as EIOPA does (`smith_wilson_model.get_smith_wilson_alpha`). The zero rates are
annually compounded as the zero coupon curve returns them.
- EIOPA's October 2026 euro curve, its Smith-Wilson coefficients, $$\alpha$$ (0.068369) and rates are reproduced
from the same par swaps.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_smith_wilson_curve(date="2026-11-05")
```

Which returns:

|   Maturity |   Zero Rate |   Discount Factor |   Instantaneous Forward Rate |   Alpha |
|-----------:|------------:|------------------:|-----------------------------:|--------:|
|          1 |      0.0433 |            0.9585 |                       0.0444 |  0.1202 |
|          2 |      0.0451 |            0.9155 |                       0.0466 |  0.1202 |
|          3 |      0.0459 |            0.8741 |                       0.0459 |  0.1202 |
|          5 |      0.0465 |            0.7966 |                       0.0479 |  0.1202 |
|          7 |      0.0478 |            0.7213 |                       0.0506 |  0.1202 |
|         10 |      0.0494 |            0.6172 |                       0.0543 |  0.1202 |
|         20 |      0.0553 |            0.3407 |                       0.0579 |  0.1202 |
|         30 |      0.0541 |            0.2061 |                       0.0436 |  0.1202 |
|         40 |      0.0505 |            0.1393 |                       0.036  |  0.1202 |
|         50 |      0.0474 |            0.0986 |                       0.0336 |  0.1202 |
|         60 |      0.0451 |            0.0708 |                       0.0328 |  0.1202 |
|         80 |      0.0421 |            0.0369 |                       0.0325 |  0.1202 |
|        100 |      0.0403 |            0.0193 |                       0.0325 |  0.1202 |
|        150 |      0.0379 |            0.0038 |                       0.0325 |  0.1202 |

---

## get_yield_curve_spread
Calculate the spreads between pairs of maturities of a country's government bond yield curve on a day: the slope of the curve, e.g. the 10-year minus 2-year and 10-year minus 3-month Treasury spreads.

A yield curve spread is the difference between the yields of a long and a short maturity of the government bond yield curve, a measure of its slope, such as the 10-year minus 2-year and 10-year minus 3-month Treasury spreads. A positive spread indicates a "normal" upward-sloping curve, while a negative spread ("inversion") has historically been used as a leading indicator of an economic slowdown (Estrella and Hardouvelis, 1991).

The formula for the yield curve spread is as follows:

$$
\text{Yield Curve Spread} = \text{Long-Term Yield} - \text{Short-Term Yield}
$$

Where both yields are the par yields of the government bond yield curve, as the Treasury and FRED (T10Y2Y, T10Y3M) calculate the spreads, interpolated linearly for a maturity the curve does not quote. The yields keep the source's quote convention: for the United States bond-equivalent yields, compounded twice a year beyond a year and simple interest for the bill maturities up to half a year, so a spread against a bill yield mixes the two conventions, as the published spreads do.

A butterfly measures the curvature of the curve instead: twice how far the yield of a middle maturity (the body) lies above the average yield of a short and a long maturity (the wings), with the wings weighted equally as butterflies are quoted (2s5s10s). That average is the straight line through the wings only when the body lies midway between them, which 5 years does not in 2s5s10s:

$$
\text{Butterfly} = 2 \cdot \text{Middle Yield} - \text{Short Yield} - \text{Long Yield}
$$

A positive butterfly means the body yields more than the wings on average.

**Also known as:** 10Y-2Y spread, 2s10s, 2y-10y spread, butterfly spread, fly, 2s5s10s.

**References:**

- paper | Estrella, A. and Hardouvelis, G.A. (1991). "The Term Structure as a Predictor of Real Economic Activity." The Journal of Finance, 46(2), 555-576.
- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | European Central Bank, [Euro area yield curve, spot rates of all central government bonds](https://data.ecb.europa.eu/data/datasets/YC){:target="_blank"} (YC/B.U2.EUR.4F.G_N_C.SV_C_YM, SR_3M to SR_30Y)
- source | Deutsche Bundesbank, [Term structure of interest rates on listed Federal securities](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604, R01XX to R30XX)
- source | Bank of England, [5, 10 and 20 year nominal par yields](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSNPY, IUDMNPY, IUDLNPY)
- source | Japan Ministry of Finance, [Interest Rate of Japanese Government Bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"} (jgbcme)
- source | Bank of Canada, [Treasury bill and benchmark bond yields](https://www.bankofcanada.ca/rates/interest-rates/canadian-bonds/){:target="_blank"} (V80691342 to V80691346, BD.CDN.2YR.DQ.YLD to BD.CDN.LONG.DQ.YLD)
- source | Sveriges Riksbank, [Swedish treasury bills and government bonds](https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/){:target="_blank"} (SETB1MBENCHC to SETB12MBENCH, SEGVB2YC to SEGVB10YC)
- source | Norges Bank, [Generic government bond yields](https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B..GBON){:target="_blank"} (GOVT_GENERIC_RATES)
- source | Reserve Bank of Australia, [Capital Market Yields - Government Bonds](https://www.rba.gov.au/statistics/tables/csv/f2-data.csv){:target="_blank"} (F2, FCMYGBAG2D to FCMYGBAG10D)

**Args:**

- <u>long_maturity (float &#124; str &#124; list &#124; None, optional):</u> The longer maturity (or
maturities), in years or as labels such as '10Y'. Defaults to None, 5, 10 and
30 years, or 10 years for a butterfly.
- <u>short_maturity (float &#124; str &#124; list &#124; None, optional):</u> The shorter maturity (or
maturities), in years or as labels such as '3M'. Defaults to None, 3 months
and 2 years, or 2 years for a butterfly.
- <u>country (str, optional):</u> The country, see the government bond yield curve.
Defaults to "United States".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD), or the last day
before it with a curve. Defaults to None, the end date.
- <u>period (str &#124; None, optional):</u> The frequency of the history of the spreads: "daily",
"weekly" or "monthly" (the curve at the end of each week or month). Defaults to
None, which gives the spreads of the curve on `date` only.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the history
in order, such as "sma:20", "diff" or "zscore:252"; only with `period`. Defaults to
None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>middle_maturity (float &#124; str &#124; list &#124; None, optional):</u> The middle maturity (or
maturities) of a butterfly, in years or as labels such as '5Y'. Defaults to
None, which calculates spreads.

**Returns:**

pd.DataFrame: The spread (decimal) for each combination of long (rows) and short
maturity (columns), or with `middle_maturity` the butterfly (decimal) for each
middle maturity (rows) and pair of wings (columns, short/long), NaN where the middle
maturity does not lie between the wings.

**Notes:**

- The yields come from the government bond yield curve.
- With period the spreads come per date between the start and end date instead, a column per pair
("10Y-2Y"), for the history of the slope; for yields of your own, use
`yieldcurve_model.get_yield_curve_spread`.
- With `middle_maturity` the butterflies are calculated instead of the spreads.
- For the yield curve spread, a maturity shorter than the shortest or longer than the longest the curve quotes
that day has no yield, so its spreads are empty (with a warning) rather than taken from the nearest quoted
maturity: the United Kingdom's curve starts at 5 years and has no 2-year yield, and the Bank of Canada quotes
its bills only on Wednesdays, so its daily "10Y-3M" is empty on the other days, while the weekly and monthly
history take the last yield of each maturity in the week or month.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_yield_curve_spread(date="2026-11-05")
```

Which returns:

| Long Maturity   |     3M |     2Y |
|:----------------|-------:|-------:|
| 5Y              | 0.0042 | 0.0013 |
| 10Y             | 0.0067 | 0.0038 |
| 30Y             | 0.0108 | 0.0079 |

---

## get_breakeven_inflation_rate
Calculate the breakeven inflation rates of the US Treasury curve on a day: the nominal par yield minus the real (TIPS) par yield of the 5, 7, 10, 20 and 30-year maturities.

The breakeven inflation rate is the rate of inflation that would make an investor indifferent between holding a nominal Treasury and a TIPS of the same maturity: the inflation compensation the market prices in, here for the 5, 7, 10, 20 and 30-year maturities of the US Treasury curve.

The formula for the breakeven inflation rate is as follows:

$$
\text{Breakeven Inflation Rate} = \text{Nominal Yield} - \text{Real Yield}
$$

Where both yields are the Treasury's par yield curve rates (nominal and real), quoted as bond-equivalent yields compounded twice a year, and the breakeven rate is their simple difference, as FRED publishes it as T5YIE and T10YIE, not $$\frac{1 + \text{Nominal}}{1 + \text{Real}} - 1$$.

The breakeven rate is not the market's expected inflation alone: Gürkaynak, Sack and Wright (2010) show it also contains an inflation risk premium, which raises it, and a liquidity premium on inflation-linked bonds, which lowers it, so it rises and falls in market stress for reasons other than inflation expectations. The comparison is with CPI-U, the index TIPS pay on.

**Also known as:** TIPS breakeven spread, inflation breakeven.

**References:**

- paper | Gürkaynak, R.S., Sack, B. and Wright, J.H. (2010). "The TIPS Yield Curve and Inflation Compensation." American Economic Journal: Macroeconomics, 2(1), 70-92.
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | U.S. Department of the Treasury, [Daily Treasury Par Real Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_real_yield_curve){:target="_blank"} (par-real-yield-curve-rates)

**Args:**

- <u>date (str &#124; None, optional):</u> The day (YYYY-MM-DD), or the last business day
before it. Defaults to None, the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Nominal Yield, Real Yield and Breakeven Inflation Rate (decimals)
by maturity, with the date of the yields.

**Notes:**

- The daily history, with the 5-year, 5-year forward rate, is the inflation expectations in the Economics
module; for yields of your own, use `yieldcurve_model.get_breakeven_inflation_rate`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_breakeven_inflation_rate(date="2026-11-05")
```

Which returns:

| Maturity   |   Nominal Yield |   Real Yield |   Breakeven Inflation Rate | Date       |
|:-----------|----------------:|-------------:|---------------------------:|:-----------|
| 5 Year     |          0.0459 |       0.0233 |                     0.0226 | 2026-11-05 |
| 7 Year     |          0.047  |       0.0246 |                     0.0224 | 2026-11-05 |
| 10 Year    |          0.0484 |       0.026  |                     0.0224 | 2026-11-05 |
| 20 Year    |          0.0527 |       0.029  |                     0.0237 | 2026-11-05 |
| 30 Year    |          0.0525 |       0.0305 |                     0.022  | 2026-11-05 |

---

## get_government_bond_yield
Get the government bond yield for a variety of countries over time from the OECD: what governments pay to borrow, by default the long-term (10-year) government bond yield or else the short-term (3-month) rate.

Government bond yields are what governments pay to borrow.

The OECD publishes government bond yields monthly for around forty countries, as a long-term rate, the yield of government bonds maturing in ten years, and a short-term rate, the 3-month money market rate.

The long-term (10-year) government bond yield is the yield of government bonds with ten years to maturity, as priced in the market rather than the coupon at which they were issued. It is the bond yield as each market quotes it, compounded with the coupon frequency of the country's bonds. It holds the expected path of short-term rates over the decade, a term premium for lending that long and, for some governments, a premium for credit risk, and it sets the cost of long-term borrowing in the country.

Read the 10-year yield as the market price of long borrowing: a rise means investors ask more to hold ten-year debt, which can come from higher expected short rates, a larger term premium or more credit risk, and this series does not separate them. Compare it with the 3-month rate of the same country, since a long rate above the short rate is the usual upward slope and a short rate above the long one is the inversion that the yield curve spread flags.

The short-term (3-month) interest rate is the three-month interbank offered rate, such as EURIBOR for the euro area, a simple interest rate; where a country has no such rate, the OECD uses a three-month money market or Treasury bill rate. It follows the central bank's policy rate and the market's expectation of it.

The three-month rate is simple and not compounded, so put it on the same basis as a bond yield compounded at its coupon frequency before subtracting one from the other.

A higher three-month interest rate means money for one quarter costs more, mostly because the central bank has raised its rate or is expected to. In a banking crisis an interbank rate also carries the credit risk of banks, so it can rise while the policy rate falls.

**Also known as:** treasury yield, bond yield by maturity.

**References:**

- paper | [OECD, Long-term interest rates](https://data.oecd.org/interest/long-term-interest-rates.htm){:target="_blank"}
- paper | [OECD, Short-term interest rates](https://data.oecd.org/interest/short-term-interest-rates.htm){:target="_blank"}
- source | OECD, [Long-term interest rates](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IRLT)
- source | OECD, [Short-term interest rates, 3-month interbank rate](https://data-explorer.oecd.org/vis?df[ds]=dsDisseminateFinalDMZ&df[id]=DSD_STES%40DF_FINMARK&df[ag]=OECD.SDD.STES){:target="_blank"} (DSD_STES@DF_FINMARK, IR3TIB)

**Args:**

- <u>short_term (bool, optional):</u> Whether to return the short-term interest rate. Defaults to False.
This means that the long-term interest rate will be returned.
- <u>period (str &#124; None, optional):</u> The frequency of the data. Options are: "monthly", "quarterly",
"yearly", None (the monthly data, or the quarterly data when the class was created
with quarterly data). Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the long-term (10-year) government bond yield, or the
short-term (3-month) interest rate.

**Notes:**

- Both rates are generally averages of daily rates, measured as a percentage.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2023-05-01', end_date='2023-12-31')

long_term_interest_rate = fixedincome.get_government_bond_yield(short_term=False, period='monthly')

long_term_interest_rate.loc[:, ['Japan', 'United States', 'Germany']]
```

Which returns:

|         |   Japan |   United States |   Germany |
|:--------|--------:|----------------:|----------:|
| 2023-05 |  0.0043 |          0.0357 |    0.0234 |
| 2023-06 |  0.004  |          0.0375 |    0.0238 |
| 2023-07 |  0.0059 |          0.039  |    0.0246 |
| 2023-08 |  0.0064 |          0.0417 |    0.0255 |
| 2023-09 |  0.0076 |          0.0438 |    0.0266 |
| 2023-10 |  0.0095 |          0.048  |    0.0282 |
| 2023-11 |  0.0066 |          0.045  |    0.026  |
| 2023-12 |  0.0062 |          0.0402 |    0.021  |

---

## get_government_bond_yield_curve
Retrieve the government bond yield curve of a variety of countries: the yield of every maturity a country's government borrows at, from treasury bills to bonds of 30 years and more.

The government bond yield curve is the yield of every maturity a country's government borrows at, from treasury bills to bonds of 30 years and more. It is the basis for discounting cash flows and pricing bonds, and its slope, measured by the yield curve spread, shows whether short rates lie above or below long rates.

Every curve comes from the official source:

- United States: U.S. Department of the Treasury, par yields, 1 month to 30 years.
- Euro Area: European Central Bank, zero-coupon rates, 3 months to 30 years.
- Germany: Deutsche Bundesbank, zero-coupon rates, 1 to 30 years.
- United Kingdom: Bank of England, par yields, 5, 10 and 20 years.
- Japan: Ministry of Finance, 1 to 40 years.
- Canada: Bank of Canada, 1 month to 30 years.
- Sweden: Riksbank, 1 month to 10 years.
- Norway: Norges Bank, 3 to 10 years.
- Australia: Reserve Bank of Australia, 2 to 10 years.

The slope between two maturities of one country shows whether the market expects short rates to rise or fall, and a curve whose short end lies above its long end is inverted. Compare levels across countries only on one compounding basis.

**Also known as:** yield curve, term structure of interest rates, sovereign curve, Treasury curve, Bund curve, JGB curve.

**References:**

- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | European Central Bank, [Euro area yield curve, spot rates of all central government bonds](https://data.ecb.europa.eu/data/datasets/YC){:target="_blank"} (YC/B.U2.EUR.4F.G_N_C.SV_C_YM, SR_3M to SR_30Y)
- source | Deutsche Bundesbank, [Term structure of interest rates on listed Federal securities](https://www.bundesbank.de/en/statistics/money-and-capital-markets){:target="_blank"} (BBSIS/D.I.ZST.ZI.EUR.S1311.B.A604, R01XX to R30XX)
- source | Bank of England, [5, 10 and 20 year nominal par yields](https://www.bankofengland.co.uk/boeapps/database/){:target="_blank"} (IUDSNPY, IUDMNPY, IUDLNPY)
- source | Japan Ministry of Finance, [Interest Rate of Japanese Government Bonds](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/){:target="_blank"} (jgbcme)
- source | Bank of Canada, [Treasury bill and benchmark bond yields](https://www.bankofcanada.ca/rates/interest-rates/canadian-bonds/){:target="_blank"} (V80691342 to V80691346, BD.CDN.2YR.DQ.YLD to BD.CDN.LONG.DQ.YLD)
- source | Sveriges Riksbank, [Swedish treasury bills and government bonds](https://www.riksbank.se/en-gb/statistics/interest-rates-and-exchange-rates/){:target="_blank"} (SETB1MBENCHC to SETB12MBENCH, SEGVB2YC to SEGVB10YC)
- source | Norges Bank, [Generic government bond yields](https://data.norges-bank.no/api/data/GOVT_GENERIC_RATES/B..GBON){:target="_blank"} (GOVT_GENERIC_RATES)
- source | Reserve Bank of Australia, [Capital Market Yields - Government Bonds](https://www.rba.gov.au/statistics/tables/csv/f2-data.csv){:target="_blank"} (F2, FCMYGBAG2D to FCMYGBAG10D)
- source | European Central Bank, [Long-term interest rate for convergence purposes](https://data.ecb.europa.eu/data/datasets/IRS){:target="_blank"} (IRS/M..L.L40.CI.0000..N.Z)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries to retrieve, from
"United States", "Euro Area", "Germany", "United Kingdom", "Japan", "Canada",
"Sweden", "Norway" and "Australia", and with monthly data any European Union
member.
Defaults to None, which retrieves every country.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame with the yields as decimals, indexed by date with a
column per country and maturity.

**Notes:**

- For other countries, see the government bond yield for the monthly 3-month and 10-year rates of around
forty countries from the OECD.
- Only the requested countries are retrieved, and only the days that are not cached yet.
- The yields are returned as decimal fractions per annum (0.0419 for 4.19%), with one column per country and
maturity, sorted from the shortest to the longest maturity.
- Weekly and monthly periods take the yields on the last trading day of each period (weeks end on Friday).
- The United States curve starts in 1990, the Euro Area curve in 2004, the Japanese yields in 1974 and the
Australian yields in 2013.
- The Euro Area and Germany curves are Svensson models estimated by the ECB from the bonds of all euro area
central governments and by the Deutsche Bundesbank from listed federal securities.
- The United Kingdom yields are nominal par yields of gilts and the Japanese ones those of Japanese government
bonds. Canada combines weekly treasury bill yields with benchmark bond yields from 2 years, Sweden treasury
bill and government bond yields. Norway publishes generic government bond yields and Australia interpolated
ones, at 2, 3, 5 and 10 years.
- With monthly data, every other European Union member, such as France, Italy, Spain, the Netherlands and
Poland, is included with its 10-year yield, the long-term interest rate for convergence purposes the ECB
publishes monthly.
- Each curve keeps the form its source publishes: the Euro Area and Germany curves are continuously compounded
zero-coupon rates, while the other countries publish par or benchmark bond yields, which compound with the
coupon frequency of their bonds. The two are not interchangeable: a continuously compounded zero rate r equals
an annually compounded zero rate of $$\exp\left(r\right) - 1$$, and a par yield is the coupon rate at which a bond prices
at par, which differs from the zero rate of the same maturity whenever the curve is not flat.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-09-28', end_date='2026-10-01')

yield_curve = fixedincome.get_government_bond_yield_curve(
    countries=['United States', 'Germany']
)

yield_curve['Germany'][['1Y', '2Y', '5Y', '10Y', '20Y', '30Y']]
```

Which returns:

|            |     1Y |     2Y |     5Y |    10Y |    20Y |    30Y |
|:-----------|-------:|-------:|-------:|-------:|-------:|-------:|
| 2026-09-28 | 0.031  | 0.0332 | 0.0344 | 0.0369 | 0.0393 | 0.0401 |
| 2026-09-29 | 0.0307 | 0.0329 | 0.0341 | 0.0368 | 0.0394 | 0.0403 |
| 2026-09-30 | 0.0304 | 0.0324 | 0.0336 | 0.0364 | 0.039  | 0.0399 |
| 2026-10-01 | 0.0302 | 0.0321 | 0.0335 | 0.0366 | 0.0394 | 0.0403 |

---

## get_treasury_rates
Retrieve the daily U.S. Treasury par yield curve rates as officially published by the U.S. Department of the Treasury: the yields at which the US government borrows, for every maturity from 1 Month through 30 Year in a single dataset.

The Treasury par yield curve is the curve of yields at which the US government borrows, for every maturity from 1 Month through 30 Year. It is the official curve of US government borrowing, which serves as a discount curve for bond valuation and as the benchmark for credit spreads such as the G-spread, and it answers what a risk-free investment in dollars yields over each horizon.

The U.S. Department of the Treasury publishes the par yield curve every day.

The rates are par yields: the coupons at which a new Treasury of each maturity would price at par. They are bond-equivalent yields, compounded twice a year like the coupons, returned as decimals.

The shape of the curve is read as the market's view of the economy and of monetary policy: a rising curve when rates are expected to rise or investors ask a premium for lending longer, an inverted one (short above long rates) when the market expects the Federal Reserve to cut, which Estrella and Mishkin (1998) find to be among the best financial predictors of US recessions. The spread between the 10-year and the 2-year or 3-month rate, which the yield curve spread of the same module gives, is the usual summary of that shape.

**Also known as:** the Treasury yield curve, the risk-free curve.

**References:**

- paper | [U.S. Department of the Treasury, Treasury Yield Curve Methodology](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology){:target="_blank"}
- paper | Estrella, A. and Mishkin, F.S. (1998). "Predicting U.S. Recessions: Financial Variables as Leading Indicators." Review of Economics and Statistics, 80(1), 45-61. [https://doi.org/10.1162/003465398557320](https://doi.org/10.1162/003465398557320){:target="_blank"}
- paper | Krishnamurthy, A. (2002). "The Bond/Old-Bond Spread." Journal of Financial Economics, 66(2-3), 463-506. [https://doi.org/10.1016/S0304-405X(02)00207-6](https://doi.org/10.1016/S0304-405X(02)00207-6){:target="_blank"}
- source | FinancialModelingPrep, [Treasury Rates](https://site.financialmodelingprep.com/developer/docs/stable/treasury-rates){:target="_blank"} (treasury-rates)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities to return, in years
or as labels such as "3M" and "10Y" (a list or a comma-separated string, e.g.
"2Y,10Y,30Y"), from 1M, 2M, 3M, 6M, 1Y, 2Y, 3Y, 5Y, 7Y, 10Y, 20Y and 30Y.
Defaults to None, which returns every maturity.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Notes:**

The underlying endpoint caps each request at 90 calendar days of data, so this method
paginates in 90-day windows to cover the full `start_date` to `end_date` range the class
was initialized with. A long range therefore issues many requests -- be mindful of
this on a Free plan's daily request limit and consider a narrower `start_date` where
possible.
- With a FinancialModelingPrep API key the rates come from FinancialModelingPrep, and without one, or when
the key's plan does not include them, from the U.S. Department of the Treasury directly, which gives the
same figures.
- Discounting individual cash flows needs zero-coupon (spot) rates bootstrapped from these par yields, which the
zero-coupon curve of the same module gives; on a steep curve the two differ by several basis points at long
maturities. The curve uses only the most recently auctioned securities, which trade at a premium for their
liquidity, so older Treasuries of the same maturity yield a little more, as Krishnamurthy (2002) shows for the
30-year bond. Maturities the Treasury did not issue for a time have gaps in their history. The Federal
Reserve's own fitted Treasury curve, the government bond yields of other countries and the
Nelson-Siegel-Svensson fit are close relatives.

The U.S. Department of the Treasury publishes these rates in percentage points (a
ten-year yield of 3.95%), but they are converted to decimals here (0.0395) so that
they match every other rate method in this module -- the Euribor rates,
the European Central Bank rates, the Federal Reserve rates,
the government bond yield and the ICE BofA yield methods -- as well as the risk-free
rate returned by `Toolkit.get_treasury_data`. They can therefore be passed directly
into the present value, the Z-spread, the par yield and the key rate duration,
each of which is documented as taking a rate in decimal form.

The rates are decimal fractions, so they feed straight into the bond-pricing methods
above. Multiply by 100 to recover the published Treasury figures.
- The Treasury derives the par yield curve with a monotone convex method from indicative bid-side price quotations
for the most recently auctioned bills, notes and bonds, which the Federal Reserve Bank of New York collects at
or near 3:30 PM each trading day. Every maturity is read from that fitted curve, also where no security of
exactly that maturity exists.

**Returns:**

pd.DataFrame: A DataFrame containing the Treasury par yield curve rates, as decimals,
with one column per maturity.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2024-01-01', end_date='2024-01-15')

fixedincome.get_treasury_rates(maturities='3M,2Y,10Y,30Y')
```

Which returns:

| Date       |   3 Month |   2 Year |   10 Year |   30 Year |
|:-----------|----------:|---------:|----------:|----------:|
| 2024-01-02 |    0.0546 |   0.0433 |    0.0395 |    0.0408 |
| 2024-01-03 |    0.0548 |   0.0433 |    0.0391 |    0.0405 |
| 2024-01-04 |    0.0548 |   0.0438 |    0.0399 |    0.0413 |
| 2024-01-05 |    0.0547 |   0.044  |    0.0405 |    0.0421 |
| 2024-01-08 |    0.0549 |   0.0436 |    0.0401 |    0.0417 |
| 2024-01-09 |    0.0547 |   0.0436 |    0.0402 |    0.0418 |
| 2024-01-10 |    0.0546 |   0.0437 |    0.0404 |    0.042  |
| 2024-01-11 |    0.0546 |   0.0426 |    0.0398 |    0.0418 |
| 2024-01-12 |    0.0545 |   0.0414 |    0.0396 |    0.042  |

---

## get_zero_coupon_curve
Calculate the zero-coupon (spot) yield curve of a country by bootstrapping its government bond par yields: the single rate that discounts a payment at each maturity.

The zero-coupon (spot) yield curve gives, for every maturity, the single rate that discounts a payment at that maturity. A par yield is the coupon at which a bond trades at par, so it mixes the discount rates of every coupon date. Zero-coupon rates are what bonds and other cash flows are discounted with, and what forward rates and the curve models (Nelson-Siegel, Vasicek) are built on. Bootstrapping recovers them from the par yields one maturity at a time.

Beyond a year the par yields are interpolated linearly to every coupon date and each discount factor follows from the earlier ones:

$$
P(t_{n}) = \frac{1 - \frac{c}{f} \cdot \sum_{i=1}^{n - 1} P(t_{i})}{1 + \frac{c}{f}}
$$

Where c is the par yield of maturity $$t_{n}$$ and f the coupons per year (two, and one for Sweden and Norway).

How the curve is read between the quoted maturities is a choice (Hagan and West, 2006). With linear par interpolation the par yields are interpolated linearly to every coupon date, as above, and the zero rates linearly between those dates. The other interpolations bootstrap the zero curve itself: the coupon dates of a bond lie between quoted maturities, so their discount factors are read from the curve with the interpolation, and the discount factor of each maturity is solved so that its par bond prices at par on that curve. For the interpolations whose shape depends on the maturities further out (the cubic splines and monotone convex) the bootstrap is repeated until the curve no longer changes (to 1e-13). They work on continuously compounded zero rates $$r_{t}$$, with P(t) = e^(-r(t) t):

- Linear zero: $$r_{t}$$ linear between the maturities.
- Log-linear: ln $$P_{t}$$ linear between the maturities, so the instantaneous forward rate is flat between them (piecewise flat forward, Hagan and West's raw interpolation).
- Natural cubic: a natural cubic spline on r(t).
- Monotone cubic: a cubic on $$r_{t}$$ with the slopes of the natural spline held by Hyman's (1983) filter, so it does not overshoot where the rates rise or fall.
- Monotone convex: Hagan and West's (2006) monotone convex method on the forward rates, which keeps the discrete forwards between the maturities, gives a continuous forward curve and does not oscillate.

The zero rate before the first maturity is that of the first maturity (monotone convex extrapolates the forward instead) and beyond the last maturity it is held at the last one. The curves of the Euro Area and Germany are zero-coupon curves already, so the interpolation only matters between their maturities. Whatever the interpolation, the rates returned are annually compounded.

**Also known as:** spot curve, zero curve, bootstrapped curve, discount curve, curve interpolation, monotone convex, flat forward.

**References:**

- paper | Hagan, P.S. and West, G. (2006). "Interpolation Methods for Curve Construction." Applied Mathematical Finance, 13(2), 89-129.
- paper | Hyman, J.M. (1983). "Accurate Monotonicity Preserving Cubic Interpolation." SIAM Journal on Scientific and Statistical Computing, 4(4), 645-654.
- library | Referenced against QuantLib's [PiecewiseYieldCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_piecewise_yield_curve.html){:target="_blank"}
- library | Referenced against QuantLib's [FixedRateBondHelper](https://www.quantlib.org/reference/class_quant_lib_1_1_fixed_rate_bond_helper.html){:target="_blank"}
- library | Referenced against QuantLib's [DepositRateHelper](https://www.quantlib.org/reference/class_quant_lib_1_1_deposit_rate_helper.html){:target="_blank"}
- library | Referenced against QuantLib's [PiecewiseYieldCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_piecewise_yield_curve.html){:target="_blank"} (linear_par)

**Args:**

- <u>countries (list[str] &#124; str, optional):</u> The countries, see
the government bond yield curve. Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the curves. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>interpolation (str, optional):</u> How the curve is read between the quoted maturities. Options are:
"linear_par" (linear annually compounded zero rates on every coupon date), "linear_zero" (linear zero
rates), "log_linear" (linear log discount factors), "natural_cubic" (a natural cubic spline),
"monotone_cubic" (a monotone cubic spline), "monotone_convex" (Hagan and West's monotone convex method).
Defaults to "linear_par".
- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities to return the
zero rates of, in years or as labels such as '4Y' (a list or a
comma-separated string). Defaults to None, the maturities the curve quotes.
A maturity beyond the shortest or longest the curve quotes on a date is NaN on
that date, with a warning.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The zero-coupon rates as decimals (annually compounded), indexed by
date with a column per country and maturity.

**Notes:**

- Linear par interpolation is the default.
- QuantLib's convex monotone forward curve is taken without forced positivity, quadraticity 0 and
monotonicity 1. The monotone cubic sets the slope to zero at a local extremum of the zero rates, where
QuantLib applies Hyman's extended filter.
- In the zero-coupon curve, maturities up to one year are treasury bills, which pay no coupon, so their yield only
needs converting to annual compounding: US bill yields are bond-equivalent yields (simple interest up to half a
year), Canadian bill yields simple interest on a 365-day year and Swedish bill yields simple interest on a
360-day year.
- The curves of the Euro Area and Germany are estimated as zero-coupon curves by the ECB and the Bundesbank, which
publish them continuously compounded; they are converted to annual compounding like the others. A curve needs a
maturity of a year or less to start from, so the United Kingdom, Norway and Australia (and Canada before its
bill yields start) are not covered.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-10-19', end_date='2026-10-23')

zero_curve = fixedincome.get_zero_coupon_curve()

zero_curve['United States'][['1Y', '2Y', '5Y', '10Y', '20Y', '30Y']]
```

Which returns:

|            |     1Y |     2Y |     5Y |    10Y |    20Y |    30Y |
|:-----------|-------:|-------:|-------:|-------:|-------:|-------:|
| 2026-10-19 | 0.0455 | 0.0484 | 0.0501 | 0.0526 | 0.0581 | 0.0564 |
| 2026-10-20 | 0.0456 | 0.0486 | 0.0501 | 0.0522 | 0.0573 | 0.0556 |
| 2026-10-21 | 0.0457 | 0.0488 | 0.0502 | 0.0523 | 0.0572 | 0.0556 |
| 2026-10-22 | 0.0446 | 0.0471 | 0.0485 | 0.0506 | 0.0557 | 0.0545 |
| 2026-10-23 | 0.0449 | 0.0475 | 0.0489 | 0.051  | 0.0563 | 0.0548 |

---

## get_nelson_siegel_svensson
Fit the Nelson-Siegel-Svensson model to the zero-coupon yield curve of a country on every date: the level, slope and curvature factors that describe each curve with a few parameters.

A parametric curve model describes the whole yield curve with a handful of parameters. A government yield curve is observed at a dozen maturities, each with its own noise, and a parametric curve model smooths out the noise of individual maturities, gives a yield for any maturity in between and turns the history of curves into a history of a few factors, the level, the slope and the curvature, which move with monetary policy and the economic cycle. The models here are fitted to continuously compounded zero-coupon rates, as central banks fit them, so their parameters are continuously compounded rates that compare with the published ones; the yields they give at chosen maturities are converted to annual compounding.

The Nelson-Siegel-Svensson Model (NSS) describes the yield curve with a level, a slope and two humps, six parameters. Svensson (1994) added the second hump, a curvature term with its own decay, to the Nelson-Siegel Model, which gives the curve the flexibility to fit the long end and the more complex shapes of the forward curve. It is the model central banks such as the European Central Bank, the Bundesbank and the Federal Reserve (Gürkaynak, Sack and Wright, 2007) publish their curves with.

The formula for the Nelson-Siegel-Svensson Model builds the zero rate at a maturity of m years from the loadings of its factors, the weight each factor gets at that maturity. The slope loading $$L_{1}$$ is 1 at the shortest maturity and decays to 0 at a speed set by the first decay $$\tau_{1}$$:

$$
L_{1} = \frac{1 - \exp\left(-\frac{m}{\tau_{1}}\right)}{\frac{m}{\tau_{1}}}
$$

The two curvature loadings are 0 at both ends and peak in between, the first with the decay $$\tau_{1}$$ and the second with its own decay $$\tau_{2}$$:

$$
C_{1} = L_{1} - \exp\left(-\frac{m}{\tau_{1}}\right)
$$

$$
C_{2} = \frac{1 - \exp\left(-\frac{m}{\tau_{2}}\right)}{\frac{m}{\tau_{2}}} - \exp\left(-\frac{m}{\tau_{2}}\right)
$$

The continuously compounded zero rate $$y(m)$$ is the level plus each factor times its loading:

$$
y(m) = \beta_{0} + \beta_{1} \cdot L_{1} + \beta_{2} \cdot C_{1} + \beta_{3} \cdot C_{2}
$$

Where $$\beta_{0}$$ is the level, the zero rate at an infinite maturity, $$\beta_{1}$$ the slope, so that the rate at the shortest maturity is $$\beta_{0} + \beta_{1}$$, $$\beta_{2}$$ the first curvature, a hump (or a trough when negative) that peaks at about 1.8 times $$\tau_{1}$$ years, and $$\beta_{3}$$ the second curvature, which peaks at about 1.8 times $$\tau_{2}$$ years. A negative $$\beta_{1}$$ is an upward-sloping curve and a positive $$\beta_{1}$$ an inverted one. With the dozen maturities a government curve has, the six parameters are weakly identified: the level and the second curvature can offset each other, so similar curves can have quite different parameters from one date to the next. The fitted curve is more reliable than its individual parameters, and beyond the longest maturity it tends to the level $$\beta_{0}$$.

Read the four factors as a summary of one date's curve: the level is the long-run rate, the slope is the short rate less the level, so a negative slope means an upward curve, and the two curvatures show the humps. A change in the slope with the level unchanged is a change in the shape of the curve. Six parameters trade off against each other, so a parameter that jumps while the fitted curve barely moves is an identification effect, and the rate at a chosen maturity is the figure to compare.

The Nelson-Siegel Model is the three-factor curve of Nelson and Siegel (1987): a level, a slope and one hump, a parsimonious form that fits the usual shapes of the yield curve, upward-sloping, inverted and humped, with four parameters. Diebold and Li (2006) showed that its three factors read as the level, slope and curvature of the curve and are a good basis to forecast it.

The formula for the Nelson-Siegel Model builds the zero rate at a maturity of m years from the loadings of its factors. The slope loading $$L_{1}$$ is 1 at the shortest maturity and decays to 0 at a speed set by the decay $$\tau_{1}$$, and the curvature loading $$C_{1}$$ is 0 at both ends and peaks in between:

$$
L_{1} = \frac{1 - \exp\left(-\frac{m}{\tau_{1}}\right)}{\frac{m}{\tau_{1}}}
$$

$$
C_{1} = L_{1} - \exp\left(-\frac{m}{\tau_{1}}\right)
$$

The continuously compounded zero rate $$y(m)$$ is the level plus each factor times its loading:

$$
y(m) = \beta_{0} + \beta_{1} \cdot L_{1} + \beta_{2} \cdot C_{1}
$$

Where $$\beta_{0}$$ is the level, the zero rate at an infinite maturity, $$\beta_{1}$$ the slope, so that the rate at the shortest maturity is $$\beta_{0} + \beta_{1}$$, and $$\beta_{2}$$ the curvature, a hump (or a trough when negative) that peaks at about 1.8 times $$\tau_{1}$$ years. A negative $$\beta_{1}$$ is an upward-sloping curve and a positive $$\beta_{1}$$ an inverted one. With three factors the parameters are better identified than those of the Nelson-Siegel-Svensson Model, which makes them suited to tracking the level, slope and curvature over time, but a single hump can miss the shape of the long end.

The three factors are the level, slope and curvature of one date's curve, the factors that a comparison or a forecast over time uses. A long end that a single hump cannot follow shows up in the residuals rather than in the factors.

**Also known as:**

- Nelson-Siegel-Svensson Model: NSS, Svensson model, Svensson curve
- Nelson-Siegel Model: NS, Nelson-Siegel curve, level slope curvature factors

**References:**

- paper | Nelson-Siegel Model, Nelson-Siegel-Svensson Model: Nelson, C.R. and Siegel, A.F. (1987). "Parsimonious Modeling of Yield Curves." The Journal of Business, 60(4), 473-489.
- paper | Nelson-Siegel-Svensson Model: Svensson, L.E.O. (1994). "Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994." NBER Working Paper 4871.
- paper | Nelson-Siegel Model: Diebold, F.X. and Li, C. (2006). "Forecasting the Term Structure of Government Bond Yields." Journal of Econometrics, 130(2), 337-364.
- paper | Nelson-Siegel-Svensson Model: Gürkaynak, R.S., Sack, B. and Wright, J.H. (2007). "The U.S. Treasury Yield Curve: 1961 to the Present." Journal of Monetary Economics, 54(8), 2291-2304.

**Args:**

- <u>countries (list[str] &#124; str, optional):</u> The countries, see
the zero coupon curve. Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the curves. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>method (str, optional):</u> The model to fit. Options are: "svensson" (Nelson-Siegel-Svensson
Model, the six parameters of Svensson, 1994) or "nelson_siegel" (Nelson-Siegel Model, the
three factors of Nelson and Siegel, 1987). Defaults to "svensson".
- <u>maturities (list[float &#124; str] &#124; str &#124; None, optional):</u> The maturities, in years or
as labels such as "3M" and "10Y" (a list or a comma-separated string), to
return the fitted zero-coupon yields at instead of the parameters. A maturity
beyond the shortest or longest the curve quotes on a date is NaN on that date
(the fit is not extrapolated), with a warning. Defaults to None, which returns
the parameters.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per date, the parameters (Beta 0 to Beta 3 as continuously
compounded rates, Tau 1 and Tau 2 in years) and the Root Mean Squared Error of the
fit, or the fitted (annually compounded) yields, with a column per country and
parameter (or maturity).

**Notes:**

- The curve is the zero coupon curve, so the countries are those it covers that
have at least as many maturities as the model has parameters. Its annually compounded rates are converted to
continuous compounding before the fit, and the yields at `maturities` back to annual compounding.
- Given the decays the betas follow exactly from least squares, so the decays are searched on a grid and
refined for every date. The second decay is kept at least 1.5 times the first and the first at least a third
of the shortest maturity, and the level at or above the lower of zero and the longest yield (as Gürkaynak,
Sack and Wright keep it at or above zero), so that the curve extrapolates sensibly beyond the maturities it is
fitted to.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-10-19', end_date='2026-10-23')

fixedincome.get_nelson_siegel_svensson(countries='Germany')
```

Which returns:

|            |   Beta 0 |   Beta 1 |   Beta 2 |   Beta 3 |   Tau 1 |   Tau 2 |   Root Mean Squared Error |
|:-----------|---------:|---------:|---------:|---------:|--------:|--------:|--------------------------:|
| 2026-10-19 |   0.0409 |  -0.0173 |   0.0418 |  -0.051  |  1.1799 |  1.7805 |                         0 |
| 2026-10-20 |   0.0408 |  -0.0172 |   0.0411 |  -0.0505 |  1.1997 |  1.7996 |                         0 |
| 2026-10-21 |   0.0406 |  -0.0168 |   0.0308 |  -0.041  |  1.1497 |  1.8913 |                         0 |
| 2026-10-22 |   0.0397 |  -0.0161 |   0.0313 |  -0.0385 |  1.1471 |  1.8929 |                         0 |
| 2026-10-23 |   0.0395 |  -0.0154 |   0.0365 |  -0.0462 |  1.2162 |  1.8245 |                         0 |

---

## get_carry_and_roll_down
Calculate the carry and roll-down of zero-coupon government bonds on every date: the return in excess of financing that a bond of each maturity earns over the horizon if the yield curve stays as it is.

Carry and roll-down are the return in excess of financing that a bond earns over a horizon if the yield curve stays as it is. The bond earns its own yield over the financing rate (the carry) and, as it ages, is priced at the yield of a shorter maturity, which on an upward sloping curve is lower, so its price rises (the roll-down). Together they are the return an unchanged curve gives, the bond carry of Koijen, Moskowitz, Pedersen and Vrugt (2018): the yield spread over the short rate plus the roll-down. It shows where on the curve a position is paid most for holding it, and where an inverted curve makes holding a bond cost money.

The formula for the carry and roll-down is as follows:

$$
\text{Carry} = (1 + z(T))^{h} - (1 + r)^{h}
$$

$$
\text{Roll Down} = \frac{(1 + z(T))^{T}}{(1 + z(T - h))^{T - h}} - (1 + z(T))^{h}
$$

$$
\text{Total} = \text{Carry} + \text{Roll Down}
$$

$$
\text{Total} = \frac{P(T - h)}{P(T)} - (1 + r)^{h}
$$

Where $$z(m)$$ is the annually compounded zero-coupon rate of maturity m, $$P(m) = (1 + z(m))^{-m}$$ the price of a zero-coupon bond paying 1 at m, T the maturity of the bond and h the horizon, both in years, and r the financing rate over the horizon, the zero-coupon rate of the horizon $$z(h)$$.

To first order, with $$D = \frac{T - h}{1 + z(T)}$$ the modified duration (annual compounding) of the bond at the horizon, as Koijen et al. (2018) approximate it:

$$
\text{Carry Approximation} = (z(T) - r) \cdot h
$$

$$
\text{Roll Down Approximation} = -D \cdot (z(T - h) - z(T))
$$

Read the total as the return over the horizon if the curve does not move: a positive value on an upward curve pays for holding a longer bond, and a negative value on an inverted curve means holding it costs money while the curve stays put. It is not a forecast, since a parallel rise in yields larger than the total gives a loss, so compare the total with the modified duration times the yield move one expects over the horizon.

**Also known as:** bond carry, rolldown, horizon return on an unchanged curve.

**References:**

- paper | Koijen, R.S.J., Moskowitz, T.J., Pedersen, L.H. and Vrugt, E.B. (2018). "Carry." Journal of Financial Economics, 127(2), 197-225.
- paper | Ilmanen, A. (2011). "Expected Returns: An Investor's Guide to Harvesting Market Rewards." Wiley, chapter 9.

**Args:**

- <u>countries (list[str] &#124; str, optional):</u> The countries, see
the zero coupon curve. Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the curves. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>horizon (float &#124; str, optional):</u> The holding period, in years or as a label such
as "3M" or "1Y". Defaults to 0.25 (three months).
- <u>maturities (list[float &#124; str] &#124; str &#124; None, optional):</u> The maturities of the
bonds, in years or as labels such as "2Y" (a list or a comma-separated
string), at least one longer than the horizon; a maturity shorter than the horizon
is NaN, and so is a maturity beyond the longest the curve quotes on a date (with
a warning). Defaults to None, every maturity of the curve longer than the horizon.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Carry, Roll-Down and Total as decimals (returns over the
horizon), indexed by date with a column per country, component and maturity. A
date whose curve has no maturity of a year or less to bootstrap from (such as
Canada before its bill yields of the day are published) is left out.

**Notes:**

- The curve is the zero coupon curve, bootstrapped from the government bond par
yields of the day (or published as zero-coupon rates for the Euro Area and Germany) and annually
compounded, with the zero rate of every coupon date the bootstrap solves for.
- $$z(T - h)$$ and $$z(h)$$ are interpolated linearly on it, as for the forward rate, and held flat below the
shortest maturity, so where the curve starts beyond the horizon (Germany at one year) the financing rate
is the shortest rate. Beyond the longest maturity L the curve is held flat as well, so a bond with $$T - h$$ at
or beyond L has a roll-down of 0 and only the carry $$(1 + z(L))^{h} - (1 + z(h))^{h}$$. Germany and Japan quote
maturities from one year, so a horizon of a year avoids the flat extrapolation there.
- For a curve or a financing rate of your own, use `yieldcurve_model.get_carry_and_roll_down`.
- Each bond is repriced exactly on the unchanged curve: the carry is what it earns over the financing if its own
yield stays $$z(T)$$, the roll-down the price change from its yield moving to $$z(T - h)$$, valued at the
horizon. Every value is a return over the horizon, not annualized.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-10-19', end_date='2026-10-23')

carry_and_roll_down = fixedincome.get_carry_and_roll_down(maturities='2Y,5Y,10Y,30Y')

carry_and_roll_down['United States']['Total']
```

Which returns:

|            |     2Y |     5Y |    10Y |    30Y |
|:-----------|-------:|-------:|-------:|-------:|
| 2026-10-19 | 0.0024 | 0.0022 | 0.0033 | 0.002  |
| 2026-10-20 | 0.0025 | 0.0022 | 0.0031 | 0.0019 |
| 2026-10-21 | 0.0026 | 0.0021 | 0.0032 | 0.0019 |
| 2026-10-22 | 0.0021 | 0.0017 | 0.0028 | 0.002  |
| 2026-10-23 | 0.0022 | 0.0019 | 0.003  | 0.002  |

---

## get_yield_curve_principal_components
Calculate the principal components of a country's government bond yield curve: the few independent movements that explain nearly all of how the curve changes.

The principal components of the yield curve are the few independent movements that explain nearly all of how the curve changes. Litterman and Scheinkman (1991) found that three components explain over 95% of the changes of Treasury yields: a parallel shift (level, PC1, loading about equally on every maturity), a steepening (slope, PC2, with opposite signs at the short and long end) and a bending (curvature, PC3, moving the middle against both ends). Hedging a bond portfolio against the first two covers most of its interest rate risk.

Read the components as shares of the curve's movement and the loadings as how each maturity moves with them: a large first component means most of the change is a parallel move, so a level hedge covers most of the risk, while a larger second or third share means the curve is changing shape. The shares come from the sample of changes in the window, so a different window gives different shares, and the signs are a convention rather than a direction of the market.

**Also known as:** PCA of the yield curve, level slope curvature, term structure factors.

**References:**

- paper | Litterman, R. and Scheinkman, J. (1991). "Common Factors Affecting Bond Returns." The Journal of Fixed Income, 1(1), 54-61.

**Args:**

- <u>country (str, optional):</u> The country, see the government bond yield curve.
Defaults to "United States".
- <u>period (str, optional):</u> The frequency of the curves. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>components (int, optional):</u> The number of components, at least 1 and at most the number of
maturities of the curve. Defaults to 3.
- <u>changes (bool, optional):</u> Whether to analyze the changes of the yields, the usual
choice as yields themselves are not stationary, or their levels. Defaults to True.
- <u>scores (bool, optional):</u> Whether to return the value of every component per date
(the scores) instead of the loadings. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The loadings per maturity and component, with the share of the
variance each component explains as the last row, or the scores per date.

**Notes:**

- Maturities that are only published for part of the period (such as the 4-month Treasury bill from 2022)
are left out, so that the analysis covers the full period.
- The components are the eigenvectors of the covariance matrix of the yield changes (or levels), sorted by the
share of the variance they explain. Their sign is arbitrary, so PC1 is oriented as a rise in all yields (its
loadings sum to a positive number), PC2 as a steepening (the longest maturity loads above the shortest) and
the others so that their loadings sum to a positive number. The yields keep the compounding of the government
bond yield curve they come from.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2016-01-01', end_date='2025-12-31')

fixedincome.get_yield_curve_principal_components(period='monthly')
```

Which returns:

| Maturity           |    PC1 |     PC2 |     PC3 |
|:-------------------|-------:|--------:|--------:|
| 1M                 | 0.1332 | -0.6209 |  0.3084 |
| 3M                 | 0.1713 | -0.4809 |  0.1636 |
| 6M                 | 0.225  | -0.3809 | -0.0592 |
| 1Y                 | 0.2789 | -0.2545 | -0.2647 |
| 2Y                 | 0.3538 | -0.0249 | -0.4383 |
| 3Y                 | 0.3676 |  0.0701 | -0.3617 |
| 5Y                 | 0.3733 |  0.1595 | -0.1347 |
| 7Y                 | 0.3636 |  0.1907 |  0.0399 |
| 10Y                | 0.3434 |  0.1972 |  0.2136 |
| 20Y                | 0.3052 |  0.1888 |  0.4277 |
| 30Y                | 0.2855 |  0.1773 |  0.4831 |
| Explained Variance | 0.732  |  0.1938 |  0.0501 |

---

## get_term_premium
Retrieve the Treasury term premia: the extra yield investors demand for holding a long Treasury instead of rolling over short ones, daily for maturities of 1 to 10 years from the model of Adrian, Crump and Moench (2013), which the Federal Reserve Bank of New York estimates from 1961, or from the three-factor model of Kim and Wright (2005), which the Federal Reserve Board estimates from 1990.

The term premium is the part of a Treasury yield that compensates for bearing the risk that rates turn out differently over the bond's life; the rest is the average short rate investors expect over that time. The split tells whether a move in long yields comes from expected monetary policy or from compensation for risk, such as inflation and fiscal uncertainty. Neither part is observed: both are estimates of a term structure model, fitted to the zero-coupon Treasury curve of Gürkaynak, Sack and Wright (2007). Every rate is a continuously compounded zero-coupon rate, as the models are fitted to continuously compounded zero-coupon yields. The term premium is a model estimate rather than an observed price, and the models give different levels with similar movements, so a change over time is more informative than the level of either one.

The Adrian-Crump-Moench Term Premium (ACM) comes from the affine term structure model of Adrian, Crump and Moench (2013), which the Federal Reserve Bank of New York publishes. Where affine models are usually fitted by maximum likelihood, a computationally demanding search, they estimate the model with linear regressions: a vector autoregression of five principal components of Treasury yields, a regression of the excess returns of bonds of many maturities on those factors and their innovations, and a cross-sectional regression that gives the market prices of risk. Setting those prices of risk to zero gives the risk-neutral yields, the yields if investors were indifferent to risk.

The formula for the Adrian-Crump-Moench Term Premium is as follows:

$$
\text{Term Premium} = \text{Fitted Yield} - \text{Expected Short Rate}
$$

Where the Fitted Yield is the model's continuously compounded zero-coupon yield of a maturity, close to the observed yield, and the Expected Short Rate the risk-neutral yield of the same maturity, the average short rate the model expects over the bond's life. A positive term premium means investors demand extra yield to hold the long bond, a negative one that they accept less, for instance when long bonds serve as a hedge against other risks or central bank purchases hold their yields down. The expected short rates come from the yields alone, so how a move in long yields splits into the two parts depends on how persistent the model finds the short rate.

The Kim-Wright Term Premium comes from the three-factor arbitrage-free model of Kim and Wright (2005), which the Federal Reserve Board publishes. It is a Gaussian affine term structure model with three latent factors, fitted to the yields together with survey forecasts of the short rate. Those forecasts anchor the expected short rates to what forecasters expect, which a model fitted to yields alone pins down poorly, as the short rate is highly persistent.

The formula for the Kim-Wright Term Premium is as follows:

$$
\text{Term Premium} = \text{Fitted Yield} - \text{Expected Short Rate}
$$

Where the Fitted Yield is the model's continuously compounded zero-coupon yield of a maturity and the Expected Short Rate the risk-neutral yield of the same maturity, the average short rate the model expects over the bond's life. A positive term premium means investors demand extra yield to hold the long bond, a negative one that they accept less. Its expected short rates lean on the survey forecasts, so they follow the forecasters' views of the short rate, including their errors.

**Also known as:**

- Adrian-Crump-Moench Term Premium: ACM term premium, ACMTP, New York Fed term premium, Treasury term premium, bond risk premium
- Kim-Wright Term Premium: KW term premium, Fed Board term premium, three-factor term premium

**References:**

- paper | Adrian-Crump-Moench Term Premium: Adrian, T., Crump, R.K. and Moench, E. (2013). "Pricing the Term Structure with Linear Regressions." Journal of Financial Economics, 110(1), 110-138. [https://doi.org/10.1016/j.jfineco.2013.04.009](https://doi.org/10.1016/j.jfineco.2013.04.009){:target="_blank"}
- paper | Kim-Wright Term Premium: Kim, D.H. and Wright, J.H. (2005). "An Arbitrage-Free Three-Factor Term Structure Model and the Recent Behavior of Long-Term Yields and Distant-Horizon Forward Rates." Finance and Economics Discussion Series 2005-33, Federal Reserve Board. [https://www.federalreserve.gov/pubs/feds/2005/200533/200533abs.html](https://www.federalreserve.gov/pubs/feds/2005/200533/200533abs.html){:target="_blank"}
- paper | Adrian-Crump-Moench Term Premium, Kim-Wright Term Premium: Gürkaynak, R.S., Sack, B. and Wright, J.H. (2007). "The U.S. Treasury Yield Curve: 1961 to the Present." Journal of Monetary Economics, 54(8), 2291-2304.
- source | Federal Reserve Bank of New York, [Treasury term premia of the Adrian, Crump and Moench model](https://www.newyorkfed.org/research/data_indicators/term-premia-tabs){:target="_blank"} (ACMTermPremium)
- source | Federal Reserve Board, [Three-factor nominal term structure model of Kim and Wright](https://www.federalreserve.gov/data/three-factor-nominal-term-structure-model.htm){:target="_blank"} (feds200533)

**Args:**

- <u>method (str, optional):</u> The model. Options are: "acm" (Adrian-Crump-Moench Term Premium, from the Federal
Reserve Bank of New York), "kim_wright" (Kim-Wright Term Premium, from the Federal Reserve Board).
Defaults to "acm".
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>maturity_years (list[int] &#124; str &#124; None, optional):</u> The maturities in years to keep,
from 1 to 10, e.g. [2, 5, 10] (or "2,5,10"). Defaults to None, which keeps every
maturity.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The rates, indexed by date with a column per component ("Term
Premium", "Expected Short Rate" and "Fitted Yield") and maturity ("1Y" to "10Y").

**Notes:**

- Three components are returned per maturity: the "Term Premium", the "Expected Short Rate" (the risk-neutral
yield) and the "Fitted Yield" of the model, which is their sum, each a continuously compounded zero-coupon rate
as a decimal fraction (0.0067 for 0.67%).
- Weekly and monthly periods take the last day of each period, matching the New York Fed's own month-end
series.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-05-01', end_date='2026-10-31')

term_premium = fixedincome.get_term_premium(period='monthly', maturity_years=[2, 5, 10])

term_premium['Term Premium']
```

Which returns:

|         |     2Y |     5Y |    10Y |
|:--------|-------:|-------:|-------:|
| 2026-05 | 0.0011 | 0.003  | 0.0066 |
| 2026-06 | 0.0004 | 0.0018 | 0.0051 |
| 2026-07 | 0.0018 | 0.0043 | 0.0083 |
| 2026-08 | 0.0015 | 0.0038 | 0.0076 |
| 2026-09 | 0.0042 | 0.0057 | 0.0089 |
| 2026-10 | 0.0024 | 0.0037 | 0.0068 |

---

## get_federal_reserve_yield_curve
Retrieve the US Treasury zero-coupon yield curve that the Federal Reserve Board fits every day with the method of Gürkaynak, Sack and Wright: the single rate that discounts a payment at each maturity, for the nominal curve from 1961 (maturities of 1 to 30 years) and the TIPS (real) curve from 1999 (2 to 20 years).

The Federal Reserve Board's yield curve is the US Treasury zero-coupon curve the Board fits every day with the method of Gürkaynak, Sack and Wright (2007): the single rate that discounts a payment at each maturity, for the nominal curve from 1961 (maturities of 1 to 30 years) and the TIPS (real) curve from 1999 (2 to 20 years, Gürkaynak, Sack and Wright, 2010).

The Board publishes the zero-coupon yields continuously compounded; they are returned annually compounded, like the other zero-coupon curves of the Finance Toolkit. The formula for the conversion is as follows:

$$
\text{Annually Compounded Yield} = e^{\text{Continuously Compounded Yield}} - 1
$$

The point is the Board's fitted rate at that maturity, a smooth line through the prices of off-the-run securities, so it is the typical yield for that term rather than the yield of any single bond. A gap between this curve and the Treasury par curve of the same day reflects the fitting choice and the liquidity of the newest bonds rather than a mispricing that could be traded.

**Also known as:** GSW yield curve, Gürkaynak-Sack-Wright curve, Fed zero-coupon curve.

**References:**

- paper | Gürkaynak, R. S., Sack, B., & Wright, J. H. (2007). The U.S. Treasury Yield Curve: 1961 to the Present. Journal of Monetary Economics, 54(8), 2291-2304. [https://doi.org/10.1016/j.jmoneco.2007.06.029](https://doi.org/10.1016/j.jmoneco.2007.06.029){:target="_blank"}
- paper | Gürkaynak, R. S., Sack, B., & Wright, J. H. (2010). The TIPS Yield Curve and Inflation Compensation. American Economic Journal: Macroeconomics, 2(1), 70-92. [https://doi.org/10.1257/mac.2.1.70](https://doi.org/10.1257/mac.2.1.70){:target="_blank"}
- paper | Svensson, L. E. O. (1994). Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994. NBER Working Paper 4871. [https://doi.org/10.3386/w4871](https://doi.org/10.3386/w4871){:target="_blank"}
- source | Federal Reserve Board, [The U.S. Treasury Yield Curve: 1961 to the Present](https://www.federalreserve.gov/data/nominal-yield-curve.htm){:target="_blank"} (feds200628)
- source | Federal Reserve Board, [The TIPS Yield Curve and Inflation Compensation](https://www.federalreserve.gov/data/tips-yield-curve-and-inflation-compensation.htm){:target="_blank"} (feds200805)

**Args:**

- <u>curve (str, optional):</u> The curve. Options are: "nominal" (Treasury notes and bonds), "real" (TIPS).
Defaults to "nominal".
- <u>maturity_years (list[int] &#124; str &#124; None, optional):</u> The maturities in years to keep, from 1 to 30 for the
nominal curve and 2 to 20 for the real curve, e.g. [2, 5, 10] (or "2,5,10"). Defaults to None, which
keeps every maturity.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The zero-coupon yields as decimals (annually compounded), indexed by date with a column per
maturity in years.

**Notes:**

- The Board updates the files every week. Weekly and monthly periods take the curve on the last day of each
period.
- Related measures: the zero coupon curve, the Federal Reserve Svensson parameters.
- A curve is fitted only to the maturities the securities of the day span, so the longest maturities start later
(the 10-year point in 1971, the 20-year point in 1981 and the 30-year point in 1985). The Board notes that the
curves are a staff research product rather than an official statistical release.
- The Federal Reserve Board fits the Svensson (1994) curve to the prices of off-the-run Treasury notes and bonds,
leaving out bills and the most recently issued securities whose liquidity premium distorts their yields, so the
curve is smooth and free of the quirks of single bonds. The real curve is fitted the same way to TIPS. Unlike a
curve bootstrapped from the Treasury's par yields of the day, it has history back to 1961.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-05-01', end_date='2026-10-31')

fixedincome.get_federal_reserve_yield_curve(period='monthly', maturity_years=[1, 2, 5, 10, 20, 30])
```

Which returns:

|         |     1Y |     2Y |     5Y |    10Y |    20Y |    30Y |
|:--------|-------:|-------:|-------:|-------:|-------:|-------:|
| 2026-05 | 0.0395 | 0.0401 | 0.0423 | 0.0463 | 0.052  | 0.0532 |
| 2026-06 | 0.0414 | 0.0415 | 0.0427 | 0.0459 | 0.0512 | 0.0521 |
| 2026-07 | 0.0423 | 0.043  | 0.0454 | 0.0495 | 0.0551 | 0.0562 |
| 2026-08 | 0.0428 | 0.0436 | 0.0458 | 0.0494 | 0.0544 | 0.056  |
| 2026-09 | 0.0466 | 0.0496 | 0.0517 | 0.0543 | 0.0591 | 0.0583 |
| 2026-10 | 0.0449 | 0.0465 | 0.0479 | 0.0506 | 0.0556 | 0.0554 |

---

## get_federal_reserve_svensson_parameters
Retrieve the parameters of the Svensson curve that the Federal Reserve Board fits every day to US Treasury notes and bonds (from 1961) or to TIPS (from 1999) with the method of Gürkaynak, Sack and Wright: the level, slope and two curvatures that describe the whole yield curve of the day.

The Federal Reserve Board fits a Svensson (1994) curve every day to US Treasury notes and bonds (from 1961) and to TIPS (from 1999) with the method of Gürkaynak, Sack and Wright, and publishes its parameters: the level, slope and two curvatures that describe the whole yield curve of the day. They give the continuously compounded zero-coupon yield at any maturity, also between and beyond the published maturities.

Beta 0 is the level the yields tend to at long maturities, Beta $$0 + \text{Beta}$$ 1 the instantaneous short rate, and Beta 2 and Beta 3 the humps whose positions Tau 1 and Tau 2 set. Before the Board used the second hump (until 1980 for the nominal curve and 2004 for the real curve), Beta 3 is zero or empty and Tau 2 empty: the Nelson-Siegel (1987) curve.

The formula for the continuously compounded zero-coupon yield y at a maturity of m years is as follows:

$$
y(m) = \beta_{0} + \frac{\beta_{1} \cdot \left(1 - \exp\left(-\frac{m}{\tau_{1}}\right)\right)}{\frac{m}{\tau_{1}}} + \beta_{2} \cdot \left(\frac{1 - \exp\left(-\frac{m}{\tau_{1}}\right)}{\frac{m}{\tau_{1}}} - \exp\left(-\frac{m}{\tau_{1}}\right)\right) + \beta_{3} \cdot \left(\frac{1 - \exp\left(-\frac{m}{\tau_{2}}\right)}{\frac{m}{\tau_{2}}} - \exp\left(-\frac{m}{\tau_{2}}\right)\right)
$$

Where $$\beta_{0}$$ to $$\beta_{3}$$ are Beta 0 to Beta 3 and $$\tau_{1}$$ and $$\tau_{2}$$ are Tau 1 and Tau 2.

Read the parameters together rather than one at a time, since the yields they produce at fixed maturities are the figure to compare across days. A change in the number of parameters over time is a change in the model, not in the market.

**Also known as:** GSW parameters, Svensson parameters, Nelson-Siegel-Svensson betas, Fed yield curve factors.

**References:**

- paper | Svensson, L. E. O. (1994). Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994. NBER Working Paper 4871. [https://doi.org/10.3386/w4871](https://doi.org/10.3386/w4871){:target="_blank"}
- paper | Gürkaynak, R. S., Sack, B., & Wright, J. H. (2007). The U.S. Treasury Yield Curve: 1961 to the Present. Journal of Monetary Economics, 54(8), 2291-2304. [https://doi.org/10.1016/j.jmoneco.2007.06.029](https://doi.org/10.1016/j.jmoneco.2007.06.029){:target="_blank"}
- paper | Gürkaynak, R. S., Sack, B., & Wright, J. H. (2010). The TIPS Yield Curve and Inflation Compensation. American Economic Journal: Macroeconomics, 2(1), 70-92. [https://doi.org/10.1257/mac.2.1.70](https://doi.org/10.1257/mac.2.1.70){:target="_blank"}
- paper | Nelson, C. R., & Siegel, A. F. (1987). Parsimonious Modeling of Yield Curves. The Journal of Business, 60(4), 473-489. [https://doi.org/10.1086/296409](https://doi.org/10.1086/296409){:target="_blank"}
- source | Federal Reserve Board, [The U.S. Treasury Yield Curve: 1961 to the Present](https://www.federalreserve.gov/data/nominal-yield-curve.htm){:target="_blank"} (feds200628)
- source | Federal Reserve Board, [The TIPS Yield Curve and Inflation Compensation](https://www.federalreserve.gov/data/tips-yield-curve-and-inflation-compensation.htm){:target="_blank"} (feds200805)

**Args:**

- <u>curve (str, optional):</u> The curve. Options are: "nominal" (Treasury notes and bonds), "real" (TIPS).
Defaults to "nominal".
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The betas as decimals (of a continuously compounded yield) and the taus in years, indexed by
date with a column per parameter ("Beta 0" to "Beta 3", "Tau 1" and "Tau 2").

**Notes:**

- The yields of whole years, annually compounded, come from the Federal Reserve yield curve.
- The Board updates the files every week. Weekly and monthly periods take the parameters of the last day of
each period.
- In the Svensson parameters, when Tau 1 and Tau 2 are close, the two curvature loadings nearly coincide, so the
fit can give Beta 2 and Beta 3 large values of opposite sign (with the level moving into Beta 1): the curve they
describe, and the yields, are unaffected, but single parameters are then hard to read on their own. The Federal
Reserve Board notes that the parameters are a staff research product rather than an official statistical
release.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-05-01', end_date='2026-10-31')

fixedincome.get_federal_reserve_svensson_parameters(period='monthly', rounding=6)
```

Which returns:

|         |   Beta 0 |   Beta 1 |    Beta 2 |   Beta 3 |    Tau 1 |   Tau 2 |
|:--------|---------:|---------:|----------:|---------:|---------:|--------:|
| 2026-05 |  1.4e-05 | 0.038272 | -4.754    | 4.86755  | 13.282   | 13.4591 |
| 2026-06 |  0       | 0.0407   | -4.61953  | 4.72558  | 12.2529  | 12.4384 |
| 2026-07 |  3.3e-05 | 0.040798 | -4.53542  | 4.65498  | 13.5322  | 13.72   |
| 2026-08 |  2e-05   | 0.04118  | -3.5171   | 3.63592  | 16.3788  | 16.6299 |
| 2026-09 |  0       | 0.039278 |  0.052703 | 0.170928 |  1.86455 | 15.7025 |
| 2026-10 |  0       | 0.040536 |  0.039924 | 0.162458 |  2.03482 | 16.3773 |

---

## get_eiopa_risk_free_rate
Retrieve the risk-free interest rate term structures the European Insurance and Occupational Pensions Authority (EIOPA) publishes monthly: the curves European insurers must discount their liabilities with under Solvency II.

The risk-free interest rate term structures are the curves European insurers must discount their liabilities with under Solvency II. They cover the euro and the currencies of every country of the European Economic Area, plus Switzerland, the United Kingdom, Australia, Canada, China, Colombia, Hong Kong, Japan, Taiwan and the United States, for maturities of 1 to 150 years.

The European Insurance and Occupational Pensions Authority (EIOPA) publishes the curves monthly.

Every rate is an annually compounded spot rate, as Solvency II defines the term structure: a rate r discounts a payment in t years with $$(1 + r)^{-t}$$.

Up to the last liquid point the curve follows market rates (for the euro, swap rates minus a credit risk adjustment); beyond it each curve converges to the ultimate forward rate (UFR), as Solvency II prescribes, so long maturities reflect the regulatory assumption more than market prices.

Four curves are published: the basic spot curve, the spot curve with the volatility adjustment, and the basic curve after the upward and downward interest rate shocks of the Solvency II standard formula.

Read a rate as the one the insurer discounts with, so a difference from a market curve at a long maturity reflects the ultimate forward rate rather than market pricing: beyond the last liquid point the curve is built toward the regulatory forward rate. Compare the basic and the volatility-adjusted curves at the same maturity to see what the adjustment adds, and read the shocked curves as the sensitivity that sets the interest rate capital, not as forecasts of rates.

**Also known as:** Solvency II discount curve, EIOPA RFR, risk-free rate term structure, UFR curve.

**References:**

- source | EIOPA, [Risk-free interest rate term structures](https://www.eiopa.europa.eu/tools-and-data/risk-free-interest-rate-term-structures_en){:target="_blank"} (EIOPA_RFR_YYYYMMDD_Term_Structures)

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The currencies or countries to include,
as EIOPA names them, e.g. 'Euro Area', 'United Kingdom' or 'United States'.
Defaults to None, which returns all of them.
- <u>curve (str, optional):</u> The curve. Options are: "spot_no_va" (the basic spot curve),
"spot_with_va" (the spot curve with the volatility adjustment), "shock_up" (the
basic curve after the upward shock), "shock_down" (the basic curve after the
downward shock). Defaults to "spot_no_va".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>maturity_years (list[int] &#124; None, optional):</u> The maturities in years to keep, e.g.
[1, 2, 5, 10, 20, 30] (or "1,2,5,10,20,30") for the key points of the curve. Defaults to None, which
keeps every maturity from 1 to 150 years.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The rates, indexed by month with a column per currency or country and
maturity ("1Y" to "150Y").

**Notes:**

- EIOPA ships the shocked worksheets as formulas without computed values, so they are computed with those
formulas: upwards by the relative shock per maturity and at least one percentage point, downwards by the
relative shock with negative rates left unchanged.
- Every value is a decimal fraction (0.0358 for 3.58%), at the end of the month the release is for.
- EIOPA's page links the releases from January 2023; each is a separate file, so only the months between the
start and end date are downloaded, and a release is cached for a year since it does not change.
- Insurers that are allowed to apply the volatility adjustment discount with the volatility-adjusted curve,
and the shocked curves give the interest rate risk capital requirement of the standard formula.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-07-01', end_date='2026-09-30')

curves = fixedincome.get_eiopa_risk_free_rate(countries=['Euro Area', 'United Kingdom'])

curves.loc[:, (slice(None), ['1Y', '10Y', '30Y', '60Y', '150Y'])]
```

Which returns:

|         |   Euro Area 1Y        |   United Kingdom 1Y        |   Euro Area 10Y        |   United Kingdom 10Y        |   Euro Area 30Y        |   United Kingdom 30Y        |   Euro Area 60Y        |   United Kingdom 60Y        |   Euro Area 150Y        |   United Kingdom 150Y        |
|:--------|----------------------:|---------------------------:|-----------------------:|----------------------------:|-----------------------:|----------------------------:|-----------------------:|----------------------------:|------------------------:|-----------------------------:|
| 2026-07 |                0.0283 |                     0.0415 |                 0.0316 |                      0.0468 |                 0.0337 |                      0.0518 |                 0.0335 |                      0.0443 |                  0.0332 |                       0.0375 |
| 2026-09 |                0.0327 |                     0.0445 |                 0.0358 |                      0.0501 |                 0.0351 |                      0.0533 |                 0.0342 |                      0.0447 |                  0.0335 |                       0.0376 |

---

## get_eiopa_symmetric_adjustment
Retrieve the symmetric adjustment of the equity capital charge of Solvency II: how much the "equity dampener" EIOPA publishes, daily from 1991, raises or lowers the equity charges of the standard formula.

The symmetric adjustment, or "equity dampener", is the amount by which the equity capital charges of the Solvency II standard formula are raised or lowered. It answers how much capital a European insurer has to hold against its equity investments at a given moment, and it is counter-cyclical by design: after a fall in equity prices it lowers the charge, so insurers are not forced to sell into a falling market.

EIOPA publishes the symmetric adjustment daily, from 1991.

Article 172 of the Solvency II Delegated Regulation defines it from an equity index EIOPA computes from a basket of stock market indices:

$$
\text{Symmetric Adjustment} = \frac{1}{2} \cdot \left(\frac{\text{CI} - \text{AI}}{\text{AI}} - 0.08\right)
$$

Where CI is the current level of the index and AI the average of its daily levels over the last 36 months. The adjustment is capped at -0.1 and +0.1, so it raises the charge when equity prices are above their three-year average (by more than the 8% the formula allows for) and lowers it when they are below. With the risk-free rate term structures it completes the market inputs of the standard formula's market risk module.

The formula for the equity charges is as follows:

$$
\text{Equity Charge}_{1} = 0.39 + \text{Symmetric Adjustment}
$$

$$
\text{Equity Charge}_{2} = 0.49 + \text{Symmetric Adjustment}
$$

Where $$\text{Equity Charge}_{1}$$ is the charge of type 1 equities, listed in the EEA or OECD, and $$\text{Equity Charge}_{2}$$ that of type 2, the other equities, both as a decimal of the value of the holdings. All values are decimals: an adjustment of -0.05 lowers a type 1 charge to 0.34.

A positive adjustment follows a rally above the three-year average and raises the capital insurers need for the same equities; a negative one follows a fall and frees capital. Read it with the EIOPA risk-free rates, the other market input of the standard formula, to see how the market moved the capital requirements of insurers.

**Also known as:** equity dampener, symmetric adjustment, Solvency II equity charge.

**References:**

- paper | [European Union, Commission Delegated Regulation (EU) 2015/35 (Solvency II), Article 172](https://eur-lex.europa.eu/eli/reg_del/2015/35/oj){:target="_blank"}
- source | EIOPA, [Symmetric adjustment of the equity capital charge](https://www.eiopa.europa.eu/tools-and-data/symmetric-adjustment-equity-capital-charge_en){:target="_blank"} (EIOPA_symmetric_adjustment)

**Args:**

- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The symmetric adjustment and the type 1 and type 2 equity charges,
indexed by date.

**Notes:**

- Every value is a decimal fraction (0.0771 for 7.71%). Weekly and monthly periods take the value on the last
day of each period, which is the value insurers apply at that reporting date.
- Related measures: the EIOPA risk-free rate.
- The symmetric adjustment applies only to insurers on the standard formula, not to those with an approved
internal model, and only to the equity risk charge, with other charges (such as for strategic participations or
long-term equity investments) set differently. It is based on one index for all of Europe, so it moves with the
broad market rather than with an insurer's own holdings. As a three-year average, AI lags: after a long rally
the adjustment stays positive even when prices have started to fall.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-04-01', end_date='2026-09-30')

fixedincome.get_eiopa_symmetric_adjustment(period='monthly')
```

Which returns:

|         |   Symmetric Adjustment |   Type 1 Equity Charge |   Type 2 Equity Charge |
|:--------|-----------------------:|-----------------------:|-----------------------:|
| 2026-04 |                 0.0767 |                 0.4667 |                 0.5667 |
| 2026-05 |                 0.0868 |                 0.4768 |                 0.5768 |
| 2026-06 |                 0.0894 |                 0.4794 |                 0.5794 |
| 2026-07 |                 0.0951 |                 0.4851 |                 0.5851 |
| 2026-08 |                 0.0938 |                 0.4838 |                 0.5838 |
| 2026-09 |                 0.0771 |                 0.4671 |                 0.5671 |

---

## get_bank_of_england_yield_curve
Retrieve the UK yield curves the Bank of England estimates daily from 1985: the spot rates of UK government bonds (gilts) and of overnight index swaps on SONIA (OIS, from 2009), for maturities from 0.5 years to 40 years (25 years for OIS).

The Bank of England's yield curves are the UK spot curves the Bank estimates daily from 1985: the zero-coupon rates of UK government bonds (gilts) and of overnight index swaps on SONIA (OIS, from 2009), for maturities from 0.5 years to 40 years (25 years for OIS). Unlike the par yields of 5, 10 and 20 years of the government bond yield curve, they cover the full range of maturities with history back to 1985. They answer what the UK government, and the market for overnight rates, pay for money over every horizon, the curves for discounting sterling cash flows.

The Bank of England publishes them continuously compounded, and they are returned that way: a spot rate r discounts a payment in t years with the formula:

$$
\text{Discount Factor} = \exp\left(-r \cdot t\right)
$$

A rising curve means longer borrowing costs more, usually because the market expects higher rates or asks a term premium; an inverted short end that the market expects the Bank to cut rates. The gap between the gilt and the OIS curve shows the price of gilts compared with the expected policy rate, which moves with the supply of and demand for gilts. The real and the implied inflation curves of the Bank, in the economics module, split the nominal curve into its real rate and its inflation compensation.

**Also known as:** gilt curve, UK spot curve, SONIA OIS curve.

**References:**

- paper | Anderson, N. and Sleath, J. (2001). "New Estimates of the UK Real and Nominal Yield Curves." Bank of England Working Paper No. 126. [https://www.bankofengland.co.uk/working-paper/2001/new-estimates-of-the-uk-real-and-nominal-yield-curves](https://www.bankofengland.co.uk/working-paper/2001/new-estimates-of-the-uk-real-and-nominal-yield-curves){:target="_blank"}
- paper | Waggoner, D.F. (1997). "Spline Methods for Extracting Interest Rate Curves from Coupon Bond Prices." Federal Reserve Bank of Atlanta Working Paper 97-10.
- source | Bank of England, [UK nominal government liability and OIS spot curves](https://www.bankofengland.co.uk/statistics/yield-curves){:target="_blank"} (glcnominalddata, oisddata)

**Args:**

- <u>curve (str, optional):</u> The curve. Options are: "nominal" (the gilt spot curve), "ois" (the
SONIA overnight index swap spot curve). Defaults to "nominal".
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>growth (bool, optional):</u> Whether to return the growth data or the actual data. Defaults to False.
- <u>lag (int, optional):</u> The number of periods to lag the growth data by. Defaults to 1.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. When
combined with growth=True, standardizes the growth values instead of the raw
values. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The spot rates as decimals, indexed by date with a column per
maturity in years, in steps of half a year.

**Notes:**

- The par yields come from the government bond yield curve. The Bank of England's real and implied
inflation curves are part of `economics.get_real_yield_curve` and
`economics.get_breakeven_inflation_expectations` for the United Kingdom.
- The archive is a set of large files, of which only those covering the requested years are read, and they
are cached since past years do not change. Weekly and monthly periods take the curve on the last day of
each period.
- The Bank fits each curve with the variable roughness penalty spline of Anderson and Sleath (2001), a smoothing
spline after Waggoner (1997) that is allowed to bend more at the short end, where the market prices in policy
rate moves, than at the long end, where a smooth curve is expected. The nominal curve is fitted to the prices
of conventional gilts, the OIS curve to SONIA overnight index swap rates. The curves can be chosen daily,
weekly or monthly, the last value of each period.
- Fitted curves are smooth by design, so individual gilts trade above or below them, and the fit is least
reliable at the ends: at the shortest maturities, where few gilts exist, and at the longest, beyond the last
bonds. Continuous compounding gives slightly lower numbers than the annual or semi-annual yields of gilts
quoted in the market, so convert before comparing. The OIS curve is the closer one to a risk-free rate, the
gilt curve includes the supply and convenience of government bonds.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-04-01', end_date='2026-09-30')

fixedincome.get_bank_of_england_yield_curve(period='monthly')[
    ['1Y', '3Y', '5Y', '10Y', '20Y', '30Y']
]
```

Which returns:

|         |     1Y |     3Y |     5Y |    10Y |    20Y |    30Y |
|:--------|-------:|-------:|-------:|-------:|-------:|-------:|
| 2026-04 | 0.0426 | 0.0433 | 0.0447 | 0.0506 | 0.0573 | 0.0581 |
| 2026-05 | 0.0403 | 0.0414 | 0.043  | 0.0486 | 0.0555 | 0.0563 |
| 2026-06 | 0.0402 | 0.041  | 0.0427 | 0.0483 | 0.0552 | 0.0561 |
| 2026-07 | 0.0417 | 0.0438 | 0.0456 | 0.051  | 0.058  | 0.0589 |
| 2026-08 | 0.0418 | 0.0441 | 0.046  | 0.0514 | 0.0582 | 0.0591 |
| 2026-09 | 0.0442 | 0.0478 | 0.0494 | 0.054  | 0.0598 | 0.06   |

---

## get_inflation_swap_rate
Calculate the zero-coupon and year-on-year inflation swap rates the government bond market implies: the inflation the market expects, as the fair fixed rates of swaps on US CPI-U inflation (from Treasury and TIPS yields) or euro area HICP inflation excluding tobacco (from nominal and inflation-linked German federal securities).

An inflation swap exchanges the inflation of a price index for a fixed rate. A zero-coupon inflation swap pays the growth of the price index over its life against a fixed rate compounded over the same years; a year-on-year swap pays each year's inflation against a fixed rate every year. The fair fixed rates are the inflation the market expects, and the government bond market implies them: for US CPI-U inflation through the Treasury and TIPS yields, for euro area HICP inflation excluding tobacco through the nominal and inflation-linked German federal securities.

The formula for the inflation swap rates is as follows:

$$
K(T) = \frac{1 + n(T)}{1 + r(T)} - 1
$$

$$
f_{i} = \frac{(1 + K(i))^{i}}{(1 + K(i - 1))^{i - 1}} - 1
$$

$$
\text{Year on Year Inflation Swap Rate} = \frac{\sum_{i=1}^{T} P(i) \cdot f_{i}}{\sum_{i=1}^{T} P(i)}
$$

Where $$K(T)$$ is the zero-coupon inflation swap rate, $$f_{i}$$ the forward year-on-year rate, $$n(T)$$ and $$r(T)$$ are the annually compounded nominal and real zero-coupon rates of maturity T and $$P(i) = (1 + n(i))^{-i}$$ the nominal discount factor. Every rate is annually compounded.

Read the zero-coupon rate as the average inflation the government bond market expects over the whole life, a breakeven rather than a forecast, since it is built from the yields of bonds and also carries the liquidity of those bonds and any compensation for inflation risk. The year-on-year rate is a discounted average of the expected inflation of each single year of the life, so a year-on-year rate above the zero-coupon rate of the same maturity says the market expects inflation to rise over the period.

**Also known as:** ZCIS rate, YoY swap rate, zero-coupon breakeven inflation, inflation swap curve.

**References:**

- paper | Jarrow, R. and Yildirim, Y. (2003). "Pricing Treasury Inflation Protected Securities and Related Derivatives using an HJM Model." Journal of Financial and Quantitative Analysis, 38(2), 337-358.
- paper | Kerkhof, J. (2005). "Inflation Derivatives Explained." Lehman Brothers Fixed Income Quantitative Research.
- paper | Brigo, D. and Mercurio, F. (2006). "Interest Rate Models - Theory and Practice." Springer, 2nd edition, ch. 15.
- library | Referenced against QuantLib's [ZeroCouponInflationSwap.fairRate](https://www.quantlib.org/reference/class_quant_lib_1_1_zero_coupon_inflation_swap.html){:target="_blank"}
- library | Referenced against QuantLib's [YearOnYearInflationSwap.fairRate](https://www.quantlib.org/reference/class_quant_lib_1_1_year_on_year_inflation_swap.html){:target="_blank"}

**Args:**

- <u>country (str, optional):</u> The country. Options are: "United States" (CPI-U, Treasury and
TIPS curves), "Germany" (euro area HICP excluding tobacco, Bundesbank curves).
Defaults to "United States".
- <u>date (str &#124; None, optional):</u> The day (YYYY-MM-DD), or the last day before it with a
real yield curve. Defaults to None, the end date.
- <u>maturities (list[float] &#124; str &#124; None, optional):</u> The swap maturities in years, or
labels such as "5Y", as a list or a comma-separated string, all positive. A
maturity beyond the longest of the nominal and real curves holds their zero
rates flat from there, which is logged. Defaults to None, the maturities of
the real yield curve.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per maturity (in years), the Nominal Zero Rate, Real Zero Rate,
Zero-Coupon Inflation Swap Rate and Year-on-Year Inflation Swap Rate (decimals,
annually compounded; the year-on-year rate only for whole years) and the Date of
the curves.

**Notes:**

- The rates are breakevens of government bonds. Traded inflation swaps can be quoted
above them (the inflation swap basis), which can reflect the liquidity of
inflation-linked bonds and the funding of the hedge.
- The breakevens include the inflation risk premium, so they are not a pure forecast
of inflation.
- The index of the swaps is observed with the lag of the bonds (three months for TIPS
and inflation-linked German federal securities).
- The nominal zero rates are bootstrapped from the government par yield curve (as in
the zero coupon curve), the real ones from the real par yields of the inflation-linked bonds with their
coupons (twice a year for TIPS, once for inflation-linked German federal securities), held at the
shortest quoted real yield before its maturity.
- Related measures: the zero coupon curve, the forward inflation index.
- With nominal and real zero-coupon curves, the forward index of maturity T is
$$\frac{I(0) \cdot P_{\text{real}}(T)}{P_{\text{nominal}}(T)}$$ (Jarrow and Yildirim, 2003). The zero-coupon swap rate is then the
zero-coupon breakeven inflation rate, and the year-on-year swap rate the discount-weighted average of the
forward year-on-year rates (Kerkhof, 2005; Brigo and Mercurio, 2006, ch. 15).
- The year-on-year rates carry no convexity adjustment, which needs the volatilities of real and nominal rates.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2026-10-01", end_date="2026-11-20")

fixedincome.get_inflation_swap_rate(
    show_columns=["Zero-Coupon Inflation Swap Rate", "Year-on-Year Inflation Swap Rate", "Date"]
)
```

Which returns:

|   Maturity |   Zero-Coupon Inflation Swap Rate |   Year-on-Year Inflation Swap Rate | Date       |
|-----------:|----------------------------------:|-----------------------------------:|:-----------|
|          5 |                            0.0217 |                             0.0216 | 2026-11-20 |
|          7 |                            0.0215 |                             0.0215 | 2026-11-20 |
|         10 |                            0.0215 |                             0.0215 | 2026-11-20 |
|         20 |                            0.0242 |                             0.0234 | 2026-11-20 |
|         30 |                            0.0211 |                             0.022  | 2026-11-20 |

---

## get_forward_inflation_index
Calculate the forward US consumer price index (CPI-U, not seasonally adjusted) of every coming month: the price level the inflation swap rates the Treasury and TIPS curves imply, with the monthly seasonality of the CPI.

The forward inflation index is the price level the market expects for each coming month. For the US consumer price index (CPI-U, not seasonally adjusted) it follows from the inflation swap rates the Treasury and TIPS curves imply, which fix the growth of the index over whole years.

Within a year, prices rise faster in some months than in others, so each month's forward index is moved by its seasonal factor relative to that of the base month (Belgrade, Benhamou and Koehler, 2004; Kerkhof, 2005). The seasonal factors are estimated from the CPI history: the average log change of each calendar month above the average of all months, accumulated over the year and scaled so that the twelve factors multiply to 1.

The formula for the forward inflation index is as follows:

$$
I(m) = \frac{I(0) \cdot \left(1 + K\left(\frac{m}{12}\right)\right)^{m/12} \cdot S_{M}}{S_{B}}
$$

$$
K(T) = \frac{1 + n(T)}{1 + r(T)} - 1
$$

$$
s_{k} = \text{Mean}_{k}\left(\ln\left(\frac{I_{t}}{I_{t-1}}\right)\right) - \operatorname{mean}\left(\ln\left(\frac{I_{t}}{I_{t-1}}\right)\right)
$$

$$
C_{k} = \sum_{j=1}^{k} s_{j}
$$

$$
S_{k} = \exp\left(C_{k} - \frac{\sum_{j=1}^{12} C_{j}}{12}\right)
$$

Where $$I(0)$$ is the CPI of the base month, m the months after it, K the annually compounded zero-coupon inflation swap rate (interpolated linearly between whole years), n and r the annually compounded nominal and real zero rates of the Treasury and TIPS curves, $$\text{Mean}_{k}$$ the mean over the months of calendar month k and S the seasonal factors (all 1 without seasonality), with $$S_{M}$$ that of the calendar month of m and $$S_{B}$$ that of the base month.

The forward index is the expected CPI level in a given month, so comparing it with the index that has been published shows whether the market expects inflation above or below what has been priced so far. The seasonal factors come from the CPI history, so the path within a year reflects past seasonality and not a forecast of this year's monthly pattern. A month that looks out of line with its neighbours is best read against the same calendar month in other years.

**Also known as:** forward CPI, CPI fixing curve, inflation index curve, seasonal adjustment of inflation swaps.

**References:**

- paper | Belgrade, N., Benhamou, E. and Koehler, E. (2004). "A Market Model for Inflation." SSRN working paper 576081.
- paper | Kerkhof, J. (2005). "Inflation Derivatives Explained." Lehman Brothers Fixed Income Quantitative Research, section on seasonality.
- library | Referenced against QuantLib's [ZeroInflationIndex](https://www.quantlib.org/reference/class_quant_lib_1_1_zero_inflation_index.html){:target="_blank"}
- library | Referenced against QuantLib's [MultiplicativePriceSeasonality](https://www.quantlib.org/reference/class_quant_lib_1_1_multiplicative_price_seasonality.html){:target="_blank"}

**Args:**

- <u>date (str &#124; None, optional):</u> The day (YYYY-MM-DD) of the curves, or the last day
before it with a real yield curve. Defaults to None, the end date.
- <u>years (int, optional):</u> The number of years of months after the base month.
Defaults to 5.
- <u>seasonality (bool, optional):</u> Whether to apply the monthly seasonal factors.
Defaults to True.
- <u>seasonality_years (int, optional):</u> The years of CPI history before the base month
the seasonal factors are estimated on. The keyless BLS API covers about three
years; a FRED API key gives the rest. Defaults to 10.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied to the result in order,
such as "sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), along the dates of each series. A window needs that many
periods of the result, so its first periods are empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per month after the base month, the Forward CPI (with the seasonal
factors when seasonality is True), the Trend CPI (without them), the Seasonal
Factor relative to the base month and the Zero-Coupon Inflation Swap Rate of the
horizon (annually compounded).

**Notes:**

- Without a FRED API key the seasonality is estimated on the CPI the BLS returns
(about three years before the base month), which is logged.
- The swap rates are breakevens of government bonds, see the inflation swap rate.
- The base month is the third month before the date's month, the CPI the reference CPI of TIPS starts
from on the first of the month (31 CFR 356), so the breakevens price the inflation from it on.
- Related measures: the inflation swap rate.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2026-10-01", end_date="2026-11-20")

fixedincome.get_forward_inflation_index(years=1)
```

Which returns:

| Month   |   Forward CPI |   Trend CPI |   Seasonal Factor |   Zero-Coupon Inflation Swap Rate |
|:--------|--------------:|------------:|------------------:|----------------------------------:|
| 2026-09 |       335.388 |     335.524 |            0.9996 |                            0.0196 |
| 2026-10 |       335.709 |     336.068 |            0.9989 |                            0.0196 |
| 2026-11 |       334.568 |     336.613 |            0.9939 |                            0.0196 |
| 2026-12 |       334.306 |     337.16  |            0.9915 |                            0.0196 |
| 2027-01 |       335.731 |     337.707 |            0.9941 |                            0.0196 |
| 2027-02 |       337.16  |     338.255 |            0.9968 |                            0.0196 |
| 2027-03 |       339.026 |     338.804 |            1.0007 |                            0.0196 |
| 2027-04 |       340.487 |     339.354 |            1.0033 |                            0.0196 |
| 2027-05 |       341.337 |     339.904 |            1.0042 |                            0.0196 |
| 2027-06 |       341.073 |     340.456 |            1.0018 |                            0.0196 |
| 2027-07 |       341.073 |     341.008 |            1.0002 |                            0.0196 |
| 2027-08 |       341.562 |     341.562 |            1      |                            0.0196 |

---

## get_loan_payment
Calculate the monthly payment of a new 30-year fixed-rate mortgage at every weekly US mortgage rate: what the same loan costs a buyer at each date, with the total interest over its life, the interest in its first payment and how the payment compares with the one at the start date.

The loan payment is the monthly payment of a fixed-rate mortgage, an annuity: it is repaid in equal payments that cover the interest on the balance and repay part of the loan. The payment depends on the mortgage rate, so the same house at the same price costs a buyer more each month when rates rise. Following the payment of a new 30-year mortgage through the weekly US mortgage rates shows this through the rate cycle, with the total interest over the life of the loan, the interest in the first payment and how the payment compares with the one at the start date. A 400,000 US dollar loan costs 1,611.86 a month at the 2.65% of January 2021 and 2,709.74 at 7.18%, 68.1% more.

The formula for the loan payment is as follows:

$$
\text{Payment} = \frac{L \cdot r}{1 - (1 + r)^{-n}} \quad \text{if } r \neq 0
$$

$$
\text{Payment} = \frac{L}{n} \quad \text{if } r = 0
$$

$$
\text{Total Interest} = \text{Payment} \cdot n - L
$$

$$
\text{First Payment Interest} = L \cdot r
$$

$$
\text{Change} = \frac{\text{Payment}}{\text{Payment}_{0}} - 1
$$

Where L is the principal, the amount borrowed, r the rate per payment (the rate divided by the payments per year), n the number of payments (the years times the payments per year) and $$\text{Payment}_{0}$$ the Payment on the first date, the base of the Change.

Read the payment as the monthly cost of the loan at that rate, with the principal held fixed, so the change column isolates what a rate move alone does to the cost. The total interest is what the buyer pays beyond the amount borrowed, and the first payment's interest shows how little of an early payment repays principal on a long loan. A zero rate gives the principal divided by the number of payments.

**Also known as:** mortgage payment, monthly payment, annuity payment, mortgage calculator, loan calculator, cost of a mortgage.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>principal (float, optional):</u> The amount borrowed, above 0. Defaults to 400,000.
- <u>years (float, optional):</u> The term of the loan in years, above 0. The rate stays the 30-year
fixed mortgage rate for another term. Defaults to 30.
- <u>payments_per_year (int, optional):</u> The number of payments per year, at least 1. Defaults to 12.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per survey date the Rate (a decimal), the Payment, the Total Interest
over the life of the loan and the First Payment Interest, in the currency of the
principal, and the Change of the Payment since the first date (a decimal), as the
Change of the affordable loan. The change between two other dates follows from
narrowing start_date to the first of them.

**Notes:**

- The rate is that of `Economics.get_mortgage_rate_30_year`, from FRED when a FRED API key is set and from
Freddie Mac otherwise.
- For a rate of your own, use `loan_model.get_loan_payment`, which takes a number or a series of rates.
- Related measures: the affordable loan, the amortization schedule.
- The mortgage rates are the weekly averages of the 30-year fixed rate in Freddie Mac's Primary Mortgage Market
Survey. US mortgage rates are quoted as a nominal annual rate compounded monthly, so the rate per payment is
the annual rate divided by twelve (7.18% is 0.5983% a month).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2021-01-01', end_date='2026-11-06')

fixedincome.get_loan_payment().iloc[[0, -1]]
```

Which returns:

| Date       |   Rate |   Payment |   Total Interest |   First Payment Interest |   Change |
|:-----------|-------:|----------:|-----------------:|-------------------------:|---------:|
| 2021-01-07 | 0.0265 |   1611.86 |           180268 |                  883.333 |   0      |
| 2026-11-05 | 0.0718 |   2709.74 |           575506 |                 2393.33  |   0.6811 |

---

## get_affordable_loan
Calculate the loan a fixed monthly payment carries at every weekly US mortgage rate: the 30-year fixed-rate mortgage the payment repays, and how that loan compares with the one it carried at the start date.

The affordable loan is the amount a fixed monthly payment can repay. A fixed-rate mortgage is an annuity, repaid in equal payments, so the same monthly budget repays a smaller loan when rates rise: it measures how much house a buyer can afford as rates move. The 1,611.86 a month of a 400,000 US dollar loan at 2.65% carries 237,935 at 7.18%.

The mortgage rates are the weekly averages of the 30-year fixed rate in Freddie Mac's Primary Mortgage Market Survey. US mortgage rates are quoted as a nominal annual rate compounded monthly, so the rate per payment is the annual rate divided by twelve.

The formula for the affordable loan is as follows:

$$
\text{Affordable Loan} = \frac{P \cdot \left(1 - (1 + r)^{-n}\right)}{r} \quad \text{if } r \neq 0
$$

$$
\text{Affordable Loan} = P \cdot n \quad \text{if } r = 0
$$

$$
\text{Change} = \frac{\text{Affordable Loan}}{\text{Affordable Loan}_{0}} - 1
$$

Where P is the payment per period, r the rate per payment (the rate divided by the payments per year), n the number of payments (the years times the payments per year) and $$\text{Affordable Loan}_{0}$$ the Affordable Loan on the first date, the base of the Change.

The affordable loan is the principal a fixed monthly payment supports at each rate: a fall in it is the borrowing power that higher rates take away from the same budget. The change against the start date shows that loss in proportion. The figure is for a 30-year loan by default at the stated rate, so a shorter term gives a different amount for the same payment.

**Also known as:** affordability, how much can I borrow, mortgage affordability, borrowing capacity, loan amount from payment.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>payment (float &#124; None, optional):</u> The payment per period, above 0. Defaults to None, the
payment of a loan of principal at the first rate between the start and end date.
- <u>principal (float, optional):</u> The loan, above 0, whose payment at the first rate is used when
no payment is given. Defaults to 400,000.
- <u>years (float, optional):</u> The term of the loan in years, above 0. The rate stays the 30-year
fixed mortgage rate for another term. Defaults to 30.
- <u>payments_per_year (int, optional):</u> The number of payments per year, at least 1. Defaults to 12.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per survey date the Rate (a decimal), the Payment, the Affordable Loan
and its Change since the first date (a decimal).

**Notes:**

- By default the payment is the one a 400,000 US dollar loan had at the first rate of the range.
- The rate comes from FRED when a FRED API key is set and from Freddie Mac otherwise.
- For a rate of your own, use `loan_model.get_affordable_loan`.
- Related measures: the loan payment.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2021-01-01', end_date='2026-11-06')

fixedincome.get_affordable_loan().iloc[[0, -1]]
```

Which returns:

| Date       |   Rate |   Payment |   Affordable Loan |   Change |
|:-----------|-------:|----------:|------------------:|---------:|
| 2021-01-07 | 0.0265 | 1611.8552 |       400000.0000 |   0.0000 |
| 2026-11-05 | 0.0718 | 1611.8552 |       237935.0883 |  -0.4052 |

---

## get_amortization_schedule
Calculate the amortization schedule of a new 30-year fixed-rate mortgage at the US mortgage rate of a date: per monthly payment the part that is interest, the part that repays the loan and the balance left.

An amortization schedule splits each payment of a loan into the part that is interest and the part that repays the loan, with the balance left after it. It answers how a mortgage is paid off over time: how much of each payment goes to the lender as interest, how fast the debt falls and what is still owed at any point, for example when selling or refinancing.

The formula for the amortization schedule is as follows:

$$
\text{Payment} = \frac{L \cdot r}{1 - (1 + r)^{-n}}
$$

$$
\text{Interest}(k) = \text{Balance}(k - 1) \cdot r
$$

$$
\text{Principal}(k) = \text{Payment} - \text{Interest}(k)
$$

$$
\text{Balance}(k) = \text{Balance}(k - 1) - \text{Principal}(k)
$$

Where L is the principal, the balance before the first payment, r = Rate / payments per year the rate per payment, n the number of payments and Payment the annuity payment of the loan, the same every period. Early payments are mostly interest, the more so the higher the rate: the first payment of a 400,000 US dollar loan at 7.18% is 2,393.33 of interest and 316.41 of repayment. As the balance falls, the interest part shrinks and the repayment part grows, so half the loan is repaid well after half the term.

The schedule shows how sensitive the cost of a home is to the rate: at a higher rate the same payment repays less of the loan in the early years, and the total interest over the term can exceed the principal. Compare schedules at the rates of different dates to see how the rate environment changes the cost of the same house, and the loan payment and affordable loan of the same module for the payment and the loan size a payment can carry.

**Also known as:** amortization table, mortgage schedule, repayment schedule, interest and principal per payment, remaining balance.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- paper | [Freddie Mac, About the Primary Mortgage Market Survey](https://www.freddiemac.com/pmms/about-pmms){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>principal (float, optional):</u> The amount borrowed, above 0. Defaults to 400,000.
- <u>years (float, optional):</u> The term of the loan in years, above 0. The rate stays the 30-year
fixed mortgage rate for another term. Defaults to 30.
- <u>payments_per_year (int, optional):</u> The number of payments per year, at least 1. Defaults to 12.
- <u>date (str &#124; None, optional):</u> The date of the rate (YYYY-MM-DD). Defaults to None, the
latest rate up to the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per payment number (1 to years * payments per year) the Rate (a
decimal), the Payment, the Interest, the Principal repaid and the Balance after it.

**Notes:**

- The payment is calculated as in the loan payment.
- The rate comes from FRED when a FRED API key is set and from Freddie Mac otherwise.
- For a rate of your own, use `loan_model.get_amortization_schedule`.
- The mortgage rate is the weekly average 30-year fixed rate of Freddie Mac's Primary Mortgage Market Survey on
the date (the last survey on or before it). Freddie Mac calculates it from the rates of the thousands of loan
applications that lenders submit to it each week, for conventional, conforming, fully amortizing home purchase
loans on a single-family home, for a borrower with good credit and a 20% down payment. US mortgage rates are
quoted as a nominal annual rate compounded monthly.
- The survey rate is an average for borrowers with good credit and a 20% down payment; a borrower with a lower
score, a smaller down payment or a larger (jumbo) loan pays more, and points paid up front to lower the rate
are not part of it. The payment here is principal and interest only: property taxes, home insurance and
mortgage insurance that most borrowers pay with it are left out. The schedule assumes the loan runs its full
term with no extra payments, while many mortgages are repaid early through a sale or a refinancing, which this
schedule does not model. See the pass-through cash flows of the same module for loans that are repaid early.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-01-01', end_date='2026-11-06')

fixedincome.get_amortization_schedule().iloc[[0, 1, 2, 119, 239, 359]]
```

Which returns:

|   Payment Number |   Rate |   Payment |   Interest |   Principal |     Balance |
|-----------------:|-------:|----------:|-----------:|------------:|------------:|
|                1 | 0.0718 | 2709.7393 |  2393.3333 |    316.4060 | 399683.5940 |
|                2 | 0.0718 | 2709.7393 |  2391.4402 |    318.2992 | 399365.2948 |
|                3 | 0.0718 | 2709.7393 |  2389.5357 |    320.2036 | 399045.0912 |
|              120 | 0.0718 | 2709.7393 |  2066.2399 |    643.4995 | 344689.0688 |
|              240 | 0.0718 | 2709.7393 |  1393.1739 |   1316.5655 | 231525.8632 |
|              360 | 0.0718 | 2709.7393 |    16.1168 |   2693.6225 |      0.0000 |

---

## get_pass_through_cash_flows
Calculate the monthly cash flows of a mortgage pass-through security on new 30-year fixed-rate mortgages at the US mortgage rate of a date: the interest, the scheduled principal and the prepayments that the investors in a pool of mortgages receive.

A mortgage pass-through is the basic mortgage-backed security (MBS). It passes the monthly payments of a pool of mortgages on to the investors who own it, after the fees of the servicer that collects them and of the agency that guarantees them. It differs from other bonds in two ways: every payment repays a part of the principal, and homeowners can repay the whole loan at any time, which they do when they move or when a new loan is cheaper. So nobody knows in advance when the principal comes back. Investors describe this with a prepayment speed.

The usual scale is the PSA model, the standard prepayment model of the Bond Market Association. At 100 PSA the prepayments run at 0.2% of the pool a year in the first month, rise by 0.2% every month as the loans age and stay at 6% a year from month 30. At 200 PSA they are twice as high in every month.

The formula for the pass-through cash flows is as follows:

$$
\text{CPR}_{k} = \min\left(\frac{\text{Speed}}{100} \cdot 0.002 \cdot \min\left(k, 30\right), 1\right)
$$

$$
\text{SMM}_{k} = 1 - (1 - \text{CPR}_{k})^{1/12}
$$

$$
\text{Payment}_{k} = \frac{\text{Outstanding}_{k} \cdot r}{1 - (1 + r)^{-(n - k + 1)}}
$$

$$
\text{Interest}_{k} = \frac{\text{Outstanding}_{k} \cdot \text{Pass Through Rate}}{12}
$$

$$
\text{Scheduled Principal}_{k} = \text{Payment}_{k} - \text{Outstanding}_{k} \cdot r
$$

$$
\text{Prepayment}_{k} = \text{SMM}_{k} \cdot (\text{Outstanding}_{k} - \text{Scheduled Principal}_{k})
$$

$$
\text{Outstanding}_{k+1} = \text{Outstanding}_{k} - \text{Scheduled Principal}_{k} - \text{Prepayment}_{k}
$$

Where k is the month, n the number of months, r the mortgage rate / 12, $$\text{CPR}_{k}$$ the conditional prepayment rate, an annual rate, and $$\text{SMM}_{k}$$ the single monthly mortality, the share of the pool that is repaid early in the month. The pass-through rate is the mortgage rate minus the fees.

Compare the prepayments with the scheduled principal: in the early years most of the principal comes from prepayments, even at a moderate speed, so the speed decides how long the investment lasts. A higher speed moves principal to the front and lowers all later interest, which hurts an investor who paid more than par. From 100 PSA on the cash flow grows until month 30, as the prepayments do, and then falls with the balance.

**Also known as:** mortgage-backed security, MBS, agency MBS, mortgage pool, prepayments, PSA speed, CPR, SMM, single monthly mortality, conditional prepayment rate.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- library | Referenced against SIFMA's [Standard Formulas for the Analysis of Mortgage-Backed Securities, section B](https://www.sifma.org/wp-content/uploads/2017/08/chsf.pdf){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>principal (float, optional):</u> The principal of the pool, above 0. Defaults to 1,000,000.
- <u>years (float, optional):</u> The term of the mortgages in years, a whole number of months. The rate
stays the 30-year fixed mortgage rate for another term. Defaults to 30.
- <u>psa_speed (float, optional):</u> The speed of the prepayments in percent of the PSA model, at least
0 (0 for no prepayments). Defaults to 100.
- <u>conditional_prepayment_rate (float &#124; None, optional):</u> One annual prepayment rate for all months
as a decimal, from 0 to 1, instead of the PSA model. Defaults to None.
- <u>fees (float, optional):</u> The part of the mortgage rate that the servicer and the guarantor keep,
as a decimal. Defaults to 0.0075.
- <u>date (str &#124; None, optional):</u> The date of the rate (YYYY-MM-DD). Defaults to None, the
latest rate up to the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per Month (1 to years * 12) the Mortgage Rate and Pass-Through Rate, the
Outstanding principal at the start of the month, the Prepayment Rate (the CPR, a decimal),
the Interest and Scheduled Principal, the Prepayment, the total Principal and the Cash Flow.

**Notes:**

- The rate comes from FRED when a FRED API key is set and from Freddie Mac otherwise, as for the
amortization schedule.
- The default fees are the minimum servicing fee of Fannie Mae, 0.25%
([https://servicing-guide.fanniemae.com/svc/f-2-08/servicing-fees-mbs-mortgage-loans](https://servicing-guide.fanniemae.com/svc/f-2-08/servicing-fees-mbs-mortgage-loans){:target="_blank"}), and the ongoing
guarantee fee, which was 0.49% on average for the loans that Fannie Mae and Freddie Mac acquired in 2024
([https://www.fhfa.gov/reports/single-family-guarantee-fees/2024](https://www.fhfa.gov/reports/single-family-guarantee-fees/2024){:target="_blank"}).
- Defaults of homeowners come back as prepayments, as the agency guarantees the principal.
- For a pool of your own, with another rate, older loans or a prepayment rate per month, use
`mortgage_model.get_pass_through_cash_flows`.
- Related measures: the pass-through measures, the amortization schedule.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-01-01', end_date='2026-11-06')

fixedincome.get_pass_through_cash_flows(
    psa_speed=150,
    show_columns=["Outstanding", "Prepayment Rate", "Interest", "Scheduled Principal", "Prepayment", "Cash Flow"],
).iloc[[0, 1, 29, 119, 239, 359]]
```

Which returns:

|   Month |   Outstanding |   Prepayment Rate |   Interest |   Scheduled Principal |   Prepayment |   Cash Flow |
|--------:|--------------:|------------------:|-----------:|----------------------:|-------------:|------------:|
|       1 |         1e+06 |             0.003 |  5358.33   |               791.015 |      250.146 |    6399.49  |
|       2 |    998959     |             0.006 |  5352.75   |               795.549 |      500.459 |    6648.76  |
|      30 |    871627     |             0.09  |  4670.47   |               840.678 |     6816.88  |   12328     |
|     120 |    380452     |             0.09  |  2038.59   |               708.942 |     2972.79  |    5720.32  |
|     240 |     99893.8   |             0.09  |   535.264  |               564.832 |      777.589 |    1877.68  |
|     360 |       450.015 |             0.09  |     2.4113 |               450.015 |        0     |     452.426 |

---

## get_pass_through_measures
Calculate the price, yield, weighted average life, durations and convexity of a mortgage pass-through security at several prepayment speeds: how much the value and the length of the investment depend on when homeowners repay the mortgages, for new 30-year fixed-rate mortgages at the US mortgage rate of a date.

A mortgage pass-through (the basic mortgage-backed security) has no fixed maturity, as homeowners repay their loans early when they move or refinance. The weighted average life is therefore used in its place: the average time until a dollar of principal is paid back. It is long when few homeowners prepay and short when many do. The same holds for the duration, the percentage the price falls when the yield rises by one percentage point.

Every row assumes another speed of the PSA model: at 100 PSA the prepayments rise to 6% of the pool a year in the first 30 months and stay there, at 200 PSA they are twice as high.

The formula for the pass-through measures is as follows:

$$
t_{k} = \frac{30 \cdot k + \text{Delay}}{360}
$$

$$
\text{Price} = \frac{100 \cdot \sum \left(\frac{\text{CF}_{k}}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{k}}}\right)}{\text{Outstanding}_{1}}
$$

$$
\text{Mortgage Yield} = 12 \cdot \left(\left(1 + \frac{y}{2}\right)^{1/6} - 1\right)
$$

$$
\text{Weighted Average Life} = \frac{\sum \left(t_{k} \cdot \text{Principal}_{k}\right)}{\sum \text{Principal}_{k}}
$$

$$
\text{Macaulay Duration} = \frac{\sum \left(\frac{t_{k} \cdot \text{CF}_{k}}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{k}}}\right)}{\sum \left(\frac{\text{CF}_{k}}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{k}}}\right)}
$$

$$
\text{Modified Duration} = \frac{\text{Macaulay Duration}}{1 + \frac{y}{2}}
$$

Where $$\text{CF}_{k}$$ is the cash flow of month k (see the pass-through cash flows), $$t_{k}$$ the time in years until the investors receive it, Delay the days the payment takes to reach them and y the yield, a bond-equivalent yield that is compounded twice a year like that of US Treasuries.

Read the table from the top down as rates that fall and homeowners that refinance: the average life and the duration shrink, so the investor gets the principal back when it can only be invested at lower rates (contraction risk). When rates rise the opposite happens and the money is locked in for longer (extension risk). Give a yield below the pass-through rate to see the first effect in the price: the premium over par gets smaller with every step in speed, because the high interest is received for a shorter time. This is why the price of a pass-through rises less when yields fall than it drops when they rise, its negative convexity.

**Also known as:** mortgage-backed security, MBS, agency MBS, average life, WAL, prepayment risk, contraction risk, extension risk, cash flow yield, PSA speed.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- library | Referenced against SIFMA's [Standard Formulas for the Analysis of Mortgage-Backed Securities, sections E and G](https://www.sifma.org/wp-content/uploads/2017/08/chsf.pdf){:target="_blank"}
- source | FRED (Federal Reserve Bank of St. Louis), [30-Year Fixed Rate Mortgage Average in the United States](https://fred.stlouisfed.org/series/MORTGAGE30US){:target="_blank"} (MORTGAGE30US)
- source | Freddie Mac, [Primary Mortgage Market Survey, 30-year fixed rate](https://www.freddiemac.com/pmms/docs/PMMS_history.csv){:target="_blank"} (PMMS_history)

**Args:**

- <u>psa_speeds (float &#124; list[float] &#124; None, optional):</u> The prepayment speeds in percent of the PSA
model, each at least 0. Defaults to None, which is 0, 50, 100, 150, 200, 300 and 400.
- <u>price (float &#124; None, optional):</u> The price in percent of the principal, for which the yield is
calculated. Defaults to None, which is 100 (par) when no yield is given.
- <u>yield_to_maturity (float &#124; None, optional):</u> The bond-equivalent yield as a decimal, for which
the price is calculated instead. Defaults to None.
- <u>years (float, optional):</u> The term of the mortgages in years, a whole number of months. The rate
stays the 30-year fixed mortgage rate for another term. Defaults to 30.
- <u>fees (float, optional):</u> The part of the mortgage rate that the servicer and the guarantor keep,
as a decimal. Defaults to 0.0075.
- <u>payment_delay (int, optional):</u> The days between the end of a month and its payment. Defaults to
24, that of the uniform mortgage-backed securities of Fannie Mae and Freddie Mac.
- <u>date (str &#124; None, optional):</u> The date of the rate (YYYY-MM-DD). Defaults to None, the
latest rate up to the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per PSA Speed the Mortgage Rate and Pass-Through Rate, the Price in percent of the
principal, the Yield to Maturity (bond-equivalent) and Mortgage Yield (compounded monthly) as
decimals, the Weighted Average Life, Macaulay's Duration and Modified Duration in years and the
Convexity.

**Notes:**

- The rate comes from FRED when a FRED API key is set and from Freddie Mac otherwise, and the default fees are
explained at the pass-through cash flows.
- The durations and the convexity of a row hold its speed fixed. For the effect of rates on the speed, compare
the price at a lower yield and a higher speed with the price at a higher yield and a lower speed.
- The payment delay lowers the yield at par slightly below the bond equivalent of the pass-through rate, the
more so the faster the pool is repaid. The stated delay of the uniform mortgage-backed securities is 55 days,
which counts the month in which the interest accrues as well.
- The price is at the start of a month, without accrued interest. For a settlement within the month, a pool with
older loans or a rate of its own, use `mortgage_model.get_pass_through_measures`.
- Related measures: the pass-through cash flows, the duration, the callable bond price.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-01-01', end_date='2026-11-06')

fixedincome.get_pass_through_measures(
    yield_to_maturity=0.055,
    show_columns=["Price", "Yield to Maturity", "Weighted Average Life", "Modified Duration", "Convexity"],
)
```

Which returns:

|   PSA Speed |   Price |   Yield to Maturity |   Weighted Average Life |   Modified Duration |   Convexity |
|------------:|--------:|--------------------:|------------------------:|--------------------:|------------:|
|           0 | 111.062 |               0.055 |                 20.1052 |             11.0841 |    191.906  |
|          50 | 108.875 |               0.055 |                 15.0624 |              9.051  |    135.863  |
|         100 | 107.327 |               0.055 |                 11.7307 |              7.579  |     98.7059 |
|         150 | 106.2   |               0.055 |                  9.4656 |              6.4929 |     73.7137 |
|         200 | 105.358 |               0.055 |                  7.8784 |              5.6742 |     56.5784 |
|         300 | 104.204 |               0.055 |                  5.8781 |              4.5462 |     35.949  |
|         400 | 103.462 |               0.055 |                  4.7125 |              3.8195 |     24.8598 |

---

## get_treasury_auctions
Retrieve the results of the US Treasury auctions held between the start and end date: every bill, note, bond, TIPS and floating rate note the Treasury sold, with the yield it sold at, how many times the offering was bid (the bid-to-cover ratio) and who bought it.

Treasury auction results record every bill, note, bond, TIPS and floating rate note the US Treasury sold: the yield it sold at, how many times the offering was bid (the bid-to-cover ratio) and who bought it.

The U.S. Department of the Treasury publishes the auction results through its Fiscal Data API, from 1979 on.

Auction results show the demand for US government debt at issuance: a lower bid-to-cover ratio means fewer bids for every dollar offered, and the share for indirect bidders (which include foreign central banks) shows who bought.

The yield of notes and bonds is the high yield of the auction, a bond-equivalent yield compounded twice a year, and that of bills the investment rate (the bond equivalent yield); the high discount rate is the discount rate bills are quoted at.

Read the high yield against the yields of earlier auctions of the same tenor, since the auction sets the price of new debt and a rise over successive auctions means the Treasury paid more to sell it. Read the bid-to-cover ratio the same way, over time for one security type, because its level differs by tenor and by the size of the offering, and read the indirect share as the part of demand that came through dealers rather than as a measure of total demand.

**Also known as:** Treasury auction results, bid-to-cover ratio, auction demand, indirect bidders, Treasury issuance.

**References:**

- source | U.S. Department of the Treasury, [Fiscal Data, Treasury Securities Auctions Data](https://fiscaldata.treasury.gov/datasets/treasury-securities-auctions-data/){:target="_blank"} (`auctions_query`)
- source | U.S. Department of the Treasury, [TreasuryDirect, Treasury Auction Web Service (TA_WS), the auction results the Fiscal Data API takes them from](https://www.treasurydirect.gov/TA_WS/securities/search){:target="_blank"}

**Args:**

- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of security, or several (a list or
a comma-separated string). Options are: "Bill", "Cash Management Bill", "Note", "Bond",
"TIPS", "FRN", None (every kind). Defaults to None.
- <u>security_term (str &#124; None, optional):</u> The term as the Treasury writes it, such as
"13-Week", "10-Year" or "30-Year". Defaults to None, which returns every term.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which keeps the precision the Treasury publishes.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per auction, indexed by the auction date, with the security,
its dates, the Coupon Rate, Yield and High Discount Rate as decimals, the
Bid-to-Cover Ratio, the amounts in dollars and the bidder shares as decimals.

**Notes:**

- The Yield is the high yield of notes and bonds and the investment rate of bills; the High Discount Rate is
the discount rate bills are quoted at.
- The Bid-to-Cover Ratio is the Treasury's, which leaves out the Federal Reserve's (SOMA) bids, while the Total
Tendered and Total Accepted include them, so their ratio is lower when the Federal Reserve rolls over
maturing holdings.
- Auctions that are announced but not yet held, and older auctions for which the Treasury did not publish a
breakdown, show NaN for the missing results.
- The Fiscal Data API adds the results some days after an auction and at times not for weeks. The auctions
after the last one it has results for come from TreasuryDirect until the Fiscal Data API publishes them: the
same results of the Treasury, with the same fields, units and spelling. When TreasuryDirect cannot be
reached either, the auctions the Fiscal Data API has are returned with a note.
- The bidder shares of the auction results are each class's part of the competitive awards: primary dealers (who
must bid at every auction), direct bidders (buying for their own account) and indirect bidders (bidding through
a dealer, such as foreign and international monetary authorities and investment funds).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2025-01-01', end_date='2026-10-23')

auctions = fixedincome.get_treasury_auctions(security_type='Note', security_term='10-Year')

auctions[['Security Term', 'Reopening', 'Yield', 'Bid-to-Cover Ratio', 'Indirect Bidder Share']].tail()
```

Which returns:

| Auction Date   | Security Term   | Reopening   |   Yield |   Bid-to-Cover Ratio |   Indirect Bidder Share |
|:---------------|:----------------|:------------|--------:|---------------------:|------------------------:|
| 2025-08-06     | 10-Year         | No          | 0.04255 |                 2.35 |                  0.6423 |
| 2025-11-12     | 10-Year         | No          | 0.04074 |                 2.43 |                  0.67   |
| 2026-02-11     | 10-Year         | No          | 0.04177 |                 2.39 |                  0.6454 |
| 2026-05-12     | 10-Year         | No          | 0.04468 |                 2.4  |                  0.6395 |
| 2026-08-12     | 10-Year         | No          | 0.04683 |                 2.53 |                  0.7673 |

---

## get_bond_universe
Retrieve thousands of individual US dollar bonds with their price, yield to maturity, modified duration and spread over Treasuries, read from the holdings of bond ETFs.

The bond universe is a set of thousands of individual US dollar corporate bonds with their price, yield to maturity, modified duration and spread over Treasuries.

Individual bond prices are not published for free, but bond ETFs publish their holdings every day: each bond's coupon and maturity (in its name), its par amount and its market value, from which the price follows. FinancialModelingPrep provides these holdings, and the U.S. Department of the Treasury the par yield curve the spreads are taken over.

The formula for the bond statistics is as follows:

$$
\text{Price} = \frac{\text{Market Value}}{\text{Par Amount}} \cdot 100
$$

$$
\text{Price} + \text{Accrued Interest} = \sum_{i=1}^{n} \frac{C}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{i}}} + \frac{100}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{n}}}
$$

$$
\text{Modified Duration} = \frac{\text{Macaulay Duration}}{1 + \frac{y}{2}}
$$

$$
\text{G Spread} = y - \text{Treasury Par Yield}(T)
$$

Where the price is a clean price per 100 of par, the equation of the Price + Accrued Interest is solved for the yield to maturity y, C = 100 * Coupon / 2 is the half-yearly coupon and $$t_{i}$$ the times of the remaining payments in years. The G Spread (G-Spread) is taken over the Treasury par yield at the bond's maturity T on the bond's Price Date.

Coupons are semi-annual, the US convention for corporate bonds, and the yield is a nominal annual rate compounded twice a year (bond-equivalent), like the Treasury par yields it is compared with.

The G spread is the yield over the Treasury of the same maturity, so it is the extra the market asks for a bond's credit and liquidity risk. The modified duration says how far the price moves for a change in yield, so a long bond with a wide spread loses the most when spreads widen.

**Also known as:** corporate bond prices, bond yields, bond screener, credit spreads per bond, G-spread.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- library | Referenced against QuantLib's [BondFunctions.yield](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"} (modified)
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to read the holdings of, as
a list or a comma-separated string. The holdings must name each bond as
"ISSUER COUPON% MM/DD/YYYY" with its ISIN and par amount, as iShares funds
do. Defaults to None, which uses LQD, IGSB and USHY.
- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds whose issuer contains
this text (case-insensitive), e.g. "APPLE" or "JPMORGAN", or any of several.
Defaults to None, every issuer.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the bonds maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the bonds maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds with these ISINs or
CUSIPs, as a list or a comma-separated string. Defaults to None, every bond.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond, indexed by ISIN, with the Issuer, CUSIP, Coupon
(decimal), Maturity, whether it is a Rule 144A bond, the Price per 100 of par, the
Yield to Maturity and G-Spread (decimals), the Modified Duration (years), the
Price Date and the Funds that hold it, sorted by issuer and maturity.

**Notes:**

- The prices are the funds' own end-of-day valuations (iShares uses evaluated bid
prices), not trades. iShares publish the holdings valued at the previous business
day's close, which is the Price Date; FinancialModelingPrep serves only the latest
holdings, so there is no history. For the Treasuries the funds hold, the yields are
within about a basis point of the FedInvest prices of the same day (see
the Treasury securities).
- Each bond is valued as of its Price Date: the accrued interest, the years to
maturity and the Treasury par yield of the G-Spread are those of that day, not of a
later settlement date.
- Only holdings that publish an ISIN are read. A US ISIN shows that a bond is a US
security, which an ISIN built from the CUSIP does not: the euro and sterling notes
of US companies carry US CUSIPs as well. FinancialModelingPrep gives no ISINs for
the funds of Vanguard, Schwab and Invesco, whose valuation dates also differ from
the date of the feed (the Vanguard holdings are those of the last month end), so
their bonds are left out, with a warning.
- The yield is to maturity. A callable bond that trades above its call price
yields less to its call date (the yield to worst); call schedules are not in the
holdings.
- The fund prints the coupon to two decimals (2.125% shows as 2.13%), which moves the
yield by well under a basis point a year of maturity.
- Left out, with a count in the log: lines that are not fixed-coupon bonds (cash,
futures, swaps), floating rate notes, bank notes marked fixed-to-floating
("FXD-FRN", which switch to a floating coupon before maturity), inflation-linked
bonds, mortgage pools, perpetual bonds, holdings without an ISIN, bonds without a
US ISIN (the funds of other currencies) and prices outside 1 to 300. A
fixed-to-floating note the fund does not mark as such is kept, and its yield
assumes the fixed coupon to maturity.
- Requires a FinancialModelingPrep API key for the holdings; the Treasury curve needs
none.
- By default the holdings are those of the iShares iBoxx $ Investment Grade Corporate Bond ETF (LQD), the
iShares 0-5 Year Investment Grade Corporate Bond ETF (IGSB) and the iShares Broad USD High Yield Corporate
Bond ETF (USHY): together about 8,000 investment grade and high yield corporate bonds.
- A bond held by several funds is listed once, with the funds that hold it, at the median of their prices on
the latest Price Date among them.
- The yield is solved as in the yield to maturity and the Macaulay Duration is calculated as in the duration.
- The Treasury par yield at a maturity is interpolated linearly between the maturities of the US Treasury par
yield curve on the price date (held at the 1-month and 30-year yield beyond them).
- The coupon periods of the bond universe fall on the bond's actual coupon dates, counted back from maturity (on
the last day of the month for a bond maturing on a month's last day), and the time in the current period is
counted on the 30/360 Bond Basis, the day count of US corporate bonds: 30 days to a month and 180 days to a
coupon period.
- The bond universe holds only the bonds that the three default ETFs own, so a missing issuer is absent from those
holdings rather than from the market.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(api_key="FINANCIAL_MODELING_PREP_KEY")

bonds = fixedincome.get_bond_universe(issuer="APPLE INC")

bonds[["Coupon", "Maturity", "Price", "Yield to Maturity", "Modified Duration", "G-Spread"]].head()
```

Which returns:

| ISIN         |   Coupon | Maturity   |   Price |   Yield to Maturity |   Modified Duration |   G-Spread |
|:-------------|---------:|:-----------|--------:|--------------------:|--------------------:|-----------:|
| US037833EC07 |   0.012  | 2028-02-08 |   95.85 |              0.0475 |              1.1795 |     0.0021 |
| US037833ET32 |   0.04   | 2028-05-10 |   98.9  |              0.0478 |              1.4091 |     0.0022 |
| US037833EY27 |   0.04   | 2028-05-12 |   98.87 |              0.048  |              1.4144 |     0.0023 |
| US037833EH93 |   0.014  | 2028-08-05 |   94.55 |              0.0476 |              1.6476 |     0.0016 |
| US037833FD70 |   0.0465 | 2028-11-09 |   99.74 |              0.0479 |              1.8577 |     0.0016 |

---

## get_issuer_spreads
Compare the credit spreads of bond issuers at the same maturities: the G-Spread (yield to maturity minus the Treasury par yield) of each issuer at, for example, 2, 5 and 10 years, interpolated between the issuer's own bonds.

Issuer spreads compare the credit of bond issuers at the same maturities: the G-Spread (yield to maturity minus the Treasury par yield) of each issuer at, for example, 2, 5 and 10 years, interpolated between the issuer's own bonds. Picking one bond per issuer by hand compares bonds of different maturities, and spreads differ by maturity; at the same maturity the difference is the credit. It answers which issuers the market sees as riskier, and how the market prices an issuer's credit over time.

The formula for the issuer spread is as follows:

$$
\text{Spread}(T) = s(a) + \frac{(s(b) - s(a)) \cdot (T - a)}{b - a}
$$

Where, for each issuer, a and b are the years to maturity of the issuer's bonds closest below and above T and s their G-Spreads; bonds of the same maturity count with their average spread. The spreads are differences of bond-equivalent yields, compounded twice a year, as decimals.

A higher spread means the market asks more for lending to that issuer, and a spread curve that rises with maturity the usual shape for strong issuers, whose risk grows with the horizon; an inverted one marks an issuer in distress, where the near-term default risk dominates. Compare issuers of the same rating and sector at the same maturity, and an issuer's spread with its rating to see whether the market agrees with the agencies.

**Also known as:** issuer spread curve, credit curve, spread at a maturity, interpolated G-spread, credit spread comparison.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- paper | Elton, E.J., Gruber, M.J., Agrawal, D. and Mann, C. (2001). "Explaining the Rate Spread on Corporate Bonds." The Journal of Finance, 56(1), 247-277. [https://doi.org/10.1111/0022-1082.00324](https://doi.org/10.1111/0022-1082.00324){:target="_blank"}
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)

**Args:**

- <u>issuer (list[str] &#124; str &#124; None, optional):</u> The issuers, each kept by the text its
name contains (case-insensitive), e.g. "APPLE,BOEING". Defaults to None, every
issuer in the funds.
- <u>maturity_years (list[float] &#124; str &#124; float &#124; None, optional):</u> The maturities in years,
as a list or comma-separated, e.g. "2,5,10". Defaults to None, which uses 2, 3,
5, 7, 10, 20 and 30 years.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to read the bonds from (see
the bond universe). Defaults to None, LQD, IGSB and USHY.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per issuer (the name the funds give it) the G-Spread at each
maturity (decimals, columns such as "5Y"), the number of Bonds and the Shortest
and Longest years to maturity among them.

**Notes:**

- An issuer's bonds of one name can differ in seniority, and the funds list a
finance subsidiary (such as Ford Motor Credit) under its own name, apart from its
parent.
- The spreads come from the bond universe: to maturity, at the funds' evaluated
prices of the previous business day. A callable bond priced above its call price
has a lower yield to worst.
- Requires a FinancialModelingPrep API key for the holdings.
- The bonds and their G-Spreads come from the bond universe. Bonds of the same maturity count with their
average spread.
- A spread is not only credit risk: Elton, Gruber, Agrawal and Mann (2001) find that expected default losses
explain a small part of corporate spreads, with state taxes on corporate interest and a risk premium making up
most of the rest, and illiquid bonds trade at wider spreads than liquid ones of the same issuer. The G-Spread
compares with a par yield of the same maturity, not with a bond of the same cash flows, so a high coupon bond
and a low coupon bond of one issuer can differ in spread; the Z-spread of the bonds module avoids that. An
issuer with bonds at only a few maturities gets its curve from straight lines between them. Callable bonds and
bonds with other features carry spreads for their options, not only for the credit.
- The bonds behind the issuer spreads come from the holdings of bond ETFs, with their prices, yields and G-Spreads
as the bond universe gives them, and the years to maturity are counted on the 30/360 day count.
- The default maturities of the issuer spreads are 2, 3, 5, 7, 10, 20 and 30 years, and a maturity outside the
range of the issuer's bonds has no spread, as a spread curve is not extrapolated. The table also shows the
number of bonds and the shortest and longest maturity they cover.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(api_key="FINANCIAL_MODELING_PREP_KEY")

fixedincome.get_issuer_spreads(issuer="APPLE INC,BOEING,INTEL", maturity_years="2,5,10")
```

Which returns:

| Issuer            |     2Y |     5Y |    10Y |   Bonds |   Shortest |   Longest |
|:------------------|-------:|-------:|-------:|--------:|-----------:|----------:|
| APPLE INC         | 0.0016 | 0.0031 | 0.0057 |      43 |     1.2167 |   35.7167 |
| BOEING CO         | 0.0065 | 0.0091 | 0.0105 |      20 |     1.1972 |   37.4472 |
| INTEL CORPORATION | 0.0074 | 0.0118 | 0.0157 |      35 |     1.2222 |   36.2222 |

---

## get_treasury_securities
Retrieve every marketable US Treasury (bills, notes, bonds, TIPS and floating rate notes) with its price, yield to maturity and modified duration on a day, without an API key: what each Treasury trades at and yields.

The marketable US Treasuries are the bills, notes, bonds, TIPS and floating rate notes the US government has issued, roughly 460 securities.

The Bureau of the Fiscal Service publishes their prices every day in FedInvest: the prices the Treasury values its own accounts at. Where the Treasury par yield curve gives one yield per constant maturity, the securities themselves show where individual issues trade off the curve (old and new issues of the same maturity, the cheapest notes to deliver into futures) and give the yield of any maturity date.

The formula for the yields and durations is as follows:

$$
\text{Price} + \text{Accrued Interest} = \sum_{i=1}^{n} \frac{C}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{i}}} + \frac{100}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{n}}}
$$

$$
\text{Discount Yield} = \frac{\frac{100 - \text{Price}}{100} \cdot 360}{\text{Days}}
$$

$$
\text{Modified Duration} = \frac{\text{Macaulay Duration}}{1 + \frac{y}{2}}
$$

$$
\text{FRN Yield} = \text{Index Rate} + \text{Discount Margin}
$$

Where, for notes and bonds, the equation of the Price + Accrued Interest is solved for the yield to maturity y, with C = 100 * Coupon / 2 the half-yearly coupon and $$t_{i}$$ the times of the remaining payments in years. For bills the discount yield is restated as the bond-equivalent yield. For floating rate notes the yield to maturity is the FRN Yield and the modified duration the index duration.

Yields are nominal annual rates compounded twice a year (bond-equivalent), as the Treasury quotes them. For TIPS the price is per 100 of inflation-adjusted principal, so the yield is the real yield.

The yield of each security is the one its own price implies, so an older and a newer issue of the same maturity can show different yields. The gap comes from the coupon and liquidity of each issue rather than from a mispricing.

**Also known as:** Treasury bond prices, Treasury yields per security, CUSIP yields, off-the-run Treasuries, FedInvest prices.

**References:**

- paper | Fabozzi, F.J. (2016). "Bond Markets, Analysis, and Strategies." Pearson, 9th edition.
- library | Referenced against QuantLib's [BondFunctions.yield](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"}
- library | Referenced against QuantLib's [BondFunctions.duration](https://www.quantlib.org/reference/struct_quant_lib_1_1_bond_functions.html){:target="_blank"} (modified)
- library | Referenced against QuantLib's [ZeroCouponBond](https://www.quantlib.org/reference/class_quant_lib_1_1_zero_coupon_bond.html){:target="_blank"} (bills)
- source | U.S. Department of the Treasury, [Bureau of the Fiscal Service, FedInvest security prices](https://www.treasurydirect.gov/GA-FI/FedInvest/selectSecurityPriceDate){:target="_blank"} (selectSecurityPriceDate)
- source | TreasuryDirect, [Auctioned securities search, floating rate notes and 13-week bills](https://www.treasurydirect.gov/TA_WS/securities/search){:target="_blank"} (securities/search)

**Args:**

- <u>date (str &#124; None, optional):</u> The day (YYYY-MM-DD); a weekend or holiday uses the
business day before it. Defaults to None, the latest day with prices.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of security, or several (a list or
a comma-separated string). Options are: "Bill", "Note", "Bond", "TIPS", "FRN", None
(every kind). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the securities with these CUSIPs
(or their US ISINs), as a list or a comma-separated string. Defaults to None,
every security.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the securities maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the securities maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per security, indexed by CUSIP, with the Security Type,
Coupon (decimal), Maturity, Price per 100 of par, Yield to Maturity (decimal),
Modified Duration (years) and Price Date, sorted by maturity.

**Notes:**

- The price is the end-of-day price. It is published the next business day, so the
latest day uses the bid (FedInvest's Sell price) until then.
- One request per day; a day with end-of-day prices is cached for good.
- The yield is solved as in the yield to maturity, the bill yield as in the bond equivalent yield and the
Macaulay Duration is calculated as in the duration.
- The floating rate notes are priced as in the Treasury floating rate notes; for TIPS, see
the Treasury inflation protected securities for the index ratio and breakeven.
- Floating rate notes accrue at the 13-week bill rate plus a spread, which resets every week: their yield is the
index rate plus the discount margin, simple interest on actual/360 compounded at each quarterly payment, the
rate at which the Treasury's pricing formula gives the price, and their duration that to the index rate, which
their coupons follow, so it is close to zero. The Coupon of a floating rate note is the rate it accrues at, as
FedInvest lists it.
- The coupons of the marketable Treasuries are semi-annual and fall on the actual coupon dates, counted back from
maturity (on the last day of the month for a note maturing on a month's last day, such as 30 April); the time in
the current period is counted in actual days (actual/actual, the Treasury convention).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

treasuries = fixedincome.get_treasury_securities(date="2026-11-05", security_type="Note,Bond")

treasuries.loc[treasuries["Maturity"].between("2035-01-01", "2036-12-31")]
```

Which returns:

| CUSIP     | Security Type   |   Coupon | Maturity   |   Price |   Yield to Maturity |   Modified Duration | Price Date   |
|:----------|:----------------|---------:|:-----------|--------:|--------------------:|--------------------:|:-------------|
| 91282CMM0 | Note            |   0.0462 | 2035-02-15 | 99.0312 |              0.0477 |              6.7323 | 2026-11-05   |
| 91282CNC1 | Note            |   0.0425 | 2035-05-15 | 96.3125 |              0.0478 |              6.8997 | 2026-11-05   |
| 91282CNT4 | Note            |   0.0425 | 2035-08-15 | 96.125  |              0.048  |              7.1425 | 2026-11-05   |
| 91282CPJ4 | Note            |   0.04   | 2035-11-15 | 94.1562 |              0.0481 |              7.2897 | 2026-11-05   |
| 912810FT0 | Bond            |   0.045  | 2036-02-15 | 98.875  |              0.0465 |              7.4268 | 2026-11-05   |
| 91282CPZ8 | Note            |   0.0412 | 2036-02-15 | 94.9062 |              0.0481 |              7.5011 | 2026-11-05   |
| 91282CQQ7 | Note            |   0.0438 | 2036-05-15 | 96.625  |              0.0482 |              7.5126 | 2026-11-05   |
| 91282CRF0 | Note            |   0.0462 | 2036-08-15 | 98.4375 |              0.0483 |              7.6914 | 2026-11-05   |

---

## get_fitted_bond_curve
Fit the US Treasury zero-coupon curve to the prices of every Treasury note and bond on a day, from the Treasury's FedInvest prices: the term structure the bonds themselves imply, with each bond's residual showing whether it is rich (priced above the curve) or cheap (below it).

The fitted bond curve is the term structure that the roughly 330 Treasury notes and bonds themselves imply, at every maturity, where a constant maturity curve is quoted at a dozen maturities. Fitting the curve to the bonds also measures each bond against it: a bond priced above the curve is rich, one priced below it cheap. The curve is a discount function $$d_{t}$$, the value today of 1 paid t years from now, and the methods differ in the shape they give it, from a parametric curve with a handful of parameters to a spline that follows the prices more closely.

Every method fits its discount function to the bond prices. Each bond's price on the curve is its coupons and principal discounted with it:

$$
\text{Model Price}_{i} = \sum \left(\text{CF}_{i,k} \cdot d(t_{i,k})\right)
$$

The parameters of the discount function minimise the weighted squared differences between these prices and the market prices, with weights inversely proportional to duration, as Gürkaynak, Sack and Wright (2007) fit the Federal Reserve's Treasury curve:

$$
\text{Objective} = \sum_{i=1}^{N} w_{i} \cdot (\text{Model Price}_{i} - P_{i})^{2}
$$

$$
w_{i} = \frac{1}{D_{i}}
$$

Where $$P_{i}$$ is the market price plus the accrued interest of bond i, $$\text{CF}_{i,k}$$ its coupons and principal at times $$t_{i,k}$$ in years, $$D_{i}$$ its modified duration and N the number of bonds. A price error is about the duration times the price times the yield error, so the weights reduce the weight of the long bonds' larger price errors, while still giving a basis point of a long bond more weight than one of a short bond (equal weight in yield would need weights of $$\frac{1}{D_{i}^{2}}$$). The zero rates of the fitted curve are given annually compounded, while the parametric models are fitted on continuously compounded rates, so their parameters compare with the Federal Reserve's; the instantaneous forward rate is continuously compounded, and the yields of the bonds are bond-equivalent, compounded twice a year, as the Treasury quotes them. A residual is the gap between a bond's market price or yield and that on the curve: a positive price residual (a negative yield residual) marks a rich bond, a negative price residual a cheap one. Residuals reflect more than mispricing, such as the liquidity of the most recently issued bonds and the demand for particular bonds in the repo market.

The Svensson Model is the Nelson-Siegel-Svensson zero rate of Svensson (1994): a level, a slope and two humps, with six parameters. It is the model of the Federal Reserve's Treasury curve (Gürkaynak, Sack and Wright, 2007), fitted here to the bonds' prices rather than to a set of yields.

The formula for the Svensson Model builds the continuously compounded zero rate at a maturity of t years from the loadings of its factors. The slope loading $$L_{1}$$ is 1 at the shortest maturity and decays to 0 at a speed set by the first decay $$\tau_{1}$$, and the two curvature loadings are 0 at both ends and peak in between, the first with the decay $$\tau_{1}$$ and the second with its own decay $$\tau_{2}$$:

$$
L_{1} = \frac{1 - \exp\left(-\frac{t}{\tau_{1}}\right)}{\frac{t}{\tau_{1}}}
$$

$$
C_{1} = L_{1} - \exp\left(-\frac{t}{\tau_{1}}\right)
$$

$$
C_{2} = \frac{1 - \exp\left(-\frac{t}{\tau_{2}}\right)}{\frac{t}{\tau_{2}}} - \exp\left(-\frac{t}{\tau_{2}}\right)
$$

The zero rate $$y_{t}$$ is the level plus each factor times its loading, and the discount function discounts at it continuously:

$$
y_{t} = \beta_{0} + \beta_{1} \cdot L_{1} + \beta_{2} \cdot C_{1} + \beta_{3} \cdot C_{2}
$$

$$
d_{t} = \exp\left(-y_{t} \cdot t\right)
$$

Where $$\beta_{0}$$ is the level, the zero rate at an infinite maturity, $$\beta_{1}$$ the slope, so that the shortest rate is $$\beta_{0} + \beta_{1}$$, and $$\beta_{2}$$ and $$\beta_{3}$$ the two curvatures. The second hump lets it fit the long end, where the Nelson-Siegel Model often misses, but its six parameters are weakly identified: the level and the second curvature can offset each other, so the curve is more reliable than its parameters. As a smooth curve it leaves the bond-specific deviations in the residuals, which suits rich and cheap analysis.

The Nelson-Siegel Model is the three-factor zero rate of Nelson and Siegel (1987): a level, a slope and one hump, with four parameters, a parsimonious form that fits the usual shapes of the yield curve.

The formula for the Nelson-Siegel Model builds the continuously compounded zero rate at a maturity of t years from the loadings of its factors. The slope loading $$L_{1}$$ is 1 at the shortest maturity and decays to 0 at a speed set by the decay $$\tau_{1}$$, and the curvature loading $$C_{1}$$ is 0 at both ends and peaks in between:

$$
L_{1} = \frac{1 - \exp\left(-\frac{t}{\tau_{1}}\right)}{\frac{t}{\tau_{1}}}
$$

$$
C_{1} = L_{1} - \exp\left(-\frac{t}{\tau_{1}}\right)
$$

The zero rate $$y_{t}$$ is the level plus each factor times its loading, and the discount function discounts at it continuously:

$$
y_{t} = \beta_{0} + \beta_{1} \cdot L_{1} + \beta_{2} \cdot C_{1}
$$

$$
d_{t} = \exp\left(-y_{t} \cdot t\right)
$$

Where $$\beta_{0}$$ is the level, the zero rate at an infinite maturity, $$\beta_{1}$$ the slope, so that the shortest rate is $$\beta_{0} + \beta_{1}$$, and $$\beta_{2}$$ the curvature, a hump that peaks at about 1.8 times $$\tau_{1}$$ years. It is the stiffest of the curves, with the fewest parameters, but a single hump can miss the shape of the long end, which then shows up as a pattern in the residuals of the long bonds.

The Vasicek-Fong Exponential Spline writes the discount function as a sum of exponentials. Vasicek and Fong (1982) observed that a discount function decays roughly exponentially with maturity, so polynomial splines in time fit it poorly and give forward rates that swing at the long end; they fitted splines in an exponential transform of maturity instead, which keeps the forward rates stable.

The formula for the Vasicek-Fong Exponential Spline is as follows:

$$
d_{t} = \sum_{k=1}^{9} a_{k} \cdot \exp\left(-k \cdot \kappa \cdot t\right)
$$

$$
\sum_{k=1}^{9} a_{k} = 1
$$

Where t is the maturity in years, $$\kappa$$ the decay rate, fitted with the coefficients, and $$a_{k}$$ the coefficients of the nine exponentials, which add up to 1 so that $$d(0) = 1$$. The slowest exponential governs the long end, so the forward rates tend to $$\kappa$$ at long maturities rather than swing. With nine free parameters it follows the prices more closely than the parametric models and leaves smaller residuals, but some of the bond-specific deviations then end up in the curve.

The residuals of the exponential spline measure how far each bond sits from the fitted curve. Because its nine coefficients can absorb some bond-specific deviation, a small residual does not show that the bond is fairly priced.

The McCulloch Cubic Spline fits the discount function with a cubic spline, a smooth curve made of cubic pieces joined at knots. McCulloch (1971, 1975) introduced the spline estimate of the term structure: the discount function is linear in the spline's coefficients, so it is fitted to the bond prices by least squares, and the number of knots grows with the number of bonds.

The formula for the McCulloch Cubic Spline is as follows:

$$
d_{t} = \sum_{j=1}^{J} c_{j} \cdot B_{j,t}
$$

Where t is the maturity in years, $$B_{j,t}$$ the cubic B-spline basis functions on the knots, $$c_{j}$$ their coefficients and J the number of basis functions, about the square root of the number of bonds, with $$d(0) = 1$$. The knots lie at quantiles of the maturities, so that as many bonds mature between every two knots, as McCulloch places them. It is the most flexible of the curves and fits the prices closest, but its forward rates can swing between knots and beyond the longest bond, so its residuals understate how rich or cheap a bond is and its long end is less reliable.

A residual on a long bond is only as reliable as the least reliable part of the curve, so confirm it against the Svensson fit before reading the bond as rich or cheap.

**Also known as:**

- Svensson Model: Svensson curve on bond prices, fitted Treasury yield curve
- Nelson-Siegel Model: Nelson-Siegel curve on bond prices
- Vasicek-Fong Exponential Spline: exponential spline, exponential splines fitting
- McCulloch Cubic Spline: cubic spline, cubic B-spline, spline curve, regression spline

**References:**

- paper | McCulloch Cubic Spline: McCulloch, J.H. (1971). "Measuring the Term Structure of Interest Rates." The Journal of Business, 44(1), 19-31.
- paper | McCulloch Cubic Spline: McCulloch, J.H. (1975). "The Tax-Adjusted Yield Curve." The Journal of Finance, 30(3), 811-830.
- paper | Vasicek-Fong Exponential Spline: Vasicek, O.A. and Fong, H.G. (1982). "Term Structure Modeling Using Exponential Splines." The Journal of Finance, 37(2), 339-348.
- paper | Nelson-Siegel Model, Svensson Model: Nelson, C.R. and Siegel, A.F. (1987). "Parsimonious Modeling of Yield Curves." The Journal of Business, 60(4), 473-489.
- paper | Svensson Model: Svensson, L.E.O. (1994). "Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994." NBER Working Paper 4871.
- paper | Svensson Model, Nelson-Siegel Model, Vasicek-Fong Exponential Spline, McCulloch Cubic Spline: Gürkaynak, R.S., Sack, B. and Wright, J.H. (2007). "The U.S. Treasury Yield Curve: 1961 to the Present." Journal of Monetary Economics, 54(8), 2291-2304.
- library | Shares similar logic as QuantLib's [FittedBondDiscountCurve](https://www.quantlib.org/reference/class_quant_lib_1_1_fitted_bond_discount_curve.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [SvenssonFitting](https://www.quantlib.org/reference/class_quant_lib_1_1_svensson_fitting.html){:target="_blank"} (Svensson Model)
- library | Shares similar logic as QuantLib's [NelsonSiegelFitting](https://www.quantlib.org/reference/class_quant_lib_1_1_nelson_siegel_fitting.html){:target="_blank"} (Nelson-Siegel Model)
- library | Shares similar logic as QuantLib's [ExponentialSplinesFitting](https://www.quantlib.org/reference/class_quant_lib_1_1_exponential_splines_fitting.html){:target="_blank"} (Vasicek-Fong Exponential Spline)
- library | Shares similar logic as QuantLib's [CubicBSplinesFitting](https://www.quantlib.org/reference/class_quant_lib_1_1_cubic_b_splines_fitting.html){:target="_blank"} (McCulloch Cubic Spline)

**Args:**

- <u>method (str, optional):</u> The discount function. Options are: "svensson" (Svensson Model, the
Nelson-Siegel-Svensson zero rate), "nelson_siegel" (Nelson-Siegel Model, the Nelson-Siegel
zero rate), "exponential_spline" (Vasicek-Fong Exponential Spline, a sum of exponentials),
"cubic_spline" (McCulloch Cubic Spline, a cubic B-spline). Defaults to "svensson".
- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities to return the
curve at, in years or as labels such as '6M' (a list or a comma-separated
string). Defaults to None, 6 months and 1, 2, 3, 5, 7, 10, 20 and 30 years.
- <u>date (str &#124; None, optional):</u> The day of the prices (YYYY-MM-DD); a weekend or
holiday uses the business day before it. Defaults to None, the latest day
with prices.
- <u>residuals (bool, optional):</u> Whether to return every bond with its price and yield
on the curve and its residuals instead of the curve. Defaults to False.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Zero Rate (annually compounded), the Discount Factor and the
Instantaneous Forward Rate (continuously compounded) by maturity in years; or,
with the residuals, per bond (by CUSIP) its Security Type, Coupon, Maturity,
Price, Fitted Price (clean, on the curve), Price Residual (Price minus Fitted
Price, positive for a bond that is rich), Yield to Maturity, Fitted Yield and Yield
Residual (Yield to Maturity minus Fitted Yield, positive for a bond that is cheap).

**Notes:**

- Where the zero coupon curve bootstraps the dozen constant maturity par yields of the Treasury's own
curve, this takes the notes and bonds themselves. As Gürkaynak, Sack and Wright do, bills, TIPS, floating rate
notes and notes and bonds within three months of maturity are left out. Each day uses its own prices only.
- The times $$t_{i,k}$$ are actual days / 365 from the price date, on each bond's actual coupon dates.
- The Nelson-Siegel and Svensson fits are a bounded nonlinear least squares from fixed starts (the model
fitted to the bonds' yields at their durations, and its betas with first decays of 0.5, 1, 2 and 5 years),
with the bounds of the Nelson-Siegel-Svensson curve; a fit whose parameters are not identified (a flat ridge of
equally good fits) raises an error rather than return an arbitrary point on it.
- The exponential spline searches $$\kappa$$ on a grid and refines it, with the coefficients fitted by weighted
least squares for every $$\kappa$$; the cubic spline is linear in its coefficients and fitted exactly, with at
least 5 basis functions.
- For prices of your own, use `fitted_curve_model.fit_bond_curve`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_fitted_bond_curve(date="2026-11-05")
```

Which returns:

|   Maturity |   Zero Rate |   Discount Factor |   Instantaneous Forward Rate |
|-----------:|------------:|------------------:|-----------------------------:|
|        0.5 |      0.0428 |            0.9792 |                       0.0435 |
|        1   |      0.0441 |            0.9577 |                       0.0451 |
|        2   |      0.0455 |            0.9149 |                       0.046  |
|        3   |      0.046  |            0.8738 |                       0.046  |
|        5   |      0.0466 |            0.7964 |                       0.0472 |
|        7   |      0.0475 |            0.7225 |                       0.0504 |
|       10   |      0.0496 |            0.6162 |                       0.0555 |
|       20   |      0.0549 |            0.3432 |                       0.0578 |
|       30   |      0.0546 |            0.2032 |                       0.0461 |

---

## get_treasury_floating_rate_notes
Calculate the discount margin, yield and durations of every US Treasury floating rate note (FRN) from its FedInvest price: what each note pays over its index and how its price responds to the index and the margin, with the Treasury's own pricing formula (31 CFR 356, Appendix B, IV).

A Treasury floating rate note (FRN) pays, each quarter, the interest accrued day by day at the index rate (the high rate of the latest 13-week bill auction, as a money market yield) plus a fixed spread set at its first auction. Its price is close to par, and how far it is from par is read as the discount margin: the margin over the index rate at which the projected interest and principal are worth the price plus accrued interest. A note trading below par has a discount margin above its spread.

The prices are the Treasury's FedInvest prices, and the pricing follows the Treasury's own formula (31 CFR 356, Appendix B, IV).

The formula for the discount margin and durations is as follows:

$$
\text{Index Rate} = \frac{d}{1 - \frac{d \cdot t}{360}}
$$

$$
\text{Accrued Interest} = \sum \left(\frac{100 \cdot \max\left(r_{j} + s, 0\right)}{360}\right)
$$

$$
\text{Price} + \text{Accrued Interest} = \sum_{i=1}^{n} \frac{A_{i}}{\prod_{k=1}^{i} \left(1 + \frac{(r + m) \cdot (T_{k} - T_{k-1})}{360}\right)}
$$

$$
A_{i} = \frac{100 \cdot \max\left(r + s, 0\right)}{360} \cdot (T_{i} - T_{i-1})
$$

$$
\text{Yield} = r + m
$$

$$
\text{Index Duration} = \frac{P(r - 0.0001) - P(r + 0.0001)}{2 \cdot P \cdot 0.0001}
$$

$$
\text{Spread Duration} = \frac{P(m - 0.0001) - P(m + 0.0001)}{2 \cdot P \cdot 0.0001}
$$

Where d is the high rate of the 13-week bill auction of t days, s the spread, r the index rate that applies to the price date (held for every later day), $$T_{i}$$ the quarterly interest payment dates and P the price plus accrued interest. The accrued interest sums over the days since the last interest payment, each at the index rate $$r_{j}$$ of its day, and is added to the first payment $$A_{1}$$, with 100 added to the last. The discount margin m is the margin that solves the price line, and the yield is simple interest on actual/360, compounded at each payment.

The coupons follow the index, so the index duration is close to zero, while the spread duration, the price change for a change in the discount margin, is about the time to maturity.

**Also known as:** FRN discount margin, floating rate note yield, Treasury FRN spread, spread duration, credit duration, quoted margin.

**References:**

- paper | [Electronic Code of Federal Regulations, 31 CFR 356, Appendix B](https://www.ecfr.gov/current/title-31/part-356/appendix-Appendix%20B%20to%20Part%20356){:target="_blank"}
- library | Referenced against FinancePy's [BondFRN.dirty_price_from_dm](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/bonds/bond_frn.py#L107){:target="_blank"}
- library | Referenced against FinancePy's [BondFRN.modified_credit_duration](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/bonds/bond_frn.py#L283){:target="_blank"}
- library | Shares similar logic as FinancePy's [BondFRN.discount_margin](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/bonds/bond_frn.py#L375){:target="_blank"}

**Args:**

- <u>date (str &#124; None, optional):</u> The day of the FedInvest prices (YYYY-MM-DD); a weekend
or holiday uses the business day before it. Defaults to None, the latest day
with prices.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the notes with these CUSIPs (or
their US ISINs). Defaults to None, every floating rate note.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the securities maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the securities maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per note, indexed by CUSIP, with the Maturity, the clean Price
and Accrued Interest per 100 of par, the Spread, Index Rate, Discount Margin and
Yield (decimals), the Index Duration and Spread Duration (years) and the Price Date.

**Notes:**

- The price date is taken as the settlement date; the market settles a day later.
- The spreads and the 13-week bill rates come from TreasuryDirect's auction data. The
business days of the lockout are weekdays, without the holidays.
- The Treasury pays a minimum daily interest of zero; the formula keeps that floor.
- The index rate is that of `frn_model.get_index_rate`.
- Each day accrues at the index rate of the most recent 13-week bill auction held before it, except that an
auction held in the two business days before an issue or interest payment date applies from the day after
that date (the lockout, which 31 CFR 356 applies only to those dates, so not to a price date between them).
- The pricing reproduces the Treasury's: the reopening of 91282CRD5 on 25 September 2026 at a discount margin
of 0.040% prices at 100.015499 with accrued interest of 0.603670, as announced.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

frns = fixedincome.get_treasury_floating_rate_notes(date="2026-11-19")

frns[["Maturity", "Price", "Spread", "Index Rate", "Discount Margin", "Yield", "Spread Duration"]]
```

Which returns:

| CUSIP     | Maturity   |   Price |   Spread |   Index Rate |   Discount Margin |   Yield |   Spread Duration |
|:----------|:-----------|--------:|---------:|-------------:|------------------:|--------:|------------------:|
| 91282CMJ7 | 2027-01-31 | 100.028 |   0.001  |        0.042 |           -0.0005 |  0.0415 |            0.2011 |
| 91282CMX6 | 2027-04-30 | 100.1   |   0.0016 |        0.042 |           -0.0007 |  0.0413 |            0.4431 |
| 91282CNQ0 | 2027-07-31 | 100.133 |   0.0016 |        0.042 |           -0.0004 |  0.0416 |            0.6905 |
| 91282CPG0 | 2027-10-31 | 100.218 |   0.0019 |        0.042 |           -0.0004 |  0.0415 |            0.9352 |
| 91282CPX3 | 2028-01-31 | 100.132 |   0.001  |        0.042 |           -0.0001 |  0.0418 |            1.1776 |
| 91282CQM6 | 2028-04-30 | 100.154 |   0.001  |        0.042 |           -0.0001 |  0.0419 |            1.4119 |
| 91282CRD5 | 2028-07-31 | 100.076 |   0.0005 |        0.042 |            0      |  0.042  |            1.6494 |
| 91282CRS2 | 2028-10-31 | 100.023 |   0.0004 |        0.042 |            0.0003 |  0.0422 |            1.8841 |

---

## get_treasury_inflation_protected_securities
Calculate the index ratio, inflation-adjusted price and breakeven inflation rate of every US Treasury Inflation-Protected Security (TIPS) from its FedInvest price: how much inflation has lifted each security's principal and what inflation its price implies.

Treasury Inflation-Protected Securities (TIPS) pay a fixed real coupon on a principal that grows with the Consumer Price Index (CPI-U, not seasonally adjusted). They are quoted per 100 of inflation-adjusted principal, a real price whose yield is a real yield; what a buyer pays per 100 of par is that price times the index ratio, the inflation accrued since the security's dated date. The nominal Treasury yield of the same maturity less the real yield is the inflation rate at which the two earn the same: the breakeven inflation rate of the security.

The prices are the Treasury's FedInvest prices.

The formula for the index ratio, adjusted price and breakeven is as follows:

$$
\text{Ref CPI}(\text{Date}) = \text{CPI}_{M-3} + \frac{t - 1}{D} \cdot (\text{CPI}_{M-2} - \text{CPI}_{M-3})
$$

$$
\text{Index Ratio} = \frac{\text{Ref CPI}(\text{Date})}{\text{Ref CPI}(\text{Dated Date})}
$$

$$
\text{Adjusted Price} = \text{Price} \cdot \text{Index Ratio}
$$

$$
\text{Adjusted Accrued Interest} = \text{Accrued Interest} \cdot \text{Index Ratio}
$$

$$
\text{Price} + \text{Accrued Interest} = \sum_{i=1}^{n} \frac{C}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{i}}} + \frac{100}{\left(1 + \frac{y}{2}\right)^{2 \cdot t_{n}}}
$$

$$
\text{Breakeven Inflation Rate} = \text{Nominal Yield} - \text{Real Yield}
$$

Where the date is day t of month M with D days, the fifth line is solved for the Real Yield y with C the real half-yearly coupon and $$t_{i}$$ the times of the remaining payments in years, and the Nominal Yield is the Treasury par yield (bond-equivalent, compounded semi-annually) at the security's maturity on the price date, interpolated linearly between the curve's maturities. Yields are compounded semi-annually; the time in the current coupon period is counted in actual days (actual/actual).

The adjusted price is what a buyer pays per 100 of original par, so an index ratio above 1 means inflation has lifted the principal since the dated date. The breakeven inflation rate is the inflation at which the TIPS and the nominal Treasury of the same maturity earn the same, so a buyer who expects inflation above it does better holding the TIPS, and one who expects less does better with the nominal bond. It is a market price, not a forecast, since it also carries the difference in liquidity and any premium for inflation risk.

**Also known as:** TIPS, Treasury inflation-indexed securities, inflation-linked Treasuries.

**References:**

- paper | [TreasuryDirect, Treasury Inflation-Protected Securities (TIPS)](https://www.treasurydirect.gov/marketable-securities/tips/){:target="_blank"}
- library | Referenced against QuantLib's [CPI.laggedFixing](https://github.com/lballabio/QuantLib/blob/v1.44/ql/indexes/inflationindex.hpp#L39){:target="_blank"}
- library | Shares similar logic as QuantLib's [CPIBond](https://www.quantlib.org/reference/class_quant_lib_1_1_c_p_i_bond.html){:target="_blank"}
- library | Shares similar logic as FinancePy's [InflationBond.inflation_principal](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/inflation/InflationBond.py#L92){:target="_blank"}

**Args:**

- <u>date (str &#124; None, optional):</u> The day of the FedInvest prices (YYYY-MM-DD); a weekend
or holiday uses the business day before it. Defaults to None, the latest day
with prices.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the TIPS with these CUSIPs (or their
US ISINs). Defaults to None, every TIPS.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the securities maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the securities maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per TIPS, indexed by CUSIP, with the Coupon (decimal), Maturity,
the real Price per 100 of inflation-adjusted principal, the Reference CPI, Index
Ratio, Adjusted Price and Adjusted Accrued Interest per 100 of par, the Real Yield,
Nominal Yield and Breakeven Inflation Rate (decimals), the real Modified Duration
(years) and the Price Date.

**Notes:**

- The price date is taken as the settlement date; the market settles a day later.
- At maturity the Treasury repays at least the par amount (the deflation floor); the
real yield leaves that option out, which matters only for a security whose index
ratio is close to or below 1.
- The CPI comes from the BLS's keyless API, which covers about the last three years;
a date before that needs a FRED API key.
- The breakeven rate compares with the par yield curve, not with a nominal note of the
same maturity, and leaves out the inflation risk premium and the liquidity of TIPS.
- The real yield is solved as in the yield to maturity.
- A month the BLS did not report the CPI for (October 2025) takes the index number the Treasury announced in
its place, from the last twelve-month change.
- QuantLib's CPI interpolation is linear with three months' lag. The Treasury's own figures are reproduced:
the reference CPI of 30 November 2026 is 336.87467, the index ratio of 91282CRE3 on that day 1.00870.
- The reference CPI and the index ratio are truncated to six decimal places and rounded to five (31 CFR 356,
Appendix B, I.B), and the reference CPI of the dated date is the one TreasuryDirect publishes with the security.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

tips = fixedincome.get_treasury_inflation_protected_securities(date="2026-11-19")

tips[["Maturity", "Index Ratio", "Real Yield", "Nominal Yield", "Breakeven Inflation Rate"]].tail()
```

Which returns:

| CUSIP     | Maturity   |   Index Ratio |   Real Yield |   Nominal Yield |   Breakeven Inflation Rate |
|:----------|:-----------|--------------:|-------------:|----------------:|---------------------------:|
| 912810TE8 | 2052-02-15 |        1.2076 |       0.0327 |          0.0541 |                     0.0214 |
| 912810TP3 | 2053-02-15 |        1.1309 |       0.0329 |          0.0541 |                     0.0212 |
| 912810TY4 | 2054-02-15 |        1.0953 |       0.0329 |          0.0541 |                     0.0212 |
| 912810UH9 | 2055-02-15 |        1.0653 |       0.0328 |          0.0541 |                     0.0213 |
| 912810US5 | 2056-02-15 |        1.0372 |       0.0326 |          0.054  |                     0.0214 |

---

## get_treasury_forward_prices
Calculate the forward price of every US Treasury bill, note and bond: the price for delivery at a later date at which buying the security today with money borrowed in the repo market and selling it forward breaks even.

The forward price of a Treasury is the price for delivery at a later date at which buying the security today with money borrowed in the repo market and selling it forward breaks even (Tuckman and Serrat, 2022, Fixed Income Securities, ch. 13). The difference with today's price is the carry: the coupon income less the cost of financing the position.

The formula for the forward price is as follows:

$$
\text{Forward Price} = (P + \text{AI}_{0}) \cdot \left(1 + \frac{r \cdot d}{360}\right) - \sum \left(c_{k} \cdot \left(1 + \frac{r \cdot (d - d_{k})}{360}\right)\right) - \text{AI}_{T}
$$

$$
\text{Carry} = P - \text{Forward Price}
$$

Where P is the clean price, $$\text{AI}_{0}$$ and $$\text{AI}_{T}$$ the accrued interest (actual/actual) on the price date and the forward date, r the repo rate (simple interest, actual/360), d the days to the forward date and $$c_{k}$$ the coupons paid $$d_{k}$$ days from the price date, which earn the repo rate until the forward date. The Forward Yield is the yield to maturity, compounded semi-annually, at the forward price on the forward date (for a bill its bond-equivalent yield).

A positive carry (coupon income above the repo cost) makes the forward price lower than the price. The implied repo rate of a quoted forward price inverts this formula.

**Also known as:** bond forward price, repo carry, forward drop, cost of carry, forward yield, bond forward.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- library | Referenced against QuantLib's [BondForward](https://www.quantlib.org/reference/class_quant_lib_1_1_bond_forward.html){:target="_blank"}
- library | Shares similar logic as rateslib's [FixedRateBond.fwd_from_repo](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.FixedRateBond.html#rateslib.instruments.FixedRateBond.fwd_from_repo){:target="_blank"}

**Args:**

- <u>forward_date (str &#124; None, optional):</u> The forward (delivery) date (YYYY-MM-DD).
Defaults to None, three months after the price date.
- <u>repo_rate (float &#124; None, optional):</u> The repo rate (decimal, simple interest on
actual/360) to the forward date. Defaults to None, which uses the tri-party
general collateral rate (TGCR) of the price date, the overnight rate of repo
against Treasuries, held for the whole term.
- <u>date (str &#124; None, optional):</u> The day of the FedInvest prices (YYYY-MM-DD); a weekend
or holiday uses the business day before it. Defaults to None, the latest day
with prices.
- <u>security_type (list[str] &#124; str &#124; None, optional):</u> The kind of security, or several. Options
are: "Bill", "Note", "Bond", None (all three). Defaults to None.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the securities with these CUSIPs
(or their US ISINs). Defaults to None, every security.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the securities maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the securities maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per security maturing after the forward date, indexed by
CUSIP, with the Security Type, Coupon (decimal), Maturity, the Price, Forward Price
and Carry per 100 of par, the Forward Yield and Repo Rate (decimals), the Forward
Date and the Price Date.

**Notes:**

- The overnight TGCR stands in for the term repo rate; a security in demand trades
special, at a lower repo rate, which raises its forward price.
- TIPS and floating rate notes are left out: their coupons are not fixed in dollars.
- The Forward Yield is solved as in the yield to maturity, and the implied repo rate of a quoted forward price
is that of `bond_futures_model.get_implied_repo_rate`.
- QuantLib's BondForward is equal without a coupon in between and within 0.0001 per 100 with one, as QuantLib
discounts the coupon on the repo curve rather than reinvesting it at simple interest.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

forwards = fixedincome.get_treasury_forward_prices(
    forward_date="2027-02-19", date="2026-11-19", security_type="Note"
)

forwards.loc[
    forwards["Maturity"].between("2036-01-01", "2036-12-31"),
    ["Maturity", "Price", "Forward Price", "Carry", "Forward Yield", "Repo Rate"],
]
```

Which returns:

| CUSIP     | Maturity   |   Price |   Forward Price |   Carry |   Forward Yield |   Repo Rate |
|:----------|:-----------|--------:|----------------:|--------:|----------------:|------------:|
| 91282CPZ8 | 2036-02-15 | 93.3438 |         93.2471 |  0.0967 |          0.0507 |      0.0388 |
| 91282CQQ7 | 2036-05-15 | 95.0312 |         94.8621 |  0.1691 |          0.0508 |      0.0388 |
| 91282CRF0 | 2036-08-15 | 96.8125 |         96.6263 |  0.1862 |          0.0508 |      0.0388 |
| 91282CRX1 | 2036-11-15 | 99.6562 |         99.3742 |  0.282  |          0.0508 |      0.0388 |

---

## get_treasury_futures_basis
Calculate the conversion factor, basis and implied repo rate of every Treasury that can be delivered into a CME US Treasury futures contract: what delivering each costs and earns against the futures price, and which of them is the cheapest to deliver.

The seller of a Treasury futures contract delivers a Treasury of its choice from a basket of eligible ones and receives the futures price times that security's conversion factor, plus accrued interest. The factors put securities of different coupons and maturities on one scale, but not exactly, so one of them is the cheapest to deliver: the one whose purchase today, financed in repo and delivered into the futures, earns the most (the highest implied repo rate). The futures price tracks that security (Burghardt and Belton, 2005, The Treasury Bond Basis; Hull, 2022, Options, Futures and Other Derivatives, ch. 6.2).

The formula for the conversion factor and the implied repo rate is as follows:

$$
\text{Conversion Factor} = a \cdot \left(\frac{c}{2} + C + d\right) - b
$$

$$
a = \frac{1}{1.03^{v/6}}
$$

$$
b = \frac{\left(\frac{c}{2}\right) \cdot (6 - v)}{6}
$$

$$
C = \frac{1}{1.03^{2 \cdot n}} \quad \text{if } z < 7
$$

$$
C = \frac{1}{1.03^{2 \cdot n + 1}} \quad \text{if } z \geq 7
$$

$$
d = \left(\frac{c}{0.06}\right) \cdot (1 - C)
$$

$$
\text{Implied Repo Rate} = \frac{F \cdot \text{CF} + \text{AI}_{T} + \sum c_{k} - (P + \text{AI}_{0})}{\frac{(P + \text{AI}_{0}) \cdot \text{Days}}{360} - \sum \left(\frac{c_{k} \cdot (\text{Days} - d_{k})}{360}\right)}
$$

Where the conversion factor CF is the price per 1 of par at a 6% yield, compounded twice a year, on the first day of the delivery month (CME Group, "Calculating U.S. Treasury Futures Conversion Factors"), rounded to four decimals, with n and z the whole years and months to maturity and v equal to z, less 6 when z is 7 or more. Here c is the coupon, P the clean price (FedInvest), F the futures price, $$\text{AI}_{0}$$ and $$\text{AI}_{T}$$ the accrued interest on the price date and the delivery date, Days the days to the delivery date and $$c_{k}$$ the coupons paid before it, $$d_{k}$$ days from the price date. Rates are simple interest on actual/360.

The Invoice Price is the futures price times the conversion factor plus $$\text{AI}_{T}$$, and the Gross Basis the clean price less the futures price times the conversion factor. The Net Basis is the Gross Basis less the carry, the clean price less the forward price, which is the coupon income less the repo cost to delivery.

The cheapest to deliver has the highest implied repo rate and the lowest net basis.

**Also known as:** cheapest to deliver, CTD, Treasury basis, implied repo rate, IRR, conversion factor, net basis, gross basis, invoice price, delivery basket.

**References:**

- paper | [CME Group, Treasury Conversion Factors](https://www.cmegroup.com/trading/interest-rates/treasury-conversion-factors.html){:target="_blank"}
- paper | Burghardt, G.D. and Belton, T.M. (2005). "The Treasury Bond Basis." McGraw-Hill, 3rd edition.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition.
- library | Referenced against rateslib's [BondFuture.cfs](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.BondFuture.html#rateslib.instruments.BondFuture.cfs){:target="_blank"}
- library | Shares similar logic as FinancePy's [BondFuture.gross_basis](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/bonds/bond_future.py#L209){:target="_blank"}
- library | Shares similar logic as FinancePy's [BondFuture.net_basis](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/bonds/bond_future.py#L237){:target="_blank"}
- library | Shares similar logic as rateslib's [BondFuture.gross_basis](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.BondFuture.html#rateslib.instruments.BondFuture.gross_basis){:target="_blank"}
- library | Shares similar logic as rateslib's [BondFuture.net_basis](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.BondFuture.html#rateslib.instruments.BondFuture.net_basis){:target="_blank"}
- library | Shares similar logic as rateslib's [BondFuture.implied_repo](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.BondFuture.html#rateslib.instruments.BondFuture.implied_repo){:target="_blank"}

**Args:**

- <u>contract (str, optional):</u> The futures contract. Options are: "ZT" (2-year note), "ZF"
(5-year note), "ZN" (10-year note), "TN" (Ultra 10-year note), "ZB" (bond), "UB"
(Ultra bond). Defaults to "ZN".
- <u>contract_month (str &#124; None, optional):</u> The delivery month (YYYY-MM), March, June,
September or December. Defaults to None, the first of those months that starts
after the price date.
- <u>repo_rate (float &#124; None, optional):</u> The repo rate (decimal, simple interest on
actual/360) to the delivery date, for the carry and net basis. Defaults to
None, the tri-party general collateral rate (TGCR) of the price date.
- <u>date (str &#124; None, optional):</u> The day of the FedInvest prices (YYYY-MM-DD); a weekend
or holiday uses the business day before it. Defaults to None, the latest day
with prices.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per deliverable, indexed by CUSIP and sorted from the highest
implied repo rate, with the Coupon (decimal), Maturity, Price, Conversion Factor,
Futures Price, Invoice Price, Gross Basis, Carry and Net Basis (per 100 of par),
the Implied Repo Rate and Repo Rate (decimals), whether it is the Cheapest to
Deliver, the Futures Symbol, Delivery Date and Price Date.

**Notes:**

- The basket follows CME's contract rules, applied to the FedInvest securities: ZT
(original term up to 5 years 3 months, from 1 year 9 months remaining on the first
day of the delivery month to 2 years on its last day), ZF (original term up to 5
years 3 months, at least 4 years 2 months remaining), ZN (notes with 6 years 6 months
to 8 years remaining), TN (original 10-year notes with 9 years 5 months to 10 years),
ZB (bonds with 15 to 25 years) and UB (bonds with 25 years or more). The original
terms come from TreasuryDirect's auction data. CME publishes the basket itself; a
security issued after the price date is not in it here.
- The futures price is the settlement price of the contract month from Yahoo Finance
(such as ZNZ26.CBT) on the price date, or the last day before it. FedInvest prices
are not taken at the time of the futures settlement, so on a day the market moves a
lot the basis carries part of that move. Before its end-of-day prices are published
(the next business day) the latest day uses the bid.
- Delivery is taken on the last delivery day: the last business day of the delivery
month for ZN, TN, ZB and UB, the third business day of the next month for ZT and
ZF. The short's options on what and when to deliver are left out, so the net basis
of the cheapest to deliver is the value the market puts on them. Business days are
weekdays, without the holidays.
- The carry is calculated as in the Treasury forward prices.
- The months to maturity are rounded down to whole quarters for the 10-year (ZN), Ultra 10-year (TN), bond (ZB)
and Ultra bond (UB) contracts and to whole months for the 2-year (ZT) and 5-year (ZF) ones.
- The conversion factors equal those of FinancePy's BondFuture and rateslib's BondFuture (CME conventions)
and Hull's examples (1.4623 for a 10% coupon with 20 years and 2 months).

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

basis = fixedincome.get_treasury_futures_basis(contract="ZN", contract_month="2026-12", date="2026-11-19")

basis[["Maturity", "Price", "Conversion Factor", "Gross Basis", "Net Basis", "Implied Repo Rate"]]
```

Which returns:

| CUSIP     | Maturity   |    Price |   Conversion Factor |   Gross Basis |   Net Basis |   Implied Repo Rate |
|:----------|:-----------|---------:|--------------------:|--------------:|------------:|--------------------:|
| 91282CRJ2 | 2033-08-31 |  97.5    |              0.9202 |        0.0738 |     -0.0024 |              0.039  |
| 91282CHT1 | 2033-08-15 |  93.9688 |              0.887  |        0.0576 |      0.0453 |              0.0347 |
| 91282CRC7 | 2033-07-31 |  96.8438 |              0.9136 |        0.1163 |      0.0614 |              0.0334 |
| 91282CRM5 | 2033-09-30 | 100.344  |              0.9451 |        0.2813 |      0.1617 |              0.0251 |
| 91282CQW4 | 2033-06-30 |  96.2188 |              0.9069 |        0.2007 |      0.1586 |              0.0249 |
| 91282CJJ1 | 2033-11-15 |  97.4062 |              0.9177 |        0.2448 |      0.1638 |              0.0244 |
| 91282CRV5 | 2033-10-31 |  99.625  |              0.9382 |        0.2931 |      0.1796 |              0.0234 |
| 91282CJZ5 | 2034-02-15 |  94.25   |              0.887  |        0.3389 |      0.3137 |              0.0106 |
| 91282CKQ3 | 2034-05-15 |  96.375  |              0.9055 |        0.5052 |      0.4341 |              0.0002 |
| 91282CLF6 | 2034-08-15 |  93      |              0.8732 |        0.5499 |      0.5333 |             -0.0098 |
| 91282CLW9 | 2034-11-15 |  95.1875 |              0.8927 |        0.6729 |      0.6109 |             -0.0162 |

---

## get_euribor_rates
Retrieve the Euribor rates, short for Euro Interbank Offered Rate: the interest rates at which a panel of European banks lend funds to one another in the interbank market.

The Euro Interbank Offered Rate (Euribor) is the rate at which a panel of European banks lend unsecured funds to one another. It answers what banks pay for term funding in euro, and with that what floating-rate mortgages, loans and derivatives across the euro area pay, as many of them reset to a Euribor rate plus a margin.

The European Central Bank publishes the monthly averages of the daily Euribor fixings of the European Money Markets Institute (EMMI) for 1, 3, 6 and 12 months, and the real (inflation-adjusted) counterpart of the 3-month rate. Like other money market rates, Euribor is a simple annual interest rate on an actual/360 day count, as a decimal.

The longer maturities carry a term premium, but they also reflect where markets expect short rates to go, so the curve inverts when rate cuts are expected. Euribor follows the ECB's deposit facility rate closely, with the 3-month rate moving ahead of policy decisions the market anticipates. Compare it with the ECB's policy rates and the euro short-term rate: Euribor is an unsecured rate between banks, so it includes a premium for the credit risk of the panel banks, which widens in a banking crisis, as in 2008 and in the euro area debt crisis, when the spread of Euribor over the expected policy rate rose sharply.

**Also known as:** euro interbank offered rate, eurozone money market.

**References:**

- paper | [European Money Markets Institute, Euribor methodology](https://www.emmi-benchmarks.eu/benchmarks/euribor/methodology/){:target="_blank"}
- source | European Central Bank, [Euribor 1-month, 3-month, 6-month and 1-year, historical close, average of observations through period](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/`M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA` to EURIBOR1YD_)

**Args:**

- <u>maturities (str &#124; list &#124; None, optional):</u> The maturities to retrieve, as a list or a comma-separated
string ("1M,3M"). Options are: "1M", "3M", "6M", "1Y", None (all four). Defaults to None.
- <u>nominal (bool, optional):</u> Whether to retrieve the nominal Euribor fixings or their real
(inflation-adjusted) counterpart. The ECB only publishes a real Euribor for the 3-month maturity, so
the real rates return that maturity alone and warn about any others that were requested rather than
silently answering them with a nominal rate. Defaults to True.
- <u>rounding (int &#124; None, optional):</u> Rounding precision for the rates. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pandas.DataFrame: DataFrame containing the Euribor rates for the specified maturities.

**Notes:**

- The 1, 3, 6 and 12-month rates are monthly averages of the daily fixings, from the European Central Bank,
as decimals.
- The monthly averages smooth the daily fixings, so a change of policy within a month shows partly in that month
and partly in the next. The rate is a benchmark rather than a traded price, so it says what panel banks pay,
not what every bank or borrower pays. The real rate deflates the nominal one with inflation and is negative
whenever inflation runs above it, which tells more about the stance of monetary policy than the nominal rate
does. The ECB rates and the Federal Reserve rates of the same module, and the corporate borrowing cost, are
close relatives.
- The European Money Markets Institute (EMMI) determines Euribor every day with a hybrid methodology: each
panel bank contributes a rate per maturity from its own eligible transactions in the unsecured euro money
market, the volume-weighted average rate where it has enough of them, and otherwise from transactions in
nearby maturities or from earlier dates, and EMMI combines the contributions into the Euribor of that
maturity.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2023-12-01', end_date="2025-12-31")

euribor_rates = fixedincome.get_euribor_rates()
```

Which returns:

|         |   1-Month |   3-Month |   6-Month |   12-Month |
|:--------|----------:|----------:|----------:|-----------:|
| 2023-12 |    0.0386 |    0.0393 |    0.0393 |     0.0368 |
| 2024-01 |    0.0387 |    0.0393 |    0.0389 |     0.0361 |
| 2024-02 |    0.0387 |    0.0392 |    0.039  |     0.0367 |
| 2024-03 |    0.0385 |    0.0392 |    0.0389 |     0.0372 |
| 2024-04 |    0.0385 |    0.0389 |    0.0384 |     0.037  |
| 2024-05 |    0.0382 |    0.0381 |    0.0379 |     0.0368 |
| 2024-06 |    0.0363 |    0.0372 |    0.0371 |     0.0365 |
| 2024-07 |    0.0362 |    0.0368 |    0.0364 |     0.0353 |
| 2024-08 |    0.036  |    0.0355 |    0.0342 |     0.0317 |
| 2024-09 |    0.0344 |    0.0343 |    0.0326 |     0.0294 |
| 2024-10 |    0.0321 |    0.0317 |    0.03   |     0.0269 |
| 2024-11 |    0.0307 |    0.0301 |    0.0279 |     0.0251 |
| 2024-12 |    0.0289 |    0.0282 |    0.0263 |     0.0244 |
| 2025-01 |    0.0279 |    0.027  |    0.0261 |     0.0253 |
| 2025-02 |    0.0261 |    0.0252 |    0.0246 |     0.0241 |
| 2025-03 |    0.024  |    0.0244 |    0.0239 |     0.024  |
| 2025-04 |    0.0224 |    0.0225 |    0.022  |     0.0214 |
| 2025-05 |    0.0209 |    0.0209 |    0.0212 |     0.0208 |
| 2025-06 |    0.0193 |    0.0198 |    0.0205 |     0.0208 |
| 2025-07 |    0.0189 |    0.0199 |    0.0206 |     0.0208 |
| 2025-08 |    0.0189 |    0.0202 |    0.0208 |     0.0211 |
| 2025-09 |    0.019  |    0.0203 |    0.021  |     0.0217 |
| 2025-10 |    0.0191 |    0.0203 |    0.0211 |     0.0219 |
| 2025-11 |    0.0191 |    0.0204 |    0.0213 |     0.0222 |
| 2025-12 |    0.0192 |    0.0205 |    0.0214 |     0.0227 |

---

## get_european_central_bank_rates
Retrieve the key interest rates the Governing Council of the ECB sets for the euro area: what banks pay to borrow from and receive to deposit with the central bank.

The key interest rates of the European Central Bank (ECB) are the rates its Governing Council sets for the euro area, published by the ECB. They are what banks pay to borrow from the central bank and what they receive on money they deposit with it, quoted as simple annual rates. There are three of them:

- Main refinancing operations (refinancing)
- Marginal lending facility (lending)
- Deposit facility (deposit)

The main refinancing operations (MRO) rate is the interest rate banks pay when they borrow money from the ECB for one week. When they do this, they have to provide collateral to guarantee that the money will be paid back.

A higher main refinancing rate means borrowing from the ECB for a week costs more, and it was the headline policy rate while money markets were short of liquidity. With ample excess liquidity it lies above the market rates and matters mostly to the banks that still borrow in the weekly operations.

The marginal lending facility rate is the interest rate banks pay when they borrow from the ECB overnight against collateral such as securities.

Read the marginal lending rate as the ceiling of the corridor: a bank with collateral never has to pay more for overnight money, so it caps the overnight market rates. A change in it mostly moves with the other key rates, and banks use the facility little, as a last resort.

The deposit facility rate is the interest banks receive for depositing money with the central bank overnight. It forms the bottom of the corridor of the key rates, with the marginal lending rate at the top and the main refinancing rate in between, and the Governing Council reviews it, with the other key rates, every six weeks as part of its monetary policy. With ample excess liquidity in the banking system the deposit facility rate is the rate that steers money markets: the euro short-term rate (€STR) trades just below it. The main refinancing rate matters more when banks rely on the ECB's weekly operations for funding.

A higher deposit facility rate means a tighter policy stance, and a change in it is the signal of a policy decision. A market rate that moves away from it points to liquidity conditions rather than to a new decision, and the gap to the marginal lending rate is the width of the corridor.

**Also known as:** ECB rates, deposit facility rate.

**References:**

- paper | [European Central Bank, Main figures](https://data.ecb.europa.eu/main-figures/){:target="_blank"}
- source | European Central Bank, [Main refinancing operations, fixed rate tenders](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.MRR_RT.LEV)
- source | European Central Bank, [Marginal lending facility rate](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.MLFR.LEV)
- source | European Central Bank, [Deposit facility rate](https://data.ecb.europa.eu/data/datasets/FM){:target="_blank"} (FM/D.U2.EUR.4F.KR.DFR.LEV)

**Args:**

- <u>rate (str, optional):</u> The rate to return. Options are: "refinancing" (the main refinancing operations
rate), "lending" (the marginal lending facility rate), "deposit" (the deposit facility rate), None
(all rates). Defaults to None.
- <u>period (str, optional):</u> The frequency of the data. Options are: "daily", "weekly", "monthly",
"quarterly", "yearly". Defaults to "daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the ECB rates.

**Notes:**

- The rates change on the dates the Governing Council's decisions take effect. Weekly, monthly, quarterly
and yearly data hold the rate in force on the last day of each period, so the latest period shows the
rate so far.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2023-12-01', end_date="2025-12-31")

fixedincome.get_european_central_bank_rates()
```

Which returns:

|            |   Refinancing |   Lending |   Deposit |
|:-----------|--------------:|----------:|----------:|
| 2025-12-22 |        0.0215 |     0.024 |      0.02 |
| 2025-12-23 |        0.0215 |     0.024 |      0.02 |
| 2025-12-24 |        0.0215 |     0.024 |      0.02 |
| 2025-12-25 |        0.0215 |     0.024 |      0.02 |
| 2025-12-26 |        0.0215 |     0.024 |      0.02 |
| 2025-12-27 |        0.0215 |     0.024 |      0.02 |
| 2025-12-28 |        0.0215 |     0.024 |      0.02 |
| 2025-12-29 |        0.0215 |     0.024 |      0.02 |
| 2025-12-30 |        0.0215 |     0.024 |      0.02 |
| 2025-12-31 |        0.0215 |     0.024 |      0.02 |

---

## get_federal_reserve_rates
Get the Federal Reserve rates as published by the Federal Reserve Bank of New York: the overnight rates at which US banks and other institutions borrow dollars, unsecured or against Treasury collateral.

The Federal Reserve rates are the overnight reference rates the Federal Reserve Bank of New York publishes for the US dollar money markets: what banks and other institutions pay to borrow dollars for one night, either unsecured or against Treasury collateral. Each is a simple annual rate on an actual/360 day count. There are five of them:

- Effective Federal Funds Rate (EFFR)
- Overnight Bank Funding Rate (OBFR)
- Tri-Party General Collateral Rate (TGCR)
- Broad General Collateral Rate (BGCR)
- Secured Overnight Financing Rate (SOFR)

The Effective Federal Funds Rate (EFFR) is the volume-weighted median of overnight federal funds transactions reported in the FR 2420 Report of Selected Money Market Rates. It is unsecured: the federal funds market consists of domestic unsecured borrowings in U.S. dollars by depository institutions from other depository institutions and certain other entities, primarily government-sponsored enterprises. The Federal Open Market Committee sets its target range for this rate.

A higher EFFR almost always means the Federal Open Market Committee has raised its target range, which the EFFR shows first. A drift within the range without a decision points to funding conditions in the federal funds market rather than to a new policy stance.

The Overnight Bank Funding Rate (OBFR) is the volume-weighted median of overnight federal funds transactions, Eurodollar transactions and the domestic deposits reported as "Selected Deposits" in the FR 2420 Report. Like the EFFR it is unsecured, and it covers a broader set of bank borrowing: with the Eurodollar deposits it shows what banks pay for unsecured overnight dollars at home and abroad.

Read the OBFR beside the EFFR: the two usually move together, so an OBFR that rises away from it points to strain in the funding of banks outside the federal funds market rather than to a policy change.

The Tri-Party General Collateral Rate (TGCR) is the volume-weighted median of transaction-level tri-party repo data collected from the Bank of New York Mellon: overnight repurchase agreements secured by Treasuries.

A higher TGCR means money market funds, the main cash lenders in the tri-party market, earn more on cash lent against Treasuries. Compare it with the rate of the Federal Reserve's overnight reverse repurchase facility, the alternative those funds have, which it usually lies close to.

The Broad General Collateral Rate (BGCR) is the volume-weighted median of the tri-party repo transactions behind the TGCR, overnight repurchase agreements secured by Treasuries, plus the GCF Repo transaction data obtained from the U.S. Department of the Treasury's Office of Financial Research (OFR).

A BGCR well above the TGCR means dealers pay more for cash than the tri-party lenders earn, since the BGCR adds the centrally cleared trades between dealers. The two usually lie within a few basis points of each other and of SOFR.

The Secured Overnight Financing Rate (SOFR) is the volume-weighted median of the transactions behind the BGCR plus the bilateral Treasury repo transactions cleared through FICC's DVP service, which the OFR also provides: the broadest measure of the cost of borrowing cash overnight against Treasuries.

SOFR is the US dollar reference rate that replaced dollar LIBOR in loans and derivatives. Being a repo rate, it can jump at month and quarter ends and when reserves get scarce, so the spread between its 1st and 99th percentiles, or between SOFR and the EFFR, shows strain in the repo market.

**Also known as:** Fed rates, federal funds rate, FOMC rate.

**References:**

- paper | [Federal Reserve Bank of New York, Reference Rates](https://www.newyorkfed.org/markets/reference-rates/){:target="_blank"}
- source | Federal Reserve Bank of New York, [Effective Federal Funds Rate](https://www.newyorkfed.org/markets/reference-rates/effr){:target="_blank"} (EFFR)
- source | Federal Reserve Bank of New York, [Overnight Bank Funding Rate](https://www.newyorkfed.org/markets/reference-rates/obfr){:target="_blank"} (OBFR)
- source | Federal Reserve Bank of New York, [Tri-Party General Collateral Rate](https://www.newyorkfed.org/markets/reference-rates/tgcr){:target="_blank"} (TGCR)
- source | Federal Reserve Bank of New York, [Broad General Collateral Rate](https://www.newyorkfed.org/markets/reference-rates/bgcr){:target="_blank"} (BGCR)
- source | Federal Reserve Bank of New York, [Secured Overnight Financing Rate](https://www.newyorkfed.org/markets/reference-rates/sofr){:target="_blank"} (SOFR)

**Args:**

- <u>rate (str):</u> The rate to return. Options are: "EFFR" (Effective Federal Funds Rate), "OBFR" (Overnight
Bank Funding Rate), "TGCR" (Tri-Party General Collateral Rate), "BGCR" (Broad General Collateral
Rate), "SOFR" (Secured Overnight Financing Rate). Defaults to "EFFR".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>standardize (bool, optional):</u> Whether to standardize (Z-Score) the result. Defaults to False.
- <u>transform (str &#124; list[str] &#124; None, optional):</u> Time series steps applied in order, such as
"sma:12" (moving average), "ema:12", "std:12", "zscore:60", "percentile:120",
"yoy", "pct_change:3,annualize:3", "log", "diff", "cumsum" or "hp_trend" and
"hp_cycle" (Hodrick-Prescott), before growth. A window needs that many periods
of history, so the first periods can be empty. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: A DataFrame containing the Federal Reserve rates including the rate,
percentiles, volume and upper and lower bounds.

**Notes:**

- The New York Fed publishes the rates for the prior business day on its website between 8:00 and
9:00 a.m.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2023-12-01', end_date="2025-12-31")

effr = fixedincome.get_federal_reserve_rates()

effr.loc[:, ['Rate', '1st Percentile', '25th Percentile', '75th Percentile', '99th Percentile']]
```

Which returns:

| Effective Date   |   Rate |   1st Percentile |   25th Percentile |   75th Percentile |   99th Percentile |
|:-----------------|-------:|-----------------:|------------------:|------------------:|------------------:|
| 2025-12-17       | 0.0364 |            0.036 |            0.0363 |            0.0365 |            0.0366 |
| 2025-12-18       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0366 |
| 2025-12-19       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0365 |
| 2025-12-22       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0365 |
| 2025-12-23       | 0.0364 |            0.036 |            0.0363 |            0.0365 |            0.0365 |
| 2025-12-24       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0365 |
| 2025-12-26       | 0.0364 |            0.036 |            0.0363 |            0.0365 |            0.0365 |
| 2025-12-29       | 0.0364 |            0.036 |            0.0363 |            0.0365 |            0.0368 |
| 2025-12-30       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0368 |
| 2025-12-31       | 0.0364 |            0.036 |            0.0364 |            0.0365 |            0.0369 |

---

## get_short_rate_model
Calibrate the Vasicek and Cox-Ingersoll-Ross (CIR) short-rate models to the history of a country's short-term government bond yield: how fast the rate reverts to its long-run mean and how volatile it is, with the zero-coupon curve each model implies next to today's.

Short-rate models describe how the interest rate moves over time. The rate is pulled back to a long-run mean b at a speed a, and moves randomly around it with a volatility σ. The two classic equilibrium models differ in how that volatility behaves:

$$
\text{Vasicek (1977):}\;\; \,\mathrm{d}r = a (b - r) \,\mathrm{d}t + \sigma \,\mathrm{d}W
$$

$$
\text{CIR (1985):}\;\; \,\mathrm{d}r = a (b - r) \,\mathrm{d}t + \sigma \sqrt{r} \,\mathrm{d}W
$$

In the Vasicek model the volatility is constant, so the rate can turn negative. In CIR the volatility shrinks as the rate approaches zero, so the rate stays positive when 2ab ≥ σ² (the Feller condition, Feller 1951, reported as the Feller Ratio 2ab / σ², which meets it at 1 or more) and can otherwise touch zero. Both give bond prices, and so a full zero-coupon curve, in closed form. The half-life is the time it takes to close half the gap to the long-run mean, $$\frac{\ln\left(2\right)}{a}$$.

The models describe a continuously compounded short rate, so the yields are converted to continuous compounding first (US bill yields from their bond-equivalent quote). The parameters are estimated by regressing the change of the rate on its level over the period (CIR on the changes scaled by the square root of the rate, which needs a rate above zero throughout).

A model calibrated to the history does not reproduce today's curve, which is what the comparison with the market shows and the Curve RMSE measures: the root mean squared difference between the model's and the market's zero-coupon rates over the maturities of the curve. The Hull-White model adds a time-varying mean that does.

The speed of reversion sets the half-life of a shock, and a half-life that is long against the length of the sample means the rate barely reverted within it, so the long-run mean is poorly estimated and should not be trusted as a level. Read the Feller ratio next to the CIR results, since a ratio below 1 means the model's rate can reach zero. A large Curve RMSE means the model's curve misses today's market by that much, so check it before pricing with the model.

**Also known as:** short rate model, mean reversion of interest rates, Vasicek model, CIR model, equilibrium term structure model.

**References:**

- paper | Vasicek, O. (1977). "An Equilibrium Characterization of the Term Structure." Journal of Financial Economics, 5(2), 177-188.
- paper | Cox, J.C., Ingersoll, J.E. and Ross, S.A. (1985). "A Theory of the Term Structure of Interest Rates." Econometrica, 53(2), 385-407.
- paper | Feller, W. (1951). "Two Singular Diffusion Problems." Annals of Mathematics, 54(1), 173-182.
- library | Referenced against QuantLib's [Vasicek.discountBond](https://www.quantlib.org/reference/class_quant_lib_1_1_vasicek.html){:target="_blank"} (Vasicek)
- library | Referenced against QuantLib's [CoxIngersollRoss.discountBond](https://www.quantlib.org/reference/class_quant_lib_1_1_cox_ingersoll_ross.html){:target="_blank"} (CIR)

**Args:**

- <u>country (str, optional):</u> The country, see the government bond yield curve.
Defaults to "United States".
- <u>short_rate (str, optional):</u> The maturity of the yield used as the short rate,
such as "1M", "3M" or "6M". Defaults to "3M".
- <u>period (str, optional):</u> The frequency of the rates. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per model (columns Vasicek and CIR) the Speed of Mean Reversion, the
Long-Run Mean, the Volatility, the Current Rate, the Half-Life in years, (CIR only)
the Feller Ratio and the Curve RMSE, then the zero-coupon rate per maturity (annually
compounded), with the market's zero-coupon rates in the Market column. The parameters
and the Current Rate describe the continuously compounded short rate.

**Notes:**

- Related measures: the short rate simulation (the Hull-White model), the swaption price.
- The parameters are estimated from the history of the short rate (the real-world
dynamics, without a market price of risk), not fitted to today's curve, so the model
curve generally differs from the market's: with constant parameters the Vasicek and CIR
curves run from the current rate towards a long-run yield, rising, falling or with a
single hump, and cannot follow a curve that is inverted at the short end and rises
further out. The Curve RMSE (a decimal, on the annually compounded zero-coupon rates)
shows how far apart the two are; a curve fitted exactly to the market is the Hull-White
or CIR++ model of the swaption price and the zero-coupon bond option.
- Over a few decades of daily data the speed of mean reversion carries the upward
small-sample bias of the regression (about 0.1 on 40 years of a rate with a speed of 0.5),
while the long-run mean and the volatility are recovered closely.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2000-01-01', end_date='2026-10-23')

fixedincome.get_short_rate_model(short_rate='6M')
```

Which returns:

| Parameter               |   Vasicek |    CIR |   Market |
|:------------------------|----------:|-------:|---------:|
| Speed of Mean Reversion |    0.0873 | 0.1481 |          |
| Long-Run Mean           |    0.0144 | 0.017  |          |
| Volatility              |    0.0059 | 0.0558 |          |
| Current Rate            |    0.0425 | 0.0425 |   0.0425 |
| Half-Life               |    7.9398 | 4.6816 |          |
| Feller Ratio            |           | 1.6148 |          |
| Curve RMSE              |    0.0135 | 0.0151 |          |
| Zero Rate 1M            |    0.0434 | 0.0433 |   0.0419 |
| Zero Rate 1.5M          |    0.0433 | 0.0432 |   0.0418 |
| Zero Rate 2M            |    0.0432 | 0.0431 |   0.0423 |
| Zero Rate 3M            |    0.0431 | 0.043  |   0.0429 |
| Zero Rate 4M            |    0.043  | 0.0428 |   0.0436 |
| Zero Rate 6M            |    0.0428 | 0.0425 |   0.0435 |
| Zero Rate 1Y            |    0.0422 | 0.0416 |   0.0449 |
| Zero Rate 2Y            |    0.041  | 0.0398 |   0.0475 |
| Zero Rate 3Y            |    0.0399 | 0.0382 |   0.0481 |
| Zero Rate 5Y            |    0.0378 | 0.0354 |   0.0489 |
| Zero Rate 7Y            |    0.0359 | 0.033  |   0.0497 |
| Zero Rate 10Y           |    0.0334 | 0.0301 |   0.051  |
| Zero Rate 20Y           |    0.0273 | 0.0245 |   0.0563 |
| Zero Rate 30Y           |    0.0235 | 0.0218 |   0.0548 |

---

## get_short_rate_simulation
Simulate the future path of a country's short-term interest rate with the Hull-White, Vasicek or Cox-Ingersoll-Ross model: the distribution of the rate per step, the mean and the 5th, 25th, 50th, 75th and 95th percentiles of the paths.

A short-rate simulation draws many possible future paths of the interest rate from a short-rate model. Simulated rate paths value interest rate derivatives and path-dependent products (such as mortgages with prepayment), and stress the interest income of a balance sheet.

The speed of mean reversion and the volatility are calibrated to the history of the rate. In the Vasicek and CIR models the rate is pulled to the long-run mean of that history. The Hull-White (1990) model replaces it with a mean that varies over time and follows from today's zero-coupon curve, so that the model reproduces the discount factors of that curve (its expected short rate lies above the forward rate by the convexity term σ² (1 - e^(-at))² / (2a²)):

dr = [θ(t) - a r] dt + σ dW, θ(t) = ∂f/∂t + a f(t) + σ² (1 - e^(-2at)) / (2a)

Where f is the instantaneous forward rate.

The paths start at today's rate and are simulated with an Euler scheme (CIR's are kept at or above zero) or, with the exact scheme, by drawing the rate at the end of every step from its exact distribution given the rate at the start: normal for Vasicek and Hull-White (r' = r e^(-aΔ) + m (1 - e^(-aΔ)) + σ √((1 - e^(-2aΔ)) / (2a)) Z, with m the mean of the step) and a scaled non-central chi-squared for CIR (Glasserman, 2003, Monte Carlo Methods in Financial Engineering, sections 3.3 and 3.4). The exact scheme has no discretization error at any step size, and its CIR rate stays at or above zero without being cut off, which matters most when the Feller ratio is below 1.

The simulated short rates are continuously compounded, the rate these models describe.

The percentiles are the range of rate outcomes the model allows under its assumptions, not a forecast of the rate. The 5th and 95th percentiles bracket nine in ten simulated paths at each date, and a wide band comes from volatility and a long horizon. Vasicek and Hull-White are normal, so their band is symmetric around the mean; only the CIR band can be lopsided, from the skew of its distribution.

**Also known as:** interest rate simulation, Hull-White model, Monte Carlo short rate, interest rate scenarios.

**References:**

- paper | Hull, J. and White, A. (1990). "Pricing Interest-Rate-Derivative Securities." The Review of Financial Studies, 3(4), 573-592.
- paper | Glasserman, P. (2003). "Monte Carlo Methods in Financial Engineering." Springer, sections 3.3 and 3.4.
- library | Shares similar logic as FinancePy's [CIRMonteCarlo](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/models/cir_montecarlo.py#L10){:target="_blank"} (cir)

**Args:**

- <u>model (str, optional):</u> The model. Options are: "hull_white" (Hull-White, fitted to today's curve), "vasicek"
(Vasicek), "cir" (Cox-Ingersoll-Ross). Defaults to "hull_white".
- <u>country (str, optional):</u> The country, see the government bond yield curve.
Defaults to "United States".
- <u>short_rate (str, optional):</u> The maturity of the yield used as the short rate,
such as "1M", "3M" or "6M". Defaults to "3M".
- <u>period (str, optional):</u> The frequency of the rates. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>years (float, optional):</u> The horizon in years. Defaults to 10.
- <u>steps_per_year (int, optional):</u> The steps per year, at least 1. Defaults to 12.
- <u>simulations (int, optional):</u> The number of simulated paths, at least 1. Defaults to 10,000.
- <u>seed (int &#124; None, optional):</u> The random seed, None for a different simulation
every time. Defaults to 0.
- <u>scheme (str, optional):</u> The simulation scheme. Options are: "euler" (an Euler scheme), "exact" (sampling the
exact distribution of the rate). Defaults to "euler".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Mean and the percentiles of the simulated rate (as decimals),
indexed by the time in years.

**Notes:**

- The speed of mean reversion and the volatility are calculated as in the short rate model, as is the Feller
ratio.
- The quoted yield of the short rate maturity is converted from its quote convention (for US bills the
bond-equivalent yield) and the zero-coupon curve of the Hull-White mean from annual compounding.
- Related measures: the short rate model.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2000-01-01', end_date='2026-10-23')

simulation = fixedincome.get_short_rate_simulation(
    short_rate='6M', years=5, steps_per_year=1
)

simulation
```

Which returns:

|   Years |   Mean |     5% |    25% |    50% |    75% |    95% |
|--------:|-------:|-------:|-------:|-------:|-------:|-------:|
|       0 | 0.0425 | 0.0425 | 0.0425 | 0.0425 | 0.0425 | 0.0425 |
|       1 | 0.0489 | 0.0393 | 0.0449 | 0.0489 | 0.0529 | 0.0587 |
|       2 | 0.0483 | 0.035  | 0.0429 | 0.0483 | 0.0537 | 0.0614 |
|       3 | 0.0486 | 0.0333 | 0.0422 | 0.0485 | 0.0548 | 0.0644 |
|       4 | 0.0492 | 0.0323 | 0.0422 | 0.0492 | 0.0563 | 0.0666 |
|       5 | 0.0503 | 0.0322 | 0.0427 | 0.0502 | 0.0578 | 0.0688 |

---

## get_swaption_price
Calculate the prices of European or Bermudan swaptions for a grid of expiries and swap tenors in a one-factor short-rate model fitted to today's government zero-coupon curve: what the right to enter an interest rate swap at the option's expiry is worth.

A swaption is the right to enter an interest rate swap at the option's expiry. A payer swaption is the right to pay the fixed rate (it gains when rates rise), a receiver swaption the right to receive it. Without a strike every swaption is at the money: struck at the forward swap rate of its expiry and tenor on the same curve.

Two models reproduce the curve and so price at-the-money swaptions consistently:

$$
\text{Hull-White (1990):}\;\; \,\mathrm{d}r = \left[\theta(t) - a r\right] \,\mathrm{d}t + \sigma \,\mathrm{d}W,\;\; \text{Vasicek with a time-varying mean, so rates are normal and can turn negative}
$$

$$
\text{CIR++ (Brigo and Mercurio, 2001):}\;\; r = x + \phi(t),\;\; \text{with}\;\; x \;\text{a Cox-Ingersoll-Ross process}\; \,\mathrm{d}x = a (b - x) \,\mathrm{d}t + \sigma \sqrt{x} \,\mathrm{d}W \;\text{and}\; \phi \;\text{the deterministic shift that fits the curve},\;\; \text{so the volatility grows with the level of rates}
$$

The speed of mean reversion a and the volatility σ (and for CIR++ the long-run mean b) are calibrated to the history of the short-term yield between the start and end date; CIR++ starts its process at today's short rate. The price follows from Jamshidian's (1989) decomposition: at expiry the payer swaption is a put on a coupon bond paying the fixed rate, which in a one-factor model splits into puts on its zero-coupon bonds, each priced in closed form.

A Bermudan swaption (Hull-White only) can also be exercised on every fixed payment date after the expiry, into the rest of a swap that ends at the expiry plus the tenor (co-terminal, "10 non-call 1"). It has no closed form and is valued on a Hull-White trinomial tree fitted exactly to the zero curve with the two-stage procedure of Hull and White (1994), with at most 1/50 of a year between two dates of the tree, comparing at every exercise date the value of the swap with the value of waiting. It is worth at least the European swaption of the same expiry, tenor and strike.

The formula for the European swaption price is as follows:

$$
\sum_{i=1}^{n} c_{i} \cdot P(T, T_{i}, x^{*}) = 1
$$

$$
\text{Payer Swaption} = \sum \left(c_{i} \cdot \text{ZBP}(T, T_{i}, X_{i})\right)
$$

$$
\text{Receiver Swaption} = \sum \left(c_{i} \cdot \text{ZBC}(T, T_{i}, X_{i})\right)
$$

Where T is the expiry, $$T_{i}$$ the fixed payment dates every $$\frac{1}{m}$$ years after it, with m the number of fixed payments a year, K the strike, $$c_{i} = \frac{K}{m}$$ the coupon on $$T_{i}$$, with 1 added to the last coupon $$c_{n}$$ on the date $$T_{n}$$, $$P(T, T_{i}, x)$$ the bond price at expiry in state x of the model and ZBP and ZBC the zero-coupon bond puts and calls of the model. $$x^{*}$$ is the state x* at which the coupon bond prices sum to 1, and $$X_{i} = P(T, T_{i}, x^{*})$$ is the strike of the put or call on the zero-coupon bond of $$T_{i}$$.

The formula for the Bermudan swaption on the tree is as follows:

$$
\text{Option} = \max\left(\mathbb{E}\left[\text{Option Next}\right] \cdot \exp\left(-r \cdot \Delta t\right), \text{Exercise Value}\right)
$$

$$
\text{Payer Exercise Value} = 1 - B(T_{k})
$$

$$
\text{Receiver Exercise Value} = B(T_{k}) - 1
$$

Where Option Next is the option's value on the next date of the tree, the exercise value counts on the exercise dates $$T_{0} = T$$, $$T_{1}$$ to $$T_{n-1}$$, and $$B(T_{k})$$ is the value on the tree of the coupon bond's payments after $$T_{k}$$. The price is per 1 of notional (0.01 is 1% of the notional).

The short rate and the model parameters are continuously compounded. The zero-coupon curve is annually compounded, and the strike is a nominal annual rate paid m times a year, with no day count.

A swaption price per unit of notional is the value today of the right to enter the swap, so multiplying it by the notional gives the cost of that right. With no strike, each swaption is at the forward swap rate, so the price is driven mostly by the fitted volatility and the time to expiry, and the grid is most useful when compared across expiries and tenors. A Bermudan is at least as valuable as its European counterpart of the same expiry, and the difference is the value of its extra exercise dates.

**Also known as:** swaption price, Bermudan swaption, Hull-White swaption, CIR++ swaption, Jamshidian decomposition, interest rate option.

**References:**

- paper | Jamshidian, F. (1989). "An Exact Bond Option Formula." Journal of Finance, 44(1), 205-209.
- paper | Hull, J. and White, A. (1990). "Pricing Interest-Rate-Derivative Securities." The Review of Financial Studies, 3(4), 573-592.
- paper | Brigo, D. and Mercurio, F. (2001). "A Deterministic-Shift Extension of Analytically Tractable and Time-Homogeneous Short-Rate Models." Finance and Stochastics, 5(3), 369-387.
- paper | Hull, J. and White, A. (1994). "Numerical Procedures for Implementing Term Structure Models I: Single-Factor Models." Journal of Derivatives, 2(1), 7-16.
- library | Referenced against QuantLib's [JamshidianSwaptionEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_jamshidian_swaption_engine.html){:target="_blank"} (european)
- library | Referenced against QuantLib's [TreeSwaptionEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_tree_swaption_engine.html){:target="_blank"} (bermudan)

**Args:**

- <u>expiries (float &#124; str &#124; list &#124; None, optional):</u> The expiries of the swaptions, in
years or as labels such as '6M'. Defaults to None, 1, 2, 5 and 10 years.
- <u>tenors (float &#124; str &#124; list &#124; None, optional):</u> The tenors of the underlying swaps,
in years or as labels such as '10Y'. Defaults to None, 1, 2, 5, 10 and 30
years.
- <u>model (str, optional):</u> The model. Options are: "hull_white" (Hull-White), "cir++" (CIR++ of Brigo and
Mercurio). Defaults to "hull_white".
- <u>swaption_type (str, optional):</u> The swaption. Options are: "payer" (the right to pay the fixed rate),
"receiver" (the right to receive it). Defaults to "payer".
- <u>strike (float &#124; None, optional):</u> The fixed rate of the swaps (decimal). Defaults
to None, the at-the-money forward swap rate of each expiry and tenor.
- <u>fixed_frequency (int, optional):</u> The fixed payments per year, at least 1. Defaults to 1.
- <u>country (str, optional):</u> The country, see the government bond yield curve.
Defaults to "United States".
- <u>short_rate (str, optional):</u> The maturity of the yield used as the short rate,
such as "1M", "3M" or "6M". Defaults to "3M".
- <u>period (str, optional):</u> The frequency of the rates. Options are: "daily", "weekly", "monthly". Defaults to
"daily".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to. Defaults to None.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.
- <u>exercise (str, optional):</u> The exercise. Options are: "european" (at the expiry only), "bermudan" (on every
fixed payment date from the expiry on, Hull-White only). Defaults to "european".

**Returns:**

pd.DataFrame: The swaption price per 1 of notional, by expiry in years (rows) and
tenor in years (columns).

**Notes:**

- One factor moves the whole curve, so the model ties the volatilities of all
expiries and tenors to two parameters; fitted to the history of a short rate it
need not match the volatilities that swaption markets quote.
- CIR++ needs a rate above zero throughout the calibration period (see
the short rate model), and the Feller Ratio there shows whether its process stays
away from zero.
- The at-the-money strike is the forward swap rate of the swap rate on the government curve, starting at the
expiry, and the number of fixed payments a year m is `fixed_frequency`.
- The calibration is that of the short rate model, on the history of the `short_rate` yield up to the end date
only, with the yield converted from its quote convention.
- The zero-coupon curve is that of the end date, bootstrapped from the par yields.
- The closed-form prices are those of `short_rate_model.get_swaption` and the zero coupon bond option, the
Bermudan swaption that of `trinomial_tree_model.get_bermudan_swaption`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2000-01-01', end_date='2026-10-23')

fixedincome.get_swaption_price(short_rate='6M')
```

Which returns:

|   Expiry |      1 |      2 |      5 |     10 |     30 |
|---------:|-------:|-------:|-------:|-------:|-------:|
|        1 | 0.0021 | 0.0039 | 0.008  | 0.012  | 0.0154 |
|        2 | 0.0027 | 0.005  | 0.0103 | 0.0154 | 0.0198 |
|        5 | 0.0032 | 0.0061 | 0.0125 | 0.0185 | 0.024  |
|       10 | 0.003  | 0.0055 | 0.0114 | 0.0167 | 0.0221 |

---

## get_swap_rate
Calculate the par swap rates and annuities of interest rate swaps of any maturity on a single curve: the fixed rate at which a new fixed-for-floating swap is worth nothing, and the present value of receiving 1 a year on its fixed leg. With a forward start, these are the forward swap rates and annuities that price a swaption.

An interest rate swap exchanges fixed interest payments for floating ones on the same notional. The par swap rate is the fixed rate at which a new swap is worth nothing, and the annuity is the present value of receiving 1 a year on its fixed leg. A swap that starts at a future date has a forward swap rate and annuity, the inputs that price a swaption.

On a single curve, which both projects the floating rate and discounts, a floating leg that resets at the start of each period is worth par at its start, so the swap rate follows from the discount factors alone (Hull, 2022, Options, Futures and Other Derivatives, ch. 7; Andersen and Piterbarg, 2010, Interest Rate Modeling, ch. 5).

The formula for the swap rate is as follows:

$$
\text{Annuity} = \sum_{i=1}^{n} \tau_{i} \cdot P(t_{i})
$$

$$
\text{Swap Rate} = \frac{P(t_{0}) - P(t_{n})}{\text{Annuity}}
$$

Where $$P_{t} = (1 + r_{t})^{-t}$$ is the discount factor of the annually compounded zero rate $$r_{t}$$ of the curve (interpolated linearly between its maturities), $$t_{1}$$ to $$t_{n}$$ the fixed payment dates, $$t_{0}$$ the start of the swap and $$\tau_{i} = \frac{1}{m}$$ the accrual of a fixed period, with m the number of fixed payments a year (a short first period when the maturity is not a whole number of periods).

The swap rate is a nominal annual rate paid m times a year on year fractions with no calendar (a regular 30/360 schedule). The value of a basis point on the fixed rate (PV01) of a swap is Annuity * Notional * 0.0001.

The swap rate is the fixed rate that the market exchanges for the floating rate over that term, so a higher rate at a maturity means the fixed side of a new swap costs more on this curve. The annuity is the discounted value of one unit a year on the fixed leg, and the PV01 is the annuity times the notional times 0.0001, the value of a one basis point move in the rate. Compare a swap rate with the government yield of the same maturity: the difference is the swap spread, which is a difference between two curves rather than a bond yield.

**Also known as:** par swap rate, swap curve, interest rate swap rate, forward swap rate, PV01, swap annuity, PVBP.

**References:**

- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 7.
- paper | Andersen, L.B.G. and Piterbarg, V.V. (2010). "Interest Rate Modeling." Atlantic Financial Press, volume 1.
- library | Referenced against QuantLib's [VanillaSwap.fairRate](https://www.quantlib.org/reference/class_quant_lib_1_1_vanilla_swap.html){:target="_blank"}
- library | Referenced against rateslib's [IRS.rate](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.IRS.html#rateslib.instruments.IRS.rate){:target="_blank"}
- library | Shares similar logic as FinancePy's [IborSwap.swap_rate](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/rates/ibor_swap.py#L280){:target="_blank"}

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities (tenors) of the
swaps, in years or as labels such as '10Y'. Defaults to None, 1, 2, 3, 5, 7, 10,
15, 20 and 30 years.
- <u>country (str, optional):</u> The country or currency area of the curve, as EIOPA
(for the EIOPA curve) or the government bond yield curve (for the government
curve) names it. Defaults to "United States".
- <u>curve (str, optional):</u> The discount curve. Options are: "eiopa" (EIOPA's risk-free rate term structure of
the last month end on or before the date), "government" (the zero-coupon curve of the government bond
yield curve of the date, see the zero coupon curve). Defaults to "eiopa".
- <u>fixed_frequency (int, optional):</u> The number of fixed payments per year. Defaults to
1 (annual, as euro and US dollar overnight index swaps pay).
- <u>forward_start (float &#124; str, optional):</u> The start of the swaps, in years or as a
label such as '1Y', for forward starting swaps. Defaults to 0, swaps that start
today.
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD). Defaults to None,
the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Swap Rate (decimal, compounded fixed_frequency times a year) and
the Annuity (years, per unit of notional) by maturity in years.

**Notes:**

- EIOPA's curves start at 1 year, so a shorter maturity discounts at the 1-year zero
rate; beyond the last liquid point (20 years for the euro, 50 for the US dollar)
they converge to the ultimate forward rate, a regulatory assumption rather than a
market price.
- A single curve leaves out the basis between the overnight and the term rates
(SOFR against term SOFR, €STR against Euribor), so these are the rates of swaps on
the curve's own rate.
- The number of fixed payments a year m is `fixed_frequency`.
- To value a swap of your own, with a fixed rate, a current fixing and its DV01, use
`swap_model.get_swap_value`.
- The default curve of the swap rate is EIOPA's risk-free rate term structure, which EIOPA derives from the swap
rates of each currency (for the euro, swap rates minus a credit risk adjustment) and publishes at each month
end. The government curve is the zero-coupon curve of the government bond yield curve of the day, whose par
rates are those of government bonds rather than swaps.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-10-01', end_date='2026-11-20')

fixedincome.get_swap_rate(maturities=[1, 2, 5, 10, 30], country='Euro Area')
```

Which returns:

|   Maturity |   Swap Rate |   Annuity |
|-----------:|------------:|----------:|
|          1 |      0.0314 |    0.9696 |
|          2 |      0.0327 |    1.9072 |
|          5 |      0.0329 |    4.5437 |
|         10 |      0.0334 |    8.3984 |
|         30 |      0.0332 |   18.7673 |

---

## get_constant_maturity_swap
Calculate the fair terms of constant maturity swaps (CMS), whose floating leg pays a long swap rate such as the 10-year rate on every payment date: the average rate that leg pays, the convexity adjustment in it and its spread over the normal floating rate.

The floating leg of an ordinary swap pays the short rate of each period. The CMS leg pays the par swap rate of a fixed tenor instead, as it stands at the start of the period. As the tenor never ages, it keeps a steady exposure to long rates, which is why insurers and structured notes use it.

The expected payment is above the forward swap rate. The swap rate is an average over the life of a swap, whereas the CMS pays it at once, and a payment is worth more in units of the swap's annuity when rates have risen. This convexity adjustment is calculated with the replication of Hagan (2003), which values the payment with swaptions of every strike.

The formula is as follows:

$$
\text{Annuity} = \sum_{i=1}^{N} \tau_{i} \cdot P(t_{i})
$$

$$
\text{Unadjusted Rate} = \frac{\sum_{i=1}^{N} \tau_{i} \cdot P(t_{i}) \cdot S(t_{i-1})}{\text{Annuity}}
$$

$$
\text{CMS Rate} = \frac{\sum_{i=1}^{N} \tau_{i} \cdot P(t_{i}) \cdot \text{CMS}(t_{i-1})}{\text{Annuity}}
$$

$$
\text{Convexity Adjustment} = \text{CMS Rate} - \text{Unadjusted Rate}
$$

$$
\text{Floating Spread} = \text{CMS Rate} - \frac{1 - P(t_{N})}{\text{Annuity}}
$$

$$
\text{CMS}_{t} = S_{t} + \mathbb{E}\left[(S - S_{t}) \cdot \left(\frac{G(S)}{G(S_{t})} - 1\right)\right]
$$

Where P(t) is the discount factor of the curve, $$t_{1}$$ to $$t_{N}$$ the payment dates, $$\tau_{i}$$ the accrual of a period, S(t) the forward swap rate of the tenor from t, E the expectation over the swap rate S on its fixing date in the annuity measure and G(S) the value of the payment per unit of annuity when both are discounted at the swap rate (Hagan's standard model).

Read the CMS Rate as the fixed rate to exchange for the CMS leg, and the Floating Spread as the margin the receiver of the CMS leg adds to the floating rate they pay. The spread is positive on a rising curve, as long rates are above short ones, and negative on an inverted one. The Convexity Adjustment grows with the maturity of the CMS, the tenor of its rate and the square of the volatility; leaving it out undervalues the CMS leg.

**Also known as:** CMS, CMS rate, CMS spread, CMS convexity adjustment, constant maturity swap rate.

**References:**

- paper | Hagan, P.S. (2003). "Convexity Conundrums: Pricing CMS Swaps, Caps, and Floors." Wilmott Magazine, March 2003, 38-45.
- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 34.
- library | Referenced against QuantLib's [NumericHaganPricer](https://www.quantlib.org/reference/class_quant_lib_1_1_numeric_hagan_pricer.html){:target="_blank"}
- library | Referenced against QuantLib's [CmsLeg](https://www.quantlib.org/reference/class_quant_lib_1_1_cms_leg.html){:target="_blank"}

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The lengths of the constant
maturity swaps, in years or as labels such as '5Y'. Defaults to None, 1, 2, 3, 5,
7 and 10 years.
- <u>swap_tenor (float &#124; str, optional):</u> The tenor of the swap rate the CMS leg pays, in
years or as a label such as '10Y'. Defaults to 10.
- <u>volatility (float &#124; None, optional):</u> The annualized volatility of the swap rate, on
the basis of `volatility_type`. Defaults to None, the historical normal volatility
of the government bond yield of the same tenor between the start date and the date.
- <u>volatility_type (str, optional):</u> The kind of volatility. Options are: "normal" (an absolute volatility,
0.01 is 100 basis points a year), "lognormal" (relative to the rate, 0.25 is 25%). Defaults to
"normal".
- <u>shift (float, optional):</u> The displacement added to the rates of a lognormal volatility,
for rates near or below zero. Defaults to 0.
- <u>country (str, optional):</u> The country or currency area of the curve, as EIOPA
(for the EIOPA curve) or the government bond yield curve (for the government
curve) names it. Defaults to "United States".
- <u>curve (str, optional):</u> The discount curve. Options are: "eiopa" (EIOPA's risk-free rate term structure of
the last month end on or before the date), "government" (the zero-coupon curve of the government bond
yield curve of the date, see the zero coupon curve). Defaults to "eiopa".
- <u>payment_frequency (int, optional):</u> The number of CMS payments per year. Defaults to
4 (quarterly).
- <u>fixed_frequency (int, optional):</u> The number of fixed payments per year of the swap
whose rate is paid. Defaults to 1 (annual).
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD). Defaults to None,
the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: The Unadjusted Rate, Convexity Adjustment, CMS Rate, Floating Spread
and the Volatility used (decimals), by maturity in years.

**Notes:**

- One volatility is used for every fixing and strike, whereas swaption markets quote one
per expiry, tenor and strike. The historical default says what rates did, not what
swaptions cost; give the quoted volatility to match a market price.
- The historical volatility is that of a government bond yield, as the EIOPA curve is
published once a month only.
- The first payment is fixed today and has no convexity adjustment.
- The curve has to reach the length of the swap plus the tenor of its rate; beyond its last maturity the
last zero rate is held flat.
- On a single curve the floating rate is that of the curve itself, without a basis
between the overnight and the term rates.
- EIOPA's curves converge to the ultimate forward rate beyond their last liquid point (20
years for the euro), which forward rates of a long tenor reach.
- For a volatility smile, a single payment or a cap or floor on the CMS rate, use
`cms_model.get_cms_rate` and `cms_model.get_cms_cap_floor`.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2025-11-20', end_date='2026-11-20')

fixedincome.get_constant_maturity_swap(swap_tenor='10Y')
```

Which returns:

|   Maturity |   Unadjusted Rate |   Convexity Adjustment |   CMS Rate |   Floating Spread |   Volatility |
|-----------:|------------------:|-----------------------:|-----------:|------------------:|-------------:|
|          1 |            0.0456 |                 0.0001 |     0.0457 |            0.0027 |       0.0072 |
|          2 |            0.0458 |                 0.0002 |     0.0461 |            0.0023 |       0.0072 |
|          3 |            0.0461 |                 0.0003 |     0.0464 |            0.0026 |       0.0072 |
|          5 |            0.0466 |                 0.0006 |     0.0472 |            0.0035 |       0.0072 |
|          7 |            0.0472 |                 0.0008 |     0.048  |            0.004  |       0.0072 |
|         10 |            0.0479 |                 0.0011 |     0.049  |            0.0043 |       0.0072 |

---

## get_traded_swap_rates
Calculate the rates swaps traded at on a day, per maturity: the median fixed rate of the new overnight index swaps in DTCC's public trade reports, with their number and notional.

US rules require swap trades to be reported to a swap data repository, which publishes each of them without the parties' names. DTCC's repository offers one file of interest rate swaps a day, without an API key. Taking the spot swaps of whole years on the overnight rate of a currency gives a swap curve built from trades rather than quotes.

The formula is as follows:

$$
\text{Traded Rate} = \text{Median}(\text{Rate}_{i})
$$

Where $$\text{Rate}_{i}$$ is the fixed rate of swap i, over the new swaps of one maturity in whole years that float on the overnight rate of the currency, start within seven days of their trade date, have no spread on the floating rate, no upfront payment, no non-standard terms and are not part of a package.

Read the Traded Rate as the middle of the rates paid for that maturity during the day, and the Trades as how much it rests on: a maturity with a handful of trades can be far from the market, and trades of a whole day include the movement of rates within it.

**Also known as:** swap data repository, SDR, traded swap curve, OIS trades.

**References:**

- paper | [Commodity Futures Trading Commission, 17 CFR Part 43, Real-Time Public Reporting of Swap Transaction and Pricing Data](https://www.ecfr.gov/current/title-17/chapter-I/part-43){:target="_blank"}
- paper | DTCC Public Price Dissemination: [https://pddata.dtcc.com/ppd/](https://pddata.dtcc.com/ppd/){:target="_blank"}

**Args:**

- <u>maturities (float &#124; str &#124; list &#124; None, optional):</u> The maturities in years or as
labels such as '10Y'. Defaults to None, 1, 2, 3, 5, 7, 10, 15, 20 and 30 years.
- <u>currency (str, optional):</u> The currency of the swaps. Options are: "USD" (SOFR),
"EUR" (euro short-term rate), "GBP" (SONIA), "JPY" (TONA), "CHF" (SARON), "CAD"
(CORRA), "AUD" (AONIA). Defaults to "USD".
- <u>date (str &#124; None, optional):</u> The trade date (YYYY-MM-DD). A day without published
trades takes the latest one before it, within a week; a day DTCC cannot be
reached for returns nothing. Defaults to None, the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per maturity in years the Trade Date, the Traded Rate (decimal, as
quoted on the fixed leg), the number of Trades and their Notional in the currency.

**Notes:**

- Only trades reported under US rules are in the file, which covers part of the market
in other currencies.
- The notional of a large trade is published as a capped amount, so the Notional is a
lower bound.
- DTCC keeps a limited history of these files, so older days return nothing.
- The file of a day is published once the day is over.
- Cancellations and corrections published in the file of the day are applied; later ones,
and changes to the terms of a trade, are not.
- An amortising swap counts with its starting notional.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome()

fixedincome.get_traded_swap_rates(date='2026-12-23')
```

Which returns:

|   Maturity | Trade Date   |   Traded Rate |   Trades |   Notional |
|-----------:|:-------------|--------------:|---------:|-----------:|
|          1 | 2026-12-23   |        0.0473 |       54 | 3977470000 |
|          2 | 2026-12-23   |        0.0472 |       40 | 2170100000 |
|          3 | 2026-12-23   |        0.0466 |       36 | 1496390000 |
|          5 | 2026-12-23   |        0.0459 |       47 | 1344300000 |
|          7 | 2026-12-23   |        0.0459 |       15 |  397680000 |
|         10 | 2026-12-23   |        0.0466 |      100 | 2203500000 |
|         15 | 2026-12-23   |        0.0478 |        7 |   66000000 |
|         20 | 2026-12-23   |        0.0485 |       11 |   63400000 |
|         30 | 2026-12-23   |        0.0479 |       27 |  313300000 |

---

## get_forward_rate_agreement
Calculate the rates of forward rate agreements (FRAs) from a zero-coupon curve: the simple interest rate, fixed today, of a loan that starts and ends at future dates.

A forward rate agreement (FRA) fixes today the simple interest rate of a loan that starts and ends at future dates. A "3x6" FRA covers the three months that start three months from now. At no arbitrage the FRA rate is the simple forward rate implied by the discount factors of the two dates (Hull, 2022, Options, Futures and Other Derivatives, ch. 4.7). A FRA that pays a fixed rate K and receives the floating rate is worth Notional * tau * (FRA Rate - K) * P(End).

The formula for the FRA rate is as follows:

$$
\tau = \frac{(\text{End} - \text{Start}) \cdot 365}{\text{Days in Year}}
$$

$$
\text{FRA Rate} = \frac{\frac{P(\text{Start})}{P(\text{End})} - 1}{\tau}
$$

Where $$P_{t} = (1 + r_{t})^{-t}$$ is the discount factor of the annually compounded zero rate $$r_{t}$$ of the curve, interpolated linearly between its maturities, the times are years (a month is a twelfth of a year) and Days in Year is 360 on ACT/360, the money market day count of US dollar and euro rates, or 365 on ACT/365. The FRA rate is simple interest on that day count.

Read the FRA rate as the simple rate fixed today for the period, which is the rate the loan would pay: the agreement settles the difference between it and the floating rate at the start. A rate above the current short rate means the curve rises over that period, and it is simple interest on the day count, so compare it with other simple rates on the same count and not with an annual yield.

**Also known as:** FRA.

**References:**

- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 4.
- library | Referenced against QuantLib's [ForwardRateAgreement](https://www.quantlib.org/reference/class_quant_lib_1_1_forward_rate_agreement.html){:target="_blank"}
- library | Shares similar logic as FinancePy's [IborFRA](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/rates/ibor_fra.py#L23){:target="_blank"}
- library | Shares similar logic as rateslib's [FRA](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.FRA.html){:target="_blank"}

**Args:**

- <u>fras (str &#124; list[str] &#124; None, optional):</u> The FRAs as "start x end" in months, as a
list or comma-separated, e.g. "3x6,6x12". Defaults to None, 1x4, 3x6, 6x9, 6x12,
9x12, 12x18 and 12x24.
- <u>country (str, optional):</u> The country or currency area of the curve, see
the government bond yield curve (or EIOPA's names for the EIOPA curve).
Defaults to "United States".
- <u>curve (str, optional):</u> The discount curve. Options are: "eiopa" (EIOPA's risk-free rate term structure of
the last month end on or before the date), "government" (the zero-coupon curve of the government bond
yield curve of the date, see the zero coupon curve). Defaults to "government".
- <u>day_count (str, optional):</u> The day count of the FRA rate. Options are: "act/360" (actual/360), "act/365"
(actual/365). Defaults to "act/360".
- <u>date (str &#124; None, optional):</u> The day of the curve (YYYY-MM-DD). Defaults to None,
the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results
to. Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per FRA the Start and End (years) and the FRA Rate (decimal, simple
interest on the day count).

**Notes:**

- Government bill and bond yields differ from the interbank and overnight rates FRAs
are settled on (the swap spread), so on the government curve these are risk-free
forward rates rather than market FRA quotes.
- The government zero-coupon curve is calculated as in the zero coupon curve.
- The value of a FRA of your own follows from `forward_model.get_forward_rate_agreement`.
- The default curve of the FRA rate is the zero-coupon curve of the government bond yield curve of the day, whose
bills price the first months. The EIOPA curve is EIOPA's swap-based risk-free rate term structure of the last
month end, which starts at 1 year.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-11-01', end_date='2026-11-20')

fixedincome.get_forward_rate_agreement()
```

Which returns:

| FRA   |   Start |    End |   FRA Rate |
|:------|--------:|-------:|-----------:|
| 1x4   |  0.0833 | 0.3333 |     0.0429 |
| 3x6   |  0.25   | 0.5    |     0.0433 |
| 6x9   |  0.5    | 0.75   |     0.0449 |
| 6x12  |  0.5    | 1      |     0.0458 |
| 9x12  |  0.75   | 1      |     0.0461 |
| 12x18 |  1      | 1.5    |     0.0463 |
| 12x24 |  1      | 2      |     0.0475 |

---

## get_asset_swap_spread
Calculate the par and the market value asset swap spreads of US dollar corporate bonds over the swap curve: the spread over the floating rate at which a swap that pays away the bond's coupons turns the bond into a floating rate asset worth what the investor pays.

An asset swap combines a bond with a swap that pays away the bond's coupons, turning the bond into a floating rate asset. The asset swap spread is the spread over the floating rate at which that package is worth what the investor pays. It measures a bond's credit and liquidity against swaps rather than against government bonds, as banks that fund at floating rates see it (O'Kane, 2000, "Introduction to Asset Swaps", Lehman Brothers; Tuckman and Serrat, 2022, Fixed Income Securities, ch. 18).

The formula for the asset swap spreads is as follows:

$$
\text{Curve Price} = 100 \cdot \left(\sum \left(\frac{c}{2} \cdot P(t_{i})\right) + P(t_{n})\right)
$$

$$
\text{Annuity} = \sum \left(\delta_{j} \cdot P(s_{j})\right)
$$

$$
\text{Par Asset Swap Spread} = \frac{\text{Curve Price} - \text{Dirty Price}}{100 \cdot \text{Annuity}}
$$

$$
\text{Market Value Asset Swap Spread} = \frac{\text{Curve Price} - \text{Dirty Price}}{\text{Dirty Price} \cdot \text{Annuity}}
$$

Where the Curve Price is the dirty price of the bond on the swap curve, the annuity sums over the floating payment dates $$s_{j}$$, $$P_{t} = (1 + r_{t})^{-t}$$ is the discount factor of the annually compounded US dollar zero rate $$r_{t}$$ of the curve on the bond's Price Date, c the coupon rate, $$t_{i}$$ the semi-annual coupon dates counted back from maturity in years on the 30/360 Bond Basis, $$\text{Dirty Price} = \text{Price} + \text{Accrued Interest}$$ per 100 of par, and $$\delta_{j} = \frac{1}{m}$$ the accrual of the floating periods from the Price Date to maturity (a short first period), with m the number of floating payments a year. The spreads are simple annual rates on the floating leg.

Read the spread as the extra over the floating rate that the bond pays on top of the swap curve, so a higher value means the bond is cheap against swaps. The par spread assumes the investor pays par, so for a bond priced away from par the two versions differ, and the market value spread moves with the price. Compare the asset swap spread with the I-spread of the same bond to see how much the choice of price convention and curve moves the answer.

**Also known as:** ASW, asset swap spread, par-par asset swap, proceeds asset swap, market value asset swap.

**References:**

- paper | O'Kane, D. (2000). "Introduction to Asset Swaps." Lehman Brothers, Analytical Research Series.
- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- library | Referenced against QuantLib's [AssetSwap.fairSpread](https://www.quantlib.org/reference/class_quant_lib_1_1_asset_swap.html){:target="_blank"}

**Args:**

- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds whose issuer contains this
text (case-insensitive), e.g. "APPLE", or any of several. Defaults to None,
every issuer.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds with these ISINs or
CUSIPs, as a list or a comma-separated string. Defaults to None, every bond.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the bonds maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the bonds maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to read the bonds from (see
the bond universe). Defaults to None, LQD, IGSB and USHY.
- <u>curve (str, optional):</u> The swap curve. Options are: "eiopa" (EIOPA's US dollar risk-free rate term
structure), "government" (the Treasury zero-coupon curve). Defaults to "eiopa".
- <u>float_frequency (int, optional):</u> The number of floating payments per year of the
swap. Defaults to 4 (quarterly).
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond, indexed by ISIN, with the Issuer, Coupon (decimal),
Maturity, Price (clean, per 100 of par), the Par Asset Swap Spread and Market Value
Asset Swap Spread (decimals) and the Price Date.

**Notes:**

- EIOPA publishes its curve at each month end, so the curve can be up to a month and
a half older than the bond prices; the government curve is that of the same day.
- The bonds and their prices come from the bond universe; a callable bond is
treated as a bullet bond to maturity.
- Requires a FinancialModelingPrep API key for the holdings.
- The coupon dates and the 30/360 Bond Basis are those with which the bond universe prices the bonds, and the
number of floating payments a year m is `float_frequency`.
- For a bond and curve of your own, use `swap_model.get_asset_swap_spread`.
- In a par asset swap the investor pays par for the bond and the swap together, and the swap settles the
difference between par and the bond's price; in a market value asset swap the investor pays the bond's price
and the floating leg runs on that amount.
- The default curve is EIOPA's US dollar risk-free rate term structure, which EIOPA derives from US dollar swap
rates, of the last month end on or before each bond's Price Date. The government curve is the Treasury
zero-coupon curve of the Price Date instead, which gives the asset swap spread over Treasuries.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date='2026-11-20', api_key="FINANCIAL_MODELING_PREP_KEY")

spreads = fixedincome.get_asset_swap_spread(issuer="APPLE INC")

spreads[["Coupon", "Maturity", "Price", "Par Asset Swap Spread", "Market Value Asset Swap Spread"]].head()
```

Which returns:

| ISIN         |   Coupon | Maturity   |   Price |   Par Asset Swap Spread |   Market Value Asset Swap Spread |
|:-------------|---------:|:-----------|--------:|------------------------:|---------------------------------:|
| US037833EC07 |   0.012  | 2028-02-08 |   95.85 |                  0.0039 |                           0.0041 |
| US037833ET32 |   0.04   | 2028-05-10 |   98.9  |                  0.0042 |                           0.0042 |
| US037833EY27 |   0.04   | 2028-05-12 |   98.87 |                  0.0043 |                           0.0044 |
| US037833EH93 |   0.014  | 2028-08-05 |   94.55 |                  0.0036 |                           0.0038 |
| US037833FD70 |   0.0465 | 2028-11-09 |   99.74 |                  0.0039 |                           0.0039 |

---

## get_i_spread
Calculate the I-spread (interpolated spread) of US dollar corporate bonds: the yield to maturity over the par swap rate of the bond's maturity.

The I-spread (interpolated spread) is the yield to maturity of a bond over the par swap rate of the same maturity. It compares a bond with the swap curve the way the G-spread compares it with Treasuries (Tuckman and Serrat, 2022, Fixed Income Securities, ch. 18), and the difference between the two is the swap spread at the bond's maturity.

The formula for the I-spread is as follows:

$$
\text{I-Spread} = \text{Yield to Maturity} - \text{Swap Rate}(T)
$$

Where the Yield to Maturity is a nominal annual rate compounded twice a year and Swap $$\text{Rate}(T)$$ the par swap rate for the bond's years to maturity T on the 30/360 Bond Basis, with semi-annual fixed payments so that both rates are compounded alike (a short first period when T is not a whole number of half years). The swap rate is priced on the annually compounded US dollar zero curve of the bond's Price Date.

**Also known as:** interpolated spread, I-spread, spread over swaps, swap spread of a bond.

Read the I-spread as the yield a bond pays over the swap rate of its own maturity: a wider value means more compensation for credit and liquidity against swaps, and a bond yielding less than its swap rate has a negative spread. The spread compares a yield with a swap rate, so a move in the swap curve changes it even when the bond's price is unchanged, and the comparison is only fair on the same curve date.

**References:**

- paper | Tuckman, B. and Serrat, A. (2022). "Fixed Income Securities: Tools for Today's Markets." Wiley, 4th edition.
- library | Referenced against QuantLib's [VanillaSwap.fairRate](https://www.quantlib.org/reference/class_quant_lib_1_1_vanilla_swap.html){:target="_blank"}
- library | Referenced against QuantLib's [DiscountingSwapEngine](https://www.quantlib.org/reference/class_quant_lib_1_1_discounting_swap_engine.html){:target="_blank"}
- library | Referenced against rateslib's [IRS.rate](https://rateslib.com/py/en/3.0.x/api/rateslib.instruments.IRS.html#rateslib.instruments.IRS.rate){:target="_blank"}
- library | Shares similar logic as FinancePy's [IborSwap.swap_rate](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/rates/ibor_swap.py#L280){:target="_blank"}
- source | FinancialModelingPrep, [ETF & Fund Holdings](https://site.financialmodelingprep.com/developer/docs/stable/holdings){:target="_blank"} (etf/holdings)
- source | U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve){:target="_blank"} (par-yield-curve-rates)
- source | EIOPA, [Risk-free interest rate term structures](https://www.eiopa.europa.eu/tools-and-data/risk-free-interest-rate-term-structures_en){:target="_blank"} (EIOPA_RFR_YYYYMMDD_Term_Structures)

**Args:**

- <u>issuer (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds whose issuer contains this
text (case-insensitive), e.g. "APPLE", or any of several. Defaults to None,
every issuer.
- <u>bonds (list[str] &#124; str &#124; None, optional):</u> Keeps the bonds with these ISINs or
CUSIPs, as a list or a comma-separated string. Defaults to None, every bond.
- <u>maturity_start (str &#124; None, optional):</u> Keeps the bonds maturing on or after this
date (YYYY-MM-DD). Defaults to None.
- <u>maturity_end (str &#124; None, optional):</u> Keeps the bonds maturing on or before this
date (YYYY-MM-DD). Defaults to None.
- <u>etfs (list[str] &#124; str &#124; None, optional):</u> The bond ETFs to read the bonds from (see
the bond universe). Defaults to None, LQD, IGSB and USHY.
- <u>curve (str, optional):</u> The swap curve. Options are: "eiopa" (EIOPA's US dollar risk-free rate term
structure), "government" (the Treasury zero-coupon curve). Defaults to "eiopa".
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: One row per bond, indexed by ISIN, with the Issuer, Coupon (decimal),
Maturity, the Yield to Maturity, Swap Rate, I-Spread and G-Spread (decimals) and
the Price Date.

**Notes:**

- EIOPA publishes its curve at each month end, so the curve can be up to a month and
a half older than the bond prices; the government curve is that of the same day.
- The yield is to maturity: a callable bond priced above its call price yields less
to its call date.
- Requires a FinancialModelingPrep API key for the holdings.
- The Yield to Maturity comes from the bond universe and the Swap $$\text{Rate}(T)$$ from the swap rate.
- For a bond and curve of your own, use `swap_model.get_i_spread`.
- The default curve of the I-spread is EIOPA's US dollar risk-free rate term structure, which EIOPA derives from
US dollar swap rates, of the last month end on or before each bond's Price Date. The government curve is the
Treasury zero-coupon curve, which makes the I-spread a spread over the Treasury par curve, close to the
G-Spread.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(end_date='2026-11-20', api_key="FINANCIAL_MODELING_PREP_KEY")

spreads = fixedincome.get_i_spread(issuer="APPLE INC")

spreads[["Coupon", "Maturity", "Yield to Maturity", "Swap Rate", "I-Spread", "G-Spread"]].head()
```

Which returns:

| ISIN         |   Coupon | Maturity   |   Yield to Maturity |   Swap Rate |   I-Spread |   G-Spread |
|:-------------|---------:|:-----------|--------------------:|------------:|-----------:|-----------:|
| US037833EC07 |   0.012  | 2028-02-08 |              0.0475 |      0.0434 |     0.0041 |     0.0021 |
| US037833ET32 |   0.04   | 2028-05-10 |              0.0478 |      0.0436 |     0.0042 |     0.0022 |
| US037833EY27 |   0.04   | 2028-05-12 |              0.048  |      0.0436 |     0.0044 |     0.0023 |
| US037833EH93 |   0.014  | 2028-08-05 |              0.0476 |      0.0437 |     0.0038 |     0.0016 |
| US037833FD70 |   0.0465 | 2028-11-09 |              0.0479 |      0.044  |     0.0039 |     0.0016 |

---

## get_fx_forward_rates
Calculate FX forward rates by covered interest parity: the exchange rate, agreed today, at which currencies are exchanged at a future date.

An FX forward rate is the exchange rate, agreed today, at which two currencies are exchanged at a future date. Exchanging today and depositing abroad, or depositing at home and exchanging forward, must give the same: this is covered interest parity. The forward rate is therefore the spot rate carried at the difference between the two currencies' interest rates, and the currency with the higher rate trades at a forward discount (Hull, 2022, Options, Futures and Other Derivatives, ch. 5.10).

The formula for the FX forward rate is as follows:

$$
\text{Forward Rate} = \text{Spot Rate} \cdot \left(\frac{1 + r_{\text{country}}(T)}{1 + r_{\text{base}}(T)}\right)^{T}
$$

$$
\text{Forward Points} = (\text{Forward Rate} - \text{Spot Rate}) \cdot 10000
$$

Where the Spot Rate is in units of the country's currency per unit of the base country's currency, and $$r_{\text{country}}(T)$$ and $$r_{\text{base}}(T)$$ are the annually compounded zero rates of the two currencies at the tenor T in years (a month is a twelfth of a year).

A forward below the spot means the country's rates are below the base country's, so its currency is at a forward premium, and a forward above the spot means the reverse. The forward points carry that interest rate gap over the tenor. The rates here are covered interest parity values, not traded forwards, so a traded forward that departs from them by more than the costs of trading is a deviation of the kind the literature documents (Du, Tepper and Verdelhan, 2018), not a profit.

**Also known as:** FX forward, currency forward, forward exchange rate, forward points, swap points, covered interest parity, outright forward.

**References:**

- paper | Hull, J.C. (2022). "Options, Futures, and Other Derivatives." Pearson, 11th edition, chapter 5.
- paper | Du, W., Tepper, A. and Verdelhan, A. (2018). "Deviations from Covered Interest Rate Parity." The Journal of Finance, 73(3), 915-957.
- library | Referenced against rateslib's [forward_fx](https://rateslib.com/py/en/3.0.x/api/rateslib.fx.forward_fx.html){:target="_blank"}
- library | Shares similar logic as QuantLib's [FxForward](https://www.quantlib.org/reference/class_quant_lib_1_1_fx_forward.html){:target="_blank"}
- library | Shares similar logic as FinancePy's [FXForward](https://github.com/domokane/FinancePy/blob/V1.1.2/financepy/products/fx/fx_forward.py#L20){:target="_blank"}

**Args:**

- <u>countries (list[str] &#124; str &#124; None, optional):</u> The countries or currency areas whose
currency is quoted, as EIOPA and the BIS name them (e.g. "Euro Area", "Japan").
Defaults to None, the Euro Area, the United Kingdom, Japan, Switzerland, Canada
and Australia.
- <u>base_country (str, optional):</u> The country of the base currency, one unit of which
the rates are quoted against. Defaults to "United States".
- <u>tenors (float &#124; str &#124; list &#124; None, optional):</u> The tenors, in years or as labels such
as '3M' or '5Y'. Defaults to None, 1, 3 and 6 months and 1, 2, 5 and 10 years.
- <u>curve (str, optional):</u> The discount curves. Options are: "eiopa" (EIOPA's risk-free rate term structures of
the last month end on or before the date), "government" (the zero-coupon curves of the government bond
yield curves of the date). Defaults to "eiopa".
- <u>points (bool, optional):</u> Whether to return the forward points, (Forward Rate - Spot
Rate) * 10,000, instead of the forward rates. Defaults to False.
- <u>date (str &#124; None, optional):</u> The day (YYYY-MM-DD). Defaults to None, the end date.
- <u>rounding (int &#124; None, optional):</u> The number of decimals to round the results to.
Defaults to None, which uses the rounding of the class.
- <u>show_columns (str &#124; list[str] &#124; None):</u> The columns to keep, a name or a list of names, matched
on every column level, or the rows when no column has those names (such as the line
items of a financial statement). Names that do not exist are logged, and when none
exist the result is returned in full. Defaults to None, which keeps every column.

**Returns:**

pd.DataFrame: Per country the Spot Rate and the forward rate (or the forward points)
of each tenor, in units of the country's currency per unit of the base currency.

**Notes:**

- The market quotes forward points of yen pairs per 100 rather than 10,000; the points
here are per 10,000 for every pair.
- The spot rate is the BIS rate of the day, while EIOPA's curves are those of the last
month end; the government curves are those of the same day.
- Covered interest parity leaves out the cross-currency basis, which Du, Tepper and
Verdelhan (2018) find moves US dollar forwards away from the parity rate.
- The spot rate is that of the last day with a rate on or before the date.
- The government zero-coupon curves are calculated as in the zero coupon curve.
- The value of a forward you hold follows from `forward_model.get_fx_forward_rate`.
- The spot rates of the FX forwards are the daily exchange rates against the US dollar the Bank for International
Settlements compiles. The default curves are EIOPA's risk-free rate term structures, which EIOPA derives from
the swap rates of each currency and publishes at each month end for the euro and about 20 other currencies; they
start at 1 year, so a shorter tenor uses the 1-year zero rate. The government curves are the zero-coupon curves
of the government bond yield curves of the date, whose bills price the first months, for the countries that have
one.

**As an example:**

```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date='2026-11-01', end_date='2026-11-20')

fixedincome.get_fx_forward_rates()
```

Which returns:

| Country        |   Spot Rate |       1M |       3M |       6M |       1Y |       2Y |       5Y |      10Y |
|:---------------|------------:|---------:|---------:|---------:|---------:|---------:|---------:|---------:|
| Euro Area      |      0.91   |   0.9091 |   0.9073 |   0.9046 |   0.8993 |   0.8896 |   0.8609 |   0.8101 |
| United Kingdom |      0.7581 |   0.7582 |   0.7584 |   0.7587 |   0.7593 |   0.7621 |   0.7694 |   0.7826 |
| Japan          |    159.296  | 158.945  | 158.247  | 157.205  | 155.141  | 151.547  | 143.133  | 133.421  |
| Switzerland    |      0.8402 |   0.8373 |   0.8315 |   0.8229 |   0.806  |   0.7752 |   0.6944 |   0.5763 |
| Canada         |      1.4291 |   1.4275 |   1.4243 |   1.4196 |   1.4103 |   1.3957 |   1.3589 |   1.3098 |
| Australia      |      1.4848 |   1.4857 |   1.4875 |   1.4903 |   1.4958 |   1.5011 |   1.5256 |   1.5828 |

---

