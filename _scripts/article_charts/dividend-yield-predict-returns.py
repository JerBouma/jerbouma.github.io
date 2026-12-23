"""The charts of /articles/dividend-yield-predict-returns.

Writes assets/data/article-charts/dividend-yield-predict-returns.json and nothing else. Shiller's
data comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dividend-yield-predict-returns.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dividend-yield-predict-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
YIELD = (
    "The dividend yield is the dividends per share of the S&P Composite index over the past twelve months "
    "divided by the price, which is the average of the daily closes in the month."
)
RETURN = (
    "The return of the next ten years is the growth per year of the real total return price, which reinvests "
    "dividends and is after consumer prices. The last starting month is December 2015, because its ten years end "
    "in December 2025."
)
OVERLAP = "Months overlap, so the 1,740 starting months from 1871 to 2015 hold no more than 15 separate decades."


def values(series, digits: int = 5) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt="percent", digits=4, **extra) -> dict:
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def forward(series: pd.Series, years: int) -> pd.Series:
    return (series.shift(-12 * years) / series) ** (1 / years) - 1


def fit(x: pd.Series, y: pd.Series, start: str, end: str, lags: int) -> dict:
    both = pd.concat([x, y], axis=1).loc[start:end].dropna()
    model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": lags})
    return {"r2": float(model.rsquared), "slope": float(model.params.iloc[1]), "t": float(model.tvalues.iloc[1]), "months": len(both)}


def out_of_sample(x: pd.Series, y: pd.Series, start: str = "1911-01", end: str = "2015-12") -> pd.DataFrame:
    """For every month, a line fitted only on the starting months whose ten years had ended."""
    both = pd.concat([x, y], axis=1, keys=["x", "y"])
    rows = []
    for i, month in enumerate(both.index):
        if month < start or month > end or pd.isna(both["x"].iloc[i]):
            continue
        past = both.iloc[: i - 120 + 1].dropna()
        if len(past) < 240:
            continue
        slope, intercept = np.polyfit(past["x"], past["y"], 1)
        rows.append((month, intercept + slope * both["x"].iloc[i], past["y"].mean(), both["y"].iloc[i]))
    return pd.DataFrame(rows, columns=["month", "forecast", "average", "actual"]).set_index("month")


def oos_r2(table: pd.DataFrame, start: str, end: str) -> float:
    part = table.loc[start:end]
    return float(1 - ((part["actual"] - part["forecast"]) ** 2).mean() / ((part["actual"] - part["average"]) ** 2).mean())


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)

    dividend_yield = shiller["Dividend"] / shiller["Price"]
    log_yield = np.log(dividend_yield)
    payout = shiller["Dividend"].rolling(120).sum() / shiller["Earnings"].rolling(120).sum()
    total = shiller["Real Total Return Price"]
    returns = {years: forward(total, years) for years in (1, 5, 10)}
    dividend_growth = forward(shiller["Real Dividend"], 10)
    next_ten = returns[10]

    # 1. the dividend yield and the payout ratio
    periods = {"1871 to 1949": ("1871", "1949"), "1950 to 1989": ("1950", "1989"), "1990 to 2025": ("1990", "2025")}
    facts["average yield"] = {label: float(dividend_yield.loc[a:b].mean()) for label, (a, b) in periods.items()}
    facts["highest yield"] = (dividend_yield.idxmax(), float(dividend_yield.max()), float(next_ten[dividend_yield.idxmax()]))
    facts["lowest yield"] = (dividend_yield.idxmin(), float(dividend_yield.min()), float(next_ten[dividend_yield.idxmin()]))
    facts["yield December 2025"] = float(dividend_yield["2025-12"])
    facts["months above 3% from 1995"] = int((dividend_yield.loc["1995":] > 0.03).sum())
    facts["payout"] = {month: float(payout[month]) for month in ["1949-12", "1979-12", "1999-12", "2025-12"]}
    one_year_payout = shiller["Dividend"] / shiller["Earnings"]
    facts["payout one year"] = {label: float(one_year_payout.loc[a:b].mean()) for label, (a, b) in {"1871 to 1949": ("1871", "1949"), "1950 to 1979": ("1950", "1979"), "2000 to 2025": ("2000", "2025")}.items()}
    frame = pd.DataFrame({"dy": dividend_yield, "payout": payout})
    out["dy-yield"] = {
        "type": "tabs",
        "title": "Dividend yield of US shares and the share of earnings paid out",
        "subtitle": "Dividend yield of the S&P Composite index on the dividends of the past twelve months, monthly, January 1871 to December 2025; and dividends as a share of earnings over the past ten years, December 1880 to December 2025",
        "note": [
            YIELD,
            "The payout ratio divides the dividends of the past 120 months by the earnings of the same months, so a single year of collapsed earnings, such as 2009, doesn't dominate it.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Dividend yield", chart("line", "Dividend yield", frame, {"dy": "Dividend yield"}, area=True)),
            tab("Payout ratio", chart("line", "Dividends as a share of earnings, past ten years", frame.loc["1880-12":], {"payout": "Payout ratio"})),
        ],
    }

    # 2. the return and the dividend growth of the next ten years by fifth of the yield
    months = pd.DataFrame({"dy": dividend_yield, "r": next_ten, "g": dividend_growth}).loc["1871-01":"2015-12"].dropna()
    groups = months.groupby(pd.qcut(months["dy"], 5, labels=False))
    fifths = pd.DataFrame({
        "from": groups["dy"].min(), "to": groups["dy"].max(), "r": groups["r"].mean(), "g": groups["g"].mean(),
        "months": groups["r"].size(), "losses": groups["r"].apply(lambda r: int((r < 0).sum())),
    })
    facts["fifths"] = fifths.round(4).to_dict("index")
    fifths.index = ["Lowest fifth", "Second", "Third", "Fourth", "Highest fifth"]
    out["dy-fifths"] = {
        **chart("bar", "Return and dividend growth of the next ten years by fifth of the dividend yield", fifths, {"r": "Return", "g": "Dividend growth"}, digits=5),
        "subtitle": "Average return per year after inflation of the S&P Composite index, with dividends reinvested, and average growth per year of real dividends per share over the ten years after each month, for five groups of starting months of equal size sorted by the dividend yield, January 1871 to December 2015",
        "note": [
            f"Each group holds 348 starting months. The dividend yield runs from {fifths['from'].iloc[0]:.1%} to {fifths['to'].iloc[0]:.1%} in the lowest fifth and from {fifths['from'].iloc[4]:.1%} to {fifths['to'].iloc[4]:.1%} in the highest.",
            RETURN,
            OVERLAP,
        ],
        "source": SOURCE,
    }

    # 3. how much of the return and of the dividend growth the yield explained
    horizon = {
        "Return, next year": fit(log_yield, returns[1], "1871-01", "2015-12", 12),
        "Return, next five years": fit(log_yield, returns[5], "1871-01", "2015-12", 60),
        "Return, next ten years": fit(log_yield, next_ten, "1871-01", "2015-12", 120),
        "Dividend growth, next ten years": fit(log_yield, dividend_growth, "1871-01", "2015-12", 120),
        "Price growth, next ten years": fit(log_yield, forward(shiller["Real Price"], 10), "1871-01", "2015-12", 120),
    }
    facts["horizon"] = {k: {kk: round(vv, 4) for kk, vv in v.items()} for k, v in horizon.items()}
    facts["doubling"] = {k: round(v["slope"] * np.log(2), 4) for k, v in horizon.items()}
    # the same line on the decades that don't overlap
    apart = pd.concat([log_yield, next_ten], axis=1).loc["1871-01":"2015-12"].dropna().iloc[::120]
    separate = sm.OLS(apart.iloc[:, 1], sm.add_constant(apart.iloc[:, 0])).fit()
    facts["separate decades"] = {"decades": len(apart), "t": float(separate.tvalues.iloc[1]), "r2": float(separate.rsquared)}
    bars = pd.DataFrame({"r2": {k: v["r2"] for k, v in horizon.items() if not k.startswith("Price")}})
    out["dy-horizon"] = {
        **chart("bar", "Share of later returns and dividend growth explained by the dividend yield", bars, {"r2": "R-squared"}),
        "subtitle": "R-squared of the return per year after inflation of the S&P Composite index over the next year, five years and ten years, and of the growth per year of real dividends over the next ten years, on the logarithm of the dividend yield, starting months January 1871 to December 2015",
        "note": [
            "R-squared is the share of the variation in the later return or growth that a straight line through the logarithm of the dividend yield explains.",
            f"A doubling of the dividend yield went with a return {horizon['Return, next ten years']['slope'] * np.log(2):.1%} a year higher over the next ten years (t-statistic {horizon['Return, next ten years']['t']:.1f}) and dividend growth {abs(horizon['Dividend growth, next ten years']['slope'] * np.log(2)):.1%} a year lower (t-statistic {horizon['Dividend growth, next ten years']['t']:.1f}), with Newey-West standard errors.",
            OVERLAP,
        ],
        "source": SOURCE,
    }

    # 4. a forecast with only the data of the time, before and after Fama and French (1988)
    oos = out_of_sample(log_yield, next_ten)
    facts["out of sample R2"] = {label: oos_r2(oos, a, b) for label, (a, b) in {"1911 to 1987": ("1911-01", "1987-12"), "1988 to 2015": ("1988-01", "2015-12"), "1911 to 2015": ("1911-01", "2015-12")}.items()}
    facts["out of sample error"] = {label: {"forecast": float((oos.loc[a:b, "actual"] - oos.loc[a:b, "forecast"]).abs().mean()), "average": float((oos.loc[a:b, "actual"] - oos.loc[a:b, "average"]).abs().mean())} for label, (a, b) in {"1911 to 1987": ("1911-01", "1987-12"), "1988 to 2015": ("1988-01", "2015-12")}.items()}
    facts["out of sample months"] = oos.loc[["1990-01", "1995-01", "1999-12", "2009-03", "2015-12"]].round(4).to_dict("index")
    facts["in sample by period"] = {label: round(fit(log_yield, next_ten, a, b, 120)["r2"], 4) for label, (a, b) in {"1871 to 1987": ("1871-01", "1987-12"), "1988 to 2015": ("1988-01", "2015-12"), "1871 to 1949": ("1871-01", "1949-12"), "1950 to 2015": ("1950-01", "2015-12")}.items()}
    out["dy-oos"] = {
        **chart("line", "Ten-year return forecast from the dividend yield with the data of the time", oos, {"actual": "Actual return", "forecast": "Forecast from the yield", "average": "Average of earlier decades"}),
        "subtitle": "Return per year after inflation of the S&P Composite index over the ten years after each month, against a forecast from a line of that return on the logarithm of the dividend yield fitted only on the decades that had ended, and the average return of those decades, starting months January 1911 to December 2015",
        "note": [
            "For each month the line is fitted again on the starting months whose ten years had ended by then, from January 1871. The average is the mean return of those same decades.",
            "Eugene Fama and Kenneth French published their test of the dividend yield in 1988. The months from January 1988 are the test after publication.",
            RETURN,
        ],
        "source": SOURCE,
    }

    # 5. the dividend yield against its own past, and CAPE, after 1988
    against_own_past = log_yield - log_yield.rolling(360).mean()
    cape_yield = np.log(1 / shiller["CAPE"])
    measures = {"Dividend yield": log_yield, "Yield against its past 30 years": against_own_past, "CAPE earnings yield": cape_yield}
    tests = {name: out_of_sample(series, next_ten).loc["1988-01":"2015-12"] for name, series in measures.items()}
    check = pd.DataFrame({
        "in": {name: fit(series, next_ten, "1871-01", "2015-12", 120)["r2"] for name, series in measures.items()},
        "oos": {name: oos_r2(table, "1988-01", "2015-12") for name, table in tests.items()},
        "miss": {name: float((table["actual"] - table["forecast"]).abs().mean()) for name, table in tests.items()},
        "miss average": {name: float((table["actual"] - table["average"]).abs().mean()) for name, table in tests.items()},
    })
    facts["check"] = check.round(4).to_dict()
    full_line = sm.OLS(months["r"], sm.add_constant(np.log(months["dy"]))).fit()
    facts["full-history line"] = {month: float(full_line.params.iloc[0] + full_line.params.iloc[1] * log_yield[month]) for month in ["1990-01", "1999-12", "2015-12", "2025-12"]}
    facts["actual"] = {month: float(next_ten[month]) for month in ["1990-01", "1999-12", "2015-12"]}
    out["dy-check"] = {
        "type": "tabs",
        "title": "The dividend yield, the yield against its own past and CAPE",
        "subtitle": "R-squared of the return per year after inflation of the S&P Composite index over the next ten years, starting months January 1871 to December 2015 (from 1901 for the yield against its past); and how far the forecast with the data of the time and the average of earlier decades missed that return, average miss in percentage points a year, starting months January 1988 to December 2015",
        "note": [
            "The yield against its past 30 years is the logarithm of the dividend yield minus its average over the 360 months up to each month. The CAPE earnings yield is the inverse of CAPE, on the logarithm.",
            "Each forecast is fitted only on the decades that had ended, and the average is that of the same decades. The averages differ a little because the yield against its past starts in 1901 and CAPE in 1881.",
            f"On squared misses the out-of-sample R-squared is {check['oos'].iloc[0]:.1%} for the dividend yield, {check['oos'].iloc[1]:.1%} for the yield against its past and {check['oos'].iloc[2]:.1%} for the CAPE earnings yield. Below zero means the average was the better forecast.",
            "The months from 1988 to 2015 hold fewer than three separate decades.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Full history", chart("bar", "R-squared, starting months 1871 to 2015", check, {"in": "R-squared"})),
            tab("Forecasts from 1988", chart("bar", "Average miss of the ten-year return, starting months 1988 to 2015", check, {"miss": "Forecast", "miss average": "Average of earlier decades"}, digits=5)),
        ],
    }
    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
