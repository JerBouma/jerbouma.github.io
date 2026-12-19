"""The charts of /articles/highest-interest-rates-in-us-history.

Writes assets/data/article-charts/highest-interest-rates-in-us-history.json and nothing else.
The OECD's long-term interest rate, Freddie Mac's mortgage rate, Robert Shiller's long rate
and stock market data and the New York Fed's term premium come through the Finance Toolkit
without a key.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/highest-interest-rates-in-us-history.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, FixedIncome
from financetoolkit.fixedincome.bonds import bond_model

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "highest-interest-rates-in-us-history"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

OECD = "OECD, Long-term interest rates"
FREDDIE = "Freddie Mac, Primary Mortgage Market Survey"
SHILLER = "Robert Shiller, US stock market data"
ACM = "Federal Reserve Bank of New York, Treasury term premia (Adrian, Crump and Moench)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, area=None, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    if area:
        for series in spec["series"]:
            series["area"] = area
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(series) -> pd.Series:
    series = series.dropna().astype(float)
    series.index = series.index.astype(str)
    return series.sort_index()


def month_return(yield_at_purchase: float, yield_a_month_later: float) -> float:
    """Return over one month of a 10-year bond bought at par, with a coupon equal to its yield."""
    left = 10 - 1 / 12
    price = bond_model.get_bond_price(100, yield_at_purchase, left, yield_a_month_later, 2)
    accrued = bond_model.get_accrued_interest(100, yield_at_purchase, left, 2)
    return (price + accrued) / 100 - 1


def bond_index(yields: pd.Series) -> pd.Series:
    """A 10-year bond sold after a month and replaced by a new one at par, start = 1."""
    returns = [month_return(yields.iloc[i - 1], yields.iloc[i]) for i in range(1, len(yields))]
    return pd.Series(np.cumprod([1.0, *[1 + r for r in returns]]), index=yields.index)


def charts() -> dict:
    out = {}

    economics = Economics(start_date="1871-01-01", end_date="2024-12-31")

    # the OECD's monthly 10-year government bond yield, the average of the days of each month
    ten_year = text_index(economics.get_long_term_interest_rate()["United States"]).loc["1960-01":"2024-12"]

    # Freddie Mac's weekly rate on new 30-year fixed-rate mortgages, and its monthly average
    weekly = text_index(economics.get_mortgage_rate_30_year()["United States"]).loc[:"2024-12-31"]
    mortgage = weekly.groupby(weekly.index.str[:7]).mean()

    # 1. the 10-year yield and the mortgage rate
    rates = pd.DataFrame({"yield": ten_year, "mortgage": mortgage}).loc["1960-01":"2024-12"]
    rates["gap"] = rates["mortgage"] - rates["yield"]
    out["r81-peak"] = {
        "type": "tabs",
        "title": "10-year Treasury yield and the 30-year mortgage rate",
        "subtitle": "United States, monthly averages, January 1960 to December 2024; the mortgage rate from April 1971",
        "note": [
            "The 10-year yield is the monthly average of the daily yield on Treasury securities at a constant maturity of ten years, as the OECD publishes it. Single days were higher than the monthly average.",
            "The mortgage rate is the monthly average of Freddie Mac's weekly survey of the rate lenders offer on a new 30-year fixed-rate home loan. The survey starts in April 1971. Its highest week was that of 9 October 1981, at 18.63%.",
        ],
        "source": f"{OECD}; {FREDDIE}",
        "tabs": [
            tab("Rates", chart("line", "10-year Treasury yield and the 30-year mortgage rate", rates, {"mortgage": "30-year mortgage rate", "yield": "10-year Treasury yield"}, "percent", 4)),
            tab("Gap", chart("line", "30-year mortgage rate minus the 10-year Treasury yield", rates.loc["1971-04":], {"gap": "Mortgage rate minus Treasury yield"}, "percent", 4, area=True)),
        ],
    }

    # the monthly payment on a 30-year loan of $100,000 at each weekly mortgage rate
    fixedincome = FixedIncome(start_date="1971-01-01", end_date="2024-12-31")
    payment = fixedincome.get_loan_payment(principal=100000)
    payment.index = payment.index.astype(str)

    # 2. the long rate since 1871 and how many months it spent at each level
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = shiller.index.astype(str)
    long_rate = shiller["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2024-12"]
    cpi = shiller["Consumer Price Index"].dropna().astype(float)

    edges = [0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14]
    to_peak = Econometrics(data=long_rate.loc[:"1981-09"].to_frame("Long rate"))
    at_peak = to_peak.get_level_significance(level=0.10, bins=edges).loc["Long rate"]
    whole = Econometrics(data=long_rate.to_frame("Long rate"))
    level = whole.get_level_significance(level=0.10, bins=edges).loc["Long rate"]
    labels = {
        "Observations At Or Below 0.02": "2% or less",
        "Observations Above 0.02 To 0.04": "2% to 4%",
        "Observations Above 0.04 To 0.06": "4% to 6%",
        "Observations Above 0.06 To 0.08": "6% to 8%",
        "Observations Above 0.08 To 0.1": "8% to 10%",
        "Observations Above 0.1 To 0.12": "10% to 12%",
        "Observations Above 0.12 To 0.14": "12% to 14%",
        "Observations Above 0.14": "Above 14%",
    }
    months = pd.DataFrame({"months": [int(level[key]) for key in labels]}, index=list(labels.values()))
    history = long_rate.to_frame("rate")
    out["r81-history"] = {
        "type": "tabs",
        "title": "Long-term US government bond yield",
        "subtitle": "United States, monthly, January 1871 to December 2024, and the number of months at each level",
        "note": [
            "Robert Shiller's long rate is the 10-year Treasury yield at constant maturity from 1953. Before that it joins the government bond yields of Sidney Homer's A History of Interest Rates, which are bonds of different and often longer maturities. The early years show the level of long rates, not the price of one comparable bond.",
            f"The second tab counts the {len(long_rate):,} months of January 1871 to December 2024 by the level of the yield.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Yield", chart("line", "Long-term US government bond yield", history, {"rate": "Long-term government bond yield"}, "percent", 4, area=True)),
            tab("Months per level", chart("bar", "Months at each level of the long-term yield", months, {"months": "Months"}, "plain", 0)),
        ],
    }

    # 3. what the yield consisted of: expected short rates and the term premium
    bonds = FixedIncome(start_date="1961-01-01", end_date="2024-12-31")
    premium = bonds.get_term_premium(maturity_years=[10])
    premium.index = premium.index.astype(str)
    premium.columns = [column[0] for column in premium.columns]
    premium = premium.dropna().astype(float)
    parts = premium.groupby(premium.index.str[:7]).mean().loc["1961-06":"2024-12"]
    parts["share"] = parts["Term Premium"] / parts["Fitted Yield"]
    out["r81-parts"] = chart(
        "line",
        "Expected short rate and term premium in the 10-year Treasury yield",
        parts,
        {"Fitted Yield": "Yield", "Expected Short Rate": "Expected rate", "Term Premium": "Premium"},
        "percent",
        4,
        directLabels=False,
        subtitle="United States, monthly averages of daily estimates, June 1961 to December 2024, zero-coupon yield with continuous compounding",
        note=[
            "The split comes from the term structure model of Adrian, Crump and Moench, which the Federal Reserve Bank of New York estimates for every day from June 1961. The expected short rate is the average short-term rate the model expects over the ten years, and the term premium is the rest of the yield.",
            "Neither part is observed. Other models give other levels, so the size of the premium is an estimate. The yield here is a fitted zero-coupon yield with continuous compounding, which is why it differs a little from the 10-year yield of the first chart.",
        ],
        source=ACM,
    )

    # 4. the decline: a 10-year bond rolled every month against shares, after inflation
    index = bond_index(long_rate.loc["1871-01":"2024-12"])
    real_bonds = index / cpi.reindex(index.index)
    real_shares = shiller["Real Total Return Price"].astype(float).reindex(index.index)
    span = slice("1981-09", "2020-07")
    race = pd.DataFrame({"bonds": real_bonds.loc[span] / real_bonds.loc["1981-09"] * 100, "shares": real_shares.loc[span] / real_shares.loc["1981-09"] * 100})
    decades = pd.DataFrame(
        {"yield": [long_rate.loc[f"{start}-01":f"{start + 9}-12"].mean() for start in range(1950, 2020, 10)]},
        index=[f"{start}s" for start in range(1950, 2020, 10)],
    )
    out["r81-decline"] = {
        "type": "tabs",
        "title": "Return on 10-year Treasuries and on shares after inflation",
        "subtitle": "United States, monthly, September 1981 to July 2020, September 1981 = 100, coupons and dividends reinvested, log scale; and the average 10-year yield per decade",
        "note": [
            "The bond line is a 10-year Treasury bought at par at the average yield of the month, sold a month later at the average yield of that month and replaced by a new one. Coupons are reinvested. The yields are monthly averages, so the line is close to the return a holder earned and not an exact index.",
            "The share line is Robert Shiller's real total return price of the S&P Composite, with dividends reinvested. Both lines are divided by the consumer price index.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("Bonds and shares", chart("line", "Return on 10-year Treasuries and on shares after inflation", race, {"shares": "Shares", "bonds": "10-year Treasuries"}, "number", 1, log=True)),
            tab("Yield per decade", chart("bar", "Average 10-year Treasury yield per decade", decades, {"yield": "Average yield"}, "percent", 4)),
        ],
    }

    # 5. then and now: the rise from the low of July 2020, next to the rise into September 1981
    later = long_rate.loc["2019-01":"2024-12"].to_frame("yield")

    # where it stands: the same long rate up to December 2025, and the 2020 bond position then
    recent = Economics(start_date="1871-01-01", end_date="2025-12-31").get_shiller_stock_market_data()
    recent.index = recent.index.astype(str)
    long_rate_2025 = recent["Long Interest Rate"].dropna().astype(float).loc["1871-01":"2025-12"]
    to_2025 = long_rate_2025.loc["2019-01":"2025-12"].to_frame("yield")
    index_2025 = bond_index(long_rate_2025)
    fall_2025 = index_2025 / index_2025.cummax() - 1
    fall = index / index.cummax() - 1
    first = fall.loc["1979-06":"1982-12"]
    second = fall.loc["2020-07":"2024-12"]
    length = max(len(first), len(second))
    episodes = pd.DataFrame(
        {
            "first": list(first) + [np.nan] * (length - len(first)),
            "second": list(second) + [np.nan] * (length - len(second)),
        },
        index=range(length),
    )
    out["r81-then-now"] = {
        "type": "tabs",
        "title": "10-year Treasury yield and the loss on a 10-year Treasury",
        "subtitle": "United States, monthly, January 2019 to December 2024 and to December 2025; and the loss from the earlier high with coupons reinvested, by months from June 1979 and from July 2020",
        "note": [
            "The loss is that of a 10-year Treasury bought at par, sold after a month and replaced by a new one, with coupons reinvested and before inflation, measured from its earlier high. It uses the monthly average yields of the first tab.",
            "The line of 1979 runs from June 1979 to December 1982 and that of 2020 from July 2020 to December 2024. In December 2025 the position of 2020 was 13.7% below its high.",
        ],
        "source": SHILLER,
        "tabs": [
            tab("2019 to 2024", chart("line", "10-year Treasury yield", later, {"yield": "10-year Treasury yield"}, "percent", 4, area=True)),
            tab("2019 to 2025", chart("line", "10-year Treasury yield", to_2025, {"yield": "10-year Treasury yield"}, "percent", 4, area=True)),
            tab("Loss", chart("line", "Loss on a 10-year Treasury from its earlier high", episodes, {"first": "From June 1979", "second": "From July 2020"}, "percent", 4, xname="Months from the start")),
        ],
    }

    # the numbers the text uses
    inflation = cpi / cpi.shift(12) - 1
    ahead = (cpi.shift(-120) / cpi) ** (1 / 10) - 1
    years = lambda a, b: (pd.Period(b, "M") - pd.Period(a, "M")).n / 12  # noqa: E731
    annual = lambda s, a, b: (s.loc[b] / s.loc[a]) ** (1 / years(a, b)) - 1  # noqa: E731
    gap_oecd = (ten_year - long_rate.reindex(ten_year.index)).abs()
    daily = premium
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "oecd vs shiller: max gap, month, months gap>0.0005": (round(gap_oecd.max(), 4), gap_oecd.idxmax(), int((gap_oecd > 0.0005).sum())),
        "ten-year: max, month, min, month": (ten_year.max(), ten_year.idxmax(), ten_year.min(), ten_year.idxmin()),
        "ten-year: 1977-01, 1977-12, 1979-09, 1980-06, 1981-10, 1982-12, 1986-12": [ten_year.loc[m] for m in ("1977-01", "1977-12", "1979-09", "1980-06", "1981-10", "1982-12", "1986-12")],
        "ten-year yearly means 1976-1987": ten_year.groupby(ten_year.index.str[:4]).mean().round(4).loc["1976":"1987"].to_dict(),
        "mortgage weekly: max, week, min, week": (weekly.max(), weekly.idxmax(), weekly.min(), weekly.idxmin()),
        "mortgage weekly: weeks >= 18, first, last; weeks >= 17; weeks>=10 first last": (int((weekly >= 0.18).sum()), weekly[weekly >= 0.18].index[0], weekly[weekly >= 0.18].index[-1], int((weekly >= 0.17).sum()), weekly[weekly >= 0.10].index[0], weekly[weekly >= 0.10].index[-1]),
        "mortgage monthly: max, month, 1977-01, 1981-09, 1981-10": (round(mortgage.max(), 4), mortgage.idxmax(), round(mortgage.loc["1977-01"], 4), round(mortgage.loc["1981-09"], 4), round(mortgage.loc["1981-10"], 4)),
        "gap: 1981-09, 1981-10, max, month, mean 1971-2024, mean 1971-1978": (round(rates.loc["1981-09", "gap"], 4), round(rates.loc["1981-10", "gap"], 4), round(rates["gap"].max(), 4), rates["gap"].idxmax(), round(rates["gap"].mean(), 4), round(rates["gap"].loc["1971-04":"1978-12"].mean(), 4)),
        "payment: columns": payment.columns.tolist(),
        "payment at max week, 1977-01 first week, min week": (payment.loc[weekly.idxmax()].round(2).to_dict(), payment.loc[payment.index[payment.index >= "1977-01-01"][0]].round(2).to_dict(), payment.loc[weekly.idxmin()].round(2).to_dict()),
        "long rate: n, max, month, min, month, mean, median": (len(long_rate), long_rate.max(), long_rate.idxmax(), long_rate.min(), long_rate.idxmin(), round(long_rate.mean(), 4), long_rate.median()),
        "long rate before 1966: max, month; first month above it; first above 6, 8": (long_rate.loc[:"1965-12"].max(), long_rate.loc[:"1965-12"].idxmax(), long_rate.index[(long_rate.index > "1873-01") & (long_rate > long_rate.loc[:"1965-12"].max())][0], long_rate.index[long_rate > 0.06][0], long_rate.index[long_rate > 0.08][0]),
        "long rate 1871-1965: mean, min, month, months above 5%": (round(long_rate.loc[:"1965-12"].mean(), 4), long_rate.loc[:"1965-12"].min(), long_rate.loc[:"1965-12"].idxmin(), int((long_rate.loc[:"1965-12"] > 0.05).sum())),
        "at peak (data to 1981-09)": at_peak.to_dict(),
        "whole (data to 2024-12)": level.to_dict(),
        "months above 10/12/14/15: n, first, last": {lv: (int((long_rate > lv).sum()), long_rate[long_rate > lv].index[0], long_rate[long_rate > lv].index[-1]) for lv in (0.10, 0.12, 0.14, 0.15)},
        "months per level": months["months"].to_dict(),
        "acm daily: fitted max, day; parts that day; tp max, day; tp min, day": (daily["Fitted Yield"].max(), daily["Fitted Yield"].idxmax(), daily.loc[daily["Fitted Yield"].idxmax()].to_dict(), daily["Term Premium"].max(), daily["Term Premium"].idxmax(), daily["Term Premium"].min(), daily["Term Premium"].idxmin()),
        "acm monthly: 1981-09, 1977-01, 1979-09, 1982-01, 2020-07, 2023-10": parts.loc[["1977-01", "1979-09", "1981-09", "1982-01", "2020-07", "2023-10"]].round(4).to_dict("index"),
        "acm monthly: tp max, month, min, month; share max, month; expected max, month": (round(parts["Term Premium"].max(), 4), parts["Term Premium"].idxmax(), round(parts["Term Premium"].min(), 4), parts["Term Premium"].idxmin(), round(parts["share"].max(), 4), parts["share"].idxmax(), round(parts["Expected Short Rate"].max(), 4), parts["Expected Short Rate"].idxmax()),
        "acm rise 1977-01 to 1981-09: yield, expected, premium": (parts.loc["1981-09"] - parts.loc["1977-01"]).round(4).to_dict(),
        "acm tp means: 1961-1969, 1970-1978, 1979-1985, 2010-2019": [round(parts["Term Premium"].loc[a:b].mean(), 4) for a, b in (("1961-06", "1969-12"), ("1970-01", "1978-12"), ("1979-01", "1985-12"), ("2010-01", "2019-12"))],
        "inflation: 1981-09, max 1979-82, month; next ten years from 1981-09; yield minus": (round(inflation.loc["1981-09"], 4), round(inflation.loc["1979-01":"1982-12"].max(), 4), inflation.loc["1979-01":"1982-12"].idxmax(), round(ahead.loc["1981-09"], 4), round(long_rate.loc["1981-09"] - ahead.loc["1981-09"], 4)),
        "race end (1981-09 = 100, 2020-07)": race.iloc[-1].round(1).to_dict(),
        "real per year 1981-09..2020-07: bonds, shares": (round(annual(real_bonds, "1981-09", "2020-07"), 4), round(annual(real_shares, "1981-09", "2020-07"), 4)),
        "nominal per year bonds 1981-09..2020-07, 1981-09..1991-09": (round(annual(index, "1981-09", "2020-07"), 4), round(annual(index, "1981-09", "1991-09"), 4)),
        "real per year: bonds 1941-01..1981-09, shares same; bonds 1871..1941": (round(annual(real_bonds, "1941-01", "1981-09"), 4), round(annual(real_shares, "1941-01", "1981-09"), 4), round(annual(real_bonds, "1871-01", "1941-01"), 4)),
        "race: bonds ahead of shares months, last month ahead": (int((race["bonds"] > race["shares"]).sum()), race.index[race["bonds"] > race["shares"]][-1] if (race["bonds"] > race["shares"]).any() else None, len(race)),
        "race at 1991-09, 2001-09, 2009-03, 2011-09": race.loc[["1991-09", "2001-09", "2009-03", "2011-09"]].round(1).to_dict("index"),
        "decades": decades["yield"].round(4).to_dict(),
        "calendar years with lower average yield than the year before, 1982-2020": (int((long_rate.groupby(long_rate.index.str[:4]).mean().diff().loc["1982":"2020"] < 0).sum()), 39),
        "later: 2020-07, max, month, 2024-12, rise": (later.loc["2020-07", "yield"], later["yield"].max(), later["yield"].idxmax(), later.loc["2024-12", "yield"], round(later["yield"].max() - later.loc["2020-07", "yield"], 4)),
        "first: yield 1979-06, 1980-06, 1981-09; loss min, month; loss at 1980-03; back at high": (long_rate.loc["1979-06"], long_rate.loc["1980-06"], long_rate.loc["1981-09"], round(first.min(), 4), first.idxmin(), round(first.loc["1980-03"], 4), fall.index[(fall.index > "1981-09") & (fall == 0)][0]),
        "second: loss min, month, 2024-12; months to low": (round(second.min(), 4), second.idxmin(), round(second.iloc[-1], 4), list(second.index).index(second.idxmin())),
        "largest loss of the index 1871-2024 before 2020, month, peak": (round(fall.loc[:"2020-06"].min(), 4), fall.loc[:"2020-06"].idxmin()),
        "real loss second: bonds real from 2020-07 to low": (round((real_bonds / real_bonds.cummax() - 1).loc["2020-07":].min(), 4), (real_bonds / real_bonds.cummax() - 1).loc["2020-07":].idxmin(), round((real_bonds / real_bonds.cummax() - 1).loc["1979-06":"1982-12"].min(), 4)),
        "to 2025: yield 2025-12, mean 2025, max 2025, min 2025; 2020 position loss at 2025-12, min after 2020-07": (to_2025.loc["2025-12", "yield"], round(to_2025.loc["2025-01":, "yield"].mean(), 4), to_2025.loc["2025-01":, "yield"].max(), to_2025.loc["2025-01":, "yield"].min(), round(fall_2025.loc["2025-12"], 4), round(fall_2025.loc["2020-07":].min(), 4)),
        "check: index to 2024 equals index_2025 to 2024": bool(np.allclose(index.values, index_2025.loc[:"2024-12"].values)),
        "duration at 15.32% and 0.62% (modified, 10-year par bond)": (round(float(bond_model.get_modified_duration(100, 0.1532, 10, 0.1532, 2)), 2), round(float(bond_model.get_modified_duration(100, 0.0062, 10, 0.0062, 2)), 2)),
        "one-point rise: price change at 15.32 and at 0.62": (round(bond_model.get_bond_price(100, 0.1532, 10, 0.1632, 2) - 100, 2), round(bond_model.get_bond_price(100, 0.0062, 10, 0.0162, 2) - 100, 2)),
    }
    for name, value in summary.items():
        print(name, ":", value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
