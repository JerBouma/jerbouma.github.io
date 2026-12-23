"""The charts of /articles/german-reunification-bundesbank.

Writes assets/data/article-charts/german-reunification-bundesbank.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/german-reunification-bundesbank.py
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

SLUG = "german-reunification-bundesbank"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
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


def text_index(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def daily(frame):
    frame = frame.astype(float)
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame


def day_labels(frame):
    frame = frame.copy()
    frame.index = [d.strftime("%Y-%m-%d") for d in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")

    rates = daily(economics.get_central_bank_policy_rate(period="daily"))
    inflation = text_index(economics.get_inflation_rate(period="yearly", rounding=8))
    growth = text_index(economics.get_gross_domestic_product(inflation_adjusted=True, growth=True, rounding=8))
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(rounding=8))
    debt = text_index(economics.get_government_debt_to_gdp_ratio(rounding=8))
    unemployment = text_index(economics.get_unemployment_rate(period="yearly", rounding=8))

    # 1. the Bundesbank's rate, business days 1988 to 1994
    germany = rates.loc["1988-01-01":"1994-12-31", ["Germany"]].dropna()
    germany = germany[germany.index.dayofweek < 5]
    facts["rate_start_1988"] = germany["Germany"].iloc[0]
    facts["rate_low_1988"] = (germany["Germany"].loc["1988"].idxmin(), germany["Germany"].loc["1988"].min())
    facts["rate_before_wall"] = germany["Germany"].loc[:"1989-11-08"].iloc[-1]
    facts["rate_29jun90"] = germany["Germany"].loc[:"1990-06-29"].iloc[-1]
    facts["rate_peak"] = (germany["Germany"].loc["1990":"1993"].idxmax(), germany["Germany"].loc["1990":"1993"].max())
    facts["rate_end_1993"] = germany["Germany"].loc[:"1993-12-31"].iloc[-1]
    facts["rate_end_1994"] = germany["Germany"].iloc[-1]
    markers = [
        {"x": "1989-11-09", "label": "Wall opens"},
        {"x": "1990-07-02", "label": "Currency union"},
        {"x": "1992-07-22", "label": "Peak"},
    ]
    out["gru-rate"] = {
        "type": "line",
        "title": "The Bundesbank's policy rate",
        "subtitle": "Rate on its repurchase operations, business days, 1988 to 1994",
        "note": [
            "The rate is the one the Bundesbank charged in its weekly repurchase operations, through which it lent most of the money banks borrowed from it. Its discount and Lombard rates were set above and below it and changed less often.",
            f"It was {facts['rate_low_1988'][1]:.2%} at the start of 1988, {facts['rate_29jun90']:.2%} on the last business day before the currency union and {facts['rate_peak'][1]:.2%} at its peak in July 1992.",
        ],
        "source": BIS,
        **line("The Bundesbank's policy rate", day_labels(germany), {"Germany": "Bundesbank"}, "percent", markers=markers),
    }

    # 2. the bill: current account and government debt, 1985 to 1997
    years = slice("1985", "1997")
    facts["ca_1989"] = current_account.loc["1989", "Germany"]
    facts["ca_1990"] = current_account.loc["1990", "Germany"]
    facts["ca_1991"] = current_account.loc["1991", "Germany"]
    facts["ca_neg_years"] = list(current_account.loc["1991":"2000", "Germany"][current_account.loc["1991":"2000", "Germany"] < 0].index)
    facts["debt_1989"] = debt.loc["1989", "Germany"]
    facts["debt_1990"] = debt.loc["1990", "Germany"]
    facts["debt_1996"] = debt.loc["1996", "Germany"]
    facts["debt_1997"] = debt.loc["1997", "Germany"]
    union = [{"x": "1990", "label": "Currency union"}]
    out["gru-bill"] = {
        "type": "tabs",
        "title": "Germany's current account and government debt",
        "subtitle": "Share of GDP, yearly, 1985 to 1997",
        "note": [
            "The current account is the balance of trade in goods and services plus income from abroad. A surplus means a country lends to the rest of the world, a deficit that it borrows from it.",
            "Up to 1990 the figures are those of West Germany. The rise in debt in 1995 includes the debts of the Treuhand, the agency that sold or closed the eastern state firms, which the federal government took over that year.",
        ],
        "source": GMD,
        "tabs": [
            tab("Current account", line("Current account balance, share of GDP", current_account.loc[years], {"Germany": "Germany"}, "percent", kind="bar", markers=union)),
            tab("Government debt", line("Government debt, share of GDP", debt.loc[years], {"Germany": "Germany"}, "percent", kind="bar", markers=union)),
        ],
    }

    # 3. German inflation, 1985 to 1997 and 1985 to 2025
    facts["infl"] = {y: inflation.loc[y, "Germany"] for y in ["1988", "1989", "1990", "1991", "1992", "1993", "1994", "1995", "2022", "2023", "2024", "2025"]}
    facts["infl_peak_8597"] = (inflation.loc["1985":"1997", "Germany"].idxmax(), inflation.loc["1985":"1997", "Germany"].max())
    facts["infl_max_after_1993"] = (inflation.loc["1994":"2021", "Germany"].idxmax(), inflation.loc["1994":"2021", "Germany"].max())
    facts["growth"] = {y: growth.loc[y, "Germany"] for y in ["1989", "1990", "1991", "1992", "1993", "1994"]}
    facts["unemp"] = {y: unemployment.loc[y, "Germany"] for y in ["1990", "1991", "1992", "1993", "1994", "1997"]}
    out["gru-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Germany",
        "subtitle": "Change in the average price level on the year before, 1985 to 1997 and 1985 to 2025",
        "note": [
            "Each year compares the average price level of that year with the year before. Up to 1990 the figures are those of West Germany, and from the early 1990s of the whole country.",
            f"Inflation peaked at {facts['infl_peak_8597'][1]:.1%} in {facts['infl_peak_8597'][0]}. In 2025 it was {facts['infl']['2025']:.1%}.",
        ],
        "source": GMD,
        "tabs": [
            tab("1985 to 1997", line("Consumer price inflation in Germany", inflation.loc[years], {"Germany": "Germany"}, "percent", kind="bar", markers=union)),
            tab("1985 to 2025", line("Consumer price inflation in Germany", inflation.loc["1985":"2025"], {"Germany": "Germany"}, "percent", kind="bar", markers=[{"x": "1992", "label": "1992"}, {"x": "2022", "label": "2022"}])),
        ],
    }

    # 4. the neighbours: policy rates at the end of each month, the rate after inflation, growth
    neighbours = ["Germany", "France", "Netherlands"]
    month_end = rates.loc["1988-01-01":"1994-12-31", neighbours].resample("ME").last()
    month_end.index = [d.strftime("%Y-%m") for d in month_end.index]
    yearly_rate = rates.loc["1988-01-01":"1996-12-31", neighbours].resample("YE").mean()
    yearly_rate.index = [str(d.year) for d in yearly_rate.index]
    real_rate = yearly_rate - inflation.loc["1988":"1996", neighbours]
    gdp = growth.loc["1988":"1996", ["Germany", "France", "Italy"]]
    facts["real_rate"] = real_rate.round(4).to_dict()
    facts["yearly_rate_1992"] = yearly_rate.loc["1992"].to_dict()
    facts["infl_1992"] = inflation.loc["1992", neighbours].to_dict()
    facts["growth_1993"] = growth.loc["1993", ["Germany", "France", "Italy", "Netherlands", "Spain", "United Kingdom"]].to_dict()
    facts["unemp_fr"] = unemployment.loc["1990":"1994", "France"].to_dict()
    facts["unemp_nl"] = unemployment.loc["1990":"1994", "Netherlands"].to_dict()
    out["gru-europe"] = {
        "type": "tabs",
        "title": "Policy rates, real rates and growth in Germany and its neighbours",
        "subtitle": "Policy rates at the end of each month, 1988 to 1994; yearly average policy rate minus inflation and real GDP growth, 1988 to 1996",
        "note": [
            "The rate after inflation is the average policy rate of a year minus consumer price inflation in that year.",
            "The French rate is the lower of the Banque de France's two official rates, the Dutch one the rate on De Nederlandsche Bank's special advances. Up to 1990 the German figures are those of West Germany.",
        ],
        "source": f"{BIS}; {GMD}",
        "tabs": [
            tab("Policy rates", line("Policy rates", month_end, {"Germany": "Germany", "France": "France", "Netherlands": "Netherlands"}, "percent", markers=[{"x": "1990-07", "label": "Currency union"}, {"x": "1992-09", "label": "Black Wednesday"}])),
            tab("After inflation", line("Policy rate minus inflation", real_rate, {"Germany": "Germany", "France": "France", "Netherlands": "Netherlands"}, "percent")),
            tab("Growth", line("Real GDP growth", gdp, {"Germany": "Germany", "France": "France", "Italy": "Italy"}, "percent", kind="bar")),
        ],
    }

    # 5. then and now: Hong Kong's base rate follows the Federal Reserve, 2021 to 2025
    pegged = rates.loc["2021-01-01":"2025-12-31", ["Hong Kong", "United States"]].dropna()
    pegged = pegged[pegged.index.dayofweek < 5]
    hk_year = rates.loc["2019-01-01":"2025-12-31", ["Hong Kong", "United States"]].resample("YE").mean()
    hk_year.index = [str(d.year) for d in hk_year.index]
    hk_real = hk_year - inflation.loc["2019":"2025", ["Hong Kong", "United States"]]
    facts["hk_start_2022"] = pegged.loc[:"2022-03-16", "Hong Kong"].iloc[-1]
    facts["hk_peak"] = (pegged["Hong Kong"].idxmax(), pegged["Hong Kong"].max())
    facts["hk_end_2025"] = pegged["Hong Kong"].iloc[-1]
    facts["us_end_2025"] = pegged["United States"].iloc[-1]
    facts["hk_real"] = hk_real.round(4).to_dict()
    facts["hk_infl"] = inflation.loc["2019":"2025", "Hong Kong"].to_dict()
    facts["hk_growth"] = growth.loc["2019":"2025", "Hong Kong"].to_dict()
    facts["hk_unemp"] = unemployment.loc["2019":"2025", "Hong Kong"].to_dict()
    hk_growth = growth.loc["2019":"2025", ["Hong Kong", "United States"]]
    out["gru-hong-kong"] = {
        "type": "tabs",
        "title": "Hong Kong's base rate and the Federal Reserve",
        "subtitle": "Policy rates on business days, 2021 to 2025; yearly average policy rate minus inflation and real GDP growth, 2019 to 2025",
        "note": [
            "Hong Kong's rate is the Base Rate of the Hong Kong Monetary Authority, which follows the lower end of the Federal Reserve's target range. The American rate is the middle of that range.",
            f"The Hong Kong rate rose from {facts['hk_start_2022']:.2%} before the first American rise in March 2022 to {facts['hk_peak'][1]:.2%} in July 2023, and it was {facts['hk_end_2025']:.2%} at the end of 2025.",
        ],
        "source": f"{BIS}; {GMD}",
        "tabs": [
            tab("Policy rates", line("Policy rates", day_labels(pegged), {"Hong Kong": "Hong Kong", "United States": "United States"}, "percent", markers=[{"x": "2022-03-17", "label": "First rise"}, {"x": "2023-07-27", "label": "Peak"}])),
            tab("After inflation", line("Policy rate minus inflation", hk_real, {"Hong Kong": "Hong Kong", "United States": "United States"}, "percent")),
            tab("Growth", line("Real GDP growth", hk_growth, {"Hong Kong": "Hong Kong", "United States": "United States"}, "percent", kind="bar")),
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()
