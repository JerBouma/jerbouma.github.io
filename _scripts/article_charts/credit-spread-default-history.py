"""The charts of /articles/credit-spread-default-history.

Writes assets/data/article-charts/credit-spread-default-history.json and nothing else, and prints the
numbers the text uses. Needs FRED_API_KEY in the environment. ESMA's register answers slowly, so the
first run takes about ten minutes; later runs read the cache.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/credit-spread-default-history.py
"""

import json
import logging
import os
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "credit-spread-default-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
RATINGS = ["AAA", "AA", "A", "BBB", "BB", "B", "CCC", "CC"]
KEPT = 0.6  # the share of the face value that is lost when 40% is recovered
ESMA = "S&P corporate ratings in ESMA's central repository (CEREP), data to 31 December 2025"
MOODYS = "Moody's and US Treasury yields via FRED, data to 31 December 2025"


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def text_index(frame):
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def charts():
    out, facts = {}, {}
    fixedincome = FixedIncome(start_date="1919-01-01", end_date="2025-12-31", fred_api_key=os.environ["FRED_API_KEY"])

    # 1. three measures of the spread
    spread = text_index(fixedincome.get_moodys_corporate_bond_yields(period="monthly", spread=True, rounding=8))
    yields = text_index(fixedincome.get_moodys_corporate_bond_yields(period="monthly", rounding=8))
    matched = text_index(fixedincome.get_excess_bond_premium(rounding=8))["GZ Credit Spread"]
    baa, quality = spread["Baa"], yields["Baa"] - yields["Aaa"]
    for name, s in (("baa", baa), ("baa-aaa", quality), ("gz", matched)):
        facts[name] = {"mean": s.mean(), "2000-2025": s.loc["2000":].mean(), "high": [s.idxmax(), s.max()], "low": [s.idxmin(), s.min()], "last": s.iloc[-1],
                       "december 2008": s["2008-12"], "range 2000": [s.loc["2000":].min(), s.loc["2000":].idxmin()]}
    out["csd-spread"] = {
        "type": "tabs", "title": "Credit spreads of US corporate bonds",
        "subtitle": "Yield above the comparison bond, monthly averages, to December 2025",
        "note": [
            "Baa is Moody's lowest investment grade rating. The bonds behind the Moody's yields have about twenty years or more to run and many can be repaid early, which adds to their yield above the 10-year Treasury.",
            "The spread over Aaa compares two sets of long corporate bonds, so that most of the difference in maturity drops out. The matched spread of Gilchrist and Zakrajšek compares each bond of a non-financial company with a Treasury that has the same payments. It covers all ratings, including high yield.",
        ],
        "source": "Moody's and US Treasury yields via FRED; Federal Reserve Board (Gilchrist and Zakrajšek), data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "Baa over Treasuries", "title": "Baa over the 10-year Treasury, from April 1953", "x": list(baa.index), "format": "percent", "series": [{"name": "Baa over 10-year Treasury", "data": values(baa), "area": True}]},
            {"type": "line", "label": "Baa over Aaa", "title": "Baa over Aaa, from January 1919", "x": list(quality.index), "format": "percent", "series": [{"name": "Baa over Aaa", "data": values(quality), "area": True}]},
            {"type": "line", "label": "Matched maturities", "title": "All ratings over Treasuries with the same payments, from January 1973", "x": list(matched.index), "format": "percent", "series": [{"name": "Matched spread", "data": values(matched), "area": True}]},
        ],
    }

    # 2. default rates per rating
    defaults = text_index(fixedincome.get_default_rates(agency="S&P", rounding=8))
    years = [int(y) for y in defaults.index]
    defaults.index = years
    mean = defaults.mean()
    facts["defaults"] = {"years": [years[0], years[-1], len(years)], "mean": mean[RATINGS].to_dict(), "max": {r: [int(defaults[r].idxmax()), defaults[r].max()] for r in ("A", "BBB", "BB", "B", "CCC")},
                         "BBB zero years": int((defaults["BBB"] == 0).sum()), "median B": defaults["B"].median(), "needed": baa.loc["2000":].mean() / KEPT}
    moodys = text_index(fixedincome.get_default_rates(agency="Moody's", rounding=8))
    facts["moodys baa"] = moodys["Baa"].mean()
    shown = ["A", "BBB", "BB", "B", "CCC"]
    out["csd-defaults"] = {
        "type": "tabs", "title": "Companies that defaulted within a year, by rating",
        "subtitle": "Share of the S&P ratings at the start of the year that defaulted within it, companies worldwide, 2000 to 2025",
        "note": [
            "The ratings are those in the register of the European supervisor ESMA, which is smaller than S&P's own worldwide sample. The register's periods go back to 1989, but 2000 is the first year in which it has a default.",
            f"The same register has a higher average for the companies that Moody's rates Baa, with {moodys['Baa'].mean() * 100:.2f}% a year against {mean['BBB'] * 100:.2f}% for S&P's BBB. AAA and AA are left out, as they had no default or one year with defaults.",
        ],
        "source": ESMA,
        "tabs": [
            {"type": "bar", "label": "Average per rating", "title": "Average yearly default rate, 2000 to 2025", "x": shown, "format": "percent", "cards": False, "series": [{"name": "Average yearly default rate", "data": values(mean[shown], 5)}]},
            {"type": "line", "label": "Per year", "title": "Default rate per year", "x": [str(y) for y in years], "format": "percent", "series": [{"name": r, "data": values(defaults[r], 5)} for r in ("BBB", "BB", "B")]},
        ],
    }

    # 3. ten years of defaults, from the yearly ratings changes and default rates chained together
    with ThreadPoolExecutor(5) as pool:
        tables = dict(zip(years, pool.map(lambda y: fixedincome.get_rating_transition_matrix(agency="S&P", year=y, rounding=8), years)))

    def chain(year: int) -> np.ndarray:
        moves = tables[year].reindex(index=RATINGS, columns=RATINGS).astype(float).fillna(0.0)
        for rating in RATINGS:
            if moves.loc[rating].sum() == 0:
                moves.loc[rating, rating] = 1.0
        moves = moves.div(moves.sum(axis=1), axis=0).mul(1 - defaults.loc[year, RATINGS], axis=0)
        step = np.eye(len(RATINGS) + 1)
        step[:-1, :-1], step[:-1, -1] = moves, defaults.loc[year, RATINGS]
        return step

    def yearly_loss(defaulted: float) -> float:
        # the part of the yield that is used up by this share of defaults over ten years
        return -np.log(1 - defaulted) / 10 * KEPT

    december = baa[baa.index.str.endswith("-12")]
    december.index = december.index.str[:4].astype(int)
    rows = {}
    for start in range(years[0], years[-1] - 8):
        path = np.eye(len(RATINGS) + 1)
        for year in range(start, start + 10):
            path = path @ chain(year)
        share = path[RATINGS.index("BBB"), -1]
        rows[start] = {"spread": december[start - 1], "defaulted": share, "loss": yearly_loss(share), "nothing recovered": yearly_loss(share) / KEPT}
    rows = pd.DataFrame(rows).T
    rows["part"] = rows["loss"] / rows["spread"]
    facts["ten years"] = {"mean": rows.mean().to_dict(), "worst": [int(rows["loss"].idxmax()), rows.loc[rows["loss"].idxmax()].to_dict()], "best": [int(rows["loss"].idxmin()), rows["loss"].min()], "part": [rows["part"].min(), rows["part"].max()]}
    average = sum(chain(y) for y in years) / len(years)
    share = np.linalg.matrix_power(average, 10)[:-1, -1]
    facts["average chain"] = {r: [s, yearly_loss(s)] for r, s in zip(RATINGS, share)}
    facts["one year loss"] = mean["BBB"] * KEPT
    out["csd-loss"] = {
        "type": "bar", "title": "Credit spread at purchase and the default loss that followed",
        "subtitle": "Baa spread over the 10-year Treasury in the December before, and the loss a year from defaults over the next ten years of BBB companies, by first year",
        "x": [str(y) for y in rows.index], "xname": "First of the ten years", "format": "percent", "cards": False,
        "series": [{"name": "Spread at purchase", "data": values(rows["spread"])}, {"name": "Yearly default loss", "data": values(rows["loss"], 5)}],
        "note": [
            "The loss is for companies that start the ten years with a BBB rating and are followed through every later up- and downgrade. The yearly rating changes and default rates are chained together, which assumes that a company's next change depends only on its rating at that moment. Of every company that defaults 40% of the face value is recovered.",
            f"With nothing recovered the average loss goes from {rows['loss'].mean() * 100:.2f} to {rows['nothing recovered'].mean() * 100:.2f} percentage points a year. Counting only the defaults of companies that are still BBB at the start of the year gives {mean['BBB'] * KEPT * 100:.2f}.",
            "The spreads are Moody's Baa and the defaults S&P's BBB, which is the same step on the two scales. The seventeen periods overlap.",
        ],
        "source": "Moody's and US Treasury yields via FRED; S&P corporate ratings in ESMA's central repository (CEREP), data to 31 December 2025",
    }

    # 4. what investors received
    funds = Toolkit(["VWEHX", "VFITX", "VWESX", "VUSTX", "SPY"], start_date="1980-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    prices = funds.get_historical_data(period="daily")["Adj Close"].astype(float)
    prices.index = prices.index.astype(str)
    monthly = prices.groupby(prices.index.str[:7]).last()
    both = monthly.loc["1991-12":, ["VWEHX", "VFITX"]]
    growth = both / both.iloc[0] * 100
    pace = lambda f, start: (f.iloc[-1] / f.loc[start]) ** (12 / (len(f.loc[start:]) - 1)) - 1
    ratio = growth["VWEHX"] / growth["VFITX"]
    fall = ratio / ratio.cummax() - 1
    low = fall.idxmin()
    top = ratio.loc[:low].idxmax()
    back = next(m for m in ratio.loc[low:].index if ratio[m] >= ratio[top])
    ends = monthly[monthly.index.str.endswith("-12")].pct_change(fill_method=None)
    ends.index = ends.index.str[:4]
    gap = (ends["VWEHX"] - ends["VFITX"]).loc["1992":]
    stocks = ends["SPY"].dropna()
    facts["funds"] = {"a year": {n: pace(both[n], "1991-12") for n in both}, "growth": growth.iloc[-1].to_dict(), "fall": [top, low, fall.min(), back], "behind": int((gap < 0).sum()), "years": len(gap),
                      "worst": gap.nsmallest(3).round(4).to_dict(), "best": gap.nlargest(2).round(4).to_dict(),
                      "stocks down": [list(stocks[stocks < 0].index), gap[stocks[stocks < 0].index].mean()], "stocks up": [int((stocks > 0).sum()), gap[stocks[stocks > 0].index].mean()], "correlation": ends["VWEHX"].loc[stocks.index].corr(stocks),
                      "without 2008": gap.drop("2008").mean(), "mean gap": gap.mean(),
                      "investment grade from 1999": {n: pace(monthly[n], "1999-12") for n in ("VWESX", "VUSTX")}, "investment grade from 1986": {n: pace(monthly[n], "1986-12") for n in ("VWESX", "VUSTX")},
                      "high yield from 1999": {n: pace(monthly[n], "1999-12") for n in ("VWEHX", "VFITX")}}
    out["csd-funds"] = {
        "type": "tabs", "title": "High yield bonds and US Treasuries in two funds",
        "subtitle": "Vanguard High-Yield Corporate Fund and Vanguard Intermediate-Term Treasury Fund, income reinvested and costs taken off, to December 2025",
        "note": [
            "The prices of both funds are adjusted for the income they paid. The Treasury fund started in October 1991, so December 1991 is the first full comparison. The two funds don't react equally to interest rates, and the high yield fund buys more of the better high yield ratings than the market as a whole.",
            f"The lowest point of the high yield fund against the Treasury fund was in {pd.Period(low).strftime('%B %Y')}, {-fall.min() * 100:.0f}% below that of {pd.Period(top).strftime('%B %Y')}.",
            f"The US stock market in the text is the SPDR S&P 500 ETF, which has full calendar years from 1994. The correlation between its yearly return and that of the high yield fund is {ends['VWEHX'].loc[stocks.index].corr(stocks):.2f}.",
        ],
        "source": "Daily fund prices via Yahoo Finance, data to 31 December 2025",
        "tabs": [
            {"type": "line", "label": "Growth of 100", "title": "Value of 100 invested in December 1991", "x": list(growth.index), "format": "number", "series": [{"name": "High yield", "data": values(growth["VWEHX"], 2)}, {"name": "Treasuries", "data": values(growth["VFITX"], 2)}]},
            {"type": "bar", "label": "Difference per year", "title": "Return on high yield minus Treasuries, per calendar year", "x": list(gap.index), "format": "percent", "cards": False, "series": [{"name": "High yield minus Treasuries", "data": values(gap)}]},
        ],
    }

    # 5. the spread in December against the default rate of the year after
    pairs = pd.DataFrame({"spread": december.rename(lambda y: y + 1), "B": defaults["B"], "CCC": defaults["CCC"]}).dropna()
    rest = pairs.drop([2001, 2002, 2009])
    facts["timing"] = {"all": pairs["spread"].corr(pairs["B"]), "without 2001, 2002, 2009": rest["spread"].corr(rest["B"]), "n": len(pairs), "pairs": pairs.round(4).to_dict("index")}
    out["csd-timing"] = {
        "type": "line", "title": "Credit spread in December and defaults in the next year",
        "subtitle": "Baa spread over the 10-year Treasury in the December before, and the default rate of B companies in the year itself, 2000 to 2025",
        "x": [str(y) for y in pairs.index], "format": "percent", "directLabels": False,
        "series": [{"name": "B default rate", "data": values(pairs["B"], 5)}, {"name": "Spread the December before", "data": values(pairs["spread"])}],
        "note": [
            f"The correlation between the two lines is {pairs['spread'].corr(pairs['B']):.2f} over the {len(pairs)} years, and {rest['spread'].corr(rest['B']):.2f} without 2001, 2002 and 2009. With {len(rest)} years a correlation that low can't be told apart from zero.",
            "The spread belongs to Baa bonds and the defaults to B companies, as FRED only carries the last few years of the spreads on B bonds and too few BBB companies default in a year to compare.",
        ],
        "source": "Moody's and US Treasury yields via FRED; S&P corporate ratings in ESMA's central repository (CEREP), data to 31 December 2025",
    }
    return out, facts


if __name__ == "__main__":
    data, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, indent=1) + "\n")
    for key, fact in facts.items():
        print(key, json.dumps(fact, default=lambda v: v.item() if hasattr(v, "item") else str(v)))
    for key in data:
        print(key, data[key]["note"])
