"""The charts of /articles/denmark-krone-peg-2015.

Writes assets/data/article-charts/denmark-krone-peg-2015.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: daily exchange rates and
policy rates of the Bank for International Settlements and monthly long-term government bond
yields of the OECD. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/denmark-krone-peg-2015.py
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

SLUG = "denmark-krone-peg-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, daily exchange rates"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
OECD = "OECD, long-term interest rates"

CENTRAL = 7.46038  # kroner per euro, the central rate in ERM II
BAND = 0.0225  # the ERM II band of 2.25% on either side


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


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1999-01-01", end_date="2025-12-31")

    dollar = economics.get_exchange_rates(countries=["Denmark", "Euro Area", "Switzerland"], period="daily")
    dollar.index = pd.PeriodIndex(dollar.index).to_timestamp()
    euro = pd.DataFrame(
        {
            "Denmark": dollar["Denmark"] / dollar["Euro Area"],
            "Switzerland": dollar["Switzerland"] / dollar["Euro Area"],
        }
    ).dropna()

    # 1. Kroner per euro by month, 1999 to 2025, against the ERM II band
    monthly = euro[["Denmark"]].groupby(euro.index.strftime("%Y-%m")).mean()
    monthly["Central"] = CENTRAL
    monthly["Upper"] = CENTRAL * (1 + BAND)
    monthly["Lower"] = CENTRAL * (1 - BAND)
    out["dkp-band"] = {
        **chart(
            "Danish kroner per euro",
            monthly,
            {
                "Denmark": "Kroner per euro",
                "Central": "Central rate",
                "Upper": "Weak edge of the band",
                "Lower": "Strong edge of the band",
            },
            "number",
            4,
            markers=markers(("2015-01", "Swiss floor ends"), ("2020-03", "Pandemic")),
            min=7.2,
            max=7.7,
        ),
        "subtitle": "Monthly average of daily rates, with the central rate of 7.46038 and the band of 2.25% on either side, 1999 to 2025",
        "note": [
            "Kroner per euro are the BIS rates of kroner per US dollar divided by euros per US dollar on the same day, averaged over each month.",
            "Denmark joined the euro's exchange rate mechanism (ERM II) in January 1999 with a central rate of 7.46038 kroner per euro and a band of 2.25% on either side. In practice it has kept the krone far closer to the central rate than that.",
            "The monthly average never moved more than about half a percent from the central rate. In December 2025 a euro cost 7.47 kroner.",
        ],
        "source": BIS_FX,
    }
    for line in out["dkp-band"]["series"][1:]:
        line["reference"] = True

    # 2. The euro in kroner and in Swiss francs around 15 January 2015, 14 January 2015 = 100
    window = euro.loc["2014-12-01":"2015-06-30"]
    rebased = window / window.loc["2015-01-14"] * 100
    out["dkp-swiss"] = {
        **chart(
            "The euro in kroner and in Swiss francs",
            days(rebased),
            {"Denmark": "Kroner per euro", "Switzerland": "Swiss francs per euro"},
            "number",
            2,
            markers=markers(("2015-01-15", "Swiss floor ends")),
        ),
        "subtitle": "Price of a euro, 14 January 2015 = 100, daily, December 2014 to June 2015",
        "note": [
            "A fall in the line means the euro got cheaper, so the krone or the franc got stronger.",
            "On 15 January 2015 the price of a euro in francs fell from about 1.20 to 1.03, by 14%. The price in kroner moved by less than 0.1% that day.",
        ],
        "source": BIS_FX,
    }

    # 3. Policy rates of Denmark, the euro area and Switzerland, daily
    policy = economics.get_central_bank_policy_rate(countries=["Denmark", "Euro Area", "Switzerland"], period="daily")
    policy.index = pd.PeriodIndex(policy.index).to_timestamp()
    policy = policy.ffill()
    names = {"Denmark": "Denmark", "Euro Area": "Euro area", "Switzerland": "Switzerland"}
    month_end = policy.loc["2014-01-01":"2025-12-31"].groupby(policy.loc["2014-01-01":"2025-12-31"].index.strftime("%Y-%m")).last()
    out["dkp-rates"] = {
        "type": "tabs",
        "title": "Central bank policy rates",
        "subtitle": "Policy rate in percent, daily from 2014 to 2016 and at the end of each month from 2014 to 2025",
        "note": [
            "For Denmark the BIS policy rate is the rate on Danmarks Nationalbank's certificates of deposit, the rate banks get for parking money at the central bank. For Switzerland it is the SNB's target rate (its policy rate from June 2019).",
            "For the euro area the BIS series is the ECB's main refinancing rate until September 2024 and its deposit rate after that. Until then the ECB's deposit rate, the one to set next to Denmark's, was lower than the line shows (-0.20% for most of 2015 against 0.05%), so the euro area is left out of the first tab.",
            "Denmark cut its rate four times, in cuts that took effect between 20 January and 6 February 2015, from -0.05% to -0.75%. It went back up to -0.65% in January 2016. In December 2025 it was 1.60%, against 2.00% in the euro area.",
        ],
        "source": BIS_RATES,
        "tabs": [
            tab(
                "2014 to 2016",
                chart(
                    "Central bank policy rates",
                    days(policy.loc["2014-01-01":"2016-12-31"]),
                    {"Denmark": "Denmark", "Switzerland": "Switzerland"},
                    "percent",
                    4,
                    markers=markers(("2015-01-15", "Swiss floor ends")),
                ),
            ),
            tab(
                "2014 to 2025",
                chart(
                    "Central bank policy rates",
                    month_end,
                    names,
                    "percent",
                    4,
                    markers=markers(("2015-02", "Denmark at -0.75%"), ("2022-07", "ECB starts raising")),
                ),
            ),
        ],
    }

    # 4. Ten-year government bond yields of Denmark and Germany, monthly, 2013 to 2016
    yields = economics.get_long_term_interest_rate(countries=["Denmark", "Germany"])
    yields.index = yields.index.astype(str)
    out["dkp-yields"] = {
        **chart(
            "Ten-year government bond yields",
            yields.loc["2013-01":"2016-12"],
            {"Denmark": "Denmark", "Germany": "Germany"},
            "percent",
            4,
            markers=markers(("2015-01", "Bond sales stop"), ("2015-10", "Bond sales resume")),
        ),
        "subtitle": "Yield on ten-year government bonds in percent, monthly average, 2013 to 2016",
        "note": [
            "The OECD's long-term interest rate: the yield on government bonds with about ten years to run, averaged over the month.",
            "In February 2015 the Danish yield averaged 0.20%, below Germany's 0.30%, for the only month in these four years.",
        ],
        "source": OECD,
    }

    # 5. The krone against its central rate in 2015 and 2020, by trading days
    deviation = (euro["Denmark"] / CENTRAL - 1) * 100
    paths = pd.DataFrame(
        {
            "2015": deviation.loc["2015-01-14":].iloc[:91].to_numpy(),
            "2020": deviation.loc["2020-03-02":].iloc[:91].to_numpy(),
        }
    )
    out["dkp-then"] = {
        **chart(
            "The krone against its central rate",
            paths,
            {"2015": "From 14 January 2015", "2020": "From 2 March 2020"},
            "number",
            3,
            markers=markers(("13", "2020: rate rise")),
        ),
        "subtitle": "Percent above (weaker krone) or below (stronger krone) 7.46038 kroner per euro, by trading days, 90 days",
        "note": [
            "Day 0 is 14 January 2015, the day before the Swiss floor ended, and 2 March 2020, the start of the month in which the pandemic hit markets in Europe. Above zero a euro cost more kroner than the central rate, so the krone was weak; below zero it was strong.",
            "Day 1 of 2015 is 15 January, the day the Swiss floor ended. The marker sits on 19 March 2020, the day Danmarks Nationalbank announced its rate rise to -0.60%.",
        ],
        "source": BIS_FX,
    }
    # every marker must sit on a value of its chart's axis
    for key, spec in out.items():
        for part in spec.get("tabs", [spec]):
            for marker in part.get("markers", []):
                assert marker["x"] in part["x"], (key, marker)
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")


if __name__ == "__main__":
    main()
