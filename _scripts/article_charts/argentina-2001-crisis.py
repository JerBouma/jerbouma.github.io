"""The charts of /articles/argentina-2001-crisis.

Writes assets/data/article-charts/argentina-2001-crisis.json and nothing else.
Every series (Global Macro Database, BIS, World Bank, OECD) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/argentina-2001-crisis.py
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

SLUG = "argentina-2001-crisis"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
WB_RESERVES_SOURCE = "World Bank, total reserves including gold"
OECD_CPI_SOURCE = "OECD, consumer price indices"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame, country="Argentina"):
    series = frame[country].dropna()
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1800-01-01", end_date="2020-12-31")

    # 1. inflation before and under the peg
    inflation = text_index(economics.get_inflation_rate(countries="Argentina", period="yearly"))
    out["arg-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Argentina",
        "subtitle": "Change in consumer prices on the year before, 1992 to 2005; and 1980 to 1992 on a logarithmic axis",
        "note": [
            "Inflation is the change in the yearly average of consumer prices. The peg at one peso per dollar ran from 1 April 1991 to 6 January 2002.",
            "The second tab has a logarithmic axis because prices rose 3,079% in 1989 and 24.9% in 1992. On that axis every step is ten times the one before.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("1992 to 2005", chart("bar", "Consumer price inflation in Argentina", inflation.loc["1992":"2005"].to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4)),
            tab("1980 to 1992", chart("line", "Consumer price inflation in Argentina", inflation.loc["1980":"1992"].to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4, log=True)),
        ],
    }

    # 2. the squeeze under the peg: real exchange rate, output and unemployment
    reer = text_index(economics.get_real_effective_exchange_rate(countries="Argentina"))
    reer_indexed = reer.loc["1991":"2005"] / reer.loc["1996"] * 100
    output = text_index(economics.get_real_gross_domestic_product_per_capita(countries="Argentina"))
    output_indexed = output.loc["1991":"2008"] / output.loc["1998"] * 100
    unemployment = text_index(economics.get_unemployment_rate(countries="Argentina", period="yearly"))
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    peso = rates["Argentina"].dropna()
    real = rates["Brazil"].dropna()
    out["arg-squeeze"] = {
        "type": "tabs",
        "title": "Real exchange rate, output and unemployment in Argentina",
        "subtitle": "Real effective exchange rate, 1991 to 2005, 1996 = 100; real GDP per person, 1991 to 2008, 1998 = 100; and unemployment as a share of the labour force, 1991 to 2008",
        "note": [
            "The real effective exchange rate is the value of the peso against the currencies of Argentina's trading partners, weighted by trade and corrected for the difference in inflation. A higher figure means Argentine goods were more expensive abroad.",
            "Output is GDP per person at constant prices. Both it and the unemployment rate are yearly averages, so the worst months of 2002 were worse than the figure for that year.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Real exchange rate", chart("line", "Real effective exchange rate of the peso", reer_indexed.to_frame("reer"), {"reer": "Real effective exchange rate"}, "number", 1)),
            tab("Output per person", chart("line", "Real GDP per person in Argentina", output_indexed.to_frame("output"), {"output": "Real GDP per person"}, "number", 1)),
            tab("Unemployment", chart("line", "Unemployment rate in Argentina", unemployment.loc["1991":"2008"].to_frame("unemployment"), {"unemployment": "Unemployment rate"}, "percent", 4)),
        ],
    }

    # 3. debt, deficit, reserves and broad money
    debt_ratio = text_index(economics.get_government_debt_to_gdp_ratio(countries="Argentina"))
    deficit = text_index(economics.get_government_deficit_to_gdp_ratio(countries="Argentina"))
    reserves = text_index(economics.get_foreign_exchange_reserves(countries="Argentina")) * 1_000_000
    money = economics.get_money_supply(countries="Argentina")
    money.index = money.index.astype(str)
    broad_money = money["M3"]["Argentina"].dropna() * 1_000_000
    out["arg-debt"] = {
        "type": "tabs",
        "title": "Government debt, budget balance, reserves and broad money of Argentina",
        "subtitle": "Government debt and budget balance as a percentage of GDP, 1991 to 2001; reserves including gold in billions of US dollars and broad money (M3) in billions of pesos, end of year, 1991 to 2001",
        "note": [
            "Debt is the gross debt of the government at the end of the year, and the budget balance is revenue minus spending, so a negative figure is a deficit. The series is the database's own and differs from the ratio the IMF used at the time, which was 63% at the end of 2001.",
            "Broad money is cash plus the deposits at banks. Under the peg a peso of it was a claim on a dollar, so the reserves can be read against it directly.",
        ],
        "source": f"{GMDB_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Debt", chart("bar", "Government debt of Argentina, percentage of GDP", debt_ratio.loc["1991":"2001"].to_frame("debt"), {"debt": "Government debt"}, "percent", 4)),
            tab("Budget balance", chart("bar", "Budget balance of Argentina, percentage of GDP", deficit.loc["1991":"2001"].to_frame("balance"), {"balance": "Budget balance"}, "percent", 4)),
            tab("Reserves and broad money", chart("line", "Reserves and broad money of Argentina, billions", pd.DataFrame({"money": broad_money / 1e9, "reserves": reserves / 1e9}).loc["1991":"2001"], {"money": "Broad money (billions of pesos)", "reserves": "Reserves (billions of dollars)"}, "number", 1)),
        ],
    }

    # 4. the peso after the peg, and consumer prices
    cpi = text_index(economics.get_consumer_price_index(countries="Argentina"))
    cpi_indexed = cpi.loc["2001-01":"2003-12"] / cpi.loc["2001-12"] * 100
    out["arg-peso"] = {
        "type": "tabs",
        "title": "Pesos per US dollar and consumer prices in Argentina",
        "subtitle": "Pesos per dollar, daily, 2 January 2001 to 30 December 2003; and consumer prices, monthly, January 2001 to December 2003, December 2001 = 100",
        "note": [
            "The rate is the number of pesos one dollar buys, so a higher line is a weaker peso. The series has no figures between 9 January and 12 February 2002, when the official rate was 1.40 and the market was closed for part of the time.",
            "Consumer prices were 40.9% higher in December 2002 than in December 2001. Measured as the yearly average against the average of 2001, the rise was 25.9%.",
        ],
        "source": f"{BIS_FX_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Pesos per dollar", chart("line", "Pesos per US dollar", peso.loc["2001-01-02":"2003-12-30"].to_frame("peso"), {"peso": "Pesos per dollar"}, "ratio", 4)),
            tab("Consumer prices", chart("line", "Consumer prices in Argentina", cpi_indexed.to_frame("cpi"), {"cpi": "Consumer prices"}, "number", 1)),
        ],
    }

    # 5. after the default: the debt ratio, the current account, and the default years
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries="Argentina"))
    crises = economics.get_sovereign_debt_crisis()
    crises.index = crises.index.astype(str)
    crises = crises.loc["1816":"2017"]
    default_years = crises["Argentina"].fillna(0)
    out["arg-after"] = {
        "type": "tabs",
        "title": "Government debt, current account and sovereign debt crises of Argentina",
        "subtitle": "Government debt as a percentage of GDP, 1995 to 2010; current account balance as a percentage of GDP, 1995 to 2010; and the running count of sovereign debt crises started, 1816 to 2017",
        "note": [
            "The debt ratio jumped in 2002 because most of the debt was in dollars and the peso had lost most of its dollar value, while GDP is counted in pesos. It fell in 2005 with the debt exchange.",
            "The third tab goes up by one in every year the database marks as the start of a default or restructuring: 1828, 1890, 1951, 1956, 1965, 1982, 1989, 1993, 2001, 2005 and 2014. It follows the dates of Reinhart and Rogoff and of Laeven and Valencia, and the series ends in 2017.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Debt", chart("bar", "Government debt of Argentina, percentage of GDP", debt_ratio.loc["1995":"2010"].to_frame("debt"), {"debt": "Government debt"}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance of Argentina, percentage of GDP", current_account.loc["1995":"2010"].to_frame("balance"), {"balance": "Current account balance"}, "percent", 4)),
            tab("Defaults since 1816", chart("line", "Sovereign debt crises started in Argentina, running count", default_years.cumsum().to_frame("crisis"), {"crisis": "Sovereign debt crises started"}, "amount", 0)),
        ],
    }

    # 6. then and now: 2018 to 2020, and where the peso stands in December 2025
    recent = Economics(start_date="2000-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    recent.index = pd.to_datetime(recent.index.astype(str))
    peso_daily_2025 = recent["Argentina"].dropna().loc["2001-01-01":"2025-12-31"]
    # the last close of each month
    peso_to_2025 = peso_daily_2025.resample("ME").last()
    peso_to_2025.index = peso_to_2025.index.strftime("%Y-%m")
    out["arg-then-now"] = {
        "type": "tabs",
        "title": "Pesos per US dollar and government debt of Argentina",
        "subtitle": "Pesos per dollar, daily, 2 January 2018 to 30 December 2020, and at the end of each month, January 2001 to December 2025, on a logarithmic axis; and government debt as a percentage of GDP, 2015 to 2020",
        "note": [
            "The rate is the number of pesos one dollar buys at the official exchange rate, so a higher line is a weaker peso.",
            "The debt ratio rose from 57.0% of GDP in 2017 to 85.3% in 2018, the year in which a dollar went from 18.93 to 38.15 pesos. The figure for 2020 also carries the fall in output of that year.",
            "The second tab has a logarithmic axis, on which every step is ten times the one before, because a dollar went from one peso in 2001 to 1,459 pesos on 30 December 2025. In December 2023 the official rate went from 366 to about 800 pesos within a few days.",
        ],
        "source": f"{BIS_FX_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("2018 to 2020", chart("line", "Pesos per US dollar", peso.loc["2018-01-02":"2020-12-30"].to_frame("peso"), {"peso": "Pesos per dollar"}, "ratio", 4)),
            tab("2001 to 2025", chart("line", "Pesos per US dollar", peso_to_2025.to_frame("peso"), {"peso": "Pesos per dollar"}, "ratio", 4, log=True)),
            tab("Debt", chart("bar", "Government debt of Argentina, percentage of GDP", debt_ratio.loc["2015":"2020"].to_frame("debt"), {"debt": "Government debt"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    year_2002 = peso.loc["2002-01-02":"2002-12-30"]
    counts = crises.loc[:, crises.notna().all()].sum().astype(int).sort_values(ascending=False, kind="stable")
    change = peso.pct_change()
    facts = {
        "inflation 1985-2005": inflation.loc["1985":"2005"].round(4).to_dict(),
        "inflation avg 1993-2001, 1996-2001": (inflation.loc["1993":"2001"].mean(), inflation.loc["1996":"2001"].mean()),
        "price level 2001 against 1998": (1 + inflation.loc["1999":"2001"]).prod() - 1,
        "reer": reer.loc["1990":"2005"].round(1).to_dict(),
        "reer indexed": reer_indexed.round(1).to_dict(),
        "reer 2001 against 1996, 1998; 2002 against 2001": (reer["2001"] / reer["1996"] - 1, reer["2001"] / reer["1998"] - 1, reer["2002"] / reer["2001"] - 1),
        "real per dollar": {d: real[d] for d in ("1998-12-31", "1999-01-12", "1999-01-13", "1999-01-15", "1999-01-29", "1999-12-30", "2001-12-28")},
        "real value lost 12 Jan to 29 Jan 1999, to end 1999": (1 - real["1999-01-12"] / real["1999-01-29"], 1 - real["1999-01-12"] / real["1999-12-30"]),
        "output indexed": output_indexed.round(1).to_dict(),
        "output changes": output.pct_change().loc["1991":"2008"].round(4).to_dict(),
        "output 2002 against 1998": output["2002"] / output["1998"] - 1,
        "output first year above 1998": output.loc["1999":][output.loc["1999":] > output["1998"]].index[0],
        "output 1998 against 1990": output["1998"] / output["1990"] - 1,
        "unemployment": unemployment.loc["1990":"2008"].round(4).to_dict(),
        "debt ratio": debt_ratio.loc["1990":"2010"].round(4).to_dict(),
        "deficit": deficit.loc["1990":"2005"].round(4).to_dict(),
        "reserves bn": (reserves.loc["1990":"2005"] / 1e9).round(1).to_dict(),
        "reserves change 2000 to 2001": (reserves["2001"] - reserves["2000"], reserves["2001"] / reserves["2000"] - 1),
        "M3 bn": (broad_money.loc["1990":"2005"] / 1e9).round(1).to_dict(),
        "M3 change 2000 to 2001": (broad_money["2001"] - broad_money["2000"], broad_money["2001"] / broad_money["2000"] - 1),
        "reserves over M3": (reserves / broad_money).loc["1991":"2001"].round(3).to_dict(),
        "current account": current_account.loc["1990":"2010"].round(4).to_dict(),
        "peso days": {d: peso[d] for d in ("2001-12-28", "2002-01-09", "2002-02-12", "2002-03-25", "2002-03-28", "2002-06-28", "2002-12-30", "2003-06-30", "2003-12-30", "2004-12-30", "2005-12-29")},
        "peso gap": list(peso.loc["2002-01-07":"2002-02-13"].index),
        "peso max 2002": (year_2002.idxmax(), year_2002.max()),
        "value lost to 12 Feb, peak, end 2002, end 2003": (1 - 1 / peso["2002-02-12"], 1 - 1 / year_2002.max(), 1 - 1 / peso["2002-12-30"], 1 - 1 / peso["2003-12-30"]),
        "debt ratio of 2001 at the rate of end 2002, 90% in dollars": debt_ratio["2001"] * (0.1 + 0.9 * peso["2002-12-30"]),
        "cents at peak, end 2002": (100 / year_2002.max(), 100 / peso["2002-12-30"]),
        "peso range 1992 to 2001": (peso.loc[:"2001-12-28"].min(), peso.loc[:"2001-12-28"].max()),
        "cpi indexed": cpi_indexed.round(1).to_dict(),
        "cpi Dec 2002 on Dec 2001, Dec 2003 on Dec 2002": (cpi["2002-12"] / cpi["2001-12"] - 1, cpi["2003-12"] / cpi["2002-12"] - 1),
        "cpi largest monthly rise 2002": (cpi.pct_change().loc["2002-01":"2002-12"].idxmax(), cpi.pct_change().loc["2002-01":"2002-12"].max()),
        "default years": list(default_years[default_years > 0].index),
        "crisis counts": counts.head(8).to_dict(),
        "countries followed": int(crises.notna().all().sum()),
        "peso 2018-2020": {d: peso[d] for d in ("2017-12-29", "2018-04-25", "2018-06-20", "2018-08-30", "2018-12-28", "2019-08-09", "2019-08-12", "2019-08-30", "2019-12-30", "2020-05-22", "2020-08-31", "2020-12-30")},
        "peso value lost 2018, 2017 to 2020": (1 - peso["2017-12-29"] / peso["2018-12-28"], 1 - peso["2017-12-29"] / peso["2020-12-30"]),
        "peso largest daily rises 2018-2020": change.loc["2018-01-02":"2020-12-30"].nlargest(3).to_dict(),
        "debt ratio 2014-2020": debt_ratio.loc["2014":"2020"].round(4).to_dict(),
        "inflation 2016-2020": inflation.loc["2016":"2020"].round(4).to_dict(),
        "reserves 2016-2020 bn": (reserves.loc["2016":"2020"] / 1e9).round(1).to_dict(),
        "output 2020 against 2017": output["2020"] / output["2017"] - 1,
        "unemployment 2016-2020": unemployment.loc["2016":"2020"].round(4).to_dict(),
        "peso to 2025, last": (peso_to_2025.index[-1], peso_to_2025.iloc[-1], 100 / peso_to_2025.iloc[-1]),
        "peso month ends 2023-2025": peso_to_2025.loc["2023-10":"2025-12"].round(2).to_dict(),
        "peso largest rises over 5 trading days 2001-2025": (peso_daily_2025 / peso_daily_2025.shift(5) - 1).nlargest(8).round(3).to_dict(),
        "peso Dec 2023": peso_daily_2025.loc["2023-12-01":"2023-12-20"].round(2).to_dict(),
        "peso value lost 2017 to 2025": 1 - peso_daily_2025["2017-12-29"] / peso_daily_2025.iloc[-1],
        "current account 2015-2020": current_account.loc["2015":"2020"].round(4).to_dict(),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
