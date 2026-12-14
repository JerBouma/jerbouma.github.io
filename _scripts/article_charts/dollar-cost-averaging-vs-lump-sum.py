"""The charts of /articles/dollar-cost-averaging-vs-lump-sum.

Writes assets/data/article-charts/dollar-cost-averaging-vs-lump-sum.json and nothing else. Shiller's data,
Kenneth French's daily factors and the Macrohistory Database come through the Finance Toolkit without a key;
the Macrohistory Database needs its non-commercial licence accepted.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/dollar-cost-averaging-vs-lump-sum.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "dollar-cost-averaging-vs-lump-sum"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = (
    "Robert Shiller, US stock market data (monthly); Jordà-Schularick-Taylor Macrohistory Database (release 6), "
    "CC BY-NC-SA 4.0, and Kenneth French Data Library for the bill rate; data to December 2025"
)
SOURCE_JST = "Jordà-Schularick-Taylor Macrohistory Database (release 6), CC BY-NC-SA 4.0, data to 2020"
RULES = (
    "The lump sum goes into the S&P Composite index in the starting month, with dividends reinvested. The averaged "
    "plan puts the same amount in by equal monthly instalments from that month on, and the part not yet invested "
    "earns the bill rate. Both are compared one month after the last instalment."
)
CASH = (
    "The bill rate is the yearly US rate of the Macrohistory Database, spread over the months, until June 1926 and "
    "Kenneth French's one-month Treasury bill after that."
)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def plans(stocks: pd.Series, bills: pd.Series, instalments: int, horizon: int | None = None) -> pd.DataFrame:
    """End value of $1 for a lump sum, an averaged plan and a fixed mix, from every month."""
    horizon = horizon or instalments
    share = np.cumprod(np.r_[1, 1 + stocks.to_numpy()[1:]])
    cash = np.cumprod(np.r_[1, 1 + bills.to_numpy()[1:]])
    count = len(share) - horizon
    i = np.arange(count)
    averaged = sum(cash[i + k] / cash[i] * share[i + horizon] / share[i + k] for k in range(instalments)) / instalments
    exposure = (instalments + 1) / (2 * instalments)
    mix = np.ones(count)
    for k in range(1, horizon + 1):
        mix *= 1 + exposure * stocks.to_numpy()[i + k] + (1 - exposure) * bills.to_numpy()[i + k]
    out = pd.DataFrame(
        {"lump": share[i + horizon] / share[i], "averaged": averaged, "mix": mix, "cash": cash[i + horizon] / cash[i]},
        index=stocks.index[:count],
    )
    out["gap"] = out["lump"] / out["averaged"] - 1
    return out


def summary(frame: pd.DataFrame) -> dict:
    gap = frame["gap"]
    return {
        "periods": len(gap), "lump sum ahead": round(float((gap > 0).mean()), 4), "mean": round(float(gap.mean()), 4),
        "median": round(float(gap.median()), 4), "when ahead": round(float(gap[gap > 0].mean()), 4),
        "when behind": round(float(gap[gap < 0].mean()), 4),
        "max": (str(gap.idxmax()), round(float(gap.max()), 3)), "min": (str(gap.idxmin()), round(float(gap.min()), 3)),
    }


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1871-01":"2025-12"]
    shiller.index = shiller.index.astype(str)
    stocks = (shiller["Price"] + shiller["Dividend"] / 12) / shiller["Price"].shift(1) - 1

    bills_yearly = economics.get_long_run_asset_returns(asset_class="bills", accept_licence=True).astype(float)
    equity_yearly = economics.get_long_run_asset_returns(asset_class="equity", accept_licence=True).astype(float)
    for frame in (bills_yearly, equity_yearly):
        frame.index = [int(str(year)[:4]) for year in frame.index]

    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors.index = factors.index.to_timestamp()
    factors = factors.loc[:"2025-12-31"]
    daily = pd.DataFrame({"market": factors["Mkt-RF"] + factors["RF"], "bills": factors["RF"]})
    monthly = (1 + daily).groupby(daily.index.to_period("M")).prod() - 1
    monthly.index = monthly.index.astype(str)

    early = [month for month in shiller.index if month < "1926-07"]
    bills = pd.concat([
        pd.Series({month: (1 + bills_yearly.loc[int(month[:4]), "United States"]) ** (1 / 12) - 1 for month in early}),
        monthly["bills"].loc["1926-07":],
    ])
    year = plans(stocks, bills, 12)
    gap = year["gap"]
    facts["12 instalments"] = summary(year)
    facts["big wins of averaging"] = gap[gap < -0.15].index.str[:4].value_counts().sort_index().to_dict()
    facts["share with a gap beyond 15%"] = (round(float((gap < -0.15).mean()), 4), round(float((gap > 0.15).mean()), 4))

    # 1. the gap after a year, from every starting month
    out["dca-gap"] = {
        "type": "line",
        "title": "Lump sum against twelve monthly instalments, difference in value after a year",
        "subtitle": "Value of a lump sum relative to twelve equal monthly instalments, one year after the starting month, US shares with dividends, starting months January 1871 to December 2024",
        "x": list(gap.index),
        "series": [{"name": "Lump sum against averaged plan", "data": values(gap)}],
        "format": "percent",
        "area": True,
        "note": [
            RULES,
            CASH,
            "Above zero the lump sum was worth more. The difference in percent stays the same for as long as both remain fully invested, and inflation doesn't change it.",
        ],
        "source": SOURCE,
    }

    # 2. the length of the plan
    lengths = [2, 3, 6, 9, 12, 18, 24, 30, 36]
    by_length = {n: summary(plans(stocks, bills, n)) for n in lengths}
    facts["by length"] = by_length
    x = [str(n) for n in lengths]
    out["dca-length"] = {
        "type": "tabs",
        "title": "Lump sum against averaging, by number of monthly instalments",
        "subtitle": "All starting months from January 1871, plans of 2 to 36 equal monthly instalments, compared one month after the last instalment, US shares with dividends",
        "note": [RULES, CASH],
        "source": SOURCE,
        "tabs": [
            {"type": "bar", "label": "How often", "title": "Share of starting months in which the lump sum was worth more", "x": x,
             "xname": "Monthly instalments", "series": [{"name": "Lump sum ahead", "data": values([by_length[n]["lump sum ahead"] for n in lengths])}],
             "format": "percent"},
            {"type": "bar", "label": "How much", "title": "Average difference in value when the lump sum was ahead and when it was behind", "x": x,
             "xname": "Monthly instalments",
             "series": [{"name": "When ahead", "data": values([by_length[n]["when ahead"] for n in lengths])},
                        {"name": "When behind", "data": values([by_length[n]["when behind"] for n in lengths])}],
             "format": "percent"},
        ],
    }

    # 3. risk, against a fixed mix with the same average amount in shares
    risk = {}
    for name in ("lump", "averaged", "mix"):
        r = year[name] - 1
        excess = year[name] - year["cash"]
        risk[name] = {"average": r.mean(), "sd": r.std(), "fifth": r.quantile(0.05), "worst": r.min(),
                      "loss share": (r < 0).mean(), "sharpe": excess.mean() / excess.std(), "excess": excess.mean(), "worst start": r.idxmin()}
    facts["risk"] = {k: {a: (round(float(b), 4) if not isinstance(b, str) else b) for a, b in v.items()} for k, v in risk.items()}
    facts["fixed mix ahead of averaging"] = round(float((year["mix"] > year["averaged"]).mean()), 4)
    lost = year[year["lump"] < 1]
    facts["averaging ahead when the lump sum lost"] = round(float((lost["gap"] < 0).mean()), 4)
    tenth = year[year["lump"] < year["lump"].quantile(0.1)]
    facts["worst tenth of lump sums"] = {c: round(float(tenth[c].mean() - 1), 4) for c in ("lump", "averaged", "mix")}
    names = {"lump": "Lump sum", "averaged": "12 instalments", "mix": "Fixed 54% mix"}
    measures = {"average": "Average", "sd": "Std. deviation", "fifth": "5% tail", "worst": "Worst"}
    out["dca-risk"] = {
        "type": "bar",
        "title": "Return and risk over the first year of a lump sum, an averaged plan and a fixed mix",
        "subtitle": "One-year return from every starting month, January 1871 to December 2024, US shares with dividends and bills, nominal",
        "x": list(measures.values()),
        "series": [{"name": names[k], "data": values([risk[k][m] for m in measures])} for k in names],
        "format": "percent",
        "note": [
            RULES,
            "A plan of twelve instalments has 54.2% of the money in shares on average over the year (one twelfth in the first month, all of it in the last). The fixed mix holds that share from the first month and is brought back to it every month.",
            "Return above bills per unit of risk (Sharpe ratio) over the year: {0:.2f} for averaging, {1:.2f} for the fixed mix and {2:.2f} for the lump sum.".format(*(risk[k]["sharpe"] for k in ("averaged", "mix", "lump"))),
            "5% tail: in 5% of the starting months the return was lower than this. Worst: the lowest return of all starting months.",
            CASH,
        ],
        "source": SOURCE,
    }

    # 4. does the starting point help to choose?
    def share_ahead(groups) -> pd.Series:
        return gap.groupby(groups).agg(lambda g: (g > 0).mean())

    decades = pd.Series([f"{m[:3]}0s" for m in gap.index], index=gap.index)
    by_decade = share_ahead(decades)
    cape = shiller["CAPE"].reindex(gap.index).dropna()
    fifth = pd.qcut(cape, 5, labels=False)
    edges = [(cape[fifth == k].min(), cape[fifth == k].max()) for k in range(5)]
    cape_names = [f"{low:.1f} to {high:.1f}" for low, high in edges]
    by_cape = gap.reindex(cape.index).groupby(fifth).agg(lambda g: (g > 0).mean())
    facts["by CAPE fifth"] = {cape_names[k]: summary(year.loc[fifth[fifth == k].index]) for k in range(5)}
    level = (1 + stocks.fillna(0)).cumprod()
    below = (level / level.cummax() - 1).reindex(gap.index)
    peak_names = ["At a record", "Up to 10% below", "10% to 20% below", "Over 20% below"]
    place = pd.Series(np.select([below >= 0, below > -0.1, below > -0.2], [0, 1, 2], 3), index=gap.index)
    by_peak = share_ahead(place)
    facts["by distance from the record"] = {peak_names[k]: summary(year[place == k]) for k in range(4)}
    facts["by decade"] = by_decade.round(4).to_dict()
    for start, end in (("1871-01", "1925-12"), ("1926-01", "1978-12"), ("1871-01", "1979-06"), ("1979-07", "2024-12")):
        facts[f"starts {start} to {end}"] = summary(year.loc[start:end])

    def ahead(label, title, x, data, xname):
        spec = {"type": "bar", "label": label, "title": title, "x": x,
                "series": [{"name": "Lump sum ahead", "data": values(data)}], "format": "percent"}
        return {**spec, "xname": xname} if xname else spec

    out["dca-start"] = {
        "type": "tabs",
        "title": "Share of starting months in which the lump sum beat twelve instalments, by starting point",
        "subtitle": "Share of starting months in which the lump sum was worth more after a year, US shares with dividends, starting months January 1871 (CAPE: January 1881) to December 2024",
        "note": [
            RULES,
            "CAPE is Shiller's price over ten-year average real earnings in the starting month, split into five groups with the same number of months. The record is the highest earlier level of the index with dividends reinvested, on monthly averages. The 2020s run to December 2024.",
            CASH,
        ],
        "source": SOURCE,
        "tabs": [
            ahead("Market level", "Lump sum ahead, by distance from the record high", peak_names, by_peak, "Index in the starting month"),
            ahead("Valuation", "Lump sum ahead, by CAPE in the starting month", cape_names, by_cape, "CAPE in the starting month"),
            ahead("Decade", "Lump sum ahead, by decade of the starting month", list(by_decade.index), by_decade, None),
        ],
    }

    # 5. sixteen markets, three yearly instalments
    result, pooled = {}, []
    for country in equity_yearly.columns:
        frame = pd.DataFrame({"equity": 1 + equity_yearly[country], "bills": 1 + bills_yearly[country]})
        e1, e2, e3 = (frame["equity"].shift(-k) for k in range(3))
        b1, b2 = frame["bills"], frame["bills"].shift(-1)
        lump = e1 * e2 * e3
        ratio = (lump / ((lump + b1 * e2 * e3 + b1 * b2 * e3) / 3) - 1).dropna()
        result[country] = {"starts": len(ratio), "first": int(ratio.index[0]), "ahead": float((ratio > 0).mean()), "median": float(ratio.median()), "worst": (int(ratio.idxmin()), round(float(ratio.min()), 3))}
        pooled.append(ratio)
    markets = pd.DataFrame(result).T.sort_values("ahead", ascending=False)
    pooled = pd.concat(pooled)
    facts["markets"] = markets.to_dict("index")
    facts["markets pooled"] = {"starts": len(pooled), "ahead": round(float((pooled > 0).mean()), 4), "median": round(float(pooled.median()), 4)}
    out["dca-markets"] = {
        "type": "hbar",
        "title": "Share of starting years in which the lump sum beat three yearly instalments in 16 stock markets",
        "subtitle": "Share of starting years in which the lump sum was worth more after three years, shares with dividends, local currency, from the start of each series (1870 to 1900) to 2020",
        "x": list(markets.index),
        "series": [{"name": "Lump sum ahead", "data": values(markets["ahead"])}],
        "format": "percent",
        "highlight": list(markets.index).index("United States"),
        "note": [
            "The lump sum goes in at the start of the first year. The averaged plan puts in a third at the start of each of three years, and the part not yet invested earns the country's bill rate. Both are compared at the end of the third year.",
            "Only starting years with a return on shares and bills in all three years count. Periods overlap by two years, and the 16 markets move together.",
        ],
        "source": SOURCE_JST,
    }

    # where it misleads: the average cost, monthly averages, idle cash, overlapping periods, longer horizons
    price = shiller["Price"].to_numpy()
    starts = np.array([price[i:i + 12] for i in range(len(price) - 12)])
    cost, plain = 12 / (1 / starts).sum(axis=1), starts.mean(axis=1)
    facts["average cost below average price"] = {"share": round(float((cost < plain).mean()), 4), "mean saving": round(float((1 - cost / plain).mean()), 5),
                                                 "first price below average cost": round(float((starts[:, 0] < cost).mean()), 4)}
    market = plans(monthly["market"], monthly["bills"], 12)
    facts["French month-end data"] = {"first": market.index[0], "French": summary(market), "Shiller, same months": summary(year.reindex(market.index)),
                                      "sd": market[["lump", "averaged", "mix"]].std().round(4).to_dict(), "mean": (market[["lump", "averaged", "mix"]].mean() - 1).round(4).to_dict()}
    facts["cash earns nothing"] = summary(plans(stocks, bills * 0, 12))
    facts["January starts only"] = summary(year[year.index.str.endswith("-01")])
    facts["without starts in 1929-1933"] = summary(year[~year.index.str[:4].isin(["1929", "1930", "1931", "1932", "1933"])])
    facts["examples"] = {m: year.loc[m].round(4).to_dict() for m in ("1929-09", "1931-08", "1933-03", "1987-08", "2000-03", "2008-05", "2009-03")}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
