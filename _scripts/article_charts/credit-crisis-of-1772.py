"""The charts of /articles/credit-crisis-of-1772.

Writes assets/data/article-charts/credit-crisis-of-1772.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/credit-crisis-of-1772.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "credit-crisis-of-1772"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GROWTH = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def around(series: pd.Series, year: str, before: int = 5, after: int = 3) -> pd.Series:
    """The series from some years before a year to some years after it, by distance to that year."""
    position = series.index.get_loc(year)
    window = series.iloc[position - before : position + after + 1]
    window.index = [f"{offset:+d}" if offset else "0" for offset in range(-before, after + 1)]
    return window


def charts() -> dict:
    economics = Economics(start_date="1700-01-01", end_date="1800-12-31")
    out = {}

    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = millennium.index.astype(str)
    millennium = millennium.astype(float)

    britain = pd.DataFrame(
        {
            "Share prices": millennium["Share prices"] / millennium["Share prices"].loc["1771"] * 100,
            "Exports": millennium["Export volumes"] / millennium["Export volumes"].loc["1770"] * 100,
            "Imports": millennium["Import volumes"] / millennium["Import volumes"].loc["1770"] * 100,
            "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
            "Consols": millennium["Consols / long-term government bond yields"],
            "Growth": millennium[GROWTH],
            "Unemployment": millennium["Unemployment rate"],
        }
    )
    period = britain.loc["1760":"1780"]

    out["c72-shares"] = line(
        "Share prices in Britain",
        period,
        {"Share prices": "Share prices"},
        "number",
        1,
        subtitle="Great Britain, yearly, 1760 to 1780, with 1771 = 100",
        note=[
            "The index is the dataset's yearly index of share prices in London. In these years it follows a handful of large companies, of which the East India Company, the Bank of England and the South Sea Company were the largest, so it says little about private firms and nothing about banks outside London.",
            "One value per year cannot show the weeks of June 1772. The fall after 1776 belongs to the war in America.",
        ],
        source=BOE,
    )

    out["c72-trade"] = line(
        "Export and import volumes of Britain",
        britain.loc["1765":"1780"],
        {"Exports": "Exports", "Imports": "Imports"},
        "number",
        1,
        subtitle="Great Britain, yearly, 1765 to 1780, volumes with 1770 = 100",
        note=[
            "Volumes are the dataset's estimates from the customs ledgers, which valued goods at fixed official prices, so they follow quantities and not what the goods sold for.",
            "The fall in both series from 1775 belongs to the war in America.",
        ],
        source=BOE,
    )

    rates = britain.loc["1700":"1800"]
    rates_note = [
        "Bank Rate is the rate at which the Bank of England discounted bills. The usury laws capped interest at 5%, and the yearly average stands at exactly 5% from 1720 to 1821. The Bank's own list of changes has the rate at 5% from April 1719 to June 1822.",
        "Consols are British government bonds without a maturity date, first issued in the 1750s. For the years before that the dataset uses the yield on older long-term government debt.",
    ]
    first_tab = line(
        "Bank Rate and the yield on consols",
        rates,
        {"Bank Rate": "Bank Rate", "Consols": "Consols"},
        "percent",
        subtitle="Great Britain, yearly, 1700 to 1800: the average of Bank Rate over the year and the yield on long-term government bonds",
        note=rates_note,
        source=BOE,
    )

    # the millennium data ends in 2016, so continue Bank Rate with the monthly BIS policy rate, averaged per year
    to_2016 = Economics(start_date="1700-01-01", end_date="2016-12-31").get_millennium_of_macroeconomic_data()
    to_2016.index = to_2016.index.astype(str)
    bank_rate = to_2016["Bank Rate (%, calendar year average)"].astype(float)
    recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
    policy = recent.get_central_bank_policy_rate(period="monthly")["United Kingdom"].astype(float)
    policy.index = policy.index.astype(str)
    policy = policy.groupby(policy.index.str[:4]).mean()
    bank_rate_to_2025 = pd.concat([bank_rate.loc["1700":"2016"], policy.loc["2017":"2025"]])
    second_tab = line(
        "Bank Rate, 1700 to 2025",
        bank_rate_to_2025.to_frame("Bank Rate"),
        {"Bank Rate": "Bank Rate"},
        "percent",
        subtitle="United Kingdom, yearly, 1700 to 2025: the average of Bank Rate over the year",
        note=[
            "Up to 2016 the yearly average of Bank Rate is from the Bank of England's millennium dataset. From 2017 it is the average of the monthly policy rate of the Bank of England as published by the Bank for International Settlements, which gives the same 0.4% for 2016.",
            "The point for 2025 is the average over that year, 4.2%. At the end of December 2025 Bank Rate was 3.75%.",
        ],
        source=BOE + "; Bank for International Settlements, central bank policy rates",
    )
    out["c72-rates"] = {
        "type": "tabs",
        "title": "Bank Rate and the yield on consols",
        "subtitle": first_tab["subtitle"],
        "note": rates_note,
        "source": BOE,
        "tabs": [tab("1700 to 1800", first_tab), tab("1700 to 2025", second_tab)],
    }

    economy = britain.loc["1765":"1780"]
    out["c72-economy"] = {
        "type": "tabs",
        "title": "Growth and unemployment around 1772",
        "subtitle": "Great Britain, yearly, 1765 to 1780: the growth of real GDP and the unemployment rate",
        "note": [
            "Both series are reconstructions. Real GDP for the 18th century is built from the output of farming, industry and services, and a poor harvest moves it by itself, so a single year carries less weight than a run of years.",
            "The unemployment rate of the 18th century is an estimate as well, and not a count of people without work.",
        ],
        "source": BOE,
        "tabs": [
            tab("GDP growth", line("Growth of real GDP in Britain", economy, {"Growth": "Real GDP growth"}, "percent", kind="bar")),
            tab("Unemployment", line("Unemployment rate in Britain", economy, {"Unemployment": "Unemployment rate"}, "percent")),
        ],
    }

    shares = millennium["Share prices"]
    compare_shares = pd.DataFrame(
        {
            "1772": around(shares / shares.loc["1771"] * 100, "1772"),
            "1793": around(shares / shares.loc["1792"] * 100, "1793"),
        }
    )
    compare_consols = pd.DataFrame({"1772": around(britain["Consols"], "1772"), "1793": around(britain["Consols"], "1793")})
    compare_jobs = pd.DataFrame({"1772": around(britain["Unemployment"], "1772"), "1793": around(britain["Unemployment"], "1793")})
    out["c72-1793"] = {
        "type": "tabs",
        "title": "Two credit crises under the 5% ceiling",
        "subtitle": "Great Britain, yearly, by years from the crisis year (0 is 1772 or 1793), 1767 to 1775 and 1788 to 1796: share prices with the year before the crisis = 100, the yield on consols, and the unemployment rate",
        "note": [
            "The horizontal axis counts years from the crisis year: -5 is 1767 on one line and 1788 on the other, and +3 is 1775 and 1796.",
            "Britain was at war with France from February 1793, and the dataset cannot separate what the war did to share prices, yields and jobs from what the credit crisis did.",
        ],
        "source": BOE,
        "tabs": [
            tab("Share prices", line("Share prices, year before the crisis = 100", compare_shares, {"1772": "1772", "1793": "1793"}, "number", 1, xname="Years from the crisis year")),
            tab("Consol yield", line("Yield on consols", compare_consols, {"1772": "1772", "1793": "1793"}, "percent", xname="Years from the crisis year")),
            tab("Unemployment", line("Unemployment rate", compare_jobs, {"1772": "1772", "1793": "1793"}, "percent", xname="Years from the crisis year")),
        ],
    }

    # the numbers used in the text
    b = britain
    s = millennium["Share prices"]
    gdp = millennium["Nominal UK GDP at market prices (£mn)"]
    level = millennium["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"]
    exports, imports = millennium["Export volumes"], millennium["Import volumes"]
    changes = s.loc["1700":"1800"].pct_change()
    facts = {
        "shares 1762 to 1768": s.loc["1768"] / s.loc["1762"] - 1,
        "shares 1768 to 1770": s.loc["1770"] / s.loc["1768"] - 1,
        "shares 1771 vs 1768": s.loc["1771"] / s.loc["1768"] - 1,
        "shares 1772 vs 1771": s.loc["1772"] / s.loc["1771"] - 1,
        "shares 1773 vs 1772": s.loc["1773"] / s.loc["1772"] - 1,
        "shares 1775 (1771=100)": b["Share prices"].loc["1775"],
        "shares 1776 (1771=100)": b["Share prices"].loc["1776"],
        "yearly falls larger than 1773, 1701-1800": int((changes < changes.loc["1773"]).sum()),
        "exports 1771 vs 1770": exports.loc["1771"] / exports.loc["1770"] - 1,
        "exports 1771 vs avg 1765-1770": exports.loc["1771"] / exports.loc["1765":"1770"].mean() - 1,
        "exports 1772 vs 1771": exports.loc["1772"] / exports.loc["1771"] - 1,
        "exports 1773 vs 1771": exports.loc["1773"] / exports.loc["1771"] - 1,
        "exports 1774 vs 1773": exports.loc["1774"] / exports.loc["1773"] - 1,
        "exports 1773 (1770=100)": b["Exports"].loc["1773"],
        "imports 1771 vs 1770": imports.loc["1771"] / imports.loc["1770"] - 1,
        "imports 1772 vs 1770": imports.loc["1772"] / imports.loc["1770"] - 1,
        "imports 1773 vs 1772": imports.loc["1773"] / imports.loc["1772"] - 1,
        "imports 1774 vs 1773": imports.loc["1774"] / imports.loc["1773"] - 1,
        "bank rate years at 5%": [y for y in b.index if abs(b["Bank Rate"].loc[y] - 0.05) < 1e-9][:1] + [y for y in b.index if abs(b["Bank Rate"].loc[y] - 0.05) < 1e-9][-1:],
        "bank rate 1719": b["Bank Rate"].loc["1719"],
        "consols 1771": b["Consols"].loc["1771"],
        "consols 1772": b["Consols"].loc["1772"],
        "consols 1773": b["Consols"].loc["1773"],
        "consols 1770": b["Consols"].loc["1770"],
        "consols avg 1765-1775": b["Consols"].loc["1765":"1775"].mean(),
        "consols max 1765-1775": b["Consols"].loc["1765":"1775"].max(),
        "consols min 1765-1775": b["Consols"].loc["1765":"1775"].min(),
        "gap bank rate - consols 1772 (pp)": (b["Bank Rate"] - b["Consols"]).loc["1772"] * 100,
        "growth 1771": b["Growth"].loc["1771"],
        "growth 1772": b["Growth"].loc["1772"],
        "growth 1773": b["Growth"].loc["1773"],
        "growth 1774": b["Growth"].loc["1774"],
        "growth 1775": b["Growth"].loc["1775"],
        "growth avg 1760-1771": b["Growth"].loc["1760":"1771"].mean(),
        "real gdp 1774 vs 1771": level.loc["1774"] / level.loc["1771"] - 1,
        "real gdp 1775 vs 1771": level.loc["1775"] / level.loc["1771"] - 1,
        "years of falling gdp 1760-1771": int((b["Growth"].loc["1760":"1771"] < 0).sum()),
        "unemployment 1771": b["Unemployment"].loc["1771"],
        "unemployment 1772": b["Unemployment"].loc["1772"],
        "unemployment 1774": b["Unemployment"].loc["1774"],
        "unemployment 1777": b["Unemployment"].loc["1777"],
        "bank rate 2016 millennium": bank_rate.loc["2016"],
        "bank rate 2016 bis": policy.loc["2016"],
        "bank rate 2024": policy.loc["2024"],
        "bank rate 2025": policy.loc["2025"],
        "first year above 5% after 1822": bank_rate_to_2025.loc["1823":][bank_rate_to_2025.loc["1823":] > 0.05].index[0],
        "highest year": bank_rate_to_2025.idxmax(),
        "gdp 1772 (mn)": gdp.loc["1772"],
        "gdp 1793 (mn)": gdp.loc["1793"],
        "663,397 of gdp 1772": 0.663397 / gdp.loc["1772"],
        "2.2mn of gdp 1793": 2.2 / gdp.loc["1793"],
        "5mn of gdp 1793": 5 / gdp.loc["1793"],
        "shares 1793 vs 1792": s.loc["1793"] / s.loc["1792"] - 1,
        "shares 1794 vs 1792": s.loc["1794"] / s.loc["1792"] - 1,
        "consols 1792": b["Consols"].loc["1792"],
        "consols 1793": b["Consols"].loc["1793"],
        "consols 1794": b["Consols"].loc["1794"],
        "unemployment 1792": b["Unemployment"].loc["1792"],
        "unemployment 1793": b["Unemployment"].loc["1793"],
        "unemployment 1794": b["Unemployment"].loc["1794"],
        "unemployment 1795": b["Unemployment"].loc["1795"],
        "growth 1793": b["Growth"].loc["1793"],
        "growth 1794": b["Growth"].loc["1794"],
    }
    for name, value in facts.items():
        print(f"{name:40s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
