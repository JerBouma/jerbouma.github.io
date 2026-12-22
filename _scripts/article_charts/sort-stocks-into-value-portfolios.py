"""The charts of /articles/sort-stocks-into-value-portfolios.

Writes assets/data/article-charts/sort-stocks-into-value-portfolios.json and nothing else.
Each chart is the output of the valuation calls shown in the article, fetched through the Finance
Toolkit MCP server in-process (the same toolkit.ratios methods the Python code in the article calls).
Needs FINANCIAL_MODELING_PREP_API_KEY in the environment.

The sorts run from January 2016 to December 2025, so the returns cover February 2016 to December 2025.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sort-stocks-into-value-portfolios.py
"""

import asyncio
import json
import logging
import warnings
from collections import defaultdict
from pathlib import Path

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit.mcp_server.mcp_controller import mcp  # noqa: E402

SLUG = "sort-stocks-into-value-portfolios"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

# The 30 companies of the Dow Jones Industrial Average at the end of 2025, and as it stood on
# 1 January 2016 (United Technologies is RTX after its 2020 merger with Raytheon).
DOW_2025 = ("AAPL,AMGN,AMZN,AXP,BA,CAT,CRM,CSCO,CVX,DIS,GS,HD,HON,IBM,JNJ,JPM,KO,MCD,MMM,MRK,MSFT,NKE,NVDA,PG,"
            "SHW,TRV,UNH,V,VZ,WMT")
DOW_2016 = ("AAPL,AXP,BA,CAT,CSCO,CVX,DD,DIS,GE,GS,HD,IBM,INTC,JNJ,JPM,KO,MCD,MMM,MRK,MSFT,NKE,PFE,PG,TRV,UNH,"
            "RTX,V,VZ,WMT,XOM")
RANGE = {"start_date": "2016-01-01", "end_date": "2025-12-31", "benchmark_ticker": "None", "point_in_time": True}
SOURCE = ("Company filings and daily prices via FinancialModelingPrep, monthly returns February 2016 to "
          "December 2025, data to 31 December 2025")
GROUPS = ["Cheapest fifth", "Second", "Middle", "Fourth", "Most expensive fifth"]


async def ask(tool: str, **arguments) -> dict:
    """One tool call on the server, with the JSON answer as a dictionary."""
    result = await mcp.call_tool(tool, arguments)
    blocks = getattr(result, "content", None) or (result[0] if isinstance(result, tuple) else result)
    return json.loads("".join(getattr(block, "text", "") for block in blocks))


async def portfolios(tickers: str = DOW_2016, **arguments) -> dict:
    return await ask("valuation", indicator="get_factor_portfolios", tickers=tickers, **{**RANGE, **arguments})


def r4(value):
    return None if value is None else round(value, 4) + 0.0


def compound(answer: dict) -> tuple[dict, dict]:
    """The return per year of each column compounded over the whole period, and per calendar year."""
    columns = answer["columns"][1:]
    total = [1.0] * len(columns)
    years = defaultdict(lambda: [1.0] * len(columns))
    for row in answer["rows"]:
        for i, value in enumerate(row[1:]):
            total[i] *= 1 + value
            years[str(row[0])[:4]][i] *= 1 + value
    months = len(answer["rows"])
    per_year = {c: total[i] ** (12 / months) - 1 for i, c in enumerate(columns)}
    calendar = {y: {c: v[i] - 1 for i, c in enumerate(columns)} for y, v in years.items()}
    return per_year, calendar


