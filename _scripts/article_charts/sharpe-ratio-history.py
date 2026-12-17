"""The charts of /articles/sharpe-ratio-history.

Writes assets/data/article-charts/sharpe-ratio-history.json and nothing else. The US market return and the Treasury
bill rate come from Kenneth French's data library, the ten-year Treasury yield from Robert Shiller's data and the
yearly returns of shares, government bonds, housing and bills in 16 markets from the Jorda-Schularick-Taylor
Macrohistory Database, all through the Finance Toolkit:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sharpe-ratio-history.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sharpe-ratio-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US_SOURCE = (
    "Kenneth French, Data Library (US market and one-month Treasury bills); Robert Shiller, US stock market data "
    "(ten-year Treasury yield); data to 31 December 2025"
)
JST_SOURCE = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly returns in 16 markets, data to 2020"
NAMES = {"Stocks": "US shares", "Bonds": "Ten-year Treasury bonds", "60/40": "60/40 mix"}


def us_monthly() -> pd.DataFrame:
    toolkit = Toolkit(["^GSPC"], start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "RF"], period="monthly").loc[:"2025-12"]
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=None)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    rate = shiller["Long Interest Rate"]
    half = rate / 2
    bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
    data = pd.DataFrame({"Stocks": factors["Mkt-RF"] + factors["RF"], "Bonds": bonds, "Bills": factors["RF"]})
    data = data.loc["1926-07":"2025-12"]
    data["60/40"] = 0.6 * data["Stocks"] + 0.4 * data["Bonds"]
    return data


def sharpe(excess: pd.DataFrame) -> pd.Series:
    return excess.mean() / excess.std()


def jst() -> dict:
    economics = Economics(start_date="1870-01-01", end_date="2020-12-31")
    out = {}
    for asset in ("equity", "bonds", "housing", "bills"):
        data = economics.get_long_run_asset_returns(asset_class=asset, real=True, accept_licence=True, rounding=None)
        data.index = [int(str(year)[:4]) for year in data.index]
        out[asset] = data.loc[1870:2020]
    return out


def r(x, digits=2):
    return None if pd.isna(x) else round(float(x), digits)


def main() -> None:
    charts = {}
    monthly = us_monthly()
    yearly = (1 + monthly).groupby(monthly.index.year).prod() - 1
    yearly = yearly.loc[1927:2025]
    excess = yearly[["Stocks", "Bonds", "60/40"]].sub(yearly["Bills"], axis=0)

    full = sharpe(excess)
    before, after = sharpe(excess.loc[1927:1965]), sharpe(excess.loc[1966:2025])
    compound = (1 + yearly).prod() ** (1 / len(yearly)) - 1
    vol = yearly.std()
    labels = [NAMES[c] for c in ["Stocks", "Bonds", "60/40"]]
    print("US 1927-2025 sharpe", full.round(3).to_dict(), "before", before.round(3).to_dict(), "after", after.round(3).to_dict())
    print("compound", compound.round(4).to_dict(), "vol", vol.round(4).to_dict(), "mean excess", excess.mean().round(4).to_dict())
    peg = excess.loc[1942:1951]
    print("1942-1951 bonds", r(sharpe(peg)["Bonds"]), "vol", r(peg["Bonds"].std(), 4), "mean", r(peg["Bonds"].mean(), 4))
    print("1937-1946 bonds", r(sharpe(excess.loc[1937:1946])["Bonds"]))
    print("corr 1927-1999", r(excess.loc[:1999, ["Stocks", "Bonds"]].corr().iloc[0, 1], 2), "2000-2025",
          r(excess.loc[2000:, ["Stocks", "Bonds"]].corr().iloc[0, 1], 2), "2000-2025 sharpe", sharpe(excess.loc[2000:]).round(3).to_dict())
    se10 = np.sqrt((1 + full["Stocks"] ** 2 / 2) / 10)
    se99 = np.sqrt((1 + full["Stocks"] ** 2 / 2) / len(excess))
    print("standard error 10 years", r(se10), "99 years", r(se99), "range", r(full["Stocks"] - 2 * se10, 2), r(full["Stocks"] + 2 * se10, 2))

    charts["shr-us"] = {
        "type": "tabs",
        "title": "Sharpe ratio of US shares, bonds and a 60/40 mix",
        "source": US_SOURCE,
        "note": [
            "The Sharpe ratio is the average yearly return above one-month Treasury bills divided by the standard deviation of that excess return, from calendar-year returns. Bills are the yardstick, so their own excess return is zero.",
            "Shares are the whole US market with dividends. The bond is a ten-year Treasury bought at par each month at Shiller's yield and sold a month later. The 60/40 mix is set back to 60% shares and 40% bonds every month. Before 1953 Shiller's yields are yearly values spread over the months, which makes the bond return smoother than it was.",
        ],
        "tabs": [
            {
                "type": "bar", "label": "1927-2025", "title": "Sharpe ratio, 1927 to 2025", "x": labels, "format": "ratio",
                "series": [{"name": "Sharpe ratio", "data": [r(full[c]) for c in ["Stocks", "Bonds", "60/40"]]}],
                "subtitle": "Average yearly return above Treasury bills per unit of volatility, calendar years 1927 to 2025",
            },
            {
                "type": "bar", "label": "Return and risk", "title": "Return and volatility per year, 1927 to 2025", "x": labels + ["Treasury bills"], "format": "percent",
                "series": [
                    {"name": "Compound return per year", "data": [r(compound[c], 4) for c in ["Stocks", "Bonds", "60/40", "Bills"]]},
                    {"name": "Volatility", "data": [r(vol[c], 4) for c in ["Stocks", "Bonds", "60/40", "Bills"]]},
                ],
                "subtitle": "Calendar-year returns in dollars, before inflation, 1927 to 2025",
            },
            {
                "type": "bar", "label": "Before and after 1966", "title": "Sharpe ratio before and after Sharpe's paper", "x": labels, "format": "ratio",
                "series": [
                    {"name": "1927-1965", "data": [r(before[c]) for c in ["Stocks", "Bonds", "60/40"]]},
                    {"name": "1966-2025", "data": [r(after[c]) for c in ["Stocks", "Bonds", "60/40"]]},
                ],
                "subtitle": "Average yearly return above Treasury bills per unit of volatility, 1927 to 1965 and 1966 to 2025",
            },
        ],
    }

    # rolling ten-year Sharpe ratio from monthly returns, from 1953 when Shiller's yields become monthly
    recent = monthly.loc["1953-01":]
    ex = recent[["Stocks", "Bonds", "60/40"]].sub(recent["Bills"], axis=0)
    rolling = (ex.rolling(120).mean() * 12 / (ex.rolling(120).std() * np.sqrt(12))).dropna()
    print("rolling windows", len(rolling), "bonds above stocks", r((rolling["Bonds"] > rolling["Stocks"]).mean()),
          "60/40 above stocks", r((rolling["60/40"] > rolling["Stocks"]).mean()), "stocks below 0", r((rolling["Stocks"] < 0).mean()),
          "bonds below 0", r((rolling["Bonds"] < 0).mean()))
    for c in rolling:
        print(c, "min", r(rolling[c].min(), 2), rolling[c].idxmin(), "max", r(rolling[c].max(), 2), rolling[c].idxmax())
    print("stocks min after 2000", r(rolling["Stocks"].loc["2000":].min(), 2), rolling["Stocks"].loc["2000":].idxmin(),
          "end 2025", rolling.iloc[-1].round(2).to_dict())
    charts["shr-rolling"] = {
        "type": "line",
        "title": "Ten-year Sharpe ratio of US shares, bonds and a 60/40 mix",
        "subtitle": "Monthly returns above Treasury bills over the past ten years, annualised, windows ending December 1962 to December 2025",
        "source": US_SOURCE,
        "note": [
            f"Each point is the Sharpe ratio of the 120 months up to that month. The windows start in 1953, the first year in which Shiller's ten-year yield is a monthly series.",
            f"With independent returns, a Sharpe ratio measured over ten years has a standard error of about {se10:.2f} (Lo, 2002), against about {se99:.2f} over the 99 years from 1927. Two windows ending a few years apart share most of their months, so the line moves slowly.",
        ],
        "format": "ratio",
        "x": [str(p) for p in rolling.index],
        "series": [{"name": NAMES[c], "data": [r(v) for v in rolling[c]]} for c in ["Stocks", "Bonds", "60/40"]],
        "markers": [
            {"x": "1974-09", "label": "1974 bear market"},
            {"x": "1981-10", "label": "Volcker's rates"},
            {"x": "2008-12", "label": "2008 crisis"},
            {"x": "2022-12", "label": "2022 rate rises"},
        ],
    }

    # 16 markets, Jorda-Schularick-Taylor
    data = jst()
    markets = list(data["equity"].columns)
    rows = {}
    for m in markets:
        bills = data["bills"][m]
        row = {}
        for asset in ("equity", "bonds", "housing"):
            x = (data[asset][m] - bills).dropna()
            row[asset] = x.mean() / x.std()
            for name, (lo, hi) in {"early": (1870, 1965), "late": (1966, 2020)}.items():
                y = x.loc[lo:hi]
                row[f"{asset}_{name}"] = y.mean() / y.std()
        h = data["housing"][m].dropna()
        rho = h.autocorr()
        unsmoothed = ((h - rho * h.shift(1)) / (1 - rho)).dropna()
        u = (unsmoothed - bills).dropna()
        row["housing_unsmoothed"] = u.mean() / u.std()
        row["rho"] = rho
        rows[m] = row
    table = pd.DataFrame(rows).T
    med = table.median()
    print("16 markets median", med.round(3).to_dict())
    print("equity above bonds", int((table["equity"] > table["bonds"]).sum()), "early", int((table["equity_early"] > table["bonds_early"]).sum()),
          "late", int((table["equity_late"] > table["bonds_late"]).sum()))
    print("housing above equity", int((table["housing"] > table["equity"]).sum()), "unsmoothed above equity",
          int((table["housing_unsmoothed"] > table["equity"]).sum()))
    print(table[["equity", "bonds", "housing", "housing_unsmoothed", "rho"]].round(3).sort_values("equity").to_string())
    vols = {a: (data[a] - data["bills"]).std().median() for a in ("equity", "bonds", "housing")}
    means = {a: (data[a] - data["bills"]).mean().median() for a in ("equity", "bonds", "housing")}
    print("median vol", {k: r(v, 3) for k, v in vols.items()}, "median mean excess", {k: r(v, 3) for k, v in means.items()})

    order = table.sort_values("equity", ascending=False).index.tolist()
    charts["shr-markets"] = {
        "type": "tabs",
        "title": "Sharpe ratio of shares and government bonds in 16 markets",
        "source": JST_SOURCE,
        "note": [
            "Each ratio is the average yearly total return above short-term bills divided by the standard deviation of that excess return, after inflation in each market's own currency, over the years the database has for that market from 1870 to 2020, where it ends.",
            "The US ratio here, 0.36, is lower than the 0.44 from Kenneth French's data, partly because these returns start in 1871 and include the decades before the First World War, when shares earned less above bills, and partly because the database's bill rates are higher before 1950. Neither changes the ranking.",
            "Returns after inflation keep the German hyperinflation of 1922 from swamping the average: in nominal terms German shares rose more than 20-fold that year. Years without data are left out, among them 1923 in Germany and gaps around the world wars, and some markets start later.",
        ],
        "tabs": [
            {
                "type": "bar", "label": "By market", "title": "Sharpe ratio by market, 1870 to 2020", "x": order, "format": "ratio",
                "series": [
                    {"name": "Shares", "data": [r(table.loc[m, "equity"]) for m in order]},
                    {"name": "Government bonds", "data": [r(table.loc[m, "bonds"]) for m in order]},
                ],
                "subtitle": "Average yearly return above bills per unit of volatility, after inflation, local currency, 1870 to 2020",
            },
            {
                "type": "bar", "label": "Before and after 1966", "title": "Median Sharpe ratio of 16 markets before and after 1966", "x": ["Shares", "Government bonds"], "format": "ratio",
                "series": [
                    {"name": "1870-1965", "data": [r(med["equity_early"]), r(med["bonds_early"])]},
                    {"name": "1966-2020", "data": [r(med["equity_late"]), r(med["bonds_late"])]},
                ],
                "subtitle": "Median of the 16 markets, average yearly return above bills per unit of volatility, after inflation",
            },
        ],
    }

    order_h = table.sort_values("housing", ascending=False).index.tolist()
    charts["shr-housing"] = {
        "type": "bar",
        "title": "Sharpe ratio of housing, as measured and unsmoothed, and of shares",
        "subtitle": "Average yearly return above bills per unit of volatility, after inflation, local currency, 1870 to 2020",
        "source": JST_SOURCE,
        "note": [
            "Housing returns are the change in a national house price index plus rents after costs. An index of appraisals and transaction prices moves more slowly than the price of any single house, so one year's return partly repeats the last: the median correlation between one year and the next is "
            f"{med['rho']:.2f}.",
            "Unsmoothed uses the method of David Geltner: each year's return minus that correlation times last year's, divided by one minus the correlation. It assumes the smoothing works the same way in every year.",
        ],
        "format": "ratio",
        "x": order_h,
        "series": [
            {"name": "Housing", "data": [r(table.loc[m, "housing"]) for m in order_h]},
            {"name": "Unsmoothed housing", "data": [r(table.loc[m, "housing_unsmoothed"]) for m in order_h]},
            {"name": "Shares", "data": [r(table.loc[m, "equity"]) for m in order_h]},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
