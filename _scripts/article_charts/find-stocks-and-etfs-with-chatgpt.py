"""The charts of /articles/find-stocks-and-etfs-with-chatgpt.

Writes assets/data/article-charts/find-stocks-and-etfs-with-chatgpt.json and nothing else. Each
dashboard is the answer of two MCP servers to the question above it in the article: the Finance
Database server finds the group and the Finance Toolkit server calculates on it. The script calls
the tools of both in-process, the way an assistant does, and plots what comes back. The Finance
Toolkit calls need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/find-stocks-and-etfs-with-chatgpt.py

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

SLUG = "find-stocks-and-etfs-with-chatgpt"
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


def last_year(table: dict, year: str = "2025") -> dict:
    """A table with a row per ticker and a column per year as {ticker: value of one year}."""
    position = table["columns"].index(year)
    return {row[0]: row[position] for row in table["rows"]}


def by_ticker(table: dict, years: list[str]) -> dict:
    position = [table["columns"].index(year) for year in years]
    return {row[0]: [None if row[i] is None else round(row[i], 4) for i in position] for row in table["rows"]}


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


def ranked(values: dict, names: dict, digits: int = 4, reverse: bool = True) -> tuple[list, list]:
    order = sorted(names, key=lambda ticker: values[ticker], reverse=reverse)
    return [names[ticker] for ticker in order], [round(values[ticker], digits) for ticker in order]


def tab(label: str, kind: str, x: list, series: list, fmt: str) -> dict:
    return {"label": label, "type": kind, "title": "", "x": x, "format": fmt, "series": series}


async def monthly_growth(tickers: list[str], start: str) -> dict:
    """Month-end cumulative returns; the first month in the answer is the base (1.0)."""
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


async def railroads() -> dict:
    search = await find(
        "equities",
        industry="Rail & Road Transport",
        market_cap="Large Cap, Mega Cap",
        country="United States, Canada",
        only_primary_listing=True,
        limit=50,
    )
    listings = await find("equities", industry="Rail & Road Transport", market_cap="Large Cap, Mega Cap", country="United States, Canada", limit=1)
    names = {
        "UNP": "Union Pacific",
        "CSX": "CSX",
        "NSC": "Norfolk Southern",
        "CNR.TO": "Canadian National",
        "CP.TO": "Canadian Pacific",
        "ODFL": "Old Dominion",
        "XPO": "XPO",
        "KNX": "Knight-Swift",
    }
    found = [row["symbol"] for row in search["rows"]]
    assert sorted(found) == sorted(names), found
    FACTS["rail"] = {"companies": search["total"], "listings": listings["total"]}
    tickers = ",".join(names)
    years = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]

    profit = await ask("profitability", tickers=tickers, indicator=["get_operating_margin", "get_return_on_invested_capital"], start_date="2019-01-01")
    value = await ask("valuation", tickers=tickers, indicator="get_ev_to_ebitda_ratio", start_date="2021-01-01")
    prices = await monthly_growth(list(names), "2020-12-01")
    fall = await ask("risk", tickers=tickers, indicator="get_maximum_drawdown", start_date="2021-01-01", period="all")

    margin, roic, multiple = last_year(profit["get_operating_margin"]), last_year(profit["get_return_on_invested_capital"]), last_year(value)
    total = {ticker: prices["rows"][-1][prices["columns"].index(ticker)] - 1 for ticker in names}
    drawdown = one_row(fall)
    margins = by_ticker(profit["get_operating_margin"], years)
    FACTS["rail"].update(
        margin={names[t]: round(margin[t], 4) for t in names},
        roic={names[t]: round(roic[t], 4) for t in names},
        ev_ebitda={names[t]: round(multiple[t], 1) for t in names},
        total_return={names[t]: round(total[t], 4) for t in names},
        drawdown={names[t]: round(drawdown[t], 4) for t in names},
        margins={names[t]: margins[t] for t in names},
        base=prices["rows"][0][0],
    )
    label = {"NSC": "bottom", "CNR.TO": "topleft", "CSX": "left"}
    rails, trucks = list(names)[:5], list(names)[5:]
    x_return, y_return = ranked(total, names)
    x_fall, y_fall = ranked(drawdown, names, reverse=False)
    return {
        "gptfd-rail-capital": {
            "type": "scatter",
            "title": "Return on invested capital against operating margin",
            "subtitle": "Large railroads and truckers of the United States and Canada, fiscal 2025",
            "source": FILINGS,
            "xname": "Operating margin",
            "yname": "Return on invested capital",
            "xformat": "percent",
            "yformat": "percent",
            "highlight": list(names).index("ODFL"),
            "points": [{"name": name, "x": round(margin[t], 4), "y": round(roic[t], 4), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
        "gptfd-rail-margins": {
            "type": "tabs",
            "title": "Operating margins",
            "subtitle": "Operating income as a share of revenue, fiscal 2019 to 2025",
            "source": FILINGS,
            "tabs": [
                tab("Railroads", "line", years, [{"name": names[t], "data": margins[t]} for t in rails], "percent"),
                tab("Truckers", "line", years, [{"name": names[t], "data": margins[t]} for t in trucks], "percent"),
            ],
        },
        "gptfd-rail-value": {
            "type": "scatter",
            "title": "EV/EBITDA against return on invested capital",
            "subtitle": "Enterprise value divided by EBITDA at the end of fiscal 2025",
            "source": BOTH,
            "xname": "Return on invested capital",
            "yname": "EV/EBITDA",
            "xformat": "percent",
            "yformat": "multiple",
            "highlight": list(names).index("ODFL"),
            "points": [{"name": name, "x": round(roic[t], 4), "y": round(multiple[t], 2), **({"pos": {"CSX": "bottom", "CP.TO": "left"}[t]} if t in ("CSX", "CP.TO") else {})} for t, name in names.items()],
        },
        "gptfd-rail-market": {
            "type": "tabs",
            "title": "Share prices of railroads and truckers",
            "subtitle": "Total return with dividends and the largest fall from a peak, end of 2020 to 10 December 2026, in each listing's currency",
            "source": PRICES,
            "tabs": [
                tab("Total return", "bar", x_return, [{"name": "Total return since the end of 2020", "data": y_return}], "percent"),
                tab("Worst fall", "bar", x_fall, [{"name": "Maximum drawdown since January 2021", "data": y_fall}], "percent"),
            ],
        },
    }


async def defence() -> dict:
    countries = "France, Germany, Italy, United Kingdom, Sweden, Norway, Netherlands, Spain"
    filters = {"industry": "Aerospace & Defense", "market_cap": "Large Cap, Mega Cap", "country": countries}
    search = await find("equities", **filters, only_primary_listing=True, limit=50)
    home = await find("equities", **filters, exchange="PAR, GER, MIL, LSE, STO, OSL", limit=100)
    names = {
        "SAAB-B.ST": "Saab",
        "RR.L": "Rolls-Royce",
        "LDO.MI": "Leonardo",
        "RHM.DE": "Rheinmetall",
        "KOG.OL": "Kongsberg",
        "HAG.DE": "Hensoldt",
        "BA.L": "BAE Systems",
        "HO.PA": "Thales",
        "AM.PA": "Dassault Aviation",
        "SAF.PA": "Safran",
        "MTX.DE": "MTU Aero Engines",
        "AIR.PA": "Airbus",
    }
    listed = {row["symbol"] for row in home["rows"]}
    assert set(names) <= listed, set(names) - listed
    assert search["total"] == len(names), [row["name"] for row in search["rows"]]
    FACTS["defence"] = {"companies": search["total"], "home_listings": home["total"]}
    tickers = ",".join(names)

    prices = await monthly_growth(list(names), "2021-12-01")
    value = await ask("valuation", tickers=tickers, indicator="get_ev_to_ebitda_ratio", start_date="2021-01-01")
    profit = await ask("profitability", tickers=tickers, indicator="get_operating_margin", start_date="2021-01-01")
    fall = await ask("risk", tickers=tickers, indicator="get_maximum_drawdown", start_date="2022-01-01", period="all")

    total = {ticker: prices["rows"][-1][prices["columns"].index(ticker)] - 1 for ticker in names}
    before, after, margin, drawdown = last_year(value, "2021"), last_year(value, "2025"), last_year(profit), one_row(fall)
    FACTS["defence"].update(
        total_return={names[t]: round(total[t], 3) for t in names},
        ev_2021={names[t]: round(before[t], 1) for t in names},
        ev_2025={names[t]: round(after[t], 1) for t in names},
        margin={names[t]: round(margin[t], 4) for t in names},
        drawdown={names[t]: round(drawdown[t], 4) for t in names},
        base=prices["rows"][0][0],
    )
    x_return, y_return = ranked(total, names)
    order = sorted(names, key=lambda t: after[t], reverse=True)
    x_fall, y_fall = ranked(drawdown, names, reverse=False)
    label = {"KOG.OL": "left", "RR.L": "left"}
    return {
        "gptfd-defence-return": {
            "type": "hbar",
            "title": "Total return of Europe's large defence and aerospace companies",
            "subtitle": "End of 2021 to 10 December 2026, dividends included, in each listing's currency",
            "source": PRICES,
            "x": x_return,
            "series": [{"name": "Total return since the end of 2021", "data": y_return}],
            "format": "percent",
            "highlight": x_return.index("Rheinmetall"),
        },
        "gptfd-defence-multiple": {
            "type": "bar",
            "title": "EV/EBITDA of Europe's large defence and aerospace companies",
            "subtitle": "Enterprise value divided by EBITDA at the end of fiscal 2021 and 2025",
            "source": BOTH,
            "x": [names[t] for t in order],
            "series": [
                {"name": "2021", "data": [round(before[t], 2) for t in order]},
                {"name": "2025", "data": [round(after[t], 2) for t in order]},
            ],
            "format": "multiple",
        },
        "gptfd-defence-margin": {
            "type": "scatter",
            "title": "EV/EBITDA against operating margin",
            "subtitle": "Fiscal 2025",
            "source": BOTH,
            "xname": "Operating margin",
            "yname": "EV/EBITDA",
            "xformat": "percent",
            "yformat": "multiple",
            "points": [{"name": name, "x": round(margin[t], 4), "y": round(after[t], 2), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
        "gptfd-defence-fall": {
            "type": "bar",
            "title": "Largest fall from a peak",
            "subtitle": "Maximum drawdown on daily prices, January 2022 to 10 December 2026",
            "source": PRICES,
            "x": x_fall,
            "series": [{"name": "Maximum drawdown since January 2022", "data": y_fall}],
            "format": "percent",
        },
    }


async def gold() -> dict:
    search = await find("equities", industry="Mining & Metals", market_cap="Large Cap, Mega Cap", exchange="NYQ, NMS", limit=100, include_summary=True)
    fund = await find("etfs", query="SPDR Gold", currency="USD", limit=10)
    names = {"NEM": "Newmont", "AEM": "Agnico Eagle", "B": "Barrick", "AU": "AngloGold Ashanti", "GFI": "Gold Fields", "KGC": "Kinross"}
    found = {row["symbol"] for row in search["rows"]}
    assert set(names) <= found, set(names) - found
    assert "GLD" in {row["symbol"] for row in fund["rows"]}
    FACTS["gold"] = {"miners_found": search["total"], "gold_funds": fund["total"]}
    tickers = ",".join(names)
    years = ["2021", "2022", "2023", "2024", "2025"]

    prices = await monthly_growth([*names, "GLD"], "2020-12-01")
    beta = one_row(await ask("performance", tickers=tickers, indicator="get_beta", start_date="2021-01-01", period="all", benchmark_ticker="GLD"))
    profit = await ask("profitability", tickers=tickers, indicator="get_operating_margin", start_date="2021-01-01")
    yearly = await yearly_returns([*names, "GLD"], "2020-12-01")
    total = {ticker: prices["rows"][-1][prices["columns"].index(ticker)] - 1 for ticker in [*names, "GLD"]}
    margins = by_ticker(profit, years)
    FACTS["gold"].update(
        total_return={t: round(v, 3) for t, v in total.items()},
        beta={names[t]: round(beta[t], 2) for t in names},
        yearly={t: {y: round(v, 4) for y, v in yearly[t].items()} for t in yearly},
        margins={names[t]: margins[t] for t in names},
    )
    shown = {"GLD": "Gold (GLD)", "NEM": "Newmont", "AEM": "Agnico Eagle", "GFI": "Gold Fields"}
    x, series = growth(prices, shown)
    x_beta, y_beta = ranked(beta, names, 2)
    calendar_years = ["2021", "2022", "2023", "2024", "2025", "2026"]
    return {
        "gptfd-gold-growth": {
            "type": "line",
            "title": "Gold and three gold miners",
            "subtitle": "Value of 100 invested at the end of 2020, month ends to 10 December 2026, dividends included, US dollars",
            "source": PRICES,
            "note": ["Gold is the SPDR Gold Shares fund (GLD), which holds bullion and follows the gold price less its costs."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gptfd-gold-beta": {
            "type": "hbar",
            "title": "Beta of gold miners to gold",
            "subtitle": "Slope of each miner's daily return on the daily return of GLD, January 2021 to 10 December 2026",
            "source": PRICES,
            "x": x_beta,
            "series": [{"name": "Beta to gold", "data": y_beta}],
            "format": "ratio",
        },
        "gptfd-gold-years": {
            "type": "bar",
            "title": "Calendar-year returns of gold and two miners",
            "subtitle": "Total return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": name, "data": [round(yearly[t][y], 4) for y in calendar_years]} for t, name in {"GLD": "Gold (GLD)", "NEM": "Newmont", "GFI": "Gold Fields"}.items()],
            "format": "percent",
        },
        "gptfd-gold-margins": {
            "type": "line",
            "title": "Operating margins of six gold miners",
            "subtitle": "Operating income as a share of revenue, fiscal 2021 to 2025",
            "source": FILINGS,
            "x": years,
            "format": "percent",
            "directLabels": False,
            "series": [{"name": name, "data": margins[t]} for t, name in names.items()],
        },
    }


async def bitcoin() -> dict:
    search = await find("etfs", query="bitcoin", currency="USD", exchange="NMS, NGM, PCX, BTS", limit=200)
    coin = await find("cryptos", cryptocurrency="BTC", currency="USD")
    names = {
        "BTC-USD": "Bitcoin",
        "IBIT": "IBIT · spot",
        "FBTC": "FBTC · spot",
        "GBTC": "GBTC · spot",
        "BITO": "BITO · futures",
        "BITX": "BITX · 2x",
        "BITI": "BITI · short",
    }
    found = {row["symbol"] for row in search["rows"]}
    assert set(names) - {"BTC-USD"} <= found, set(names) - found
    assert coin["rows"][0]["symbol"] == "BTC-USD"
    by_category: dict = {}
    for row in search["rows"]:
        by_category[row["category"]] = by_category.get(row["category"], 0) + 1
    FACTS["bitcoin"] = {"funds_found": search["total"], "by_category": by_category, "named": {row["symbol"]: row["name"] for row in search["rows"] if row["symbol"] in names}}
    tickers = ",".join(names)

    prices = await ask("market_data", tickers=tickers, indicator="get_historical_data", start_date="2024-01-11", sample="weekly", show_columns="Cumulative Return", limit=0)
    fall = one_row(await ask("risk", tickers=tickers, indicator="get_maximum_drawdown", start_date="2024-01-11", period="all"))
    calendar = await ask("performance", tickers=tickers, indicator="get_calendar_returns", start_date="2024-01-11")

    columns = prices["columns"]
    rows = [row for row in prices["rows"] if all(row[columns.index(t)] is not None for t in names)]
    total = {t: rows[-1][columns.index(t)] - 1 for t in names}
    cal = calendar["columns"]
    yearly: dict = {}
    for row in calendar["rows"]:
        yearly.setdefault(row[cal.index("ticker")], {})[row[cal.index("date")]] = row[cal.index("Year")]
    FACTS["bitcoin"].update(
        total_return={t: round(v, 4) for t, v in total.items()},
        drawdown={t: round(fall[t], 4) for t in names},
        yearly={t: {y: round(v, 4) for y, v in yearly[t].items()} for t in yearly},
        first=rows[0][0],
        last=rows[-1][0],
        first_row={t: rows[0][columns.index(t)] for t in names},
    )
    shown = {"BTC-USD": "Bitcoin", "IBIT": "IBIT", "BITO": "BITO", "BITX": "BITX (2x)", "BITI": "BITI (short)"}
    x_return, y_return = ranked(total, names)
    calendar_years = ["2024", "2025", "2026"]
    return {
        "gptfd-bitcoin-growth": {
            "type": "line",
            "title": "Bitcoin and four funds that follow it",
            "subtitle": "Value of 100 invested at the close of 11 January 2024, the first trading day of the spot funds, weekly to 10 December 2026, US dollars",
            "source": PRICES,
            "note": [
                "IBIT holds bitcoin itself, BITO holds bitcoin futures and pays its gains out as distributions, which are included here. BITX aims for twice the daily move of bitcoin and BITI for the opposite of the daily move.",
            ],
            "x": [row[0] for row in rows],
            "format": "number",
            "series": [{"name": name, "data": [round(row[columns.index(t)] * 100, 1) for row in rows]} for t, name in shown.items()],
        },
        "gptfd-bitcoin-return": {
            "type": "hbar",
            "title": "Total return of bitcoin and six bitcoin funds",
            "subtitle": "Close of 11 January 2024 to 10 December 2026, distributions included, US dollars",
            "source": PRICES,
            "x": x_return,
            "series": [{"name": "Total return since 11 January 2024", "data": y_return}],
            "format": "percent",
            "highlight": x_return.index("Bitcoin"),
        },
        "gptfd-bitcoin-years": {
            "type": "bar",
            "title": "Calendar-year returns of bitcoin and three funds",
            "subtitle": "Total return per calendar year, 2024 from 11 January and 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": name, "data": [round(yearly[t][y], 4) for y in calendar_years]} for t, name in {"BTC-USD": "Bitcoin", "IBIT": "IBIT", "BITX": "BITX (2x)", "BITI": "BITI (short)"}.items()],
            "format": "percent",
        },
    }


async def statement() -> dict:
    isins = {"IE00B4L5Y983": "IWDA.AS", "IE00B5BMR087": "CSPX.AS", "IE00B3RBWM25": "VWRL.AS"}
    names = {"IWDA.AS": "MSCI World", "CSPX.AS": "S&P 500", "VWRL.AS": "FTSE All-World"}
    listings, currencies = 0, set()
    FACTS["statement"] = {"funds": {}}
    for isin, ticker in isins.items():
        search = await find("search_instruments", query=isin, limit=50)
        assert ticker in {row["symbol"] for row in search["rows"]}, isin
        listings += search["total"]
        currencies |= {row["currency"] for row in search["rows"]}
        FACTS["statement"]["funds"][isin] = {"listings": search["total"], "name": next(row["name"] for row in search["rows"] if row["symbol"] == ticker)}
    FACTS["statement"].update(listings=listings, currencies=sorted(currencies))
    tickers = ",".join(names)

    prices = await monthly_growth(list(names), "2019-12-01")
    matrix = await ask("performance", tickers=tickers, indicator="get_correlation_matrix", start_date="2020-01-01", period="weekly")
    fall = one_row(await ask("risk", tickers=tickers, indicator="get_maximum_drawdown", start_date="2020-01-01", period="all"))
    overlap = await ask("etf", tickers="IWDA.AS,CSPX.AS,VWRL.AS", indicator="get_overlap")
    yearly = await yearly_returns(list(names), "2019-12-01")
    correlation = {row[0]: dict(zip(matrix["columns"][1:], row[1:])) for row in matrix["rows"]}
    total = {t: prices["rows"][-1][prices["columns"].index(t)] - 1 for t in names}
    FACTS["statement"].update(
        total_return={names[t]: round(total[t], 4) for t in names},
        correlation={names[a]: {names[b]: round(correlation[a][b], 3) for b in names} for a in names},
        yearly={names[t]: {y: round(v, 4) for y, v in yearly[t].items()} for t in names},
        drawdown={names[t]: round(fall[t], 4) for t in names},
        overlap=overlap,
    )
    x, series = growth(prices, names)
    calendar_years = [str(year) for year in range(2020, 2027)]
    short = ["IWDA", "CSPX", "VWRL"]
    overlap_rows = {row[0]: row[1:] for row in overlap["rows"]}
    return {
        "gptfd-isin-growth": {
            "type": "line",
            "title": "Three index funds from one statement",
            "subtitle": "Value of 100 invested at the end of 2019, month ends to 10 December 2026, Euronext Amsterdam listings in euros, dividends included",
            "source": PRICES,
            "note": ["MSCI World is the iShares Core MSCI World UCITS ETF (IWDA), S&P 500 the iShares Core S&P 500 UCITS ETF (CSPX) and FTSE All-World the Vanguard FTSE All-World UCITS ETF (VWRL)."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gptfd-isin-overlap": {
            "type": "heatmap",
            "title": "Holdings overlap of the three funds",
            "subtitle": "Share of each pair's portfolios invested in the same holdings at the same weight",
            "source": "Fund holdings via FinancialModelingPrep, holdings as published on 10 December 2026",
            "note": ["For every pair, the overlap is the sum over the holdings they share of the smaller of the two weights. Two identical funds score 100%."],
            "x": short,
            "y": short,
            "format": "percent",
            "values": [[round(value, 4) for value in overlap_rows[t]] for t in names],
        },
        "gptfd-isin-years": {
            "type": "bar",
            "title": "Calendar-year returns of the three funds",
            "subtitle": "Total return per calendar year in euros, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": name, "data": [round(yearly[t][y], 4) for y in calendar_years]} for t, name in names.items()],
            "format": "percent",
        },
    }


async def indices() -> dict:
    queries = {"DAX": ["^GDAXI", "^GDAXIP"], "CAC 40": ["^FCHI"], "AEX": ["^AEX"], "FTSE 100": ["^FTSE"]}
    FACTS["indices"] = {"found": {}}
    for query, symbols in queries.items():
        search = await find("indices", query=query, limit=25)
        assert set(symbols) <= {row["symbol"] for row in search["rows"]}, query
        FACTS["indices"]["found"][query] = search["total"]
        FACTS["indices"].setdefault("names", {}).update({row["symbol"]: row["name"] for row in search["rows"] if row["symbol"] in symbols})
    names = {"^GDAXI": "DAX", "^GDAXIP": "DAX price index", "^AEX": "AEX", "^FCHI": "CAC 40", "^FTSE": "FTSE 100"}
    tickers = ",".join(names)

    prices = await monthly_growth(list(names), "2015-12-01")
    yearly = await yearly_returns(["^GDAXI", "^GDAXIP"], "2015-12-01")
    level = {names[t]: round(prices["rows"][-1][prices["columns"].index(t)] * 100, 1) for t in names}
    calendar_years = [str(year) for year in range(2016, 2027)]
    gap = [round(yearly["^GDAXI"][y] - yearly["^GDAXIP"][y], 4) for y in calendar_years]
    FACTS["indices"].update(level=level, yearly={names[t]: {y: round(yearly[t][y], 4) for y in calendar_years} for t in yearly}, gap=dict(zip(calendar_years, gap)), base=prices["rows"][0][0])
    x, series = growth(prices, names)
    return {
        "gptfd-index-growth": {
            "type": "line",
            "title": "The DAX in two versions, next to the AEX, CAC 40 and FTSE 100",
            "subtitle": "Index level with the end of 2015 at 100, month ends to 10 December 2026, in each index's own currency",
            "source": PRICES,
            "note": ["The DAX that is quoted every day is a performance index, with dividends reinvested. The DAX price index (Kursindex), the AEX, the CAC 40 and the FTSE 100 leave dividends out."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gptfd-index-gap": {
            "type": "bar",
            "title": "The DAX with and without dividends",
            "subtitle": "Return per calendar year of the DAX performance index and the DAX price index, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [
                {"name": "DAX (with dividends)", "data": [round(yearly["^GDAXI"][y], 4) for y in calendar_years]},
                {"name": "DAX price index", "data": [round(yearly["^GDAXIP"][y], 4) for y in calendar_years]},
            ],
            "format": "percent",
        },
    }


async def main() -> None:
    charts: dict = {}
    for dashboard in (railroads, defence, gold, bitcoin, statement, indices):
        charts.update(await dashboard())
        print(f"{dashboard.__name__}: done", flush=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")
    if "--facts" in sys.argv:
        print(json.dumps(FACTS, indent=1, ensure_ascii=False))


asyncio.run(main())
