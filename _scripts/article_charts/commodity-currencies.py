"""The charts of /articles/commodity-currencies.

Writes assets/data/article-charts/commodity-currencies.json and nothing else. Everything comes through the
Finance Toolkit:

- the World Bank's monthly commodity prices (the Pink Sheet, `Economics.get_commodity_prices`), nominal and deflated
  with the US consumer price index;
- the Bank for International Settlements' daily exchange rates per US dollar (`Economics.get_exchange_rates`);
- the real effective exchange rates of the Global Macro Database (`Economics.get_real_effective_exchange_rate`);
- daily closes of the S&P 500 (^GSPC) via Yahoo Finance (`Toolkit.get_historical_data`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/commodity-currencies.py

The commodity basket is an equal-weighted average of the monthly log changes of twelve commodities with market prices
over the whole period. The Pink Sheet gives monthly average prices, so the currencies are monthly averages of the
daily rates too; the forecast test uses month-end rates, so that the commodity month is over before the currency
month starts. Months run from January 1984 (after the Australian dollar was floated in December 1983) to December
2025.
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "commodity-currencies"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
START, END = "1984-01", "2025-12"

BROAD = ["Crude oil WTI", "Natural gas US", "Copper", "Aluminum", "Nickel", "Zinc", "Gold", "Silver",
         "Wheat US HRW", "Maize", "Soybeans", "Beef"]
AUSTRALIA_EXPORTS = ["Iron ore cfr spot", "Coal Australian", "Liquefied natural gas Japan", "Gold", "Wheat US HRW",
                     "Beef", "Aluminum"]
RICH = ["Euro Area", "Japan", "United Kingdom", "Switzerland"]
COUNTRIES = ["Australia", "Canada", "Sweden"] + RICH
NAMES = {"Australia": "Australian dollar", "Canada": "Canadian dollar", "Sweden": "Swedish krona",
         "Euro Area": "Euro", "Japan": "Japanese yen"}
CRISIS = pd.date_range("2008-07-31", "2009-06-30", freq="ME").union(pd.date_range("2020-02-29", "2020-05-31", freq="ME"))

SOURCE = ("World Bank, Commodity Price Data (The Pink Sheet); Bank for International Settlements, exchange rates; "
          "data to 31 December 2025")
SOURCE_SPX = ("World Bank, Commodity Price Data (The Pink Sheet); Bank for International Settlements, exchange rates; "
              "S&P 500 via Yahoo Finance; data to 31 December 2025")
SOURCE_REAL = ("World Bank, Commodity Price Data (The Pink Sheet), deflated with the US consumer price index; Global "
               "Macro Database, real effective exchange rates; data to 2025")


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def month_index(frame):
    frame = frame.copy()
    frame.index = frame.index.to_timestamp("M") if isinstance(frame.index, pd.PeriodIndex) else pd.to_datetime(frame.index.astype(str))
    return frame


def fetch():
    economics = Economics(start_date="1982-01-01", end_date="2025-12-31")
    prices = month_index(economics.get_commodity_prices(commodity=sorted(set(BROAD + AUSTRALIA_EXPORTS))).astype(float))
    real = month_index(economics.get_commodity_prices(commodity=BROAD, deflate_with="United States").astype(float))
    rates = economics.get_exchange_rates(countries=COUNTRIES).astype(float)
    rates.index = pd.to_datetime(rates.index.astype(str))
    rates = rates.ffill()
    reer = economics.get_real_effective_exchange_rate(countries=["Australia", "Canada"]).astype(float)
    reer.index = [int(str(i)[:4]) for i in reer.index]
    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1983-01-03", end_date="2025-12-31", benchmark_ticker=None,
                      enforce_source="YahooFinance")
    spx = toolkit.get_historical_data()["Close"]
    spx = spx.iloc[:, 0] if isinstance(spx, pd.DataFrame) else spx
    spx.index = pd.to_datetime(spx.index.astype(str))
    spx = spx[spx.index.dayofweek < 5].astype(float)
    return prices, real, rates, reer, spx


def hac(y, x):
    data = pd.concat([y, x], axis=1).dropna()
    return sm.OLS(data.iloc[:, 0], sm.add_constant(data.iloc[:, 1:])).fit(cov_type="HAC", cov_kwds={"maxlags": 3})


def main():
    prices, real, rates, reer, spx = fetch()
    changes = np.log(prices).diff()
    basket = changes[BROAD].mean(axis=1)
    average = rates.resample("ME").mean()
    month_end = rates.resample("ME").last()
    # a positive change means the currency gained against the US dollar
    currency = -np.log(average).diff()
    currency_end = -np.log(month_end).diff()
    shares = np.log(spx.resample("ME").mean()).diff()
    window = slice(START, END)
    charts = {}

    # 1. fifths of months ranked on the basket's change
    frame = pd.concat([currency[["Australia", "Canada", "Euro Area"]], basket.rename("Basket")], axis=1).loc[window].dropna()
    frame["Fifth"] = pd.qcut(frame["Basket"], 5, labels=False) + 1
    fifths = frame.groupby("Fifth").mean()
    up = {c: (frame[c][frame["Basket"] > 0] > 0).mean() for c in ["Australia", "Canada", "Euro Area"]}
    down = {c: (frame[c][frame["Basket"] < 0] > 0).mean() for c in ["Australia", "Canada", "Euro Area"]}
    labels = ["Fell most", "Second", "Middle", "Fourth", "Rose most"]
    charts["ccy-fifths"] = {
        "type": "bar",
        "title": "Average monthly change of three currencies by the move in commodity prices",
        "subtitle": "against the US dollar, months ranked into fifths on the change in a basket of twelve commodities, January 1984 to December 2025",
        "x": [f"{l} ({fifths['Basket'].iloc[i] * 100:+.1f}%)" for i, l in enumerate(labels)],
        "series": [{"name": NAMES[c], "data": [r(v) for v in fifths[c]]} for c in ["Australia", "Canada", "Euro Area"]],
        "format": "percent",
        "source": SOURCE,
        "note": [
            "The basket is the equal-weighted average of the monthly changes in the World Bank's prices of WTI crude oil, US natural gas, copper, aluminium, nickel, zinc, gold, silver, wheat, maize, soybeans and beef. Each fifth holds about 100 of the 504 months; the label gives the basket's average change in that fifth.",
            f"In the months in which the basket rose, the Australian dollar rose in {up['Australia']:.0%} and the euro in {up['Euro Area']:.0%}; in the months in which it fell, the Australian dollar rose in {down['Australia']:.0%} and the euro in {down['Euro Area']:.0%}.",
            "The Pink Sheet gives the average price of each month, so the exchange rates are monthly averages of the daily rates too. The euro before 1999 is the BIS series for the euro area.",
        ],
    }
    print("fifths", fifths.round(4).to_dict(), "up", up, "down", down)

    # 2. change for a 10% rise in the basket, against the dollar and beyond the dollar and the S&P 500
    raw, beyond, tvals = [], [], {}
    order = ["Australia", "Canada", "Sweden", "Euro Area", "Japan"]
    for country in order:
        others = [c for c in RICH if c != country]
        dollar = np.log(average[others]).diff().mean(axis=1)
        drivers = pd.concat([basket.rename("Basket"), dollar.rename("Dollar"), shares.rename("S&P 500")], axis=1).loc[window]
        first = hac(currency[country].loc[window], drivers[["Basket"]])
        full = hac(currency[country].loc[window], drivers)
        raw.append(first.params["Basket"] * 0.1)
        beyond.append(full.params["Basket"] * 0.1)
        tvals[country] = (round(first.tvalues["Basket"], 1), round(full.tvalues["Basket"], 1), round(full.rsquared, 2))
    charts["ccy-beyond"] = {
        "type": "bar",
        "title": "Change in each currency for a 10% rise in commodity prices",
        "subtitle": "against the US dollar, from monthly changes, and beyond the dollar's move against the other major currencies and the S&P 500's move, January 1984 to December 2025",
        "x": [NAMES[c] for c in order],
        "series": [{"name": "Against the dollar", "data": [r(v) for v in raw]},
                   {"name": "Beyond dollar and shares", "data": [r(v) for v in beyond]}],
        "format": "percent",
        "source": SOURCE_SPX,
        "note": [
            "Each bar is the slope of a regression of the currency's monthly change on the basket's monthly change, multiplied by ten. The second bar adds two more drivers of the same month: the average change of the US dollar against the euro, the yen, the pound and the Swiss franc (leaving out the currency itself), and the change in the S&P 500.",
            f"With both added, the slope is {beyond[0] * 10:.2f} for the Australian dollar (t-value {tvals['Australia'][1]}, Newey-West) and {beyond[1] * 10:.2f} for the Canadian dollar (t-value {tvals['Canada'][1]}); for the euro it is {beyond[3] * 10:.2f} (t-value {tvals['Euro Area'][1]}).",
            "Monthly averages of the daily exchange rates and of the S&P 500's closes, to match the World Bank's monthly average prices.",
        ],
    }
    print("beyond", dict(zip(order, [round(v, 4) for v in raw])), dict(zip(order, [round(v, 4) for v in beyond])), tvals)

    # 3. long swings: real effective exchange rate and the real basket, yearly, 2000 = 100
    real_basket = np.exp(np.log(real[BROAD]).loc[window].diff().mean(axis=1).fillna(0).cumsum())
    real_year = real_basket.groupby(real_basket.index.year).mean()
    real_year = real_year / real_year.loc[2000] * 100
    years = list(range(1984, 2026))
    tabs = []
    swing = {}
    for country in ["Australia", "Canada"]:
        level = reer[country].loc[1984:2025]
        level = level / level.loc[2000] * 100
        both = np.log(pd.concat([level, real_year], axis=1)).diff().dropna()
        swing[country] = round(both.corr().iloc[0, 1], 2)
        tabs.append({
            "label": NAMES[country],
            "type": "line",
            "title": f"Real exchange rate of the {NAMES[country].lower()} and real commodity prices",
            "subtitle": "yearly averages, 2000 = 100, 1984 to 2025",
            "x": [str(y) for y in years],
            "series": [{"name": "Real exchange rate", "data": [r(level.get(y), 1) for y in years]},
                       {"name": "Commodity basket, real", "data": [r(real_year.get(y), 1) for y in years]}],
            "format": "number",
            "markers": [{"x": "2003", "label": "Boom begins"}, {"x": "2011", "label": "Boom peaks"}, {"x": "2015", "label": "Prices fall"}],
        })
        print(country, "real", level.loc[[2001, 2003, 2008, 2011, 2015, 2020, 2022, 2025]].round(0).to_dict())
    print("real basket", real_year.loc[[2001, 2003, 2008, 2011, 2015, 2020, 2022, 2025]].round(0).to_dict(), "swing corr", swing)
    charts["ccy-swings"] = {
        "type": "tabs",
        "title": "Real exchange rates and real commodity prices",
        "source": SOURCE_REAL,
        "note": [
            "The real exchange rate is the Global Macro Database's real effective exchange rate: the currency against those of the country's trading partners, weighted by trade and adjusted for inflation. A rise means the currency gained.",
            "The basket is the same twelve commodities, each deflated with the US consumer price index, averaged over each year and set to 100 in 2000.",
            f"The correlation of the yearly changes is {swing['Australia']} for Australia and {swing['Canada']} for Canada.",
        ],
        "tabs": tabs,
    }

    # 4. rolling five-year correlation
    corr = pd.DataFrame({NAMES[c]: currency[c].loc[window].rolling(60).corr(basket.loc[window]) for c in ["Australia", "Canada"]}).dropna()
    periods = {}
    for country in ["Australia", "Canada", "Euro Area"]:
        both = pd.concat([currency[country], basket], axis=1).loc[window].dropna()
        calm = both.drop(CRISIS, errors="ignore")
        periods[country] = (round(both.loc[:"2002"].corr().iloc[0, 1], 2), round(both.loc["2003":].corr().iloc[0, 1], 2),
                            round(calm.loc["2003":].corr().iloc[0, 1], 2), round(both.corr().iloc[0, 1], 2))
    charts["ccy-corr"] = {
        "type": "line",
        "title": "Correlation of the Australian and Canadian dollars with commodity prices",
        "subtitle": "monthly changes against the US dollar and of the basket of twelve commodities, over the five years to each month, December 1988 to December 2025",
        "x": [d.strftime("%Y-%m") for d in corr.index],
        "series": [{"name": c, "data": [r(v, 3) for v in corr[c]]} for c in corr.columns],
        "format": "ratio",
        "source": SOURCE,
        "markers": [{"x": "2003-05", "label": "Chen and Rogoff"}, {"x": "2008-09", "label": "Lehman"}],
        "note": [
            f"Over every month from January 1984 the correlation is {periods['Australia'][3]} for the Australian dollar and {periods['Canada'][3]} for the Canadian dollar. Before 2003 it is {periods['Australia'][0]} and {periods['Canada'][0]}, from 2003 {periods['Australia'][1]} and {periods['Canada'][1]}, and from 2003 without the months from July 2008 to June 2009 and from February to May 2020 {periods['Australia'][2]} and {periods['Canada'][2]}.",
            "Chen and Rogoff's paper appeared in the Journal of International Economics in May 2003.",
        ],
    }
    print("periods", periods)

    # 5. direction right: last month's basket change against the same month's, out of sample from 2000
    def out_of_sample(y, x):
        data = pd.concat([y, x], axis=1, keys=["y", "x"]).dropna().loc[window]
        forecasts = []
        for day in data.loc["2000-01":].index:
            train = data.loc[:day].iloc[:-1]
            fit = sm.OLS(train["y"], sm.add_constant(train["x"])).fit()
            forecasts.append(fit.params["const"] + fit.params["x"] * data.loc[day, "x"])
        test = data.loc["2000-01":]
        forecasts = np.array(forecasts)
        error = np.sqrt(((test["y"] - forecasts) ** 2).mean()) / np.sqrt((test["y"] ** 2).mean())
        return (np.sign(forecasts) == np.sign(test["y"])).mean(), error, len(test)

    before, same, errors = [], [], {}
    for country in ["Australia", "Canada"]:
        hit_before, err_before, n = out_of_sample(currency_end[country], basket.shift(1))
        hit_same, err_same, _ = out_of_sample(currency[country], basket)
        before.append(hit_before)
        same.append(hit_same)
        lagged = hac(currency_end[country].loc[window], basket.shift(1).loc[window].rename("x"))
        errors[country] = (round(err_before, 3), round(err_same, 3), n, round(lagged.params["x"], 3), round(lagged.tvalues["x"], 2))
    charts["ccy-forecast"] = {
        "type": "bar",
        "title": "Share of months in which the currency's direction was called right",
        "subtitle": "against the US dollar, from a regression on commodity prices fitted only on the months before, January 2000 to December 2025",
        "x": [NAMES[c] for c in ["Australia", "Canada"]],
        "series": [{"name": "With the month before", "data": [r(v, 3) for v in before]},
                   {"name": "With the same month", "data": [r(v, 3) for v in same]}],
        "format": "percent",
        "source": SOURCE,
        "note": [
            "For each month from January 2000 a regression of the currency's monthly change on the basket's change is fitted on all months from January 1984 up to the month before, and its forecast is compared with what happened. With the month before, the basket's change of the previous month forecasts the currency's change from the end of that month to the end of the next. With the same month, the basket's change of the month itself is used, which no one knows in advance.",
            f"Against a forecast of no change, the forecast error (root mean squared) is {errors['Australia'][0]:.2f} times as large with the month before for the Australian dollar and {errors['Canada'][0]:.2f} for the Canadian dollar, and {errors['Australia'][1]:.2f} and {errors['Canada'][1]:.2f} with the same month. Over all months from 1984, last month's basket change has a slope of {errors['Australia'][3]} (t-value {errors['Australia'][4]}) on the Australian dollar's next month and {errors['Canada'][3]} (t-value {errors['Canada'][4]}) on the Canadian dollar's.",
        ],
    }
    print("forecast", before, same, errors)

    # 6. sensitivity: which basket, before and after 2003
    oil = changes["Crude oil WTI"]
    exports = changes[AUSTRALIA_EXPORTS].mean(axis=1)
    rows = [("Australia, broad", currency["Australia"], basket),
            ("Australia, exports", currency["Australia"], exports),
            ("Canada, broad", currency["Canada"], basket),
            ("Canada, oil", currency["Canada"], oil)]
    early, late = [], []
    for _, y, x in rows:
        both = pd.concat([y, x], axis=1).loc[window].dropna()
        early.append(both.loc[:"2002"].corr().iloc[0, 1])
        late.append(both.loc["2003":].corr().iloc[0, 1])
    stale = {c: round((changes[c].loc["1984":"2002"].abs() < 0.001).mean(), 2) for c in AUSTRALIA_EXPORTS}
    charts["ccy-baskets"] = {
        "type": "bar",
        "title": "Correlation with commodity prices by basket",
        "subtitle": "monthly changes of the Australian and Canadian dollars against the US dollar and of each basket, January 1984 to December 2002 and January 2003 to December 2025",
        "x": [row[0] for row in rows],
        "series": [{"name": "1984 to 2002", "data": [r(v, 3) for v in early]},
                   {"name": "2003 to 2025", "data": [r(v, 3) for v in late]}],
        "format": "ratio",
        "source": SOURCE,
        "note": [
            "Broad is the basket of twelve commodities. Australia's own exports are iron ore, Australian coal, liquefied natural gas for Japan, gold, wheat, beef and aluminium, with equal weights. Oil is the World Bank's WTI price.",
            f"Before 2003 the World Bank's iron ore price did not change in {stale['Iron ore cfr spot']:.0%} of months, the Australian coal price in {stale['Coal Australian']:.0%} and the Japanese gas price in {stale['Liquefied natural gas Japan']:.0%}, because they were set in yearly contracts or followed oil with a lag.",
        ],
    }
    print("baskets", [round(v, 2) for v in early], [round(v, 2) for v in late], stale)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
