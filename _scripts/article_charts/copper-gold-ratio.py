"""The charts of /articles/copper-gold-ratio.

Writes assets/data/article-charts/copper-gold-ratio.json and nothing else. Everything comes through the Finance
Toolkit: the World Bank's monthly copper and gold prices (Pink Sheet) and the OECD's monthly long-term government
bond yields through Economics, and the daily COMEX copper and gold futures and the CBOE 10-year Treasury yield
index (^TNX) from Yahoo Finance through Toolkit.

The copper-gold ratio is the price of copper in dollars per pound divided by the price of gold in dollars per troy
ounce, times 100, as in Mayberry (DoubleLine, 2019).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/copper-gold-ratio.py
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

SLUG = "copper-gold-ratio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MONTHLY_SOURCE = "World Bank, Commodity Price Data (Pink Sheet); OECD, long-term interest rates; data to 31 December 2025"
DAILY_SOURCE = "COMEX copper and gold futures and the CBOE 10-year Treasury yield index via Yahoo Finance; data to 31 December 2025"
POUNDS_PER_TONNE = 2204.62
HORIZONS = {"1 week": 1, "1 month": 4, "3 months": 13, "6 months": 26, "1 year": 52}


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def labels(index):
    return [str(i) for i in index]


def load():
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    metals = economics.get_commodity_prices(commodity=["Copper", "Gold"])
    metals.index = pd.PeriodIndex(metals.index.astype(str), freq="M")
    yields = economics.get_long_term_interest_rate(
        countries=["United States", "Germany", "United Kingdom", "Japan"], period="monthly"
    )
    yields.index = pd.PeriodIndex(yields.index.astype(str), freq="M")
    monthly = pd.concat([metals, yields], axis=1).loc["1972-01":"2025-12"]
    monthly["Ratio"] = monthly["Copper"] / POUNDS_PER_TONNE / monthly["Gold"] * 100

    futures = Toolkit(
        ["HG=F", "GC=F", "^TNX"],
        start_date="2000-01-01",
        end_date="2025-12-31",
        enforce_source="YahooFinance",
        benchmark_ticker=None,
    )
    daily = futures.get_historical_data(period="daily")["Close"].astype(float).dropna()
    daily.index = pd.to_datetime(daily.index.astype(str))
    weekly = daily.resample("W-FRI").last().dropna()
    return monthly, weekly


def same_and_next(weekly):
    """Share of windows in which the yield moved the same way as the ratio, over the same weeks and the next ones.

    Every week is a starting point, so the overlapping windows average over all offsets."""
    ratio = np.log(weekly["HG=F"] / weekly["GC=F"])
    yield_ = weekly["^TNX"] / 100
    rows = {}
    for name, h in HORIZONS.items():
        past = ratio.diff(h)
        same = pd.DataFrame({"x": past, "y": yield_.diff(h)}).dropna()
        nxt = pd.DataFrame({"x": past, "y": yield_.shift(-h) - yield_, "own": yield_.diff(h)}).dropna()
        diverged = nxt[np.sign(nxt["x"]) != np.sign(nxt["own"])]
        rows[name] = {
            "same": float((np.sign(same["x"]) == np.sign(same["y"])).mean()),
            "next": float((np.sign(nxt["x"]) == np.sign(nxt["y"])).mean()),
            "followed_after_divergence": float((np.sign(diverged["y"]) == np.sign(diverged["x"])).mean()),
            "yield_reversed_anyway": float((np.sign(nxt["y"]) != np.sign(nxt["own"])).mean()),
            "independent_divergences": int(len(diverged) / h),
        }
    return rows


def charts():
    out, numbers = {}, {}
    monthly, weekly = load()
    ratio, us = monthly["Ratio"], monthly["United States"]

    # 1. the ratio and the 10-year yield, 1972 to 2025
    numbers["ratio_max"] = (str(ratio.idxmax()), ratio.max())
    numbers["ratio_min"] = (str(ratio.idxmin()), ratio.min())
    numbers["ratio_dec_2025"] = ratio.iloc[-1]
    numbers["yield_dec_2025"] = us.iloc[-1]
    numbers["level_corr"] = {
        f"{a}-{b}": float(ratio.loc[f"{a}-01":f"{b}-12"].corr(us.loc[f"{a}-01":f"{b}-12"]))
        for a, b in [("1972", "2025"), ("1972", "1989"), ("1990", "2025"), ("2010", "2021"), ("2016", "2020"), ("2022", "2025")]
    }
    markers = [{"x": "2022-03", "label": "Fed hikes"}]
    out["cgr-ratio"] = {
        "type": "tabs",
        "title": "Copper-gold ratio and the US 10-year Treasury yield",
        "note": [
            "The ratio is the World Bank's monthly average copper price in dollars per pound divided by its monthly average gold price in dollars per troy ounce, times 100, the scale DoubleLine uses. Its highest point was 1.09 in November 1973, its lowest 0.12 in November 2025.",
            "The yield is the OECD's monthly average of the 10-year US Treasury yield. The data starts in 1972, the first full year after the US stopped exchanging dollars for gold at a fixed price in August 1971.",
        ],
        "source": MONTHLY_SOURCE,
        "tabs": [
            {
                "label": "Copper-gold ratio",
                "type": "line",
                "title": "Copper-gold ratio",
                "subtitle": "Copper in dollars per pound over gold in dollars per troy ounce, times 100, monthly, January 1972 to December 2025",
                "x": labels(ratio.index),
                "series": [{"name": "Copper-gold ratio", "data": values(ratio, 4)}],
                "markers": markers,
                "format": "ratio",
                "source": MONTHLY_SOURCE,
            },
            {
                "label": "10-year yield",
                "type": "line",
                "title": "US 10-year Treasury yield",
                "subtitle": "Monthly average, January 1972 to December 2025, %",
                "x": labels(us.index),
                "series": [{"name": "10-year yield", "data": values(us, 5)}],
                "markers": markers,
                "format": "percent",
                "source": MONTHLY_SOURCE,
            },
        ],
    }

    # 2. how closely their changes moved together: five-year rolling correlation of three-month changes
    changes = pd.DataFrame(
        {
            "Ratio": np.log(ratio).diff(3),
            "Copper": np.log(monthly["Copper"]).diff(3),
            "Gold": np.log(monthly["Gold"]).diff(3),
            "Yield": us.diff(3),
        }
    ).dropna()
    rolling = pd.DataFrame(
        {name: changes[name].rolling(60).corr(changes["Yield"]) for name in ["Ratio", "Copper", "Gold"]}
    ).dropna()
    twelve = pd.DataFrame(
        {
            "Ratio": np.log(ratio).diff(12),
            "Copper": np.log(monthly["Copper"]).diff(12),
            "Gold": np.log(monthly["Gold"]).diff(12),
            **{c: monthly[c].diff(12) for c in ["United States", "Germany", "United Kingdom", "Japan"]},
        }
    ).dropna(subset=["Ratio", "United States"])
    numbers["corr_12m"] = {}
    for a, b in [("1972", "1989"), ("1990", "2025"), ("1990", "2021"), ("2022", "2025")]:
        s = twelve.loc[f"{a}-01":f"{b}-12"]
        numbers["corr_12m"][f"{a}-{b}"] = {
            "ratio": float(s["Ratio"].corr(s["United States"])),
            "copper": float(s["Copper"].corr(s["United States"])),
            "gold": float(s["Gold"].corr(s["United States"])),
            **{c: float(s["Ratio"].corr(s[c])) for c in ["Germany", "United Kingdom", "Japan"]},
            "months": len(s),
        }
    december = monthly[monthly.index.month == 12]
    yearly = pd.DataFrame({"r": np.log(december["Ratio"]).diff(), "y": december["United States"].diff()}).dropna()
    numbers["yearly"] = {}
    for a, b in [("1973", "1989"), ("1990", "2025")]:
        s = yearly.loc[f"{a}-01":f"{b}-12"]
        c, n = s["r"].corr(s["y"]), len(s)
        numbers["yearly"][f"{a}-{b}"] = {
            "corr": float(c),
            "years": n,
            "t": float(c * np.sqrt((n - 2) / (1 - c * c))),
            "same_direction": int((np.sign(s["r"]) == np.sign(s["y"])).sum()),
        }
    numbers["rolling_dec"] = {str(k): round(float(v), 2) for k, v in rolling["Ratio"].loc[rolling.index.month == 12].items()}
    out["cgr-together"] = {
        "type": "tabs",
        "title": "Correlation of the copper-gold ratio with the US 10-year Treasury yield",
        "note": [
            "Each point is the correlation, over the 60 months up to it, between the three-month change in the copper-gold ratio (in logs) and the three-month change in the 10-year yield (in percentage points). A correlation of 1 means they always moved together, 0 that they were unrelated.",
            "Over 12-month changes the correlation was -0.06 from 1972 to 1989 and 0.47 from 1990 to 2025. In calendar years from 1990 to 2025 it was 0.57 (t-value 4.0), too strong to be chance, and the two moved in the same direction in 23 of the 36 years; from 1973 to 1989 it was 0.05.",
        ],
        "source": MONTHLY_SOURCE,
        "tabs": [
            {
                "label": "Copper-gold ratio",
                "type": "line",
                "title": "Correlation of the copper-gold ratio with the US 10-year Treasury yield",
                "subtitle": "Three-month changes, rolling 60 months, monthly, March 1977 to December 2025",
                "x": labels(rolling.index),
                "series": [{"name": "Copper-gold ratio", "data": values(rolling["Ratio"], 3)}],
                "markers": markers,
                "format": "ratio",
                "source": MONTHLY_SOURCE,
            },
            {
                "label": "Copper and gold apart",
                "type": "line",
                "title": "Correlation of copper and gold with the US 10-year Treasury yield",
                "subtitle": "Three-month changes, rolling 60 months, monthly, March 1977 to December 2025",
                "x": labels(rolling.index),
                "series": [
                    {"name": "Copper", "data": values(rolling["Copper"], 3)},
                    {"name": "Gold", "data": values(rolling["Gold"], 3)},
                ],
                "markers": markers,
                "format": "ratio",
                "source": MONTHLY_SOURCE,
            },
        ],
    }

    # 3. same period against the next one, daily futures from 2000, weekly closes
    hits = same_and_next(weekly)
    numbers["hits_2000_2025"] = hits
    numbers["hits_2000_2019"] = same_and_next(weekly.loc[:"2019-12-31"])
    numbers["hits_2020_2025"] = same_and_next(weekly.loc["2020-01-01":])
    numbers["hits_2000_2024"] = same_and_next(weekly.loc[:"2024-12-31"])
    numbers["weekly_first"] = str(weekly.index[0].date())
    out["cgr-lead"] = {
        "type": "bar",
        "title": "How often the US 10-year yield moved the same way as the copper-gold ratio",
        "subtitle": "Share of periods, same period and the period after, weekly closes, September 2000 to December 2025, %",
        "x": list(HORIZONS),
        "series": [
            {"name": "Over the same period", "data": [round(hits[k]["same"], 4) for k in HORIZONS]},
            {"name": "Over the next period", "data": [round(hits[k]["next"], 4) for k in HORIZONS]},
        ],
        "format": "percent",
        "note": [
            "Every week from September 2000 is a starting point: for each horizon, the bar is the share of windows in which the 10-year yield moved in the same direction as the copper-gold ratio, over the same weeks or over the same number of weeks that followed. A coin toss would give 50%.",
            "When the two had moved apart, the yield then followed the ratio in 51% of the one-month windows and 56% of the three-month ones, a tilt that could simply be chance; the yield reversed its own move about as often in general (50% and 52%). Before 2020 the figures were 52% and 59%, from 2020 to 2025 50% and 50%.",
            "The futures are the front COMEX copper and gold contracts, the yield the CBOE index of the 10-year Treasury yield, all at the Friday close.",
        ],
        "source": DAILY_SOURCE,
    }

    # 4. copper and gold since 2019, rebased to December 2021
    metals = monthly.loc["2019-01":"2025-12", ["Copper", "Gold"]]
    rebased = metals / metals.loc[pd.Period("2021-12", "M")] * 100
    numbers["metals_change_2021_2025"] = (metals.iloc[-1] / metals.loc[pd.Period("2021-12", "M")] - 1).to_dict()
    numbers["yield_dec_2021"] = us.loc[pd.Period("2021-12", "M")]
    numbers["yield_peak_2022_2025"] = (str(us.loc["2022-01":].idxmax()), us.loc["2022-01":].max())
    out["cgr-metals"] = {
        "type": "line",
        "title": "Copper and gold prices",
        "subtitle": "Monthly average in US dollars, January 2019 to December 2025, December 2021 = 100",
        "x": labels(rebased.index),
        "series": [
            {"name": "Gold", "data": values(rebased["Gold"], 2)},
            {"name": "Copper", "data": values(rebased["Copper"], 2)},
        ],
        "markers": markers,
        "format": "number",
        "note": "From December 2021 to December 2025 copper rose 23% and gold 141%, while the 10-year Treasury yield rose from 1.5% to 4.1%.",
        "source": "World Bank, Commodity Price Data (Pink Sheet); data to 31 December 2025",
    }

    # 5. the level reading: the yield the ratio pointed to, fitted on 2010 to 2021
    fit_x, fit_y = ratio.loc["2010-01":"2021-12"], us.loc["2010-01":"2021-12"]
    slope, intercept = np.polyfit(fit_x, fit_y, 1)
    implied = intercept + slope * ratio
    numbers["fit"] = {
        "slope": slope,
        "intercept": intercept,
        "corr": float(fit_x.corr(fit_y)),
        "rms_gap_fit": float(np.sqrt(((implied - us).loc["2010-01":"2021-12"] ** 2).mean())),
    }
    numbers["implied"] = {m: (float(implied.loc[pd.Period(m, "M")]), float(us.loc[pd.Period(m, "M")])) for m in ["1981-09", "2006-05", "2021-12", "2023-10", "2025-12"]}

    def panel(first, last, label):
        return {
            "label": label,
            "type": "line",
            "title": "US 10-year Treasury yield and the yield the copper-gold ratio pointed to",
            "subtitle": f"Monthly, {pd.Period(first, 'M').strftime('%B %Y')} to {pd.Period(last, 'M').strftime('%B %Y')}, %; the ratio scaled to the yield over 2010 to 2021",
            "x": labels(us.loc[first:last].index),
            "series": [
                {"name": "10-year yield", "data": values(us.loc[first:last], 5)},
                {"name": "Pointed to by the ratio", "data": values(implied.loc[first:last], 5), "dashed": True},
            ],
            "markers": markers if last >= "2022-03" else [],
            "format": "percent",
            "source": MONTHLY_SOURCE,
        }

    out["cgr-level"] = {
        "type": "tabs",
        "title": "US 10-year Treasury yield and the yield the copper-gold ratio pointed to",
        "note": [
            "The dashed line is a straight-line fit of the 10-year yield on the copper-gold ratio over January 2010 to December 2021, the years in which the two moved most closely together (correlation 0.78), carried over to the whole period. The window is picked because it fits best, so it flatters the level reading.",
            "In December 2025 the fit pointed to a yield of 0.8%; the yield was 4.1%.",
        ],
        "source": MONTHLY_SOURCE,
        "tabs": [panel("2010-01", "2025-12", "2010 to 2025"), panel("1972-01", "2025-12", "1972 to 2025")],
    }
    return out, numbers


def main():
    out, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print(json.dumps(numbers, indent=1, default=str))


if __name__ == "__main__":
    main()