async def sorts() -> tuple[dict, dict, dict]:
    """Returns per fifth on P/E and on P/B, and per calendar year for the cheapest and most expensive."""
    pe = await portfolios(metric="get_price_to_earnings_ratio", limit=0)
    pb = await portfolios(metric="get_price_to_book_ratio", limit=0)
    pe_year, pe_calendar = compound(pe)
    pb_year, _ = compound(pb)
    quantiles = [f"Quantile {i}" for i in range(1, 6)]
    tabs = []
    for label, metric, values in (("P/E", "price-to-earnings ratio", pe_year), ("P/B", "price-to-book ratio", pb_year)):
        tabs.append({
            "type": "bar",
            "label": label,
            "title": f"Return of five groups sorted on the {metric}",
            "x": GROUPS,
            "series": [{"name": "Return per year", "data": [r4(values[q]) for q in quantiles]}],
            "format": "percent",
        })
    by_group = {
        "type": "tabs",
        "title": "Return of five groups sorted on a valuation ratio",
        "subtitle": "Return per year of each fifth of the Dow 30, equally weighted, sorted again every month, "
                    "February 2016 to December 2025",
        "source": SOURCE,
        "note": [
            "At the end of every month the 30 companies of the Dow Jones Industrial Average as it stood in January "
            "2016 are sorted on the ratio into five groups of six, held for a month with equal weights and sorted "
            "again. The return per year is the monthly returns compounded over the 119 months.",
            "The ratios use the price at the end of each month and the latest annual statements that had been "
            "filed by then. A company with a loss has a negative P/E and lands in the cheapest group.",
        ],
        "tabs": tabs,
    }
    years = sorted(pe_calendar)
    by_year = {
        "type": "bar",
        "title": "Return of the cheapest and the most expensive fifth by P/E",
        "subtitle": "Return per calendar year of each group of six Dow 30 companies, equally weighted, sorted again "
                    "every month, 2016 (from February) to 2025",
        "source": SOURCE,
        "x": years,
        "format": "percent",
        "series": [
            {"name": "Cheapest fifth", "data": [r4(pe_calendar[y]["Quantile 1"]) for y in years]},
            {"name": "Most expensive fifth", "data": [r4(pe_calendar[y]["Quantile 5"]) for y in years]},
        ],
        "markers": [{"x": "2020", "label": "Pandemic"}, {"x": "2022", "label": "Rate rises"}],
    }
    check = {
        "pe per year": {q: round(pe_year[q], 4) for q in pe_year},
        "pb per year": {q: round(pb_year[q], 4) for q in pb_year},
        "pe calendar Q1/Q5/TMB": {y: [round(pe_calendar[y][c], 3) for c in ("Quantile 1", "Quantile 5", "Top Minus Bottom")]
                                  for y in years},
        "months": len(pe["rows"]),
        "first month": pe["rows"][0][0],
    }
    return by_group, by_year, check


async def chance() -> tuple[dict, dict]:
    """The most expensive minus the cheapest fifth with its 95% interval, under several ways of sorting."""
    variants = [
        ("P/E, monthly, equal weights", {}),
        ("P/E, value weights", {"weighting": "value"}),
        ("P/E, held a year", {"holding_period": 12}),
        ("P/B, monthly, equal weights", {"metric": "get_price_to_book_ratio"}),
    ]
    names, coef, low, high, p, check = [], [], [], [], [], {}
    for name, arguments in variants:
        answer = await portfolios(detail="statistics", **arguments)
        cols = answer["columns"]
        rows = {row[0]: row for row in answer["rows"]}
        spread = rows["Top Minus Bottom"]
        mean, se = spread[cols.index("Mean Return")], spread[cols.index("Newey-West Standard Error")]
        names.append(name)
        coef.append(round(mean * 1200, 2))
        low.append(round((mean - 1.96 * se) * 1200, 2))
        high.append(round((mean + 1.96 * se) * 1200, 2))
        p.append(round(spread[cols.index("P-Value")], 4))
        check[name] = {"t": spread[cols.index("t-Statistic")], "p": spread[cols.index("P-Value")],
                       "sharpe": spread[cols.index("Sharpe Ratio")],
                       "turnover": {r: rows[r][cols.index("Mean Turnover")] for r in ("Quantile 1", "Quantile 5")}}
    mono = await portfolios(detail="monotonicity")
    check["monotonicity"] = mono["rows"]
    chart = {
        "type": "coef",
        "title": "The most expensive minus the cheapest fifth",
        "subtitle": "Average return per year of the most expensive fifth of the Dow 30 minus the cheapest, in "
                    "percentage points, with its 95% interval, February 2016 to December 2025",
        "source": SOURCE,
        "x": names,
        "coef": coef,
        "low": low,
        "high": high,
        "p": p,
        "note": [
            "The average monthly difference in return times twelve. The interval uses Newey-West standard errors, "
            "which allow for returns that are related from one month to the next. A grey bar does not differ "
            f"from zero at the 5% level: the t-statistic of the first is {check[names[0]]['t']:.1f}.",
            "Value weights weigh each company by its market value at the end of the month before. Held a year "
            "sorts once a year instead of every month. All four use only the annual statements filed by "
            "each date.",
        ],
    }
    return chart, check


