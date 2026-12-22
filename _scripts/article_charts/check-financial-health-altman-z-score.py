"""The charts of /articles/check-financial-health-altman-z-score.

Writes assets/data/article-charts/check-financial-health-altman-z-score.json and nothing else.
Each chart is the output of the distress model calls shown in the article, fetched through the
Finance Toolkit MCP server in-process (the same Toolkit methods the Python code in the article
calls). Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/check-financial-health-altman-z-score.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "check-financial-health-altman-z-score"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FILINGS = "Company filings and share prices via FinancialModelingPrep, retrieved 20 December 2026"
YEARS = [str(year) for year in range(2015, 2026)]
AIRLINE_YEARS = [str(year) for year in range(2014, 2025)]
NAMES = {"KO": "Coca-Cola", "INTC": "Intel", "BA": "Boeing", "AAPL": "Apple",
         "SAVE": "Spirit Airlines", "DAL": "Delta", "UAL": "United"}

# The zones of each version of the score (Altman 1968, 1983 and 1995), as the Toolkit uses them.
ZONES = {
    "original": (1.81, 2.99),
    "private": (1.23, 2.90),
    "non-manufacturing": (1.10, 2.60),
}
# The weights of the original score, for the five parts of Intel's score.
WEIGHTS = [
    ("Working Capital to Total Assets", 1.2, "Working capital"),
    ("Retained Earnings to Total Assets", 1.4, "Retained earnings"),
    ("EBIT to Total Assets", 3.3, "Operating profit"),
    ("Market Value to Total Liabilities", 0.6, "Market value of shares"),
    ("Sales to Total Assets", 1.0, "Sales"),
]


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def rows(table: dict, years: list) -> dict:
    """{(ticker, metric): values} for the given year columns."""
    position = [table["columns"].index(year) for year in years]
    return {(row[0], row[1]): [row[i] if isinstance(row[i], str) or row[i] is None else round(row[i], 4) for i in position]
            for row in table["rows"]}


def zones(method: str) -> list:
    low, high = ZONES[method]
    return [
        {"to": low, "tone": "bad", "label": "Distress"},
        {"from": low, "to": high, "tone": "mid", "label": "Grey"},
        {"from": high, "tone": "good", "label": "Safe"},
    ]


async def three_companies() -> tuple[dict, dict]:
    """The original score and zone of Coca-Cola, Intel and Boeing."""
    answer = await ask("distress_models", indicator="get_altman_z_score", tickers="KO,INTC,BA",
                       start_date="2015-01-01", end_date="2025-12-31", zone=True)
    values = rows(answer, YEARS)
    chart = {
        "type": "line",
        "title": "Altman Z-Score of Coca-Cola, Intel and Boeing",
        "subtitle": "Original Z-Score at each fiscal year end, 2015 to 2025",
        "source": FILINGS,
        "x": YEARS,
        "format": "ratio",
        "series": [{"name": NAMES[t], "data": values[(t, "Altman Z-Score")]} for t in ("KO", "INTC", "BA")],
        "zones": zones("original"),
        "markers": [{"x": "2019", "label": "737 MAX grounded"}],
        "note": [
            "The original score of Altman (1968): below 1.81 is the distress zone, from 2.99 the safe zone, the grey "
            "zone lies in between. The market value of the shares is taken at the fiscal year end.",
        ],
    }
    return chart, {t: values[(t, "Zone")] for t in ("KO", "INTC", "BA")}


async def intel_parts() -> tuple[dict, dict]:
    """Intel's score split into its five weighted parts."""
    answer = await ask("distress_models", indicator="get_altman_z_score", tickers="INTC",
                       start_date="2015-01-01", end_date="2025-12-31")
    values = rows(answer, YEARS)
    series = [{"name": label, "data": [None if v is None else round(weight * v, 4) for v in values[("INTC", metric)]]}
              for metric, weight, label in WEIGHTS]
    chart = {
        "type": "bar",
        "stack": True,
        "title": "Intel's Altman Z-Score in five parts",
        "subtitle": "Each ratio times its weight in the original Z-Score, fiscal years 2015 to 2025; the parts add up to the score",
        "source": FILINGS,
        "x": YEARS,
        "format": "ratio",
        "series": series,
        "note": [
            "The weights are those of Altman (1968): 1.2 times working capital, 1.4 times retained earnings and 3.3 times "
            "operating profit (EBIT), each over total assets, 0.6 times the market value of the shares over total "
            "liabilities and 1.0 times sales over total assets.",
        ],
    }
    return chart, {"score": values[("INTC", "Altman Z-Score")], **{s["name"]: s["data"] for s in series}}


