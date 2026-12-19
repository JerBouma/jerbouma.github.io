"""The charts of /articles/churchill-gold-standard-1925.

Writes assets/data/article-charts/churchill-gold-standard-1925.json and nothing else.
Every series (Bank of England, Global Macro Database, OECD) comes through the Finance
Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/churchill-gold-standard-1925.py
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

SLUG = "churchill-gold-standard-1925"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
GMD_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
OECD_SOURCE = "OECD, quarterly national accounts, unit labour costs and unemployment rates"

POUND = "$/£ exchange rate"
ERI = "Nominal ERI"
PRICES = "Consumer price index"
WHOLESALE = "Wholesale/producer price index"
EARNINGS = "Earnings per head"
REAL_WAGES = "Real consumption wages"
UNEMPLOYMENT = "Unemployment rate"
GDP = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders"
NOMINAL_GDP = "Nominal UK GDP at market prices (£mn)"
EXPORTS = "Export volumes"
BANK_RATE = "Bank Rate (%, calendar year average)"
BANK_RATE_END = "Bank Rate"
INFLATION = "Consumer price inflation"
DEBT = "UK Public sector debt (as a % of nominal GDP: measure 1)"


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


def text(frame):
    frame = frame.copy()
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1900-01-01", end_date="1940-12-31")

    millennium = text(economics.get_millennium_of_macroeconomic_data())

    # 1. the pound in dollars, and against a basket of currencies
    pound = millennium.loc["1913":"1938", [POUND]]
    basket = millennium.loc["1913":"1938", [ERI]]
    # the same rate up to 2025: the database gives pounds per dollar, so dollars per pound is its inverse
    long_run_economics = Economics(start_date="1900-01-01", end_date="2025-12-31")
    rates = text(long_run_economics.get_exchange_rates(countries="United Kingdom", period="yearly"))
    long_run = (1 / rates.loc["1913":"2025", ["United Kingdom"]]).rename(columns={"United Kingdom": POUND})
    out["g25-pound"] = {
        "type": "tabs",
        "title": "The pound in dollars and against a basket of currencies",
        "subtitle": "US dollars per pound, yearly average, 1913 to 1938 and 1913 to 2025; and the pound against the currencies of Britain's trading partners, 1913 = 100, 1913 to 1938",
        "note": [
            "The rate is the number of dollars one pound buys, so a falling line is a weaker pound. Each point is the average of a year. The pound averaged $4.42 in 1924 and $4.86 in 1926, 10.0% more, after a low of $3.66 in 1920. It returned to gold on 28 April 1925, which is why the average of 1925 is $4.83.",
            "The second tab runs the same rate to 2025, from the yearly exchange rates in the Finance Toolkit (Global Macro Database and Bank for International Settlements). The pound averaged $1.32 in 2025.",
            "The third tab is the Bank of England's nominal effective exchange rate: the pound against the currencies of the main trading partners, weighted by trade. It stood at 140.4 in 1926, 13.3% above 1924. The dataset has no yearly figure for it during the war, and fills 1914 to 1920 with a straight line.",
        ],
        "source": f"{BOE_SOURCE}; {GMD_SOURCE}; Bank for International Settlements",
        "tabs": [
            tab("1913 to 1938", chart("line", "US dollars per pound", pound, {POUND: "Dollars per pound"}, "ratio", 4)),
            tab("1913 to 2025", chart("line", "US dollars per pound, 1913 to 2025", long_run, {POUND: "Dollars per pound"}, "ratio", 4)),
            tab("Against a basket", chart("line", "Pound against a basket of currencies", basket, {ERI: "Effective exchange rate"}, "number", 1)),
        ],
    }

    # 2. consumer prices in the United Kingdom and the United States, 1913 = 100
    cpi = text(economics.get_consumer_price_index(countries=["United Kingdom", "United States"], period="yearly"))
    cpi = cpi.loc["1913":"1931", ["United Kingdom", "United States"]]
    cpi = cpi / cpi.loc["1913"] * 100
    # how much dearer British goods were than American ones at the rate of 1913
    gap = (cpi["United Kingdom"] / cpi["United States"] - 1).to_frame("gap")
    out["g25-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the United Kingdom and the United States",
        "subtitle": "Consumer price index, yearly, 1913 to 1931, 1913 = 100; and British prices as a share above American prices at the exchange rate of 1913",
        "note": [
            "Both lines start at 100 in 1913, the last full year in which a pound cost $4.86 under the pre-war gold standard. Where the British line is above the American one, British prices have risen more since 1913 than American prices.",
            "The second tab divides the British index by the American one. At an exchange rate equal to that of 1913 it is the share by which British goods have become dearer than American goods: 9.7% in 1925 and 8.2% in 1928. The source repeats the American index of 1928 for 1929.",
            "The comparison uses consumer prices and one trading partner. The Bank of England's own real dollar rate in the same dataset puts 1925 at 5.8% above 1913.",
        ],
        "source": GMD_SOURCE,
        "tabs": [
            tab("Price levels", chart("line", "Consumer prices", cpi, {"United Kingdom": "United Kingdom", "United States": "United States"}, "number", 1)),
            tab("Gap", chart("bar", "British prices above American prices", gap.loc["1920":"1931"], {"gap": "Gap at the 1913 exchange rate"}, "percent", 4)),
        ],
    }

    # 3. prices, pay and what pay bought, 1924 = 100
    pay = millennium.loc["1920":"1931", [PRICES, EARNINGS, WHOLESALE]]
    pay = pay / pay.loc["1924"] * 100
    real_wages = millennium.loc["1920":"1931", [REAL_WAGES]]
    real_wages = real_wages / real_wages.loc["1924"] * 100
    out["g25-wages"] = {
        "type": "tabs",
        "title": "Prices and pay in the United Kingdom",
        "subtitle": "Consumer prices, wholesale prices and earnings per head, yearly, 1920 to 1931, 1924 = 100; and real consumption wages, 1924 = 100",
        "note": [
            "All series are set to 100 in 1924, the last full year before the return to gold. Earnings per head is the average money pay of a person in work in a year. Between 1924 and 1931 consumer prices fell 10.8%, earnings per head 3.6% and wholesale prices 40.7%.",
            "Real consumption wages are earnings divided by consumer prices, so the line of the second tab rises when pay falls less than prices do. It was 8.0% higher in 1931 than in 1924.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Prices and pay", chart("line", "Prices and earnings", pay, {PRICES: "Consumer prices", EARNINGS: "Earnings per head", WHOLESALE: "Wholesale prices"}, "number", 1)),
            tab("Real wages", chart("line", "Real consumption wages", real_wages, {REAL_WAGES: "Real consumption wages"}, "number", 1)),
        ],
    }

    # 4. unemployment in the United Kingdom and the United States, and British output and exports
    unemployment = text(economics.get_unemployment_rate(countries=["United Kingdom", "United States"], period="yearly"))
    unemployment = unemployment.loc["1920":"1938", ["United Kingdom", "United States"]]
    output = millennium.loc["1913":"1938", [GDP, EXPORTS]]
    output = output / output.loc["1913"] * 100
    out["g25-jobs"] = {
        "type": "tabs",
        "title": "Unemployment, output and exports",
        "subtitle": "Unemployment rate of the United Kingdom and the United States, yearly, 1920 to 1938; and real GDP and export volumes of the United Kingdom, 1913 = 100, 1913 to 1938",
        "note": [
            "The unemployment rates are estimates for the whole labour force that historians made afterwards. The figures published in the 1920s covered insured workers only and were higher, above 10% in most years. British unemployment averaged 7.5% from 1925 to 1929, against 3.1% in the United States and 5.3% in Britain itself from 1900 to 1913, and it was 7.1% in 1924.",
            "Real GDP is the estimate for the borders the United Kingdom has had since 1922, and export volumes are exports of goods and services at constant prices. In 1929 real GDP was 10.2% above 1913 and export volumes 15.3% below it. In 1926, the year of the general strike, real GDP fell 3.1% and export volumes 8.1%.",
        ],
        "source": f"{GMD_SOURCE}; {BOE_SOURCE}",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate", unemployment, {"United Kingdom": "United Kingdom", "United States": "United States"}, "percent", 4)),
            tab("Output and exports", chart("line", "Real GDP and export volumes", output, {GDP: "Real GDP", EXPORTS: "Export volumes"}, "number", 1)),
        ],
    }

    # 5. Bank Rate, inflation and the rate after inflation
    rate = millennium.loc["1920":"1938", [BANK_RATE, INFLATION]].copy()
    rate["Real"] = rate[BANK_RATE] - rate[INFLATION]
    debt = millennium.loc["1920":"1938", [DEBT]]
    out["g25-rate"] = {
        "type": "tabs",
        "title": "Bank Rate, inflation and public debt",
        "subtitle": "Bank Rate, average of the calendar year, and consumer price inflation, 1920 to 1938; Bank Rate minus inflation; and public sector debt as a share of GDP",
        "note": [
            "Bank Rate was the rate at which the Bank of England lent to the London money market. The line is the average of each calendar year.",
            "The second tab is Bank Rate minus the change in consumer prices in the same year, a simple measure of what borrowing cost after inflation. When prices fall, it is higher than Bank Rate itself. Bank Rate averaged 4.6% from 1925 to 1930, or 5.8% after inflation, against 2.7% after inflation from 1900 to 1913.",
            "The debt ratio divides public sector debt by the GDP of the year in pounds, so it rises when prices and output in pounds fall, also in a year without new borrowing. GDP in pounds was \u00a34,272 million in 1924 and \u00a34,224 million in 1931.",
        ],
        "source": BOE_SOURCE,
        "tabs": [
            tab("Bank Rate and inflation", chart("line", "Bank Rate and consumer price inflation", rate, {BANK_RATE: "Bank Rate", INFLATION: "Inflation"}, "percent", 4)),
            tab("After inflation", chart("bar", "Bank Rate minus inflation", rate, {"Real": "Bank Rate minus inflation"}, "percent", 4)),
            tab("Public debt", chart("line", "Public sector debt", debt, {DEBT: "Debt as a share of GDP"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: Latvia keeps its peg to the euro, 2007 to 2014
    later = Economics(start_date="2000-01-01", end_date="2014-12-31")
    labour_costs = text(later.get_unit_labour_costs(countries=["Latvia"]))["Latvia"]
    jobless = text(later.get_unemployment_rate(countries=["Latvia"], period="quarterly"))["Latvia"]
    growth = text(later.get_gross_domestic_product_growth(countries=["Latvia"]))["Latvia"]
    # real GDP as an index, from the quarterly growth rates
    real_gdp = (1 + growth).cumprod()
    latvia = pd.DataFrame(
        {
            "Unit labour costs": labour_costs / labour_costs.loc["2008Q3"] * 100,
            "Real GDP": real_gdp / real_gdp.loc["2007Q3"] * 100,
            "Unemployment": jobless,
        }
    ).loc["2005Q1":"2014Q4"]
    out["g25-latvia"] = {
        "type": "tabs",
        "title": "Latvia under its peg to the euro",
        "subtitle": "Unit labour costs, third quarter of 2008 = 100, and real GDP, third quarter of 2007 = 100, quarterly, first quarter of 2005 to fourth quarter of 2014; and the unemployment rate, quarterly",
        "note": [
            "Unit labour costs are the pay bill per unit of output, the measure of what it costs in wages to produce the same goods. Real GDP is built from the OECD's quarterly growth rates.",
            "Each line is set to 100 in its highest quarter before the fall: the third quarter of 2008 for unit labour costs and the third quarter of 2007 for real GDP. Unit labour costs fell 26.2% to the fourth quarter of 2009, and real GDP 23.4% to the third quarter of 2010. Unemployment went from 5.4% at the end of 2007 to 20.6% in the first quarter of 2010.",
            "The lats was pegged at 0.702804 per euro throughout, and Latvia adopted the euro at that rate on 1 January 2014.",
        ],
        "source": OECD_SOURCE,
        "tabs": [
            tab("Labour costs and output", chart("line", "Unit labour costs and real GDP", latvia, {"Unit labour costs": "Unit labour costs", "Real GDP": "Real GDP"}, "number", 1)),
            tab("Unemployment", chart("line", "Unemployment rate", latvia, {"Unemployment": "Unemployment rate"}, "percent", 4, area=True)),
        ],
    }

    # the numbers the text uses
    m = millennium
    uk = unemployment["United Kingdom"]
    us = unemployment["United States"]
    facts = {
        "pound": pound[POUND].round(4).to_dict(),
        "pound to 2025": long_run[POUND].loc[["1938", "1949", "1950", "1967", "1968", "2016", "2024", "2025"]].round(4).to_dict(),
        "pound 2025 vs 1926": long_run.loc["2025", POUND] / m.loc["1926", POUND],
        "pound 1920 vs 1913, 1924 vs 1913, 1932 vs 1930": (m.loc["1920", POUND] / m.loc["1913", POUND] - 1, m.loc["1924", POUND] / m.loc["1913", POUND] - 1, m.loc["1932", POUND] / m.loc["1930", POUND] - 1),
        "pound 1925 vs 1924, 1926 vs 1924": (m.loc["1925", POUND] / m.loc["1924", POUND] - 1, m.loc["1926", POUND] / m.loc["1924", POUND] - 1),
        "eri": basket[ERI].round(1).to_dict(),
        "eri 1926 vs 1924, 1921": (m.loc["1926", ERI] / m.loc["1924", ERI] - 1, m.loc["1926", ERI] / m.loc["1921", ERI] - 1),
        "cpi 1913=100": cpi.round(1).T.to_dict(),
        "gap": gap["gap"].round(4).to_dict(),
        "boe real rate": m.loc["1920":"1931", "Real $/£ exchange rate"].round(1).to_dict(),
        "pay 1924=100": pay.round(1).T.to_dict(),
        "real wages 1924=100": real_wages[REAL_WAGES].round(1).to_dict(),
        "inflation": m.loc["1920":"1938", INFLATION].round(4).to_dict(),
        "years of falling prices from 1926": [y for y in m.loc["1926":"1938"].index if m.loc[y, INFLATION] < 0],
        "unemployment": unemployment.round(4).T.to_dict(),
        "uk min/mean 1925-29, 1925-31; us mean 1925-29": (uk.loc["1925":"1931"].min(), uk.loc["1925":"1931"].idxmin(), uk.loc["1925":"1929"].mean(), uk.loc["1925":"1931"].mean(), us.loc["1925":"1929"].mean()),
        "uk mean 1900-1913": text(economics.get_unemployment_rate(countries=["United Kingdom"], period="yearly")).loc["1900":"1913", "United Kingdom"].mean(),
        "uk max, us max": (uk.max(), uk.idxmax(), us.max(), us.idxmax()),
        "output 1913=100": output.round(1).T.to_dict(),
        "gdp growth 1926, 1924-29, 1932-37": (m.loc["1926", GDP] / m.loc["1925", GDP] - 1, m.loc["1929", GDP] / m.loc["1924", GDP] - 1, m.loc["1937", GDP] / m.loc["1932", GDP] - 1),
        "export volumes 1929 vs 1924, 1926 vs 1925": (m.loc["1929", EXPORTS] / m.loc["1924", EXPORTS] - 1, m.loc["1926", EXPORTS] / m.loc["1925", EXPORTS] - 1),
        "nominal gdp": m.loc["1920":"1938", NOMINAL_GDP].round(0).to_dict(),
        "rate": rate.round(4).T.to_dict(),
        "bank rate end of year": m.loc["1920":"1938", BANK_RATE_END].to_dict(),
        "means 1925-30 rate, inflation, real; 1925-31": (rate.loc["1925":"1930"].mean().round(4).to_dict(), rate.loc["1925":"1931"].mean().round(4).to_dict()),
        "means 1900-1913 rate, inflation": (m.loc["1900":"1913", BANK_RATE].mean(), m.loc["1900":"1913", INFLATION].mean()),
        "means 1933-38": (rate.loc["1933":"1938"].mean().round(4).to_dict()),
        "debt": debt[DEBT].round(4).to_dict(),
        "consols": m.loc["1920":"1938", "Consols / long-term government bond yields"].round(4).to_dict(),
        "share prices": m.loc["1920":"1938", "Share prices"].round(1).to_dict(),
        "latvia": latvia.round(4).T.to_dict(),
        "latvia ulc max/min": (latvia["Unit labour costs"].idxmax(), latvia["Unit labour costs"].max(), latvia["Unit labour costs"].loc["2009Q1":].idxmin(), latvia["Unit labour costs"].loc["2009Q1":].min()),
        "latvia ulc raw peak/trough": (labour_costs.loc["2005Q1":"2014Q4"].idxmax(), labour_costs.loc["2005Q1":"2014Q4"].max(), labour_costs.loc["2009Q1":"2014Q4"].idxmin(), labour_costs.loc["2009Q1":"2014Q4"].min()),
        "latvia gdp max/min": (latvia["Real GDP"].idxmax(), latvia["Real GDP"].max(), latvia["Real GDP"].loc["2008Q1":].idxmin(), latvia["Real GDP"].loc["2008Q1":].min(), latvia["Real GDP"].loc[:"2008Q4"].idxmax(), latvia["Real GDP"].loc[:"2008Q4"].max()),
        "latvia unemployment max/min": (jobless.loc["2005Q1":"2014Q4"].idxmax(), jobless.loc["2005Q1":"2014Q4"].max(), jobless.loc["2005Q1":"2009Q4"].idxmin(), jobless.loc["2005Q1":"2009Q4"].min()),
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
