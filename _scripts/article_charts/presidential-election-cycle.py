"""The charts of /articles/presidential-election-cycle.

Writes assets/data/article-charts/presidential-election-cycle.json and nothing else. Index prices come through the
Finance Toolkit from Yahoo Finance (FMP key from the environment, never written); Robert Shiller's data and Kenneth
French's daily factors come through the Finance Toolkit without a key. The year of the term counts from the
inauguration year: year 1 follows the election (1929, 1933, ...), year 2 is the midterm year, year 3 the year before
the election and year 4 the election year (1928, 1932, ...).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/presidential-election-cycle.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, obtain_fama_and_french_dataset
from financetoolkit.technicals.seasonality import seasonality_model
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "presidential-election-cycle"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
KEY = os.environ["FINANCIAL_MODELING_PREP_API_KEY"]

YEARS = ["Year 1", "Year 2 (midterm)", "Year 3", "Year 4 (election)"]
SOURCE_SP = "S&P Dow Jones Indices, S&P 500 (yearly closing prices) via Yahoo Finance; data to 31 December 2025"
SOURCE_SHILLER = "Robert Shiller, U.S. Stock Markets 1871-Present (monthly); data to December 2025"
SOURCE_FRENCH = "Kenneth French Data Library, Fama/French research factors (daily); data to 31 December 2025"
SOURCE_MARKETS = "Index publishers (S&P Dow Jones Indices, TMX, FTSE Russell, Deutsche Börse, Euronext, Nikkei, Hang Seng Indexes, SIX, BME, BSE) via Yahoo Finance, yearly closing prices; data to 31 December 2025"
MARKETS = {
    "^GSPC": "S&P 500", "^GSPTSE": "S&P/TSX", "^FTSE": "FTSE 100", "^GDAXI": "DAX", "^FCHI": "CAC 40",
    "^AEX": "AEX", "^IBEX": "IBEX 35", "^SSMI": "SMI", "^N225": "Nikkei 225", "^HSI": "Hang Seng",
    "^AXJO": "S&P/ASX 200", "^BSESN": "Sensex",
}
PRESIDENTS = {
    1929: "Hoover", 1933: "Roosevelt", 1937: "Roosevelt", 1941: "Roosevelt", 1945: "Roosevelt, Truman",
    1949: "Truman", 1953: "Eisenhower", 1957: "Eisenhower", 1961: "Kennedy, Johnson", 1965: "Johnson",
    1969: "Nixon", 1973: "Nixon, Ford", 1977: "Carter", 1981: "Reagan", 1985: "Reagan", 1989: "Bush",
    1993: "Clinton", 1997: "Clinton", 2001: "Bush", 2005: "Bush", 2009: "Obama", 2013: "Obama", 2017: "Trump",
    2021: "Biden", 2025: "Trump",
}


def term_year(year):
    return {1: 1, 2: 2, 3: 3, 0: 4}[year % 4]


def values(series, digits=6):
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt, subtitle, source, note=None, **extra):
    spec = {"type": kind, "title": title, "x": list(x), "series": series, "format": fmt, **extra, "subtitle": subtitle}
    if note:
        spec["note"] = note
    spec["source"] = source
    return spec


def per_year(monthly):
    return float((1 + monthly).prod() ** (12 / len(monthly)) - 1)


def sp500_yearly():
    toolkit = Toolkit(["^GSPC"], api_key=KEY, start_date="1927-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = toolkit.get_historical_data(period="yearly")["Close"]
    if isinstance(close, pd.DataFrame):
        close = close["^GSPC"]
    returns = close.pct_change().dropna()
    returns.index = returns.index.year
    return returns.loc[1928:2025]


def charts():
    out, numbers = {}, {}

    # 1. the S&P 500 per year of the term, 1928 to 2025
    returns = sp500_yearly()
    term = pd.Series([term_year(y) for y in returns.index], index=returns.index)
    grouped = returns.groupby(term)
    dates = pd.PeriodIndex([str(y) for y in returns.index], freq="Y").to_timestamp()
    third = pd.Series((term == 3).astype(float).values, index=dates)
    effect = seasonality_model.get_calendar_effect(pd.Series(returns.values, index=dates), third, name="Year 3", lags=0)
    after = slice("1981", "2025")
    effect_after = seasonality_model.get_calendar_effect(pd.Series(returns.values, index=dates).loc[after], third.loc[after], name="Year 3", lags=0)
    year3 = returns[term == 3]
    numbers["years"] = {
        "average": grouped.mean().to_dict(), "median": grouped.median().to_dict(),
        "share_up": grouped.apply(lambda x: (x > 0).mean()).to_dict(), "n": grouped.size().to_dict(),
        "up_count": grouped.apply(lambda x: int((x > 0).sum())).to_dict(),
        "year3": effect.loc["Year 3", "Average Return"], "others": effect.loc["Other Days", "Average Return"],
        "t": effect.loc["Difference", "Test Statistic"], "p": effect.loc["Difference", "p-Value"],
        "t_1981_2025": effect_after.loc["Difference", "Test Statistic"],
        "year3_1981_2025": effect_after.loc["Year 3", "Average Return"], "others_1981_2025": effect_after.loc["Other Days", "Average Return"],
        "f_test_p": float(stats.f_oneway(*[returns[term == k] for k in (1, 2, 3, 4)]).pvalue),
        "year3_losses": {int(k): round(float(v), 4) for k, v in year3[year3 < 0].items()},
        "year3_without_1931": float(year3.drop(1931).mean()),
        "year3_without_best3": float(year3.sort_values().iloc[:-3].mean()),
        "year3_best3": {int(k): round(float(v), 4) for k, v in year3.sort_values().tail(3).items()},
        "year2_losses": {int(k): round(float(v), 4) for k, v in returns[(term == 2) & (returns < 0)].items()},
    }
    numbers["years"]["f_test_p_1981_2025"] = float(stats.f_oneway(*[returns[(term == k) & (returns.index >= 1981)] for k in (1, 2, 3, 4)]).pvalue)
    numbers["years"]["without_2025"] = {"year1": float(returns[term == 1].drop(2025).mean()), "others": float(returns[term != 3].drop(2025).mean())}
    numbers["years"]["all"] = {int(k): round(float(v), 4) for k, v in returns.items()}
    out["pc-years"] = chart(
        "bar", "The S&P 500 per year of the presidential term", YEARS,
        [{"name": "Average", "data": values(grouped.mean())}, {"name": "Median", "data": values(grouped.median())}],
        "percent",
        "Yearly price return of the S&P 500 by year of the US presidential term, average and median, 1928 to 2025",
        SOURCE_SP,
        note=[
            "Year 1 is the year after the election (1929, 1933, ... 2025), year 4 the election year (1928, 1932, ... 2024): 25 years each for years 1 and 4, 24 for years 2 and 3.",
            f"The index rose in {numbers['years']['up_count'][3]} of the 24 third years. The difference between the third year and the other years has a t-statistic of {numbers['years']['t']:.1f} ({numbers['years']['t_1981_2025']:.1f} from 1981 to 2025), where 2 is the usual bar for a real effect, and a test that all four years share one average gives a p-value of {numbers['years']['f_test_p']:.2f}.",
            "Price returns, without dividends, from the last close of one year to the last close of the next.",
        ],
    )

    # 2. before 1928 and before and after the paper, Shiller's total return
    shiller = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data().astype(float)
    shiller.index = shiller.index.astype(str)
    december = shiller[shiller.index.str.endswith("-12")]
    total = (december["Real Total Return Price"] * december["Consumer Price Index"]).pct_change().dropna()
    total.index = [int(i[:4]) for i in total.index]
    total = total.loc[1872:2025]
    shiller_term = pd.Series([term_year(y) for y in total.index], index=total.index)
    periods = {"1872 to 1927": (1872, 1927), "1928 to 1980": (1928, 1980), "1981 to 2025": (1981, 2025)}
    numbers["shiller"] = {}
    series = []
    for name, (start, end) in periods.items():
        r, t = total.loc[start:end], shiller_term.loc[start:end]
        means = r.groupby(t).mean()
        numbers["shiller"][name] = {
            "average": means.to_dict(), "year3_minus_others": float(r[t == 3].mean() - r[t != 3].mean()),
            "t": float(stats.ttest_ind(r[t == 3], r[t != 3]).statistic),
            "median": r.groupby(t).median().to_dict(), "n": r.groupby(t).size().to_dict(),
        }
        series.append({"name": name, "data": values(means)})
    out["pc-periods"] = chart(
        "bar", "US stocks per year of the presidential term, three periods", YEARS, series, "percent",
        "Average yearly total return of the S&P Composite index by year of the US presidential term, with dividends, December to December, 1872 to 1927, 1928 to 1980 and 1981 to 2025",
        SOURCE_SHILLER,
        note=[
            "Shiller's monthly prices are averages of the daily closes in each month, so a year runs from the December average to the next December average and differs a little from the S&P 500's closing prices in the first chart.",
            "Before 1957 the index is the Cowles Commission and Standard & Poor's composite that Shiller links to the S&P 500. Fourteen years per year of the term from 1872 to 1927, 11 to 14 in the later periods.",
            f"The third year's lead over the other years has a t-statistic of {numbers['shiller']['1872 to 1927']['t']:.1f}, {numbers['shiller']['1928 to 1980']['t']:.1f} and {numbers['shiller']['1981 to 2025']['t']:.1f} in the three periods.",
        ],
    )

    # 3. Allvine and O'Neill's rule: in the market from the end of October of the midterm year to the end of
    #    October of the election year, in Treasury bills for the other two years
    factors = obtain_fama_and_french_dataset(KEN_FRENCH_URL + "F-F_Research_Data_Factors_daily_CSV.zip").astype(float)
    factors.index = factors.index.to_timestamp()
    factors = factors.loc["1926-11-01":"2025-12-31"]
    market_daily, bills_daily = factors["Mkt-RF"] + factors["RF"], factors["RF"]
    market = (1 + market_daily).groupby(market_daily.index.to_period("M")).prod() - 1
    bills = (1 + bills_daily).groupby(bills_daily.index.to_period("M")).prod() - 1
    invested = [(p.year % 4 == 2 and p.month >= 11) or p.year % 4 == 3 or (p.year % 4 == 0 and p.month <= 10) for p in market.index]
    rule = pd.Series(np.where(invested, market, bills), index=market.index)
    windows = {"1926 to 1960": ("1926-11", "1960-10"), "1960 to 1978": ("1960-11", "1978-10"), "1978 to 2024": ("1978-11", "2024-10")}
    numbers["rule"] = {
        name: {
            "market": per_year(market.loc[a:b]), "rule": per_year(rule.loc[a:b]), "bills": per_year(bills.loc[a:b]),
            "vol_market": float(market.loc[a:b].std() * 12 ** 0.5), "vol_rule": float(rule.loc[a:b].std() * 12 ** 0.5),
        }
        for name, (a, b) in windows.items()
    }
    # the whole period in complete stretches, to the end of October 2024; since then the rule holds bills
    m, u, b = market.loc[:"2024-10"], rule.loc[:"2024-10"], bills.loc[:"2024-10"]
    numbers["rule"]["whole"] = {
        "market": per_year(m), "rule": per_year(u), "bills": per_year(b),
        "vol_market": float(m.std() * 12 ** 0.5), "vol_rule": float(u.std() * 12 ** 0.5), "invested_share": float(np.mean(invested[:len(m)])),
    }
    numbers["rule"]["since_2024_10"] = {"market": float((1 + market.loc["2024-11":]).prod() - 1), "bills": float((1 + bills.loc["2024-11":]).prod() - 1)}
    half = (m + b) / 2
    numbers["rule"]["half_in_stocks"] = {"return": per_year(half), "vol": float(half.std() * 12 ** 0.5)}
    # the market's return in the two years the rule sits out, against bills, per period
    out_years = pd.Series([not i for i in invested], index=market.index)
    numbers["rule"]["out_years"] = {
        name: {"market": per_year(market.loc[a:b][out_years.loc[a:b]]), "bills": per_year(bills.loc[a:b][out_years.loc[a:b]])}
        for name, (a, b) in windows.items()
    }
    level = pd.DataFrame({"Market": (1 + market).cumprod(), "Allvine and O'Neill rule": (1 + rule).cumprod(), "Bills": (1 + bills).cumprod()})
    r = numbers["rule"]
    out["pc-rule"] = chart(
        "line", "The election-cycle rule against holding the US market", [p.strftime("%Y-%m") for p in level.index],
        [{"name": c, "data": values(level[c], 4)} for c in level.columns], "price",
        "Value of one dollar in the US stock market held throughout, held only from the end of October of each midterm year to the end of October of the election year with Treasury bills otherwise, and in Treasury bills, with dividends and interest reinvested, November 1926 to December 2025",
        SOURCE_FRENCH, log=True,
        note=[
            f"From November 1960 to October 1978, the period of the paper, the rule returned {r['1960 to 1978']['rule']:.1%} a year and the market {r['1960 to 1978']['market']:.1%}. From November 1978 to October 2024 the rule returned {r['1978 to 2024']['rule']:.1%} and the market {r['1978 to 2024']['market']:.1%}. All before costs and taxes.",
            f"The yearly returns stop at October 2024, when the last complete two years in stocks ended. From November 2024 to December 2025 the rule held Treasury bills, which returned {r['since_2024_10']['bills']:.1%} in total, and the market returned {r['since_2024_10']['market']:.1%}.",
            "The market is the value-weighted return of all US shares in French's library, with dividends; the bills are the one-month Treasury bill.",
        ],
    )

    # 4. every term, and twelve markets on the US calendar
    terms = sorted(PRESIDENTS)
    grid = [[round(float(returns.loc[start + k]), 4) if start + k in returns.index else None for k in range(4)] for start in terms]
    intl = Toolkit(list(MARKETS), api_key=KEY, start_date="1960-01-01", end_date="2025-12-31", enforce_source="YahooFinance", benchmark_ticker=None)
    close = intl.get_historical_data(period="yearly")["Close"][list(MARKETS)]
    close.index = close.index.year
    yearly = close.pct_change().loc[1993:2025]
    numbers["markets"] = {}
    market_series = {k: [] for k in YEARS}
    for ticker, name in MARKETS.items():
        r_m = yearly[ticker].dropna()
        t_m = pd.Series([term_year(y) for y in r_m.index], index=r_m.index)
        means = r_m.groupby(t_m).mean()
        numbers["markets"][name] = {"average": means.to_dict(), "first_year": int(r_m.index[0]), "year3_minus_others": float(r_m[t_m == 3].mean() - r_m[t_m != 3].mean())}
        for k, label in zip((1, 2, 3, 4), YEARS):
            market_series[label].append(means.loc[k])
    numbers["markets_summary"] = {
        "year1_above_year3": sum(numbers["markets"][n]["average"][1] > numbers["markets"][n]["average"][3] for n in MARKETS.values()),
        "year2_below_zero": sum(numbers["markets"][n]["average"][2] < 0 for n in MARKETS.values()),
    }
    out["pc-terms"] = {
        "type": "tabs", "title": "The presidential cycle term by term and outside the US",
        "tabs": [
            {
                "label": "Every term", "type": "heatmap", "title": "The S&P 500 in every presidential term",
                "x": ["Year 1", "Year 2", "Year 3", "Year 4"],
                "y": [f"{s}-{s + 3} {PRESIDENTS[s]}" for s in terms], "values": grid, "format": "percent", "min": -0.4, "max": 0.4,
                "subtitle": "Yearly price return of the S&P 500 in each year of every US presidential term since 1929, data to 2025",
                "note": ["The colour scale runs from -40% to +40%; 1931 (-47.1%) and the three years above +40% (1933, 1935 and 1954) take the end colours. The term that started in 2025 has only its first year."],
                "source": SOURCE_SP,
            },
            chart(
                "bar", "Twelve stock markets per year of the US presidential term", list(MARKETS.values()),
                [{"name": k, "data": values(v)} for k, v in market_series.items()], "percent",
                "Average yearly price return of twelve stock indices by year of the US presidential term, 1993 to 2025 (Sensex 1998 to 2025, IBEX 35 1994 to 2025), each in its own currency",
                SOURCE_MARKETS, label="Twelve markets",
                note=["Nine first years, 1993 to 2025, and eight of each other year of the term (eight first years for the IBEX 35, seven of each for the Sensex). The DAX includes dividends; the other indices are price indices."],
            ),
        ],
    }
    return out, numbers


if __name__ == "__main__":
    data, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": data}, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps(numbers, indent=1, default=float))
