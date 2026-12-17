"""The charts of /articles/stock-market-recovery-time.

Writes assets/data/article-charts/stock-market-recovery-time.json and nothing else. Robert Shiller's monthly US
stock market data, the yearly equity returns of the Jorda-Schularick-Taylor Macrohistory Database and Kenneth
French's daily US market return all come through the Finance Toolkit:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stock-market-recovery-time.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stock-market-recovery-time"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
END = "2025-12-31"
SHILLER = "Robert Shiller, US stock market data, data to December 2025"
JST = "Jordà-Schularick-Taylor Macrohistory Database (R6), data to 2020"
FRENCH = "Kenneth French Data Library, US stock market returns, data to 31 December 2025"


def episodes(value: pd.Series, threshold: float = 0.2) -> pd.DataFrame:
    """Every fall of at least `threshold` below a previous high: peak, low, depth and the month it was back."""
    vals, idx, out, peak, k = value.to_numpy(), value.index, [], 0, 0
    while k < len(vals):
        if vals[k] >= vals[peak]:
            peak, k = k, k + 1
            continue
        j = k
        while j < len(vals) and vals[j] < vals[peak]:
            j += 1
        low = peak + int(np.argmin(vals[peak:j]))
        depth = vals[low] / vals[peak] - 1
        if depth <= -threshold:
            out.append({"peak": idx[peak], "low": idx[low], "depth": depth, "back": idx[j] if j < len(vals) else None,
                        "falling": (low - peak) / 12, "recovering": (j - low) / 12 if j < len(vals) else None})
        peak, k = (j, j + 1) if j < len(vals) else (peak, len(vals))
    return pd.DataFrame(out)


def years_back(value: pd.Series, peak: str) -> float:
    after = value.loc[peak:]
    back = after[after >= after.iloc[0]].index[1:]
    return (back[0] - after.index[0]).n / 12


def back_for_good(value: pd.Series, peak: str):
    after = value.loc[peak:]
    below = after[after < after.iloc[0]]
    return below.index[-1] + 1


def spells(returns: pd.Series) -> list[tuple]:
    """Spells below a previous high in yearly returns: (peak year, year back or None, years, deepest fall)."""
    value = pd.concat([pd.Series([1.0], index=[returns.index[0] - 1]), (1 + returns).cumprod()])
    out, peak, top, under = [], value.index[0], value.iloc[0], False
    for year, x in value.items():
        if x >= top:
            if under:
                out.append((peak, year, year - peak, value.loc[peak:year].min() / top - 1))
            peak, top, under = year, x, False
        else:
            under = True
    if under:
        out.append((peak, None, value.index[-1] - peak, value.loc[peak:].min() / top - 1))
    return out


def chart(kind, label, title, frame, fmt="percent", digits=4, area=False, **extra) -> dict:
    series = [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame]
    if area:
        series = [{**s, "area": "down"} for s in series]
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt, "series": series, **extra}


def charts():
    out, facts = {}, {}
    economics = Economics(start_date="1871-01-01", end_date=END, rounding=8)
    shiller = economics.get_shiller_stock_market_data().astype(float)
    assert str(shiller.index[-1]) == "2025-12"
    real_total = shiller["Real Total Return Price"]
    measures = {
        "Price": shiller["Price"],
        "Price after inflation": shiller["Real Price"],
        "With dividends": shiller["Real Total Return Price"] * shiller["Consumer Price Index"],
        "With dividends, after inflation": real_total,
    }

    # 1. how far below its previous high the market stood in every month
    under = pd.DataFrame({"With dividends, after inflation": real_total / real_total.cummax() - 1})
    price_under = pd.DataFrame({"Price after inflation": shiller["Real Price"] / shiller["Real Price"].cummax() - 1})
    facts["under"] = {"share below": float((under.iloc[:, 0] < 0).mean()), "share 10%": float((under.iloc[:, 0] <= -0.1).mean()),
                      "share 20%": float((under.iloc[:, 0] <= -0.2).mean()), "December 2025": float(under.iloc[-1, 0]),
                      "price share 20%": float((price_under.iloc[:, 0] <= -0.2).mean()), "deepest": float(under.iloc[:, 0].min()),
                      "deepest month": str(under.iloc[:, 0].idxmin())}
    marks = [{"x": "1932-06", "label": "1932"}, {"x": "1974-12", "label": "1974"}, {"x": "2009-02", "label": "2009"}]
    out["smr-under"] = {
        "type": "tabs", "title": "US shares below their previous high", "source": SHILLER,
        "note": ["Each month shows how far the index stood below the highest level it had reached before, as a percentage of that high. Zero is a new high.",
                 "Shiller's prices are monthly averages of daily closes, so a fall and recovery within a few months, such as the one of early 2020, barely shows.",
                 f"With dividends and after inflation the index was below an earlier high in {facts['under']['share below']:.0%} of all months and at least 20% below it in {facts['under']['share 20%']:.0%}."],
        "tabs": [chart("line", "With dividends", "Fall below the previous high, with dividends, after inflation", under, subtitle="S&P Composite with dividends reinvested, deflated by consumer prices, monthly, January 1871 to December 2025", area=True, markers=marks),
                 chart("line", "Price only", "Fall below the previous high, price only, after inflation", price_under, subtitle="S&P Composite price, deflated by consumer prices, monthly, January 1871 to December 2025", area=True, markers=marks)],
    }

    # 2. every fall of 20% or more: how long it took to fall and to come back
    ep = episodes(real_total)
    ep["label"] = [str(p.year) for p in ep["peak"]]
    frame = ep.set_index("label")[["falling", "recovering"]].rename(columns={"falling": "Falling to the low", "recovering": "Back to the high"})
    ep["total"] = ep["falling"] + ep["recovering"]
    ep["cape"] = [shiller["CAPE"].get(p) for p in ep["peak"]]
    facts["episodes"] = [{k: (str(v) if isinstance(v, pd.Period) else v) for k, v in r.items()} for r in ep.to_dict("records")]
    facts["episodes summary"] = {"n": len(ep), "median total": float(ep["total"].median()), "median depth": float(ep["depth"].median()),
                                 "under five": int((ep["total"] < 5).sum()), "median recovering": float(ep["recovering"].median()),
                                 "corr depth total": float(np.corrcoef(-ep["depth"], ep["total"])[0, 1]),
                                 "corr cape total": float(ep.dropna(subset=["cape"])[["cape", "total"]].corr().iloc[0, 1])}
    depth_frame = ep.set_index("label")[["depth"]].rename(columns={"depth": "Deepest fall"})
    out["smr-falls"] = {
        "type": "tabs", "title": "Falls of 20% or more in US shares and how long they lasted", "source": SHILLER,
        "note": [f"A fall counts when the monthly index with dividends, after inflation, dropped at least 20% below its previous high. There were {len(ep)} from 1871 to 2025, each labelled by the year of its peak.",
                 "The time back runs from the low to the first month the index was at its old high again, even when it fell below that high later.",
                 f"Across these falls, the depth and the total time below the high had a correlation of {facts['episodes summary']['corr depth total']:.2f}; the cyclically adjusted P/E at the peak and the time below the high {facts['episodes summary']['corr cape total']:.2f}."],
        "tabs": [chart("bar", "Years", "Years from the peak to the low and from the low back to the high", frame, "number", 1, subtitle="S&P Composite with dividends, after inflation, monthly, falls of 20% or more, 1871 to 2025", stack=True, yname="Years"),
                 chart("bar", "Depth", "Deepest fall below the previous high", depth_frame, subtitle="S&P Composite with dividends, after inflation, monthly, falls of 20% or more, 1871 to 2025")],
    }

    # 3. the same three falls measured four ways
    peaks = {"1929": "1929-09", "1973": "1973-01", "2000": "2000-08"}
    four = pd.DataFrame({name: {k: years_back(series, p) for k, p in peaks.items()} for name, series in measures.items()})
    facts["four ways"] = four.T.to_dict()
    facts["back for good"] = {k: str(back_for_good(real_total, p)) for k, p in peaks.items()}
    facts["first back"] = {k: str(real_total.loc[p:][real_total.loc[p:] >= real_total[p]].index[1]) for k, p in peaks.items()}
    cpi = shiller["Consumer Price Index"]
    facts["cpi change"] = {"1929-09 to 1936-11": float(cpi["1936-11"] / cpi["1929-09"] - 1), "1973-01 to 1985-01": float(cpi["1985-01"] / cpi["1973-01"] - 1),
                           "2000-08 to 2013-05": float(cpi["2013-05"] / cpi["2000-08"] - 1)}
    facts["dividend yield"] = {"1932-06": float(shiller["Dividend"]["1932-06"] / shiller["Price"]["1932-06"]), "2000-08": float(shiller["Dividend"]["2000-08"] / shiller["Price"]["2000-08"])}
    out["smr-ways"] = {
        "type": "bar", "title": "Years back to the previous high, measured four ways", "source": SHILLER,
        "subtitle": "S&P Composite, monthly, from the peaks of September 1929, January 1973 and August 2000",
        "x": list(four.index), "format": "number", "yname": "Years",
        "series": [{"name": c, "data": [round(float(v), 1) for v in four[c]]} for c in four],
        "note": [f"The price is the monthly average of the S&P Composite and its forerunners. Measured on the daily close of the Dow Jones Industrial Average, the 1929 peak was regained in November 1954.",
                 f"Consumer prices were {-facts['cpi change']['1929-09 to 1936-11']:.0%} lower in November 1936 than in September 1929, and {facts['cpi change']['1973-01 to 1985-01']:.0%} higher in January 1985 than in January 1973.",
                 "Each bar runs from the peak to the first month the series was at or above its peak again."],
    }

    # 4. sixteen markets, yearly returns with dividends after inflation, 1871 to 2020
    jst = economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True).astype(float)
    jst.index = [p.year for p in jst.index]
    rows = {}
    for country in jst:
        returns = jst[country].dropna()
        if country == "Japan":
            parts = [returns.loc[:1945], returns.loc[1948:]]
        elif country == "France":
            parts = [returns.loc[1950:]]
        else:
            parts = [returns]
        found = [s for part in parts for s in spells(part)]
        closed = [s for s in found if s[1] is not None]
        still = [s for s in found if s[1] is None]
        longest = max(closed, key=lambda s: s[2])
        rows[country] = {"Longest wait, back by 2020": longest[2], "longest peak": longest[0], "longest back": longest[1], "longest depth": longest[3],
                         "Still below a high in 2020": still[-1][2] if still else None, "still peak": still[-1][0] if still else None, "still depth": still[-1][3] if still else None}
    table = pd.DataFrame(rows).T
    table["longest"] = table[["Longest wait, back by 2020", "Still below a high in 2020"]].astype(float).max(axis=1)
    table = table.sort_values("longest")
    mix = jst.mean(axis=1, skipna=True)
    mix_spells = spells(mix)
    us_spells = spells(jst["United States"].dropna())
    facts["markets"] = {"table": table.to_dict("index"), "median longest": float(table["longest"].median()),
                        "longer than US": int((table["longest"] > table.loc["United States", "longest"]).sum()),
                        "mix spells": [s for s in mix_spells if s[2] >= 5], "mix longest": max(s[2] for s in mix_spells),
                        "mix return": float((1 + mix).prod() ** (1 / len(mix)) - 1), "us return": float((1 + jst["United States"].dropna()).prod() ** (1 / len(jst["United States"].dropna())) - 1),
                        "us longest": max(s[2] for s in us_spells)}
    bars = table[["Longest wait, back by 2020", "Still below a high in 2020"]].astype(float)
    mix_value = (1 + mix).cumprod()
    us_value = (1 + jst["United States"].fillna(0)).cumprod()
    lines = pd.DataFrame({"Equal mix of 16 markets": mix_value / mix_value.cummax() - 1, "United States": us_value / us_value.cummax() - 1})
    out["smr-markets"] = {
        "type": "tabs", "title": "How long stock markets stayed below a previous high", "source": JST,
        "note": ["Yearly returns with dividends, after inflation, in local currency. A spell runs from the year-end of the high to the first year-end at or above it again; a market still below an earlier high at the end of 2020 gets a second bar with the years since that high.",
                 "Japan has no returns for 1946 and 1947, so its spells are counted before and after that gap. France is counted from 1950: in the occupation years its share prices and consumer prices were both controlled, and the peak of 1942 in the database is not comparable. Germany's longest spell starts at the end of 1923, in its hyperinflation, when real share values in the database are hard to compare with the years around it.",
                 f"The equal mix averages the yearly returns of the markets with data in each year. Its longest spell below a high was {facts['markets']['mix longest']} years, against {facts['markets']['us longest']} for the United States on the same yearly data."],
        "tabs": [chart("bar", "Longest wait", "Longest time below a previous high, by market", bars, "number", 0, subtitle="Years, stock market with dividends after inflation, yearly, 1871 to 2020 (later start for some markets)", yname="Years"),
                 chart("line", "Equal mix", "Fall below the previous high, equal mix of 16 markets and the United States", lines, subtitle="Stock markets with dividends after inflation, local currency, yearly, 1871 to 2020")],
    }

    # 5. the traps: daily data, a saver who kept buying, and back once versus back for good
    daily = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip")
    daily = daily[~daily.index.duplicated()].loc[:END]
    market = daily["Mkt-RF"] + daily["RF"]
    value = (1 + market).cumprod()
    falls = {}
    for name, (a, z) in {"1987": ("1987-01-01", "1990-12-31"), "2020": ("2020-01-01", "2021-12-31"), "2022": ("2022-01-01", END)}.items():
        x = value.loc[a:z]
        low = x.idxmin()
        peak = x.loc[:low].idxmax()
        back = x.loc[low:][x.loc[low:] >= x[peak]].index[0]
        falls[name] = {"peak": str(peak), "low": str(low), "depth": float(x[low] / x[peak] - 1), "trading days": len(x.loc[peak:back]) - 1, "back": str(back)}
    monthly = real_total.loc["2019-12":"2020-12"]
    facts["daily"] = {**falls, "shiller 2020 fall": float((monthly / monthly.cummax() - 1).min())}
    window = value.loc["2020-01-02":"2020-12-31"]
    daily_frame = pd.DataFrame({"Daily close": window / window.cummax() - 1})
    month_mean = (window.groupby(window.index.asfreq("M")).mean())
    month_frame = (month_mean / month_mean.cummax() - 1)

    savers = {}
    for name, (peak, low) in {"1916": ("1916-11", "1920-12"), "1929": ("1929-09", "1932-06"), "1937": ("1937-02", "1942-04"),
                              "1973": ("1973-01", "1974-12"), "2000": ("2000-08", "2009-03")}.items():
        sub = real_total.loc[peak:]
        paid = pd.Series(np.arange(1, len(sub) + 1), index=sub.index, dtype=float)
        worth = (1 / sub).cumsum() * sub
        ok = (worth >= paid) & (sub.index >= pd.Period(low, "M"))
        saver = (ok[ok].index[0] - pd.Period(peak, "M")).n / 12
        savers[name] = {"Lump sum at the peak": years_back(real_total, peak), "The same amount every month from the peak": saver,
                        "saver worst": float((worth / paid - 1).loc[:ok[ok].index[0]].min())}
    saver_frame = pd.DataFrame(savers).T[["Lump sum at the peak", "The same amount every month from the peak"]]
    facts["savers"] = savers
    out["smr-traps"] = {
        "type": "tabs", "title": "Two other ways to measure the wait", "source": "Robert Shiller, US stock market data; Kenneth French Data Library, US stock market returns; data to December 2025",
        "note": ["The saver puts the same amount, after inflation, into the index with dividends every month from the peak, and is back when the account is worth at least what was put in, counted from the month of the low. The lump sum is the time from the peak back to the old high.",
                 f"The daily line uses Kenneth French's US market return with dividends, before inflation. On daily closes the market fell {-falls['2020']['depth']:.0%} from February to March 2020 and was back {falls['2020']['trading days']} trading days after the peak; Shiller's monthly averages, after inflation, show a fall of {-facts['daily']['shiller 2020 fall']:.0%}."],
        "tabs": [chart("bar", "A monthly saver", "Years back to break-even, lump sum against a monthly saver", saver_frame, "number", 1, subtitle="S&P Composite with dividends, after inflation, monthly, falls of 20% or more that took over five years, by year of the peak", yname="Years"),
                 chart("line", "Daily against monthly, 2020", "Fall below the previous high in 2020, daily close and monthly average", pd.DataFrame({"Daily close": daily_frame["Daily close"]}), subtitle="US stock market with dividends, before inflation, daily, January to December 2020",
                       area=True, markers=[{"x": "2020-03-23", "label": "Low"}])],
    }
    facts["month frame 2020"] = {str(k): v for k, v in month_frame.to_dict().items()}
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))
