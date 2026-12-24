"""The charts of /articles/interest-rates-house-prices.

Writes assets/data/article-charts/interest-rates-house-prices.json and nothing else. Everything comes through the
Finance Toolkit:

- Freddie Mac's weekly 30-year fixed mortgage rate via FRED (`Economics.get_mortgage_rate_30_year`);
- the OECD's house price indices, nominal and real (deflated by the consumers' expenditure deflator), quarterly,
  2015 = 100 (`Economics.get_house_prices`);
- the OECD's long-term interest rates, monthly, mostly 10-year government bond yields
  (`Economics.get_long_term_interest_rate`);
- the FHFA's National Mortgage Database: the average rate on outstanding US mortgages
  (`Economics.get_outstanding_mortgage_rates`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/interest-rates-house-prices.py

A year's rate change is the fourth-quarter average of the long-term rate minus that of the year before. The house
price change in the same year runs from one fourth quarter to the next, and the change in the following year from
that fourth quarter to the next one. Country-years run from 1971 to 2024 (so the following year ends in 2025).
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "interest-rates-house-prices"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
COUNTRIES = [
    "United States", "United Kingdom", "Germany", "France", "Netherlands", "Canada", "Australia", "Japan", "Sweden",
    "Spain", "Italy", "Denmark", "Norway", "Switzerland", "New Zealand", "Belgium", "Ireland",
]
SOURCE_US = "Freddie Mac, Primary Mortgage Market Survey (via FRED); OECD, house price indices; data to 31 December 2025"
SOURCE_OECD = "OECD, house price indices and long-term interest rates; data to 31 December 2025"
SOURCE_LOCK = "OECD, house price indices; Freddie Mac, Primary Mortgage Market Survey (via FRED); FHFA, National Mortgage Database; data to 31 December 2025"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics

    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY"))
    mortgage = economics.get_mortgage_rate_30_year()["United States"].astype(float)
    real = economics.get_house_prices(countries=COUNTRIES, quarterly=True, inflation_adjusted=True).astype(float)
    nominal = economics.get_house_prices(countries=COUNTRIES, quarterly=True).astype(float)
    long_rate = economics.get_long_term_interest_rate(countries=COUNTRIES).astype(float)
    outstanding = economics.get_outstanding_mortgage_rates().astype(float)
    return mortgage, real.loc[:"2025Q4"], nominal.loc[:"2025Q4"], long_rate.loc[:"2025-12"], outstanding.loc[:"2025Q4"]


def fourth_quarter(frame):
    q4 = frame[frame.index.quarter == 4].copy()
    q4.index = q4.index.year
    return q4


def panel(long_rate, real, nominal):
    quarterly = long_rate.groupby(long_rate.index.asfreq("Q")).mean()
    rate = fourth_quarter(quarterly)
    real4, nominal4 = fourth_quarter(real), fourth_quarter(nominal)
    rows = []
    for country in COUNTRIES:
        frame = pd.DataFrame({
            "change": rate[country].diff(),
            "same": real4[country].pct_change(),
            "next": real4[country].pct_change().shift(-1),
            "same_nominal": nominal4[country].pct_change(),
            "next_nominal": nominal4[country].pct_change().shift(-1),
        }).loc[1971:2024].dropna()
        frame["country"] = country
        frame["year"] = frame.index
        rows.append(frame)
    data = pd.concat(rows, ignore_index=True)
    data["rose"] = data["change"] > 0
    return data, rate, real4


def clustered_t(data, column="next"):
    import statsmodels.api as sm

    x = sm.add_constant(data["rose"].astype(float))
    fit = sm.OLS(data[column], x).fit(cov_type="cluster", cov_kwds={"groups": data["year"]})
    return fit.params.iloc[1], fit.tvalues.iloc[1]


def main():
    mortgage, real, nominal, long_rate, outstanding = load()
    charts = {}

    # 1. United States: the 30-year mortgage rate and real house prices
    mq = mortgage.groupby(mortgage.index.asfreq("Q")).mean().loc["1971Q2":"2025Q4"]
    us = real["United States"].loc["1971Q2":"2025Q4"]
    quarters = [str(q) for q in us.index]
    mq = mq.reindex(us.index)
    charts["irh-us"] = {
        "type": "tabs",
        "title": "US mortgage rates and real house prices",
        "source": SOURCE_US,
        "tabs": [
            {
                "label": "30-year mortgage rate",
                "type": "line",
                "title": "30-year fixed mortgage rate, United States",
                "subtitle": "Quarterly average of weekly rates, second quarter of 1971 to fourth quarter of 2025",
                "format": "percent",
                "x": quarters,
                "series": [{"name": "30-year mortgage rate", "data": [r(v) for v in mq]}],
                "markers": [{"x": "1981Q4", "label": "Rates peak"}, {"x": "2006Q1", "label": "Prices peak"}, {"x": "2022Q1", "label": "Rates rise"}],
            },
            {
                "label": "Real house prices",
                "type": "line",
                "area": True,
                "title": "Real house prices, United States",
                "subtitle": "OECD index after inflation, 2015 = 100, second quarter of 1971 to fourth quarter of 2025",
                "format": "number",
                "x": quarters,
                "series": [{"name": "Real house prices", "data": [r(v, 1) for v in us]}],
                "markers": [{"x": "1981Q4", "label": "Rates peak"}, {"x": "2006Q1", "label": "Prices peak"}, {"x": "2022Q1", "label": "Rates rise"}],
            },
        ],
        "note": [
            "The mortgage rate is Freddie Mac's survey rate on conventional, conforming 30-year fixed loans, averaged over each quarter. House prices are the OECD's index for the United States, divided by the consumers' expenditure deflator, so 150 means a home cost half as much again in goods and services as in 2015.",
            "The 1981 average rate was 16.6%, the 2021 average 3.0%. On a $100,000 loan over 30 years that is a monthly payment of about $1,390 against about $420.",
        ],
    }
    yearly_rate = mortgage.groupby(mortgage.index.year).mean()
    payment = lambda rate: 100_000 * (rate / 12) / (1 - (1 + rate / 12) ** -360)
    print("mortgage 1981, 2021:", round(yearly_rate[1981], 4), round(yearly_rate[2021], 4), "payments", round(payment(yearly_rate[1981])), round(payment(yearly_rate[2021])))
    us_q4 = fourth_quarter(real[["United States"]])["United States"]
    print("US real Q4 1981, 2006, 2011, 2021, 2025:", us_q4.loc[[1981, 2006, 2011, 2021, 2025]].round(1).to_dict())
    print("US real 1981->2021 x", round(us_q4[2021] / us_q4[1981], 2), "2006->2011", round(us_q4[2011] / us_q4[2006] - 1, 3))

    # 2. 17 countries: house price growth in the year of a rate change and in the year after
    data, rate, real4 = panel(long_rate, real, nominal)
    groups = data.groupby("rose")
    mean = groups[["same", "next", "same_nominal", "next_nominal"]].mean()
    counts = groups.size()
    falls = groups["next"].apply(lambda s: (s < 0).mean())
    diff, t = clustered_t(data)
    print("panel", len(data), "counts", counts.to_dict(), "\n", mean.round(4), "\nshare of falls next year", falls.round(2).to_dict(), "diff", round(diff, 4), "t", round(t, 2))
    for label, mask in [("before 2000", data.year < 2000), ("2000 on", data.year >= 2000), ("without 1973-1982", ~data.year.between(1973, 1982)), ("without 2022-2023", ~data.year.between(2022, 2023)), ("without US", data.country != "United States")]:
        part = data[mask]
        d, tt = clustered_t(part)
        print(f"  {label}: n={len(part)} fell {part[~part.rose].next.mean():.4f} rose {part[part.rose].next.mean():.4f} diff {d:.4f} t {tt:.2f}")
    import statsmodels.api as sm
    slope = sm.OLS(data["next"], sm.add_constant(data["change"])).fit(cov_type="cluster", cov_kwds={"groups": data["year"]})
    print("slope per point", round(slope.params.iloc[1] / 100, 4), "t", round(slope.tvalues.iloc[1], 2))
    x = ["Year rates fell", "Year rates rose"]
    charts["irh-panel"] = {
        "type": "tabs",
        "title": "House price growth when long-term rates fell or rose, 17 countries",
        "source": SOURCE_OECD,
        "tabs": [
            {
                "label": "After inflation",
                "type": "bar",
                "title": "Real house price growth when long-term rates fell or rose",
                "subtitle": "Average of 17 countries, 1971 to 2025, same year and following year",
                "format": "percent",
                "x": x,
                "series": [
                    {"name": "Same year", "data": [r(mean.loc[False, "same"]), r(mean.loc[True, "same"])]},
                    {"name": "Following year", "data": [r(mean.loc[False, "next"]), r(mean.loc[True, "next"])]},
                ],
            },
            {
                "label": "Before inflation",
                "type": "bar",
                "title": "Nominal house price growth when long-term rates fell or rose",
                "subtitle": "Average of 17 countries, 1971 to 2025, same year and following year",
                "format": "percent",
                "x": x,
                "series": [
                    {"name": "Same year", "data": [r(mean.loc[False, "same_nominal"]), r(mean.loc[True, "same_nominal"])]},
                    {"name": "Following year", "data": [r(mean.loc[False, "next_nominal"]), r(mean.loc[True, "next_nominal"])]},
                ],
            },
        ],
        "note": [
            f"Each of the {len(data)} country-years from 1971 to 2024 counts once: {int(counts[False])} in which the long-term rate fell or stayed level and {int(counts[True])} in which it rose, from one fourth quarter to the next. The long-term rate is the OECD's, mostly the 10-year government bond yield, not a mortgage rate. Japan starts in 1989, Italy in 1991, Sweden, Denmark, Norway and Spain in the 1980s.",
            f"The gap in the following year, {abs(diff) * 100:.1f} percentage points after inflation, has a t-value of {abs(t):.1f} with standard errors clustered by year, so that years when rates rose in many countries at once don't count as separate evidence. The gap holds before 2000 (2.4 points) and from 2000 on (5.1 points), without the years 1973 to 1982 (3.5 points), without 2022 and 2023 (3.7 points) and without the United States (3.9 points).",
        ],
    }

    # 3. per country: the gap in the following year
    per = data.groupby(["country", "rose"])["next"].mean().unstack()
    gap = (per[True] - per[False]).sort_values()
    print("countries with a lower growth after rises:", int((gap < 0).sum()), "of", len(gap), "\n", gap.round(3).to_dict())
    charts["irh-countries"] = {
        "type": "hbar",
        "title": "Gap in real house price growth after rate rises and falls, by country",
        "subtitle": "Difference in percentage points, 17 countries, 1971 to 2025",
        "source": SOURCE_OECD,
        "format": "percent",
        "x": list(gap.index),
        "series": [{"name": "Difference", "data": [r(v) for v in gap]}],
        "highlight": list(gap.index).index("United States"),
        "note": [
            "For each country, the average real house price growth in the year after its long-term rate rose, minus the average in the year after it fell or stayed level. A negative value means prices grew less after a rise.",
            "Japan's data starts in 1989, and its house prices fell for most of the following two decades whatever rates did.",
        ],
    }

    # 4. across countries, 1995 to 2021: how far rates fell and how far real prices rose
    rate_change = rate.loc[2021] - rate.loc[1995]
    price_change = real4.loc[2021] / real4.loc[1995] - 1
    cross = pd.DataFrame({"rate": rate_change, "price": price_change}).dropna()
    corr = cross["rate"].corr(cross["price"])
    print("1995-2021 cross-country corr", round(corr, 2), "\n", cross.sort_values("price").round(3).to_string())
    pos = {"Netherlands": "left", "Belgium": "bottom", "Denmark": "left", "France": "bottom", "Canada": "bottom", "United Kingdom": "left"}
    charts["irh-cross"] = {
        "type": "scatter",
        "title": "Change in long-term rates and in real house prices, 17 countries",
        "subtitle": "Fourth quarter of 1995 to fourth quarter of 2021",
        "source": SOURCE_OECD,
        "xname": "Change in long-term rate (percentage points)",
        "yname": "Change in real house prices",
        "xformat": "percent",
        "yformat": "percent",
        "highlight": list(cross.index).index("United States"),
        "points": [dict({"name": c, "x": r(v.rate), "y": r(v.price)}, **({"pos": pos[c]} if c in pos else {})) for c, v in cross.iterrows()],
        "note": [
            f"The long-term rate fell by between {abs(cross.rate.max()) * 100:.1f} and {abs(cross.rate.min()) * 100:.1f} percentage points in every country. The correlation between the size of the fall and the rise in real house prices was {corr:.2f}.",
            "Japan's long-term rate was already low in 1995, which is why its fall was the smallest.",
        ],
    }

    # 5. 2021 to 2025: real house prices by country, and the US lock-in
    after = (real4.loc[2025] / real4.loc[2021] - 1).sort_values()
    rate_up = (rate.loc[2023] - rate.loc[2021])
    print("2021-2025 real change, fell in", int((after < 0).sum()), "\n", after.round(3).to_dict(), "\nrate rise 2021-2023", rate_up.round(3).to_dict())
    lock = outstanding.loc["2013Q1":"2025Q4"]
    print(lock.loc[["2021Q4", "2023Q4", "2025Q4"], ["Average Rate", "Market Rate", "Market Rate Gap", "Below 3%", "3% to 4%"]])
    charts["irh-2022"] = {
        "type": "tabs",
        "title": "Real house prices by country and US mortgage rates",
        "source": SOURCE_LOCK,
        "tabs": [
            {
                "label": "17 countries",
                "type": "hbar",
                "title": "Change in real house prices, 17 countries",
                "subtitle": "Fourth quarter of 2021 to fourth quarter of 2025",
                "format": "percent",
                "x": list(after.index),
                "series": [{"name": "Change in real house prices", "data": [r(v) for v in after]}],
                "highlight": list(after.index).index("United States"),
            },
            {
                "label": "US mortgages",
                "type": "line",
                "title": "Rate on a new US mortgage and on the average outstanding one",
                "subtitle": "Quarterly, first quarter of 2013 to fourth quarter of 2025",
                "format": "percent",
                "x": [str(q) for q in lock.index],
                "series": [
                    {"name": "New 30-year mortgage", "data": [r(v) for v in lock["Market Rate"]]},
                    {"name": "Average outstanding mortgage", "data": [r(v) for v in lock["Average Rate"]]},
                ],
                "markers": [{"x": "2022Q1", "label": "Rates rise"}],
            },
        ],
        "note": [
            "The first tab is the OECD's real house price index of each country. The second compares Freddie Mac's 30-year fixed rate, averaged per quarter, with the average contract rate of all US mortgages outstanding at the end of each quarter in the FHFA's National Mortgage Database.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
