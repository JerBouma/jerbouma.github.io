"""The charts of /articles/bp-deepwater-horizon-2010.

Writes assets/data/article-charts/bp-deepwater-horizon-2010.json and nothing else. The daily
prices of BP in London and New York, the FTSE 100, PG&E and the S&P 500 and the annual statements
of BP and PG&E come through the Finance Toolkit and need a FinancialModelingPrep key in the
environment (FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bp-deepwater-horizon-2010.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bp-deepwater-horizon-2010"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

PRICES = "Daily closing prices on the London Stock Exchange via FinancialModelingPrep"
FILINGS = "BP annual reports via FinancialModelingPrep"
PGE = "Daily closing prices and PG&E annual reports via FinancialModelingPrep"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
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


def move(series, start, end):
    return round(series.loc[end] / series.loc[start] - 1, 4)


def first_back(frame, column, start, level=100):
    later = frame.loc[start:]
    hits = later[later[column] >= level]
    return hits.index[0] if len(hits) else None


def charts() -> dict:
    out = {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]

    # BP in London against the FTSE 100, in pence and index points
    london = Toolkit(["BP.L"], api_key=key, start_date="2008-01-01", end_date="2025-12-31", benchmark_ticker="^FTSE", convert_currency=False, enforce_source="FinancialModelingPrep")
    history = london.get_historical_data()
    prices = history["Close"].astype(float)
    prices.index = prices.index.astype(str)
    prices = prices.rename(columns={"BP.L": "bp", "Benchmark": "index"}).dropna()

    # both set to 100 on 20 April 2010: the rig exploded that evening, after both markets had closed
    base = "2010-04-20"
    rebased = prices / prices.loc[base] * 100
    rebased["relative"] = rebased["bp"] / rebased["index"] * 100

    # the third tab of the long chart runs to December 2025, the rest of the article stops at 2015
    to_2025 = rebased.loc["2010-01-04":"2025-12-31"]
    to_2025 = to_2025.groupby(pd.to_datetime(to_2025.index).to_period("W-FRI")).tail(1)
    end_of_2025 = (prices.loc["2025-12-31", "bp"], rebased.loc["2025-12-31"].round(1).to_dict())
    after_2015 = rebased["bp"].loc["2016-01-01":"2025-12-31"]
    after_2015 = (round(after_2015.max(), 1), after_2015.idxmax(), round(after_2015.min(), 1), after_2015.idxmin())
    prices = prices.loc[:"2015-12-31"]
    rebased = rebased.loc[:"2015-12-31"]

    # 1. the share price in 2010, and 2. in the five years after
    year = rebased.loc["2010-04-01":"2010-12-31"]
    # the last close of each week, to keep the five years light
    later = rebased.loc["2010-01-04":"2015-12-31"]
    later = later.groupby(pd.to_datetime(later.index).to_period("W-FRI")).tail(1)
    out["bp-spill"] = {
        "type": "tabs",
        "title": "Share price of BP and the FTSE 100 after the blowout",
        "subtitle": "Daily closing prices in London without dividends, 20 April 2010 = 100, 1 April to 31 December 2010, and the share price of BP divided by the index",
        "note": [
            "Both lines are set to 100 on 20 April 2010. The Deepwater Horizon exploded at about 9.50 in the evening, Gulf of Mexico time, after the markets in London and New York had closed, so the first close after the blowout is that of 21 April.",
            "BP's shares trade in London in pence. The American depositary shares in New York, each worth six ordinary shares, fell by about as much in dollars: their lowest close was $27.02 on 25 June 2010, against $60.48 on 20 April.",
            "The second tab divides the BP line by the FTSE 100 line. A falling line means BP did worse than the index, whatever the direction of the market.",
        ],
        "source": PRICES,
        "tabs": [
            tab("Share price", chart("line", "BP and the FTSE 100", year, {"bp": "BP", "index": "FTSE 100"}, "number", 1)),
            tab("Against the index", chart("line", "BP divided by the FTSE 100", year, {"relative": "BP relative to the FTSE 100"}, "number", 1)),
        ],
    }

    out["bp-years"] = {
        "type": "tabs",
        "title": "Share price of BP and the FTSE 100 in the years after the blowout",
        "subtitle": "Weekly closing prices in London without dividends, 20 April 2010 = 100, January 2010 to 31 December 2015 and, in the third tab, to 31 December 2025, and the share price of BP divided by the index",
        "note": [
            "Each point is the last close of a week. Both lines are set to 100 on 20 April 2010, the last close before the blowout.",
            "Neither line includes dividends. BP paid none between the ex-dividend dates of 17 February 2010 and 9 February 2011, and a lower dividend than before the spill in every quarter after that.",
            "From the summer of 2014 the oil price fell by more than half, which weighed on BP and the other oil companies in 2014 and 2015.",
        ],
        "source": PRICES,
        "tabs": [
            tab("2010 to 2015", chart("line", "BP and the FTSE 100", later, {"bp": "BP", "index": "FTSE 100"}, "number", 1)),
            tab("Against the index", chart("line", "BP divided by the FTSE 100", later, {"relative": "BP relative to the FTSE 100"}, "number", 1)),
            tab("2010 to 2025", chart("line", "BP and the FTSE 100", to_2025, {"bp": "BP", "index": "FTSE 100"}, "number", 1)),
        ],
    }

    # 3. the accounts, 2005 to 2015, in US dollars
    company = Toolkit(["BP"], api_key=key, start_date="2005-01-01", end_date="2015-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    income = company.get_income_statement().T.astype(float)
    income.index = income.index.astype(str)
    income = income.loc["2005":"2015"]
    accounts = pd.DataFrame(
        {
            "pretax": income["Income Before Tax"] / 1e9,
            "net": income["Net Income"] / 1e9,
        }
    )
    out["bp-profit"] = {
        "type": "bar",
        "title": "BP's profit before tax and net income",
        "subtitle": "Per year, 2005 to 2015, in billions of US dollars",
        "note": [
            "BP charged $40.9 billion before tax for the spill in 2010, and smaller amounts in most years after; its own count of the charges came to $55.5 billion by the end of 2015.",
            "Net income is after tax and after the share of minority shareholders. BP reports in US dollars and its financial year is the calendar year.",
            "Profit in 2013 includes the gain on the sale of BP's half of the Russian venture TNK-BP to Rosneft, and 2014 and 2015 include the writedowns that followed the fall in the oil price from the summer of 2014.",
        ],
        "source": FILINGS,
        "x": list(accounts.index),
        "series": [
            {"name": "Profit before tax", "data": values(accounts["pretax"], 2)},
            {"name": "Net income", "data": values(accounts["net"], 2)},
        ],
        "format": "number",
    }

    # 4. the dividend and the cash
    adr = company.get_historical_data()
    dividends = adr["Dividends"]["BP"].astype(float)
    dividends.index = dividends.index.astype(str)
    # one American depositary share is six ordinary shares; BP declares its dividend in US cents per ordinary share
    quarterly = pd.Series(0.0, index=pd.period_range("2008Q1", "2015Q4", freq="Q").astype(str))
    for date, amount in dividends[dividends > 0].loc["2008-01-01":"2015-12-31"].items():
        quarterly[str(pd.Period(date, freq="Q"))] = amount / 6 * 100
    quarterly = pd.DataFrame({"dividend": quarterly})
    cash = company.get_cash_flow_statement().T.astype(float)
    cash.index = cash.index.astype(str)
    cash = cash.loc["2005":"2015"]
    flows = pd.DataFrame(
        {
            "operations": cash["Cash Flow from Operations"] / 1e9,
            "capex": -cash["Capital Expenditure"] / 1e9,
            "dividends": -cash["Dividends Paid"] / 1e9,
        }
    )
    out["bp-dividend"] = {
        "type": "tabs",
        "title": "BP's dividend and cash flow",
        "subtitle": "Dividend per ordinary share in US cents by quarter of the ex-dividend date, 2008 to 2015; cash from operations, capital spending and dividends paid per year, 2005 to 2015, in billions of US dollars",
        "note": [
            "The dividend is that of an American depositary share divided by six, the number of ordinary shares it stands for. A quarter without a bar is one in which the shares did not go ex-dividend: the second, third and fourth quarters of 2010.",
            "Cash from operations is after the payments for the spill that went through the accounts in each year, including BP's payments into the $20 billion trust it set up in 2010.",
        ],
        "source": "BP annual reports and dividends via FinancialModelingPrep",
        "tabs": [
            tab("Dividend per share", chart("bar", "Dividend per ordinary share", quarterly, {"dividend": "Dividend (US cents)"}, "number", 2)),
            tab("Cash flow", chart("bar", "Cash from operations, capital spending and dividends paid", flows, {"operations": "Cash from operations", "capex": "Capital spending", "dividends": "Dividends paid"}, "number", 2)),
        ],
    }

    # 5. then and now: PG&E after the Camp Fire of 8 November 2018
    utility = Toolkit(["PCG"], api_key=key, start_date="2016-01-01", end_date="2020-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    p_prices = utility.get_historical_data()["Close"].astype(float)
    p_prices.index = p_prices.index.astype(str)
    p_prices = p_prices.rename(columns={"PCG": "pcg", "Benchmark": "index"}).dropna()
    p_base = "2018-11-07"
    p_rebased = p_prices / p_prices.loc[p_base] * 100
    p_income = utility.get_income_statement().T.astype(float)
    p_income.index = p_income.index.astype(str)
    p_income = p_income.loc["2016":"2020"]
    p_accounts = pd.DataFrame({"operating": p_income["Operating Income"] / 1e9, "net": p_income["Net Income"] / 1e9})
    out["bp-then-now"] = {
        "type": "tabs",
        "title": "PG&E after the Camp Fire",
        "subtitle": "Daily closing prices without dividends, 7 November 2018 = 100, 1 October 2018 to 31 December 2020; operating income and net income per year, 2016 to 2020, in billions of US dollars",
        "note": [
            "Both lines are set to 100 on 7 November 2018, the last close before the Camp Fire started in the early morning of 8 November.",
            "PG&E paid no dividend in these years: it had stopped on 20 December 2017, after the wildfires of October 2017.",
            "The share price after 1 July 2020 is that of a company with almost four times as many shares, after the shares it issued to leave bankruptcy and to fund the trust for the victims of the fires.",
        ],
        "source": PGE,
        "tabs": [
            tab("Share price", chart("line", "PG&E and the S&P 500", p_rebased.loc["2018-10-01":"2020-12-31"], {"pcg": "PG&E", "index": "S&P 500"}, "number", 1)),
            tab("Profit, 2016 to 2020", chart("bar", "Operating income and net income", p_accounts, {"operating": "Operating income", "net": "Net income"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    close = prices["bp"]
    index = prices["index"]
    low_day = close.loc[base:"2010-12-31"].idxmin()
    a_close = adr["Close"]["BP"].astype(float)
    a_close.index = a_close.index.astype(str)
    shares = income["Weighted Average Shares"]
    p_close = p_prices["pcg"]
    summary = {
        "end of 2025": end_of_2025,
        "2016-2025 high, low": after_2015,
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "closes 19-23 Apr": close.loc["2010-04-19":"2010-04-23"].to_dict(),
        "21 Apr: bp, index": (move(close, base, "2010-04-21"), move(index, base, "2010-04-21")),
        "low 2010": (close.loc[low_day], low_day, move(close, base, low_day), move(index, base, low_day)),
        "relative low 2010": (round(rebased["relative"].loc[base:"2010-12-31"].min(), 1), rebased["relative"].loc[base:"2010-12-31"].idxmin()),
        "rebased on dates": {d: rebased.loc[d].round(1).to_dict() for d in ["2010-04-30", "2010-05-28", "2010-06-15", "2010-06-16", "2010-06-17", "2010-06-25", "2010-07-15", "2010-07-16", "2010-07-27", "2010-09-20", "2010-12-31", "2011-12-30", "2012-12-31", "2013-12-31", "2014-06-20", "2014-12-31", "2015-12-31"]},
        "largest one-day falls 2010": close.pct_change().loc["2010-01-01":"2010-12-31"].sort_values().head(6).round(4).to_dict(),
        "largest one-day rises 2010": close.pct_change().loc["2010-01-01":"2010-12-31"].sort_values().tail(4).round(4).to_dict(),
        "closes June": close.loc["2010-06-01":"2010-07-02"].to_dict(),
        "max 2011-2015 rebased": (round(rebased["bp"].loc["2011-01-01":].max(), 1), rebased["bp"].loc["2011-01-01":].idxmax()),
        "first back to 100": first_back(rebased, "bp", "2010-04-21"),
        "ADR 20 Apr, low": (a_close.loc[base], a_close.loc[base:"2010-12-31"].min(), a_close.loc[base:"2010-12-31"].idxmin()),
        "market value 20 Apr and low ($bn, ADR x weighted shares in ADR)": (round(a_close.loc[base] * shares["2010"] / 1e9, 1), round(a_close.loc[base:"2010-12-31"].min() * shares["2010"] / 1e9, 1)),
        "weighted shares (bn ordinary)": (shares / 1e9 * 6).round(2).to_dict(),
        "pretax (bn)": accounts["pretax"].round(2).to_dict(),
        "net (bn)": accounts["net"].round(2).to_dict(),
        "operating (bn)": (income["Operating Income"] / 1e9).round(2).to_dict(),
        "revenue (bn)": (income["Revenue"] / 1e9).round(2).to_dict(),
        "tax (bn)": (income["Income Tax Expense"] / 1e9).round(2).to_dict(),
        "avg net 2005-2009": round(accounts["net"].loc["2005":"2009"].mean(), 2),
        "quarterly dividend (c)": quarterly["dividend"].round(2).to_dict(),
        "flows (bn)": flows.round(2).to_dict(),
        "dividends paid 2009 vs 2011": (flows.loc["2009", "dividends"], flows.loc["2011", "dividends"]),
        "dividends saved 2010 vs 2009": round(flows.loc["2009", "dividends"] - flows.loc["2010", "dividends"], 2),
        "pcg closes": {d: p_close.loc[d] for d in ["2017-10-11", "2017-12-20", "2017-12-21", "2018-11-07", "2018-11-08", "2018-11-14", "2018-11-15", "2019-01-11", "2019-01-14", "2019-01-17", "2019-01-29", "2020-06-30", "2020-07-01", "2020-12-31"]},
        "pcg low after base": (p_close.loc[p_base:].min(), p_close.loc[p_base:].idxmin(), move(p_close, p_base, p_close.loc[p_base:].idxmin())),
        "pcg rebased": {d: p_rebased.loc[d].round(1).to_dict() for d in ["2018-11-15", "2019-01-14", "2019-01-29", "2020-07-01", "2020-12-31"]},
        "pcg accounts": p_accounts.round(2).to_dict(),
        "pcg shares (m)": (p_income["Weighted Average Shares"] / 1e6).round(0).to_dict(),
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
