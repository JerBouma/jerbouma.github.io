"""The charts of /articles/australia-dollar-float-1983.

Writes assets/data/article-charts/australia-dollar-float-1983.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module, the daily exchange
rates and the cash rate from the Bank for International Settlements and the yearly series from the
Global Macro Database.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/australia-dollar-float-1983.py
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

SLUG = "australia-dollar-float-1983"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
BIS_FX = "Bank for International Settlements, US dollar exchange rates"
BIS_POL = "Bank for International Settlements, central bank policy rates"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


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


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def yearly(series) -> pd.Series:
    series = series.astype(float)
    series.index = series.index.astype(str).str[:4]
    return series[~series.index.duplicated(keep="last")]


def day(label: str) -> str:
    stamp = pd.Timestamp(label)
    return f"{stamp.day} {stamp.strftime('%B %Y')}"


def month(label: str) -> str:
    return pd.Period(label[:7], "M").strftime("%B %Y")


def charts() -> dict:
    economics = Economics(start_date="1970-01-01", end_date="2025-12-31")
    out = {}

    # US cents per Australian dollar: the BIS quotes Australian dollars per US dollar
    rates = economics.get_exchange_rates(period="daily", rounding=8)
    rates.index = rates.index.astype(str)
    cents = 100 / rates["Australia"].dropna()
    month_end = cents.copy()
    month_end.index = month_end.index.str[:7]
    month_end = month_end[~month_end.index.duplicated(keep="last")]
    month_mean = cents.groupby(cents.index.str[:7]).mean()

    # 1. The managed rate, end of month, January 1976 to December 1983
    managed = pd.DataFrame({"Cents": month_end.loc["1976-01":"1983-12"]})
    out["afl-peg"] = {
        "type": "line",
        "title": "US cents per Australian dollar before the float",
        "subtitle": "US cents per Australian dollar at the end of each month, January 1976 to December 1983",
        "note": [
            f"The dollar was worth {month_end.loc['1976-10']:.1f} US cents at the end of October 1976 and {month_end.loc['1976-12']:.1f} at the end of December, after the devaluation of November 1976 and the start of the crawling peg. It was {cents.loc['1983-03-07']:.1f} on 7 March 1983 and {cents.loc['1983-03-08']:.1f} on 8 March, after the devaluation that followed the election of 5 March.",
            "Until December 1983 the rate was set by a committee of officials, from 1976 against a basket of the currencies of Australia's trading partners, so a move against the US dollar can come from the US dollar as well.",
        ],
        "source": BIS_FX,
        "x": list(managed.index),
        "series": [{"name": "US cents per Australian dollar", "data": values(managed["Cents"], 2)}],
        "format": "number",
        "markers": markers(("1976-11", "Crawling peg"), ("1983-03", "Devaluation"), ("1983-12", "Float")),
    }

    # 2. Around the float: the dollar and the overnight cash rate, daily, October 1983 to March 1984
    policy = economics.get_central_bank_policy_rate(period="daily")["Australia"].dropna().astype(float)
    policy.index = policy.index.astype(str)
    around = pd.DataFrame({"Cents": cents.loc["1983-10-03":"1984-03-30"]})
    cash = pd.DataFrame({"Cash": policy.loc["1983-10-03":"1984-03-30"]})
    early_dec = policy.loc["1983-12-01":"1983-12-09"]
    spring = cents.loc["1983-12-12":"1984-06-30"]
    float_marks = markers(("1983-12-12", "Float"))
    out["afl-float"] = {
        "type": "tabs",
        "title": "The Australian dollar and the overnight cash rate around the float",
        "subtitle": "US cents per Australian dollar and the overnight cash rate, daily, October 1983 to March 1984",
        "note": [
            f"The cash rate is the rate on overnight loans between banks. It was {policy.loc['1983-11-30']:.1%} on 30 November 1983 and {early_dec.min():.2%} on {day(early_dec.idxmin())}, as the money that came in to buy Australian dollars flooded the banks with cash.",
            f"The dollar was worth {cents.loc['1983-12-09']:.1f} US cents on 9 December, the last day of the old rate, and {spring.max():.1f} at its highest after the float, on {day(spring.idxmax())}.",
            "Before 1990 the Reserve Bank did not announce a target for the cash rate, so the series is the market rate of each day and jumps from one day to the next.",
        ],
        "source": f"{BIS_FX} and {BIS_POL}",
        "tabs": [
            tab("Dollar", line("US cents per Australian dollar, daily", around, {"Cents": "US cents per Australian dollar"}, "number", 2, markers=float_marks)),
            tab("Cash rate", line("Overnight cash rate in Australia, daily", cash, {"Cash": "Cash rate"}, "percent", markers=float_marks)),
        ],
    }

    # 3. The slide of 1985 and 1986, daily, and the long run, end of month, 1983 to 2025
    slide = cents.loc["1983-12-12":"1987-12-31"]
    low = slide.idxmin()
    high = slide.loc[:"1984-12-31"].idxmax()
    long_run = pd.DataFrame({"Cents": month_end.loc["1983-12":"2025-12"]})
    out["afl-slide"] = {
        "type": "tabs",
        "title": "US cents per Australian dollar after the float",
        "subtitle": "US cents per Australian dollar, daily, December 1983 to December 1987, and at the end of each month, December 1983 to December 2025",
        "note": [
            f"The dollar was worth {slide.loc[high]:.1f} US cents at its highest after the float, on {day(high)}, and {slide.loc[low]:.1f} at its lowest, on {day(low)}: a fall of {1 - slide.loc[low] / slide.loc[high]:.0%}.",
            f"It fell from {cents.loc['1985-01-31']:.1f} US cents at the end of January 1985 to {cents.loc['1985-02-20']:.1f} on 20 February, and from {cents.loc['1986-05-13']:.1f} on 13 May 1986 to {cents.loc['1986-05-14']:.1f} on 14 May, the day of the banana republic interview.",
            f"On 31 December 2025 it was worth {cents.loc['2025-12-31']:.1f} US cents. Its lowest month-end since the float was {month_end.loc['1983-12':].min():.1f} in {month(month_end.loc['1983-12':].idxmin())}, its highest {month_end.loc['1983-12':].max():.1f} in {month(month_end.loc['1983-12':].idxmax())}.",
        ],
        "source": BIS_FX,
        "tabs": [
            tab(
                "1983 to 1987",
                line(
                    "US cents per Australian dollar, daily",
                    pd.DataFrame({"Cents": slide}),
                    {"Cents": "US cents per Australian dollar"},
                    "number",
                    2,
                    markers=markers(("1983-12-12", "Float"), ("1985-02-20", "February 1985"), ("1986-05-14", "Banana republic"), (low, "Low")),
                ),
            ),
            tab(
                "1983 to 2025",
                line(
                    "US cents per Australian dollar, end of month",
                    long_run,
                    {"Cents": "US cents per Australian dollar"},
                    "number",
                    2,
                    markers=markers(("1986-07", "1986"), ("2001-03", "2001"), ("2008-10", "2008"), ("2011-07", "2011")),
                ),
            ),
        ],
    }

    # 4. What defending the dollar took: cash rate, inflation and the current account
    cash_month = policy.groupby(policy.index.str[:7]).mean()
    cash_month = pd.DataFrame({"Cash": cash_month.loc["1983-01":"1991-12"]})
    inflation = yearly(economics.get_inflation_rate(period="yearly")["Australia"])
    account = yearly(economics.get_current_account_balance_to_gdp_ratio(countries=["Australia"])["Australia"])
    years = pd.DataFrame({"Inflation": inflation, "Account": account}).loc["1979":"1991"]
    top = cash_month.loc["1985-01":"1986-12", "Cash"]
    out["afl-cost"] = {
        "type": "tabs",
        "title": "The cash rate, inflation and the current account of Australia",
        "subtitle": "Overnight cash rate, average of each month, January 1983 to December 1991; consumer price inflation and the current account balance as a share of GDP, yearly, 1979 to 1991",
        "note": [
            f"The cash rate averaged {cash_month.loc['1984-12', 'Cash']:.1%} in December 1984 and {top.max():.1%} in {month(top.idxmax())}, its highest month of 1985 and 1986. It averaged {cash_month.loc['1989-12', 'Cash']:.1%} in December 1989.",
            f"Consumer prices rose {years.loc['1985', 'Inflation']:.1%} in 1985, {years.loc['1986', 'Inflation']:.1%} in 1986 and {years.loc['1987', 'Inflation']:.1%} in 1987. The current account deficit was {-years.loc['1983', 'Account']:.1%} of GDP in 1983 and {-years.loc['1986', 'Account']:.1%} in 1986.",
            "A negative current account means the country spent more abroad than it earned there and borrowed the difference.",
        ],
        "source": f"{BIS_POL} (cash rate) and {GMD} (inflation, current account)",
        "tabs": [
            tab("Cash rate", line("Overnight cash rate in Australia, average of each month", cash_month, {"Cash": "Cash rate"}, "percent", markers=markers(("1983-12", "Float"), ("1986-05", "Banana republic")))),
            tab("Inflation", line("Consumer price inflation in Australia", years, {"Inflation": "Inflation"}, "percent", markers=markers(("1983", "Float")))),
            tab("Current account", line("Current account balance of Australia as a share of GDP", years, {"Account": "Current account"}, "percent", area=True, markers=markers(("1983", "Float")))),
        ],
    }

    # 5. Then and now: the end of the mining boom, months from the peak month (monthly averages)
    span = 60
    first = month_mean.loc["1984-01":"1984-12"].idxmax()
    second = month_mean.loc["2011-01":"2011-12"].idxmax()
    cash_mean = policy.groupby(policy.index.str[:7]).mean()

    def path(series, start):
        part = series.loc[start:].iloc[: span + 1]
        return part.reset_index(drop=True)

    dollar = pd.DataFrame(
        {
            "Then": path(month_mean, first) / month_mean.loc[first] * 100,
            "Now": path(month_mean, second) / month_mean.loc[second] * 100,
        }
    )
    rate = pd.DataFrame({"Then": path(cash_mean, first), "Now": path(cash_mean, second)})
    label_then = f"From {month(first)}"
    label_now = f"From {month(second)}"
    out["afl-then"] = {
        "type": "tabs",
        "title": "The Australian dollar and the cash rate after the peaks of 1984 and 2011",
        "subtitle": f"US cents per Australian dollar, monthly average, peak month = 100, and the cash rate, monthly average, by months from the peak month ({month(first)} and {month(second)}), 60 months",
        "note": [
            f"The lowest point was {dollar['Then'].min():.0f} after {dollar['Then'].idxmin()} months from {month(first)} and {dollar['Now'].min():.0f} after {dollar['Now'].idxmin()} months from {month(second)}.",
            f"The cash rate averaged {rate['Then'].iloc[0]:.1%} in {month(first)} and {rate['Then'].max():.1%} at its highest in the 60 months after. From {month(second)} it went from {rate['Now'].iloc[0]:.2%} to {rate['Now'].min():.2%}, the target the Reserve Bank set in May 2016.",
            f"On 31 December 2025 the dollar was worth {cents.loc['2025-12-31']:.1f} US cents and the cash rate target was {policy.loc['2025-12-31']:.2%}.",
        ],
        "source": f"{BIS_FX} and {BIS_POL}",
        "tabs": [
            tab("Dollar", line("US cents per Australian dollar, peak month = 100", dollar, {"Then": label_then, "Now": label_now}, "number", 1, xname="Months from the peak month")),
            tab("Cash rate", line("Cash rate, average of each month", rate, {"Then": label_then, "Now": label_now}, "percent", xname="Months from the peak month")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
