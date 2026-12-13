"""The charts of /articles/volatility-clustering-garch.

Writes assets/data/article-charts/volatility-clustering-garch.json and nothing else. Index prices come from
Yahoo Finance through the Finance Toolkit (FMP key from the environment, never written); Kenneth French's daily
factors come through the Finance Toolkit without a key:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volatility-clustering-garch.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from financetoolkit.risk.volatility.garch_model import get_garch, get_garch_weights

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "volatility-clustering-garch"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "")

SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (daily closing prices) via Yahoo Finance, data to 31 December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily), data to 31 December 2025"
SOURCE_CHECK = (
    "S&P Dow Jones Indices, FTSE Russell, Deutsche Börse, Euronext, Nikkei, Hang Seng Indexes, TMX, B3, Korea "
    "Exchange and BSE (daily closing prices of their main index) via Yahoo Finance, data to 31 December 2025"
)
MARKETS = {
    "^GSPC": "S&P 500",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^FCHI": "CAC 40",
    "^N225": "Nikkei 225",
    "^HSI": "Hang Seng",
    "^AXJO": "S&P/ASX 200",
    "^GSPTSE": "S&P/TSX Composite",
    "^BVSP": "Bovespa",
    "^KS11": "KOSPI",
    "^BSESN": "BSE Sensex",
}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def daily_returns(ticker: str) -> pd.Series:
    """Daily price returns of one index, fetched on its own so no other market's holidays are filled in."""
    toolkit = Toolkit(
        [ticker], api_key=KEY, start_date="1927-12-30", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None
    )
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze()
    close.index = close.index.to_timestamp()
    return close.pct_change().dropna()


