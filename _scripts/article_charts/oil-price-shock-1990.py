"""The charts of /articles/oil-price-shock-1990.

Writes assets/data/article-charts/oil-price-shock-1990.json and nothing else.
The S&P 500 closes need a FinancialModelingPrep key in the environment; the other series
(World Bank, NBER, BLS, BEA, BIS, US Treasury) come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/oil-price-shock-1990.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "oil-price-shock-1990"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

WB_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
SP_SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via FinancialModelingPrep"
NBER_SOURCE = "National Bureau of Economic Research, US business cycle dates"
BLS_SOURCE = "US Bureau of Labor Statistics"
BIS_SOURCE = "Bank for International Settlements, central bank policy rates"
TREASURY_SOURCE = "US Department of the Treasury, daily par yield curve rates"
OIL = "Crude oil average"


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


def monthly(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str).str[:7]
    return frame


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}
    economics = Economics(start_date="1960-01-01", end_date="2003-12-31")

    # 1. the oil price, in dollars of the day and in dollars of December 2003
    nominal = monthly(economics.get_commodity_prices(commodity=OIL))[OIL]
    real = monthly(economics.get_commodity_prices(commodity=OIL, deflate_with="United States", rounding=2))[OIL]
    both = pd.DataFrame({"real": real, "nominal": nominal}).loc["1970-01":"1991-12"]
    # where it stands: the same monthly price up to December 2025
    later = monthly(Economics(start_date="1989-01-01", end_date="2025-12-31").get_commodity_prices(commodity=OIL))[OIL].loc["1989-01":"2025-12"]
    out["o90-price"] = {
        "type": "tabs",
        "title": "Crude oil price around Iraq's invasion of Kuwait",
        "subtitle": "US dollars per barrel, monthly average, January 1989 to December 1991; from January 1970 to December 1991 in dollars of the day and in dollars of December 2003; and from January 1989 to December 2025",
        "note": [
            "The price is the World Bank's average of Brent, Dubai and West Texas Intermediate crude. Each point is the average of a month, so the highest and lowest days of the episode are not in it.",
            "The real price is each month's price multiplied by the US consumer price index of December 2003 and divided by the index of that month.",
        ],
        "source": f"{WB_SOURCE}; US consumer prices via the {GMDB_SOURCE}",
        "tabs": [
            tab("Price", chart("line", "Crude oil price", nominal.loc["1989-01":"1991-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2)),
            tab("In real terms", chart("line", "Crude oil price in real terms", both, {"real": "In dollars of December 2003", "nominal": "In dollars of the day"}, "price", 2, directLabels=False)),
            tab("1989 to 2025", chart("line", "Crude oil price", later.to_frame("oil"), {"oil": "Crude oil"}, "price", 2)),
        ],
    }

    # 2. the S&P 500 and how far it stood below its highest close
    toolkit = Toolkit(["^GSPC"], api_key=API_KEY, start_date="1989-01-03", end_date="2003-12-31", benchmark_ticker=None, progress_bar=False)
    sp500 = toolkit.get_historical_data()["Close"].dropna().astype(float)
    sp500.index = sp500.index.astype(str)
    days = list(sp500.index)
    window = sp500.loc["1990-01-02":"1991-12-31"]
    below_high = (sp500 / sp500.cummax() - 1).loc["1990-01-02":"1991-12-31"]
    out["o90-shares"] = {
        "type": "tabs",
        "title": "S&P 500 around Iraq's invasion of Kuwait",
        "subtitle": "Daily close, and each close as a percentage below the highest close up to that day, 2 January 1990 to 31 December 1991",
        "note": [
            "The S&P 500 is a price index, without dividends. The second tab compares each close with the highest close since 3 January 1989, which from 16 July 1990 to 12 February 1991 was the 368.95 of 16 July 1990.",
            "The index closed at 368.95 on 16 July 1990 and at 295.46 on 11 October 1990, 19.9% lower.",
        ],
        "source": SP_SOURCE,
        "tabs": [
            tab("Index", chart("line", "S&P 500, daily close", window.to_frame("sp500"), {"sp500": "S&P 500"}, "number", 2)),
            tab("Below its high", chart("line", "S&P 500 below its highest close", below_high.to_frame("gap"), {"gap": "S&P 500"}, "percent", 4)),
        ],
    }

    # 3. the recession: jobs and unemployment by month, split by the NBER's recession months, and GDP growth
    recession = monthly(economics.get_recession_indicator())["United States"]
    payrolls = monthly(economics.get_nonfarm_payrolls())["United States"] / 1000
    unemployment = monthly(economics.get_unemployment_rate(countries="United States", period="monthly"))["United States"]
    growth = economics.get_gross_domestic_product_growth(countries="United States")["United States"]
    growth.index = growth.index.astype(str)

    def split(series):
        """The series in two lines: the recession months (with the peak month before them) and the others."""
        series = series.loc["1989-01":"1992-12"]
        flag = recession.reindex(series.index).fillna(0)
        in_recession = (flag == 1) | (flag.shift(-1) == 1)
        outside = (flag == 0) | (flag.shift(-1) == 0)
        return pd.DataFrame({"recession": series.where(in_recession), "expansion": series.where(outside)})

    names = {"expansion": "Expansion", "recession": "Recession (NBER)"}
    out["o90-economy"] = {
        "type": "tabs",
        "title": "US jobs, unemployment and GDP growth around the recession of 1990 to 1991",
        "subtitle": "Nonfarm payrolls in millions and the unemployment rate, monthly, January 1989 to December 1992, seasonally adjusted; real GDP growth on the previous quarter, first quarter of 1989 to fourth quarter of 1992",
        "note": [
            "The recession months are those of the National Bureau of Economic Research: August 1990 to March 1991, the months after the peak of July 1990 up to the trough of March 1991. The recession line starts at the peak month so that it joins the other line.",
            "GDP growth is the change on the previous quarter and not an annual rate.",
        ],
        "source": f"{BLS_SOURCE}, nonfarm payrolls; OECD, unemployment rates and quarterly national accounts; {NBER_SOURCE}",
        "tabs": [
            tab("Jobs", chart("line", "US nonfarm payrolls", split(payrolls), names, "number", 3, directLabels=False)),
            tab("Unemployment", chart("line", "US unemployment rate", split(unemployment), names, "percent", 4, directLabels=False)),
            tab("GDP growth", chart("bar", "US real GDP growth on the previous quarter", growth.loc["1989Q1":"1992Q4"].to_frame("growth"), {"growth": "Real GDP growth"}, "percent", 4)),
        ],
    }

    # 4. inflation with and without energy, and the interest rates
    all_items = monthly(economics.get_inflation_rate(countries="United States", period="monthly"))["United States"]
    core = monthly(economics.get_inflation_rate(countries="United States", period="monthly", measure="core"))["United States"]
    energy = monthly(economics.get_inflation_rate(countries="United States", period="monthly", measure="energy"))["United States"]
    inflation = pd.DataFrame({"all": all_items, "core": core, "energy": energy}).loc["1989-01":"1991-12"]

    policy = economics.get_central_bank_policy_rate(period="daily")["United States"]
    policy.index = policy.index.astype(str)
    fixed_income = FixedIncome(start_date="1990-01-02", end_date="1991-12-31")
    treasury = fixed_income.get_treasury_rates()
    treasury.index = treasury.index.astype(str)
    rates = pd.DataFrame({"ten": treasury["10 Year"], "policy": policy.reindex(treasury.index, method="ffill")}).loc["1990-01-02":"1991-12-31"]
    out["o90-inflation"] = {
        "type": "tabs",
        "title": "US inflation and interest rates around the oil price shock of 1990",
        "subtitle": "Consumer prices against the same month a year earlier, January 1989 to December 1991; the federal funds target and the 10-year Treasury yield, daily, 2 January 1990 to 31 December 1991",
        "note": [
            "Inflation is the change in the consumer price index for all urban consumers on the same month a year earlier, not seasonally adjusted. Energy covers motor fuel, heating oil, gas and electricity.",
            "The policy rate is the federal funds target that the Bank for International Settlements records. The Federal Reserve did not announce its target in these years, so the dates are those on which the change showed in the market.",
        ],
        "source": f"{BLS_SOURCE}, consumer price index; {BIS_SOURCE}; {TREASURY_SOURCE}",
        "tabs": [
            tab("Inflation", chart("line", "US consumer price inflation", inflation, {"all": "All items", "core": "Excluding food and energy"}, "percent", 4)),
            tab("Energy", chart("line", "US consumer price inflation of energy", inflation, {"energy": "Energy"}, "percent", 4)),
            tab("Interest rates", chart("line", "Federal funds target and 10-year Treasury yield", rates, {"ten": "10-year Treasury yield", "policy": "Federal funds target"}, "percent", 4)),
        ],
    }

    # 5. then and now: the oil price of 2002 and 2003, and the S&P 500 around the start of both wars
    def around(last_close_before, span=60):
        position = days.index(last_close_before)
        path = sp500.iloc[position - span : position + span + 1]
        return pd.Series((path / sp500.loc[last_close_before] * 100).to_numpy(), index=range(-span, span + 1))

    paths = pd.DataFrame({"1991": around("1991-01-16"), "2003": around("2003-03-19")})
    out["o90-then-now"] = {
        "type": "tabs",
        "title": "Crude oil price and S&P 500 around the Iraq war of 2003",
        "subtitle": "US dollars per barrel, monthly average, January 2002 to December 2003; and the S&P 500 in the 60 trading days before and after the start of the wars of 1991 and 2003, last close before the first air strikes = 100",
        "note": [
            "The air strikes began after the New York close on 16 January 1991 and on 19 March 2003, so those closes are day 0 and the next trading day is the first one with the war under way.",
            "A strike in Venezuela's oil industry from December 2002 to February 2003 also took oil off the market in those months, so the price of early 2003 does not reflect Iraq alone.",
        ],
        "source": f"{WB_SOURCE}; {SP_SOURCE}",
        "tabs": [
            tab("Oil price", chart("line", "Crude oil price", nominal.loc["2002-01":"2003-12"].to_frame("oil"), {"oil": "Crude oil"}, "price", 2)),
            tab("Shares", chart("line", "S&P 500 around the start of the wars of 1991 and 2003", paths, {"1991": "Around 16 January 1991", "2003": "Around 19 March 2003"}, "number", 1, xname="Trading days from the last close before the war")),
        ],
    }
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
