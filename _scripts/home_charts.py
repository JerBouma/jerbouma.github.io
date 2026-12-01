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


NAMES = {"NVDA": "Nvidia", "AMD": "AMD", "INTC": "Intel", "AVGO": "Broadcom", "MU": "Micron", "Benchmark": "S&P 500"}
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
    compare = {"type": "compare", "label": "Nvidia and AMD", "x": years, "format": "percent",
               "names": {"NVDA": "Nvidia", "AMD": "AMD"}, "metrics": metrics, "period": False,
               "subtitle": "Fiscal years 2018 to 2024"}
    current = line(years, rows(liquidity, "Current Ratio"), fmt="ratio", subtitle="Current assets over current liabilities, fiscal years 2018 to 2024")
    kpis = {k: v for k, v in page["ratios"].items() if k != "title"}
    return {
        "type": "panels",
        "title": "Profitability and Liquidity Ratios of Nvidia, AMD and Intel",
        "panels": [{**kpis, "label": "Profitability"}, compare, panel(current, "Current ratio")],
    }


def models_chart(page: dict) -> dict:
    # the Altman Z-score and the weighted average cost of capital of each company
    altman = companies().models.get_altman_z_score()
    wacc = companies().models.get_weighted_average_cost_of_capital()

    z = line(list(rows(altman, "Altman Z-Score")["Nvidia"].index), rows(altman, "Altman Z-Score"), fmt="ratio", log=True,
             subtitle="Fiscal years 2018 to 2024, on a log scale; above 3 is usually read as safe")
    cost = line(list(rows(wacc, "Weighted Average Cost of Capital")["Nvidia"].index), rows(wacc, "Weighted Average Cost of Capital"),
                fmt="percent", kind="bar", subtitle="Fiscal years 2018 to 2024")
    # the five components that multiply into the return on equity
    dupont_frame = companies().models.get_dupont_analysis(method="extended")
    # the two burdens jump when pre-tax income nears zero (Intel in 2022 and 2023): their axes stop at a
    # usual range and the renderer marks the values beyond it at the top edge
    parts = [("Interest Burden Ratio", "Interest burden ×", "ratio", {"min": 0.5, "max": 1.5}),
             ("Tax Burden Ratio", "Tax burden ×", "ratio", {"min": 0, "max": 2}),
             ("Operating Profit Margin", "Operating margin ×", "percent", {}), ("Asset Turnover", "Asset turnover ×", "ratio", {}),
             ("Equity Multiplier", "Equity multiplier =", "ratio", {}), ("Return on Equity", "Return on equity", "percent", {})]
    years = list(rows(dupont_frame, "Return on Equity")["Nvidia"].index)
    dupont = {"type": "multiples", "label": "DuPont analysis", "x": years, "cols": 3, "narrowCols": 2,
              "subtitle": "The five components that multiply into the return on equity, fiscal years 2018 to 2024",
              "panels": [{"name": name, "format": fmt, **axis,
                          "series": [{"name": c, "data": values(v)} for c, v in rows(dupont_frame, item).items()]}
                         for item, name, fmt, axis in parts]}
    return {
        "type": "panels",
        "title": "Extended DuPont Analysis, Altman Z-Score and Cost of Capital",
        "panels": [dupont, panel(z, "Altman Z-score"), panel(cost, "WACC")],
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

    sharpe, drawdown = page["risk"]["panels"]
    volatility = line(ewma.index, {NAMES[c]: ewma[c] for c in ewma.columns}, fmt="percent",
                      subtitle="Daily volatility, exponentially weighted (lambda of 0.94), at the end of each week")
    # names on the three companies, the S&P 500 and the most extreme others; the rest in the tooltip
    extreme = set(kurtosis.nlargest(2).index) | set(skewness.nlargest(1).index) | set(skewness.nsmallest(1).index)
    named = {"NVDA", "AMD", "INTC", "Benchmark"} | extreme
    tickers = list(skewness.index)
    tails = {
        "type": "scatter", "label": "Skewness and kurtosis", "xname": "Skewness", "yname": "Kurtosis",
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
        "panels": [{**drawdown, "label": "Maximum drawdown"}, panel(volatility, "Volatility"), tails],
    }

    months = [m for m in calendar["NVDA"].columns if m != "Year"]
    nvidia = calendar["NVDA"][months]
    heatmap = {"type": "heatmap", "label": "Monthly returns", "format": "percent", "digits": None,
               "subtitle": "Nvidia's return in each month", "min": -0.3, "max": 0.3,
               "x": months, "y": [str(y) for y in nvidia.index],
               "values": [values(nvidia.loc[y], 3) for y in nvidia.index]}
    heatmap.pop("digits")
    nvidia_capture = capture["NVDA"]
    captured = {
        "type": "scatter", "label": "Capture ratios", "xname": "Downside capture", "yname": "Upside capture",
        "xformat": "ratio", "yformat": "ratio",
        "subtitle": "Nvidia in each year: its average return on the S&P 500's up days (upside) and down days "
                    "(downside), as a multiple of the S&P 500's",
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
    vega = nvidia.options.get_vega(strike_price_range=0.25, strike_step_size=5, expiration_time_range=30)
    delta = delta.loc["NVDA"].iloc[:, -1]
    gamma = gamma.loc["NVDA"].iloc[:, -1]
    vega = vega.loc["NVDA"].iloc[:, -1]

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

    # the volatility smile: the implied volatility of every Nvidia call with that expiration, for
    # strikes from 40% below to 60% above the share price
    price = float(history[("Close", "NVDA")].iloc[-1])
    smile = calls.loc["NVDA"].dropna()
    smile = smile[(smile.index >= 0.6 * price) & (smile.index <= 1.6 * price)]

    strike = lambda s: f"${s:g}"  # noqa: E731
    return {
        "type": "panels",
        "title": "Greeks, Implied Volatility and the Volatility Smile of Semiconductor Options",
        "panels": [
            {"type": "line", "label": "Greeks", "xname": "Strike price",
             "subtitle": "Nvidia call options that expire in 30 days, by strike price, each on its own axis; vega "
                         "is the change in the option's price for one percentage point more volatility",
             "x": [strike(s) for s in delta.index],
             # each axis from zero to a round top in four steps, so they share the gridlines
             "axes": [{"name": "Delta", "format": "ratio", "min": 0, "max": 1},
                      {"name": "Gamma", "format": "decimal", "min": 0, "max": math.ceil(gamma.max() / 0.005) * 0.005},
                      {"name": "Vega", "format": "price", "min": 0, "max": math.ceil(vega.max() / 0.05) * 0.05}],
             "series": [{"name": "Delta", "data": values(delta)},
                        {"name": "Gamma", "data": values(gamma), "axis": 1},
                        {"name": "Vega", "data": values(vega), "axis": 2}]},
            {"type": "bar", "label": "Implied volatility", "format": "percent",
             "subtitle": f"At-the-money calls (ticker and strike) that expire on {month.day} {month:%B %Y}, "
                         "and the volatility of the share over the past year",
             "x": options,
             "series": [{"name": "Implied", "data": implied},
                        {"name": "Realized (1 year)", "data": realized}]},
            {"type": "line", "label": "Volatility smile", "xname": "Strike price", "format": "percent",
             "subtitle": f"Implied volatility of Nvidia calls that expire on {month.day} {month:%B %Y}, by strike; "
                         f"the share closed at ${price:.0f}",
             "x": [strike(k) for k in smile.index], "series": [{"name": "Implied volatility", "data": values(smile)}]},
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

    # a Markov switching model with a calm and a volatile regime of Nvidia's daily returns, and the
    # probability of each day being in the volatile one, averaged over each month
    nvidia = Toolkit(["NVDA"], api_key=API_KEY, start_date="2017-12-31", end_date="2025-12-31")
    regimes = nvidia.econometrics.get_markov_regime_switching()
    probabilities = nvidia.econometrics.get_markov_regime_switching(probabilities=True)
    regimes = regimes["NVDA"] if isinstance(regimes, pd.DataFrame) else regimes
    volatile = max((1, 2), key=lambda r: float(regimes[f"Regime {r} Volatility"]))
    probability = probabilities[("NVDA", f"Regime {volatile}")] if isinstance(probabilities.columns, pd.MultiIndex) else probabilities[f"Regime {volatile}"]
    probability = probability.groupby(pd.PeriodIndex(probability.index, freq="M") if not isinstance(probability.index, pd.PeriodIndex) else probability.index.asfreq("M")).mean()
    regime = line(probability.index, {"Volatile regime": probability}, fmt="percent", area=True,
                  subtitle=f"Probability that Nvidia's daily returns are in the volatile regime (daily volatility of "
                           f"{float(regimes[f'Regime {volatile} Volatility']):.1%} against "
                           f"{float(regimes[f'Regime {3 - volatile} Volatility']):.1%}), monthly average")
    return {
        "type": "panels",
        "title": "Sensitivity to the Real Yield and the S&P 500, and the Regimes of Nvidia",
        "panels": [coef, panel(tvb, "Time-varying beta"), panel(regime, "Regimes")],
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


def optimization_chart() -> dict:
    assets = Toolkit(["SMH", "XLV", "XLE", "TLT", "GLD"], api_key=API_KEY, start_date="2021-01-01", end_date="2025-12-31")

    efficient_frontier = assets.portfolio.get_efficient_frontier(points=25, maximum_weight=0.4)
    portfolios = {
        "Maximum Sharpe ratio": assets.portfolio.get_maximum_sharpe_weights(maximum_weight=0.4),
        "Minimum variance": assets.portfolio.get_minimum_variance_weights(maximum_weight=0.4),
        "Risk parity": assets.portfolio.get_risk_parity_weights(),
        "Hierarchical risk parity": assets.portfolio.get_hierarchical_risk_parity_weights(),
        "Maximum diversification": assets.portfolio.get_maximum_diversification_weights(maximum_weight=0.4),
        "Maximum Omega ratio": assets.portfolio.get_maximum_omega_weights(maximum_weight=0.4),
        "Resampled efficient": assets.portfolio.get_resampled_efficient_weights(maximum_weight=0.4),
        "Growth optimal": assets.portfolio.get_growth_optimal_weights(maximum_weight=0.4),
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

    weights = pd.DataFrame({name: w["Weight"].drop("Portfolio") for name, w in portfolios.items()}).T

    # each method rebalanced every month on the past year of returns (no look-ahead), against an
    # equal weight portfolio and the S&P 500: the daily returns, compounded
    backtest = assets.portfolio.get_optimization_backtest(maximum_weight=0.4, output="returns")
    shown = ["Maximum Sharpe", "Minimum Variance", "Risk Parity", "Equal Weight", "Benchmark"]
    growth = weekly((1 + backtest[shown]).cumprod())
    backtested = line(growth.index, {{"Benchmark": "S&P 500", "Maximum Sharpe": "Maximum Sharpe"}.get(c, c.capitalize()): growth[c] for c in shown},
                      fmt="ratio", subtitle="Growth of $1, rebalanced each month on the weights of the year before, weekly")
    return {
        "type": "panels",
        "title": "Efficient Frontier, Weights and Backtest of Eight Portfolios",
        "panels": [
            panel(frontier, "Efficient frontier"),
            {"type": "hbar", "stack": True, "format": "percent", "label": "Weights",
             "x": list(weights.index), "series": [{"name": a, "data": values(weights[a])} for a in weights.columns]},
            panel(backtested, "Backtest"),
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
    return {
        "type": "panels",
        "title": "Return, Contributions and Weights of a Risk Parity Portfolio",
        "panels": [{**overview_chart, "label": "Return"}, added, panel(drift, "Weights")],
    }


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
    OUTPUT.write_text(json.dumps({"generated": date.today().isoformat(), "charts": charts}, separators=(",", ":")))
    print(f"Wrote {len(charts)} charts to {OUTPUT} ({OUTPUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
