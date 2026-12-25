"""The charts of /articles/english-civil-war-economy.

Writes assets/data/article-charts/english-civil-war-economy.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Bank of England's
millennium of macroeconomic data and the Global Macro Database, so no key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/english-civil-war-economy.py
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

SLUG = "english-civil-war-economy"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD = "Global Macro Database"

REAL_GDP = "Real GDP of England at market prices"
POPULATION = "Population (England)"
EXPORTS = "Export volumes"
IMPORTS = "Import volumes"
CPI = "Consumer price index"
WAGE = "Real consumption wages"
EARNINGS = "Earnings per head"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def base(frame, start="1630", end="1639"):
    return frame / frame.loc[start:end].mean() * 100


def charts() -> dict:
    economics = Economics(start_date="1086-01-01", end_date="2025-12-31")
    data = economics.get_millennium_of_macroeconomic_data(
        series=[REAL_GDP, POPULATION, EXPORTS, IMPORTS, CPI, WAGE, EARNINGS]
    )
    data.index = data.index.astype(str)
    data = data[[REAL_GDP, POPULATION, EXPORTS, IMPORTS, CPI, WAGE, EARNINGS]]
    out = {}
    war = markers(("1642", "War begins"), ("1649", "King executed"))

    # 1. Trade: export and import volumes, average of 1630 to 1639 = 100
    trade = base(data[[EXPORTS, IMPORTS]]).loc["1630":"1670"]
    print("exports 1642-1648 avg:", round(trade.loc["1642":"1648", EXPORTS].mean(), 1), "imports:", round(trade.loc["1642":"1648", IMPORTS].mean(), 1))
    print("imports 1643, 1648:", round(trade.loc["1643", IMPORTS], 1), round(trade.loc["1648", IMPORTS], 1))
    print("exports 1644-1648:", trade.loc["1644":"1648", EXPORTS].round(1).tolist())
    print("exports, imports 1660, 1666:", trade.loc[["1660", "1666"]].round(1).values.tolist())
    out["ecw-trade"] = line(
        "Export and import volumes of England",
        trade,
        {EXPORTS: "Exports", IMPORTS: "Imports"},
        "number",
        1,
        subtitle="England, 1630 to 1670, average of 1630 to 1639 = 100",
        source=BOE,
        note=[
            "The volumes are built from customs records of London and the outports, which survive only for some years. Between those years the dataset fills the gaps with a steady rate of change, so the smooth stretches in the 1640s and 1650s are estimates, and single years say less than the averages over the war.",
        ],
        markers=war,
    )

    # 2. Output: real GDP per person in England, 1630 to 1670, and the long run to 2025
    per_head = data[REAL_GDP] / data[POPULATION]
    index = base(per_head)
    print("gdp per head 1635-1641 avg:", round(index.loc["1635":"1641"].mean(), 1), "1642-1651:", round(index.loc["1642":"1651"].mean(), 1))
    print("gdp per head 1645-1651 avg:", round(index.loc["1645":"1651"].mean(), 1), "1650:", round(index.loc["1650"], 1))
    print("gdp per head 1653-1656 avg:", round(index.loc["1653":"1656"].mean(), 1), "1659:", round(index.loc["1659"], 1))
    print("gdp per head war vs 1637-1641:", round(per_head.loc["1642":"1651"].mean() / per_head.loc["1637":"1641"].mean() - 1, 3))

    # England to 2016 from the Bank of England, carried on to 2025 with the growth of real GDP
    # per person of the United Kingdom in the Global Macro Database
    gmd = economics.get_real_gross_domestic_product_per_capita(countries=["United Kingdom"])["United Kingdom"]
    gmd.index = gmd.index.astype(str)
    growth = gmd.loc["2016":"2025"] / gmd.loc["2016"]
    long_run = pd.concat([index.loc["1630":"2016"], index.loc["2016"] * growth.loc["2017":"2025"]])
    print("gdp per head 2016, 2025 (1630s = 100):", round(long_run.loc["2016"], 0), round(long_run.loc["2025"], 0))
    print("times the 1630s in 2025:", round(long_run.loc["2025"] / 100, 1), "times 1642-1651 avg:", round(long_run.loc["2025"] / index.loc["1642":"1651"].mean(), 1))
    print("gmd 2016-2025 growth:", round(growth.loc["2025"] - 1, 3))
    output_markers = markers(("1642", "War begins"), ("1649", "King executed"), ("1660", "Restoration"))
    out["ecw-output"] = {
        "type": "tabs",
        "title": "Real GDP per person in England",
        "subtitle": "Average of 1630 to 1639 = 100, England, 1630 to 1670 and 1630 to 2025",
        "note": [
            "Real GDP is the Broadberry, Campbell, Klein, Overton and van Leeuwen estimate for England, built up from farming, industry and services. It is divided by the population of England.",
            "The long view runs on to 2025 with the growth of real GDP per person of the United Kingdom in the Global Macro Database, because the Bank of England's series ends in 2016. Its axis is a log scale.",
        ],
        "source": f"{BOE}; {GMD}",
        "tabs": [
            tab("1630 to 1670", line("Real GDP per person in England, 1630 to 1670", pd.DataFrame({"GDP": index.loc["1630":"1670"]}), {"GDP": "Real GDP per person"}, "number", 1, markers=output_markers)),
            tab("1630 to 2025", line("Real GDP per person in England, 1630 to 2025", pd.DataFrame({"GDP": long_run}), {"GDP": "Real GDP per person"}, "number", 1, log=True, markers=markers(("1642", "War begins")))),
        ],
    }

    # 3. Prices and pay: consumer prices, earnings and the real wage, average of 1630 to 1639 = 100
    pay = base(data[[CPI, EARNINGS, WAGE]]).loc["1630":"1670"]
    print("cpi 1645, 1648:", round(pay.loc["1645", CPI], 1), round(pay.loc["1648", CPI], 1), "rise", round(pay.loc["1648", CPI] / pay.loc["1645", CPI] - 1, 3))
    print("wage 1642, 1648, 1649:", round(pay.loc["1642", WAGE], 1), round(pay.loc["1648", WAGE], 1), round(pay.loc["1649", WAGE], 1), "fall 1642-1648", round(pay.loc["1648", WAGE] / pay.loc["1642", WAGE] - 1, 3))
    print("earnings 1645, 1648:", round(pay.loc["1645", EARNINGS], 1), round(pay.loc["1648", EARNINGS], 1))
    print("wage 1654-1656 avg:", round(pay.loc["1654":"1656", WAGE].mean(), 1), "cpi 1654-1655 avg:", round(pay.loc["1654":"1655", CPI].mean(), 1))
    out["ecw-pay"] = line(
        "Consumer prices, earnings and real consumption wages in England",
        pay,
        {CPI: "Consumer prices", EARNINGS: "Earnings per head", WAGE: "Real wage"},
        "number",
        1,
        subtitle="England, 1630 to 1670, average of 1630 to 1639 = 100",
        source=BOE,
        note=[
            "Consumer prices follow a basket of food, fuel and clothing, most of it food, so they move with the harvest. The real consumption wage is the day wage of a labourer divided by those prices: what a day of work bought.",
        ],
        markers=markers(("1642", "War begins"), ("1647", "Bad harvests"), ("1649", "King executed")),
    )

    # 4. Then and now: real GDP per person by years from the start of the English and Spanish civil wars
    spain = economics.get_real_gross_domestic_product_per_capita(countries=["Spain"])["Spain"]
    spain.index = spain.index.astype(str)
    years = range(-5, 21)
    england = (per_head.loc["1637":"1662"] / per_head.loc["1637":"1641"].mean() * 100).values
    spanish = (spain.loc["1931":"1956"] / spain.loc["1931":"1935"].mean() * 100).values
    labels = [f"{y:+d}" if y else "0" for y in years]
    both = pd.DataFrame({"England": england, "Spain": spanish}, index=labels)
    print("england by year", both["England"].round(1).tolist())
    print("spain by year", both["Spain"].round(1).tolist())
    print("spain low:", round(both["Spain"].min(), 1), both["Spain"].idxmin())
    above = [label for label, v in both["Spain"].items() if int(label) > 0 and v >= 100]
    print("spain first year back at 100:", above[:2])
    print("spain 1935 level, 1951, 1952:", round(spain.loc["1935"], 0), round(spain.loc["1951"], 0), round(spain.loc["1952"], 0))
    print("spain 2025 vs 1931-1935:", round(spain.loc["2025"] / spain.loc["1931":"1935"].mean(), 1))
    out["ecw-then-now"] = line(
        "Real GDP per person in England and Spain around their civil wars",
        both,
        {"England": "England from 1642", "Spain": "Spain from 1936"},
        "number",
        1,
        subtitle="By years from the start of the war, average of the five years before it = 100: England 1637 to 1662, Spain 1931 to 1956",
        source=f"{BOE}; {GMD}",
        note=[
            "Year 0 is 1642 for England, when the fighting began in August, and 1936 for Spain, when the war began in July. The base is the average of the five years before, 1637 to 1641 and 1931 to 1935.",
            "The English war ended in 1651 and the Spanish one in April 1939.",
        ],
        xname="Years from the start of the war",
        markers=markers(("0", "War begins")),
    )
    return out


def main() -> None:
    out = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
