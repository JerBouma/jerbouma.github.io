"""The charts of /articles/overend-gurney-crisis-1866.

Writes assets/data/article-charts/overend-gurney-crisis-1866.json and nothing else.
Every series comes from the Finance Toolkit's Economics module, which needs no key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/overend-gurney-crisis-1866.py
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

SLUG = "overend-gurney-crisis-1866"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"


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


def years(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def around(series: pd.Series, year: str, before: int = 5, after: int = 8) -> pd.Series:
    """The series from some years before a year to some years after it, by distance to that year."""
    position = series.index.get_loc(year)
    window = series.iloc[position - before : position + after + 1]
    window.index = [f"{offset:+d}" if offset else "0" for offset in range(-before, after + 1)]
    return window


def charts() -> dict:
    economics = Economics(start_date="1800-01-01", end_date="2016-12-31")
    out = {}

    millennium = years(economics.get_millennium_of_macroeconomic_data()).astype(float)
    britain = pd.DataFrame(
        {
            "Investment": millennium["Real investment"] / millennium["Real investment"].loc["1860"] * 100,
            "Share prices": millennium["Share prices"] / millennium["Share prices"].loc["1860"] * 100,
            "Broad money": millennium["Broad Money"],
            "Bank Rate": millennium["Bank Rate (%, calendar year average)"],
            "Consols": millennium["Consols / long-term government bond yields"],
            "Corporate bonds": millennium["Corporate bond yields"],
            "Unemployment": millennium["Unemployment rate"],
            "Growth": millennium[
                "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"
            ],
            "Balance sheet": millennium["Bank of England Balance sheet (% of nominal GDP)"],
            "Notes and coin": millennium["Notes and coin in circulation"],
            "Monetary base": millennium["Monetary base"],
        }
    )
    period = britain.loc["1855":"1875"]

    out["og-boom"] = {
        "type": "tabs",
        "title": "Investment and share prices before and after 1866",
        "subtitle": "United Kingdom, yearly, 1855 to 1875: real investment and share prices, both with 1860 = 100",
        "note": [
            "Real investment is the dataset's yearly estimate of gross fixed capital formation at constant prices, which for these years is a reconstruction from the building of railways, ships, houses and factories. Several neighbouring years carry the same value, so read it for the rise and the fall and not for a single year.",
            "The share price index is the dataset's yearly index of share prices in London, which joins several historical indices.",
        ],
        "source": BOE,
        "tabs": [
            tab("Investment", line("Real investment in the United Kingdom", period, {"Investment": "Real investment"}, "number", 1)),
            tab("Share prices", line("Share prices in the United Kingdom", period, {"Share prices": "Share prices"}, "number", 1)),
        ],
    }

    out["og-rate"] = {
        "type": "tabs",
        "title": "Bank Rate and bond yields",
        "subtitle": "United Kingdom, yearly, 1855 to 1875: the average of Bank Rate over the year, and the yields on consols and on corporate bonds",
        "note": [
            "These are yearly averages, so the 10% of 1866 does not show as 10%. Bank Rate stood at 10% from 12 May to 16 August 1866 and at 3.5% at the end of that year, and its average over the year was 6.94%.",
            "The average of 1864 is higher, at 7.35%, because Bank Rate stood between 6% and 9% for the whole of that year without reaching 10%.",
            "Consols are British government bonds without a maturity date.",
        ],
        "source": BOE,
        "tabs": [
            tab("Bank Rate", line("Bank Rate, average over the year", period, {"Bank Rate": "Bank Rate"}, "percent", kind="bar")),
            tab("Bond yields", line("Yields on consols and on corporate bonds", period, {"Corporate bonds": "Corporate bonds", "Consols": "Consols"}, "percent")),
        ],
    }

    after = britain.loc["1860":"1875"]
    out["og-after"] = {
        "type": "tabs",
        "title": "Money, unemployment and growth around 1866",
        "subtitle": "United Kingdom, yearly, 1860 to 1875: broad money in millions of pounds, the unemployment rate, and the growth of real GDP",
        "note": [
            "Broad money is the notes and coin held by the public together with the deposits at banks. For the 1860s it is an estimate from the balance sheets of the banks that published them.",
            "The unemployment rate of the 19th century is a reconstruction, for these years mostly from the records of trade unions, so it follows skilled workers in industry more closely than the whole workforce.",
        ],
        "source": BOE,
        "tabs": [
            tab("Broad money", line("Broad money in the United Kingdom in millions of pounds", after, {"Broad money": "Broad money"}, "number", 1, kind="bar")),
            tab("Unemployment", line("Unemployment rate in the United Kingdom", after, {"Unemployment": "Unemployment rate"}, "percent")),
            tab("GDP growth", line("Growth of real GDP in the United Kingdom", after, {"Growth": "Real GDP growth"}, "percent", kind="bar")),
        ],
    }

    crises = years(economics.get_banking_crisis()).loc["1800":"2016", ["United Kingdom"]]
    crises["Count"] = crises["United Kingdom"].cumsum()
    crisis_years = list(crises.index[crises["United Kingdom"] == 1])
    out["og-crises"] = {
        "type": "line",
        "title": "Banking crises in the United Kingdom",
        "subtitle": "Running count of the years marked as a banking crisis in the United Kingdom, yearly, 1800 to 2016",
        "note": [
            "Each step in the line is a year the database marks as a banking crisis: " + ", ".join(crisis_years[:-1]) + " and " + crisis_years[-1] + ". It takes the dates of Laeven and Valencia from 1970 and those of Reinhart and Rogoff before that.",
            "A crisis year says that banks failed or were rescued and not how bad it was. In 1878 the City of Glasgow Bank failed and in 1890 Baring Brothers was carried by a guarantee fund, and neither came with a panic in London like that of May 1866.",
        ],
        "source": GMD,
        "x": list(crises.index),
        "series": [{"name": "Banking crises since 1800", "data": [int(v) for v in crises["Count"]], "area": True}],
        "format": "amount",
    }

    # Bank Rate up to December 2025, from the daily policy rates of the BIS, averaged over each calendar year
    recent = Economics(start_date="2003-01-01", end_date="2025-12-31")
    daily = recent.get_central_bank_policy_rate(countries="United Kingdom", period="daily")["United Kingdom"].dropna().astype(float)
    daily.index = pd.to_datetime(daily.index.astype(str))
    calendar = daily.resample("D").ffill().loc["2003-01-01":"2025-12-31"]
    to_2025 = calendar.groupby(calendar.index.year).mean().to_frame("Bank Rate")
    to_2025.index = to_2025.index.astype(str)

    compare_sheet = pd.DataFrame({"1866": around(britain["Balance sheet"], "1866"), "2008": around(britain["Balance sheet"], "2008")})
    compare_rate = pd.DataFrame({"1866": around(britain["Bank Rate"], "1866"), "2008": around(britain["Bank Rate"], "2008")})
    out["og-2008"] = {
        "type": "tabs",
        "title": "The Bank of England in two crises",
        "subtitle": "United Kingdom, yearly, by years from the crisis year (0 is 1866 or 2008), 1861 to 1874 and 2003 to 2016: the balance sheet of the Bank of England as a share of GDP and the average of Bank Rate over the year, and Bank Rate from 2003 to 2025",
        "note": [
            "The horizontal axis counts years from the crisis year: -5 is 1861 on one line and 2003 on the other, and +8 is 1874 and 2016. The dataset ends in 2016.",
            "The balance sheet is the total of the Bank's assets against the nominal GDP of the same year. From March 2009 it includes the government bonds that the Bank bought with newly created reserves.",
            "The third tab runs Bank Rate on by calendar year from 2003 to 2025, as the average of the daily policy rate published by the Bank for International Settlements, because the millennium dataset ends in 2016. For the years both cover the two averages are the same. Bank Rate stood at 3.75% at the end of December 2025, after a cut in the middle of that month.",
        ],
        "source": BOE,
        "tabs": [
            tab("Balance sheet", line("Balance sheet of the Bank of England as a share of GDP", compare_sheet, {"2008": "2008", "1866": "1866"}, "percent", xname="Years from the crisis year")),
            tab("Bank Rate", line("Bank Rate, average over the year", compare_rate, {"2008": "2008", "1866": "1866"}, "percent", xname="Years from the crisis year")),
            tab("2003 to 2025", line("Bank Rate, average over the year, 2003 to 2025", to_2025, {"Bank Rate": "Bank Rate"}, "percent", kind="bar")),
        ],
    }

    # the numbers used in the text
    b = britain
    facts = {
        "investment 1865 (1860=100)": b["Investment"].loc["1865"],
        "investment 1868 vs 1865": b["Investment"].loc["1868"] / b["Investment"].loc["1865"] - 1,
        "investment back above 1865 in": next(y for y in b.loc["1866":].index if b["Investment"].loc[y] > b["Investment"].loc["1865"]),
        "shares 1865 (1860=100)": b["Share prices"].loc["1865"],
        "shares 1866 vs 1865": b["Share prices"].loc["1866"] / b["Share prices"].loc["1865"] - 1,
        "shares 1867 vs 1865": b["Share prices"].loc["1867"] / b["Share prices"].loc["1865"] - 1,
        "shares back above 1865 in": next(y for y in b.loc["1866":].index if b["Share prices"].loc[y] > b["Share prices"].loc["1865"]),
        "broad money 1860": b["Broad money"].loc["1860"],
        "broad money 1864": b["Broad money"].loc["1864"],
        "broad money 1866": b["Broad money"].loc["1866"],
        "broad money 1868": b["Broad money"].loc["1868"],
        "broad money 1866 vs 1860": b["Broad money"].loc["1866"] / b["Broad money"].loc["1860"] - 1,
        "broad money 1868 vs 1866": b["Broad money"].loc["1868"] / b["Broad money"].loc["1866"] - 1,
        "broad money back above 1866 in": next(y for y in b.loc["1867":].index if b["Broad money"].loc[y] > b["Broad money"].loc["1866"]),
        "bank rate 1866": b["Bank Rate"].loc["1866"],
        "bank rate 1864": b["Bank Rate"].loc["1864"],
        "bank rate 1857": b["Bank Rate"].loc["1857"],
        "bank rate 1867": b["Bank Rate"].loc["1867"],
        "bank rate 1868": b["Bank Rate"].loc["1868"],
        "bank rate avg 1855-1875": b["Bank Rate"].loc["1855":"1875"].mean(),
        "bank rate avg 1867-1870": b["Bank Rate"].loc["1867":"1870"].mean(),
        "consols 1865": b["Consols"].loc["1865"],
        "consols 1866": b["Consols"].loc["1866"],
        "consols 1867": b["Consols"].loc["1867"],
        "spread 1865": (b["Corporate bonds"] - b["Consols"]).loc["1865"],
        "spread 1866": (b["Corporate bonds"] - b["Consols"]).loc["1866"],
        "spread 1867": (b["Corporate bonds"] - b["Consols"]).loc["1867"],
        "spread 1870": (b["Corporate bonds"] - b["Consols"]).loc["1870"],
        "unemployment 1865": b["Unemployment"].loc["1865"],
        "unemployment 1866": b["Unemployment"].loc["1866"],
        "unemployment 1868": b["Unemployment"].loc["1868"],
        "unemployment 1872": b["Unemployment"].loc["1872"],
        "growth 1866": b["Growth"].loc["1866"],
        "growth 1867": b["Growth"].loc["1867"],
        "growth 1868": b["Growth"].loc["1868"],
        "growth avg 1855-1865": b["Growth"].loc["1855":"1865"].mean(),
        "growth avg 1866-1867": b["Growth"].loc["1866":"1867"].mean(),
        "balance sheet 1865": b["Balance sheet"].loc["1865"],
        "balance sheet 1866": b["Balance sheet"].loc["1866"],
        "balance sheet 1867": b["Balance sheet"].loc["1867"],
        "balance sheet 2007": b["Balance sheet"].loc["2007"],
        "balance sheet 2008": b["Balance sheet"].loc["2008"],
        "balance sheet 2009": b["Balance sheet"].loc["2009"],
        "balance sheet 2013": b["Balance sheet"].loc["2013"],
        "balance sheet 2016": b["Balance sheet"].loc["2016"],
        "balance sheet max 1861-1874": b["Balance sheet"].loc["1861":"1874"].max(),
        "balance sheet min 1861-1874": b["Balance sheet"].loc["1861":"1874"].min(),
        "bank rate 2007": b["Bank Rate"].loc["2007"],
        "bank rate 2008": b["Bank Rate"].loc["2008"],
        "bank rate 2009": b["Bank Rate"].loc["2009"],
        "bank rate 2016": b["Bank Rate"].loc["2016"],
        "notes and coin 1866 vs 1865": b["Notes and coin"].loc["1866"] / b["Notes and coin"].loc["1865"] - 1,
        "monetary base 1866 vs 1865": b["Monetary base"].loc["1866"] / b["Monetary base"].loc["1865"] - 1,
        "monetary base 2009 vs 2008": b["Monetary base"].loc["2009"] / b["Monetary base"].loc["2008"] - 1,
        "gdp 1866 (mn)": millennium["Nominal UK GDP at market prices (£mn)"].loc["1866"],
        "4mn of gdp 1866": 4 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1866"],
        "20mn of gdp 1866": 20 / millennium["Nominal UK GDP at market prices (£mn)"].loc["1866"],
        "crisis years": crisis_years,
        "bank rate 2023 (bis)": to_2025["Bank Rate"].loc["2023"],
        "bank rate 2024 (bis)": to_2025["Bank Rate"].loc["2024"],
        "bank rate 2025 (bis)": to_2025["Bank Rate"].loc["2025"],
        "bank rate end of 2025 (bis)": calendar.iloc[-1],
        "bis vs millennium 2003-2016 max gap": (to_2025["Bank Rate"].loc["2003":"2016"] - b["Bank Rate"].loc["2003":"2016"]).abs().max(),
    }
    for name, value in facts.items():
        print(f"{name:34s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
