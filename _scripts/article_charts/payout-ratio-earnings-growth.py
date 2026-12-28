"""The charts of /articles/payout-ratio-earnings-growth.

Writes assets/data/article-charts/payout-ratio-earnings-growth.json and nothing else. Shiller's
data comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/payout-ratio-earnings-growth.py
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

SLUG = "payout-ratio-earnings-growth"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (monthly), data to December 2025"
PAYOUT = (
    "The payout ratio is the dividends per share of the S&P Composite index over the past twelve months divided by "
    "its earnings per share over the same twelve months, as in Arnott and Asness (2003)."
)
GROWTH = (
    "Earnings growth is the growth per year of real earnings per share of the index over the ten years after each "
    "month. The last starting month is December 2015, because its ten years end in December 2025."
)
SLUMP = "A slump month is one in which real earnings were more than a quarter below their average of the past ten years."
QUARTERS = ["Lowest quarter", "Second", "Third", "Highest quarter"]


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


def hac_t(x: pd.Series, y: pd.Series) -> float:
    both = pd.concat([x, y], axis=1).dropna()
    model = sm.OLS(both.iloc[:, 1], sm.add_constant(both.iloc[:, 0])).fit(cov_type="HAC", cov_kwds={"maxlags": 120})
    return float(model.tvalues.iloc[1])


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)

    payout = shiller["Dividend"] / shiller["Earnings"]
    real_earnings = shiller["Real Earnings"]
    real_dividend = shiller["Real Dividend"]
    growth = (real_earnings.shift(-120) / real_earnings) ** (1 / 10) - 1
    dividend_growth = (real_dividend.shift(-120) / real_dividend) ** (1 / 10) - 1
    ten_year_average = real_earnings.rolling(120).mean()
    slump = real_earnings / ten_year_average < 0.75
    months = pd.DataFrame({"payout": payout, "growth": growth, "dividends": dividend_growth, "slump": slump})

    # 1. the payout ratio and the growth of the next ten years
    facts["payout"] = {m: round(float(payout[m]), 3) for m in ["1921-12", "1932-06", "2000-08", "2009-03", "2011-03", "2025-12"]}
    facts["growth after"] = {m: round(float(growth[m]), 4) for m in ["1932-06", "2000-08", "2009-03", "2011-03"]}
    facts["earnings against ten-year average"] = {m: round(float(real_earnings[m] / ten_year_average[m]), 2) for m in ["2000-08", "2009-03"]}
    facts["median payout"] = {f"{a} to {b}": round(float(payout.loc[a:b].median()), 3) for a, b in [("1871", "1945"), ("1946", "1991"), ("1992", "2025")]}
    frame = pd.DataFrame({"payout": payout, "growth": growth})
    markers = [{"x": "2000-08", "label": "Dot-com peak"}, {"x": "2009-03", "label": "Financial crisis"}]
    out["pye-payout"] = {
        "type": "tabs",
        "title": "Payout ratio of US shares and the earnings growth that followed",
        "note": [
            PAYOUT,
            "The payout ratio is drawn on a log scale, because it rose to almost 400% in March 2009, when earnings had collapsed while dividends were cut far less.",
            GROWTH,
            "Shiller's earnings and dividends for the last months of 2025 rise in equal steps, which suggests they are estimates.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Payout ratio", chart("line", "Payout ratio", frame, {"payout": "Payout ratio"}, log=True, min=0.2, max=5, markers=markers,
                                      subtitle="Dividends over earnings, past twelve months, monthly, 1871 to 2025")),
            tab("Growth of the next ten years", chart("line", "Earnings growth of the next ten years", frame.loc[:"2015-12"], {"growth": "Earnings growth"}, markers=markers,
                                                      subtitle="Real earnings per share, growth per year over the next ten years, starting months 1871 to 2015")),
        ],
    }

    # 2. the test of Arnott and Asness: quarters of the payout ratio, 1946 to 1991
    post_war = months.loc["1946-01":"1991-12"].dropna(subset=["growth"])
    groups = post_war.groupby(pd.qcut(post_war["payout"], 4, labels=False))
    quarters = pd.DataFrame({
        "from": groups["payout"].min(), "to": groups["payout"].max(), "growth": groups["growth"].mean(),
        "worst": groups["growth"].min(), "best": groups["growth"].max(), "share negative": groups["growth"].apply(lambda g: float((g < 0).mean())),
        "paper": [-0.004, 0.013, 0.027, 0.042],
    })
    facts["quarters 1946 to 1991"] = quarters.round(4).to_dict("index")
    facts["t 1946 to 1991"] = round(hac_t(post_war["payout"], post_war["growth"]), 1)
    everything = months.loc["1871-01":"2015-12"].dropna(subset=["growth"])
    groups_all = everything.groupby(pd.qcut(everything["payout"], 4, labels=False))
    quarters_all = pd.DataFrame({"from": groups_all["payout"].min(), "to": groups_all["payout"].max(), "growth": groups_all["growth"].mean()})
    facts["quarters 1871 to 2015"] = quarters_all.round(4).to_dict("index")
    facts["t 1871 to 2015"] = round(hac_t(everything["payout"], everything["growth"]), 1)
    facts["average growth"] = {"1946 to 1991": round(float(post_war["growth"].mean()), 4), "1871 to 2015": round(float(everything["growth"].mean()), 4)}
    shown = quarters.copy()
    shown.index = QUARTERS
    out["pye-quarters"] = {
        **chart("bar", "Earnings growth of the next ten years by quarter of the payout ratio", shown, {"growth": "This test", "paper": "Arnott and Asness (2003)"}),
        "subtitle": "Real earnings per share, growth per year, starting months 1946 to 1991",
        "note": [
            PAYOUT,
            f"Each quarter holds 138 starting months. The payout ratio runs from {quarters['from'].iloc[0]:.0%} to {quarters['to'].iloc[0]:.0%} in the lowest quarter and from {quarters['from'].iloc[3]:.0%} to {quarters['to'].iloc[3]:.0%} in the highest.",
            f"The second series is Table 2 of Arnott and Asness (2003), on the same starting months. A straight line through all 552 months gives a t-value of {facts['t 1946 to 1991']:.1f}, with Newey-West standard errors over 120 lags because the decades overlap.",
        ],
        "source": SOURCE + "; Arnott and Asness (2003), Table 2",
    }

    # 3. where the faster growth came from: dividends against the payout ratio falling back
    log_growth = np.log(real_earnings.shift(-120) / real_earnings) / 10
    log_dividends = np.log(real_dividend.shift(-120) / real_dividend) / 10
    split = pd.DataFrame({"payout": payout, "earnings": log_growth, "dividends": log_dividends})
    split["payout falling back"] = split["earnings"] - split["dividends"]
    decomposition = {}
    for label, (a, b) in {"1946 to 1991": ("1946-01", "1991-12"), "1871 to 2015": ("1871-01", "2015-12")}.items():
        part = split.loc[a:b].dropna()
        table = part.groupby(pd.qcut(part["payout"], 4, labels=False))[["earnings", "dividends", "payout falling back"]].mean()
        table.index = QUARTERS
        decomposition[label] = table
        facts[f"decomposition {label}"] = table.round(4).to_dict("index")
    out["pye-split"] = {
        "type": "tabs",
        "title": "Growth of dividends and of earnings after each quarter of the payout ratio",
        "note": [
            "Growth of real earnings per share over ten years splits exactly into the growth of real dividends per share and the fall of the payout ratio, when both are measured in logs. The bars give the average per year of each part.",
            "The quarters are those of the payout ratio in the starting month, as in the chart before.",
            "Shiller's earnings and dividends for the last months of 2025 rise in equal steps, which suggests they are estimates.",
        ],
        "source": SOURCE,
        "tabs": [
            tab(label, chart("bar", "Earnings growth split into dividend growth and the payout ratio falling back", table,
                             {"dividends": "Dividend growth", "payout falling back": "Payout ratio falling back"}, stack=True,
                             subtitle=f"Real growth per year over the next ten years, log terms, starting months {label}"))
            for label, table in decomposition.items()
        ],
    }

    # 4. after 1991: the bands of 1946 to 1991 and the line fitted on those years
    cutoffs = [float(quarters["to"].iloc[i]) for i in range(3)]
    after = months.loc["1992-01":"2015-12"].dropna(subset=["growth"]).copy()
    after["band"] = np.digitize(after["payout"], cutoffs, right=True)
    bands = after.groupby("band").agg(months=("growth", "size"), growth=("growth", "mean"))
    facts["bands after 1991"] = bands.round(4).to_dict("index")
    slope, intercept = np.polyfit(post_war["payout"], post_war["growth"], 1)
    highest = float(post_war["payout"].max())
    forecast = intercept + slope * months["payout"].clip(upper=highest)
    facts["line 1946 to 1991"] = {"intercept": round(float(intercept), 4), "slope": round(float(slope), 4), "capped at": round(highest, 3)}
    low = after[after["payout"] < cutoffs[0]]
    facts["after 1991, lowest band"] = {"months": len(low), "growth": round(float(low["growth"].mean()), 4), "forecast": round(float(forecast[low.index].mean()), 4), "payout": round(float(low["payout"].mean()), 3)}
    facts["forecast December 2025"] = round(float(forecast["2025-12"]), 4)
    frame = pd.DataFrame({"actual": months["growth"], "forecast": forecast}).loc["1992-01":"2015-12"]
    out["pye-after"] = {
        **chart("line", "Earnings growth of the next ten years against the line of 1946 to 1991", frame, {"actual": "Actual growth", "forecast": "Line of 1946 to 1991"},
                markers=[{"x": "2009-03", "label": "Financial crisis"}]),
        "subtitle": "Real earnings per share, growth per year over the next ten years, starting months 1992 to 2015",
        "note": [
            f"The line is fitted on the 552 starting months from 1946 to 1991: growth per year = {intercept:.1%} + {slope:.3f} x payout ratio. Arnott and Asness (2003) found -11.6% + 0.25 x payout ratio, in percent, on monthly data to 2001.",
            f"The payout ratio is capped at {highest:.0%}, the highest value in 1946 to 1991, because the line can't say anything about payouts far beyond it, such as the almost 400% of March 2009.",
            GROWTH,
        ],
        "source": SOURCE,
    }

    # 5. slump months: the whole history with and without them
    base = months.loc["1881-01":"2015-12"].dropna(subset=["growth"])
    without = base[~base["slump"]]
    rows = {}
    for label, part in {"All months": base, "Without slump months": without}.items():
        rows[label] = part.groupby(pd.qcut(part["payout"], 4, labels=False))["growth"].mean().values
    table = pd.DataFrame(rows, index=QUARTERS)
    facts["slump share"] = round(float(base["slump"].mean()), 3)
    facts["slump months"] = {"growth": round(float(base.loc[base["slump"], "growth"].mean()), 4), "other": round(float(without["growth"].mean()), 4), "payout": round(float(base.loc[base["slump"], "payout"].mean()), 3)}
    facts["slump years"] = sorted({m[:4] for m in base.index[base["slump"]]})
    facts["correlation"] = {
        "all": round(float(np.corrcoef(np.log(base["payout"]), base["growth"])[0, 1]), 2),
        "without slumps": round(float(np.corrcoef(np.log(without["payout"]), without["growth"])[0, 1]), 2),
    }
    facts["t without slumps"] = round(hac_t(np.log(without["payout"]), without["growth"]), 1)
    facts["t all 1881"] = round(hac_t(np.log(base["payout"]), base["growth"]), 1)
    facts["quarters"] = table.round(4).to_dict("index")
    out["pye-slumps"] = {
        **chart("bar", "Earnings growth of the next ten years by quarter of the payout ratio, with and without slump months", table, {"All months": "All months", "Without slump months": "Without slump months"}),
        "subtitle": "Real earnings per share, growth per year, starting months 1881 to 2015",
        "note": [
            SLUMP + f" That was the case in {facts['slump share']:.0%} of the starting months, mostly around 1894, 1921, 1932, 2002 and 2009.",
            f"The quarters are recalculated within each set of months. The link between the logarithm of the payout ratio and later growth has a t-value of {facts['t all 1881']:.1f} on all months and {facts['t without slumps']:.1f} without the slump months, with Newey-West standard errors over 120 lags.",
            "The history starts in 1881 here, because the slump test needs ten years of earnings before each month.",
        ],
        "source": SOURCE,
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, separators=(",", ":")))
    print(json.dumps(facts, indent=1, default=str))
