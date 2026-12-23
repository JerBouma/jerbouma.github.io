"""The charts of /articles/check-portfolio-diversification.

Writes assets/data/article-charts/check-portfolio-diversification.json and nothing else.
Each chart is the output of the performance and portfolio calls behind the article's examples, fetched through
the Finance Toolkit MCP server in-process (the same toolkit.performance and toolkit.portfolio methods the Python
code in the article calls). Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/check-portfolio-diversification.py
"""

import asyncio
import itertools
import json
import logging
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "check-portfolio-diversification"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SIX = ["AAPL", "MSFT", "JPM", "XOM", "JNJ", "WMT"]
TECH = ["AAPL", "MSFT", "NVDA", "GOOGL", "AMZN"]
NAMES = {"AAPL": "Apple", "MSFT": "Microsoft", "JPM": "JPMorgan Chase", "XOM": "Exxon Mobil",
         "JNJ": "Johnson & Johnson", "WMT": "Walmart", "NVDA": "Nvidia", "GOOGL": "Alphabet", "AMZN": "Amazon",
         "SPY": "US shares", "AGG": "US bonds", "GLD": "Gold"}
FULL = {"start_date": "2016-01-01", "end_date": "2025-12-31"}
CALM = {"start_date": "2017-01-01", "end_date": "2019-12-31"}
CRASH = {"start_date": "2020-02-19", "end_date": "2020-03-23"}
SOURCE = "Prices adjusted for dividends via FinancialModelingPrep, data to 31 December 2025"
SIX_NOTE = ("The six stocks come from five different sectors: technology (Apple and Microsoft), banking (JPMorgan "
            "Chase), energy (Exxon Mobil), health care (Johnson & Johnson) and retail (Walmart).")
VOL_NOTE = ("Volatility is the standard deviation of the monthly returns, annualised. The portfolio holds equal "
            "weights, rebalanced every month, unless a weight is given.")


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


def matrix(answer: dict) -> dict[str, dict[str, float]]:
    columns = answer["columns"][1:]
    return {row[0]: dict(zip(columns, row[1:])) for row in answer["rows"]}


def average_pair(m: dict, tickers: list[str]) -> float:
    values = [m[a][b] for a, b in itertools.combinations(tickers, 2)]
    return sum(values) / len(values)


def rows(answer: dict) -> dict[str, dict[str, float]]:
    columns = answer["columns"]
    return {row[0]: dict(zip(columns[1:], row[1:])) for row in answer["rows"]}


def r4(value):
    return None if value is None else round(value, 4) + 0.0


def heatmap(m: dict, tickers: list[str], labels: dict[str, str], title: str, **extra) -> dict:
    keys = list(tickers)
    return {
        "type": "heatmap",
        "title": title,
        "x": [labels.get(k, k) for k in keys],
        "y": ["SPY (S&P 500)" if k == "Benchmark" else f"{k} ({NAMES[k]})" for k in keys],
        "digits": 2,
        "values": [[round(m[a][b], 2) + 0.0 for b in keys] for a in keys],
        **extra,
    }


async def risk(tickers: list[str], weights: dict | None = None) -> dict:
    arguments = {"indicator": "get_risk_contributions", "tickers": ",".join(tickers), "period": "monthly",
                 "benchmark_ticker": "None", **FULL}
    if weights:
        arguments["weights"] = weights
    return rows(await ask("portfolio", **arguments))


async def metrics(tickers: list[str], weights: dict | None = None, period: str = "monthly", dates=None) -> dict:
    arguments = {"indicator": "get_diversification_metrics", "tickers": ",".join(tickers), "period": period,
                 "benchmark_ticker": "None", **(dates or FULL)}
    if weights:
        arguments["weights"] = weights
    answer = await ask("portfolio", **arguments)
    return {row[0]: row[1] for row in answer["rows"]}


def weight_risk_tab(label: str, title: str, contributions: dict, tickers: list[str]) -> dict:
    return {
        "type": "bar",
        "label": label,
        "title": title,
        "x": [f"{NAMES[t]}" for t in tickers],
        "format": "percent",
        "series": [
            {"name": "Share of the money", "data": [r4(contributions[t]["Weight"]) for t in tickers]},
            {"name": "Share of the risk", "data": [r4(contributions[t]["Percentage Contribution"]) for t in tickers]},
        ],
    }


