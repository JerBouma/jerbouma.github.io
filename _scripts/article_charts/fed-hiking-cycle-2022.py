"""The charts of /articles/fed-hiking-cycle-2022.

Writes assets/data/article-charts/fed-hiking-cycle-2022.json and nothing else.
Every series comes from the Finance Toolkit: the daily central bank policy rates of the
Bank for International Settlements (Economics, United States from July 1954, Brazil) and the
monthly consumer price inflation of the OECD (Economics). No key is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fed-hiking-cycle-2022.py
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

SLUG = "fed-hiking-cycle-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS = "Bank for International Settlements, central bank policy rates"
OECD = "OECD, consumer price indices"

# first and last hike of each Fed hiking cycle, as in /articles/stocks-during-rate-hikes
CYCLES = [("1954-08-02", "1957-10-01"), ("1958-06-02", "1959-11-02"), ("1961-08-01", "1966-11-01"), ("1967-08-01", "1969-09-02"),
          ("1971-03-01", "1971-08-02"), ("1972-03-01", "1973-09-04"), ("1977-02-01", "1980-04-01"), ("1980-08-01", "1981-01-02"),
          ("1983-03-01", "1984-08-01"), ("1987-04-30", "1987-09-04"), ("1988-03-30", "1989-02-24"), ("1994-02-04", "1995-02-01"),
          ("1999-06-30", "2000-05-16"), ("2004-06-30", "2006-06-29"), ("2015-12-17", "2018-12-20"), ("2022-03-17", "2023-07-27")]
HIGHLIGHT = {"2022-03-17": "2022 to 2023", "1980-08-01": "1980 to 1981", "1994-02-04": "1994 to 1995", "2004-06-30": "2004 to 2006"}
MONTHS = 40


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def monthly_average(series: pd.Series) -> pd.Series:
    series = series.dropna().copy()
    series.index = pd.to_datetime(series.index.astype(str))
    average = series.resample("ME").mean()
    average.index = average.index.to_period("M")
    return average


def month_end(series: pd.Series) -> pd.Series:
    series = series.dropna().copy()
    series.index = pd.to_datetime(series.index.astype(str))
    last = series.resample("ME").last()
    last.index = last.index.to_period("M")
    return last


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1954-01-01", end_date="2025-12-31")
    rates = economics.get_central_bank_policy_rate(countries="United States,Brazil")
    inflation = economics.get_inflation_rate(countries="United States,Brazil", period="monthly")
    inflation.index = pd.PeriodIndex(inflation.index.astype(str), freq="M")
    us_average = monthly_average(rates["United States"])

    # 1. Policy rate and inflation, monthly, 2021 to 2023 and 2021 to 2025
    frame = pd.DataFrame({"rate": month_end(rates["United States"]), "inflation": inflation["United States"]}).loc["2021-01":"2025-12"]
    frame.index = frame.index.astype(str)
    marks = (("2022-03", "First rise"), ("2022-06", "Inflation peaks"), ("2023-07", "Last rise"))

    def start_chart(data, extra=()):
        return {
            "type": "line",
            "title": "US consumer price inflation and the Federal Reserve's policy rate",
            "x": list(data.index),
            "series": [
                {"name": "Inflation", "data": values(data["inflation"])},
                {"name": "Policy rate", "data": values(data["rate"])},
            ],
            "format": "percent",
            "markers": markers(*marks, *extra),
        }

    out["fhc-start"] = {
        "type": "tabs",
        "title": "US consumer price inflation and the Federal Reserve's policy rate",
        "subtitle": "Monthly, %, inflation over 12 months and the policy rate at the end of the month, 2021 to 2023, and 2021 to 2025",
        "note": [
            "The policy rate is the middle of the Federal Reserve's target range for the federal funds rate (5.25% to 5.5% gives 5.38%). The Bank for International Settlements dates each change on the day it took effect, the day after the decision: the first rise was decided on 16 March 2022, the last on 26 July 2023.",
            "Inflation is the change in the consumer price index over 12 months. It peaked at 9.1% in June 2022, the highest since November 1981. There is no figure for October 2025, which the Bureau of Labor Statistics did not publish during the government shutdown.",
        ],
        "source": f"{BIS}; {OECD}",
        "tabs": [
            {**start_chart(frame.loc[:"2023-12"]), "label": "2021 to 2023"},
            {**start_chart(frame, (("2024-09", "First cut"),)), "label": "2021 to 2025"},
        ],
    }

    # 2. Rise of the policy rate in each hiking cycle, by months from the month before the first hike
    lines = {}
    for first, last in CYCLES:
        start = pd.Period(first, "M") - 1
        end = pd.Period(last, "M")
        window = us_average.loc[start:end]
        rise = (window - window.iloc[0]).reset_index(drop=True).iloc[: MONTHS + 1]
        label = HIGHLIGHT.get(first, f"{first[:4]} to {last[:4]}")
        lines[first] = (label, rise.reindex(range(MONTHS + 1)))
    series = [{"name": label, "data": values(rise), "background": True} for first, (label, rise) in lines.items() if first not in HIGHLIGHT]
    colours = {"2022-03-17": "#f97316", "1980-08-01": "#38bdf8", "1994-02-04": "#a78bfa", "2004-06-30": "#34d399"}
    series += [{"name": lines[first][0], "data": values(lines[first][1]), "color": colour} for first, colour in colours.items()]
    out["fhc-cycles"] = {
        "type": "line",
        "title": "Rise of the US policy rate in each Federal Reserve hiking cycle",
        "subtitle": "Percentage points above the monthly average before the first rise, by months, 16 cycles from 1954 to 2023, each up to its last rise",
        "xname": "Months from the start of the cycle",
        "note": [
            "Each line starts at the average rate in the month before the first rise (month 0) and ends in the month of the last rise before the next cut, as in the hiking cycles of the article on stocks during rate hikes. The grey lines are the other 12 cycles. The cycle of 1961 to 1966 is cut at 40 months.",
            "Until the mid-1980s the Federal Reserve announced no target, so the rate before then is the effective federal funds rate, a market rate that moved every day. Monthly averages smooth the steps of the later cycles: the 2022 rise of 5.25 percentage points shows as about 5.0 here.",
            "The largest rise over any 12 months in the monthly averages from 1954 to 2025 came in 1980 and 1981 (about 10 percentage points). The rise of about 4.5 points in the 12 months to April 2023 was the largest since 1981; the cycle of 1972 and 1973 came next among the earlier ones, with about 6 points.",
        ],
        "source": BIS,
        "x": [str(i) for i in range(MONTHS + 1)],
        "series": series,
        "format": "percent",
        "directLabels": False,
    }

    # 3. Policy rate minus inflation, monthly, 1954 to 2025
    real = (us_average - inflation["United States"]).loc["1954-07":"2025-12"]
    real.index = real.index.astype(str)
    out["fhc-real"] = {
        "type": "line",
        "title": "US policy rate minus consumer price inflation",
        "subtitle": "Monthly, percentage points, average policy rate in the month minus inflation over 12 months, July 1954 to December 2025",
        "note": [
            "Below zero the policy rate was lower than inflation, so money lent at that rate lost value. The lowest month is March 2022, the month of the first rise, at -8.3 percentage points. Before 2021 the lowest was -5.0 in February 1975, and the highest 9.5 in June 1981. The rate rose above inflation again in May 2023.",
            "This uses inflation over the past 12 months, the figure the public saw at the time. What borrowers expected inflation to be could differ from it.",
        ],
        "source": f"{BIS}; {OECD}",
        "x": list(real.index),
        "series": [{"name": "Policy rate minus inflation", "data": values(real)}],
        "format": "percent",
        "markers": markers(("1975-02", "1975"), ("1981-06", "1981"), ("2022-03", "First rise 2022")),
    }

    # 4. Brazil from September 2024 next to the Fed from March 2022, by months from the month before the first hike
    brazil_average = monthly_average(rates["Brazil"])
    fed = us_average.loc["2022-02":"2023-08"]
    brazil = brazil_average.loc["2024-08":"2025-12"]
    length = max(len(fed), len(brazil))
    then_now = pd.DataFrame({
        "fed": (fed - fed.iloc[0]).reset_index(drop=True),
        "brazil": (brazil - brazil.iloc[0]).reset_index(drop=True),
    }).reindex(range(length))
    out["fhc-brazil"] = {
        "type": "line",
        "title": "Rise of the policy rate in Brazil from 2024 and in the United States from 2022",
        "subtitle": "Percentage points above the monthly average before the first rise, by months (0 = August 2024 and February 2022), to December 2025 and August 2023",
        "xname": "Months from the start of the cycle",
        "note": [
            "Brazil's rate is the Selic target of the Banco Central do Brasil. It rose from 10.5% to 15% between the decisions of 18 September 2024 and 18 June 2025 and stayed at 15% to the end of 2025. The US line is the middle of the Federal Reserve's target range.",
            "In December 2025 consumer prices in Brazil were 4.3% higher than a year before, and in the United States 2.7%.",
        ],
        "source": f"{BIS}; {OECD}",
        "x": [str(i) for i in range(length)],
        "series": [
            {"name": "Brazil from 2024", "data": values(then_now["brazil"])},
            {"name": "United States from 2022", "data": values(then_now["fed"])},
        ],
        "format": "percent",
    }

    # numbers for the text
    print("start", frame.loc["2022-02":"2022-07"].round(4).to_dict())
    print("rate Dec 2025", frame["rate"].iloc[-1], "inflation Dec 2025", frame["inflation"].iloc[-1])
    print("12-month rise to 2023-04", round(float(us_average["2023-04"] - us_average["2022-04"]), 4))
    for first, (label, rise) in lines.items():
        print(label, "12m", None if pd.isna(rise.get(12)) else round(float(rise[12]), 4), "end", round(float(rise.dropna().iloc[-1]), 4), "months", rise.dropna().index[-1])
    print("real min", real.idxmin(), round(float(real.min()), 4), "before 2022", real.loc[:"2021-12"].idxmin(), round(float(real.loc[:"2021-12"].min()), 4))
    print("real 2023-07..12", real.loc["2023-07":"2023-12"].round(4).to_dict(), "2025-12", real.iloc[-1])
    print("brazil", then_now.round(4).to_dict())
    print("brazil inflation 2024-08..", inflation["Brazil"].loc["2024-06":"2025-12"].round(4).to_dict())
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
