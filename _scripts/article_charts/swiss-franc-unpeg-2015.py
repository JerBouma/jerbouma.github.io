"""The charts of /articles/swiss-franc-unpeg-2015.

Writes assets/data/article-charts/swiss-franc-unpeg-2015.json and nothing else.
Every series (BIS, World Bank, OECD, Global Macro Database) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/swiss-franc-unpeg-2015.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "swiss-franc-unpeg-2015"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
WB_RESERVES_SOURCE = "World Bank, total reserves including gold and total reserves in months of imports"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_RATE_SOURCE = "OECD, long-term interest rates"
OECD_GDP_SOURCE = "OECD, quarterly national accounts"
OECD_SHARES_SOURCE = "OECD, Main Economic Indicators, share prices"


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


def text_index(frame, country="Switzerland"):
    series = frame[country].dropna()
    series.index = series.index.astype(str)
    return series


def move_significance(series, name):
    """The Finance Toolkit's move significance of one daily series, with dates as text."""
    data = series.to_frame(name)
    data.index = pd.to_datetime(data.index)
    result = Econometrics(data=data, rounding=6).get_move_significance()
    result.columns = result.columns.get_level_values(0)
    result.index = result.index.astype(str)
    return result


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1999-01-01", end_date="2022-12-31")

    # 1. francs per euro, the cross rate of two dollar rates
    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    francs_per_dollar = rates["Switzerland"].dropna()
    euros_per_dollar = rates["Euro Area"].dropna()
    francs_per_euro = (francs_per_dollar / euros_per_dollar).dropna()

    # the same rate up to the end of 2025, for where it stands
    recent = Economics(start_date="2011-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    recent.index = recent.index.astype(str)
    francs_per_euro_2025 = (recent["Switzerland"] / recent["Euro Area"]).dropna().loc["2011-01-03":"2025-12-31"]
    out["chf-floor"] = {
        "type": "tabs",
        "title": "Swiss francs per euro",
        "subtitle": "Daily, 3 January 2011 to 30 December 2016; 2 to 30 January 2015; and 3 January 2011 to 31 December 2025",
        "note": [
            "The rate is the number of francs one euro buys, so a lower line is a stronger franc. It is the BIS rate of francs per US dollar divided by its rate of euros per US dollar.",
            "There is one figure per day, so moves within a day are not in it. The Swiss National Bank's minimum rate of 1.20 francs per euro applied from 6 September 2011 to 15 January 2015.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("2011 to 2016", chart("line", "Swiss francs per euro", francs_per_euro.loc["2011-01-03":"2016-12-30"].to_frame("rate"), {"rate": "Francs per euro"}, "ratio", 4)),
            tab("January 2015", chart("line", "Swiss francs per euro", francs_per_euro.loc["2015-01-02":"2015-01-30"].to_frame("rate"), {"rate": "Francs per euro"}, "ratio", 4)),
            tab("2011 to 2025", chart("line", "Swiss francs per euro", francs_per_euro_2025.to_frame("rate"), {"rate": "Francs per euro"}, "ratio", 4)),
        ],
    }

    # 2. the move in units of volatility
    euros_per_franc = 1 / francs_per_euro
    significance = move_significance(euros_per_franc, "Euros per franc")
    change = significance["Return"]
    volatility = euros_per_franc.pct_change().rolling(252).std().shift(1)
    moves = pd.DataFrame({"change": change, "volatility": volatility, "multiple": significance["Volatility Multiple"]})
    out["chf-move"] = {
        "type": "tabs",
        "title": "Daily change of the Swiss franc against the euro and its volatility",
        "subtitle": "Change of the value of a franc in euros on the previous day, 4 January 2010 to 30 December 2016; and the standard deviation of the 252 daily changes before each day",
        "note": [
            "A positive change is a franc that buys more euros than the day before. The volatility of a day is the standard deviation of the 252 daily changes before it, so the day itself is not in it.",
            "On 15 January 2015 the franc rose 16.8% against the euro with a volatility of 0.106% a day, which makes the move 158 times the volatility. With the volatility of 5 September 2011, the last day before the minimum rate, the same move is 20 times the volatility. Against the US dollar the franc rose 16.2% that day, 39 times the volatility of its dollar rate.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Daily change", chart("bar", "Daily change of the franc against the euro", moves.loc["2010-01-04":"2016-12-30"], {"change": "Daily change"}, "percent", 5)),
            tab("Volatility", chart("line", "Volatility of the daily changes over the 252 days before", moves.loc["2010-01-04":"2016-12-30"], {"volatility": "Daily volatility"}, "percent", 6)),
        ],
    }

    # 3. what the floor cost: reserves, and the euro's fall against the dollar
    reserves = text_index(economics.get_foreign_exchange_reserves(countries="Switzerland")) * 1_000_000
    cover = text_index(economics.get_reserves_import_cover(countries="Switzerland"))
    dollar_pair = pd.DataFrame({"euro": 1 / euros_per_dollar, "franc": 1 / francs_per_dollar}).dropna().loc["2014-01-02":"2015-01-30"]
    dollar_index = dollar_pair / dollar_pair.loc["2014-05-08"] * 100
    out["chf-reserves"] = {
        "type": "tabs",
        "title": "Foreign exchange reserves of Switzerland, and the euro and the franc against the US dollar",
        "subtitle": "Total reserves including gold, US dollars, end of year, 2008 to 2018; the same reserves in months of imports; and the dollar value of a euro and of a franc, daily, 2 January 2014 to 30 January 2015, 8 May 2014 = 100",
        "note": [
            "Reserves are the foreign assets the central bank can use at once: foreign currency, gold, special drawing rights and the reserve position at the IMF. Their dollar value also moves with the exchange rates and the gold price, so a change is not the same as the amount bought.",
            "Reserves in months of imports are the reserves at the end of the year divided by one month of that year's imports of goods and services.",
            "On 8 May 2014 a euro cost 1.3953 dollars, its highest of 2014. With the minimum rate in place the franc followed the euro down against the dollar.",
        ],
        "source": f"{WB_RESERVES_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("US dollars", chart("bar", "Foreign exchange reserves of Switzerland", reserves.loc["2008":"2018"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
            tab("Months of imports", chart("bar", "Reserves of Switzerland in months of imports", cover.loc["2008":"2018"].to_frame("cover"), {"cover": "Months of imports"}, "number", 1)),
            tab("Against the dollar", chart("line", "Dollar value of a euro and of a franc", dollar_index, {"euro": "Euro", "franc": "Swiss franc"}, "number", 1)),
        ],
    }

    # 4. the policy rate and the 10-year yield below zero
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))
    long_rate = text_index(economics.get_long_term_interest_rate(countries="Switzerland"))
    out["chf-rate"] = {
        "type": "tabs",
        "title": "Policy rate of the Swiss National Bank and the 10-year government bond yield",
        "subtitle": "Policy rate, daily, 2 January 2008 to 30 December 2022; and the yield on 10-year government bonds, monthly average, January 2008 to December 2022",
        "note": [
            "Until June 2019 the Swiss National Bank set a target range for the three-month Libor in francs, and the series is the middle of that range. The middle was -0.25% from 18 December 2014 and -0.75% from 15 January 2015. The rate of -0.75% on banks' sight deposits above an exemption threshold applied from 22 January 2015.",
            "The 10-year yield is the monthly average of the yield on Swiss Confederation bonds.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_RATE_SOURCE}",
        "tabs": [
            tab("Policy rate", chart("line", "Policy rate of the Swiss National Bank", policy.loc["2008-01-02":"2022-12-30"].to_frame("rate"), {"rate": "Policy rate"}, "percent", 4)),
            tab("10-year yield", chart("line", "Yield on 10-year Swiss government bonds", long_rate.loc["2008-01":"2022-12"].to_frame("rate"), {"rate": "10-year yield"}, "percent", 4)),
        ],
    }

    # 5. what it cost: prices, output and share prices
    cpi = text_index(economics.get_consumer_price_index(countries="Switzerland"))
    inflation = cpi.pct_change(12)
    growth = text_index(economics.get_gross_domestic_product_growth(countries="Switzerland"))
    shares = text_index(economics.get_share_prices(countries="Switzerland"))
    shares_index = shares.loc["2014-01":"2016-12"] / shares.loc["2014-12"] * 100
    out["chf-after"] = {
        "type": "tabs",
        "title": "Consumer prices, output and share prices of Switzerland",
        "subtitle": "Change in consumer prices on the same month a year before, January 2013 to December 2017; change in real GDP on the quarter before, first quarter of 2013 to fourth quarter of 2016; and share prices, monthly average, January 2014 to December 2016, December 2014 = 100",
        "note": [
            "Inflation is the change in the consumer price index on the same month a year before. It was lowest in January 2016, at -1.5%.",
            "Output is GDP at constant prices, seasonally adjusted, against the quarter before. The share price index is a monthly average in francs and has no dividends in it, so the fall on 15 January 2015 itself is averaged with the rest of the month.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {OECD_GDP_SOURCE}; {OECD_SHARES_SOURCE}",
        "tabs": [
            tab("Consumer prices", chart("line", "Change in consumer prices on a year before", inflation.loc["2013-01":"2017-12"].to_frame("inflation"), {"inflation": "Inflation"}, "percent", 4)),
            tab("Output", chart("bar", "Change in real GDP on the quarter before", growth.loc["2013Q1":"2016Q4"].to_frame("growth"), {"growth": "Real GDP"}, "percent", 4)),
            tab("Share prices", chart("line", "Swiss share prices", shares_index.to_frame("shares"), {"shares": "Share prices"}, "number", 1)),
        ],
    }

    # 6. then and now: the Czech koruna's floor of 27 per euro
    koruna_per_euro = (rates["Czech Republic"].dropna() / euros_per_dollar).dropna()
    czech_reserves = text_index(economics.get_foreign_exchange_reserves(countries="Czech Republic"), "Czech Republic") * 1_000_000
    out["chf-then-now"] = {
        "type": "tabs",
        "title": "Czech koruna per euro and the foreign exchange reserves of the Czech Republic",
        "subtitle": "Koruna per euro, daily, 2 January 2013 to 29 December 2017; and total reserves including gold, US dollars, end of year, 2012 to 2018",
        "note": [
            "The rate is the number of koruna one euro buys, so a lower line is a stronger koruna. It is the BIS rate of koruna per US dollar divided by its rate of euros per US dollar.",
            "The Czech National Bank kept the koruna weaker than about 27 per euro from 7 November 2013 to 6 April 2017.",
        ],
        "source": f"{BIS_FX_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Koruna per euro", chart("line", "Czech koruna per euro", koruna_per_euro.loc["2013-01-02":"2017-12-29"].to_frame("rate"), {"rate": "Koruna per euro"}, "ratio", 4)),
            tab("Reserves", chart("bar", "Foreign exchange reserves of the Czech Republic", czech_reserves.loc["2012":"2018"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
        ],
    }

    # the numbers the text uses
    floor = francs_per_euro.loc["2011-09-06":"2015-01-14"]
    after = francs_per_euro.loc["2015-01-15":"2022-12-30"]
    steps = policy[policy.diff() != 0]
    koruna_value = 1 / koruna_per_euro
    koruna_moves = move_significance(koruna_value, "Euros per koruna")
    koruna_floor = koruna_per_euro.loc["2013-11-07":"2017-04-05"]
    dollar_change = (1 / francs_per_dollar).pct_change()
    negative_yield = long_rate.loc["2008-01":"2022-12"]
    facts = {
        "francs per euro days": {d: round(francs_per_euro[d], 4) for d in ("2007-10-10", "2010-01-04", "2011-01-03", "2011-08-10", "2011-09-05", "2011-09-06", "2014-12-17", "2014-12-18", "2015-01-14", "2015-01-15", "2015-01-16", "2015-01-23", "2015-01-30", "2015-06-30", "2015-12-31", "2016-12-30", "2022-12-30")},
        "francs per euro max 2007-2008": (francs_per_euro.loc["2007":"2008"].idxmax(), francs_per_euro.loc["2007":"2008"].max()),
        "min before floor": (francs_per_euro.loc[:"2011-09-05"].idxmin(), francs_per_euro.loc[:"2011-09-05"].min()),
        "floor min, max, days, mean": (floor.idxmin(), floor.min(), floor.idxmax(), floor.max(), len(floor), floor.mean()),
        "floor last 60 days min/max": (floor.tail(60).min(), floor.tail(60).max()),
        "floor days below 1.21": (int((floor < 1.21).sum()), int((floor.loc["2014-11-01":] < 1.205).sum()), len(floor.loc["2014-11-01":])),
        "floor calendar length": pd.Timestamp("2015-01-15") - pd.Timestamp("2011-09-06"),
        "after min, max to 2022": (after.idxmin(), after.min(), after.idxmax(), after.max()),
        "after 2015 min/max": (after.loc[:"2015-12-31"].idxmin(), after.loc[:"2015-12-31"].min(), after.loc["2015-02-01":"2015-12-31"].idxmax(), after.loc["2015-02-01":"2015-12-31"].max()),
        "2016 min/max": (after.loc["2016-01-01":"2016-12-30"].min(), after.loc["2016-01-01":"2016-12-30"].max()),
        "euro in francs change 15 Jan": francs_per_euro["2015-01-15"] / francs_per_euro["2015-01-14"] - 1,
        "franc in euros change 15 Jan": change["2015-01-15"],
        "franc in euros 14 Jan to 23 Jan, to 31 Dec 2015, to 30 Dec 2016": tuple(euros_per_franc[d] / euros_per_franc["2015-01-14"] - 1 for d in ("2015-01-23", "2015-12-31", "2016-12-30")),
        "cents of euro per franc": (100 * euros_per_franc["2015-01-14"], 100 * euros_per_franc["2015-01-15"]),
        "significance 15 Jan": significance.loc["2015-01-15"].to_dict(),
        "significance 6 Sep 2011": significance.loc["2011-09-06"].to_dict(),
        "volatility on days": {d: volatility[d] for d in ("2011-09-05", "2011-09-06", "2012-09-06", "2014-01-15", "2015-01-14", "2015-01-15", "2015-01-16", "2016-01-15", "2016-12-30")},
        "volatility min": (volatility.loc["2010":"2016"].idxmin(), volatility.loc["2010":"2016"].min()),
        "volatility max before floor": (volatility.loc["2000":"2011-09-06"].idxmax(), volatility.loc["2000":"2011-09-06"].max()),
        "move with volatility of 5 Sep 2011": change["2015-01-15"] / volatility["2011-09-05"],
        "largest rises 1999-2014": change.loc[:"2015-01-14"].nlargest(4).to_dict(),
        "largest abs moves 1999-2022 excl": change.abs().nlargest(5).to_dict(),
        "largest abs move in floor": (change.loc["2011-09-07":"2015-01-14"].abs().idxmax(), change.loc["2011-09-07":"2015-01-14"].abs().max()),
        "largest abs move in last 252 days of floor": (change.loc[:"2015-01-14"].tail(252).abs().idxmax(), change.loc[:"2015-01-14"].tail(252).abs().max()),
        "sum of abs moves in last 252 days of floor": change.loc[:"2015-01-14"].tail(252).abs().sum(),
        "number of daily changes before 15 Jan": int(change.loc[:"2015-01-14"].notna().sum()),
        "second largest multiples": significance["Volatility Multiple"].abs().nlargest(5).to_dict(),
        "franc against dollar 15 Jan": (francs_per_dollar["2015-01-14"], francs_per_dollar["2015-01-15"], dollar_change["2015-01-15"]),
        "euro in dollars": {d: round(1 / euros_per_dollar[d], 4) for d in ("2014-05-08", "2014-06-30", "2014-12-31", "2015-01-14", "2015-01-22", "2015-01-23", "2015-01-30")},
        "euro in dollars max 2014": ((1 / euros_per_dollar).loc["2014-01-01":"2014-12-31"].idxmax(), (1 / euros_per_dollar).loc["2014-01-01":"2014-12-31"].max()),
        "francs per dollar": {d: round(francs_per_dollar[d], 4) for d in ("2014-05-08", "2014-12-31", "2015-01-14", "2015-01-15", "2015-01-30")},
        "dollar index on 14 Jan 2015": dollar_index.loc["2015-01-14"].round(1).to_dict(),
        "dollar index on 30 Jan 2015": dollar_index.loc["2015-01-30"].round(1).to_dict(),
        "reserves bn": (reserves.loc["2008":"2018"] / 1e9).round(1).to_dict(),
        "reserves 2014 against 2010, 2011": (reserves["2014"] / reserves["2010"], reserves["2014"] / reserves["2011"], reserves["2012"] - reserves["2011"], reserves["2014"] - reserves["2011"]),
        "cover": cover.loc["2008":"2018"].round(1).to_dict(),
        "rate steps": steps.loc["2008-01-01":"2022-12-30"].to_dict(),
        "days at -0.75": (pd.Timestamp("2022-06-17") - pd.Timestamp("2015-01-15"), policy.loc["2022-06-16"], policy.loc["2022-06-17"]),
        "days below zero": (pd.Timestamp("2022-09-23") - pd.Timestamp("2014-12-18"), policy.loc["2022-09-22"], policy.loc["2022-09-23"]),
        "10-year yield": long_rate.loc[["2011-09", "2014-01", "2014-12", "2015-01", "2015-12", "2016-07", "2019-08", "2021-12", "2022-01", "2022-06", "2022-12"]].to_dict(),
        "10-year yield min": (negative_yield.idxmin(), negative_yield.min()),
        "10-year yield months below zero 2015-2021": (int((long_rate.loc["2015-01":"2021-12"] < 0).sum()), len(long_rate.loc["2015-01":"2021-12"])),
        "10-year yield first and last month below zero": (negative_yield[negative_yield < 0].index[0], negative_yield[negative_yield < 0].index[-1]),
        "inflation monthly": inflation.loc["2014-06":"2017-12"].round(4).to_dict(),
        "inflation min": (inflation.loc["2013":"2017-12"].idxmin(), inflation.loc["2013":"2017-12"].min()),
        "inflation months below zero from 2014-09": (inflation.loc["2014-09":"2017-12"][inflation.loc["2014-09":"2017-12"] < 0].index[0], inflation.loc["2014-09":"2017-12"][inflation.loc["2014-09":"2017-12"] < 0].index[-1], int((inflation.loc["2014-09":"2017-12"] < 0).sum())),
        "cpi dec 2014, dec 2015, dec 2016": (cpi["2014-12"], cpi["2015-12"], cpi["2016-12"], cpi["2015-12"] / cpi["2014-12"] - 1),
        "growth": growth.loc["2013Q1":"2016Q4"].to_dict(),
        "shares index": shares_index.loc[["2014-12", "2015-01", "2015-02", "2015-03", "2015-07", "2015-12", "2016-02", "2016-06", "2016-12"]].round(1).to_dict(),
        "shares min/max": (shares_index.idxmin(), shares_index.min(), shares_index.idxmax(), shares_index.max()),
        "koruna days": {d: round(koruna_per_euro[d], 4) for d in ("2013-11-06", "2013-11-07", "2013-11-08", "2017-04-05", "2017-04-06", "2017-04-07", "2017-06-30", "2017-12-29")},
        "koruna floor min, max, days": (koruna_floor.idxmin(), koruna_floor.min(), koruna_floor.idxmax(), koruna_floor.max(), len(koruna_floor), pd.Timestamp("2017-04-06") - pd.Timestamp("2013-11-07")),
        "koruna significance 6, 7 Apr 2017": (koruna_moves.loc["2017-04-06"].to_dict(), koruna_moves.loc["2017-04-07"].to_dict()),
        "koruna significance 7 Nov 2013": koruna_moves.loc["2013-11-07"].to_dict(),
        "koruna largest rise Apr-Dec 2017": (koruna_moves["Return"].loc["2017-04-06":"2017-12-29"].idxmax(), koruna_moves["Return"].loc["2017-04-06":"2017-12-29"].max()),
        "koruna gain 5 Apr to 29 Dec 2017": koruna_value["2017-12-29"] / koruna_value["2017-04-05"] - 1,
        "koruna gain 5 Apr to 30 Jun 2017": koruna_value["2017-06-30"] / koruna_value["2017-04-05"] - 1,
        "czech reserves bn": (czech_reserves.loc["2012":"2018"] / 1e9).round(1).to_dict(),
        "czech reserves 2016 against 2013, 2017 against 2013": (czech_reserves["2016"] / czech_reserves["2013"], czech_reserves["2017"] / czech_reserves["2013"]),
        "czech cover": text_index(economics.get_reserves_import_cover(countries="Czech Republic"), "Czech Republic").loc["2012":"2018"].round(1).to_dict(),
        "euro fall in dollars 8 May 2014 to 14 Jan 2015, franc": ((1 / euros_per_dollar)["2015-01-14"] / (1 / euros_per_dollar)["2014-05-08"] - 1, (1 / francs_per_dollar)["2015-01-14"] / (1 / francs_per_dollar)["2014-05-08"] - 1),
        "inflation negative run": [m for m in inflation.loc["2014-09":"2017-03"].index if inflation[m] < 0],
        "koruna value 6 Nov to 7 Nov 2013": koruna_value["2013-11-07"] / koruna_value["2013-11-06"] - 1,
        "koruna volatility 6 Apr 2017": koruna_moves["Return"]["2017-04-06"] / koruna_moves["Volatility Multiple"]["2017-04-06"],
        "koruna max abs move floor": koruna_moves["Return"].loc["2013-11-08":"2017-04-05"].abs().max(),
        "franc in dollars significance 15 Jan": move_significance(1 / francs_per_dollar, "Dollars per franc").loc["2015-01-15"].to_dict(),
        "czech policy steps": text_index(economics.get_central_bank_policy_rate(period="daily"), "Czech Republic").pipe(lambda s: s[s.diff() != 0]).loc["2012":"2018"].to_dict(),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
