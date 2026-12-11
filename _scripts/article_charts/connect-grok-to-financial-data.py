"""The charts of /articles/connect-grok-to-financial-data.

Writes assets/data/article-charts/connect-grok-to-financial-data.json and nothing else. Each
chart is the answer of the Finance Toolkit MCP server to the question above it in the article:
the script calls the server's tools in-process, the way an assistant does, and plots what comes
back. The company questions need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/connect-grok-to-financial-data.py
"""

import asyncio
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "connect-grok-to-financial-data"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

DATA_TO = "data to 10 December 2026"
FILINGS = f"Company filings and daily prices via FinancialModelingPrep, {DATA_TO}"
PRICES = f"Daily prices via FinancialModelingPrep, {DATA_TO}"
YEARS = ["2020", "2021", "2022", "2023", "2024", "2025"]
FISCAL = "Fiscal years are shown as the calendar year they mostly fall in, so fiscal 2026 of a company that closes its books in January counts as 2025."
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def number(value, digits: int):
    return None if value is None else round(value, digits)


def by_ticker(table: dict, columns: list[str], digits: int = 4) -> dict:
    """A table with a row per ticker as {ticker: [values of the columns]}."""
    position = [table["columns"].index(column) for column in columns]
    return {row[0]: [number(row[i], digits) for i in position] for row in table["rows"]}


def by_date(table: dict, names: dict, digits: int = 4) -> list:
    """A table with a row per date and a column per name as chart series."""
    columns = table["columns"]
    return [{"name": name, "data": [number(row[columns.index(column)], digits) for row in table["rows"]]} for column, name in names.items()]


def month(date: str) -> str:
    return f"{MONTHS[int(date[5:7]) - 1]} {date[:4]}"


def lines(values: dict, names: dict) -> list:
    return [{"name": name, "data": values[ticker]} for ticker, name in names.items()]


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def telecoms() -> dict:
    years = [str(year) for year in range(2019, 2026)]
    answer = await ask("solvency", tickers="VZ,T,TMUS", indicator="get_net_debt_to_ebitda_ratio", start_date="2019-01-01", limit=-7)
    return {
        "type": "line",
        "title": "Net debt to EBITDA of Verizon, AT&T and T-Mobile",
        "subtitle": "Debt minus cash, divided by earnings before interest, taxes, depreciation and amortization, 2019 to 2025",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "x": years,
        "format": "multiple",
        "series": lines(by_ticker(answer, years, 2), {"VZ": "Verizon", "T": "AT&T", "TMUS": "T-Mobile"}),
    }


async def beneish() -> dict:
    answer = await ask(
        "quality_models",
        tickers="SMCI,BA,INTC,NKE",
        indicator="get_beneish_m_score",
        start_date="2019-01-01",
        show_columns="Beneish M-Score",
        limit=-6,
    )
    return {
        "type": "line",
        "title": "Beneish M-Score of Super Micro Computer, Boeing, Intel and Nike",
        "subtitle": "Eight-variable M-Score from the financial statements, fiscal years 2020 to 2025; above −1.78 counts as a warning sign",
        "source": f"Company filings via FinancialModelingPrep, {DATA_TO}",
        "note": [
            "The eight-variable model of Beneish (1999) combines the changes in receivables, gross margin, asset quality, sales, depreciation, overhead and leverage with the accruals into one score.",
            FISCAL,
        ],
        "x": YEARS,
        "format": "ratio",
        "series": lines(by_ticker(answer, YEARS, 2), {"SMCI": "Super Micro Computer", "BA": "Boeing", "INTC": "Intel", "NKE": "Nike"}),
    }


async def software() -> dict:
    names = {"PLTR": "Palantir", "NOW": "ServiceNow", "ADBE": "Adobe", "CRM": "Salesforce"}
    valuation = await ask("valuation", tickers="PLTR,CRM,ADBE,NOW", indicator="get_price_to_sales_ratio", start_date="2020-01-01", limit=-6)
    growth = await ask(
        "market_data",
        tickers="PLTR,CRM,ADBE,NOW",
        indicator="get_income_statement",
        growth=True,
        start_date="2020-01-01",
        show_columns="Revenue",
        limit=-6,
    )
    revenue = {row[0]: [number(value, 4) for value in row[-6:]] for row in growth["rows"]}
    assert growth["columns"][-6:] == YEARS, growth["columns"]
    return {
        "type": "tabs",
        "title": "Valuation and growth of four software companies",
        "subtitle": "Market value divided by revenue, and revenue growth on the year before, fiscal years 2020 to 2025",
        "source": FILINGS,
        "note": [FISCAL],
        "tabs": [
            tab("Price to sales", "line", YEARS, lines(by_ticker(valuation, YEARS, 2), names), "multiple"),
            tab("Revenue growth", "bar", YEARS, lines(revenue, names), "percent"),
        ],
    }


