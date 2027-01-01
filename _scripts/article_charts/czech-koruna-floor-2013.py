"""The charts of /articles/czech-koruna-floor-2013.

Writes assets/data/article-charts/czech-koruna-floor-2013.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: daily exchange rates and
policy rates of the Bank for International Settlements, Eurostat's harmonised index of
consumer prices and the World Bank's total reserves. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/czech-koruna-floor-2013.py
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

SLUG = "czech-koruna-floor-2013"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, daily exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
EUROSTAT = "Eurostat, harmonised index of consumer prices (HICP)"
WORLD_BANK = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"

FLOOR = 27.0  # koruna per euro, the Czech National Bank's floor from 7 November 2013 to 6 April 2017
TARGET = 0.02  # the Czech National Bank's inflation target


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def days(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m-%d")
    return frame


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m")
    return frame


def reference(spec, start=1):
    for line in spec["series"][start:]:
        line["reference"] = True
    return spec


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2008-01-01", end_date="2025-12-31")

    dollar = economics.get_exchange_rates(countries=["Czech Republic", "Euro Area"], period="daily")
    dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()
    koruna = (dollar["Czech Republic"] / dollar["Euro Area"]).dropna().rename("Koruna")

    policy = economics.get_central_bank_policy_rate(countries="Czech Republic", period="daily")
    policy.index = pd.PeriodIndex(policy.index).to_timestamp()
    policy = policy["Czech Republic"].ffill()

    inflation = economics.get_inflation_rate(countries="Czech Republic", period="monthly")["Czech Republic"]
    inflation.index = pd.PeriodIndex(inflation.index, freq="M").to_timestamp()

    # 1. Policy rate at the end of each month and inflation, January 2008 to October 2013
    zero = pd.DataFrame(
        {
            "Policy rate": policy.groupby(policy.index.to_period("M")).last(),
            "Inflation": inflation.groupby(inflation.index.to_period("M")).last(),
        }
    )
    zero.index = zero.index.to_timestamp()
    zero = zero.loc["2008-01-01":"2013-10-31"]
    out["ckf-zero"] = {
        **chart(
            "Czech policy rate and inflation",
            months(zero),
            {"Policy rate": "Policy rate", "Inflation": "Inflation"},
            "percent",
            4,
            markers=markers(("2012-11", "Rate at 0.05%")),
        ),
        "subtitle": "Percent, policy rate at the end of each month and inflation against the same month a year earlier, January 2008 to October 2013",
        "note": [
            "The policy rate is the Czech National Bank's two-week repo rate. It was cut in steps from 3.75% in 2008 to 0.05% from 2 November 2012, the level the bank called technical zero.",
            "Inflation is the change in the harmonised index of consumer prices against the same month a year earlier. The bank targets 2% for its own national consumer price index, which moves close to it.",
        ],
        "source": f"{BIS_RATES}; {EUROSTAT}",
    }

    # 2. Koruna per euro: daily 2012 to 2018 and by month 2012 to 2025, with the floor of 27
    daily = koruna.loc["2012-01-01":"2018-12-31"].to_frame()
    daily["Floor"] = FLOOR
    monthly = koruna.loc["2012-01-01":"2025-12-31"].groupby(koruna.loc["2012-01-01":"2025-12-31"].index.to_period("M")).mean().to_frame()
    monthly.index = monthly.index.to_timestamp()
    monthly["Floor"] = FLOOR
    out["ckf-floor"] = {
        "type": "tabs",
        "title": "Czech koruna per euro",
        "subtitle": "Koruna per euro, with the floor of 27, daily from 2012 to 2018 and by monthly average from 2012 to 2025",
        "note": [
            "A higher line means a euro cost more koruna, so the koruna was weaker. The rate is the BIS rate of koruna per US dollar divided by its rate of euros per US dollar on the same day.",
            "On 7 November 2013 a euro went from 25.78 to 26.85 koruna, and it stayed at 27 or a little above until the floor ended on 6 April 2017. On 31 December 2025 it cost 24.24 koruna.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "2012 to 2018",
                reference(
                    chart(
                        "Czech koruna per euro",
                        days(daily),
                        {"Koruna": "Koruna per euro", "Floor": "Floor of 27"},
                        "number",
                        3,
                        markers=markers(("2013-11-07", "Floor"), ("2017-04-06", "Exit")),
                        min=24,
                        max=29,
                    )
                ),
            ),
            tab(
                "2012 to 2025",
                reference(
                    chart(
                        "Czech koruna per euro",
                        months(monthly),
                        {"Koruna": "Koruna per euro", "Floor": "Floor of 27"},
                        "number",
                        3,
                        markers=markers(("2013-11", "Floor"), ("2017-04", "Exit")),
                        min=23,
                        max=29,
                    )
                ),
            ),
        ],
    }

    # 3. Inflation against the target of 2%, 2012 to 2018 and 2012 to 2025
    prices = inflation.to_frame("Inflation")
    prices["Target"] = TARGET
    out["ckf-inflation"] = {
        "type": "tabs",
        "title": "Czech inflation",
        "subtitle": "Percent, change in consumer prices against the same month a year earlier, with the target of 2%, 2012 to 2018 and 2012 to 2025",
        "note": [
            "Inflation is the change in the harmonised index of consumer prices against the same month a year earlier. The Czech National Bank targets 2% for its national consumer price index, which moves close to this one.",
            "Inflation fell to close to zero in 2014 and stayed there until the autumn of 2016. It reached 2% in December 2016, four months before the floor ended. In January 2023 it peaked at 19.1%, and in December 2025 it was 1.7%.",
        ],
        "source": EUROSTAT,
        "tabs": [
            tab(
                "2012 to 2018",
                reference(
                    chart(
                        "Czech inflation",
                        months(prices.loc["2012-01-01":"2018-12-31"]),
                        {"Inflation": "Inflation", "Target": "Target of 2%"},
                        "percent",
                        4,
                        markers=markers(("2013-11", "Floor"), ("2017-04", "Exit")),
                    )
                ),
            ),
            tab(
                "2012 to 2025",
                reference(
                    chart(
                        "Czech inflation",
                        months(prices.loc["2012-01-01":"2025-12-31"]),
                        {"Inflation": "Inflation", "Target": "Target of 2%"},
                        "percent",
                        4,
                        markers=markers(("2013-11", "Floor"), ("2017-04", "Exit"), ("2022-02", "Invasion of Ukraine")),
                    )
                ),
            ),
        ],
    }

    # 4. Total reserves including gold, end of year, 2008 to 2025, in billions of US dollars
    reserves = economics.get_foreign_exchange_reserves(countries="Czech Republic")["Czech Republic"] / 1_000
    reserves.index = reserves.index.astype(str)
    reserves = reserves.loc["2008":"2025"].to_frame("Reserves")
    out["ckf-reserves"] = {
        **chart(
            "Czech reserves",
            reserves,
            {"Reserves": "Total reserves"},
            "number",
            1,
            kind="bar",
            markers=markers(("2013", "Floor"), ("2017", "Exit"), ("2022", "Koruna defended")),
        ),
        "subtitle": "Total reserves including gold, billions of US dollars, end of year, 2008 to 2025",
        "note": [
            "Reserves are counted in US dollars at the end of each year, so they also move with the dollar's value of the euro, in which the Czech National Bank holds most of them, and with the gold price.",
            "They rose from $86 billion at the end of 2016 to $148 billion at the end of 2017, most of it bought in the first three months of 2017. In 2022 they fell to $140 billion from $174 billion, and at the end of 2025 they stood at $176 billion.",
        ],
        "source": WORLD_BANK,
    }

    # 5. Then and Now: the koruna and the policy rate, daily, 2021 to 2023
    then = koruna.loc["2021-01-01":"2023-12-31"].to_frame()
    rate = policy.loc["2021-01-01":"2023-12-31"].to_frame("Policy rate")
    rate = rate[rate.index.dayofweek < 5]
    out["ckf-then"] = {
        "type": "tabs",
        "title": "The koruna and the Czech policy rate",
        "subtitle": "Koruna per euro and the policy rate in percent, daily, January 2021 to December 2023",
        "note": [
            "A higher koruna line means a weaker koruna. The rate is the BIS rate of koruna per US dollar divided by its rate of euros per US dollar on the same day.",
            "The policy rate is the Czech National Bank's two-week repo rate, carried forward over days without a value. It rose from 0.25% in June 2021 to 7% from 23 June 2022 and was first cut, to 6.75%, in December 2023.",
        ],
        "source": f"{BIS_FX}; {BIS_RATES}",
        "tabs": [
            tab(
                "Koruna per euro",
                chart(
                    "Czech koruna per euro",
                    days(then),
                    {"Koruna": "Koruna per euro"},
                    "number",
                    3,
                    markers=markers(("2022-02-24", "Invasion of Ukraine")),
                    min=23,
                    max=27,
                ),
            ),
            tab(
                "Policy rate",
                chart(
                    "Czech policy rate",
                    days(rate),
                    {"Policy rate": "Policy rate"},
                    "percent",
                    4,
                    markers=markers(("2022-02-24", "Invasion of Ukraine")),
                ),
            ),
        ],
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT} with {len(data['charts'])} charts")


if __name__ == "__main__":
    main()
