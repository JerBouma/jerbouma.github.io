"""The charts of /articles/fed-treasury-accord-1951.

Writes assets/data/article-charts/fed-treasury-accord-1951.json and nothing else.
Robert Shiller's monthly US data, the daily policy rates of the BIS, the OECD's long-term
interest rates and Japan's consumer prices come through the Finance Toolkit without a key.
Moody's corporate bond yields come from FRED and need a FRED API key in the environment
(FRED_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fed-treasury-accord-1951.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "fed-treasury-accord-1951"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER = "Robert Shiller, U.S. Stock Markets 1871-Present and CAPE Ratio"
MOODYS = "Moody's seasoned corporate bond yields, via FRED"
BIS = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def monthly(series) -> pd.Series:
    series = series.dropna().astype(float)
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    cpi = shiller["Consumer Price Index"]
    long_yield = shiller["Long Interest Rate"]
    inflation = cpi / cpi.shift(12) - 1
    real_yield = long_yield - inflation

    fixedincome = FixedIncome(start_date="1919-01-01", end_date="1985-12-31", fred_api_key=os.environ["FRED_API_KEY"])
    moodys = fixedincome.get_moodys_corporate_bond_yields(period="monthly").astype(float)
    moodys.index = moodys.index.astype(str)

    us = pd.DataFrame(
        {"long": long_yield, "aaa": moodys["Aaa"], "baa": moodys["Baa"], "cpi": cpi, "inflation": inflation, "real": real_yield}
    )

    # 1. the capped years: the long government yield and the Aaa corporate yield
    out["fta-yields"] = chart(
        "line",
        "Long-term government and corporate bond yields",
        us.loc["1941-01":"1955-12"],
        {"long": "Long-term government yield", "aaa": "Aaa corporate yield"},
        "percent",
        4,
        subtitle="United States, monthly, January 1941 to December 1955",
        note=[
            "Shiller's long-term government yield before 1953 is a yearly figure with the months in between filled in on a straight line, so it shows the level of each year and not the month in which something happened. It is a yield on long government bonds in general, which is why it stands a little above the 2.5% ceiling in early 1951.",
            "Moody's Aaa yield is an average over each month of the yields on corporate bonds with the highest rating and a long maturity. It is measured every month, so the weeks after the Accord of 4 March 1951 show in it.",
        ],
        source=f"{SHILLER}; {MOODYS}",
    )

    # 2. inflation and the yield after inflation
    prices = us.loc["1945-01":"1955-12"]
    out["fta-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation and the bond yield after inflation",
        "subtitle": "United States, monthly, January 1945 to December 1955: change in consumer prices on a year earlier, and the long-term government yield minus that change",
        "note": [
            "The yield after inflation subtracts the price rise of the past twelve months from the yield of that month. A buyer of a bond decides on the inflation they expect, which is not in the data.",
            "The consumer price index has one decimal in these years, so the change of a single month is a rough number.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Inflation", chart("line", "Consumer price inflation", prices, {"inflation": "Inflation on a year earlier", "long": "Long-term government yield"}, "percent", 4)),
            tab("Yield after inflation", chart("bar", "Long-term government yield minus inflation", prices, {"real": "Yield minus inflation"}, "percent", 4)),
        ],
    }

    # 3. the months around the Accord in corporate yields
    out["fta-accord"] = chart(
        "line",
        "Corporate bond yields",
        us.loc["1950-01":"1953-12"],
        {"aaa": "Aaa", "baa": "Baa"},
        "percent",
        4,
        subtitle="United States, Moody's seasoned Aaa and Baa yields, monthly averages, January 1950 to December 1953",
        note=[
            "Aaa is Moody's highest rating and Baa its lowest rating that still counts as investment grade. Both are averages over the month of bonds with a long maturity.",
            "There is no monthly yield on long Treasury bonds in these sources before April 1953, so corporate bonds stand in for the market here. Their yields include a premium for credit risk and lie above those of the government.",
        ],
        source=MOODYS,
    )

    # 4. the policy rate from July 1954
    daily = economics.get_central_bank_policy_rate(countries="United States", period="daily")["United States"]
    daily = monthly(daily)
    funds = daily.groupby(daily.index.str[:7]).mean()
    oecd = monthly(economics.get_long_term_interest_rate(countries="United States", period="monthly")["United States"])
    later = pd.DataFrame({"funds": funds, "long": long_yield, "inflation": inflation}).loc["1954-07":"1960-12"]
    # the same three series up to the end of 2025, for where it stands
    since = pd.DataFrame({"funds": funds, "long": long_yield, "inflation": inflation}).loc["1954-07":"2025-12"]
    names = {"funds": "Federal funds rate", "long": "Long-term government yield", "inflation": "Inflation on a year earlier"}
    out["fta-policy"] = {
        "type": "tabs",
        "title": "Federal funds rate, long-term government yield and inflation",
        "subtitle": "United States, monthly, July 1954 to December 1960 and July 1954 to December 2025: average of the daily federal funds rate, the 10-year government bond yield and the change in consumer prices on a year earlier",
        "note": [
            "The federal funds rate is the rate at which banks lend reserves to each other overnight. The daily series starts on 1 July 1954, and the chart shows the average of the daily quotes of each month.",
            "The Federal Reserve did not announce a target for this rate in these years. It steered the reserves of the banks and set a discount rate, and the federal funds rate shows the result. In the later years of the second tab the series is the target the Federal Reserve set for the rate, and in recent years the midpoint of its target range.",
        ],
        "source": f"{BIS} (daily); {SHILLER}",
        "tabs": [
            tab("1954 to 1960", chart("line", "Federal funds rate, long-term government yield and inflation", later, names, "percent", 4)),
            tab("1954 to 2025", chart("line", "Federal funds rate, long-term government yield and inflation", since, names, "percent", 4)),
        ],
    }

    # 5. then and now: Japan's cap on the 10-year yield
    jp_long = monthly(economics.get_long_term_interest_rate(countries="Japan", period="monthly")["Japan"])
    jp_inflation = monthly(economics.get_inflation_rate(countries="Japan")["Japan"])
    jp_policy = monthly(economics.get_central_bank_policy_rate(countries="Japan", period="monthly")["Japan"])
    japan = pd.DataFrame({"long": jp_long, "inflation": jp_inflation, "policy": jp_policy}).loc["2016-09":"2024-12"]
    japan["real"] = japan["long"] - japan["inflation"]
    out["fta-then-now"] = chart(
        "line",
        "Japan's 10-year government bond yield, policy rate and inflation",
        japan,
        {"long": "10-year yield", "inflation": "Inflation on a year earlier", "policy": "Policy rate"},
        "percent",
        4,
        subtitle="Japan, monthly, September 2016 to December 2024: average 10-year government bond yield, policy rate at the end of the month and the change in consumer prices on a year earlier",
        note=[
            "The Bank of Japan aimed for a 10-year yield of around 0% from 21 September 2016. The range around it was 0.25 percentage points on either side from March 2021 and 0.5 points from 20 December 2022. From 28 July 2023 the Bank offered to buy at 1.0%, and the cap ended on 19 March 2024.",
            "The yield is an average over the month, so the highest and lowest days are not in it.",
        ],
        source=f"OECD, long-term interest rates; Statistics Bureau of Japan, consumer price index; {BIS}",
    )

    # the numbers the text uses
    peg = us.loc["1942-04":"1951-02"]
    free = us.loc["1951-03":"1960-12"]
    aaa = moodys["Aaa"]
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "peg months": len(peg),
        "peg aaa min/max/mean": (peg["aaa"].min(), peg["aaa"].idxmin(), peg["aaa"].max(), peg["aaa"].idxmax(), round(peg["aaa"].mean(), 4)),
        "peg long min/max/mean": (peg["long"].min(), peg["long"].idxmin(), peg["long"].max(), peg["long"].idxmax(), round(peg["long"].mean(), 4)),
        "aaa range same length before the peg (1933-05..1942-03)": (aaa.loc["1933-05":"1942-03"].min(), aaa.loc["1933-05":"1942-03"].max(), len(aaa.loc["1933-05":"1942-03"])),
        "aaa 1919-1941 min/max": (aaa.loc[:"1941-12"].min(), aaa.loc[:"1941-12"].idxmin(), aaa.loc[:"1941-12"].max(), aaa.loc[:"1941-12"].idxmax()),
        "aaa lowest ever": (aaa.min(), aaa.idxmin()),
        "cpi 1942-04, 1950-06, 1951-02": (cpi.loc["1942-04"], cpi.loc["1950-06"], cpi.loc["1951-02"]),
        "cpi rise peg, june 1950 to feb 1951, annualised": (round(cpi.loc["1951-02"] / cpi.loc["1942-04"] - 1, 4), round(cpi.loc["1951-02"] / cpi.loc["1950-06"] - 1, 4), round((cpi.loc["1951-02"] / cpi.loc["1950-06"]) ** (12 / 8) - 1, 4)),
        "cpi monthly change jan, feb 1951 annualised": (round((cpi.loc["1951-01"] / cpi.loc["1950-12"]) ** 12 - 1, 4), round((cpi.loc["1951-02"] / cpi.loc["1951-01"]) ** 12 - 1, 4), round((cpi.loc["1951-02"] / cpi.loc["1950-11"]) ** 4 - 1, 4)),
        "inflation 1950-06, 1951-02, peak after": (round(inflation.loc["1950-06"], 4), round(inflation.loc["1951-02"], 4), round(inflation.loc["1951-01":"1952-12"].max(), 4), inflation.loc["1951-01":"1952-12"].idxmax()),
        "inflation peaks 1945-1955": inflation.loc["1945-01":"1955-12"].sort_values().tail(3).round(4).to_dict(),
        "inflation 1951-12, 1952-12, 1953-12": (round(inflation.loc["1951-12"], 4), round(inflation.loc["1952-12"], 4), round(inflation.loc["1953-12"], 4)),
        "real: peg mean, months<0, of": (round(peg["real"].mean(), 4), int((peg["real"] < 0).sum()), len(peg)),
        "real: after mean, months<0, of": (round(free["real"].mean(), 4), int((free["real"] < 0).sum()), len(free)),
        "inflation mean peg, after": (round(peg["inflation"].mean(), 4), round(free["inflation"].mean(), 4)),
        "yield mean peg, after": (round(peg["long"].mean(), 4), round(free["long"].mean(), 4)),
        "real lowest 1945-55": (round(prices["real"].min(), 4), prices["real"].idxmin(), round(real_yield.loc["1951-02"], 4)),
        "real last month below zero 1951-52": real_yield.loc["1951-01":"1953-12"][real_yield.loc["1951-01":"1953-12"] < 0].index[-1],
        "aaa/baa 1951-02, 03, 04, 06, 12; 1953-06": us.loc[["1951-02", "1951-03", "1951-04", "1951-06", "1951-12", "1953-06"], ["aaa", "baa"]].round(4).to_dict("index"),
        "aaa monthly changes largest since 1942-04 to 1951-03": aaa.diff().loc["1942-04":"1951-06"].sort_values().tail(4).round(4).to_dict(),
        "aaa last month at or above 2.94 before 1951-06": aaa.loc[:"1951-05"][aaa.loc[:"1951-05"] >= 0.0294].index[-1],
        "aaa last month at or above 3.40 before 1953-06": aaa.loc[:"1953-05"][aaa.loc[:"1953-05"] >= 0.0340].index[-1],
        "aaa 1953 max": (aaa.loc["1953-01":"1953-12"].max(), aaa.loc["1953-01":"1953-12"].idxmax()),
        "long yield Shiller: 1951-02, 1953-06, 1959-12, 1960-01, max 1954-60": (long_yield.loc["1951-02"], long_yield.loc["1953-06"], long_yield.loc["1959-12"], long_yield.loc["1960-01"], long_yield.loc["1954-07":"1960-12"].max(), long_yield.loc["1954-07":"1960-12"].idxmax()),
        "long yield Shiller vs OECD 1953-04..1960-12 max abs": round((oecd - long_yield).loc["1953-04":"1960-12"].abs().max(), 5),
        "long yield first month above 2.59 with real data (1953-04 on)": long_yield.loc["1953-04":"1953-08"].to_dict(),
        "long yield peak 1981": (long_yield.loc["1951-03":"1985-12"].max(), long_yield.loc["1951-03":"1985-12"].idxmax()),
        "funds monthly mean: min, max, first": (round(later["funds"].min(), 4), later["funds"].idxmin(), round(later["funds"].max(), 4), later["funds"].idxmax(), round(later["funds"].iloc[0], 4)),
        "funds monthly mean selected": later["funds"].loc[["1954-07", "1957-10", "1958-05", "1958-07", "1959-12", "1960-01", "1960-12"]].round(4).to_dict(),
        "funds yearly high/low": later["funds"].groupby(later.index.str[:4]).agg(["min", "max"]).round(4).to_dict("index"),
        "inflation 1954-07..1960-12 mean, max": (round(later["inflation"].mean(), 4), round(later["inflation"].max(), 4), later["inflation"].idxmax()),
        "inflation 1952-01..1960-12 mean, max": (round(inflation.loc["1952-01":"1960-12"].mean(), 4), round(inflation.loc["1952-01":"1960-12"].max(), 4), inflation.loc["1952-01":"1960-12"].idxmax()),
        "daily first": (daily.index[0], daily.iloc[0]),
        "japan capped 2016-09..2022-11: yield min/max, months": (japan["long"].loc[:"2022-11"].min(), japan["long"].loc[:"2022-11"].idxmin(), japan["long"].loc[:"2022-11"].max(), japan["long"].loc[:"2022-11"].idxmax(), len(japan.loc[:"2022-11"])),
        "japan inflation: 2021-12, 2022-11, max, 2024-03, 2024-12": (japan.loc["2021-12", "inflation"], japan.loc["2022-11", "inflation"], japan["inflation"].max(), japan["inflation"].idxmax(), japan.loc["2024-03", "inflation"], japan.loc["2024-12", "inflation"]),
        "japan yield: 2022-12, 2023-01, 2023-10, 2024-02, 2024-03, 2024-12, max": (japan.loc["2022-12", "long"], japan.loc["2023-01", "long"], japan.loc["2023-10", "long"], japan.loc["2024-02", "long"], japan.loc["2024-03", "long"], japan.loc["2024-12", "long"], japan["long"].max(), japan["long"].idxmax()),
        "japan real: min, month, months<0 2022-04..2024-12, mean 2022-04..2024-02": (round(japan["real"].min(), 4), japan["real"].idxmin(), int((japan["real"].loc["2022-04":] < 0).sum()), len(japan.loc["2022-04":]), round(japan["real"].loc["2022-04":"2024-02"].mean(), 4)),
        "japan months inflation above 2%": (int((japan["inflation"] > 0.02).sum()), japan.index[japan["inflation"] > 0.02][0], japan.index[japan["inflation"] > 0.02][-1]),
        "japan 2016-09..2022-03: inflation mean, real mean; 2022-04..2024-12 inflation mean": (round(japan["inflation"].loc[:"2022-03"].mean(), 4), round(japan["real"].loc[:"2022-03"].mean(), 4), round(japan["inflation"].loc["2022-04":].mean(), 4), int((japan["inflation"].loc[:"2022-03"] > 0.015).sum())),
        "aaa months 1942-04..1951-02 above 2.86 or below 2.46": int(((peg["aaa"] > 0.0286) | (peg["aaa"] < 0.0246)).sum()),
        "inflation highest before 1951-02 back to": inflation.loc["1948-01":"1951-01"][inflation.loc["1948-01":"1951-01"] >= inflation.loc["1951-02"]].index[-1],
        "cpi jan 1951 month change": round(cpi.loc["1951-01"] / cpi.loc["1950-12"] - 1, 4),
        "after-accord months": len(free),
        "japan policy": japan["policy"].drop_duplicates().to_dict(),
        "where it stands 2025-12 (funds, long, inflation, real)": (round(since.loc["2025-12", "funds"], 4), round(since.loc["2025-12", "long"], 4), round(since.loc["2025-12", "inflation"], 4), round(since.loc["2025-12", "long"] - since.loc["2025-12", "inflation"], 4)),
        "since 1951-03: real mean to 2025-12, long last months": (round(real_yield.loc["1951-03":"2025-12"].mean(), 4), long_yield.loc["2025-06":"2025-12"].round(4).to_dict(), inflation.loc["2025-06":"2025-12"].round(4).to_dict()),
        "japan policy last per value": {str(v): japan.index[japan["policy"] == v][0] for v in japan["policy"].dropna().unique()},
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