async def payouts() -> dict:
    answer = await ask(
        "valuation",
        tickers="AAPL,GOOGL,META,JPM",
        indicator=["get_buyback_yield", "get_dividend_yield"],
        start_date="2020-01-01",
        end_date="2025-12-31",
        limit=-6,
    )
    names = {"AAPL": "Apple", "GOOGL": "Alphabet", "META": "Meta", "JPM": "JPMorgan Chase"}
    return {
        "type": "tabs",
        "title": "Buybacks and dividends of Apple, Alphabet, Meta and JPMorgan Chase",
        "subtitle": "Net share repurchases and dividends as a share of market capitalization, 2020 to 2025",
        "source": FILINGS,
        "note": ["The buyback yield counts the shares bought back minus the new shares issued, so stock-based pay lowers it."],
        "tabs": [
            tab("Buyback yield", "line", YEARS, lines(by_ticker(answer["get_buyback_yield"], YEARS), names), "percent"),
            tab("Dividend yield", "line", YEARS, lines(by_ticker(answer["get_dividend_yield"], YEARS), names), "percent"),
        ],
    }


async def volatility() -> dict:
    answer = await ask("volatility_models", tickers="COIN,MSTR,TSLA,SPY", indicator="get_volatility", period="monthly", start_date="2026-01-01", limit=0)
    return {
        "type": "line",
        "title": "Monthly volatility of Coinbase, Strategy, Tesla and SPY",
        "subtitle": "Standard deviation of daily returns within each month, scaled to a month, January to December 2026",
        "source": PRICES,
        "note": ["December runs to the 10th. Multiply by about 3.5 (the square root of 12) for an annual figure."],
        "x": [month(row[0]) for row in answer["rows"]],
        "format": "percent",
        "series": by_date(answer, {"MSTR": "Strategy", "COIN": "Coinbase", "TSLA": "Tesla", "SPY": "SPY (S&P 500)"}),
    }


async def capture() -> dict:
    answer = await ask("performance", tickers="ARKK,QQQ", indicator="get_capture_ratios", start_date="2019-01-01", limit=0)
    columns = answer["columns"]
    years = sorted({row[0] for row in answer["rows"]})

    def series(field: str) -> list:
        return [
            {"name": name, "data": [round(row[columns.index(field)], 2) for row in answer["rows"] if row[1] == ticker]}
            for ticker, name in {"ARKK": "ARK Innovation (ARKK)", "QQQ": "Invesco QQQ"}.items()
        ]

    return {
        "type": "tabs",
        "title": "Upside and downside capture of ARKK and QQQ",
        "subtitle": "Average daily return on the days the S&P 500 rose or fell, divided by that of the S&P 500, 2019 to 2026",
        "source": PRICES,
        "note": ["2026 runs to 10 December. A downside capture of 2 means the fund lost twice as much as the S&P 500 on an average down day."],
        "tabs": [
            tab("Upside capture", "bar", years, series("Upside Capture Ratio"), "ratio"),
            tab("Downside capture", "bar", years, series("Downside Capture Ratio"), "ratio"),
        ],
    }


async def sectors() -> dict:
    names = {
        "XLE": "Energy", "XLP": "Consumer Staples", "XLV": "Health Care", "XLRE": "Real Estate", "XLB": "Materials",
        "XLK": "Technology", "XLI": "Industrials", "XLU": "Utilities", "XLF": "Financials", "XLY": "Consumer Discretionary",
        "XLC": "Communication Services",
    }
    answer = await ask("performance", tickers=",".join(names), indicator="get_returns", period="all", start_date="2026-01-01")
    row = answer["rows"][0]
    assert row[0] == "2026-01-02 to 2026-12-10", row[0]
    values = {name: row[answer["columns"].index(ticker)] for ticker, name in names.items()}
    values["S&P 500"] = row[answer["columns"].index("Benchmark")]
    ranked = sorted(values.items(), key=lambda item: item[1], reverse=True)
    return {
        "type": "hbar",
        "title": "Returns of the S&P 500 sector funds",
        "subtitle": "Price return of the eleven Select Sector SPDR funds and the S&P 500, 2 January to 10 December 2026",
        "source": PRICES,
        "note": ["Each fund holds the S&P 500 companies of one sector. Price return only: dividends are not included."],
        "x": [name for name, _ in ranked],
        "highlight": [name for name, _ in ranked].index("S&P 500"),
        "format": "percent",
        "series": [{"name": "Return", "data": [round(value, 4) for _, value in ranked]}],
    }


