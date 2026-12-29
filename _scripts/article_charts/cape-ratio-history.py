"""The charts of /articles/cape-ratio-history.

Writes assets/data/article-charts/cape-ratio-history.json and nothing else.
Every series comes from Robert Shiller's US stock market data through the Finance Toolkit's
Economics module (monthly from 1871; no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/cape-ratio-history.py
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

SLUG = "cape-ratio-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Robert Shiller, US stock market data (S&P Composite, monthly)"
PEAKS = {"1901-06": "June 1901", "1929-09": "September 1929", "1966-01": "January 1966", "1999-12": "December 1999"}
LOWS = {"1920-12": "December 1920", "1932-06": "June 1932", "1974-12": "December 1974", "1982-07": "July 1982"}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, fmt, digits=4, **extra) -> dict:
    """A line chart of every column of frame."""
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": str(column), "data": values(frame[column], digits)} for column in frame.columns],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def after(total_return: pd.Series, starts: dict, months: int = 120) -> pd.DataFrame:
    """The real total return in each of the years after each start, the start = 100."""
    position = {date: i for i, date in enumerate(total_return.index)}
    paths = {}
    for date, name in starts.items():
        window = total_return.iloc[position[date] : position[date] + months + 1]
        paths[name] = (window / window.iloc[0] * 100).to_numpy()
    # one point a year: the month of the start and every twelfth month after it
    frame = pd.DataFrame(paths).iloc[::12]
    frame.index = [str(m // 12) for m in frame.index]
    return frame


def yearly_rate(total_return: pd.Series, date: str, months: int = 120) -> float:
    i = list(total_return.index).index(date)
    return (total_return.iloc[i + months] / total_return.iloc[i]) ** (12 / months) - 1


def charts() -> dict:
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    cape = shiller["CAPE"].loc["1881-01":"2025-12"]
    total = shiller["Real Total Return Price"]
    out = {}

    peak_marks = [{"x": d, "label": f"Peak, {d[:4]}"} for d in PEAKS]
    average = cape.mean()

    # 1. CAPE since 1881
    def cape_tab(label, end):
        frame = pd.DataFrame({"CAPE": cape.loc[:end]})
        chart = line("CAPE", frame, "multiple", 2, markers=peak_marks)
        chart["series"].append({"name": "Average 1881 to 2025", "data": [round(float(average), 2)] * len(frame), "reference": True})
        return tab(label, chart)

    out["cxt-cape"] = {
        "type": "tabs",
        "title": "Cyclically adjusted price-to-earnings ratio (CAPE) of US shares",
        "subtitle": "S&P Composite, monthly, price over the average of the previous ten years of earnings, both after inflation",
        "note": [
            "CAPE is the real price of the index divided by the average of its real earnings per share over the previous ten years. It starts in January 1881, ten years after Shiller's data begins.",
            f"The dashed line is the average from 1881 to 2025, about {average:.0f}. The first tab ends in December 2015, the last month whose following ten years the data covers.",
        ],
        "source": SOURCE,
        "tabs": [cape_tab("1881 to 2015", "2015-12"), cape_tab("1881 to 2025", "2025-12")],
    }

    # 2 and 3. The ten years after each peak and each low, real total return, start = 100
    note_paths = [
        "The real total return reinvests the dividends in the index and divides by the US consumer price index. It is before costs and taxes.",
    ]
    peaks = after(total, PEAKS)
    out["cxt-peaks"] = {
        **line("After the four highest CAPE peaks", peaks, "number", 1, xname="Years after the peak"),
        "subtitle": "S&P Composite, real total return with dividends reinvested, yearly from the month of the peak, peak = 100, ten years",
        "note": note_paths + [
            "Per year over the ten years: " + ", ".join(f"{name} {yearly_rate(total, d):.1%}" for d, name in PEAKS.items()) + ".",
        ],
        "source": SOURCE,
    }
    lows = after(total, LOWS)
    out["cxt-lows"] = {
        **line("After the four lowest CAPE troughs", lows, "number", 1, xname="Years after the low"),
        "subtitle": "S&P Composite, real total return with dividends reinvested, yearly from the month of the low, low = 100, ten years",
        "note": note_paths + [
            "Per year over the ten years: " + ", ".join(f"{name} {yearly_rate(total, d):.1%}" for d, name in LOWS.items()) + ".",
            "The low of June 1949 (CAPE 9.1) is left out because the one of December 1974 (8.3) was lower; the ten years after June 1949 returned 18.8% a year.",
        ],
        "source": SOURCE,
    }

    # 4. Every December from 1881 to 2015 and the eight extremes: CAPE against the next ten years
    rate = (total.shift(-120) / total) ** (1 / 10) - 1
    points = []
    for date in [f"{y}-12" for y in range(1881, 2016)]:
        if date in PEAKS or date in LOWS:
            continue
        points.append({"name": f"December {date[:4]}", "x": round(float(cape[date]), 2), "y": round(float(rate[date]), 4), "label": False})
    extremes = []
    for date, name in {**PEAKS, **LOWS}.items():
        extremes.append(len(points))
        points.append({"name": name, "x": round(float(cape[date]), 2), "y": round(float(rate[date]), 4)})
    sample = pd.DataFrame({"cape": cape, "rate": rate}).loc["1881-01":"2015-12"]
    out["cxt-scatter"] = {
        "type": "scatter",
        "title": "CAPE and the real return of the next ten years",
        "subtitle": "S&P Composite, CAPE at the start against the real total return per year over the next ten years, every December 1881 to 2015 and the eight extremes",
        "note": [
            "Each grey point is a December; the eight named points are the months of the four highest peaks and the four lowest troughs. The return reinvests dividends and is after US inflation, before costs and taxes.",
            f"Over all 1,620 starting months from 1881 to 2015 the correlation between CAPE and the return of the next ten years was {sample.corr().iloc[0, 1]:.2f}: higher prices came with lower returns, with a wide spread around that.",
        ],
        "xname": "CAPE at the start",
        "yname": "Real return per year, next ten years",
        "xformat": "number",
        "yformat": "percent",
        "highlight": extremes,
        "labels": True,
        "points": points,
        "lines": [{"axis": "y", "value": 0, "label": ""}],
        "source": SOURCE,
    }

    # 5. Then and Now: the ten years after March 2009 next to the ten years after July 1982
    recent = after(total, {"2009-03": "After March 2009", "1982-07": "After July 1982"})
    out["cxt-2009"] = {
        **line("After the lows of 1982 and 2009", recent, "number", 1, xname="Years after the low"),
        "subtitle": "S&P Composite, real total return with dividends reinvested, yearly from the month of the low, low = 100, ten years",
        "note": note_paths + [
            f"CAPE was {cape['2009-03']:.1f} in March 2009 and {cape['1982-07']:.1f} in July 1982. Per year over the next ten years the real total return was {yearly_rate(total, '2009-03'):.1%} and {yearly_rate(total, '1982-07'):.1%}.",
        ],
        "source": SOURCE,
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
