"""The charts of /articles/find-stocks-and-etfs-with-grok.

Writes assets/data/article-charts/find-stocks-and-etfs-with-grok.json and nothing else. Each
dashboard is the answer of two MCP servers to the question above it in the article: the Finance
Database server finds the group and the Finance Toolkit server calculates on it. The script calls
the tools of both in-process, the way an assistant does, and plots what comes back. The Finance
Toolkit calls need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/find-stocks-and-etfs-with-grok.py

With --facts it also prints the search counts and the numbers the article quotes.
"""

import asyncio
import json
import logging
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financedatabase.mcp_server.mcp_controller import mcp as finance_database  # noqa: E402
from financetoolkit.mcp_server.mcp_controller import mcp as finance_toolkit  # noqa: E402

SLUG = "find-stocks-and-etfs-with-grok"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

END = "2026-12-10"
DATA_TO = "data to 10 December 2026"
PRICES = f"Daily prices via FinancialModelingPrep and Yahoo Finance, {DATA_TO}"
FILINGS = f"Company filings via FinancialModelingPrep and Yahoo Finance, {DATA_TO}"
BOTH = f"Company filings and daily prices via FinancialModelingPrep and Yahoo Finance, {DATA_TO}"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
FACTS: dict = {}


async def call(server, tool: str, arguments: dict) -> dict:
    result = await server.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


async def find(tool: str, **arguments) -> dict:
    """One search on the Finance Database server."""
    return await call(finance_database, tool, arguments)


async def ask(tool: str, **arguments) -> dict:
    """One calculation on the Finance Toolkit server, without the SPY benchmark."""
    arguments.setdefault("benchmark_ticker", "None")
    arguments.setdefault("end_date", END)
    return await call(finance_toolkit, tool, arguments)


def year_of(table: dict, year: str = "2025") -> dict:
    """A table with a row per ticker and a column per year as {ticker: value of one year}."""
    position = table["columns"].index(year)
    return {row[0]: row[position] for row in table["rows"]}


def by_ticker(table: dict, years: list[str], digits: int = 4) -> dict:
    position = [table["columns"].index(year) for year in years]
    return {row[0]: [None if row[i] is None else round(row[i], digits) for i in position] for row in table["rows"]}


def one_row(table: dict) -> dict:
    """A table with a single row (one value per ticker over the whole period) as {ticker: value}."""
    return dict(zip(table["columns"][1:], table["rows"][-1][1:]))


def month(date: str) -> str:
    return f"{MONTHS[int(date[5:7]) - 1]} {date[:4]}"


def growth(table: dict, names: dict) -> tuple[list, list]:
    """Cumulative returns with a row per month as the growth of 100, base at the first row."""
    columns = table["columns"]
    x = [month(row[0]) for row in table["rows"]]
    series = [{"name": name, "data": [round(row[columns.index(ticker)] * 100, 1) for row in table["rows"]]} for ticker, name in names.items()]
    return x, series


def final(table: dict, names: dict) -> dict:
    """The total return over the whole answer, from the last row of the cumulative returns."""
    return {ticker: table["rows"][-1][table["columns"].index(ticker)] - 1 for ticker in names}


def ranked(values: dict, names: dict, digits: int = 4, reverse: bool = True) -> tuple[list, list]:
    order = sorted(names, key=lambda ticker: values[ticker], reverse=reverse)
    return [names[ticker] for ticker in order], [round(values[ticker], digits) for ticker in order]


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def monthly_growth(tickers: list[str], start: str) -> dict:
    """Month-end cumulative returns with dividends; the first month in the answer is the base (1.0)."""
    return await ask(
        "market_data",
        tickers=",".join(tickers),
        indicator="get_historical_data",
        start_date=start,
        period="monthly",
        show_columns="Cumulative Return",
        limit=0,
    )


async def yearly_returns(tickers: list[str], start: str) -> dict:
    """Calendar-year returns as {ticker: {year: return}}; start in the December before the first year, which is the base."""
    answer = await ask(
        "market_data",
        tickers=",".join(tickers),
        indicator="get_historical_data",
        start_date=start,
        period="yearly",
        show_columns="Return",
        limit=0,
    )
    yearly: dict = {}
    for row in answer["rows"]:
        for ticker, value in zip(answer["columns"][1:], row[1:]):
            if value is not None:
                yearly.setdefault(ticker, {})[row[0]] = value
    return yearly

