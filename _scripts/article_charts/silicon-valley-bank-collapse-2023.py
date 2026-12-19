"""The charts of /articles/silicon-valley-bank-collapse-2023.

Writes assets/data/article-charts/silicon-valley-bank-collapse-2023.json and nothing else.
US Treasury yields, the daily policy rates of the BIS, the Federal Reserve's weekly balance
sheet and Freddie Mac's mortgage rate come through the Finance Toolkit without a key. The
share and fund prices need a FinancialModelingPrep key in the environment
(FINANCIAL_MODELING_PREP_KEY).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/silicon-valley-bank-collapse-2023.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "silicon-valley-bank-collapse-2023"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

TREASURY = "US Department of the Treasury, daily par yield curve rates"
BIS = "Bank for International Settlements, central bank policy rates"
PRICES = "Daily prices via FinancialModelingPrep"
FED = "Federal Reserve, H.4.1 total assets"
FREDDIE = "Freddie Mac, Primary Mortgage Market Survey"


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


def charts() -> dict:
    out = {}

    # US Treasury yields, daily from 1990
    fixedincome = FixedIncome(start_date="1990-01-02", end_date="2023-12-29")
    treasury = fixedincome.get_treasury_rates()
    treasury.index = treasury.index.astype(str)
    treasury = treasury.sort_index()
    two = treasury["2 Year"].dropna().astype(float)
    seven = treasury["7 Year"].dropna().astype(float)
    ten = treasury["10 Year"].dropna().astype(float)

    economics = Economics(start_date="1971-01-01", end_date="2023-12-31")
    policy = text_index(economics.get_central_bank_policy_rate(countries="United States", period="daily")["United States"])

    # 1. yields and the policy rate
    rates = pd.DataFrame({"two": two, "ten": ten}).loc["2021-01-04":"2023-03-31"]
    rates["policy"] = policy.reindex(rates.index).ffill()
    out["svb-rates"] = chart(
        "line",
        "US Treasury yields and the policy rate",
        rates,
        {"two": "2-year Treasury yield", "ten": "10-year Treasury yield", "policy": "Policy rate"},
        "percent",
        4,
        subtitle="United States, daily, 4 January 2021 to 31 March 2023",
        note=[
            "The policy rate is the middle of the Federal Reserve's target range for the federal funds rate, so a range of 4.50% to 4.75% shows as about 4.62%.",
            "The Treasury yields are par yields: the coupon a new Treasury security of that maturity would need to trade at 100, read by the Treasury from the market each day.",
        ],
        source=f"{TREASURY}; {BIS}",
    )

    # 2. what bonds bought in 2020 and 2021 were worth: two bond funds with their interest
    toolkit = Toolkit(
        ["MBB", "IEF", "SIVB", "KRE", "SPY", "FRC"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="2020-12-31",
        end_date="2023-12-29",
        benchmark_ticker=None,
    )
    prices = toolkit.get_historical_data()["Adj Close"].astype(float)
    prices.index = prices.index.astype(str)
    prices = prices.sort_index()

    bonds = prices[["MBB", "IEF"]].loc["2020-12-31":"2023-03-31"].dropna()
    bonds = bonds / bonds.loc["2020-12-31"] * 100

    # the same two funds up to the end of 2025, for where the bonds stood later
    later = Toolkit(
        ["MBB", "IEF"],
        api_key=os.environ["FINANCIAL_MODELING_PREP_KEY"],
        start_date="2020-12-31",
        end_date="2025-12-31",
        benchmark_ticker=None,
    ).get_historical_data()["Adj Close"].astype(float)
    later.index = later.index.astype(str)
    bonds_2025 = later.sort_index()[["MBB", "IEF"]].loc["2020-12-31":"2025-12-31"].dropna()
    bonds_2025 = bonds_2025 / bonds_2025.loc["2020-12-31"] * 100
    bond_names = {"MBB": "Mortgage-backed securities", "IEF": "Treasury bonds"}
    out["svb-bonds"] = {
        "type": "tabs",
        "title": "Mortgage-backed securities and Treasury bonds",
        "subtitle": "United States, daily, 31 December 2020 to 31 March 2023 and to 31 December 2025: value of two bond funds with interest reinvested, 31 December 2020 = 100",
        "tabs": [
            tab("2020 to 2023", chart("line", "Mortgage-backed securities and Treasury bonds", bonds, bond_names, "number", 2)),
            tab("2020 to 2025", chart("line", "Mortgage-backed securities and Treasury bonds", bonds_2025, bond_names, "number", 2)),
        ],
        "note": [
            "The two lines are funds that hold the kind of bonds Silicon Valley Bank bought: the iShares MBS fund, with mortgage-backed securities guaranteed by US government agencies, and the iShares 7-10 Year Treasury Bond fund. They are not the bank's own portfolio.",
            "Interest is included, so the fall in the price of the bonds alone was a few points larger than the lines show. A fund reinvests that interest at the yields of the day, which a bank holding its bonds to maturity does not do in the same way.",
            "Over the longer period both funds were lowest on 19 October 2023, about 17% and 22% below their value of the end of 2020. On 8 March 2023, the last day before the run, they stood 13% and 18% below it.",
        ],
        "source": PRICES,
    }

    # 3. the share price of SVB Financial Group against regional banks
    shares = prices[["SIVB", "KRE"]].loc["2021-01-04":"2023-03-09"].dropna()
    shares = shares / shares.loc["2021-01-04"] * 100
    out["svb-shares"] = chart(
        "line",
        "Shares of SVB Financial Group and US regional banks",
        shares,
        {"SIVB": "SVB Financial Group", "KRE": "US regional banks"},
        "number",
        2,
        subtitle="United States, daily, 4 January 2021 to 9 March 2023, with dividends, 4 January 2021 = 100",
        note=[
            "SVB Financial Group was the listed parent of Silicon Valley Bank. Its shares last closed on Nasdaq on 9 March 2023, 60% lower than the day before, and trading was halted the next morning, so the line ends there.",
            "US regional banks are the SPDR S&P Regional Banking fund, which holds the regional banks of the S&P Total Market Index at about equal weights.",
        ],
        source=PRICES,
    )

    # 4. after the failure: bank shares, the 2-year yield and the Federal Reserve's balance sheet
    after = prices[["KRE", "SPY"]].loc["2023-02-01":"2023-12-29"].dropna()
    after = after / after.loc["2023-03-08"] * 100
    two_2023 = pd.DataFrame({"two": two}).loc["2023-02-01":"2023-12-29"]
    fed = economics.get_central_bank_balance_sheet(countries="United States")["United States"].dropna().astype(float) * 1_000_000
    fed.index = [str(week).split("/")[0] for week in fed.index]
    fed.index = (pd.to_datetime(fed.index) + pd.Timedelta(days=4)).strftime("%Y-%m-%d")
    fed_2023 = pd.DataFrame({"assets": fed}).loc["2023-01-04":"2023-12-27"]
    out["svb-after"] = {
        "type": "tabs",
        "title": "Bank shares, the 2-year Treasury yield and the Federal Reserve's balance sheet",
        "subtitle": "United States, 2023: share funds with dividends, 8 March 2023 = 100; daily 2-year Treasury yield; total assets of the Federal Reserve on each Wednesday",
        "note": [
            "US regional banks are the SPDR S&P Regional Banking fund and the S&P 500 is the SPDR S&P 500 fund, both with dividends reinvested.",
            "The Federal Reserve publishes its balance sheet for each Wednesday. Loans to banks, among them the loans of the Bank Term Funding Program and the loans to the bridge banks of the Federal Deposit Insurance Corporation, are part of its total assets.",
            "The 2-year yield fell from 5.05% on 8 March to 4.03% on 13 March 2023, the largest fall over three trading days in the Treasury's daily data from 1990. The fall of 13 March alone, 0.57 percentage points, is the largest over one day, ahead of 13 September 2001.",
        ],
        "source": f"{PRICES}; {TREASURY}; {FED}",
        "tabs": [
            tab("Bank shares", chart("line", "US regional banks and the S&P 500", after, {"KRE": "US regional banks", "SPY": "S&P 500"}, "number", 2)),
            tab("2-year yield", chart("line", "2-year Treasury yield", two_2023, {"two": "2-year Treasury yield"}, "percent", 4)),
            tab("Federal Reserve", chart("line", "Total assets of the Federal Reserve", fed_2023, {"assets": "Total assets"}, "usd", 0, area=True)),
        ],
    }

    # 5. then and now: the savings and loan associations after 1979
    mortgage_weekly = text_index(economics.get_mortgage_rate_30_year()["United States"])
    mortgage = mortgage_weekly.groupby(mortgage_weekly.index.str[:7]).mean()
    funds = policy.groupby(policy.index.str[:7]).mean()
    thrifts = pd.DataFrame({"mortgage": mortgage, "funds": funds}).loc["1971-04":"1985-12"]
    thrifts["gap"] = thrifts["mortgage"] - thrifts["funds"]
    out["svb-then-now"] = chart(
        "line",
        "30-year mortgage rate and the federal funds rate",
        thrifts,
        {"mortgage": "30-year mortgage rate", "funds": "Federal funds rate"},
        "percent",
        4,
        subtitle="United States, monthly averages, April 1971 to December 1985: rate on new 30-year fixed-rate mortgages and the federal funds rate",
        note=[
            "The mortgage rate is the average rate on new 30-year fixed-rate home loans in Freddie Mac's weekly survey, which starts in April 1971. A savings and loan association earned the rates of the years in which its loans were made, not the rate of the month.",
            "The federal funds rate is the rate at which banks lend reserves to each other overnight, here as the average of the daily quotes of each month. It stands in for what short-term money cost.",
        ],
        source=f"{FREDDIE}; {BIS} (daily)",
    )

    # the numbers the text uses
    def last_at_or_above(series, level, before):
        earlier = series.loc[:before]
        hits = earlier[earlier >= level]
        return hits.index[-1] if len(hits) else None

    change3 = two.diff(3)
    change1 = two.diff(1)
    r = rates
    kre = prices["KRE"].dropna()
    spy = prices["SPY"].dropna()
    frc = prices["FRC"].dropna()
    sivb = prices["SIVB"].dropna()
    mbb = prices["MBB"].dropna()
    ief = prices["IEF"].dropna()
    hike = policy.loc["2022-01-03":"2023-03-31"]
    summary = {
        "sizes": {name: len(json.dumps(spec)) for name, spec in out.items()},
        "policy steps": {d: v for d, v in hike[hike.diff().fillna(0) != 0].items()},
        "policy 2022-03-16, 2023-03-08, 2023-03-31": (policy.loc[:"2022-03-16"].iloc[-1], policy.loc[:"2023-03-08"].iloc[-1], policy.loc[:"2023-03-31"].iloc[-1]),
        "two: 2021 mean, min 2021, date": (round(two.loc["2021"].mean() if False else two.loc["2021-01-01":"2021-12-31"].mean(), 5), two.loc["2021-01-01":"2021-12-31"].min(), two.loc["2021-01-01":"2021-12-31"].idxmin()),
        "two: 2020-12-31, 2021-12-31, 2022-03-16, 2022-12-30, 2023-03-08, 09, 10, 13, 2023-03-31": [two.loc[d] for d in ["2020-12-31", "2021-12-31", "2022-03-16", "2022-12-30", "2023-03-08", "2023-03-09", "2023-03-10", "2023-03-13", "2023-03-31"]],
        "two max to 2023-03-31": (two.loc["2021-01-04":"2023-03-31"].max(), two.loc["2021-01-04":"2023-03-31"].idxmax()),
        "two last at or above 5.05 before 2023-01-01": last_at_or_above(two, two.loc["2023-03-08"], "2022-12-31"),
        "two high 2007": (two.loc["2007-01-01":"2007-12-31"].max(), two.loc["2007-01-01":"2007-12-31"].idxmax()),
        "ten: 2020 mean, 2021 mean, 2020-12-31, 2021-12-31, 2022-10 max, 2023-03-08": (round(ten.loc["2020-01-01":"2020-12-31"].mean(), 5), round(ten.loc["2021-01-01":"2021-12-31"].mean(), 5), ten.loc["2020-12-31"], ten.loc["2021-12-31"], ten.loc["2022-01-01":"2023-03-31"].max(), ten.loc["2022-01-01":"2023-03-31"].idxmax(), ten.loc["2023-03-08"]),
        "seven: 2020 mean, 2021 mean, 2020-2021 mean, 2023-03-08, 2022-12-30": (round(seven.loc["2020-01-01":"2020-12-31"].mean(), 5), round(seven.loc["2021-01-01":"2021-12-31"].mean(), 5), round(seven.loc["2020-01-01":"2021-12-31"].mean(), 5), seven.loc["2023-03-08"], seven.loc["2022-12-30"]),
        "ten minus two on 2023-03-08, most negative since": (round(ten.loc["2023-03-08"] - two.loc["2023-03-08"], 4), round((ten - two).loc["1990-01-01":"2023-03-31"].min(), 4), (ten - two).loc["1990-01-01":"2023-03-31"].idxmin()),
        "two 3-day change to 2023-03-13, rank of falls since 1990": (round(change3.loc["2023-03-13"], 4), change3.loc[:"2023-12-29"].sort_values().head(4).round(4).to_dict()),
        "two 1-day change 2023-03-13, 10, largest falls since 1990": (round(change1.loc["2023-03-13"], 4), round(change1.loc["2023-03-10"], 4), change1.sort_values().head(5).round(4).to_dict()),
        "two 2023: low after, date, end of 2023, max 2023": (two.loc["2023-03-09":"2023-06-30"].min(), two.loc["2023-03-09":"2023-06-30"].idxmin(), two.loc["2023-12-29"], two.loc["2023-01-01":"2023-12-29"].max(), two.loc["2023-01-01":"2023-12-29"].idxmax()),
        "two back above 5.05 first": two.loc["2023-03-09":][two.loc["2023-03-09":] >= two.loc["2023-03-08"]].index[:1].tolist(),
        "bonds index: MBB/IEF min, date; 2021-12-31; 2022-12-30; 2023-03-08; 2023-03-31": {c: (round(bonds[c].min(), 2), bonds[c].idxmin(), round(bonds.loc["2021-12-31", c], 2), round(bonds.loc["2022-12-30", c], 2), round(bonds.loc["2023-03-08", c], 2), round(bonds.loc["2023-03-31", c], 2)) for c in bonds},
        "bonds to 2025: min, date; 2023-12-29; 2024-12-31; 2025-12-31": {c: (round(bonds_2025[c].min(), 2), bonds_2025[c].idxmin(), round(bonds_2025.loc["2023-12-29", c], 2), round(bonds_2025.loc["2024-12-31", c], 2), round(bonds_2025.loc["2025-12-31", c], 2)) for c in bonds_2025},
        "bonds: max before the fall": {c: (round(bonds[c].loc[:"2022-01-31"].max(), 2), bonds[c].loc[:"2022-01-31"].idxmax()) for c in bonds},
        "bonds 2022 calendar return": {c: round(bonds.loc["2022-12-30", c] / bonds.loc["2021-12-31", c] - 1, 4) for c in bonds},
        "duration check: 6.2 x (seven 2023-03-08 minus seven 2020-21 mean), 2022-12-30": (round(6.2 * (seven.loc["2023-03-08"] - seven.loc["2020-01-01":"2021-12-31"].mean()), 4), round(6.2 * (seven.loc["2022-12-30"] - seven.loc["2020-01-01":"2021-12-31"].mean()), 4)),
        "sivb: max, date, 2021-01-04, 2022-12-30, 2023-03-08, 2023-03-09, last": (sivb.max(), sivb.idxmax(), sivb.loc["2021-01-04"], sivb.loc["2022-12-30"], sivb.loc["2023-03-08"], sivb.loc["2023-03-09"], sivb.index[-1]),
        "sivb: 9 March change, peak to 8 March, peak to 9 March, 2022 return": (round(sivb.loc["2023-03-09"] / sivb.loc["2023-03-08"] - 1, 4), round(sivb.loc["2023-03-08"] / sivb.max() - 1, 4), round(sivb.loc["2023-03-09"] / sivb.max() - 1, 4), round(sivb.loc["2022-12-30"] / sivb.loc["2021-12-31"] - 1, 4)),
        "shares index: sivb max, 2022-12-30, 03-08, 03-09; kre same": (round(shares["SIVB"].max(), 1), round(shares.loc["2022-12-30", "SIVB"], 1), round(shares.loc["2023-03-08", "SIVB"], 1), round(shares.loc["2023-03-09", "SIVB"], 1), round(shares["KRE"].max(), 1), shares["KRE"].idxmax(), round(shares.loc["2022-12-30", "KRE"], 1), round(shares.loc["2023-03-08", "KRE"], 1), round(shares.loc["2023-03-09", "KRE"], 1)),
        "kre: sivb peak date to 2023-03-08; 2022 return; 9 March change": (round(kre.loc["2023-03-08"] / kre.loc[sivb.idxmax()] - 1, 4), round(kre.loc["2022-12-30"] / kre.loc["2021-12-31"] - 1, 4), round(kre.loc["2023-03-09"] / kre.loc["2023-03-08"] - 1, 4)),
        "after index: kre 03-09, 03-10, 03-13, min, date, 06-30, 12-29": (round(after.loc["2023-03-09", "KRE"], 2), round(after.loc["2023-03-10", "KRE"], 2), round(after.loc["2023-03-13", "KRE"], 2), round(after["KRE"].min(), 2), after["KRE"].idxmin(), round(after.loc["2023-06-30", "KRE"], 2), round(after.loc["2023-12-29", "KRE"], 2)),
        "after index: spy 03-13, min after, date, 06-30, 12-29": (round(after.loc["2023-03-13", "SPY"], 2), round(after["SPY"].loc["2023-03-08":].min(), 2), after["SPY"].loc["2023-03-08":].idxmin(), round(after.loc["2023-06-30", "SPY"], 2), round(after.loc["2023-12-29", "SPY"], 2)),
        "frc: 03-08, 03-13, 13 March change, last, last date, total": (frc.loc["2023-03-08"], frc.loc["2023-03-13"], round(frc.loc["2023-03-13"] / frc.loc["2023-03-10"] - 1, 4), frc.iloc[-1], frc.index[-1], round(frc.iloc[-1] / frc.loc["2023-03-08"] - 1, 4)),
        "fed: 03-08, 03-15, 03-22, change 1w, 2w, max 2023, 12-27": (fed.loc["2023-03-08"], fed.loc["2023-03-15"], fed.loc["2023-03-22"], fed.loc["2023-03-15"] - fed.loc["2023-03-08"], fed.loc["2023-03-22"] - fed.loc["2023-03-08"], fed_2023["assets"].loc["2023-03-08":].max(), fed_2023["assets"].loc["2023-03-08":].idxmax(), fed.loc["2023-12-27"]),
        "fed: back below 03-08 level first": fed_2023["assets"].loc["2023-03-15":][fed_2023["assets"].loc["2023-03-15":] <= fed.loc["2023-03-08"]].index[:1].tolist(),
        "policy after: steps 2023": {d: v for d, v in policy.loc["2023-01-02":"2023-12-29"][policy.loc["2023-01-02":"2023-12-29"].diff().fillna(0) != 0].items()},
        "thrifts: mortgage mean 1971-04..1978-12, min, max": (round(thrifts["mortgage"].loc[:"1978-12"].mean(), 4), round(thrifts["mortgage"].loc[:"1978-12"].min(), 4), round(thrifts["mortgage"].loc[:"1978-12"].max(), 4)),
        "thrifts: funds mean 1971-04..1978-12; 1979-09; max, date; mean 1981; mean 1979-10..1982-09": (round(thrifts["funds"].loc[:"1978-12"].mean(), 4), round(thrifts.loc["1979-09", "funds"], 4), round(thrifts["funds"].max(), 4), thrifts["funds"].idxmax(), round(thrifts["funds"].loc["1981-01":"1981-12"].mean(), 4), round(thrifts["funds"].loc["1979-10":"1982-09"].mean(), 4)),
        "thrifts: mortgage max, date, mean 1981": (round(thrifts["mortgage"].max(), 4), thrifts["mortgage"].idxmax(), round(thrifts["mortgage"].loc["1981-01":"1981-12"].mean(), 4)),
        "thrifts: months funds above the 1971-78 mortgage mean, first, last, of 1979-01..1985-12": (int((thrifts["funds"].loc["1979-01":] > thrifts["mortgage"].loc[:"1978-12"].mean()).sum()), thrifts.index[(thrifts["funds"] > thrifts["mortgage"].loc[:"1978-12"].mean())][0], thrifts.index[(thrifts["funds"] > thrifts["mortgage"].loc[:"1978-12"].mean())][-1], len(thrifts.loc["1979-01":])),
        "thrifts: months funds above 1971-78 mean before 1979": thrifts.index[(thrifts["funds"] > thrifts["mortgage"].loc[:"1978-12"].mean()) & (thrifts.index < "1979-01")].tolist(),
        "thrifts: funds minus old-book mean: mean 1979-10..1982-09, 1981 mean": (round((thrifts["funds"] - thrifts["mortgage"].loc[:"1978-12"].mean()).loc["1979-10":"1982-09"].mean(), 4), round((thrifts["funds"] - thrifts["mortgage"].loc[:"1978-12"].mean()).loc["1981-01":"1981-12"].mean(), 4)),
        "thrifts: consecutive months above from 1978-10?": thrifts["funds"].loc["1978-06":"1979-03"].round(4).to_dict(),
        "thrifts: funds 1982-12, 1985-12": (round(thrifts.loc["1982-12", "funds"], 4), round(thrifts.loc["1985-12", "funds"], 4)),
        "svb parallel: policy 2023-03-08 minus seven 2020-21 mean; minus ten 2020-21 mean": (round(policy.loc[:"2023-03-08"].iloc[-1] - seven.loc["2020-01-01":"2021-12-31"].mean(), 4), round(policy.loc[:"2023-03-08"].iloc[-1] - ten.loc["2020-01-01":"2021-12-31"].mean(), 4)),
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
