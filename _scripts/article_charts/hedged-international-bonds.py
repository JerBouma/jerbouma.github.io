"""The charts of /articles/hedged-international-bonds.

Writes assets/data/article-charts/hedged-international-bonds.json and nothing else. Bond yields and
interest rates come from the OECD and the BIS, the long-run bond and bill returns from the
Jordà-Schularick-Taylor Macrohistory Database, all through the Finance Toolkit. The month-end exchange
rates follow from Kenneth French's country returns in dollars and in local currency. No key is needed:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/hedged-international-bonds.py
"""

import io
import json
import logging
import re
import time
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics
from financetoolkit.performance.performance_model import KEN_FRENCH_URL

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "hedged-international-bonds"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "OECD, ten-year government bond yields and interbank rates; BIS, policy rates; Kenneth French Data Library, exchange rates, data to 31 December 2025"
YIELD_SOURCE = "OECD, ten-year government bond yields and interbank rates; BIS, policy rates, data to 31 December 2025"
FILES = {"Austrlia": "Australia", "Canada": "Canada", "Germany": "Germany", "Japan": "Japan", "Norway": "Norway",
         "Sweden": "Sweden", "Swtzrlnd": "Switzerland", "UK": "United Kingdom"}
US = "United States"
COUNTRIES = [*FILES.values(), US]
START, END = "1990-01", "2025-12"
PERIOD = "January 1990 to December 2025"


def download(name: str) -> zipfile.ZipFile:
    for wait in (0, 5, 20, 40):  # the server drops a connection now and then
        time.sleep(wait)
        try:
            answer = requests.get(KEN_FRENCH_URL + name, headers={"User-Agent": "Mozilla/5.0"}, timeout=60)
            answer.raise_for_status()
            return zipfile.ZipFile(io.BytesIO(answer.content))
        except requests.RequestException as error:
            problem = error
    raise problem


def market(text: str) -> tuple[pd.Series, pd.Series]:
    """The market column of the first two monthly tables: returns in dollars and in local currency."""
    tables = []
    for line in text.splitlines():
        if "Value-Weight" in line:
            tables.append({})
        row = re.match(r"\s*(\d{6})\s+(-?[\d.]+)", line)
        if row and tables:
            tables[-1][row[1][:4] + "-" + row[1][4:]] = float(row[2]) / 100
    return tuple(pd.Series(t).where(lambda v: v > -0.99).loc["1989-01":END] for t in tables[:2])


def load():
    files = download("F-F_International_Countries.zip")
    both = {name: market(files.read(f"{file}.Dat").decode("latin1")) for file, name in FILES.items()}
    dollars, local = (pd.DataFrame({n: b[k] for n, b in both.items()}) for k in (0, 1))
    currency = (1 + dollars) / (1 + local) - 1  # the change of each currency against the dollar
    currency[US] = 0.0
    economics = Economics(start_date="1979-01-01", end_date="2025-12-31")
    interbank, policy, yields = (
        f(period="monthly", rounding=6).astype(float)
        for f in (economics.get_short_term_interest_rate, economics.get_central_bank_policy_rate, economics.get_long_term_interest_rate)
    )
    for frame in (interbank, policy, yields, currency):
        frame.index = frame.index.astype(str)
    rates = pd.DataFrame({c: interbank[c].fillna(policy[c].ffill()) for c in COUNTRIES})
    long_run = Economics(start_date="1974-01-01", end_date="2020-12-31")
    jst = {k: long_run.get_long_run_asset_returns(asset_class=k, accept_licence=True).astype(float) for k in ("bonds", "bills")}
    return currency[COUNTRIES], rates, yields[COUNTRIES], jst


def bond_returns(yields, years=10):
    """Monthly return of a bond bought at par at last month's yield and sold at this month's."""
    half = np.arange(1, 2 * years + 1) / 2 - 1 / 12
    out = {}
    for country in yields:
        y, coupon = yields[country], yields[country].shift(1)
        price = sum(coupon / 2 / (1 + y / 2) ** (2 * t) for t in half) + (1 + y / 2) ** (-2 * half[-1])
        out[country] = price - 1
    return pd.DataFrame(out)


