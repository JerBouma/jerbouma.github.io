"""The charts of /articles/rd-intensity-stock-returns.

Writes assets/data/article-charts/rd-intensity-stock-returns.json and nothing else.

The S&P 500 test reuses the caches of earlier articles: the members at every month-end and their daily prices
(`/root/.cache/website-tools/equal-weight`), the market value, dividend yield, cash flow lines and revenue of every
company that was a member since 1989 (`shareholder-yield`), the research and development expenses
(`price-to-book`), the sectors (`altman-z-score`) and the Fama-French factors (`dividend-aristocrats`). Kenneth
French's 49 industry portfolios and the daily market factor are read with the Finance Toolkit and kept in RDI_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/rd-intensity-stock-returns.py

Every year at the end of September the members of that month are sorted into fifths on research and development of
their fiscal year of the year before over their market value at the end of that fiscal year, as the Toolkit's
get_research_and_development_ratio(method="market_cap") calculates it. The Toolkit labels a fiscal year with the
calendar year that holds most of it, so a label of the year before ends by May at the latest and is reported by the
end of September. Each fifth is held, equally weighted, from October to September (the last one to 31 December
2025). The test starts in October 2010: before that the price history of the members that later left the index is
too thin (see the note of the second chart). Tickers that FinancialModelingPrep now gives to another company are left
out (BORROWED), and so are years in which the dividends paid don't fit the market value, the rule of the
shareholder-yield article.
"""

import glob
import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "rd-intensity-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
RDI_CACHE = Path(os.environ.get("RDI_CACHE", CACHES / "rd-intensity"))

END = "data to 31 December 2025"
SOURCE = f"S&P 500 members, financial statements and daily prices via FinancialModelingPrep; {END}"
FRENCH = f"Kenneth French Data Library, 49 industry portfolios and US market factor; {END}"
# tickers whose statements at FinancialModelingPrep now belong to a later company with the same ticker
BORROWED = ["ALTR", "BBBY", "BEAM", "CPWR", "DYN", "FRX", "MI", "MMI", "PLL", "POM", "S", "STI", "TE", "SE"]
# the second share class of companies listed twice in the index
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT = BORROWED + SECOND_CLASS
# profiles that now describe another company with the same ticker
SECTOR_FIX = {"ANSS": "Technology"}
CHIPS = ("MU", "WDC", "AMD", "NVDA", "LRCX")
RESEARCH_INDUSTRIES = {"Drugs": "Pharmaceuticals", "MedEq": "Medical equipment", "Hardw": "Computers", "Softw": "Software", "Chips": "Electronic equipment", "LabEq": "Measuring and control equipment"}
PERIODS = {"1963-1979": ("1963-07", "1979-12"), "1980-1999": ("1980-01", "1999-12"), "2000-2009": ("2000-01", "2009-12"), "2010-2025": ("2010-01", "2025-12")}


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def per_year(returns) -> float:
    returns = returns.dropna()
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def t_value(returns) -> float:
    returns = returns.dropna()
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def years(table: pd.DataFrame) -> pd.DataFrame:
    table = table[~table.index.duplicated()]
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table


def month_returns(prices: pd.DataFrame) -> pd.DataFrame:
    if hasattr(prices.index, "to_timestamp"):
        prices.index = prices.index.to_timestamp()
    month_end = prices.resample("ME").last()
    # a price that stays exactly the same at two or more month-ends in a row is a gap in the data
    same = month_end.diff() == 0
    stale = same & (same.shift(1, fill_value=False) | same.shift(-1, fill_value=False))
    returns = month_end.pct_change(fill_method=None).mask(stale | stale.shift(1, fill_value=False))
    returns = returns.mask((returns > 3) | (returns < -0.95))
    returns.index = returns.index.to_period("M")
    return returns.loc[:"2025-12"]


