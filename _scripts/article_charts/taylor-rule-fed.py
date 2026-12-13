"""The charts of /articles/taylor-rule-fed.

Writes assets/data/article-charts/taylor-rule-fed.json and nothing else, and prints the numbers
the text uses. Needs FRED_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/taylor-rule-fed.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "taylor-rule-fed"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
SOURCE = "Bureau of Economic Analysis; Bureau of Labor Statistics and Congressional Budget Office via FRED; Bank for International Settlements, data to 31 December 2025"
BANKS = {"United States": "United States", "Canada": "Canada", "United Kingdom": "United Kingdom", "Germany": "Germany (ECB)", "Japan": "Japan", "Sweden": "Sweden", "Norway": "Norway", "Switzerland": "Switzerland", "Australia": "Australia", "Denmark": "Denmark", "New Zealand": "New Zealand"}
PERIODS = {"1960 to 1969": ("1960Q1", "1969Q4"), "1970 to Sep 1979": ("1970Q1", "1979Q3"), "Oct 1979 to 1986": ("1979Q4", "1986Q4"), "1987 to 1992": ("1987Q1", "1992Q4"), "1993 to 2002": ("1993Q1", "2002Q4"), "2003 to 2005": ("2003Q1", "2005Q4"), "2012 to 2019": ("2012Q1", "2019Q4"), "2021 to 2022": ("2021Q1", "2022Q4"), "all": ("1960Q1", "2025Q4")}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def quarterly(frame) -> pd.Series:
    series = frame[US].astype(float)
    return series.groupby(series.index.asfreq("Q")).mean()


def response(data, start, end):
    """The rate regressed on inflation and the unemployment gap, with Newey-West errors (8 lags)."""
    part = data.loc[start:end]
    x = np.column_stack([np.ones(len(part)), part["inflation"], part["slack"]])
    coef, *_ = np.linalg.lstsq(x, part["rate"].to_numpy(), rcond=None)
    scores = x * (part["rate"].to_numpy() - x @ coef)[:, None]
    middle = scores.T @ scores
    for lag in range(1, 9):
        g = scores[lag:].T @ scores[:-lag]
        middle += (1 - lag / 9) * (g + g.T)
    inverse = np.linalg.inv(x.T @ x)
    return coef, np.sqrt(np.diag(inverse @ middle @ inverse))


def charts():
    out, facts = {}, {}
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    data = pd.DataFrame({
        "inflation": quarterly(economics.get_inflation_rate(US, measure="core_pce", rounding=8)),
        "cpi": quarterly(economics.get_inflation_rate(US, rounding=8)),
        "slack": quarterly(economics.get_unemployment_rate(US, period="monthly", gap=True, rounding=8)),
        "rate": quarterly(economics.get_central_bank_policy_rate(US, period="daily", rounding=8)),
    }).loc["1960Q1":"2025Q4"]
    data["natural"] = economics.get_natural_rate_of_interest(US, rounding=8)[US]["Natural Rate"]
    data["rule"] = 0.02 + data["inflation"] + 0.5 * (data["inflation"] - 0.02) - data["slack"]
    data["gap"] = data["rate"] - data["rule"]
    data["real"] = data["rate"] - data["inflation"]
    data["cpi rule"] = 0.02 + data["cpi"] + 0.5 * (data["cpi"] - 0.02) - data["slack"]
    data["natural rule"] = data["rule"] - 0.02 + data["natural"]
    data["balanced"] = data["rule"] - data["slack"]
    x = [str(q)[:4] + " " + str(q)[4:] for q in data.index]
    at = lambda start, end=None: slice(data.index.get_loc(pd.Period(start, "Q")), None if end is None else data.index.get_loc(pd.Period(end, "Q")) + 1)

    for name, (a, b) in PERIODS.items():
        part = data.loc[a:b]
        facts[name] = {"gap": part["gap"].mean(), "within 1": [int((part["gap"].abs() < 0.01).sum()), len(part)], "real": part["real"].mean(), "inflation": part["inflation"].mean(),
                       "cpi": (part["rate"] - part["cpi rule"]).mean(), "natural": (part["rate"] - part["natural rule"]).mean(), "balanced": (part["rate"] - part["balanced"]).mean()}
    facts["extremes"] = {"low": [str(data["gap"].idxmin()), data["gap"].min()], "high": [str(data["gap"].idxmax()), data["gap"].max()], "low before 2021": [str(data["gap"].loc[:"2020Q4"].idxmin()), data["gap"].loc[:"2020Q4"].min()],
                         "rule": [str(data["rule"].idxmin()), data["rule"].min(), str(data["rule"].idxmax()), data["rule"].max()], "below zero": int((data["rule"] < 0).sum())}
    for q in ("1975Q1", "1982Q2", "1987Q3", "1987Q4", "1989Q1", "2004Q1", "2011Q4", "2020Q4", "2021Q4", "2022Q1", "2022Q4", "2023Q3", "2024Q4", "2025Q4"):
        facts[q] = data.loc[q].to_dict()
    for a, b in (("1960Q1", "1979Q3"), ("1979Q4", "2007Q4"), ("1987Q1", "2007Q4")):
        coef, error = response(data, a, b)
        facts[f"response {a} {b}"] = {"inflation": [coef[1], error[1]], "slack": [coef[2], error[2]]}
    later = data["inflation"].shift(-12) - data["inflation"]
    past = data.index <= pd.Period("2016Q4", "Q")  # so that the three years end before the pandemic
    facts["three years later"] = {name: [later[mask].mean(), int((mask & later.notna()).sum())] for name, mask in (
        ("loose to 2016", (data["gap"] < -0.02) & past), ("above to 2016", (data["gap"] > 0) & past), ("loose", data["gap"] < -0.02), ("above", data["gap"] > 0))}

    # 1. Taylor's own years
    s = at("1987Q1", "1992Q4")
    out["tay-fit"] = {
        "type": "line", "title": "Federal funds rate and the Taylor rule", "subtitle": "United States, quarterly averages, 1987 to 1992", "x": x[s], "format": "percent",
        "series": [{"name": "Federal funds rate", "data": values(data["rate"].iloc[s])}, {"name": "Taylor rule", "data": values(data["rule"].iloc[s])}],
        "source": SOURCE,
        "note": ["The rule is 2% plus inflation, plus half of inflation above 2%, minus the unemployment rate above its natural rate. This is the form in which the Federal Reserve printed Taylor's rule in its Monetary Policy Report of June 2025. Taylor himself used the GDP deflator and the deviation of real GDP from a trend of 2.2% a year.",
                 "Inflation is the twelve-month change of consumer prices without food and energy in the personal consumption expenditures index (core PCE). The natural rate of unemployment is the estimate of the Congressional Budget Office."],
    }

    # 2. the whole period
    out["tay-history"] = {
        "type": "tabs", "title": "Federal funds rate against the Taylor rule", "subtitle": "United States, quarterly averages, 1960 to 2025",
        "source": SOURCE,
        "note": ["The policy rate of the Bank for International Settlements follows the rate at which banks lent to each other until about 1985, and the Federal Reserve's target after that (the middle of the range from December 2008).",
                 "All inputs are the figures after later revisions, not those the Federal Reserve saw when it decided. October 2025 has no unemployment rate, so that quarter is the average of November and December."],
        "tabs": [
            {"type": "line", "label": "Rate and rule", "title": "Federal funds rate and the rate of the rule", "x": x, "format": "percent", "series": [{"name": "Federal funds rate", "data": values(data["rate"])}, {"name": "Taylor rule", "data": values(data["rule"])}]},
            {"type": "line", "label": "Difference", "title": "Federal funds rate minus the rate of the rule", "x": x, "format": "percent", "series": [{"name": "Rate minus rule", "data": values(data["gap"]), "area": True}]},
        ],
    }

    # 3. the real rate
    before, after = facts["response 1960Q1 1979Q3"]["inflation"], facts["response 1979Q4 2007Q4"]["inflation"]
    s = at("1960Q1", "2007Q4")
    out["tay-real"] = {
        "type": "line", "title": "Core inflation and the federal funds rate after inflation", "directLabels": False, "subtitle": "United States, quarterly averages, 1960 to 2007", "x": x[s], "format": "percent",
        "series": [{"name": "Core inflation", "data": values(data["inflation"].iloc[s])}, {"name": "Rate after inflation", "data": values(data["real"].iloc[s])}],
        "source": SOURCE,
        "note": [f"The response to inflation comes from a regression of the federal funds rate on core inflation and the unemployment gap: {before[0]:.2f} points for every point of inflation from 1960 to September 1979 (standard error {before[1]:.2f}) and {after[0]:.2f} from October 1979 to 2007 ({after[1]:.2f}). The errors allow for quarters that resemble each other (Newey-West, eight lags). The t-value of the difference is 3.7.",
                 "The series stops in 2007 because the rate was close to zero for most of the years after it, when it couldn't follow the rule down."],
    }

    # 4. the parts of the rule since 2007
    s = at("2007Q1", "2025Q4")
    out["tay-parts"] = {
        "type": "tabs", "title": "What the Taylor rule asked for after 2007", "subtitle": "United States, quarterly averages, 2007 to 2025", "source": SOURCE,
        "note": ["With inflation at 2% and unemployment at its natural rate the rule gives 4%. The parts are what each adds to that: 1.5 times inflation above 2%, and the natural rate of unemployment minus the actual rate.",
                 "October 2025 has no unemployment rate, so that quarter is the average of November and December."],
        "tabs": [
            {"type": "line", "label": "Rate and rule", "title": "Federal funds rate and the rate of the rule", "x": x[s], "format": "percent", "series": [{"name": "Federal funds rate", "data": values(data["rate"].iloc[s])}, {"name": "Taylor rule", "data": values(data["rule"].iloc[s])}]},
            {"type": "bar", "label": "Parts of the rule", "title": "Percentage points added to the neutral rate of 4%", "x": x[s], "format": "percent", "cards": False, "stack": True, "series": [{"name": "Inflation", "data": values((1.5 * (data["inflation"] - 0.02)).iloc[s])}, {"name": "Unemployment", "data": values(-data["slack"].iloc[s])}]},
        ],
    }

    # 5. eleven central banks
    rules = economics.get_taylor_rule(countries=list(BANKS), rounding=8)
    gaps = rules.xs("Policy Rate Gap", axis=1, level=1)[list(BANKS)].astype(float)
    gaps.index = gaps.index.astype(str).astype(int)
    gaps = gaps.loc[1985:2025]
    median = gaps.median(axis=1)
    facts["banks"] = {"2022": (gaps.loc[2022] * 100).round(1).to_dict(), "median": (median * 100).round(1).to_dict(), "below": (gaps < 0).sum(axis=1).to_dict(), "n": gaps.notna().sum(axis=1).to_dict(), "2003-2005": (gaps.loc[2003:2005].mean() * 100).round(1).to_dict()}
    order = gaps.loc[2022].sort_values(ascending=True).index
    out["tay-banks"] = {
        "type": "tabs", "title": "Policy rate minus the Taylor rule in eleven countries", "subtitle": "Yearly averages with consumer price inflation and the OECD's output gap, 1985 to 2025",
        "source": "Global Macro Database; OECD Economic Outlook; Bank for International Settlements, data to 31 December 2025",
        "note": ["This is Taylor's rule with the output gap, the distance of GDP from what the economy can sustain, and yearly inflation of all consumer prices. The figures for the United States are therefore lower than those in the quarterly charts, which use core inflation and unemployment.",
                 "Germany has the Bundesbank's rate from 1991 to 1998 and the rate of the European Central Bank from 1999, set for the whole euro area. Norway starts in 1986 and New Zealand in 1989. Japan has no policy rate in the data for 2002 to 2005, 2014 and 2015."],
        "tabs": [
            {"type": "bar", "label": "In 2022", "title": "Policy rate minus the rule, 2022", "x": [BANKS[c] for c in order], "format": "percent", "cards": False, "series": [{"name": "Rate minus rule", "data": values(gaps.loc[2022, order])}]},
            {"type": "line", "label": "Median since 1985", "title": "Median of the countries, 1985 to 2025", "x": [str(y) for y in gaps.index], "format": "percent", "series": [{"name": "Median rate minus rule", "data": values(median), "area": True}]},
        ],
    }

    # 6. other inputs
    s = at("2000Q1", "2025Q4")
    versions = data[["rule", "cpi rule", "natural rule"]]
    spread = versions.max(axis=1) - versions.min(axis=1)
    facts["spread"] = {"2000-2025": spread.loc["2000Q1":].mean(), "max": [str(spread.loc["2000Q1":].idxmax()), spread.loc["2000Q1":].max()]}
    out["tay-inputs"] = {
        "type": "line", "title": "The Taylor rule with other inputs", "directLabels": False, "subtitle": "United States, quarterly averages, 2000 to 2025", "x": x[s], "format": "percent",
        "series": [{"name": "Core PCE", "data": values(data["rule"].iloc[s])}, {"name": "CPI", "data": values(data["cpi rule"].iloc[s])}, {"name": "Neutral rate estimate", "data": values(data["natural rule"].iloc[s])}],
        "source": SOURCE.replace("; Bank for International Settlements", "; Bank for International Settlements; Federal Reserve Bank of New York"),
        "note": ["The first line is the rule used in the rest of the article. The second replaces core PCE inflation by the twelve-month change of the consumer price index. The third keeps core PCE and replaces the fixed neutral rate of 2% after inflation by the estimate of Holston, Laubach and Williams, which averaged about 3% from 2000 to 2007 and 1% from 2008.",
                 "The balanced-approach rule, which counts unemployment twice as heavily, is left out of the chart. It gives a lower rate when unemployment is high."],
    }
    facts["natural mean"] = [data["natural"].loc["2000Q1":"2007Q4"].mean(), data["natural"].loc["2008Q1":].mean()]
    return out, facts


if __name__ == "__main__":
    specs, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": specs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=1, default=float))
