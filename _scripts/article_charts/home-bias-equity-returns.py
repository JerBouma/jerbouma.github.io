"""The charts of /articles/home-bias-equity-returns.

Writes assets/data/article-charts/home-bias-equity-returns.json and nothing else. The country returns
are Kenneth French's international files, the US market his daily factors and the century of returns
the Jordà-Schularick-Taylor database through the Finance Toolkit, all without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/home-bias-equity-returns.py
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
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "home-bias-equity-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Kenneth French Data Library, international country returns and US market return, data to 31 December 2025"
# the countries with returns in every month since January 1975, next to the United States
FILES = {"Austrlia": "Australia", "Belgium": "Belgium", "France": "France", "Germany": "Germany", "HongKong": "Hong Kong",
         "Italy": "Italy", "Japan": "Japan", "Nethrlnd": "Netherlands", "Norway": "Norway", "Singapor": "Singapore",
         "Spain": "Spain", "Sweden": "Sweden", "Swtzrlnd": "Switzerland", "UK": "United Kingdom"}
US = "United States"
YEARS = 20


def download(name: str) -> zipfile.ZipFile:
    for wait in (0, 5, 20):  # the server drops a connection now and then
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
            tables[-1][pd.Period(row[1], "M")] = float(row[2]) / 100
    return tuple(pd.Series(t).where(lambda v: v > -0.99).loc["1975-01":"2025-12"] for t in tables[:2])


def load():
    countries, indices = download("F-F_International_Countries.zip"), download("F-F_International_Indices.zip")
    both = {name: market(countries.read(f"{file}.Dat").decode("latin1")) for file, name in FILES.items()}
    dollars = pd.DataFrame({n: b[0] for n, b in both.items()})
    local = pd.DataFrame({n: b[1] for n, b in both.items()})
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip")
    daily = daily[~daily.index.duplicated()]
    us = (1 + daily["Mkt-RF"] + daily["RF"]).groupby(daily.index.asfreq("M")).prod() - 1
    dollars[US] = local[US] = us.loc["1975-01":"2025-12"]
    assert dollars.shape == (612, 15) and not dollars.isna().any().any() and not local.isna().any().any()
    return dollars, local, market(indices.read("Ind_all.Dat").decode("latin1"))[0]


def blend(returns, weights=None) -> pd.Series:
    """Monthly return of a portfolio that goes back to its weights every January."""
    weights = weights or [1 / returns.shape[1]] * returns.shape[1]
    parts = []
    for _, year in returns.groupby(returns.index.year):
        value = ((1 + year).cumprod() * weights).sum(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def yearly(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def deepest(r):
    value = (1 + r).cumprod()
    return (value / value.cummax().clip(lower=1) - 1).min()


def windows(r, years=YEARS):
    return np.expm1(np.log1p(r).rolling(years * 12).sum().dropna() / years)


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not label:
        del out["label"]
    return out


def charts():
    out, facts = {}, {}
    dollars, local, abroad = load()
    currency = (1 + dollars) / (1 + local) - 1
    own = lambda r: pd.DataFrame({n: (1 + r) / (1 + currency[n]) - 1 for n in dollars})  # noqa: E731
    mix, half = blend(dollars), blend(pd.DataFrame({"us": dollars[US], "abroad": abroad}), [0.5, 0.5])
    home_mix, home_half = own(mix), own(half)

    # 1. the return per country
    growth = dollars.apply(yearly).sort_values(ascending=False)
    gap = dollars.sub(mix, axis=0)
    t = gap.mean() / gap.std() * np.sqrt(len(gap))
    ranked = pd.concat([growth, pd.Series({"Equal mix of all 15": yearly(mix)})]).sort_values(ascending=False)
    pair = pd.DataFrame({"Own market": local.apply(yearly), "Equal mix": home_mix.apply(yearly)}).loc[growth.index]
    facts["returns"] = {"dollars": growth.to_dict(), "mix": yearly(mix), "average": growth.mean(), "median": growth.median(), "ahead of mix": list(growth[growth > yearly(mix)].index),
                        "value of 1 dollar": {**(1 + dollars).prod().to_dict(), "mix": (1 + mix).prod()}, "t": t.to_dict(), "average monthly x12": [dollars.mean().mean() * 12, mix.mean() * 12]}
    out["hmb-returns"] = {
        "type": "tabs", "title": "Return of fifteen stock markets and of an equal mix", "source": SOURCE,
        "note": ["Returns include dividends and are before costs, taxes and inflation. The mix puts one fifteenth in each market, the own market included, and goes back to those weights every January.",
                 "The company data behind the country returns come from MSCI up to 2006 and from Bloomberg from 2007. The mix has no currency hedge. The ranking against the mix is the same in dollars and in the own currency, because both sides are converted at the same exchange rate.",
                 f"The t-values of the monthly difference with the mix run from {t.min():.1f} ({t.idxmin()}) to {t.max():.1f} ({t.idxmax()}), so none of the fifteen is far enough from zero to rule out chance."],
        "tabs": [{"type": "hbar", "label": "In dollars", "title": "Return per stock market in US dollars", "x": list(ranked.index), "format": "percent", "highlight": list(ranked.index).index("Equal mix of all 15"),
                  "series": [{"name": "Return per year", "data": [round(float(v), 4) for v in ranked]}], "subtitle": "Compound return per year with dividends, January 1975 to December 2025"},
                 chart("bar", "In own currency", "Return at home and of the mix in the investor's own currency", pair, subtitle="Compound return per year with dividends, January 1975 to December 2025")],
    }

    # 2. the risk
    vol = pd.DataFrame({"Own market": local.std(), "Equal mix": home_mix.std()}) * np.sqrt(12)
    vol = vol.sort_values("Own market", ascending=False)
    shares = np.arange(0, 1.01, 0.1)
    steps = {}
    for name in dollars:
        others = blend(dollars.drop(columns=name))
        both = pd.DataFrame({"home": dollars[name], "abroad": others})
        steps[name] = {w: ((1 + blend(both, [1 - w, w])) / (1 + currency[name]) - 1).std() * np.sqrt(12) for w in shares}
    steps = pd.DataFrame(steps)
    lines = pd.DataFrame({"Average of 15 countries": steps.mean(axis=1), US: steps[US], "Japan": steps["Japan"]})
    lines.index = [f"{w:.0%}" for w in shares]
    stocks = local.mean(axis=1)
    worst_months = stocks < stocks.quantile(0.1)
    foreign = pd.DataFrame({n: (1 + currency.mean(axis=1)) / (1 + currency[n]) - 1 for n in dollars})[worst_months].mean()
    half_vol = (home_half.std() * np.sqrt(12)).loc[vol.index]
    fall = pd.DataFrame({"home": local.apply(deepest), "mix": home_mix.apply(deepest)})
    facts["risk"] = {"table": vol.T.to_dict(), "average": vol.mean().to_dict(), "lower in": int((vol.iloc[:, 1] < vol.iloc[:, 0]).sum()), "not lower": list(vol[vol.iloc[:, 1] >= vol.iloc[:, 0]].index),
                     "steps": lines.T.to_dict(), "lowest per country": steps.idxmin().to_dict(), "lower at 30%": int((steps.loc[steps.index[3]] < steps.iloc[0]).sum()), "lower at 50%": int((steps.iloc[5] < steps.iloc[0]).sum()),
                     "half mix": [half_vol.mean(), int((half_vol < vol["Own market"]).sum())], "deepest fall": fall.T.to_dict(), "deepest average": fall.mean().to_dict(), "foreign currency in worst tenth of months": foreign.to_dict(), "swiss franc to dollar": yearly(currency["Switzerland"])}
    out["hmb-risk"] = {
        "type": "tabs", "title": "Volatility at home and with money abroad", "source": SOURCE,
        "note": ["Volatility is the standard deviation of monthly returns, times the square root of twelve, in the currency of each investor and without a currency hedge.",
                 f"In the worst tenth of months for shares the other currencies lost {-foreign['Japan']:.1%} on average against the yen and {-foreign['Switzerland']:.1%} against the Swiss franc, and gained {foreign['Australia']:.1%} against the Australian dollar.",
                 "In the second tab the money abroad is spread equally over the fourteen other markets, and the weights go back to the start every January. At 0% everything is in the own market."],
        "tabs": [chart("bar", "Per country", "Volatility of the own market and of an equal mix", vol, subtitle="Volatility per year in the investor's own currency, January 1975 to December 2025"),
                 chart("line", "By share abroad", "Volatility by the share of the portfolio held abroad", lines, subtitle="Volatility per year in the investor's own currency by share abroad, January 1975 to December 2025")],
    }

    # 3. twenty years
    at_home, spread, weighted = windows(local), windows(home_mix), windows(home_half)
    worst = pd.DataFrame({"Own market": at_home.min(), "Equal mix": spread.min()}).sort_values("Own market")
    start = slice("1990-01", "2025-12")
    japan = pd.DataFrame({"Japanese shares": local["Japan"], "Equal mix": home_mix["Japan"]}).loc[start]
    value = pd.concat([pd.DataFrame(100.0, index=[pd.Period("1989-12", "M")], columns=japan.columns), (1 + japan).cumprod() * 100])
    below = value["Japanese shares"][value["Japanese shares"] < 100]
    facts["twenty"] = {"worst": worst.T.to_dict(), "when worst home": at_home.idxmin().astype(str).to_dict(), "months": len(at_home), "home ahead": float((at_home > spread).values.mean()), "home ahead per country": (at_home > spread).mean().to_dict(),
                       "periods with loss": [float((at_home < 0).values.mean()), float((spread < 0).values.mean())], "countries with loss": list(worst[worst.iloc[:, 0] < 0].index), "worst tenth": [float(np.percentile(at_home, 10)), float(np.percentile(spread, 10))],
                       "home ahead of half mix": float((at_home > weighted).values.mean()), "worst half mix": weighted.min().min(),
                       "japan": {"end": value.iloc[-1].to_dict(), "lowest": [str(value["Japanese shares"].idxmin()), value["Japanese shares"].min()], "last month below": str(below.index[-1]), "first month above": str(value["Japanese shares"].loc["1990-06":][value["Japanese shares"].loc["1990-06":] > 100].index[0]),
                                 "per year": japan.apply(yearly).to_dict(), "1975-1989": [yearly(local["Japan"].loc[:"1989"]), yearly(home_mix["Japan"].loc[:"1989"])], "value 1975-1989": (1 + local["Japan"].loc[:"1989"]).prod()}}
    out["hmb-twenty"] = {
        "type": "tabs", "title": "The worst outcomes at home and with a mix", "source": SOURCE,
        "note": [f"The first tab takes all {len(at_home)} periods of twenty years that end between December 1994 and December 2025 and shows the lowest return per country. Returns include dividends and are in the investor's own currency, before inflation. The periods overlap, so they hold only about two and a half separate stretches of twenty years.",
                 "The second tab starts at the end of December 1989, when the Nikkei 225 stood at its peak. The mix includes one fifteenth in Japanese shares."],
        "tabs": [chart("bar", "Worst 20 years", "Lowest return over any twenty years", worst, subtitle="Compound return per year with dividends in the investor's own currency, periods ending December 1994 to December 2025"),
                 chart("line", "Japan from 1989", "Japanese shares and an equal mix for an investor in Japan", value, "number", 1, log=True, subtitle="Value in yen with dividends, end of December 1989 = 100, log scale, to December 2025")],
    }

    # 4. the United States against the rest
    lead = windows(dollars[US], 10) - windows(abroad, 10)
    us20 = windows(dollars[US]) - windows(abroad)
    difference = np.log1p(dollars[US]) - np.log1p(abroad)
    facts["us"] = {"whole": [yearly(dollars[US]), yearly(abroad)], "t": difference.mean() / difference.std() * np.sqrt(len(difference)), "ahead 10": (lead > 0).mean(), "ahead 20": (us20 > 0).mean(),
                   "low": [str(lead.idxmin()), lead.min()], "high": [str(lead.idxmax()), lead.max()], "end": lead.iloc[-1], "signs": [[str(k), round(v, 4)] for k, v in lead.items() if k.month == 12],
                   "periods": {f"{a}-{b}": [yearly(dollars[US].loc[a:b]), yearly(abroad.loc[a:b])] for a, b in (("1975", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2025"), ("1975", "2009"))}}
    out["hmb-us"] = {
        **chart("line", "", "US shares against the rest of the developed world", pd.DataFrame({"Lead of US shares": lead}), area=True),
        "subtitle": "Return per year over the past ten years, US minus the rest, in dollars and percentage points, December 1984 to December 2025", "source": SOURCE,
        "note": ["The rest is Kenneth French's index of all developed markets outside the United States, where large markets weigh more. Returns include dividends. Above zero the US was ahead over the ten years to that month.",
                 f"The t-value of the monthly difference from 1975 to 2025 is {facts['us']['t']:.1f}."],
    }

    # 5. a century, and a mix in which large markets weigh more
    century = Economics(start_date="1900-01-01", end_date="2015-12-31").get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8)
    century = century.loc["1900":"2015"].dropna(axis=1)
    compound = lambda r: (1 + r).prod() ** (1 / len(r)) - 1  # noqa: E731
    long = century.apply(compound).sort_values(ascending=False)
    long_mix = century.mean(axis=1)
    roll = lambda r: np.expm1(np.log1p(r).rolling(YEARS).sum().dropna() / YEARS)  # noqa: E731
    # another database (Dimson, Marsh and Staunton) has much higher returns for these two, so also without them
    rest = century.drop(columns=["France", "Portugal"])
    without = {"mix": compound(rest.mean(axis=1)), "ahead": int((rest.apply(compound) > compound(rest.mean(axis=1))).sum()), "countries": rest.shape[1],
               "20 years with a loss": [float((roll(rest) < 0).values.mean()), float((roll(rest.mean(axis=1)) < 0).mean())]}
    table = pd.concat([long, pd.Series({"Equal mix of all 15": compound(long_mix)})]).sort_values(ascending=False)
    second = pd.DataFrame({"Own market": local.apply(yearly), "Half US, half other markets": home_half.apply(yearly)}).loc[growth.index]
    facts["century"] = {"countries": list(century), "returns": long.to_dict(), "mix": compound(long_mix), "average": long.mean(), "ahead": list(long[long > compound(long_mix)].index), "volatility": [century.std().mean(), long_mix.std()],
                        "20 years with a loss": [float((roll(century) < 0).values.mean()), float((roll(long_mix) < 0).mean())], "mix loss years": [str(i) for i in roll(long_mix)[roll(long_mix) < 0].index], "without France and Portugal": without, "countries with a loss": int((roll(century) < 0).any().sum())}
    facts["half"] = {"return": yearly(half), "ahead": list(growth[growth > yearly(half)].index), "half": half_vol.to_dict(), "abroad": yearly(abroad)}
    out["hmb-checks"] = {
        "type": "tabs", "title": "The same test with other weights and a longer history",
        "source": "Kenneth French Data Library, data to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), data to 2015",
        "note": ["In the first tab half of the mix is in US shares and half in Kenneth French's index of all other developed markets, where large markets weigh more, rebalanced every January.",
                 "The second tab has the fifteen countries with a return for every year from 1900 to 2015 (Japan misses two years after the war). Returns are after consumer price inflation in each country. The mix is the plain average of the fifteen, which leaves out changes in real exchange rates. From 1951, when yearly exchange rates make the sum in dollars possible, five of sixteen markets beat the mix either way.",
                 f"France and Portugal are uncertain. The Credit Suisse Global Investment Returns Yearbook (2015) has 3.2% and 3.4% a year after inflation from 1900 to 2014, against about zero in this database. Without these two, {without['ahead']} of {without['countries']} markets beat the mix, and {without['20 years with a loss'][0]:.0%} of the periods of twenty years ended with a loss at home and none in the mix.",
                 "The database runs to 2020, but its US returns from 2016 are based on yearly average prices, so the test stops in 2015."],
        "tabs": [chart("bar", "Large markets weigh more", "Return at home and of a mix by market size", second, subtitle="Compound return per year with dividends in the investor's own currency, January 1975 to December 2025"),
                 {"type": "hbar", "label": "1900 to 2015", "title": "Return after inflation of fifteen stock markets since 1900", "x": list(table.index), "format": "percent", "highlight": list(table.index).index("Equal mix of all 15"),
                  "series": [{"name": "Return per year after inflation", "data": [round(float(v), 4) for v in table]}], "subtitle": "Compound return per year with dividends after inflation, 1900 to 2015"}],
    }
    return out, facts


def plain(value):
    if isinstance(value, dict):
        return {str(k): plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    return value if isinstance(value, (str, int)) or value is None else round(float(value), 4)


if __name__ == "__main__":
    result, numbers = charts()
    OUTPUT.write_text(json.dumps({"charts": result}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for key, entry in numbers.items():
        print(key, json.dumps(plain(entry)))
