"""The charts of /articles/oil-prices-and-stock-returns.

Writes assets/data/article-charts/oil-prices-and-stock-returns.json and nothing else. Everything comes through the
Finance Toolkit, and no API key is needed:

- the World Bank's monthly crude oil price (the average of Brent, Dubai and WTI, monthly average in US dollars per
  barrel, `Economics.get_commodity_prices`);
- Robert Shiller's US stock market data (S&P 500 monthly average price, dividends and consumer prices,
  `Economics.get_shiller_stock_market_data`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-prices-and-stock-returns.py

Shares are measured throughout as the S&P 500 with dividends reinvested, after US inflation (Shiller's real total
return price). An oil episode is a doubling of the oil price within 12 months (or a halving), from the lowest (highest)
month in the 12 months before the extreme of the move to that extreme.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "oil-prices-and-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "World Bank Commodity Price Data (The Pink Sheet); Robert Shiller, US stock market data; data to 31 December 2025"
OIL = "Crude oil average"
CRISIS = [("2008-09", "2009-03"), ("2020-02", "2020-06")]
GULF = [("1990-08", "1991-02")]
PERIODS = [("1974-01", "2007-12", "1974 to 2007"), ("2008-01", "2020-12", "2008 to 2020"), ("2021-01", "2025-12", "2021 to 2025")]
NAMES = {
    "1973": "1973-74",
    "1978": "1979 Iran",
    "1986": "1986-87 rebound",
    "1990": "1990 Kuwait",
    "1999": "1999-2000 rebound",
    "2020": "2020-21 rebound",
    "1985": "1986 Saudi output",
    "2008": "2008 financial crisis",
    "2014": "2014-16 shale and OPEC",
    "2019": "2019-20 pandemic",
}


def r(x, digits=4):
    return None if pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics

    economics = Economics(start_date="1958-01-01", end_date="2025-12-31")
    oil = economics.get_commodity_prices(commodity=OIL)[OIL].astype(float).loc["1960-01":"2025-12"]
    shiller = economics.get_shiller_stock_market_data().astype(float).loc["1959-01":"2025-12"]
    return oil, shiller


def episodes(oil, kind):
    """Doublings (kind='up') or halvings ('down') of the oil price within 12 months, extreme to extreme."""
    low, high = oil.rolling(13, min_periods=1).min(), oil.rolling(13, min_periods=1).max()
    hit = oil / low >= 2 if kind == "up" else oil / high <= 0.5
    clusters, current = [], []
    for month, flag in hit.items():
        if flag:
            current.append(month)
        elif current:
            clusters.append(current)
            current = []
    if current:
        clusters.append(current)
    found = []
    for cluster in clusters:
        window = oil.loc[cluster[0] : cluster[-1]]
        end = window.idxmax() if kind == "up" else window.idxmin()
        before = oil.loc[end - 12 : end]
        start = before.idxmin() if kind == "up" else before.idxmax()
        if found and start <= found[-1][1]:
            better = oil[end] > oil[found[-1][1]] if kind == "up" else oil[end] < oil[found[-1][1]]
            found[-1] = (found[-1][0], end if better else found[-1][1])
        else:
            found.append((start, end))
    return found


def drop(frame, spans):
    for start, end in spans:
        frame = frame.drop(pd.period_range(start, end, freq="M"), errors="ignore")
    return frame


def main():
    oil, shiller = load()
    cpi = shiller["Consumer Price Index"]
    real_oil = oil * cpi.loc["2025-12"] / cpi.loc[oil.index]
    shares = shiller["Real Total Return Price"]
    monthly = pd.DataFrame({"Oil": oil.pct_change(), "Shares": shares.pct_change()}).loc["1960-02":"2025-12"].dropna()
    charts = {}

    # 1. The real oil price since 1960
    print("real oil", real_oil.loc[["1970-01", "1974-01", "1980-04", "1986-07", "1998-12", "2008-06", "2020-04", "2022-06", "2025-12"]].round(1).to_dict())
    print("zero-change months by decade", (monthly["Oil"] == 0).groupby(monthly.index.year // 10 * 10).sum().to_dict())
    charts["osr-price"] = {
        "type": "line",
        "title": "The price of oil after inflation",
        "subtitle": "US dollars per barrel in prices of December 2025, monthly average, log scale, 1960 to 2025",
        "source": SOURCE,
        "format": "number",
        "log": True,
        "min": 5,
        "max": 300,
        "x": [str(m) for m in real_oil.index],
        "series": [{"name": "Oil", "data": [r(v, 1) for v in real_oil]}],
        "markers": [
            {"x": "1973-10", "label": "Embargo"},
            {"x": "1979-01", "label": "Iran"},
            {"x": "1990-08", "label": "Kuwait"},
            {"x": "2022-02", "label": "Ukraine"},
        ],
        "note": [
            "The World Bank's crude oil price is the average of Brent, Dubai and West Texas Intermediate, as a monthly average in US dollars per barrel. It is turned into prices of December 2025 with the US consumer price index from Shiller's data.",
            "Until 1973 the price was largely set by the oil companies and hardly moved from month to month, so the monthly tests start in 1974.",
        ],
    }

    # 2. Shares in every doubling and halving of the oil price
    tabs = []
    for kind, label, title, span, word in [("up", "Oil doubled", "Shares when the price of oil doubled within a year", "1973 to 2021", "peak"), ("down", "Oil halved", "Shares when the price of oil halved within a year", "1985 to 2020", "low")]:
        rows = []
        for start, end in episodes(oil, kind):
            rows.append({"name": NAMES[str(start.year)], "start": str(start), "end": str(end), "oil": oil[end] / oil[start] - 1, "shares": shares[end] / shares[start] - 1})
        table = pd.DataFrame(rows)
        print(table.round(3).to_string())
        tabs.append(
            {
                "label": label,
                "type": "bar",
                "title": title,
                "subtitle": f"S&P 500 with dividends, after inflation, in the months up to each {word} of the oil price, {span}",
                "source": SOURCE,
                "format": "percent",
                "cards": False,
                "x": table["name"].tolist(),
                "series": [{"name": "S&P 500 after inflation", "data": [r(v) for v in table["shares"]]}],
                "periods": [f"{a} to {b}" for a, b in zip(table["start"], table["end"])],
                "oil": [r(v) for v in table["oil"]],
            }
        )
    up, down = tabs
    note_up = "; ".join(f"{n} ({p}): oil {o:+.0%}" for n, p, o in zip(up["x"], up.pop("periods"), up.pop("oil")))
    note_down = "; ".join(f"{n} ({p}): oil {o:+.0%}" for n, p, o in zip(down["x"], down.pop("periods"), down.pop("oil")))
    charts["osr-episodes"] = {
        "type": "tabs",
        "title": "Shares in the large moves of the oil price",
        "tabs": tabs,
        "note": [
            "An episode is every time the World Bank's monthly oil price at least doubled (or halved) within 12 months since 1960, measured from the lowest (highest) month in the 12 months before the peak (low) to that peak (low). Overlapping moves count as one. The rule picks these moves by itself; only the names are mine.",
            "Rises: " + note_up + ".",
            "Falls: " + note_down + ".",
            "The Arab oil embargo began in October 1973. From September 1973 to January 1974, while oil rose almost fivefold, US shares lost {:.0%} after inflation; the rest of the 1973-74 loss came earlier in 1973.".format(-(shares["1974-01"] / shares["1973-09"] - 1)),
        ],
    }

    # 3. Month by month: the rolling correlation and shares by fifth of oil months
    rolling = monthly["Oil"].rolling(60).corr(monthly["Shares"]).loc["1978-12":]
    print("rolling, December", rolling[rolling.index.month == 12].round(2).to_dict())
    fifths, stats = {}, {}
    for start, end, label in PERIODS:
        part = monthly.loc[start:end].copy()
        part["Fifth"] = pd.qcut(part["Oil"], 5, labels=False) + 1
        groups = part.groupby("Fifth")[["Oil", "Shares"]].mean()
        fifths[label] = groups["Shares"]
        worst = part[part["Fifth"] == 1]["Shares"]
        rest = part[part["Fifth"] > 1]["Shares"]
        t = (worst.mean() - rest.mean()) / np.sqrt(worst.var() / len(worst) + rest.var() / len(rest))
        stats[label] = (part["Oil"].corr(part["Shares"]), t, len(part), part["Shares"].mean())
        print(label, len(part), "corr", round(stats[label][0], 2), "t worst fifth vs rest", round(t, 2), "avg", round(part["Shares"].mean(), 4))
        print("   oil by fifth", groups["Oil"].round(3).tolist(), "shares", groups["Shares"].round(4).tolist())
    charts["osr-corr"] = {
        "type": "tabs",
        "title": "Oil and US shares month by month",
        "tabs": [
            {
                "label": "Correlation",
                "type": "line",
                "title": "Correlation of monthly changes in oil and US shares",
                "subtitle": "Over rolling five-year windows, S&P 500 with dividends after inflation, 1978 to 2025",
                "source": SOURCE,
                "format": "ratio",
                "x": [str(m) for m in rolling.index],
                "series": [{"name": "Correlation", "data": [r(v, 3) for v in rolling]}],
                "markers": [{"x": "2008-09", "label": "Lehman"}, {"x": "2022-02", "label": "Ukraine"}],
            },
            {
                "label": "By fifth of months",
                "type": "bar",
                "title": "US shares in each fifth of months, sorted by the change in the oil price",
                "subtitle": "Average monthly return, S&P 500 with dividends after inflation, 1974 to 2025",
                "source": SOURCE,
                "format": "percent",
                "x": ["Oil's worst fifth", "Second", "Middle", "Fourth", "Oil's best fifth"],
                "series": [{"name": label, "data": [r(v) for v in fifths[label]]} for _, _, label in PERIODS],
            },
        ],
        "note": [
            "The correlation measures how closely two series move together, from 1 (always in the same direction) through 0 (no link) to -1 (always opposite). Each point uses the 60 monthly changes up to that month. Oil and shares are both monthly averages.",
            "Over whole periods it was {:.2f} from 1974 to 2007, {:.2f} from 2008 to 2020 and {:.2f} from 2021 to 2025. In the worst fifth of oil months, shares did better than in the other months before 2008 (t-value {:.1f}) and worse from 2008 to 2020 (t-value {:.1f}); from 2021 the gap could be chance (t-value {:.1f}).".format(
                stats["1974 to 2007"][0], stats["2008 to 2020"][0], stats["2021 to 2025"][0], stats["1974 to 2007"][1], stats["2008 to 2020"][1], stats["2021 to 2025"][1]
            ),
        ],
    }

    # 4. Sensitivity: without the crisis months, with nominal prices
    check_all, check_ex = [], []
    for start, end, label in PERIODS:
        part = monthly.loc[start:end]
        cleaned = drop(part, CRISIS + GULF)
        check_all.append(part["Oil"].corr(part["Shares"]))
        check_ex.append(cleaned["Oil"].corr(cleaned["Shares"]))
    early = monthly.loc["1988-01":"1995-12"]
    print("without crisis months", [round(v, 2) for v in check_all], [round(v, 2) for v in check_ex])
    print("1988-1995 with and without the Gulf War", round(early["Oil"].corr(early["Shares"]), 2), round(drop(early, GULF)["Oil"].corr(drop(early, GULF)["Shares"]), 2))
    nominal = pd.DataFrame({"Oil": oil.pct_change(), "Price": shiller["Price"].pct_change()}).loc["2008-01":"2020-12"]
    print("2008-2020 nominal price only", round(nominal["Oil"].corr(nominal["Price"]), 2))
    calm = drop(monthly, CRISIS + GULF)
    rolling_calm = calm["Oil"].rolling(60).corr(calm["Shares"]).reindex(monthly.index).loc["1978-12":]
    print("rolling without crisis months, December", rolling_calm[rolling_calm.index.month == 12].round(2).to_dict())
    charts["osr-check"] = {
        "type": "line",
        "title": "Correlation of monthly changes in oil and US shares, with and without the crisis months",
        "subtitle": "Over rolling five-year windows, S&P 500 with dividends after inflation, 1978 to 2025",
        "source": SOURCE,
        "format": "ratio",
        "x": [str(m) for m in rolling.index],
        "series": [{"name": "All months", "data": [r(v, 3) for v in rolling]}, {"name": "Without the crisis months", "data": [r(v, 3) for v in rolling_calm]}],
        "directLabels": False,
        "markers": [{"x": "1990-08", "label": "Gulf War"}, {"x": "2008-09", "label": "Lehman"}, {"x": "2020-02", "label": "Pandemic"}],
        "note": [
            "Left out: the Gulf War months of August 1990 to February 1991, the financial crisis from September 2008 to March 2009 and the pandemic months of February to June 2020. Without them, each point uses the last 60 of the remaining months, and the months left out show as gaps.",
            "Over whole periods, the correlation without these months is {:.2f} from 1974 to 2007 (instead of {:.2f}), {:.2f} from 2008 to 2020 (instead of {:.2f}) and {:.2f} from 2021 to 2025.".format(check_ex[0], check_all[0], check_ex[1], check_all[1], check_ex[2]),
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
