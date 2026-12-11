"""The charts of /articles/find-stocks-and-etfs-with-gemini.

Writes assets/data/article-charts/find-stocks-and-etfs-with-gemini.json and nothing else. Each
dashboard is the answer of two MCP servers to the question above it in the article: the Finance
Database server finds the group and the Finance Toolkit server calculates on it. The script calls
the tools of both in-process, the way an assistant does, and plots what comes back. The Finance
Toolkit calls need FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/find-stocks-and-etfs-with-gemini.py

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

SLUG = "find-stocks-and-etfs-with-gemini"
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


async def trading_houses() -> dict:
    search = await find("equities", industry="Industrial Distribution & Rental", country="Japan", market_cap="Large Cap, Mega Cap", only_primary_listing=True, limit=50)
    names = {
        "8058.T": "Mitsubishi Corp.",
        "8001.T": "Itochu",
        "8031.T": "Mitsui & Co.",
        "8053.T": "Sumitomo Corp.",
        "8002.T": "Marubeni",
        "8015.T": "Toyota Tsusho",
    }
    found = [row["symbol"] for row in search["rows"]]
    assert sorted(found) == sorted(names), found
    tickers = ",".join(names)
    profit = await ask("profitability", tickers=tickers, indicator="get_return_on_equity", start_date="2019-01-01")
    book = await ask("valuation", tickers=tickers, indicator="get_price_to_book_ratio", start_date="2019-01-01")
    prices = await monthly_growth([*names, "^N225"], "2020-08-01")
    roe, pb_2019, pb_2025 = year_of(profit), year_of(book, "2019"), year_of(book)
    total = final(prices, {**names, "^N225": "Nikkei 225"})
    FACTS["traders"] = {
        "found": search["total"],
        "roe_2025": {names[t]: round(roe[t], 4) for t in names},
        "roe": {names[t]: v for t, v in by_ticker(profit, ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]).items()},
        "pb_2019": {names[t]: round(pb_2019[t], 2) for t in names},
        "pb_2025": {names[t]: round(pb_2025[t], 2) for t in names},
        "total": {t: round(v, 3) for t, v in total.items()},
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, {**names, "^N225": "Nikkei 225"})
    order = sorted(names, key=lambda t: pb_2025[t], reverse=True)
    label = {"8031.T": "bottom", "8053.T": "left"}
    return {
        "gemfd-traders-growth": {
            "type": "line",
            "title": "Japan's six large trading houses and the Nikkei 225",
            "subtitle": "Value of 100 invested at the end of August 2020, month ends to 10 December 2026, dividends included, yen",
            "source": PRICES,
            "note": ["The Nikkei 225 is a price index, without dividends."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gemfd-traders-book": {
            "type": "bar",
            "title": "Price to book of Japan's trading houses",
            "subtitle": "Market value divided by shareholders' equity, fiscal 2019 and 2025",
            "source": BOTH,
            "note": ["Fiscal years end in March and are shown as the calendar year they mostly fall in: fiscal 2025 runs to March 2026."],
            "x": [names[t] for t in order],
            "series": [
                {"name": "2019", "data": [round(pb_2019[t], 2) for t in order]},
                {"name": "2025", "data": [round(pb_2025[t], 2) for t in order]},
            ],
            "format": "multiple",
        },
        "gemfd-traders-roe": {
            "type": "scatter",
            "title": "Return on equity against price to book",
            "subtitle": "Japan's six large trading houses, fiscal 2025",
            "source": BOTH,
            "xname": "Return on equity",
            "yname": "Price to book",
            "xformat": "percent",
            "yformat": "multiple",
            "points": [{"name": name, "x": round(roe[t], 4), "y": round(pb_2025[t], 2), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
    }


async def luxury() -> dict:
    countries = "France, Italy, Switzerland, United Kingdom, Germany, Spain, Netherlands, Denmark, Sweden"
    search = await find("equities", industry="Apparel & Luxury Goods", country=countries, market_cap="Large Cap, Mega Cap", only_primary_listing=True, limit=50)
    adidas = await find("equities", query="adidas", exchange="GER", limit=5)
    luxury_names = {
        "RMS.PA": "Hermès",
        "MONC.MI": "Moncler",
        "MC.PA": "LVMH",
        "1913.HK": "Prada",
        "CFR.SW": "Richemont",
        "KER.PA": "Kering",
        "UHR.SW": "Swatch",
    }
    apparel_names = {"ONON": "On", "HM-B.ST": "H&M", "ADS.DE": "adidas"}
    names = {**luxury_names, **apparel_names}
    found = {row["symbol"] for row in search["rows"]}
    assert found == (set(names) - {"ADS.DE"}) | {"ADS.HM", "CDI.PA"}, found
    assert "ADS.DE" in {row["symbol"] for row in adidas["rows"]}
    tickers = ",".join(names)
    years = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
    profit = await ask("profitability", tickers=tickers, indicator="get_operating_margin", start_date="2019-01-01")
    value = await ask("valuation", tickers=tickers, indicator="get_ev_to_ebitda_ratio", start_date="2021-01-01")
    prices = await monthly_growth(list(names), "2021-12-01")
    fall = await ask("risk", tickers=tickers, indicator="get_maximum_drawdown", start_date="2022-01-01", period="all")
    margins = by_ticker(profit, years)
    margin, ev_2021, ev_2025 = year_of(profit), year_of(value, "2021"), year_of(value)
    total, drawdown = final(prices, names), one_row(fall)
    FACTS["luxury"] = {
        "found": search["total"],
        "found_names": {row["symbol"]: row["name"] for row in search["rows"]},
        "margins": {names[t]: margins[t] for t in names},
        "ev_2021": {names[t]: round(ev_2021[t], 1) if ev_2021[t] else None for t in names},
        "ev_2025": {names[t]: round(ev_2025[t], 1) for t in names},
        "total": {names[t]: round(total[t], 4) for t in names},
        "drawdown": {names[t]: round(drawdown[t], 4) for t in names},
        "base": prices["rows"][0][0],
    }
    x_return, y_return = ranked(total, names)
    x_fall, y_fall = ranked(drawdown, names, reverse=False)
    label = {"MC.PA": "bottom", "CFR.SW": "left", "1913.HK": "bottom", "UHR.SW": "right"}
    return {
        "gemfd-lux-margins": {
            "type": "tabs",
            "title": "Operating margins",
            "subtitle": "Operating income as a share of revenue, fiscal 2019 to 2025",
            "source": FILINGS,
            "note": ["Richemont's fiscal year ends in March and is shown as the calendar year it mostly falls in."],
            "tabs": [
                tab("Luxury", "line", years, [{"name": luxury_names[t], "data": margins[t]} for t in luxury_names], "percent"),
                tab("Apparel and sportswear", "line", years, [{"name": apparel_names[t], "data": margins[t]} for t in apparel_names], "percent"),
            ],
        },
        "gemfd-lux-value": {
            "type": "scatter",
            "title": "EV/EBITDA against operating margin",
            "subtitle": "Europe's large luxury and apparel companies, fiscal 2025",
            "source": BOTH,
            "xname": "Operating margin",
            "yname": "EV/EBITDA",
            "xformat": "percent",
            "yformat": "multiple",
            "highlight": list(names).index("KER.PA"),
            "points": [{"name": name, "x": round(margin[t], 4), "y": round(ev_2025[t], 2), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
        "gemfd-lux-market": {
            "type": "tabs",
            "title": "Share prices of luxury and apparel companies",
            "subtitle": "Total return with dividends and the largest fall from a peak, end of 2021 to 10 December 2026, in each listing's currency",
            "source": PRICES,
            "tabs": [
                tab("Total return", "bar", x_return, [{"name": "Total return since the end of 2021", "data": y_return}], "percent"),
                tab("Worst fall", "bar", x_fall, [{"name": "Maximum drawdown since January 2022", "data": y_fall}], "percent"),
            ],
        },
        "gemfd-lux-multiple": {
            "type": "bar",
            "title": "EV/EBITDA of luxury and apparel companies",
            "subtitle": "Enterprise value divided by EBITDA at the end of fiscal 2021 and 2025",
            "source": BOTH,
            "x": [names[t] for t in luxury_names],
            "series": [
                {"name": "2021", "data": [round(ev_2021[t], 2) for t in luxury_names]},
                {"name": "2025", "data": [round(ev_2025[t], 2) for t in luxury_names]},
            ],
            "format": "multiple",
        },
    }


async def income() -> dict:
    us = "PCX, NGM, NMS, BTS, NYQ"
    dividend = await find("etfs", query="dividend", currency="USD", exchange=us, limit=1)
    covered = await find("etfs", query="covered call", currency="USD", exchange=us, limit=1)
    premium = await find("etfs", query="premium income", currency="USD", exchange=us, limit=1)
    names = {
        "SCHD": "SCHD",
        "VYM": "VYM",
        "HDV": "HDV",
        "JEPI": "JEPI",
        "XYLD": "XYLD",
        "QYLD": "QYLD",
        "SPY": "S&P 500 (SPY)",
    }
    prices = await monthly_growth(list(names), "2021-12-01")
    closes = await ask("market_data", tickers=",".join(names), indicator="get_historical_data", start_date="2021-12-01", period="monthly", show_columns="Close", limit=0)
    columns = closes["columns"]
    price = {t: closes["rows"][-1][columns.index(t)] / closes["rows"][0][columns.index(t)] - 1 for t in names}
    total = final(prices, names)
    yearly = await yearly_returns(list(names), "2021-12-01")
    calendar_years = ["2022", "2023", "2024", "2025", "2026"]
    FACTS["income"] = {
        "found": {"dividend": dividend["total"], "covered call": covered["total"], "premium income": premium["total"]},
        "price": {t: round(price[t], 4) for t in names},
        "total": {t: round(total[t], 4) for t in names},
        "yearly": {t: {y: round(yearly[t][y], 4) for y in calendar_years} for t in names},
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    order = sorted(names, key=lambda t: total[t], reverse=True)
    picked = {"HDV": "HDV", "SCHD": "SCHD", "JEPI": "JEPI", "QYLD": "QYLD", "SPY": "S&P 500 (SPY)"}
    return {
        "gemfd-income-growth": {
            "type": "line",
            "title": "Dividend and covered call ETFs and the S&P 500",
            "subtitle": "Value of 100 invested at the end of 2021, month ends to 10 December 2026, distributions reinvested, US dollars",
            "source": PRICES,
            "note": ["SCHD, VYM and HDV hold high-dividend shares. JEPI, XYLD and QYLD sell call options on their shares (JEPI through notes that do so) and pay out the premium."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gemfd-income-split": {
            "type": "bar",
            "title": "Price return and total return",
            "subtitle": "End of 2021 to 10 December 2026, US dollars",
            "source": PRICES,
            "note": ["The price return leaves the distributions out; the total return reinvests them. The gap between the two is roughly what the fund paid out."],
            "x": [names[t] for t in order],
            "series": [
                {"name": "Price return", "data": [round(price[t], 4) for t in order]},
                {"name": "Total return", "data": [round(total[t], 4) for t in order]},
            ],
            "format": "percent",
        },
        "gemfd-income-years": {
            "type": "bar",
            "title": "Calendar-year returns",
            "subtitle": "Total return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": name, "data": [round(yearly[t][y], 4) for y in calendar_years]} for t, name in picked.items()],
            "format": "percent",
        },
    }


async def novo() -> dict:
    cusip = await find("search_instruments", query="670100205")
    home = await find("search_instruments", query="Novo Nordisk", limit=50)
    lilly = await find("search_instruments", query="Eli Lilly", limit=50)
    assert "NVO" in {row["symbol"] for row in cusip["rows"]}
    assert "NOVO-B.CO" not in {row["symbol"] for row in cusip["rows"]}
    assert "NOVO-B.CO" in {row["symbol"] for row in home["rows"]}
    assert "LLY" in {row["symbol"] for row in lilly["rows"]}
    names = {"NVO": "Novo Nordisk (NVO, New York)", "NOVO-B.CO": "Novo Nordisk (Copenhagen)", "LLY": "Eli Lilly"}
    companies = {"NVO": "Novo Nordisk", "LLY": "Eli Lilly"}
    years = ["2019", "2020", "2021", "2022", "2023", "2024", "2025"]
    prices = await monthly_growth(list(names), "2022-12-01")
    fall = await ask("risk", tickers=",".join(names), indicator="get_maximum_drawdown", start_date="2023-01-01", period="all")
    statement = await ask("market_data", tickers="NVO,LLY", indicator="get_income_statement", show_columns="Revenue", start_date="2019-01-01")
    profit = await ask("profitability", tickers="NVO,LLY", indicator="get_operating_margin", start_date="2019-01-01")
    earnings = await ask("valuation", tickers="NVO,LLY", indicator="get_price_to_earnings_ratio", start_date="2021-01-01")
    revenue = by_ticker(statement, years, 0)
    margins = by_ticker(profit, years)
    pe_years = ["2021", "2022", "2023", "2024", "2025"]
    pe = by_ticker(earnings, pe_years, 2)
    total, drawdown = final(prices, names), one_row(fall)
    peak = max(prices["rows"], key=lambda row: row[1])
    FACTS["novo"] = {
        "cusip_listings": {row["symbol"]: row["exchange"] for row in cusip["rows"]},
        "home_matches": home["total"],
        "total": {t: round(v, 4) for t, v in total.items()},
        "drawdown": {t: round(v, 4) for t, v in drawdown.items()},
        "nvo_peak_month": peak[0],
        "revenue_bn": {t: [round(v / 1e9, 1) for v in revenue[t]] for t in companies},
        "margins": margins,
        "pe": pe,
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    return {
        "gemfd-novo-growth": {
            "type": "line",
            "title": "Novo Nordisk and Eli Lilly",
            "subtitle": "Value of 100 invested at the end of 2022, month ends to 10 December 2026, dividends included, in each listing's currency",
            "source": PRICES,
            "note": ["NVO is the American depositary receipt in New York, in US dollars; the Copenhagen line is the B share in Danish kroner."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gemfd-novo-business": {
            "type": "tabs",
            "title": "Revenue and operating margin",
            "subtitle": "Fiscal 2019 to 2025, Novo Nordisk converted to US dollars",
            "source": FILINGS,
            "tabs": [
                tab("Revenue", "bar", years, [{"name": name, "data": [round(v / 1e9, 2) for v in revenue[t]]} for t, name in companies.items()], "billions"),
                tab("Operating margin", "line", years, [{"name": name, "data": margins[t]} for t, name in companies.items()], "percent"),
            ],
        },
        "gemfd-novo-pe": {
            "type": "bar",
            "title": "Price to earnings",
            "subtitle": "Share price divided by earnings per share at the end of fiscal 2021 to 2025",
            "source": BOTH,
            "x": pe_years,
            "series": [{"name": name, "data": pe[t]} for t, name in companies.items()],
            "format": "multiple",
        },
    }


async def countries() -> dict:
    us = "PCX, NGM, NMS, BTS, NYQ"
    search = await find("etfs", query="iShares MSCI", currency="USD", exchange=us, limit=200, show_columns="name,category")
    names = {
        "EWT": "Taiwan",
        "EWC": "Canada",
        "EWU": "United Kingdom",
        "EWW": "Mexico",
        "EWY": "South Korea",
        "EWL": "Switzerland",
        "EWQ": "France",
        "EWJ": "Japan",
        "EWG": "Germany",
        "EWA": "Australia",
        "INDA": "India",
        "EWZ": "Brazil",
        "MCHI": "China",
        "SPY": "United States (SPY)",
    }
    found = {row["symbol"]: row["name"] for row in search["rows"]}
    assert set(names) - {"SPY"} <= set(found), set(names) - set(found)
    prices = await monthly_growth(list(names), "2020-12-01")
    fall = await ask("risk", tickers=",".join(names), indicator="get_maximum_drawdown", start_date="2021-01-01", period="all")
    matrix_names = {"SPY": "United States", "EWJ": "Japan", "EWG": "Germany", "EWU": "United Kingdom", "EWT": "Taiwan", "EWY": "South Korea", "INDA": "India", "MCHI": "China", "EWZ": "Brazil"}
    corr = await ask("performance", tickers=",".join(matrix_names), indicator="get_correlation_matrix", start_date="2021-01-01", period="weekly")
    total, drawdown = final(prices, names), one_row(fall)
    rows = {row[0]: dict(zip(corr["columns"][1:], row[1:])) for row in corr["rows"]}
    FACTS["countries"] = {
        "found": search["total"],
        "single_country_named": {t: found[t] for t in names if t in found},
        "total": {names[t]: round(total[t], 4) for t in names},
        "drawdown": {names[t]: round(drawdown[t], 4) for t in names},
        "corr_with_spy": {matrix_names[t]: round(rows["SPY"][t], 3) for t in matrix_names},
        "base": prices["rows"][0][0],
    }
    x_return, y_return = ranked(total, names)
    label = {"EWU": "left", "EWW": "bottom", "EWL": "left", "EWQ": "bottom", "EWA": "left", "EWG": "bottom", "EWC": "top"}
    short = list(matrix_names.values())
    return {
        "gemfd-country-return": {
            "type": "bar",
            "title": "iShares single-country ETFs and the S&P 500",
            "subtitle": "Total return with distributions, end of 2020 to 10 December 2026, US dollars",
            "source": PRICES,
            "note": ["Each country is the iShares MSCI ETF listed in New York for it (EWT for Taiwan, INDA for India, MCHI for China and so on), and the United States is SPY."],
            "x": x_return,
            "series": [{"name": "Total return since the end of 2020", "data": y_return}],
            "format": "percent",
        },
        "gemfd-country-risk": {
            "type": "scatter",
            "title": "Total return against the largest fall",
            "subtitle": "End of 2020 to 10 December 2026, US dollars",
            "source": PRICES,
            "xname": "Maximum drawdown",
            "yname": "Total return",
            "xformat": "percent",
            "yformat": "percent",
            "highlight": list(names).index("SPY"),
            "points": [{"name": name.replace(" (SPY)", ""), "x": round(drawdown[t], 4), "y": round(total[t], 4), **({"pos": label[t]} if t in label else {})} for t, name in names.items()],
        },
        "gemfd-country-corr": {
            "type": "heatmap",
            "title": "Correlation of weekly returns",
            "subtitle": "Nine country funds, January 2021 to 10 December 2026, US dollars",
            "source": PRICES,
            "x": short,
            "y": short,
            "format": "ratio",
            "values": [[round(rows[a][b], 2) for b in matrix_names] for a in matrix_names],
        },
    }


async def small_caps() -> dict:
    russell = await find("indices", query="Russell 2000", limit=5)
    sp600 = await find("indices", query="S&P SmallCap 600", limit=5)
    funds = await find("etfs", query="iShares", category="Small Cap", currency="USD", exchange="PCX, NGM, NMS, BTS, NYQ", limit=100)
    fund_symbols = {row["symbol"] for row in funds["rows"]}
    assert {"IWM", "IJR"} <= fund_symbols, fund_symbols
    assert "^RUT" in {row["symbol"] for row in russell["rows"]}
    names = {"^GSPC": "S&P 500", "^SP600": "S&P SmallCap 600", "^RUT": "Russell 2000", "IJR": "IJR (S&P 600 fund)", "IWM": "IWM (Russell 2000 fund)"}
    prices = await monthly_growth(list(names), "2015-12-01")
    yearly = await yearly_returns(["^SP600", "^RUT", "^GSPC"], "2015-12-01")
    calendar_years = [str(y) for y in range(2016, 2027)]
    total = final(prices, names)
    gap = [round(yearly["^SP600"][y] - yearly["^RUT"][y], 4) for y in calendar_years]
    FACTS["small"] = {
        "found": {"Russell 2000": russell["total"], "S&P SmallCap 600": sp600["total"], "iShares small cap funds": funds["total"]},
        "total": {names[t]: round(v, 4) for t, v in total.items()},
        "yearly": {names[t]: {y: round(yearly[t][y], 4) for y in calendar_years} for t in yearly},
        "gap": dict(zip(calendar_years, gap)),
        "base": prices["rows"][0][0],
    }
    x, series = growth(prices, names)
    return {
        "gemfd-small-growth": {
            "type": "line",
            "title": "Two small-cap indices, their funds and the S&P 500",
            "subtitle": "Value of 100 invested at the end of 2015, month ends to 10 December 2026, US dollars",
            "source": PRICES,
            "note": ["The three indices leave dividends out. IJR and IWM, the iShares funds that follow the S&P SmallCap 600 and the Russell 2000, include them."],
            "x": x,
            "format": "number",
            "series": series,
        },
        "gemfd-small-years": {
            "type": "bar",
            "title": "Calendar-year returns",
            "subtitle": "Price return per calendar year, US dollars, 2026 to 10 December",
            "source": PRICES,
            "x": calendar_years,
            "series": [{"name": names[t], "data": [round(yearly[t][y], 4) for y in calendar_years]} for t in ("^SP600", "^RUT", "^GSPC")],
            "format": "percent",
        },
    }


async def main() -> None:
    charts: dict = {}
    for dashboard in (trading_houses, luxury, income, novo, countries, small_caps):
        charts.update(await dashboard())
        print(f"{dashboard.__name__}: done", flush=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(charts)} charts written to {OUTPUT}")
    if "--facts" in sys.argv:
        print(json.dumps(FACTS, indent=1, ensure_ascii=False))


asyncio.run(main())
