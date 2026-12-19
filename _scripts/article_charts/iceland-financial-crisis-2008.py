"""The charts of /articles/iceland-financial-crisis-2008.

Writes assets/data/article-charts/iceland-financial-crisis-2008.json and nothing else.
Every series comes through the Finance Toolkit without a key: exchange rates and policy rates
(BIS), share prices and consumer prices (OECD), unemployment (Eurostat) and the yearly national
accounts, balance of payments and debt series (Global Macro Database, IMF).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/iceland-financial-crisis-2008.py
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

SLUG = "iceland-financial-crisis-2008"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_FX = "Bank for International Settlements, bilateral exchange rates"
OECD_SHARES = "OECD, share price indices"
OECD_CPI = "OECD, consumer price indices"
EUROSTAT_LABOUR = "Eurostat, monthly unemployment rates"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
IMF_IIP = "IMF, international investment position"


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
    area = extra.pop("area", False)
    if area:
        for series in spec["series"]:
            series["area"] = True
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def since_peak(series, peak_year: int, last_year: int = 2019) -> pd.Series:
    """A yearly series from its peak year on, indexed by the number of years after it."""
    part = series.loc[str(peak_year):str(last_year)]
    return pd.Series(part.to_numpy(), index=range(len(part)))


def charts() -> dict:
    out = {}
    facts = {}
    economics = Economics(start_date="2000-01-01", end_date="2019-12-31")

    # 1. the krona against the euro and Icelandic share prices
    fx = text_index(economics.get_exchange_rates(countries=["Iceland", "Euro Area"], period="daily")).astype(float)
    krona_long = (fx["Iceland"] / fx["Euro Area"]).dropna()
    krona = krona_long.loc["2007-01-01":"2010-12-31"].to_frame("krona")
    # the same rate to December 2025, as monthly averages, for where it stands
    recent = Economics(start_date="2007-01-01", end_date="2025-12-31")
    fx_recent = text_index(recent.get_exchange_rates(countries=["Iceland", "Euro Area"], period="daily")).astype(float)
    krona_recent = (fx_recent["Iceland"] / fx_recent["Euro Area"]).dropna()
    krona_monthly = krona_recent.groupby(krona_recent.index.str[:7]).mean().loc["2007-01":"2025-12"].to_frame("krona")
    shares_long = text_index(economics.get_share_prices(countries=["Iceland"], period="monthly")).astype(float)["Iceland"]
    shares = (shares_long / shares_long.loc["2007-01":"2007-12"].mean() * 100).loc["2003-01":"2010-12"].to_frame("shares")
    out["isl-krona"] = {
        "type": "tabs",
        "title": "Icelandic krona and share prices",
        "subtitle": "Kronur per euro, daily, 3 January 2007 to 31 December 2010, and monthly averages, January 2007 to December 2025; and the share price index of Iceland, monthly averages, January 2003 to December 2010, average of 2007 = 100",
        "note": [
            "The krona rate is the BIS daily rate in kronur per dollar divided by its rate in euros per dollar. A higher line is a weaker krona. The two rates are not fixed at the same hour, which adds noise on days with large moves such as 7 to 9 October 2008.",
            "From October 2008 there was hardly any trading in kronur and the series follows the rate of the Central Bank of Iceland. Capital controls applied from 28 November 2008. The few trades outside Iceland were done at weaker rates.",
            "The share price index is the OECD's broad index of Icelandic shares without dividends. The three banks made up most of its value in 2007.",
        ],
        "source": f"{BIS_FX}; {OECD_SHARES}",
        "tabs": [
            tab("2007 to 2010", chart("line", "Kronur per euro", krona, {"krona": "Kronur per euro"}, "number", 2)),
            tab("2007 to 2025", chart("line", "Kronur per euro, monthly averages", krona_monthly, {"krona": "Kronur per euro"}, "number", 2)),
            tab("Share prices", chart("line", "Share price index", shares, {"shares": "Share prices"}, "number", 2, area=True)),
        ],
    }

    # 2. the borrowing abroad: current account and the net international investment position
    current = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=["Iceland"])).astype(float)["Iceland"]
    niip = text_index(economics.get_net_international_investment_position_to_gdp_ratio(countries=["Iceland"])).astype(float)["Iceland"]
    out["isl-abroad"] = {
        "type": "tabs",
        "title": "Current account and net foreign position of Iceland",
        "subtitle": "Current account balance as a share of GDP, yearly, 2000 to 2012; and net international investment position as a share of GDP, quarterly, first quarter of 2003 to third quarter of 2008",
        "note": [
            "The current account is the trade balance plus the net income and transfers from abroad. A deficit is financed by borrowing from, or selling assets to, the rest of the world.",
            "The net international investment position is what residents own abroad minus what they owe abroad. It stops in the third quarter of 2008, the last quarter before the banks failed. After that the official figure includes the debts of the failed banks, most of which were never repaid.",
        ],
        "source": f"{GMD}; {IMF_IIP}",
        "tabs": [
            tab("Current account", chart("bar", "Current account balance", current.loc["2000":"2012"].to_frame("ca"), {"ca": "Current account"}, "percent", 4)),
            tab("Net foreign position", chart("line", "Net international investment position", niip.loc["2003Q1":"2008Q3"].to_frame("niip"), {"niip": "Net foreign position"}, "percent", 4, area=True)),
        ],
    }

    # 3. inflation and the real exchange rate
    cpi = text_index(economics.get_consumer_price_index(countries=["Iceland"], period="monthly", oecd_source=True)).astype(float)["Iceland"]
    inflation = (cpi / cpi.shift(12) - 1).loc["2007-01":"2012-12"].to_frame("inflation")
    reer_long = text_index(economics.get_real_effective_exchange_rate(countries=["Iceland"])).astype(float)["Iceland"]
    reer = (reer_long / reer_long.loc["2007"] * 100).loc["2000":"2012"].to_frame("reer")
    out["isl-prices"] = {
        "type": "tabs",
        "title": "Inflation and real exchange rate of Iceland",
        "subtitle": "Consumer prices, change on the same month a year earlier, January 2007 to December 2012; and real effective exchange rate, yearly, 2000 to 2012, 2007 = 100",
        "note": [
            "Inflation is the change of the national consumer price index over 12 months, calculated from the monthly index.",
            "The real effective exchange rate is the krona against the currencies of Iceland's trading partners, weighted by trade and corrected for the difference in consumer prices. A lower value means Icelandic goods and wages have become cheaper for foreigners.",
        ],
        "source": f"{OECD_CPI}; {GMD}",
        "tabs": [
            tab("Inflation", chart("line", "Consumer price inflation", inflation, {"inflation": "Inflation"}, "percent", 4, area=True)),
            tab("Real exchange rate", chart("line", "Real effective exchange rate", reer, {"reer": "Real exchange rate"}, "number", 1)),
        ],
    }

    # 4. unemployment and output per person
    unemployment_monthly = text_index(economics.get_unemployment_rate(countries=["Iceland", "Cyprus"], period="monthly")).astype(float)
    unemployment = unemployment_monthly.loc["2006-01":"2014-12", ["Iceland"]]
    output_long = text_index(economics.get_real_gross_domestic_product_per_capita(countries=["Iceland", "Cyprus"])).astype(float)
    output = (output_long["Iceland"] / output_long.loc["2007", "Iceland"] * 100).loc["2003":"2016"].to_frame("output")
    out["isl-jobs"] = {
        "type": "tabs",
        "title": "Unemployment and output per person in Iceland",
        "subtitle": "Unemployment rate, monthly, seasonally adjusted, January 2006 to December 2014; and real GDP per person, yearly, 2003 to 2016, 2007 = 100",
        "note": [
            "The unemployment rate is the share of the labour force without work and looking for it, from the labour force survey. The monthly figures for Iceland in these years are a smoothed trend.",
            "Output per person is real GDP divided by the population. Iceland's population fell in 2009 and 2010 because foreign workers left, so total output fell slightly more than output per person.",
        ],
        "source": f"{EUROSTAT_LABOUR}; {GMD}",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate", unemployment, {"Iceland": "Unemployment"}, "percent", 4, area=True)),
            tab("Output per person", chart("line", "Real GDP per person", output, {"output": "Output per person"}, "number", 1)),
        ],
    }

    # 5. trade and government debt
    exports = text_index(economics.get_exports_to_gdp_ratio(countries=["Iceland"])).astype(float)["Iceland"]
    imports = text_index(economics.get_imports_to_gdp_ratio(countries=["Iceland"])).astype(float)["Iceland"]
    trade = pd.DataFrame({"exports": exports, "imports": imports}).loc["2003":"2016"]
    debt = text_index(economics.get_government_debt_to_gdp_ratio(countries=["Iceland", "Cyprus"])).astype(float)
    out["isl-trade"] = {
        "type": "tabs",
        "title": "Trade and government debt of Iceland",
        "subtitle": "Exports and imports of goods and services as a share of GDP, yearly, 2003 to 2016; and gross government debt as a share of GDP, yearly, 2003 to 2018",
        "note": [
            "Exports and imports are in kronur at current prices, divided by nominal GDP. A weaker krona raises the krona value of both, so part of the rise in the export share is the exchange rate and part is volume.",
            "Government debt is gross debt of the general government. It does not subtract the deposits and the stakes in the new banks that the government held against it.",
        ],
        "source": GMD,
        "tabs": [
            tab("Exports and imports", chart("line", "Exports and imports", trade, {"exports": "Exports", "imports": "Imports"}, "percent", 4)),
            tab("Government debt", chart("line", "Gross government debt", debt.loc["2003":"2018", ["Iceland"]], {"Iceland": "Government debt"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: Cyprus in 2013, each country from its own peak in output per person
    inflation_yearly = text_index(economics.get_inflation_rate(countries=["Iceland", "Cyprus"], period="yearly")).astype(float)
    unemployment_yearly = unemployment_monthly.groupby(unemployment_monthly.index.str[:4]).mean()
    peaks = {"Iceland": 2007, "Cyprus": 2008}
    output_peak = pd.DataFrame({c: since_peak(output_long[c] / output_long.loc[str(y), c] * 100, y) for c, y in peaks.items()})
    unemployment_peak = pd.DataFrame({c: since_peak(unemployment_yearly[c], y) for c, y in peaks.items()})
    inflation_peak = pd.DataFrame({c: since_peak(inflation_yearly[c], y) for c, y in peaks.items()})
    names = {"Iceland": "Iceland (from 2007)", "Cyprus": "Cyprus (from 2008)"}
    xname = "Years after the peak in output per person"
    out["isl-cyprus"] = {
        "type": "tabs",
        "title": "Iceland and Cyprus after their peaks in output per person",
        "subtitle": "Real GDP per person, peak year = 100; unemployment rate, yearly average; and consumer price inflation, yearly; Iceland from 2007 and Cyprus from 2008, both to 2019",
        "note": [
            "Year 0 is the last year before output per person fell: 2007 for Iceland and 2008 for Cyprus. Iceland's banks failed in year 1 (October 2008). Cyprus closed its banks and wrote down large deposits in year 5 (March 2013), after a recession that had started in 2009.",
            "Unemployment is the average of the monthly rates of each year. Inflation is the change in the yearly average of consumer prices.",
        ],
        "source": f"{GMD}; {EUROSTAT_LABOUR}",
        "tabs": [
            tab("Output per person", chart("line", "Real GDP per person", output_peak, names, "number", 1, xname=xname)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment_peak, names, "percent", 4, xname=xname)),
            tab("Inflation", chart("line", "Consumer price inflation", inflation_peak, names, "percent", 4, xname=xname)),
        ],
    }

    # the numbers the text uses
    rates = text_index(economics.get_central_bank_policy_rate(countries=["Iceland"], period="daily")).astype(float)["Iceland"].dropna()
    k = krona_long
    monthly_k = k.groupby(k.index.str[:7]).mean()
    window = k.loc["2007-01-01":"2010-12-31"]
    banking = text_index(economics.get_banking_crisis(countries=["Iceland", "Cyprus"]))
    currency = text_index(economics.get_currency_crisis(countries=["Iceland", "Cyprus"]))
    gdp_real = text_index(economics.get_gross_domestic_product(countries=["Iceland", "Cyprus"], inflation_adjusted=True)).astype(float)
    growth = text_index(economics.get_gross_domestic_product_growth(countries=["Iceland"], year_over_year=True)).astype(float)["Iceland"]
    deficit = text_index(economics.get_government_deficit_to_gdp_ratio(countries=["Iceland", "Cyprus"])).astype(float)
    unemployment_gmd = text_index(economics.get_unemployment_rate(countries=["Iceland", "Cyprus"], period="yearly")).astype(float)
    infl12 = (cpi / cpi.shift(12) - 1)
    um = unemployment_monthly
    facts.update({
        "krona daily": {d: round(k[d], 2) for d in ("2007-07-24", "2007-12-31", "2008-03-14", "2008-03-19", "2008-09-12", "2008-09-26", "2008-10-03", "2008-10-06", "2008-10-07", "2008-10-08", "2008-10-09", "2008-10-15", "2008-11-28", "2008-12-02", "2008-12-31", "2009-12-31", "2010-12-31")},
        "krona window min/max": (window.idxmin(), window.min(), window.idxmax(), window.max(), len(window), window.index[0], window.index[-1]),
        "krona monthly": monthly_k.loc[["2007-07", "2007-12", "2008-08", "2008-09", "2008-10", "2008-11", "2009-11", "2010-12"]].round(2).to_dict(),
        "krona monthly min/max 2007-2010": (monthly_k.loc["2007-01":"2010-12"].idxmin(), monthly_k.loc["2007-01":"2010-12"].min(), monthly_k.loc["2007-01":"2010-12"].idxmax(), monthly_k.loc["2007-01":"2010-12"].max()),
        "euro rise Jul 2007 to Nov 2009 / krona loss": (monthly_k["2009-11"] / monthly_k["2007-07"] - 1, monthly_k["2007-07"] / monthly_k["2009-11"] - 1),
        "krona loss 31 Dec 2007 to 26 Sep 2008": k["2007-12-31"] / k["2008-09-26"] - 1,
        "krona loss 24 Jul 2007 to 26 Sep 2008": k["2007-07-24"] / k["2008-09-26"] - 1,
        "krona loss 26 Sep to 2 Dec 2008": k["2008-09-26"] / k["2008-12-02"] - 1,
        "krona loss 24 Jul 2007 to 2 Dec 2008": k["2007-07-24"] / k["2008-12-02"] - 1,
        "krona loss Aug 2008 to Nov 2008 monthly": monthly_k["2008-08"] / monthly_k["2008-11"] - 1,
        "krona loss Dec 2007 to Aug 2008 monthly": monthly_k["2007-12"] / monthly_k["2008-08"] - 1,
        "krona yearly averages": k.groupby(k.index.str[:4]).mean().loc["2005":"2012"].round(1).to_dict(),
        "shares rebased": shares["shares"].loc[["2003-01", "2007-07", "2007-12", "2008-08", "2008-09", "2008-10", "2008-11", "2008-12", "2009-04", "2010-12"]].round(1).to_dict(),
        "shares max/min": (shares["shares"].idxmax(), shares["shares"].max(), shares["shares"].idxmin(), shares["shares"].min()),
        "shares Jul 2007 to Apr 2009": shares_long["2009-04"] / shares_long["2007-07"] - 1,
        "shares Jul 2007 to Aug 2008": shares_long["2008-08"] / shares_long["2007-07"] - 1,
        "shares Aug 2008 to Dec 2008": shares_long["2008-12"] / shares_long["2008-08"] - 1,
        "shares Sep 2008 to Oct 2008": shares_long["2008-10"] / shares_long["2008-09"] - 1,
        "shares Jan 2003 to Jul 2007 multiple": shares_long["2007-07"] / shares_long["2003-01"],
        "shares Dec 2010 on Jul 2007": shares_long["2010-12"] / shares_long["2007-07"] - 1,
        "shares Dec 2019 on Jul 2007": shares_long.loc[:"2019-12"].iloc[-1] / shares_long["2007-07"] - 1,
        "policy rate changes 2007-2009": rates.loc["2007-01-01":"2009-03-31"][rates.loc["2007-01-01":"2009-03-31"].diff() != 0].to_dict(),
        "current account": current.loc["2000":"2014"].round(4).to_dict(),
        "current account mean 2005-2008": current.loc["2005":"2008"].mean(),
        "current account mean 2000-2003": current.loc["2000":"2003"].mean(),
        "current account min": (current.loc["2000":"2019"].idxmin(), current.loc["2000":"2019"].min()),
        "niip": niip.loc[["2003Q1", "2003Q4", "2005Q4", "2006Q4", "2007Q4", "2008Q1", "2008Q2", "2008Q3", "2008Q4"]].round(4).to_dict(),
        "inflation 12m": infl12.loc[["2007-08", "2007-12", "2008-03", "2008-08", "2008-09", "2008-12", "2009-01", "2009-12", "2010-12", "2011-01", "2012-12"]].round(4).to_dict(),
        "inflation 12m max/min": (infl12.loc["2007-01":"2012-12"].idxmax(), infl12.loc["2007-01":"2012-12"].max(), infl12.loc["2007-01":"2012-12"].idxmin(), infl12.loc["2007-01":"2012-12"].min()),
        "months of inflation above 10%": (int((infl12.loc["2007-01":"2012-12"] > 0.10).sum()), infl12.loc["2007-01":"2012-12"][infl12.loc["2007-01":"2012-12"] > 0.10].index[[0, -1]].tolist()),
        "price level Dec 2007 to Dec 2010": cpi["2010-12"] / cpi["2007-12"] - 1,
        "price level Aug 2008 to Aug 2009": cpi["2009-08"] / cpi["2008-08"] - 1,
        "price level Dec 2007 to Dec 2009": cpi["2009-12"] / cpi["2007-12"] - 1,
        "inflation yearly": inflation_yearly.loc["2004":"2019"].round(4).to_dict(),
        "reer rebased": reer["reer"].round(1).to_dict(),
        "reer 2007 to 2009": reer_long["2009"] / reer_long["2007"] - 1,
        "unemployment monthly Iceland": um["Iceland"].loc[["2007-06", "2007-12", "2008-09", "2008-12", "2009-06", "2009-12", "2010-12", "2012-12", "2014-12"]].to_dict(),
        "unemployment Iceland min/max 2006-2014": (um["Iceland"].loc["2006-01":"2014-12"].idxmin(), um["Iceland"].loc["2006-01":"2014-12"].min(), um["Iceland"].loc["2006-01":"2014-12"].idxmax(), um["Iceland"].loc["2006-01":"2014-12"].max()),
        "unemployment Iceland months at max / min": (um["Iceland"].loc["2006-01":"2014-12"][um["Iceland"].loc["2006-01":"2014-12"] == um["Iceland"].loc["2006-01":"2014-12"].max()].index.tolist(), um["Iceland"].loc["2006-01":"2014-12"][um["Iceland"].loc["2006-01":"2014-12"] == um["Iceland"].loc["2006-01":"2014-12"].min()].index.tolist()),
        "unemployment Iceland back under 4%": um["Iceland"].loc["2011-01":][um["Iceland"].loc["2011-01":] < 0.04].index[0],
        "unemployment yearly avg of monthly": unemployment_yearly.loc["2006":"2019"].round(4).to_dict(),
        "unemployment yearly (toolkit yearly)": unemployment_gmd.loc["2006":"2019"].round(4).to_dict(),
        "output rebased Iceland": output["output"].round(1).to_dict(),
        "output Iceland 2007 to 2010": output_long.loc["2010", "Iceland"] / output_long.loc["2007", "Iceland"] - 1,
        "real GDP total": (gdp_real / gdp_real.loc["2007"] * 100).loc["2005":"2019"].round(1).to_dict(),
        "GDP growth yoy quarterly": growth.loc["2008Q1":"2011Q4"].to_dict(),
        "exports/imports": trade.round(4).to_dict("index"),
        "trade balance % of GDP": (trade["exports"] - trade["imports"]).round(4).to_dict(),
        "debt": debt.loc["2005":"2019"].round(4).to_dict(),
        "debt Iceland max": (debt["Iceland"].idxmax(), debt["Iceland"].max()),
        "deficit": deficit.loc["2005":"2019"].round(4).to_dict(),
        "banking crisis years": {c: banking.index[banking[c] == 1].tolist() for c in banking.columns},
        "currency crisis years": {c: currency.index[currency[c] == 1].tolist() for c in currency.columns},
        "output since peak": output_peak.round(1).to_dict(),
        "unemployment since peak": unemployment_peak.round(4).to_dict(),
        "inflation since peak": inflation_peak.round(4).to_dict(),
        "Cyprus output 2008 to 2014, 2012 to 2014, 2019 on 2008": (output_long.loc["2014", "Cyprus"] / output_long.loc["2008", "Cyprus"] - 1, output_long.loc["2014", "Cyprus"] / output_long.loc["2012", "Cyprus"] - 1, output_long.loc["2019", "Cyprus"] / output_long.loc["2008", "Cyprus"] - 1),
        "Iceland output first year above 2007": output_long["Iceland"].loc["2008":][output_long["Iceland"].loc["2008":] > output_long.loc["2007", "Iceland"]].index[0],
        "Cyprus unemployment monthly min/max 2008-2019": (um["Cyprus"].loc["2008-01":"2019-12"].idxmin(), um["Cyprus"].loc["2008-01":"2019-12"].min(), um["Cyprus"].loc["2008-01":"2019-12"].idxmax(), um["Cyprus"].loc["2008-01":"2019-12"].max()),
        "Cyprus unemployment Feb/Mar 2013, Dec 2019": um["Cyprus"].loc[["2013-02", "2013-03", "2019-12"]].to_dict(),
        "Cyprus price level 2012 to 2016": float(np.prod(1 + inflation_yearly.loc["2013":"2016", "Cyprus"]) - 1),
        "Iceland price level 2007 to 2010 (yearly)": float(np.prod(1 + inflation_yearly.loc["2008":"2010", "Iceland"]) - 1),
        "krona monthly to 2025": (krona_monthly["krona"].loc[["2007-07", "2009-11", "2017-05", "2025-12"]].round(1).to_dict(), krona_monthly["krona"].loc["2011-01":].idxmin()),
        "counts": {name: [len(t["x"]) for t in spec["tabs"]] for name, spec in out.items()},
    })
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