async def ratios() -> tuple[dict, dict]:
    """The information coefficient a year ahead of the valuation ratios."""
    answer = await ask("valuation", indicator="get_factor_analysis", tickers=DOW_2016, limit=0, **RANGE)
    cols = answer["columns"]
    labels = {
        "get_price_to_book_ratio": "Price to book",
        "get_price_to_free_cash_flow_ratio": "Price to free cash flow",
        "get_price_to_earnings_ratio": "Price to earnings",
        "get_price_to_sales_ratio": "Price to sales",
        "get_ev_to_ebitda_ratio": "EV to EBITDA",
        "get_earnings_yield": "Earnings yield",
        "get_dividend_yield": "Dividend yield",
        "get_dividend_payout_ratio": "Dividend payout ratio",
    }
    found = {row[0]: row for row in answer["rows"] if row[1] == "12 Months" and row[0] in labels}
    order = sorted(labels, key=lambda m: -found[m][cols.index("Mean IC")])
    chart = {
        "type": "hbar",
        "title": "How well each ratio ranked the next year's returns",
        "subtitle": "Average rank correlation between a ratio at the end of a month and the return over the next "
                    "twelve months, Dow 30, January 2016 to December 2025",
        "source": SOURCE,
        "x": [labels[m] for m in order],
        "series": [{"name": "Information coefficient", "data": [round(found[m][cols.index("Mean IC")], 3) for m in order]}],
        "format": "ratio",
        "note": [
            "The information coefficient is the rank correlation, across the 30 companies, between a ratio and the "
            "return that follows. Above zero means the companies with a high value went on to return more, below "
            "zero that those with a low value did. 1 would be a perfect ranking.",
            "Each value is the average over the months from January 2016, with returns that run to December 2025. "
            "The twelve-month windows overlap, so neighbouring months share most of their returns.",
        ],
    }
    check = {labels[m]: {"IC": found[m][cols.index("Mean IC")], "p": found[m][cols.index("P-Value")],
                         "positive share": found[m][cols.index("Positive Share")],
                         "obs": found[m][cols.index("Observations")]} for m in order}
    return chart, check


async def traps() -> dict:
    """The sensitivity checks of the last section: the Dow of 2025, sorting on the earnings yield, and the
    sorts without point_in_time."""
    pe_2025 = await portfolios(tickers=DOW_2025, limit=0)
    stats_2025 = await portfolios(tickers=DOW_2025, detail="statistics")
    stats_hindsight = await portfolios(detail="statistics", point_in_time=False)
    ey = await portfolios(metric="get_earnings_yield", limit=0)
    ey_stats = await portfolios(metric="get_earnings_yield", detail="statistics")
    weights = await portfolios(detail="weights", start_date="2024-12-01", end_date="2025-03-31")
    year_2025, _ = compound(pe_2025)
    year_ey, _ = compound(ey)
    cols = weights["columns"]
    cheapest = defaultdict(list)
    for row in weights["rows"]:
        if row[cols.index("Quantile 1")]:
            cheapest[row[0]].append(row[1])
    return {
        "Dow 2025 per year": {q: round(v, 4) for q, v in year_2025.items()},
        "Dow 2025 stats": stats_2025["rows"],
        "without point in time": stats_hindsight["rows"],
        "earnings yield per year": {q: round(v, 4) for q, v in year_ey.items()},
        "earnings yield stats": ey_stats["rows"],
        "cheapest P/E fifth early 2025": dict(cheapest),
    }


async def main() -> None:
    charts, checks = {}, {}
    charts["vsort-groups"], charts["vsort-years"], checks["sorts"] = await sorts()
    charts["vsort-chance"], checks["chance"] = await chance()
    charts["vsort-ratios"], checks["ratios"] = await ratios()
    checks["traps"] = await traps()
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print(json.dumps(checks, indent=1, default=str))


if __name__ == "__main__":
    asyncio.run(main())
