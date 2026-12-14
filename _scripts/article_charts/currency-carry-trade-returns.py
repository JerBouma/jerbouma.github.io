"""The charts of /articles/currency-carry-trade-returns.

Writes assets/data/article-charts/currency-carry-trade-returns.json and nothing else. The BIS exchange rates and policy
rates, the OECD interbank rates and the VIX and S&P 500 from Yahoo Finance come through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/currency-carry-trade-returns.py
"""

import json
import logging
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "currency-carry-trade-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS = "Bank for International Settlements, exchange rates and central bank policy rates"
FIRST, LAST = "1990-01", "2025-12"
NAMES = {
    "Japan": "Japanese yen", "Switzerland": "Swiss franc", "Germany": "Mark and euro", "Canada": "Canadian dollar", "Sweden": "Swedish krona",
    "Norway": "Norwegian krone", "United Kingdom": "Pound", "Australia": "Australian dollar", "New Zealand": "New Zealand dollar",
}
MAJOR = [*NAMES, "United States"]
EMERGING = ["Brazil", "Chile", "Colombia", "Czech Republic", "Hungary", "Iceland", "India", "Israel", "Mexico", "Philippines", "Poland",
            "South Africa", "South Korea", "Turkey"]
PERIODS = [("1990-01", "1998-12"), ("1999-01", "2007-12"), ("2008-01", "2015-12"), ("2016-01", "2025-12")]