async def airlines() -> tuple[dict, dict, dict]:
    """The non-manufacturing score with its rating equivalent, and the Ohlson and Zmijewski scores, of three airlines."""
    common = {"tickers": "SAVE,DAL,UAL", "start_date": "2014-01-01", "end_date": "2024-12-31"}
    altman = await ask("distress_models", indicator="get_altman_z_score", method="non-manufacturing", rating=True,
                       zone=True, **common)
    others = await ask("distress_models", indicator=["get_ohlson_o_score", "get_zmijewski_score"], **common)
    z = rows(altman, AIRLINE_YEARS)
    ohlson = rows(others["get_ohlson_o_score"], AIRLINE_YEARS)
    zmijewski = rows(others["get_zmijewski_score"], AIRLINE_YEARS)
    tickers = ("SAVE", "DAL", "UAL")
    z_chart = {
        "type": "line",
        "title": "Altman Z''-Score of Spirit Airlines, Delta and United",
        "subtitle": "Non-manufacturing Z''-Score at each fiscal year end, 2014 to 2024",
        "source": FILINGS,
        "x": AIRLINE_YEARS,
        "format": "ratio",
        "series": [{"name": NAMES[t], "data": z[(t, "Altman Z-Score")]} for t in tickers],
        "zones": zones("non-manufacturing"),
        "markers": [{"x": "2024", "label": "Spirit files"}],
        "note": [
            "The Z''-Score of Altman, Hartzell and Peck (1995) for companies that are not manufacturers: four ratios, "
            "the equity at book value and no sales term. Below 1.1 is the distress zone, from 2.6 the safe zone.",
            "Spirit Airlines filed for Chapter 11 in November 2024; its 2024 figures are from the annual report for "
            "that year, published after the filing.",
        ],
    }
    others_chart = {
        "type": "tabs",
        "title": "Two other distress scores for Spirit Airlines, Delta and United",
        "subtitle": "Probability of bankruptcy in the models of Ohlson (1980) and Zmijewski (1984), fiscal years 2014 to 2024",
        "source": FILINGS,
        "tabs": [
            {"label": "Ohlson O-Score", "type": "line", "title": "", "x": AIRLINE_YEARS, "format": "percent",
             "series": [{"name": NAMES[t], "data": ohlson[(t, "Ohlson Bankruptcy Probability")]} for t in tickers]},
            {"label": "Zmijewski score", "type": "line", "title": "", "x": AIRLINE_YEARS, "format": "percent",
             "series": [{"name": NAMES[t], "data": zmijewski[(t, "Zmijewski Bankruptcy Probability")]} for t in tickers]},
        ],
        "note": [
            "Ohlson's O-Score combines nine measures of size, leverage, liquidity and profit; Zmijewski's score three: "
            "net income over assets, liabilities over assets and current assets over current liabilities. Both turn "
            "the score into a probability, which is the model's estimate and not a market-implied default rate.",
        ],
    }
    check = {
        "z": {t: z[(t, "Altman Z-Score")] for t in tickers},
        "zone": {t: z[(t, "Zone")] for t in tickers},
        "rating": {t: z[(t, "Rating Equivalent")] for t in tickers},
        "ohlson": {t: ohlson[(t, "Ohlson Bankruptcy Probability")] for t in tickers},
        "zmijewski": {t: zmijewski[(t, "Zmijewski Bankruptcy Probability")] for t in tickers},
    }
    return z_chart, others_chart, check


async def apple() -> tuple[dict, dict]:
    """Apple's score with the market value of its shares and with the book value of its equity."""
    common = {"tickers": "AAPL", "start_date": "2015-01-01", "end_date": "2025-12-31", "zone": True}
    market = rows(await ask("distress_models", indicator="get_altman_z_score", **common), YEARS)
    book = rows(await ask("distress_models", indicator="get_altman_z_score", method="private", **common), YEARS)
    chart = {
        "type": "tabs",
        "title": "Apple's Altman Z-Score with market and book value",
        "subtitle": "Original Z-Score and the Z'-Score with the book value of equity, fiscal years 2015 to 2025",
        "source": FILINGS,
        "tabs": [
            {"label": "Market value of shares (Z)", "type": "line", "title": "", "x": YEARS, "format": "ratio",
             "series": [{"name": "Apple", "data": market[("AAPL", "Altman Z-Score")]}], "zones": zones("original")},
            {"label": "Book value of equity (Z')", "type": "line", "title": "", "x": YEARS, "format": "ratio",
             "series": [{"name": "Apple", "data": book[("AAPL", "Altman Z-Score")]}], "zones": zones("private")},
        ],
        "note": [
            "The Z'-Score of Altman (1983) swaps the market value of the shares for the book value of equity and "
            "re-estimates the weights, with its own zones: distress below 1.23, safe from 2.90.",
        ],
    }
    check = {
        "market": market[("AAPL", "Altman Z-Score")],
        "book": book[("AAPL", "Altman Z-Score")],
        "market_part": [round(0.6 * v, 4) for v in market[("AAPL", "Market Value to Total Liabilities")]],
        "retained": market[("AAPL", "Retained Earnings to Total Assets")],
    }
    return chart, check


async def main() -> None:
    zones_chart, zone_rows = await three_companies()
    parts_chart, parts = await intel_parts()
    z_chart, others_chart, airline_check = await airlines()
    apple_chart, apple_check = await apple()
    charts = {
        "azhow-zones": zones_chart,
        "azhow-intel-parts": parts_chart,
        "azhow-airlines": z_chart,
        "azhow-other-scores": others_chart,
        "azhow-apple": apple_chart,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(f"Wrote {len(charts)} charts to {OUTPUT}")
    print("Zones:", json.dumps(zone_rows))
    print("Intel parts:", json.dumps(parts))
    print("Airlines:", json.dumps(airline_check))
    print("Apple:", json.dumps(apple_check))


if __name__ == "__main__":
    asyncio.run(main())
