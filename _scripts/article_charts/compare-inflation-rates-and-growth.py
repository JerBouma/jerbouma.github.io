"""The charts of /articles/compare-inflation-rates-and-growth.

Writes assets/data/article-charts/compare-inflation-rates-and-growth.json and nothing else.
Each chart is the output of the macroeconomics and rates calls shown in the article, fetched
through the Finance Toolkit MCP server in-process (the same Economics methods the Python code
in the article calls). The macro data needs no API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/compare-inflation-rates-and-growth.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "compare-inflation-rates-and-growth"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

COUNTRIES = ["United States", "Euro Area", "United Kingdom", "Japan"]
COMMON = {"countries": ",".join(COUNTRIES), "start_date": "2019-01-01", "end_date": "2025-12-31", "limit": 0}

INFLATION_SOURCE = ("Consumer prices from the Bureau of Labor Statistics via the BIS, Eurostat, the Office for "
                    "National Statistics and the Statistics Bureau of Japan, data to December 2025")
RATES_SOURCE = "Central bank policy rates, Bank for International Settlements, data to December 2025"
REAL_SOURCE = ("Policy rates from the Bank for International Settlements, consumer prices from the national "
               "statistics offices and Eurostat, data to December 2025")
GDP_SOURCE = "Real GDP, OECD Quarterly National Accounts, Eurostat and the Office for National Statistics, data to Q4 2025"


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def r4(value):
    return None if value is None else round(value, 4)


def columns(answer: dict) -> tuple[list, dict]:
    """The dates and {country: values} of a table with a column per country."""
    dates = [str(row[0]) for row in answer["rows"]]
    series = {name: [r4(row[i]) for row in answer["rows"]] for i, name in enumerate(answer["columns"]) if i}
    return dates, series


def lines(series: dict, names=COUNTRIES) -> list:
    return [{"name": name, "data": series[name]} for name in names]


async def inflation() -> tuple[dict, dict]:
    dates, series = columns(await ask("macroeconomics", indicator="get_inflation_rate", **COMMON))
    chart = {
        "type": "line",
        "title": "Consumer price inflation",
        "subtitle": "Change in consumer prices over twelve months, monthly, January 2019 to December 2025",
        "source": INFLATION_SOURCE,
        "x": dates,
        "format": "percent",
        "series": lines(series),
        "markers": [{"x": "2022-02", "label": "Invasion of Ukraine"}],
        "note": [
            "The euro area is Eurostat's harmonised index (HICP), the United Kingdom the ONS consumer price "
            "index (CPI), Japan the national CPI and the United States the CPI for all urban consumers (CPI-U). "
            "The US and UK figures leave out the costs of owner-occupied housing in different ways, so the "
            "levels are close but not built the same.",
            "The United States has no figure for October 2025: the Bureau of Labor Statistics could not collect "
            "prices that month because of the federal government shutdown.",
        ],
    }
    check = {c: {"peak": max(v for v in series[c] if v is not None),
                 "peak month": dates[series[c].index(max(v for v in series[c] if v is not None))],
                 "Dec 2025": series[c][-1]} for c in COUNTRIES}
    return chart, check


async def policy_rates() -> tuple[dict, dict]:
    dates, series = columns(await ask("rates", indicator="get_central_bank_policy_rate", period="monthly", **COMMON))
    chart = {
        "type": "line",
        "title": "Central bank policy rates",
        "subtitle": "Policy rate at the end of each month, January 2019 to December 2025",
        "source": RATES_SOURCE,
        "x": dates,
        "format": "percent",
        "series": lines(series),
        "markers": [{"x": "2021-12", "label": "BoE"}, {"x": "2022-03", "label": "Fed"},
                    {"x": "2022-07", "label": "ECB"}, {"x": "2024-03", "label": "BoJ"}],
        "note": [
            "The Federal Reserve sets a target range for the federal funds rate; the BIS reports its midpoint. "
            "The euro area is the ECB's main refinancing rate up to 17 September 2024 and its deposit facility "
            "rate from 18 September 2024. The United Kingdom is Bank Rate, Japan the Bank of Japan's "
            "short-term policy rate.",
            "The markers are the first rate rise of each central bank after the pandemic.",
        ],
    }
    first_rise = {}
    for c in COUNTRIES:
        values = series[c]
        start = dates.index("2021-01")
        for i in range(start + 1, len(values)):
            if values[i] > values[i - 1]:
                first_rise[c] = dates[i]
                break
    check = {c: {"peak": max(series[c]), "Dec 2025": series[c][-1], "first rise": first_rise.get(c)} for c in COUNTRIES}
    return chart, check


async def real_rates() -> tuple[dict, dict]:
    dates, series = columns(await ask("macroeconomics", indicator="get_real_interest_rate", rate_type="policy",
                                      period="monthly", **COMMON))
    chart = {
        "type": "line",
        "title": "Real policy rates",
        "subtitle": "Policy rate minus inflation over the past twelve months, monthly, January 2019 to December 2025",
        "source": REAL_SOURCE,
        "x": dates,
        "format": "percent",
        "series": lines(series),
        "markers": [{"x": "2022-02", "label": "Invasion of Ukraine"}],
        "note": [
            "The policy rate at the end of the month minus the change in consumer prices over the twelve months "
            "to that month: an ex post real rate, measured against the inflation that has already happened.",
            "The United States has no value for October 2025, the month without a consumer price figure.",
        ],
    }
    check = {}
    for c in COUNTRIES:
        start = dates.index("2022-01")
        positive = [dates[i] for i in range(start, len(dates)) if series[c][i] is not None and series[c][i] > 0]
        low = min(v for v in series[c] if v is not None)
        check[c] = {"first positive since 2022": positive[0] if positive else None, "low": low,
                    "low month": dates[series[c].index(low)], "Dec 2025": series[c][-1]}
    return chart, check


async def growth() -> tuple[dict, dict]:
    dates, quarterly = columns(await ask("macroeconomics", indicator="get_gross_domestic_product_growth", **COMMON))
    _, yearly = columns(await ask("macroeconomics", indicator="get_gross_domestic_product_growth",
                                  year_over_year=True, **COMMON))
    # Real GDP as an index, the fourth quarter of 2019 = 100, chained from the growth of each quarter since
    start = dates.index("2020Q1")
    index_dates = ["2019Q4"] + dates[start:]
    level = {}
    for c in COUNTRIES:
        values, current = [100.0], 100.0
        for g in quarterly[c][start:]:
            current *= 1 + g
            values.append(round(current, 2))
        level[c] = values
    chart = {
        "type": "tabs",
        "title": "Real GDP",
        "subtitle": "Real GDP, adjusted for inflation and the season, Q4 2019 to Q4 2025",
        "source": GDP_SOURCE,
        "tabs": [
            {"label": "Since the end of 2019", "type": "line", "title": "", "x": index_dates, "format": "number",
             "xname": "", "series": lines(level), "markers": [{"x": "2020Q2", "label": "Lockdowns"}]},
            {"label": "Growth on a year earlier", "type": "line", "title": "", "x": dates[start:],
             "format": "percent", "series": [{"name": c, "data": yearly[c][start:]} for c in COUNTRIES],
             "markers": [{"x": "2020Q2", "label": "Lockdowns"}]},
        ],
        "note": [
            "Since the end of 2019: real GDP as an index with the fourth quarter of 2019 = 100, chained from "
            "the growth of each quarter on the quarter before. Growth on a year earlier: real GDP against the "
            "same quarter a year earlier.",
            "The growth of a quarter on the quarter before is not annualized here, unlike the headline US "
            "figure of the Bureau of Economic Analysis, which is about four times as large.",
        ],
    }
    check = {c: {"index Q4 2025": level[c][-1], "low": min(level[c]),
                 "low quarter": index_dates[level[c].index(min(level[c]))],
                 "yoy Q4 2025": yearly[c][-1]} for c in COUNTRIES}
    check["US Q3 2025 quarter"] = quarterly["United States"][dates.index("2025Q3")]
    check["US Q3 2025 annualized"] = round((1 + quarterly["United States"][dates.index("2025Q3")]) ** 4 - 1, 4)
    return chart, check


async def euro_area_deposit() -> dict:
    """The euro area's real rate with the ECB deposit rate throughout, the sensitivity check."""
    ecb = await ask("rates", indicator="get_european_central_bank_rates", period="monthly",
                    start_date="2019-01-01", end_date="2025-12-31", limit=0)
    deposit = {str(row[0]): row[ecb["columns"].index("Deposit")] for row in ecb["rows"]}
    dates, prices = columns(await ask("macroeconomics", indicator="get_inflation_rate",
                                      **{**COMMON, "countries": "Euro Area"}))
    _, real = columns(await ask("macroeconomics", indicator="get_real_interest_rate", rate_type="policy",
                                period="monthly", **{**COMMON, "countries": "Euro Area"}))
    with_deposit = {d: round(deposit[d] - p, 4) for d, p in zip(dates, prices["Euro Area"]) if d in deposit}
    first = next(d for d in dates if d >= "2022-01" and with_deposit[d] > 0)
    as_published = dict(zip(dates, real["Euro Area"]))
    first_published = next(d for d in dates if d >= "2022-01" and as_published[d] > 0)
    year = [d for d in dates if d.startswith("2024")]
    return {"first positive, deposit rate": first, "first positive, as published": first_published,
            "2024 average, deposit rate": round(sum(with_deposit[d] for d in year) / 12, 4),
            "2024 average, as published": round(sum(as_published[d] for d in year) / 12, 4)}


async def main() -> None:
    charts, checks = {}, {}
    charts["macrohow-inflation"], checks["inflation"] = await inflation()
    charts["macrohow-rates"], checks["rates"] = await policy_rates()
    charts["macrohow-real"], checks["real"] = await real_rates()
    charts["macrohow-growth"], checks["growth"] = await growth()
    checks["euro area deposit rate"] = await euro_area_deposit()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print(json.dumps(checks, indent=1))


if __name__ == "__main__":
    asyncio.run(main())
