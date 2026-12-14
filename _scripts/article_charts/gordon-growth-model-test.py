"""The charts of /articles/gordon-growth-model-test.

Writes assets/data/article-charts/gordon-growth-model-test.json and nothing else. Everything is a
Finance Toolkit call (key in FINANCIAL_MODELING_PREP_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gordon-growth-model-test.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gordon-growth-model-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data, data to 31 December 2025"
RETURN = 0.07
# the Dow Jones Industrial Average at the end of 2015, without DD, GE and UTX (now RTX)
COMPANIES = {
    "AAPL": "Apple", "AXP": "American Express", "BA": "Boeing", "CAT": "Caterpillar", "CSCO": "Cisco", "CVX": "Chevron", "DIS": "Disney", "GS": "Goldman Sachs", "HD": "Home Depot",
    "IBM": "IBM", "INTC": "Intel", "JNJ": "Johnson & Johnson", "JPM": "JPMorgan Chase", "KO": "Coca-Cola", "MCD": "McDonald's", "MMM": "3M", "MRK": "Merck", "MSFT": "Microsoft",
    "NKE": "Nike", "PFE": "Pfizer", "PG": "Procter & Gamble", "TRV": "Travelers", "UNH": "UnitedHealth", "V": "Visa", "VZ": "Verizon", "WMT": "Walmart", "XOM": "ExxonMobil",
}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, area=False, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits), **({"area": True} if area else {})} for c in frame], **extra}


def per_year(series, start, end):
    start, end = pd.Period(start, "M"), pd.Period(end, "M")
    return (series[end] / series[start]) ** (12 / (end - start).n) - 1


def implied_growth(price, dividend, rate):
    return (rate * price - dividend) / (price + dividend)


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    shiller = Economics(start_date="1871-01-01", end_date="2025-12-31", rounding=8).get_shiller_stock_market_data().astype(float)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    price, dividend, wealth = shiller["Real Price"], shiller["Real Dividend"], shiller["Real Total Return Price"]
    ratio = price / dividend

    # 1. the return split into the parts of the model and the change in the price of a dollar of dividends
    parts = {}
    for name, (a, b) in {"1871 to 2025": ("1871-01", "2025-12"), "1871 to 1959": ("1871-01", "1959-12"), "1959 to 2025": ("1959-12", "2025-12")}.items():
        total = per_year(wealth, a, b)
        parts[name] = {"Dividends received": (1 + total) / (1 + per_year(price, a, b)) - 1, "Dividend growth": per_year(dividend, a, b), "Higher price per dollar of dividend": per_year(ratio, a, b), "Return": total}
    parts = pd.DataFrame(parts).T
    parts["Model only"] = (1 + parts["Dividends received"]) * (1 + parts["Dividend growth"]) - 1
    facts["parts"] = parts.to_dict("index")
    out["ggm-parts"] = {
        **chart("bar", "Parts", "The parts of the return on US shares", parts.iloc[:, :3].set_axis(["Dividends", "Dividend growth", "Valuation"], axis=1)),
        "subtitle": "Per year after inflation, January 1871 to December 2025 and the two periods around December 1959", "source": SHILLER,
        "note": ["The three parts multiply to the total return with dividends reinvested, so the percentages add up to slightly less than that return. 'Dividends' is the total return divided by the return on the price alone.",
                 "The model has the first two parts only. The third, 'Valuation', is the change in the price per dollar of dividend, which the model keeps constant."],
    }
    del out["ggm-parts"]["label"]

    # 2. the multiple, in the market and in the model
    growth = [g / 1000 for g in range(0, 60, 2)]
    curves = pd.DataFrame({f"{r:.0%} return": {g: (1 + g) / (r - g) for g in growth} for r in (0.06, 0.07, 0.08)})
    curves = curves.where(curves <= 120)
    curves.index = [f"{g:.1%}" for g in curves.index]
    model = lambda g, r=RETURN: (1 + g) / (r - g)
    facts["model multiples"] = {f"r {r} g {g}": model(g, r) for r in (0.06, 0.07, 0.08) for g in (0.011, 0.016, 0.021, 0.026)}
    facts["steps"] = {"1.6 to 2.6": model(0.026) / model(0.016) - 1, "5.8 to 6.3": model(0.063) / model(0.058) - 1, "5.8 to 5.3": model(0.053) / model(0.058) - 1, "1.6 to 2.1": model(0.021) / model(0.016) - 1}
    months = ["1871-01", "1929-09", "1932-06", "1982-07", "1999-12", "2000-08", "2009-03", "2025-12"]
    facts["market multiples"] = {m: ratio[m] for m in months} | {"median": ratio.median(), "lowest": str(ratio.idxmin()), "highest": str(ratio.idxmax()), "average 1871-1959": ratio[:"1959-12"].mean(), "average 1990-2025": ratio["1990-01":].mean()}
    out["ggm-multiple"] = {
        "type": "tabs", "title": "Price per dollar of dividend", "source": SHILLER,
        "note": ["The market series is the index divided by the dividends of the past twelve months, so it is one divided by the dividend yield. The model's value is the same multiple calculated from a required return and a growth rate: one plus the growth rate, divided by the return minus the growth rate.",
                 "Both rates are after inflation. Values above 120 are left out. When the growth rate reaches the return the value is infinite, and above it the formula has no meaning."],
        "tabs": [chart("line", "Market", "Price of US shares per dollar of dividend", pd.DataFrame({"Price per dollar of dividend": ratio}), "number", 1, area=True, subtitle="S&P Composite, price divided by the dividends of the past twelve months, 1871 to 2025"),
                 chart("line", "Model", "Value per dollar of dividend in the model", curves, "number", 1, subtitle="For a required return of 6%, 7% and 8% a year, by dividend growth per year forever", xname="Dividend growth per year")],
    }

    # 3. the growth in the price, and the growth that came
    implied = implied_growth(price, dividend, RETURN)
    past = (dividend / dividend.shift(360)) ** (1 / 30) - 1
    history = pd.DataFrame({"Growth in the price": implied, "Growth of the past 30 years": past})
    facts["implied"] = {m: implied[m] for m in months} | {"average": implied.mean()}
    facts["implied 2025 at other returns"] = {str(r): implied_growth(price["2025-12"], dividend["2025-12"], r) for r in (0.05, parts.loc["1871 to 2025", "Model only"], 0.06, 0.07, 0.08)}
    for years in (30, 50):
        stretch = ((dividend / dividend.shift(12 * years)) ** (1 / years) - 1).dropna()
        facts[f"best {years} years"] = [stretch.max(), str(stretch.idxmax())]
    later = ((dividend.shift(-240) / dividend) ** (1 / 20) - 1).dropna()
    pairs = pd.DataFrame({"Growth in the price": implied, "Growth that followed": later}).dropna()
    fifths = pairs.groupby(pd.qcut(pairs["Growth in the price"], 5, labels=["Lowest fifth", "Second", "Third", "Fourth", "Highest fifth"])).mean()
    facts["fifths"], facts["starting months"] = fifths.to_dict("index"), len(pairs)
    facts["fell short"] = (pairs["Growth that followed"] < pairs["Growth in the price"]).mean()
    facts["correlation"] = {"all": pairs.corr().iloc[0, 1], "to 1959": pairs[:"1959-12"].corr().iloc[0, 1], "from 1960": pairs["1960-01":].corr().iloc[0, 1]}
    out["ggm-implied"] = {
        "type": "tabs", "title": "Dividend growth in the price of US shares", "source": SHILLER,
        "note": ["The growth in the price is the growth rate at which the model gives exactly the market price, for a required return of 7% a year after inflation. That is close to the 7.1% that shares returned from 1871 to 2025. A return of 6% lowers the line by about one percentage point.",
                 "The second tab sorts 1,620 starting months, January 1871 to December 2005, into five groups by the growth in the price. The periods of twenty years overlap, so they hold fewer than eight that stand on their own."],
        "tabs": [chart("line", "History", "Dividend growth in the price, and over the past 30 years", history, subtitle="Per year after inflation, at a required return of 7%, January 1871 to December 2025"),
                 chart("bar", "Growth that followed", "Dividend growth in the price and over the next 20 years", fifths, subtitle="Per year after inflation, average per fifth of starting months, January 1871 to December 2005")],
    }

    # 4. the same question for companies
    names = list(COMPANIES)
    toolkit = Toolkit(names, api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2014-12-31", end_date="2025-12-31", benchmark_ticker=None)
    daily = toolkit.get_historical_data(period="daily")
    years = [int(str(i)[:4]) for i in daily.index]
    paid, close = daily["Dividends"][names].fillna(0).groupby(years).sum(), daily["Close"][names].groupby(years).last()
    table = pd.DataFrame({"Growth in the price": implied_growth(close.loc[2015], paid.loc[2015], 0.08), "Growth that followed": (paid.loc[2025] / paid.loc[2015]) ** (1 / 10) - 1})
    table["yield"] = paid.loc[2015] / close.loc[2015]
    table = table.sort_values("Growth in the price").rename(index=COMPANIES)
    facts["companies"] = table.to_dict("index")
    low, high = table.iloc[:13], table.iloc[14:]
    facts["companies median"] = {"all": table.median().to_dict(), "low 13": low.median().to_dict(), "high 13": high.median().to_dict()}
    facts["companies rank correlation"] = table.corr("spearman").iloc[0, 1]
    facts["companies above"] = int((table["Growth that followed"] > table["Growth in the price"]).sum())
    shown = table[["Growth in the price", "Growth that followed"]].copy()
    stopped = shown.index[shown["Growth that followed"] <= -1]
    facts["stopped"] = list(stopped)
    shown.loc[stopped, "Growth that followed"] = None
    out["ggm-companies"] = {
        **chart("bar", "Companies", "Dividend growth in the price and over the next ten years", shown),
        "subtitle": "Per year, 27 large US companies, price at the end of 2015 at a required return of 8%, dividends from 2015 to 2025", "source": "Prices and dividends via FinancialModelingPrep, data to 31 December 2025",
        "note": ["The companies in the Dow Jones Industrial Average at the end of 2015, without DuPont, General Electric and United Technologies, which were broken up. Sorted by the growth in the price. Boeing and Intel paid no dividend in 2025, so they have no bar for the growth that followed.",
                 "Growth rates are before inflation, and so is the required return of 8%. A different return moves all first bars by nearly the same amount and leaves the order as it is. Prices and dividends are adjusted for splits and spin-offs."],
    }
    del out["ggm-companies"]["label"]

    # 5. the model as a forecast of the next twenty years
    actual = ((wealth.shift(-240) / wealth) ** (1 / 20) - 1).dropna()["1901-01":]
    rows = {}
    for month, value in actual.items():
        growth_to_date, end = per_year(dividend, "1871-01", month), month + 240
        rows[str(month)] = {"Model": (1 + growth_to_date) / ratio[month] + growth_to_date, "Return that followed": value, "Plain average": per_year(wealth, "1871-01", month),
                            "growth expected": growth_to_date, "growth that came": per_year(dividend, month, end), "price per dollar of dividend": per_year(ratio, month, end)}
    forecast = pd.DataFrame(rows).T
    spans = {"1901 to 1959": forecast[:"1959-12"], "1960 to 2005": forecast["1960-01":]}
    facts["forecast"] = {name: frame.mean().to_dict() | {"months": len(frame), "miss model": (frame["Model"] - frame["Return that followed"]).abs().mean(), "miss average": (frame["Plain average"] - frame["Return that followed"]).abs().mean()} for name, frame in (spans | {"all": forecast}).items()}
    facts["forecast at"] = forecast.loc[["1932-06", "1982-07", "1999-12", "2005-12"]].to_dict("index")
    last = per_year(dividend, "1871-01", "2025-12")
    facts["model at 2025-12"] = (1 + last) / ratio["2025-12"] + last
    averages = pd.DataFrame({name: frame[["Model", "Return that followed"]].mean() for name, frame in spans.items()}).T
    out["ggm-forecast"] = {
        "type": "tabs", "title": "The model as a forecast of the return on US shares", "source": SHILLER,
        "note": ["The forecast is next year's dividend divided by the price, plus the growth rate. For the growth rate it takes the growth of the dividend after inflation from January 1871 up to the month of the forecast, so it uses nothing that wasn't known at the time. The plain average is the return on shares from January 1871 up to the same month.",
                 "The periods of twenty years overlap. The 1,260 starting months hold about six that stand on their own, and those from 1960 only three."],
        "tabs": [chart("line", "Forecasts", "Forecast and return per year over the next 20 years", forecast[["Model", "Return that followed"]], subtitle="Per year after inflation, by first month of the twenty years, January 1901 to December 2005"),
                 chart("bar", "Averages", "Average forecast and average return", averages, subtitle="Per year after inflation, by first month of the twenty years")],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, value in numbers.items():
        print(key, json.dumps(plain(value)))
