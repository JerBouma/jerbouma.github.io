"""The charts of /articles/sweden-price-level-target-1930s.

Writes assets/data/article-charts/sweden-price-level-target-1930s.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the Global Macro Database, so no key
is needed.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sweden-price-level-target-1930s.py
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

SLUG = "sweden-price-level-target-1930s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"

COUNTRIES = ["Sweden", "United Kingdom", "France"]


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
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def years(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    economics = Economics(start_date="1920-01-01", end_date="1940-12-31")
    out = {}

    # 1. The krona: the price of a pound and of a French franc in kronor, 1930 = 100
    fx = years(economics.get_exchange_rates(countries=["Sweden", "United Kingdom", "France"], period="yearly"))
    krona = pd.DataFrame(
        {
            "Pound": fx["Sweden"] / fx["United Kingdom"],
            "Franc": fx["Sweden"] / fx["France"],
        }
    ).loc["1925":"1940"]
    krona_index = krona / krona.loc["1930"] * 100
    print("kronor per pound:\n", krona["Pound"].round(2).to_string())
    print("index 1930 = 100:\n", krona_index.round(1).to_string())
    krona_markers = markers(("1931", "Sweden leaves gold"), ("1933", "Tied to the pound"))
    out["swk-krona"] = line(
        "Price of a pound and a French franc in Swedish kronor",
        krona_index.loc["1927":"1939"],
        {"Pound": "Pound", "Franc": "French franc"},
        "number",
        1,
        subtitle="Yearly average, 1930 = 100, 1927 to 1939",
        source=GMD,
        note=[
            "A higher line means a weaker krona. In 1930, the last full year on gold, a pound cost about 18.1 kronor. France stayed on gold until the autumn of 1936.",
            "Both lines divide kronor per dollar by pounds or francs per dollar. Yearly averages smooth the weeks after September 1931, when the krona moved most.",
        ],
        markers=krona_markers,
    )

    # 2. Prices: consumer prices of Sweden, Britain and France, 1931 = 100, and Sweden to 2025
    cpi = years(economics.get_consumer_price_index(countries=COUNTRIES, period="yearly"))[COUNTRIES].loc["1925":"1940"]
    prices = cpi / cpi.loc["1931"] * 100
    print("consumer prices 1931 = 100:\n", prices.round(1).to_string())
    long_run = Economics(start_date="1925-01-01", end_date="2025-12-31")
    swedish = years(long_run.get_consumer_price_index(countries="Sweden", period="yearly"))[["Sweden"]].loc["1925":"2025"]
    swedish = swedish / swedish.loc["1931"] * 100
    print("Sweden 1931 = 100, selected:", swedish["Sweden"].loc[["1936", "1945", "1970", "1992", "2025"]].round(0).to_dict())
    out["swk-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in Sweden, the United Kingdom and France",
        "subtitle": "Yearly consumer price index, 1931 = 100: 1925 to 1940, and Sweden from 1925 to 2025 on a log scale",
        "note": [
            "1931 is the year Sweden and Britain left gold and the year whose price level the Riksbank set out to keep. France kept the gold standard until the autumn of 1936.",
            "The index is the yearly consumer price index of each country. The Riksbank followed its own weekly consumer price index, built for the purpose, with September 1931 = 100, which is not this series.",
        ],
        "source": GMD,
        "tabs": [
            tab("1925 to 1940", line("Consumer prices in Sweden, the United Kingdom and France", prices, {c: c for c in COUNTRIES}, "number", 1,
                markers=markers(("1931", "Sweden leaves gold"), ("1936", "France leaves gold")))),
            tab("Sweden, 1925 to 2025", line("Consumer prices in Sweden", swedish, {"Sweden": "Sweden"}, "number", 1, log=True,
                markers=markers(("1931", "Price target"), ("1993", "Inflation target")))),
        ],
    }

    # 3. Output: real GDP 1929 = 100, Sweden, Britain and France
    gdp = years(economics.get_gross_domestic_product(countries=COUNTRIES, inflation_adjusted=True))[COUNTRIES].loc["1925":"1939"]
    output = gdp / gdp.loc["1929"] * 100
    print("real GDP 1929 = 100:\n", output.round(1).to_string())
    for country in COUNTRIES:
        low = output[country].loc["1930":"1939"].idxmin()
        back = output[country].loc[low:]
        back = back[back >= 100]
        print(country, "low", low, round(output[country].loc[low], 1), "back above 1929 in", back.index[0] if len(back) else None)
    out["swk-output"] = line(
        "Real GDP of Sweden, the United Kingdom and France",
        output,
        {c: c for c in COUNTRIES},
        "number",
        1,
        subtitle="Gross domestic product after inflation, 1929 = 100, 1925 to 1939",
        source=GMD,
        note=[
            "1929 is the last year before the depression in all three countries. Sweden and Britain left gold in September 1931, France in the autumn of 1936.",
        ],
        markers=markers(("1931", "Sweden leaves gold"), ("1936", "France leaves gold")),
    )

    # 4. The cost of money: short-term interest rate minus inflation, Sweden and France
    pair = ["Sweden", "France"]
    rate = years(economics.get_short_term_interest_rate(countries=pair, period="yearly", gmdb_source=True))[pair]
    inflation = years(economics.get_inflation_rate(countries=pair, period="yearly"))[pair]
    real_rate = (rate - inflation).loc["1929":"1939"]
    print("short rate:\n", rate.loc["1929":"1939"].round(4).to_string())
    print("real rate:\n", real_rate.round(4).to_string())
    print("average real rate 1932-1935:", real_rate.loc["1932":"1935"].mean().round(4).to_dict())
    out["swk-rates"] = line(
        "Short-term interest rate minus inflation in Sweden and France",
        real_rate,
        {"Sweden": "Sweden", "France": "France"},
        "percent",
        4,
        subtitle="Yearly short-term interest rate minus the change in consumer prices, 1929 to 1939",
        source=GMD,
        note=[
            "The real rate here is the yearly short-term interest rate minus the change in consumer prices in the same year: what a borrower paid after the change in what money could buy.",
            "The Riksbank raised its discount rate to 8% when Sweden left gold, lowered it step by step and kept it at 2.5% from 1934 to the Second World War.",
        ],
        markers=markers(("1931", "Sweden leaves gold"), ("1933", "Tied to the pound"), ("1936", "France leaves gold")),
    )

    # 5. Then and now: Swedish inflation after the float of 1992 and the target of 1993
    later = Economics(start_date="1985-01-01", end_date="2025-12-31")
    yearly = years(later.get_inflation_rate(countries="Sweden", period="yearly"))[["Sweden"]].loc["1985":"2025"]
    print("Swedish inflation yearly:\n", yearly.round(4).T.to_string())
    print("average 1985-1992:", round(yearly["Sweden"].loc["1985":"1992"].mean(), 4),
          "average 1995-2025:", round(yearly["Sweden"].loc["1995":"2025"].mean(), 4))
    target_markers = markers(("1992", "Krona floats"), ("1995", "Target applies"))
    tabs = []
    for label, frame in [("1985 to 2000", yearly.loc["1985":"2000"]), ("1985 to 2025", yearly)]:
        spec = line("Inflation in Sweden", frame, {"Sweden": "Sweden"}, "percent", 4, markers=target_markers)
        spec["series"].append({"name": "Target", "data": [0.02] * len(spec["x"]), "reference": True})
        tabs.append(tab(label, spec))
    out["swk-then-now"] = {
        "type": "tabs",
        "title": "Inflation in Sweden",
        "subtitle": "Yearly change in consumer prices, 1985 to 2000 and 1985 to 2025, with the 2% target",
        "note": [
            "The Riksbank announced its target of 2% in January 1993, with a margin of one percentage point either way, to apply from 1995. The dashed line marks it.",
            "The series is the yearly change in the consumer price index of the Global Macro Database. The Riksbank's target has referred to more than one Swedish index over the years, which differ mainly in how they treat mortgage rates.",
        ],
        "source": GMD,
        "tabs": tabs,
    }
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
