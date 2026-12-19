"""The charts of /articles/great-inflation-1970s.

Writes assets/data/article-charts/great-inflation-1970s.json and nothing else.
The OECD, BIS, Global Macro Database and Shiller series all come through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/great-inflation-1970s.py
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

SLUG = "great-inflation-1970s"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

G7 = ["United States", "United Kingdom", "Germany", "Japan", "France", "Italy", "Canada"]

BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
WAVE_MARKERS = [{"x": "1973-10", "label": "Oil embargo"}]
REAL_MARKERS = [{"x": "1971-08", "label": "Gold link ends"}, {"x": "1979-10", "label": "Volcker shift"}]
SHILLER_SOURCE = "Robert Shiller, US stock market data (Irrational Exuberance)"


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
    economics = Economics(start_date="1950-01-01", end_date="1995-12-31")

    # 1. the three waves: the twelve-month change of the monthly consumer price index
    index = text_index(economics.get_consumer_price_index(countries=G7, period="monthly", oecd_source=True))
    inflation = index.pct_change(12)
    waves = inflation.loc["1960-01":"1985-12"]
    # the same US series up to December 2025, for where it stands
    recent = text_index(Economics(start_date="1950-01-01", end_date="2025-12-31").get_consumer_price_index(countries=["United States"], period="monthly", oecd_source=True))
    since_1960 = recent.pct_change(12).loc["1960-01":"2025-12"]
    out["gi-waves"] = {
        "type": "tabs",
        "title": "Consumer price inflation",
        "subtitle": "Change of the consumer price index on the same month a year earlier, January 1960 to December 1985; United States, the United Kingdom, Japan and Germany, and the United States to December 2025",
        "note": [
            "Each line is the change of the OECD's monthly consumer price index over twelve months. The highs of the United States are 6.2% in December 1969, 12.3% in December 1974 and 14.8% in March 1980. The lows in between are 2.7% in June 1972 and 4.9% in December 1976.",
            "After 1985 US inflation was highest at 9.1% in June 2022, and in December 2025 it was 2.7%. October 2025 has no reading in the OECD series.",
            "Germany is West Germany.",
        ],
        "source": OECD_CPI_SOURCE,
        "tabs": [
            tab("United States", chart("line", "Consumer prices, change on a year earlier", waves, {"United States": "United States"}, "percent", 4, area=True, markers=WAVE_MARKERS)),
            tab("Three other countries", chart("line", "Consumer prices, change on a year earlier", waves, {"United Kingdom": "United Kingdom", "Japan": "Japan", "Germany": "Germany"}, "percent", 4, markers=WAVE_MARKERS)),
            tab("United States, 1960 to 2025", chart("line", "Consumer prices, change on a year earlier", since_1960, {"United States": "United States"}, "percent", 4, area=True, markers=WAVE_MARKERS)),
        ],
    }

    # 2. the price level in the seven countries, and the average yearly rise in three periods
    level = index.loc["1965-01":"1982-12"]
    level = level / level.iloc[0] * 100
    yearly_index = index.groupby(index.index.str[:4]).mean()

    def yearly_rise(first, last):
        return (yearly_index.loc[last] / yearly_index.loc[first]) ** (1 / (int(last) - int(first))) - 1

    periods = pd.DataFrame({"before": yearly_rise("1955", "1965"), "during": yearly_rise("1965", "1982"), "after": yearly_rise("1982", "1995")})
    periods = periods.sort_values("during", ascending=False)
    out["gi-prices"] = {
        "type": "tabs",
        "title": "Consumer prices in the seven largest market economies",
        "subtitle": "Consumer price index, January 1965 = 100, monthly to December 1982; and the average yearly rise in consumer prices over 1955 to 1965, 1965 to 1982 and 1982 to 1995",
        "note": [
            "The index is the OECD's monthly consumer price index with January 1965 at 100. In December 1982 it stood at 313 in the United States, 570 in the United Kingdom, 630 in Italy and 214 in Germany.",
            "The average yearly rise is the compound growth rate between the yearly averages of the index, so 1965 to 1982 covers 17 years of price changes. Germany is West Germany.",
        ],
        "source": OECD_CPI_SOURCE,
        "tabs": [
            tab("Price level", chart("line", "Consumer price index, January 1965 = 100", level, {"United Kingdom": "United Kingdom", "United States": "United States", "Germany": "Germany"}, "number", 1)),
            tab("Seven countries, three periods", chart("bar", "Average yearly rise in consumer prices", periods, {"before": "1955 to 1965", "during": "1965 to 1982", "after": "1982 to 1995"}, "percent", 4)),
        ],
    }

    # 3. the policy rate after inflation
    policy_rates = text_index(economics.get_central_bank_policy_rate(period="daily"))[G7]
    policy_monthly = policy_rates.groupby(policy_rates.index.str[:7]).mean()
    real = policy_monthly - inflation
    real_window = real.loc["1960-01":"1989-12"]
    spans = {"1965 to 1972": ("1965-01", "1972-12"), "1973 to September 1979": ("1973-01", "1979-09"), "1983 to 1989": ("1983-01", "1989-12")}
    real_periods = pd.DataFrame({name: real.loc[first:last].mean() for name, (first, last) in spans.items()})
    real_periods = real_periods.sort_values("1973 to September 1979")
    out["gi-real"] = {
        "type": "tabs",
        "title": "Central bank policy rate after inflation",
        "subtitle": "Monthly average policy rate minus consumer price inflation over the previous twelve months, January 1960 to December 1989; and its average in the seven largest market economies over three periods",
        "note": [
            "The real rate here is the central bank's policy rate of a month minus the rise in consumer prices over the twelve months before. It looks back: a lender cares about the inflation still to come.",
            "The policy rate is the one the Bank for International Settlements records for each central bank: the effective federal funds rate for the United States, Bank Rate and later the Minimum Lending Rate for the United Kingdom, and official discount or lending rates for the others. Market rates could differ from an official rate, in Italy and Japan in particular.",
            "From January 1973 to September 1979 the real rate was below zero in 48 of 81 months in the United States and in 81 of 81 in Italy.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Three countries, monthly", chart("line", "Policy rate minus inflation", real_window, {"United States": "United States", "United Kingdom": "United Kingdom", "Germany": "Germany"}, "percent", 4, markers=REAL_MARKERS)),
            tab("Seven countries, three periods", chart("bar", "Average policy rate minus inflation", real_periods, {name: name for name in spans}, "percent", 4)),
        ],
    }

    # 4. unemployment next to inflation, and the misery index
    countries = ["United States", "United Kingdom", "Germany"]
    unemployment = text_index(economics.get_unemployment_rate(countries=G7, period="yearly"))
    yearly = text_index(economics.get_inflation_rate(countries=G7, period="yearly"))
    misery = text_index(economics.get_misery_index(countries=G7))
    both = pd.DataFrame({"unemployment": unemployment["United States"], "inflation": yearly["United States"]}).loc["1960":"1990"]
    misery_window = misery.loc["1960":"1990"]
    out["gi-misery"] = {
        "type": "tabs",
        "title": "Unemployment and inflation",
        "subtitle": "Unemployment rate and consumer price inflation in the United States, yearly, 1960 to 1990; and the misery index, the sum of the two, for the United States, the United Kingdom and Germany",
        "note": [
            "The misery index adds the unemployment rate of a year to its inflation rate. Arthur Okun proposed it as one number for the two things economic policy tries to keep low. It weighs a point of unemployment the same as a point of inflation, which is a choice and not a finding.",
            "Unemployment in the United States averaged 4.8% from 1960 to 1969 and 6.7% from 1970 to 1982. Inflation averaged 2.3% and 7.8%.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("United States", chart("line", "Unemployment rate and inflation", both, {"unemployment": "Unemployment rate", "inflation": "Inflation"}, "percent", 4)),
            tab("Misery index", chart("line", "Misery index", misery_window, {name: name for name in countries}, "percent", 4)),
        ],
    }

    # 5. what it did to shares and bonds
    shiller = text_index(economics.get_shiller_stock_market_data())
    shares = shiller.loc["1965-01":"1985-12", ["Price", "Real Price", "Real Total Return Price"]]
    shares = shares / shares.loc["1968-12"] * 100
    consumer_prices = shiller["Consumer Price Index"]
    bond_yield = shiller["Long Interest Rate"]
    next_ten_years = (consumer_prices.shift(-120) / consumer_prices) ** (1 / 10) - 1
    bonds = pd.DataFrame({"yield": bond_yield, "inflation": next_ten_years}).loc["1955-01":"1985-12"]
    bonds["real"] = bonds["yield"] - bonds["inflation"]
    out["gi-investors"] = {
        "type": "tabs",
        "title": "US shares and bonds after inflation",
        "subtitle": "S&P Composite index in dollars and after consumer prices, December 1968 = 100, monthly, January 1965 to December 1985; and the 10-year government bond yield in the month of purchase next to the yearly inflation of the ten years that followed, January 1955 to December 1985",
        "note": [
            "The real index is the S&P Composite divided by US consumer prices, without dividends. Its high is December 1968 and its low July 1982, 62.6% lower. With dividends reinvested the real loss between those two months is 34.1%.",
            "The second tab sets the yield on a 10-year government bond in each month against the average yearly rise in consumer prices over the 120 months after it. Where the inflation line is above the yield, a buyer who held the bond to the end was paid less than prices rose. That holds for 123 of the 126 months of purchase from January 1964 to June 1974.",
        ],
        "source": SHILLER_SOURCE,
        "tabs": [
            tab("Shares", chart("line", "S&P Composite, December 1968 = 100", shares, {"Price": "In dollars", "Real Price": "After inflation"}, "number", 1)),
            tab("Bonds", chart("line", "10-year yield at purchase and inflation over the next ten years", bonds, {"yield": "10-year yield at purchase", "inflation": "Inflation over the next ten years"}, "percent", 4)),
        ],
    }

    # 6. then and now: Turkey from 2019 to 2024
    later = Economics(start_date="2015-01-01", end_date="2024-12-31")
    index_later = text_index(later.get_consumer_price_index(countries=["Turkey"], period="monthly", oecd_source=True))["Turkey"]
    inflation_later = index_later.pct_change(12)
    policy_later = text_index(later.get_central_bank_policy_rate(period="daily"))["Turkey"].dropna()
    policy_later_monthly = policy_later.groupby(policy_later.index.str[:7]).mean()
    lira = text_index(later.get_exchange_rates(period="daily"))["Turkey"].dropna()
    lira_monthly = lira.groupby(lira.index.str[:7]).mean()
    turkey = pd.DataFrame({"inflation": inflation_later, "policy": policy_later_monthly, "lira": lira_monthly}).loc["2019-01":"2024-12"]
    turkey["real"] = turkey["policy"] - turkey["inflation"]
    out["gi-then-now"] = {
        "type": "tabs",
        "title": "Inflation and the policy rate in Turkey",
        "subtitle": "Consumer price inflation on a year earlier and the central bank's one-week repo rate, monthly, January 2019 to December 2024; the policy rate minus inflation; and Turkish lira per US dollar, monthly average",
        "note": [
            "Inflation is the change of the OECD's monthly consumer price index for Turkey over twelve months, with a high of 85.5% in October 2022. The policy rate is the monthly average of the one-week repo rate in the daily series of the Bank for International Settlements.",
            "The central bank lowered the rate from 19% to 8.5% between 23 September 2021 and 23 February 2023, and raised it from 8.5% to 50% between 22 June 2023 and 21 March 2024. The dates in the daily series are the first day a new rate applied, a day after each decision.",
            "The real rate is the policy rate of a month minus the rise in consumer prices over the twelve months before. All three tabs end in December 2024.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {BIS_RATE_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Inflation and policy rate", chart("line", "Consumer price inflation and the policy rate", turkey, {"inflation": "Inflation", "policy": "Policy rate"}, "percent", 4)),
            tab("Real policy rate", chart("line", "Policy rate minus inflation", turkey, {"real": "Real policy rate"}, "percent", 4, area=True)),
            tab("Lira per dollar", chart("line", "Turkish lira per US dollar", turkey, {"lira": "Lira per US dollar"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    us = inflation["United States"]
    funds = policy_monthly["United States"]
    real_us = real["United States"]
    negative = bonds["real"][bonds["real"] < 0]
    real_price = shiller["Real Price"]
    real_return = shiller["Real Total Return Price"]
    above_peak = real_price.loc["1969-01":][real_price.loc["1969-01":] > real_price["1968-12"]]
    turkey_changes = policy_later.loc["2020-12-01":][policy_later.loc["2020-12-01":].diff() != 0]
    facts = {
        "us inflation months": {d: round(us[d], 4) for d in ("1964-12", "1965-01", "1965-12", "1966-10", "1967-10", "1969-12", "1972-06", "1973-09", "1973-10", "1974-12", "1976-12", "1978-12", "1979-09", "1980-03", "1982-12", "1983-07", "1985-12")},
        "us average 1960-64": us.loc["1960-01":"1964-12"].mean(),
        "us highs": [(us.loc[a:b].idxmax(), round(us.loc[a:b].max(), 4)) for a, b in (("1965-01", "1967-12"), ("1968-01", "1972-06"), ("1972-06", "1976-12"), ("1976-12", "1985-12"))],
        "us lows": [(us.loc[a:b].idxmin(), round(us.loc[a:b].min(), 4)) for a, b in (("1960-01", "1965-12"), ("1966-10", "1968-12"), ("1969-12", "1973-06"), ("1974-12", "1978-06"), ("1980-03", "1985-12"))],
        "country highs": {c: (inflation[c].loc["1960-01":"1985-12"].idxmax(), round(inflation[c].loc["1960-01":"1985-12"].max(), 4)) for c in G7},
        "months above 10% 1965-82": {c: int((inflation[c].loc["1965-01":"1982-12"] > 0.10).sum()) for c in G7},
        "months above 5% 1965-82 (of 216)": {c: int((inflation[c].loc["1965-01":"1982-12"] > 0.05).sum()) for c in G7},
        "first month above 5% from 1965": {c: inflation[c].loc["1965-01":"1990-12"][inflation[c].loc["1965-01":"1990-12"] > 0.05].index[0] for c in G7},
        "level Dec 1982 (Jan 1965 = 100)": level.iloc[-1].round(1).to_dict(),
        "level Sep 1973": level.loc["1973-09"].round(1).to_dict(),
        "periods": periods.round(4).T.to_dict(),
        "us share of 1965-82 rise before Oct 1973": (np.log(index.loc["1973-09", "United States"] / index.loc["1965-01", "United States"]) / np.log(index.loc["1982-12", "United States"] / index.loc["1965-01", "United States"])),
        "inflation Sep 1973": inflation.loc["1973-09"].round(4).to_dict(),
        "inflation Jan 1965": inflation.loc["1965-01"].round(4).to_dict(),
        "real periods": real_periods.round(4).T.to_dict(),
        "real 1960-64": real.loc["1960-01":"1964-12"].mean().round(4).to_dict(),
        "real negative months 1973-01..1979-09 (of 81)": (real.loc["1973-01":"1979-09"] < 0).sum().to_dict(),
        "real negative months 1965-72 (of 96)": (real.loc["1965-01":"1972-12"] < 0).sum().to_dict(),
        "real negative months 1983-89 (of 84)": (real.loc["1983-01":"1989-12"] < 0).sum().to_dict(),
        "real lows 1970-80": {c: (real[c].loc["1970-01":"1980-12"].idxmin(), round(real[c].loc["1970-01":"1980-12"].min(), 4)) for c in G7},
        "us funds / inflation / real": {d: (round(funds[d], 4), round(us[d], 4), round(real_us[d], 4)) for d in ("1965-01", "1969-12", "1972-06", "1974-07", "1974-12", "1975-02", "1976-12", "1979-09", "1980-03", "1981-06")},
        "us funds high 1974 and low 1975-77": (funds.loc["1973-01":"1974-12"].idxmax(), funds.loc["1973-01":"1974-12"].max(), funds.loc["1975-01":"1977-12"].idxmin(), funds.loc["1975-01":"1977-12"].min()),
        "uk bank rate / inflation / real 1975-08": (policy_monthly.loc["1975-08", "United Kingdom"], inflation.loc["1975-08", "United Kingdom"], real.loc["1975-08", "United Kingdom"]),
        "unemployment / inflation averages": {f"{a}-{b}": ((unemployment.loc[a:b, countries].mean()).round(4).to_dict(), (yearly.loc[a:b, countries].mean()).round(4).to_dict()) for a, b in (("1960", "1969"), ("1970", "1982"), ("1983", "1990"))},
        "us unemployment / inflation by year": both.round(4).T.to_dict(),
        "misery": misery_window[countries].round(4).T.to_dict(),
        "misery highs": {c: (misery_window[c].idxmax(), round(misery_window[c].max(), 4)) for c in countries},
        "misery 1960-69 average": misery.loc["1960":"1969", countries].mean().round(4).to_dict(),
        "shares": {d: shares.loc[d].round(1).to_dict() for d in ("1965-01", "1966-01", "1968-12", "1973-01", "1974-12", "1982-07", "1982-12", "1985-12")},
        "shares real low": (shares["Real Price"].idxmin(), shares["Real Price"].min(), shares["Real Price"].min() / 100 - 1),
        "shares in dollars, Dec 1968 to Jul 1982": shiller.loc["1982-07", "Price"] / shiller.loc["1968-12", "Price"] - 1,
        "shares real total return, Dec 1968 to Jul 1982": real_return["1982-07"] / real_return["1968-12"] - 1,
        "consumer prices, Dec 1968 to Jul 1982": consumer_prices["1982-07"] / consumer_prices["1968-12"] - 1,
        "real price back above Dec 1968": above_peak.index[0],
        "earnings and P/E": shiller.loc[["1968-12", "1982-07"], ["Earnings", "Real Earnings", "P/E", "CAPE"]].round(2).T.to_dict(),
        "bonds": {d: bonds.loc[d].round(4).to_dict() for d in ("1955-01", "1960-01", "1965-01", "1968-12", "1971-11", "1972-01", "1973-01", "1975-01", "1979-10", "1981-09", "1982-01", "1985-12")},
        "bonds negative": (len(negative), negative.index[0], negative.index[-1], bonds["real"].idxmin(), bonds["real"].min(), list(bonds.loc["1964-01":"1974-06"][bonds.loc["1964-01":"1974-06", "real"] >= 0].index)),
        "bond yield high": (bonds["yield"].idxmax(), bonds["yield"].max(), bonds["real"].idxmax(), bonds["real"].max()),
        "turkey": turkey.round(4).T.to_dict(),
        "turkey inflation high": (turkey["inflation"].idxmax(), turkey["inflation"].max()),
        "turkey real low and first positive after": (turkey["real"].idxmin(), turkey["real"].min(), turkey.loc["2022-01":][turkey.loc["2022-01":, "real"] > 0].index[0], int((turkey.loc["2021-08":"2024-08", "real"] < 0).sum())),
        "turkey policy changes": turkey_changes.to_dict(),
        "lira days": {d: round(lira[d], 4) for d in ("2021-09-22", "2021-12-20", "2022-12-30", "2023-06-21", "2024-12-31") if d in lira.index},
        "lira change 2021-09-22 to 2024-12-31": lira["2024-12-31"] / lira["2021-09-22"],
        "counts": (len(waves), len(level), len(real_window), len(bonds), len(turkey)),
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