def garch_fit(returns: pd.Series) -> dict:
    omega, alpha, beta = get_garch_weights(returns.to_numpy())
    persistence = alpha + beta
    return {
        "omega": float(omega),
        "alpha": float(alpha),
        "beta": float(beta),
        "persistence": float(persistence),
        "half-life": float(np.log(0.5) / np.log(persistence)),
        "long-run volatility": float(np.sqrt(omega / (1 - persistence) * 252)),
    }


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    sp500 = daily_returns("^GSPC").loc["1928-01-01":"2025-12-31"]
    facts["days"] = len(sp500)
    size = sp500.abs()

    # 1. autocorrelation of returns and of their size
    lags = range(1, 251)
    acf = pd.DataFrame({
        "returns": [sp500.autocorr(lag) for lag in lags],
        "size": [size.autocorr(lag) for lag in lags],
    }, index=list(lags))
    facts["acf"] = acf.loc[[1, 2, 5, 21, 63, 126, 250]].round(3).to_dict(orient="index")
    facts["size correlation a year earlier"] = {"1928 to 2025": float(size.autocorr(250)), "1950 to 2025": float(size.loc["1950":].autocorr(250)), "1950 to 2025, one day": float(size.loc["1950":].autocorr(1))}
    facts["acf band"] = 1.96 / np.sqrt(len(sp500))
    big = size > size.quantile(0.9)
    facts["top tenth threshold"] = float(size.quantile(0.9))
    facts["P(big tomorrow | big today)"] = float(big.shift(-1)[big].mean())
    within_week = big.rolling(5).sum().shift(-5) > 0
    facts["P(big within 5 days | big today)"] = float(within_week[big].mean())
    facts["P(big within 5 days)"] = float(within_week.mean())
    yearly_vol = sp500.groupby(sp500.index.year).std() * np.sqrt(sp500.groupby(sp500.index.year).count())
    facts["yearly volatility correlation with next year"] = float(yearly_vol.corr(yearly_vol.shift(-1)))
    out["vc-acf"] = {
        "type": "line",
        "title": "Autocorrelation of the S&P 500's daily returns and of their size",
        "subtitle": "Correlation of the daily return, and of the absolute daily return, with the same series 1 to 250 trading days earlier, S&P 500 price index, January 1928 to December 2025",
        "x": [str(lag) for lag in lags],
        "xname": "Trading days apart",
        "series": [
            {"name": "Size of the return", "data": values(acf["size"], 3)},
            {"name": "Return", "data": values(acf["returns"], 3)},
        ],
        "format": "ratio",
        "note": [
            "The size of a return is its absolute value: a fall of 2% and a rise of 2% are both 0.02.",
            f"With {facts['days']:,} trading days, a correlation within about {facts['acf band']:.3f} of zero is what chance alone gives at the 95% level.",
        ],
        "source": SOURCE_SP,
    }

    # 2. GARCH(1,1) fitted to the whole period: the volatility it expects each day, against the month's realised volatility
    fit = garch_fit(sp500)
    facts["garch"] = fit
    variance = get_garch(sp500.to_numpy(), weights=[fit["omega"], fit["alpha"], fit["beta"]])
    conditional = pd.Series(np.sqrt(variance * 252), index=sp500.index)
    month = sp500.index.to_period("M")
    realised = np.sqrt((sp500**2).groupby(month).mean() * 252)
    garch_month = conditional.groupby(month).last()
    facts["garch peaks"] = {str(d.date()): round(float(conditional.loc[d]), 3) for d in [conditional.idxmax(), conditional.loc["2008"].idxmax(), conditional.loc["2020"].idxmax()]}
    facts["garch lowest"] = {str(conditional.idxmin().date()): round(float(conditional.min()), 3)}
    facts["garch October 1987"] = {str(d.date()): round(float(v), 3) for d, v in conditional.loc["1987-10-14":"1987-10-21"].items()}
    black_monday = pd.Timestamp("1987-10-19")
    facts["Black Monday"] = {"return": float(sp500.loc[black_monday]), "standard deviations": float(sp500.loc[black_monday] / np.sqrt(variance[sp500.index.get_loc(black_monday)]))}
    facts["realised volatility September 1987"] = float(realised.loc["1987-09"])
    facts["volatility per year"] = {"mean": float(yearly_vol.mean()), "lowest": [int(yearly_vol.idxmin()), float(yearly_vol.min())], "highest": [int(yearly_vol.idxmax()), float(yearly_vol.max())]}
    out["vc-garch"] = {
        "type": "line",
        "title": "Volatility of the S&P 500 expected by a GARCH model and realised",
        "subtitle": "Annualised volatility: GARCH(1,1) conditional volatility at each month end, and the realised volatility of daily returns in that month, S&P 500 price index, January 1928 to December 2025",
        "x": [str(p) for p in realised.index],
        "series": [
            {"name": "Realised in the month", "data": values(realised)},
            {"name": "GARCH at month end", "data": values(garch_month)},
        ],
        "format": "percent",
        "note": [
            f"The GARCH(1,1) model is fitted once to all {facts['days']:,} daily returns, with a mean of zero and normal shocks: the weight on the last squared return (alpha) is {fit['alpha']:.3f} and on the last variance (beta) {fit['beta']:.3f}.",
            "Realised volatility is the root of the average squared daily return in the month, times the root of 252.",
        ],
        "source": SOURCE_SP,
    }

    # 3. forecasts with the data of the time: GARCH refitted every year end, against last month and the past year
    x = sp500.to_numpy()
    position = {day: i for i, day in enumerate(sp500.index)}
    month_ends = pd.Series(sp500.index, index=sp500.index).groupby(month).last()
    weights = {year: get_garch_weights(sp500.loc[:f"{year}-12-31"].to_numpy()) for year in range(1937, 2025)}
    weights_ten = {year: get_garch_weights(sp500.loc[f"{year - 9}-01-01":f"{year}-12-31"].to_numpy()) for year in range(1937, 2025)}
    horizons = {"Next month": 21, "Next three months": 63, "Next twelve months": 252}
    rows = []
    for period, day in month_ends.items():
        if period.year < 1938 or period >= pd.Period("2025-12", "M"):
            continue
        t = position[day]
        row = {"month": str(period)}
        for label, params in (("garch", weights[period.year - 1]), ("garch ten", weights_ten[period.year - 1])):
            omega, alpha, beta = params
            start = 0 if label == "garch" else position[sp500.loc[f"{period.year - 10}-01-01":].index[0]]
            next_variance = get_garch(x[start : t + 2], weights=params)[-1]
            long_run = omega / (1 - alpha - beta)
            for name, h in horizons.items():
                path = long_run + (alpha + beta) ** np.arange(h) * (next_variance - long_run)
                row[(label, name)] = np.sqrt(path.mean() * 252)
        for name, h in horizons.items():
            future = x[t + 1 : t + 1 + h]
            row[("realised", name)] = np.sqrt(np.mean(future**2) * 252) if len(future) == h else np.nan
            row[("last month", name)] = np.sqrt(np.mean(x[t - 20 : t + 1] ** 2) * 252)
            row[("past year", name)] = np.sqrt(np.mean(x[t - 251 : t + 1] ** 2) * 252)
            row[("average", name)] = np.sqrt(np.mean(x[: t + 1] ** 2) * 252)
        rows.append(row)
    forecasts = pd.DataFrame(rows).set_index("month")
    explained = {}
    for model in ("garch", "last month", "past year", "average", "garch ten"):
        explained[model] = {}
        for name in horizons:
            pair = forecasts[[(model, name), ("realised", name)]].dropna()
            explained[model][name] = float(pair.corr().iloc[0, 1] ** 2)
    facts["explained"] = {m: {k: round(v, 4) for k, v in d.items()} for m, d in explained.items()}
    facts["average forecast"] = {m: {name: round(float(forecasts[(m, name)][forecasts[("realised", name)].notna()].mean()), 3) for name in horizons} for m in ("garch", "garch ten", "last month", "past year", "average", "realised")}
    facts["forecast months"] = len(forecasts)
    frame = pd.DataFrame(explained).loc[list(horizons)]
    out["vc-forecast"] = {
        "type": "bar",
        "title": "How much of the S&P 500's future volatility three forecasts explained",
        "subtitle": "Share of the variation in realised volatility over the next one, three and twelve months explained by each forecast (R²), forecasts made at each month end with the data of the time, S&P 500 price index, January 1938 to December 2025",
        "x": list(horizons),
        "series": [
            {"name": "GARCH, refitted each year", "data": values(frame["garch"], 3)},
            {"name": "Last month's volatility", "data": values(frame["last month"], 3)},
            {"name": "Past year's volatility", "data": values(frame["past year"], 3)},
        ],
        "format": "percent",
        "note": [
            "At every month end from January 1938 each forecast uses only the data up to that day. The GARCH(1,1) is refitted at every year end on all returns since January 1928 and projects the variance forward as it fades to its long-run level.",
            f"The share explained is the squared correlation between forecast and realised volatility over {facts['forecast months']:,} month ends. The average volatility since 1928, the forecast that ignores clustering, explained {explained['average']['Next month']:.1%}.",
        ],
        "source": SOURCE_SP,
    }

    # 4. a portfolio that targets 15% volatility with last month's volatility, against the market
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors.index = factors.index.to_timestamp()
    factors = factors.loc["1926-07-01":"2025-12-31"]
    excess, bills = factors["Mkt-RF"], factors["RF"]
    fmonth = excess.index.to_period("M")
    month_vol = np.sqrt((excess**2).groupby(fmonth).sum() * 12)
    weight = (0.15 / month_vol.shift(1)).clip(upper=1.5)
    managed = (bills + weight.reindex(fmonth).to_numpy() * excess).loc["1927-01-01":]
    market = (bills + excess).loc["1927-01-01":]
    years = market.index.year

    def per_year(r):
        return r.groupby(r.index.year).std() * np.sqrt(r.groupby(r.index.year).count())

    def growth(r):
        return float((1 + r).prod() ** (1 / len(set(r.index.year))) - 1)

    def fall(r):
        value = (1 + r).cumprod()
        return value / value.cummax() - 1

    def sharpe(r, start="1927", end="2025"):
        e = (r - bills.loc["1927-01-01":]).loc[start:end]
        return float(e.mean() / e.std() * np.sqrt(252))

    vol_market, vol_managed = per_year(market), per_year(managed)
    facts["target"] = {
        "years 10-20% market": int(((vol_market > 0.10) & (vol_market < 0.20)).sum()),
        "years 10-20% managed": int(((vol_managed > 0.10) & (vol_managed < 0.20)).sum()),
        "years above 25% market": int((vol_market > 0.25).sum()),
        "years above 25% managed": int((vol_managed > 0.25).sum()),
        "range market": [float(vol_market.min()), float(vol_market.max())],
        "range managed": [float(vol_managed.min()), float(vol_managed.max())],
        "highest managed": int(vol_managed.idxmax()),
        "growth market": growth(market),
        "growth managed": growth(managed),
        "deepest fall market": float(fall(market).min()),
        "deepest fall managed": float(fall(managed).min()),
        "sharpe market": sharpe(market),
        "sharpe managed": sharpe(managed),
        "sharpe 1950-2025": [sharpe(market, "1950"), sharpe(managed, "1950")],
        "sharpe 2000-2025": [sharpe(market, "2000"), sharpe(managed, "2000")],
        "sharpe 2017-2025": [sharpe(market, "2017"), sharpe(managed, "2017")],
        "average weight": float(weight.loc["1927-01":].mean()),
        "turnover per year": float(weight.loc["1927-01":].diff().abs().mean() * 12),
        "October 1987": [float((1 + managed.loc["1987-10"]).prod() - 1), float((1 + market.loc["1987-10"]).prod() - 1)],
        "weight October 1987": float(weight.loc["1987-10"]),
        "March 2020": [float((1 + managed.loc["2020-03"]).prod() - 1), float((1 + market.loc["2020-03"]).prod() - 1)],
        "weight March 2020": float(weight.loc["2020-03"]),
    }
    # the version of Moreira and Muir: weight in inverse proportion to last month's variance, no cap, scaled to the market's volatility
    variance_month = (excess**2).groupby(fmonth).sum()
    excess_month = (1 + excess).groupby(fmonth).prod() - 1
    mm = {}
    for start, end in (("1926-08", "2025-12"), ("1926-08", "1999-12"), ("1950-01", "2025-12"), ("2017-01", "2025-12")):
        e = excess_month.loc[start:end]
        raw = e / variance_month.shift(1).loc[start:end]
        scaled = raw * e.std() / raw.std()
        mm[f"{start} to {end}"] = [float(e.mean() / e.std() * np.sqrt(12)), float(scaled.mean() / scaled.std() * np.sqrt(12))]
    facts["Moreira Muir sharpe (market, managed)"] = mm
    fall_market, fall_managed = fall(market), fall(managed)
    month_index = market.groupby(market.index.to_period("M")).last().index
    out["vc-target"] = {
        "type": "tabs",
        "title": "The US stock market with and without a volatility target",
        "subtitle": "US stock market with dividends, and a portfolio that holds 15% divided by last month's volatility of the market (at most 1.5 times) with the rest in Treasury bills, January 1927 to December 2025",
        "note": [
            "The weight in shares is set at each month end: 15% divided by the market's realised volatility in the month just ended, capped at 1.5, with the rest in (or borrowed at) the one-month Treasury bill rate. No trading costs.",
            f"The weight averaged {facts['target']['average weight']:.2f} and changed by about {facts['target']['turnover per year']:.1f} times the portfolio a year in total.",
        ],
        "source": SOURCE_FRENCH,
        "tabs": [
            {
                "type": "line",
                "label": "Volatility per year",
                "title": "Volatility per calendar year",
                "x": [str(y) for y in vol_market.index],
                "series": [
                    {"name": "US market", "data": values(vol_market)},
                    {"name": "15% volatility target", "data": values(vol_managed)},
                ],
                "format": "percent",
            },
            {
                "type": "line",
                "label": "Fall from the peak",
                "title": "Fall from the previous peak",
                "x": [str(p) for p in month_index],
                "series": [
                    {"name": "US market", "data": values(fall_market.groupby(fall_market.index.to_period("M")).min())},
                    {"name": "15% volatility target", "data": values(fall_managed.groupby(fall_managed.index.to_period("M")).min())},
                ],
                "format": "percent",
            },
        ],
    }

    # 5. the half-life of a volatility shock by period and by market
    periods = {
        "1928 to 2025": ("1928", "2025"),
        "1928 to 1949": ("1928", "1949"),
        "1950 to 1986": ("1950", "1986"),
        "1987 to 2025": ("1987", "2025"),
    }
    periods.update({f"{d}s": (str(d), str(d + 9)) for d in range(1930, 2020, 10)})
    periods["2020 to 2025"] = ("2020", "2025")
    by_period = {label: garch_fit(sp500.loc[a:b]) for label, (a, b) in periods.items()}
    facts["by period"] = {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in by_period.items()}
    by_market, size_lag1 = {}, {}
    for ticker, name in MARKETS.items():
        r = sp500.loc["2000-01-01":] if ticker == "^GSPC" else daily_returns(ticker).loc["2000-01-01":"2025-12-31"]
        by_market[name] = garch_fit(r)
        size_lag1[name] = float(r.abs().autocorr(1))
    facts["by market"] = {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in by_market.items()}
    facts["size autocorrelation lag 1 by market"] = {k: round(v, 3) for k, v in size_lag1.items()}
    ranked = sorted(by_market, key=lambda n: by_market[n]["half-life"], reverse=True)
    out["vc-check"] = {
        "type": "tabs",
        "title": "Half-life of a volatility shock by period and by market",
        "subtitle": "Trading days for half of a shock to the variance to fade, GARCH(1,1) fitted separately to each period of the S&P 500 price index (1928 to 2025) and to 11 stock market indices (2000 to 2025)",
        "note": [
            "The half-life is the number of trading days in which the gap between the variance and its long-run level halves: ln(0.5) divided by ln(alpha + beta).",
            f"Fitted to 1928 to 2025 at once, the long-run volatility the model returns to is {fit['long-run volatility']:.1%}; fitted to 1987 to 2025 it is {by_period['1987 to 2025']['long-run volatility']:.1%}.",
        ],
        "source": SOURCE_CHECK,
        "tabs": [
            {
                "type": "bar",
                "label": "S&P 500 by period",
                "title": "Half-life by period, S&P 500",
                "x": list(by_period),
                "series": [{"name": "Half-life in trading days", "data": values([v["half-life"] for v in by_period.values()], 1)}],
                "format": "number",
            },
            {
                "type": "hbar",
                "label": "11 markets, 2000 to 2025",
                "title": "Half-life by market, 2000 to 2025",
                "x": ranked,
                "series": [{"name": "Half-life in trading days", "data": values([by_market[n]["half-life"] for n in ranked], 1)}],
                "highlight": ranked.index("S&P 500"),
                "format": "number",
            },
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