def r(value, digits: int = 4) -> float:
    return round(float(value), digits)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def weights(rates: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    """Plus 1/n in the n highest rates and minus 1/n in the n lowest; currencies with the same rate share a place."""

    def side(ascending: bool) -> pd.DataFrame:
        first = rates.rank(axis=1, ascending=ascending, method="min")
        size = rates.rank(axis=1, ascending=ascending, method="max") - first + 1
        return ((n + 1 - first) / size).clip(0, 1).fillna(0) / n

    return side(False) - side(True)


def trade(rates: pd.DataFrame, fx: pd.DataFrame, currencies: list, n: int = 3, start: str = FIRST) -> pd.DataFrame:
    """Monthly result in US dollars of the positions chosen on the rates at the end of the month before."""
    known = rates[currencies].shift(1).loc[start:LAST]
    w = weights(known, n)
    spot = (fx[currencies].shift(1) / fx[currencies] - 1).loc[start:LAST]
    interest = known / 12
    return pd.DataFrame({
        "total": (w * ((1 + spot) * (1 + interest) - 1)).sum(axis=1),
        "spot": (w * spot).sum(axis=1),
        "interest": (w * interest).sum(axis=1),
        "turnover": w.drop(columns="United States").diff().abs().sum(axis=1),
    })


def summary(x: pd.Series) -> dict:
    wealth = pd.concat([pd.Series({"start": 1.0}), (1 + x).cumprod()])
    fall = wealth / wealth.cummax() - 1
    return {"per year": r(wealth.iloc[-1] ** (12 / len(x)) - 1), "vol": r(x.std() * 12**0.5), "sharpe": r(x.mean() / x.std() * 12**0.5, 2), "t": r(x.mean() / x.std() * len(x) ** 0.5, 1),
            "skew": r(x.skew(), 2), "worst fall": r(fall.min()), "at": fall.idxmin(), "worst": r(x.min()), "month": x.idxmin(), "share positive": r((x > 0).mean(), 3), "end": r(wealth.iloc[-1], 3)}


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1986-01-01", end_date="2025-12-31")
    fx = economics.get_exchange_rates(period="daily", rounding=8).astype(float)
    policy = economics.get_central_bank_policy_rate(period="daily", rounding=6).astype(float)
    interbank = economics.get_short_term_interest_rate(period="monthly", rounding=6).astype(float)
    fx.index, policy.index, interbank.index = fx.index.astype(str), policy.index.astype(str), interbank.index.astype(str)
    daily = fx
    fx, rates = (d.ffill().groupby(d.index.str[:7]).last() for d in (fx, policy))
    # the euro area rate since 1999, after the Bundesbank's
    rates["Germany"] = rates["Germany"].where(rates.index < "1999-01", rates["Euro Area"])

    main = trade(rates, fx, MAJOR)
    wealth = (1 + main[["total", "spot"]]).cumprod()
    wealth = pd.concat([pd.DataFrame({"total": [1.0], "spot": [1.0]}, index=["1989-12"]), wealth])
    fall = wealth["total"] / wealth["total"].cummax() - 1
    years = (1 + main["total"]).groupby(main.index.str[:4]).prod() - 1

    def split(x: pd.DataFrame) -> dict:
        return summary(x["total"]) | {"interest": r(x["interest"].mean() * 12), "spot": r(x["spot"].mean() * 12)}

    for a, b in ((FIRST, LAST), (FIRST, "2007-12"), ("2008-01", LAST), *PERIODS):
        facts[f"{a} {b}"] = split(main[a:b])
    peak = wealth["total"][:"2009-01"].idxmax()
    facts["fall"] = {"peak": peak, "low": r(fall.min()), "at": fall.idxmin(), "back": next(m for m in wealth.index if m > "2009-01" and wealth["total"][m] > wealth["total"][peak]),
                     "level first reached": next(m for m in wealth.index if wealth["total"][m] >= wealth["total"]["2009-01"]), "spot end": r(wealth["spot"].iloc[-1]), "total end": r(wealth["total"].iloc[-1], 3)}
    facts["worst months"] = main["total"].nsmallest(8).round(4).to_dict()
    facts["best months"] = main["total"].nlargest(4).round(4).to_dict()
    facts["ten largest moves"] = main["total"].loc[main["total"].abs().nlargest(10).index].round(4).to_dict()
    facts["years"] = years.round(3).to_dict() | {"losing": int((years < 0).sum())}
    facts["without October 2008"] = {k: r((1 + x.drop("2008-10")).prod() ** (12 / (len(x) - 1)) - 1) for k, x in (("all", main["total"]), ("2008-2025", main["total"]["2008":]))}
    facts["October 2008"] = {"weights": weights(rates[MAJOR].shift(1).loc["2008-10":"2008-10"]).iloc[0].round(2).to_dict(), "spot": (fx[MAJOR].shift(1) / fx[MAJOR] - 1).loc["2008-10"].round(3).to_dict()}
    place = weights(rates[MAJOR].shift(1).loc[FIRST:LAST])
    facts["share of months held"] = {"high": (place > 0).mean().round(2).to_dict(), "low": (place < 0).mean().round(2).to_dict()}
    out["cct-total"] = {
        "type": "tabs", "title": "The carry trade in ten major currencies",
        "subtitle": "Three highest policy rates against the three lowest, in US dollars, January 1990 to December 2025",
        "note": ["Each month starts with equal positions in the three currencies with the highest policy rates and equal loans in the three with the lowest, on the rates at the end of the month before. Currencies with the same rate share a place. The result is per dollar of currencies bought, before costs and without interest on collateral.",
                 "The currencies are the US, Canadian, Australian and New Zealand dollars, the yen, the Swiss franc, the pound, the Swedish krona, the Norwegian krone, and the German mark until 1998 and the euro since. Where no policy rate was published (Japan in parts of 1999 to 2006 and in 2013 to 2016), the last one is kept."],
        "source": f"{BIS}, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "Value of $1", "title": "Value of $1 from December 1989", "x": list(wealth.index), "format": "price",
             "series": [{"name": "With interest", "data": values(wealth["total"], 3)}, {"name": "Exchange rates only", "data": values(wealth["spot"], 3)}]},
            {"type": "bar", "label": "Per year", "title": "Result per calendar year", "x": list(years.index), "format": "percent", "cards": False, "series": [{"name": "Carry trade", "data": values(years)}]},
        ],
    }

    # 2. currency by currency against the US dollar
    known = rates[MAJOR].shift(1).loc[FIRST:LAST]
    table = pd.DataFrame({"gap": known.mean() - known["United States"].mean(), "change": (fx.loc["1989-12", MAJOR] / fx.loc[LAST, MAJOR]) ** (1 / 36) - 1}).drop("United States").sort_values("gap")
    table.index = [NAMES[c] for c in table.index]
    facts["currencies"] = table.round(4).to_dict("index") | {"correlation": r(table["gap"].corr(table["change"]), 2)}
    out["cct-currencies"] = {
        "type": "bar", "title": "Interest gap and value of nine currencies",
        "subtitle": "Percentage points and percent per year, January 1990 to December 2025",
        "x": list(table.index), "format": "percent", "cards": False,
        "series": [{"name": "Gap with US rate", "data": values(table["gap"])}, {"name": "Change in dollars", "data": values(table["change"])}],
        "note": ["The gap is the average difference between the policy rate of the currency and that of the United States. The change is the compound change per year of the value of the currency in US dollars, from the end of 1989 to the end of 2025. If exchange rates made up for the interest, the second bar would be as long as the first and point the other way."],
        "source": f"{BIS}, data to 31 December 2025",
    }

    # 3. losses
    pair = (daily["Japan"] / daily["Australia"]).dropna()
    moves = pair["1990":].pct_change().dropna()
    facts["pair"] = {}
    for a, b in (("2008-07-01", "2009-03-31"), ("2024-07-01", "2024-08-31")):
        z = pair[a:b]
        facts["pair"][a] = [z.idxmax(), r(z.max(), 1), z[z.idxmax():].idxmin(), r(z[z.idxmax():].min(), 1), r(z[z.idxmax():].min() / z.max() - 1)]
    facts["pair"] |= {"worst days": moves.nsmallest(4).round(4).to_dict(), "best days": moves.nlargest(4).round(4).to_dict(), "October 2008": r(pair[:"2008-10-31"].iloc[-1] / pair[:"2008-09-30"].iloc[-1] - 1)}
    facts["yen October 1998"] = daily["Japan"]["1998-10-06":"1998-10-08"].round(1).to_dict()
    facts["summer 2024"] = main.loc["2024-07":"2024-08", "total"].round(4).to_dict()
    weekly = pair["2006-01":"2009-12-25"].groupby(pd.PeriodIndex(pair["2006-01":"2009-12-25"].index, freq="W-FRI").astype(str).str[-10:]).last()
    out["cct-falls"] = {
        "type": "tabs", "title": "Losses of the carry trade",
        "subtitle": "Ten major currencies, January 1990 to December 2025; Australian dollar in yen, 2006 to 2009",
        "note": ["The first tab is the distance of the carry trade, interest included, from its highest month-end value before that date. The second is the exchange rate of one popular pair at the end of each week, without interest. The Australian policy rate was 5.5% to 7.25% between January 2006 and September 2008, the Japanese rate at most 0.5%.",
                 "The skewness of the monthly returns is -1.1, where a symmetric distribution has zero. A negative number means that the extreme months were mostly losses."],
        "source": f"{BIS}, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "Distance from the peak", "title": "Carry trade, distance from the previous peak", "x": list(fall.index), "format": "percent", "area": True, "series": [{"name": "Carry trade", "data": values(fall)}]},
            {"type": "line", "label": "Australian dollar in yen", "title": "Yen per Australian dollar, weekly", "x": list(weekly.index), "format": "number", "series": [{"name": "Yen per Australian dollar", "data": values(weekly, 2)}]},
        ],
    }
    facts["policy rates"] = {c: [r(policy[c]["2006-01-02":"2008-09-30"].min()), r(policy[c]["2006-01-02":"2008-09-30"].max())] for c in ("Australia", "Japan")}

    # 4. the VIX and shares
    toolkit = Toolkit(["^VIX", "^GSPC"], start_date="1989-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    prices = toolkit.get_historical_data(period="daily")["Adj Close"]
    prices.index = prices.index.astype(str)
    month = prices.ffill().groupby(prices.index.str[:7]).last()
    x = pd.DataFrame({"trade": main["total"], "VIX": month["^VIX"].diff(), "shares": month["^GSPC"].pct_change()}).dropna()
    labels = ["Largest fall", "Fall", "Little change", "Rise", "Largest rise"]
    groups = x.groupby(pd.qcut(x["VIX"], 5, labels=labels), observed=False)
    facts["VIX"] = {"mean": groups.mean().round(4).to_dict("index"), "n": groups.size().to_dict(), "from": groups["VIX"].min().round(1).to_dict(), "months": len(x),
                    "correlation with shares": {k: r(v["trade"].corr(v["shares"]), 2) for k, v in (("all", x), ("1990-2007", x[:"2007-12"]), ("2008-2025", x["2008":]))},
                    "shares in falls": {f"{a} {b}": [r((1 + x["trade"][a:b]).prod() - 1), r((1 + x["shares"][a:b]).prod() - 1)] for a, b in (("2000-09", "2002-09"), ("2007-11", "2009-02"), ("2020-02", "2020-03"), ("2022-01", "2022-09"))},
                    "other months": r(x["trade"][x["VIX"] < x["VIX"].quantile(0.8)].mean()),
                    "trade by VIX 1990-2007": x[:"2007-12"].groupby(pd.qcut(x["VIX"], 5, labels=labels), observed=False)["trade"].mean().round(4).to_dict()}
    out["cct-vix"] = {
        "type": "bar", "title": "Monthly result by change in the VIX",
        "subtitle": "Average of the carry trade and the S&P 500 per month, grouped by the change in the VIX in the same month, January 1990 to December 2025",
        "x": labels, "format": "percent", "cards": False,
        "series": [{"name": "Carry trade", "data": values(groups["trade"].mean())}, {"name": "S&P 500", "data": values(groups["shares"].mean())}],
        "note": [f"The {len(x)} months from February 1990 are split into five groups of equal size by the change in the VIX over the month. The VIX is the volatility priced into options on the S&P 500. In the last group it rose by at least {x['VIX'].quantile(0.8):.1f} points.",
                 "The change in the VIX is measured over the same month, so the chart describes when the trade loses and predicts nothing. The S&P 500 is without dividends."],
        "source": f"{BIS}; daily values of the VIX and the S&P 500 via Yahoo Finance; data to 31 December 2025",
    }

    # 5. periods and choices
    wide = trade(rates, fx, MAJOR + EMERGING, start="2000-01")
    rows = {f"{a[:4]}-{b[:4]}": main[a:b] for a, b in PERIODS}
    spans = {"Ten, 2000-2007": main["2000-01":"2007-12"], "Ten, 2008-2025": main["2008-01":], "All 24, 2000-2007": wide[:"2007-12"], "All 24, 2008-2025": wide["2008-01":]}
    for name, part in spans.items():
        facts[name] = split(part)
    facts["All 24"] = split(wide)
    facts["All 24, five"] = split(trade(rates, fx, MAJOR + EMERGING, 5, "2000-01"))
    facts["All 24 and Russia"] = split(trade(rates, fx, [*MAJOR, *EMERGING, "Russia"], start="2000-01"))
    facts["All 24 and Argentina"] = split(trade(rates, fx, [*MAJOR, *EMERGING, "Argentina"], start="2000-01"))
    facts["first rate"] = {c: str(rates[c].first_valid_index()) for c in (*EMERGING, "Argentina", "Russia")}
    for n in (1, 2, 4, 5):
        facts[f"{n} currencies"] = split(trade(rates, fx, MAJOR, n))
        facts[f"{n} currencies, after 2007"] = r(summary(trade(rates, fx, MAJOR, n)["total"]["2008":])["per year"])
    market = interbank.reindex(rates.index)[MAJOR].fillna(rates[MAJOR])
    other = trade(market, fx, MAJOR)
    facts["interbank"] = split(other) | {"1990-2007": summary(other["total"][:"2007-12"])["per year"], "2008-2025": summary(other["total"]["2008":])["per year"]}
    facts["costs"] = {"turnover per year": r(main["turnover"].mean() * 12, 2)} | {f"{c}": [summary(main["total"] - main["turnover"] * c)["per year"], summary((main["total"] - main["turnover"] * c)["2008":])["per year"]] for c in (0.0005, 0.001)}
    facts["1986-1989"] = split(trade(rates, fx, MAJOR, start="1986-05")[:"1989-12"])

    def columns(parts: dict) -> list:
        return [{"name": "Interest", "data": values([p["interest"].mean() * 12 for p in parts.values()])}, {"name": "Exchange rates", "data": values([p["spot"].mean() * 12 for p in parts.values()])}]

    out["cct-periods"] = {
        "type": "tabs", "title": "Interest and exchange rates in the carry trade",
        "subtitle": "Average contribution per year, three highest policy rates against the three lowest, in US dollars",
        "note": ["The two parts are simple averages of monthly results times twelve. They don't compound, so their sum is somewhat higher than the return per year in the text.",
                 "The wider set adds Brazil, Chile, Colombia, the Czech Republic, Hungary, Iceland, India, Israel, Mexico, the Philippines, Poland, South Africa, South Korea and Turkey, whose policy rate starts in February 2002. Argentina and Russia are left out, as foreign investors couldn't trade at the published rates for years."],
        "source": f"{BIS}, data to 31 December 2025",
        "tabs": [
            {"type": "bar", "label": "Ten major currencies", "title": "Ten major currencies", "x": list(rows), "format": "percent", "cards": False, "series": columns(rows)},
            {"type": "bar", "label": "With emerging markets", "title": "Ten major currencies against a set of 24", "x": list(spans), "format": "percent", "cards": False, "series": columns(spans)},
        ],
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, value in facts.items():
        print(key, json.dumps(value, default=str))
