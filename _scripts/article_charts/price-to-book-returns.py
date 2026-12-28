"""The charts of /articles/price-to-book-returns.

Writes assets/data/article-charts/price-to-book-returns.json and nothing else.

Kenneth French's US portfolios formed on book-to-market, earnings-to-price and cash flow-to-price (value- and
equal-weighted returns, the number of firms and the sum of book equity over the sum of market value) are read
from his data library with the Finance Toolkit's own downloader.

The S&P 500 test reuses the caches of earlier articles: the members at every month-end and their daily prices
(`/root/.cache/website-tools/equal-weight`, from /articles/equal-weight-vs-market-cap), the price-to-book ratio at
the end of every fiscal year (`piotroski-f-score`), total equity (`interest-coverage`) and the sectors
(`altman-z-score`). Research and development expenses come from the income statements of every company that was
ever a member, kept in PTB_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/price-to-book-returns.py

Each fiscal year's book-to-market (one over price to book, positive book only) counts from 1 May of the next
year for the members at the end of April. The cheapest and dearest fifths are held, equally weighted, for the
twelve months from 1 May (the last group, of fiscal year 2024, to 31 December 2025). R&D is counted as an asset
by adding the R&D of the past five years, written off in straight lines over five years, to book equity.
"""

import glob
import io
import json
import logging
import os
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, download_factor_file

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "price-to-book-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHES = Path("/root/.cache/website-tools")
PTB_CACHE = Path(os.environ.get("PTB_CACHE", CACHES / "price-to-book"))

LIBRARY = "Kenneth French Data Library, US portfolios formed on book-to-market"
END = "data to 31 December 2025"
SORT = (
    "Every June Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ on book-to-market: book equity of "
    "the last fiscal year of the year before over market value at the end of that December. The cheapest 30% have "
    "the highest book-to-market, the most expensive 30% the lowest, with breakpoints from NYSE shares. The groups "
    "are weighted by market value, so large companies dominate. Returns include dividends and are before costs."
)
HML = (
    "The value premium HML in /articles/value-premium-drawdown gives small and large companies the same weight and "
    "comes out at about 4% a year. Weighted by market value, as here, the gap is smaller, because the premium has "
    "been far larger among small companies."
)


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, fmt="percent", digits=4, **extra) -> dict:
    return {
        "type": kind,
        "title": title,
        "x": [str(i) for i in frame.index],
        "format": fmt,
        "series": [{"name": c, "data": values(frame[c], digits)} for c in frame],
        **extra,
    }


def french_table(file: str, section: str, monthly: bool = True) -> pd.DataFrame:
    """One table of a Kenneth French file, by the exact title of its section."""
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        lines = archive.open(archive.namelist()[0]).read().decode("latin-1").splitlines()
    header = [i for i, line in enumerate(lines) if line.strip() == section][0] + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.columns = table.columns.str.strip()
    table = table.mask(table <= -99.99)
    if monthly:
        table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
        return table.loc[:"2025-12"]
    table.index = table.index.astype(int)
    return table


def per_year(returns) -> float:
    returns = returns.dropna()
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def gap(table, start, end, cheap="Hi 30", dear="Lo 30") -> float:
    part = table.loc[start:end]
    return per_year(part[cheap]) - per_year(part[dear])


