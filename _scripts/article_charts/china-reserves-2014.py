"""The charts of /articles/china-reserves-2014.

Writes assets/data/article-charts/china-reserves-2014.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the World Bank's total reserves
including gold and reserves in months of imports, the Global Macro Database's current account
balance and the daily exchange rates of the Bank for International Settlements. None of them needs
a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/china-reserves-2014.py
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

SLUG = "china-reserves-2014"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WORLD_BANK = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"
WORLD_BANK_COVER = "World Bank, total reserves in months of imports (from the IMF's International Financial Statistics)"
GMDB = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
BIS_FX = "Bank for International Settlements, daily exchange rates"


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


def yearly(frame):
    frame = frame.copy()
    frame.index = [str(label) for label in frame.index]
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2000-01-01", end_date="2025-12-31")

    # total reserves including gold, from millions to US dollars
    reserves = economics.get_foreign_exchange_reserves(countries="China")["China"] * 1_000_000
    reserves.index = reserves.index.astype(str)

    balance = economics.get_current_account_balance(countries="China", usd=True)
    if "China" in balance.index:
        balance = balance.loc["China"]
    else:
        balance = balance["China"]
    balance.index = balance.index.astype(str)
    balance = balance * 1_000_000

    cover = economics.get_reserves_import_cover(countries="China")
    if "China" in cover.index:
        cover = cover.loc["China"]
    else:
        cover = cover["China"]
    cover.index = cover.index.astype(str)

    rates = economics.get_exchange_rates(countries="China", period="daily")
    rates.index = pd.PeriodIndex(rates.index).to_timestamp()
    yuan = rates["China"].dropna()

    # 1. The build-up: reserves at the end of each year, 2000 to 2014 and 2000 to 2025
    frame = reserves.to_frame("Reserves")
    out["crf-build"] = {
        "type": "tabs",
        "title": "China's reserves",
        "subtitle": "Total reserves including gold, US dollars, end of year, 2000 to 2014 and 2000 to 2025",
        "note": [
            "Reserves are the foreign currency, gold, special drawing rights and IMF position that the People's Bank of China and the State Administration of Foreign Exchange hold, valued in dollars at the end of each year. The dollar value also moves with exchange rates and bond and gold prices.",
            "Year-end points miss the highest month: China's foreign currency reserves alone peaked at $3.99 trillion at the end of June 2014 and were lowest, at $2.998 trillion, at the end of January 2017.",
            "The rise in 2025 is largely the gold price. Without gold, China's foreign currency reserves were $3.36 trillion at the end of December 2025.",
        ],
        "source": WORLD_BANK,
        "tabs": [
            tab(
                "2000 to 2014",
                chart(
                    "China's reserves",
                    yearly(frame.loc["2000":"2014"]),
                    {"Reserves": "Reserves"},
                    "usd",
                    0,
                    kind="bar",
                    markers=markers(("2001", "WTO"), ("2005", "End of peg")),
                ),
            ),
            tab(
                "2000 to 2025",
                chart(
                    "China's reserves",
                    yearly(frame.loc["2000":"2025"]),
                    {"Reserves": "Reserves"},
                    "usd",
                    0,
                    kind="bar",
                    markers=markers(("2014", "Top"), ("2016", "Low")),
                ),
            ),
        ],
    }

    # 2. The yuan per dollar, daily, 2012 to 2017
    window = yuan.loc["2012-01-01":"2017-12-31"].to_frame("Yuan")
    out["crf-yuan"] = chart(
        "Yuan per US dollar",
        days(window),
        {"Yuan": "Yuan per dollar"},
        "ratio",
        4,
        markers=markers(("2014-01-14", "Strongest"), ("2015-08-11", "Devaluation"), ("2017-01-03", "Weakest")),
        min=5.9,
        max=7.1,
    )
    out["crf-yuan"].update(
        {
            "subtitle": "Yuan per US dollar, daily, 2012 to 2017 (a higher line is a weaker yuan)",
            "note": [
                "A higher line means a dollar cost more yuan. The yuan was strongest on 14 January 2014, at 6.04 per dollar, and weakest on 3 January 2017, at 6.96, about 15% weaker.",
                "The rate is the BIS daily series, based on the People's Bank of China's central parity rate.",
            ],
            "source": BIS_FX,
        }
    )

    # 3. Current account balance against the change in reserves, yearly, 2005 to 2019
    flows = pd.DataFrame({"Current account": balance, "Change in reserves": reserves.diff()}).loc["2005":"2019"]
    out["crf-flows"] = {
        **chart(
            "China's current account and the change in its reserves",
            yearly(flows),
            {"Current account": "Current account balance", "Change in reserves": "Change in reserves"},
            "usd",
            0,
            kind="bar",
            markers=markers(("2015", "Devaluation")),
        ),
        "subtitle": "US dollars, current account balance and change in total reserves over the year, 2005 to 2019",
        "note": [
            "The current account balance is what China earned from trade, income and transfers abroad, net. When it is positive and reserves still fall, more money left the country through other channels than came in from trade, or the value of the reserves fell.",
            "The change in reserves is the difference between two year-ends, so it includes changes in value. The State Administration of Foreign Exchange, which counts only transactions, puts the fall at $342.9 billion in 2015 and $443.7 billion in 2016.",
        ],
        "source": f"{GMDB}; {WORLD_BANK}",
    }

    # 4. Reserves in months of imports, yearly, 2000 to 2025
    months = cover.loc["2000":"2025"].to_frame("Cover")
    out["crf-cover"] = {
        **chart(
            "China's reserves in months of imports",
            yearly(months),
            {"Cover": "Months of imports"},
            "number",
            1,
            markers=markers(("2016", "Low of the drain")),
            min=0,
        ),
        "subtitle": "Total reserves including gold divided by a month of imports of goods and services, 2000 to 2025",
        "note": [
            "The usual rule of thumb asks for reserves worth at least three months of imports. The measure leaves out what reserves may also have to cover, such as short-term foreign debt and money that residents can move abroad.",
        ],
        "source": WORLD_BANK_COVER,
    }
    out["crf-cover"]["series"][0]["area"] = True

    # 5. Then and now: the yuan in 2021 to 2023, and both falls side by side
    then = yuan.loc["2021-01-01":"2023-12-31"].to_frame("Yuan")

    def path(start, length=800):
        series = yuan.loc[start:].iloc[: length + 1]
        return pd.Series((series / series.iloc[0] * 100).to_numpy(), index=range(len(series)))

    both = pd.DataFrame({"2014": path("2014-01-14"), "2022": path("2022-02-28")})
    both.index.name = "Trading days"
    out["crf-then"] = {
        "type": "tabs",
        "title": "The yuan's two falls",
        "subtitle": "Yuan per US dollar, daily, 2021 to 2023, and by trading days from the strongest day of 14 January 2014 and 28 February 2022 (that day = 100)",
        "note": [
            "A higher line means a weaker yuan. From its strongest day a dollar bought about 15% more yuan by January 2017, and about 16% more by September 2023.",
            "The People's Bank of China cut the share of foreign currency deposits that banks must hold as reserves from 8% to 6% from 15 September 2022, which put dollars into the market.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "2021 to 2023",
                chart(
                    "Yuan per US dollar",
                    days(then),
                    {"Yuan": "Yuan per dollar"},
                    "ratio",
                    4,
                    markers=markers(("2022-03-16", "First Fed rise"), ("2022-09-15", "Reserve ratio cut")),
                    min=6.2,
                    max=7.4,
                ),
            ),
            tab(
                "Both falls",
                chart(
                    "Yuan per US dollar from its strongest day",
                    both,
                    {"2014": "From 14 January 2014", "2022": "From 28 February 2022"},
                    "number",
                    2,
                    xname="Trading days",
                    min=95,
                    max=120,
                ),
            ),
        ],
    }

    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT} ({len(data['charts'])} charts)")
