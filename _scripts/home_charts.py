"""Builds the data behind the Finance Toolkit charts on the homepage.

The homepage shows one chart per module, each with three tabs. They are made
here and written to assets/data/home-charts.json; where a tab is the same as on
the Finance Toolkit page (assets/data/financetoolkit-charts.json,
_scripts/financetoolkit_charts.py), it is copied from there.

Run it after _scripts/financetoolkit_charts.py, with a Financial Modeling Prep
key in FINANCIAL_MODELING_PREP_KEY:

    python _scripts/home_charts.py
"""

import json
import logging
import math
import re
import os
import sys
import warnings
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Discovery, Econometrics, FixedIncome, Portfolio, Toolkit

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


NAMES = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel", "AVGO": "Broadcom", "MU": "Micron", "QCOM": "Qualcomm", "TXN": "Texas Instruments",
         "ADI": "Analog Devices", "Benchmark": "S&P 500"}
YEARS = slice("2018", "2024")
# 30 large US companies from every sector, and AMD and Intel
LARGE = ["AAPL", "AMGN", "AMZN", "AXP", "BA", "CAT", "CRM", "CSCO", "CVX", "DIS", "GS", "HD", "HON", "IBM", "JNJ", "JPM",
         "KO", "MCD", "MMM", "MRK", "MSFT", "NKE", "NVDA", "PG", "SHW", "TRV", "UNH", "V", "VZ", "WMT", "AMD", "INTC"]  # the fiscal years every company has reported
_companies = {}


