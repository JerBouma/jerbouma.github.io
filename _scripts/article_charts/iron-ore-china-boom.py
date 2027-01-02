"""The charts of /articles/iron-ore-china-boom.

Writes assets/data/article-charts/iron-ore-china-boom.json and nothing else.
Every series comes from the Finance Toolkit's Economics module: the monthly iron ore
price of the World Bank's Pink Sheet, and China's fixed investment and Australia's exports from
the Global Macro Database. None of them needs a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/iron-ore-china-boom.py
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

SLUG = "iron-ore-china-boom"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PINK = "World Bank, Commodity Price Data (The Pink Sheet)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
IRON = "Iron ore cfr spot"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def as_text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame.astype(float)


def charts() -> dict:
    out = {}

    # 1. China's fixed investment as a share of GDP, yearly, 1990 to 2016
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    investment = as_text(economics.get_fixed_investment_to_gdp_ratio(countries=["China"])).loc["1990":"2016"]
    out["ioc-investment"] = {
        **chart(
            "Fixed investment in China",
            investment,
            {"China": "Fixed investment to GDP"},
            "percent",
            markers=markers(("2001", "Joins the WTO"), ("2009", "Stimulus")),
            area=True,
        ),
        "subtitle": "Gross fixed capital formation as a share of GDP, yearly, 1990 to 2016",
        "note": [
            "Fixed investment is spending on buildings, roads, railways, machinery and other things that last: gross fixed capital formation in the national accounts, as a share of GDP in money of the day.",
            "It was 33% of China's GDP in 2000 and 44% in 2013, the highest share in these years.",
        ],
        "source": GMD,
    }

    # 2. The spot price of iron ore against the yearly contract, monthly, 2006 to 2010
    economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
    iron = as_text(economics.get_commodity_prices(commodity=IRON))
    out["ioc-contract"] = {
        **chart(
            "Spot price of iron ore in China",
            iron.loc["2006-01":"2010-12"],
            {IRON: "Iron ore, spot"},
            "number",
            1,
            markers=markers(("2008-02", "Vale contract +65%"), ("2009-07", "Stern Hu detained"), ("2010-04", "Quarterly prices")),
        ),
        "subtitle": "US dollars per dry tonne, ore with 62% to 63.5% iron delivered to China, monthly average, 2006 to 2010",
        "note": [
            "The World Bank's series follows the spot price of ore delivered to China from 2006 (63.5% iron until November 2008, 62% after). Before 2006 it holds the yearly contract price of Vale's Carajás ore at the Brazilian port, in US cents per unit of iron content, so it can't be set next to the spot price in dollars.",
            "The spot price was about $67 a tonne in January 2006 and $197 in March 2008, and about $60 at its low in April 2009. The yearly contract prices themselves are not in the series after 2005.",
        ],
        "source": PINK,
    }

    # 3. The real iron ore price, monthly, 2006 to 2016 and 2006 to 2025
    real = as_text(economics.get_commodity_prices(commodity=IRON, deflate_with="United States"))
    out["ioc-price"] = {
        "type": "tabs",
        "title": "Real price of iron ore",
        "subtitle": "US dollars per dry tonne in prices of December 2025, ore delivered to China, monthly average, 2006 to 2016 and 2006 to 2025",
        "note": [
            "The spot price of ore with 62% to 63.5% iron delivered to China, turned into prices of December 2025 with the US consumer price index.",
            "In money of December 2025 the price was about $299 a tonne in March 2008, $274 in February 2011 and $55 in December 2015. In December 2025 it was about $105.",
        ],
        "source": PINK + ", deflated with the US consumer price index",
        "tabs": [
            tab(
                "2006 to 2016",
                chart(
                    "Real price of iron ore",
                    real.loc["2006-01":"2016-12"],
                    {IRON: "Iron ore"},
                    "number",
                    0,
                    markers=markers(("2008-03", "Peak"), ("2011-02", "Second peak"), ("2015-12", "Low")),
                ),
            ),
            tab(
                "2006 to 2025",
                chart(
                    "Real price of iron ore",
                    real.loc["2006-01":"2025-12"],
                    {IRON: "Iron ore"},
                    "number",
                    0,
                    markers=markers(("2008-03", "Peak"), ("2015-12", "Low"), ("2021-06", "Peak of 2021")),
                ),
            ),
        ],
    }

    # 4. Australia's exports in billions of US dollars, yearly, 2000 to 2016
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    exports = (as_text(economics.get_exports(countries=["Australia"], usd=True)) / 1000).loc["2000":"2016"]
    out["ioc-australia"] = {
        **chart(
            "Exports of Australia",
            exports,
            {"Australia": "Exports, billions of US dollars"},
            "number",
            1,
            kind="bar",
            markers=markers(("2003", "Boom starts"), ("2011", "Peak")),
        ),
        "subtitle": "Exports of goods and services in billions of US dollars of the day, yearly, 2000 to 2016",
        "note": [
            "Exports of all goods and services, in US dollars of each year and not adjusted for inflation. Iron ore was one part of them, next to coal, gas, gold, farm goods and services. They also move with the Australian dollar, which rose against the US dollar during the boom.",
            "Australia exported $95 billion of goods and services in 2003 and $330 billion in 2011. In 2015 it was $243 billion.",
        ],
        "source": GMD,
    }

    # 5. Then and Now: the iron ore price by months from the peaks of February 2011 and June 2021
    def from_month(month, length=55):
        part = iron[IRON].loc[month:].iloc[:length]
        return pd.Series((part / part.iloc[0] * 100).to_numpy(), index=range(length))

    peaks = pd.DataFrame({"2011": from_month("2011-02"), "2021": from_month("2021-06")})
    peaks.index = [str(i) for i in peaks.index]
    out["ioc-then"] = {
        **chart(
            "Price of iron ore after its peaks",
            peaks,
            {"2011": "From February 2011", "2021": "From June 2021"},
            "number",
            1,
            markers=markers(("6", "Evergrande default")),
        ),
        "subtitle": "Spot price in US dollars, peak month = 100, by months from the peak, 54 months",
        "note": [
            "The spot price of ore delivered to China, in US dollars of the day, set to 100 in the month of each peak. The markers belong to the line from June 2021.",
            "Five months after its peak of June 2021 the price was at 45. After 54 months, in December 2025, it was at 49. After the peak of February 2011 it was at 30 after 54 months, in August 2015.",
        ],
        "source": PINK,
    }

    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
