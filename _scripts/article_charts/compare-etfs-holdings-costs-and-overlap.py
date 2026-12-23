"""The charts of /articles/compare-etfs-holdings-costs-and-overlap.

Writes assets/data/article-charts/compare-etfs-holdings-costs-and-overlap.json and nothing else.
Each chart is the output of the etf calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same toolkit.etf methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

The tracking runs to 31 December 2025. The holdings, profiles and sector weights are the latest
Financial Modeling Prep publishes, so rerunning the script moves them to that day's positions.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/compare-etfs-holdings-costs-and-overlap.py
"""

import asyncio
import json
import logging
import os
import re
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "compare-etfs-holdings-costs-and-overlap"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

HOLDINGS_DATE = "December 2026"
HOLDINGS_SOURCE = "Fund holdings via FinancialModelingPrep, as published on 22 December 2026"
SECTOR_SOURCE = "Sector weightings via FinancialModelingPrep and Yahoo Finance, retrieved on 23 December 2026"
TRACKING_SOURCE = "Daily prices of SPY, IVV, VOO and the S&P 500 Total Return index via FinancialModelingPrep, data to 31 December 2025"

API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

NAMES = {"SPY": "SPY (SPDR)", "IVV": "IVV (iShares)", "VOO": "VOO (Vanguard)"}


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def r4(value):
    return None if value is None else round(value, 4) + 0.0


# Short company names for the chart labels; the holdings give some in capitals.
SHORT = {"APPLE INC": "Apple", "NVIDIA CORP": "Nvidia", "MICROSOFT CORP": "Microsoft", "ALPHABET INC": "Alphabet",
         "AMAZON.COM INC": "Amazon", "BROADCOM INC": "Broadcom", "META PLATFORMS INC": "Meta Platforms",
         "TESLA INC": "Tesla", "ELI LILLY & CO": "Eli Lilly", "BERKSHIRE HATHAWAY INC": "Berkshire Hathaway",
         "PROCTER & GAMBLE": "Procter & Gamble", "TEXAS INSTRUMENT": "Texas Instruments", "AMGEN": "Amgen",
         "COCA-COLA": "Coca-Cola", "HOME DEPOT INC": "Home Depot", "QUALCOMM": "Qualcomm", "PEPSICO": "PepsiCo",
         "VERIZON COMMUNICATIONS INC": "Verizon", "ABBOTT LABORATORIES": "Abbott Laboratories",
         "CHEVRON": "Chevron"}


def short(name: str) -> str:
    return SHORT.get(name.upper(), name)


async def costs() -> tuple[dict, dict]:
    """Expense ratio from the profile, tracking difference per year and over ten years."""
    profile = await ask("etf", indicator="get_profile", tickers="SPY,IVV,VOO", benchmark_ticker="None")
    rows = {row[0]: row[1:] for row in profile["rows"]}
    funds = profile["columns"][1:]
    yearly = await ask("etf", indicator="get_tracking", tickers="SPY,IVV,VOO", benchmark_ticker="^SP500TR",
                       start_date="2016-01-01", end_date="2025-12-31", yearly=True)
    total = await ask("etf", indicator="get_tracking", tickers="SPY,IVV,VOO", benchmark_ticker="^SP500TR",
                      start_date="2016-01-01", end_date="2025-12-31", period="monthly")
    years = [str(row[0]) for row in yearly["rows"]]
    columns = yearly["columns"]
    chart = {
        "type": "bar",
        "title": "Return against the index, three S&P 500 ETFs",
        "subtitle": "Return of each fund minus the S&P 500 with dividends, per calendar year, 2016 to 2025",
        "source": TRACKING_SOURCE,
        "x": years,
        "format": "percent",
        "decimals": 2,
        "series": [{"name": NAMES[t], "data": [r4(row[columns.index(t)]) for row in yearly["rows"]]}
                   for t in ("SPY", "IVV", "VOO")],
        "note": [
            "The benchmark is the S&P 500 Total Return index (^SP500TR), which reinvests dividends and has no costs. "
            "Each fund's return includes its distributions.",
            "Over the ten years together, measured on monthly returns, SPY trailed the index by 0.10% a year and "
            "IVV and VOO by 0.03%. Their expense ratios are about 0.09%, 0.03% and 0.03%.",
            "Single years move with the timing of dividends and of the last trade of the day, so a fund can be ahead "
            "of the index in one year and behind it in the next.",
        ],
    }
    tcols = total["columns"]
    trows = {row[0]: row[1:] for row in total["rows"]}
    check = {
        "expense ratio": dict(zip(funds, rows["Expense Ratio"])),
        "assets": dict(zip(funds, rows["Assets Under Management"])),
        "holdings count": dict(zip(funds, rows["Holdings Count"])),
        "tracking difference 2016-2025": dict(zip(tcols[1:], trows["Tracking Difference"])),
        "tracking error monthly": dict(zip(tcols[1:], trows["Tracking Error"])),
    }
    return chart, check


# Lines that are not companies: total return swaps (TRS:), futures, cash and collateral, and
# contingent value rights. The provider lists them as holdings, so they are left out of the counts.
NON_COMPANY = re.compile(r"^TRS:|Synthetic Cash|(?<=[\s-])CVR\b|CVR$|Dec26|MAR 27|FDec26|^SL[A-Z]{2,}\d{4}$|^MKTLIQ|US Dollar",
                         re.IGNORECASE)