def t_value(returns) -> float:
    returns = returns.dropna()
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def french_charts(out: dict, facts: dict) -> None:
    files = {"Book": "Portfolios_Formed_on_BE-ME_CSV.zip", "Earnings": "Portfolios_Formed_on_E-P_CSV.zip", "Cash flow": "Portfolios_Formed_on_CF-P_CSV.zip"}
    value = {k: french_table(f, "Value Weight Returns -- Monthly") / 100 for k, f in files.items()}
    equal = french_table(files["Book"], "Equal Weight Returns -- Monthly") / 100
    book = value["Book"]

    # 1. the growth of one dollar, cheapest and most expensive 30% on book-to-market
    wealth = (1 + book[["Hi 30", "Lo 30"]]).cumprod()
    first = pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns)
    wealth = pd.concat([first, wealth])
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])]
    kept.index = ["1926" if m.year == 1926 and m.month == 6 else str(m.year) for m in kept.index]
    kept = kept[~kept.index.duplicated(keep="last")]
    kept.columns = ["Cheapest 30%", "Most expensive 30%"]
    ten = {}
    for year in range(1936, 2026):
        part = book.loc[f"{year - 9}-01":f"{year}-12"]
        ten[str(year)] = per_year(part["Hi 30"]) - per_year(part["Lo 30"])
    ten = pd.DataFrame({"Gap over the past ten years": pd.Series(ten)})
    markers = [{"x": "1992", "label": "Fama and French"}, {"x": "2007", "label": "2007"}]
    out["ptb-growth"] = {
        "type": "tabs",
        "title": "Cheap and expensive US shares on price to book",
        "subtitle": "value of $1, value-weighted, July 1926 to December 2025, log scale",
        "source": f"{LIBRARY}, {END}",
        "note": [SORT, HML],
        "tabs": [
            {**chart("line", "Value of $1", kept, fmt="usd", digits=2, log=True, markers=markers), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of June 1926, value-weighted, log scale"},
            {**chart("line", "Gap per year over the past ten years", ten, area=True, markers=markers), "label": "Ten-year gap",
             "subtitle": "return per year of the cheapest 30% minus the most expensive 30%, ten calendar years to each December, 1936 to 2025"},
        ],
    }
    for label, (a, b) in {"all": ("1926-07", "2025-12"), "to 2006": ("1926-07", "2006-12"), "ff sample": ("1963-07", "1991-12"),
                          "1992-2006": ("1992-01", "2006-12"), "2007-2025": ("2007-01", "2025-12"), "2007-2020": ("2007-01", "2020-12"),
                          "2021-2025": ("2021-01", "2025-12"), "1992-2025": ("1992-01", "2025-12")}.items():
        facts[f"book gap {label}"] = round(gap(book, a, b) * 100, 1)
        facts[f"book t {label}"] = round(t_value((book["Hi 30"] - book["Lo 30"]).loc[a:b]), 1)
    facts["value of $1 cheap / dear"] = [round(float(kept.iloc[-1, 0])), round(float(kept.iloc[-1, 1]))]
    facts["ten-year gap lowest"] = [ten.idxmin().iloc[0], round(float(ten.min().iloc[0]) * 100, 1)]
    facts["ten-year gap below zero years"] = list(ten.index[ten.iloc[:, 0] < 0])

    # 2. three ratios, three periods
    periods = {"1951 to 1991": ("1951-07", "1991-12"), "1992 to 2006": ("1992-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}
    ratios = pd.DataFrame({name: [gap(value[k], a, b) for a, b in periods.values()] for k, name in
                           {"Book": "Book", "Earnings": "Earnings", "Cash flow": "Cash flow"}.items()},
                          index=list(periods))
    out["ptb-ratios"] = {
        **chart("bar", "Cheapest minus most expensive 30% on three price ratios", ratios),
        "subtitle": "return per year, value-weighted, US shares, July 1951 to December 2025",
        "source": f"Kenneth French Data Library, US portfolios formed on BE/ME, E/P and CF/P, {END}",
        "note": [
            "Each bar is the compound return per year of the cheapest 30% of US shares minus that of the most expensive 30%, "
            "sorted every June on book-to-market, earnings-to-price or cash flow-to-price (earnings plus depreciation). "
            "Companies with negative earnings or cash flow are left out of those two sorts. The portfolios are value-weighted.",
            "Month by month, book against earnings: from 2007 to 2025 the difference is about 0.2 percentage points a year "
            "(t-value -0.1), from 2007 to 2020 2.4 points (t-value -1.1). Neither can be told apart from chance.",
        ],
    }
    facts["ratios"] = (ratios * 100).round(1).to_dict()
    spreads = {k: v["Hi 30"] - v["Lo 30"] for k, v in value.items()}
    for label, (a, b) in {**periods, "2007 to 2020": ("2007-01", "2020-12"), "2021 to 2025": ("2021-01", "2025-12")}.items():
        diff = (spreads["Book"] - spreads["Earnings"]).loc[a:b]
        facts[f"book minus earnings {label}"] = [round(diff.mean() * 1200, 1), round(t_value(diff), 1)]
        facts[f"three ratios {label}"] = [round(gap(value[k], a, b) * 100, 1) for k in files]
    facts["correlation of spreads"] = pd.DataFrame(spreads).loc["1951-07":].corr().round(2).to_dict()

    # 3. the valuation gap: price to book of the two groups at each December
    sums = french_table(files["Book"], "Sum of BE / Sum of ME", monthly=False)
    sums.index = sums.index - 1  # the row of year Y holds market values of December Y-1
    sums = sums.loc[1926:2025]
    price_to_book = pd.DataFrame({"Most expensive 30%": 1 / sums["Lo 30"], "Cheapest 30%": 1 / sums["Hi 30"]})
    price_to_book.index = price_to_book.index.astype(str)
    times = pd.DataFrame({"Most expensive over cheapest": price_to_book["Most expensive 30%"] / price_to_book["Cheapest 30%"]})
    gap_markers = [{"x": "1999", "label": "Dot-com peak"}, {"x": "2007", "label": "2007"}]
    out["ptb-gap"] = {
        "type": "tabs",
        "title": "Price to book of the cheapest and most expensive US shares",
        "subtitle": "market value over book value of each group at the end of December, 1926 to 2025",
        "source": f"{LIBRARY}, {END}",
        "note": [
            "Each group's price to book is the sum of its market values at the end of December over the sum of its book "
            "equity of the fiscal year that ended in that calendar year, as French reports it for the sort of the next June. "
            "The groups are the cheapest and most expensive 30% of US shares on book-to-market.",
            "Shares move between the groups every June, so a wider gap is not the same as the return of the two groups, "
            "but it shows how far apart the market priced them. After the wide gaps of the 1930s and of 1999, the cheapest 30% "
            "beat the most expensive 30% by 6.5% a year from 1935 to 1944 and by 7.2% a year from 2000 to 2009.",
        ],
        "tabs": [
            {**chart("line", "Price to book", price_to_book, fmt="multiple", digits=2, log=True, markers=gap_markers), "label": "Price to book",
             "subtitle": "market value over book value at the end of December, 1926 to 2025, log scale"},
            {**chart("line", "How many times more expensive", times, fmt="multiple", digits=2, area=True, markers=gap_markers), "label": "Times more expensive",
             "subtitle": "price to book of the most expensive 30% over that of the cheapest 30%, end of December, 1926 to 2025"},
        ],
    }
    t = times.iloc[:, 0]
    facts["times"] = {y: round(float(t[y]), 1) for y in ["1926", "1962", "1990", "1998", "1999", "2006", "2007", "2019", "2020", "2021", "2024", "2025"]}
    facts["times median 1926-2025 / 1926-2006"] = [round(float(t.median()), 1), round(float(t.loc[:"2006"].median()), 1)]
    facts["price to book 2025"] = price_to_book.loc["2025"].round(2).to_dict()
    facts["price to book 2006"] = price_to_book.loc["2006"].round(2).to_dict()

    # 5a. companies with negative book value, and value- against equal-weighted
    firms = french_table(files["Book"], "Number of Firms in Portfolios")
    december = firms[firms.index.month == 12]
    total = december[["<= 0", "Lo 30", "Med 40", "Hi 30"]].sum(axis=1)
    negative = pd.DataFrame({"Share with book value of zero or less": december["<= 0"] / total})
    negative.index = [str(m.year) for m in negative.index]
    weights = {"1926 to 2025": ("1926-07", "2025-12"), "1963 to 1991": ("1963-07", "1991-12"), "1992 to 2006": ("1992-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}
    weighting = pd.DataFrame({
        "By market value": [gap(book, a, b) for a, b in weights.values()],
        "Equally": [gap(equal, a, b) for a, b in weights.values()],
    }, index=list(weights))
    out["ptb-traps"] = {
        "type": "tabs",
        "title": "Negative book value and the weighting of US shares",
        "subtitle": "US shares, 1926 to 2025",
        "source": f"{LIBRARY}, {END}",
        "note": [
            "French leaves companies with a book value of zero or less out of the sort into cheap and expensive shares. "
            "The share counts them in December among all companies with a book value.",
            "The gap is the compound return per year of the cheapest 30% minus the most expensive 30% on book-to-market. "
            "Equally weighted, every company counts the same, so small companies, which are most of the companies, carry it.",
        ],
        "tabs": [
            {**chart("line", "Companies with negative book value", negative, area=True), "label": "Negative book value",
             "subtitle": "share of US listed companies with a book value of zero or less, December, 1926 to 2025"},
            {**chart("bar", "Cheapest minus most expensive 30%, by weighting", weighting), "label": "Small and large",
             "subtitle": "return per year, cheapest minus most expensive 30% on book-to-market, value- and equally weighted"},
        ],
    }
    share = negative.iloc[:, 0]
    facts["negative share"] = {y: round(float(share[y]) * 100, 1) for y in ["1926", "1963", "1980", "1990", "2000", "2010", "2020", "2025"]}
    facts["negative count 2025"] = [int(december["<= 0"].iloc[-1]), int(total.iloc[-1])]
    facts["weighting"] = (weighting * 100).round(1).to_dict()


def stack(pattern: str, key: str) -> pd.DataFrame:
    parts = [pd.read_pickle(path)[key] for path in sorted(glob.glob(str(pattern)))]
    table = pd.concat(parts)
    table = table[~table.index.duplicated()]
    table.columns = [int(str(c)[:4]) for c in table.columns]
    return table.T.groupby(level=0).last().T


def sp500_chart(out: dict, facts: dict) -> None:
    members = json.loads((CACHES / "equal-weight" / "members.json").read_text())
    prices = pd.concat([pd.read_pickle(p)["Close"] for p in sorted(glob.glob(str(CACHES / "equal-weight" / "prices_*.pkl")))], axis=1)
    prices = prices.loc[:, ~prices.columns.duplicated()]
    if hasattr(prices.index, "to_timestamp"):
        prices.index = prices.index.to_timestamp()
    returns = prices.resample("ME").last().pct_change(fill_method=None)
    returns = returns.mask((returns > 3) | (returns < -0.95))
    returns.index = returns.index.to_period("M")

    pb = stack(CACHES / "piotroski-f-score" / "f" / "f_*.pkl", "pb")
    balance = pd.concat([pd.read_pickle(p)["bs"] for p in sorted(glob.glob(str(CACHES / "interest-coverage" / "s" / "s_*.pkl")))])
    balance = balance[~balance.index.duplicated()]
    balance.columns = [int(str(c)[:4]) for c in balance.columns]
    equity = balance.xs("Total Equity", level=1).T.groupby(level=0).last().T
    income = pd.concat([pd.read_pickle(p)["inc"] for p in sorted(glob.glob(str(PTB_CACHE / "r" / "r_*.pkl")))])
    income = income[~income.index.duplicated()]
    income.columns = [int(str(c)[:4]) for c in income.columns]
    rd = income.xs("Research and Development Expenses", level=1).clip(lower=0).T.groupby(level=0).sum(min_count=1).T
    rd = rd.reindex(columns=range(1980, 2026)).fillna(0)
    knowledge = sum(rd.shift(k, axis=1) * (1 - k / 5) for k in range(5))  # five years, written off in straight lines

    tickers = pb.index.intersection(equity.index)
    market_value = (pb * equity).reindex(tickers)
    reported = (1 / pb).where(pb > 0).reindex(tickers)
    with_rd = ((equity.reindex(tickers) + knowledge.reindex(index=tickers, columns=equity.columns).fillna(0)) / market_value)
    with_rd = with_rd.where(reported.notna())

    def fifths(signal):
        rows, moved = {}, {}
        for year in range(1990, 2025):
            names = [t for t in members.get(f"{year + 1}-04", []) if t in signal.index]
            start = pd.Period(f"{year + 1}-05", "M")
            s = signal.loc[names, year].replace([np.inf, -np.inf], np.nan).dropna()
            s = s[[t for t in s.index if t in returns.columns and pd.notna(returns.at[start - 1, t])]]
            group = pd.qcut(s.rank(method="first"), 5, labels=False)
            for month in [m for m in pd.period_range(start, start + 11, freq="M") if m in returns.index]:
                r = returns.loc[month, s.index]
                rows[month] = {"Cheapest fifth": r[group == 4].mean(), "Most expensive fifth": r[group == 0].mean(), "Count": len(s)}
            moved[year] = group
        return pd.DataFrame(rows).T, moved

    plain, plain_groups = fifths(reported)
    adjusted, adjusted_groups = fifths(with_rd)
    periods = {"1991 to 2006": ("1991-05", "2006-12"), "2007 to 2025": ("2007-01", "2025-12"), "1991 to 2025": ("1991-05", "2025-12")}

    def gaps(table):
        return [per_year(table.loc[a:b, "Cheapest fifth"]) - per_year(table.loc[a:b, "Most expensive fifth"]) for a, b in periods.values()]

    frame = pd.DataFrame({"Book value as reported": gaps(plain), "With R&D as an asset": gaps(adjusted)}, index=list(periods))
    out["ptb-rd"] = {
        **chart("bar", "Cheapest minus most expensive fifth of the S&P 500 on price to book", frame),
        "cards": False,
        "subtitle": "return per year, equally weighted, May 1991 to December 2025",
        "source": f"S&P 500 members, financial statements and daily prices via FinancialModelingPrep; {END}",
        "note": [
            "Every 1 May the members of the S&P 500 at the end of April with a positive book value are sorted into fifths on "
            "book-to-market of their last fiscal year and held for twelve months, equally weighted. Members that later left "
            "the index are included where their statements are available. They don't reach back for every member, and the "
            "missing ones are often companies that disappeared later: the first sort, of May 1991, has about 150 companies, the one of May 2006 about 330.",
            "With R&D counted as an asset, the R&D of the past five years is added to book equity, written off in straight "
            "lines over five years. In the sort of May 2025 that moved about a sixth of the companies into another fifth.",
            "None of the gaps after 2007 can be told apart from chance. The gaps of 1991 to 2006 rest on few companies in the early years and move with how the members are collected, so read them as rough.",
        ],
    }
    facts["sp500 gaps"] = (frame * 100).round(1).to_dict()
    for label, table in {"reported": plain, "rd": adjusted}.items():
        diff = (table["Cheapest fifth"] - table["Most expensive fifth"])
        facts[f"sp500 t {label}"] = {k: round(t_value(diff.loc[a:b]), 1) for k, (a, b) in periods.items()}
    facts["sp500 counts"] = {str(m): int(plain.loc[m, "Count"]) for m in [pd.Period("1991-05", "M"), pd.Period("2006-05", "M"), pd.Period("2025-05", "M")]}
    for year in [2004, 2014, 2024]:
        a, b = plain_groups[year], adjusted_groups[year].reindex(plain_groups[year].index)
        names = a.index
        stock = knowledge.reindex(index=names)[year].sum() / equity.reindex(index=names)[year].sum()
        facts[f"moved {year}"] = [round(float((a != b).mean()) * 100), int(((a == 0) & (b != 0)).sum()), int((a == 0).sum()), round(float(stock) * 100)]


def main() -> None:
    out, facts = {}, {}
    french_charts(out, facts)
    sp500_chart(out, facts)
    order = ["ptb-growth", "ptb-ratios", "ptb-gap", "ptb-rd", "ptb-traps"]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": {k: out[k] for k in order}}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
