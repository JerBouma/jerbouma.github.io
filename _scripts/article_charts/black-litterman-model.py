"""The charts of /articles/black-litterman-model.

Writes assets/data/article-charts/black-litterman-model.json and nothing else. Through the Finance Toolkit:

- the monthly value-weighted returns of Kenneth French's 49 US industry portfolios
  (`toolkit.performance.get_fama_and_french_portfolios`);
- the one-month Treasury bill rate of French's factor file (`toolkit.performance.get_factor_returns`);
- the Black-Litterman returns (`get_black_litterman_returns`) and the long-only mean-variance weights
  (`get_mean_variance_weights`).

The market value of each industry (French's number of firms times their average size) is not in the Toolkit yet
(requested in .claude/automation/toolkit-gaps.md as `get_fama_and_french_portfolio_market_values`); this script reads
French's monthly 49 industry file for it. French measures the size at the end of the month before, so the value at
the end of month t is the row of month t + 1.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/black-litterman-model.py

Every December the inputs come from the 120 months up to and including that month: expected returns are the average
monthly returns above the Treasury bill rate times 12, the covariance the sample covariance times 12, and the market
weights the industries' market values at the end of that December. The risk aversion is 2.5 throughout, every
portfolio is long only and fully invested, and every trade costs 0.5% of the amount traded.
"""

import io
import json
import logging
import os
import urllib.request
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "black-litterman-model"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "data to 31 December 2025"
SOURCE = "Kenneth French Data Library, 49 industry portfolios and the one-month Treasury bill rate; " + END
FRENCH_URL = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/49_Industry_Portfolios_CSV.zip"
DELTA, TAU, WINDOW, COST = 2.5, 0.05, 120, 0.005
NAMES = {
    "Agric": "Agriculture", "Food": "Food", "Soda": "Candy and soda", "Beer": "Beer and liquor", "Smoke": "Tobacco",
    "Toys": "Recreation", "Fun": "Entertainment", "Books": "Printing", "Hshld": "Consumer goods", "Clths": "Apparel",
    "Hlth": "Healthcare", "MedEq": "Medical equipment", "Drugs": "Pharmaceuticals", "Chems": "Chemicals",
    "Rubbr": "Rubber and plastics", "Txtls": "Textiles", "BldMt": "Construction materials", "Cnstr": "Construction",
    "Steel": "Steel", "FabPr": "Fabricated products", "Mach": "Machinery", "ElcEq": "Electrical equipment",
    "Autos": "Autos", "Aero": "Aircraft", "Ships": "Ships and railway equipment", "Guns": "Defense",
    "Gold": "Precious metals", "Mines": "Mining", "Coal": "Coal", "Oil": "Oil and gas", "Util": "Utilities",
    "Telcm": "Telecoms", "PerSv": "Personal services", "BusSv": "Business services", "Hardw": "Computers",
    "Softw": "Software", "Chips": "Chips", "LabEq": "Measuring equipment", "Paper": "Business supplies",
    "Boxes": "Shipping containers", "Trans": "Transportation", "Whlsl": "Wholesale", "Rtail": "Retail",
    "Meals": "Restaurants and hotels", "Banks": "Banks", "Insur": "Insurance", "RlEst": "Real estate",
    "Fin": "Trading", "Other": "Other",
}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def french_section(lines, title):
    start = [k for k, line in enumerate(lines) if line.strip() == title][0]
    rows = []
    for line in lines[start + 2 :]:
        first = line.split(",")[0].strip()
        if len(first) != 6 or not first.isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO(lines[start + 1] + "\n" + "\n".join(rows)), index_col=0)
    table.index = pd.PeriodIndex([f"{str(i).strip()[:4]}-{str(i).strip()[4:]}" for i in table.index], freq="M")
    table.columns = [c.strip() for c in table.columns]
    return table.replace([-99.99, -999], np.nan)


def market_values():
    request = urllib.request.Request(FRENCH_URL, headers={"User-Agent": "Mozilla/5.0"})
    archive = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(request).read()))
    lines = archive.read(archive.namelist()[0]).decode("latin-1").splitlines()
    size = french_section(lines, "Average Firm Size") * french_section(lines, "Number of Firms in Portfolios")
    # French's row t is the size at the end of month t - 1
    size = size.shift(-1)
    return size.loc[:"2025-12"]


