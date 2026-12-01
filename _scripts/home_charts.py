"""Builds the data behind the Finance Toolkit charts on the homepage.

The homepage shows one chart per module. Most come from the Finance Toolkit
page (assets/data/financetoolkit-charts.json, _scripts/financetoolkit_charts.py);
the ones that show more than that page does are made here and written to
assets/data/home-charts.json:

- home-discovery: the semiconductor screen as a donut and the P/E of each sector
- home-options: the Greeks and the implied volatility of Nvidia's options
- home-econometrics: the real yield regression and the time-varying beta
- home-etf: the country weights of four funds as donuts and the overlap of six
- home-optimization: the efficient frontier with four portfolios and their weights

Run it after _scripts/financetoolkit_charts.py, with a Financial Modeling Prep
key in FINANCIAL_MODELING_PREP_KEY:

    python _scripts/home_charts.py
"""

import json
import logging
import os
import sys
import warnings
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
from financetoolkit import Discovery, Toolkit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from financetoolkit_charts import frontier_chart, line, panel, values  # noqa: E402

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

DATA = Path(__file__).resolve().parent.parent / "assets" / "data"
OUTPUT = DATA / "home-charts.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")


def usd(value: float) -> str:
    """A dollar amount in trillions or billions."""
    return f"${value / 1e12:.1f}T" if value >= 1e12 else f"${value / 1e9:.0f}B"


def donut(name: str, weights: pd.Series, smallest: float = 0.02, **extra) -> dict:
    """One donut: slices under `smallest` are joined as Other, the largest first."""
    weights = weights[weights > 0].sort_values(ascending=False)
    small = weights[weights < smallest]
    weights = weights[weights >= smallest]
    if small.sum() > 0:
        weights["Other"] = small.sum()
    return {"name": name, "labels": list(weights.index), "values": values(weights), **extra}


def short(country: str) -> str:
    """A country name short enough for the middle of a donut."""
    return {"United States": "US", "South Korea": "Korea", "United Kingdom": "UK"}.get(country, country)


def discovery_chart() -> dict:
    discovery = Discovery(api_key=API_KEY)

    # the semiconductor companies on NASDAQ worth more than $100 billion
    screener = discovery.get_stock_screener(
        industry="Semiconductors", country="US", exchange="NASDAQ", market_cap_higher=100_000_000_000, is_etf=False,
    )
    market_cap = screener["Market Cap (USD)"].sort_values(ascending=False)

    # the P/E of each sector on NASDAQ
    sector_pe = discovery.get_sector_pe()
    sector_pe = sector_pe["PE Ratio"].astype(float).sort_values(ascending=False)

    return {
        "type": "panels",
        "title": "Semiconductor Companies by Market Cap and the P/E of Each Sector",
        "panels": [
            {"type": "pies", "format": "usd", "label": "Market cap",
             "pies": [donut("Market cap", market_cap, smallest=0, center=usd(market_cap.sum()))]},
            {"type": "hbar", "format": "multiple", "label": "Sector P/E", "x": list(sector_pe.index),
             "series": [{"name": "P/E ratio", "data": values(sector_pe, 1)}]},
        ],
    }


def options_chart() -> dict:
    nvidia = Toolkit(["NVDA"], api_key=API_KEY)

    # the delta and gamma of a call that expires in 30 days, for strikes up to 25% from the price
    delta = nvidia.options.get_delta(strike_price_range=0.25, strike_step_size=5, expiration_time_range=30)
    gamma = nvidia.options.get_gamma(strike_price_range=0.25, strike_step_size=5, expiration_time_range=30)
    delta = delta.loc["NVDA"].iloc[:, -1]
    gamma = gamma.loc["NVDA"].iloc[:, -1]

    # the implied volatility of the first expirations one and three months away, from the options out
    # of the money: puts below the price, calls above it
    expirations = nvidia.options.get_implied_volatility(show_expiration_dates=True)
    price = float(nvidia.get_historical_data(period="daily")[("Close", "NVDA")].iloc[-1])
    smiles = {}
    for days in (28, 90):
        expiration = next(e for e in expirations if e >= (date.today() + timedelta(days=days)).isoformat())
        calls = nvidia.options.get_implied_volatility(expiration_date=expiration).loc["NVDA"]
        puts = nvidia.options.get_implied_volatility(expiration_date=expiration, put_option=True).loc["NVDA"]
        smiles[f"Expires {expiration}"] = pd.Series(
            {k: (puts if k < price else calls).get(k) for k in delta.index}, dtype=float)

    strike = lambda s: f"${s:g}"  # noqa: E731
    return {
        "type": "panels",
        "title": "Greeks and Implied Volatility of Nvidia Options",
        "panels": [
            {"type": "line", "label": "Greeks", "xname": "Strike price", "format": "ratio", "format2": "decimal",
             "subtitle": "Call options that expire in 30 days",
             "x": [strike(s) for s in delta.index],
             "series": [{"name": "Delta", "data": values(delta)},
                        {"name": "Gamma", "data": values(gamma), "axis": 1}]},
            {"type": "line", "label": "Implied volatility", "xname": "Strike price", "format": "percent",
             "subtitle": "Puts below the share price, calls above it",
             "x": [strike(k) for k in delta.index],
             "series": [{"name": name, "data": values(smile)} for name, smile in smiles.items()]},
        ],
    }


