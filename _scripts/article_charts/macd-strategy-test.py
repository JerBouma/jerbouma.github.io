"""The charts of /articles/macd-strategy-test.

Writes assets/data/article-charts/macd-strategy-test.json and nothing else. The daily closes of the S&P 500
and four other indices and their Moving Average Convergence Divergence come through the Finance Toolkit, the
daily returns of the US stock market and of Treasury bills from Kenneth French's factor file:

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/macd-strategy-test.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "macd-strategy-test"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
START, END, SPLIT, COST = "1928-03-01", "2025-12-31", "1979-01-01", 0.001
SOURCE = "S&P Dow Jones Indices, daily closes of the S&P 500 via Yahoo Finance; Kenneth French Data Library, US stock market and Treasury bill returns, data to 31 December 2025"
PERIOD = "March 1928 to December 2025"
HOLD, RULE, MIX = "Held all the time", "MACD rule", "Fixed mix"
BEFORE, AFTER = "1928 to 1978", "1979 to 2025"
OTHERS = {"^GSPC": "S&P 500", "^N225": "Nikkei 225", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^HSI": "Hang Seng"}
FALLS = {"1929 to 1932": ("1929-09-03", "1932-06-01"), "October 1987": ("1987-10-01", "1987-10-30"), "2000 to 2002": ("2000-03-24", "2002-10-09"),
         "2007 to 2009": ("2007-10-09", "2009-03-09"), "Early 2020": ("2020-02-19", "2020-03-23"), "2022": ("2022-01-03", "2022-10-12")}


def french(name: str) -> tuple[pd.Series, pd.Series]:
    data = obtain_fama_and_french_dataset(KEN_FRENCH_URL + name)
    data = data[~data.index.duplicated()].loc[:END]
    return data["Mkt-RF"] + data["RF"], data["RF"]


def macd_frame(toolkit, **settings) -> pd.DataFrame:
    frame = toolkit.technicals.get_moving_average_convergence_divergence(close_column="Close", **settings)
    frame.columns = [c[0] if isinstance(c, tuple) else c for c in frame.columns]
    return frame


def position(macd, days, delay=1, line="Signal Line") -> pd.Series:
    """1 while the MACD line closed above the signal line (or above zero), earning from the close `delay` days on."""
    above = macd["MACD Line"] > (0 if line == "zero" else macd[line])
    return above.astype(float).reindex(days).ffill().shift(delay)


def follow(held, market, bills, cost=COST) -> pd.Series:
    return held * market + (1 - held) * bills - held.diff().abs().fillna(0) * cost


def days_per_year(returns) -> float:
    return len(returns) / (((returns.index[-1].to_timestamp() - returns.index[0].to_timestamp()).days + 1) / 365.25)


def yearly(returns) -> float:
    return (1 + returns).prod() ** (days_per_year(returns) / len(returns)) - 1


def largest_fall(returns) -> float:
    value = (1 + returns).cumprod()
    return float((value / np.maximum(value.cummax(), 1) - 1).min())


def t_gap(a, b) -> float:
    """t-value of the mean daily difference between two return series."""
    d = np.log1p(a) - np.log1p(b)
    return float(d.mean() / d.std() * len(d) ** 0.5)


def lead(held, market, bills, cost=COST) -> float:
    """The rule's compound return per year minus a fixed mix with the same average share in shares."""
    s = held.mean()
    return yearly(follow(held, market, bills, cost)) - yearly(s * market + (1 - s) * bills)


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    key = os.environ["FINANCIAL_MODELING_PREP_KEY"]
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
    macd = macd_frame(toolkit).reindex(close.index)
    all_market, all_bills = french("F-F_Research_Data_Factors_daily_CSV.zip")
    held = position(macd, all_market.index).loc[START:END]
    market, bills = all_market.loc[START:END], all_bills.loc[START:END]
    assert not held.isna().any() and not market.isna().any()
    rule = follow(held, market, bills)
    share = held.mean()
    mix = share * market + (1 - share) * bills

    # 1. the rule against holding and the fixed mix, and six large falls
    value = pd.DataFrame({HOLD: market, RULE: rule, MIX: mix}).add(1).cumprod() * 100
    falls = value / value.cummax().clip(lower=100) - 1
    month = value.index.asfreq("M")
    switches = held.diff().abs().fillna(0)
    facts["value"] = {"share": share, "switches a year": float(switches.sum() / (len(held) / days_per_year(held)))}
    for name, (a, z) in {"all": (START, END), "before": (START, "1978-12-31"), "after": (SPLIT, END)}.items():
        h, m, b = held[a:z], market[a:z], bills[a:z]
        s = h.mean()
        fixed = s * m + (1 - s) * b
        net, gross = follow(h, m, b), follow(h, m, b, 0)
        facts["value"][name] = {"hold": yearly(m), "rule": yearly(net), "gross": yearly(gross), "mix": yearly(fixed), "t net-mix": t_gap(net, fixed), "t gross-mix": t_gap(gross, fixed),
                                "fall hold": largest_fall(m), "fall rule": largest_fall(net), "fall mix": largest_fall(fixed), "vol rule": net.std() * days_per_year(net) ** 0.5, "vol hold": m.std() * days_per_year(m) ** 0.5}
    runs = held.groupby((held.diff().fillna(0) != 0).cumsum())
    stays = pd.DataFrame([(str(k.index[0]), len(k), (1 + market[k.index]).prod() - 1) for _, k in runs if k.iloc[0] == 1], columns=["start", "days", "market"])
    facts["value"]["stays in shares"] = {"n": len(stays), "median days": float(stays.days.median()), "lost from 1979": float((stays[stays.start >= SPLIT].market < 0).mean()), "lost to 1978": float((stays[stays.start < SPLIT].market < 0).mean())}
    episodes = pd.DataFrame({name: {"US stock market": (1 + market[a:z]).prod() - 1, RULE: (1 + rule[a:z]).prod() - 1, MIX: (1 + mix[a:z]).prod() - 1} for name, (a, z) in FALLS.items()}).T
    facts["value"]["falls"] = episodes.to_dict("index")
    facts["value"]["in shares during falls"] = {name: float(held[a:z].mean()) for name, (a, z) in FALLS.items()}
    facts["value"]["S&P 500 on 19 October 1987"] = float(close.pct_change().loc["1987-10-19"])
    facts["value"]["cross below"] = str(macd.index[(macd["MACD Line"] < macd["Signal Line"]) & (macd["MACD Line"] >= macd["Signal Line"]).shift(1, fill_value=False)].to_series().loc["1987-09-01":"1987-10-19"].iloc[-1])
    markers = [{"x": "1987-10", "label": "Black Monday"}, {"x": "2020-02", "label": "Pandemic"}]
    out["mcx-value"] = {
        "type": "tabs", "title": "The MACD rule against holding US shares", "source": SOURCE,
        "note": [f"The rule holds the US stock market while the MACD line of the S&P 500 (12- and 26-day exponential averages) closed above its 9-day signal line, and one-month Treasury bills otherwise. It switches at the close of the day the lines cross and earns the return from the next day. Each switch costs {COST:.1%}. Returns include dividends and are before taxes and inflation.",
                 f"The fixed mix holds {share:.0%} shares and {1 - share:.0%} Treasury bills every day, the same average amount in shares as the rule, without costs. Over the whole period the rule earned {facts['value']['all']['rule']:.1%} a year, holding shares {facts['value']['all']['hold']:.1%} and the fixed mix {facts['value']['all']['mix']:.1%}; the rule's gap to the mix has a t-value of {facts['value']['all']['t net-mix']:.1f}, and from 1979 {facts['value']['after']['t net-mix']:.1f}.",
                 f"The largest falls are between daily values: {-facts['value']['all']['fall rule']:.0%} for the rule, {-facts['value']['all']['fall hold']:.0%} for holding shares and {-facts['value']['all']['fall mix']:.0%} for the mix. From 1979 the rule fell {-facts['value']['after']['fall rule']:.0%} at its worst and the mix {-facts['value']['after']['fall mix']:.0%}.",
                 "In the third tab each fall runs from the S&P 500's peak to its low, and the returns are those of the US stock market, the rule and the mix over those days."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value.groupby(month).last(), "price", 2, subtitle=f"Dividends reinvested, logarithmic scale, end of month, {PERIOD}", log=True, markers=markers),
                 chart("line", "Fall from the peak", "Fall from the previous peak", falls.groupby(month).last(), subtitle=f"Share of the highest value before, end of month, {PERIOD}", markers=markers),
                 chart("bar", "Six falls", "Return during six large falls of the S&P 500", episodes, subtitle="Compound return with dividends, from the index's peak to its low, 1929 to 2022")],
    }

    # 2. the lead over the fixed mix by decade
    decades = {"1928 to 1939": ("1928-03-01", "1939-12-31"), **{f"{d}s": (f"{d}-01-01", f"{d + 9}-12-31") for d in range(1940, 2020, 10)}, "2020 to 2025": ("2020-01-01", END)}
    by_decade = pd.DataFrame({name: {"Before costs": lead(held[a:z], market[a:z], bills[a:z], 0), f"After {COST:.1%} a switch": lead(held[a:z], market[a:z], bills[a:z])} for name, (a, z) in decades.items()}).T
    facts["decades"] = by_decade.to_dict("index")
    out["mcx-decades"] = {
        **chart("bar", "", "Return of the MACD rule minus a fixed mix, by decade", by_decade), "cards": False,
        "subtitle": "Difference in compound return per year, percentage points, March 1928 to December 2025", "source": SOURCE,
        "markers": [{"x": "1970s", "label": "Appel's MACD"}],
        "note": ["In each decade the rule is compared with a fixed mix that holds the rule's average share in shares in that decade, with the rest in Treasury bills, without costs.",
                 f"Before costs the rule was ahead of the mix in every decade up to the 1980s and behind it in every decade from the 1990s. From 1979 the gap before costs has a t-value of {facts['value']['after']['t gross-mix']:.1f}, up to 1978 {facts['value']['before']['t gross-mix']:.1f}.",
                 "Gerald Appel developed the MACD in the late 1970s."],
    }
    del out["mcx-decades"]["label"]

    # 3. trading a day later, and the cost of a switch
    rows, facts["timing"] = {}, {}
    spans = {BEFORE: (START, "1978-12-31"), AFTER: (SPLIT, END)}
    late = position(macd, all_market.index, delay=2).loc[START:END]
    for name, (a, z) in spans.items():
        m, b = market[a:z], bills[a:z]
        h0, h1 = held[a:z], late[a:z]
        rows[name] = {"At the close of the signal": yearly(follow(h0, m, b)), "One day later": yearly(follow(h1, m, b)), MIX: yearly(h0.mean() * m + (1 - h0.mean()) * b)}
        facts["timing"][name] = {**rows[name], "gross at close": yearly(follow(h0, m, b, 0)), "gross a day later": yearly(follow(h1, m, b, 0)),
                                 "t a day later vs mix": t_gap(follow(h1, m, b), h1.mean() * m + (1 - h1.mean()) * b),
                                 "autocorrelation French": float(m.autocorr()), "autocorrelation S&P 500": float(close.pct_change().loc[a:z].autocorr())}
        for label, h in (("at close", h0), ("a day later", h1)):
            lo, hi = 0.0, 0.02
            for _ in range(50):
                lo, hi = ((lo + hi) / 2, hi) if lead(h, m, b, (lo + hi) / 2) > 0 else (lo, (lo + hi) / 2)
            facts["timing"][name][f"break-even {label}"] = lo
    index_return = close.pct_change().reindex(all_market.index)
    for name, (a, z) in spans.items():
        m, b = index_return[a:z].fillna(0), bills[a:z]
        h0, h1 = held[a:z], late[a:z]
        facts["timing"][name]["on the S&P 500's price"] = {"at close": yearly(follow(h0, m, b)), "a day later": yearly(follow(h1, m, b)), "mix": yearly(h0.mean() * m + (1 - h0.mean()) * b),
                                                            "t at close": t_gap(follow(h0, m, b), h0.mean() * m + (1 - h0.mean()) * b)}
    timing = pd.DataFrame(rows)
    costs = [step / 2000 for step in range(9)]
    by_cost = pd.DataFrame({f"{c:.2%}": {name: lead(held[a:z], market[a:z], bills[a:z], c) for name, (a, z) in spans.items()} for c in costs}).T
    out["mcx-timing"] = {
        "type": "tabs", "title": "The MACD rule by the moment of the trade and the cost of a switch", "source": SOURCE,
        "note": [f"At the close of the signal, the rule switches at the close of the day the lines cross. One day later, it switches at the next day's close. Each switch costs {COST:.1%} in the first tab. The fixed mix holds the rule's average share in shares, without costs.",
                 f"Up to 1978 the rule trading one day later was ahead of the mix by a gap with a t-value of {facts['timing'][BEFORE]['t a day later vs mix']:.1f}, which could be chance. The rule at the close of the signal came out equal to the mix at a cost of {facts['timing'][BEFORE]['break-even at close']:.2%} a switch up to 1978, and one day later at {facts['timing'][BEFORE]['break-even a day later']:.2%}.",
                 f"The day-to-day moves of French's market return had a correlation of {facts['timing'][BEFORE]['autocorrelation French']:.2f} with the day before up to 1978 and {facts['timing'][AFTER]['autocorrelation French']:.2f} from 1979. For the S&P 500's own price it was {facts['timing'][BEFORE]['autocorrelation S&P 500']:.2f} up to 1978.",
                 f"Traded on the S&P 500's own price, without dividends, the rule earned {facts['timing'][BEFORE]['on the S&P 500' + chr(39) + 's price']['at close']:.1%} a year up to 1978 at the close of the signal and {facts['timing'][BEFORE]['on the S&P 500' + chr(39) + 's price']['a day later']:.1%} one day later, against {facts['timing'][BEFORE]['on the S&P 500' + chr(39) + 's price']['mix']:.1%} for the mix; the lead at the close has a t-value of {facts['timing'][BEFORE]['on the S&P 500' + chr(39) + 's price']['t at close']:.1f}."],
        "tabs": [chart("bar", "Moment of the trade", "Return per year by the moment of the trade", timing, subtitle=f"Compound return with dividends, after {COST:.1%} a switch, March 1928 to December 1978 and January 1979 to December 2025", cards=False),
                 {**chart("line", "Cost of a switch", "Return of the rule minus a fixed mix, by the cost of a switch", by_cost), "xname": "Cost per switch",
                  "subtitle": "Difference in compound return per year, percentage points, trading at the close of the signal"}],
    }
    facts["timing"]["by cost"] = by_cost.to_dict("index")
    keep = ~market.loc[SPLIT:].index.isin(pd.PeriodIndex(["1987-10-19"], freq="D"))
    h, m, b = held.loc[SPLIT:][keep], market.loc[SPLIT:][keep], bills.loc[SPLIT:][keep]
    facts["timing"]["from 1979 without 19 October 1987"] = {"gross": yearly(follow(h, m, b, 0)), "net": yearly(follow(h, m, b)), "mix": yearly(h.mean() * m + (1 - h.mean()) * b)}

    # 4. other settings and other markets
    grid = {}
    for short, long_, signal_ in ((12, 26, 9), (8, 17, 9), (5, 35, 5), (19, 39, 9)):
        other = macd if (short, long_, signal_) == (12, 26, 9) else macd_frame(toolkit, short_window=short, long_window=long_, signal_window=signal_).reindex(close.index)
        for line, label in (("Signal Line", ""), ("zero", " zero")):
            h = position(other, all_market.index, line=line)
            row = {}
            for name, (a, z) in spans.items():
                row[name] = lead(h[a:z], market[a:z], bills[a:z])
                row[name + " before costs"] = lead(h[a:z], market[a:z], bills[a:z], 0)
                row[name + " switches a year"] = float(h[a:z].diff().abs().sum() / (len(h[a:z]) / days_per_year(h[a:z])))
            grid[f"{short}/{long_}/{signal_}{label}"] = row
    grid = pd.DataFrame(grid).T
    facts["grid"] = grid.to_dict("index")
    markets, facts["markets"] = {}, {}
    for ticker, name in OTHERS.items():
        one = Toolkit([ticker], api_key=key, start_date="1989-01-01", end_date=END, enforce_source="YahooFinance", benchmark_ticker=None, progress_bar=False)
        price = one.get_historical_data(period="daily")["Close"].squeeze().dropna()
        level = macd_frame(one).reindex(price.index)
        returns = price.pct_change().loc["1990-01-01":END]
        h = position(level, price.index).loc[returns.index]
        cash = returns * 0
        markets[name] = {"Before costs": lead(h, returns, cash, 0), f"After {COST:.1%} a switch": lead(h, returns, cash)}
        facts["markets"][name] = {**markets[name], "hold": yearly(returns), "t after costs": t_gap(follow(h, returns, cash), h.mean() * returns)}
    markets = pd.DataFrame(markets).T
    out["mcx-checks"] = {
        "type": "tabs", "title": "The MACD rule with other settings and in other markets", "source": SOURCE.replace("the S&P 500", "the S&P 500, Nikkei 225, FTSE 100, DAX and Hang Seng"),
        "note": [f"In the first tab each version of the rule is compared with a fixed mix that holds the same average amount in shares, and each switch costs {COST:.1%}. The settings are the fast average, the slow average and the signal line in days, and whether the rule trades on the signal line or, marked zero, on the MACD line crossing zero.",
                 "In the second tab the rule trades each index on its own MACD from January 1990, on price returns without dividends in the index's own currency, and holds cash at no interest when out, against a fixed mix of the index and cash.",
                 f"In Hong Kong the lead after costs has a t-value of {facts['markets']['Hang Seng']['t after costs']:.1f}, which could be chance."],
        "tabs": [chart("bar", "Other settings", "Return of the rule minus a fixed mix, by setting", grid[[BEFORE, AFTER]], subtitle=f"Difference in compound return per year after {COST:.1%} a switch, percentage points, March 1928 to December 1978 and January 1979 to December 2025"),
                 chart("bar", "Other markets", "Return of the rule minus a fixed mix in five markets", markets, subtitle="Difference in compound price return per year, percentage points, own currency, January 1990 to December 2025")],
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
