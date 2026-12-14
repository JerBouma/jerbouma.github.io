"""The charts of /articles/gdp-growth-stock-returns.

Writes assets/data/article-charts/gdp-growth-stock-returns.json and nothing else. GDP, population and
consumer prices come from the Global Macro Database, share price indices from the OECD, the returns since
1900 from the Jordà-Schularick-Taylor database and fund prices from Yahoo Finance, all through the Finance
Toolkit and without a key. The market value of Chinese shares is the World Bank's ratio to GDP:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gdp-growth-stock-returns.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import requests
from financetoolkit import Economics, Toolkit
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "gdp-growth-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
WORLD_BANK = "https://api.worldbank.org/v2/country/CHN/indicator/CM.MKT.LCAP.GD.ZS?format=json&per_page=200"
GDP, OECD, FUNDS = "Global Macro Database", "OECD share price indices", "fund prices via Yahoo Finance"
# iShares country funds with a price at the end of 2004, and SPY for the United States
ETFS = {"SPY": "United States", "EWW": "Mexico", "EWM": "Malaysia", "EWS": "Singapore", "EWH": "Hong Kong", "EWY": "South Korea",
        "EWT": "Taiwan", "EWZ": "Brazil", "EZA": "South Africa", "FXI": "China", "EWJ": "Japan", "EWG": "Germany"}


def yearly_index(frame):
    frame = frame.copy()
    frame.index = [int(str(i)[:4]) for i in frame.index]
    return frame


def pace(frame, a, b):
    """Growth per year from year a to year b."""
    return (frame.loc[b] / frame.loc[a]) ** (1 / (b - a)) - 1


def per_year(returns):
    return (1 + returns).prod() ** (1 / len(returns)) - 1


def thirds(signal, returns, first, last, names=None):
    """Every January three equal groups by the signal of that year: their average return in each year."""
    rows = {}
    for year in range(first, last + 1):
        both = pd.DataFrame({"signal": signal.loc[year], "return": returns.loc[year]}).dropna()
        both = both[both.index.isin(names)] if names else both
        ranked = both.sort_values("signal")["return"]
        k = len(ranked) // 3
        rows[year] = {"Slowest third": ranked[:k].mean(), "Middle third": ranked[k:-k].mean(), "Fastest third": ranked[-k:].mean()}
    table = pd.DataFrame(rows).T
    gap = table["Fastest third"] - table["Slowest third"]
    return per_year(table), gap.mean() / gap.std() * np.sqrt(len(gap)), int((gap > 0).sum()), len(gap)


def line(label, title, frame, fmt, digits=4, kind="line", **extra):
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def scatter(label, title, table, yname, marked, places, **extra):
    table = table.sort_values("growth")
    return {"type": "scatter", "label": label, "title": title, "xname": "Growth of GDP per year", "yname": yname, "xformat": "percent", "yformat": "percent",
            "highlight": [list(table.index).index(m) for m in marked], "points": [{"name": n, "x": round(r.growth, 4), "y": round(r.share, 4), **({"pos": places[n]} if n in places else {})} for n, r in table.iterrows()], **extra}


def charts():
    out, facts = {}, {}

    # the data
    economics = Economics(start_date="1990-01-01", end_date="2025-12-31")
    monthly = economics.get_share_prices(period="monthly", rounding=10).drop(columns="Euro Area")
    names = list(monthly)
    average = monthly.groupby(monthly.index.year).mean()
    december = yearly_index(monthly[monthly.index.month == 12])
    cpi = yearly_index(economics.get_consumer_price_index(names, period="yearly", rounding=10))
    gdp = yearly_index(economics.get_gross_domestic_product(names, inflation_adjusted=True))
    person = yearly_index(economics.get_real_gross_domestic_product_per_capita(names))
    dollars = yearly_index(economics.get_gross_domestic_product(names, gmdb_source=True, usd=True))
    people = yearly_index(economics.get_population_statistics(names, gmdb_source=True))
    income = (dollars.loc[2000] / people.loc[2000]).sort_values()
    emerging = list(income[income < 11_000].index)
    facts["groups"] = {"emerging": income[emerging].round(0).to_dict(), "developed": income.drop(emerging).round(0).to_dict()}

    funds = Toolkit([*ETFS, "VEIEX", "VFINX"], start_date="1990-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = funds.get_historical_data(period="daily", rounding=10)["Adj Close"]
    value = close.groupby(close.index.asfreq("M")).last()

    # 1. China and the United States
    two = dollars.loc[2004:, ["China", "United States"]]
    size = two / two.loc[2004] * 100
    shares = (value[["FXI", "SPY"]] / value.loc["2004-12", ["FXI", "SPY"]] * 100).loc["2004-12":]
    shares.columns = ["Chinese shares", "US shares"]
    both = pd.concat([size.loc[2025].rename("economy"), pd.Series({"China": shares.iloc[-1, 0], "United States": shares.iloc[-1, 1]}, name="shares")], axis=1)
    facts["china"] = {"economy and shares": both.T.to_dict(), "real economy": (gdp.loc[2025] / gdp.loc[2004])[["China", "United States", "India", "South Korea"]].to_dict(),
                      "share return per year": {c: (shares[c].iloc[-1] / 100) ** (1 / 21) - 1 for c in shares}, "gdp usd": two.loc[[2004, 2025]].T.to_dict(), "real growth": pace(gdp, 2004, 2025)[["China", "United States"]].to_dict()}
    out["emg-china"] = {
        "type": "tabs", "title": "The economy and the shares of China and the United States", "source": f"{GDP}; {FUNDS}, data to 31 December 2025",
        "note": ["The economy is GDP in current US dollars, so it includes inflation and changes in the exchange rate, just like the value of the shares.",
                 "Chinese shares are the iShares China Large-Cap ETF (FXI), which holds the largest Chinese companies listed in Hong Kong. US shares are the SPDR S&P 500 ETF (SPY). Both include dividends and are after the costs of the fund, which are higher for FXI."],
        "tabs": [line("Economy", "GDP of China and the United States", size, "number", 1, subtitle="GDP in US dollars, yearly, 2004 = 100, 2004 to 2025"),
                 line("Shares", "Value of Chinese and US shares", shares, "number", 1, subtitle="Value in US dollars with dividends, monthly, end of December 2004 = 100, to December 2025")],
    }

    # 2. growth against share prices per market
    def cross(a, b, frame=gdp):
        return pd.DataFrame({"growth": pace(frame, a, b), "share": (1 + pace(average, a, b)) / (1 + pace(cpi, a, b)) - 1}).dropna()

    now = cross(2000, 2025)
    few, rich = now[now.index.isin(emerging)], now[~now.index.isin(emerging)]
    long = Economics(start_date="1899-01-01", end_date="2015-12-31")
    century = yearly_index(long.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=8)).loc[1900:2015]
    complete = list(century.dropna(axis=1))
    total = yearly_index(long.get_gross_domestic_product(list(century), inflation_adjusted=True))
    head = yearly_index(long.get_real_gross_domestic_product_per_capita(list(century)))
    old = pd.DataFrame({"growth": pace(total, 1899, 2015)[complete], "share": per_year(century[complete])})
    old_person = pd.DataFrame({"growth": pace(head, 1899, 2015)[complete], "share": per_year(century[complete])})
    link = lambda t: [*(float(v) for v in stats.pearsonr(t.growth, t.share)), len(t), float(stats.spearmanr(t.growth, t.share)[0])]  # noqa: E731
    facts["markets"] = {"all": link(now), "emerging": link(few), "developed": link(rich), "century total": link(old), "century person": link(old_person), "without China": link(now.drop("China")),
                        "averages": {"emerging": few.mean().to_dict(), "developed": rich.mean().to_dict()}, "medians": {"emerging": few.median().to_dict(), "developed": rich.median().to_dict()},
                        "table": now.sort_values("growth").round(4).T.to_dict(), "century": old.round(4).T.to_dict(), "century pp": old_person.round(4).T.to_dict()}
    for a, b in ((2000, 2012), (2012, 2025)):
        t = cross(a, b)
        facts["markets"][f"{a}-{b}"] = {"all": link(t), "emerging": t[t.index.isin(emerging)].mean().to_dict(), "developed": t[~t.index.isin(emerging)].mean().to_dict()}
    real = "Share prices per year"
    period = "Share price index after inflation against real GDP, growth per year, yearly averages of 2000 to 2025"
    out["emg-markets"] = {
        "type": "tabs", "title": "Economic growth and share prices per country", "source": f"{GDP}; {OECD}, data to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), data to 2015",
        "note": ["The 47 markets are split by GDP per person in 2000. The 22 below $11,000 are called emerging here: " + ", ".join(sorted(emerging)) + ". Portugal, Greece and South Korea come just after them.",
                 "The share price indices are in local currency, without dividends, and are compared with consumer prices in each country. The returns since 1900 do include dividends, for the fifteen countries with a return in every year.",
                 f"Correlation between growth and share prices: {facts['markets']['emerging'][0]:.2f} for the emerging markets, {facts['markets']['developed'][0]:.2f} for the developed ones, {facts['markets']['all'][0]:.2f} for all 47 and {facts['markets']['century total'][0]:.2f} since 1900. Only the one for all 47 has a p-value below 0.05 ({facts['markets']['all'][1]:.2f})."],
        "tabs": [scatter("Emerging", "Growth and share prices in 22 emerging markets", few, real, ["China"], {"South Africa": "left", "Hungary": "top", "Brazil": "left", "Chile": "top", "Bulgaria": "bottom"}, subtitle=period),
                 scatter("Developed", "Growth and share prices in 25 developed markets", rich, real, ["United States"], {"Portugal": "bottomleft", "Germany": "top", "France": "bottom", "Sweden": "top", "Canada": "bottom", "Australia": "bottom", "New Zealand": "right", "United Kingdom": "left", "Netherlands": "bottom", "Switzerland": "left"}, subtitle=period),
                 scatter("1900 to 2015", "Growth and share returns in fifteen countries since 1900", old, "Return per year", ["United States"], {"Australia": "bottomleft", "United States": "topleft", "United Kingdom": "top"}, subtitle="Return with dividends after inflation against growth of real GDP, per year, 1900 to 2015")],
    }

    # 3. the market value of Chinese shares and their price
    answer = requests.get(WORLD_BANK, timeout=60).json()[1]
    ratio = pd.Series({int(r["date"]): r["value"] / 100 for r in answer if r["value"]}).sort_index()
    yuan = yearly_index(economics.get_gross_domestic_product("China", gmdb_source=True))["China"]
    index = Toolkit(["000001.SS", "399106.SZ"], start_date="2004-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None).get_historical_data(period="daily", rounding=10)["Close"]
    index = index.groupby(index.index.year).last()
    parts = pd.DataFrame({"Market value": ratio * yuan, "GDP": yuan, "Shenzhen index": index["399106.SZ"], "Shanghai index": index["000001.SS"]}).loc[2004:2025]
    grown = parts / parts.loc[2004]
    facts["value"] = {"end": grown.loc[2025].to_dict(), "ratio": [ratio[2004], ratio[2025]], "trillion yuan": [parts.loc[y, "Market value"] / 1e6 for y in (2004, 2005, 2006, 2007, 2025)],
                      "new with Shanghai": grown.loc[2025, "Market value"] / grown.loc[2025, "Shanghai index"], "new with Shenzhen": grown.loc[2025, "Market value"] / grown.loc[2025, "Shenzhen index"],
                      "2005-2007": (parts.loc[2007] / parts.loc[2005]).to_dict(), "2010-2025": (parts.loc[2025] / parts.loc[2010]).to_dict()}
    out["emg-value"] = {
        **{k: v for k, v in line("", "Market value, share prices and GDP of China", grown.drop(columns="Shenzhen index"), "multiple", 2).items() if k != "label"},
        "subtitle": "End of 2004 = 1x, in yuan, yearly to 2025", "source": f"World Bank, market capitalization of listed domestic companies; {GDP}; index prices via Yahoo Finance, data to 31 December 2025",
        "note": ["The market value covers the companies listed in mainland China and is the World Bank's share of GDP times nominal GDP. The index is the Shanghai Composite, which holds all shares of that exchange and leaves out dividends. The composite index of the smaller exchange in Shenzhen went from 315.8 to 2,531.6, or 8.0 times, and isn't in the chart because the source misses its years 2016 to 2023.",
                 f"Market value divided by the index gives the part that isn't a change in price: {facts['value']['new with Shanghai']:.1f} times with the index of Shanghai and {facts['value']['new with Shenzhen']:.1f} times with that of Shenzhen. It holds new listings and new shares of existing companies, next to small differences between the index and the market."],
    }

    # 4. sorting countries on growth that was known and on growth that still had to come
    returns = (december / december.shift(1)) / (cpi / cpi.shift(1)) - 1
    back = (gdp / gdp.shift(5)) ** 0.2 - 1
    back_old = (total / total.shift(5)) ** 0.2 - 1
    early = Economics(start_date="1890-01-01", end_date="2015-12-31").get_gross_domestic_product(list(century), inflation_adjusted=True)
    early = yearly_index(early)
    back_old = (early / early.shift(5)) ** 0.2 - 1
    tests = {"47 known": thirds(back.shift(1), returns, 2001, 2025), "47 coming": thirds(back.shift(-4), returns, 2001, 2021), "47 known to 2021": thirds(back.shift(1), returns, 2001, 2021),
             "emerging known": thirds(back.shift(1), returns, 2001, 2025, emerging), "emerging coming": thirds(back.shift(-4), returns, 2001, 2021, emerging),
             "century known": thirds(back_old.shift(1), century, 1900, 2015), "century coming": thirds(back_old.shift(-4), century, 1900, 2011), "century known to 2011": thirds(back_old.shift(1), century, 1900, 2011),
             "47 last year": thirds((gdp / gdp.shift(1) - 1).shift(1), returns, 2001, 2025)}
    facts["sorts"] = {k: {"per year": v[0].to_dict(), "t": v[1], "fast ahead": [v[2], v[3]]} for k, v in tests.items()}
    pair = lambda known, coming: pd.DataFrame({"Growth of the past five years": tests[known][0], "Growth of the five years to come": tests[coming][0]})  # noqa: E731
    out["emg-sorts"] = {
        "type": "tabs", "title": "Share returns of countries sorted by growth", "source": f"{GDP}; {OECD}, data to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), data to 2015",
        "note": ["At the start of every year the countries are ranked by the growth of real GDP and split in three groups of about the same size, and the bars show the average return of each group in that year, compounded. The past five years end with the year before. The five years to come start with the year itself, so the last ranking is made in 2021 (2011 in the long history).",
                 "Nobody could have made the second ranking at the time. It uses figures that only became known later and shows what knowing the future would have been worth.",
                 f"The t-values of the yearly difference between the fastest and the slowest third are {tests['47 known'][1]:.1f} and {tests['47 coming'][1]:.1f} for the 47 markets, {tests['emerging known'][1]:.1f} and {tests['emerging coming'][1]:.1f} for the emerging ones and {tests['century known'][1]:.1f} and {tests['century coming'][1]:.1f} since 1900, for past and coming growth.",
                 "The first two tabs use December share prices without dividends and the yearly average of consumer prices. The third includes dividends."],
        "tabs": [line("47 markets", "Share prices of 47 markets by growth", pair("47 known", "47 coming"), "percent", kind="bar", subtitle="Change of share prices after inflation per year, 2001 to 2025 (growth to come: to 2021)"),
                 line("Emerging", "Share prices of 22 emerging markets by growth", pair("emerging known", "emerging coming"), "percent", kind="bar", subtitle="Change of share prices after inflation per year, 2001 to 2025 (growth to come: to 2021)"),
                 line("Since 1900", "Share returns of sixteen countries by growth", pair("century known", "century coming"), "percent", kind="bar", subtitle="Return with dividends after inflation per year, 1900 to 2015 (growth to come: to 2011)")],
    }

    # 5. the period, and other ways to ask the question
    pot = (value[["VEIEX", "VFINX"]] / value.loc["1994-12", ["VEIEX", "VFINX"]] * 100).loc["1994-12":]
    pot.columns = ["Emerging markets fund", "US fund"]
    span = lambda a, b: {"multiple": (pot.loc[b] / pot.loc[a]).to_dict(), "per year": ((pot.loc[b] / pot.loc[a]) ** (12 / (pd.Period(b, "M") - pd.Period(a, "M")).n) - 1).to_dict()}  # noqa: E731
    facts["funds"] = {f"{a} {b}": span(a, b) for a, b in (("1994-12", "2025-12"), ("1994-12", "1999-12"), ("1999-12", "2009-12"), ("2009-12", "2025-12"))}
    facts["growth"] = {f"{a}-{b}": {"emerging": pace(gdp, a, b)[emerging].mean(), "median": pace(gdp, a, b)[emerging].median(), "United States": pace(gdp, a, b)["United States"], "faster than US": int((pace(gdp, a, b)[emerging] > pace(gdp, a, b)["United States"]).sum())} for a, b in ((1999, 2009), (2009, 2025))}
    more = list(ETFS.values())
    gdp12, person12 = yearly_index(economics.get_gross_domestic_product(more, inflation_adjusted=True)), yearly_index(economics.get_real_gross_domestic_product_per_capita(more))
    fund = ((value.loc["2025-12", list(ETFS)] / value.loc["2004-12", list(ETFS)]) ** (1 / 21) - 1).rename(index=ETFS)
    rows = {}
    for name, (one, two_) in {"2000-25": (now, cross(2000, 2025, person)), "2000-12": (cross(2000, 2012), cross(2000, 2012, person)), "2012-25": (cross(2012, 2025), cross(2012, 2025, person)),
                              "12 funds": tuple(pd.DataFrame({"growth": pace(g, 2004, 2025), "share": fund}) for g in (gdp12, person12)), "Since 1900": (old, old_person)}.items():
        rows[name] = {"GDP": link(one)[0], "GDP per person": link(two_)[0]}
        facts.setdefault("checks", {})[name] = [link(one), link(two_)]
    facts["fund returns"] = fund.to_dict()
    hk = Toolkit(["^HSCE"], start_date="2004-12-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None).get_historical_data(period="daily", rounding=10)["Close"].squeeze().dropna()
    facts["h shares"] = hk.iloc[-1] / hk.loc[:"2004-12-31"].iloc[-1]
    out["emg-checks"] = {
        "type": "tabs", "title": "The same test in other periods and with other measures", "source": f"{FUNDS[0].upper() + FUNDS[1:]}; {GDP}; {OECD}, data to 31 December 2025; Jordà-Schularick-Taylor Macrohistory Database (R6), data to 2015",
        "note": ["The funds are the Vanguard Emerging Markets Stock Index Fund (VEIEX) and the Vanguard 500 Index Fund (VFINX), in dollars, with dividends and after the costs of the fund. The emerging markets fund followed three different indices over the years.",
                 "The second tab has the correlation between the growth of the economy and share prices or returns per country. At 1 the order of countries is the same, at 0 there is no link. The first three groups are the share prices of the 47 markets after inflation, in local currency. The twelve funds are total returns in dollars from the end of 2004 to the end of 2025 of the US, China, Taiwan, South Korea, Japan, Germany, Hong Kong, Singapore, Malaysia, Mexico, Brazil and South Africa. The last group has fifteen countries from 1900 to 2015.",
                 "Correlations over 47 markets above about 0.29 have a p-value below 0.05. With twelve or fifteen countries that takes more than 0.5."],
        "tabs": [line("Funds", "Value of an emerging markets fund and a US fund", pot, "number", 1, log=True, subtitle="Value in US dollars with dividends, monthly, end of December 1994 = 100, log scale, to December 2025"),
                 line("Link with growth", "Correlation between growth and shares", pd.DataFrame(rows).T, "ratio", kind="bar", digits=2, subtitle="Correlation across countries, growth of real GDP and of real GDP per person")],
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
