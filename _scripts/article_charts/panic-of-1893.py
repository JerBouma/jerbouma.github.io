"""The charts of /articles/panic-of-1893.

Writes assets/data/article-charts/panic-of-1893.json and nothing else.
Share prices, earnings and consumer prices come from Robert Shiller's US stock market data,
unemployment and real GDP from the Global Macro Database, both through the Finance Toolkit's
Economics module (no key needed).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/panic-of-1893.py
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

SLUG = "panic-of-1893"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SHILLER = "Robert Shiller, US stock market data (S&P Composite and consumer prices, monthly)"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen)"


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


def charts() -> dict:
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    out = {}

    # 1. Share prices and earnings, monthly 1890 to 1898, January 1893 = 100
    window = shiller[["Price", "Earnings"]].loc["1890-01":"1898-12"]
    rebased = window / window.loc["1893-01"] * 100
    rebased.columns = ["Share prices", "Earnings per share"]
    price_low = rebased["Share prices"].loc["1893-01":"1893-12"]
    earnings_low = rebased["Earnings per share"].loc["1893-01":]
    out["pn93-stocks"] = {
        **line(
            "Share prices and earnings of US companies",
            rebased,
            "number",
            1,
            markers=[
                {"x": "1893-05", "label": "Cordage fails"},
                {"x": "1895-02", "label": "Gold loan"},
            ],
        ),
        "subtitle": "S&P Composite, price and earnings per share, monthly, January 1890 to December 1898, January 1893 = 100",
        "note": [
            f"From January to {pd.Period(price_low.idxmin()).strftime('%B %Y')} share prices fell {1 - price_low.min() / 100:.0%}. "
            f"Their lowest point came in {pd.Period(rebased['Share prices'].loc['1893-01':].idxmin()).strftime('%B %Y')}, "
            f"{1 - rebased['Share prices'].loc['1893-01':].min() / 100:.0%} below January 1893, during the election campaign.",
            f"Earnings per share were lowest in {pd.Period(earnings_low.idxmin()).strftime('%B %Y')}, {1 - earnings_low.min() / 100:.0%} below January 1893. "
            "Shiller's earnings before 1926 are yearly figures spread over the months, so they move in steps.",
        ],
        "source": SHILLER,
    }

    # 2. Unemployment and real GDP, yearly 1890 to 1900
    unemployment = economics.get_unemployment_rate(countries="United States", gmdb_source=True)
    unemployment = unemployment["United States"] if isinstance(unemployment, pd.DataFrame) else unemployment
    unemployment.index = unemployment.index.astype(str).str[:4]
    gdp = economics.get_gross_domestic_product(countries="United States", inflation_adjusted=True, gmdb_source=True)
    gdp = gdp["United States"] if isinstance(gdp, pd.DataFrame) else gdp
    gdp.index = gdp.index.astype(str).str[:4]
    jobs = pd.DataFrame({"Unemployment rate": unemployment.loc["1890":"1900"]})
    output = pd.DataFrame({"Real GDP": gdp.loc["1890":"1900"] / gdp.loc["1892"] * 100})
    fall = gdp.loc["1894"] / gdp.loc["1892"] - 1
    out["pn93-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and output in the United States",
        "subtitle": "Yearly, 1890 to 1900; unemployment as a share of the labour force, real GDP with 1892 = 100",
        "note": [
            "Unemployment before 1948 is an estimate made long afterwards from census and industry data, not a survey of the time. Estimates for the worst year range from about 12% to 18%.",
            f"Real GDP fell {-fall:.0%} from 1892 to 1894, was almost back at its 1892 level in 1895, dipped again in 1896 and passed it in 1897.",
        ],
        "source": GMD,
        "tabs": [
            tab("Unemployment", line("Unemployment rate", jobs, "percent", 4, markers=[{"x": "1893", "label": "Panic"}])),
            tab("Real GDP", line("Real GDP", output, "number", 1, markers=[{"x": "1893", "label": "Panic"}])),
        ],
    }

    # 3. Consumer prices, yearly averages 1871 to 1900, 1892 = 100
    cpi = shiller["Consumer Price Index"].loc["1871-01":"1900-12"]
    cpi = cpi.groupby(cpi.index.str[:4]).mean()
    prices = pd.DataFrame({"Consumer prices": cpi / cpi.loc["1892"] * 100})
    out["pn93-prices"] = {
        **line(
            "Consumer prices in the United States",
            prices,
            "number",
            1,
            area=True,
            markers=[
                {"x": "1879", "label": "Back on gold"},
                {"x": "1890", "label": "Sherman Act"},
                {"x": "1896", "label": "Cross of Gold"},
            ],
        ),
        "subtitle": "Yearly average of the monthly consumer price index, 1871 to 1900, 1892 = 100",
        "note": [
            f"Prices fell {1 - cpi.loc['1896'] / cpi.loc['1873']:.0%} from 1873 to 1896 and {1 - cpi.loc['1896'] / cpi.loc['1892']:.0%} from 1892 to 1896. "
            "The index before 1913 is the one Shiller links to the official consumer price index, built from wholesale prices.",
        ],
        "source": SHILLER,
    }

    # 4. Then and Now: unemployment by years from 1892 and from 2007, and 1890 to 2025
    def years_from(series, start, years=10):
        part = series.loc[str(start) : str(start + years)]
        return part.to_numpy()

    paths = pd.DataFrame(
        {"From 1892": years_from(unemployment, 1892), "From 2007": years_from(unemployment, 2007)},
        index=[str(i) for i in range(11)],
    )
    long_run = pd.DataFrame({"Unemployment rate": unemployment.loc["1890":"2025"]})
    out["pn93-then"] = {
        "type": "tabs",
        "title": "US unemployment after the panic of 1893 and the crisis of 2008",
        "subtitle": "Unemployment as a share of the labour force, yearly; by years from 1892 and from 2007, and 1890 to 2025",
        "note": [
            f"From 1892 to 1894 unemployment rose from {unemployment.loc['1892']:.0%} to {unemployment.loc['1894']:.0%}. "
            f"From 2007 to 2010 it rose from {unemployment.loc['2007']:.1%} to {unemployment.loc['2010']:.1%}. It averaged {unemployment.loc['2025']:.1%} in 2025.",
            "The figures before 1948 are later estimates; those from 1948 come from the monthly household survey of the Bureau of Labor Statistics.",
        ],
        "source": GMD,
        "tabs": [
            tab("1892 and 2007", line("Unemployment rate", paths, "percent", 4, xname="Years after 1892 and 2007")),
            tab(
                "1890 to 2025",
                line(
                    "Unemployment rate",
                    long_run,
                    "percent",
                    4,
                    markers=[{"x": "1894", "label": "Panic of 1893"}, {"x": "1933", "label": "Great Depression"}, {"x": "2010", "label": "After 2008"}],
                ),
            ),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, indent=1) + "\n")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