def load() -> dict:
    members = json.loads((CACHES / "equal-weight" / "members.json").read_text())
    prices = pd.concat([pd.read_pickle(p)["Close"] for p in sorted(glob.glob(str(CACHES / "equal-weight" / "prices_*.pkl")))], axis=1)
    returns = month_returns(prices.loc[:, ~prices.columns.duplicated()])

    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(CACHES / "shareholder-yield" / "s" / "s_*.pkl")))]
    market_value = years(pd.concat([p["mcap"] for p in parts]))
    dividend_yield = years(pd.concat([p["dy"] for p in parts])).reindex_like(market_value)
    cash_flow = years(pd.concat([p["cf"] for p in parts]))
    income = years(pd.concat([p["inc"] for p in parts]))
    revenue = income.xs("Revenue", level=1).T.groupby(level=0).last().T
    dividends = cash_flow.xs("Common Dividends Paid", level=1).T.groupby(level=0).last().T.reindex_like(market_value)
    check = (-dividends / market_value) / dividend_yield
    unreliable = (dividend_yield > 0.002) & ((check < 0.5) | (check > 2))

    statements = years(pd.concat([pd.read_pickle(p)["inc"] for p in sorted(glob.glob(str(CACHES / "price-to-book" / "r" / "r_*.pkl")))]))
    rd = statements.xs("Research and Development Expenses", level=1).T.groupby(level=0).sum(min_count=1).T
    # a company that reports research in some fiscal years and nothing in others has a gap in the data in those years,
    # so those years count as unknown, not as no research
    reports = (rd.loc[:, 2005:2025] > 0).any(axis=1)
    rd = rd.where(~((rd.isna() | (rd <= 0)) & reports.values[:, None]))
    unknown = rd.isna() & reports.values[:, None]

    profiles = pd.concat([pd.read_pickle(p)["profile"] for p in glob.glob(str(CACHES / "altman-z-score" / "z" / "*.pkl"))], axis=1)
    sector = profiles.loc[:, ~profiles.columns.duplicated()].loc["Sector"].copy()
    for ticker, name in SECTOR_FIX.items():
        sector[ticker] = name

    factors = pd.read_pickle(CACHES / "dividend-aristocrats" / "factors.pkl").loc[:"2025-12"]
    factors.index = pd.PeriodIndex(factors.index.astype(str), freq="M")

    industries = pd.read_pickle(RDI_CACHE / "ind49.pkl")
    industries.index = pd.PeriodIndex(industries.index.astype(str), freq="M")
    daily = pd.read_pickle(RDI_CACHE / "ffd.pkl")
    monthly = (1 + daily).groupby(daily.index.asfreq("M")).prod(min_count=1) - 1
    market = monthly["Mkt-RF"] + monthly["RF"]
    return dict(members=members, returns=returns, market_value=market_value, revenue=revenue, unreliable=unreliable, rd=rd, unknown=unknown,
                sector=sector, factors=factors, industries=industries, market=market)


