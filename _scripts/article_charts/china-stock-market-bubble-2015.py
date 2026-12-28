"""The charts of /articles/china-stock-market-bubble-2015.

Writes assets/data/article-charts/china-stock-market-bubble-2015.json and nothing else.
The Shanghai Composite and the Shenzhen Component come through the Toolkit's historical
data (Yahoo Finance) and need the FMP key in the environment; the policy rate comes from
the BIS and real GDP from the Global Macro Database through the Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/china-stock-market-bubble-2015.py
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

SLUG = "china-stock-market-bubble-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily index closes from Yahoo Finance"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if extra.pop("area", False):
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def days(frame):
    frame = frame.copy()
    frame.index = frame.index.strftime("%Y-%m-%d")
    return frame


def charts() -> dict:
    out = {}

    toolkit = Toolkit(
        ["000001.SS", "399001.SZ"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date="2014-01-01",
        end_date="2025-12-31",
        enforce_source="YahooFinance",
    )
    closes = toolkit.get_historical_data()["Close"][["000001.SS", "399001.SZ"]].astype(float)
    closes.index = closes.index.to_timestamp()
    # the series repeats the previous close on holidays: keep trading days only
    closes = closes[(closes.diff() != 0).any(axis=1)]
    shanghai = closes[["000001.SS"]]

    # 1. Shanghai Composite, daily 2014 to 2016 and month ends 2014 to 2025
    short = days(shanghai.loc["2014-01-01":"2016-12-31"])
    longer = shanghai.resample("ME").last()
    longer.index = longer.index.strftime("%Y-%m")
    names = {"000001.SS": "Shanghai Composite"}
    out["csb-index"] = {
        "type": "tabs",
        "title": "Shanghai Composite Index",
        "subtitle": "Daily closes, 2014 to 2016, and month-end closes, 2014 to 2025",
        "note": [
            "The index rose from 2,048 at the end of June 2014 to 5,166 on 12 June 2015, about 2.5 times its level a year earlier. By 28 January 2016 it was back at 2,656, almost half below the peak.",
            "The Shanghai Composite is a price index without dividends, in yuan. In December 2025 it closed at 3,969, about a quarter below the peak of June 2015.",
        ],
        "source": PRICES,
        "tabs": [
            tab("2014 to 2016", line("Shanghai Composite Index", short, names, "number", 1, area=True, markers=markers(("2014-11-21", "First rate cut"), ("2015-06-12", "Peak"), ("2015-07-06", "Rescue"), ("2016-01-04", "Circuit breaker")))),
            tab("2014 to 2025", line("Shanghai Composite Index, month end", longer, names, "number", 1, area=True, markers=markers(("2015-06", "Peak"), ("2024-09", "Stimulus")))),
        ],
    }

    # 2. Policy rate cuts and slower growth
    economics = Economics(start_date="2010-01-01", end_date="2017-12-31")
    rate = economics.get_central_bank_policy_rate(countries=["China"])
    rate.index = rate.index.to_timestamp()
    rate = rate.astype(float).resample("ME").last().loc["2014-01":"2016-12"]
    rate.index = rate.index.strftime("%Y-%m")
    growth = economics.get_gross_domestic_product(inflation_adjusted=True, countries=["China"], growth=True)
    growth.index = growth.index.astype(str)
    growth = growth.astype(float).loc["2010":"2017"]
    out["csb-rates"] = {
        "type": "tabs",
        "title": "China's policy rate and economic growth",
        "subtitle": "One-year lending rate at month end, 2014 to 2016, and real GDP growth, 2010 to 2017",
        "note": [
            "The BIS series for China is the People's Bank of China's benchmark one-year lending rate. It was cut six times between November 2014 and October 2015, from 6% to 4.35%.",
            "Real GDP growth is the change in total output at constant prices from one year to the next: 7.5% in 2014, 7.0% in 2015 and 6.8% in 2016 in this series.",
        ],
        "source": f"{BIS_RATES}; {GMD}",
        "tabs": [
            tab("Policy rate", line("One-year lending rate", rate, {"China": "Policy rate"}, "percent", 4, area=True, markers=markers(("2014-11", "First cut"), ("2015-10", "Last cut")))),
            tab("Real GDP growth", line("Real GDP growth", growth, {"China": "China"}, "percent", 4, kind="bar")),
        ],
    }

    # 3. The first fall: Shanghai and Shenzhen from the peak, 12 June 2015 = 100
    first = closes.loc["2015-06-01":"2015-07-31"]
    first = days(first / closes.loc["2015-06-12"] * 100)
    both = {"000001.SS": "Shanghai Composite", "399001.SZ": "Shenzhen Component"}
    out["csb-crash"] = {
        **line("Shanghai and Shenzhen share indices, 12 June 2015 = 100", first, both, "number", 1, markers=markers(("2015-06-12", "Peak"), ("2015-07-06", "Rescue"))),
        "subtitle": "Daily closes, June and July 2015, 12 June 2015 = 100",
        "note": [
            "From the peak on 12 June to 8 July 2015 the Shanghai Composite lost 32% and the Shenzhen Component, with more small and technology companies, 39%. The rescue measures came over the weekend of 4 and 5 July; 6 July was the first trading day after them.",
            "By 8 July about half of the companies listed in Shanghai and Shenzhen had asked for their shares to be suspended. That evening the regulator barred shareholders with more than 5% of a company from selling for six months.",
        ],
        "source": PRICES,
    }

    # 4. The second fall: from the devaluation to the low of January 2016, 10 August 2015 = 100
    second = closes.loc["2015-08-03":"2016-02-29"]
    second = days(second / closes.loc["2015-08-10"] * 100)
    out["csb-second"] = {
        **line("Shanghai and Shenzhen share indices, 10 August 2015 = 100", second, both, "number", 1, markers=markers(("2015-08-11", "Devaluation"), ("2015-08-24", "24 August"), ("2016-01-04", "Circuit breaker"), ("2016-01-28", "Low"))),
        "subtitle": "Daily closes, August 2015 to February 2016, 10 August 2015 = 100",
        "note": [
            "The yuan was devalued on 11 August 2015. On 24 August the Shanghai Composite fell 8.5%, its largest one-day fall of the episode. The circuit breaker stopped trading for the day on 4 and 7 January 2016 and was suspended on the evening of 7 January.",
            "On 28 January 2016 the Shanghai Composite closed at 2,656, about a third below its level of 10 August and almost half below the peak.",
        ],
        "source": PRICES,
    }

    # 5. Then and Now: the rally of September 2024 next to the one of November 2014
    then = shanghai["000001.SS"].loc["2014-11-21":]
    now = shanghai["000001.SS"].loc["2024-09-23":"2025-12-31"]
    count = len(now)
    paths = pd.DataFrame(index=[str(day) for day in range(count)])
    paths["2014"] = (then.iloc[:count] / then.iloc[0] * 100).values
    paths["2024"] = (now / now.iloc[0] * 100).values
    recent = days(shanghai.loc["2024-07-01":"2025-12-31"])
    out["csb-paths"] = {
        "type": "tabs",
        "title": "Two rallies in Shanghai",
        "subtitle": "By trading days from the policy announcement, day 0 = 100; daily closes to December 2025",
        "note": [
            "Day 0 is the last close before each policy announcement: 21 November 2014, the evening the People's Bank of China announced its first rate cut (the index had already risen about a fifth since June 2014), and 23 September 2024, the day before its package for the stock market. Both lines run for as many trading days as there were from 23 September 2024 to 31 December 2025.",
            "Six trading days later, on 8 October 2024, the index closed 27% above day 0. On 31 December 2025 it closed at 3,969, 44% above day 0.",
        ],
        "source": PRICES,
        "tabs": [
            tab("Both rallies, by trading days", {**line("Shanghai Composite, day 0 = 100", paths, {"2014": "From 21 November 2014", "2024": "From 23 September 2024"}, "number", 1), "xname": "Trading days from day 0"}),
            tab("July 2024 to December 2025", line("Shanghai Composite Index", recent, names, "number", 1, area=True, markers=markers(("2024-09-24", "Stimulus"), ("2025-09-01", "Margin record")))),
        ],
    }

    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
