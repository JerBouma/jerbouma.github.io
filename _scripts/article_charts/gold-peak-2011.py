"""The charts of /articles/gold-peak-2011.

Writes assets/data/article-charts/gold-peak-2011.json and nothing else.
The daily gold futures prices need a FinancialModelingPrep key; the rest comes from the
Finance Toolkit's Economics module.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-peak-2011.py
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

SLUG = "gold-peak-2011"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

WORLD_BANK = "World Bank, Commodity Price Data (The Pink Sheet)"
WORLD_BANK_REAL = "World Bank, Commodity Price Data (The Pink Sheet); US Bureau of Labor Statistics, consumer price index"
TREASURY = "US Department of the Treasury, real yield curve rates"
SHILLER = "Robert Shiller, US stock market data"
FUTURES = "COMEX gold futures via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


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


def month_label(period: str) -> str:
    """2011-09 as Sep 11."""
    return pd.Period(period, freq="M").strftime("%b %y")


def month_names(frame):
    frame = frame.copy()
    frame.index = [month_label(label) for label in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1995-01-01", end_date="2025-12-31")

    gold = economics.get_commodity_prices(commodity="Gold")["Gold"].astype(float)
    gold.index = gold.index.astype(str)
    real = economics.get_commodity_prices(commodity="Gold", deflate_with="United States")["Gold"].astype(float)
    real.index = real.index.astype(str)
    missing = list(real.loc["2000-01":"2025-12"][real.loc["2000-01":"2025-12"].isna()].index)
    print("real months missing:", missing)
    real = real.interpolate(limit_area="inside")

    # 1. The gold price by month, 2000 to 2016, and after inflation to 2025
    nominal = gold.loc["2000-01":"2016-12"].to_frame("Gold")
    real_to_2016 = real.loc["2000-01":"2016-12"].to_frame("Gold")
    real_to_2025 = real.loc["2000-01":"2025-12"].to_frame("Gold")
    crisis_markers = [
        {"x": "Sep 08", "label": "Lehman Brothers"},
    ]
    low_2008 = gold.loc["2008-01":"2009-06"].idxmin()
    peak_2011 = gold.loc["2000-01":"2015-12"].idxmax()
    low_after = gold.loc[peak_2011:"2018-12"].idxmin()
    facts["low_2008"] = (low_2008, gold.loc[low_2008])
    facts["peak_2011"] = (peak_2011, gold.loc[peak_2011])
    facts["rise_low_2008_to_peak"] = gold.loc[peak_2011] / gold.loc[low_2008]
    facts["low_after_peak"] = (low_after, gold.loc[low_after])
    facts["fall_peak_to_low"] = gold.loc[low_after] / gold.loc[peak_2011] - 1
    facts["real_fall_peak_to_low"] = real.loc[low_after] / real.loc[peak_2011] - 1
    facts["fall_peak_to_dec13"] = gold.loc["2013-12"] / gold.loc[peak_2011] - 1
    facts["rise_2001_to_peak"] = gold.loc[peak_2011] / gold.loc["1999-01":"2001-12"].min()
    facts["sep08"] = gold.loc["2008-09"]
    facts["mar08"] = gold.loc["2008-03"]
    facts["dec_2025"] = gold.loc["2025-12"]
    facts["dec_2025_vs_peak"] = gold.loc["2025-12"] / gold.loc[peak_2011]
    facts["real_peak_2011_dec25_dollars"] = real.loc[peak_2011]
    facts["real_dec_2025_vs_peak"] = real.loc["2025-12"] / real.loc[peak_2011]
    above = real.loc["2011-10":][real.loc["2011-10":] > real.loc[peak_2011]]
    facts["first_month_real_above_2011"] = above.index[0]
    above_nominal = gold.loc["2011-10":][gold.loc["2011-10":] > gold.loc[peak_2011]]
    facts["first_month_nominal_above_2011"] = above_nominal.index[0]
    dec = gold[gold.index.str.endswith("-12")]
    facts["dec_to_dec_2013"] = dec.loc["2013-12"] / dec.loc["2012-12"] - 1
    out["g11-price"] = {
        "type": "tabs",
        "title": "Gold price",
        "subtitle": "US dollars per troy ounce, monthly average",
        "note": [
            "The World Bank's price is the average of each month, so it sits below the highest prices of single days: gold futures closed at $1,892 on 22 August 2011, while the average of September 2011 was $1,772.",
            "After inflation, prices are in US dollars of December 2025, deflated with the US consumer price index. That index has no figure for October 2025, when the government shutdown stopped the count, so the real price of that month lies halfway between September and November.",
        ],
        "source": WORLD_BANK_REAL,
        "tabs": [
            tab("2000 to 2016", line("Gold price, US dollars per ounce", month_names(nominal), {"Gold": "Gold"}, "price", 0, markers=crisis_markers)),
            tab("After inflation, 2000 to 2016", line("Gold price in dollars of December 2025", month_names(real_to_2016), {"Gold": "Gold after inflation"}, "price", 0, markers=crisis_markers)),
            tab("After inflation, 2000 to 2025", line("Gold price in dollars of December 2025", month_names(real_to_2025), {"Gold": "Gold after inflation"}, "price", 0)),
        ],
    }

    # 2. Gold and the 10-year real yield, monthly, 2006 to 2015
    real_yields = economics.get_real_yield_curve(countries="United States", period="daily")
    real_yield = real_yields[("United States", "10Y")].astype(float).dropna()
    real_yield.index = real_yield.index.to_timestamp()
    real_yield = real_yield.resample("ME").mean()
    real_yield.index = real_yield.index.strftime("%Y-%m")
    window = pd.DataFrame({"Gold": gold, "Real yield": real_yield}).loc["2006-01":"2015-12"]
    yield_markers = [
        {"x": "Nov 08", "label": "Fed starts buying"},
    ]
    facts["real_yield_2007_avg"] = real_yield.loc["2006-01":"2007-12"].mean()
    facts["real_yield_nov08"] = real_yield.loc["2008-11"]
    facts["real_yield_sep11"] = real_yield.loc["2011-09"]
    facts["real_yield_low"] = (real_yield.loc["2011-01":"2013-12"].idxmin(), real_yield.loc["2011-01":"2013-12"].min())
    facts["real_yield_apr13_dec13"] = (real_yield.loc["2013-04"], real_yield.loc["2013-12"])
    facts["gold_oct12"] = gold.loc["2012-10"]
    facts["gold_dec12"] = gold.loc["2012-12"]
    facts["real_yield_dec25"] = real_yield.loc["2025-12"]
    out["g11-real-yield"] = {
        "type": "tabs",
        "title": "Gold and the US 10-year real yield",
        "subtitle": "Monthly averages, January 2006 to December 2015",
        "note": [
            "The real yield is the yield of 10-year Treasury inflation-protected securities (TIPS): what a safe ten-year bond pays on top of inflation.",
            "The jump to almost 3% in October and November 2008 came in the panic after Lehman Brothers, when investors sold TIPS to raise cash and the bonds traded far below their usual value. Before the crisis the real yield was about 2%.",
        ],
        "source": f"{WORLD_BANK}; {TREASURY}",
        "tabs": [
            tab("Gold", line("Gold price, US dollars per ounce", month_names(window), {"Gold": "Gold"}, "price", 0, markers=yield_markers)),
            tab("Real yield", line("US 10-year real yield", month_names(window), {"Real yield": "10-year real yield"}, "percent", 4, markers=yield_markers)),
        ],
    }

    # 3. US inflation, 2005 to 2015 (in the text, under the 2013 chart's code)
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    cpi = shiller["Consumer Price Index"].astype(float)
    inflation = (cpi / cpi.shift(12) - 1).loc["2005-01":"2015-12"].to_frame("Inflation")
    facts["inflation_peak_2011"] = (inflation.loc["2011-01":"2012-12", "Inflation"].idxmax(), inflation.loc["2011-01":"2012-12", "Inflation"].max())
    facts["inflation_avg_2012_2015"] = inflation.loc["2012-01":"2015-12", "Inflation"].mean()
    facts["inflation_2008_peak"] = (inflation.loc["2008-01":"2008-12", "Inflation"].idxmax(), inflation.loc["2008-01":"2008-12", "Inflation"].max())
    facts["inflation_2009_low"] = (inflation.loc["2009-01":"2009-12", "Inflation"].idxmin(), inflation.loc["2009-01":"2009-12", "Inflation"].min())
    facts["inflation_2015_dec"] = inflation.loc["2015-12", "Inflation"]
    facts["months_above_3pct_2012_2015"] = int((inflation.loc["2012-01":"2015-12", "Inflation"] > 0.03).sum())
    # 4. Daily gold futures prices in 2011 and in 2013
    toolkit = Toolkit(["GCUSD"], api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"], start_date="2011-01-03", end_date="2013-12-31", benchmark_ticker=None, progress_bar=False)
    daily = toolkit.get_historical_data()["Close"]
    daily = (daily["GCUSD"] if isinstance(daily, pd.DataFrame) else daily).astype(float).sort_index()
    daily.index = pd.to_datetime(daily.index.astype(str))
    in_2011 = daily.loc["2011-07-01":"2011-12-30"].to_frame("Gold")
    in_2013 = daily.loc["2013-03-01":"2013-07-31"].to_frame("Gold")
    in_2011.index = in_2011.index.strftime("%Y-%m-%d")
    in_2013.index = in_2013.index.strftime("%Y-%m-%d")
    facts["daily_high"] = (daily.idxmax().date(), daily.max())
    facts["jul1_2011"] = daily.loc["2011-07-01"]
    facts["aug4_aug22_2011"] = daily.loc["2011-08-22"] / daily.loc["2011-08-04"] - 1
    facts["sep20_sep26_2011"] = (daily.loc["2011-09-20"], daily.loc["2011-09-26"], daily.loc["2011-09-26"] / daily.loc["2011-09-20"] - 1)
    facts["dec_2011_low"] = (daily.loc["2011-12"].idxmin().date(), daily.loc["2011-12"].min())
    facts["apr11_apr15_2013"] = (daily.loc["2013-04-11"], daily.loc["2013-04-15"], daily.loc["2013-04-15"] / daily.loc["2013-04-11"] - 1)
    facts["apr12_one_day"] = daily.loc["2013-04-12"] / daily.loc["2013-04-11"] - 1
    facts["apr15_one_day"] = daily.loc["2013-04-15"] / daily.loc["2013-04-12"] - 1
    facts["jun_2013_low"] = (daily.loc["2013-06":"2013-07"].idxmin().date(), daily.loc["2013-06":"2013-07"].min())
    facts["may21_jun27_2013"] = daily.loc["2013-06-27"] / daily.loc["2013-05-21"] - 1
    futures_note = "These are daily closing prices of gold futures on COMEX in New York, so they differ a little from the London prices and from the monthly averages in the other charts."
    out["g11-summer"] = line("Gold futures price by trading day", in_2011, {"Gold": "Gold"}, "price", 1,
        subtitle="US dollars per troy ounce, closing price, 1 July to 30 December 2011",
        markers=[
            {"x": "2011-08-05", "label": "US downgrade"},
            {"x": "2011-09-21", "label": "Operation Twist"},
        ],
        note=[futures_note, "The Federal Reserve announced its plan to swap short Treasuries for long ones, known as Operation Twist, on 21 September 2011."],
        source=FUTURES)
    out["g11-crash"] = line("Gold futures price by trading day", in_2013, {"Gold": "Gold"}, "price", 1,
        subtitle="US dollars per troy ounce, closing price, 1 March to 31 July 2013",
        markers=[
            {"x": "2013-04-12", "label": "Two-day fall"},
            {"x": "2013-05-22", "label": "Bernanke on tapering"},
            {"x": "2013-06-19", "label": "Fed press conference"},
        ],
        note=[futures_note, "Ben Bernanke told Congress on 22 May 2013 that the Fed was prepared to increase or reduce the pace of its bond buying, and said at his press conference of 19 June 2013 that it expected to slow the purchases later that year."],
        source=FUTURES)

    # 5. Then and Now: gold around its peaks of September 2011 and August 2020
    peak_2020 = gold.loc["2019-01":"2021-12"].idxmax()
    months = range(-36, 52)

    def around(peak: str) -> list:
        start = list(gold.index).index(peak)
        return [gold.iloc[start + m] / gold.iloc[start] * 100 if start + m < len(gold) else None for m in months]

    then_now = pd.DataFrame({"2011": around(peak_2011), "2020": around(peak_2020)}, index=list(months))
    low_2020 = gold.loc[peak_2020:"2023-12"].idxmin()
    back_above = gold.loc[low_2020:][gold.loc[low_2020:] > gold.loc[peak_2020]].index[0]
    facts["peak_2020"] = (peak_2020, gold.loc[peak_2020])
    facts["low_after_2020"] = (low_2020, gold.loc[low_2020], gold.loc[low_2020] / gold.loc[peak_2020] - 1)
    facts["back_above_2020_peak"] = back_above
    facts["rise_into_2020"] = (gold.loc["2018-01":"2019-06"].idxmin(), gold.loc[peak_2020] / gold.loc["2018-01":"2019-06"].min())
    facts["rise_into_2011_3y"] = then_now.loc[-36, "2011"], then_now.loc[-36, "2020"]
    facts["real_yield_2020"] = (real_yield.loc["2020-08"], real_yield.loc["2022-10"])
    facts["level_51_after"] = (then_now.loc[51, "2011"], then_now.loc[51, "2020"])
    facts["level_26_after"] = (then_now.loc[26, "2011"], then_now.loc[26, "2020"])
    label_2020 = pd.Period(peak_2020, freq="M").strftime("%B %Y")
    label_2011 = pd.Period(peak_2011, freq="M").strftime("%B %Y")
    out["g11-then-now"] = {
        "type": "line",
        "title": "Gold price around its peaks of 2011 and 2020",
        "subtitle": f"Monthly average, months before and after the peak, {label_2011} and {label_2020} = 100",
        "x": [str(m) for m in then_now.index],
        "series": [
            {"name": f"From {label_2011}", "data": values(then_now["2011"], 1)},
            {"name": f"From {label_2020}", "data": values(then_now["2020"], 1)},
        ],
        "format": "number",
        "xname": "Months from the peak",
        "note": [
            f"Month 0 is the month with the highest average price: {label_2011}, and {label_2020} after the pandemic began. The chart runs from three years before to 51 months after each peak, to December 2015 and to November 2024.",
        ],
        "source": WORLD_BANK,
    }
    return out, facts


def main():
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    for key, value in facts.items():
        print(key, value)


if __name__ == "__main__":
    main()
