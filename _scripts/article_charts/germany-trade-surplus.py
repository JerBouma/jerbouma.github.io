"""The charts of /articles/germany-trade-surplus.

Writes assets/data/article-charts/germany-trade-surplus.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Global Macro Database's current
account balances, investment and GDP (yearly), the OECD's unit labour costs (quarterly) and its
terms of trade (monthly). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/germany-trade-surplus.py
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

SLUG = "germany-trade-surplus"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen)"
ULC = "OECD, unit labour costs"
TOT = "OECD, terms of trade"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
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


def as_str(frame):
    frame = frame.astype(float)
    frame.index = [str(i) for i in frame.index]
    return frame


def pct(value) -> str:
    return f"{value * 100:.1f}%"


def charts() -> dict:
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31", rounding=None)
    out = {}

    # 1. Germany's current account balance, 1980 to 2020 and 1980 to 2025
    balances = as_str(economics.get_current_account_balance_to_gdp_ratio(
        countries=["Germany", "Italy", "Spain", "China", "Japan"]))
    germany = balances[["Germany"]]
    peak = germany["Germany"].idxmax()
    low = germany["Germany"].loc["1991":"2001"].idxmin()
    names = {"Germany": "Germany"}
    events = markers(("1990", "Reunification"), ("1999", "Euro"))
    out["gts-balance"] = {
        "type": "tabs",
        "title": "Current account balance of Germany",
        "subtitle": "% of GDP, yearly, 1980 to 2020, and 1980 to 2025",
        "note": [
            "The current account is the trade balance in goods and services plus the income and transfers from abroad, as a share of GDP. Figures up to 1990 are for West Germany.",
            f"The surplus was {pct(germany.loc['1989', 'Germany'])} in 1989. After reunification the balance turned to a deficit, the largest in {low} at {pct(germany.loc[low, 'Germany'])}, and it was positive again from 2002. Its highest was {pct(germany.loc[peak, 'Germany'])} in {peak}; other statistics, such as the Bundesbank's, put that year a little lower.",
            f"In 2025 the surplus was {pct(germany.loc['2025', 'Germany'])} of GDP, a first estimate.",
        ],
        "source": GMD,
        "tabs": [
            tab("1980 to 2020", line("Current account balance of Germany", germany.loc["1980":"2020"], names, "percent", markers=events)),
            tab("1980 to 2025", line("Current account balance of Germany", germany.loc["1980":"2025"], names, "percent",
                                     markers=events + markers(("2022", "Energy shock")))),
        ],
    }

    # 2. Unit labour costs of Germany, Italy and Spain, average of 1999 = 100
    costs = as_str(economics.get_unit_labour_costs(countries=["Germany", "Italy", "Spain"])).loc["1999Q1":"2025Q4"]
    costs = costs / costs.loc["1999Q1":"1999Q4"].mean() * 100
    q = lambda frame, year: frame.loc[f"{year}Q1":f"{year}Q4"].mean()  # noqa: E731
    c07, c19, c25 = q(costs, 2007), q(costs, 2019), q(costs, 2025)
    names = {"Germany": "Germany", "Italy": "Italy", "Spain": "Spain"}
    cost_events = markers(("2003Q1", "Agenda 2010"), ("2008Q3", "Lehman"))
    out["gts-costs"] = {
        "type": "tabs",
        "title": "Unit labour costs of Germany, Italy and Spain",
        "subtitle": "Index, average of 1999 = 100, quarterly, 1999 to 2008, and 1999 to 2025",
        "note": [
            "Unit labour costs are what employers pay their staff, including social contributions, for each unit of output, in the country's own currency. They rise when pay rises faster than output per hour.",
            f"On the average of 2007, costs stood at {c07['Germany']:.0f} in Germany, {c07['Italy']:.0f} in Italy and {c07['Spain']:.0f} in Spain. In 2019 they were {c19['Germany']:.0f}, {c19['Italy']:.0f} and {c19['Spain']:.0f}, and in 2025 {c25['Germany']:.0f}, {c25['Italy']:.0f} and {c25['Spain']:.0f}.",
            "The base year is a choice. German costs had risen fast after reunification, so Germany entered the euro with costs that were high against the others, and part of the later restraint made up for that.",
        ],
        "source": ULC,
        "tabs": [
            tab("1999 to 2008", line("Unit labour costs", costs.loc["1999Q1":"2008Q4"], names, "number", digits=1, markers=cost_events)),
            tab("1999 to 2025", line("Unit labour costs", costs, names, "number", digits=1,
                                     markers=cost_events + markers(("2022Q1", "Energy shock")))),
        ],
    }

    # 3. Saving and investment of Germany as a share of GDP, 1991 to 2020
    investment = as_str(economics.get_investment_to_gdp_ratio(countries=["Germany"]))["Germany"]
    saving = germany["Germany"] + investment
    flows = pd.DataFrame({"saving": saving, "investment": investment}).loc["1991":"2020"]
    out["gts-saving"] = line(
        "Saving and investment in Germany",
        flows,
        {"saving": "Saving", "investment": "Investment"},
        "percent",
        subtitle="% of GDP, yearly, 1991 to 2020",
        markers=markers(("1999", "Euro"), ("2005", "Hartz IV")),
        note=[
            "Investment is gross capital formation: new machines, buildings and homes plus the change in inventories. Saving is the current account balance plus investment, which is what the country saves out of its income, by households, companies and the government together. The gap between the two lines is the current account.",
            f"Investment fell from {pct(flows.loc['2000', 'investment'])} of GDP in 2000 to {pct(flows.loc['2005', 'investment'])} in 2005, while saving stayed near {pct(flows.loc['2000', 'saving'])}. From 2005 saving rose, to {pct(flows.loc['2007', 'saving'])} in 2007 and {pct(flows.loc['2018', 'saving'])} in 2018.",
        ],
        source=GMD,
    )

    # 4. Current accounts of Germany, Spain and Italy, 1999 to 2019
    south = balances[["Germany", "Italy", "Spain"]].loc["1999":"2019"]
    gdp = as_str(economics.get_gross_domestic_product(countries=["Germany", "China", "Japan"], usd=True))
    dollars = balances[["Germany", "China", "Japan"]] * gdp / 1000
    out["gts-south"] = line(
        "Current account balances of Germany, Spain and Italy",
        south,
        {"Germany": "Germany", "Italy": "Italy", "Spain": "Spain"},
        "percent",
        subtitle="% of GDP, yearly, 1999 to 2019",
        markers=markers(("2008", "Lehman"), ("2012", "Euro crisis")),
        note=[
            f"Spain's deficit was {pct(south.loc['2007', 'Spain'])} of GDP in 2007 and Spain had a surplus from 2012. Italy's balance went from {pct(south.loc['2010', 'Italy'])} in 2010 to a surplus from 2013. Germany's surplus rose from {pct(south.loc['2007', 'Germany'])} in 2007 to {pct(south.loc['2016', 'Germany'])} in 2016.",
            f"In dollars Germany's surplus was about ${dollars.loc['2016', 'Germany']:.0f} billion in 2016, against ${dollars.loc['2016', 'China']:.0f} billion for China and ${dollars.loc['2016', 'Japan']:.0f} billion for Japan, and it was larger than either from 2016 to 2019 (the share of GDP times GDP in current dollars).",
        ],
        source=GMD,
    )

    # 5. Then and now: Germany's terms of trade, monthly 2019 to 2025, and the balance 2015 to 2025
    terms = as_str(economics.get_terms_of_trade(countries=["Germany"])).loc["2019-01":"2025-12"]
    before = terms["Germany"].loc["2021-01"]
    low_month = terms["Germany"].loc["2021":"2023"].idxmin()
    recent = germany.loc["2015":"2025"]
    out["gts-energy"] = {
        "type": "tabs",
        "title": "Terms of trade and current account of Germany",
        "subtitle": "Terms of trade, index, 2015 = 100, monthly, January 2019 to December 2025; current account, % of GDP, yearly, 2015 to 2025",
        "note": [
            "The terms of trade are the prices of what Germany exports divided by the prices of what it imports. When gas and oil become dearer, the index falls: each unit sold abroad pays for fewer imports.",
            f"The index was {before:.1f} in January 2021 and {terms.loc[low_month, 'Germany']:.1f} in {pd.Period(low_month).strftime('%B %Y')}, its lowest, and {terms.loc['2025-12', 'Germany']:.1f} in December 2025. The surplus fell from {pct(recent.loc['2021', 'Germany'])} of GDP in 2021 to {pct(recent.loc['2022', 'Germany'])} in 2022 and was {pct(recent.loc['2025', 'Germany'])} in 2025, a first estimate.",
        ],
        "source": f"{TOT}; {GMD}",
        "tabs": [
            tab("Terms of trade", line("Terms of trade of Germany", terms, {"Germany": "Germany"}, "number", digits=1,
                                       markers=markers(("2022-02", "Invasion of Ukraine")))),
            tab("Current account", line("Current account balance of Germany", recent, {"Germany": "Germany"}, "percent",
                                        markers=markers(("2022", "Energy shock")))),
        ],
    }

    # numbers for the text
    print("balance", {k: pct(germany.loc[k, "Germany"]) for k in ["1989", "1999", "2001", "2002", "2007", "2016", "2021", "2022", "2024", "2025"]}, "peak", peak, "low", low)
    print("costs 2007", c07.round(1).to_dict(), "2019", c19.round(1).to_dict(), "2025", c25.round(1).to_dict())
    print("flows", flows.loc[["1999", "2000", "2005", "2007", "2016", "2018"]].round(3).to_dict())
    print("south", south.loc[["2007", "2012", "2013", "2016"]].round(3).to_dict())
    print("dollars", dollars.loc["2014":"2025"].round(0).to_dict())
    print("terms", before, low_month, terms.loc[low_month, "Germany"], terms.loc["2025-12", "Germany"], terms["Germany"].loc["2020-01":"2020-12"].max())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
