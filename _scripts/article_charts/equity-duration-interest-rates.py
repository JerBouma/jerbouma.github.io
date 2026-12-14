"""The charts of /articles/equity-duration-interest-rates.

Writes assets/data/article-charts/equity-duration-interest-rates.json and nothing else. Yields,
equity durations, prices and Kenneth French's portfolios come through the Finance Toolkit (key in
FINANCIAL_MODELING_PREP_API_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/equity-duration-interest-rates.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import FixedIncome, Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "equity-duration-interest-rates"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
FRENCH = "Kenneth French Data Library, 6 portfolios formed on size and book-to-market"
YIELDS = "Federal Reserve Board, nominal yield curve (Gürkaynak, Sack and Wright)"
END = "data to 31 December 2025"
PORTFOLIOS = (
    "Growth is the average of the small and the large portfolio with the 30% of US shares that have the lowest book value for their price, and "
    "value that of the 30% with the highest, as Fama and French do for their HML factor. Returns include dividends and are before costs."
)
YIELD_NOTE = "The yield is that of a 10-year zero-coupon US Treasury at the end of the month, which the Federal Reserve has from August 1971."
# the Dow Jones Industrial Average at the end of 2021
COMPANIES = {
    "AAPL": "Apple", "AMGN": "Amgen", "AXP": "American Express", "BA": "Boeing", "CAT": "Caterpillar", "CRM": "Salesforce", "CSCO": "Cisco", "CVX": "Chevron", "DIS": "Disney", "DOW": "Dow",
    "GS": "Goldman Sachs", "HD": "Home Depot", "HON": "Honeywell", "IBM": "IBM", "INTC": "Intel", "JNJ": "Johnson & Johnson", "JPM": "JPMorgan Chase", "KO": "Coca-Cola", "MCD": "McDonald's", "MMM": "3M",
    "MRK": "Merck", "MSFT": "Microsoft", "NKE": "Nike", "PG": "Procter & Gamble", "TRV": "Travelers", "UNH": "UnitedHealth", "V": "Visa", "VZ": "Verizon", "WBA": "Walgreens", "WMT": "Walmart",
}
INDUSTRIES = {"Util": "Utilities", "Hshld": "Household goods", "Drugs": "Pharmaceuticals", "Rtail": "Retail", "Softw": "Software", "Chips": "Chips", "Insur": "Insurance", "Banks": "Banks", "Oil": "Oil and gas"}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": [{"name": c, "data": values(frame[c], digits)} for c in frame], **extra}


def french(file: str) -> pd.DataFrame:
    """Daily value-weighted returns, the first table of the file."""
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + file)
    return data[~data.index.duplicated(keep="first")].loc[:"2025-12-31"]


def monthly(daily):
    return (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1


def month_end(daily):
    daily = daily.dropna()
    return daily.groupby(daily.index.asfreq("M")).last()


def compound(returns) -> float:
    return (1 + returns).prod() - 1


def slope(returns, change) -> tuple:
    """Return per percentage point of yield, with its Newey-West t-value (6 months) and the R-squared."""
    both = pd.concat([returns, change], axis=1).dropna()
    fit = sm.OLS(both.iloc[:, 0], sm.add_constant(both.iloc[:, 1])).fit(cov_type="HAC", cov_kwds={"maxlags": 6})
    return fit.params.iloc[1] / 100, fit.tvalues.iloc[1], fit.rsquared


def two_stage(rate, growth, years=10, stable=0.03) -> float:
    """The two-stage dividend discount model for a dividend of 1, as get_two_stage_dividend_discount_model."""
    paid = [(1 + growth) ** t for t in range(1, years + 1)] or [1.0]
    value = sum(d / (1 + rate) ** t for t, d in enumerate(paid, 1)) if years else 0
    return value + paid[-1] * (1 + stable) / (rate - stable) / (1 + rate) ** years


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    curve = FixedIncome(start_date="1961-01-01", end_date="2025-12-31", rounding=8).get_federal_reserve_yield_curve().astype(float)
    ten, five = month_end(curve["10Y"]), month_end(curve["5Y"])
    change = ten.diff()
    six_daily = french("6_Portfolios_2x3_daily_CSV.zip")
    six = monthly(six_daily)
    growth, value = (six["SMALL LoBM"] + six["BIG LoBM"]) / 2, (six["SMALL HiBM"] + six["BIG HiBM"]) / 2
    factors = french("F-F_Research_Data_Factors_daily_CSV.zip")
    market = monthly(factors["Mkt-RF"] + factors["RF"])
    data = pd.DataFrame({"Growth shares": growth, "Value shares": value, "gap": growth - value, "large gap": six["BIG LoBM"] - six["BIG HiBM"], "market": market}).loc["1971-09":]

    # 1. the model: the same rise in the rate for a growing and a slow company
    rises = [r / 10000 for r in range(0, 301, 25)]
    model = pd.DataFrame({name: {r: two_stage(0.08 + r, g) / two_stage(0.08, g) - 1 for r in rises} for name, g in (("Growth company", 0.15), ("Slow company", 0.03))})
    rise_2022 = ten["2022-12"] - ten["2021-12"]
    facts["model"] = {"one point": model.loc[0.01].to_dict(), "rise of 2022": {"rise": rise_2022, **{str(g): two_stage(0.08 + rise_2022, g) / two_stage(0.08, g) - 1 for g in (0.03, 0.10, 0.15, 0.25)}},
                      "price per dollar paid": {str(g): two_stage(0.08, g) for g in (0.03, 0.15)}}
    lengths = pd.DataFrame({"Fall in value": {f"{n} years": two_stage(0.09, 0.15, n) / two_stage(0.08, 0.15, n) - 1 for n in (0, 5, 10, 15, 20)}})
    facts["model lengths"] = lengths.iloc[:, 0].to_dict()
    model.index = [f"{r * 100:.2f}" for r in model.index]
    out["eqd-model"] = {
        "type": "tabs", "title": "Fall in the value of a company when the discount rate goes up", "source": "Calculations with the two-stage dividend discount model",
        "note": ["Both companies start at a discount rate of 8%. The slow company raises its dividend by 3% a year forever. The growth company raises it by 15% a year for ten years and by 3% after that.",
                 "Dividends, growth and the risk premium stay the same, so only the rate changes. The size of the dividend makes no difference to the percentages."],
        "tabs": [chart("line", "By rise in the rate", "Change in value", model, subtitle="By rise of the discount rate in percentage points, from 8%", xname="Rise of the rate in percentage points"),
                 chart("bar", "By years of growth", "Change in value after a rise of one point", lengths, subtitle="By number of years in which the dividend grows by 15%, discount rate from 8% to 9%")],
    }

    # 2. the year 2022
    days = six_daily.loc["2022-01-01":"2022-12-31"]
    path = pd.DataFrame({"Growth shares": (days["SMALL LoBM"] + days["BIG LoBM"]) / 2, "Value shares": (days["SMALL HiBM"] + days["BIG HiBM"]) / 2})
    monthly_path = 100 * (1 + data.loc["2022-01":"2022-12", ["Growth shares", "Value shares"]]).cumprod()
    start = pd.DataFrame([[100.0, 100.0]], columns=monthly_path.columns, index=[pd.Period("2021-12", "M")])
    monthly_path = pd.concat([start, monthly_path])
    facts["2022"] = (monthly_path.iloc[-1] / 100 - 1).to_dict() | {"market": compound(data.loc["2022-01":"2022-12", "market"]), "yield": [ten["2021-12"], ten["2022-12"]], "daily path rebalanced": compound(path).to_dict()}
    facts["other years"] = {y: {c: compound(data.loc[f"{y}-01":f"{y}-12", c]) for c in ("Growth shares", "Value shares")} | {"yield": [ten[f"{y - 1}-12"], ten[f"{y}-12"]]} for y in (1980, 1999, 2000, 2020, 2021)}
    out["eqd-2022"] = {
        "type": "tabs", "title": "Growth and value shares in 2022", "source": f"{FRENCH} (daily); {YIELDS}, data to 31 December 2022",
        "note": [PORTFOLIOS, YIELD_NOTE],
        "tabs": [chart("line", "Shares", "Value of $100 in US growth and value shares", monthly_path, "price", 2, subtitle="Month-end values with dividends, December 2021 to December 2022"),
                 chart("line", "Yield", "Yield of the 10-year US Treasury", pd.DataFrame({"10-year yield": ten.loc["2021-12":"2022-12"]}), subtitle="Zero-coupon yield at the end of the month, December 2021 to December 2022")],
    }

    # 3. the duration of companies at the end of 2021 and their return in 2022
    toolkit = Toolkit(list(COMPANIES), api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2019-12-31", end_date="2022-12-31", benchmark_ticker=None)
    duration = toolkit.models.get_equity_duration()["2021"].astype(float)
    prices = toolkit.get_historical_data(period="yearly")["Adj Close"]
    table = pd.DataFrame({"duration": duration, "return": prices.loc["2022"] / prices.loc["2021"] - 1})
    facts["companies left out"] = list(table.index[table["duration"].isna()])
    table = table.dropna().sort_values("duration")
    facts["companies"] = {"n": len(table), "range": [table["duration"].min(), table["duration"].max()], "rank correlation": table.corr("spearman").iloc[0, 1], "table": table.round(3).to_dict("index"),
                          "shortest 13": table["return"].iloc[:13].median(), "longest 13": table["return"].iloc[-13:].median(), "fall per point": {t: duration[t] / 1.12 / 100 for t in ("GS", "V")}}
    # names that would cover a neighbour are left to the tooltip
    places = {t: {"label": False} for t in ("DOW", "IBM", "UNH", "JNJ", "PG", "AXP", "WMT", "NKE")} | {"GS": {"pos": "bottom"}, "AAPL": {"pos": "top"}, "MSFT": {"pos": "bottom"}, "DIS": {"pos": "left"}, "CRM": {"pos": "bottom"}}
    out["eqd-companies"] = {
        "type": "scatter", "title": "Equity duration of companies and their return in 2022", "subtitle": f"{len(table)} companies in the Dow Jones Industrial Average, equity duration at the end of 2021 in years and return with dividends in 2022",
        "source": "Company filings and prices via FinancialModelingPrep, data to 31 December 2022", "xname": "Equity duration in years", "yname": "Return in 2022", "xformat": "number", "yformat": "percent",
        "points": [{"name": COMPANIES[t], "x": round(r["duration"], 2), "y": round(r["return"], 4), **places.get(t, {})} for t, r in table.iterrows()],
        "note": ["Equity duration is the measure of Dechow, Sloan and Soliman: the average number of years until shareholders receive the cash flows in the price, with their assumptions (a cost of equity of 12%, and returns and growth that move back to a long-run level over ten years).",
                 f"The companies are those in the index at the end of 2021, and a point shows its name when you select it. Boeing, Home Depot and McDonald's are left out because their book equity was negative at the end of 2021. The rank correlation is {table.corr('spearman').iloc[0, 1]:.2f}."],
    }

    # 4. every year since 1972, and the long stretches
    years = data.index.year
    yearly = (1 + data[["Growth shares", "Value shares"]]).groupby(years).prod().sub(1).loc[1972:]
    yearly["gap"] = yearly["Growth shares"] - yearly["Value shares"]
    yearly["change"] = change.loc["1972":].groupby(change.loc["1972":].index.year).sum()
    sides = {"up": yearly[yearly["change"] > 0], "down": yearly[yearly["change"] < 0]}
    facts["years"] = {k: {"years": len(s), "value won": int((s["gap"] < 0).sum()), **s[["Growth shares", "Value shares", "gap"]].mean().to_dict()} for k, s in sides.items()}
    facts["years correlation"] = yearly["gap"].corr(yearly["change"])
    named = {2022, 2000, 1999, 1980, 2020, 1982}
    spans = {"Sep 1971 to Sep 1981": ("1971-09", "1981-09"), "Oct 1981 to Dec 2006": ("1981-10", "2006-12"), "Jan 2007 to Jul 2020": ("2007-01", "2020-07"), "Aug 2020 to Dec 2025": ("2020-08", "2025-12")}
    stretches = {}
    for name, (a, b) in spans.items():
        part, before = data.loc[a:b], pd.Period(a, "M") - 1
        stretches[name] = {c: (1 + compound(part[c])) ** (12 / len(part)) - 1 for c in ("Growth shares", "Value shares")}
        facts[f"stretch {name}"] = stretches[name] | {"yield": [ten[before], ten[b]]}
    facts["yield extremes"] = [str(ten.idxmax()), ten.max(), str(ten.idxmin()), ten.min()]
    out["eqd-history"] = {
        "type": "tabs", "title": "Yields and the lead of growth shares over value shares", "source": f"{FRENCH} (daily); {YIELDS}, {END}",
        "note": [PORTFOLIOS, YIELD_NOTE, f"The correlation between the two over the {len(yearly)} years is {yearly['gap'].corr(yearly['change']):.2f}. The periods in the second tab are split at the highest month-end yield (September 1981), the high of the value premium (December 2006) and the lowest yield (July 2020)."],
        "tabs": [{"type": "scatter", "label": "Every year", "title": "Change in the yield and growth minus value per calendar year", "subtitle": "Change of the 10-year US yield in percentage points and return of growth shares minus value shares, 1972 to 2025", "xname": "Change in the yield, points", "yname": "Growth minus value", "xformat": "ratio", "yformat": "percent",
                  "points": [{"name": str(y), "x": round(r["change"] * 100, 2), "y": round(r["gap"], 4), **({"pos": "top"} if y == 2022 else {} if y in named else {"label": False})} for y, r in yearly.iterrows()], "highlight": list(yearly.index).index(2022)},
                 chart("bar", "Long periods", "Return on growth and value shares while yields rose or fell", pd.DataFrame(stretches).T, subtitle="Per year with dividends. The yield rose in the first and last period and fell in the two between")],
    }

    # 5. the link over time
    moving = (data["gap"].rolling(60).cov(change) / change.rolling(60).var()).loc["1976-08":] / 100
    facts["rolling"] = {m: moving[m] for m in ("1990-12", "2005-12", "2009-12", "2021-08", "2025-12")} | {"low": [str(moving.idxmin()), moving.min()], "high": [str(moving.idxmax()), moving.max()]}
    cuts = {"Sep 1971 to Dec 1999": ("1971-09", "1999-12"), "2000 to 2009": ("2000-01", "2009-12"), "2010 to 2019": ("2010-01", "2019-12"), "2020 to 2025": ("2020-01", "2025-12")}
    facts["slopes"] = {name: {c: slope(data.loc[a:b, c], change) for c in ("Growth shares", "Value shares", "gap", "large gap")} for name, (a, b) in (cuts | {"all": ("1971-09", "2025-12"), "2010 to 2025": ("2010-01", "2025-12"), "2010 to 2021": ("2010-01", "2021-12"), "1971 to 2009": ("1971-09", "2009-12")}).items()}
    facts["slope without 2022"] = {"all": slope(data.loc[data.index.year != 2022, "gap"], change), "from 2010": slope(data.loc["2010":].loc[lambda d: d.index.year != 2022, "gap"], change)}
    early = pd.DataFrame({"gap": growth - value}).loc["1961-07":]
    facts["5-year yield from 1961"] = slope(early["gap"], five.diff())
    per_period = pd.DataFrame({name: {c: facts["slopes"][name][c][0] for c in ("Growth shares", "Value shares")} for name in cuts}).T
    regions = {"United States": data["gap"]} | {name: -monthly(french(f"{file}_3_Factors_Daily_CSV.zip")["HML"]) for name, file in (("Europe", "Europe"), ("Japan", "Japan"))}
    spans = {"Jul 1990 to Dec 2009": ("1990-07", "2009-12"), "2010 to 2025": ("2010-01", "2025-12")}
    facts["regions"] = {name: {s: slope(r.loc[a:b], change) for s, (a, b) in spans.items()} for name, r in regions.items()}
    abroad = pd.DataFrame({s: {name: facts["regions"][name][s][0] for name in regions} for s in spans})
    out["eqd-link"] = {
        "type": "tabs", "title": "Return on shares per point that the 10-year US yield rises", "source": f"{FRENCH} (daily) and Fama/French 3 factors of Europe and Japan; {YIELDS}, {END}",
        "note": ["A value of -5% means that the return was 5 points lower in a month in which the yield rose by one percentage point, measured with a regression of monthly returns on the change in the month-end yield.",
                 f"For growth minus value the t-value is {facts['slopes']['all']['gap'][1]:.1f} over the whole period and {facts['slopes']['2010 to 2025']['gap'][1]:.1f} from 2010 to 2025, when the yield explains {facts['slopes']['2010 to 2025']['gap'][2]:.0%} of the differences between months.",
                 "Europe and Japan use the value factor of Fama and French for those markets with the sign turned around, in dollars, against the US yield. " + PORTFOLIOS],
        "tabs": [chart("line", "Five years", "Growth minus value per point of yield, five-year windows", pd.DataFrame({"Growth minus value": moving}), subtitle="Monthly returns over the 60 months before, August 1976 to December 2025"),
                 chart("bar", "Growth and value", "Growth and value shares per point of yield", per_period, subtitle="Monthly returns, by period"),
                 chart("bar", "Europe and Japan", "Growth minus value per point of yield in three markets", abroad, subtitle="Monthly returns, by period")],
    }

    # 6. the industries
    industries = monthly(french("49_Industry_Portfolios_daily_CSV.zip"))
    spans = {"Sep 1971 to Dec 1999": ("1971-09", "1999-12"), "2010 to 2025": ("2010-01", "2025-12")}
    sensitivity = {s: {c: slope((industries[c] - market).loc[a:b], change) for c in INDUSTRIES} for s, (a, b) in spans.items()}
    facts["industries"] = sensitivity
    facts["industries 2022"] = {c: compound(industries.loc["2022-01":"2022-12", c]) for c in INDUSTRIES}
    shown = pd.DataFrame({s: {INDUSTRIES[c]: v[0] for c, v in rows.items()} for s, rows in sensitivity.items()}).sort_values("2010 to 2025")
    out["eqd-industries"] = {
        **chart("bar", "Industries", "Return of industries against the market per point that the yield rises", shown),
        "subtitle": "Monthly return minus that of the US market, per percentage point rise of the 10-year US yield", "source": f"Kenneth French Data Library, 49 industry portfolios and Fama/French factors (daily); {YIELDS}, {END}",
        "note": ["Nine of Kenneth French's 49 industry portfolios, value-weighted, sorted on the second period. A negative value means that the industry did worse than the market in months in which the yield rose.", YIELD_NOTE],
    }
    del out["eqd-industries"]["label"]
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
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))
