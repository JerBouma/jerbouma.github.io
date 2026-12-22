"""The charts of /articles/greek-debt-crisis-2010.

Writes assets/data/article-charts/greek-debt-crisis-2010.json and nothing else.
Every series (Global Macro Database, OECD, IMF) comes through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/greek-debt-crisis-2010.py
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

SLUG = "greek-debt-crisis-2010"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
OECD_RATES = "OECD, long-term interest rates"
OECD_JOBS = "OECD, monthly unemployment rates and quarterly unit labour costs"
OECD_GDP = "OECD, quarterly national accounts"
IMF_SOURCE = "IMF, government finance statistics"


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


def text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1995-01-01", end_date="2019-12-31")

    # 1. the budget balance before the rescue, and the borrowing from abroad
    peers = ["Greece", "Portugal", "Germany"]
    balance_all = text(economics.get_government_deficit_to_gdp_ratio(countries=peers))
    balance = balance_all.loc["2000":"2010", peers]
    current_account_all = text(economics.get_current_account_balance_to_gdp_ratio(countries=["Greece"]))
    current_account = current_account_all.loc["2000":"2010", ["Greece"]]
    out["hel-deficit"] = {
        "type": "tabs",
        "title": "Budget balance and current account of Greece",
        "subtitle": "General government budget balance as a share of GDP, Greece, Portugal and Germany, yearly, 2000 to 2010; and the current account balance of Greece as a share of GDP",
        "note": [
            "A negative budget balance is a deficit. These are the figures as they stand after every later revision. The Greek government's forecast for 2009 was a deficit of 3.7% of GDP until October 2009, and Eurostat's first count in April 2010 was 13.6%.",
            "The current account balance is what the whole country, households, companies and government together, earns abroad minus what it spends there. A deficit has to be borrowed from foreigners or paid for by selling assets to them. Greece's was 14.8% of GDP in 2008.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Budget balance", chart("line", "Budget balance", balance, {c: c for c in peers}, "percent", 4)),
            tab("Current account", chart("bar", "Current account balance of Greece", current_account, {"Greece": "Current account balance"}, "percent", 4)),
        ],
    }

    # 2. the 10-year yield of Greece and Germany, and the gap between them
    yields_all = text(economics.get_long_term_interest_rate(countries=["Greece", "Germany"], period="monthly"))
    yields = yields_all.loc["2008-01":"2012-02", ["Greece", "Germany"]].copy()
    yields["Gap"] = (yields["Greece"] - yields["Germany"]) * 100
    out["hel-yields"] = {
        "type": "tabs",
        "title": "10-year government bond yields of Greece and Germany",
        "subtitle": "Yield on 10-year government bonds, monthly average, January 2008 to February 2012; and the Greek yield minus the German yield in percentage points",
        "note": [
            "Each point is the average of a month, so single days were higher and lower. The yield is what a buyer of an existing 10-year bond earns at that day's price.",
            "The series stops in February 2012, the last month before the old bonds were exchanged for new ones with a lower face value.",
        ],
        "source": OECD_RATES,
        "tabs": [
            tab("Yields", chart("line", "10-year yields", yields, {"Greece": "Greece", "Germany": "Germany"}, "percent", 4)),
            tab("Gap", chart("line", "Greek yield minus German yield", yields, {"Gap": "Gap in percentage points"}, "ratio", 2, area=True)),
        ],
    }

    # 3. the budget in euros, the primary balance and output
    spending_ratio = text(economics.get_government_expenditure_to_gdp_ratio(countries=["Greece"]))["Greece"]
    revenue_ratio = text(economics.get_government_revenue_to_gdp_ratio(countries=["Greece"]))["Greece"]
    gdp = text(economics.get_gross_domestic_product(countries=["Greece"]))["Greece"] / 1000
    real_gdp_all = text(economics.get_gross_domestic_product(countries=["Greece"], inflation_adjusted=True))["Greece"]
    dynamics = text(economics.get_government_debt_dynamics(countries=["Greece"]))["Greece"]
    budget = pd.DataFrame({"Spending": spending_ratio * gdp, "Revenue": revenue_ratio * gdp}).loc["2005":"2018"]
    shares = pd.DataFrame({"Spending": spending_ratio, "Revenue": revenue_ratio}).loc["2005":"2018"]
    primary = dynamics.loc["2005":"2018", ["Primary Balance"]]
    real_gdp = (real_gdp_all / real_gdp_all.loc["2008"] * 100).loc["2005":"2018"].to_frame("Real GDP")
    out["hel-budget"] = {
        "type": "tabs",
        "title": "Government spending, revenue and output of Greece",
        "subtitle": "General government spending and revenue in billions of euros, yearly, 2005 to 2018; both as a share of GDP; the budget balance before interest as a share of GDP; and real GDP, 2008 = 100",
        "note": [
            "Spending and revenue in euros are the shares of GDP in the source multiplied by GDP in euros of the same year. Spending includes interest and the support given to banks, which is why 2013 stands out.",
            "The primary balance is the budget balance before interest. It shows what the government controls from year to year, because interest follows from the debt of the past.",
            "Real GDP is output at constant prices, set to 100 in 2008, the highest year. It fell 27.0% between 2008 and 2013. The IMF's evaluation of 2013 notes that real GDP in 2012 was 17% below 2009, where the programme had projected a fall of 5.5%, and that it had assumed each euro of cuts would cost half a euro of output.",
            "The programme of May 2010 asked for spending cuts and tax increases worth 11% of GDP. Spending in euros was 29.4% lower in 2014 than in 2009, and revenue 9.0% lower.",
        ],
        "source": f"{GMD_SOURCE}; {IMF_SOURCE}",
        "tabs": [
            tab("In euros", chart("line", "Spending and revenue", budget, {"Spending": "Spending", "Revenue": "Revenue"}, "number", 1)),
            tab("Share of GDP", chart("line", "Spending and revenue as a share of GDP", shares, {"Spending": "Spending", "Revenue": "Revenue"}, "percent", 4)),
            tab("Primary balance", chart("bar", "Budget balance before interest", primary, {"Primary Balance": "Primary balance"}, "percent", 4)),
            tab("Output", chart("line", "Real GDP", real_gdp, {"Real GDP": "Real GDP"}, "number", 1, area=True)),
        ],
    }

    # 4. the debt ratio, its two halves, and the interest rate against growth
    debt_ratio_all = text(economics.get_government_debt_to_gdp_ratio(countries=["Greece"]))["Greece"]
    debt_all = text(economics.get_government_debt(countries=["Greece"]))["Greece"] / 1000
    debt_ratio = debt_ratio_all.loc["2000":"2018"].to_frame("Debt ratio")
    halves = pd.DataFrame({"Debt": debt_all, "GDP": gdp}).loc["2000":"2018"]
    rates = dynamics.loc["2000":"2018", ["Effective Interest Rate", "Nominal GDP Growth"]]
    # where it stands: the same ratio up to 2025
    recent = Economics(start_date="1995-01-01", end_date="2025-12-31")
    recent_debt = text(recent.get_government_debt(countries=["Greece"]))["Greece"] / 1000
    recent_gdp = text(recent.get_gross_domestic_product(countries=["Greece"]))["Greece"] / 1000
    debt_ratio_2025 = text(recent.get_government_debt_to_gdp_ratio(countries=["Greece"]))["Greece"].loc["2000":"2025"].to_frame("Debt ratio")
    out["hel-debt"] = {
        "type": "tabs",
        "title": "Government debt of Greece",
        "subtitle": "General government debt as a share of GDP, yearly, 2000 to 2018 and 2000 to 2025; debt and GDP in billions of euros; and the average interest rate on the debt next to the growth of GDP in euros",
        "note": [
            "The debt ratio divides the debt at the end of a year by the GDP of that year, both in euros of the day. It rises when the debt grows and also when GDP shrinks.",
            "The fall of the debt in 2012, €51 billion in this series, is the exchange of bonds held by private investors in March of that year for new bonds worth less.",
            "Between 2009 and 2013 the debt in euros grew 6.7% and GDP in euros fell 24.0%, and the ratio went from 128.5% to 180.4%. Had GDP stayed at its level of 2009, the debt of 2013 would have been 137.1% of it.",
            "The average interest rate is the interest paid in a year divided by the debt at the end of the year before. When it is above the growth of GDP, the ratio rises even with a budget that is in balance before interest. From 2001 to 2007 the rate averaged 5.2% and GDP in euros grew 7.6% a year; from 2010 to 2013 the rate averaged 3.6% and GDP shrank 6.6% a year.",
            "The tab 2000 to 2025 runs the same ratio to 2025. Between 2019 and 2025 the debt in euros grew 7.0% and GDP in euros 34.1%.",
        ],
        "source": f"{GMD_SOURCE}; {IMF_SOURCE}",
        "tabs": [
            tab("2000 to 2018", chart("line", "Debt as a share of GDP", debt_ratio, {"Debt ratio": "Debt as a share of GDP"}, "percent", 4, area=True)),
            tab("2000 to 2025", chart("line", "Debt as a share of GDP, 2000 to 2025", debt_ratio_2025, {"Debt ratio": "Debt as a share of GDP"}, "percent", 4, area=True)),
            tab("In euros", chart("line", "Debt and GDP", halves, {"Debt": "Government debt", "GDP": "GDP"}, "number", 1)),
            tab("Interest and growth", chart("line", "Average interest rate and growth of GDP", rates, {"Effective Interest Rate": "Average interest rate on the debt", "Nominal GDP Growth": "Growth of GDP in euros"}, "percent", 4)),
        ],
    }

    # 5. unemployment and unit labour costs
    jobless_all = text(economics.get_unemployment_rate(countries=["Greece", "Germany"], period="monthly"))
    jobless = jobless_all.loc["2008-01":"2018-12", ["Greece", "Germany"]]
    labour_costs_all = text(economics.get_unit_labour_costs(countries=["Greece"]))["Greece"]
    labour_costs_year = labour_costs_all.groupby(labour_costs_all.index.str[:4]).mean()
    labour_costs = (labour_costs_year / labour_costs_year.loc["2010"] * 100).loc["2005":"2018"].to_frame("Unit labour costs")
    account = current_account_all.loc["2005":"2018", ["Greece"]]
    out["hel-jobs"] = {
        "type": "tabs",
        "title": "Unemployment, labour costs and the current account of Greece",
        "subtitle": "Unemployment rate of Greece and Germany, monthly, January 2008 to December 2018; unit labour costs of Greece, yearly average, 2010 = 100, 2005 to 2018; and the current account balance as a share of GDP",
        "note": [
            "The unemployment rate is the share of the labour force without work and looking for it, adjusted for the season.",
            "Unit labour costs are the pay bill per unit of output. The quarterly figures jump around, so the line is the average of the four quarters of each year, set to 100 in 2010.",
        ],
        "source": f"{OECD_JOBS}; {GMD_SOURCE}",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate", jobless, {"Greece": "Greece", "Germany": "Germany"}, "percent", 4)),
            tab("Labour costs", chart("line", "Unit labour costs", labour_costs, {"Unit labour costs": "Unit labour costs"}, "number", 1)),
            tab("Current account", chart("bar", "Current account balance", account, {"Greece": "Current account balance"}, "percent", 4)),
        ],
    }

    # 6. then and now: Portugal's programme of May 2011, to December 2019
    later = ["Portugal", "Greece"]
    growth = text(economics.get_gross_domestic_product_growth(countries=later))[later]
    output = (1 + growth).cumprod()
    output = (output / output.loc["2008Q1"] * 100).loc["2008Q1":"2019Q4"]
    later_debt = text(economics.get_government_debt_to_gdp_ratio(countries=later)).loc["2008":"2019", later]
    later_yields_all = text(economics.get_long_term_interest_rate(countries=["Portugal", "Germany"], period="monthly"))
    later_yields = later_yields_all.loc["2008-01":"2019-12", ["Portugal", "Germany"]]
    later_jobs_all = text(economics.get_unemployment_rate(countries=["Portugal"], period="monthly"))
    later_jobs = later_jobs_all.loc["2008-01":"2019-12", ["Portugal"]]
    later_real = text(economics.get_gross_domestic_product(countries=later, inflation_adjusted=True))[later]
    out["hel-portugal"] = {
        "type": "tabs",
        "title": "Portugal and Greece under their loan programmes",
        "subtitle": "Real GDP of Portugal and Greece, quarterly, first quarter of 2008 = 100, to the fourth quarter of 2019; government debt as a share of GDP, yearly, 2008 to 2019; and the 10-year yield of Portugal and Germany, monthly average, January 2008 to December 2019",
        "note": [
            "Real GDP is built from the OECD's quarterly growth rates and set to 100 in the first quarter of 2008, the highest quarter of both countries before the fall.",
            "Portugal's programme ran from May 2011 to June 2014. Greece was in loan programmes from May 2010 to August 2018.",
        ],
        "source": f"{OECD_GDP}; {GMD_SOURCE}; {OECD_RATES}",
        "tabs": [
            tab("Output", chart("line", "Real GDP", output, {"Portugal": "Portugal", "Greece": "Greece"}, "number", 1)),
            tab("Debt", chart("line", "Debt as a share of GDP", later_debt, {"Portugal": "Portugal", "Greece": "Greece"}, "percent", 4)),
            tab("Yield", chart("line", "10-year yields", later_yields, {"Portugal": "Portugal", "Germany": "Germany"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    d = dynamics
    g = yields_all
    gap_all = ((g["Greece"] - g["Germany"]) * 100).dropna()
    j = jobless_all["Greece"]
    p_out, g_out = output["Portugal"], output["Greece"]
    facts = {
        "balance": balance_all.loc["2000":"2018"].round(4).T.to_dict(),
        "greece mean deficit 2000-2007": balance_all.loc["2000":"2007", "Greece"].mean(),
        "years above -3% 2000-2008": [y for y in balance_all.loc["2000":"2008"].index if balance_all.loc[y, "Greece"] > -0.03],
        "current account": current_account_all.loc["2000":"2018", "Greece"].round(4).to_dict(),
        "yields": yields.round(4).T.to_dict(),
        "gap mean 2008H1, 2003-2007": (gap_all.loc["2008-01":"2008-06"].mean(), gap_all.loc["2003-01":"2007-12"].mean()),
        "yield max": (g.loc["2008-01":"2012-02", "Greece"].max(), g.loc["2008-01":"2012-02", "Greece"].idxmax()),
        "yields 2012-2019 greece": g.loc["2012-03":"2019-12", "Greece"].round(4).iloc[::3].to_dict(),
        "budget": budget.round(1).T.to_dict(),
        "shares": shares.round(4).T.to_dict(),
        "spending 2013 vs 2009, 2014 vs 2009, 2012 vs 2009": (budget.loc["2013", "Spending"] / budget.loc["2009", "Spending"] - 1, budget.loc["2014", "Spending"] / budget.loc["2009", "Spending"] - 1, budget.loc["2012", "Spending"] / budget.loc["2009", "Spending"] - 1),
        "revenue 2014 vs 2009, 2012 vs 2009": (budget.loc["2014", "Revenue"] / budget.loc["2009", "Revenue"] - 1, budget.loc["2012", "Revenue"] / budget.loc["2009", "Revenue"] - 1),
        "gdp euros": gdp.loc["2000":"2018"].round(1).to_dict(),
        "gdp 2013 vs 2009, 2014 vs 2009, 2016 vs 2008": (gdp.loc["2013"] / gdp.loc["2009"] - 1, gdp.loc["2014"] / gdp.loc["2009"] - 1, gdp.loc["2016"] / gdp.loc["2008"] - 1),
        "real gdp 2008=100": real_gdp["Real GDP"].round(1).to_dict(),
        "real gdp 2013 vs 2008, vs 2009": (real_gdp_all.loc["2013"] / real_gdp_all.loc["2008"] - 1, real_gdp_all.loc["2013"] / real_gdp_all.loc["2009"] - 1),
        "dynamics": d.loc["2000":"2018"].round(4).T.to_dict(),
        "primary balance": primary["Primary Balance"].round(4).to_dict(),
        "debt ratio": debt_ratio["Debt ratio"].round(4).to_dict(),
        "debt euros": debt_all.loc["2000":"2018"].round(1).to_dict(),
        "debt 2013 vs 2009, 2011 vs 2009": (debt_all.loc["2013"] / debt_all.loc["2009"] - 1, debt_all.loc["2011"] / debt_all.loc["2009"] - 1),
        "ratio 2013 with gdp of 2009": debt_all.loc["2013"] / gdp.loc["2009"],
        "ratio 2011 with gdp of 2009": debt_all.loc["2011"] / gdp.loc["2009"],
        "mean r, g 2001-2007; 2010-2013": (rates.loc["2001":"2007"].mean().round(4).to_dict(), rates.loc["2010":"2013"].mean().round(4).to_dict()),
        "debt ratio to 2025": debt_ratio_2025["Debt ratio"].loc["2018":"2025"].round(4).to_dict(),
        "debt, gdp 2025 vs 2019": (recent_debt.loc["2025"] / recent_debt.loc["2019"] - 1, recent_gdp.loc["2025"] / recent_gdp.loc["2019"] - 1),
        "jobless greece yearly": text(economics.get_unemployment_rate(countries=["Greece"], period="yearly")).loc["2005":"2019", "Greece"].round(4).to_dict(),
        "jobless max/min": (j.loc["2008-01":"2018-12"].max(), j.loc["2008-01":"2018-12"].idxmax(), j.loc["2008-01":"2010-12"].min(), j.loc["2008-01":"2010-12"].idxmin()),
        "jobless 2010-04, 2010-05, 2018-08, 2018-12": (j.loc["2010-04"], j.loc["2010-05"], j.loc["2018-08"], j.loc["2018-12"]),
        "jobless germany 2008-01, 2013-07, 2018-12": (jobless.loc["2008-01", "Germany"], jobless.loc["2013-07", "Germany"], jobless.loc["2018-12", "Germany"]),
        "months greece >= 25%": int((j.loc["2008-01":"2018-12"] >= 0.25).sum()),
        "first/last month >= 25%": (j[j >= 0.25].index.min(), j[j >= 0.25].index.max()),
        "labour costs 2010=100": labour_costs["Unit labour costs"].round(1).to_dict(),
        "labour costs max": (labour_costs["Unit labour costs"].idxmax(), labour_costs["Unit labour costs"].max()),
        "output": output.round(1).T.to_dict(),
        "portugal min": (p_out.idxmin(), p_out.min(), p_out.loc["2010Q1":"2011Q1"].max(), p_out.loc["2010Q1":"2011Q1"].idxmax()),
        "portugal first quarter back at 100": p_out.loc["2013Q1":][p_out.loc["2013Q1":] >= 100].index.min(),
        "greece min": (g_out.idxmin(), g_out.min(), g_out.loc["2019Q4"]),
        "later real yearly 2008=100": (later_real / later_real.loc["2008"] * 100).loc["2008":"2019"].round(1).T.to_dict(),
        "later debt": later_debt.round(4).T.to_dict(),
        "portugal debt max": (later_debt["Portugal"].idxmax(), later_debt["Portugal"].max()),
        "portugal yield max": (later_yields["Portugal"].max(), later_yields["Portugal"].idxmax()),
        "portugal yields": later_yields.loc[["2011-04", "2011-05", "2012-01", "2014-05", "2017-12", "2019-12"]].round(4).T.to_dict(),
        "portugal jobless max, 2011-05, 2014-05, 2019-12": (later_jobs["Portugal"].max(), later_jobs["Portugal"].idxmax(), later_jobs.loc["2011-05", "Portugal"], later_jobs.loc["2014-05", "Portugal"], later_jobs.loc["2019-12", "Portugal"]),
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