def fifths(data, measure="market", month=9, weighted=False, within_sector=False, sectors=None, drop=()):
    rd, market_value, returns = data["rd"], data["market_value"], data["returns"]
    base = market_value if measure == "market" else data["revenue"]
    signal = (rd / base.reindex_like(rd)).where(rd > 0)
    rows, counts, sector_mix = {}, {}, []
    for year in range(2010, 2026):
        formed, label = pd.Period(f"{year}-{month:02d}", "M"), year - 1
        names = [
            t for t in data["members"][str(formed)]
            if t in returns.columns and pd.notna(returns.at[formed, t]) and t not in LEFT_OUT and t not in drop
            and not (t in data["unreliable"].index and bool(data["unreliable"].at[t, label]))
            and not (t in data["unknown"].index and bool(data["unknown"].at[t, label]))
        ]
        score = signal.reindex(names)[label].replace([np.inf, -np.inf], np.nan).dropna()
        score = score[score > 0]
        no_rd = [t for t in names if t in market_value.index and pd.notna(market_value.at[t, label]) and not (t in rd.index and rd.at[t, label] > 0)]
        if sectors is not None:
            score = score[data["sector"].reindex(score.index).isin(sectors)]
        if within_sector:
            # rank within each sector with at least ten companies that report research and development
            sector = data["sector"].reindex(score.index).dropna()
            large = sector.value_counts()[lambda c: c >= 10].index
            score = score[sector[sector.isin(large)].index]
            group = score.groupby(sector[score.index]).transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False)).astype(int)
        else:
            group = pd.qcut(score.rank(method="first"), 5, labels=False)
        counts[year] = {"members": len(data["members"][str(formed)]), "with prices": len(names), "with R&D": len(score), "without R&D": len(no_rd)}
        sector_mix.append(pd.concat({"most": data["sector"].reindex(group[group == 4].index).value_counts(normalize=True),
                                     "least": data["sector"].reindex(group[group == 0].index).value_counts(normalize=True)}))
        last = min(formed + 12, pd.Period("2025-12", "M"))
        for m in pd.period_range(formed + 1, last, freq="M"):
            r = returns.loc[m]
            row = {}
            for i in range(5):
                group_names = group[group == i].index
                if weighted:
                    w = market_value.loc[group_names, label].clip(lower=0)
                    row[f"Fifth {i + 1}"] = (r[group_names] * w).sum() / (r[group_names].notna() * w).sum()
                else:
                    row[f"Fifth {i + 1}"] = r[group_names].mean()
            row["No R&D"] = r[no_rd].mean()
            row["All members"] = r[names].mean()
            rows[m] = row
    return pd.DataFrame(rows).T, counts, pd.DataFrame(sector_mix).fillna(0).mean()


def gap(table) -> tuple:
    difference = table["Fifth 5"] - table["Fifth 1"]
    return float(difference.mean() * 12), t_value(difference)


def spend_chart(data, out, facts):
    rd, revenue = data["rd"], data["revenue"]
    share, reporting = {}, {}
    for year in range(2009, 2025):
        names = [t for t in data["members"][f"{year}-12"] if t not in LEFT_OUT]
        sales = revenue.reindex(names)[year]
        spent = rd.reindex(names)[year].clip(lower=0)
        have = sales.notna() & (sales > 0) & ~data["unknown"].reindex(names)[year].fillna(False).astype(bool)
        share[year] = float(spent[have].fillna(0).sum() / sales[have].sum())
        reporting[year] = int((spent[have] > 0).sum())
    # check: the same companies in both years, members at the end of 2009 and of 2024 with a known figure in both
    both = [t for t in set(data["members"]["2009-12"]) & set(data["members"]["2024-12"]) if t not in LEFT_OUT
            and all(pd.notna(revenue.at[t, y]) and revenue.at[t, y] > 0 and not bool(data["unknown"].at[t, y]) for y in (2009, 2024) if t in revenue.index and t in data["unknown"].index)
            and t in revenue.index and t in data["unknown"].index]
    same = {y: float(rd.reindex(both)[y].clip(lower=0).fillna(0).sum() / revenue.reindex(both)[y].sum()) for y in (2009, 2024)}
    facts["spend"] = {"share": {k: round(v, 4) for k, v in share.items()}, "reporting": reporting, "same_companies": [len(both), {k: round(v, 4) for k, v in same.items()}]}
    out["rdi-spend"] = {
        "type": "line",
        "title": "Research and development as a share of revenue, S&P 500 members",
        "subtitle": "R&D expenses of all members at each year-end over their revenue, fiscal years 2009 to 2024",
        "source": SOURCE,
        "format": "percent",
        "area": True,
        "x": [str(y) for y in share],
        "series": [{"name": "R&D as a share of revenue", "data": values(share.values())}],
        "note": [
            "All members of the S&P 500 at the end of each calendar year with revenue in that fiscal year, together; companies without research and development count as zero. "
            f"The number that report it rose from {reporting[2009]} in 2009 to {reporting[2024]} in 2024. A company that reports research in some years and nothing in others is left out in the years without it. "
            f"For the {len(both)} companies that were members at the end of both 2009 and 2024, the share went from {same[2009]:.1%} to {same[2024]:.1%}.",
            "The research and development line is what companies report: Amazon's technology and infrastructure costs, for example, count in it. "
            "Fiscal year 2025 is left out because many companies had not reported it by the end of the data.",
        ],
    }


