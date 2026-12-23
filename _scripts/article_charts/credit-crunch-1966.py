"""The charts of /articles/credit-crunch-1966.

Writes assets/data/article-charts/credit-crunch-1966.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/credit-crunch-1966.py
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

SLUG = "credit-crunch-1966"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS = "Bank for International Settlements, central bank policy rates"
OECD = "OECD, long-term interest rates"
CENSUS = "US Census Bureau, New Residential Construction"
SHILLER = "Robert Shiller, US stock market data"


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


def monthly(frame):
    """A monthly table with 'YYYY-MM' labels."""
    frame = frame.astype(float)
    frame.index = [str(p)[:7] for p in frame.index]
    return frame


def years(series, first, last=None):
    """The months of series from year first to year last."""
    last = last or first
    return series.loc[f"{first}-01":f"{last}-12"]


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1955-01-01", end_date="2025-12-31")

    # the daily BIS rate (before 1982 the effective federal funds rate), as monthly averages
    rates = economics.get_central_bank_policy_rate(period="daily")
    fed_funds = rates["United States"].dropna().astype(float)
    fed_funds.index = pd.to_datetime(fed_funds.index.astype(str))
    fed_funds = fed_funds.resample("MS").mean()
    fed_funds.index = fed_funds.index.strftime("%Y-%m")

    long_rate = monthly(economics.get_long_term_interest_rate(period="monthly"))["United States"]
    starts = monthly(economics.get_housing_starts())["United States"]
    shiller = monthly(economics.get_shiller_stock_market_data())

    # 1. money got dear: federal funds rate and 10-year yield, 1963 to 1968
    months = slice("1963-01", "1968-12")
    money = pd.DataFrame({"Fed funds": fed_funds.loc[months], "10-year": long_rate.loc[months]})
    facts["ff_1965"] = fed_funds.loc["1965-01":"1965-11"].mean()
    facts["ff_peak_66"] = (years(fed_funds, "1966").idxmax(), years(fed_funds, "1966").max())
    facts["ff_1967_low"] = (years(fed_funds, "1967").idxmin(), years(fed_funds, "1967").min())
    facts["lt_1965_01"] = long_rate.loc["1965-01"]
    facts["lt_peak_66"] = (years(long_rate, "1966").idxmax(), years(long_rate, "1966").max())
    markers = [
        {"x": "1965-12", "label": "Discount rate 4.5%"},
        {"x": "1966-09", "label": "Fed letter"},
    ]
    out["cc66-rates"] = {
        "subtitle": "Monthly averages, 1963 to 1968",
        "note": [
            "Before the Federal Reserve set a target for it, the Bank for International Settlements reports the effective federal funds rate, the rate at which banks lent each other reserves overnight. The chart shows the average of each month's daily rates.",
            f"The federal funds rate averaged {facts['ff_1965']:.1%} in the first eleven months of 1965 and {facts['ff_peak_66'][1]:.1%} in November 1966. The 10-year Treasury yield went from {facts['lt_1965_01']:.1%} in January 1965 to {facts['lt_peak_66'][1]:.1%} in August 1966.",
        ],
        "source": f"{BIS}; {OECD}",
        **line("US federal funds rate and 10-year Treasury yield", money, {"Fed funds": "Federal funds rate", "10-year": "10-year Treasury yield"}, "percent", markers=markers),
    }

    # 2. housing starts, 1963 to 1968 and 1959 to 2025
    facts["hs_1965_avg"] = starts.loc["1965-01":"1965-12"].mean()
    facts["hs_low_66"] = (years(starts, "1966").idxmin(), years(starts, "1966").min())
    facts["hs_fall"] = facts["hs_low_66"][1] / facts["hs_1965_avg"] - 1
    facts["hs_1967_10"] = starts.loc["1967-10"]
    facts["hs_2025_12"] = starts.loc["2025-12"]
    facts["hs_2025_avg"] = starts.loc["2025-01":"2025-12"].mean()
    facts["hs_1966_avg"] = starts.loc["1966-01":"1966-12"].mean()
    facts["hs_max"] = (starts.idxmax(), starts.max())
    hs_short = starts.loc["1963-01":"1968-12"].to_frame("starts")
    hs_long = starts.loc["1959-01":"2025-12"].to_frame("starts")
    out["cc66-housing"] = {
        "type": "tabs",
        "title": "US housing starts",
        "subtitle": "New private homes started, thousands a year (seasonally adjusted), 1963 to 1968 and 1959 to 2025",
        "note": [
            "Each month's starts are given at the pace of a whole year: 1,000 means that at that month's rate, a million homes would be started in a year. A home counts as started when work on its foundation begins.",
            f"Starts averaged {facts['hs_1965_avg']:,.0f} thousand a year in 1965 and fell to {facts['hs_low_66'][1]:,.0f} thousand in October 1966, {abs(facts['hs_fall']):.0%} less. In December 2025 they were {facts['hs_2025_12']:,.0f} thousand.",
        ],
        "source": CENSUS,
        "tabs": [
            tab("1963 to 1968", line("US housing starts", hs_short, {"starts": "Housing starts"}, "number", digits=0, markers=markers)),
            tab("1959 to 2025", line("US housing starts", hs_long, {"starts": "Housing starts"}, "number", digits=0, markers=[{"x": "1966-10", "label": "1966"}])),
        ],
    }

    # 3. the stock market, 1965 to 1967
    sp = shiller.loc["1965-01":"1967-12", ["Price"]]
    facts["sp_peak"] = (years(sp["Price"], "1966").idxmax(), years(sp["Price"], "1966").max())
    facts["sp_low"] = (years(sp["Price"], "1966").idxmin(), years(sp["Price"], "1966").min())
    facts["sp_fall"] = facts["sp_low"][1] / facts["sp_peak"][1] - 1
    back = years(sp["Price"], "1967")
    facts["sp_back"] = back[back >= facts["sp_peak"][1]].index[0] if (back >= facts["sp_peak"][1]).any() else None
    out["cc66-stocks"] = {
        "subtitle": "Monthly average of daily closing prices, 1965 to 1967",
        "note": [
            f"Shiller's series is the monthly average of the daily closes, so it falls less than the index did from its highest to its lowest day. On that measure it fell {abs(facts['sp_fall']):.0%} from {pd.Period(facts['sp_peak'][0]).strftime('%B %Y')} to {pd.Period(facts['sp_low'][0]).strftime('%B %Y')}.",
        ],
        "source": SHILLER,
        **line("S&P Composite index", sp, {"Price": "S&P Composite"}, "number", digits=2, markers=[{"x": "1966-09", "label": "Fed letter"}]),
    }

    # 4. then and now: 1969 to 1970, housing starts by months from their peak, and the federal funds rate
    peak_66 = "1965-12"
    peak_69 = years(starts, "1968", "1969").idxmax()
    pos_66 = starts.index.get_loc(peak_66)
    pos_69 = starts.index.get_loc(peak_69)
    window = 37
    aligned = pd.DataFrame(
        {
            "1966": starts.iloc[pos_66 : pos_66 + window].values,
            "1969": starts.iloc[pos_69 : pos_69 + window].values,
        },
        index=list(range(window)),
    )
    facts["peak_69"] = (peak_69, starts.loc[peak_69])
    facts["low_70"] = (years(starts, "1969", "1970").idxmin(), years(starts, "1969", "1970").min())
    facts["fall_70"] = facts["low_70"][1] / facts["peak_69"][1] - 1
    facts["fall_66_from_peak"] = facts["hs_low_66"][1] / starts.loc[peak_66] - 1
    facts["ff_peak_69"] = (years(fed_funds, "1969", "1970").idxmax(), years(fed_funds, "1969", "1970").max())
    facts["ff_1968_12"] = fed_funds.loc["1968-12"]
    facts["hs_back_70"] = starts.loc["1970-06":"1971-12"][starts.loc["1970-06":"1971-12"] >= facts["peak_69"][1]].index[:1].tolist()
    ff_69 = fed_funds.loc["1968-01":"1971-12"].to_frame("ff")
    out["cc66-then-now"] = {
        "type": "tabs",
        "title": "US housing starts in 1966 and 1969, and the federal funds rate",
        "subtitle": "Starts by months from their peak (December 1965 and January 1969), thousands a year; federal funds rate, monthly averages, 1968 to 1971",
        "note": [
            f"Month 0 is the month starts peaked: December 1965 ({starts.loc[peak_66]:,.0f} thousand a year) and January 1969 ({facts['peak_69'][1]:,.0f} thousand). Their lowest points were October 1966 and January 1970.",
            f"The federal funds rate is the monthly average of the daily effective rate. It went from {facts['ff_1968_12']:.1%} in December 1968 to {facts['ff_peak_69'][1]:.1%} in September 1969.",
        ],
        "source": f"{CENSUS}; {BIS}",
        "tabs": [
            tab("Housing starts", line("US housing starts by months from their peak", aligned, {"1966": "From December 1965", "1969": "From January 1969"}, "number", digits=0, xname="Months from the peak")),
            tab("Federal funds rate", line("US federal funds rate", ff_69, {"ff": "Federal funds rate"}, "percent", markers=[{"x": "1970-06", "label": "Ceiling lifted"}])),
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    for key, value in facts.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
