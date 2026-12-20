"""The charts of /articles/lme-nickel-squeeze-2022.

Writes assets/data/article-charts/lme-nickel-squeeze-2022.json and nothing else.
The monthly metal prices come from the Finance Toolkit's Economics module, which needs no key.
The daily price of the nickel note comes from the Toolkit class and needs a
FinancialModelingPrep key in FINANCIAL_MODELING_PREP_KEY.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/lme-nickel-squeeze-2022.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "lme-nickel-squeeze-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK_SHEET = "World Bank, Commodity Price Data (The Pink Sheet)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def line(title, frame, names, fmt, digits=4, kind="line", area=False, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in chart["series"]:
            series["area"] = True
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def months(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def around(series: pd.Series, month: str, before: int = 12, after: int = 21) -> pd.Series:
    """The series from some months before a month to some months after it, with that month at 100."""
    position = series.index.get_loc(month)
    window = series.iloc[position - before : position + after + 1]
    return (window / series.loc[month] * 100).set_axis(range(-before, after + 1))


def charts() -> dict:
    economics = Economics(start_date="1960-01-01", end_date="2023-12-31")
    out = {}

    metals = ["Nickel", "Aluminum", "Zinc", "Copper", "Tin"]
    prices = months(economics.get_commodity_prices(commodity=metals))
    real = months(economics.get_commodity_prices(commodity=["Nickel"], deflate_with="United States"))
    nickel = prices["Nickel"]
    # a separate instance, so that the real prices stay in dollars of December 2023
    recent = months(Economics(start_date="2015-01-01", end_date="2025-12-31").get_commodity_prices(commodity=["Nickel"]))

    out["nk-price"] = {
        "type": "tabs",
        "title": "Nickel price",
        "subtitle": "Average price of each month in US dollars per tonne: January 2015 to December 2023, January 2015 to December 2025, and January 1980 to December 2023 in dollars of December 2023",
        "note": [
            "Each point is the average of the London Metal Exchange's daily settlement prices of a month. The trades of 8 March 2022 were cancelled and there was no trading until 16 March, so the $101,365 of that morning is in none of the averages.",
            "The second tab runs the same series to December 2025, when nickel averaged $14,884 a tonne. That is 56% below March 2022 and about a fifth below the average of 2021.",
            "The third tab is the same series corrected for the rise in US consumer prices, in dollars of December 2023. In those dollars the average of March 2022 is $36,194 and that of May 2007 is $76,969.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("2015 to 2023", line("Nickel price", prices.loc["2015-01":"2023-12"], {"Nickel": "Nickel"}, "number", 0, area=True)),
            tab("2015 to 2025", line("Nickel price", recent.loc["2015-01":"2025-12"], {"Nickel": "Nickel"}, "number", 0, area=True)),
            tab("Since 1980, real", line("Nickel price in dollars of December 2023", real.loc["1980-01":"2023-12"], {"Nickel": "Nickel"}, "number", 0, area=True)),
        ],
    }

    base = prices.loc["2021-01":"2021-12"].mean()
    index = (prices / base * 100).loc["2021-01":"2023-12"]
    out["nk-metals"] = {
        "type": "tabs",
        "title": "Nickel and other base metals",
        "subtitle": "Average price of each month, January 2021 to December 2023, average of 2021 = 100",
        "note": [
            "Russia is a large producer of nickel, aluminium and zinc, which is why the first tab sets those three next to each other. The second tab has copper and tin, of which it produces little.",
            "All five are London Metal Exchange prices in US dollars, set to 100 at their own average of 2021, so the chart compares the rises and says nothing about the price of a tonne.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("Nickel, aluminium and zinc", line("Nickel, aluminium and zinc", index, {"Nickel": "Nickel", "Aluminum": "Aluminium", "Zinc": "Zinc"}, "number", 1)),
            tab("Nickel, copper and tin", line("Nickel, copper and tin", index, {"Nickel": "Nickel", "Copper": "Copper", "Tin": "Tin"}, "number", 1)),
        ],
    }

    toolkit = Toolkit(
        ["JJN"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="2022-02-01",
        end_date="2022-04-29",
        benchmark_ticker=None,
    )
    history = toolkit.get_historical_data(period="daily")
    note = history["Close"].dropna().astype(float)
    volume = history["Volume"].dropna().astype(float)
    note_frame = pd.DataFrame({"JJN": note})
    note_frame.index = note_frame.index.astype(str)
    volume_frame = pd.DataFrame({"JJN": volume})
    volume_frame.index = volume_frame.index.astype(str)
    out["nk-days"] = {
        "type": "tabs",
        "title": "A nickel note in New York",
        "subtitle": "iPath Bloomberg Nickel Subindex Total Return ETN (JJN), daily, 1 February to 29 April 2022: closing price in US dollars, and notes traded",
        "note": [
            "The note is a debt security of Barclays that pays the return of an index of nickel futures on the London Metal Exchange. It traded on NYSE Arca, which stayed open while nickel trading in London was suspended from 8 to 16 March 2022.",
            "Its price is what buyers and sellers in New York agreed on and can differ from the value of the index, most of all on days when the futures behind the index did not trade.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            tab("Closing price", line("Closing price of the nickel note", note_frame, {"JJN": "Nickel note (JJN)"}, "price", 2)),
            tab("Notes traded", line("Notes traded per day", volume_frame, {"JJN": "Nickel note (JJN)"}, "number", 0, kind="bar")),
        ],
    }

    tin = prices["Tin"]
    compare = pd.DataFrame({"Tin": around(tin, "1985-10"), "Nickel": around(nickel, "2022-02")})
    tin_frame = prices.loc["1980-01":"1990-12", ["Tin"]]
    out["nk-tin"] = {
        "type": "tabs",
        "title": "Tin around 1985 and nickel around 2022",
        "subtitle": "Average price of each month: by months from October 1985 for tin and from February 2022 for nickel, that month = 100; and tin in US dollars per tonne, January 1980 to December 1990",
        "note": [
            "Month 0 is the last month before trading stopped: October 1985 for tin, which the London Metal Exchange suspended that month, and February 2022 for nickel. Month 21 is July 1987 and November 2023.",
            "Tin did not trade on the London Metal Exchange between October 1985 and June 1989, so the tin price of those months comes from other markets.",
        ],
        "source": PINK_SHEET,
        "tabs": [
            tab("Months from the suspension", line("Price by months from the suspension", compare, {"Tin": "Tin, 1985", "Nickel": "Nickel, 2022"}, "number", 1, xname="Months from the last month before the suspension")),
            tab("Tin, 1980 to 1990", line("Tin price", tin_frame, {"Tin": "Tin"}, "number", 0, area=True)),
        ],
    }

    # the numbers used in the text
    r = real["Nickel"]
    facts = {
        "nickel 2021-01..2022-12": nickel.loc["2021-01":"2022-12"].round(0).to_dict(),
        "nickel 2023": nickel.loc["2023-01":"2023-12"].round(0).to_dict(),
        "nickel average 2015-2020, 2021": (nickel.loc["2015-01":"2020-12"].mean(), nickel.loc["2021-01":"2021-12"].mean()),
        "nickel low 2015-2023": (nickel.loc["2015-01":"2023-12"].idxmin(), nickel.loc["2015-01":"2023-12"].min()),
        "nickel mar 2022 / feb 2022": nickel.loc["2022-03"] / nickel.loc["2022-02"] - 1,
        "nickel mar 2022 / 2021 avg": nickel.loc["2022-03"] / nickel.loc["2021-01":"2021-12"].mean() - 1,
        "peak 101365 / mar 2022 avg": 101365 / nickel.loc["2022-03"],
        "peak / 4 mar close, / 7 mar close": (101365 / 28919, 101365 / 48078, 48078 / 28919 - 1),
        "margin per lot 48078 -> 80000 (6 tonnes)": (80000 - 48078) * 6,
        "margin per lot 28919 -> 48078": (48078 - 28919) * 6,
        "nominal record month": (nickel.idxmax(), nickel.max()),
        "months above mar 2022 nominal": [m for m in nickel.index if nickel.loc[m] > nickel.loc["2022-03"]],
        "real record month": (r.idxmax(), r.max()),
        "real mar 2022, dec 2023": (r.loc["2022-03"], r.loc["2023-12"]),
        "real 1988-89 high": (r.loc["1987-01":"1990-12"].idxmax(), r.loc["1987-01":"1990-12"].max()),
        "nickel 2024-01..2025-12": recent["Nickel"].loc["2024-01":"2025-12"].round(0).to_dict(),
        "nickel dec 2025 / mar 2022, / 2021 avg": (recent["Nickel"].loc["2025-12"] / nickel.loc["2022-03"] - 1, recent["Nickel"].loc["2025-12"] / nickel.loc["2021-01":"2021-12"].mean() - 1),
        "nickel dec 2023 / mar 2022": nickel.loc["2023-12"] / nickel.loc["2022-03"] - 1,
        "nickel dec 2023 vs 2021 avg": nickel.loc["2023-12"] / nickel.loc["2021-01":"2021-12"].mean() - 1,
        "first month below feb 2022 after": [m for m in nickel.loc["2022-03":].index if nickel.loc[m] < nickel.loc["2022-02"]][:3],
        "index highs 2022": {k: (index[k].loc["2022-01":"2022-12"].idxmax(), round(index[k].loc["2022-01":"2022-12"].max(), 1)) for k in metals},
        "index feb, mar, jul 2022, dec 2023": index.loc[["2022-02", "2022-03", "2022-07", "2023-12"]].round(1).to_dict(),
        "mar / feb 2022 all": (prices.loc["2022-03"] / prices.loc["2022-02"] - 1).round(4).to_dict(),
        "jul 2022 / mar 2022 all": (prices.loc["2022-07"] / prices.loc["2022-03"] - 1).round(4).to_dict(),
        "aluminium, zinc record months to 2023": {k: (prices[k].idxmax(), round(prices[k].max(), 0)) for k in ["Aluminum", "Zinc", "Copper", "Tin"]},
        "note closes": note.loc["2022-02-23":"2022-03-31"].round(2).to_dict(),
        "note 7 mar / 4 mar": note.loc["2022-03-07"] / note.loc["2022-03-04"] - 1,
        "note 15 mar / 7 mar, 16 mar / 7 mar": (note.loc["2022-03-15"] / note.loc["2022-03-07"] - 1, note.loc["2022-03-16"] / note.loc["2022-03-07"] - 1),
        "note 9 mar / 8 mar": note.loc["2022-03-09"] / note.loc["2022-03-08"] - 1,
        "note 14 mar vs 4 mar": note.loc["2022-03-14"] / note.loc["2022-03-04"] - 1,
        "note first, last, high, low": (note.iloc[0], note.iloc[-1], str(note.idxmax()), note.max(), str(note.idxmin()), note.min()),
        "note volume 4, 7, 8 mar; feb mean": (volume.loc["2022-03-04"], volume.loc["2022-03-07"], volume.loc["2022-03-08"], volume.loc["2022-02-01":"2022-02-28"].mean()),
        "note closes april": note.loc["2022-04-01":"2022-04-29"].round(2).to_dict(),
        "tin 1985-07..1987-07": tin.loc["1985-07":"1987-07"].round(0).to_dict(),
        "tin low 1985-1990": (tin.loc["1985-10":"1990-12"].idxmin(), tin.loc["1985-10":"1990-12"].min(), tin.loc["1985-10":"1990-12"].min() / tin.loc["1985-10"] - 1),
        "tin high after 1985 to 1990": (tin.loc["1986-01":"1990-12"].idxmax(), tin.loc["1986-01":"1990-12"].max()),
        "tin dec 1990 vs oct 1985": tin.loc["1990-12"] / tin.loc["1985-10"] - 1,
        "tin average 1980-1984": tin.loc["1980-01":"1984-12"].mean(),
        "tin record to 1990": (tin.loc[:"1990-12"].idxmax(), tin.loc[:"1990-12"].max()),
        "first month tin above oct 1985": [m for m in tin.loc["1985-11":].index if tin.loc[m] > tin.loc["1985-10"]][:1],
        "compare": compare.round(1).to_dict(),
    }
    for name, value in facts.items():
        print(f"{name:44s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
