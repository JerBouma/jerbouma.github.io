"""The charts of /articles/cape-ratio-predictive-power.

Writes assets/data/article-charts/cape-ratio-predictive-power.json and nothing else. Shiller's data
comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cape-ratio-predictive-power.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "cape-ratio-predictive-power"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2024"
CAPE = (
    "CAPE is the price of the S&P Composite index divided by the average of its earnings per share over the past "
    "ten years, both after consumer prices. It starts in January 1881, ten years after the data."
)
RETURN = (
    "The return of the next ten years is the growth per year of the real total return price, which reinvests "
    "dividends and is after consumer prices. The last starting month is December 2014, because its ten years end "
    "in December 2024."
)
LINE = (
    "The line is an ordinary least squares fit of the return per year of the next ten years on the natural "
    "logarithm of CAPE. Months overlap, so the 1,608 months are far fewer independent observations."
)
HORIZONS = (1, 3, 5, 10, 15, 20)


def values(series, digits: int = 5) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt="percent", digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def ahead(series: pd.Series, years: int) -> pd.Series:
    """The growth per year of a level over the years after each month."""
    return (series.shift(-12 * years) / series) ** (1 / years) - 1


def fit(x: pd.Series, y: pd.Series) -> dict:
    """Ordinary least squares of y on x: slope, intercept, R-squared and the number of months."""
    both = pd.concat([x, y], axis=1).dropna()
    slope, intercept = np.polyfit(both.iloc[:, 0], both.iloc[:, 1], 1)
    return {"slope": slope, "intercept": intercept, "r2": np.corrcoef(both.iloc[:, 0], both.iloc[:, 1])[0, 1] ** 2, "n": len(both)}


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)

    cape = shiller["CAPE"].dropna()
    log_cape = np.log(cape)
    total = shiller["Real Total Return Price"]
    next_ten = ahead(total, 10).reindex(cape.index)
    line = fit(log_cape, next_ten)
    fitted = (line["intercept"] + line["slope"] * log_cape).where(next_ten.notna())
    r2 = {years: fit(log_cape, ahead(total, years).reindex(cape.index)) for years in HORIZONS}

    # 1. the ratio, the return of the next ten years against the fitted line, and the fit per horizon
    pair = pd.DataFrame({"realised": next_ten, "fitted": fitted}).dropna()
    horizons = pd.DataFrame({"r2": {f"{years} year" if years == 1 else f"{years} years": r2[years]["r2"] for years in HORIZONS}})
    out["cape-fit"] = {
        "type": "tabs",
        "title": "CAPE and the return of the next ten years",
        "subtitle": "Cyclically adjusted price-to-earnings ratio of the S&P Composite index, January 1881 to December 2024; the return per year after inflation of the ten years after each month, with dividends reinvested, against the return on the fitted line, starting months January 1881 to December 2014; and the share of the variation in the return that CAPE explained over 1 to 20 years",
        "note": [
            CAPE,
            RETURN,
            LINE + f" It gives a return of {line['intercept']:.1%} a year minus {-line['slope']:.1%} for every unit of the logarithm, which is {-line['slope'] * np.log(2):.1%} a year less for every doubling of CAPE.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("CAPE", chart("line", "Cyclically adjusted price-to-earnings ratio", cape.to_frame("cape"), {"cape": "CAPE"}, "number", 2)),
            tab("Next ten years", chart("line", "Return per year of the next ten years", pair, {"realised": "Return of the next ten years", "fitted": "Return on the fitted line"})),
            tab("By horizon", chart("bar", "Share of the variation in the return explained by CAPE", horizons, {"r2": "R-squared"})),
        ],
    }

    # 2. the return of the next ten years by fifth of CAPE
    months = pd.DataFrame({"cape": cape, "next_ten": next_ten}).dropna()
    months["fifth"] = pd.qcut(months["cape"], 5, labels=False)
    grouped = months.groupby("fifth")
    fifths = pd.DataFrame(
        {
            "from": grouped["cape"].min(),
            "to": grouped["cape"].max(),
            "average": grouped["next_ten"].mean(),
            "lowest": grouped["next_ten"].min(),
            "highest": grouped["next_ten"].max(),
            "lowest_month": grouped["next_ten"].idxmin(),
            "highest_month": grouped["next_ten"].idxmax(),
            "months": grouped["next_ten"].size(),
            "losses": grouped["next_ten"].apply(lambda r: int((r < 0).sum())),
        }
    )
    fifths.index = [f"{row['from']:.1f} to {row['to']:.1f}" for _, row in fifths.iterrows()]
    out["cape-fifths"] = {
        "type": "tabs",
        "title": "Return of the next ten years by level of CAPE",
        "subtitle": "Return per year after inflation of the S&P Composite index over the ten years after each month, with dividends reinvested, for five groups of months of equal size sorted by CAPE in the starting month, January 1881 to December 2014: the average, and the lowest and highest of each group",
        "note": [
            f"Each group holds {int(fifths['months'].min())} or {int(fifths['months'].max())} starting months. The labels give the lowest and the highest CAPE in the group.",
            f"The ten years lost money after inflation in {int(fifths['losses'].iloc[0])} months of the cheapest group and in {int(fifths['losses'].iloc[-1])} of the {int(fifths['months'].iloc[-1])} months of the dearest.",
            RETURN,
        ],
        "source": SOURCE,
        "tabs": [
            tab("Average", chart("bar", "Average return per year of the next ten years", fifths, {"average": "Average"})),
            tab("Lowest and highest", chart("bar", "Lowest and highest return per year of the next ten years", fifths, {"lowest": "Lowest", "highest": "Highest"})),
        ],
    }

    # 3. what a doubling of CAPE was followed by: dividends, earnings growth and the change in CAPE
    price = shiller["Real Price"].reindex(cape.index)
    average_earnings = price / cape
    price_ahead = ahead(price, 10)
    measures = {
        "Dividends": (1 + next_ten) / (1 + price_ahead) - 1,
        "Growth of ten-year earnings": ahead(average_earnings, 10),
        "Change in CAPE": ahead(cape, 10),
        "Return": next_ten,
    }
    spans = {"1881 to 2014": ("1881-01", "2014-12"), "1881 to 1949": ("1881-01", "1949-12"), "1950 to 2014": ("1950-01", "2014-12")}
    doubling, explained = {}, {}
    for label, (start, end) in spans.items():
        fits = {name: fit(log_cape.loc[start:end], measure.loc[start:end]) for name, measure in measures.items()}
        doubling[label] = {name: fits[name]["slope"] * np.log(2) for name in measures}
        explained[label] = {name: fits[name]["r2"] for name in measures}
    doubling, explained = pd.DataFrame(doubling), pd.DataFrame(explained)
    one_year_earnings = fit(log_cape, ahead(shiller["Real Earnings"].reindex(cape.index), 10))
    out["cape-parts"] = {
        "type": "tabs",
        "title": "What followed a doubling of CAPE",
        "subtitle": "Difference in the return per year of the next ten years that went with a CAPE twice as high, split into dividends, the growth of ten-year average earnings and the change in CAPE itself, in percentage points a year, starting months January 1881 to December 2014 and in two halves",
        "note": [
            "Each bar is the slope of an ordinary least squares fit of that part of the return on the natural logarithm of CAPE, times the logarithm of two. The three parts compound into the return, so the bars add up to it only roughly.",
            "Dividends are the return with dividends divided by the return on price alone. The earnings are the ten-year average in the denominator of CAPE, after consumer prices.",
            f"Over all months CAPE explained {explained['1881 to 2014']['Change in CAPE']:.1%} of the variation in its own change over ten years and {explained['1881 to 2014']['Growth of ten-year earnings']:.1%} of the variation in the growth of ten-year earnings.",
        ],
        "source": SOURCE,
        "tabs": [
            tab(label, chart("bar", "Difference in return per year after a doubling of CAPE", doubling[label].to_frame("points"), {"points": "Per doubling of CAPE"}))
            for label in spans
        ],
    }

    # 4. the checks: a forecast with the data of the time, before and after 1988, and CAPE against its own average
    known_x, known_y = log_cape.to_numpy(), next_ten.to_numpy()
    rows = []
    for position in range(len(cape)):
        ended = position - 120  # the last starting month whose ten years had ended
        if ended < 240 or np.isnan(known_y[position]):
            continue
        slope, intercept = np.polyfit(known_x[: ended + 1], known_y[: ended + 1], 1)
        rows.append((cape.index[position], intercept + slope * known_x[position], known_y[: ended + 1].mean(), known_y[position]))
    forecast = pd.DataFrame(rows, columns=["month", "cape", "average", "realised"]).set_index("month")

    def score(frame: pd.DataFrame) -> dict:
        return {
            "r2": 1 - ((frame["realised"] - frame["cape"]) ** 2).sum() / ((frame["realised"] - frame["average"]) ** 2).sum(),
            "error_cape": (frame["realised"] - frame["cape"]).abs().mean(),
            "error_average": (frame["realised"] - frame["average"]).abs().mean(),
            "bias_cape": (frame["realised"] - frame["cape"]).mean(),
            "months": len(frame),
        }

    periods = {"1911 to 1987": forecast.loc[:"1987-12"], "1988 to 2014": forecast.loc["1988-01":], "1911 to 2014": forecast}
    scores = pd.DataFrame({label: score(frame) for label, frame in periods.items()}).T
    in_sample = {label: fit(log_cape.loc[a:b], next_ten.loc[a:b]) for label, (a, b) in {"1881 to 1987": ("1881-01", "1987-12"), "1988 to 2014": ("1988-01", "2014-12")}.items()}

    running = cape.expanding().mean()
    above = cape > running
    since_1990, before_1990 = above.loc["1990-01":], above.loc[:"1989-12"]
    against = pd.DataFrame({"cape": cape, "running": running})

    decades = pd.DataFrame({"x": log_cape, "y": next_ten}).dropna()
    decades = decades[[month[5:] == "01" and int(month[:4]) % 10 == 1 for month in decades.index]]
    separate = fit(decades["x"], decades["y"])

    out["cape-check"] = {
        "type": "tabs",
        "title": "Forecasts from CAPE with the data of the time",
        "subtitle": "Return per year after inflation of the ten years after each month against two forecasts that use only decades that had ended by then, one from CAPE and one from the average return, starting months January 1911 to December 2014; the average miss of both forecasts before and after 1988 in percentage points a year; and CAPE against its own average since 1881, to December 2024",
        "note": [
            "For every month the line of return on the logarithm of CAPE is fitted again on the starting months whose ten years had already ended, and the forecast is that line at the CAPE of the month. The other forecast is the average return per year of those same ended decades. The first forecast is for January 1911, with 20 years of ended decades.",
            f"The miss is the absolute difference between the forecast and the return that followed. After 1988 the return was {scores['bias_cape']['1988 to 2014']:.1%} a year higher on average than the forecast from CAPE.",
            f"The running average is the average of CAPE over all months from January 1881 to that month. From January 1990 CAPE was above it in {int(since_1990.sum())} of {len(since_1990)} months.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Forecast and outcome", chart("line", "Return per year of the next ten years and two forecasts", forecast, {"realised": "Next ten years", "cape": "From CAPE", "average": "From the average"})),
            tab("Average miss", chart("bar", "Average miss of the forecast per year", scores, {"error_cape": "From CAPE", "error_average": "From the average"})),
            tab("CAPE and its average", chart("line", "CAPE and its average since 1881", against, {"cape": "CAPE", "running": "Average since 1881"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print("cape: first", cape.index[0], round(cape.iloc[0], 1), "last", round(cape.iloc[-1], 1), "mean", round(cape.mean(), 1), "median", round(cape.median(), 1), "high", cape.idxmax(), round(cape.max(), 1), "low", cape.idxmin(), round(cape.min(), 1))
    print("cape at:", {m: round(cape[m], 1) for m in ("1920-12", "1929-09", "1982-07", "1997-01", "1999-12", "2009-03", "2014-12")})
    print("line:", {k: round(float(v), 4) for k, v in line.items()}, "per doubling", round(line["slope"] * np.log(2), 4))
    print("fitted at cape 10, 20, 30, 40:", [round(line["intercept"] + line["slope"] * np.log(c), 4) for c in (10, 20, 30, 40)])
    print("next ten: mean", round(next_ten.mean(), 4), "low", next_ten.idxmin(), round(next_ten.min(), 4), "high", next_ten.idxmax(), round(next_ten.max(), 4), "losses", int((next_ten < 0).sum()), "of", int(next_ten.notna().sum()))
    print("next ten at:", {m: (round(next_ten[m], 4), round(fitted[m], 4)) for m in ("1920-12", "1929-09", "1982-07", "1997-01", "1999-12", "2009-03", "2014-12")})
    print("r2 by horizon:", {years: (round(r2[years]["r2"], 4), r2[years]["n"]) for years in HORIZONS})
    print(fifths.round(4).to_string())
    print("per doubling:\n", doubling.round(4).to_string())
    print("explained:\n", explained.round(4).to_string())
    print("one-year earnings growth over ten years, r2:", round(one_year_earnings["r2"], 4))
    print("forecasts:", forecast.index[0], "to", forecast.index[-1])
    print(scores.round(4).to_string())
    print("in sample:", {label: {k: round(float(v), 4) for k, v in result.items()} for label, result in in_sample.items()})
    print("forecast at:", forecast.loc[["1929-09", "1982-07", "1997-01", "1999-12", "2009-03", "2014-12"]].round(4).to_string())
    print("1997-01 to 2007-01: real price", round(shiller["Real Price"]["2007-01"] / shiller["Real Price"]["1997-01"] - 1, 4), "real total return", round(total["2007-01"] / total["1997-01"] - 1, 4))
    print("above running average: from 1990", int(since_1990.sum()), "of", len(since_1990), round(since_1990.mean(), 4), "below in", list(since_1990[~since_1990].index), "before 1990", round(before_1990.mean(), 4))
    print("average cape 1881-1989", round(cape.loc[:"1989-12"].mean(), 1), "1990-2024", round(cape.loc["1990-01":].mean(), 1), "running average at 1989-12", round(running["1989-12"], 1), "at 2024-12", round(running["2024-12"], 1))
    print("line at 2024-12:", round(line["intercept"] + line["slope"] * log_cape["2024-12"], 4), "lowest cape after 1997:", cape.loc["1997-01":].idxmin(), round(cape.loc["1997-01":].min(), 1))
    print("separate decades:", list(decades.index), {k: round(float(v), 4) for k, v in separate.items()})
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
