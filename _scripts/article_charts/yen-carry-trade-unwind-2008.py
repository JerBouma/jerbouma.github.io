"""The charts of /articles/yen-carry-trade-unwind-2008.

Writes assets/data/article-charts/yen-carry-trade-unwind-2008.json and nothing else.
The exchange rates and policy rates come from the Bank for International Settlements through
the Finance Toolkit, without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/yen-carry-trade-unwind-2008.py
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

SLUG = "yen-carry-trade-unwind-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"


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


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="2005-01-01", end_date="2025-12-31")

    fx = economics.get_exchange_rates(period="daily")[["Japan", "Australia", "New Zealand"]].dropna()
    fx.index = fx.index.astype(str)
    # yen per Australian and per New Zealand dollar: yen per US dollar over Australian (NZ) dollars per US dollar
    aud = fx["Japan"] / fx["Australia"]
    nzd = fx["Japan"] / fx["New Zealand"]
    usd = fx["Japan"]

    rates = economics.get_central_bank_policy_rate(period="daily")[["Japan", "Australia", "United States"]]
    rates.index = rates.index.astype(str)
    rates = rates.ffill().loc["2006-03-09":"2025-12-31"] * 100

    # 1. policy rates
    gap = rates["Australia"] - rates["Japan"]
    facts["gap 20 Jul 2007, 21 Jul 2008, 30 Apr 2009, 10 Jul 2024, 31 Dec 2025"] = [round(gap.loc[:d].iloc[-1], 2) for d in ["2007-07-20", "2008-07-21", "2009-04-30", "2024-07-10", "2025-12-31"]]
    facts["rates 21 Jul 2008"] = rates.loc[:"2008-07-21"].iloc[-1].round(2).to_dict()
    facts["rates 30 Apr 2009"] = rates.loc[:"2009-04-30"].iloc[-1].round(2).to_dict()
    facts["rates 31 Dec 2025"] = rates.iloc[-1].round(2).to_dict()
    facts["Australian changes 2008-2009"] = rates["Australia"].loc["2008-08-01":"2009-12-31"].loc[lambda s: s.diff() != 0].round(2).to_dict()
    names = {"Australia": "Australia", "Japan": "Japan", "United States": "United States"}
    short = rates.loc["2006-03-09":"2009-12-31"]
    long = rates.iloc[::5]  # every fifth trading day keeps the long tab light
    rate_markers = [{"x": "2008-10-08", "label": "Australia cuts by 1 point"}]
    out["ycu-rates"] = {
        "type": "tabs",
        "title": "Central bank policy rates of Australia, Japan and the United States",
        "subtitle": "Daily, %, 9 March 2006 to 2009; and 2006 to 2025",
        "source": BIS_RATES,
        "note": [
            f"The policy rate is the short-term rate each central bank sets: the cash rate target of the Reserve Bank of Australia, the Bank of Japan's short-term policy rate and the Federal Reserve's target for the federal funds rate (the middle of its target range from December 2008). The dates are those on which a new rate took effect, usually the day after the decision. The Japanese series starts on 9 March 2006, when the Bank of Japan went back to steering an interest rate; from 2001 it had targeted the money banks held at it, with the overnight rate close to zero.",
            f"In July 2008 the Australian rate was {rates.loc[:'2008-07-21'].iloc[-1]['Australia']:.2f}% and the Japanese rate {rates.loc[:'2008-07-21'].iloc[-1]['Japan']:.2f}%, a gap of {gap.loc[:'2008-07-21'].iloc[-1]:.2f} percentage points. By the end of April 2009 the gap was {gap.loc[:'2009-04-30'].iloc[-1]:.2f} points, and at the end of 2025 it was {gap.iloc[-1]:.2f} points.",
        ],
        "tabs": [
            {**line("Policy rates", short, names, "percent_value", 2, markers=rate_markers), "label": "2006 to 2009"},
            {**line("Policy rates", long, names, "percent_value", 2), "label": "2006 to 2025"},
        ],
    }

    # 2. yen per Australian dollar
    window = aud.loc["2006-01-02":"2009-12-31"]
    facts["peak 2006-2008"] = (window.loc[:"2008-12-31"].idxmax(), round(window.loc[:"2008-12-31"].max(), 2))
    facts["Aug 2007 low"] = (aud.loc["2007-08-01":"2007-08-31"].idxmin(), round(aud.loc["2007-08-01":"2007-08-31"].min(), 2))
    facts["fall 20 Jul to 17 Aug 2007"] = round(aud.loc["2007-08-17"] / aud.loc["2007-07-20"] - 1, 4)
    facts["peak 2008"] = (aud.loc["2008-01-01":"2008-12-31"].idxmax(), round(aud.loc["2008-01-01":"2008-12-31"].max(), 2))
    facts["low 2008"] = (aud.loc["2008-01-01":"2008-12-31"].idxmin(), round(aud.loc["2008-01-01":"2008-12-31"].min(), 2))
    facts["fall 21 Jul to 27 Oct 2008"] = round(aud.loc["2008-10-27"] / aud.loc["2008-07-21"] - 1, 4)
    facts["low 2009"] = (aud.loc["2009-01-01":"2009-12-31"].idxmin(), round(aud.loc["2009-01-01":"2009-12-31"].min(), 2))
    facts["24 Oct 2008 one day"] = round(aud.loc["2008-10-24"] / aud.loc["2008-10-23"] - 1, 4)
    facts["worst days 2005-2025"] = aud.pct_change().nsmallest(4).round(4).to_dict()
    facts["end Oct 2008, 31 Dec 2008, 31 Dec 2009"] = [round(aud.loc[:d].iloc[-1], 2) for d in ["2008-10-31", "2008-12-31", "2009-12-31"]]
    facts["first close above 21 Jul 2008 level"] = aud.loc["2008-07-22":].loc[lambda s: s >= aud.loc["2008-07-21"]].index[:1].tolist()
    facts["first close above 100 after 2008"] = aud.loc["2009-01-01":].loc[lambda s: s >= 100].index[:1].tolist()
    facts["Dec 2025 average"] = round(aud.loc["2025-12-01":"2025-12-31"].mean(), 2)
    facts["max 2009-2025"] = (aud.loc["2009-01-01":].idxmax(), round(aud.loc["2009-01-01":].max(), 2))
    # years of interest wiped out: the loss from July to October 2008 against the gap of July 2008
    facts["years of carry lost in 2008"] = round(-facts["fall 21 Jul to 27 Oct 2008"] * 100 / gap.loc[:"2008-07-21"].iloc[-1], 1)
    aud_markers = [
        {"x": "2007-08-09", "label": "BNP Paribas"},
        {"x": "2008-10-27", "label": "G7 on the yen"},
    ]
    out["ycu-aud"] = {
        "type": "tabs",
        "title": "Japanese yen per Australian dollar",
        "subtitle": "Daily, 2006 to 2009; and 2006 to 2025",
        "source": f"{BIS_FX}; yen per Australian dollar calculated from both rates",
        "note": [
            "The Bank for International Settlements gives each currency against the US dollar, so the yen per Australian dollar is the yen per US dollar divided by the Australian dollars per US dollar on the same day. A falling line is a weaker Australian dollar and a stronger yen.",
            f"The highest rate before the crisis was {facts['peak 2006-2008'][1]:.2f} yen on 20 July 2007. On 27 October 2008 a dollar of Australia bought {aud.loc['2008-10-27']:.2f} yen, {abs(facts['fall 21 Jul to 27 Oct 2008']):.0%} fewer than on 21 July 2008, and the low of the whole episode was {facts['low 2009'][1]:.2f} yen on 2 February 2009. In December 2025 it bought {facts['Dec 2025 average']:.2f} yen on average.",
        ],
        "tabs": [
            {**line("Yen per Australian dollar", window.to_frame("aud"), {"aud": "Yen per Australian dollar"}, "ratio", 2, markers=aud_markers), "label": "2006 to 2009"},
            {**line("Yen per Australian dollar", aud.loc["2006-01-02":"2025-12-31"].to_frame("aud"), {"aud": "Yen per Australian dollar"}, "ratio", 2, markers=[{"x": "2008-10-27", "label": "G7 on the yen"}]), "label": "2006 to 2025"},
        ],
    }

    # 3. three currencies in yen, and the Australian dollar in US dollars, 21 July 2008 = 100
    start, end = "2008-07-21", "2009-03-31"
    three = pd.DataFrame({"aud": aud, "nzd": nzd, "usd": usd}).loc[start:end]
    three = three / three.iloc[0] * 100
    facts["27 Oct 2008 against 21 Jul 2008 (index)"] = three.loc["2008-10-27"].round(1).to_dict()
    facts["lowest of each (index)"] = {c: (three[c].idxmin(), round(three[c].min(), 1)) for c in three}
    aud_in_usd = (1 / fx["Australia"]).loc[start:end]
    split = pd.DataFrame({"aud_usd": aud_in_usd / aud_in_usd.iloc[0] * 100, "usd_jpy": three["usd"], "aud_jpy": three["aud"]})
    facts["AUD in USD 21 Jul, 27 Oct 2008"] = (round(aud_in_usd.loc[start], 4), round(aud_in_usd.loc["2008-10-27"], 4))
    facts["split 27 Oct 2008 (index)"] = split.loc["2008-10-27"].round(1).to_dict()
    three_markers = [{"x": "2008-10-27", "label": "G7 on the yen"}]
    out["ycu-three"] = {
        "type": "tabs",
        "title": "High-rate currencies and the US dollar in yen, from July 2008",
        "subtitle": "Daily, 21 July 2008 to 31 March 2009, 21 July 2008 = 100",
        "source": f"{BIS_FX}; cross rates calculated from the US dollar rates",
        "note": [
            f"Each line is the price of one unit of the currency, set to 100 on 21 July 2008, the high of the Australian dollar against the yen that year. On 27 October 2008 the Australian dollar stood at {three.loc['2008-10-27', 'aud']:.0f} in yen, the New Zealand dollar at {three.loc['2008-10-27', 'nzd']:.0f} and the US dollar at {three.loc['2008-10-27', 'usd']:.0f}.",
            f"The second tab splits the fall of the Australian dollar in yen into its two parts: the Australian dollar against the US dollar ({aud_in_usd.loc[start]:.4f} to {aud_in_usd.loc['2008-10-27']:.4f} US dollars) and the US dollar against the yen. Multiplied, they give the yen per Australian dollar.",
        ],
        "tabs": [
            {**line("In yen, 21 July 2008 = 100", three, {"aud": "Australian dollar", "nzd": "New Zealand dollar", "usd": "US dollar"}, "number", 1, markers=three_markers), "label": "Three currencies"},
            {**line("The Australian dollar's fall in two parts, 21 July 2008 = 100", split, {"aud_jpy": "Australian dollar in yen", "aud_usd": "Australian dollar in US dollars", "usd_jpy": "US dollar in yen"}, "number", 1, markers=three_markers), "label": "In two parts"},
        ],
    }

    # 4. Then and Now: 2007, 2008 and 2024 by trading days from the high
    days = 130
    highs = {"2007": "2007-07-20", "2008": "2008-07-21", "2024": "2024-07-11"}
    paths = {}
    for year, day in highs.items():
        path = aud.loc[day:].iloc[: days + 1]
        paths[year] = (path / path.iloc[0] * 100).reset_index(drop=True)
        facts[f"{year}: low (index, day, date), day 40, 70, {days}"] = (round(paths[year].min(), 1), int(paths[year].idxmin()), path.idxmin(), round(paths[year].iloc[40], 1), round(paths[year].iloc[70], 1), round(paths[year].iloc[-1], 1), path.index[-1])
    facts["2024 high and 5 Aug 2024"] = (round(aud.loc["2024-07-11"], 2), round(aud.loc["2024-08-05"], 2), round(aud.loc["2024-08-05"] / aud.loc["2024-07-11"] - 1, 4))
    facts["2024 end of year"] = round(aud.loc[:"2024-12-31"].iloc[-1], 2)
    frame = pd.DataFrame(paths)
    low_day = {year: f"{pd.Timestamp(aud.loc[day:].iloc[: days + 1].idxmin()):%-d %B %Y}" for year, day in highs.items()}
    out["ycu-then-now"] = line(
        "Yen per Australian dollar from the high of 2007, 2008 and 2024",
        frame,
        {"2007": "From 20 July 2007", "2008": "From 21 July 2008", "2024": "From 11 July 2024"},
        "number",
        1,
        subtitle=f"Daily, by trading days from the high (= 100), {days} trading days",
        source=f"{BIS_FX}; yen per Australian dollar calculated from both rates",
        xname="Trading days",
        note=[
            f"Day 0 is the highest close before each fall: 20 July 2007, 21 July 2008 and 11 July 2024. The lowest points were {paths['2007'].min():.0f} on {low_day['2007']}, {paths['2008'].min():.0f} on {low_day['2008']} and {paths['2024'].min():.0f} on {low_day['2024']}.",
            f"The gap between the Australian and the Japanese policy rate was {gap.loc[:'2007-07-20'].iloc[-1]:.2f} percentage points at the high of 2007, {gap.loc[:'2008-07-21'].iloc[-1]:.2f} in 2008 and {gap.loc[:'2024-07-10'].iloc[-1]:.2f} in 2024.",
        ],
    )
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