def fifths_chart(data, out, facts):
    table, counts, mix = fifths(data)
    labels = {"Fifth 1": "Least R&D", "Fifth 2": "Second", "Fifth 3": "Middle", "Fifth 4": "Fourth", "Fifth 5": "Most R&D", "No R&D": "No R&D", "All members": "All members"}
    returns = {labels[c]: per_year(table[c]) for c in labels}
    volatility = {labels[c]: float(table[c].std() * np.sqrt(12)) for c in labels}
    dollar = (1 + table[["Fifth 5", "All members", "Fifth 1"]]).cumprod()
    start = (table.index[0] - 1).strftime("%Y-%m")
    dollar = pd.concat([pd.DataFrame([[1.0, 1.0, 1.0]], columns=dollar.columns, index=[table.index[0] - 1]), dollar])
    factors = data["factors"].reindex(table.index)
    difference = table["Fifth 5"] - table["Fifth 1"]
    model = sm.OLS(difference, sm.add_constant(factors[["Mkt-RF", "SMB", "HML", "RMW", "CMA", "MOM"]])).fit()
    early = data["returns"].loc["1996-04"].reindex(data["members"]["1996-04"])
    facts["fifths"] = {
        "returns": {k: round(v, 4) for k, v in returns.items()},
        "volatility": {k: round(v, 4) for k, v in volatility.items()},
        "dollar": {c: round(float(dollar[c].iloc[-1]), 2) for c in dollar},
        "gap": [round(x, 4) for x in gap(table)],
        "alpha_six_factors": [round(float(model.params["const"] * 12), 4), round(float(model.tvalues["const"]), 2)],
        "loadings": {k: round(float(v), 2) for k, v in model.params.items() if k != "const"},
        "counts": {str(k): v for k, v in counts.items()},
        "sectors_of_most": {k: round(float(v), 3) for k, v in mix["most"].sort_values(ascending=False).head(6).items()},
        "sectors_of_least": {k: round(float(v), 3) for k, v in mix["least"].sort_values(ascending=False).head(8).items()},
        "members_with_prices_1996": [int(early.notna().sum()), len(early)],
    }
    bars = ["Least R&D", "Second", "Middle", "Fourth", "Most R&D", "No R&D", "All members"]
    short = ["Least", "Second", "Middle", "Fourth", "Most", "None", "All"]
    out["rdi-fifths"] = {
        "type": "tabs",
        "title": "S&P 500 members sorted on research and development over market value",
        "source": SOURCE,
        "tabs": [
            {
                "label": "Return per year",
                "type": "hbar",
                "title": "Compound return per year by fifth",
                "subtitle": "Equally weighted, sorted every September, October 2010 to December 2025",
                "source": SOURCE,
                "format": "percent",
                "highlight": 4,
                "x": bars,
                "series": [{"name": "Return per year", "data": values([returns[b] for b in bars])}],
            },
            {
                "label": "Value of $1",
                "type": "line",
                "title": "Value of one dollar",
                "subtitle": f"Equally weighted, sorted every September, end of {pd.Period(start, 'M').strftime('%B %Y')} = $1, to December 2025",
                "source": SOURCE,
                "format": "price",
                "x": [str(i) for i in dollar.index],
                "series": [
                    {"name": "Most R&D", "data": values(dollar["Fifth 5"], 3)},
                    {"name": "All members", "data": values(dollar["All members"], 3)},
                    {"name": "Least R&D", "data": values(dollar["Fifth 1"], 3)},
                ],
            },
        ],
        "note": [
            "Every September the members that report research and development are sorted into fifths on it, over their market value at the end of the fiscal year before. "
            f"There were {counts[2010]['with R&D']} such members in 2010 and {counts[2025]['with R&D']} in 2025. Each fifth is held, equally weighted, for the next twelve months. "
            "No R&D holds the members that report none, All members every member with a price.",
            f"The most research-heavy fifth swung a little more than the least ({volatility['Most R&D']:.0%} against {volatility['Least R&D']:.0%} a year). "
            f"After the Fama-French five factors and momentum, its lead over the least is {model.params['const'] * 12:.1%} a year (t-value {model.tvalues['const']:.1f}).",
            "The test starts in 2010 because the prices of members that later left the index are thin before that: "
            f"in April 1996 only {int(early.notna().sum())} of the {len(early)} members had one. Returns include dividends and are before costs.",
        ],
    }


