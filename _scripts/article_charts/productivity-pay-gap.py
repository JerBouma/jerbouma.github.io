"""The charts of /articles/productivity-pay-gap.

Writes assets/data/article-charts/productivity-pay-gap.json and nothing else.

US productivity and pay come from the Bureau of Labor Statistics' Productivity and Costs release for the
nonfarm business sector (quarterly from 1947, via FRED): output per hour (OPHNFB), hourly compensation
(COMPNFB), real hourly compensation (COMPRNFB, deflated by the BLS with consumer prices), the implicit price
deflator of nonfarm business output (IPDNBS) and the labour share (PRS85006173). The pay of production and
nonsupervisory employees is the BLS's average hourly earnings (AHETPI, monthly from 1964). The Finance Toolkit
has OECD productivity and ILO labour shares; the BLS nonfarm business series are asked for in toolkit-gaps.md
(measure="nonfarm_business", get_hourly_compensation, get_average_hourly_earnings), so until then this script
reads them from FRED itself (free key in FRED_API_KEY). The UK series come from the Toolkit's Bank of England
millennium dataset.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/productivity-pay-gap.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "productivity-pay-gap"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US_SOURCE = "Bureau of Labor Statistics, Productivity and Costs (nonfarm business sector) and Current Employment Statistics, via FRED; data to 31 December 2025"
UK_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1); data to 2016"


def fred(series: str) -> pd.Series:
    response = requests.get(
        "https://api.stlouisfed.org/fred/series/observations",
        params={"series_id": series, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1947-01-01", "observation_end": "2025-12-31"},
        timeout=60,
    )
    rows = response.json()["observations"]
    values = pd.Series({row["date"]: (float(row["value"]) if row["value"] != "." else np.nan) for row in rows})
    values.index = pd.to_datetime(values.index)
    return values.groupby(values.index.year).mean()


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def index_to(series: pd.Series, year: int) -> pd.Series:
    return series / series.loc[year] * 100


def yearly_log_growth(series: pd.Series, first: int, last: int) -> float:
    return np.log(series.loc[last] / series.loc[first]) / (last - first)


def load() -> pd.DataFrame:
    data = pd.DataFrame({
        "productivity": fred("OPHNFB"),
        "compensation": fred("COMPNFB"),
        "real_compensation": fred("COMPRNFB"),
        "output_prices": fred("IPDNBS"),
        "labour_share": fred("PRS85006173"),
        "production_pay": fred("AHETPI"),
    }).loc[1948:2025]
    # the consumer price index the BLS uses for real hourly compensation, implied by nominal over real
    data["consumer_prices"] = data["compensation"] / data["real_compensation"]
    data["compensation_output"] = data["compensation"] / data["output_prices"]
    data["production_real"] = data["production_pay"] / data["consumer_prices"]
    # checks: compensation over output per hour times output prices moves with the published labour share
    implied_share = data["compensation"] / (data["productivity"] * data["output_prices"]) * 100 * 100
    assert (implied_share / data["labour_share"]).sub(1).abs().max() < 0.01, "labour share does not match"
    return data


def decompose(data: pd.DataFrame, first: int, last: int) -> dict:
    p = yearly_log_growth(data["productivity"], first, last)
    co = yearly_log_growth(data["compensation_output"], first, last)
    cc = yearly_log_growth(data["real_compensation"], first, last)
    pw = yearly_log_growth(data["production_real"], first, last)
    return {"total": p - pw, "labour share": p - co, "prices": co - cc, "spread": cc - pw, "productivity": p, "production": pw}


def main():
    data = load()
    years = [str(y) for y in data.index]
    charts = {}

    # 1. productivity and real hourly compensation, 1948 to 2025
    one = data[["productivity", "real_compensation"]].apply(index_to, year=1948)
    charts["ppg-together"] = {
        "type": "line", "title": "US productivity and real hourly compensation",
        "subtitle": "Nonfarm business sector, output per hour and hourly compensation after consumer prices, yearly averages, 1948 = 100, 1948 to 2025",
        "x": years, "format": "number",
        "series": [
            {"name": "Output per hour", "data": [r(v, 1) for v in one["productivity"]]},
            {"name": "Real hourly compensation", "data": [r(v, 1) for v in one["real_compensation"]]},
        ],
        "markers": [{"x": "1973", "label": "1973"}], "source": US_SOURCE,
        "note": [
            "Output per hour is the real output of the nonfarm business sector per hour worked by everyone in it, employees and the self-employed. Hourly compensation is wages, salaries and the employers' contributions to health insurance, pensions and social security, per hour. The BLS turns it into real compensation with a consumer price index.",
            f"From 1948 to 1973 output per hour rose by {one.loc[1973, 'productivity'] - 100:.0f}% and real hourly compensation by {one.loc[1973, 'real_compensation'] - 100:.0f}%. From 1948 to 2025 the two rose by {one.loc[2025, 'productivity'] - 100:.0f}% and {one.loc[2025, 'real_compensation'] - 100:.0f}%.",
        ],
    }

    # 2. after 1973: productivity, average compensation and production workers' pay
    two = data.loc[1973:, ["productivity", "real_compensation", "production_real", "compensation_output"]].apply(index_to, year=1973)
    x2 = [str(y) for y in two.index]
    below = two["production_real"] < 100
    last_below = int(two.index[below].max())
    below_text = f"Production workers' real pay was below its 1973 level in every year from 1974 to {last_below}." if below.loc[1974:last_below].all() else f"Production workers' real pay was below its 1973 level in {int(below.sum())} of the years to {last_below}."
    charts["ppg-after"] = {
        "type": "line", "title": "US productivity, average compensation and production workers' pay",
        "subtitle": "Output per hour, real hourly compensation and real hourly earnings of production and nonsupervisory workers, yearly averages, 1973 = 100, 1973 to 2025",
        "x": x2, "format": "number",
        "series": [
            {"name": "Output per hour", "data": [r(v, 1) for v in two["productivity"]]},
            {"name": "Average compensation", "data": [r(v, 1) for v in two["real_compensation"]]},
            {"name": "Production workers' pay", "data": [r(v, 1) for v in two["production_real"]]},
        ],
        "source": US_SOURCE,
        "note": [
            "Production and nonsupervisory workers are about four in five private-sector employees: the people who make goods and serve customers, not their managers. Their pay is average hourly earnings, wages only, without benefits. Both pay series are deflated with the same consumer price index the BLS uses for real hourly compensation.",
            f"From 1973 to 2025 output per hour rose by {two.loc[2025, 'productivity'] - 100:.0f}%, average real hourly compensation by {two.loc[2025, 'real_compensation'] - 100:.0f}% and production workers' real hourly pay by {two.loc[2025, 'production_real'] - 100:.0f}%. {below_text}",
        ],
    }

    # 3. where the gap went: labour share, prices, the spread of pay
    periods = [(1973, 2000), (2000, 2025), (1973, 2025)]
    parts = {f"{a} to {b}": decompose(data, a, b) for a, b in periods}
    charts["ppg-split"] = {
        "type": "bar", "stack": True, "title": "Where the gap between US productivity and production workers' pay went",
        "subtitle": "Output per hour minus production workers' real hourly pay, split in three parts, percentage points a year (log growth)",
        "x": list(parts), "format": "percent",
        "series": [
            {"name": "Labour share fell", "data": [r(p["labour share"]) for p in parts.values()]},
            {"name": "Consumer prices rose faster than output prices", "data": [r(p["prices"]) for p in parts.values()]},
            {"name": "Benefits and the spread of pay", "data": [r(p["spread"]) for p in parts.values()]},
        ],
        "source": US_SOURCE,
        "note": [
            "The three parts add up to the gap. The labour share is the gap between output per hour and compensation measured in the prices of what the sector sells. The price part is the gap between compensation in output prices and in consumer prices. The last part is the gap between average compensation and the wages of production and nonsupervisory workers: benefits that aren't wages, and pay that rose faster at the top.",
            "; ".join(f"{k}: gap {v['total'] * 100:.2f} points a year, of which labour share {v['labour share'] * 100:.2f}, prices {v['prices'] * 100:.2f}, benefits and spread {v['spread'] * 100:.2f}" for k, v in parts.items()) + ".",
            "Sensitivity: " + "; ".join(f"{a} to {b}: labour share {d['labour share'] / d['total'] * 100:.0f}%, prices {d['prices'] / d['total'] * 100:.0f}%, benefits and spread {d['spread'] / d['total'] * 100:.0f}% of the gap" for a, b in [(1979, 2019), (1979, 2025), (1973, 2019)] for d in [decompose(data, a, b)]) + ".",
        ],
    }

    # 4. does faster productivity still go with faster pay? ten-year growth
    logs = np.log(data[["productivity", "compensation_output", "real_compensation", "production_real"]])
    ten = (logs.diff(10) / 10).loc[1958:]
    slopes = {c: np.polyfit(*ten[["productivity", c]].dropna().T.values, 1)[0] for c in ["compensation_output", "real_compensation", "production_real"]}
    corrs = {c: ten["productivity"].corr(ten[c]) for c in ["compensation_output", "real_compensation", "production_real"]}
    charts["ppg-link"] = {
        "type": "line", "title": "Ten-year growth of US productivity and real pay",
        "subtitle": "Output per hour, real hourly compensation and production workers' real hourly pay, growth a year over the 10 years to each year (log), 1958 to 2025",
        "x": [str(y) for y in ten.index], "format": "percent",
        "series": [
            {"name": "Output per hour", "data": [r(v) for v in ten["productivity"]]},
            {"name": "Average compensation", "data": [r(v) for v in ten["real_compensation"]]},
            {"name": "Production workers' pay", "data": [r(v) for v in ten["production_real"]]},
        ],
        "source": US_SOURCE,
        "note": [
            "Both pay series are after consumer prices. Each point is the growth a year over the ten years to that year; production workers' pay starts in 1974, ten years after its series begins.",
            f"Over these overlapping ten-year windows, a point more productivity growth went with {slopes['real_compensation']:.1f} points more growth of average real compensation (correlation {corrs['real_compensation']:.2f}) and {slopes['production_real']:.1f} points more of production workers' real pay ({corrs['production_real']:.2f}); measured in output prices, compensation moved {slopes['compensation_output']:.1f} points with it ({corrs['compensation_output']:.2f}). Overlapping windows share most of their years, so these figures overstate how much independent evidence there is.",
        ],
    }

    # 5. another market: the United Kingdom since 1856
    economics = Economics(start_date="1850-01-01", end_date="2025-12-31")
    uk = economics.get_millennium_of_macroeconomic_data(series=["Real consumption wages", "Labour productivity"])
    uk.index = uk.index.year
    uk = uk.loc[1856:2016].apply(index_to, year=1856)
    ug = lambda c, a, b: yearly_log_growth(uk[c], a, b) * 100
    charts["ppg-uk"] = {
        "type": "line", "log": True, "title": "UK labour productivity and real wages",
        "subtitle": "Real GDP per worker and average weekly earnings after consumer prices, 1856 = 100, log scale, 1856 to 2016",
        "x": [str(y) for y in uk.index], "format": "number",
        "series": [
            {"name": "Output per worker", "data": [r(v, 1) for v in uk["Labour productivity"]]},
            {"name": "Real wages", "data": [r(v, 1) for v in uk["Real consumption wages"]]},
        ],
        "markers": [{"x": "1973", "label": "1973"}, {"x": "2008", "label": "2008"}], "source": UK_SOURCE,
        "note": [
            "Labour productivity is real GDP per person in work. Real wages are the Bank of England's real consumption wages: average weekly earnings divided by its preferred consumer price index. Both are per worker rather than per hour, so the fall in weekly hours over the period touches both in the same way. The dataset ends in 2016.",
            f"Growth a year (log): 1856 to 2016, productivity {ug('Labour productivity', 1856, 2016):.1f}% and real wages {ug('Real consumption wages', 1856, 2016):.1f}%; 1948 to 1973, {ug('Labour productivity', 1948, 1973):.1f}% and {ug('Real consumption wages', 1948, 1973):.1f}%; 1973 to 2016, {ug('Labour productivity', 1973, 2016):.1f}% and {ug('Real consumption wages', 1973, 2016):.1f}%; 2007 to 2016, {ug('Labour productivity', 2007, 2016):.1f}% and {ug('Real consumption wages', 2007, 2016):.1f}%.",
        ],
    }

    # 6. the price trap: consumer prices against the prices of what business sells
    cpi_u = fred("CPIAUCSL").loc[1948:2025]
    cpi_pay = data["production_pay"] / cpi_u
    first_above = int(next(y for y in cpi_pay.loc[1981:].index if cpi_pay.loc[y] >= cpi_pay.loc[1972]))
    first_above_bls = int(next(y for y in data.loc[1981:].index if data.loc[y, "production_real"] >= data.loc[1972, "production_real"]))
    six = data.loc[1973:, ["consumer_prices", "output_prices"]].apply(index_to, year=1973)
    charts["ppg-prices"] = {
        "type": "line", "title": "US consumer prices and nonfarm business output prices",
        "subtitle": "Consumer price index used for real hourly compensation and the implicit price deflator of nonfarm business output, yearly averages, 1973 = 100, 1973 to 2025",
        "x": [str(y) for y in six.index], "format": "number",
        "series": [
            {"name": "Consumer prices", "data": [r(v, 1) for v in six["consumer_prices"]]},
            {"name": "Output prices", "data": [r(v, 1) for v in six["output_prices"]]},
        ],
        "source": US_SOURCE,
        "note": [
            "The consumer price index covers what households buy, including imports and the rent of homes, owned or not. The output deflator covers what the nonfarm business sector produces, including machines, computers and software for investment and goods for export, and not imports.",
            f"The BLS deflates compensation with the consumer price index for all urban consumers before 1978 and with its research series from 1978, which applies later methods to the past and rose by {(yearly_log_growth(cpi_u, 1978, 2025) - yearly_log_growth(data['consumer_prices'], 1978, 2025)) * 100:.2f} points a year less from 1978 to 2025. With the official index throughout, production workers' real hourly pay rose by {(cpi_pay.loc[2025] / cpi_pay.loc[1973] - 1) * 100:.0f}% from 1973 to 2025 instead of {(data.loc[2025, 'production_real'] / data.loc[1973, 'production_real'] - 1) * 100:.0f}%, and first passed its 1972 level in {first_above} instead of {first_above_bls}.",
            f"From 1973 to 2025 consumer prices rose {six.loc[2025, 'consumer_prices'] / 100:.1f} times and output prices {six.loc[2025, 'output_prices'] / 100:.1f} times. The labour share index of the nonfarm business sector (2017 = 100) was {data.loc[1973, 'labour_share']:.1f} in 1973, {data.loc[2000, 'labour_share']:.1f} in 2000 and {data.loc[2025, 'labour_share']:.1f} in 2025.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":")) + "\n")
    for k, v in parts.items():
        print(k, {a: round(b * 100, 2) for a, b in v.items()})
    print("slopes", slopes, "corrs", corrs)
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
