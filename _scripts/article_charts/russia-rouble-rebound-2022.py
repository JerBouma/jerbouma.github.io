"""The charts of /articles/russia-rouble-rebound-2022.

Writes assets/data/article-charts/russia-rouble-rebound-2022.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: daily exchange rates and
policy rates of the Bank for International Settlements, Russian consumer prices and the
exports and imports of the Global Macro Database. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/russia-rouble-rebound-2022.py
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

SLUG = "russia-rouble-rebound-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, daily exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
CPI = "Bank for International Settlements, consumer prices (Rosstat)"
GMDB = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A chart of the named columns of frame (column: legend name)."""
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
    economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

    fx = economics.get_exchange_rates(countries="Russia", period="daily")
    fx.index = pd.PeriodIndex(fx.index).to_timestamp()
    rouble = fx["Russia"].dropna().rename("Rouble")
    prewar = float(rouble.loc[:"2022-02-23"].iloc[-1])

    policy = economics.get_central_bank_policy_rate(countries="Russia", period="daily")
    policy.index = pd.PeriodIndex(policy.index).to_timestamp()
    policy = policy["Russia"].ffill()

    inflation = economics.get_inflation_rate(countries="Russia", period="monthly")["Russia"]
    inflation.index = pd.PeriodIndex(inflation.index, freq="M").to_timestamp()

    # 1. Roubles per dollar, daily, January to June 2022, with the level of 23 February
    fall = rouble.loc["2022-01-03":"2022-06-30"].to_frame()
    fall["Pre-war"] = prewar
    out["rrb-fall"] = {
        **reference(
            chart(
                "Russian roubles per US dollar",
                days(fall),
                {"Rouble": "Roubles per dollar", "Pre-war": "Level of 23 February"},
                "number",
                3,
                markers=markers(("2022-02-24", "Invasion")),
                min=40,
                max=130,
            )
        ),
        "subtitle": "Roubles per US dollar, daily, 3 January to 30 June 2022, with the level of 23 February 2022",
        "note": [
            "A higher line means a dollar cost more roubles, so the rouble was weaker. The BIS takes the official rate the Bank of Russia sets each day, which also has values for some Saturdays.",
            f"On 23 February 2022, the day before the invasion, a dollar cost {prewar:.2f} roubles. The highest value was 120.38 on 11 March 2022, when a rouble was worth a third less in dollars. From 8 April the rate was below the pre-war level again, and on 30 June it was 51.16.",
        ],
        "source": BIS_FX,
    }

    # 2. Key rate at the end of each month and inflation, January 2021 to December 2023
    rate = pd.DataFrame(
        {
            "Key rate": policy.groupby(policy.index.to_period("M")).last(),
            "Inflation": inflation.groupby(inflation.index.to_period("M")).last(),
        }
    )
    rate.index = rate.index.to_timestamp()
    out["rrb-rate"] = {
        **chart(
            "Russian key rate and inflation",
            months(rate.loc["2021-01-01":"2023-12-31"]),
            {"Key rate": "Key rate", "Inflation": "Inflation"},
            "percent",
            4,
            markers=markers(("2022-02", "Rate to 20%"), ("2023-08", "Rate to 12%")),
        ),
        "subtitle": "Percent, key rate of the Bank of Russia at the end of each month and inflation against the same month a year earlier, January 2021 to December 2023",
        "note": [
            "The key rate is the Bank of Russia's rate for its one-week auctions. It went from 9.5% to 20% on 28 February 2022 and was cut in five steps to 8% by the end of July 2022 and to 7.5% in September.",
            "Inflation is the change in consumer prices against the same month a year earlier. It peaked at 17.9% in April 2022.",
        ],
        "source": f"{BIS_RATES}; {CPI}",
    }

    # 3. Exports and imports of goods and services, billions of US dollars, 2015 to 2024
    exports = economics.get_exports(countries="Russia", usd=True)["Russia"] / 1_000
    imports = economics.get_imports(countries="Russia", usd=True)["Russia"] / 1_000
    trade = pd.DataFrame({"Exports": exports, "Imports": imports})
    trade.index = trade.index.astype(str)
    trade = trade.loc["2015":"2024"]
    out["rrb-trade"] = {
        **chart(
            "Russian exports and imports",
            trade,
            {"Exports": "Exports", "Imports": "Imports"},
            "number",
            1,
            kind="bar",
            markers=markers(("2022", "Invasion")),
        ),
        "subtitle": "Exports and imports of goods and services, billions of US dollars, 2015 to 2024",
        "note": [
            f"Exports rose to ${trade.loc['2022', 'Exports']:.0f} billion in 2022, the most since at least 1990, while imports fell to ${trade.loc['2022', 'Imports']:.0f} billion. The gap of ${trade.loc['2022', 'Exports'] - trade.loc['2022', 'Imports']:.0f} billion was the largest since at least 1990, the first year in the data.",
            "The figures are yearly, so they hide how far imports fell in the spring of 2022 and how they came back through other countries later in the year.",
        ],
        "source": GMDB,
    }

    # 4. The rouble after the rebound: daily 2022 to 2023 and by monthly average 2021 to 2025
    slide = rouble.loc["2022-01-03":"2023-12-31"].to_frame()
    slide["Pre-war"] = prewar
    monthly = rouble.loc["2021-01-01":"2025-12-31"]
    monthly = monthly.groupby(monthly.index.to_period("M")).mean().to_frame()
    monthly.index = monthly.index.to_timestamp()
    monthly["Pre-war"] = prewar
    out["rrb-slide"] = {
        "type": "tabs",
        "title": "Russian roubles per US dollar",
        "subtitle": "Roubles per US dollar, with the level of 23 February 2022, daily from 2022 to 2023 and by monthly average from 2021 to 2025",
        "note": [
            "A higher line means a weaker rouble. The strongest value after the invasion was 51.16 roubles per dollar on 30 June 2022. The rate passed 100 in August 2023, and the highest value in 2023 was 101.36 on 10 October.",
            f"On 29 November 2024 a dollar cost 109.58 roubles, the most in the period. On 31 December 2025 it cost {rouble.loc['2025-12-31']:.2f}.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "2022 to 2023",
                reference(
                    chart(
                        "Russian roubles per US dollar",
                        days(slide),
                        {"Rouble": "Roubles per dollar", "Pre-war": "Level of 23 February 2022"},
                        "number",
                        3,
                        markers=markers(("2022-02-24", "Invasion"), ("2022-06-30", "Strongest"), ("2023-08-15", "Rate to 12%")),
                        min=40,
                        max=130,
                    )
                ),
            ),
            tab(
                "2021 to 2025",
                reference(
                    chart(
                        "Russian roubles per US dollar",
                        months(monthly),
                        {"Rouble": "Roubles per dollar", "Pre-war": "Level of 23 February 2022"},
                        "number",
                        3,
                        markers=markers(("2022-02", "Invasion"), ("2023-08", "Rate to 12%"), ("2024-11", "Gazprombank sanctions")),
                        min=40,
                        max=130,
                    )
                ),
            ),
        ],
    }

    # 5. Then and Now: the key rate minus inflation, monthly, January 2021 to December 2025
    real = (rate["Key rate"] - rate["Inflation"]).loc["2021-01-01":"2025-12-31"].to_frame("Real rate")
    out["rrb-then"] = {
        **chart(
            "Russian key rate minus inflation",
            months(real),
            {"Real rate": "Key rate minus inflation"},
            "percent",
            4,
            markers=markers(("2022-02", "Rate to 20%"), ("2024-11", "Gazprombank sanctions")),
        ),
        "subtitle": "Percentage points, key rate at the end of each month minus inflation against the same month a year earlier, January 2021 to December 2025",
        "note": [
            f"In March 2022 the key rate of 20% was {real.loc['2022-03-01', 'Real rate'] * 100:.1f} points above inflation, and from April 2022 to February 2023 the rate was below inflation. In December 2025 the key rate was 16% and inflation {inflation.loc['2025-12-01'] * 100:.1f}%, a gap of {real.loc['2025-12-01', 'Real rate'] * 100:.1f} points.",
            "The key rate is the Bank of Russia's rate at the end of the month; inflation is the change in consumer prices against the same month a year earlier, a measure that looks back.",
        ],
        "source": f"{BIS_RATES}; {CPI}",
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT} with {len(data['charts'])} charts")


if __name__ == "__main__":
    main()
