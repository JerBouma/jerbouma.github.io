"""The charts of /articles/fed-model-valuation.

Writes assets/data/article-charts/fed-model-valuation.json and nothing else. Shiller's data
comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/fed-model-valuation.py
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

SLUG = "fed-model-valuation"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
YIELDS = (
    "The earnings yield is the earnings per share of the S&P Composite index over the past twelve months divided "
    "by the price, the inverse of the trailing P/E. The bond yield is the long-term US government bond yield in "
    "Shiller's data, the 10-year Treasury yield from 1953."
)
RETURN = (
    "The return of the next ten years is the growth per year of the real total return price, which reinvests "
    "dividends and is after consumer prices. The last starting month is December 2015, because its ten years end "
    "in December 2025."
)
OVERLAP = "Months overlap, so the 672 starting months from 1960 to 2015 hold fewer than six separate decades."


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


def r_squared(x: pd.Series, y: pd.Series, start: str, end: str) -> float:
    both = pd.concat([x, y], axis=1).loc[start:end].dropna()
    return float(np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2)


def correlation(x: pd.Series, y: pd.Series, start: str, end: str) -> float:
    return float(pd.concat([x, y], axis=1).loc[start:end].dropna().corr().iloc[0, 1])


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)

    earnings_yield = shiller["Earnings"] / shiller["Price"]
    bond_yield = shiller["Long Interest Rate"]
    gap = earnings_yield - bond_yield
    cape_yield = 1 / shiller["CAPE"]
    cpi = shiller["Consumer Price Index"]
    inflation = cpi / cpi.shift(12) - 1
    inflation_ten = (cpi / cpi.shift(120)) ** (1 / 10) - 1
    real_gap = earnings_yield - (bond_yield - inflation_ten)
    total = shiller["Real Total Return Price"]
    next_ten = (total.shift(-120) / total) ** (1 / 10) - 1

    # 1. the two yields, the gap and the rolling correlation
    rolling = earnings_yield.rolling(120).corr(bond_yield)
    frame = pd.DataFrame({"ep": earnings_yield, "y": bond_yield, "gap": gap, "corr": rolling})
    for label, (start, end) in {"1871 to 1959": ("1871-01", "1959-12"), "1960 to 1997": ("1960-01", "1997-12"), "1998 to 2025": ("1998-01", "2025-12")}.items():
        facts[f"correlation {label}"] = correlation(earnings_yield, bond_yield, start, end)
    facts["peak rolling correlation"] = (rolling.loc["1960":].idxmax(), float(rolling.loc["1960":].max()))
    facts["average gap 1871 to 1959"] = float(gap.loc["1871-01":"1959-12"].mean())
    facts["average gap 1960 to 2025"] = float(gap.loc["1960-01":"2025-12"].mean())
    out["fm-yields"] = {
        "type": "tabs",
        "title": "Earnings yield of US shares and the 10-year bond yield",
        "subtitle": "Earnings yield of the S&P Composite index on trailing twelve-month earnings and the long-term US government bond yield, monthly, January 1871 to December 2025; the gap between them; and their correlation over the past ten years",
        "note": [
            YIELDS,
            "The gap is the earnings yield minus the bond yield. The Fed model reads a positive gap as shares cheap against bonds and a negative gap as shares dear.",
            "The rolling correlation uses the 120 months up to each month.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Both yields", chart("line", "Earnings yield and bond yield", frame, {"ep": "Earnings yield", "y": "10-year bond yield"})),
            tab("Gap", chart("line", "Earnings yield minus bond yield", frame, {"gap": "Gap"}, area=True)),
            tab("Correlation", chart("line", "Ten-year correlation of the two yields", frame.loc["1880-12":], {"corr": "Correlation"}, "ratio", 3)),
        ],
    }

    # 2. how much of the return of the next ten years each measure explained
    measures = {"Earnings yield": earnings_yield, "Fed model gap": gap, "Bond yield": bond_yield, "Gap with a real bond yield": real_gap}
    fits = {}
    for label, (start, end) in {"1881 to 2015": ("1881-01", "2015-12"), "1960 to 2015": ("1960-01", "2015-12")}.items():
        fits[label] = {name: r_squared(series, next_ten, start, end) for name, series in measures.items()}
    fits = pd.DataFrame(fits)
    facts["fits"] = fits.round(4).to_dict()
    both = pd.concat([earnings_yield, bond_yield, next_ten], axis=1, keys=["ep", "y", "r"]).loc["1881-01":"2015-12"].dropna()
    model = sm.OLS(both["r"], sm.add_constant(both[["ep", "y"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 120})
    facts["bond yield added to earnings yield"] = {"coefficient": float(model.params["y"]), "t": float(model.tvalues["y"]), "ep": float(model.params["ep"]), "ep t": float(model.tvalues["ep"])}
    single = {}
    for name, series in measures.items():
        sample = pd.concat([series, next_ten], axis=1, keys=["x", "r"]).loc["1960-01":"2015-12"].dropna()
        single[name] = float(sm.OLS(sample["r"], sm.add_constant(sample["x"])).fit(cov_type="HAC", cov_kwds={"maxlags": 120}).tvalues["x"])
    facts["t-statistics 1960 to 2015"] = single
    out["fm-fit"] = {
        "type": "tabs",
        "title": "Share of the return of the next ten years explained",
        "subtitle": "R-squared of the return per year after inflation of the S&P Composite index over the ten years after each month on the earnings yield, the Fed model gap, the bond yield and the gap with a bond yield after inflation, starting months January 1881 to December 2015 and January 1960 to December 2015",
        "note": [
            RETURN,
            "The gap with a real bond yield takes the average inflation of the past ten years off the bond yield before it is compared with the earnings yield.",
            f"{OVERLAP} With standard errors that allow for this (Newey-West, 120 lags), the t-statistic from 1960 to 2015 is {single['Earnings yield']:.1f} for the earnings yield, {single['Fed model gap']:.1f} for the Fed model gap and {single['Bond yield']:.1f} for the bond yield. With both yields in one regression from 1881 to 2015 it is {model.tvalues['ep']:.1f} for the earnings yield and {model.tvalues['y']:.2f} for the bond yield.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("1960 to 2015", chart("bar", "R-squared, starting months 1960 to 2015", fits, {"1960 to 2015": "R-squared"})),
            tab("1881 to 2015", chart("bar", "R-squared, starting months 1881 to 2015", fits, {"1881 to 2015": "R-squared"})),
        ],
    }

    # 3. the return of the next ten years by fifth of the gap and of the earnings yield
    months = pd.DataFrame({"gap": gap, "ep": earnings_yield, "r": next_ten}).loc["1960-01":"2015-12"].dropna()
    fifths = {}
    for column in ["gap", "ep"]:
        groups = months.groupby(pd.qcut(months[column], 5, labels=False))
        fifths[column] = pd.DataFrame({
            "from": groups[column].min(), "to": groups[column].max(), "average": groups["r"].mean(),
            "months": groups["r"].size(), "losses": groups["r"].apply(lambda r: int((r < 0).sum())),
        })
        facts[f"fifths {column}"] = fifths[column].round(4).to_dict("index")
    names = ["Lowest fifth", "Second", "Third", "Fourth", "Highest fifth"]
    table = pd.DataFrame({"gap": fifths["gap"]["average"].to_numpy(), "ep": fifths["ep"]["average"].to_numpy()}, index=names)
    out["fm-fifths"] = {
        "type": "bar",
        "title": "Return of the next ten years by fifth of the Fed model gap and of the earnings yield",
        "subtitle": "Average return per year after inflation of the S&P Composite index over the ten years after each month, with dividends reinvested, for five groups of starting months of equal size sorted by the Fed model gap and by the earnings yield, January 1960 to December 2015",
        "x": names,
        "series": [{"name": "Sorted by the Fed model gap", "data": values(table["gap"], 4)}, {"name": "Sorted by the earnings yield", "data": values(table["ep"], 4)}],
        "format": "percent",
        "note": [
            f"Each group holds 134 or 135 starting months. The Fed model gap runs from {fifths['gap']['from'].iloc[0]:.1%} in the lowest fifth to {fifths['gap']['to'].iloc[-1]:.1%} in the highest, the earnings yield from {fifths['ep']['from'].iloc[0]:.1%} to {fifths['ep']['to'].iloc[-1]:.1%}.",
            RETURN,
        ],
        "source": SOURCE,
    }

    # 4. inflation and the two yields
    frame = pd.DataFrame({"ep": earnings_yield, "y": bond_yield, "infl": inflation}).loc["1960-01":"2025-12"]
    facts["correlation earnings yield inflation 1960 to 2025"] = correlation(earnings_yield, inflation, "1960-01", "2025-12")
    facts["correlation bond yield ten-year inflation 1960 to 2025"] = correlation(bond_yield, inflation_ten, "1960-01", "2025-12")
    facts["peaks"] = {"inflation": (inflation.loc["1960":].idxmax(), float(inflation.loc["1960":].max())), "earnings yield": (earnings_yield.loc["1960":].idxmax(), float(earnings_yield.loc["1960":].max())), "bond yield": (bond_yield.idxmax(), float(bond_yield.max())), "lowest bond yield": (bond_yield.idxmin(), float(bond_yield.min()))}
    out["fm-inflation"] = {
        "type": "line",
        "title": "Inflation, the earnings yield and the 10-year bond yield",
        "subtitle": "Consumer price inflation over twelve months, the earnings yield of the S&P Composite index on trailing earnings and the 10-year US Treasury yield, monthly, January 1960 to December 2025",
        "x": list(frame.index),
        "series": [
            {"name": "Inflation", "data": values(frame["infl"])},
            {"name": "Earnings yield", "data": values(frame["ep"])},
            {"name": "10-year bond yield", "data": values(frame["y"])},
        ],
        "format": "percent",
        "note": [YIELDS, "Inflation is the change in Shiller's consumer price index over twelve months."],
        "source": SOURCE,
    }

    # 5. the sensitivity check: the fit per window, and with the CAPE earnings yield
    windows = {"1881 to 1959": ("1881-01", "1959-12"), "1960 to 1996": ("1960-01", "1996-12"), "1997 to 2015": ("1997-07", "2015-12")}
    trailing = pd.DataFrame({label: {"ep": r_squared(earnings_yield, next_ten, s, e), "gap": r_squared(gap, next_ten, s, e)} for label, (s, e) in windows.items()}).T
    cape = pd.DataFrame({label: {"ep": r_squared(cape_yield, next_ten, s, e), "gap": r_squared(cape_yield - bond_yield, next_ten, s, e)} for label, (s, e) in {**{"1881 to 2015": ("1881-01", "2015-12")}, **windows}.items()}).T
    facts["windows trailing"] = trailing.round(4).to_dict("index")
    facts["windows cape"] = cape.round(4).to_dict("index")
    facts["bond yield July 1997 and July 2012"] = (float(bond_yield["1997-07"]), float(bond_yield["2012-07"]))
    facts["episodes"] = {m: {"ep": float(earnings_yield[m]), "y": float(bond_yield[m]), "gap": float(gap[m]), "next ten": float(next_ten[m])} for m in ["1981-09", "1999-12", "2009-03", "2012-07", "1997-07"]}
    out["fm-check"] = {
        "type": "tabs",
        "title": "Share of the return of the next ten years explained, by period",
        "subtitle": "R-squared of the return per year after inflation of the S&P Composite index over the ten years after each month on the earnings yield and on the Fed model gap, for starting months 1881 to 1959, 1960 to 1996 and July 1997 to December 2015, on trailing earnings and on the ten-year average of earnings (CAPE)",
        "note": [
            "July 1997 is the month of the Federal Reserve report that compared the two yields. Its 222 starting months hold fewer than two separate decades.",
            "The CAPE earnings yield is the average of real earnings over the past ten years divided by the real price, the inverse of CAPE.",
            RETURN,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Trailing earnings", chart("bar", "R-squared on trailing earnings", trailing, {"ep": "Earnings yield", "gap": "Fed model gap"})),
            tab("CAPE earnings", chart("bar", "R-squared on ten-year earnings", cape, {"ep": "CAPE earnings yield", "gap": "Gap on CAPE earnings"})),
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(facts, indent=1, default=str))