def econometrics_chart(page: dict) -> dict:
    companies = Toolkit(["NVDA", "AMD", "INTC"], api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")

    # the beta to the S&P 500 of each month, estimated with the Kalman filter; from 2020, after the
    # filter has settled
    beta = companies.econometrics.get_time_varying_beta(period="monthly")
    beta = beta.loc["2020-01":, [(t, "Beta") for t in ["NVDA", "AMD", "INTC"]]]
    names = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel"}

    # the real yield coefficients come from the Finance Toolkit page
    real_yield = page["econometrics"]["panels"][0]
    tvb = line(beta.index, {names[t]: beta[(t, "Beta")] for t in names}, fmt="ratio")
    return {
        "type": "panels",
        "title": "Sensitivity of Nvidia, AMD and Intel to the Real Yield and the S&P 500",
        "panels": [{**real_yield, "label": "Real yield"}, panel(tvb, "Time-varying beta")],
    }


def etf_chart(page: dict) -> dict:
    funds = Toolkit(["SMH", "SOXX", "CHPS", "DRAM"], api_key=API_KEY)

    # the share of each fund invested in each country
    countries = funds.etf.get_country_weightings()

    overlap = page["etf"]["panels"][1]
    return {
        "type": "panels",
        "title": "Country Weights and Overlap of Semiconductor Funds",
        "panels": [
            {"type": "pies", "format": "percent", "label": "Country weights",
             "pies": [donut(fund, countries[fund], center=f"{countries[fund].max():.0%} {short(countries[fund].idxmax())}")
                      for fund in countries.columns]},
            {**overlap, "label": "Overlap"},
        ],
    }


def optimization_chart() -> dict:
    assets = Toolkit(["SMH", "XLV", "XLE", "TLT", "GLD"], api_key=API_KEY, start_date="2021-01-01", end_date="2025-12-31")

    efficient_frontier = assets.portfolio.get_efficient_frontier(points=25, maximum_weight=0.4)
    portfolios = {
        "Maximum Sharpe ratio": assets.portfolio.get_maximum_sharpe_weights(maximum_weight=0.4),
        "Minimum variance": assets.portfolio.get_minimum_variance_weights(maximum_weight=0.4),
        "Risk parity": assets.portfolio.get_risk_parity_weights(),
        "Hierarchical risk parity": assets.portfolio.get_hierarchical_risk_parity_weights(),
    }

    frontier = frontier_chart(efficient_frontier, portfolios["Maximum Sharpe ratio"], portfolios["Risk parity"])
    frontier["points"] = frontier["points"][:-2] + [
        {"name": name, "x": round(float(w.loc["Portfolio", "Volatility"]), 4),
         "y": round(float(w.loc["Portfolio", "Expected Return"]), 4)}
        for name, w in portfolios.items()
    ]
    frontier["highlight"] = list(range(len(frontier["points"]) - 4, len(frontier["points"])))
    # labels that would cover each other: the portfolios close to the minimum variance one
    for point in frontier["points"]:
        point.update({"Minimum variance": {"pos": "bottom"}, "Hierarchical risk parity": {"pos": "left"},
                      "Risk parity": {"pos": "top"}}.get(point["name"], {}))
    # an axis from zero leaves room for the label left of the hierarchical risk parity portfolio
    frontier["xmin"] = 0

    weights = pd.DataFrame({name: w["Weight"].drop("Portfolio") for name, w in portfolios.items()}).T
    return {
        "type": "panels",
        "title": "Efficient Frontier and the Weights of Four Portfolios",
        "panels": [
            panel(frontier, "Efficient frontier"),
            {"type": "bar", "stack": True, "format": "percent", "label": "Weights", "max": 1,
             "x": [name.replace(" ratio", "").replace(" ", "\n", 1) for name in weights.index], "series": [{"name": a, "data": values(weights[a])} for a in weights.columns]},
        ],
    }


def main() -> None:
    page = json.loads((DATA / "financetoolkit-charts.json").read_text())["charts"]
    charts = {
        "home-discovery": discovery_chart(),
        "home-options": options_chart(),
        "home-econometrics": econometrics_chart(page),
        "home-etf": etf_chart(page),
        "home-optimization": optimization_chart(),
    }
    OUTPUT.write_text(json.dumps({"generated": date.today().isoformat(), "charts": charts}, separators=(",", ":")))
    print(f"Wrote {len(charts)} charts to {OUTPUT} ({OUTPUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