async def main() -> None:
    charts, checks = {}, {}

    # 1. The correlation matrix of six stocks and the S&P 500, monthly returns
    m = matrix(await ask("performance", indicator="get_correlation_matrix", tickers=",".join(SIX),
                         period="monthly", limit=0, **FULL))
    labels = {**{t: t for t in SIX}, "Benchmark": "SPY"}
    charts["diverhow-matrix"] = {
        **heatmap(m, SIX + ["Benchmark"], labels, "Correlation of six stocks and the S&P 500"),
        "subtitle": "Correlation of the monthly returns, January 2016 to December 2025",
        "source": SOURCE,
        "note": [
            SIX_NOTE + " SPY is the ETF that tracks the S&P 500.",
            "A correlation of 1 means two stocks always moved in the same direction by the same relative "
            "amount, 0 that their moves were unrelated. Each value uses the 120 monthly returns of 2016 to 2025.",
        ],
    }
    pairs = {f"{a}-{b}": m[a][b] for a, b in itertools.combinations(SIX, 2)}
    checks["six average pair"] = round(average_pair(m, SIX), 3)
    checks["six pairs sorted"] = sorted(pairs.items(), key=lambda kv: kv[1])
    checks["with SPY"] = {t: m[t]["Benchmark"] for t in SIX}

    # 2. How much calmer the portfolio is than its holdings: five tech stocks against six stocks from five sectors
    tech_risk, six_risk = await risk(TECH), await risk(SIX)
    tech_metrics, six_metrics = await metrics(TECH), await metrics(SIX)
    tech_matrix = matrix(await ask("performance", indicator="get_correlation_matrix", tickers=",".join(TECH),
                                   period="monthly", limit=0, benchmark_ticker="None", **FULL))
    average_volatility = {
        "tech": sum(tech_risk[t]["Weight"] * tech_risk[t]["Volatility"] for t in TECH),
        "six": sum(six_risk[t]["Weight"] * six_risk[t]["Volatility"] for t in SIX),
    }
    portfolio_volatility = {"tech": tech_risk["Total"]["Volatility"], "six": six_risk["Total"]["Volatility"]}
    groups = ["Five tech stocks", "Six sectors"]
    charts["diverhow-calmer"] = {
        "type": "tabs",
        "title": "Volatility of the holdings and of the portfolio",
        "subtitle": "Annualised volatility of the monthly returns, equal weights, 2016 to 2025",
        "source": SOURCE,
        "note": [
            "The five tech stocks are Apple, Microsoft, Nvidia, Alphabet and Amazon. " + SIX_NOTE,
            VOL_NOTE + " The average of the holdings is the volatility each stock had on its own, averaged with "
            "the portfolio weights.",
            "The diversification ratio is that average over the portfolio's volatility (Choueifaty and Coignard, "
            "2008): 1 when the holdings move as one, higher as they move less together.",
        ],
        "tabs": [
            {
                "type": "bar",
                "label": "Volatility",
                "title": "Volatility of the holdings and of the portfolio",
                "x": groups,
                "format": "percent",
                "series": [
                    {"name": "Average of the holdings", "data": [r4(average_volatility["tech"]),
                                                                 r4(average_volatility["six"])]},
                    {"name": "Portfolio", "data": [r4(portfolio_volatility["tech"]), r4(portfolio_volatility["six"])]},
                ],
            },
            {
                "type": "bar",
                "label": "Diversification ratio",
                "title": "Diversification ratio",
                "x": groups,
                "format": "ratio",
                "series": [{"name": "Diversification ratio",
                            "data": [r4(tech_metrics["Diversification Ratio"]),
                                     r4(six_metrics["Diversification Ratio"])]}],
            },
        ],
    }
    checks["average volatility"] = average_volatility
    checks["portfolio volatility"] = portfolio_volatility
    checks["tech metrics"], checks["six metrics"] = tech_metrics, six_metrics
    checks["tech average pair"] = round(average_pair(tech_matrix, TECH), 3)

    # 3. Which holding carries the risk
    charts["diverhow-risk"] = {
        "type": "tabs",
        "title": "Share of the money and share of the risk",
        "subtitle": "Weight and share of the portfolio's volatility per stock, equal weights, 2016 to 2025",
        "source": SOURCE,
        "note": [
            "The share of the risk is each stock's contribution to the portfolio's volatility: its weight, times "
            "its own volatility, times its correlation with the portfolio, over the portfolio's volatility "
            "(the Euler allocation). The shares add up to 100%.",
            VOL_NOTE,
        ],
        "tabs": [
            weight_risk_tab("Six sectors", "Share of the money and of the risk, six stocks", six_risk, SIX),
            weight_risk_tab("Five tech stocks", "Share of the money and of the risk, five tech stocks", tech_risk,
                            TECH),
        ],
    }
    checks["six risk"] = {t: (six_risk[t]["Percentage Contribution"], six_risk[t]["Volatility"]) for t in SIX}
    checks["tech risk"] = {t: (tech_risk[t]["Percentage Contribution"], tech_risk[t]["Volatility"]) for t in TECH}

    # 4. Shares, bonds and gold: 60/40 and equal thirds
    sixty = await risk(["SPY", "AGG"], {"SPY": 0.6, "AGG": 0.4})
    thirds = await risk(["SPY", "AGG", "GLD"])
    sixty_metrics = await metrics(["SPY", "AGG"], {"SPY": 0.6, "AGG": 0.4})
    thirds_metrics = await metrics(["SPY", "AGG", "GLD"])
    charts["diverhow-mix"] = {
        "type": "tabs",
        "title": "Share of the money and share of the risk",
        "subtitle": "Weight and share of the portfolio's volatility per ETF, monthly returns, 2016 to 2025",
        "source": SOURCE,
        "note": [
            "SPY tracks the S&P 500, AGG the US investment-grade bond market (Treasuries, mortgage-backed and "
            "corporate bonds) and GLD holds gold bullion.",
            f"Over 2016 to 2025 the volatility was {sixty['SPY']['Volatility'] * 100:.0f}% for SPY, "
            f"{sixty['AGG']['Volatility'] * 100:.0f}% for AGG and {thirds['GLD']['Volatility'] * 100:.0f}% for GLD. "
            + VOL_NOTE,
        ],
        "tabs": [
            weight_risk_tab("60/40", "Share of the money and of the risk, 60% shares and 40% bonds", sixty,
                            ["SPY", "AGG"]),
            weight_risk_tab("Thirds", "Share of the money and of the risk, a third each in shares, bonds and gold",
                            thirds, ["SPY", "AGG", "GLD"]),
        ],
    }
    checks["sixty"] = sixty
    checks["thirds"] = thirds
    checks["sixty metrics"], checks["thirds metrics"] = sixty_metrics, thirds_metrics

    # 5. Where it misleads: calm years against the crash of early 2020, and shares against bonds per year
    calm = matrix(await ask("portfolio", indicator="get_codependence_matrix", tickers=",".join(SIX), period="daily",
                            benchmark_ticker="None", **CALM))
    crash = matrix(await ask("portfolio", indicator="get_codependence_matrix", tickers=",".join(SIX), period="daily",
                             benchmark_ticker="None", **CRASH))
    calm_metrics = await metrics(SIX, period="daily", dates=CALM)
    crash_metrics = await metrics(SIX, period="daily", dates=CRASH)
    years = [str(y) for y in range(2016, 2026)]
    stock_bond = []
    for year in years:
        yearly = matrix(await ask("performance", indicator="get_correlation_matrix", tickers="SPY,AGG",
                                  period="weekly", limit=0, benchmark_ticker="None",
                                  start_date=f"{year}-01-01", end_date=f"{year}-12-31"))
        stock_bond.append(yearly["SPY"]["AGG"])
    own = {t: t for t in SIX}
    charts["diverhow-crash"] = {
        "type": "tabs",
        "title": "Correlation in calm years and in a crash",
        "subtitle": "Correlation of the daily returns of six stocks, and of weekly returns of shares and bonds",
        "source": SOURCE,
        "note": [
            SIX_NOTE,
            "The calm years are January 2017 to December 2019. The crash runs from the S&P 500's high of "
            "19 February 2020 to its low of 23 March 2020, 23 trading days, a short sample for a correlation.",
            "Shares and bonds are SPY and AGG, with the correlation of their weekly returns within each calendar "
            "year.",
        ],
        "tabs": [
            heatmap(calm, SIX, own, "Six stocks, 2017 to 2019", label="Calm years"),
            heatmap(crash, SIX, own, "Six stocks, 19 February to 23 March 2020", label="Crash of 2020"),
            {
                "type": "bar",
                "label": "Shares and bonds",
                "title": "Correlation of US shares and US bonds per year",
                "x": years,
                "format": "ratio",
                "series": [{"name": "SPY and AGG, weekly returns", "data": [r4(v) for v in stock_bond]}],
            },
        ],
    }
    checks["calm average pair"] = round(average_pair(calm, SIX), 3)
    checks["crash average pair"] = round(average_pair(crash, SIX), 3)
    checks["calm metrics"], checks["crash metrics"] = calm_metrics, crash_metrics
    checks["stock bond"] = dict(zip(years, stock_bond))

    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())
