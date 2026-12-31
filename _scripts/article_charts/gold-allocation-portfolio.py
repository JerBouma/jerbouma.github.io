"""The charts of /articles/gold-allocation-portfolio.

Writes assets/data/article-charts/gold-allocation-portfolio.json and nothing else. US shares, ten-year
bond yields and consumer prices come from Robert Shiller's US stock market data, the gold price from the
World Bank's monthly commodity prices (The Pink Sheet), both through the Finance Toolkit. No key is needed:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/gold-allocation-portfolio.py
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

SLUG = "gold-allocation-portfolio"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "Robert Shiller, US stock market data; World Bank, Commodity Price Data (The Pink Sheet), data to 31 December 2025"
START, END = "1971-09", "2025-12"
PERIOD = "September 1971 to December 2025"
SHARES = (0.0, 0.05, 0.10, 0.15, 0.20)


def load() -> pd.DataFrame:
    economics = Economics(start_date="1960-01-01", end_date="2025-12-31")
    gold = economics.get_commodity_prices(commodity="Gold", rounding=None)["Gold"].astype(float)
    shiller = economics.get_shiller_stock_market_data(rounding=None).astype(float).loc["1960-01":"2025-12"]
    gold.index, shiller.index = gold.index.astype(str), shiller.index.astype(str)
    prices, rate = shiller["Consumer Price Index"], shiller["Long Interest Rate"]
    shares = (shiller["Real Total Return Price"] * prices).pct_change()
    before = rate.shift(1)
    discount = (1 + rate / 12) ** -119
    bonds = (before / rate) * (1 - discount) + discount + before / 12 - 1
    returns = pd.DataFrame({"shares": shares, "bonds": bonds, "gold": gold.pct_change(), "inflation": prices.pct_change()})
    returns.attrs["real gold"] = gold / prices
    return returns.loc[START:END]


def portfolio(r: pd.DataFrame, gold: float, funded: str = "both") -> pd.Series:
    """Monthly return after inflation of 60/40 with a share in gold, restored every month."""
    if funded == "both":
        weights = (0.6 * (1 - gold), 0.4 * (1 - gold))
    elif funded == "shares":
        weights = (0.6 - gold, 0.4)
    else:
        weights = (0.6, 0.4 - gold)
    nominal = weights[0] * r["shares"] + weights[1] * r["bonds"] + gold * r["gold"]
    return (1 + nominal) / (1 + r["inflation"]) - 1


def yearly(x):
    return (1 + x).prod() ** (12 / len(x)) - 1


def vol(x):
    return x.std() * np.sqrt(12)


def worst(x):
    wealth = (1 + x).cumprod()
    return (wealth / wealth.cummax() - 1).min()


def label(g):
    return "60/40" if g == 0 else f"{g:.0%} gold"


def chart(kind, tab, title, frame, fmt="percent", digits=4, **extra) -> dict:
    out = {"type": kind, "label": tab, "title": title, "x": [str(i) for i in frame.index], "format": fmt,
           "series": [{"name": c, "data": [None if pd.isna(v) else round(float(v), digits) for v in frame[c]]} for c in frame], **extra}
    if not tab:
        del out["label"]
    return out


def charts():
    out, facts = {}, {}
    r = load()
    assert len(r) == 652 and not r.isna().any().any()
    mixes = pd.DataFrame({label(g): portfolio(r, g) for g in SHARES})
    gold_real = (1 + r["gold"]) / (1 + r["inflation"]) - 1

    # 1. the whole period
    table = pd.DataFrame({"Return": mixes.apply(yearly), "Volatility": mixes.apply(vol), "Worst fall": mixes.apply(worst)})
    extra = {f"{g:.0%}": {"return": yearly(portfolio(r, g)), "vol": vol(portfolio(r, g)), "fall": worst(portfolio(r, g))} for g in (0.3, 1.0)}
    corr = r[["shares", "bonds", "gold"]].corr()
    facts["whole"] = {"table": table.T.to_dict(), "30% and gold alone": extra, "corr": corr.round(3).to_dict(),
                      "gold alone": {"return": yearly(gold_real), "vol": vol(gold_real), "fall": worst(gold_real)}}
    out["gal-mix"] = {
        "type": "tabs", "title": "A 60/40 portfolio with a share in gold", "source": SOURCE,
        "note": ["The portfolio holds US shares and ten-year US government bonds in a ratio of 60 to 40, with the share in gold taken from both in that ratio. The mix is restored every month. Returns are after inflation and before costs and taxes.",
                 f"Volatility is the standard deviation of monthly returns times the square root of twelve. The worst fall is the largest drop from a high to a later low. With 30% in gold the volatility rose again, to {extra['30%']['vol']:.1%}, and gold alone swung {vol(gold_real):.0%} a year and fell {-worst(gold_real):.0%} after inflation at its worst.",
                 f"Monthly returns of shares, bonds and gold had correlations close to zero with each other over the period ({corr.loc['shares', 'gold']:.2f} for shares and gold, {corr.loc['bonds', 'gold']:.2f} for bonds and gold)."],
        "tabs": [chart("bar", "Return", "Return per year by share in gold", table[["Return"]], subtitle=f"Compound return per year after US inflation, {PERIOD}"),
                 chart("bar", "Volatility", "Volatility by share in gold", table[["Volatility"]], subtitle=f"Volatility per year of returns after inflation, {PERIOD}"),
                 chart("bar", "Worst fall", "Worst fall by share in gold", table[["Worst fall"]], subtitle=f"Largest drop from a high after inflation, {PERIOD}")],
    }

    # 2. risk over every ten years
    ten = mixes[["60/40", "10% gold", "20% gold"]].rolling(120).std().mul(np.sqrt(12)).dropna()
    log_mix = np.log1p(mixes)
    ten_return = log_mix.rolling(120).sum().dropna()
    facts["ten"] = {"windows": len(ten), "10% calmer share": float((ten["10% gold"] < ten["60/40"]).mean()), "20% calmer share": float((ten["20% gold"] < ten["60/40"]).mean()),
                    "10% higher return share": float((ten_return["10% gold"] > ten_return["60/40"]).mean()), "20% higher return share": float((ten_return["20% gold"] > ten_return["60/40"]).mean()),
                    "20% not calmer": list(ten.index[ten["20% gold"] >= ten["60/40"]][[0, -1]]) if (ten["20% gold"] >= ten["60/40"]).any() else None,
                    "gap 10% average": float((ten["60/40"] - ten["10% gold"]).mean()), "gap 10% min": float((ten["60/40"] - ten["10% gold"]).min())}
    out["gal-risk"] = {
        "type": "line", "title": "Volatility of a 60/40 portfolio with and without gold", "source": SOURCE,
        "subtitle": "Volatility per year over the past ten years, returns after inflation, August 1981 to December 2025",
        "x": list(ten.index), "format": "percent",
        "series": [{"name": c, "data": [round(float(v), 4) for v in ten[c]]} for c in ten],
        "note": ["Volatility over each ten-year span of monthly returns, times the square root of twelve. The first span runs from September 1971 to August 1981.",
                 f"With 10% in gold the volatility was lower than that of 60/40 in all {len(ten)} ten-year spans; with 20% in gold in {(ten['20% gold'] < ten['60/40']).mean():.0%} of them. The return over those spans was higher with 10% in gold in {(ten_return['10% gold'] > ten_return['60/40']).mean():.0%} of them."],
        "markers": [{"x": "2008-10", "label": "Financial crisis"}],
    }

    # 3. return by decade, and the real gold price
    decades = {"1970s": ("1971-09", "1979-12"), "1980s": ("1980-01", "1989-12"), "1990s": ("1990-01", "1999-12"),
               "2000s": ("2000-01", "2009-12"), "2010s": ("2010-01", "2019-12"), "2020s": ("2020-01", "2025-12")}
    by_decade = pd.DataFrame({name: mixes.loc[a:z, ["60/40", "10% gold", "20% gold"]].apply(yearly) for name, (a, z) in decades.items()}).T
    gold_decade = pd.Series({name: yearly(gold_real.loc[a:z]) for name, (a, z) in decades.items()})
    real_gold = r.attrs["real gold"].loc["1971-08":END]
    real_gold = real_gold / real_gold.loc["1971-08"] * 100
    # the best share with hindsight over every ten years, from 0% to 30%
    grid = np.round(np.arange(0, 0.301, 0.05), 2)
    best = pd.DataFrame({g: np.log1p(portfolio(r, g)) for g in grid}).rolling(120).sum().dropna().idxmax(axis=1)
    facts["decades"] = {"table": by_decade.T.to_dict(), "gold": gold_decade.to_dict(), "best share counts": best.value_counts().sort_index().to_dict(),
                        "real gold": {"1980-01": real_gold.loc["1980-01"], "low": [real_gold.loc["1985":"2005"].idxmin(), real_gold.loc["1985":"2005"].min()], "2025-12": real_gold.loc["2025-12"],
                                      "back above 1980-01 first": real_gold.index[(real_gold > real_gold.loc["1980-01"]) & (real_gold.index > "1981")][0] if ((real_gold > real_gold.loc["1980-01"]) & (real_gold.index > "1981")).any() else None},
                        "gold by period": {f"{a} {z}": yearly(gold_real.loc[a:z]) for a, z in (("1971-09", "1980-01"), ("1980-02", "2001-03"), ("2001-04", "2025-12"))}}
    out["gal-decades"] = {
        "type": "tabs", "title": "A 60/40 portfolio with and without gold by decade", "source": SOURCE,
        "note": ["The 1970s start in September 1971, after the United States stopped exchanging dollars for gold, and the 2020s run to December 2025, six years. Returns are after inflation, with the mix restored every month.",
                 f"Looking back over each ten-year span, the share from 0% to 30% that would have returned the most was either none ({best.eq(0).mean():.0%} of the spans) or the full 30% ({best.eq(0.3).mean():.0%}), and rarely anything in between.",
                 "The World Bank's price is the average of each month, so the peak of January 1980 is lower here than the highest price of a single day."],
        "tabs": [chart("bar", "Portfolio return", "Return per year by decade", by_decade, subtitle="Compound return per year after US inflation, September 1971 to December 2025"),
                 chart("line", "Gold after inflation", "Price of gold after US inflation", real_gold.to_frame("Gold"), digits=1, fmt="number",
                       subtitle="Monthly average price after US consumer prices, August 1971 = 100, to December 2025", markers=[{"x": "1980-01", "label": "Peak in 1980"}, {"x": "2001-04", "label": "Low in 2001"}])],
    }

    # 4. the checks: where the gold comes from, when you start, whole years and costs
    funding = pd.DataFrame({name: {"Return": yearly(portfolio(r, 0.1, f)), "Volatility": vol(portfolio(r, 0.1, f))}
                            for name, f in (("From shares", "shares"), ("From both", "both"), ("From bonds", "bonds"))}).T
    funding.loc["60/40 without gold"] = [yearly(mixes["60/40"]), vol(mixes["60/40"])]
    funding = funding.loc[["60/40 without gold", "From shares", "From both", "From bonds"]]
    starts = {"From 1971": "1971-09", "From 1980": "1980-02", "From 1989": "1989-04"}
    start_table = pd.DataFrame({name: mixes.loc[a:, ["60/40", "10% gold", "20% gold"]].apply(yearly) for name, a in starts.items()}).T
    start_vol = pd.DataFrame({name: mixes.loc[a:, ["60/40", "10% gold", "20% gold"]].apply(vol) for name, a in starts.items()}).T
    years = (1 + mixes.loc["1972-01":]).groupby(mixes.loc["1972-01":].index.str[:4]).prod() - 1
    cost = {f"{g:.0%}": yearly(portfolio(r, g) - g * 0.004 / 12) for g in (0.1, 0.2)}
    ends = {z: mixes.loc[:z].apply(yearly).to_dict() for z in ("2019-12", "2023-12")}
    facts["checks"] = {"funding": funding.T.to_dict(), "starts return": start_table.T.to_dict(), "starts vol": start_vol.T.to_dict(),
                       "calendar std": years.std().to_dict(), "worst year": years.min().to_dict(), "worst year when": years.idxmin().to_dict(), "cost 0.4%": cost, "ends": ends}
    out["gal-checks"] = {
        "type": "tabs", "title": "A tenth in gold, taken from shares, bonds or both", "source": SOURCE,
        "note": ["With the gold taken from shares, the portfolio holds 50% shares and 40% bonds; from bonds, 60% shares and 30% bonds; from both, 54% and 36%.",
                 "Jeffrey Jaffe's paper on gold in institutional portfolios was published in the Financial Analysts Journal in March 1989; the third start date takes the data from the month after.",
                 f"A cost of 0.4% a year on the gold lowers the return of the mix with 10% in gold to {cost['10%']:.2%} a year, and with 20% to {cost['20%']:.2%}, over {PERIOD}."],
        "tabs": [chart("bar", "Where the gold comes from", "Return and volatility of 60/40 with a tenth in gold", funding, subtitle=f"Per year after US inflation, {PERIOD}"),
                 chart("bar", "Start date", "Return per year by start date", start_table, subtitle="Compound return per year after US inflation, from the start month to December 2025"),
                 chart("bar", "Whole years", "Volatility of calendar-year returns by share in gold", years.std().to_frame("Volatility"), subtitle="Standard deviation of returns after inflation per calendar year, 1972 to 2025")],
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
