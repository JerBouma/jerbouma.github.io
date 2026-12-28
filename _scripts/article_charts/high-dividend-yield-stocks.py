"""The charts of /articles/high-dividend-yield-stocks.

Writes assets/data/article-charts/high-dividend-yield-stocks.json and nothing else, and prints the facts the
article quotes.

Kenneth French's US portfolios formed on dividend yield (D/P), with and without dividends, his portfolios formed
on book-to-market and his international portfolios formed on yield are read from his data library with the
Finance Toolkit's own downloader. The market and Treasury bill returns and the HML factor come from
`toolkit.performance.get_factor_returns`.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/high-dividend-yield-stocks.py

French sorts all NYSE, AMEX and NASDAQ shares at the end of every June on their dividends of the past year over
their market value. Shares without dividends get a group of their own ("<= 0"); the payers are split into the
lowest 30% ("Lo 30"), the middle 40% and the highest 30% ("Hi 30") with NYSE breakpoints. Utilities and
financials are included.
"""

import io
import json
import logging
import warnings
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Toolkit
from financetoolkit.performance.performance_model import KEN_FRENCH_URL, download_factor_file

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "high-dividend-yield-stocks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

LIBRARY = "Kenneth French Data Library, US portfolios formed on dividend yield"
END = "data to 31 December 2025"
SORT = (
    "At the end of every June Kenneth French sorts all US shares on the NYSE, AMEX and NASDAQ on their dividend "
    "yield: the dividends of the past year over the market value. Shares without a dividend form a group of their "
    "own. The payers are split into the 30% with the highest yield, the middle 40% and the 30% with the lowest "
    "yield, with breakpoints from NYSE shares. Utilities and financials are included. The groups are weighted by "
    "market value, so large companies dominate. Returns include dividends and are before costs and taxes."
)
NAMES = {"Hi 30": "Highest-yield 30%", "Lo 30": "Lowest-yield 30%", "<= 0": "No dividend"}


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


def french_lines(file: str) -> list:
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + file))) as archive:
        name = [n for n in archive.namelist() if not n.endswith("/")][0]
        return archive.open(name).read().decode("latin-1").splitlines()


def french_table(file: str, section: str) -> pd.DataFrame:
    """One monthly table of a Kenneth French CSV file, by the exact title of its section, in decimals."""
    lines = french_lines(file)
    header = [i for i, line in enumerate(lines) if line.strip() == section][0] + 1
    rows = []
    for line in lines[header + 1 :]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line)
    table = pd.read_csv(io.StringIO("\n".join([lines[header], *rows])), index_col=0, skipinitialspace=True)
    table.columns = table.columns.str.strip()
    table = table.mask(table <= -99.99)
    table.index = pd.PeriodIndex(pd.to_datetime(table.index.astype(str), format="%Y%m"), freq="M")
    return table.loc[:"2025-12"]


def international(section_start: int = 1) -> pd.DataFrame:
    """The first table (value-weighted dollar returns) of French's index of all markets outside the US."""
    with zipfile.ZipFile(io.BytesIO(download_factor_file(KEN_FRENCH_URL + "F-F_International_Indices.zip"))) as archive:
        lines = archive.open("Ind_all.Dat").read().decode("latin-1").splitlines()
    rows = []
    for line in lines[4:]:
        if not line.strip() or not line.strip()[0].isdigit():
            break
        rows.append(line.split())
    columns = ["Mkt", "BM High", "BM Low", "EP High", "EP Low", "CEP High", "CEP Low", "Yld High", "Yld Low", "Yld Zero"]
    table = pd.DataFrame([r[1:] for r in rows], index=[r[0] for r in rows], columns=columns).astype(float)
    table = table.mask(table <= -99.99) / 100
    table.index = pd.PeriodIndex(pd.to_datetime(table.index, format="%Y%m"), freq="M")
    return table.loc[:"2025-12"]


def per_year(returns) -> float:
    returns = returns.dropna()
    return float((1 + returns).prod() ** (12 / len(returns)) - 1)


def gap(table, start, end, high="Hi 30", low="Lo 30") -> float:
    part = table.loc[start:end]
    return per_year(part[high]) - per_year(part[low])


def t_value(returns) -> float:
    returns = returns.dropna()
    return float(returns.mean() / returns.std() * np.sqrt(len(returns)))


