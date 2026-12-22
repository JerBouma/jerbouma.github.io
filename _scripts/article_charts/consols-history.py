"""The charts of /articles/consols-history.

Writes assets/data/article-charts/consols-history.json and nothing else.
The yearly series come from the Finance Toolkit's Economics module, which needs no key.
The daily price of the long gilt fund comes from the Toolkit class and needs a
FinancialModelingPrep key in FINANCIAL_MODELING_PREP_KEY.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/consols-history.py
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

SLUG = "consols-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

MILLENNIUM = "Bank of England, A millennium of macroeconomic data (v3.1)"
CONSOLS = "Consols / long-term government bond yields"
BANK_RATE = "Bank Rate (%, calendar year average)"
TEN_YEAR = "10 year/medium-term government bond yields"
CPI = "Consumer price index"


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


def charts() -> dict:
    economics = Economics(start_date="1086-01-01")
    data = economics.get_millennium_of_macroeconomic_data(series=[CONSOLS, BANK_RATE, TEN_YEAR, CPI])
    data.index = data.index.astype(str).astype(int)
    data = data.astype(float)
    consols = data[CONSOLS]
    bank_rate = data[BANK_RATE]
    ten_year = data[TEN_YEAR]
    cpi = data[CPI]
    out = {}

    out["csl-yield"] = {
        **line("Yield on consols", data.loc[1703:2015], {CONSOLS: "Consol yield"}, "percent", 4, area=True),
        "subtitle": "United Kingdom, average of each year, 1703 to 2015",
        "note": [
            "From 1756 to 2015 this is the yield on consols. For 1727 to 1753 it is the yield on the 3% perpetual annuities that came before them, and for 1703 to 1726 the yield on new long-term loans of the government.",
            "Between 1888 and 1903 the series is corrected for the conversion of 1888, which lowered the interest in two steps, so the yield of those years is not simply the interest divided by the price.",
            "The last consols were repaid on 5 July 2015, so 2015 is the average of about half a year.",
        ],
        "source": MILLENNIUM,
    }

    # the price of 100 pounds nominal of 3% consols: the interest divided by the yield
    price3 = (3 / consols).loc[1756:1879].to_frame("Price")
    out["csl-price"] = {
        **line("Price of 3% consols", price3, {"Price": "3% consols"}, "number", 1),
        "subtitle": "Pounds per 100 pounds nominal, average of each year, 1756 to 1879, calculated as the interest of 3 pounds divided by the yield",
        "note": [
            "A consol paid 3 pounds a year for every 100 pounds nominal and had no date of repayment, so its yield is 3 divided by its price. The chart turns that around to get the price from the yield.",
            "It stops in 1879. From 1881 the price was above 100 and buyers reckoned with a cut of the interest, which is why the yield of those years is a corrected one.",
        ],
        "source": MILLENNIUM,
    }

    rates = data.loc[1756:2015, [CONSOLS, BANK_RATE]]
    gap = (consols - bank_rate).loc[1756:2015].to_frame("Gap") * 100
    out["csl-bankrate"] = {
        "type": "tabs",
        "title": "Consol yield and Bank Rate",
        "subtitle": "United Kingdom, average of each year, 1756 to 2015: both rates, and the consol yield minus Bank Rate in percentage points",
        "note": [
            "Bank Rate is the rate at which the Bank of England lent to the money market, averaged over the calendar year. Until 1822 it stood at 5% without a change, the most the usury laws allowed.",
            "A gap below zero means that borrowing for a short time cost more than the government paid on a loan without an end date.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Both rates", line("Consol yield and Bank Rate", rates, {CONSOLS: "Consol yield", BANK_RATE: "Bank Rate"}, "percent", 4)),
            tab("Gap", line("Consol yield minus Bank Rate", gap, {"Gap": "Consol yield minus Bank Rate"}, "number", 2, kind="bar")),
        ],
    }

    # 2.5% consols from 1903: price, and what a holder had with the interest, after inflation
    price = (2.5 / consols).loc[1903:2014]
    total = pd.Series(index=range(1946, 2015), dtype=float)
    total[1946] = 100.0
    for year in range(1947, 2015):
        total[year] = total[year - 1] * (price[year] + 2.5) / price[year - 1]
    prices_index = cpi / cpi[1946]
    real_price = (price / price[1946] * 100 / prices_index).loc[1946:2014]
    real_total = (total / prices_index).loc[1946:2014]
    real_frame = pd.DataFrame({"Price": real_price, "Total": real_total})
    out["csl-real"] = {
        "type": "tabs",
        "title": "2.5% consols",
        "subtitle": "United Kingdom, average of each year: price in pounds per 100 pounds nominal, 1903 to 2014, and the price and the value with interest after consumer price inflation, 1946 to 2014, 1946 = 100",
        "note": [
            "The price is the interest of 2.5 pounds divided by the yield of the year. The value with interest adds the 2.5 pounds of each year and puts it back into consols at that year's average price.",
            "Both lines of the second tab are divided by the consumer price index, so 100 buys what the consols of 1946 bought. Taxes and dealing costs are left out.",
        ],
        "source": MILLENNIUM,
        "tabs": [
            tab("Price", line("Price of 2.5% consols", price.to_frame("Price"), {"Price": "2.5% consols"}, "number", 1, area=True)),
            tab("After inflation", line("2.5% consols after inflation", real_frame, {"Price": "Price", "Total": "With interest"}, "number", 1)),
        ],
    }

    redeem = data.loc[1990:2015, [CONSOLS, TEN_YEAR, BANK_RATE]]
    out["csl-redeem"] = {
        **line("Consol yield, 10-year yield and Bank Rate", redeem, {CONSOLS: "Consol yield", TEN_YEAR: "10-year yield", BANK_RATE: "Bank Rate"}, "percent", 4),
        "subtitle": "United Kingdom, average of each year, 1990 to 2015",
        "note": [
            "The 10-year yield is that of government bonds with about ten years to run. Consols were a small and little traded part of the debt by then, which is one reason why their yield stood above it.",
            "The last consols were repaid on 5 July 2015, so their yield of 2015 is the average of about half a year.",
        ],
        "source": MILLENNIUM,
    }

    toolkit = Toolkit(
        ["GLTL.L"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="2020-01-02",
        end_date="2025-12-31",
        benchmark_ticker=None,
        convert_currency=False,
    )
    history = toolkit.get_historical_data(period="daily")
    close_2025 = history["Close"].dropna().astype(float)
    adjusted = history["Adj Close"].dropna().astype(float).loc[:"2024-12-31"]
    # the article's period ends in 2024; the second tab runs the same series to December 2025
    close = close_2025.loc[:"2024-12-31"]
    fund = pd.DataFrame({"Close": close})
    fund.index = fund.index.astype(str)
    fund_2025 = pd.DataFrame({"Close": close_2025})
    fund_2025.index = fund_2025.index.astype(str)
    gilts_line = lambda frame: line("Price of a fund of long gilts", frame, {"Close": "Gilts of 15 years and longer"}, "ratio", 2)
    out["csl-gilts"] = {
        "type": "tabs",
        "title": "Price of a fund of long gilts",
        "subtitle": "SPDR Bloomberg 15+ Year Gilt UCITS ETF (GLTL), daily closing price in pounds, 2 January 2020 to 31 December 2024, and to 31 December 2025",
        "note": [
            "The fund holds British government bonds with 15 years or more to run and pays their interest out, so the closing price leaves that interest out, as the price of a consol does.",
        ],
        "source": "Daily prices via FinancialModelingPrep",
        "tabs": [
            tab("2020 to 2024", gilts_line(fund)),
            tab("2020 to 2025", gilts_line(fund_2025)),
        ],
    }

    # the numbers used in the text
    c = consols.loc[1756:2015]
    since = lambda s, lim: [y for y in s.index if s[y] > lim]
    facts = {
        "consol low, high 1756-2015": (c.idxmin(), c.min(), c.idxmax(), c.max()),
        "1715-1960 years, min, max, mean": (len(consols.loc[1715:1960]), consols.loc[1715:1960].min(), consols.loc[1715:1960].idxmax(), consols.loc[1715:1960].max(), consols.loc[1715:1960].mean()),
        "years above 6% to 2015": since(consols.loc[:2015], 0.06),
        "years 10% or more": [y for y in consols.index if consols[y] >= 0.10],
        "1710-1712, 1714": consols.loc[1710:1714].to_dict(),
        "mean 1756-1913, 1822-1913": (consols.loc[1756:1913].mean(), consols.loc[1822:1913].mean()),
        "price3 selected": price3["Price"].loc[[1756, 1762, 1775, 1784, 1792, 1797, 1798, 1802, 1815, 1824, 1844, 1852, 1879]].round(1).to_dict(),
        "price3 fall 1792-1798, 1775-1784": (price3["Price"][1798] / price3["Price"][1792] - 1, price3["Price"][1784] / price3["Price"][1775] - 1),
        "price3 min, max": (price3["Price"].idxmin(), price3["Price"].min(), price3["Price"].idxmax(), price3["Price"].max()),
        "price3 rise 1798-1852": price3["Price"][1852] / price3["Price"][1798],
        "nominal raised per 100 at 1798 price": 100 / price3["Price"][1798] * 100,
        "1822-1913 consol range, bank rate range": (consols.loc[1822:1913].min(), consols.loc[1822:1913].max(), bank_rate.loc[1822:1913].min(), bank_rate.loc[1822:1913].idxmin(), bank_rate.loc[1822:1913].max(), bank_rate.loc[1822:1913].idxmax()),
        "1822-1913 mean consol, bank rate": (consols.loc[1822:1913].mean(), bank_rate.loc[1822:1913].mean()),
        "1822-1913 sd of yearly change consol, bank rate (pp)": (consols.loc[1821:1913].diff().std() * 100, bank_rate.loc[1821:1913].diff().std() * 100),
        "1822-1913 years bank rate above consol": (int((gap["Gap"].loc[1822:1913] < 0).sum()), len(gap.loc[1822:1913])),
        "1756-2015 years bank rate above": (int((gap["Gap"] < 0).sum()), len(gap)),
        "gap extremes": (gap["Gap"].idxmin(), gap["Gap"].min(), gap["Gap"].idxmax(), gap["Gap"].max()),
        "gap 2009-2014 mean; 1864, 1866": (gap["Gap"].loc[2009:2014].mean(), gap["Gap"][1864], gap["Gap"][1866], bank_rate[1864], consols[1864]),
        "1932-1951 gap mean, bank rate": (gap["Gap"].loc[1932:1951].mean(), bank_rate.loc[1933:1950].mean()),
        "price 2.5 selected": price.loc[[1903, 1913, 1920, 1935, 1946, 1960, 1974, 1975, 1990, 1998, 2012, 2014]].round(1).to_dict(),
        "price low, high": (price.idxmin(), price.min(), price.idxmax(), price.max()),
        "price 1974/1946, 1920/1903": (price[1974] / price[1946] - 1, price[1920] / price[1903] - 1),
        "cpi 1974/1946, 2014/1946": (cpi[1974] / cpi[1946], cpi[2014] / cpi[1946]),
        "real price 1974, low": (real_price[1974], real_price.idxmin(), real_price.min(), real_price[2014]),
        "real total 1974, low, 1997, 1998, 2014": (real_total[1974], real_total.idxmin(), real_total.min(), real_total[1997], real_total[1998], real_total[2014]),
        "first year real total above 100": [y for y in real_total.loc[1947:].index if real_total[y] > 100][:1],
        "nominal total 1974": total[1974],
        "yield 1946, 1974; price change for +1pp at 2.59 and 15.17": (consols[1946], consols[1974], 2.5 / (consols[1946] + 0.01) / (2.5 / consols[1946]) - 1, 2.5 / (consols[1974] + 0.01) / (2.5 / consols[1974]) - 1),
        "redeem table": redeem.loc[2007:2015].round(4).to_dict(),
        "first year 10y below 4%, 3.5%": ([y for y in ten_year.loc[1990:].index if ten_year[y] < 0.04][:1], [y for y in ten_year.loc[1990:].index if ten_year[y] < 0.035][:1]),
        "ten-year low before 2009 (from 1929)": (ten_year.loc[:2008].idxmin(), ten_year.loc[:2008].min()),
        "price 2014, 2015 implied": (2.5 / consols[2014], 2.5 / consols[2015], 100 / (2.5 / consols[2014]) - 1),
        "fund first, last": (str(close.index[0]), close.iloc[0], str(close.index[-1]), close.iloc[-1]),
        "fund high, low": (str(close.idxmax()), close.max(), str(close.idxmin()), close.min(), close.min() / close.max() - 1),
        "fund adjusted high-low dates same": (adjusted.loc[close.idxmin()] / adjusted.loc[close.idxmax()] - 1, str(adjusted.idxmax()), str(adjusted.idxmin())),
        "fund around high": close.loc["2020-03-04":"2020-03-12"].round(2).to_dict(),
        "fund around low": close.loc["2023-10-17":"2023-10-25"].round(2).to_dict(),
        "fund 27 sep 2022, end 2021, end 2022": (close.loc["2022-09-27"], close.loc["2021-12-31"], close.loc["2022-12-30"]),
        "fund end 2024 vs high": close.iloc[-1] / close.max() - 1,
        "days high to low": (close.idxmin().to_timestamp() - close.idxmax().to_timestamp()).days,
        "fund to 2025 low, end, end vs high": (str(close_2025.idxmin()), close_2025.min(), close_2025.min() / close_2025.max() - 1, str(close_2025.index[-1]), close_2025.iloc[-1], close_2025.iloc[-1] / close_2025.max() - 1),
        "fund December 2025 mean": close_2025.loc["2025-12"].mean(),
    }
    for name, value in facts.items():
        print(f"{name:52s} {value if not isinstance(value, float) else round(value, 4)}")
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
