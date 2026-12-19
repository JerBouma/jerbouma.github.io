"""The charts of /articles/nordic-banking-crisis-1990s.

Writes assets/data/article-charts/nordic-banking-crisis-1990s.json and nothing else.
Every series (BIS, OECD, Global Macro Database) comes through the Finance Toolkit
without an API key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nordic-banking-crisis-1990s.py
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

SLUG = "nordic-banking-crisis-1990s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_CREDIT_SOURCE = "Bank for International Settlements, total credit to the non-financial sector"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
BIS_FX_SOURCE = "Bank for International Settlements, bilateral exchange rates"
OECD_HOUSE_SOURCE = "OECD, analytical house price indicators"
OECD_SHORT_SOURCE = "OECD, short-term interest rates"
OECD_UNEMPLOYMENT_SOURCE = "OECD, infra-annual labour statistics"
GMDB_SOURCE = "Global Macro Database"

NORDICS = ["Sweden", "Finland", "Norway"]

# the fixed rates at which the D-mark and the markka went into the euro
DMARK_PER_EURO = 1.95583
MARKKA_PER_EURO = 5.94573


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
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def changes(series) -> dict:
    """The days on which a rate changed."""
    series = series.dropna()
    return series[series.diff() != 0].to_dict()


def same(names) -> dict:
    return {name: name for name in names}


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1975-01-01", end_date="2016-12-31")

    # 1. credit to households and companies as a share of GDP
    credit_all = text_index(economics.get_credit_to_gdp_ratio())
    credit = credit_all[NORDICS].loc["1980Q1":"1999Q4"]
    crisis = text_index(economics.get_banking_crisis())[NORDICS + ["Denmark"]].loc["1980":"2000"]
    out["nbc-credit"] = {
        "type": "line",
        "title": "Credit to households and companies in Sweden, Finland and Norway",
        "subtitle": "Total credit to the private non-financial sector as a share of GDP, quarterly, first quarter of 1980 to fourth quarter of 1999",
        "note": [
            "Total credit is every loan and debt security owed by households and non-financial companies, whoever the lender is: banks at home, finance companies, foreign banks or bond holders. It is set against the GDP of the last four quarters.",
            "The ratio keeps rising for a while after lending stops, because GDP falls and a devaluation raises the value of loans in foreign currency. Finland's highest ratio is in the fourth quarter of 1992, more than three years after its house prices turned.",
        ],
        "source": BIS_CREDIT_SOURCE,
        "x": list(credit.index),
        "series": [{"name": name, "data": values(credit[name], 4)} for name in NORDICS],
        "format": "percent",
    }

    # 2. house prices after inflation
    real_all = text_index(economics.get_house_prices(inflation_adjusted=True))
    nominal_all = text_index(economics.get_house_prices())
    real = real_all[NORDICS].loc["1980Q1":"1999Q4"]
    nominal = nominal_all[NORDICS].loc["1980Q1":"1999Q4"]
    real_index = real / real.loc["1985Q1":"1985Q4"].mean() * 100
    nominal_index = nominal / nominal.loc["1985Q1":"1985Q4"].mean() * 100
    out["nbc-houses"] = {
        "type": "tabs",
        "title": "House prices in Sweden, Finland and Norway",
        "subtitle": "House price index after inflation and in money of the day, quarterly, first quarter of 1980 to fourth quarter of 1999, average of 1985 = 100",
        "note": [
            "The real index is the house price index divided by the price index of consumer spending from the national accounts, so it shows what a house cost against everything else a household buys.",
            "These are prices of homes. Offices and shops, where the banks lost most, fell further, but there is no series for them that goes back this far for the three countries.",
        ],
        "source": OECD_HOUSE_SOURCE,
        "tabs": [
            tab("After inflation", chart("line", "Real house prices", real_index, same(NORDICS), "number", 1)),
            tab("In money of the day", chart("line", "Nominal house prices", nominal_index, same(NORDICS), "number", 1)),
        ],
    }

    # 3. the Riksbank's marginal rate in the autumn of 1992
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))
    sweden = policy["Sweden"].dropna()
    autumn = sweden.loc["1992-07-01":"1992-12-31"]
    two_years = pd.DataFrame({"Sweden": policy["Sweden"], "Norway": policy["Norway"], "Germany": policy["Germany"]}).dropna(how="all").ffill().loc["1991-01-02":"1993-12-31"]
    short = text_index(economics.get_short_term_interest_rate())[NORDICS].loc["1990-01":"1994-12"]
    out["nbc-rate"] = {
        "type": "tabs",
        "title": "Interest rates in Sweden, Finland and Norway around the currency attacks of 1992",
        "subtitle": "Marginal rate of Sveriges Riksbank, daily, 1 July to 31 December 1992, on a logarithmic axis; and the three-month money market rates of Sweden, Finland and Norway, monthly average, January 1990 to December 1994",
        "note": [
            "The marginal rate was the rate at which Swedish banks borrowed overnight from the Riksbank, quoted per year. At 500% a year a loan for one night cost about 1.4% of the sum borrowed.",
            "The Riksbank announced the 500% on 16 September 1992. The BIS series shows it on 17 and 18 September, the two days it applied in full, and 50% from Monday 21 September.",
            "The three-month rates are monthly averages, so they show how much of each defence reached loans of longer than a night: 20.2% in Sweden in September 1992.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_SHORT_SOURCE}",
        "tabs": [
            tab("Riksbank marginal rate", chart("line", "Marginal rate of Sveriges Riksbank", autumn.to_frame("rate"), {"rate": "Marginal rate"}, "percent", 4, log=True)),
            tab("Three-month rates", chart("line", "Three-month money market rates", short, same(NORDICS), "percent", 4)),
        ],
    }

    # 4. the three currencies against the D-mark
    rates = text_index(economics.get_exchange_rates(period="daily"))[["Sweden", "Finland", "Norway", "Germany"]].dropna(how="all")
    dmark = rates["Germany"] * DMARK_PER_EURO
    per_dmark = pd.DataFrame(
        {
            "Sweden": rates["Sweden"] / dmark,
            "Finland": rates["Finland"] * MARKKA_PER_EURO / dmark,
            "Norway": rates["Norway"] / dmark,
        }
    ).dropna().loc["1991-01-02":"1995-12-29"]
    fx_index = per_dmark / per_dmark.iloc[0] * 100

    # the krona up to December 2025: since 1999 a D-mark is a fixed 1/1.95583 of a euro
    recent = Economics(start_date="1990-01-01", end_date="2025-12-31")
    rates_long = text_index(recent.get_exchange_rates(period="daily"))[["Sweden", "Germany"]].dropna(how="all")
    krona_daily = (rates_long["Sweden"] / (rates_long["Germany"] * DMARK_PER_EURO)).dropna().loc["1991-01-02":"2025-12-31"]
    krona_daily.index = pd.to_datetime(krona_daily.index)
    krona_long = krona_daily.resample("ME").last()
    krona_long.index = krona_long.index.strftime("%Y-%m")
    fx_names = {"Sweden": "Swedish krona", "Finland": "Finnish markka", "Norway": "Norwegian krone"}
    out["nbc-fx"] = {
        "type": "tabs",
        "title": "Swedish krona, Finnish markka and Norwegian krone against the D-mark",
        "subtitle": "Price of one D-mark in each currency, daily, 2 January 1991 to 29 December 1995, 2 January 1991 = 100; the price of one D-mark in kronor; and the same at each month-end, January 1991 to December 2025. A higher line is a weaker Nordic currency",
        "note": [
            "The BIS publishes each currency against the US dollar. The price of a D-mark is the dollar rate of the Nordic currency divided by the dollar rate of the D-mark on the same day.",
            f"For the D-mark and the markka the BIS shows the years before 1999 in euros, converted at the fixed rates of {DMARK_PER_EURO} D-mark and {MARKKA_PER_EURO} markka per euro. I multiplied by those rates to get back to the old currencies, so from 1999 the price of a D-mark is the price of a euro divided by {DMARK_PER_EURO}.",
            "The three currencies were tied to the ecu, a basket of European currencies in which the D-mark weighed most, so the lines move a little before each float even with the peg in place.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Indexed", chart("line", "Price of one D-mark, 2 January 1991 = 100", fx_index, fx_names, "number", 1)),
            tab("Kronor per D-mark", chart("line", "Swedish kronor per D-mark", per_dmark[["Sweden"]], {"Sweden": "Kronor per D-mark"}, "ratio", 4)),
            tab("1991 to 2025", chart("line", "Swedish kronor per D-mark, month-end, 1991 to 2025", krona_long.to_frame("Sweden"), {"Sweden": "Kronor per D-mark"}, "ratio", 4)),
        ],
    }

    # 5. what it cost: unemployment, output and government debt
    unemployment_all = text_index(economics.get_unemployment_rate(period="monthly"))
    unemployment = unemployment_all[NORDICS].loc["1988-01":"1999-12"]
    gdp_all = text_index(economics.get_gross_domestic_product(inflation_adjusted=True))
    gdp = gdp_all[NORDICS].loc["1985":"2000"]
    gdp_index = gdp / gdp.loc["1990"] * 100
    debt_all = text_index(economics.get_government_debt_to_gdp_ratio())
    debt = debt_all[NORDICS].loc["1985":"2000"]
    debt_chart = debt[["Sweden", "Finland"]]
    out["nbc-cost"] = {
        "type": "tabs",
        "title": "Unemployment, output and government debt in the Nordic countries",
        "subtitle": "Unemployment rate, monthly, January 1988 to December 1999; real GDP, yearly, 1985 to 2000, 1990 = 100; and government debt of Sweden and Finland as a share of GDP, yearly, 1985 to 2000",
        "note": [
            "The unemployment rate is the share of the labour force without work and looking for it, seasonally adjusted. Real GDP is output at constant prices in the national currency.",
            "Norway is left out of the debt tab, because its series drops by 18 percentage points in 1995 in a way that looks like a change of definition.",
            "Knut Sandal of Norges Bank put the gross outlay on the bank rescues at 9.0% of GDP in Finland, 3.6% in Sweden and 2.0% in Norway, against the GDP of 1997. After sales of shares and assets the net cost was 5.3% in Finland and 0.2% in Sweden. Finnish government debt rose by more than 42 percentage points of GDP between 1990 and 1994, so the rescues account for about 9 of them.",
        ],
        "source": f"{OECD_UNEMPLOYMENT_SOURCE}; {GMDB_SOURCE}, real GDP and government debt to GDP",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate", unemployment, same(NORDICS), "percent", 4)),
            tab("Real GDP", chart("line", "Real GDP, 1990 = 100", gdp_index, same(NORDICS), "number", 1)),
            tab("Government debt", chart("line", "Government debt as a share of GDP", debt_chart, same(["Sweden", "Finland"]), "percent", 4)),
        ],
    }

    # 6. then and now: Spain, 2000 to 2016
    spain_real = real_all["Spain"].loc["2000Q1":"2016Q4"]
    spain_real_index = spain_real / spain_real.loc["2000Q1":"2000Q4"].mean() * 100
    spain_credit = credit_all["Spain"].loc["2000Q1":"2016Q4"]
    spain_unemployment = unemployment_all["Spain"].loc["2000-01":"2016-12"]
    spain_debt = debt_all["Spain"].loc["2000":"2016"]
    out["nbc-spain"] = {
        "type": "tabs",
        "title": "House prices, credit, unemployment and government debt in Spain",
        "subtitle": "Real house prices, quarterly, first quarter of 2000 to fourth quarter of 2016, average of 2000 = 100; total credit to the private non-financial sector as a share of GDP, quarterly; unemployment rate, monthly, January 2000 to December 2016; and government debt as a share of GDP, yearly, 2000 to 2016",
        "note": [
            "The series are the same as for the Nordic countries: the OECD's real house price index, the BIS measure of all credit to households and non-financial companies, and the OECD's monthly unemployment rate.",
            "In July 2012 the euro area countries approved loans of up to 100 billion euros for Spain's banks, of which Spain used 41.3 billion. Sareb, set up that November, took over about 200,000 loans and properties valued at 50.8 billion euros from the banks that had received state money.",
        ],
        "source": f"{OECD_HOUSE_SOURCE}; {BIS_CREDIT_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}; {GMDB_SOURCE}, government debt to GDP",
        "tabs": [
            tab("Real house prices", chart("line", "Real house prices in Spain, 2000 = 100", spain_real_index.to_frame("index"), {"index": "Real house prices"}, "number", 1)),
            tab("Credit", chart("line", "Credit to households and companies in Spain, share of GDP", spain_credit.to_frame("credit"), {"credit": "Credit to GDP"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate in Spain", spain_unemployment.to_frame("rate"), {"rate": "Unemployment rate"}, "percent", 4)),
            tab("Government debt", chart("line", "Government debt of Spain as a share of GDP", spain_debt.to_frame("debt"), {"debt": "Government debt to GDP"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    def peak_and_trough(series, peak_from, peak_to):
        peak = series.loc[peak_from:peak_to].idxmax()
        trough = series.loc[peak:].idxmin()
        back = series.loc[trough:][series.loc[trough:] >= series[peak]]
        return {"peak": (peak, round(series[peak], 2)), "trough": (trough, round(series[trough], 2)), "fall": round(series[trough] / series[peak] - 1, 4), "back at peak": back.index[0] if len(back) else None}

    real_long = real_all[NORDICS].loc["1980Q1":"2016Q4"]
    real_long_index = real_long / real_long.loc["1985Q1":"1985Q4"].mean() * 100
    facts = {
        "banking crisis years": {c: crisis[c][crisis[c] == 1].index.tolist() for c in crisis},
        "credit 1980Q1, 1983Q4, 1985Q4": credit.loc[["1980Q1", "1983Q4", "1984Q4", "1985Q4", "1986Q4"]].to_dict(),
        "credit max": {c: (credit[c].idxmax(), credit[c].max()) for c in NORDICS},
        "credit min before max": {c: (credit[c].loc[:credit[c].idxmax()].idxmin(), credit[c].loc[:credit[c].idxmax()].min()) for c in NORDICS},
        "credit min after max": {c: (credit[c].loc[credit[c].idxmax():].idxmin(), credit[c].loc[credit[c].idxmax():].min()) for c in NORDICS},
        "credit selected": credit.loc[["1985Q4", "1987Q4", "1988Q4", "1989Q4", "1990Q4", "1991Q4", "1992Q4", "1993Q4", "1995Q4", "1997Q4", "1999Q4"]].to_dict(),
        "real house index 1985 = 100": {c: peak_and_trough(real_long_index[c], "1986Q1", "1992Q4") for c in NORDICS},
        "real house low before peak": {c: (real_index[c].loc["1980Q1":"1989Q4"].idxmin(), real_index[c].loc["1980Q1":"1989Q4"].min()) for c in NORDICS},
        "real house 1980Q1, 1999Q4": real_index.loc[["1980Q1", "1986Q4", "1987Q4", "1999Q4"]].round(1).to_dict(),
        "nominal house index": {c: peak_and_trough(nominal_index[c], "1986Q1", "1992Q4") for c in NORDICS},
        "sweden marginal rate steps 1992": changes(sweden.loc["1992-07-01":"1993-02-28"]),
        "sweden days at 5.0": sweden[sweden == 5].index.tolist(),
        "sweden days at 0.75": sweden[sweden == 0.75].index.tolist(),
        "sweden max 1985-2016": (sweden.idxmax(), sweden.max(), sweden.drop(sweden[sweden >= 0.75].index).loc["1985":"2016"].idxmax(), sweden.index[0]),
        "sweden first day back at or below 12%": sweden.loc["1992-09-21":][sweden.loc["1992-09-21":] <= 0.12].index[0],
        "norway steps 1992": changes(policy["Norway"].loc["1992-07-01":"1993-01-31"]),
        "germany steps 1992": changes(policy["Germany"].loc["1992-07-01":"1992-12-31"]),
        "short rates": short.loc["1992-06":"1993-01"].to_dict(),
        "short max": {c: (short[c].idxmax(), short[c].max()) for c in NORDICS},
        "per dmark on days": per_dmark.loc[["1991-01-02", "1991-11-14", "1991-11-15", "1992-09-07", "1992-09-08", "1992-11-19", "1992-11-20", "1992-12-09", "1992-12-10", "1992-12-31", "1993-12-31", "1995-12-29"]].round(4).to_dict(),
        "one-day change": (per_dmark.pct_change().loc[["1991-11-15", "1992-09-08", "1992-11-20", "1992-12-10"]]).round(4).to_dict(),
        "change from the day before the float": {
            "markka 1992-09-07 to 1992-12-31, to max": (per_dmark["Finland"]["1992-12-31"] / per_dmark["Finland"]["1992-09-07"] - 1, per_dmark["Finland"].idxmax(), per_dmark["Finland"].max() / per_dmark["Finland"]["1992-09-07"] - 1, per_dmark["Finland"].max()),
            "markka 1991-11-14 to max": per_dmark["Finland"].max() / per_dmark["Finland"]["1991-11-14"] - 1,
            "markka 1991-01-02 to max": per_dmark["Finland"].max() / per_dmark["Finland"]["1991-01-02"] - 1,
            "krona 1992-11-19 to 1992-12-31, to 1993-12-31, to max": (per_dmark["Sweden"]["1992-12-31"] / per_dmark["Sweden"]["1992-11-19"] - 1, per_dmark["Sweden"]["1993-12-31"] / per_dmark["Sweden"]["1992-11-19"] - 1, per_dmark["Sweden"].idxmax(), per_dmark["Sweden"].max() / per_dmark["Sweden"]["1992-11-19"] - 1, per_dmark["Sweden"].max()),
            "krone 1992-12-09 to 1992-12-31, to max": (per_dmark["Norway"]["1992-12-31"] / per_dmark["Norway"]["1992-12-09"] - 1, per_dmark["Norway"].idxmax(), per_dmark["Norway"].max() / per_dmark["Norway"]["1992-12-09"] - 1),
        },
        "fx index end": fx_index.iloc[-1].round(1).to_dict(),
        "krona long: 2025-12, strongest and weakest month-end since 1993, 2025 average": (krona_long["2025-12"], krona_daily["2025-12-31"], krona_long.loc["1993-01":].idxmin(), krona_long.loc["1993-01":].min(), krona_long.idxmax(), krona_long.max(), krona_daily.loc["2025"].mean(), krona_daily["2025-12-31"] / krona_daily["1992-11-19"] - 1),
        "riksbank rate 2025-12-31": text_index(recent.get_central_bank_policy_rate(period="daily"))["Sweden"].dropna().loc[:"2025-12-31"].iloc[-1],
        "fx index max": {c: (fx_index[c].idxmax(), round(fx_index[c].max(), 1)) for c in fx_index},
        "unemployment min/max": {c: (unemployment[c].loc[:"1991-12"].idxmin(), unemployment[c].loc[:"1991-12"].min(), unemployment[c].idxmax(), unemployment[c].max()) for c in NORDICS},
        "unemployment 1990-01, 1992-09, 1999-12": unemployment.loc[["1988-01", "1990-01", "1990-06", "1992-09", "1999-12"]].to_dict(),
        "gdp index": gdp_index.round(1).to_dict(),
        "gdp low": {c: (gdp_index[c].loc["1990":].idxmin(), gdp_index[c].loc["1990":].min(), gdp_index[c].loc["1991":][gdp_index[c].loc["1991":] >= 100].index[:1].tolist()) for c in NORDICS},
        "debt": debt.round(4).to_dict(),
        "debt min/max": {c: (debt[c].loc["1988":"1991"].idxmin(), debt[c].loc["1988":"1991"].min(), debt[c].loc["1990":].idxmax(), debt[c].loc["1990":].max()) for c in NORDICS},
        "spain real house": peak_and_trough(spain_real_index, "2004Q1", "2010Q4"),
        "spain real house 2016Q4, rise 2000Q1 to peak": (spain_real_index["2016Q4"], spain_real_index.max() / spain_real_index["2000Q1"] - 1, spain_real_index["2000Q1"]),
        "spain nominal house": peak_and_trough(nominal_all["Spain"].loc["2000Q1":"2016Q4"], "2004Q1", "2010Q4"),
        "spain credit": (spain_credit["2000Q1"], spain_credit.idxmax(), spain_credit.max(), spain_credit["2016Q4"], spain_credit["2007Q4"], spain_credit["2012Q4"]),
        "spain unemployment": (spain_unemployment.loc["2005-01":"2008-12"].idxmin(), spain_unemployment.loc["2005-01":"2008-12"].min(), spain_unemployment.idxmax(), spain_unemployment.max(), spain_unemployment["2016-12"], spain_unemployment["2012-12"]),
        "spain debt": spain_debt.round(4).to_dict(),
        "spain crisis years": text_index(economics.get_banking_crisis())["Spain"].loc["2000":"2016"].pipe(lambda s: s[s == 1].index.tolist()),
    }
    for name, fact in facts.items():
        print(name, fact)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