def companies() -> Toolkit:
    """Nvidia, AMD and Intel from 2018 to 2025, shared by the charts that use them."""
    if "toolkit" not in _companies:
        _companies["toolkit"] = Toolkit(["NVDA", "AMD", "INTC"], api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")
    return _companies["toolkit"]


def weekly(frame: pd.DataFrame) -> pd.DataFrame:
    """The last value of each week of a daily series."""
    frame = frame.copy()
    frame.index = pd.PeriodIndex(frame.index, freq="D").to_timestamp() if isinstance(frame.index, pd.PeriodIndex) else pd.to_datetime(frame.index)
    frame = frame.dropna(how="all")
    return frame.groupby(frame.index.to_period("W")).tail(1)


def rows(frame: pd.DataFrame, item: str, tickers=("NVDA", "AMD", "INTC")) -> dict:
    """One line item of a ratio or model table (ticker, item) x year, per company, for YEARS."""
    frame = frame.copy()
    frame.columns = [str(c) for c in frame.columns]
    return {NAMES[t]: frame.loc[(t, item)].loc[YEARS.start:YEARS.stop] for t in tickers}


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

    # the daily return of each sector this year, compounded; a day repeated at the end (today, before
    # the close) is left out
    year = date.today().year
    performance = discovery.get_sectors_performance(start_date=f"{year}-01-01").astype(float)
    performance = performance[performance.ne(performance.shift()).any(axis=1)]
    growth = (1 + performance).cumprod() - 1
    total = growth.iloc[-1].sort_values()
    shown = list(dict.fromkeys(list(total.index[-2:][::-1]) + ["Technology"] + list(total.index[:2])))
    sectors = line(growth.index, {sector: growth[sector] for sector in shown}, fmt="percent",
                   subtitle=f"Cumulative return of the best and worst two sectors on NASDAQ and Technology in {year}")

    return {
        "type": "panels",
        "title": "Semiconductor Companies by Market Cap, and the P/E and Return of Each Sector",
        "panels": [
            {"type": "treemap", "format": "usd", "label": "Market cap",
             "subtitle": f"US semiconductor companies on NASDAQ worth more than $100 billion, {usd(market_cap.sum())} together",
             "labels": list(market_cap.index), "values": values(market_cap, 0)},
            {"type": "hbar", "format": "multiple", "label": "Sector P/E", "x": list(sector_pe.index),
             "series": [{"name": "P/E ratio", "data": values(sector_pe, 1)}]},
            panel(sectors, "Sector returns"),
        ],
    }


def prices_chart(page: dict) -> dict:
    nvidia = Toolkit(["NVDA"], api_key=API_KEY, start_date="2024-10-01", end_date="2025-12-31")

    # the daily prices, the 20-day Bollinger bands and the 14-day RSI; the bands need 20 days of
    # prices before the first day shown
    history = nvidia.get_historical_data(period="daily")
    bands = nvidia.technicals.get_bollinger_bands(window=20, num_std_dev=2)
    rsi = nvidia.technicals.get_relative_strength_index(window=14)
    pick = lambda frame, column: frame[column]["NVDA"] if isinstance(frame[column], pd.DataFrame) else frame[column]  # noqa: E731
    bands = bands.xs("NVDA", level=1, axis="columns")
    rsi = rsi["NVDA"]
    keep = [i for i in history.index if str(i) >= "2025-01-01"]
    x = [str(i)[:10] for i in keep]
    ohlc = [[round(float(pick(history, c).loc[i]), 2) for c in ("Open", "Close", "Low", "High")] for i in keep]
    band = lambda name: values(bands[name].reindex(keep), 2)  # noqa: E731
    ta = {
        "type": "ta", "label": "Bollinger bands", "format": "price", "priceName": "Nvidia",
        "subtitle": "Nvidia's daily price in 2025 with its 20-day Bollinger bands, and the 14-day RSI below",
        "x": x, "ohlc": ohlc, "zoom": len(x),
        "overlays": [{"name": "Upper band", "data": band("Upper Band"), "color": "#818cf8"},
                     {"name": "Middle band", "data": band("Middle Band"), "color": "#f97316", "dashed": True},
                     {"name": "Lower band", "data": band("Lower Band"), "color": "#818cf8"}],
        "fill": ["Upper band", "Lower band"],
        "lower": {"series": [{"name": "RSI", "data": values(rsi.reindex(keep), 2), "color": "#a78bfa"}],
                  "levels": [30, 50, 70], "min": 0, "max": 100, "format": "number"},
    }
    cumulative, relative_strength = page["historical"]["panels"]
    return {
        "type": "panels",
        "title": "Cumulative Returns, Relative Strength Index and Bollinger Bands",
        "panels": [cumulative, relative_strength, ta],
    }


def ratios_chart(page: dict) -> dict:
    # every profitability and liquidity ratio of each company
    profitability = companies().ratios.collect_profitability_ratios()
    liquidity = companies().ratios.collect_liquidity_ratios()

    metrics = []
    for item, name in [("Gross Margin", "Gross margin"), ("Operating Margin", "Operating margin"),
                       ("Net Profit Margin", "Net profit margin"), ("Return on Invested Capital", "Return on invested capital")]:
        two = rows(profitability, item, ("NVDA", "AMD"))
        metrics.append({"name": name, "series": [{"name": t, "data": values(two[NAMES[t]])} for t in ("NVDA", "AMD")]})
    years = list(rows(profitability, "Gross Margin")["Nvidia"].index)
    compare = {"type": "compare", "label": "Profitability", "x": years, "format": "percent",
               "names": {"NVDA": "Nvidia", "AMD": "AMD"}, "metrics": metrics, "period": False,
               "subtitle": "Nvidia against AMD on three margins and the return on invested capital, fiscal years 2018 to 2024"}

    # the current ratio of the large companies other than banks and insurers (their balance sheets have
    # no current assets and liabilities in the usual sense): the spread of each year, and the three chipmakers
    current = large().ratios.get_current_ratio()
    current.columns = [str(c) for c in current.columns]
    current = current[years].drop(["JPM", "GS", "AXP", "TRV"], errors="ignore")
    spread = current.quantile([0.1, 0.25, 0.5, 0.75, 0.9])
    bands = {"90th": spread.loc[0.9], "75th": spread.loc[0.75], "Median": spread.loc[0.5],
             "25th": spread.loc[0.25], "10th": spread.loc[0.1]}
    liquidity = line(years, {**bands, **{NAMES[t]: current.loc[t] for t in ("NVDA", "AMD", "INTC")}}, fmt="ratio", log=True,
                     subtitle=f"Current assets over current liabilities of {len(current)} large US companies (banks and "
                              "insurers left out): the median, the middle half and the 10th to 90th percentile, with "
                              "Nvidia, AMD and Intel, fiscal years 2018 to 2024, on a log scale")
    tones = {"90th": "#94a3b8", "75th": "#94a3b8", "Median": "#94a3b8",
             "25th": "#94a3b8", "10th": "#94a3b8"}
    for series in liquidity["series"]:
        if series["name"] in tones:
            series.update({"color": tones[series["name"]], "dashed": series["name"] != "Median"})
    liquidity["series"] = liquidity["series"][5:] + liquidity["series"][:5]
    liquidity["fills"] = [{"between": ["90th", "10th"], "color": "rgba(148, 163, 184, 0.12)"},
                          {"between": ["75th", "25th"], "color": "rgba(148, 163, 184, 0.2)"}]
    liquidity["directLabels"] = False
    return {
        "type": "panels",
        "title": "Profitability and Liquidity Ratios of Nvidia, AMD and Intel",
        "panels": [compare, panel(liquidity, "Current ratio")],
    }


def models_chart(page: dict) -> dict:
    # the Altman Z-score and the weighted average cost of capital of each company
    altman = companies().models.get_altman_z_score()
    wacc = companies().models.get_weighted_average_cost_of_capital()

    # the Altman Z-score of the large companies other than banks and insurers, for which the score
    # was not made; the colours follow its zones: below 1.8 distress, 1.8 to 3 grey, above 3 safe
    scores_z = large().models.get_altman_z_score().xs("Altman Z-Score", level=1)
    scores_z.columns = [str(c) for c in scores_z.columns]
    z_years = [str(y) for y in range(2018, 2025)]
    scores_z = scores_z[z_years].drop(["JPM", "GS", "AXP", "TRV"], errors="ignore").dropna()
    scores_z = scores_z.loc[scores_z["2024"].sort_values(ascending=False).index]
    z = {"type": "heatmap", "label": "Altman Z-score", "digits": 1, "min": 0, "max": 6, "height": TALL,
         "colors": ["#f472b6", "#fb923c", "#64748b", "#38bdf8", "#34d399"],
         "subtitle": f"{len(scores_z)} large US companies (banks and insurers left out), fiscal years 2018 to 2024, "
                     "the highest score in 2024 on top; below 1.8 is read as distress, above 3 as safe",
         "x": z_years, "y": [LARGE_NAMES.get(t, t) for t in scores_z.index],
         "values": [values(scores_z.loc[t], 2) for t in scores_z.index]}
    cost = line(list(rows(wacc, "Weighted Average Cost of Capital")["Nvidia"].index), rows(wacc, "Weighted Average Cost of Capital"),
                fmt="percent", kind="bar", subtitle="Fiscal years 2018 to 2024")
    # the Piotroski F-score of eight chipmakers: nine pass or fail tests of profitability, leverage and efficiency
    chipmakers = ["NVDA", "AMD", "INTC", "AVGO", "QCOM", "TXN", "MU", "ADI"]
    toolkit = Toolkit(chipmakers, api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")
    piotroski = toolkit.models.get_piotroski_score()
    scores = rows(piotroski, "Piotroski Score", chipmakers)
    years = list(scores["Nvidia"].index)
    # 1 to 3 pink and orange (weak), 5 slate, 7 to 9 blue and green (strong)
    fscore = {"type": "heatmap", "label": "Piotroski F-score", "min": 1, "max": 9, "digits": 0, "height": 420,
              "colors": ["#f472b6", "#fb923c", "#64748b", "#38bdf8", "#34d399"],
              "subtitle": "Eight chipmakers: the number of the nine tests of profitability, leverage and efficiency "
                          "passed in each fiscal year, 2018 to 2024",
              "x": years, "y": list(scores),
              "values": [values(v) for v in scores.values()]}
    return {
        "type": "panels",
        "title": "Piotroski F-Score, Altman Z-Score and Cost of Capital",
        "panels": [fscore, z, panel(cost, "WACC")],
    }


def risk_and_performance_charts(page: dict) -> tuple[dict, dict]:
    toolkit = companies()

    # the volatility of each day, exponentially weighted (lambda 0.94, as RiskMetrics)
    ewma = weekly(toolkit.risk.get_ewma_volatility())
    # the skewness and kurtosis of the daily returns from 2018 to 2025, of the three companies and 30
    # large US companies from every sector
    large = Toolkit(LARGE, api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")
    skewness = large.risk.get_skewness()
    kurtosis = large.risk.get_kurtosis()
    # the return of each month and the share of the S&P 500's up and down days each company captured
    calendar = toolkit.performance.get_calendar_returns()
    capture = toolkit.performance.get_capture_ratios()

    sharpe = page["risk"]["panels"][0]
    # the deepest fall within each year of each company and the S&P 500, the shallowest on average on top;
    # the colours run from a dip (green) to a fall of 60% or more (pink)
    falls = large.risk.get_maximum_drawdown(period="yearly", within_period=True)
    falls.index = [str(i)[:4] for i in falls.index]
    falls = falls.loc[[str(y) for y in range(2018, 2026)]].T
    falls = falls.loc[falls.mean(axis=1).sort_values(ascending=False).index]
    drawdown = {"type": "heatmap", "label": "Drawdowns", "format": "percent", "min": -0.6, "max": 0, "height": TALL,
                "colors": ["#f472b6", "#fb923c", "#64748b", "#38bdf8", "#34d399"],
                "subtitle": "The deepest fall from a peak within each year, 32 large US companies and the S&P 500, "
                            "2018 to 2025, the shallowest on average on top",
                "x": list(falls.columns), "y": [NAMES.get(t, LARGE_NAMES.get(t, t)) for t in falls.index],
                "values": [values(falls.loc[t], 3) for t in falls.index]}

    # the volatility of every company, exponentially weighted and annualized, at the end of each week: the
    # spread across the companies, with the three chipmakers on top
    spread_vol = weekly(large.risk.get_ewma_volatility()) * 252 ** 0.5
    companies_vol = spread_vol.drop(columns=["Benchmark"], errors="ignore")
    quantiles = companies_vol.quantile([0.1, 0.25, 0.5, 0.75, 0.9], axis=1).T
    bands = {"90th": quantiles[0.9], "75th": quantiles[0.75], "Median": quantiles[0.5],
             "25th": quantiles[0.25], "10th": quantiles[0.1]}
    volatility = line(spread_vol.index, {**{NAMES[t]: spread_vol[t] for t in ("NVDA", "AMD", "INTC")}, **bands},
                      fmt="percent", subtitle="Annualized volatility, exponentially weighted (lambda of 0.94), at the end "
                                              "of each week: Nvidia, AMD and Intel against the median, the middle half and "
                                              "the 10th to 90th percentile of 32 large US companies, 2018 to 2025")
    for series in volatility["series"]:
        if series["name"] in bands:
            series.update({"color": "#94a3b8", "dashed": series["name"] != "Median"})
    volatility["fills"] = [{"between": ["90th", "10th"], "color": "rgba(148, 163, 184, 0.14)"},
                           {"between": ["75th", "25th"], "color": "rgba(148, 163, 184, 0.22)"}]
    volatility["directLabels"] = False
    # names on the three companies, the S&P 500 and the most extreme others; the rest in the tooltip
    extreme = set(kurtosis.nlargest(2).index) | set(skewness.nlargest(1).index) | set(skewness.nsmallest(1).index)
    named = {"NVDA", "AMD", "INTC", "Benchmark"} | extreme
    tickers = list(skewness.index)
    tails = {
        "type": "scatter", "label": "Skew and kurtosis", "xname": "Skewness", "yname": "Kurtosis",
        "xformat": "ratio", "yformat": "ratio",
        "highlight": [tickers.index(t) for t in ("NVDA", "AMD", "INTC")],
        "subtitle": "Of the daily returns from 2018 to 2025, for 32 large US companies and the S&P 500; "
                    "a normal distribution has 0 and 3",
        "points": [dict({"name": NAMES.get(t, t), "x": round(float(skewness[t]), 2), "y": round(float(kurtosis[t]), 2)},
                        **({} if t in named else {"label": False})) for t in tickers],
    }
    risk = {
        "type": "panels",
        "title": "Maximum Drawdown, Volatility and the Tails of Returns",
        "panels": [drawdown, panel(volatility, "Volatility"), tails],
    }

    months = [m for m in calendar["NVDA"].columns if m != "Year"]
    nvidia = calendar["NVDA"][months]
    heatmap = {"type": "heatmap", "label": "Monthly returns", "format": "percent", "digits": None,
               "subtitle": "Nvidia's return in each month", "min": -0.3, "max": 0.3,
               "x": months, "y": [str(y) for y in nvidia.index],
               "values": [values(nvidia.loc[y], 3) for y in nvidia.index]}
    heatmap.pop("digits")
    # Nvidia's capture ratios in each year since 2005
    nvidia_history = Toolkit(["NVDA"], api_key=API_KEY, start_date="2004-12-31", end_date="2025-12-31")
    nvidia_capture = nvidia_history.performance.get_capture_ratios()["NVDA"].dropna()
    captured = {
        "type": "scatter", "label": "Capture ratios", "xname": "Downside capture", "yname": "Upside capture",
        "xformat": "ratio", "yformat": "ratio",
        "lines": [{"axis": "x", "value": 1, "label": "S&P 500"}, {"axis": "y", "value": 1}],
        "subtitle": f"Nvidia in each year, {nvidia_capture.index[0]} to {nvidia_capture.index[-1]}: its average return "
                    "on the S&P 500's up days (upside) and down days (downside), as a multiple of the S&P 500's",
        "points": [{"name": str(y), "x": round(float(r["Downside Capture Ratio"]), 2), "y": round(float(r["Upside Capture Ratio"]), 2)}
                   for y, r in nvidia_capture.iterrows()],
    }
    performance = {
        "type": "panels",
        "title": "Sharpe Ratio, Monthly Returns and Capture Ratios",
        "panels": [{**sharpe, "label": "Sharpe ratio"}, heatmap, captured],
    }
    return risk, performance


def options_chart() -> dict:
    nvidia = Toolkit(["NVDA"], api_key=API_KEY)

    # the delta and gamma of a call that expires in 30 days, for strikes up to 25% from the price
    delta = nvidia.options.get_delta(strike_price_range=0.25, strike_step_size=5, expiration_time_range=30)
    gamma = nvidia.options.get_gamma(strike_price_range=0.25, strike_step_size=5, expiration_time_range=30)
    delta = delta.loc["NVDA"].iloc[:, -1]
    gamma = gamma.loc["NVDA"].iloc[:, -1]

    # one call on each company, at the money and with the first monthly expiration (a third Friday) a
    # month or more away, against the volatility of the company's daily returns over the past year
    # (252 trading days), annualized: a month holds too few days, one large move sets it
    names = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel", "AVGO": "Broadcom", "MU": "Micron"}
    companies = Toolkit(list(names), api_key=API_KEY)
    expirations = nvidia.options.get_implied_volatility(show_expiration_dates=True)
    soon = (date.today() + timedelta(days=28)).isoformat()
    expiration = next(e for e in expirations
                      if e >= soon and 15 <= int(e[8:]) <= 21 and date.fromisoformat(e).weekday() == 4)
    calls = companies.options.get_implied_volatility(expiration_date=expiration)
    history = companies.get_historical_data(period="daily")
    options, implied, realized = [], [], []
    for ticker, name in names.items():
        price = float(history[("Close", ticker)].iloc[-1])
        chain = calls.loc[ticker].dropna()
        atm = min(chain.index, key=lambda k: abs(k - price))
        options.append(f"{ticker}\n${atm:g}")
        implied.append(round(float(chain[atm]), 4))
        realized.append(round(float(history[("Return", ticker)].tail(252).std() * 252 ** 0.5), 4))
    month = date.fromisoformat(expiration)

    # the volatility surface: the implied volatility of Nvidia calls at six monthly expirations up to
    # 18 months away (third Fridays), at strikes from 70% to 140% of the share price, read from an SSVI
    # surface fitted to every quoted strike, so a stale quote does not show as a spike
    price = float(history[("Close", "NVDA")].iloc[-1])
    monthly = [e for e in expirations if 15 <= int(e[8:]) <= 21 and date.fromisoformat(e).weekday() == 4]
    horizons = [date.today() + timedelta(days=d) for d in (14, 42, 105, 196, 378, 560)]
    picked = []
    for target in horizons:
        nearest = min(monthly, key=lambda e: abs(date.fromisoformat(e) - target))
        if nearest not in picked:
            picked.append(nearest)
    surface = nvidia.options.get_volatility_surface(expiration_dates=picked, method="ssvi").loc["NVDA"]
    moneyness = [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4]
    grid = {}
    for expiry in picked:
        curve = surface[expiry].dropna()
        grid[expiry] = [round(float(np.interp(price * m, curve.index, curve.values)), 4) for m in moneyness]

    strike = lambda s: f"${s:g}"  # noqa: E731
    return {
        "type": "panels",
        "title": "Greeks, Implied Volatility and the Volatility Surface of Semiconductor Options",
        "panels": [
            {"type": "line", "label": "Greeks", "xname": "Strike price",
             "subtitle": "Nvidia call options that expire in 30 days, by strike price: delta (left axis), the change in "
                         "the option's price for a $1 move in the share, and gamma (right axis), the change in delta",
             "x": [strike(s) for s in delta.index],
             # each axis from zero to a round top in four steps, so they share the gridlines
             "axes": [{"name": "Delta", "format": "ratio", "min": 0, "max": 1},
                      {"name": "Gamma", "format": "decimal", "min": 0, "max": math.ceil(gamma.max() / 0.005) * 0.005}],
             "series": [{"name": "Delta", "data": values(delta)},
                        {"name": "Gamma", "data": values(gamma), "axis": 1}]},
            {"type": "bar", "label": "Implied volatility", "format": "percent",
             "subtitle": f"At-the-money calls (ticker and strike) that expire on {month.day} {month:%B %Y}, "
                         "and the volatility of the share over the past year",
             "x": options,
             "series": [{"name": "Implied", "data": implied},
                        {"name": "Realized (1 year)", "data": realized}]},
            {"type": "heatmap", "label": "Volatility surface", "format": "percent", "min": 0.4, "max": 1.0,
             "colors": ["#334155", "#0ea5e9", "#34d399", "#facc15", "#f472b6"],
             "subtitle": f"Implied volatility of Nvidia calls by expiration (rows) and strike as a share of the price "
                         f"(${price:.0f}, columns), from an SSVI surface fitted on {date.today().day} {date.today():%B %Y}; "
                         "the warmer, the dearer the option",
             "x": [f"{m:.0%}" for m in moneyness],
             "y": [f"{date.fromisoformat(e).day} {date.fromisoformat(e):%b %Y}" for e in picked],
             "values": [grid[e] for e in picked]},
        ],
    }


def econometrics_chart() -> dict:
    tickers = ["NVDA", "AMD", "INTC", "AVGO", "MU"]
    names = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel", "AVGO": "Broadcom", "MU": "Micron"}
    companies = Toolkit(tickers, api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")

    # each company's monthly return on the monthly change in the US 10-year real yield and inflation
    # expectations
    real_yield = companies.economics.get_real_yield_curve("United States", period="monthly")
    inflation_expectations = companies.economics.get_breakeven_inflation_expectations("United States", period="monthly")
    data = companies.get_historical_data(period="monthly")["Return"][tickers]
    data["Real Yield"] = real_yield[("United States", "10Y")].diff()
    data["Inflation Expectations"] = inflation_expectations[("United States", "10Y")].diff()
    econometrics = Econometrics(data=data, changes=None)
    regressions = pd.concat({
        ticker: econometrics.get_ols(dependent_ticker=ticker, independent_tickers=["Real Yield", "Inflation Expectations"])
        for ticker in tickers
    })
    rows = regressions.xs("Real Yield", level=1)
    coef = {
        "type": "coef", "label": "Real yield",
        "subtitle": "Coefficients of the real yield with 95% confidence intervals, monthly, 2018 to 2025",
        "x": [names[t] for t in rows.index],
        "coef": values(rows["Coefficient"]),
        "low": values(rows["Coefficient"] - 1.96 * rows["Standard Error"]),
        "high": values(rows["Coefficient"] + 1.96 * rows["Standard Error"]),
        "p": values(rows["P-Value"]),
    }

    # the beta to the S&P 500 of each month, estimated with the Kalman filter; from 2020, after the
    # filter has settled
    beta = companies.econometrics.get_time_varying_beta(period="monthly")
    beta = beta.loc["2020-01":, [(t, "Beta") for t in tickers]]
    tvb = line(beta.index, {names[t]: beta[(t, "Beta")] for t in tickers}, fmt="ratio")

    # a Markov switching model with a calm and a volatile regime for each sector fund: the share of the
    # trading days of each year more likely in the volatile regime than in the calm one
    sectors = Toolkit(list(SECTOR_FUNDS), api_key=API_KEY, start_date="2019-01-01", end_date="2025-12-31",
                      benchmark_ticker=None)
    fitted = sectors.econometrics.get_markov_regime_switching()
    probabilities = sectors.econometrics.get_markov_regime_switching(probabilities=True)
    shares = {}
    for fund in SECTOR_FUNDS:
        volatile = max((1, 2), key=lambda r: float(fitted.loc[f"Regime {r} Volatility", fund]))
        in_volatile = probabilities[(fund, f"Regime {volatile}")] > 0.5
        in_volatile.index = [str(i)[:4] for i in in_volatile.index]
        shares[fund] = in_volatile.groupby(level=0).mean()
    shares = pd.DataFrame(shares).T
    years_shown = [str(y) for y in range(2019, 2026)]
    shares = shares[years_shown]
    regime = {"type": "heatmap", "label": "Regimes", "format": "percent", "min": 0, "max": 0.8,
              "colors": ["#334155", "#0ea5e9", "#34d399", "#facc15", "#f472b6"],
              "subtitle": "Share of the trading days in each year that each sector fund spent in its volatile regime, "
                          "from a Markov switching model with a calm and a volatile regime, 2019 to 2025",
              "x": years_shown, "y": [SECTOR_FUNDS[f] for f in shares.index],
              "values": [values(shares.loc[f], 3) for f in shares.index]}
    return {
        "type": "panels",
        "title": "Sensitivity to the Real Yield and the S&P 500, and the Regimes of Nvidia",
        "panels": [coef, panel(tvb, "Time-varying beta"), regime],
    }


def company(name: str) -> str:
    """A holding's name without its legal form, as people say it (Kla Corp -> KLA)."""
    name = re.sub(r"\s+(Corp|Inc|Co L|Co Ltd|Nv|N\.V\.|Holding Nv|Ltd|Plc)\.?$", "", name.strip())
    name = name.replace(" Manufacturing", "").replace(" Holding", "")
    return {"Kla": "KLA", "Asml": "ASML", "Advanced Micro Devices": "AMD"}.get(name, name)


def etf_chart(page: dict) -> dict:
    funds = Toolkit(["SMH", "SOXX", "CHPS", "DRAM"], api_key=API_KEY)
    smh = Toolkit(["SMH"], api_key=API_KEY)

    # the share of each fund invested in each country, and the largest holdings of SMH
    countries = funds.etf.get_country_weightings()
    holdings = smh.etf.get_holdings()

    # the countries with 3% or more in a fund; the rest as Other
    shown = [c for c in countries.max(axis=1).sort_values(ascending=False).index if countries.loc[c].max() >= 0.03]
    weights = countries.loc[shown].T
    weights["Other"] = 1 - weights.sum(axis=1)
    top = holdings["Weight"].astype(float).head(10)
    overlap = page["etf"]["panels"][1]
    return {
        "type": "panels",
        "title": "Country Weights, Overlap and Holdings of Semiconductor Funds",
        "panels": [
            {"type": "hbar", "stack": True, "format": "percent", "label": "Country weights",
             "x": list(weights.index), "series": [{"name": c, "data": values(weights[c].clip(lower=0))} for c in weights.columns]},
            {**overlap, "label": "Overlap"},
            {"type": "hbar", "format": "percent", "label": "Holdings of SMH",
             "subtitle": "The ten largest holdings of the VanEck Semiconductor ETF",
             "x": [company(holdings.loc[t, "Name"]) for t in top.index], "series": [{"name": "Weight", "data": values(top)}]},
        ],
    }


# fifteen large US companies from every corner of the market, for the portfolio optimizations
OPTIMIZED = ["AAPL", "MSFT", "NVDA", "AMZN", "JPM", "V", "JNJ", "UNH", "XOM", "PG", "KO", "HD", "CAT", "MCD", "WMT"]


def optimization_chart() -> dict:
    assets = Toolkit(OPTIMIZED, api_key=API_KEY, start_date="2021-01-01", end_date="2025-12-31")

    efficient_frontier = assets.portfolio.get_efficient_frontier(points=25, maximum_weight=0.2)
    portfolios = {
        "Maximum Sharpe ratio": assets.portfolio.get_maximum_sharpe_weights(maximum_weight=0.2),
        "Minimum variance": assets.portfolio.get_minimum_variance_weights(maximum_weight=0.2),
        "Risk parity": assets.portfolio.get_risk_parity_weights(),
        "Hierarchical risk parity": assets.portfolio.get_hierarchical_risk_parity_weights(),
        "Maximum diversification": assets.portfolio.get_maximum_diversification_weights(maximum_weight=0.2),
        "Maximum Omega ratio": assets.portfolio.get_maximum_omega_weights(maximum_weight=0.2),
        "Resampled efficient": assets.portfolio.get_resampled_efficient_weights(maximum_weight=0.2),
        "Growth optimal": assets.portfolio.get_growth_optimal_weights(maximum_weight=0.2),
    }

    frontier = frontier_chart(efficient_frontier, portfolios["Maximum Sharpe ratio"], portfolios["Risk parity"])
    frontier["points"] = frontier["points"][:-2] + [
        {"name": name, "x": round(float(w.loc["Portfolio", "Volatility"]), 4),
         "y": round(float(w.loc["Portfolio", "Expected Return"]), 4)}
        for name, w in portfolios.items()
    ]
    # eight portfolios are too close together to label: each gets its own colour in a legend
    for point in frontier["points"][-len(portfolios):]:
        point["key"] = True
    frontier.pop("highlight", None)
    # an axis from zero leaves room for the label left of the hierarchical risk parity portfolio
    frontier["xmin"] = 0
    label_points(frontier["points"], xmin=0)

    weights = pd.DataFrame({name: w["Weight"].drop("Portfolio") for name, w in portfolios.items()}).T

    # each method rebalanced every month on the past year of returns (no look-ahead), against an
    # equal weight portfolio and the S&P 500: the daily returns, compounded
    backtest = assets.portfolio.get_optimization_backtest(maximum_weight=0.2, output="returns")
    shown = ["Maximum Sharpe", "Minimum Variance", "Risk Parity", "Equal Weight", "Benchmark"]
    growth = weekly((1 + backtest[shown]).cumprod())
    backtested = line(growth.index, {{"Benchmark": "S&P 500", "Maximum Sharpe": "Maximum Sharpe"}.get(c, c.capitalize()): growth[c] for c in shown},
                      fmt="ratio", subtitle="Growth of $1, rebalanced each month on the weights of the year before, weekly")
    # the share of the portfolio's volatility that comes from each asset, the return of each portfolio
    # in past market crashes and its effective number of independent bets
    chosen = {name: w["Weight"].drop("Portfolio").to_dict() for name, w in portfolios.items()}
    shares = pd.DataFrame({name: assets.portfolio.get_risk_contributions(weights=w)["Percentage Contribution"].drop("Total")
                           for name, w in chosen.items()}).T.fillna(0)  # an asset left out carries none of the risk
    stress = {name: assets.portfolio.get_stress_test(weights=chosen[name])
              for name in ("Maximum Sharpe ratio", "Minimum variance", "Risk parity")}
    first = stress["Maximum Sharpe ratio"]
    scenarios = list(first.index[first["Coverage"] >= 1])
    crashes = line(scenarios, {**{name: frame.loc[scenarios, "Portfolio Return"] for name, frame in stress.items()},
                               "S&P 500": first.loc[scenarios, "Benchmark Return"]}, fmt="percent", kind="bar",
                   subtitle="Return of each portfolio over past market falls, with its weights held from the start to the end")
    bets = pd.Series({name: assets.portfolio.get_diversification_metrics(weights=w)["Effective Number of Bets"]
                      for name, w in chosen.items()})
    more = [
        {"type": "hbar", "stack": True, "format": "percent", "label": "Risk shares",
         "subtitle": "Share of each portfolio's volatility that comes from each asset",
         "x": list(shares.index), "series": [{"name": a, "data": values(shares[a])} for a in shares.columns]},
        panel(crashes, "Stress test"),
        ranking(bets, "Diversification", "ratio", f"Effective number of independent bets (of {len(OPTIMIZED)}) in each portfolio, "
                "from the principal components of the returns", "Effective bets", names={}),
    ]
    return {
        "type": "panels",
        "title": "Efficient Frontier, Weights and Backtest of Eight Portfolios of 15 Companies",
        "panels": [
            panel(frontier, "Efficient frontier"),
            {"type": "hbar", "stack": True, "format": "percent", "label": "Weights",
             "x": list(weights.index), "series": [{"name": a, "data": values(weights[a])} for a in weights.columns]},
            panel(backtested, "Backtest"),
            *more,
        ],
    }


def rates_chart(page: dict) -> dict:
    economics = companies().economics
    fixedincome = FixedIncome(api_key=API_KEY, start_date="2018-01-01", end_date="2025-12-31")

    # the policy rate of four central banks at the end of each month
    policy = economics.get_central_bank_policy_rate(period="monthly")
    shown = {"United States": "Federal Reserve", "Euro Area": "ECB", "United Kingdom": "Bank of England", "Japan": "Bank of Japan"}
    policy = policy.loc["2018-01":"2025-12", list(shown)]
    # the gap between the 10-year and the 2-year Treasury yield, at the end of each month
    treasury = fixedincome.get_treasury_rates()
    treasury.index = pd.to_datetime([str(i) for i in treasury.index])
    spread = (treasury["10 Year"] - treasury["2 Year"]).resample("ME").last()
    spread.index = spread.index.to_period("M")

    banks = line(policy.index, {shown[c]: policy[c] for c in policy.columns}, fmt="percent",
                 subtitle="Policy rate at the end of each month, 2018 to 2025")
    slope = line(spread.index, {"10-year minus 2-year": spread}, fmt="percent", area=True,
                 subtitle="U.S. Treasury par yields, end of each month, 2018 to 2025; below zero the curve is inverted")
    curve = {k: v for k, v in page["economics"].items() if k != "title"}
    return {
        "type": "panels",
        "title": "Treasury Yield Curve, Policy Rates and the Slope of the Curve",
        "panels": [{**curve, "label": "Yield curve"}, panel(banks, "Policy rates"), panel(slope, "10Y minus 2Y")],
    }


def attribution_chart(page: dict) -> dict:
    assets = Toolkit(["SMH", "XLV", "XLE", "TLT", "GLD"], api_key=API_KEY, start_date="2021-01-01", end_date="2025-12-31")
    risk_parity = assets.portfolio.get_risk_parity_weights()
    portfolio = Portfolio(weights=risk_parity, start_date="2021-01-01", rebalancing="yearly", api_key=API_KEY)

    # what each position added to the portfolio's return in each year, and the weight of each
    # position on each day as prices move it away from its target until the next rebalancing
    contributions = portfolio.get_return_contributions(period="yearly")
    overview = portfolio.get_positions_overview()
    tickers = ["SMH", "XLV", "XLE", "TLT", "GLD"]
    weights = weekly(overview["Current Weight"][tickers])

    years = [str(y) for y in contributions.index]
    added = {"type": "bar", "stack": True, "label": "Contributions", "format": "percent", "x": years,
             "subtitle": "What each position added to the portfolio's return in each year",
             "series": [{"name": t, "data": values(contributions[t])} for t in tickers]}
    drift = line(weights.index, {t: weights[t] for t in tickers}, fmt="percent",
                 subtitle="Weight of each position at the end of each week, rebalanced to its target each January")
    overview_chart = {k: v for k, v in page["portfolio"].items() if k != "title"}

    # the return against the S&P 500 split by sector into allocation, selection and interaction (Brinson),
    # the return from the five Fama-French factors and the rest, and the value of each position each year
    weights_now = risk_parity["Weight"].drop("Portfolio").to_dict() if "Weight" in risk_parity else dict(risk_parity)
    brinson = assets.portfolio.get_brinson_attribution(weights=weights_now)
    brinson = brinson.drop("Total")
    brinson = brinson[brinson[["Allocation Effect", "Selection Effect", "Interaction Effect"]].abs().sum(axis=1) > 0.001]
    brinson = brinson.loc[brinson["Total Effect"].sort_values(ascending=False).index]
    effects = line(list(brinson.index), {"Allocation": brinson["Allocation Effect"], "Selection": brinson["Selection Effect"],
                                         "Interaction": brinson["Interaction Effect"]}, fmt="percent", kind="bar", stack=True,
                   subtitle="Return against the S&P 500 from 2021, by sector: from holding more or less of it (allocation), "
                            "from what was held in it (selection) and both")
    factor_returns = assets.portfolio.get_factor_attribution(weights=weights_now)
    growth = weekly(factor_returns[["Common Return", "Specific Return", "Total Return"]].cumsum())
    factor_chart = line(growth.index, {"Factors": growth["Common Return"], "Specific": growth["Specific Return"],
                                       "Total": growth["Total Return"]}, fmt="percent",
                        subtitle="Sum of the daily returns from the five Fama-French factors and from the rest, at the end of each week")
    performance = portfolio.get_portfolio_performance()
    value = performance["Current Value"].unstack()
    value_chart = line([str(y) for y in value.index], {t: value[t] for t in tickers}, fmt="usd", kind="bar", stack=True,
                       subtitle="Value of each position at the end of each year (2026 up to "
                                f"{date.today().day} {date.today():%B}), $10,000 invested in January 2021")
    return {
        "type": "panels",
        "title": "Return, Contributions and Weights of a Risk Parity Portfolio",
        "panels": [{**overview_chart, "label": "Return"}, added, panel(drift, "Weights"),
                   panel(effects, "Brinson"), panel(factor_chart, "Factors"), panel(value_chart, "Value")],
    }


# The three more tabs of each module: wide views over many companies, funds, countries or portfolios.

LARGE_NAMES = {
    "AAPL": "Apple", "AMGN": "Amgen", "AMZN": "Amazon", "AXP": "American Express", "BA": "Boeing", "CAT": "Caterpillar",
    "CRM": "Salesforce", "CSCO": "Cisco", "CVX": "Chevron", "DIS": "Disney", "GS": "Goldman Sachs", "HD": "Home Depot",
    "HON": "Honeywell", "IBM": "IBM", "JNJ": "Johnson & Johnson", "JPM": "JPMorgan Chase", "KO": "Coca-Cola",
    "MCD": "McDonald's", "MMM": "3M", "MRK": "Merck", "MSFT": "Microsoft", "NKE": "Nike", "NVDA": "Nvidia",
    "PG": "Procter & Gamble", "SHW": "Sherwin-Williams", "TRV": "Travelers", "UNH": "UnitedHealth", "V": "Visa",
    "VZ": "Verizon", "WMT": "Walmart", "AMD": "AMD", "INTC": "Intel", "Benchmark": "S&P 500",
}
# a chart of 30 or more rows gets this height; the frame stretches it to fill the card
TALL = 520


def large() -> Toolkit:
    """30 large US companies from every sector, and AMD and Intel, from 2018 to 2025."""
    if "large" not in _companies:
        _companies["large"] = Toolkit(LARGE, api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")
    return _companies["large"]


def ranking(series: pd.Series, label: str, fmt: str, subtitle: str, name: str, ascending: bool = False,
            names: dict | None = None, digits: int = 4) -> dict:
    """Horizontal bars of one value per company, fund or country, the largest on top."""
    series = series.dropna().astype(float).sort_values(ascending=ascending)
    names = names if names is not None else LARGE_NAMES
    keys = list(series.index)
    chart = {"type": "hbar", "format": fmt, "label": label, "subtitle": subtitle,
             "x": [names.get(k, k) for k in keys], "series": [{"name": name, "data": values(series, digits)}]}
    if len(keys) > 16:
        chart["height"] = TALL
    marked = [keys.index(k) for k in ("Benchmark", "United States", "SPY") if k in keys]
    if marked:
        chart["highlight"] = marked
    return chart


def scatter(label: str, x: pd.Series, y: pd.Series, xname: str, yname: str, xformat: str, yformat: str,
            subtitle: str, names: dict | None = None, labelled: int = 2) -> dict:
    """One point per company. Nvidia, AMD, Intel and the S&P 500 are named first, then the points furthest from
    the middle, each as long as its name (about 600 by 420 pixels of plot) clears the names already placed."""
    names = names if names is not None else LARGE_NAMES
    both = pd.concat({"x": x, "y": y}, axis=1).dropna().astype(float)
    keys = list(both.index)
    span = (both.max() - both.min()).replace(0, 1)
    scaled = (both - both.min()) / span
    first = [k for k in ("NVDA", "AMD", "INTC", "Benchmark") if k in keys]
    rest = ((scaled - scaled.median()) ** 2).sum(axis=1).drop(first).sort_values(ascending=False).index
    # every point is a box of its own that no name may cover
    dots = {k: (scaled.loc[k, "x"] * 600 - 7, (1 - scaled.loc[k, "y"]) * 390 - 7,
                scaled.loc[k, "x"] * 600 + 7, (1 - scaled.loc[k, "y"]) * 390 + 7) for k in keys}
    boxes, named = [], set()
    for k in first + list(rest):
        px, py = scaled.loc[k, "x"] * 600, (1 - scaled.loc[k, "y"]) * 390
        width = 10 + len(names.get(k, k)) * 6.6
        box = (px - width - 4, py - 8, px - 8, py + 8) if px + width > 600 else (px + 8, py - 8, px + width + 4, py + 8)
        # the chipmakers and the S&P 500 are named even next to a point, as long as no other name is in the way
        others = boxes + ([] if k in first else [d for j, d in dots.items() if j != k])
        if all(box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3] for b in others):
            boxes.append(box)
            named.add(k)
    return {
        "type": "scatter", "label": label, "xname": xname, "yname": yname, "xformat": xformat, "yformat": yformat,
        "subtitle": subtitle, "highlight": [keys.index(k) for k in ("NVDA", "AMD", "INTC") if k in keys],
        "points": [dict({"name": names.get(k, k), "x": round(float(both.loc[k, "x"]), 4), "y": round(float(both.loc[k, "y"]), 4)},
                        **({} if k in named else {"label": False})) for k in keys],
    }


def label_points(points: list, xmin: float | None = None, ymin: float | None = None) -> None:
    """Name the points of a scatter (not those in a legend) where the name clears the other names and points,
    the points furthest from the middle first; the others keep their name for the tooltip only."""
    plain = [p for p in points if not p.get("key")]
    xs, ys = [p["x"] for p in points], [p["y"] for p in points]
    x0, y0 = min(xs) if xmin is None else xmin, min(ys) if ymin is None else ymin
    xspan, yspan = (max(xs) - x0) or 1, (max(ys) - y0) or 1
    at = lambda p: ((p["x"] - x0) / xspan * 600, (1 - (p["y"] - y0) / yspan) * 390)  # noqa: E731
    dots = [(at(p)[0] - 7, at(p)[1] - 7, at(p)[0] + 7, at(p)[1] + 7) for p in points]
    mx, my = sorted(at(p)[0] for p in plain)[len(plain) // 2], sorted(at(p)[1] for p in plain)[len(plain) // 2]
    boxes = []
    for p in sorted(plain, key=lambda p: -((at(p)[0] - mx) ** 2 + (at(p)[1] - my) ** 2)):
        px, py = at(p)
        width = 10 + len(p["name"]) * 6.6
        box = (px - width - 4, py - 8, px - 8, py + 8) if px + width > 600 else (px + 8, py - 8, px + width + 4, py + 8)
        own = (px - 7, py - 7, px + 7, py + 7)
        if all(box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3] for b in boxes + [d for d in dots if d != own]):
            boxes.append(box)
            p.pop("label", None)
        else:
            p["label"] = False


def last_year(frame: pd.DataFrame, year: str = "2025") -> pd.Series:
    """The row of one year of a table with a year (or period) index."""
    frame = frame.copy()
    frame.index = [str(i)[:4] for i in frame.index]
    return frame.loc[year]


def fiscal(frame: pd.DataFrame, year: str = "2024") -> pd.Series:
    """One fiscal year of a ratio table (tickers by years)."""
    frame = frame.copy()
    frame.columns = [str(c) for c in frame.columns]
    return frame[year]


# the names people use for the companies whose listed name says it differently
SHORT_NAMES = {"NVDA": "Nvidia", "AMD": "AMD", "GOOGL": "Alphabet", "AMZN": "Amazon", "META": "Meta", "XOM": "Exxon Mobil",
               "BRK-B": "Berkshire Hathaway", "LLY": "Eli Lilly", "PG": "Procter & Gamble", "KO": "Coca-Cola",
               "DIS": "Disney", "GS": "Goldman Sachs", "IBM": "IBM", "JPM": "JPMorgan Chase", "SPCX": "SpaceX"}


def short_name(name: str) -> str:
    """A listed company name without its legal form (The Home Depot, Inc. -> Home Depot)."""
    name = re.sub(r"^The\s+", "", name.strip())
    name = re.sub(r",?\s+(& Company|Inc\.?|Corporation|Incorporated|Company|Corp\.?|& Co\.,? Inc\.|Group,? Inc\.|PBC|plc)$", "", name)
    return re.sub(r",?\s+(Inc\.?|Corporation|Holdings|Group)$", "", name)


def screen(discovery: Discovery, market_cap: int) -> pd.DataFrame:
    """US companies worth more than market_cap, each once (its primary listing)."""
    found = discovery.get_stock_screener(market_cap_higher=market_cap, country="US", is_etf=False, limit=5000, primary_only=True)
    # OTC listings left out: some carry a market cap that is clearly wrong (a $270 billion company trading five shares)
    found = found[(found["Currency"] == "USD") & ~found["Exchange"].astype(str).str.contains("OTC")]
    return found.sort_values("Market Cap (USD)", ascending=False).drop_duplicates("Name")


def discovery_more() -> list:
    discovery = Discovery(api_key=API_KEY)

    # every change to the S&P 500 since 2000; a replacement adds one company and removes another
    changes = discovery.get_index_constituent_changes()
    changes.index = pd.to_datetime([str(i) for i in changes.index])
    changes = changes.loc["2000-01-01":"2025-12-31"]
    years = changes.index.year
    added = changes["Added Ticker"].notna().groupby(years).sum()
    removed = changes["Removed Ticker"].notna().groupby(years).sum()
    index_changes = line([str(y) for y in added.index], {"Added": added, "Removed": removed}, fmt="count", kind="bar", label="Index changes",
                         subtitle="Companies added to and removed from the S&P 500 in each year, 2000 to 2025")

    # the largest US companies: how much the share moves with the market (beta) against the dividend it pays
    largest = screen(discovery, 200_000_000_000).dropna(subset=["Beta"])
    dividend_yield = largest["Dividend"].astype(float) / largest["Price"].astype(float)
    names = {ticker: SHORT_NAMES.get(ticker) or LARGE_NAMES.get(ticker) or short_name(name)
             for ticker, name in largest["Name"].items()}
    income = scatter("Beta and yield", largest["Beta"].astype(float), dividend_yield, "Beta", "Dividend yield", "ratio",
                     "percent", f"The {len(largest)} US companies worth more than $200 billion: beta against the S&P 500 "
                                "and the dividend of the past year over the share price", names=names)

    # how many US companies worth more than $10 billion each sector has
    sizeable = screen(discovery, 10_000_000_000)
    sectors = sizeable["Sector"].value_counts()
    counts = ranking(sectors, "Companies by sector", "count", f"The {len(sizeable)} US companies worth more than "
                     "$10 billion, by sector", "Companies", names={})
    return [index_changes, income, counts]


def prices_more() -> list:
    # the return over the past 252 trading days (a year) of each company at the end of 2025
    momentum = large().technicals.get_rate_of_change(window=252).iloc[-1]
    momentum_chart = ranking(momentum, "Momentum", "percent", "Return over the 12 months to the end of 2025, "
                             "of 32 large US companies and the S&P 500", "12-month return")

    # the range of Nvidia's volatility over windows of 10 to 120 days since 2023, against the S&P 500
    nvidia = Toolkit(["NVDA"], api_key=API_KEY, start_date="2023-01-01", end_date="2025-12-31")
    cone = nvidia.technicals.get_volatility_cone()
    windows = [f"{w} days" for w in cone.index]
    shown = {"90th Percentile": "90th percentile", "75th Percentile": "75th percentile", "Median": "Median",
             "25th Percentile": "25th percentile", "10th Percentile": "10th percentile"}
    cone_chart = line(windows, {name: cone[(stat, "NVDA")] for stat, name in shown.items()}, fmt="percent",
                      xname="Window", subtitle="Annualized volatility of Nvidia's daily returns over windows of 10 to 120 "
                                               "trading days, 2023 to 2025: the median, the middle half (25th to 75th "
                                               "percentile) and the 10th to 90th percentile")
    # a cone: the outer band lighter, the middle half darker, the median on top
    tones = {"90th percentile": "#7dd3fc", "75th percentile": "#38bdf8", "Median": "#f97316",
             "25th percentile": "#38bdf8", "10th percentile": "#7dd3fc"}
    for series in cone_chart["series"]:
        series["color"] = tones[series["name"]]
    cone_chart["fills"] = [{"between": ["90th percentile", "10th percentile"], "color": "rgba(56, 189, 248, 0.12)"},
                           {"between": ["75th percentile", "25th percentile"], "color": "rgba(56, 189, 248, 0.22)"}]

    # Nvidia's Ichimoku cloud in 2025: the conversion and base lines and the cloud between the two
    # leading spans; the spans need a year of prices before the first day shown
    ichimoku_toolkit = Toolkit(["NVDA"], api_key=API_KEY, start_date="2024-01-01", end_date="2025-12-31")
    history = ichimoku_toolkit.get_historical_data(period="daily")
    cloud = ichimoku_toolkit.technicals.get_ichimoku_cloud()
    cloud = cloud.xs("NVDA", level=1, axis="columns") if isinstance(cloud.columns, pd.MultiIndex) else cloud
    pick = lambda column: history[column]["NVDA"] if isinstance(history[column], pd.DataFrame) else history[column]  # noqa: E731
    keep = [i for i in history.index if str(i) >= "2025-01-01"]
    span = lambda name: values(cloud[name].reindex(keep), 2)  # noqa: E731
    ichimoku = {
        "type": "ta", "label": "Ichimoku", "format": "price", "priceName": "Nvidia", "zoom": len(keep),
        "subtitle": "Nvidia's daily price in 2025 with its Ichimoku cloud (9, 26 and 52 days)",
        "x": [str(i)[:10] for i in keep],
        "ohlc": [[round(float(pick(c).loc[i]), 2) for c in ("Open", "Close", "Low", "High")] for i in keep],
        "overlays": [{"name": "Conversion line", "data": span("Conversion Line"), "color": "#38bdf8"},
                     {"name": "Base line", "data": span("Base Line"), "color": "#f97316"},
                     {"name": "Leading span A", "data": span("Leading Span A"), "color": "#22c55e", "dashed": True},
                     {"name": "Leading span B", "data": span("Leading Span B"), "color": "#ef4444", "dashed": True}],
        "fill": ["Leading span A", "Leading span B"],
    }
    return [momentum_chart, panel(cone_chart, "Volatility cone"), ichimoku]


def ratios_more() -> list:
    # the return on invested capital against the EV/EBITDA, the free cash flow yield and the operating
    # margin of each company, fiscal years
    roic = large().ratios.get_return_on_invested_capital()
    ev_ebitda = large().ratios.get_ev_to_ebitda_ratio()
    fcf_yield = large().ratios.get_free_cash_flow_yield()
    margin = large().ratios.get_operating_margin()

    x, y = fiscal(ev_ebitda), fiscal(roic)
    # banks and insurers left out: EBITDA and invested capital mean something else for them
    valuation = x[(x > 0) & (x < 80)].drop(["JPM", "GS", "AXP", "TRV"], errors="ignore")
    quality = scatter("Quality and price", valuation, y, "EV/EBITDA", "Return on invested capital", "multiple", "percent",
                      "Fiscal 2024, large US companies other than banks and insurers; those with a negative or very high "
                      "EV/EBITDA are left out")
    cash = ranking(fiscal(fcf_yield), "FCF yield", "percent", "Free cash flow over market cap, fiscal 2024",
                   "Free cash flow yield")

    years = [str(y) for y in range(2018, 2025)]
    margin.columns = [str(c) for c in margin.columns]
    margin = margin[years].dropna()
    margin = margin.loc[margin["2024"].sort_values(ascending=False).index]
    heatmap = {"type": "heatmap", "label": "Operating margins", "format": "percent", "min": -0.2, "max": 0.6, "height": TALL,
               "colors": ["#f472b6", "#334155", "#0ea5e9", "#34d399", "#facc15"],
               "subtitle": "Operating income over revenue, fiscal years 2018 to 2024, the highest margin in 2024 on top; "
                           "pink is an operating loss, yellow a margin of 60% or more",
               "x": years, "y": [LARGE_NAMES.get(t, t) for t in margin.index],
               "values": [values(margin.loc[t], 3) for t in margin.index]}
    # how much free cash flow each company made in fiscal 2024; banks and insurers left out, and the
    # companies whose free cash flow was negative
    statements = large().get_cash_flow_statement()
    free_cash_flow = statements.xs("Free Cash Flow", level=1)
    free_cash_flow.columns = [str(c) for c in free_cash_flow.columns]
    free_cash_flow = free_cash_flow["2024"].drop(["JPM", "GS", "AXP", "TRV"], errors="ignore")
    negative = [LARGE_NAMES[t] for t in free_cash_flow[free_cash_flow <= 0].index]
    free_cash_flow = free_cash_flow[free_cash_flow > 0].sort_values(ascending=False)
    treemap = {"type": "treemap", "format": "usd", "label": "Free cash flow",
               "subtitle": f"Free cash flow in fiscal 2024 of {len(free_cash_flow)} large US companies, "
                           f"{usd(free_cash_flow.sum())} together; banks and insurers are left out, and "
                           f"{' and '.join(negative)}, whose free cash flow was negative",
               "labels": [LARGE_NAMES.get(t, t) for t in free_cash_flow.index], "values": values(free_cash_flow, 0)}
    return [quality, cash, heatmap, treemap]


def models_more() -> list:
    # the growth of the cash flow that today's share price implies (a reverse DCF), the return on
    # invested capital minus the WACC, and the Beneish M-score of each company
    reverse = large().models.get_reverse_discounted_cash_flow()
    value_added = large().models.get_economic_value_added()
    beneish = large().models.get_beneish_m_score()

    implied = ranking(reverse["Implied Growth Rate"], "Implied growth", "percent",
                      "The yearly growth of free cash flow over the next five years that the share price implies, "
                      "discounted at each company's WACC; companies with a negative cash flow are left out", "Implied growth")
    spread = value_added.xs("Economic Value Added Spread", level=1)
    spread.columns = [str(c) for c in spread.columns]
    year = max(spread.columns, key=lambda c: spread[c].notna().sum() + int(c) / 1e4)
    creation = ranking(spread[year], "Value creation", "percent",
                       f"Return on invested capital minus the WACC, fiscal {year}; below zero a company earns less than "
                       "its capital costs", "ROIC minus WACC")
    score = beneish.xs("Beneish M-Score", level=1)
    score.columns = [str(c) for c in score.columns]
    m_score = ranking(score["2024"], "M-score", "ratio", "Beneish M-score, fiscal 2024; above -1.78 the statements "
                      "look like those of companies that manipulated their earnings", "M-score")
    return [implied, creation, m_score]


def risk_more() -> list:
    # the volatility and the deepest drawdown of each company in 2025, the average loss on its worst 5%
    # of days and how long its deepest fall lasted from peak to bottom, 2018 to 2025
    volatility = last_year(large().risk.get_volatility())
    drawdown = last_year(large().risk.get_maximum_drawdown(period="yearly", within_period=True))
    cvar = large().risk.get_conditional_value_at_risk()
    duration = large().risk.get_maximum_drawdown_duration()

    risk_map = scatter("Volatility vs drawdown", volatility, drawdown, "Volatility", "Maximum drawdown", "percent",
                       "percent", "2025, 32 large US companies and the S&P 500: annualized volatility of the daily returns "
                                  "and the deepest fall from a peak")
    shortfall = ranking(cvar, "CVaR", "percent", "Average daily return on the worst 5% of days (95% CVaR), 2018 to 2025",
                        "CVaR", ascending=True)
    recovery = ranking(duration, "Drawdown length", "count", "Trading days from the peak to the lowest point of the "
                       "deepest fall, 2018 to 2025", "Trading days")
    return [risk_map, shortfall, recovery]


def performance_more() -> list:
    # the return and volatility of each company in 2025, its exposure to the five Fama-French factors
    # and its Sortino ratio
    returns = last_year(large().get_historical_data(period="yearly")["Return"])
    volatility = last_year(large().risk.get_volatility())
    factors = large().performance.get_fama_and_french_model()
    sortino = last_year(large().performance.get_sortino_ratio(annualize=True))

    risk_return = scatter("Risk and return", volatility, returns, "Volatility", "Return", "percent", "percent",
                          "2025, 32 large US companies and the S&P 500: the return of the year against the annualized "
                          "volatility of the daily returns")
    loadings = last_year(factors)
    # each factor named by what a slope above zero means: the returns move with small companies, cheap
    # companies, highly profitable companies and companies that invest little
    slopes = {"Mkt-RF Slope": "Market", "SMB Slope": "Small caps", "HML Slope": "Value", "RMW Slope": "Profitable",
              "CMA Slope": "Conservative"}
    tickers = [t for t in LARGE if (t, "Mkt-RF Slope") in loadings.index]
    tickers.sort(key=lambda t: -float(loadings[(t, "Mkt-RF Slope")]))
    factor_map = {"type": "heatmap", "label": "Factor exposure", "min": -1.5, "max": 1.5, "digits": 2, "height": TALL,
                  "subtitle": "Fama-French five-factor slopes of the daily returns in 2025, the highest market beta on top: "
                              "1 on Market moves one for one with it; above zero on the others, the stock moves with small, "
                              "cheap, highly profitable or low-investing companies, below zero against them",
                  "x": list(slopes.values()), "y": [LARGE_NAMES[t] for t in tickers],
                  "values": [[round(float(loadings[(t, s)]), 2) for s in slopes] for t in tickers]}
    downside = ranking(sortino, "Sortino ratio", "ratio", "Return over the volatility of the losing days, annualized, 2025",
                       "Sortino ratio")
    return [risk_return, factor_map, downside]


OPTIONS = ["NVDA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "TSLA", "AVGO", "AMD", "NFLX", "JPM", "XOM", "LLY", "WMT", "COST"]
OPTION_NAMES = {**LARGE_NAMES, "META": "Meta", "GOOGL": "Alphabet", "TSLA": "Tesla", "AVGO": "Broadcom", "NFLX": "Netflix",
                "XOM": "Exxon Mobil", "LLY": "Eli Lilly", "COST": "Costco"}


def options_more() -> list:
    chains = Toolkit(OPTIONS, api_key=API_KEY)

    # the open interest in puts over calls across the next six expirations, the implied volatility of
    # at-the-money options by expiration, and the implied volatility over the realized volatility
    put_call = chains.options.get_put_call_ratio()
    term = chains.options.get_implied_volatility_term_structure()
    premium = chains.options.get_volatility_risk_premium()

    ratio = put_call.xs("All", level=1)["Open Interest Put-Call Ratio"]
    ratio_chart = ranking(ratio, "Put-call ratio", "ratio", "Open interest in puts over calls, the next six expirations, "
                          f"on {date.today():%-d %B %Y}", "Put-call ratio", names=OPTION_NAMES)

    shown = ["NVDA", "TSLA", "AMD", "AAPL", "MSFT", "JPM"]
    expirations = set.intersection(*[set(term.loc[t].index) for t in shown])
    expirations = sorted(expirations)
    days = term.loc[shown[0]].loc[expirations, "Days to Expiration"]
    term_chart = line([f"{int(d)} days" for d in days], {OPTION_NAMES[t]: term.loc[t].loc[expirations, "At-the-Money Volatility"]
                                                          for t in shown}, fmt="percent", xname="Time to expiration",
                      subtitle=f"Implied volatility of at-the-money options by expiration, on {date.today():%-d %B %Y}")
    premium_chart = ranking(premium["Volatility Risk Premium"], "Volatility premium", "percent",
                            "30-day implied volatility minus the realized volatility of the past 30 days; below zero the "
                            "options price less movement than the share just had", "Implied minus realized",
                            names=OPTION_NAMES)
    return [ratio_chart, panel(term_chart, "Term structure"), premium_chart]


COUNTRIES = ["United States", "Canada", "Mexico", "Brazil", "Chile", "Colombia", "United Kingdom", "Germany", "France",
             "Italy", "Spain", "Netherlands", "Switzerland", "Sweden", "Norway", "Poland", "Hungary", "Japan", "South Korea",
             "Australia", "New Zealand", "India", "South Africa", "Israel"]


def rates_more() -> list:
    economics = companies().economics
    fixedincome = FixedIncome(api_key=API_KEY, start_date="2018-01-01")

    # the 10-year government bond yield of each country in the last month every country has reported
    long_rates = economics.get_long_term_interest_rate(period="monthly")
    long_rates = long_rates[[c for c in COUNTRIES if c in long_rates.columns]].dropna(how="all")
    month = long_rates.dropna().index[-1]
    yields = ranking(long_rates.loc[month], "10-year yields", "percent", f"Yield on 10-year government bonds, {month.strftime('%B %Y')}",
                     "10-year yield", names={})
    # the spread of US corporate bonds over Treasuries by credit rating, and the 10-year term premium
    spreads = weekly(fixedincome.get_ice_bofa_option_adjusted_spread(maturity=False))
    premium = fixedincome.get_term_premium()
    premium = weekly(premium[("Term Premium", "10Y")].to_frame())
    credit = line(spreads.index, {c: spreads[c] for c in spreads.columns}, fmt="percent", log=True,
                  subtitle="Option-adjusted spread of US corporate bonds over Treasuries by rating (ICE BofA), end of each "
                           f"week since {spreads.index[0]:%B %Y}, on a log scale")
    term = line(premium.index, {"10-year term premium": premium.iloc[:, 0]}, fmt="percent", area=True,
                subtitle="The extra yield of a 10-year Treasury over the expected path of short rates, end of each week")
    return [yields, panel(credit, "Credit spreads"), panel(term, "Term premium")]


SECTOR_FUNDS = {"XLK": "Technology", "XLF": "Financials", "XLE": "Energy", "XLV": "Health care", "XLY": "Consumer discretionary",
                "XLP": "Consumer staples", "XLI": "Industrials", "XLU": "Utilities", "XLB": "Materials", "XLRE": "Real estate",
                "XLC": "Communication"}


def econometrics_more() -> list:
    # how much of each sector's daily return variance comes from shocks to the others (Diebold-Yilmaz)
    sectors = Toolkit(list(SECTOR_FUNDS), api_key=API_KEY, start_date="2019-01-01", end_date="2025-12-31", benchmark_ticker=None)
    connectedness = sectors.econometrics.get_connectedness()
    funds = list(SECTOR_FUNDS)
    table = connectedness.loc[funds, funds]
    spill = {"type": "heatmap", "label": "Spillovers", "format": "percent", "scale": "sequential", "min": 0, "max": 0.3,
             "digits": None, "height": TALL,
             "subtitle": "Share of each sector's 10-day forecast error variance (rows) that comes from each sector "
                         "(columns), daily returns of the sector funds, 2019 to 2025",
             "x": [SECTOR_FUNDS[f] for f in funds], "y": [SECTOR_FUNDS[f] for f in funds],
             "values": [values(table.loc[f], 3) for f in funds]}
    spill.pop("digits")

    # the correlation between chipmakers over time (DCC-GARCH) of each week, averaged over each month
    chips = Toolkit(["NVDA", "AMD", "INTC", "AVGO", "MU"], api_key=API_KEY, start_date="2019-01-01", end_date="2025-12-31")
    dcc = chips.econometrics.get_dcc_garch(period="weekly")
    dcc = dcc.groupby([str(i)[:7] for i in dcc.index]).mean()
    pairs = {"NVDA / AMD": "Nvidia and AMD", "NVDA / AVGO": "Nvidia and Broadcom", "NVDA / INTC": "Nvidia and Intel",
             "AMD / INTC": "AMD and Intel"}
    correlation = line([str(i)[:7] for i in dcc.index], {name: dcc[pair] for pair, name in pairs.items()}, fmt="ratio",
                       subtitle="Dynamic conditional correlation (DCC-GARCH) of the weekly returns, averaged over each month, 2019 to 2025")

    # the variance ratio of two-day to one-day returns: below 1 the returns tend to reverse, above 1 to continue
    # how much each company moves with the market (beta) against how much it moves on its own: the
    # volatility of the daily returns the market does not explain (a CAPM regression), annualized, 2025
    beta = last_year(large().performance.get_beta())
    own = last_year(large().risk.get_idiosyncratic_volatility(period="yearly", model="capm", annualize=True))
    walk = scatter("Market and own risk", beta.drop("Benchmark", errors="ignore"), own.drop("Benchmark", errors="ignore"),
                   "Beta", "Idiosyncratic volatility", "ratio", "percent",
                   "2025, 32 large US companies: beta to the S&P 500 against the annualized volatility of the daily "
                   "returns the S&P 500 does not explain; to the right moves more with the market, higher moves more "
                   "on its own")
    return [spill, panel(correlation, "Correlation"), walk]


FUNDS = {"SPY": "S&P 500 (SPY)", "QQQ": "Nasdaq-100 (QQQ)", "DIA": "Dow Jones (DIA)", "XLK": "Technology (XLK)",
         "XLF": "Financials (XLF)", "XLE": "Energy (XLE)", "XLV": "Health care (XLV)", "XLP": "Consumer staples (XLP)",
         "XLU": "Utilities (XLU)", "SMH": "Semiconductors (SMH)"}
BROAD = {"SPY": "S&P 500 (SPY)", "RSP": "Equal weight (RSP)", "QQQ": "Nasdaq-100 (QQQ)", "DIA": "Dow Jones (DIA)",
         "VTI": "Total market (VTI)", "VUG": "Growth (VUG)", "VTV": "Value (VTV)", "MGK": "Mega-cap growth (MGK)"}
SECTOR_NAMES = {"Health Care": "Healthcare", "Financials": "Financial Services", "Information Technology": "Technology",
                "Consumer Discretionary": "Consumer Cyclical", "Materials": "Basic Materials",
                "Communication": "Communication Services", "Consumer Staples": "Consumer Defensive",
                "Cash and/or Derivatives": "Cash & Others"}


def etf_more() -> list:
    # the sector weights of eight broad funds; the five largest sectors and the rest as Other
    broad = Toolkit(list(BROAD), api_key=API_KEY, benchmark_ticker=None)
    weights = broad.etf.get_sector_weightings()
    weights = weights.groupby(lambda s: SECTOR_NAMES.get(s, s)).sum()
    top = list(weights.mean(axis=1).sort_values(ascending=False).index[:5])
    shares = weights.loc[top].T
    shares["Other"] = (1 - shares.sum(axis=1)).clip(lower=0)
    sector_chart = {"type": "hbar", "stack": True, "format": "percent", "label": "Sectors",
                    "subtitle": "Share of each fund in the five largest sectors",
                    "x": [BROAD[f] for f in shares.index], "series": [{"name": s, "data": values(shares[s])} for s in shares.columns]}

    # the weight of the ten largest holdings and the price-to-earnings ratio of each fund, from its holdings
    funds = Toolkit(list(FUNDS), api_key=API_KEY, benchmark_ticker=None)
    concentration = funds.etf.get_concentration().loc["Top 10 Weight"]
    valuation = funds.etf.get_look_through_valuation().loc["Price-to-Earnings"]
    top_ten = ranking(concentration, "Top 10 weight", "percent", "Share of each fund in its ten largest holdings",
                      "Top 10 weight", names=FUNDS)
    pe = ranking(valuation, "Fund P/E", "multiple", "Price-to-earnings ratio of each fund, from the ratios of its 25 "
                 "largest holdings", "P/E ratio", names=FUNDS)
    return [sector_chart, top_ten, pe]


# the title of each chart, now that it holds six views
TITLES = {
    "home-discovery": "Market Caps, Sector Valuations and Returns, Index Changes and Large US Companies",
    "home-historical": "Returns, Momentum, Volatility and Technical Indicators",
    "home-ratios": "Profitability, Liquidity, Valuation and Cash Flow Ratios",
    "home-models": "Quality, Distress, Cost of Capital, Implied Growth and Value Creation",
    "home-risk": "Drawdowns, Volatility and Tail Risk",
    "home-performance": "Risk-Adjusted Returns, Capture Ratios and Factor Exposure",
    "home-options": "Greeks, Implied Volatility, Put-Call Ratios and the Volatility Premium",
    "home-economics": "Yield Curves, Policy Rates, Government Bond Yields and Credit Spreads",
    "home-econometrics": "Regressions, Betas, Regimes, Spillovers and Correlations",
    "home-etf": "Country and Sector Weights, Overlap, Holdings, Concentration and Valuation of Funds",
    "home-optimization": "Efficient Frontier, Weights, Backtest, Risk and Stress Tests of Eight Portfolios",
    "home-portfolio": "Return, Contributions, Weights, Attribution and Value of a Risk Parity Portfolio",
}


# a sentence under the title of each tab that has none of its own: what is plotted, with unit and period
SUBTITLES = {
    ("home-discovery", "Sector P/E"): f"Price-to-earnings ratio of each sector on NASDAQ, on {date.today().day} {date.today():%B %Y}",
    ("home-historical", "Cumulative return"): "Growth of $1 invested at the start of 2018 in Nvidia, AMD, Intel and the "
                                              "S&P 500, at the end of each week, on a log scale",
    ("home-historical", "RSI (14 weeks)"): "Relative Strength Index over 14 weeks, 2018 to 2025; above 70 is usually read as "
                                           "overbought, below 30 as oversold",
    ("home-risk", "Drawdowns"): "The deepest fall from a peak within each year, 2018 to 2025",
    ("home-performance", "Sharpe ratio"): "Annualized Sharpe ratio in each year: the return above the 10-year Treasury yield "
                                          "for each unit of volatility, 2018 to 2025",
    ("home-economics", "Yield curve"): "U.S. Treasury par yields by maturity on the last trading day of each year, 2018 to 2025",
    ("home-econometrics", "Time-varying beta"): "Beta of five chipmakers to the S&P 500 at the end of each month, estimated "
                                                "with a Kalman filter, 2020 to 2025",
    ("home-etf", "Country weights"): "Share of four semiconductor funds in each country that holds 3% or more of one of "
                                     "them; the rest is Other",
    ("home-etf", "Overlap"): "How much of their holdings six semiconductor funds have in common, by weight",
    ("home-optimization", "Efficient frontier"): "Expected return against volatility, annualized, of 15 large US companies "
                                                 "and eight portfolios built from them, 2021 to 2025, at most 20% in one company",
    ("home-optimization", "Weights"): "Weight of each company in the eight portfolios, from the returns of 2021 to 2025",
    ("home-portfolio", "Return"): "Return of each position and of the whole portfolio since January 2021, next to the "
                                  "S&P 500 over the same holding periods",
}


# the tab a module opens with, where it is not the first one built
FIRST = {"home-discovery": "Sector returns", "home-etf": "Sectors", "home-portfolio": "Weights"}


def first_tab(panels: list, label: str) -> list:
    """The panels with the one named label moved to the front."""
    return sorted(panels, key=lambda p: p.get("label") != label)


def main() -> None:
    page = json.loads((DATA / "financetoolkit-charts.json").read_text())["charts"]
    risk, performance = risk_and_performance_charts(page)
    charts = {
        "home-discovery": discovery_chart(),
        "home-historical": prices_chart(page),
        "home-ratios": ratios_chart(page),
        "home-models": models_chart(page),
        "home-risk": risk,
        "home-performance": performance,
        "home-options": options_chart(),
        "home-economics": rates_chart(page),
        "home-econometrics": econometrics_chart(),
        "home-etf": etf_chart(page),
        "home-optimization": optimization_chart(),
        "home-portfolio": attribution_chart(page),
    }
    more = {"home-discovery": discovery_more, "home-historical": prices_more, "home-ratios": ratios_more,
            "home-models": models_more, "home-risk": risk_more, "home-performance": performance_more,
            "home-options": options_more, "home-economics": rates_more, "home-econometrics": econometrics_more,
            "home-etf": etf_more}
    for key, build in more.items():
        charts[key]["panels"] += build()
    for key, label in FIRST.items():
        charts[key]["panels"] = first_tab(charts[key]["panels"], label)
    for key, title in TITLES.items():
        charts[key]["title"] = title
    for (key, label), subtitle in SUBTITLES.items():
        for chart_panel in charts[key]["panels"]:
            if chart_panel.get("label") == label and not chart_panel.get("subtitle"):
                chart_panel["subtitle"] = subtitle
    missing = [(key, p.get("label")) for key, c in charts.items() for p in c["panels"] if not p.get("subtitle")]
    if missing:
        print("Tabs without a subtitle:", missing)
    OUTPUT.write_text(json.dumps({"generated": date.today().isoformat(), "charts": charts}, separators=(",", ":")))
    print(f"Wrote {len(charts)} charts to {OUTPUT} ({OUTPUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
