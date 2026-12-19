"""The charts of /articles/savings-and-loan-crisis.

Writes assets/data/article-charts/savings-and-loan-crisis.json and nothing else.
Freddie Mac's mortgage rate, the daily policy rates of the BIS, the OECD's house prices
and the outstanding mortgage rates of the FHFA come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/savings-and-loan-crisis.py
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

SLUG = "savings-and-loan-crisis"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FREDDIE = "Freddie Mac, Primary Mortgage Market Survey"
BIS = "Bank for International Settlements, central bank policy rates (daily)"
OECD = "OECD, Analytical house price indicators"
FHFA = "Federal Housing Finance Agency, National Mortgage Database"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(series) -> pd.Series:
    series = series.dropna().astype(float)
    series.index = series.index.astype(str)
    return series.sort_index()


def loan_value(rate_at_start: float, market_rate: float, months_left: int) -> float:
    """Value of a level-payment loan per 100 of its outstanding balance, discounted at the market rate."""
    old, new = rate_at_start / 12, market_rate / 12
    annuity_old = (1 - (1 + old) ** -months_left) / old
    annuity_new = (1 - (1 + new) ** -months_left) / new
    return annuity_new / annuity_old * 100


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1971-01-01", end_date="1995-12-31")

    # Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, averaged per month
    weekly = text_index(economics.get_mortgage_rate_30_year()["United States"])
    mortgage = weekly.groupby(weekly.index.str[:7]).mean()

    # the federal funds rate per day, averaged per month
    daily = text_index(economics.get_central_bank_policy_rate(countries="United States", period="daily")["United States"])
    funds = daily.groupby(daily.index.str[:7]).mean()

    # 1. what the old loans paid against what short money cost
    rates = pd.DataFrame({"new": mortgage, "funds": funds}).loc["1971-04":"1995-12"]
    rates["book"] = rates["new"].rolling(96, min_periods=36).mean()
    rates["margin"] = rates["book"] - rates["funds"]
    shown = rates.loc["1975-01":"1995-12"]
    out["snl-rates"] = {
        "type": "tabs",
        "title": "Mortgage rates and the federal funds rate",
        "subtitle": "United States, monthly averages, January 1975 to December 1995: rate on new 30-year fixed-rate mortgages, its average over the previous eight years and the federal funds rate",
        "note": [
            "The eight-year average stands in for what a book of fixed-rate mortgages paid: the average rate on new 30-year loans over the previous 96 months. Freddie Mac's survey starts in April 1971, so until March 1979 the average covers the months since then.",
            "The federal funds rate is the overnight rate between banks and stands in for the price of short money. Savings and loans paid less than that on their deposits as long as the ceilings of Regulation Q held, and those were phased out between 1980 and 1986.",
            "The margin is the eight-year average minus the federal funds rate, in percentage points. It is a measure of the squeeze on a lender with old loans and new funding, not the reported margin of the industry.",
        ],
        "source": f"{FREDDIE}; {BIS}",
        "tabs": [
            tab("Rates", chart("line", "Mortgage rates and the federal funds rate", shown, {"book": "Eight-year average", "new": "New 30-year mortgages", "funds": "Federal funds rate"}, "percent", 4)),
            tab("Margin", chart("line", "Eight-year average mortgage rate minus the federal funds rate", shown, {"margin": "Margin"}, "percent", 4, area=True)),
        ],
    }

    # 2. the value of a 30-year loan made in January 1977, at the rate on new loans of each month
    start = "1977-01"
    months = [m for m in mortgage.index if start <= m <= "1990-12"]
    worth = pd.DataFrame(
        {"value": [loan_value(mortgage.loc[start], mortgage.loc[m], 360 - i) for i, m in enumerate(months)]},
        index=months,
    )
    out["snl-value"] = chart(
        "line",
        "Value of a 30-year mortgage made in January 1977",
        worth,
        {"value": "Value per $100 of balance"},
        "number",
        2,
        subtitle="United States, monthly, January 1977 to December 1990: remaining payments discounted at the rate on new 30-year mortgages, per $100 of outstanding balance",
        note=[
            f"The loan is a 30-year mortgage with level monthly payments at {mortgage.loc[start] * 100:.2f}%, the average rate on new loans in January 1977. Each month its remaining payments are discounted at that month's rate on new 30-year mortgages and divided by the balance still owed.",
            "The loan is assumed to run to its last payment. Borrowers who moved often repaid early, at 100, so the loss on a real book of loans was smaller than the line shows.",
        ],
        source=FREDDIE,
    )

    # 3. house prices, in dollars and after inflation
    nominal = text_index(economics.get_house_prices(countries="United States", quarterly=True)["United States"])
    real = text_index(economics.get_house_prices(countries="United States", quarterly=True, inflation_adjusted=True)["United States"])
    houses = pd.DataFrame({"nominal": nominal, "real": real}).loc["1975Q1":"1995Q4"]
    houses = houses / houses.loc["1979Q1"] * 100
    out["snl-houses"] = chart(
        "line",
        "House prices in dollars and after inflation",
        houses,
        {"nominal": "In dollars", "real": "After inflation"},
        "number",
        2,
        subtitle="United States, quarterly, first quarter of 1975 to fourth quarter of 1995, first quarter of 1979 = 100",
        note=[
            "The index covers the whole country, seasonally adjusted. The real index divides it by the deflator of consumer spending. Prices in single states moved far more than the national index.",
        ],
        source=OECD,
    )

    # 4. then and now: the mortgages outstanding from 2013 against the policy rate, to 2024 and to 2025
    later = Economics(start_date="2013-01-01", end_date="2025-12-31")
    outstanding = later.get_outstanding_mortgage_rates()
    outstanding.index = outstanding.index.astype(str)
    policy = text_index(later.get_central_bank_policy_rate(countries="United States", period="daily")["United States"])
    policy_q = policy.groupby(pd.PeriodIndex(pd.to_datetime(policy.index), freq="Q").astype(str)).mean()
    full = pd.DataFrame({"book": outstanding["Average Rate"].astype(float), "new": outstanding["Market Rate"].astype(float)})
    full["policy"] = policy_q.reindex(full.index)
    full = full.loc["2013Q1":"2025Q4"]
    full["margin"] = full["book"] - full["policy"]
    now = full.loc["2013Q1":"2024Q4"]
    then_now_names = {"book": "Outstanding mortgages", "new": "New 30-year mortgages", "policy": "Policy rate"}
    svb = [{"x": "2023Q1", "label": "Silicon Valley Bank fails"}]
    then_now_title = "Rate on outstanding mortgages, rate on new mortgages and the policy rate"
    out["snl-then-now"] = {
        "type": "tabs",
        "title": then_now_title,
        "subtitle": "United States, quarterly, first quarter of 2013 to fourth quarter of 2024 and of 2025: average rate on mortgages outstanding, quarterly average rate on new 30-year fixed-rate mortgages and quarterly average policy rate",
        "note": [
            "The rate on outstanding mortgages is the average contract rate of all home loans outstanding at the end of each quarter in the National Mortgage Database, which the agency publishes to one decimal.",
            "The policy rate is the middle of the Federal Reserve's target range for the federal funds rate, averaged over the days of each quarter.",
        ],
        "source": f"{FHFA}; {FREDDIE}; {BIS}",
        "tabs": [
            tab("2013 to 2024", chart("line", then_now_title, now, then_now_names, "percent", 4, markers=svb)),
            tab("2013 to 2025", chart("line", then_now_title, full, then_now_names, "percent", 4, markers=svb)),
        ],
    }

    # the numbers the text uses
    book71_78 = rates["new"].loc["1971-04":"1978-12"].mean()
    neg = rates["margin"].loc["1975-01":] < 0
    negm = rates.index[rates.index >= "1975-01"][neg.values]
    runs = (neg != neg.shift()).cumsum()
    run_table = [(g.index[0], g.index[-1], len(g)) for _, g in neg.groupby(runs) if g.iloc[0]]
    pos_now = now["margin"] < 0
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "new mortgage: mean 1971-04..1978-12, max, date, min 1975-95, date": (round(book71_78, 4), round(rates["new"].max(), 4), rates["new"].idxmax(), round(shown["new"].min(), 4), shown["new"].idxmin()),
        "weekly mortgage max, date": (weekly.max(), weekly.idxmax()),
        "funds: max, date, mean 1981, mean 1978, mean 1986, 1993 mean": (round(rates["funds"].max(), 4), rates["funds"].idxmax(), round(rates["funds"].loc["1981-01":"1981-12"].mean(), 4), round(rates["funds"].loc["1978-01":"1978-12"].mean(), 4), round(rates["funds"].loc["1986-01":"1986-12"].mean(), 4), round(rates["funds"].loc["1993-01":"1993-12"].mean(), 4)),
        "book: 1978-12, 1979-10, 1981-06, 1981-12, 1982-12, 1986-12, max, date": (round(rates.loc["1978-12", "book"], 4), round(rates.loc["1979-10", "book"], 4), round(rates.loc["1981-06", "book"], 4), round(rates.loc["1981-12", "book"], 4), round(rates.loc["1982-12", "book"], 4), round(rates.loc["1986-12", "book"], 4), round(rates["book"].max(), 4), rates["book"].idxmax()),
        "book yearly means": rates["book"].groupby(rates.index.str[:4]).mean().round(4).loc["1975":].to_dict(),
        "funds yearly means": rates["funds"].groupby(rates.index.str[:4]).mean().round(4).loc["1975":].to_dict(),
        "margin yearly means": rates["margin"].groupby(rates.index.str[:4]).mean().round(4).loc["1975":].to_dict(),
        "margin: min, date; max, date": (round(shown["margin"].min(), 4), shown["margin"].idxmin(), round(shown["margin"].max(), 4), shown["margin"].idxmax()),
        "margin negative runs (first, last, months)": run_table,
        "margin negative months 1975-95, between 1978-10 and 1982-12": (int(neg.sum()), int((rates["margin"].loc["1978-10":"1982-12"] < 0).sum()), len(rates.loc["1978-10":"1982-12"])),
        "margin mean 1979-01..1982-06, 1975-01..1978-06, 1983-01..1989-12, 1986-01..1989-12, 1990-95": (round(rates["margin"].loc["1979-01":"1982-06"].mean(), 4), round(rates["margin"].loc["1975-01":"1978-06"].mean(), 4), round(rates["margin"].loc["1983-01":"1989-12"].mean(), 4), round(rates["margin"].loc["1986-01":"1989-12"].mean(), 4), round(rates["margin"].loc["1990-01":"1995-12"].mean(), 4)),
        "first month margin positive after 1981": rates.index[(rates.index > "1981-06") & (rates["margin"] > 0)][:3].tolist(),
        "loan: rate 1977-01, value min, date, 1979-09, 1980-04, 1982-12, 1986-12, 1990-12, first back above 100": (round(mortgage.loc[start], 4), round(worth["value"].min(), 2), worth["value"].idxmin(), round(worth.loc["1979-09", "value"], 2), round(worth.loc["1980-04", "value"], 2), round(worth.loc["1982-12", "value"], 2), round(worth.loc["1986-12", "value"], 2), round(worth.loc["1990-12", "value"], 2), worth.index[(worth.index > "1981-10") & (worth["value"] >= 100)][:1].tolist()),
        "loan: months below 80, below 70, first/last below 80": (int((worth["value"] < 80).sum()), int((worth["value"] < 70).sum()), worth.index[worth["value"] < 80][0], worth.index[worth["value"] < 80][-1]),
        "loan max and date": (round(worth["value"].max(), 2), worth["value"].idxmax()),
        "mortgage rate 1981-10, 1977-01..12 mean": (round(mortgage.loc["1981-10"], 4), round(mortgage.loc["1977-01":"1977-12"].mean(), 4)),
        "houses real: max to 1982, date, min 1979-1985, date, fall": (round(houses["real"].loc[:"1982Q4"].max(), 2), houses["real"].loc[:"1982Q4"].idxmax(), round(houses["real"].loc["1979Q1":"1985Q4"].min(), 2), houses["real"].loc["1979Q1":"1985Q4"].idxmin()),
        "houses real: max 1986-1992, date, min 1989-1995, date": (round(houses["real"].loc["1986Q1":"1992Q4"].max(), 2), houses["real"].loc["1986Q1":"1992Q4"].idxmax(), round(houses["real"].loc["1989Q1":"1995Q4"].min(), 2), houses["real"].loc["1989Q1":"1995Q4"].idxmin()),
        "houses real: first back above 1979 peak; back above 1989 peak by 1995?": (houses.index[(houses.index > "1982Q4") & (houses["real"] >= houses["real"].loc[:"1982Q4"].max())][:1].tolist(), round(houses.loc["1995Q4", "real"], 2)),
        "houses nominal: quarters with a fall, largest q fall, largest peak-to-trough": (houses.index[houses["nominal"].diff() < 0].tolist(), round(houses["nominal"].pct_change().min(), 4), houses["nominal"].pct_change().idxmin(), round((houses["nominal"] / houses["nominal"].cummax() - 1).min(), 4), (houses["nominal"] / houses["nominal"].cummax() - 1).idxmin()),
        "houses nominal: 1975Q1, 1986Q1, 1989Q4, 1995Q4; real same": (houses.loc[["1975Q1", "1982Q3", "1986Q1", "1989Q4", "1995Q4"]].round(2).to_dict()),
        "houses real falls: 1979 peak to trough, 1989 peak to trough": (round(houses["real"].loc["1979Q1":"1985Q4"].min() / houses["real"].loc[:"1982Q4"].max() - 1, 4), round(houses["real"].loc["1989Q1":"1995Q4"].min() / houses["real"].loc["1986Q1":"1992Q4"].max() - 1, 4)),
        "now": now.round(4).to_dict("index"),
        "2025": full.loc["2025Q1":].round(4).to_dict("index"),
        "now margin: min, date, negative quarters": (round(now["margin"].min(), 4), now["margin"].idxmin(), now.index[pos_now].tolist()),
        "now: book min, date; policy max, date; new max": (now["book"].min(), now.index[now["book"] == now["book"].min()].tolist(), round(now["policy"].max(), 4), now["policy"].idxmax(), now["new"].max(), now["new"].idxmax()),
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