def sector_chart(data, out, facts):
    cases = {
        "All together": fifths(data)[0],
        "Within sectors": fifths(data, within_sector=True)[0],
        "Technology": fifths(data, sectors=["Technology"])[0],
        "Health care": fifths(data, sectors=["Healthcare"])[0],
    }
    others = ["Industrials", "Consumer Cyclical", "Basic Materials", "Consumer Defensive", "Communication Services", "Energy", "Financial Services", "Real Estate", "Utilities"]
    extra = {"Outside technology and health care": fifths(data, sectors=others)[0],
             "Outside technology and health care, within sectors": fifths(data, sectors=others, within_sector=True)[0]}
    for name in ["Industrials", "Consumer Cyclical", "Basic Materials", "Consumer Defensive", "Communication Services"]:
        try:
            extra[name] = fifths(data, sectors=[name])[0]
        except ValueError:
            pass
    facts["sectors_extra"] = {k: {"least": round(per_year(v["Fifth 1"]), 4), "most": round(per_year(v["Fifth 5"]), 4), "gap": [round(x, 4) for x in gap(v)]} for k, v in extra.items()}
    facts["sectors"] = {k: {"least": round(per_year(v["Fifth 1"]), 4), "most": round(per_year(v["Fifth 5"]), 4), "gap": [round(x, 4) for x in gap(v)]} for k, v in cases.items()}
    out["rdi-sectors"] = {
        "type": "bar",
        "title": "The most and least research-heavy fifths, across and within sectors",
        "subtitle": "S&P 500 members, compound return per year, equally weighted, October 2010 to December 2025",
        "source": SOURCE,
        "format": "percent",
        "x": list(cases),
        "series": [
            {"name": "Least R&D", "data": values([per_year(v["Fifth 1"]) for v in cases.values()])},
            {"name": "Most R&D", "data": values([per_year(v["Fifth 5"]) for v in cases.values()])},
        ],
        "note": [
            "Within sectors: every September the members are sorted into fifths within their own sector, for the sectors with at least ten members that report research and development, "
            "and the fifths of all those sectors are held together. The sectors are FinancialModelingPrep's company profiles.",
            "Gap between the most and least research-heavy fifth, as the average monthly difference times twelve, with its t-value: "
            + "; ".join(f"{k.lower()} {v['gap'][0]:.1%} ({v['gap'][1]:.1f})" for k, v in facts["sectors"].items()) + ".",
        ],
    }