def companies(toolkit: Toolkit, merged: bool) -> pd.DataFrame:
    """The holdings of the funds without the lines that are not companies, indexed by ticker."""
    holdings = toolkit.etf.get_holdings(merge_share_classes=merged).reset_index(level=1, drop=True)
    not_company = ~holdings["Security"].astype(bool) | holdings["Name"].astype(str).str.contains(NON_COMPANY, regex=True)
    return holdings[~not_company]


def concentration(lines: pd.DataFrame, fund: str) -> dict:
    """Number of companies, weight of the ten largest and effective number, from the weights as published."""
    weights = lines.loc[fund, "Weight"]
    return {
        "companies": int(len(weights)),
        "top 10": round(float(weights.nlargest(10).sum()), 4),
        "effective": round(float(1 / (weights ** 2).sum()), 2),
    }


async def holdings() -> tuple[dict, dict]:
    """The ten largest holdings, with share classes merged, and the concentration measures."""
    funds = ("VOO", "VTI", "SCHD")
    toolkit = Toolkit(list(funds), api_key=API_KEY, progress_bar=False)
    merged = companies(toolkit, merged=True)
    unmerged = companies(toolkit, merged=False)
    tabs = []
    for fund in funds:
        rows = merged.loc[fund].nlargest(10, "Weight")
        tabs.append({
            "type": "hbar",
            "label": fund,
            "title": f"The ten largest holdings of {fund}",
            "x": [short(name) for name in rows["Name"]],
            "series": [{"name": "Weight in the fund", "data": [r4(w) for w in rows["Weight"]]}],
            "format": "percent",
        })
    chart = {
        "type": "tabs",
        "title": "The ten largest holdings",
        "subtitle": f"Weight of each company in the fund, share classes together, {HOLDINGS_DATE}",
        "source": HOLDINGS_SOURCE,
        "note": [
            "Share classes of one company count as one holding: Alphabet is its A shares (GOOGL) and C shares (GOOG) "
            "together, matched on the issuer code of their CUSIP.",
            "Futures, cash, collateral, total return swaps and contingent value rights (CVRs) are left out of the "
            "holdings and the counts. The weights are the fund's own, so the companies of a fund can add up to less than 100%.",
            "VOO and VTI are Vanguard's S&P 500 and total US stock market funds, SCHD is Schwab's US Dividend "
            "Equity fund.",
        ],
        "tabs": tabs,
    }
    check = {
        "companies": {f: concentration(merged, f) for f in funds},
        "companies unmerged": {f: concentration(unmerged, f) for f in funds},
        "updated": sorted(set(merged["Updated At"].astype(str))),
    }
    return chart, check


async def sectors() -> tuple[dict, dict]:
    funds = ("VOO", "QQQ", "SCHD")
    answer = await ask("etf", indicator="get_sector_weightings", tickers=",".join(funds), benchmark_ticker="None")
    cols = answer["columns"]
    rows = [r for r in answer["rows"] if r[0] != "Cash & Others"]
    rows.sort(key=lambda r: -r[cols.index("VOO")])
    chart = {
        "type": "bar",
        "title": "Sector weights of three US stock ETFs",
        "subtitle": f"Share of each fund in each sector, {HOLDINGS_DATE}",
        "source": SECTOR_SOURCE,
        "x": [r[0] for r in rows],
        "format": "percent",
        "series": [{"name": f, "data": [r4(r[cols.index(f)]) for r in rows]} for f in funds],
        "note": [
            "The sectors are those of the data provider, eleven in all, with Alphabet and Meta under Communication "
            "Services and Amazon and Tesla under Consumer Cyclical.",
            "VOO follows the S&P 500, QQQ the Nasdaq-100 (the 100 largest non-financial companies on the Nasdaq) and "
            "SCHD the Dow Jones U.S. Dividend 100.",
        ],
    }
    check = {r[0]: dict(zip(cols[1:], r[1:])) for r in answer["rows"]}
    return chart, check


async def overlap() -> tuple[dict, dict]:
    funds = ["VOO", "VTI", "QQQ", "VUG", "SCHD"]
    answer = await ask("etf", indicator="get_overlap", tickers=",".join(funds), benchmark_ticker="None")
    cols = answer["columns"]
    found = {row[0]: row[1:] for row in answer["rows"]}
    values = [[round(found[a][cols.index(b) - 1], 2) for b in funds] for a in funds]
    chart = {
        "type": "heatmap",
        "title": "How much two ETFs hold of the same",
        "subtitle": f"Overlap of the holdings of every pair of funds, {HOLDINGS_DATE}",
        "source": HOLDINGS_SOURCE,
        "x": funds,
        "y": funds,
        "format": "ratio",
        "min": 0,
        "max": 1,
        "scale": "sequential",
        "values": values,
        "note": [
            "The overlap of two funds is the sum, over the holdings they share, of the smaller of the two weights: "
            "0.89 means 89% of the two portfolios is the same.",
            "VUG is Vanguard's US growth fund. Holdings are matched on their ISIN, so Alphabet's two share classes "
            "are two holdings in both funds.",
        ],
    }
    return chart, {a: dict(zip(funds, v)) for a, v in zip(funds, values)}


async def main() -> None:
    charts, checks = {}, {}
    for key, job in (("etfhow-costs", costs), ("etfhow-holdings", holdings), ("etfhow-sectors", sectors),
                     ("etfhow-overlap", overlap)):
        charts[key], checks[key] = await job()
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())
