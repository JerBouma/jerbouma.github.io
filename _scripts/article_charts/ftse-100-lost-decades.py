"""The charts of /articles/ftse-100-lost-decades.

Writes assets/data/article-charts/ftse-100-lost-decades.json and nothing else.
Index and ETF prices come from FinancialModelingPrep through the Finance Toolkit (key in
FINANCIAL_MODELING_PREP_API_KEY), UK consumer prices and the Jordà-Schularick-Taylor returns
through its Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ftse-100-lost-decades.py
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

SLUG = "ftse-100-lost-decades"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FMP = "Daily index prices via FinancialModelingPrep"
RECORD, RECORD_2018 = "1999-12-30", "2018-05-22"


def values(series, digits: int = 1) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) + 0.0 for v in series]


def line(title, frame, names, fmt="number", digits=1, **extra) -> dict:
    chart = {
        "type": "line",
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def month_end(series: pd.Series) -> pd.Series:
    """The last close of each month."""
    series = series.dropna()
    series.index = pd.PeriodIndex(series.index.astype(str), freq="D")
    return series.groupby(series.index.asfreq("M")).last()


def charts() -> tuple[dict, dict]:
    key = os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", "FINANCIAL_MODELING_PREP_KEY")
    toolkit = Toolkit(["^FTSE", "^GSPC", "ISF.L"], api_key=key, start_date="1994-01-03", end_date="2025-12-31", convert_currency=False, benchmark_ticker=None)
    close = toolkit.get_historical_data()["Close"]
    adjusted = toolkit.get_historical_data()["Adj Close"]
    close.index = close.index.astype(str)
    adjusted.index = adjusted.index.astype(str)
    ftse = close["^FTSE"].dropna()
    spx = close["^GSPC"].dropna()

    economics = Economics(start_date="1998-01-01", end_date="2025-12-31")
    cpi = economics.get_consumer_price_index(countries="United Kingdom", period="monthly")["United Kingdom"]
    cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
    
    out, stats = {}, {}
    record = ftse.loc[RECORD]
    after = ftse.loc["2000-01-04":]
    back = after[after > record].index[0]
    low03 = ftse.loc["2000-01-01":"2004-12-31"].idxmin()
    low09 = ftse.loc["2008-01-01":"2010-12-31"].idxmin()
    high07 = ftse.loc["2007-01-01":"2007-12-31"].idxmax()
    stats.update(record=record, back=back, back_close=ftse.loc[back], low03=low03, low03_v=ftse.loc[low03], low09=low09,
                 low09_v=ftse.loc[low09], high07=high07, high07_v=ftse.loc[high07], fall03=ftse.loc[low03] / record - 1,
                 fall09=ftse.loc[low09] / ftse.loc[high07] - 1)

    # 1. The FTSE 100, daily close, 1994 to 2020
    index = pd.DataFrame({"FTSE 100": ftse.loc["1994-01-04":"2020-12-31"]})
    out["f99-index"] = {
        **line("FTSE 100", index, {"FTSE 100": "FTSE 100"}, digits=1),
        "subtitle": "Daily close, index points, January 1994 to December 2020",
        "note": [
            f"The record close of 30 December 1999 was {record:,.1f}. The index fell to {stats['low03_v']:,.0f} on 12 March 2003, {abs(stats['fall03']):.0%} below the record, "
            f"rose to {stats['high07_v']:,.0f} in June 2007 and fell to {stats['low09_v']:,.0f} on 3 March 2009. It first closed above the 1999 record on 24 February 2015, at {stats['back_close']:,.1f}.",
            "The FTSE 100 is a price index: it follows the share prices of the 100 largest companies listed in London, weighted by market value, and leaves out their dividends. Days on which the exchange was closed repeat the last close.",
        ],
        "source": FMP,
        "markers": markers((RECORD, "Record"), (str(low03), "Low of 2003"), (str(low09), "Low of 2009"), (str(back), "Back above")),
    }

    # 2. FTSE 100 against the S&P 500, 30 December 1999 = 100
    both = pd.DataFrame({"ftse": ftse, "spx": spx}).loc[RECORD:"2020-12-31"].ffill()
    both = both / both.loc[RECORD] * 100
    sp_peak = spx.loc["2000-01-01":"2000-12-31"].max()
    sp_after = spx.loc["2000-04-01":]
    sp_back = sp_after[sp_after > sp_peak].index[0]
    last_below = sp_after[sp_after <= sp_peak].index[-1]
    sp_good = sp_after.loc[last_below:].index[1]
    stats.update(sp_back=sp_back, sp_good=sp_good, sp_2015=both.loc[str(back), "spx"], sp_2020=both["spx"].iloc[-1], ftse_2020=both["ftse"].iloc[-1])
    out["f99-sp"] = {
        **line("FTSE 100 and S&P 500", both, {"ftse": "FTSE 100", "spx": "S&P 500"}),
        "subtitle": "Daily close in each index's own currency, 30 December 1999 = 100, to December 2020",
        "note": [
            f"The S&P 500 peaked at {sp_peak:,.2f} on 24 March 2000. It closed above that on {pd.Timestamp(sp_back).strftime('%-d %B %Y')}, fell back below it in the financial crisis and passed it for good on {pd.Timestamp(sp_good).strftime('%-d %B %Y')}. "
            f"On the day the FTSE 100 regained its 1999 record, 24 February 2015, the S&P 500 stood at {stats['sp_2015']:.0f} on this scale. At the end of 2020 it was at {stats['sp_2020']:.0f} and the FTSE 100 at {stats['ftse_2020']:.0f}.",
            "Both are price indices without dividends, each in its own currency: pounds for the FTSE 100, dollars for the S&P 500.",
        ],
        "source": FMP,
        "markers": markers((str(sp_good), "S&P 500 back above"), (str(back), "FTSE 100 back above")),
    }

    # 3. Price against total return, the FTSE 100 through the iShares Core FTSE 100 fund
    fund = month_end(adjusted["ISF.L"]).loc["2007-12":"2025-12"]
    index_m = month_end(ftse).loc["2007-12":"2025-12"]
    recent = pd.DataFrame({"price": index_m / index_m.iloc[0] * 100, "total": fund / fund.iloc[0] * 100})
    recent.index = recent.index.astype(str)
    dividends = toolkit.get_historical_data()["Dividends"]["ISF.L"]
    dividends.index = dividends.index.astype(str)
    fund_close = close["ISF.L"].dropna()
    yearly_yield = dividends.groupby(dividends.index.str[:4]).sum().loc["2008":"2025"] / fund_close.groupby(fund_close.index.str[:4]).last().loc["2008":"2025"]
    stats.update(price_2020=recent.loc["2020-12", "price"], total_2020=recent.loc["2020-12", "total"], recent_price=recent["price"].iloc[-1], recent_total=recent["total"].iloc[-1],
                 yield_min=yearly_yield.min(), yield_max=yearly_yield.max(), yield_mean=yearly_yield.mean())
    out["f99-div"] = {
        **line("FTSE 100 with and without dividends", recent, {"price": "FTSE 100", "total": "With dividends"}),
        "subtitle": "End of month, December 2007 = 100, December 2007 to December 2025",
        "note": [
            f"At the end of 2020 the index stood at {stats['price_2020']:.0f} and the version with dividends reinvested at {stats['total_2020']:.0f}. At the end of 2025 they were at {stats['recent_price']:.0f} and {stats['recent_total']:.0f}.",
            f"The line with dividends is the price of the iShares Core FTSE 100 UCITS ETF (ISF), which holds the index's shares, adjusted for the dividends it paid out, after its running costs. Its prices in this source begin in March 2007. Its dividends came to between {stats['yield_min']:.1%} and {stats['yield_max']:.1%} of its price in each year from 2008 to 2025, {stats['yield_mean']:.1%} on average.",
        ],
        "source": "Daily index and fund prices via FinancialModelingPrep",
        "markers": markers(("2020-12", "End of 2020")),
    }

    # 4. After inflation, December 1999 = 100
    monthly = month_end(ftse).loc["1999-12":"2025-12"]
    prices = cpi.reindex(monthly.index)
    real = pd.DataFrame({"nominal": monthly / monthly.loc["1999-12"] * 100, "real": (monthly / prices) / (monthly.loc["1999-12"] / prices.loc["1999-12"]) * 100})
    real.index = real.index.astype(str)
    stats.update(dec25=ftse.iloc[-1], nominal_25=real["nominal"].iloc[-1], real_25=real["real"].iloc[-1], cpi_rise=prices.iloc[-1] / prices.loc["1999-12"] - 1,
                 real_max=real["real"].loc["2000-01":].max(), real_max_at=real["real"].loc["2000-01":].idxmax(), real_2015=real.loc["2015-02", "real"])
    common = {
        "note": [
            f"UK consumer prices rose {stats['cpi_rise']:.0%} from December 1999 to December 2025. The FTSE 100 closed 2025 at {stats['dec25']:,.1f}, {stats['nominal_25'] - 100:.0f}% above the record of 1999 in pounds "
            f"and {100 - stats['real_25']:.0f}% below it after inflation. The highest month after inflation was {pd.Period(stats['real_max_at']).strftime('%B %Y')}, at {stats['real_max']:.0f}.",
            "Each month is the last close of the month, divided by that month's consumer price index. Dividends are left out, as in the index itself.",
        ],
        "source": "Index prices via FinancialModelingPrep; consumer prices from the Bank for International Settlements",
    }
    out["f99-real"] = {
        "type": "tabs",
        "title": "FTSE 100 in pounds and after inflation",
        "subtitle": "End of month, December 1999 = 100",
        **common,
        "tabs": [
            tab("1999 to 2020", line("FTSE 100 in pounds and after inflation", real.loc[:"2020-12"], {"nominal": "In pounds", "real": "After inflation"}, subtitle="End of month, December 1999 = 100, December 1999 to December 2020", markers=markers(("2015-02", "Back above")))),
            tab("1999 to 2025", line("FTSE 100 in pounds and after inflation", real, {"nominal": "In pounds", "real": "After inflation"}, subtitle="End of month, December 1999 = 100, December 1999 to December 2025", markers=markers(("2015-02", "Back above")))),
        ],
    }

    # 5. Then and Now: months from the records of 1999 and 2018, record close = 100
    months = month_end(ftse)
    record_18 = ftse.loc[RECORD_2018]
    after_18 = ftse.loc["2018-05-23":]
    back_18 = after_18[after_18 > record_18].index[0]
    low_20 = ftse.loc["2018-01-01":"2022-12-31"].idxmin()

    def from_record(start_month, level, length=184):
        path = months.loc[start_month:] / level * 100
        path.iloc[0] = 100.0
        return path.reset_index(drop=True).iloc[:length]

    runs = pd.DataFrame({"y1999": from_record(pd.Period("1999-12", "M"), record), "y2018": from_record(pd.Period("2018-05", "M"), record_18)})
    runs.index = runs.index.astype(str)
    stats.update(record_18=record_18, back_18=back_18, low_20=low_20, low_20_v=ftse.loc[low_20], fall_20=ftse.loc[low_20] / record_18 - 1,
                 months_99=(pd.Period(back, "M") - pd.Period("1999-12", "M")).n, months_18=(pd.Period(back_18, "M") - pd.Period("2018-05", "M")).n,
                 run18_end=runs["y2018"].dropna().iloc[-1])
    out["f99-tan"] = {
        **line("FTSE 100 after its records of 1999 and 2018", runs, {"y1999": "From December 1999", "y2018": "From May 2018"}),
        "subtitle": "End-of-month close, record close = 100, by months from the record, to December 2025",
        "xname": "Months from the record",
        "note": [
            f"The record of 22 May 2018 was {record_18:,.2f}. The index fell to {stats['low_20_v']:,.0f} on 23 March 2020, {abs(stats['fall_20']):.0%} below it, and first closed higher on 3 February 2023, "
            f"{stats['months_18']} months after the record, against {stats['months_99']} months after December 1999. The 2018 line ends in December 2025, at {stats['run18_end']:.0f}.",
            "Month 0 is the record close itself; the later months are end-of-month closes against it.",
        ],
        "source": FMP,
        "markers": markers((str(stats["months_18"]), "2018 record passed"), (str(stats["months_99"]), "1999 record passed")),
    }
    return out, stats


def main():
    out, stats = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    for name, value in stats.items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()