def industry_chart(data, out, facts):
    industries = data["industries"].loc["1963-07":"2025-12"]
    research = industries[list(RESEARCH_INDUSTRIES)].mean(axis=1)
    market = data["market"].loc["1963-07":"2025-12"]
    table = pd.DataFrame({"Six research-heavy industries": research, "US market": market})
    periods = {name: table.loc[a:b].apply(per_year) for name, (a, b) in PERIODS.items()}
    whole = table.apply(per_year)
    difference = research - market
    facts["industries"] = {
        "whole": {k: round(float(v), 4) for k, v in whole.items()},
        "periods": {k: {c: round(float(x), 4) for c, x in v.items()} for k, v in periods.items()},
        "gap_t": round(t_value(difference), 2),
        "each": {RESEARCH_INDUSTRIES[c]: round(per_year(industries[c]), 4) for c in RESEARCH_INDUSTRIES},
    }
    out["rdi-industries"] = {
        "type": "bar",
        "title": "Research-heavy industries and the US market",
        "subtitle": "Compound return per year, July 1963 to December 2025, by period",
        "source": FRENCH,
        "format": "percent",
        "x": list(periods),
        "series": [{"name": c, "data": values([periods[p][c] for p in periods])} for c in table.columns],
        "note": [
            "The six research-heavy industries are Kenneth French's pharmaceuticals, medical equipment, computers, software, electronic equipment and measuring and control equipment, "
            "each weighted by market value and the six averaged equally (software starts in July 1965, so the first two years average five). The market is all US shares, weighted by market value. Returns include dividends.",
            f"Over the whole period the six returned {whole.iloc[0]:.1%} a year and the market {whole.iloc[1]:.1%}, a gap with a t-value of {t_value(difference):.1f}.",
        ],
    }


def checks_chart(data, out, facts):
    main = fifths(data)[0]
    cases = {
        "Main test": main,
        "October 2010 to September 2017": main.loc["2010-10":"2017-09"],
        "October 2017 to December 2025": main.loc["2017-10":"2025-12"],
        "Weighted by market value": fifths(data, weighted=True)[0],
        "Without five chip and memory makers": fifths(data, drop=CHIPS)[0],
        "R&D over revenue instead": fifths(data, measure="revenue")[0],
        "Sorted every April": fifths(data, month=4)[0],
    }
    results = {k: gap(v) for k, v in cases.items()}
    best = main.groupby(lambda p: p.year if p.month >= 10 else p.year - 1).apply(lambda x: (1 + x).prod() - 1)
    yearly = best["Fifth 5"] - best["Fifth 1"]
    facts["checks"] = {k: [round(a, 4), round(b, 2)] for k, (a, b) in results.items()}
    facts["checks_extra"] = {
        "weighted_returns": {c: round(per_year(cases["Weighted by market value"][c]), 4) for c in ["Fifth 1", "Fifth 5"]},
        "halves_returns": {k: {c: round(per_year(cases[k][c]), 4) for c in ["Fifth 1", "Fifth 5", "All members"]} for k in list(cases)[1:3]},
        "years_ahead": [int((yearly > 0).sum()), int(len(yearly))],
        "yearly_gap": {int(k): round(float(v), 3) for k, v in yearly.items()},
    }
    out["rdi-checks"] = {
        "type": "hbar",
        "title": "Lead of the most over the least research-heavy fifth under other choices",
        "subtitle": "S&P 500 members, average return gap per year, October 2010 to December 2025 unless named",
        "source": SOURCE,
        "format": "percent",
        "highlight": 0,
        "x": list(results),
        "series": [{"name": "Gap per year", "data": values([v[0] for v in results.values()])}],
        "note": [
            "The gap is the average monthly return of the most research-heavy fifth minus that of the least, times twelve. "
            "The five chip and memory makers left out are Micron, Western Digital, AMD, Nvidia and Lam Research. Sorted every April uses the same fiscal year five months earlier.",
            "t-values: " + "; ".join(f"{k.lower()} {v[1]:.1f}" for k, v in results.items()) + ".",
        ],
    }


def main() -> None:
    data = load()
    out, facts = {}, {}
    spend_chart(data, out, facts)
    fifths_chart(data, out, facts)
    sector_chart(data, out, facts)
    industry_chart(data, out, facts)
    checks_chart(data, out, facts)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1))


if __name__ == "__main__":
    main()