def regression(y, x) -> dict:
    data = pd.concat([y, x], axis=1).dropna()
    target = data.iloc[:, 0].to_numpy()
    design = np.column_stack([np.ones(len(data)), data.iloc[:, 1:].to_numpy()])
    beta, *_ = np.linalg.lstsq(design, target, rcond=None)
    residual = target - design @ beta
    variance = residual @ residual / (len(target) - design.shape[1])
    se = np.sqrt(np.diag(variance * np.linalg.inv(design.T @ design)))
    r2 = 1 - residual @ residual / ((target - target.mean()) @ (target - target.mean()))
    names = ["alpha", *x.columns]
    return {
        "coef": dict(zip(names, beta.tolist())),
        "t": dict(zip(names, (beta / se).tolist())),
        "alpha_per_year": float(beta[0] * 12),
        "r2": float(r2),
        "months": len(target),
    }



def main() -> None:
    facts: dict = {}
    out: dict = {}

    total = french_table("Portfolios_Formed_on_D-P_CSV.zip", "Value Weight Returns -- Monthly") / 100
    total_equal = french_table("Portfolios_Formed_on_D-P_CSV.zip", "Equal Weight Returns -- Monthly") / 100
    price = french_table("Portfolios_Formed_on_D-P_Wout_Div_CSV.zip", "Value Weight Returns -- Monthly") / 100
    firms = french_table("Portfolios_Formed_on_D-P_CSV.zip", "Number of Firms in Portfolios") * 100
    size = french_table("Portfolios_Formed_on_D-P_CSV.zip", "Average Firm Size") * 100
    book = french_table("Portfolios_Formed_on_BE-ME_CSV.zip", "Value Weight Returns -- Monthly") / 100

    toolkit = Toolkit(["SPY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1926-07-01", end_date="2025-12-31", benchmark_ticker=None)
    factors = toolkit.performance.get_factor_returns(["Mkt-RF", "HML", "RF"], period="monthly").loc[:"2025-12"]
    market = factors["Mkt-RF"] + factors["RF"]

    start = "1927-07"
    spread = (total["Hi 30"] - total["Lo 30"]).loc[start:]
    periods = {
        "1927 to 2025": (start, "2025-12"),
        "1927 to 1979": (start, "1979-12"),
        "1980 to 2025": ("1980-01", "2025-12"),
        "1927 to 2006": (start, "2006-12"),
        "2007 to 2025": ("2007-01", "2025-12"),
    }
    facts["per_year"] = {p: {NAMES[c]: per_year(total.loc[a:b, c]) for c in NAMES} | {"Market": per_year(market.loc[a:b])} for p, (a, b) in periods.items()}
    facts["gap"] = {p: gap(total, a, b) for p, (a, b) in periods.items()}
    facts["gap_equal"] = {p: gap(total_equal, a, b) for p, (a, b) in periods.items()}
    facts["gap_t"] = {p: t_value(spread.loc[a:b]) for p, (a, b) in periods.items()}
    facts["no_dividend_equal"] = {p: per_year(total_equal.loc[a:b, "<= 0"]) for p, (a, b) in periods.items()}
    facts["volatility"] = {NAMES[c]: float(total.loc[start:, c].std() * np.sqrt(12)) for c in NAMES}
    facts["beta"] = {NAMES[c]: regression((total[c] - factors["RF"]).loc[start:], factors[["Mkt-RF"]].loc[start:])["coef"]["Mkt-RF"] for c in NAMES}

    # 1. the value of $1, and the gap over ten-year windows
    wealth = (1 + total.loc[start:, list(NAMES)]).cumprod()
    wealth = pd.concat([pd.DataFrame(1.0, index=[wealth.index[0] - 1], columns=wealth.columns), wealth])
    kept = wealth[(wealth.index.month == 12) | (wealth.index == wealth.index[0])].rename(columns=NAMES)
    kept.index = [str(i.year) if i.month == 12 else "1927" for i in kept.index]

    facts["dollar_2025"] = {c: float(kept[c].iloc[-1]) for c in kept}
    ten = pd.DataFrame({"Highest minus lowest yield": {y: gap(total, f"{y - 9}-01", f"{y}-12") for y in range(1937, 2026)}})
    facts["ten_year_gap"] = {y: float(ten.loc[y].iloc[0]) for y in (1999, 2006, 2012, 2019, 2025)}
    facts["ten_year_gap_negative_years"] = [int(y) for y in ten.index if ten.loc[y].iloc[0] < 0]
    markers = [{"x": "1979", "label": "Litzenberger and Ramaswamy"}, {"x": "2007", "label": "2007"}]
    out["hdy-growth"] = {
        "type": "tabs",
        "title": "US shares sorted on dividend yield",
        "subtitle": "value of $1, value-weighted, July 1927 to December 2025, log scale",
        "source": f"{LIBRARY}, {END}",
        "note": [
            SORT,
            f"The highest-yield 30% earned {facts['gap']['1927 to 2025']:.1%} a year more than the lowest-yield 30% from July 1927 "
            f"to December 2025. A plain t-value on the monthly differences is {facts['gap_t']['1927 to 2025']:.1f}, so a gap of that "
            "size could simply be chance. To December 2006 the gap was "
            f"{facts['gap']['1927 to 2006']:.1%} a year, from January 2007 {facts['gap']['2007 to 2025']:.1%}. From 1927 to 1979, before "
            f"Litzenberger and Ramaswamy published, it was {facts['gap']['1927 to 1979']:.1%} a year, and from 1980 to 2025 "
            f"{facts['gap']['1980 to 2025']:.1%}.",
        ],
        "tabs": [
            {**chart("line", "Value of $1", kept, fmt="usd", digits=2, log=True, markers=markers), "label": "Value of $1",
             "subtitle": "value of $1 invested at the end of June 1927, value-weighted, log scale"},
            {**chart("line", "Gap per year over the past ten years", ten, area=True, markers=[{"x": "2007", "label": "2007"}]), "label": "Ten-year gap",
             "subtitle": "return per year of the highest-yield 30% minus the lowest-yield 30%, ten calendar years to each December, 1937 to 2025"},
        ],
    }

    # 2. the dividend against the price gain
    split = {}
    for c in ["Hi 30", "Lo 30", "<= 0"]:
        whole = per_year(total.loc[start:"2025-12", c])
        gain = per_year(price.loc[start:"2025-12", c])
        split[NAMES[c]] = {"Price gain": gain, "Dividends": whole - gain, "Total": whole}
    for p, (a, b) in {"1927 to 2006": (start, "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}.items():
        for c in ["Hi 30", "Lo 30"]:
            whole, gain = per_year(total.loc[a:b, c]), per_year(price.loc[a:b, c])
            split[f"{NAMES[c]}, {p}"] = {"Price gain": gain, "Dividends": whole - gain, "Total": whole}
    facts["split"] = split
    split_frame = pd.DataFrame({k: split[k] for k in ["Highest-yield 30%", "Lowest-yield 30%", "No dividend"]}).T[["Price gain", "Dividends"]]
    out["hdy-income"] = {
        "type": "bar",
        "stack": True,
        "title": "Price gain and dividends of US shares sorted on dividend yield",
        "x": list(split_frame.index),
        "format": "percent",
        "series": [{"name": c, "data": values(split_frame[c])} for c in split_frame],
        "subtitle": "return per year, value-weighted, July 1927 to December 2025",
        "source": f"{LIBRARY}, with and without dividends, {END}",
        "note": [
            "French publishes the same portfolios once with dividends and once without. The price gain is the compound return "
            "per year without dividends, the dividend part is the total return per year minus the price gain.",
            f"Over the whole period the highest-yield 30% returned {split['Highest-yield 30%']['Total']:.1%} a year and the "
            f"lowest-yield 30% {split['Lowest-yield 30%']['Total']:.1%}. Shares without a dividend have a dividend part close to zero; "
            "what is left comes from shares that started paying during the year.",
            "From 2007 to 2025 the price of the lowest-yield 30% rose by about 10% a year, twice as fast as that of the highest-yield 30%.",
        ],
    }

    # 3. a value bet: the yield gap next to the book-to-market gap, and the regression
    value_ten = {y: per_year(book.loc[f"{y - 9}-01":f"{y}-12", "Hi 30"]) - per_year(book.loc[f"{y - 9}-01":f"{y}-12", "Lo 30"]) for y in range(1937, 2026)}
    both = pd.DataFrame({"Dividend yield": ten.iloc[:, 0], "Book value": pd.Series(value_ten)})
    book_spread = (book["Hi 30"] - book["Lo 30"]).loc[start:]
    facts["corr_monthly_with_book_spread"] = float(spread.corr(book_spread))
    facts["corr_ten_year"] = float(both.corr().iloc[0, 1])
    facts["book_gap"] = {p: gap(book, a, b) for p, (a, b) in periods.items()}
    x_capm = factors[["Mkt-RF"]].loc[start:]
    x_value = factors[["Mkt-RF", "HML"]].loc[start:]
    facts["capm"] = {p: regression(spread.loc[a:b], x_capm.loc[a:b]) for p, (a, b) in periods.items()}
    facts["with_hml"] = {p: regression(spread.loc[a:b], x_value.loc[a:b]) for p, (a, b) in periods.items()}
    full_capm, full_value = facts["capm"]["1927 to 2025"], facts["with_hml"]["1927 to 2025"]
    out["hdy-value"] = {
        **chart("line", "High minus low yield and cheap minus expensive book value", both, markers=[{"x": "1999", "label": "Dot-com peak"}, {"x": "2007", "label": "2007"}]),
        "subtitle": "return per year of the high minus the low group over ten calendar years to each December, value-weighted, 1937 to 2025",
        "source": f"Kenneth French Data Library, US portfolios formed on dividend yield and on book-to-market, {END}",
        "note": [
            "Both lines are the highest 30% minus the lowest 30%, value-weighted: on dividend yield for the first, on book-to-market "
            "(book value over market value, the cheapest against the most expensive) for the second. Companies without a dividend "
            "or with negative book value are in neither.",
            f"Month by month the two gaps have a correlation of {facts['corr_monthly_with_book_spread']:.2f}. In a regression of the "
            f"monthly yield gap on the market and on Fama and French's value factor HML from July 1927 to December 2025, the gap "
            f"loads {full_value['coef']['HML']:.2f} on HML and {full_value['coef']['Mkt-RF']:.2f} on the market (R² {full_value['r2']:.2f}), "
            f"and what is left, the alpha, is {full_value['alpha_per_year']:.1%} a year (t {full_value['t']['alpha']:.1f}). Against the "
            f"market alone the alpha is {full_capm['alpha_per_year']:.1%} a year (t {full_capm['t']['alpha']:.1f}).",
        ],
    }

    # 4. the falls of the market: every fall of 20% or more in month-end values, peak to trough
    wealth_market = (1 + market.loc[start:]).cumprod()
    episodes, inside = [], False
    drawdown = wealth_market / wealth_market.cummax() - 1
    for month in wealth_market.index:
        if drawdown[month] < 0 and not inside:
            inside, peak, trough = True, month - 1, month
        if inside:
            if wealth_market[month] < wealth_market[trough]:
                trough = month
            if drawdown[month] == 0:
                episodes.append((peak, trough))
                inside = False
    if inside:
        episodes.append((peak, trough))
    falls = []
    for peak, trough in episodes:
        fall = wealth_market[trough] / wealth_market[peak] - 1
        if fall <= -0.2:
            window = total.loc[peak + 1 : trough]
            falls.append({
                "label": f"{peak.year}",
                "peak": str(peak), "trough": str(trough), "Market": float(fall),
                "Highest-yield 30%": float((1 + window["Hi 30"]).prod() - 1),
                "Lowest-yield 30%": float((1 + window["Lo 30"]).prod() - 1),
            })
    facts["falls"] = falls
    facts["falls_high_better"] = sum(f["Highest-yield 30%"] > f["Lowest-yield 30%"] for f in falls)
    fall_frame = pd.DataFrame(falls).set_index("label")[["Highest-yield 30%", "Lowest-yield 30%"]]
    out["hdy-falls"] = {
        **chart("bar", "US shares sorted on dividend yield in falls of the stock market", fall_frame),
        "subtitle": "return from the market's month-end peak to its trough, value-weighted, every fall of 20% or more, 1927 to 2025",
        "source": f"{LIBRARY}; market returns from the Fama/French factors; {END}",
        "note": [
            "A fall is every drop of the US market (French's value-weighted market, with dividends) of 20% or more from a month-end "
            "high to the lowest month-end before the next high. The bars are the returns of the two groups over the same months.",
            f"The highest-yield 30% fell less than the lowest-yield 30% in {facts['falls_high_better']} of the {len(falls)} falls.",
            "Over the whole period both groups swung about 20% a year. Before 1980 they moved about as much with the market; since "
            "1980 the highest-yield 30% moved clearly less with it.",
        ],
    }

    # 5. who pays: the share of companies and of market value without a dividend, every December
    december = firms[firms.index.month == 12]
    groups = ["<= 0", "Lo 30", "Med 40", "Hi 30"]
    count_share = december["<= 0"] / december[groups].sum(axis=1)
    value = (size * firms)[groups]
    value = value[value.index.month == 12]
    value_share = value["<= 0"] / value.sum(axis=1)
    payers = pd.DataFrame({"Share of companies": count_share, "Share of market value": value_share})
    payers.index = [str(i.year) for i in payers.index]
    # from 1974: AMEX shares enter the data in 1962 and NASDAQ shares at the end of 1972 (almost all in the no-dividend group in the June 1973 sort)
    payers = payers.loc["1974":]
    facts["no_dividend_share"] = {y: payers.loc[y].to_dict() for y in ("1978", "1999", "2000", "2002", "2025")}
    facts["no_dividend_peak"] = (payers["Share of companies"].idxmax(), float(payers["Share of companies"].max()))
    weight = pd.DataFrame({"By market value": facts["gap"], "Every company the same": facts["gap_equal"]}).loc[["1927 to 2006", "2007 to 2025", "1927 to 2025"]]
    world = international()
    facts["world"] = {p: {"gap": gap(world, a, b, "Yld High", "Yld Low"), "high": per_year(world.loc[a:b, "Yld High"]), "low": per_year(world.loc[a:b, "Yld Low"]),
                          "book_gap": gap(world, a, b, "BM High", "BM Low")}
                      for p, (a, b) in {"1975 to 2025": ("1975-01", "2025-12"), "1975 to 2006": ("1975-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}.items()}
    facts["world_t"] = t_value((world["Yld High"] - world["Yld Low"]).loc["1975-01":"2025-12"])
    world_x = pd.DataFrame({"Mkt-RF": world["Mkt"] - factors["RF"], "BM": world["BM High"] - world["BM Low"]}).loc["1975-01":"2025-12"]
    world_y = (world["Yld High"] - world["Yld Low"]).loc["1975-01":"2025-12"]
    facts["world_regression"] = {p: regression(world_y.loc[a:b], world_x.loc[a:b]) for p, (a, b) in {"1975 to 2025": ("1975-01", "2025-12"), "1975 to 2006": ("1975-01", "2006-12"), "2007 to 2025": ("2007-01", "2025-12")}.items()}
    us_since_1975 = gap(total, "1975-01", "2025-12")
    facts["us_gap_1975"] = us_since_1975
    out["hdy-payers"] = {
        "type": "tabs",
        "title": "US shares without a dividend and the weighting of the yield gap",
        "subtitle": "US shares, 1927 to 2025",
        "source": f"{LIBRARY}, {END}",
        "note": [
            "The share of companies counts the companies French puts in the group without a dividend in each December among all "
            "companies in the sort. The share of market value multiplies each group's number of companies by their average size.",
            "The line starts in 1974. Before that the data holds NYSE shares only (with AMEX shares from 1962), and NASDAQ shares, "
            "which entered at the end of 1972, were almost all counted without a dividend in the first sort after that.",
            "The gap is the compound return per year of the highest-yield 30% minus the lowest-yield 30%. Weighted by market value, "
            "large companies carry it; with every company the same, the many small ones do. Shares without a dividend earned "
            f"{facts['per_year']['2007 to 2025']['No dividend']:.1%} a year from 2007 to 2025 weighted by market value, the best of all "
            f"groups, and {facts['no_dividend_equal']['2007 to 2025']:.1%} with every company the same, the worst.",
        ],
        "tabs": [
            {**chart("line", "US shares without a dividend", payers), "label": "No dividend",
             "subtitle": "share of US listed companies and of their market value in the group without a dividend, December, 1974 to 2025"},
            {**chart("bar", "Highest minus lowest yield, by weighting", weight), "label": "Weighting",
             "subtitle": "return per year of the highest-yield 30% minus the lowest-yield 30%, July 1927 to December 2025"},
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