US = "PCX, NGM, NMS, BTS, NYQ"


async def banks() -> dict:
    countries = "France, Germany, Italy, Spain, Netherlands, United Kingdom, Switzerland, Sweden, Denmark, Norway, Finland, Belgium, Austria, Ireland"
    search = await find("equities", industry="Banks", country=countries, market_cap="Large Cap, Mega Cap", only_primary_listing=True, limit=60)
    names = {
        "UCG.MI": "UniCredit",
        "BBVA.MC": "BBVA",
        "CBK.DE": "Commerzbank",
        "SAN.MC": "Santander",
        "HSBA.L": "HSBC",
        "ISP.MI": "Intesa Sanpaolo",
        "INGA.AS": "ING",
        "DBK.DE": "Deutsche Bank",
        "GLE.PA": "Société Générale",
        "UBSG.SW": "UBS",
        "BARC.L": "Barclays",
        "NDA-FI.HE": "Nordea",
        "BNP.PA": "BNP Paribas",
    }
    found = {row["name"] for row in search["rows"]}
    for company in ("Deutsche Bank", "Commerzbank", "HSBC", "Barclays"):
        assert any(company in name for name in found), company
    home = {"DBK.DE": ("Deutsche Bank", "GER"), "CBK.DE": ("Commerzbank", "GER"), "HSBA.L": ("HSBC", "LSE"), "BARC.L": ("Barclays", "LSE")}
    for ticker, (query, exchange) in home.items():
        listing = await find("equities", query=query, exchange=exchange, limit=10)
        assert ticker in {row["symbol"] for row in listing["rows"]}, (ticker, listing["rows"])
    assert set(names) - set(home) <= {row["symbol"] for row in search["rows"]}
    tickers = ",".join(names)
    profit = await ask("profitability", tickers=tickers, indicator="get_return_on_equity", start_date="2019-01-01")
    book = await ask("valuation", tickers=tickers, indicator="get_price_to_book_ratio", start_date="2019-01-01")
    prices = await monthly_growth(list(names), "2021-12-01")
    roe_2021, roe_2025 = year_of(profit, "2021"), year_of(profit)
    pb_2021, pb_2025 = year_of(book, "2021"), year_of(book)
    total = final(prices, names)
    FACTS["banks"] = {
        "found": search["total"],
        "roe_2021": {names[t]: round(roe_2021[t], 4) for t in names},
        "roe_2025": {names[t]: round(roe_2025[t], 4) for t in names},
        "pb_2021": {names[t]: round(pb_2021[t], 2) for t in names},
        "pb_2025": {names[t]: round(pb_2025[t], 2) for t in names},
        "total": {names[t]: round(total[t], 4) for t in names},
        "base": prices["rows"][0][0],
    }
    x_return, y_return = ranked(total, names)
    order = sorted(names, key=lambda t: roe_2025[t], reverse=True)
    label = BANK_LABELS
    return {
        "grokfd-banks-return": {
            "type": "bar",
            "title": "Europe's large banks",
            "subtitle": "Total return with dividends, end of 2021 to 10 December 2026, in each listing's currency",
            "source": PRICES,
            "note": ["Each bank is its home listing: Milan, Madrid, Xetra, London, Amsterdam, Paris, Zurich and Helsinki."],
            "x": x_return,
            "series": [{"name": "Total return since the end of 2021", "data": y_return}],
            "format": "percent",
        },
        "grokfd-banks-roe": {
            "type": "bar",
            "title": "Return on equity",
            "subtitle": "Net income divided by shareholders' equity, fiscal 2021 and 2025",
            "source": FILINGS,
            "x": [names[t] for t in order],
            "series": [
                {"name": "2021", "data": [round(roe_2021[t], 4) for t in order]},
                {"name": "2025", "data": [round(roe_2025[t], 4) for t in order]},
            ],
            "format": "percent",
        },
        "grokfd-banks-value": {
            "type": "scatter",
            "title": "Price to book against return on equity",
            "subtitle": "Europe's large banks, fiscal 2025",
            "source": BOTH,
            "xname": "Return on equity",
            "yname": "Price to book",
            "xformat": "percent",
            "yformat": "multiple",
            "highlight": list(names).index("UCG.MI"),
            "points": [{"name": "Intesa" if t == "ISP.MI" else name, "x": round(roe_2025[t], 4), "y": round(pb_2025[t], 2), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
        "grokfd-banks-book": {
            "type": "bar",
            "title": "Price to book",
            "subtitle": "Market value divided by shareholders' equity at the end of fiscal 2021 and 2025",
            "source": BOTH,
            "x": [names[t] for t in sorted(names, key=lambda t: pb_2025[t], reverse=True)],
            "series": [
                {"name": "2021", "data": [round(pb_2021[t], 2) for t in sorted(names, key=lambda t: pb_2025[t], reverse=True)]},
                {"name": "2025", "data": [round(pb_2025[t], 2) for t in sorted(names, key=lambda t: pb_2025[t], reverse=True)]},
            ],
            "format": "multiple",
        },
    }


BANK_LABELS: dict = {"UCG.MI": "top", "NDA-FI.HE": "left", "INGA.AS": "left", "SAN.MC": "bottom", "BARC.L": "top", "GLE.PA": "bottom", "BNP.PA": "bottom"}


async def homebuilders() -> dict:
    search = await find("equities", industry="Household Durables", country="United States", market_cap="Large Cap, Mega Cap", only_primary_listing=True, limit=30)
    names = {"DHI": "D.R. Horton", "LEN": "Lennar", "PHM": "PulteGroup", "TOL": "Toll Brothers"}
    assert set(names) <= {row["symbol"] for row in search["rows"]}
    tickers = ",".join(names)
    years = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
    margin = await ask("profitability", tickers=tickers, indicator="get_operating_margin", start_date="2019-01-01")
    profit = await ask("profitability", tickers=tickers, indicator="get_return_on_equity", start_date="2019-01-01")
    book = await ask("valuation", tickers=tickers, indicator="get_price_to_book_ratio", start_date="2019-01-01")
    prices = await monthly_growth([*names, "SPY"], "2020-12-01")
    fall = await ask("risk", tickers=",".join([*names, "SPY"]), indicator="get_maximum_drawdown", start_date="2021-01-01", period="all")
    margins, roes, books = by_ticker(margin, years), by_ticker(profit, years), by_ticker(book, years, 2)
    all_names = {**names, "SPY": "S&P 500 (SPY)"}
    total, drawdown = final(prices, all_names), one_row(fall)
    FACTS["homebuilders"] = {
        "found": {row["symbol"]: row["name"] for row in search["rows"]},
        "margins": {names[t]: margins[t] for t in names},
        "roe": {names[t]: roes[t] for t in names},
        "pb": {names[t]: books[t] for t in names},
        "total": {t: round(v, 4) for t, v in total.items()},
        "drawdown": {t: round(v, 4) for t, v in drawdown.items()},
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, all_names)
    return {
        "grokfd-homes-growth": {
            "type": "line",
            "title": "America's large homebuilders and the S&P 500",
            "subtitle": "Value of 100 invested at the end of 2020, month ends to 10 December 2026, dividends included, US dollars",
            "source": PRICES,
            "note": ["Lennar's line leaves out the Millrose Properties shares it handed to its shareholders in February 2025: the price data is not adjusted for the spin-off, and Lennar's share price fell 4.2% on February 7, 2025, the day the shares went ex."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "grokfd-homes-business": {
            "type": "tabs",
            "title": "Operating margin and return on equity",
            "subtitle": "Fiscal 2019 to 2025",
            "source": FILINGS,
            "note": ["D.R. Horton's fiscal year ends in September, Toll Brothers' in October and Lennar's in November; PulteGroup's follows the calendar year."],
            "tabs": [
                tab("Operating margin", "line", years, [{"name": name, "data": margins[t]} for t, name in names.items()], "percent"),
                tab("Return on equity", "line", years, [{"name": name, "data": roes[t]} for t, name in names.items()], "percent"),
            ],
        },
        "grokfd-homes-book": {
            "type": "line",
            "title": "Price to book",
            "subtitle": "Market value divided by shareholders' equity at the end of fiscal 2019 to 2025",
            "source": BOTH,
            "x": years,
            "series": [{"name": name, "data": books[t]} for t, name in names.items()],
            "format": "multiple",
        },
    }


async def factors() -> dict:
    search = await find("etfs", query="iShares MSCI USA", currency="USD", exchange=US, limit=40, show_columns="name,category")
    names = {"MTUM": "Momentum (MTUM)", "QUAL": "Quality (QUAL)", "USMV": "Minimum volatility (USMV)", "VLUE": "Value (VLUE)", "SIZE": "Size (SIZE)", "SPY": "S&P 500 (SPY)"}
    found = {row["symbol"]: row["category"] for row in search["rows"]}
    assert all(found.get(t) == "Factors" for t in names if t != "SPY"), found
    prices = await monthly_growth(list(names), "2019-12-01")
    yearly = await yearly_returns(list(names), "2019-12-01")
    fall = await ask("risk", tickers=",".join(names), indicator="get_maximum_drawdown", start_date="2020-01-01", period="all")
    vol = await ask("volatility_models", tickers=",".join(names), indicator="get_volatility", start_date="2020-01-01", period="all")
    calendar_years = ["2020", "2021", "2022", "2023", "2024", "2025", "2026"]
    total, drawdown, volatility = final(prices, names), one_row(fall), one_row(vol)
    FACTS["factors"] = {
        "found": search["total"],
        "factor_funds": sum(1 for c in found.values() if c == "Factors"),
        "total": {t: round(v, 4) for t, v in total.items()},
        "drawdown": {t: round(v, 4) for t, v in drawdown.items()},
        "volatility": {t: round(v, 4) for t, v in volatility.items()},
        "yearly": {t: {y: round(yearly[t][y], 4) for y in calendar_years} for t in names},
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    short = {"MTUM": "Momentum", "QUAL": "Quality", "USMV": "Min vol", "VLUE": "Value", "SIZE": "Size", "SPY": "S&P 500"}
    return {
        "grokfd-factors-growth": {
            "type": "line",
            "title": "iShares MSCI USA factor ETFs and the S&P 500",
            "subtitle": "Value of 100 invested at the end of 2019, month ends to 10 December 2026, distributions reinvested, US dollars",
            "source": PRICES,
            "note": ["SIZE holds the large and mid-sized US companies of the MSCI USA index with more weight on the smaller ones."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "grokfd-factors-years": {
            "type": "bar",
            "title": "Calendar-year returns",
            "subtitle": "Total return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": t, "data": [round(yearly[t][y], 4) for y in calendar_years]} for t in names],
            "format": "percent",
        },
        "grokfd-factors-risk": {
            "type": "scatter",
            "title": "Total return against the largest fall",
            "subtitle": "End of 2019 to 10 December 2026, US dollars",
            "source": PRICES,
            "xname": "Maximum drawdown",
            "yname": "Total return",
            "xformat": "percent",
            "yformat": "percent",
            "highlight": list(names).index("SPY"),
            "points": [{"name": short[t], "x": round(drawdown[t], 4), "y": round(total[t], 4), **({"pos": FACTOR_LABELS[t]} if t in FACTOR_LABELS else {})} for t in names],
        },
    }


FACTOR_LABELS: dict = {"QUAL": "left", "SPY": "bottom", "USMV": "left"}


async def crypto() -> dict:
    coins = {"SOL": "Solana", "BTC": "Bitcoin", "XRP": "XRP", "BNB": "BNB", "ETH": "Ether", "DOGE": "Dogecoin", "ADA": "Cardano"}
    search = await find("cryptos", cryptocurrency=",".join(coins), currency="USD", limit=20)
    count = await find("cryptos", currency="USD", limit=1)
    names = {f"{c}-USD": n for c, n in coins.items()}
    assert set(names) == {row["symbol"] for row in search["rows"]}
    prices = await monthly_growth(list(names), "2022-12-01")
    yearly = await yearly_returns(list(names), "2022-12-01")
    fall = await ask("risk", tickers=",".join(names), indicator="get_maximum_drawdown", start_date="2023-01-01", period="all")
    corr = await ask("performance", tickers=",".join(names), indicator="get_correlation_matrix", start_date="2023-01-01", period="weekly")
    vol = await ask("volatility_models", tickers=",".join(names), indicator="get_volatility", start_date="2023-01-01", period="all")
    calendar_years = ["2023", "2024", "2025", "2026"]
    total, drawdown, volatility = final(prices, names), one_row(fall), one_row(vol)
    rows = {row[0]: dict(zip(corr["columns"][1:], row[1:])) for row in corr["rows"]}
    FACTS["crypto"] = {
        "found_usd_pairs": count["total"],
        "total": {t: round(v, 4) for t, v in total.items()},
        "drawdown": {t: round(v, 4) for t, v in drawdown.items()},
        "volatility": {t: round(v, 4) for t, v in volatility.items()},
        "yearly": {t: {y: round(yearly[t][y], 4) for y in calendar_years} for t in names},
        "corr_btc": {t: round(rows["BTC-USD"][t], 3) for t in names},
        "base": prices["rows"][0][0],
        "corr_cols": corr["columns"],
    }
    tickers = {t: t.split("-")[0] for t in names}
    x_return, y_return = ranked(total, tickers)
    x_fall, y_fall = ranked(drawdown, tickers, reverse=False)
    short = list(coins)
    return {
        "grokfd-crypto-return": {
            "type": "tabs",
            "title": "Seven large cryptocurrencies",
            "subtitle": "Return and the largest fall from a peak, end of 2022 to 10 December 2026, US dollars",
            "source": PRICES,
            "tabs": [
                tab("Total return", "bar", x_return, [{"name": "Return since the end of 2022", "data": y_return}], "percent"),
                tab("Worst fall", "bar", x_fall, [{"name": "Maximum drawdown since January 2023", "data": y_fall}], "percent"),
            ],
        },
        "grokfd-crypto-years": {
            "type": "bar",
            "title": "Calendar-year returns",
            "subtitle": "Return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": coins[t.split("-")[0]], "data": [round(yearly[t][y], 4) for y in calendar_years]} for t in ("BTC-USD", "ETH-USD", "SOL-USD", "XRP-USD")],
            "format": "percent",
        },
        "grokfd-crypto-corr": {
            "type": "heatmap",
            "title": "Correlation of weekly returns",
            "subtitle": "January 2023 to 10 December 2026, US dollars",
            "source": PRICES,
            "x": short,
            "y": short,
            "format": "ratio",
            "values": [[round(rows[a][b], 2) for b in names] for a in names],
        },
    }


async def siemens_energy() -> dict:
    figi = await find("search_instruments", query="BBG00XLWSW84")
    composite = await find("search_instruments", query="BBG00XLWSW57")
    by_name = await find("search_instruments", query="Siemens Energy", limit=50)
    peers = await find("search_instruments", query="Vestas Wind", limit=20)
    assert [row["symbol"] for row in figi["rows"]] == ["ENR.DE"]
    assert "VWS.CO" in {row["symbol"] for row in peers["rows"]}
    names = {"ENR.DE": "Siemens Energy", "SIE.DE": "Siemens", "VWS.CO": "Vestas"}
    years = ["2020", "2021", "2022", "2023", "2024", "2025"]
    prices = await monthly_growth(list(names), "2020-09-01")
    fall = await ask("risk", tickers=",".join(names), indicator="get_maximum_drawdown", start_date="2020-10-01", period="all")
    statement = await ask("market_data", tickers=",".join(names), indicator="get_income_statement", show_columns="Revenue", start_date="2020-01-01")
    margin = await ask("profitability", tickers=",".join(names), indicator="get_operating_margin", start_date="2020-01-01")
    revenue, margins = by_ticker(statement, years, 0), by_ticker(margin, years)
    total, drawdown = final(prices, names), one_row(fall)
    low = min(prices["rows"], key=lambda row: row[1])
    FACTS["siemens_energy"] = {
        "composite_listings": {row["symbol"]: row["exchange"] for row in composite["rows"]},
        "by_name": {row["symbol"]: (row["name"], row["exchange"], row["currency"]) for row in by_name["rows"]},
        "total": {t: round(v, 4) for t, v in total.items()},
        "drawdown": {t: round(v, 4) for t, v in drawdown.items()},
        "low": low[:2],
        "revenue_bn": {t: [None if v is None else round(v / 1e9, 2) for v in revenue[t]] for t in names},
        "margins": margins,
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    return {
        "grokfd-energy-growth": {
            "type": "line",
            "title": "Siemens Energy, Siemens and Vestas",
            "subtitle": "Value of 100 invested at the end of September 2020, month ends to 10 December 2026, dividends included, in each listing's currency",
            "source": PRICES,
            "note": ["Siemens Energy and Siemens are the Xetra listings in euros; Vestas is the Copenhagen listing in Danish kroner."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "grokfd-energy-business": {
            "type": "tabs",
            "title": "Revenue and operating margin",
            "subtitle": "Revenue indexed to fiscal 2020 and operating income as a share of revenue, fiscal 2020 to 2025",
            "source": FILINGS,
            "note": ["Siemens Energy's and Siemens' fiscal years end in September; Vestas follows the calendar year. Revenue is indexed to 100 in fiscal 2020, so the three compare despite Vestas' figures coming in Danish kroner."],
            "tabs": [
                tab("Revenue, 2020 = 100", "bar", years, [{"name": name, "data": [round(v / revenue[t][0] * 100, 1) for v in revenue[t]]} for t, name in names.items()], "number"),
                tab("Operating margin", "line", years, [{"name": name, "data": margins[t]} for t, name in names.items()], "percent"),
            ],
        },
    }


async def nasdaq() -> dict:
    search = await find("indices", query="Nasdaq-100", limit=200)
    names = {"^XNDX": "Total return", "^NDX": "Nasdaq-100", "^NDXT": "Tech, equal weight", "^NDXE": "Equal weight", "^NDXX": "Ex-tech, equal weight"}
    assert set(names) <= {row["symbol"] for row in search["rows"]}, set(names) - {row["symbol"] for row in search["rows"]}
    prices = await monthly_growth(list(names), "2015-12-01")
    yearly = await yearly_returns(["^NDX", "^NDXE", "^NDXX", "^NDXT"], "2015-12-01")
    calendar_years = [str(y) for y in range(2016, 2027)]
    total = final(prices, names)
    FACTS["nasdaq"] = {
        "found": search["total"],
        "total": {names[t]: round(v, 4) for t, v in total.items()},
        "yearly": {names[t]: {y: round(yearly[t][y], 4) for y in calendar_years} for t in yearly},
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    return {
        "grokfd-nasdaq-growth": {
            "type": "line",
            "title": "Five versions of the Nasdaq-100",
            "subtitle": "Value of 100 invested at the end of 2015, month ends to 10 December 2026, US dollars",
            "source": PRICES,
            "note": ["Only the total return version includes dividends; the other four are price indices. The Nasdaq-100 Technology Sector and Ex-Tech Sector indices give each of their companies the same weight, as the Equal Weighted index does for all hundred."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "grokfd-nasdaq-years": {
            "type": "bar",
            "title": "Calendar-year returns",
            "subtitle": "Price return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": {"^NDX": "Index", "^NDXE": "Equal", "^NDXT": "Tech", "^NDXX": "Ex-tech"}[t], "data": [round(yearly[t][y], 4) for y in calendar_years]} for t in ("^NDX", "^NDXE", "^NDXT", "^NDXX")],
            "format": "percent",
        },
    }


async def main() -> None:
    charts: dict = {}
    for dashboard in (banks, homebuilders, factors, crypto, siemens_energy, nasdaq):
        charts.update(await dashboard())
        print(f"{dashboard.__name__}: done", flush=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")
    if "--facts" in sys.argv:
        print(json.dumps(FACTS, indent=1, ensure_ascii=False))


asyncio.run(main())
