"""The charts of /articles/read-the-yield-curve.

Writes assets/data/article-charts/read-the-yield-curve.json and nothing else.
Each chart is the output of the rates and macroeconomics calls shown in the article, fetched
through the Finance Toolkit MCP server in-process (the same FixedIncome and Economics methods
the Python code in the article calls). None of the data needs an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/read-the-yield-curve.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "read-the-yield-curve"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

COUNTRIES = ["United States", "Euro Area", "United Kingdom", "Japan"]
MATURITIES = ["1M", "2M", "3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y", "20Y", "30Y"]
CURVE_DATES = {"2021-12": "December 2021", "2023-06": "June 2023", "2025-12": "December 2025"}

TREASURY_SOURCE = "U.S. Department of the Treasury, daily par yield curve rates, data to 31 December 2025"
SLOPE_SOURCE = "OECD, Main Economic Indicators (long-term and short-term interest rates), data to December 2025"
PROBABILITY_SOURCE = ("Federal Reserve Bank of New York, The Yield Curve as a Leading Indicator (probit coefficients); "
                      "U.S. Department of the Treasury; NBER; data to December 2025")


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary. Stops on a cut answer."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    answer = json.loads("".join(getattr(block, "text", "") for block in blocks))
    for note in answer.get("_notes", []):
        if "was cut" in note:
            raise SystemExit(f"{tool} {arguments}: {note}")
    return answer


def r4(value):
    return None if value is None else round(value, 4)


def pp(value):
    """A decimal spread in percentage points, two decimals, for the checks."""
    return None if value is None else round(value * 100, 2)


async def treasury_curve(start: str, end: str, period: str = "monthly") -> dict:
    """{date: {maturity: yield}} of the US Treasury par curve."""
    answer = await ask("rates", indicator="get_government_bond_yield_curve", countries="United States",
                       period=period, start_date=start, end_date=end, limit=0)
    columns = answer["columns"]
    return {str(row[0]): dict(zip(columns[2:], row[2:])) for row in answer["rows"]}


async def shape() -> tuple[dict, dict]:
    curve = await treasury_curve("2021-12-01", "2025-12-31")
    chart = {
        "type": "line",
        "title": "US Treasury yield curve",
        "subtitle": "Yield by maturity on the last trading day of December 2021, June 2023 and December 2025",
        "source": TREASURY_SOURCE,
        "x": MATURITIES,
        "xname": "Maturity",
        "format": "percent",
        "series": [{"name": label, "data": [r4(curve[date][m]) for m in MATURITIES]}
                   for date, label in CURVE_DATES.items()],
        "note": [
            "Par yields: the coupon at which a Treasury of each maturity would trade at its face value. "
            "1M is one month, 1Y one year.",
            "With period set to monthly, the Toolkit keeps the last trading day of each month.",
        ],
    }
    # Is the monthly row the month-end? Compare with the daily curve of the last days of 2025.
    daily = await treasury_curve("2025-12-22", "2025-12-31", period="daily")
    last_day = max(daily)
    check = {label: {m: pp(curve[date][m]) for m in ("3M", "1Y", "2Y", "10Y", "30Y")}
             for date, label in CURVE_DATES.items()}
    check["month-end test"] = {"last daily row": last_day, "daily 10Y": pp(daily[last_day]["10Y"]),
                               "monthly 10Y": pp(curve["2025-12"]["10Y"])}
    return chart, check


async def spreads() -> tuple[dict, dict]:
    curve = await treasury_curve("2019-01-01", "2025-12-31")
    dates = sorted(curve)
    two = [r4(curve[d]["10Y"] - curve[d]["2Y"]) for d in dates]
    three = [r4(curve[d]["10Y"] - curve[d]["3M"]) for d in dates]
    chart = {
        "type": "line",
        "title": "Two measures of the US yield curve slope",
        "subtitle": "10-year Treasury yield minus the 2-year and minus the 3-month yield, last day of each month, "
                    "January 2019 to December 2025",
        "source": TREASURY_SOURCE,
        "x": dates,
        "format": "percent",
        "series": [{"name": "10-year minus 2-year", "data": two},
                   {"name": "10-year minus 3-month", "data": three}],
        "markers": [{"x": "2022-03", "label": "Fed starts raising"}, {"x": "2024-09", "label": "Fed starts cutting"}],
        "note": [
            "Both spreads come from the same Treasury par curve on the last trading day of each month. "
            "Below zero the curve is inverted: the longer bond yields less than the shorter one.",
        ],
    }
    neg2 = [d for d, v in zip(dates, two) if v < 0]
    neg3 = [d for d, v in zip(dates, three) if v < 0]
    check = {"10-2 inverted months": len(neg2), "10-2 first/last": (neg2[0], neg2[-1]),
             "10-2 low": (pp(min(two)), dates[two.index(min(two))]),
             "10-3m inverted months": len(neg3), "10-3m inverted since 2022": [d for d in neg3 if d >= "2022"][:1]
             + [d for d in neg3 if d >= "2022"][-1:],
             "10-3m inverted 2019-2020": [d for d in neg3 if d < "2021"],
             "10-3m low": (pp(min(three)), dates[three.index(min(three))]),
             "10-3m 2025": {d: pp(v) for d, v in zip(dates, three) if d >= "2025"},
             "10-2 2024-2025": {d: pp(v) for d, v in zip(dates, two) if d >= "2024-06"},
             "Dec 2025": (pp(two[-1]), pp(three[-1]))}
    return chart, check


async def countries() -> tuple[dict, dict]:
    answer = await ask("rates", indicator="get_yield_curve_slope", countries=",".join(COUNTRIES), period="monthly",
                       start_date="2019-01-01", end_date="2025-12-31", limit=0)
    dates = [str(row[0]) for row in answer["rows"]]
    series = {name: [r4(row[i]) for row in answer["rows"]] for i, name in enumerate(answer["columns"]) if i}
    chart = {
        "type": "line",
        "title": "Yield curve slope by country",
        "subtitle": "10-year government bond yield minus the 3-month interbank rate, monthly averages, "
                    "January 2019 to December 2025",
        "source": SLOPE_SOURCE,
        "x": dates,
        "format": "percent",
        "series": [{"name": c, "data": series[c]} for c in COUNTRIES],
        "markers": [{"x": "2024-03", "label": "BoJ ends negative rates"}],
        "note": [
            "The OECD's long-term rate is the 10-year government bond yield; for the euro area it is an "
            "average of member yields. The short-term rate is a 3-month interbank rate, which lies a little "
            "above Treasury bills and central bank rates because it carries the risk of lending to a bank.",
            "The United States has no value for April 2020, a month the OECD left empty.",
        ],
    }
    check = {}
    for c in COUNTRIES:
        vals = [(d, v) for d, v in zip(dates, series[c]) if v is not None]
        low = min(vals, key=lambda x: x[1])
        inverted = [d for d, v in vals if v < 0]
        check[c] = {"low": (pp(low[1]), low[0]), "Dec 2025": pp(series[c][-1]),
                    "inverted months": len(inverted),
                    "inverted since 2022": ([d for d in inverted if d >= "2022"][:1]
                                            + [d for d in inverted if d >= "2022"][-1:])}
    return chart, check


async def probability() -> tuple[dict, dict]:
    answer = await ask("rates", indicator="get_yield_curve_recession_probability",
                       start_date="2000-01-01", end_date="2025-12-31", limit=0)
    columns = answer["columns"]
    dates = [str(row[0]) for row in answer["rows"]]
    prob = [r4(row[columns.index("Recession Probability")]) for row in answer["rows"]]
    spread = [row[columns.index("Term Spread")] for row in answer["rows"]]
    recession = await ask("macroeconomics", indicator="get_recession_indicator", countries="United States",
                          start_date="2000-01-01", end_date="2025-12-31", limit=0)
    months = [(str(row[0])[:7], row[1]) for row in recession["rows"]]
    bands, start = [], None
    for i, (month, flag) in enumerate(months):
        if flag and start is None:
            start = month
        if start and (not flag or i == len(months) - 1):
            bands.append({"from": start, "to": months[i - 1][0] if not flag else month})
            start = None
    chart = {
        "type": "line",
        "title": "Probability of a US recession twelve months ahead",
        "subtitle": "Implied by the 10-year Treasury yield minus the 3-month bill yield, New York Fed model, "
                    "by the month it is calculated, January 2000 to December 2025; NBER recessions shaded",
        "source": PROBABILITY_SOURCE,
        "x": dates,
        "format": "percent",
        "area": True,
        "series": [{"name": "Recession probability", "data": prob}],
        "bands": bands,
        "note": [
            "Probability = N(-0.5333 - 0.6330 x spread in percentage points), with N the standard normal "
            "distribution, the model the New York Fed publishes every month. The spread uses monthly averages "
            "of the daily yields, with the bill yield converted to a bond-equivalent basis. An inverted curve "
            "gives a probability above 30%.",
            "Each month's value is the chance of a recession twelve months later, so the line runs a year ahead "
            "of the shaded recessions it is meant to warn of.",
        ],
    }
    peak = max(range(len(prob)), key=lambda i: prob[i])
    check = {"peak": (prob[peak], dates[peak], pp(spread[peak])), "Dec 2025": prob[-1],
             "bands": bands,
             "before recessions": {d: prob[dates.index(d)] for d in ("2000-08", "2001-03", "2006-12", "2007-12",
                                                                     "2019-08", "2020-02")},
             "above 30% since 2022": len([p for d, p in zip(dates, prob) if d >= "2022" and p > 0.3])}
    return chart, check


async def misleads() -> dict:
    """The checks behind the section on where the slope misleads."""
    checks = {}
    uk = await ask("rates", indicator="get_yield_curve_slope", countries="United Kingdom", period="monthly",
                   start_date="2007-01-01", end_date="2008-12-31", limit=0)
    uk_slope = {str(r[0]): r[1] for r in uk["rows"]}
    policy = await ask("rates", indicator="get_central_bank_policy_rate", countries="United Kingdom",
                       period="monthly", start_date="2007-01-01", end_date="2008-12-31", limit=0)
    bank_rate = {str(r[0]): r[1] for r in policy["rows"]}
    long = await ask("macroeconomics", indicator="get_long_term_interest_rate", countries="United Kingdom",
                     period="monthly", start_date="2007-01-01", end_date="2008-12-31", limit=0)
    gilt = {str(r[0]): r[1] for r in long["rows"]}
    short = await ask("macroeconomics", indicator="get_short_term_interest_rate", countries="United Kingdom",
                      period="monthly", start_date="2007-01-01", end_date="2008-12-31", limit=0)
    interbank = {str(r[0]): r[1] for r in short["rows"]}
    checks["UK 2007-2008"] = {d: {"slope": pp(uk_slope.get(d)), "10y": pp(gilt.get(d)), "3m interbank": pp(interbank.get(d)),
                                  "bank rate": pp(bank_rate.get(d)),
                                  "10y minus bank rate": pp(gilt[d] - bank_rate[d]) if d in gilt and d in bank_rate else None}
                              for d in sorted(uk_slope) if d in ("2007-06", "2007-09", "2007-12", "2008-03", "2008-09", "2008-10", "2008-11")}
    japan = await ask("rates", indicator="get_yield_curve_slope", countries="Japan", period="monthly",
                      start_date="1990-01-01", end_date="2025-12-31", limit=0)
    jp = [(str(r[0]), r[1]) for r in japan["rows"] if r[1] is not None]
    since = [x for x in jp if x[0] >= "2016-09"]
    ycc = [x for x in jp if "2016-09" <= x[0] <= "2024-03"]
    checks["Japan"] = {"first": jp[0][0], "max since 2000": max([x for x in jp if x[0] >= "2000"], key=lambda x: x[1]),
                       "Dec 2025": jp[-1], "YCC range": (min(ycc, key=lambda x: x[1]), max(ycc, key=lambda x: x[1])),
                       "since 2016 low": min(since, key=lambda x: x[1]),
                       "higher than Dec 2025 since 1990": [x for x in jp if x[1] >= jp[-1][1]][:5]}
    us = await ask("rates", indicator="get_yield_curve_slope", countries="United States", period="monthly",
                   start_date="2023-05-01", end_date="2023-05-31", limit=0)
    checks["US May 2023 interbank slope"] = pp(us["rows"][0][1])
    return checks


async def main() -> None:
    charts, checks = {}, {}
    charts["ychow-shape"], checks["shape"] = await shape()
    charts["ychow-spreads"], checks["spreads"] = await spreads()
    charts["ychow-countries"], checks["countries"] = await countries()
    charts["ychow-probability"], checks["probability"] = await probability()
    checks["misleads"] = await misleads()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())
