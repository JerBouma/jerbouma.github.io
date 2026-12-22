"""The charts of /articles/dollar-safe-haven.

Writes assets/data/article-charts/dollar-safe-haven.json and nothing else. Everything comes through the Finance Toolkit:

- daily closes of the ICE US Dollar Index (DX-Y.NYB) from January 1971 and of the S&P 500 (^GSPC) from 1970, both
  from Yahoo Finance (`Toolkit.get_historical_data` with enforce_source="YahooFinance": FinancialModelingPrep has the
  dollar index only from 2007, and its S&P 500 history is stuck at 330.22 from January 1991 to February 1993);
- daily exchange rates per US dollar from the Bank for International Settlements (`Economics.get_exchange_rates`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/dollar-safe-haven.py

A bear market is a fall of the S&P 500 of at least 20% from a record close, from the record to the lowest close before
the next record, as in /articles/gold-stock-market-crashes. The dollar over a bear market is the change in the dollar
index (or in a currency's price of one dollar) between the closes of the same two days.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dollar-safe-haven"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE_INDEX = "ICE US Dollar Index and S&P 500 daily closes via Yahoo Finance; data to 31 December 2025"
SOURCE_FX = "Bank for International Settlements, daily exchange rates; S&P 500 daily closes via Yahoo Finance; data to 31 December 2025"
LABELS = {
    "1973": "1973-74",
    "1980": "1980-82",
    "1987": "1987",
    "1990": "1990",
    "1998": "1998",
    "2000": "2000-02",
    "2007": "2007-09",
    "2018": "2018",
    "2020": "2020",
    "2022": "2022",
    "2025": "2025",
}
CURRENCIES = {
    "Japan": "Yen",
    "Switzerland": "Swiss franc",
    "Germany": "Euro",
    "United Kingdom": "Pound",
    "Australia": "Australian dollar",
    "South Korea": "Korean won",
    "Mexico": "Mexican peso",
}


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def weekdays(frame):
    frame = frame.copy()
    frame.index = pd.to_datetime(frame.index.astype(str))
    return frame[frame.index.dayofweek < 5]


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    fx = economics.get_exchange_rates(countries=list(CURRENCIES)).astype(float)
    toolkit = Toolkit(
        ["DX-Y.NYB", "^GSPC"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="1970-01-01",
        end_date="2025-12-31",
        benchmark_ticker=None,
        progress_bar=False,
        enforce_source="YahooFinance",
    )
    close = weekdays(toolkit.get_historical_data()["Close"]).loc[:"2025-12-31"]
    return weekdays(fx).loc[:"2025-12-31"], close["^GSPC"].dropna(), close["DX-Y.NYB"].dropna()


def bear_markets(spx, threshold):
    """Falls of at least `threshold` from a record close, from the record to the lowest close before the next one."""
    record = spx.cummax()
    after = spx.loc["1971-08-15":]
    episodes, falling = [], False
    peak = record.loc[: after.index[0]].idxmax()
    low_value, low_day = after.iloc[0], after.index[0]
    for day, value in after.items():
        if value == record[day]:
            if falling:
                episodes.append((peak, low_day))
            falling, peak, low_value, low_day = False, day, value, day
        else:
            if value < low_value:
                low_value, low_day = value, day
            if value / record[day] - 1 <= -threshold:
                falling = True
    if falling:
        episodes.append((peak, low_day))
    return episodes


def at(series, day):
    """The last value on or before `day`."""
    return series.dropna().loc[:day].iloc[-1]


def change(series, start, end):
    return at(series, end) / at(series, start) - 1


def main():
    fx, spx, dxy = load()
    euro_spx = spx * fx["Germany"].reindex(spx.index).ffill()
    charts = {}

    # 1. The dollar index in each bear market
    def table(threshold):
        rows = []
        for peak, low in bear_markets(spx, threshold):
            rows.append(
                {
                    "label": LABELS[str(peak.year)],
                    "peak": peak.date().isoformat(),
                    "low": low.date().isoformat(),
                    "S&P 500": spx[low] / spx[peak] - 1,
                    "Dollar index": change(dxy, peak, low),
                    "S&P 500 in euros": change(euro_spx, peak, low),
                }
            )
        return pd.DataFrame(rows)

    bears, wider = table(0.20), table(0.15)
    print(bears.round(3).to_string())
    print(wider.round(3).to_string())
    float_to_low = change(dxy, "1973-03-19", "1974-10-03")
    before_float = change(dxy, "1973-01-11", "1973-03-19")
    print("1973-74: record to the float", round(before_float, 3), "float to the low", round(float_to_low, 3))
    charts["dsh-bears"] = {
        "type": "tabs",
        "title": "The dollar in US bear markets",
        "tabs": [
            {
                "label": "Falls of 20% or more",
                "type": "bar",
                "title": "The dollar index and the S&P 500 in each bear market since 1971",
                "subtitle": "Change from the S&P 500's record close to its lowest close, falls of 20% or more, 1973 to 2022",
                "source": SOURCE_INDEX,
                "format": "percent",
                "x": bears["label"].tolist(),
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in bears["S&P 500"]]},
                    {"name": "Dollar index", "data": [r(v) for v in bears["Dollar index"]]},
                ],
            },
            {
                "label": "Falls of 15% or more",
                "type": "bar",
                "title": "The dollar index and the S&P 500 in each fall of 15% or more since 1971",
                "subtitle": "Change from the S&P 500's record close to its lowest close, falls of 15% or more, 1973 to 2025",
                "source": SOURCE_INDEX,
                "format": "percent",
                "x": wider["label"].tolist(),
                "series": [
                    {"name": "S&P 500", "data": [r(v) for v in wider["S&P 500"]]},
                    {"name": "Dollar index", "data": [r(v) for v in wider["Dollar index"]]},
                ],
            },
        ],
        "note": [
            "A bear market is a fall of the S&P 500 of at least 20% from a record close, from the record to the lowest close before the next record (price index, daily closes). The dollar index is measured between the closes of the same two days.",
            "The ICE US Dollar Index measures the dollar against six currencies: the euro (57.6%, before 1999 the currencies it replaced), the yen (13.6%), the pound (11.9%), the Canadian dollar (9.1%), the Swedish krona (4.2%) and the Swiss franc (3.6%). Its basket has changed once since 1973, when the euro came in. A rise means the dollar gained.",
            f"The 1973-74 fall starts in January 1973, before the dollar's devaluation of February 1973 and the move to floating rates in March. From 19 March 1973 to the low of October 1974 the dollar index rose {float_to_low:.1%}, after falling {-before_float:.1%} between the record and the float.",
        ],
    }

    # 2. Month by month: correlation over time and the dollar by tenth of months
    monthly = pd.DataFrame({"S&P 500": spx.resample("ME").last(), "Dollar index": dxy.resample("ME").last()})
    monthly = monthly.pct_change().loc["1971-09":"2025-12"].dropna()
    rolling = monthly["S&P 500"].rolling(60).corr(monthly["Dollar index"]).dropna()
    print("rolling correlation by year end", rolling.resample("YE").last().round(2).to_dict())
    tenths, stats = {}, {}
    for name, (start, end) in {"1971 to 2007": ("1971-09", "2007-12"), "2008 to 2025": ("2008-01", "2025-12")}.items():
        part = monthly.loc[start:end].copy()
        part["Tenth"] = pd.qcut(part["S&P 500"], 10, labels=False) + 1
        tenths[name] = part.groupby("Tenth")["Dollar index"].mean()
        cut = part["S&P 500"].quantile(0.1)
        worst, other = part.loc[part["S&P 500"] <= cut, "Dollar index"], part.loc[part["S&P 500"] > cut, "Dollar index"]
        t_value = (worst.mean() - other.mean()) / np.sqrt(worst.var() / len(worst) + other.var() / len(other))
        stats[name] = {
            "months": len(part),
            "worst tenth": worst.mean(),
            "all months": part["Dollar index"].mean(),
            "t": t_value,
            "correlation": part[["S&P 500", "Dollar index"]].corr().iloc[0, 1],
        }
    print(pd.DataFrame(stats).round(4).to_string())
    print(pd.DataFrame(tenths).round(4).to_string())
    full = monthly.copy()
    cut = full["S&P 500"].quantile(0.1)
    worst, other = full.loc[full["S&P 500"] <= cut, "Dollar index"], full.loc[full["S&P 500"] > cut, "Dollar index"]
    t_full = (worst.mean() - other.mean()) / np.sqrt(worst.var() / len(worst) + other.var() / len(other))
    print("full sample worst tenth", round(worst.mean(), 4), "t", round(t_full, 2), "corr", round(full.corr().iloc[0, 1], 2))
    early, late = stats["1971 to 2007"], stats["2008 to 2025"]
    charts["dsh-corr"] = {
        "type": "tabs",
        "title": "The dollar and US shares month by month",
        "tabs": [
            {
                "label": "Correlation over time",
                "type": "line",
                "title": "Correlation of the dollar index with the S&P 500",
                "subtitle": "Monthly changes, rolling five years, 1976 to 2025",
                "source": SOURCE_INDEX,
                "format": "ratio",
                "x": [d.strftime("%Y-%m") for d in rolling.index],
                "series": [{"name": "Correlation", "data": [r(v, 3) for v in rolling]}],
                "markers": [{"x": "2008-09", "label": "Lehman Brothers"}],
            },
            {
                "label": "Dollar by tenth of months",
                "type": "bar",
                "title": "Average monthly change of the dollar index by tenth of months for the S&P 500",
                "subtitle": "From the worst tenth of months for the S&P 500 (1) to the best (10), September 1971 to 2007 and 2008 to 2025",
                "source": SOURCE_INDEX,
                "format": "percent",
                "x": [str(i) for i in range(1, 11)],
                "xname": "Tenth of months for the S&P 500",
                "series": [{"name": name, "data": [r(v) for v in values]} for name, values in tenths.items()],
            },
        ],
        "note": [
            "The correlation measures how closely two series move together, from -1 (always in opposite directions) through 0 (no link) to 1 (always together). Each point uses the 60 monthly changes up to that month, from month-end closes.",
            f"From September 1971 to December 2007 the dollar index changed {early['worst tenth']:.1%} in the average month of the worst tenth for US shares and {early['all months']:.1%} in all months (t-value {early['t']:.1f}, correlation {early['correlation']:.2f}). From 2008 to 2025 it rose {late['worst tenth']:.1%} in the worst tenth and {late['all months']:.1%} in all months (t-value {late['t']:.1f}, correlation {late['correlation']:.2f}).",
            f"The split at 2008 is chosen after looking at the data. Over the whole period the dollar index rose {worst.mean():.1%} in the worst tenth of months (t-value {t_full:.1f}).",
        ],
    }

    # 3. The dollar against single currencies in the three bear markets since 2007
    episodes = {"2007-09": ("2007-10-09", "2009-03-09"), "2020": ("2020-02-19", "2020-03-23"), "2022": ("2022-01-03", "2022-10-12")}
    against = pd.DataFrame({name: {label: change(fx[country], start, end) for country, label in CURRENCIES.items()} for name, (start, end) in episodes.items()})
    print(against.round(3).to_string())
    charts["dsh-fx"] = {
        "type": "bar",
        "title": "The dollar against single currencies in US bear markets",
        "subtitle": "Change in the price of one US dollar in each currency, from the S&P 500's record close to its lowest close",
        "source": SOURCE_FX,
        "format": "percent",
        "x": list(against.index),
        "series": [{"name": name, "data": [r(v) for v in against[name]]} for name in against.columns],
        "note": [
            "A rise means the dollar gained against that currency: the rates are units of each currency per dollar.",
            "Dates of the S&P 500's record close and lowest close: 9 October 2007 to 9 March 2009, 19 February to 23 March 2020, 3 January to 12 October 2022.",
        ],
    }

    # 4. Day by day in the three bear markets since 2007
    windows = {
        "2007-09": ("2007-10-09", "2009-03-09", [{"x": "2008-09-15", "label": "Lehman Brothers"}]),
        "2020": ("2020-02-19", "2020-04-30", [{"x": "2020-03-19", "label": "Fed swap lines"}]),
        "2022": ("2022-01-03", "2022-10-12", [{"x": "2022-03-16", "label": "First Fed hike"}]),
    }
    tabs = []
    for name, (start, end, markers) in windows.items():
        window = pd.DataFrame({"S&P 500": spx, "Dollar index": dxy}).loc[start:end].ffill()
        rebased = window / window.iloc[0] * 100
        print(name, rebased.iloc[[0, -1]].round(1).to_dict(), "dollar high", rebased["Dollar index"].idxmax().date(), round(rebased["Dollar index"].max(), 1))
        tabs.append(
            {
                "label": name,
                "type": "line",
                "title": f"The dollar index and the S&P 500, {name}",
                "subtitle": f"Daily closes, {pd.Timestamp(start):%-d %B %Y} = 100, to {pd.Timestamp(end):%-d %B %Y}",
                "source": SOURCE_INDEX,
                "format": "number",
                "x": [d.strftime("%Y-%m-%d") for d in rebased.index],
                "series": [{"name": column, "data": [r(v, 2) for v in rebased[column]]} for column in rebased.columns],
                "markers": markers,
            }
        )
    turn_2008 = change(dxy, "2008-07-15", "2008-11-21")
    turn_2020 = change(dxy, "2020-03-09", "2020-03-20")
    lehman = {"Dollar index": change(dxy, "2008-09-12", "2008-11-20"), "S&P 500": change(spx, "2008-09-12", "2008-11-20")}
    print("2008 low to high", round(turn_2008, 3), "2020 9-20 March", round(turn_2020, 3), "Lehman to Nov low", {k: round(v, 3) for k, v in lehman.items()})
    charts["dsh-daily"] = {
        "type": "tabs",
        "title": "The dollar day by day in US bear markets",
        "tabs": tabs,
        "note": [
            f"In 2008 the dollar index rose {turn_2008:.0%} from its low of 15 July to its high of 21 November. In March 2020 it rose {turn_2020:.0%} in the nine trading days from 9 to 20 March.",
            "The 2020 tab runs to the end of April to show what came after the low of 23 March; the other two end at the S&P 500's low.",
        ],
    }

    # 5. The S&P 500 in dollars and in euros in each bear market
    charts["dsh-eur"] = {
        "type": "bar",
        "title": "The S&P 500 in dollars and in euros in each bear market since 1971",
        "subtitle": "Change from the S&P 500's record close to its lowest close, falls of 20% or more, 1973 to 2022",
        "source": SOURCE_FX,
        "format": "percent",
        "x": bears["label"].tolist(),
        "series": [
            {"name": "In dollars", "data": [r(v) for v in bears["S&P 500"]]},
            {"name": "In euros", "data": [r(v) for v in bears["S&P 500 in euros"]]},
        ],
        "note": [
            "The S&P 500 price index converted at the Bank for International Settlements' daily rate of euros per dollar; before 1999 that is the Deutschmark rate converted at 1.95583 Deutschmarks to the euro, so the bars before 1999 show a German investor. No currency hedge, no dividends.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
