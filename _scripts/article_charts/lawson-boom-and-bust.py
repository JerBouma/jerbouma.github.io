"""The charts of /articles/lawson-boom-and-bust.

Writes assets/data/article-charts/lawson-boom-and-bust.json and nothing else. UK and Swedish
house prices (OECD) and the policy rates of the Bank of England and the Riksbank (BIS) come
from the Finance Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lawson-boom-and-bust.py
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

SLUG = "lawson-boom-and-bust"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, Analytical house price indicators"
BIS = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, area=False, **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def from_peak(series: pd.Series, start: str, length: int) -> pd.Series:
    """The series from a quarter to some quarters after it, with that quarter at 100."""
    position = list(series.index).index(start)
    window = series.iloc[position : position + length + 1]
    return pd.Series((window / series.loc[start] * 100).values).reindex(range(length + 1))


def quarterly_rate(economics: Economics, country: str) -> pd.Series:
    """The average policy rate of each quarter, from the daily rate."""
    daily = economics.get_central_bank_policy_rate(countries=country, period="daily")[country]
    daily.index = pd.PeriodIndex(daily.index, freq="D")
    rate = daily.groupby(daily.index.asfreq("Q")).mean()
    rate.index = rate.index.astype(str)
    return rate


def charts() -> dict:
    economics = Economics(start_date="1980-01-01", end_date="2025-12-31")
    out = {}

    houses = pd.DataFrame(
        {
            "Real": economics.get_house_prices(countries="United Kingdom", quarterly=True, inflation_adjusted=True)[
                "United Kingdom"
            ],
            "Nominal": economics.get_house_prices(countries="United Kingdom", quarterly=True)["United Kingdom"],
        }
    )
    houses.index = houses.index.astype(str)
    houses = houses.loc["1980Q1":"2025Q4"]

    # 1. Real house prices, 1980 to 1998
    boom = houses.loc["1980Q1":"1998Q4"]
    out["lwb-boom"] = line(
        "UK house prices after inflation",
        boom,
        {"Real": "UK house prices, real"},
        "number",
        1,
        area=True,
        subtitle="Index of house prices deflated by consumer prices, 2015 = 100, quarterly, 1980 to 1998",
        markers=[
            {"x": "1988Q1", "label": "Budget"},
            {"x": "1989Q3", "label": "Peak"},
        ],
        note=[
            "The OECD index of UK house prices, divided by the consumer price index, with 2015 at 100. It was 30.4 in the first quarter of 1985, 42.9 in the quarter of the budget of March 1988 and 54.1 at the peak in the third quarter of 1989, about 78% above early 1985.",
            "After inflation, house prices were about as high in early 1985 as in early 1980.",
        ],
        source=OECD,
    )

    # 2. The policy rate, 1985 to 1996
    daily = economics.get_central_bank_policy_rate(countries="United Kingdom", period="daily")["United Kingdom"]
    daily.index = pd.to_datetime(daily.index.astype(str))
    rate = daily.loc["1985-01-01":"1996-12-31"]
    rate = rate[rate.index.dayofweek < 5]  # weekdays
    rate.index = rate.index.strftime("%Y-%m-%d")
    out["lwb-rates"] = line(
        "Bank of England policy rate",
        rate.to_frame("Rate"),
        {"Rate": "Bank of England policy rate"},
        "percent",
        5,
        subtitle="Daily, in percent, January 1985 to December 1996",
        markers=[
            {"x": "1988-05-17", "label": "Low"},
            {"x": "1989-10-06", "label": "15%"},
            {"x": "1990-10-08", "label": "Joins ERM"},
            {"x": "1992-09-16", "label": "Leaves ERM"},
        ],
        note=[
            "The policy rate of the Bank of England as recorded by the Bank for International Settlements. Before 1997 it follows the rate at which the Bank dealt in the money market, which in these years was set just below the base rate that banks charged, so the series shows 7.38% at the low of May 1988 where the banks' base rate was 7.5%, and 14.88% from October 1989 where base rate was 15%.",
            "The two rises of 16 September 1992, Black Wednesday, were withdrawn before they took effect and are not in the series.",
        ],
        source=BIS,
    )

    # 3. House prices in money and after inflation from the peak
    peak = houses / houses.loc["1989Q3"] * 100
    peak_names = {"Nominal": "In money", "Real": "After inflation"}
    out["lwb-equity"] = {
        "type": "tabs",
        "title": "UK house prices from the 1989 peak",
        "subtitle": "OECD index of house prices, in money and deflated by consumer prices, third quarter of 1989 = 100, quarterly",
        "note": [
            "The same OECD index as in the first chart, in money (nominal) and deflated by consumer prices, both set to 100 in the third quarter of 1989, the peak.",
            "In money, prices were about 11% below the peak at their low in the fourth quarter of 1992 and back above it in the fourth quarter of 1996. After inflation they were about 28% below the peak at their low in the second quarter of 1996 and back above it in the first quarter of 2000. In the fourth quarter of 2025 they were almost twice the 1989 peak after inflation and almost five times in money.",
        ],
        "source": OECD,
        "tabs": [
            tab(
                "1988 to 1998",
                line(
                    "UK house prices from the 1989 peak",
                    peak.loc["1988Q1":"1998Q4"],
                    peak_names,
                    "number",
                    1,
                    markers=[{"x": "1989Q3", "label": "Peak"}, {"x": "1992Q4", "label": "Low in money"}],
                ),
            ),
            tab(
                "1988 to 2025",
                line(
                    "UK house prices from the 1989 peak",
                    peak.loc["1988Q1":"2025Q4"],
                    peak_names,
                    "number",
                    1,
                    markers=[{"x": "1989Q3", "label": "Peak"}],
                ),
            ),
        ],
    }

    # 4. Then and Now: Sweden from its peak of 2022 next to the UK from 1989
    sweden = economics.get_house_prices(countries="Sweden", quarterly=True, inflation_adjusted=True)["Sweden"]
    sweden.index = sweden.index.astype(str)
    length = 15  # 2022Q1 to 2025Q4
    both = pd.DataFrame(
        {"UK": from_peak(houses["Real"], "1989Q3", length), "Sweden": from_peak(sweden, "2022Q1", length)}
    )
    both.index = [str(i) for i in both.index]
    uk_rate = quarterly_rate(economics, "United Kingdom")
    se_rate = quarterly_rate(economics, "Sweden")
    rates = pd.DataFrame(
        {
            "UK": uk_rate.iloc[list(uk_rate.index).index("1989Q3") :].iloc[: length + 1].values,
            "Sweden": se_rate.iloc[list(se_rate.index).index("2022Q1") :].iloc[: length + 1].values,
        }
    )
    rates.index = [str(i) for i in rates.index]
    names = {"UK": "UK from 1989", "Sweden": "Sweden from 2022"}
    out["lwb-sweden"] = {
        "type": "tabs",
        "title": "House prices and policy rates after the peak, UK 1989 and Sweden 2022",
        "subtitle": "Quarters after the peak in house prices after inflation, 15 quarters",
        "note": [
            "House prices are the OECD indices deflated by consumer prices, each set to 100 in the quarter of its peak: the third quarter of 1989 for the UK and the first quarter of 2022 for Sweden. Fifteen quarters after it, UK prices were about 74 and Swedish prices about 80; Sweden's fifteenth quarter is the fourth quarter of 2025.",
            "Policy rates are the quarterly averages of the daily rates of the Bank of England and the Riksbank. The Riksbank raised its rate from 0% in the spring of 2022 to 4% in September 2023 and had cut it to 1.75% by October 2025.",
        ],
        "source": f"{OECD}; {BIS}",
        "tabs": [
            tab(
                "House prices",
                line(
                    "House prices after inflation after the peak, UK 1989 and Sweden 2022",
                    both,
                    names,
                    "number",
                    1,
                    xname="Quarters after the peak",
                    subtitle="Index deflated by consumer prices, quarter of the peak = 100, 15 quarters",
                ),
            ),
            tab(
                "Policy rates",
                line(
                    "Policy rates after the peak in house prices, UK 1989 and Sweden 2022",
                    rates,
                    names,
                    "percent",
                    5,
                    xname="Quarters after the peak",
                    subtitle="Quarterly average of the daily policy rate, in percent, 15 quarters",
                ),
            ),
        ],
    }
    return out


if __name__ == "__main__":
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}: {', '.join(data['charts'])}")
