"""The charts of /articles/korea-imf-crisis-1997.

Writes assets/data/article-charts/korea-imf-crisis-1997.json and nothing else.
Every series (BIS, OECD, World Bank, Global Macro Database) comes through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/korea-imf-crisis-1997.py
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

SLUG = "korea-imf-crisis-1997"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

KOREA = "South Korea"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
OECD_RATE_SOURCE = "OECD, short-term interest rates"
OECD_SHARE_SOURCE = "OECD, share prices"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_GDP_SOURCE = "OECD, quarterly national accounts"
OECD_UNEMPLOYMENT_SOURCE = "OECD, monthly unemployment rates"
WB_RESERVES_SOURCE = "World Bank, total reserves including gold (from the IMF's International Financial Statistics)"
GMD_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"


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
    economics = Economics(start_date="1985-01-01", end_date="2010-12-31")

    rates = text_index(economics.get_exchange_rates(period="daily"))
    # the BIS quotes won per dollar, so a higher number is a weaker won
    won = rates[KOREA].dropna()

    # 1. the won: four years, the months of the fall, and the neighbours
    four_years = won.loc["1996-01-02":"1999-12-30"]
    # the same series up to the end of 2025, for where the won stood three decades later
    long_rates = text_index(Economics(start_date="1996-01-01", end_date="2025-12-31").get_exchange_rates(period="daily"))
    to_2025 = long_rates[KOREA].dropna().loc["1996-01-02":"2025-12-31"]
    the_fall = won.loc["1997-10-01":"1998-03-31"]
    # the dollar value of each currency with 30 June 1997 at 100
    neighbours = (1 / rates[[KOREA, "Thailand", "Indonesia"]]).loc["1997-01-02":"1998-12-31"].dropna(how="all").ffill()
    neighbours = neighbours / neighbours.loc["1997-06-30"] * 100
    out["kr-won"] = {
        "type": "tabs",
        "title": "Won per US dollar",
        "subtitle": "Daily, 2 January 1996 to 30 December 1999, 2 January 1996 to 31 December 2025 and 1 October 1997 to 31 March 1998; and the dollar value of the won, the Thai baht and the Indonesian rupiah, daily, 2 January 1997 to 31 December 1998, 30 June 1997 = 100",
        "note": [
            "The first three tabs show the number of won one dollar buys, so a rising line is a weaker won. The last tab shows the opposite: the dollar value of each currency, which falls when the currency weakens.",
            "The series has one quote per trading day. It was 890.0 on 30 June 1997, 970.0 on 31 October 1997 and 1,960.0 on 23 December 1997, its highest value up to 2025. In December 1997 it moved more than 5% on 13 days, and the largest move came on 29 December, when the won gained 21.9% against the dollar.",
            "Days without a quote in one of the three currencies of the third tab carry the previous quote.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("1996 to 1999", chart("line", "Won per US dollar, daily", four_years.to_frame("won"), {"won": "Won per dollar"}, "number", 1)),
            tab("1996 to 2025", chart("line", "Won per US dollar, daily", to_2025.to_frame("won"), {"won": "Won per dollar"}, "number", 1)),
            tab("October 1997 to March 1998", chart("line", "Won per US dollar, daily", the_fall.to_frame("won"), {"won": "Won per dollar"}, "number", 1)),
            tab("Against the baht and the rupiah", chart("line", "Dollar value of three currencies", neighbours, {KOREA: "Korean won", "Thailand": "Thai baht", "Indonesia": "Indonesian rupiah"}, "number", 1)),
        ],
    }

    # 2. before the fall: the current account, the reserves and the months of imports they covered
    current_account = text_index(economics.get_current_account_balance_to_gdp_ratio(countries=KOREA))[KOREA]
    reserves = text_index(economics.get_foreign_exchange_reserves(countries=KOREA))[KOREA]
    import_cover = text_index(economics.get_reserves_import_cover(countries=KOREA))[KOREA]
    # the source is in millions of dollars
    reserves_dollars = reserves * 1_000_000
    out["kr-reserves"] = {
        "type": "tabs",
        "title": "Current account and reserves of South Korea before the crisis",
        "subtitle": "Current account, share of GDP, yearly, 1990 to 1997; total reserves including gold at the end of each year, US dollars, 1990 to 1997; and those reserves in months of imports, 1990 to 1997",
        "note": [
            "The current account is the country's balance with the rest of the world on trade and income. Below zero is a deficit, which has to be financed with money from abroad.",
            "Total reserves are the foreign currency, gold and the position in the IMF that the authorities hold on the last day of the year. They were $34.2 billion at the end of 1996 and $20.5 billion at the end of 1997, after the IMF payments of December 1997 had arrived.",
            "The figure is one day a year and counts everything the authorities held, so it says nothing about how low the reserves were during December 1997 or how much of them could be used at once.",
        ],
        "source": f"{GMD_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Current account", chart("bar", "Current account", current_account.loc["1990":"1997"].to_frame("ca"), {"ca": "Current account"}, "percent", 4)),
            tab("Reserves", chart("bar", "Total reserves including gold", reserves_dollars.loc["1990":"1997"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
            tab("Months of imports", chart("bar", "Reserves in months of imports", import_cover.loc["1990":"1997"].to_frame("cover"), {"cover": "Months of imports"}, "number", 1)),
        ],
    }

    # 3. the price of the programme: interest rates, share prices and consumer prices
    short_rate = text_index(economics.get_short_term_interest_rate(countries=KOREA, period="monthly"))[KOREA]
    shares = text_index(economics.get_share_prices(countries=KOREA, period="monthly"))[KOREA]
    shares_window = shares.loc["1996-01":"1999-12"]
    shares_window = shares_window / shares.loc["1997-06"] * 100
    index = text_index(economics.get_consumer_price_index(countries=KOREA, period="monthly", oecd_source=True))[KOREA]
    inflation = index.pct_change(12)
    out["kr-rates"] = {
        "type": "tabs",
        "title": "Interest rates, share prices and consumer prices in South Korea",
        "subtitle": "Short-term interest rate, monthly average, January 1996 to December 1999; share prices, monthly, June 1997 = 100; and the change of the consumer price index on the same month a year earlier",
        "note": [
            "The short-term interest rate is the OECD's monthly average of the three-month money market rate. It was 13.8% in October 1997 and 23.1% in January 1998, and a monthly average is lower than the highest rates of single days.",
            "Share prices are the OECD's monthly index of Korean shares, here with June 1997 at 100. The index is in won, so for a foreign holder the loss in dollars was larger.",
        ],
        "source": f"{OECD_RATE_SOURCE}; {OECD_SHARE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("Interest rate", chart("line", "Short-term interest rate", short_rate.loc["1996-01":"1999-12"].to_frame("rate"), {"rate": "Short-term interest rate"}, "percent", 4)),
            tab("Share prices", chart("line", "Share prices", shares_window.to_frame("shares"), {"shares": "Share prices"}, "number", 1)),
            tab("Consumer prices", chart("line", "Consumer prices, change on a year earlier", inflation.loc["1996-01":"1999-12"].to_frame("cpi"), {"cpi": "Consumer prices"}, "percent", 4, area=True)),
        ],
    }

    # 4. the economy: output per quarter and unemployment per month
    growth = text_index(economics.get_gross_domestic_product_growth(countries=KOREA))[KOREA]
    growth_on_year = text_index(economics.get_gross_domestic_product_growth(countries=KOREA, year_over_year=True))[KOREA]
    unemployment = text_index(economics.get_unemployment_rate(countries=KOREA, period="monthly"))[KOREA]
    # real GDP with the third quarter of 1997 at 100, from the quarterly growth rates
    output_level = (1 + growth.loc["1997Q4":"2000Q4"]).cumprod() * 100
    output_level.loc["1997Q3"] = 100.0
    output_level = output_level.sort_index()
    out["kr-economy"] = {
        "type": "tabs",
        "title": "Output and unemployment in South Korea",
        "subtitle": "Real GDP, change on the previous quarter, first quarter of 1995 to fourth quarter of 2000; and the unemployment rate, monthly, January 1995 to December 2000",
        "note": [
            "Growth is the change of real GDP on the quarter before, seasonally adjusted and not annualised. It was -6.7% in the first quarter of 1998.",
            "The unemployment rate is the share of the labour force without work, seasonally adjusted. It was 2.4% in October 1997 and 8.2% in July 1998.",
        ],
        "source": f"{OECD_GDP_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}",
        "tabs": [
            tab("GDP growth", chart("bar", "Real GDP, change on the previous quarter", growth.loc["1995Q1":"2000Q4"].to_frame("growth"), {"growth": "GDP growth"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment.loc["1995-01":"2000-12"].to_frame("u"), {"u": "Unemployment rate"}, "percent", 4, area=True)),
        ],
    }

    # 5. the way out: imports fall, the current account turns and the reserves are rebuilt
    exports = text_index(economics.get_exports(countries=KOREA, usd=True))[KOREA] * 1_000_000
    imports = text_index(economics.get_imports(countries=KOREA, usd=True))[KOREA] * 1_000_000
    trade = pd.DataFrame({"exports": exports, "imports": imports}).loc["1993":"2001"]
    out["kr-recovery"] = {
        "type": "tabs",
        "title": "Trade, current account and reserves of South Korea after the crisis",
        "subtitle": "Exports and imports of goods and services, US dollars, yearly, 1993 to 2001; current account, share of GDP, 1993 to 2001; and total reserves including gold at the end of each year, US dollars, 1993 to 2001",
        "note": [
            "Exports and imports are in dollars of each year. Imports were $166.9 billion in 1997 and $111.8 billion in 1998. Exports in dollars fell as well, from $161.4 billion to $152.2 billion, because the same goods fetched lower dollar prices.",
            "The current account went from a deficit of 1.7% of GDP in 1997 to a surplus of 10.3% in 1998. Part of that jump comes from GDP itself, which was much smaller in dollars in 1998.",
        ],
        "source": f"{GMD_SOURCE}; {WB_RESERVES_SOURCE}",
        "tabs": [
            tab("Exports and imports", chart("line", "Exports and imports of goods and services", trade, {"exports": "Exports", "imports": "Imports"}, "usd", 0)),
            tab("Current account", chart("bar", "Current account", current_account.loc["1993":"2001"].to_frame("ca"), {"ca": "Current account"}, "percent", 4)),
            tab("Reserves", chart("bar", "Total reserves including gold", reserves_dollars.loc["1993":"2001"].to_frame("reserves"), {"reserves": "Reserves"}, "usd", 0)),
        ],
    }

    # 6. then and now: the won after the bankruptcy of Lehman Brothers
    def path(series, last_day, before=60, after=320):
        """The dollar value of the won from `before` trading days before day 0 to `after` days later, day 0 = 100."""
        days = list(series.index)
        position = days.index(last_day)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series((series.loc[last_day] / part * 100).to_numpy(), index=range(-before, after + 1))

    def months_around(series, month, before=12, after=24):
        months = list(series.index)
        position = months.index(month)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    def quarters_around(series, quarter, before=4, after=8):
        quarters = list(series.index)
        position = quarters.index(quarter)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    won_paths = pd.DataFrame({"1997": path(won, "1997-10-31"), "2008": path(won, "2008-09-12")})
    unemployment_paths = pd.DataFrame({"1997": months_around(unemployment, "1997-10"), "2008": months_around(unemployment, "2008-09")})
    growth_paths = pd.DataFrame({"1997": quarters_around(growth, "1997Q3"), "2008": quarters_around(growth, "2008Q3")})
    out["kr-then-now"] = {
        "type": "tabs",
        "title": "The won, unemployment and output of South Korea after 1997 and 2008",
        "subtitle": "Dollar value of the won from 60 trading days before to 320 after 31 October 1997 and 12 September 2008, that day = 100; unemployment rate from 12 months before to 24 months after October 1997 and September 2008; and real GDP, change on the previous quarter, from 4 quarters before to 8 after the third quarter of 1997 and of 2008",
        "note": [
            "Day 0 is Friday 31 October 1997, when a dollar cost 970.0 won, and Friday 12 September 2008, the last trading day before Lehman Brothers filed for bankruptcy, when it cost 1,112.5 won. Day 320 is 8 February 1999 and 14 December 2009.",
            "The line is the dollar value of the won, so 50 means that a won buys half the dollars of day 0. The low is 49.5 on 23 December 1997 and 70.3 on 2 March 2009.",
            "In 1997 the won reached its low after 36 trading days, in 2008 after 118. On day 320 it stood at 82.5 after 1997 and at 96.1 after 2008.",
            "Korea's reserves were $34.2 billion at the end of 1996, $262.5 billion at the end of 2007 and $201.5 billion at the end of 2008. The Bank of Korea cut its policy rate from 5.25% to 2% between October 2008 and February 2009.",
            "Month 24 of the second tab is October 1999 and September 2010. Quarter 8 of the third tab is the third quarter of 1999 and of 2010.",
        ],
        "source": f"{BIS_FX_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}; {OECD_GDP_SOURCE}",
        "tabs": [
            tab("Won", chart("line", "Dollar value of the won", won_paths, {"1997": "From 31 October 1997", "2008": "From 12 September 2008"}, "number", 1, xname="Trading days from day 0")),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment_paths, {"1997": "From October 1997", "2008": "From September 2008"}, "percent", 4, xname="Months from the start")),
            tab("GDP growth", chart("bar", "Real GDP, change on the previous quarter", growth_paths, {"1997": "From the third quarter of 1997", "2008": "From the third quarter of 2008"}, "percent", 4, xname="Quarters from the start")),
        ],
    }

    # the numbers the text uses
    days = list(won.index)
    change = won.pct_change()
    policy = text_index(economics.get_central_bank_policy_rate(period="daily"))[KOREA].dropna()
    real_gdp = text_index(economics.get_gross_domestic_product(countries=KOREA, inflation_adjusted=True))[KOREA]
    w97 = won.loc["1997-07-01":"1998-12-31"]
    w08 = won.loc["2008-01-02":"2009-12-31"]
    facts = {
        "won 2025": (to_2025.iloc[-1], to_2025.index[-1], to_2025.loc["2025-12-01":].mean(), to_2025.loc["1998-07-01":].idxmax(), to_2025.loc["1998-07-01":].max(), to_2025.loc["2010-01-01":].idxmax(), to_2025.loc["2010-01-01":].max(), 1 - won["1997-06-30"] / to_2025.iloc[-1]),
        "won days": {d: round(won[d], 1) for d in ("1996-01-02", "1996-12-31", "1997-06-30", "1997-09-30", "1997-10-31", "1997-11-28", "1997-12-03", "1997-12-04", "1997-12-05", "1997-12-23", "1997-12-24", "1997-12-29", "1997-12-31", "1998-03-31", "1998-06-30", "1998-12-31", "1999-12-30", "2008-09-12", "2008-10-28", "2008-10-29", "2008-10-30", "2008-11-25", "2009-03-02", "2009-12-31") if d in won.index},
        "1997 high": (w97.idxmax(), w97.max()),
        "dollar value lost 31 Oct to 23 Dec, 30 Jun to 23 Dec": (1 - won["1997-10-31"] / won["1997-12-23"], 1 - won["1997-06-30"] / won["1997-12-23"], won["1997-12-23"] / won["1997-10-31"]),
        "trading days 31 Oct to 23 Dec": days.index("1997-12-23") - days.index("1997-10-31"),
        "dollar value 31 Dec 1998 against 30 Jun 1997": 1 - won["1997-06-30"] / won["1998-12-31"],
        "range 1990 to June 1997": (won.loc["1990-01-01":"1997-06-30"].min(), won.loc["1990-01-01":"1997-06-30"].max()),
        "largest daily rises": change.loc["1985":"2010-12-31"].nlargest(5).round(4).to_dict(),
        "largest daily falls": change.loc["1985":"2010-12-31"].nsmallest(3).round(4).to_dict(),
        "december 1997 days above 5%": int((change.loc["1997-12-01":"1997-12-31"].abs() > 0.05).sum()),
        "neighbours low": {c: (neighbours[c].idxmin(), round(neighbours[c].min(), 1)) for c in neighbours},
        "neighbours 31 Oct 1997, 31 Dec 1998": neighbours.loc[["1997-10-31", "1998-12-31"]].round(1).T.to_dict(),
        "current account": current_account.loc["1990":"2001"].round(4).to_dict(),
        "current account avg 1990-96": current_account.loc["1990":"1996"].mean(),
        "reserves $m": reserves.loc["1990":"2001"].round(0).to_dict(),
        "import cover": import_cover.loc["1990":"2001"].round(2).to_dict(),
        "short rate": short_rate.loc["1997-06":"1998-12"].round(4).to_dict(),
        "short rate avg 1996, max": (short_rate.loc["1996-01":"1996-12"].mean(), short_rate.loc["1996":"1999-12"].idxmax(), short_rate.loc["1996":"1999-12"].max(), short_rate.loc["1999-12"]),
        "shares 1997-06=100": shares_window.loc[["1997-06", "1997-10", "1997-12", "1998-06", "1998-09", "1998-12", "1999-06", "1999-07", "1999-12"]].round(1).to_dict(),
        "shares low": (shares_window.idxmin(), shares_window.min()),
        "inflation": inflation.loc[["1997-10", "1997-11", "1997-12", "1998-01", "1998-02", "1998-06", "1998-12", "1999-02", "1999-12"]].round(4).to_dict(),
        "inflation max": (inflation.loc["1996":"1999-12"].idxmax(), inflation.loc["1996":"1999-12"].max()),
        "growth q/q": growth.loc["1996Q1":"2000Q4"].round(4).to_dict(),
        "growth on year": growth_on_year.loc["1997Q1":"1999Q4"].round(4).to_dict(),
        "yearly real growth": real_gdp.pct_change().loc["1990":"2010"].round(4).to_dict(),
        "avg yearly growth 1990-96": real_gdp.pct_change().loc["1990":"1996"].mean(),
        "output level 1997Q3=100": output_level.round(1).to_dict(),
        "unemployment": unemployment.loc["1997-06":"1999-12"].round(4).to_dict(),
        "unemployment avg 1990-01 to 1997-10, max": (unemployment.loc["1990-01":"1997-10"].mean(), unemployment.loc["1990-01":"2010-12"].idxmax(), unemployment.max(), unemployment.loc["2000-12"]),
        "trade $bn": (trade / 1e9).round(1).T.to_dict(),
        "imports 1998/1997, exports 1998/1997": (imports["1998"] / imports["1997"] - 1, exports["1998"] / exports["1997"] - 1),
        "2008 high": (w08.idxmax(), w08.max(), 1 - won["2008-09-12"] / w08.max(), 1 - won["2007-10-31"] / w08.max()),
        "2008 change 29 to 30 Oct": change["2008-10-30"],
        "won paths": won_paths.loc[[-60, 0, 20, 36, 60, 115, 120, 200, 320]].round(1).T.to_dict(),
        "won paths low": (won_paths.idxmin().to_dict(), won_paths.min().round(1).to_dict()),
        "path days": (days[days.index("1997-10-31") - 60], days[days.index("1997-10-31") + 320], days[days.index("2008-09-12") - 60], days[days.index("2008-09-12") + 320]),
        "unemployment paths": unemployment_paths.loc[[-12, 0, 3, 6, 9, 12, 18, 24]].round(4).T.to_dict(),
        "unemployment paths max": (unemployment_paths.idxmax().to_dict(), unemployment_paths.max().to_dict()),
        "growth paths": growth_paths.round(4).T.to_dict(),
        "reserves 2006-2010 $m": reserves.loc["2006":"2010"].round(0).to_dict(),
        "import cover 2006-2010": import_cover.loc["2006":"2010"].round(2).to_dict(),
        "current account 2006-2010": current_account.loc["2006":"2010"].round(4).to_dict(),
        "policy changes 2008-2009": policy.loc["2008-01-01":"2009-12-31"][policy.loc["2008-01-01":"2009-12-31"].diff() != 0].to_dict(),
        "short rate 2008-09": short_rate.loc[["2008-09", "2008-10", "2008-12", "2009-03", "2009-12"]].round(4).to_dict(),
        "counts": (len(won), len(unemployment), len(growth)),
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