def load():
    from financetoolkit import Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    toolkit = Toolkit(["SPY"], api_key=key, start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    returns = toolkit.performance.get_fama_and_french_portfolios("industries_49", period="monthly").loc[:"2025-12"]
    rf = toolkit.performance.get_factor_returns(["RF"], period="monthly")["RF"].loc[:"2025-12"]
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
    return returns, rf, factors


class Model:
    def __init__(self, returns, rf, values):
        self.returns, self.rf, self.values = returns, rf, values
        self.excess = returns.sub(rf.loc[returns.index].values, axis=0)

    def inputs(self, year):
        from financetoolkit.portfolio import get_black_litterman_returns

        end = pd.Period(f"{year}-12", "M")
        sample = self.excess.loc[end - WINDOW + 1 : end].dropna(axis=1)
        value = self.values.loc[end, sample.columns].dropna()
        sample = sample[value.index]
        mu, cov, market = sample.mean() * 12, sample.cov() * 12, value / value.sum()
        implied = get_black_litterman_returns(cov, market, risk_aversion=DELTA, tau=TAU)[0]["Implied Return"]
        return mu, cov, market, implied

    def portfolios(self, year, confidence=None):
        from financetoolkit.portfolio import get_black_litterman_returns, get_mean_variance_weights

        mu, cov, market, implied = self.inputs(year)
        history = get_mean_variance_weights(mu, cov, risk_aversion=DELTA)
        confidences = {k: confidence for k in mu.index} if confidence else None
        blended = get_black_litterman_returns(cov, market, views=mu.to_dict(), view_confidences=confidences, risk_aversion=DELTA, tau=TAU)[0]
        black_litterman = get_mean_variance_weights(blended["Black-Litterman Return"], cov, risk_aversion=DELTA)
        return {"Market": market, "Historical averages": history, "Black-Litterman": black_litterman}

    def backtest(self, first, last, confidence=None, cost=COST):
        """Weights set every December from `first` to `last`, held (drifting) through the next year."""
        weights = {year: self.portfolios(year, confidence) for year in range(first, last + 1)}
        out = {}
        for name in ("Market", "Historical averages", "Black-Litterman"):
            months, held, turnover, holdings = [], None, [], []
            for year in range(first, last + 1):
                target = weights[year][name]
                if held is not None:
                    index = target.index.union(held.index)
                    traded = (target.reindex(index).fillna(0) - held.reindex(index).fillna(0)).abs().sum()
                    turnover.append(traded / 2)
                else:
                    traded = 0.0
                holdings.append(int((target > 0.005).sum()))
                current = target.copy()
                for k, month in enumerate(pd.period_range(f"{year + 1}-01", f"{year + 1}-12", freq="M")):
                    monthly = self.returns.loc[month, current.index].fillna(0)
                    grown = (current * (1 + monthly)).sum()
                    months.append((month, grown - 1 - (cost * traded if k == 0 else 0), self.rf.loc[month]))
                    current = current * (1 + monthly) / grown
                held = current
            series = pd.DataFrame(months, columns=["month", "return", "rf"]).set_index("month")
            out[name] = {"returns": series, "turnover": float(np.mean(turnover)), "holdings": float(np.mean(holdings))}
        return out, weights


def summary(series):
    excess = series["return"] - series["rf"]
    return {
        "return": (1 + series["return"]).prod() ** (12 / len(series)) - 1,
        "volatility": series["return"].std() * np.sqrt(12),
        "sharpe": excess.mean() * 12 / (excess.std() * np.sqrt(12)),
        "growth": (1 + series["return"]).prod(),
    }


def moved(a, b):
    index = a.index.union(b.index)
    return (a.reindex(index).fillna(0) - b.reindex(index).fillna(0)).abs().sum() / 2


def main():
    from financetoolkit.portfolio import get_black_litterman_returns, get_mean_variance_weights

    returns, rf, factors = load()
    values = market_values()
    model = Model(returns, rf, values)
    charts = {}

    # Check: the value-weighted sum of the industries is French's market
    weights = values.shift(1)
    weights = weights.div(weights.sum(axis=1), axis=0)
    rebuilt = (weights * returns).sum(axis=1).loc["1931":"2025"]
    market = (factors["Mkt-RF"] + factors["RF"]).loc[rebuilt.index]
    print("Market rebuilt from the industries, correlation with Mkt-RF + RF:", round(np.corrcoef(rebuilt, market)[0, 1], 5))

    # 1. December 2025: the market against the optimiser on ten-year averages
    mu, cov, market_w, implied = model.inputs(2025)
    p2025 = model.portfolios(2025)
    history, bl2025 = p2025["Historical averages"], p2025["Black-Litterman"]
    no_views = get_mean_variance_weights(get_black_litterman_returns(cov, market_w, risk_aversion=DELTA, tau=TAU)[0]["Black-Litterman Return"], cov, risk_aversion=DELTA)
    print("Without views the weights are the market's: largest difference", round((no_views - market_w).abs().max(), 5))
    print("Industries:", len(market_w), "market holdings above 0.5%:", int((market_w > 0.005).sum()), "top", market_w.sort_values().tail(6).round(3).to_dict())
    print("Optimiser on averages:", history[history > 0.005].round(3).to_dict())
    print("Black-Litterman with the averages as views:", bl2025[bl2025 > 0.005].round(3).to_dict(), "moved from the market", round(moved(bl2025, market_w), 3))
    shown = list(market_w.sort_values(ascending=False).index[:8])
    shown += [k for k in history[history > 0.005].sort_values(ascending=False).index if k not in shown]
    shown += [k for k in bl2025[bl2025 > 0.005].sort_values(ascending=False).index if k not in shown]
    charts["blm-weights"] = {
        "type": "tabs",
        "title": "Weights of 49 US industries in the market and in the mean-variance portfolio of their ten-year average returns",
        "source": SOURCE,
        "note": [
            "Market weights are each industry's market value at the end of December 2025 (French's number of firms times their average size) over the total. The mean-variance portfolio maximises the expected return minus 1.25 times the variance (a risk aversion of 2.5), long only and fully invested, with expected returns and the covariance from the monthly returns above the Treasury bill rate of January 2016 to December 2025.",
            f"The other {len(market_w) - len(shown)} industries are left out of the chart: together they hold {1 - market_w[shown].sum():.0%} of the market and nothing in either optimised portfolio.",
        ],
        "tabs": [
            {"label": label, "type": "bar", "format": "percent", "subtitle": "December 2025, largest market weights and every holding of the optimised portfolios",
             "x": [NAMES[k] for k in shown],
             "series": [{"name": n, "data": [r(w.get(k, 0), 3) for k in shown]} for n, w in series]}
            for label, series in (
                ("Market and averages", (("Market weight", market_w), ("Mean-variance on ten-year averages", history))),
                ("With Black-Litterman", (("Market weight", market_w), ("Mean-variance on ten-year averages", history), ("Black-Litterman with the averages as views", bl2025))),
            )
        ],
    }

    # 2. Implied returns against ten-year averages, December 2025
    print("Ten-year averages: range", round(mu.min(), 3), round(mu.max(), 3), "spread (sd)", round(mu.std(), 3))
    print("Implied returns: range", round(implied.min(), 3), round(implied.max(), 3), "spread (sd)", round(implied.std(), 3))
    print("Implied, selected:", implied[["Chips", "Softw", "Gold", "Coal", "Util", "Drugs", "Autos"]].round(3).to_dict())
    print("Averages, selected:", mu[["Chips", "Softw", "Gold", "Coal", "Util", "Drugs", "Autos"]].round(3).to_dict())
    market_implied = (implied * market_w).sum()
    print("Market's implied excess return", round(market_implied, 4), "market volatility", round(np.sqrt(market_w @ cov @ market_w), 4))
    order = list(mu.index)
    highlight = [order.index(k) for k in ("Chips", "Gold")]
    charts["blm-implied"] = {
        "type": "scatter", "highlight": highlight,
        "points": [dict({"name": NAMES[k], "x": r(mu[k], 4), "y": r(implied[k], 4)}, **({"pos": "left"} if k in ("Chips", "Gold", "Coal") else {}), **({} if k in ("Chips", "Gold", "Coal", "Util", "Softw") else {"label": False})) for k in order],
        "title": "Ten-year average return and market-implied return of 49 US industries",
        "subtitle": "Return above Treasury bills a year, December 2025",
        "xname": "Average of January 2016 to December 2025", "yname": "Implied by the market weights",
        "xformat": "percent", "yformat": "percent",
        "source": SOURCE,
        "note": [
            "The implied return is the return above Treasury bills at which the market weights are the mean-variance portfolio: the risk aversion of 2.5 times the covariance of each industry with the market portfolio. An industry that moves a lot with the market, and is large enough to matter, has a high implied return.",
            f"The ten-year averages ran from {mu.min():.0%} to {mu.max():.0%} a year, the implied returns from {implied.min():.0%} to {implied.max():.0%}. The orange points are chips and precious metals, the two largest holdings of the mean-variance portfolio.",
        ],
    }

    # 3. Which starting point forecast the next ten years better
    rows = []
    for year in range(1940, 2016):
        mu_y, _, _, implied_y = model.inputs(year)
        future = model.excess.loc[f"{year + 1}-01":f"{year + 10}-12", mu_y.index].mean() * 12
        ok = future.dropna().index
        rows.append({
            "year": year,
            "history": (mu_y[ok] - future[ok]).abs().mean(),
            "implied": (implied_y[ok] - future[ok]).abs().mean(),
            "rank_history": mu_y[ok].corr(future[ok], method="spearman"),
            "rank_implied": implied_y[ok].corr(future[ok], method="spearman"),
        })
    errors = pd.DataFrame(rows).set_index("year")
    for a, b in ((1940, 1988), (1989, 2015), (1940, 2015)):
        part = errors.loc[a:b]
        print(f"Forecast errors {a}-{b}: averages {part['history'].mean():.4f}, implied {part['implied'].mean():.4f}, implied smaller in {(part['implied'] < part['history']).sum()} of {len(part)}, rank correlation averages {part['rank_history'].mean():.3f}, implied {part['rank_implied'].mean():.3f}")
    charts["blm-forecast"] = {
        "type": "line", "format": "percent",
        "title": "Forecast error of the ten-year average return and of the market-implied return of 49 US industries",
        "subtitle": "Average gap with the return of the next ten years, percentage points a year, forecasts made each December from 1940 to 2015",
        "x": [str(y) for y in errors.index],
        "series": [
            {"name": "Ten-year average", "data": [r(v, 4) for v in errors["history"]]},
            {"name": "Implied by market weights", "data": [r(v, 4) for v in errors["implied"]]},
        ],
        "markers": [{"x": "1992", "label": "Black and Litterman"}],
        "source": SOURCE,
        "note": [
            "Each December both forecasts are made for every industry with ten years of returns: the average return above Treasury bills of the 120 months before, and the return implied by the market weights at that date. The error is the gap between each forecast and the industry's average return above Treasury bills over the next ten years, averaged over the industries. The last forecast, of December 2015, is checked against 2016 to 2025.",
            "The implied returns grow with the market's risk. The forecasts of 1940 to 1942 rest on the 1930s, when the market swung far more than later, so they implied returns of about 20% to 35% a year above Treasury bills and missed by more than the averages.",
            f"Neither forecast ranked the industries well: the rank correlation with the next ten years averaged {errors['rank_history'].mean():.2f} for the ten-year averages and {errors['rank_implied'].mean():.2f} for the implied returns.",
        ],
    }

    # 4. Portfolios set each December, 1990 to 2025 and 1941 to 1989
    results = {}
    for first, last in ((1989, 2024), (1940, 1988)):
        out, w = model.backtest(first, last)
        results[first] = out
        gross, _ = model.backtest(first, last, cost=0.0)
        for name, item in out.items():
            s, g = summary(item["returns"]), summary(gross[name]["returns"])
            print(f"{first + 1}-{last + 1} {name}: return {s['return']:.4f} (before costs {g['return']:.4f}), volatility {s['volatility']:.4f}, Sharpe {s['sharpe']:.3f}, $1 to {s['growth']:.1f}, moved a year {item['turnover']:.3f}, holdings {item['holdings']:.1f}")
    tabs = []
    for first, label in ((1989, "1990 to 2025"), (1940, "1941 to 1989")):
        out = results[first]
        index = out["Market"]["returns"].index
        years = sorted({p.year for p in index})
        x = [str(years[0] - 1)] + [str(y) for y in years]
        series = []
        for name in ("Market", "Historical averages", "Black-Litterman"):
            growth = (1 + out[name]["returns"]["return"]).cumprod()
            yearly = [1.0] + [float(growth[growth.index.year == y].iloc[-1]) for y in years]
            series.append({"name": {"Historical averages": "Mean-variance"}.get(name, name), "data": [r(v, 3) for v in yearly]})
        tab = {"label": label, "type": "line", "log": True, "min": 0.5, "format": "price",
               "subtitle": f"Value of $1 with dividends, after trading costs, end of {years[0] - 1} to end of {years[-1]}, log scale", "x": x, "series": series}
        tabs.append(tab)
    charts["blm-growth"] = {
        "type": "tabs",
        "title": "Value of $1 in the US market and in two portfolios of 49 industries set each December",
        "source": SOURCE,
        "note": [
            "Each December the weights are set from the 120 months before and held through the next year, drifting with the returns. The market holds every industry at its market value. Mean-variance and Black-Litterman are long-only mean-variance portfolios with a risk aversion of 2.5 and the same covariance; one uses the ten-year average returns, the other the Black-Litterman returns with those averages as views at the model's default confidence (an uncertainty of each view of 0.05 times its variance).",
            "Every trade costs 0.5% of the amount traded, charged in January. The market is the 49 industries weighted by market value, so it trades only when industries are added or their weights change for other reasons than returns.",
        ],
        "tabs": tabs,
    }

    # 5. How far the views moved the portfolio, by confidence
    levels = [0.05, 0.1, 0.25, 0.5, 0.75]
    away, count = [], []
    for c in levels:
        p = model.portfolios(2025, c)["Black-Litterman"]
        away.append(moved(p, market_w))
        count.append(int((p > 0.005).sum()))
        print(f"Confidence {c}: moved from the market {away[-1]:.3f}, holdings above 0.5%: {count[-1]}, largest {p.max():.3f} ({p.idxmax()})")
    print("Mean-variance on averages, moved from the market:", round(moved(history, market_w), 3))
    for c in (0.05, 0.1, 0.25):
        for first, last in ((1989, 2024), (1940, 1988)):
            out, _ = model.backtest(first, last, confidence=c)
            s = summary(out["Black-Litterman"]["returns"])
            print(f"Black-Litterman at confidence {c}, {first + 1}-{last + 1}: return {s['return']:.4f}, Sharpe {s['sharpe']:.3f}, holdings {out['Black-Litterman']['holdings']:.1f}, moved a year {out['Black-Litterman']['turnover']:.3f}")
    charts["blm-confidence"] = {
        "type": "bar", "format": "percent",
        "title": "Share of the Black-Litterman portfolio of 49 US industries away from the market weights, by confidence in the views",
        "subtitle": "Views: every industry's ten-year average return, December 2025",
        "x": [f"{c:.0%} confidence" for c in levels] + ["Mean-variance, no market start"],
        "xname": "Confidence in each view",
        "series": [{"name": "Share of the portfolio away from the market weights", "data": [r(v, 3) for v in away] + [r(moved(history, market_w), 3)]}],
        "source": SOURCE,
        "note": [
            "Confidence follows Idzorek's method: at 50% each view is as uncertain as the model's default (0.05 times the variance of the view), and towards 100% the expected return moves all the way to the view. Every one of the 49 industries gets a view, its average return above Treasury bills of January 2016 to December 2025.",
            "The share away from the market is half the sum of the absolute differences between the portfolio's weights and the market weights. The last bar is the mean-variance portfolio of the averages themselves.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("Wrote", OUTPUT)


if __name__ == "__main__":
    main()
