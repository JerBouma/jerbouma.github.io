"""The charts of /articles/rebalancing-bonus.

Writes assets/data/article-charts/rebalancing-bonus.json and nothing else. The US stock returns and the ten-year
Treasury yield come from Robert Shiller's data, the yearly real returns of shares and government bonds in 16 markets
from the Jorda-Schularick-Taylor Macrohistory Database, both through the Finance Toolkit:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/rebalancing-bonus.py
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

SLUG = "rebalancing-bonus"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Robert Shiller, US stock market data (S&P Composite with dividends, ten-year Treasury yield); data to 31 December 2025"
JST_SOURCE = "Jordà-Schularick-Taylor Macrohistory Database (R6), yearly real returns in 16 markets, data to 2020"
REBALANCED, HELD = "Rebalanced every January", "Never rebalanced"
MIX = np.array([0.6, 0.4])
SPAN = 20
COST = 0.002


def us_returns() -> pd.DataFrame:
    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data(rounding=None)
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    total = shiller["Real Total Return Price"] * shiller["Consumer Price Index"]
    rate = shiller["Long Interest Rate"]
    half = rate / 2
    bonds = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
    return pd.DataFrame({"Stocks": total.pct_change(), "Bonds": bonds}).loc["1871-02":"2025-12"]


def follow(returns: pd.DataFrame, weights, rule="january", band=None, cost=0.0):
    """Portfolio return per period and the weights at its start. rule: 'january', 'every third january',
    'band' (back to the mix when a weight is more than band away), 'never'; for yearly data 'january' is every year."""
    weights = np.asarray(weights, dtype=float)
    value, out, held, traded = weights.copy(), [], [], 0.0
    yearly = not isinstance(returns.index, pd.PeriodIndex)
    for i, (when, r) in enumerate(returns.iterrows()):
        current = value / value.sum()
        if i > 0 and rule != "never":
            if rule == "band":
                go = np.abs(current - weights).max() > band
            elif yearly:
                go = True
            elif rule == "january":
                go = when.month == 1
            else:
                go = when.month == 1 and when.year % 3 == 0
            if go:
                turnover = np.abs(current - weights).sum()
                traded += turnover
                value = value.sum() * (1 - turnover * cost) * weights
                current = weights
        held.append(current)
        start = value.sum()
        value = value * (1 + r.to_numpy())
        out.append(value.sum() / start - 1)
    years = len(returns) / (1 if yearly else 12)
    return pd.Series(out, index=returns.index), pd.DataFrame(held, index=returns.index, columns=returns.columns), traded / years


def per_year(x, periods=12):
    x = x.dropna()
    return (1 + x).prod() ** (periods / len(x)) - 1


def largest_fall(x):
    value = (1 + x).cumprod()
    return (value / np.maximum(value.cummax(), 1) - 1).min()


def formula(returns: pd.DataFrame, weights=MIX):
    """Half the weighted average variance minus the portfolio variance, from calendar-year returns."""
    yearly = (1 + returns).groupby(returns.index.year).prod() - 1
    cov = yearly.cov().to_numpy()
    return 0.5 * (weights @ np.diag(cov) - weights @ cov @ weights)


def chart(kind, label, title, frame, fmt="percent", digits=5, **extra) -> dict:
    return {"type": kind, "label": label, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
            "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}


def charts():
    out, facts = {}, {}
    data = us_returns()
    stocks, bonds = per_year(data["Stocks"]), per_year(data["Bonds"])
    rebalanced, _, traded = follow(data, MIX)
    held_r, held_w, _ = follow(data, MIX, "never")

    # 1. the value of 100 dollars and the share in stocks
    value = 100 * (1 + pd.DataFrame({REBALANCED: rebalanced, HELD: held_r})).cumprod()
    _, rebalanced_w, _ = follow(data, MIX)
    shares = pd.DataFrame({REBALANCED: rebalanced_w["Stocks"], HELD: held_w["Stocks"]})
    facts["whole"] = {
        "stocks": stocks, "bonds": bonds, "weighted": 0.6 * stocks + 0.4 * bonds, "gap stocks bonds": stocks - bonds,
        "rebalanced": per_year(rebalanced), "held": per_year(held_r),
        "volatility": {"rebalanced": rebalanced.std() * 12**0.5, "held": held_r.std() * 12**0.5, "stocks": data["Stocks"].std() * 12**0.5},
        "largest fall": {"rebalanced": largest_fall(rebalanced), "held": largest_fall(held_r), "stocks": largest_fall(data["Stocks"])},
        "held share": {str(y): held_w["Stocks"].loc[f"{y}-01"] for y in (1880, 1900, 1929, 1950, 2000, 2025)},
        "held share 90 from": str(held_w["Stocks"][held_w["Stocks"] > 0.9].index[0]),
        "end value": value.iloc[-1].to_dict(), "traded per year": traded,
    }
    markers = [{"x": "1929-09", "label": "1929"}, {"x": "2000-08", "label": "2000"}]
    out["reb-value"] = {
        "type": "tabs", "title": "A 60/40 portfolio, rebalanced and left alone", "source": SOURCE,
        "note": ["Both portfolios start in January 1871 with 60% in US shares and 40% in ten-year Treasury bonds. The rebalanced one is set back to 60/40 at the start of every January, and the other is never touched.",
                 "Shiller's share prices and yields are monthly averages of daily values. The bond return is that of a ten-year Treasury bond bought at par each month at his yield. Returns include dividends and coupons, before costs and taxes, and are not adjusted for inflation."],
        "tabs": [chart("line", "Value of $100", "Value of $100", value, "price", 2, subtitle="Logarithmic scale, end of month, February 1871 to December 2025", log=True, markers=markers),
                 chart("line", "Share in stocks", "Share of the portfolio in stocks", shares, subtitle="Start of month, February 1871 to December 2025", markers=markers)],
    }

    # 2. the bonus against the average of the parts, and the formula, by period
    periods = {"1871-1992": ("1871", "1992"), "1993-2025": ("1993", "2025"), "1871-2025": ("1871", "2025")}
    table, period_facts = {}, {}
    for name, (a, z) in periods.items():
        part = data.loc[a:z]
        r, _, _ = follow(part, MIX)
        weighted = 0.6 * per_year(part["Stocks"]) + 0.4 * per_year(part["Bonds"])
        table[name] = {"Measured": per_year(r) - weighted, "Booth and Fama formula": formula(part)}
        period_facts[name] = {"rebalanced": per_year(r), "weighted": weighted, **table[name]}
    table = pd.DataFrame(table).T
    facts["bonus"] = period_facts
    level = pd.DataFrame({"Return per year": pd.Series({"Stocks": stocks, "Bonds": bonds, "60/40 average of the two": 0.6 * stocks + 0.4 * bonds,
                                                        REBALANCED: per_year(rebalanced), HELD: per_year(held_r)})})
    out["reb-bonus"] = {
        "type": "tabs", "title": "The rebalancing bonus of a 60/40 portfolio", "source": SOURCE,
        "note": ["The 60/40 average of the two is 60% of the compound return of shares plus 40% of that of bonds. The bonus is what the portfolio rebalanced every January returned above that average.",
                 "The formula of David Booth and Eugene Fama (1992) is half the difference between the weighted average of the two variances and the variance of the portfolio, here from calendar-year returns. 1993 to 2025 is the data after their paper."],
        "tabs": [chart("bar", "1871-2025", "Return per year, 1871 to 2025", level, subtitle="Compound return per year, February 1871 to December 2025"),
                 chart("bar", "By period", "Bonus per year above the average of the two", table, subtitle="Percentage points per year, measured and from the formula, 1871 to 2025")],
    }

    # 3. twenty-year spans: rebalanced against left alone, at the start mix and at the same average share in stocks
    rows = {}
    for start in range(1871, 2025 - SPAN + 2):
        part = data.loc[f"{start}-01" if start > 1871 else "1871-02":f"{start + SPAN - 1}-12"]
        r, _, _ = follow(part, MIX)
        h, w, _ = follow(part, MIX, "never")
        average = w["Stocks"].mean()
        same, _, _ = follow(part, [average, 1 - average])
        rows[start] = {"plain": per_year(r) - per_year(h), "same": per_year(same) - per_year(h), "average share": average,
                       "spread": per_year(part["Stocks"]) - per_year(part["Bonds"]),
                       "volatility gap same": same.std() * 12**0.5 - h.std() * 12**0.5, "volatility gap plain": r.std() * 12**0.5 - h.std() * 12**0.5}
    spans = pd.DataFrame(rows).T
    label = lambda s: f"{s}-{s + SPAN - 1}"
    wide = spans["spread"] > 0.05
    facts["spans"] = {
        "count": len(spans), "same ahead": (spans["same"] > 0).mean(), "same median": spans["same"].median(),
        "same worst": [str(spans["same"].idxmin()), spans["same"].min()], "same best": [str(spans["same"].idxmax()), spans["same"].max()],
        "plain ahead": (spans["plain"] > 0).mean(), "plain median": spans["plain"].median(), "plain mean": spans["plain"].mean(),
        "plain worst": [str(spans["plain"].idxmin()), spans["plain"].min(), spans.loc[spans["plain"].idxmin(), "spread"]],
        "correlation": spans["plain"].corr(spans["spread"]), "spread over 5": int(wide.sum()),
        "plain ahead when spread over 5": (spans.loc[wide, "plain"] > 0).mean(), "plain ahead when spread under 5": (spans.loc[~wide, "plain"] > 0).mean(),
        "volatility gap plain median": spans["volatility gap plain"].median(), "volatility gap same median": spans["volatility gap same"].median(),
        "same ahead from 1973": (spans.loc[1973:, "same"] > 0).mean(), "average share median": spans["average share"].median(),
    }
    for other in (10, 30):
        gaps = []
        for start in range(1871, 2025 - other + 2):
            part = data.loc[f"{start}-01" if start > 1871 else "1871-02":f"{start + other - 1}-12"]
            h, w, _ = follow(part, MIX, "never")
            average = w["Stocks"].mean()
            gaps.append(per_year(follow(part, [average, 1 - average])[0]) - per_year(h))
        facts["spans"][f"{other} years ahead"] = float(np.mean(np.array(gaps) > 0))
    bars = spans[["same"]].rename(columns={"same": "Rebalanced minus left alone"})
    bars.index = [label(s) for s in bars.index]
    points = [{"name": label(s), "x": round(float(row["spread"]), 5), "y": round(float(row["plain"]), 5)} for s, row in spans.iterrows()]
    out["reb-spans"] = {
        "type": "tabs", "title": "Rebalanced against left alone over 20 years", "source": SOURCE,
        "note": ["Each span starts in January with 60% in shares and 40% in bonds. The fair comparison rebalances every January to the average share in stocks that the untouched portfolio had over the same 20 years, so both carry about the same risk. That average is only known afterwards; it is a way to measure, not a rule anyone could follow.",
                 f"In the second tab both start at 60/40, so the untouched portfolio carries more shares. The two gaps move together with a correlation of {facts['spans']['correlation']:.2f}."],
        "tabs": [chart("bar", "Same share in stocks", "Return per year of rebalancing above leaving it alone, same average share in stocks", bars,
                       subtitle="Percentage points per year, 20-year spans by first year, 1871-1890 to 2006-2025"),
                 {"type": "scatter", "label": "Both start at 60/40", "title": "Gain from rebalancing against how far stocks beat bonds",
                  "subtitle": "20-year spans, 1871-1890 to 2006-2025, both portfolios start at 60/40", "xname": "Stocks minus bonds, per year",
                  "yname": "Rebalanced minus left alone, per year", "xformat": "percent", "yformat": "percent", "labels": False, "points": points}],
    }

    # 4. 16 markets: a 60/40 per market at the same average share, and equal weights in 15 stock markets
    economics = Economics(start_date="1870-01-01", end_date="2025-12-31")
    jst = {}
    for asset in ("equity", "bonds"):
        frame = economics.get_long_run_asset_returns(asset_class=asset, accept_licence=True, real=True, rounding=None).astype(float)
        frame.index = frame.index.year
        jst[asset] = frame.loc[1900:2020]
    per_market = {}
    for country in jst["equity"].columns:
        yearly = pd.DataFrame({"Stocks": jst["equity"][country], "Bonds": jst["bonds"][country]}).dropna()
        h, w, _ = follow(yearly, MIX, "never")
        average = w["Stocks"].mean()
        same, _, _ = follow(yearly, [average, 1 - average])
        plain, _, _ = follow(yearly, MIX)
        per_market[country] = {"Same share": per_year(same, 1) - per_year(h, 1), "years": len(yearly), "held end share": w["Stocks"].iloc[-1],
                               "plain": per_year(plain, 1) - per_year(h, 1), "average share": average}
    per_market = pd.DataFrame(per_market).T.sort_values("Same share", ascending=False)
    facts["markets"] = {"ahead": int((per_market["Same share"] > 0).sum()), "median": per_market["Same share"].median(),
                        "plain ahead": int((per_market["plain"] > 0).sum()), "each": per_market.round(4).T.to_dict()}
    stock_markets = jst["equity"].dropna(axis=1)
    equal = np.full(stock_markets.shape[1], 1 / stock_markets.shape[1])
    eq_r, _, _ = follow(stock_markets, equal)
    eq_h, eq_w, _ = follow(stock_markets, equal, "never")
    windows = []
    for start in range(1900, 2020 - SPAN + 2):
        part = stock_markets.loc[start:start + SPAN - 1]
        windows.append(per_year(follow(part, equal)[0], 1) - per_year(follow(part, equal, "never")[0], 1))
    windows = np.array(windows)
    split = {}
    for a, z in ((1900, 1992), (1993, 2020)):
        part = stock_markets.loc[a:z]
        split[f"{a}-{z}"] = {"rebalanced": per_year(follow(part, equal)[0], 1), "held": per_year(follow(part, equal, "never")[0], 1),
                             "average market": np.mean([per_year(part[c], 1) for c in part])}
    facts["stock markets"] = {"markets": list(stock_markets.columns), "rebalanced": per_year(eq_r, 1), "held": per_year(eq_h, 1),
                              "average market": np.mean([per_year(stock_markets[c], 1) for c in stock_markets]),
                              "volatility": [eq_r.std(), eq_h.std()], "spans ahead": float((windows > 0).mean()), "spans median": float(np.median(windows)),
                              "end weights": eq_w.iloc[-1].sort_values().round(4).to_dict(), "split": split,
                              "market returns": {c: per_year(stock_markets[c], 1) for c in stock_markets}}
    markets = per_market[["Same share"]].rename(columns={"Same share": "Rebalanced minus left alone"})
    end_weights = eq_w.iloc[-1].sort_values(ascending=False).to_frame("Share at the start of 2020")
    out["reb-markets"] = {
        "type": "tabs", "title": "Rebalancing in 16 markets", "source": JST_SOURCE,
        "note": ["The first tab sets a 60/40 portfolio of shares and long-term government bonds in each market back every year to the average share in stocks that the untouched portfolio had over the same years, 1900 to 2020. Returns are real, in local currency.",
                 "Years without data are left out: bonds in Belgium 1914 to 1919, Denmark and Switzerland 1915, Spain 1937 to 1940 and Germany 1944 to 1948. Japan has no share returns for 1946 and 1947 and is left out of the second tab, which holds the other 15 stock markets in equal parts from 1900."],
        "tabs": [chart("bar", "60/40 per market", "Return per year of rebalancing above leaving it alone, same average share in stocks", markets,
                       subtitle="Percentage points per year, yearly real returns in local currency, 1900 to 2020"),
                 chart("bar", "15 stock markets left alone", "Share of each market in an equal start left alone", end_weights,
                       subtitle="15 stock markets, equal parts in 1900, never rebalanced, start of 2020")],
    }

    # 5. how often: rules for rebalancing the US 60/40, with costs
    rules = {"Every January": ("january", None), "Every third January": ("every third january", None),
             "When 5 points off": ("band", 0.05), "When 10 points off": ("band", 0.10), "Never": ("never", None)}
    rule_rows = {}
    for name, (rule, band) in rules.items():
        r, w, turnover = follow(data, MIX, rule, band)
        with_cost, _, _ = follow(data, MIX, rule, band, COST)
        rule_rows[name] = {"Return per year": per_year(r), "Volatility": r.std() * 12**0.5, "Traded per year": turnover,
                           "after costs": per_year(with_cost), "average share": w["Stocks"].mean()}
    rule_rows = pd.DataFrame(rule_rows).T
    monthly, _, monthly_turnover = follow(data, MIX, "band", 0.0)
    facts["rules"] = rule_rows.round(4).T.to_dict()
    facts["rules"]["monthly"] = {"return": per_year(monthly), "traded": monthly_turnover,
                                 "autocorrelation": {c: data[c].autocorr(1) for c in data}}
    out["reb-rules"] = {
        "type": "tabs", "title": "Rules for rebalancing a 60/40 portfolio", "source": SOURCE,
        "note": [f"A band rule sets the portfolio back to 60/40 at the start of a month when the share in stocks is more than 5 or 10 percentage points away from 60%. Traded per year is the sum of the changes in both weights, as a share of the portfolio. A cost of {COST:.1%} of every dollar traded changes none of the returns by more than 0.01 percentage points a year.",
                 "Monthly rebalancing is left out: Shiller's monthly averages of daily prices make one month's return look like the next, which makes a monthly rule look worse than it was."],
        "tabs": [chart("bar", "Return and risk", "Return and volatility per year by rule", rule_rows[["Return per year", "Volatility"]],
                       subtitle="February 1871 to December 2025"),
                 chart("bar", "Trading", "Traded per year by rule", rule_rows[["Traded per year"]].iloc[:4], subtitle="Share of the portfolio, February 1871 to December 2025")],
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
