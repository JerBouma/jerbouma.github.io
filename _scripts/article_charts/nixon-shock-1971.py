"""The charts of /articles/nixon-shock-1971.

Writes assets/data/article-charts/nixon-shock-1971.json and nothing else.
The World Bank, the BIS, the OECD and the Global Macro Database come through the Finance
Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nixon-shock-1971.py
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

SLUG = "nixon-shock-1971"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

RESERVES_SOURCE = "World Bank, total reserves including gold (IMF, International Financial Statistics)"
WORLD_BANK_SOURCE = "World Bank, Commodity Price Data (The Pink Sheet)"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
OECD_SOURCE = "OECD, consumer price indices"
GMD_SOURCE = "Global Macro Database"

# one euro is 1.95583 D-marks: the BIS gives the German series before 1999 in euros
DM_PER_EURO = 1.95583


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


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1950-01-01", end_date="2010-12-31")

    # 1. the reserves of the United States, Germany and Japan
    reserves = text_index(economics.get_foreign_exchange_reserves(countries=["United States", "Germany", "Japan", "China"])).astype(float)
    reserves = reserves / 1000  # billions of dollars
    early = reserves.loc["1960":"1971", ["United States", "Germany", "Japan"]]
    out["nx-reserves"] = {
        **chart("line", "Official reserves of the United States, Germany and Japan", early, {"United States": "United States", "Germany": "Germany", "Japan": "Japan"}, "billions", 3),
        "subtitle": "Total reserves including gold, end of year, 1960 to 1971, billions of US dollars",
        "note": [
            "Reserves are the gold, foreign currency, special drawing rights and the position at the IMF that a central bank or treasury holds. For Germany and Japan most of the rise is dollars, bought to keep the exchange rate at its par value.",
            "The source values gold at the London market price at the end of each year. That price was $35 until 1967 and higher from 1968, so the series understates how far the American reserves fell when gold is counted at the official price.",
        ],
        "source": RESERVES_SOURCE,
    }

    # 2. gold in the market and at the official price
    # the gold price runs to the end of 2025 for the last tab
    recent = Economics(start_date="1950-01-01", end_date="2025-12-31")
    commodities = text_index(recent.get_commodity_prices()).astype(float)
    gold = commodities["Gold"]
    official = pd.Series(35.0, index=gold.index)
    official.loc["1971-12":] = 38.0
    official.loc["1973-02":] = 42.22
    both = pd.DataFrame({"market": gold, "official": official})
    out["nx-gold"] = {
        "type": "tabs",
        "title": "Gold price in the market and at the US Treasury",
        "subtitle": "Gold, monthly average in the London market, and the official US price, US dollars per troy ounce, January 1960 to December 1975; and the market price to December 1982 and to December 2025",
        "note": [
            "The market price is the monthly average of the London afternoon fixing, which the source rounds to whole dollars. Until March 1968 eight central banks sold gold in London to keep it at $35.",
            "The official price is the one at which the United States valued its gold: $35 until the Smithsonian Agreement of December 1971, $38 after it and $42.22 from February 1973. After 15 August 1971 nobody could buy gold from the Treasury at that price.",
        ],
        "source": WORLD_BANK_SOURCE,
        "tabs": [
            tab("1960 to 1975", chart("line", "Gold price, market and official", both.loc["1960-01":"1975-12"], {"market": "Market price", "official": "Official price"}, "price", 2)),
            tab("1960 to 1982", chart("line", "Gold price in the market", both.loc["1960-01":"1982-12"], {"market": "Market price"}, "price", 2, area=True)),
            tab("1960 to 2025", chart("line", "Gold price in the market", both.loc["1960-01":"2025-12"], {"market": "Market price"}, "price", 2, area=True)),
        ],
    }

    # 3. the D-mark and the yen per dollar
    fx = text_index(economics.get_exchange_rates(countries=["Germany", "Japan", "United Kingdom", "China"], period="daily")).astype(float)
    fx["Germany"] = fx["Germany"] * DM_PER_EURO
    dollar = fx[["Germany", "Japan"]].loc["1971-01-04":"1979-12-31"].dropna(how="all")
    indexed = dollar / dollar.loc["1971-04-30"] * 100
    out["nx-dollar"] = {
        "type": "tabs",
        "title": "D-marks and yen per US dollar",
        "subtitle": "D-marks and yen per US dollar, daily, 4 January 1971 to 31 December 1979, 30 April 1971 = 100; and the two rates in their own units",
        "note": [
            "A falling line is a dollar that buys less. 30 April 1971 is the last Friday before the D-mark left its fixed range, on 5 May 1971.",
            "The source has no yen quote from 16 to 30 August 1971. The first quote after it, 339.85 yen on 31 August, is 4.9% below the last one before.",
            "The BIS gives the German series before 1999 in euros at the fixed conversion rate, which I multiplied by 1.95583 to get D-marks.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("30 April 1971 = 100", chart("line", "D-marks and yen per dollar, 30 April 1971 = 100", indexed, {"Germany": "D-mark", "Japan": "Yen"}, "number", 1)),
            tab("D-marks per dollar", chart("line", "D-marks per US dollar", dollar, {"Germany": "D-marks per dollar"}, "ratio", 4)),
            tab("Yen per dollar", chart("line", "Yen per US dollar", dollar, {"Japan": "Yen per dollar"}, "number", 2)),
        ],
    }

    # 4. the size of the daily moves
    # per currency over its own trading days, so a missing quote of one does not drop a day of another
    change = pd.DataFrame({c: np.log(fx[c].dropna()).diff().abs() for c in ("Germany", "Japan", "United Kingdom")})
    yearly_move = change.groupby(change.index.str[:4]).mean()
    counts = change.groupby(change.index.str[:4]).count()
    yearly_move = yearly_move.where(counts > 200).loc["1960":"1982"]
    out["nx-moves"] = {
        **chart("line", "Average daily move of three currencies against the dollar", yearly_move, {"Germany": "D-mark", "Japan": "Yen", "United Kingdom": "Pound"}, "percent", 6),
        "subtitle": "Average absolute change per trading day of the exchange rate against the US dollar, by year, 1960 to 1982",
        "note": [
            "For each trading day I took the change of the rate on the day before, without its sign, and averaged those per year. A value of 0.5% means the rate moved half a percent on an ordinary day, up or down.",
            "The yen series starts in December 1969. The pound's value for 1967 holds the devaluation of 18 November of that year.",
            "The D-mark moved more than 1% against the dollar on 3 of 2,807 trading days from 1960 to 1970, and on 265 of 2,448 trading days from April 1973 to 1982.",
        ],
        "source": BIS_FX_SOURCE,
    }

    # 5. consumer prices and the real exchange rate
    cpi = text_index(economics.get_consumer_price_index(countries=["United States", "Germany", "Japan"], period="monthly", oecd_source=True)).astype(float)
    inflation = cpi.pct_change(12)
    prices = (cpi / cpi.loc["1971-08"] * 100).loc["1971-08":"1979-12"]
    us_inflation = pd.DataFrame({"inflation": inflation["United States"]}).loc["1965-01":"1982-12"]
    out["nx-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the United States, Germany and Japan",
        "subtitle": "Consumer price index, monthly, August 1971 to December 1979, August 1971 = 100; and US consumer price inflation, change on the same month a year earlier, January 1965 to December 1982",
        "note": [
            "Germany is West Germany. Each index is the national consumer price index as the OECD publishes it, not adjusted for the season.",
            "The freeze of wages and prices was ordered on 15 August 1971 for 90 days.",
            "Between 13 August 1971 and 31 December 1979 the dollar lost 48.9% against the D-mark, and 36.0% once the difference between American and German consumer prices is taken out. Against the yen it lost 33.0%, and 40.5% after prices, because Japanese prices rose faster than American ones.",
        ],
        "source": OECD_SOURCE,
        "tabs": [
            tab("Price levels", chart("line", "Consumer prices, August 1971 = 100", prices, {"United States": "United States", "Germany": "Germany", "Japan": "Japan"}, "number", 1)),
            tab("US inflation", chart("line", "US consumer price inflation", us_inflation, {"inflation": "Inflation"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: the yuan from 2005
    yuan = fx["China"].dropna().loc["2005-01-03":"2008-12-31"]
    current = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=["United States", "China", "Germany", "Japan"])).astype(float)
    late = reserves.loc["2000":"2008", ["China", "Japan"]]
    out["nx-yuan"] = {
        "type": "tabs",
        "title": "China's exchange rate, reserves and current account",
        "subtitle": "Yuan per US dollar, daily, 3 January 2005 to 31 December 2008; total reserves including gold of China and Japan, end of year, 2000 to 2008, billions of US dollars; and the current account balance as a share of GDP, 2000 to 2008",
        "note": [
            "A falling line in the first tab is a yuan that buys more dollars. Until 20 July 2005 the rate was held at 8.2765 per dollar.",
            "Reserves are valued in dollars at the end of each year, so part of a change comes from the exchange rates of the other currencies in them.",
        ],
        "source": f"{BIS_FX_SOURCE}; {RESERVES_SOURCE}; {GMD_SOURCE}",
        "tabs": [
            tab("Yuan per dollar", chart("line", "Yuan per US dollar", pd.DataFrame({"yuan": yuan}), {"yuan": "Yuan per dollar"}, "ratio", 4)),
            tab("Reserves", chart("line", "Total reserves including gold", late, {"China": "China", "Japan": "Japan"}, "billions", 1)),
            tab("Current account", chart("line", "Current account balance to GDP", current.loc["2000":"2008"], {"China": "China", "United States": "United States"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    dm, yen, pound = fx["Germany"].dropna(), fx["Japan"].dropna(), fx["United Kingdom"].dropna()
    at = lambda s, d: round(float(s.loc[:d].iloc[-1]), 4)
    moves = change.copy()
    us_cpi, de_cpi, jp_cpi = cpi["United States"], cpi["Germany"], cpi["Japan"]
    facts = {
        "reserves 1960-1971": early.round(2).T.to_dict(),
        "us reserves 1971/1960": early.loc["1971", "United States"] / early.loc["1960", "United States"] - 1,
        "germany 1971/1960, 1971/1969": (early.loc["1971", "Germany"] / early.loc["1960", "Germany"], early.loc["1971", "Germany"] / early.loc["1969", "Germany"]),
        "japan 1971/1960, 1971/1970": (early.loc["1971", "Japan"] / early.loc["1960", "Japan"], early.loc["1971", "Japan"] / early.loc["1970", "Japan"]),
        "germany+japan vs us": {y: round(early.loc[y, "Germany"] + early.loc[y, "Japan"], 2) for y in ("1960", "1969", "1970", "1971")},
        "gold": {m: gold[m] for m in ("1967-12", "1968-03", "1968-05", "1969-03", "1970-01", "1971-07", "1971-08", "1971-12", "1972-06", "1973-02", "1973-06", "1974-12", "1975-12", "1979-01", "1980-01", "1982-06", "1982-12")},
        "gold first month above 35": gold.loc["1960-01":][gold.loc["1960-01":] > 35].index[0],
        "gold max to 1982": (gold.loc[:"1982-12"].idxmax(), gold.loc[:"1982-12"].max()),
        "gold aug 1971 over 35": gold["1971-08"] / 35 - 1,
        "gold jan 1980 over 35 and over 42.22": (gold["1980-01"] / 35, gold["1980-01"] / 42.22),
        "gold year averages": {y: round(gold.loc[f"{y}-01":f"{y}-12"].mean(), 1) for y in range(1967, 1981)},
        "dm": {d: at(dm, d) for d in ("1971-04-30", "1971-05-04", "1971-05-10", "1971-08-13", "1971-08-23", "1971-12-17", "1971-12-21", "1971-12-31", "1973-02-09", "1973-02-14", "1973-03-01", "1973-03-19", "1973-07-09", "1973-12-31", "1975-12-31", "1977-12-30", "1978-12-29", "1979-12-31")},
        "yen": {d: at(yen, d) for d in ("1971-04-30", "1971-08-13", "1971-08-31", "1971-12-17", "1971-12-21", "1971-12-31", "1973-02-09", "1973-02-14", "1973-03-19", "1973-12-31", "1975-12-31", "1977-12-30", "1978-10-31", "1978-12-29", "1979-12-31")},
        "dm change 30 Apr 1971 to": {d: round(at(dm, d) / at(dm, "1971-04-30") - 1, 4) for d in ("1971-08-13", "1971-12-31", "1973-03-19", "1973-07-09", "1973-12-31", "1979-12-31")},
        "yen change 30 Apr 1971 to": {d: round(at(yen, d) / at(yen, "1971-04-30") - 1, 4) for d in ("1971-08-31", "1971-12-31", "1973-03-19", "1973-12-31", "1978-10-31", "1979-12-31")},
        "dm change 13 Aug 1971 to": {d: round(at(dm, d) / at(dm, "1971-08-13") - 1, 4) for d in ("1971-12-31", "1973-03-19", "1979-12-31")},
        "yen change 13 Aug 1971 to": {d: round(at(yen, d) / at(yen, "1971-08-13") - 1, 4) for d in ("1971-08-31", "1971-12-31", "1973-03-19", "1978-10-31", "1979-12-31")},
        "dm low to 1979": (dollar["Germany"].idxmin(), dollar["Germany"].min()),
        "yen low to 1979": (dollar["Japan"].idxmin(), dollar["Japan"].min()),
        "dm range 1962-1968": (dm.loc["1962-01-01":"1968-12-31"].min(), dm.loc["1962-01-01":"1968-12-31"].max()),
        "dm 9 to 14 Feb 1973": at(dm, "1973-02-14") / at(dm, "1973-02-09") - 1,
        "dm 14 May to 9 Jul 1973": at(dm, "1973-07-09") / at(dm, "1973-03-19") - 1,
        "moves by year": (yearly_move * 100).round(3).T.to_dict(),
        "moves 1960-1970": (moves.loc["1960-01-01":"1970-12-31"].mean() * 100).round(4).to_dict(),
        "moves 1962-1968": (moves.loc["1962-01-01":"1968-12-31"].mean() * 100).round(4).to_dict(),
        "moves Apr 1973-1982": (moves.loc["1973-04-01":"1982-12-31"].mean() * 100).round(4).to_dict(),
        "moves 1974-1982": (moves.loc["1974-01-01":"1982-12-31"].mean() * 100).round(4).to_dict(),
        "days above 1%": {c: (int((moves[c].loc["1960-01-01":"1970-12-31"] > 0.01).sum()), int(moves[c].loc["1960-01-01":"1970-12-31"].count()), int((moves[c].loc["1973-04-01":"1982-12-31"] > 0.01).sum()), int(moves[c].loc["1973-04-01":"1982-12-31"].count())) for c in moves.columns},
        "largest dm days 1973-1982": (moves["Germany"].loc["1973-01-01":"1982-12-31"].nlargest(4) * 100).round(2).to_dict(),
        "prices Dec 1979 (Aug 1971 = 100)": prices.iloc[-1].round(1).to_dict(),
        "yearly rate of prices Aug 1971 to Dec 1979": {c: round((prices[c].iloc[-1] / 100) ** (12 / 100) - 1, 4) for c in prices.columns},
        "real dm per dollar change Aug 1971 to Dec 1979": (at(dm, "1979-12-31") / at(dm, "1971-08-13")) * (us_cpi["1979-12"] / us_cpi["1971-08"]) / (de_cpi["1979-12"] / de_cpi["1971-08"]) - 1,
        "real dm per dollar change Apr 1971 to Dec 1979": (at(dm, "1979-12-31") / at(dm, "1971-04-30")) * (us_cpi["1979-12"] / us_cpi["1971-04"]) / (de_cpi["1979-12"] / de_cpi["1971-04"]) - 1,
        "real yen per dollar change Aug 1971 to Dec 1979": (at(yen, "1979-12-31") / at(yen, "1971-08-13")) * (us_cpi["1979-12"] / us_cpi["1971-08"]) / (jp_cpi["1979-12"] / jp_cpi["1971-08"]) - 1,
        "us/german prices Aug 1971 to Dec 1979": (us_cpi["1979-12"] / us_cpi["1971-08"]) / (de_cpi["1979-12"] / de_cpi["1971-08"]) - 1,
        "us/german prices Apr 1971 to Dec 1979": (us_cpi["1979-12"] / us_cpi["1971-04"]) / (de_cpi["1979-12"] / de_cpi["1971-04"]) - 1,
        "us inflation": {m: round(inflation["United States"][m], 4) for m in ("1965-01", "1969-12", "1970-01", "1970-12", "1971-07", "1971-08", "1971-11", "1972-06", "1972-08", "1972-12", "1973-12", "1974-12", "1976-12", "1980-03", "1982-12")},
        "us inflation low 1971-1973": (inflation["United States"].loc["1971-08":"1973-12"].idxmin(), inflation["United States"].loc["1971-08":"1973-12"].min()),
        "us inflation max": (us_inflation["inflation"].idxmax(), us_inflation["inflation"].max()),
        "inflation three, year averages": {y: inflation.loc[f"{y}-01":f"{y}-12"].mean().round(4).to_dict() for y in ("1970", "1971", "1972", "1974", "1979")},
        "us current account": current.loc["1960":"1975", "United States"].round(4).to_dict(),
        "yuan": {d: at(yuan, d) for d in ("2005-07-20", "2005-07-21", "2005-12-30", "2006-12-29", "2007-12-31", "2008-07-16", "2008-12-31")},
        "yuan change from 20 Jul 2005": {d: round(at(yuan, d) / at(yuan, "2005-07-20") - 1, 4) for d in ("2005-07-21", "2008-07-16", "2008-12-31")},
        "yuan low": (yuan.idxmin(), yuan.min()),
        "yuan range 17 Jul to 31 Dec 2008": (yuan.loc["2008-07-17":].min(), yuan.loc["2008-07-17":].max()),
        "yuan largest day after 21 Jul 2005": (np.log(yuan).diff().abs().loc["2005-07-22":].max() * 100, np.log(yuan).diff().abs().loc["2005-07-22":].idxmax()),
        "yuan average daily move 22 Jul 2005 to 2008": np.log(yuan).diff().abs().loc["2005-07-22":].mean() * 100,
        "reserves late": late.round(1).T.to_dict(),
        "china reserves 2008/2004": late.loc["2008", "China"] / late.loc["2004", "China"],
        "current account late": current.loc["2000":"2008", ["China", "United States"]].round(4).T.to_dict(),
        "points": (len(early), len(both.loc["1960-01":"1975-12"]), len(dollar), len(yearly_move), len(prices), len(us_inflation), len(yuan)),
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
