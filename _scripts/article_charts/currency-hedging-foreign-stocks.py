"""The charts of /articles/currency-hedging-foreign-stocks.

Writes assets/data/article-charts/currency-hedging-foreign-stocks.json and nothing else. The country
returns are Kenneth French's international files and the US market his daily factors, the interest
rates, bond yields and policy rates come from the OECD and the BIS through the Finance Toolkit, all
without a key:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/currency-hedging-foreign-stocks.py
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

SLUG = "currency-hedging-foreign-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Kenneth French Data Library, country returns; OECD and BIS, interest rates, data to 31 December 2025"
FILES = {"Austrlia": "Australia", "Canada": "Canada", "Germany": "Germany", "Japan": "Japan", "Norway": "Norway",
         "Sweden": "Sweden", "Swtzrlnd": "Switzerland", "UK": "United Kingdom"}
US = "United States"
COUNTRIES = [*FILES.values(), US]
START, END = "1980-01", "2025-12"
PERIOD = "January 1980 to December 2025"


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
    return tuple(pd.Series(t).where(lambda v: v > -0.99).loc[START:END] for t in tables[:2])


def load():
    files = download("F-F_International_Countries.zip")
    both = {name: market(files.read(f"{file}.Dat").decode("latin1")) for file, name in FILES.items()}
    dollars, local = (pd.DataFrame({n: b[k] for n, b in both.items()}) for k in (0, 1))
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip")
    daily = daily[~daily.index.duplicated()]
    us = (1 + daily["Mkt-RF"] + daily["RF"]).groupby(daily.index.asfreq("M").astype(str)).prod() - 1
    dollars[US] = local[US] = us.loc[START:END]
    assert dollars.shape == (552, 9) and not dollars.isna().any().any() and not local.isna().any().any()
    economics = Economics(start_date="1979-01-01", end_date="2025-12-31")
    interbank, policy, bonds = (
        f(period="monthly", rounding=6).astype(float)
        for f in (economics.get_short_term_interest_rate, economics.get_central_bank_policy_rate, economics.get_long_term_interest_rate)
    )
    for frame in (interbank, policy, bonds):
        frame.index = frame.index.astype(str)
    # Japan has no policy rate from March 1999 to July 2001, when it was practically zero: the last one is kept
    rates = pd.DataFrame({c: interbank[c].fillna(policy[c].ffill()) for c in COUNTRIES})
    rates = rates.shift(1).loc[START:END]
    assert not rates.isna().any().any()
    return dollars[COUNTRIES], local[COUNTRIES], rates, bonds[COUNTRIES]


def blend(returns, weights=None) -> pd.Series:
    """Monthly return of a portfolio that goes back to its weights every January."""
    weights = weights or [1 / returns.shape[1]] * returns.shape[1]
    parts = []
    for _, year in returns.groupby(returns.index.str[:4]):
        value = ((1 + year).cumprod() * weights).sum(axis=1)
        parts.append(value / value.shift(1).fillna(1) - 1)
    return pd.concat(parts)


def bond_returns(yields, years=10):
    """Monthly return of a bond bought at par at last month's yield and sold at this month's."""
    half = np.arange(1, 2 * years + 1) / 2 - 1 / 12
    out = {}
    for country in yields:
        y, coupon = yields[country], yields[country].shift(1)
        price = sum(coupon / 2 / (1 + y / 2) ** (2 * t) for t in half) + (1 + y / 2) ** (-2 * half[-1])
        out[country] = price - 1
    return pd.DataFrame(out)


def yearly(r):
    return (1 + r).prod() ** (12 / len(r)) - 1


def vol(r):
    return r.std() * np.sqrt(12)


def chart(kind, label, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not label:
        del out["label"]
    return out


def charts():
    out, facts = {}, {}
    dollars, local, rates, yields = load()
    currency = (1 + dollars) / (1 + local) - 1

    def sides(country, assets, cover=1.0):
        """Returns in the currency of one country without and with a hedge, the currency move and the forward points."""
        change = (1 + currency).div(1 + currency[country], axis=0) - 1
        forward = (1 / (1 + rates / 12)).mul(1 + rates[country] / 12, axis=0) - 1
        assets = assets.loc[START:END]
        change, forward = (f.loc[assets.index].drop(columns=country) for f in (change, forward))
        plain = (1 + assets.drop(columns=country)) * (1 + change) - 1
        return plain, plain + cover * (forward - change), change, forward

    def pair(assets, weights=None):
        one, two = {}, {}
        for c in COUNTRIES:
            plain, hedged, _, _ = sides(c, assets)
            w = weights(list(plain)) if weights else None
            one[c], two[c] = blend(plain, w), blend(hedged, w)
        return pd.DataFrame(one), pd.DataFrame(two)

    plain, hedged = pair(local)

    # 1. the return and what the hedge paid
    table = pd.DataFrame({"Without a hedge": plain.apply(yearly), "With a hedge": hedged.apply(yearly)})
    order = table["With a hedge"].sub(table["Without a hedge"]).sort_values().index
    table = table.loc[order]
    log = np.log1p(plain) - np.log1p(hedged)
    t = log.mean() / log.std() * np.sqrt(len(log))
    parts = pd.DataFrame({c: {"Interest gap received": 12 * np.log1p(sides(c, local)[3]).mean().mean(), "Currency move": 12 * np.log1p(sides(c, local)[2]).mean().mean()} for c in order}).T
    facts["returns"] = {"table": table.T.to_dict(), "average": table.mean().to_dict(), "gap": (table.iloc[:, 1] - table.iloc[:, 0]).to_dict(), "t": t.to_dict(), "parts": parts.T.to_dict(),
                        "with 0.2% of costs": (hedged - 0.002 / 12).apply(yearly).mean(), "value of 100": [(100 * (1 + plain).prod()).to_dict(), (100 * (1 + hedged).prod()).to_dict()]}
    out["chr-returns"] = {
        "type": "tabs", "title": "Return of foreign shares with and without a currency hedge", "source": SOURCE,
        "note": ["Each investor holds an equal mix of the eight other markets, rebalanced every January. Returns include dividends and are before costs, taxes and inflation. The hedge is renewed every month and covers the value at the start of the month.",
                 f"With an assumed 0.2% a year for transaction costs the average hedged return is {(hedged - 0.002 / 12).apply(yearly).mean():.1%} instead of {hedged.apply(yearly).mean():.1%}.",
                 "The price of the hedge is calculated from three-month interbank rates, and from the policy rate where a country has none yet (Japan to 2002, Switzerland to 1999, the United Kingdom to 1985 and Sweden to 1981).",
                 f"The t-values of the monthly difference run from {t.min():.1f} ({t.idxmin()}) to {t.max():.1f} ({t.idxmax()}), so none of the nine can be told apart from chance.",
                 "The second tab has averages over the eight currencies as log changes per year, so the gap between its bars is close to the gap in returns, not equal to it."],
        "tabs": [chart("bar", "Return", "Return of foreign shares per investor", table, subtitle=f"Compound return per year in the investor's own currency, {PERIOD}"),
                 chart("bar", "Interest and currencies", "What the hedge received and what the currencies did", parts, subtitle=f"Average per year, a positive move is a rise of the eight foreign currencies, percentage points, {PERIOD}")],
    }

    # 2. the risk
    risk = pd.DataFrame({"Without a hedge": vol(plain), "With a hedge": vol(hedged), "Own market": vol(local)})
    risk = risk.loc[(risk.iloc[:, 1] - risk.iloc[:, 0]).sort_values().index]
    late = pd.DataFrame({"Without a hedge": vol(plain.loc["2000":]), "With a hedge": vol(hedged.loc["2000":])}).loc[risk.index]
    covers = np.arange(0, 1.01, 0.1)
    steps = pd.DataFrame({c: [vol((1 - k) * plain[c] + k * hedged[c]) for k in covers] for c in COUNTRIES}, index=[f"{k:.0%}" for k in covers])
    lines = pd.DataFrame({"Average of 9 countries": steps.mean(axis=1), "Australia": steps["Australia"]})
    half = lambda names: [0.5 if n == US else 0.5 / (len(names) - 1) for n in names] if US in names else [1 / len(names)] * len(names)  # noqa: E731
    big_plain, big_hedged = pair(local, half)
    facts["risk"] = {"table": risk.T.to_dict(), "average": risk.mean().to_dict(), "since 2000": late.T.to_dict(), "1980-1988 not lower": list(risk.index[(vol(hedged.loc[:"1988"]) >= vol(plain.loc[:"1988"])).loc[risk.index]]),
                     "1989 on not lower": list(risk.index[(vol(hedged.loc["1989":]) >= vol(plain.loc["1989":])).loc[risk.index]]), "since 2000 average": late.mean().to_dict(), "steps": lines.T.to_dict(), "lowest": steps.idxmin().to_dict(),
                     "half US": [vol(big_plain).mean(), vol(big_hedged).mean(), list(risk.index[(vol(big_hedged) >= vol(big_plain)).loc[risk.index]]), big_plain.apply(yearly).mean(), big_hedged.apply(yearly).mean()]}
    out["chr-risk"] = {
        "type": "tabs", "title": "Volatility of foreign shares with and without a currency hedge", "source": SOURCE,
        "note": ["Volatility is the standard deviation of monthly returns, times the square root of twelve, in the currency of each investor. The own market is shown for comparison and is not part of the foreign mix.",
                 "In the third tab the hedge covers a fixed share of the foreign shares. At 0% nothing is hedged and at 100% everything is.",
                 f"With half of the foreign money in US shares the average volatility is {vol(big_plain).mean():.1%} without and {vol(big_hedged).mean():.1%} with a hedge, and Australia and Canada are again the two countries where the hedge doesn't lower it."],
        "tabs": [chart("bar", "1980 to 2025", "Volatility of foreign shares per investor", risk, subtitle=f"Volatility per year in the investor's own currency, {PERIOD}"),
                 chart("bar", "2000 to 2025", "Volatility of foreign shares per investor since 2000", late, subtitle="Volatility per year in the investor's own currency, January 2000 to December 2025"),
                 chart("line", "By share hedged", "Volatility by the share of the currency risk that is hedged", lines, subtitle=f"Volatility per year in the investor's own currency, {PERIOD}")],
    }

    # 3. the own currency in bad months
    stocks = local.mean(axis=1)
    worst = stocks < stocks.quantile(0.1)
    own = pd.DataFrame({c: (1 / (1 + sides(c, local)[2])).mean(axis=1) - 1 for c in COUNTRIES})
    bad = pd.DataFrame({"Own currency": own[worst].mean()}).sort_values("Own currency")
    error = own[worst].std() / np.sqrt(worst.sum())
    crisis = slice("2007-11", "2009-02")
    fall = pd.DataFrame({"Without a hedge": (1 + plain.loc[crisis]).prod() - 1, "With a hedge": (1 + hedged.loc[crisis]).prod() - 1}).loc[bad.index]
    facts["bad"] = {"months": int(worst.sum()), "average fall": stocks[worst].mean(), "own": bad["Own currency"].to_dict(), "t": (own[worst].mean() / error).to_dict(), "all months": own.mean().to_dict(), "crisis": fall.T.to_dict()}
    out["chr-bad"] = {
        "type": "tabs", "title": "The investor's own currency when shares fall", "source": SOURCE,
        "note": [f"The worst months are the {int(worst.sum())} of 552 months with the lowest average return of the nine markets in local currency, which fell {-stocks[worst].mean():.1%} in them on average. The change is that of the own currency against the eight others.",
                 "The moves of Norway and the United Kingdom are too small to tell apart from chance.",
                 "The second tab runs from the end of October 2007 to the end of February 2009."],
        "tabs": [chart("bar", "Worst months", "Own currency in the worst months for shares", bad, subtitle=f"Average change per month against the eight other currencies in the worst tenth of months, {PERIOD}"),
                 chart("bar", "2007 to 2009", "Foreign shares during the financial crisis", fall, subtitle="Total return in the investor's own currency, November 2007 to February 2009")],
    }

    # 4. bonds
    bonds = bond_returns(yields).loc["1990-01":END]
    assert not bonds.isna().any().any()
    b_plain, b_hedged = pair(bonds)
    table = pd.DataFrame({"Without a hedge": vol(b_plain), "With a hedge": vol(b_hedged), "Own bonds": vol(bonds)}).loc[risk.index]
    facts["bonds"] = {"table": table.T.to_dict(), "average": table.mean().to_dict(), "returns": [b_plain.apply(yearly).mean(), b_hedged.apply(yearly).mean()], "japan": [yearly(b_plain["Japan"]), yearly(b_hedged["Japan"])], "shares same years": [vol(plain.loc["1990":]).mean(), vol(hedged.loc["1990":]).mean()]}
    out["chr-bonds"] = {
        **chart("bar", "", "Volatility of foreign government bonds with and without a currency hedge", table),
        "subtitle": "Volatility per year in the investor's own currency, January 1990 to December 2025",
        "source": "OECD, ten-year government bond yields and interbank rates; BIS, policy rates; Kenneth French Data Library, exchange rates, data to 31 December 2025",
        "note": ["The bond returns are calculated from the yield on ten-year government bonds: a bond is bought at par every month and sold a month later at the new yield. The mix is equal over the eight other countries, as for shares.",
                 "The yields are averages over the month, which makes all bonds look somewhat calmer than they were. It affects the bars with and without a hedge alike. The test starts in 1990 because the Japanese yields start in 1989."],
    }

    # 5. ten years, and the cash
    ten = lambda r: np.expm1(np.log1p(r).rolling(120).sum().dropna() / 10)  # noqa: E731
    lead = ten(hedged) - ten(plain)
    cash = pd.DataFrame({c: (sides(c, local)[3] - sides(c, local)[2]).mean(axis=1) for c in COUNTRIES}).rolling(12).sum().dropna()
    spread = {m: [float(np.log1p(f).rolling(m).sum().std().mean() * np.sqrt(12 / m)) for f in (plain, hedged)] for m in (1, 12, 36, 60, 120)}
    more = {m: list(plain.columns[np.log1p(plain).rolling(m).sum().std() <= np.log1p(hedged).rolling(m).sum().std()]) for m in (1, 12, 36, 60, 120)}
    facts["ten"] = {"low": {c: [lead[c].idxmin(), lead[c].min()] for c in lead}, "high": {c: [lead[c].idxmax(), lead[c].max()] for c in lead}, "ahead": (lead > 0).mean().to_dict(), "end": lead.iloc[-1].to_dict(), "years": {str(k): v for k, v in lead.loc[[m for m in lead.index if m.endswith("-12")], US].round(4).items()},
                    "cash low": {c: [cash[c].idxmin(), cash[c].min()] for c in cash}, "cash high": {c: [cash[c].idxmax(), cash[c].max()] for c in cash}, "horizon": spread, "not calmer": more}
    out["chr-ten"] = {
        "type": "tabs", "title": "How long a currency hedge can help or hurt", "source": SOURCE,
        "note": [f"In the first tab a value above zero means that the hedge added to the return over the ten years to that month. The range is {lead[US].min():.1%} to {lead[US].max():.1%} a year for a US investor and {lead['Japan'].min():.1%} to {lead['Japan'].max():.1%} for a Japanese one.",
                 "The second tab adds up the monthly gains and losses of the forward contracts alone over twelve months. A negative number has to be paid in cash, while the matching gain is on the shares."],
        "tabs": [chart("line", "Ten years", "Return with a hedge minus without one", lead[[US, "Japan"]], subtitle="Difference in return per year over the past ten years, percentage points, December 1989 to December 2025"),
                 chart("line", "Cash in a year", "Gains and losses on the forward contracts", cash[[US, "Sweden"]], subtitle="Sum over the past twelve months, share of the foreign portfolio, December 1980 to December 2025")],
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
