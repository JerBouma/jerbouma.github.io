"""The charts of /articles/profit-margins-mean-reversion.

Writes assets/data/article-charts/profit-margins-mean-reversion.json and nothing else. All data comes
from the Finance Toolkit. Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/profit-margins-mean-reversion.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Discovery, Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "profit-margins-mean-reversion"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
BEA = "US Bureau of Economic Analysis, data to 31 December 2025"
FMP = "Company filings via FinancialModelingPrep, data to 31 December 2025"
KEY = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]
COHORTS = (1995, 2000, 2005, 2010, 2015)


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    series = [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame]
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": series, **extra}


def companies() -> tuple[dict, dict]:
    discovery = Discovery(api_key=KEY)
    members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in COHORTS}
    toolkit = Toolkit(sorted(set(sum(members.values(), []))), api_key=KEY, start_date="1995-01-01", end_date="2025-12-31")
    margins = toolkit.ratios.get_net_profit_margin().apply(pd.to_numeric, errors="coerce")
    margins.columns = [int(str(c)) for c in margins.columns]
    margins = margins.replace([np.inf, -np.inf], np.nan)
    sectors = toolkit.get_profile().loc["Sector"].dropna()
    keep = sectors[~sectors.isin(["Financial Services", "Real Estate"])].index

    paths, gaps, facts = {}, {}, {}
    for year in COHORTS:
        start = margins.loc[margins.index.isin(members[year]) & margins.index.isin(keep), year].dropna()
        fifth = pd.qcut(start, 5, labels=False)
        path = margins.loc[start.index, range(year, year + 11)].groupby(fifth).median().T
        paths[year] = path[[4, 2, 0]].set_axis(["Highest fifth", "Middle fifth", "Lowest fifth"], axis=1)
        gap = path[4] - path[0]
        gaps[year] = {"At the start": gap[year], "Ten years later": gap[year + 10]}
        facts[year] = {"members": len(members[year]), "used": len(start), "left after ten years": int(margins.loc[start.index, year + 10].count()),
                       "start": paths[year].loc[year].to_dict(), "end": paths[year].loc[year + 10].to_dict(), "closed": 1 - gap[year + 10] / gap[year]}
    gaps = pd.DataFrame(gaps).T
    facts["average closed"] = float((1 - gaps["Ten years later"] / gaps["At the start"]).mean())
    used = ", ".join(f"{facts[y]['used']} of {facts[y]['members']} in {y}" for y in COHORTS)
    subtitle = "Median net profit margin of S&P 500 companies outside finance and real estate, grouped by their margin in the first year"
    spec = {
        "type": "tabs", "title": "Profit margins of companies with a high, middle and low margin", "subtitle": subtitle, "source": FMP,
        "note": ["The groups are made once, from the margin in the first year, and stay the same for the ten years after it. The members are those of the index at the end of the first year, including companies that left it later.",
                 f"Companies without statements or a sector in the database are left out. The number used is {used}. A company that was taken over or failed drops out from that year on, and {facts[2015]['left after ten years']} of the {facts[2015]['used']} companies of 2015 have a margin for 2025. The result therefore describes survivors more than all companies.",
                 "A single year's margin also contains one-off gains and losses, which disappear in the next year. Part of the fall from the first year to the second is that effect."],
        "tabs": [chart("line", "From 2005", "Net profit margin by group, companies grouped in 2005", paths[2005]),
                 chart("line", "From 2015", "Net profit margin by group, companies grouped in 2015", paths[2015]),
                 chart("bar", "The gap", "Gap between the highest and the lowest fifth, at the start and ten years later", gaps)],
    }
    return spec, facts


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    out["pmr-companies"], facts["companies"] = companies()

    economics = Economics(start_date="1947-01-01", end_date="2025-12-31", rounding=8)
    share = economics.get_corporate_profits(period="yearly", share_of_income=True).astype(float)
    share.index = [int(str(i)) for i in share.index]
    after, before = share["Profits After Tax"], share["Corporate Profits"]

    # the economy's margin, against its average over the years up to 1999
    old = after.loc[1947:1999]
    facts["after tax 1947-1999"] = [old.mean(), old.min(), old.max(), int(old.idxmax())]
    facts["years above the old maximum"] = [int(y) for y in after.index[after > old.max()]]
    facts["1951-1998"] = [after.loc[1951:1998].min(), after.loc[1951:1998].max(), after[1982], after[1998]]
    facts["averages"] = {f"{a}-{b}": {"before": before.loc[a:b].mean(), "after": after.loc[a:b].mean(), "tax": 1 - after.loc[a:b].mean() / before.loc[a:b].mean()} for a, b in ((1947, 1999), (1950, 1959), (1980, 1989), (2000, 2025), (2010, 2025))}
    facts["2025"] = [after[2025], before[2025]]
    facts["peak"] = [int(after.idxmax()), after.max()]
    level = pd.DataFrame({"After tax": after, "Average 1947 to 1999": old.mean()})
    out["pmr-share"] = {
        "type": "line", "title": "US corporate profits after tax as a share of gross domestic income", "subtitle": "Share of gross domestic income, yearly, 1947 to 2025, with the average of 1947 to 1999", "source": BEA,
        "note": ["Gross domestic income adds up everything earned in the economy and equals GDP apart from a small statistical difference. Profits are those of all US corporations, listed or not, with the adjustments for inventories and depreciation.",
                 "In 1999 Warren Buffett read a range of 4% to 6.5% of GDP from 1951 and 3.5% for 1982; in the figures used here the range is 5.1% to 8.0% and 1982 is 5.3%. A limit from that time therefore has to be compared with the same years in these figures and not with the number 6%."],
        **{k: v for k, v in chart("line", "", "", level).items() if k in ("x", "format", "series")},
    }

    # forecasting with only the data of the time: back to the average, or no change
    def errors(series, years):
        known = series.expanding().mean()
        actual = series.shift(-years)
        table = pd.DataFrame({"Back to the average": (known - actual).abs(), "No change": (series - actual).abs()}).loc[1956:].dropna()
        return pd.DataFrame({"Forecasts up to 1999": table.loc[:1999 - years].mean(), "From 2000": table.loc[2000:].mean()}).T, table

    tabs = []
    for name, series in (("after", after), ("before", before)):
        for years in (5, 10):
            result, table = errors(series, years)
            facts[f"errors {name} tax {years} years"] = {**result.to_dict("index"), "n": [len(table.loc[:1999 - years]), len(table.loc[2000:])]}
    known = after.expanding().mean()
    gap = pd.DataFrame({"gap": after - known, "change": after.shift(-5) - after}).loc[1956:].dropna()
    for name, part in (("to 1999", gap.loc[:1994]), ("from 2000", gap.loc[2000:])):
        high = part[part["gap"] > 0]
        facts[f"after a high share, {name}"] = {"years": len(high), "fell in five years": int((high["change"] < 0).sum()), "average change": high["change"].mean()}
    facts["years from 2000 below the average known"] = [int(y) for y in gap.loc[2000:].index[gap.loc[2000:, "gap"] <= 0]]
    n5, n10 = facts["errors after tax 5 years"]["n"], facts["errors after tax 10 years"]["n"]
    out["pmr-forecast"] = {
        "type": "tabs", "title": "Forecasting the profit share with its average or with no change", "subtitle": "Average miss in share of gross domestic income, after tax, using only the data up to the year of the forecast", "source": BEA,
        "note": [f"'Back to the average' predicts that the profit share returns to its average since 1947, as known in the year of the forecast. 'No change' predicts that it stays where it is. The first group has {n5[0]} forecasts of five years and {n10[0]} of ten years, made from 1956 and ending by 1999. The second has {n5[1]} and {n10[1]}, made from 2000 and ending by 2025.",
                 "The forecasts overlap, so the second group holds little more than two separate decades. The figures come from the current version of the data, which differs from what a forecaster saw at the time."],
        "tabs": [chart("bar", "Five years", "Average miss of a five-year forecast", errors(after, 5)[0]),
                 chart("bar", "Ten years", "Average miss of a ten-year forecast", errors(after, 10)[0]),
                 chart("line", "The averages", "Profits after tax and their average since 1947 known in each year", pd.DataFrame({"After tax": after, "Average known": known}).loc[1956:], subtitle="Share of gross domestic income, 1956 to 2025")],
    }

    # share after tax = share before tax x (1 - tax rate), in logarithms so that the parts add up
    tax = 1 - after / before
    facts["tax rate"] = {str(y): tax[y] for y in (1951, 1986, 1999, 2017, 2018, 2025)}
    facts["before tax peak"] = [int(before.idxmax()), before.max(), int(before.idxmin()), before.min()]
    parts = {}
    for name, (a, b) in {"Since the 1950s": (1950, 1959), "Since the 1980s": (1980, 1989)}.items():
        was, now = facts["averages"][f"{a}-{b}"], facts["averages"]["2010-2025"]
        total, gross = np.log(now["after"] / was["after"]), np.log(now["before"] / was["before"])
        parts[name] = {"Profits before tax": gross / total, "Lower tax rate": 1 - gross / total}
    parts = pd.DataFrame(parts).T
    facts["parts"] = parts.to_dict("index")
    out["pmr-tax"] = {
        "type": "tabs", "title": "Corporate profits before and after tax, and the tax rate on them", "source": BEA,
        "note": ["The tax rate is the part of profits before tax that does not arrive as profits after tax, so it is taxes on corporate income divided by profits. It is an average over all corporations and lies below the legal rate.",
                 "S corporations are included in the profits but pay no federal corporate tax, because their owners pay income tax on the profit. Their share of all corporate profits was about 27% in fiscal year 2008 according to the bureau. The growth of this form lowers the measured tax rate without lowering the tax that owners pay.",
                 "In the third tab the growth of the share after tax, from its average in the 1950s or the 1980s to its average of 2010 to 2025, is split in two with logarithms, so that the parts add up to 100%."],
        "tabs": [chart("line", "Before and after", "Corporate profits before and after tax, share of gross domestic income", pd.DataFrame({"Before tax": before, "After tax": after}), subtitle="Share of gross domestic income, yearly, 1947 to 2025"),
                 chart("line", "Tax rate", "Taxes on corporate income as a share of profits", tax.to_frame("Tax rate"), subtitle="Share of corporate profits, yearly, 1947 to 2025"),
                 chart("bar", "The parts", "Parts of the rise in the profit share after tax up to 2010 to 2025", parts, "percent", 3, subtitle="Share of the rise explained by each part")],
    }

    out["pmr-pretax"] = {
        "type": "tabs", "title": "Forecasting the profit share before tax", "subtitle": "Average miss in share of gross domestic income, before tax, using only the data up to the year of the forecast", "source": BEA,
        "note": ["The same test as the one after tax, with the same forecast years. Profits are before tax on corporate income, with the adjustments for inventories and depreciation."],
        "tabs": [chart("bar", "Five years", "Average miss of a five-year forecast, before tax", errors(before, 5)[0]),
                 chart("bar", "Ten years", "Average miss of a ten-year forecast, before tax", errors(before, 10)[0])],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, value in numbers.items():
        print(key, json.dumps(plain(value)))