def mix(returns):
    """An equal mix that goes back to equal weights every January."""
    parts = []
    for _, year in returns.groupby(returns.index.str[:4]):
        value = (1 + year).cumprod().mean(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def yearly(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def vol(r):
    return r.std() * np.sqrt(12)


def worst(r):
    wealth = (1 + r).cumprod()
    return (wealth / wealth.cummax() - 1).min()


def calendar(r):
    return (1 + r).groupby(r.index.str[:4]).prod() - 1


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not label:
        del out["label"]
    return out


def charts():
    out, facts = {}, {}
    currency, rates, yields, jst = load()
    bonds = bond_returns(yields).loc[START:END]
    assert bonds.shape == (432, 9) and not bonds.isna().any().any()
    held = rates.shift(1).loc[START:END]  # the hedge is priced at the start of each month

    def sides(country):
        """Foreign bonds in the currency of one country, without and with a hedge renewed every month."""
        change = ((1 + currency).div(1 + currency[country], axis=0) - 1).loc[bonds.index].drop(columns=country)
        forward = ((1 / (1 + held / 12)).mul(1 + held[country] / 12, axis=0) - 1).drop(columns=country)
        plain = (1 + bonds.drop(columns=country)) * (1 + change) - 1
        return mix(plain), mix(plain - change + forward)

    plain, hedged = (pd.DataFrame({c: sides(c)[k] for c in COUNTRIES}) for k in (0, 1))

    # 1. the yield after the hedge
    span = slice(START, END)
    foreign_yield = pd.Series({c: yields.loc[span].drop(columns=c).mean(axis=1).mean() for c in COUNTRIES})
    after = pd.Series({c: yields.loc[span].drop(columns=c).sub(rates.loc[span].drop(columns=c)).add(rates.loc[span, c], axis=0).mean(axis=1).mean() for c in COUNTRIES})
    own_yield = yields.loc[span].mean()
    table = pd.DataFrame({"Foreign bonds": foreign_yield, "After the hedge": after, "Own bonds": own_yield}).sort_values("Own bonds")
    japan = pd.DataFrame({
        "US Treasury": yields.loc[span, US],
        "Hedged into yen": yields.loc[span, US] - rates.loc[span, US] + rates.loc[span, "Japan"],
        "Japanese bond": yields.loc[span, "Japan"],
    })
    facts["yield"] = {"table": table.T.to_dict(), "average": table.mean().to_dict(), "gap after minus own": (table["After the hedge"] - table["Own bonds"]).to_dict(),
                      "japan 2023-12": japan.loc["2023-12"].to_dict(), "japan 2007-06": japan.loc["2007-06"].to_dict(),
                      "months hedged below zero": int((japan["Hedged into yen"] < 0).sum()), "first below zero": japan.index[japan["Hedged into yen"] < 0][0]}
    out["hib-yield"] = {
        "type": "tabs", "title": "Yield of foreign government bonds before and after a currency hedge", "source": YIELD_SOURCE,
        "note": ["The foreign yield is the average ten-year yield of the eight other countries. After the hedge it is that yield minus the foreign three-month rate plus the investor's own, which is roughly what a hedge renewed every three months leaves.",
                 "The yields and rates are averages over the month. The policy rate stands in where a country has no interbank rate yet (Japan to 2002, Switzerland to 1999).",
                 f"In December 2023 a ten-year US Treasury yielded {japan.loc['2023-12', 'US Treasury']:.1%} and {japan.loc['2023-12', 'Hedged into yen']:.1%} hedged into yen, against {japan.loc['2023-12', 'Japanese bond']:.1%} for a ten-year Japanese government bond."],
        "tabs": [chart("bar", "Nine investors", "Average yield of foreign bonds per investor", table, subtitle=f"Average ten-year yield, in the investor's own currency after the hedge, {PERIOD}"),
                 chart("line", "Japan", "US Treasury yield for a Japanese investor", japan, subtitle=f"Ten-year yield per month, {PERIOD}",
                       markers=[{"x": "2022-03", "label": "Fed starts raising rates"}])],
    }

    # 2. returns, swings and the worst fall
    own = bonds
    m = 0.5 * own + 0.5 * hedged
    returns = pd.DataFrame({"Without a hedge": plain.apply(yearly), "With a hedge": hedged.apply(yearly), "Own bonds": own.apply(yearly)}).sort_values("Own bonds")
    swings = pd.DataFrame({"Without a hedge": vol(plain), "With a hedge": vol(hedged), "Own bonds": vol(own)}).loc[returns.index]
    falls = pd.DataFrame({"Without a hedge": plain.apply(worst), "With a hedge": hedged.apply(worst), "Own bonds": own.apply(worst)}).loc[returns.index]
    gap = hedged - own
    t = gap.mean() / (gap.std() / np.sqrt(len(gap)))
    facts["returns"] = {"returns": returns.T.to_dict(), "average": returns.mean().to_dict(), "swings": swings.mean().to_dict(), "swings table": swings.T.to_dict(),
                        "hedged calmer than own": list(swings.index[swings["With a hedge"] < swings["Own bonds"]]), "falls": falls.mean().to_dict(), "falls table": falls.T.to_dict(),
                        "hedged fell less": list(falls.index[falls["With a hedge"] > falls["Own bonds"]]), "t hedged minus own": t.to_dict(),
                        "half own half hedged": {"return": m.apply(yearly).mean(), "swings": vol(m).mean(), "fall": m.apply(worst).mean()}}
    out["hib-returns"] = {
        "type": "tabs", "title": "Foreign government bonds with and without a currency hedge, and the own bonds", "source": SOURCE,
        "note": ["Each investor holds an equal mix of the ten-year government bonds of the eight other countries, back to equal weights every January. A bond is bought at par every month and sold a month later at the new yield. Returns are before costs, taxes and inflation.",
                 f"The monthly difference between hedged foreign bonds and own bonds has t-values from {t.min():.1f} ({t.idxmin()}) to {t.max():.1f} ({t.idxmax()}), so in none of the nine countries can it be told apart from chance.",
                 "Volatility is the standard deviation of monthly returns times the square root of twelve. The worst fall is the largest drop from a high to a later low."],
        "tabs": [chart("bar", "Return", "Return of foreign and own government bonds per investor", returns, subtitle=f"Compound return per year in the investor's own currency, {PERIOD}"),
                 chart("bar", "Volatility", "Volatility of foreign and own government bonds per investor", swings, subtitle=f"Volatility per year in the investor's own currency, {PERIOD}"),
                 chart("bar", "Worst fall", "Worst fall of foreign and own government bonds per investor", falls, subtitle=f"Largest drop from a high, in the investor's own currency, {PERIOD}")],
    }

    # 3. how closely hedged foreign bonds followed the own bonds, and 2022
    five = pd.DataFrame({c: hedged[c].rolling(60).corr(own[c]) for c in COUNTRIES}).dropna()
    together = pd.DataFrame({"Average of 9 investors": five.mean(axis=1), "Japan": five["Japan"]})
    half = 0.5 * own + 0.5 * hedged
    half_risk = pd.DataFrame({"Half own, half hedged foreign": [vol(half.loc[a:z]) for a, z in (("1990-01", "2007-12"), ("2008-01", "2025-12"))], "Own bonds": [vol(own.loc[a:z]) for a, z in (("1990-01", "2007-12"), ("2008-01", "2025-12"))]}, index=["1990 to 2007", "2008 to 2025"])
    half_years = {"half": calendar(half).std().to_dict(), "own": calendar(own).std().to_dict()}
    y2022 = pd.DataFrame({"Hedged foreign bonds": calendar(hedged).loc["2022"], "Own bonds": calendar(own).loc["2022"]}).sort_values("Own bonds")
    facts["together"] = {"monthly corr": {c: hedged[c].corr(own[c]) for c in COUNTRIES}, "monthly corr average": float(np.mean([hedged[c].corr(own[c]) for c in COUNTRIES])),
                         "five-year first": together.iloc[0].to_dict(), "five-year min": [together.iloc[:, 0].idxmin(), together.iloc[:, 0].min()], "five-year max": [together.iloc[:, 0].idxmax(), together.iloc[:, 0].max()],
                         "five-year end": together.iloc[-1].to_dict(), "2022": y2022.T.to_dict(), "2022 average": y2022.mean().to_dict(), "2022 unhedged": calendar(plain).loc["2022"].to_dict(), "japan half": {k: v["Japan"] for k, v in half_risk.to_dict().items()} if False else half_risk["Half own, half hedged foreign"].apply(lambda x: x["Japan"]).to_dict(), "japan own": half_risk["Own bonds"].apply(lambda x: x["Japan"]).to_dict(), "half years": {k: v["Japan"] for k, v in half_years.items()}}
    out["hib-together"] = {
        "type": "tabs", "title": "Hedged foreign government bonds against the own bonds", "source": SOURCE,
        "note": ["The correlation runs from minus one to one: at one two series always move in the same direction and by the same relative amount, at zero they move independently. It is measured over the past 60 months.",
                 "The second tab is the total return over the calendar year 2022 in the investor's own currency.",
                 f"For a Japanese investor half in own bonds and half in hedged foreign bonds swung {vol(half.loc['1990-01':'2007-12', 'Japan']):.1%} a year from 1990 to 2007, against {vol(own.loc['1990-01':'2007-12', 'Japan']):.1%} for own bonds alone, and {vol(half.loc['2008-01':'2025-12', 'Japan']):.1%} against {vol(own.loc['2008-01':'2025-12', 'Japan']):.1%} from 2008 to 2025. Over calendar years the mix swung {calendar(half)['Japan'].std():.1%} against {calendar(own)['Japan'].std():.1%}."],
        "tabs": [chart("line", "Five-year correlation", "Correlation of hedged foreign bonds with the own bonds", together, fmt="ratio", subtitle="Correlation of monthly returns over the past five years, December 1994 to December 2025"),
                 chart("bar", "2022", "Return of hedged foreign and own government bonds in 2022", y2022, subtitle="Total return in the investor's own currency, January to December 2022")],
    }

    # 4. the check: calendar years, and the long-run data from 1974
    years = pd.DataFrame({"Without a hedge": calendar(plain).std(), "With a hedge": calendar(hedged).std(), "Own bonds": calendar(own).std()}).loc[returns.index]
    b, i = (jst[k].loc["1974":"2020", [c for c in COUNTRIES if c in jst[k].columns]] for k in ("bonds", "bills"))
    long_hedged = pd.DataFrame({c: (((1 + b.drop(columns=c)) / (1 + i.drop(columns=c))).mul(1 + i[c], axis=0) - 1).mean(axis=1) for c in b.columns})
    growth = lambda r: (1 + r).prod() ** (1 / len(r)) - 1  # noqa: E731
    long_table = pd.DataFrame({"Hedged foreign bonds": long_hedged.std(), "Own bonds": b.std()})
    long_table = long_table.loc[[c for c in returns.index if c in long_table.index]]
    corr_parts = {f"{a}-{z}": float(np.mean([long_hedged.loc[a:z, c].corr(b.loc[a:z, c]) for c in b.columns])) for a, z in (("1974", "1989"), ("1990", "2020"), ("1974", "2020"))}
    facts["check"] = {"calendar years": years.mean().to_dict(), "calendar table": years.T.to_dict(), "calendar corr": float(np.mean([calendar(hedged)[c].corr(calendar(own)[c]) for c in COUNTRIES])),
                      "hedged calmer by year": list(years.index[years["With a hedge"] < years["Own bonds"]]),
                      "jst countries": list(b.columns), "jst return": [float(long_hedged.apply(growth).mean()), float(b.apply(growth).mean())], "jst swings": long_table.mean().to_dict(),
                      "jst calmer": list(long_table.index[long_table["Hedged foreign bonds"] < long_table["Own bonds"]]), "jst corr": corr_parts}
    out["hib-check"] = {
        "type": "tabs", "title": "Volatility of hedged foreign and own government bonds over calendar years", "source": "OECD, BIS and Kenneth French Data Library to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), bond and bill returns to 2020",
        "note": ["Volatility here is the standard deviation of the returns of calendar years, so the monthly averages behind the yields matter far less than in monthly returns.",
                 f"In the second tab the hedge earns the foreign bill rate less the own one, year by year, on eight countries of the Jordà-Schularick-Taylor database (Canada is not in it). Hedged foreign bonds returned {long_hedged.apply(growth).mean():.1%} a year on average against {b.apply(growth).mean():.1%} for own bonds, 1974 to 2020."],
        "tabs": [chart("bar", "1990 to 2025", "Volatility of yearly returns per investor", years, subtitle="Standard deviation of calendar-year returns in the investor's own currency, 1990 to 2025"),
                 chart("bar", "1974 to 2020", "Volatility of yearly returns per investor since 1974", long_table, subtitle="Standard deviation of calendar-year returns in the investor's own currency, 1974 to 2020")],
    }
    return out, facts


def plain_values(value):
    if isinstance(value, dict):
        return {str(k): plain_values(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain_values(v) for v in value]
    return value if isinstance(value, (str, int)) or value is None else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain_values(entry)))