async def bond_yields() -> dict:
    answer = await ask(
        "rates",
        countries="Germany,France,Italy,Spain",
        indicator="get_long_term_interest_rate",
        period="monthly",
        start_date="2019-01-01",
        limit=0,
    )
    columns = answer["columns"]
    rows = [row for row in answer["rows"] if None not in row]
    x = [month(row[0]) for row in rows]
    germany = columns.index("Germany")
    assert x[-1] == "Oct 2026", x[-1]
    spreads = [
        {"name": country, "data": [round(row[columns.index(country)] - row[germany], 4) for row in rows]}
        for country in ["France", "Italy", "Spain"]
    ]
    return {
        "type": "tabs",
        "title": "10-year government bond yields in the euro area",
        "subtitle": "Yield on 10-year government bonds, monthly average, January 2019 to October 2026, and the gap with Germany",
        "source": "OECD, Main Economic Indicators, long-term interest rates, data to October 2026",
        "note": ["The spread is each country's yield minus the German yield in the same month. The chart ends in October 2026, the last month with a figure for all four countries."],
        "tabs": [
            tab("Spread over Germany", "line", x, spreads, "percent"),
            tab("Yields", "line", x, by_date({"columns": columns, "rows": rows}, {c: c for c in ["Germany", "France", "Italy", "Spain"]}), "percent"),
        ],
    }


async def savings() -> dict:
    countries = ["United States", "Germany", "United Kingdom", "France"]
    answer = await ask("macroeconomics", countries=",".join(countries), indicator="get_household_savings_rate", start_date="2015-01-01", limit=0)
    return {
        "type": "line",
        "title": "Household savings rate",
        "subtitle": "Gross saving as a share of household disposable income, quarterly, first quarter of 2015 to second quarter of 2026",
        "source": "OECD, Household Dashboard, data to the second quarter of 2026",
        "x": [f"{row[0][:4]} {row[0][4:]}" for row in answer["rows"]],
        "format": "percent",
        "series": by_date(answer, {country: country for country in countries}),
    }


async def taylor() -> dict:
    answer = await ask("rates", countries="United States,United Kingdom", indicator="get_taylor_rule", start_date="2015-01-01", limit=0)
    columns = answer["columns"]
    years = [str(year) for year in range(2015, 2026)]

    def panel(country: str, label: str) -> dict:
        rows = [row for row in answer["rows"] if row[1] == country and row[0] in years]
        assert [row[0] for row in rows] == years
        return tab(
            label,
            "line",
            years,
            [
                {"name": "Policy rate", "data": [round(row[columns.index("Policy Rate")], 4) for row in rows]},
                {"name": "Taylor rule", "data": [round(row[columns.index("Taylor Rule Rate")], 4) for row in rows]},
            ],
            "percent",
        )

    return {
        "type": "tabs",
        "title": "Policy rates and the Taylor rule",
        "subtitle": "Average policy rate and the rate the Taylor (1993) rule calls for, per year, 2015 to 2025",
        "source": "Central bank policy rates, inflation and output gap estimates, data to 2025",
        "note": [
            "The rule is the neutral rate of 2% plus inflation, plus half the gap of inflation to the 2% target and half the output gap. A policy rate below the rule's rate means policy was looser than the rule.",
            "2026 is left out because its inflation figure is not complete yet.",
        ],
        "tabs": [panel("United States", "Federal Reserve"), panel("United Kingdom", "Bank of England")],
    }


async def main() -> None:
    charts = {
        "grokft-telecoms": await telecoms(),
        "grokft-beneish": await beneish(),
        "grokft-software": await software(),
        "grokft-payouts": await payouts(),
        "grokft-volatility": await volatility(),
        "grokft-capture": await capture(),
        "grokft-sectors": await sectors(),
        "grokft-bonds": await bond_yields(),
        "grokft-savings": await savings(),
        "grokft-taylor": await taylor(),
    }
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")


asyncio.run(main())
