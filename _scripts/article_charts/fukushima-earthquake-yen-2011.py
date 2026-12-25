"""The charts of /articles/fukushima-earthquake-yen-2011.

Writes assets/data/article-charts/fukushima-earthquake-yen-2011.json and nothing else.
The exchange rates come from the Bank for International Settlements through the Finance
Toolkit without a key; the Nikkei 225 and Tokyo Electric Power closes need a
FinancialModelingPrep key in the environment.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fukushima-earthquake-yen-2011.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "fukushima-earthquake-yen-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY") or os.environ.get("FINANCIAL_MODELING_PREP_API_KEY")

BIS = "Bank for International Settlements, US dollar exchange rates"
NIKKEI = "Nikkei Inc., daily closes of the Nikkei 225 via FinancialModelingPrep"
TEPCO = "Tokyo Stock Exchange, daily closes of Tokyo Electric Power via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if v is None or pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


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


def closes(ticker: str) -> pd.Series:
    toolkit = Toolkit([ticker], api_key=API_KEY, start_date="2010-06-01", end_date="2025-12-31", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data()["Close"].dropna().astype(float).squeeze()
    close.index = close.index.astype(str)
    return close.sort_index()


def charts() -> tuple[dict, dict]:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out, facts = {}, {}

    economics = Economics(start_date="1994-01-01", end_date="2025-12-31")
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    yen = rates["Japan"].dropna()

    # 1. yen per dollar, January to May 2011
    spring = yen.loc["2011-01-03":"2011-05-31"]
    facts["10 Mar, 17 Mar, 18 Mar"] = yen.loc[["2011-03-10", "2011-03-17", "2011-03-18"]].round(2).to_dict()
    facts["10 to 17 Mar"] = round(yen.loc["2011-03-17"] / yen.loc["2011-03-10"] - 1, 4)
    facts["18 Mar against 17 Mar"] = round(yen.loc["2011-03-18"] / yen.loc["2011-03-17"] - 1, 4)
    facts["lowest before 2011 and its day"] = (yen.loc[:"2010-12-31"].idxmin(), round(yen.loc[:"2010-12-31"].min(), 2))
    facts["high of April 2011"] = (spring.loc["2011-04-01":].idxmax(), round(spring.loc["2011-04-01":].max(), 2))
    facts["31 May 2011"] = round(spring.iloc[-1], 2)
    march_markers = [{"x": "2011-03-11", "label": "Earthquake"}, {"x": "2011-03-18", "label": "G7"}]
    out["fky-march"] = line(
        "Japanese yen per US dollar",
        spring.to_frame("yen"),
        {"yen": "Yen per dollar"},
        "ratio",
        4,
        subtitle="Daily, 3 January to 31 May 2011",
        source=BIS,
        markers=march_markers,
        note=[
            "The rate is the number of yen one dollar buys, so a falling line is a stronger yen. It is one rate a day, so the lowest prices traded during the night of 16 to 17 March are lower than the line shows.",
            f"On 17 March 2011 a dollar bought {yen.loc['2011-03-17']:.2f} yen in this series, fewer than on any earlier day since 1994. The low before that was {yen.loc[:'2010-12-31'].min():.2f} yen, on 1 November 2010. After the Kobe earthquake of January 1995 the low was {yen.loc['1995-01-01':'1995-12-31'].min():.2f} yen, on 18 April 1995.",
        ],
    )

    # 2. the Nikkei 225 and Tokyo Electric Power
    nikkei = closes("^N225")
    tepco = closes("9501.T")
    facts["Nikkei 14 Mar, 15 Mar falls"] = nikkei.pct_change().loc[["2011-03-14", "2011-03-15"]].round(4).to_dict()
    facts["Nikkei 15 Mar against 11 Mar"] = round(nikkei.loc["2011-03-15"] / nikkei.loc["2011-03-11"] - 1, 4)
    facts["Nikkei 16 Mar rise"] = round(nikkei.loc["2011-03-16"] / nikkei.loc["2011-03-15"] - 1, 4)
    facts["Nikkei 31 May against 10 Mar"] = round(nikkei.loc[:"2011-05-31"].iloc[-1] / nikkei.loc["2011-03-10"] - 1, 4)
    after = nikkei.loc["2011-03-11":]
    facts["Nikkei back above 10 Mar close"] = after.index[after >= nikkei.loc["2011-03-10"]][0]
    facts["TEPCO 31 May against 10 Mar"] = round(tepco.loc[:"2011-05-31"].iloc[-1] / tepco.loc["2011-03-10"] - 1, 4)
    facts["TEPCO 10 Mar, 31 May"] = (tepco.loc["2011-03-10"], tepco.loc[:"2011-05-31"].iloc[-1])
    both = pd.DataFrame({"nikkei": nikkei, "tepco": tepco}).loc["2011-03-01":"2011-05-31"].dropna()
    both = both / both.loc["2011-03-10"] * 100
    quake_marker = [{"x": "2011-03-11", "label": "Earthquake"}]
    out["fky-shares"] = {
        "type": "tabs",
        "title": "Nikkei 225 and Tokyo Electric Power",
        "subtitle": "Daily close, 4 January to 31 May 2011; and both from 1 March 2011, 10 March 2011 = 100",
        "source": f"{NIKKEI}; {TEPCO}",
        "note": [
            f"The Nikkei 225 is a price index of 225 large companies listed in Tokyo, without dividends. It closed at {nikkei.loc['2011-03-10']:,.2f} on 10 March 2011, the day before the earthquake, and at {nikkei.loc['2011-03-15']:,.2f} on 15 March. It did not close above the level of 10 March again until {pd.Timestamp(facts['Nikkei back above 10 Mar close']):%-d %B %Y}.",
            f"Tokyo Electric Power ran the Fukushima Daiichi plant. Its shares closed at {tepco.loc['2011-03-10']:,.0f} yen on 10 March and at {tepco.loc[:'2011-05-31'].iloc[-1]:,.0f} yen on 31 May 2011.",
        ],
        "tabs": [
            {**line("Nikkei 225", nikkei.loc["2011-01-04":"2011-05-31"].to_frame("nikkei"), {"nikkei": "Nikkei 225"}, "number", 2, markers=quake_marker), "label": "Nikkei 225"},
            {**line("Nikkei 225 and Tokyo Electric Power, 10 March 2011 = 100", both, {"nikkei": "Nikkei 225", "tepco": "Tokyo Electric Power"}, "number", 1, markers=quake_marker), "label": "With Tokyo Electric Power"},
        ],
    }

    # 3. the rest of 2011, and 2011 to 2025
    year = yen.loc["2011-01-03":"2011-12-30"]
    facts["low of 2011"] = (year.idxmin(), round(year.min(), 2))
    facts["4 Aug rise, 31 Oct rise"] = (round(yen.loc["2011-08-04"] / yen.loc["2011-08-03"] - 1, 4), round(yen.loc["2011-10-31"] / yen.loc["2011-10-28"] - 1, 4))
    facts["30 Dec 2011"] = round(year.iloc[-1], 2)
    long = yen.loc["2011-01-03":"2025-12-31"]
    later = yen.loc["2012-01-01":]
    facts["first day above 85 after 2011"] = later.index[later > 85][0]
    facts["December 2025 average, 31 Dec 2025"] = (round(yen.loc["2025-12-01":"2025-12-31"].mean(), 2), round(yen.loc["2025-12-31"], 2))
    facts["December 2025 average against 17 Mar 2011"] = round(yen.loc["2025-12-01":"2025-12-31"].mean() / yen.loc["2011-03-17"], 2)
    facts["highest 2011 to 2025"] = (long.idxmax(), round(long.max(), 2))
    year_markers = [
        {"x": "2011-03-18", "label": "G7"},
        {"x": "2011-08-04", "label": "Japan alone"},
        {"x": "2011-10-31", "label": "Japan alone"},
    ]
    out["fky-after"] = {
        "type": "tabs",
        "title": "Japanese yen per US dollar",
        "subtitle": "Daily, 3 January to 30 December 2011; and 3 January 2011 to 31 December 2025",
        "source": f"{BIS}; intervention dates from Japan's Ministry of Finance",
        "note": [
            "A falling line is a stronger yen. The markers are the days on which Japan's Ministry of Finance sold yen for dollars: on 18 March 2011 together with the G7, on 4 August and from 31 October 2011 on its own.",
            f"The lowest rate of 2011 was {year.min():.2f} yen per dollar, on 28 October. In December 2025 a dollar bought {yen.loc['2025-12-01':'2025-12-31'].mean():.2f} yen on average.",
        ],
        "tabs": [
            {**line("Yen per US dollar", year.to_frame("yen"), {"yen": "Yen per dollar"}, "ratio", 4, markers=year_markers), "label": "2011"},
            {**line("Yen per US dollar", long.to_frame("yen"), {"yen": "Yen per dollar"}, "ratio", 4, markers=[{"x": "2011-10-31", "label": "Japan alone"}]), "label": "2011 to 2025"},
        ],
    }

    # 4. Then and Now: August 2024 next to March 2011, by trading days from the last close before
    days = 40
    yen_2011 = yen.loc["2011-03-10":].iloc[: days + 1]
    yen_2024 = yen.loc["2024-07-11":].iloc[: days + 1]
    nk_2011 = nikkei.loc["2011-03-10":].iloc[: days + 1]
    nk_2024 = nikkei.loc["2024-07-11":].iloc[: days + 1]
    yen_paths = pd.DataFrame({
        "2011": (yen_2011 / yen_2011.iloc[0] * 100).reset_index(drop=True),
        "2024": (yen_2024 / yen_2024.iloc[0] * 100).reset_index(drop=True),
    })
    nk_paths = pd.DataFrame({
        "2011": (nk_2011 / nk_2011.iloc[0] * 100).reset_index(drop=True),
        "2024": (nk_2024 / nk_2024.iloc[0] * 100).reset_index(drop=True),
    })
    g7_day = list(yen_2011.index).index("2011-03-18")
    aug_day_yen = list(yen_2024.index).index("2024-08-05")
    aug_day_nk = list(nk_2024.index).index("2024-08-05")
    quake_day_nk = list(nk_2011.index).index("2011-03-15")
    facts["yen 10 Jul 2024, 5 Aug 2024, change"] = (round(yen.loc["2024-07-11"], 2), round(yen.loc["2024-08-05"], 2), round(yen.loc["2024-08-05"] / yen.loc["2024-07-11"] - 1, 4))
    facts["yen low of path 2011, 2024 (index)"] = (round(yen_paths["2011"].min(), 1), round(yen_paths["2024"].min(), 1))
    facts["Nikkei 5 Aug 2024 fall"] = round(nikkei.loc["2024-08-05"] / nikkei.loc["2024-08-02"] - 1, 4)
    facts["Nikkei 6 Aug 2024 rise"] = round(nikkei.loc["2024-08-06"] / nikkei.loc["2024-08-05"] - 1, 4)
    facts["Nikkei high of July 2024 and 5 Aug against it"] = (nikkei.loc["2024-07-01":"2024-07-31"].idxmax(), round(nikkei.loc["2024-07-01":"2024-07-31"].max(), 2), round(nikkei.loc["2024-08-05"] / nikkei.loc["2024-07-01":"2024-07-31"].max() - 1, 4))
    facts["worst Nikkei days 2010 to 2025"] = nikkei.pct_change().nsmallest(3).round(4).to_dict()
    facts["Nikkei low of path 2011, 2024 (index)"] = (round(nk_paths["2011"].min(), 1), round(nk_paths["2024"].min(), 1))
    facts["day 40, yen 2011, 2024; Nikkei 2011, 2024"] = (round(yen_paths["2011"].iloc[-1], 1), round(yen_paths["2024"].iloc[-1], 1), round(nk_paths["2011"].iloc[-1], 1), round(nk_paths["2024"].iloc[-1], 1))
    facts["Nikkei 30 Dec 2025"] = nikkei.iloc[-1]
    facts["marker days: G7, 5 Aug yen, 5 Aug Nikkei, 15 Mar Nikkei"] = (g7_day, aug_day_yen, aug_day_nk, quake_day_nk)
    names = {"2011": "Earthquake, 2011", "2024": "Summer of 2024"}
    out["fky-then-now"] = {
        "type": "tabs",
        "title": "Yen per dollar and Nikkei 225 in March 2011 and the summer of 2024",
        "subtitle": "Daily, by trading days from 10 March 2011 and 11 July 2024 (= 100), 40 trading days",
        "source": f"{BIS}; {NIKKEI}",
        "note": [
            "Day 0 is 10 March 2011, the day before the earthquake, and 11 July 2024, a record close of the Nikkei 225 at the time and the last day before the yen began to rise. On the yen tab a falling line is a stronger yen. The trading days of the exchange rates and of the Tokyo market are not quite the same, so the days of the two tabs can differ by one or two.",
            f"A dollar bought {yen.loc['2024-07-11']:.2f} yen on 11 July 2024 and {yen.loc['2024-08-05']:.2f} yen on 5 August, {abs(yen.loc['2024-08-05'] / yen.loc['2024-07-11'] - 1):.0%} fewer. The Nikkei 225 fell {abs(facts['Nikkei 5 Aug 2024 fall']):.1%} on 5 August 2024 and rose {facts['Nikkei 6 Aug 2024 rise']:.1%} the next day.",
        ],
        "tabs": [
            {**line("Yen per US dollar", yen_paths, names, "number", 1, xname="Trading days", markers=[{"x": str(g7_day), "label": "G7, 2011"}, {"x": str(aug_day_yen), "label": "5 August 2024"}]), "label": "Yen per dollar"},
            {**line("Nikkei 225", nk_paths, names, "number", 1, xname="Trading days", markers=[{"x": str(quake_day_nk), "label": "15 March 2011"}, {"x": str(aug_day_nk), "label": "5 August 2024"}]), "label": "Nikkei 225"},
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    for key, value in facts.items():
        print(f"{key}: {value}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
