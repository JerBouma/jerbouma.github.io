"""The charts of /articles/depression-of-1920-1921.

Writes assets/data/article-charts/depression-of-1920-1921.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/depression-of-1920-1921.py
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

SLUG = "depression-of-1920-1921"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
SHILLER = "Robert Shiller, US stock market data"
BOE = "Bank of England, A millennium of macroeconomic data (v3.1)"

UK_GDP = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=4, area=False, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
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


def text_index(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def month_names(frame):
    """Month labels as Jun 20 instead of 1920-06."""
    frame = frame.copy()
    frame.index = [pd.Period(label, freq="M").strftime("%b %y") for label in frame.index]
    return frame


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    countries = ["United States", "United Kingdom"]

    inflation = text_index(economics.get_inflation_rate(period="yearly", rounding=8)[countries])
    unemployment = text_index(economics.get_unemployment_rate(period="yearly")[countries])
    per_person = text_index(economics.get_real_gross_domestic_product_per_capita()[countries])

    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    cpi = shiller["Consumer Price Index"].astype(float)

    millennium = text_index(
        economics.get_millennium_of_macroeconomic_data(
            series=["Consumer price index", "Wholesale/producer price index", "Earnings per head", "Real consumption wages", UK_GDP]
        )
    )

    # 1. US consumer prices and share prices by month, January 1917 to December 1923
    window = shiller.loc["1917-01":"1923-12"]
    prices = (window[["Consumer Price Index"]] / cpi.loc["1920-06"] * 100).rename(columns={"Consumer Price Index": "CPI"})
    shares = (window[["Price"]] / window.loc["1920-06", "Price"] * 100)
    peak_markers = [{"x": "Jun 20", "label": "7% discount rate"}, {"x": "Jul 21", "label": "Recession ends"}]
    facts["cpi_feb19_to_jun20"] = cpi.loc["1920-06"] / cpi.loc["1919-02"] - 1
    facts["cpi_jun20_to_low"] = cpi.loc["1920-07":"1923-12"].min() / cpi.loc["1920-06"] - 1
    facts["cpi_low_month"] = cpi.loc["1920-07":"1923-12"].idxmin()
    facts["cpi_jun20_vs_jan15"] = cpi.loc["1920-06"] / cpi.loc["1915-01"] - 1
    facts["shares_jul19_to_aug21"] = shiller.loc["1921-08", "Price"] / shiller.loc["1919-07", "Price"] - 1
    facts["shares_low"] = shiller.loc["1919-07":"1923-12", "Price"].idxmin()
    facts["earnings_1920_to_1921_12"] = shiller.loc["1921-12", "Earnings"] / shiller.loc["1920-01", "Earnings"] - 1
    out["d21-prices"] = {
        "type": "tabs",
        "title": "Consumer prices and share prices in the United States",
        "subtitle": "Monthly, January 1917 to December 1923, June 1920 = 100",
        "note": [
            "Consumer prices are Shiller's monthly consumer price index. Share prices are the monthly average of the S&P Composite and its forerunners, without dividends.",
            "The Federal Reserve Bank of New York raised its discount rate to 7% on 1 June 1920 and kept it there until May 1921. The National Bureau of Economic Research dates the recession from January 1920 to July 1921.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Consumer prices", line("US consumer prices, June 1920 = 100", month_names(prices), {"CPI": "Consumer prices"}, "number", 1, markers=peak_markers)),
            tab("Share prices", line("US share prices, June 1920 = 100", month_names(shares), {"Price": "S&P Composite"}, "number", 1, markers=peak_markers)),
        ],
    }

    # 2. yearly inflation, US and UK, 1913 to 1925 and 1913 to 2025
    war = [{"x": "1914", "label": "War"}, {"x": "1921", "label": "Prices fall"}]
    for country, key in (("United States", "us"), ("United Kingdom", "uk")):
        facts[f"{key}_worst_1920s"] = (inflation[country].loc["1920":"1925"].idxmin(), inflation[country].loc["1920":"1925"].min())
        facts[f"{key}_worst_1930s"] = (inflation[country].loc["1929":"1939"].idxmin(), inflation[country].loc["1929":"1939"].min())
        facts[f"{key}_2025"] = inflation[country].loc["2025"]
        facts[f"{key}_peak_war"] = (inflation[country].loc["1914":"1920"].idxmax(), inflation[country].loc["1914":"1920"].max())
    out["d21-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United States and the United Kingdom",
        "subtitle": "Change in the average price level on the year before, 1913 to 1925 and 1913 to 2025",
        "note": [
            "Each year compares the average price level of that year with the year before, so a fall that started in the middle of 1920 shows mostly in 1921.",
            "The worst year of the Great Depression was 1932 in the United States, when prices fell 10.3%, against 10.9% in 1921. In Britain the worst was 1931, at 4.3%, against 14.0% in 1922. Over the whole of the 1930s prices fell further than in the two years after 1920.",
            "In 2025 inflation was 2.7% in the United States and 3.4% in the United Kingdom.",
        ],
        "source": GMD,
        "tabs": [
            tab("1913 to 1925", line("Consumer price inflation", inflation.loc["1913":"1925"], {"United States": "United States", "United Kingdom": "United Kingdom"}, "percent", kind="bar", markers=war)),
            tab("1913 to 2025", line("Consumer price inflation", inflation.loc["1913":"2025"], {"United States": "United States", "United Kingdom": "United Kingdom"}, "percent", markers=war)),
        ],
    }

    # 3. British pay and prices, 1913 to 1925, 1920 = 100
    uk = millennium.loc["1913":"1925", ["Consumer price index", "Wholesale/producer price index", "Earnings per head"]]
    uk = uk / uk.loc["1920"] * 100
    real_wages = millennium.loc["1913":"1925", ["Real consumption wages"]]
    real_wages = real_wages / real_wages.loc["1913"] * 100
    facts["uk_earnings_1920_22"] = uk.loc["1922", "Earnings per head"] / 100 - 1
    facts["uk_cpi_1920_22"] = uk.loc["1922", "Consumer price index"] / 100 - 1
    facts["uk_wpi_1920_22"] = uk.loc["1922", "Wholesale/producer price index"] / 100 - 1
    facts["uk_real_wage_1913_1920_1922"] = (real_wages.loc["1920"].iloc[0], real_wages.loc["1921"].iloc[0], real_wages.loc["1922"].iloc[0])
    out["d21-pay"] = {
        "type": "tabs",
        "title": "Pay and prices in the United Kingdom",
        "subtitle": "Earnings per head, consumer prices and wholesale prices, yearly, 1913 to 1925, 1920 = 100, and real consumption wages, 1913 = 100",
        "note": [
            "Earnings per head are average yearly earnings of employees. Real consumption wages are those earnings divided by consumer prices.",
            "From 1920 to 1922 earnings fell 25%, consumer prices 21% and wholesale prices 47%.",
        ],
        "source": BOE,
        "tabs": [
            tab("Pay and prices", line("Pay and prices in the United Kingdom, 1920 = 100", uk, {"Earnings per head": "Earnings per head", "Consumer price index": "Consumer prices", "Wholesale/producer price index": "Wholesale prices"}, "number", 1, markers=[{"x": "1920", "label": "Peak"}])),
            tab("Real wages", line("Real consumption wages in the United Kingdom, 1913 = 100", real_wages, {"Real consumption wages": "Real consumption wages"}, "number", 1, area=True)),
        ],
    }

    # 4. unemployment, 1913 to 1929, and output, 1913 = 100
    jobs = unemployment.loc["1913":"1929"]
    output = pd.DataFrame({"United States": per_person["United States"], "United Kingdom": millennium[UK_GDP]}).loc["1913":"1929"]
    output = output / output.loc["1913"] * 100
    facts["us_unemployment_1920_21_23"] = tuple(jobs["United States"].loc[["1920", "1921", "1923"]])
    facts["uk_unemployment_1920_21_22"] = tuple(jobs["United Kingdom"].loc[["1920", "1921", "1922"]])
    facts["uk_unemployment_1923_29_mean"] = jobs["United Kingdom"].loc["1923":"1929"].mean()
    facts["uk_unemployment_1923_29_min"] = jobs["United Kingdom"].loc["1923":"1929"].min()
    facts["us_unemployment_1923_29_mean"] = jobs["United States"].loc["1923":"1929"].mean()
    facts["us_gdppc_1921"] = per_person["United States"].loc["1921"] / per_person["United States"].loc["1920"] - 1
    facts["us_gdppc_1923_vs_1920"] = per_person["United States"].loc["1923"] / per_person["United States"].loc["1920"] - 1
    facts["uk_gdp_1921"] = millennium[UK_GDP].loc["1921"] / millennium[UK_GDP].loc["1920"] - 1
    facts["uk_gdp_1918_to_1921"] = millennium[UK_GDP].loc["1921"] / millennium[UK_GDP].loc["1918"] - 1
    facts["output_1929"] = tuple(output.loc["1929"].round(1)); facts["output_1920_21"] = tuple(output.loc["1921"].round(1)); facts["uk_regain_1913"] = output["United Kingdom"].loc["1919":][output["United Kingdom"].loc["1919":] >= 100].index[:1].tolist()
    out["d21-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and output in the United States and the United Kingdom",
        "subtitle": "Unemployment as a share of the labour force, yearly, 1913 to 1929, and real output, 1913 = 100: GDP per person for the United States, GDP for the United Kingdom",
        "note": [
            "Unemployment of these years is an estimate made long afterwards, and estimates differ: Christina Romer's work makes the American slump of 1921 somewhat milder than the older figures used here.",
            "British output is real GDP within the borders of after 1922, so the departure of most of Ireland does not show as a fall. It includes the coal lockout from April to June 1921.",
        ],
        "source": f"{GMD}; {BOE}",
        "tabs": [
            tab("Unemployment", line("Unemployment", jobs, {"United States": "United States", "United Kingdom": "United Kingdom"}, "percent", markers=[{"x": "1921", "label": "Slump"}])),
            tab("Output", line("Real output, 1913 = 100", output, {"United States": "United States, GDP per person", "United Kingdom": "United Kingdom, GDP"}, "number", 1, markers=[{"x": "1921", "label": "Slump"}])),
        ],
    }

    # 5. then and now: US consumer prices by months from the peak of June 1920 and of 1948
    peak_1948 = cpi.loc["1946-01":"1949-12"].idxmax()
    start_1920 = list(cpi.index).index("1920-06")
    start_1948 = list(cpi.index).index(peak_1948)
    months = range(-24, 37)
    then_now = pd.DataFrame(
        {
            "1920": [cpi.iloc[start_1920 + m] / cpi.iloc[start_1920] * 100 for m in months],
            "1948": [cpi.iloc[start_1948 + m] / cpi.iloc[start_1948] * 100 for m in months],
        },
        index=list(months),
    )
    facts["peak_1948"] = peak_1948
    facts["fall_1948_low"] = then_now["1948"].loc[0:].min() / 100 - 1
    facts["fall_1920_low"] = then_now["1920"].loc[0:].min() / 100 - 1
    facts["rise_24_months_before"] = (then_now.loc[-24, "1920"], then_now.loc[-24, "1948"])
    facts["level_36_months_after"] = (then_now.loc[36, "1920"], then_now.loc[36, "1948"])
    facts["inflation_1946_49"] = inflation["United States"].loc["1946":"1950"].round(4).to_dict()
    label_1948 = pd.Period(peak_1948, freq="M").strftime("%B %Y")
    out["d21-then-now"] = {
        "type": "line",
        "title": "US consumer prices around their peak after each world war",
        "subtitle": f"Months before and after the peak, June 1920 and {label_1948} = 100",
        "x": [str(m) for m in then_now.index],
        "series": [
            {"name": "From June 1920", "data": values(then_now["1920"], 1)},
            {"name": f"From {label_1948}", "data": values(then_now["1948"], 1)},
        ],
        "format": "number",
        "markers": [{"x": "0", "label": "Peak"}],
        "note": [
            f"Month 0 is the month in which consumer prices were highest: June 1920 after the First World War and {label_1948} after the Second. The chart runs from two years before to three years after each peak, to June 1923 and to the same month of 1951.",
        ],
        "source": SHILLER,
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
