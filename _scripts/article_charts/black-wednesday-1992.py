"""The charts of /articles/black-wednesday-1992.

Writes assets/data/article-charts/black-wednesday-1992.json and nothing else.
Every series (BIS, OECD, Bank of England) comes through the Finance Toolkit without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/black-wednesday-1992.py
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

SLUG = "black-wednesday-1992"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BOE_SOURCE = "Bank of England, A millennium of macroeconomic data (v3.1)"
BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_UNEMPLOYMENT_SOURCE = "OECD, monthly unemployment rates"

# the fixed conversion rates of 1 January 1999, in which the BIS gives the older currencies
MARKS_PER_EURO = 1.95583
FRANCS_PER_EURO = 6.55957
LIRE_PER_EURO = 1936.27
PESETAS_PER_EURO = 166.386

CENTRAL_RATE = 2.95
LOWER_LIMIT = 2.7780
ENTRY = "1990-10-08"
LAST_DAY = "1992-09-16"
FRANC_LAST_DAY = "1993-07-30"

GROWTH = "Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"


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


def path(series, day, before, after, rebase=True) -> pd.Series:
    """A daily series from `before` trading days before a day to `after` days after it, that day = 100."""
    days = list(series.index)
    position = days.index(day)
    part = series.iloc[position - before : position + after + 1]
    if rebase:
        part = part / series.loc[day] * 100
    return pd.Series(part.to_numpy(), index=range(-before, after + 1))


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1985-01-01", end_date="1997-12-31")

    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    # the BIS quotes each currency per dollar, and the currencies that joined the euro in euros
    marks_per_dollar = rates["Germany"] * MARKS_PER_EURO
    pound = (marks_per_dollar / rates["United Kingdom"]).dropna()
    franc = (marks_per_dollar / (rates["France"] * FRANCS_PER_EURO) * 100).dropna()
    lira = (marks_per_dollar / (rates["Italy"] * LIRE_PER_EURO) * 1000).dropna()
    peseta = (marks_per_dollar / (rates["Spain"] * PESETAS_PER_EURO) * 100).dropna()
    dollars = (1 / rates["United Kingdom"]).dropna()

    # 1. the pound in D-marks, with the central rate and the lower limit while it was in the mechanism
    window = pound.loc["1990-01-02":"1993-12-31"].to_frame("pound")
    in_erm = (window.index >= ENTRY) & (window.index <= LAST_DAY)
    window["central"] = np.where(in_erm, CENTRAL_RATE, np.nan)
    window["limit"] = np.where(in_erm, LOWER_LIMIT, np.nan)
    around = window.loc["1992-07-01":"1992-10-30"]
    others = pd.DataFrame({"pound": pound, "lira": lira, "peseta": peseta, "franc": franc}).loc["1992-07-01":"1992-12-31"].dropna()
    others = others / others.loc["1992-09-11"] * 100
    # where it stands: the same rate at the end of each month to December 2025, the euro at its D-mark conversion rate from 1999
    recent = Economics(start_date="1990-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    recent.index = recent.index.astype(str)
    pound_to_2025 = (recent["Germany"] * MARKS_PER_EURO / recent["United Kingdom"]).dropna()
    pound_to_2025 = pound_to_2025.groupby(pound_to_2025.index.str[:7]).last().loc["1990-01":"2025-12"]
    long_run = pound_to_2025.to_frame("pound")
    long_run["central"] = CENTRAL_RATE
    out["bw-pound"] = {
        "type": "tabs",
        "title": "The pound in D-marks",
        "subtitle": "D-marks per pound, daily, 2 January 1990 to 31 December 1993, at the end of each month, January 1990 to December 2025, and daily, 1 July to 30 October 1992; and the pound, the lira, the peseta and the French franc in D-marks, daily, 1 July to 31 December 1992, 11 September 1992 = 100",
        "note": [
            "The rate is the number of D-marks one pound buys, so a falling line is a weaker pound. It is the dollar rate of the pound multiplied by D-marks per dollar. The Bank for International Settlements gives the D-mark, the franc, the lira and the peseta before 1999 in euros at their fixed conversion rates.",
            "The pound was in the Exchange Rate Mechanism from 8 October 1990 to 16 September 1992, with a central rate of 2.95 D-marks and a lower limit of 2.7780. The source has one rate a day, 2.7781 on 16 September 1992, and not the lowest rate at which the pound traded on a day.",
            "From 1999 the D-mark was replaced by the euro at 1.95583 D-marks, so the longer series is the euro rate of the pound times 1.95583, at the end of each month. In December 2025 that was 2.24 D-marks, or 1.15 euros.",
            "In the last tab 11 September 1992 is the last trading day before the lira was devalued by 7%.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("1990 to 1993", chart("line", "D-marks per pound", window, {"pound": "Pound", "central": "Central rate", "limit": "Lower limit"}, "ratio", 4)),
            tab("1990 to 2025", chart("line", "D-marks per pound", long_run, {"pound": "Pound", "central": "Old central rate"}, "ratio", 4)),
            tab("July to October 1992", chart("line", "D-marks per pound", around, {"pound": "Pound", "central": "Central rate", "limit": "Lower limit"}, "ratio", 4)),
            tab("Other currencies", chart("line", "Four currencies in D-marks", others, {"pound": "Pound", "lira": "Lira", "peseta": "Peseta", "franc": "French franc"}, "number", 1)),
        ],
    }

    # 2. the policy rates of the United Kingdom and Germany, and the gap between them
    policy_rates = economics.get_central_bank_policy_rate(period="daily")
    policy_rates.index = policy_rates.index.astype(str)
    policy = policy_rates[["United Kingdom", "Germany", "France", "Sweden"]].ffill()
    two = policy.loc["1989-01-02":"1993-12-31", ["United Kingdom", "Germany"]]
    # weekends carry the rate of the Friday, so keep the days on which the exchange rate was quoted
    two = two.loc[two.index.isin(pound.index)]
    gap = ((two["United Kingdom"] - two["Germany"]) * 100).to_frame("gap")
    out["bw-rates"] = {
        "type": "tabs",
        "title": "Policy rates of the United Kingdom and Germany",
        "subtitle": "Policy rates of the Bank of England and the Bundesbank, daily, 2 January 1989 to 31 December 1993; and the British rate minus the German rate in percentage points",
        "note": [
            "The British series is the rate at which the Bank of England dealt with the London money market, which stood 0.12 percentage points below the base rate of the banks: 14.88% for a base rate of 15% and 9.88% for one of 10%. The German series is the Bundesbank's rate on its repurchase operations with banks.",
            "The Minimum Lending Rate of 12% that was announced at 11.00 am on 16 September 1992 and the 15% announced for the next day are not in the series. The first was withdrawn the next morning and the second never took effect, so the series stays at 9.88% until the cut of 22 September.",
        ],
        "source": BIS_RATE_SOURCE,
        "tabs": [
            tab("Policy rates", chart("line", "Policy rates", two, {"United Kingdom": "United Kingdom", "Germany": "Germany"}, "percent", 4)),
            tab("Gap", chart("line", "British rate minus German rate, percentage points", gap, {"gap": "Gap"}, "ratio", 2, area=True)),
        ],
    }

    # 3. the policy rate against inflation, and unemployment
    index = economics.get_consumer_price_index(countries=["United Kingdom", "France"], period="monthly", oecd_source=True)
    index.index = index.index.astype(str)
    inflation = index.pct_change(12)
    month_end_rate = policy["United Kingdom"].groupby(policy.index.str[:7]).last()
    squeeze = pd.DataFrame({"rate": month_end_rate, "inflation": inflation["United Kingdom"]}).loc["1989-01":"1996-12"]
    squeeze["real"] = squeeze["rate"] - squeeze["inflation"]
    unemployment = economics.get_unemployment_rate(countries=["United Kingdom", "France"], period="monthly")
    unemployment.index = unemployment.index.astype(str)
    before = squeeze.loc["1989-01":"1992-09"]
    out["bw-squeeze"] = {
        "type": "tabs",
        "title": "Policy rate, inflation and unemployment in the United Kingdom",
        "subtitle": "Policy rate at the end of each month and consumer price inflation on a year earlier; the policy rate minus inflation; and the unemployment rate, all monthly, January 1989 to September 1992",
        "note": [
            "Inflation is the change of the OECD's monthly consumer price index for the United Kingdom on the same month a year earlier. The real rate is the policy rate at the end of the month minus that inflation, which looks back over the past year and is not what borrowers expected for the next one.",
            "The unemployment rate is the seasonally adjusted share of the labour force without work, on the survey definition that the OECD uses to compare countries. The count of people claiming benefit, which was the figure in the news in 1992, follows another definition.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}",
        "tabs": [
            tab("Rate and inflation", chart("line", "Policy rate and inflation", before, {"rate": "Policy rate", "inflation": "Inflation"}, "percent", 4)),
            tab("Real rate", chart("line", "Policy rate minus inflation", before, {"real": "Real policy rate"}, "percent", 4, area=True)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment.loc["1989-01":"1992-09"], {"United Kingdom": "United Kingdom"}, "percent", 4, area=True)),
        ],
    }

    # 4. after the exit: the rate, inflation, growth and unemployment to 1996
    millennium = economics.get_millennium_of_macroeconomic_data()
    millennium.index = millennium.index.astype(str)
    growth = millennium.loc["1988":"1996", [GROWTH]]
    after = squeeze.loc["1992-01":"1996-12"]
    out["bw-after"] = {
        "type": "tabs",
        "title": "The United Kingdom after leaving the Exchange Rate Mechanism",
        "subtitle": "Policy rate at the end of each month and consumer price inflation on a year earlier, January 1992 to December 1996; real GDP growth, yearly, 1988 to 1996; and the unemployment rate, monthly, January 1992 to December 1996",
        "note": [
            "The pound left the mechanism on 16 September 1992. Inflation is the change of the OECD's monthly consumer price index on a year earlier, and the policy rate is the Bank of England's dealing rate at the end of the month.",
            "Growth is the yearly change of real GDP at market prices in the Bank of England's dataset.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}; {BOE_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}",
        "tabs": [
            tab("Rate and inflation", chart("line", "Policy rate and inflation", after, {"rate": "Policy rate", "inflation": "Inflation"}, "percent", 4)),
            tab("Growth", chart("bar", "Real GDP growth", growth, {GROWTH: "Real GDP growth"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate", unemployment.loc["1992-01":"1996-12"], {"United Kingdom": "United Kingdom"}, "percent", 4, area=True)),
        ],
    }

    # 5. then and now: the French franc and the wide bands of 2 August 1993
    falls = pd.DataFrame({"pound": path(pound, LAST_DAY, 60, 360), "franc": path(franc, FRANC_LAST_DAY, 60, 360)})
    french_rates = policy.loc["1992-01-02":"1994-12-30", ["France", "Germany", "United Kingdom"]]
    french_rates = french_rates.loc[french_rates.index.isin(pound.index)]
    jobs = unemployment.loc["1992-01":"1994-12", ["France", "United Kingdom"]]
    out["bw-franc"] = {
        "type": "tabs",
        "title": "The pound after September 1992 and the French franc after July 1993",
        "subtitle": "The pound in D-marks around 16 September 1992 and the franc in D-marks around 30 July 1993, from 60 trading days before to 360 after, that day = 100; policy rates of France, Germany and the United Kingdom, daily, 2 January 1992 to 30 December 1994; and unemployment rates, monthly, January 1992 to December 1994",
        "note": [
            "Day 0 is the last day of the old arrangement: Wednesday 16 September 1992 for the pound and Friday 30 July 1993 for the franc, the last trading day before the bands of the mechanism were widened to 15% on either side. Day 360 is 10 February 1994 for the pound and 22 December 1994 for the franc.",
            "The French series is the Banque de France's intervention rate, the lower of its two official rates. The higher rate, at which it lent to banks for five to ten days, was raised in July 1993 and is not in the series.",
        ],
        "source": f"{BIS_FX_SOURCE}; {BIS_RATE_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}",
        "tabs": [
            tab("Pound and franc", chart("line", "The pound and the franc in D-marks", falls, {"pound": "Pound from 16 September 1992", "franc": "Franc from 30 July 1993"}, "number", 1, xname="Trading days from the last day of the old arrangement")),
            tab("Policy rates", chart("line", "Policy rates", french_rates, {"France": "France", "Germany": "Germany", "United Kingdom": "United Kingdom"}, "percent", 4)),
            tab("Unemployment", chart("line", "Unemployment rate", jobs, {"France": "France", "United Kingdom": "United Kingdom"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    erm = pound.loc[ENTRY:LAST_DAY]
    post = pound.loc[LAST_DAY:"1993-12-31"]
    uk = policy["United Kingdom"]
    de = policy["Germany"]
    fr_post = franc.loc[FRANC_LAST_DAY:"1994-12-30"]
    days = list(pound.index)
    fdays = list(franc.index)
    reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
    reserves.index = reserves.index.astype(str)
    change = pound.pct_change()
    facts = {
        "pound days": {d: round(pound[d], 4) for d in ("1990-10-05", ENTRY, "1992-06-02", "1992-06-03", "1992-08-26", "1992-09-02", "1992-09-03", "1992-09-04", "1992-09-11", "1992-09-14", "1992-09-15", LAST_DAY, "1992-09-17", "1992-09-18", "1992-09-30", "1992-10-05", "1992-12-31", "1993-02-24", "1993-12-31")},
        "erm days": len(erm),
        "erm range": (erm.max(), erm.idxmax(), erm.min(), erm.idxmin(), erm.mean()),
        "erm days below 2.80": int((erm < 2.80).sum()),
        "first day below 2.80": erm[erm < 2.80].index[0],
        "erm 1992 max": (erm.loc["1992-01-01":].max(), erm.loc["1992-01-01":].idxmax()),
        "limit vs central": LOWER_LIMIT / CENTRAL_RATE - 1,
        "fall 17 Sep": change["1992-09-17"],
        "largest daily falls 1990-93": change.loc["1990-01-02":"1993-12-31"].nsmallest(4).round(4).to_dict(),
        "post low": (post.idxmin(), post.min(), post.min() / pound[LAST_DAY] - 1, post.min() / CENTRAL_RATE - 1),
        "end 1992 vs last day": pound["1992-12-31"] / pound[LAST_DAY] - 1,
        "end 1993 vs last day, vs central": (pound["1993-12-31"] / pound[LAST_DAY] - 1, pound["1993-12-31"] / CENTRAL_RATE - 1),
        "where it stands": (pound_to_2025["2025-12"], pound_to_2025["2025-12"] / MARKS_PER_EURO, pound_to_2025["2025-12"] / CENTRAL_RATE - 1, pound_to_2025.loc["1992-10":][pound_to_2025.loc["1992-10":] >= CENTRAL_RATE].index[0], pound_to_2025.idxmax(), pound_to_2025.max(), pound_to_2025.idxmin(), pound_to_2025.min()),
        "dollars": {d: round(dollars[d], 4) for d in ("1992-09-02", "1992-09-08", LAST_DAY, "1992-09-17", "1992-12-31", "1993-02-12", "1993-12-31")},
        "dollars low": (dollars.loc[LAST_DAY:"1993-12-31"].idxmin(), dollars.loc[LAST_DAY:"1993-12-31"].min(), dollars.loc[LAST_DAY:"1993-12-31"].min() / dollars[LAST_DAY] - 1),
        "others 11 Sep = 100": others.loc[["1992-09-14", LAST_DAY, "1992-09-17", "1992-09-30", "1992-10-30", "1992-12-31"]].round(1).T.to_dict(),
        "others min": (others.idxmin().to_dict(), others.min().round(1).to_dict()),
        "uk changes": uk.loc["1988-06-01":"1994-12-31"][uk.loc["1988-06-01":"1994-12-31"].diff() != 0].to_dict(),
        "de at dates": {d: de[d] for d in ("1989-10-06", "1990-10-05", ENTRY, "1991-12-31", "1992-05-05", "1992-07-22", "1992-09-15", LAST_DAY, "1992-12-31", "1993-01-26", "1993-12-31")},
        "gap at dates": {d: round((uk[d] - de[d]) * 100, 2) for d in ("1989-10-06", "1990-10-05", ENTRY, "1991-09-04", "1992-05-05", "1992-07-22", "1992-09-15", LAST_DAY, "1992-09-22", "1993-01-26", "1993-12-31")},
        "gap min in erm": (gap.loc[ENTRY:LAST_DAY, "gap"].min(), gap.loc[ENTRY:LAST_DAY, "gap"].idxmin()),
        "de max": (de.loc["1989":"1993"].max(), de.loc["1989":"1993"].idxmax(), de.loc["1989-01-02"]),
        "uk cuts in erm": int((uk.loc[ENTRY:LAST_DAY].diff() < 0).sum()),
        "sweden": policy["Sweden"].loc["1992-09-08":"1992-09-22"].to_dict(),
        "squeeze": squeeze.loc[["1989-10", "1990-09", "1990-10", "1991-09", "1992-05", "1992-08", "1992-09", "1992-12", "1993-01", "1993-06", "1993-12", "1994-12", "1995-12", "1996-12"]].round(4).T.to_dict(),
        "inflation max/min": (squeeze["inflation"].idxmax(), squeeze["inflation"].max(), squeeze.loc["1992-09":"1996-12", "inflation"].idxmin(), squeeze.loc["1992-09":"1996-12", "inflation"].min(), squeeze.loc["1992-09":"1996-12", "inflation"].max(), squeeze.loc["1992-09":"1996-12", "inflation"].idxmax()),
        "real max/min in erm": (before.loc["1990-10":, "real"].idxmax(), before.loc["1990-10":, "real"].max(), before.loc["1990-10":, "real"].idxmin(), before.loc["1990-10":, "real"].min(), before.loc["1990-10":, "real"].mean()),
        "real after": (squeeze.loc["1993-01":"1996-12", "real"].mean(), squeeze.loc["1993-02", "real"]),
        "unemployment uk": {d: unemployment.loc[d, "United Kingdom"] for d in ("1990-04", "1990-10", "1991-12", "1992-09", "1992-12", "1993-01", "1993-07", "1993-12", "1994-12", "1995-12", "1996-12")},
        "unemployment uk min/max": (unemployment.loc["1989-01":"1996-12", "United Kingdom"].idxmin(), unemployment.loc["1989-01":"1996-12", "United Kingdom"].min(), unemployment.loc["1989-01":"1996-12", "United Kingdom"].idxmax(), unemployment.loc["1989-01":"1996-12", "United Kingdom"].max()),
        "unemployment fr": {d: unemployment.loc[d, "France"] for d in ("1992-09", "1993-01", "1993-07", "1993-12", "1994-06", "1994-12")},
        "unemployment fr max": (unemployment.loc["1992-01":"1994-12", "France"].idxmax(), unemployment.loc["1992-01":"1994-12", "France"].max()),
        "growth": growth[GROWTH].round(4).to_dict(),
        "mortgage rates": millennium.loc["1989":"1994", "Mortgage rates"].round(4).to_dict(),
        "house prices": (millennium.loc["1989":"1995", "House price index"].round(2).to_dict(), millennium.loc["1992", "House price index"] / millennium.loc["1989", "House price index"] - 1),
        "reserves $m": reserves["United Kingdom"].loc["1989":"1994"].round(0).to_dict(),
        "franc days": {d: round(franc[d], 4) for d in ("1992-09-16", "1993-07-01", "1993-07-29", FRANC_LAST_DAY, "1993-08-02", "1993-08-16", "1993-12-31", "1994-12-30")},
        "franc low": (fr_post.idxmin(), fr_post.min(), fr_post.min() / franc[FRANC_LAST_DAY] - 1),
        "franc back at 30 July level": fr_post.loc["1993-08-03":][fr_post.loc["1993-08-03":] >= franc[FRANC_LAST_DAY]].index[:2].tolist(),
        "franc fall 2 Aug": franc["1993-08-02"] / franc[FRANC_LAST_DAY] - 1,
        "francs per mark": {d: round(100 / franc[d], 4) for d in (FRANC_LAST_DAY, "1993-08-02", "1993-08-16", "1993-12-31", "1994-12-30")},
        "falls path": falls.loc[[-60, -1, 0, 1, 2, 12, 20, 60, 113, 120, 250, 360]].round(1).T.to_dict(),
        "falls min": (falls.idxmin().to_dict(), falls.min().round(1).to_dict()),
        "path days": (days[days.index(LAST_DAY) - 60], days[days.index(LAST_DAY) + 360], fdays[fdays.index(FRANC_LAST_DAY) - 60], fdays[fdays.index(FRANC_LAST_DAY) + 360], fdays[fdays.index(FRANC_LAST_DAY) + 12]),
        "french rate changes": policy["France"].loc["1992-01-01":"1994-12-31"][policy["France"].loc["1992-01-01":"1994-12-31"].diff() != 0].to_dict(),
        "fr vs de": {d: (policy.loc[d, "France"], de[d], uk[d]) for d in ("1993-07-06", FRANC_LAST_DAY, "1993-10-26", "1993-12-31", "1994-12-30")},
        "french inflation": {d: round(inflation.loc[d, "France"], 4) for d in ("1993-07", "1993-12", "1994-12")},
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
