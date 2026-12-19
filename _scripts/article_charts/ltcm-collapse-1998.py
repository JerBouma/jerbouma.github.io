"""The charts of /articles/ltcm-collapse-1998.

Writes assets/data/article-charts/ltcm-collapse-1998.json and nothing else.
The Treasury yields (US Treasury), the corporate bond spreads (Moody's via FRED) and the
exchange rates and policy rates (BIS) come through the Finance Toolkit without a key.
The daily index and share prices need FINANCIAL_MODELING_PREP_KEY.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ltcm-collapse-1998.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Econometrics, Economics, FixedIncome, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "ltcm-collapse-1998"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FMP_SOURCE = "Daily closing prices via FinancialModelingPrep"
TREASURY_SOURCE = "U.S. Department of the Treasury, daily par yield curve rates"
MOODYS_SOURCE = "Moody's seasoned corporate bond yields via FRED"
BIS_RATES = "Bank for International Settlements, central bank policy rates"
BIS_FX = "Bank for International Settlements, bilateral exchange rates"

RECORD = "1998-07-17"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def toolkit_of(tickers, start, end) -> Toolkit:
    return Toolkit(tickers, api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY", ""), start_date=start, end_date=end, benchmark_ticker=None, progress_bar=False)


def closes(tickers, start, end) -> pd.DataFrame:
    """Daily closes, one column per ticker."""
    close = toolkit_of(tickers, start, end).get_historical_data()["Close"]
    if isinstance(close, pd.Series):
        close = close.to_frame(tickers[0])
    return text_index(close).astype(float)


def significance(toolkit, ticker) -> pd.DataFrame:
    """The move significance of one ticker of a Toolkit, one column per measure."""
    moves = text_index(toolkit.econometrics.get_move_significance())
    return moves.xs(ticker, axis=1, level=1)


def charts() -> dict:
    out = {}
    facts = {}

    # 1. the S&P 500, the VIX and the rouble in the second half of 1998
    us_toolkit = toolkit_of(["^GSPC", "^VIX"], "1990-01-01", "1998-12-31")
    us_long = text_index(us_toolkit.get_historical_data()["Close"]).astype(float)
    us = us_long.loc["1998-07-01":"1998-12-31"]
    economics = Economics(start_date="1990-01-01", end_date="1998-12-31")
    fx_long = text_index(economics.get_exchange_rates(countries=["Japan", "Russia"], period="daily")).astype(float)
    rouble = fx_long.loc["1998-07-01":"1998-12-31", ["Russia"]].dropna()
    out["ltcm-sp500"] = {
        "type": "tabs",
        "title": "S&P 500, the VIX and the rouble",
        "subtitle": "Daily closing level of the S&P 500 and of the VIX index of expected volatility, 1 July to 31 December 1998; and roubles per dollar",
        "note": [
            "The S&P 500 closed at a record of 1,186.75 on 17 July 1998 and at 957.28 on 31 August. Dividends are not included.",
            "The VIX is the volatility of the S&P 500 over the next 30 days that option prices imply, in percent a year.",
            "The rouble is the daily rate published by the BIS, in new roubles per dollar. Russia devalued and stopped paying on its domestic debt on 17 August 1998.",
        ],
        "source": f"{FMP_SOURCE}; {BIS_FX}",
        "tabs": [
            tab("S&P 500", chart("line", "S&P 500", us, {"^GSPC": "S&P 500"}, "number", 2)),
            tab("VIX", chart("line", "VIX", us, {"^VIX": "VIX"}, "number", 2)),
            tab("Rouble", chart("line", "Roubles per dollar", rouble, {"Russia": "Roubles per dollar"}, "number", 3)),
        ],
    }

    # 2. Treasury yields, the corporate spread and the premium on the newest bond
    fixed_income = FixedIncome(start_date="1997-01-01", end_date="1999-12-31")
    treasury = text_index(fixed_income.get_treasury_rates()).astype(float)
    yields = treasury.loc["1998-07-01":"1998-12-31", ["2 Year", "10 Year", "30 Year"]]
    moodys = text_index(fixed_income.get_moodys_corporate_bond_yields(spread=True)).astype(float)
    spread = moodys.loc["1998-07-01":"1998-12-31", ["Baa", "Aaa"]].dropna()
    premium = ((treasury["20 Year"] - treasury["30 Year"]) * 10000).dropna().to_frame("premium")
    # the Baa spread up to December 2025, as a monthly average of the daily values
    moodys_long = text_index(FixedIncome(start_date="1997-01-01", end_date="2025-12-31").get_moodys_corporate_bond_yields(spread=True)).astype(float)
    baa_long = moodys_long["Baa"].dropna()
    baa_monthly = baa_long.groupby(baa_long.index.str[:7]).mean().to_frame("Baa")
    out["ltcm-spreads"] = {
        "type": "tabs",
        "title": "Treasury yields, corporate bond spreads and old against new Treasury bonds",
        "subtitle": "US Treasury par yields of 2, 10 and 30 years and the spread of Moody's Baa and Aaa corporate bond yields over the 10-year Treasury yield, daily, 1 July to 31 December 1998; and the 20-year minus the 30-year Treasury yield in basis points, 2 January 1997 to 31 December 1999; and the Baa spread as a monthly average, January 1997 to December 2025",
        "note": [
            "The Treasury yields are the par yields the Treasury publishes each day. The corporate spreads are Moody's seasoned Aaa and Baa yields minus the 10-year Treasury yield, as FRED publishes them.",
            "In these years the Treasury sold 30-year bonds and no 20-year bonds. Its 30-year yield followed the bond sold last, and its 20-year yield came from composites of older, off-the-run bonds. I use the gap between the two as a measure of what investors paid for the bond that trades most easily. It is a proxy, because the gap also holds the slope of the curve between 20 and 30 years.",
            "The tab 1997 to 2025 averages the daily Baa spread over each month. Its highest monthly average came in December 2008, during the financial crisis, and in December 2025 it averaged 1.75 percentage points, against 1.68 on 17 July 1998.",
        ],
        "source": f"{TREASURY_SOURCE}; {MOODYS_SOURCE}",
        "tabs": [
            tab("Treasury yields", chart("line", "Treasury yields", yields, {"2 Year": "2-year", "10 Year": "10-year", "30 Year": "30-year"}, "percent", 4)),
            tab("Corporate spread", chart("line", "Corporate bond yields over the 10-year Treasury yield", spread, {"Baa": "Baa", "Aaa": "Aaa"}, "percent", 4)),
            tab("Old and new bonds", chart("line", "20-year minus 30-year Treasury yield, basis points", premium, {"premium": "20-year minus 30-year yield"}, "number", 0, area=True)),
            tab("Baa spread, 1997 to 2025", chart("line", "Baa corporate bond yield over the 10-year Treasury yield, monthly average", baa_monthly, {"Baa": "Baa"}, "percent", 4)),
        ],
    }

    # 3. the moves in units of volatility
    sp_moves = significance(us_toolkit, "^GSPC")
    yen_long = fx_long[["Japan"]].dropna().rename(columns={"Japan": "Yen per dollar"})
    yen_econometrics = Econometrics(data=yen_long)
    yen_moves = text_index(yen_econometrics.get_move_significance()).xs("Yen per dollar", axis=1, level=1)
    window = slice("1998-07-01", "1998-10-30")
    sp_sigma = sp_moves.loc[window, ["Volatility Multiple"]].astype(float)
    yen_sigma = yen_moves.loc[window, ["Volatility Multiple"]].astype(float)
    out["ltcm-sigma"] = {
        "type": "tabs",
        "title": "Daily moves of the S&P 500 and the yen in units of volatility",
        "subtitle": "Daily change divided by the standard deviation of the 252 daily changes before it, 1 July to 30 October 1998",
        "note": [
            "A value of -3 is a fall of three times the volatility of the year before that day. The volatility only uses the days before the move, so a large move raises the yardstick for the days after it.",
            "The S&P 500 fell 6.8% on 31 August 1998, which was 5.9 times its daily volatility of the year before. The dollar lost 7.0% against the yen on 7 October, 6.8 times its volatility.",
            "The yen series is the BIS rate in yen per dollar, so a negative bar is a day on which the dollar fell against the yen.",
        ],
        "source": f"{FMP_SOURCE}; {BIS_FX}",
        "tabs": [
            tab("S&P 500", chart("bar", "S&P 500, daily change in units of volatility", sp_sigma, {"Volatility Multiple": "S&P 500"}, "number", 2)),
            tab("Yen per dollar", chart("bar", "Yen per dollar, daily change in units of volatility", yen_sigma, {"Volatility Multiple": "Yen per dollar"}, "number", 2)),
        ],
    }

    # 4. the federal funds target and the shares of three banks in the consortium
    rates = text_index(economics.get_central_bank_policy_rate(period="daily")).astype(float)
    target = rates.loc["1998-07-01":"1998-12-31", ["United States"]].ffill()
    banks = closes(["C", "JPM", "MS"], "1998-07-01", "1998-12-31")
    banks_indexed = banks / banks.loc[RECORD] * 100
    sp_indexed = (us[["^GSPC"]] / us.loc[RECORD, "^GSPC"] * 100)
    bank_frame = banks_indexed.join(sp_indexed, how="outer")
    out["ltcm-rescue"] = {
        "type": "tabs",
        "title": "Federal funds target, bank shares and the S&P 500",
        "subtitle": "Federal funds target rate, daily, 1 July to 31 December 1998; and daily closing prices of Citigroup, Chase Manhattan and Morgan Stanley Dean Witter next to the S&P 500, 17 July 1998 = 100",
        "note": [
            "The target is the federal funds target rate on the day each change took effect in the BIS data.",
            "The three share prices are those of the companies whose records continue as Citigroup (Travelers Group until its merger with Citicorp on 8 October 1998), JPMorgan Chase (Chase Manhattan in 1998) and Morgan Stanley (Morgan Stanley Dean Witter in 1998). Each took part in the recapitalisation of the fund, Travelers through Salomon Smith Barney. Prices are adjusted for share splits and do not include dividends.",
        ],
        "source": f"{BIS_RATES}; {FMP_SOURCE}",
        "tabs": [
            tab("Policy rate", chart("line", "Federal funds target rate", target, {"United States": "Federal funds target"}, "percent", 4)),
            tab("Bank shares", chart("line", "Bank shares and the S&P 500", bank_frame, {"C": "Citigroup", "JPM": "Chase Manhattan", "MS": "Morgan Stanley Dean Witter", "^GSPC": "S&P 500"}, "number", 2)),
        ],
    }

    # 5. then and now: Archegos in March 2021
    later_toolkit = toolkit_of(["VIAC", "DISCA", "GOTU", "CS", "NMR", "^GSPC"], "2020-01-01", "2021-04-30")
    later_long = text_index(later_toolkit.get_historical_data()["Close"]).astype(float)
    later = later_long.loc["2021-02-01":"2021-04-30"]
    base = "2021-03-22"
    later_indexed = later / later.loc[base] * 100
    out["ltcm-archegos"] = {
        "type": "tabs",
        "title": "Shares held by Archegos, its lenders and the S&P 500",
        "subtitle": "Daily closing prices of ViacomCBS, Discovery and GSX Techedu, and of Credit Suisse and Nomura next to the S&P 500, 1 February to 30 April 2021, 22 March 2021 = 100",
        "note": [
            "ViacomCBS, Discovery (class A) and GSX Techedu were among the largest positions of Archegos Capital Management, held through total return swaps with its banks. GSX Techedu was later renamed Gaotu Techedu.",
            "Credit Suisse and Nomura are the prices of their American depositary receipts in dollars. Credit Suisse reported a loss of about $5.5 billion on Archegos.",
        ],
        "source": FMP_SOURCE,
        "tabs": [
            tab("Shares held", chart("line", "ViacomCBS, Discovery and GSX Techedu", later_indexed, {"VIAC": "ViacomCBS", "DISCA": "Discovery", "GOTU": "GSX Techedu"}, "number", 2)),
            tab("Lenders and index", chart("line", "Credit Suisse, Nomura and the S&P 500", later_indexed, {"CS": "Credit Suisse", "NMR": "Nomura", "^GSPC": "S&P 500"}, "number", 2)),
        ],
    }

    # the numbers the text uses
    sp = us_long["^GSPC"].dropna()
    vix = us_long["^VIX"].dropna()
    sp98 = sp.loc["1998-01-01":]
    after = sp.loc[RECORD:]
    back = after.iloc[1:][after.iloc[1:] >= sp[RECORD]].index[0]
    big = sp_moves.loc["1998-08-03":"1998-10-15"]
    yen = fx_long["Japan"].dropna()
    ten = treasury["10 Year"].dropna()
    thirty = treasury["30 Year"].dropna()
    ten_econometrics = Econometrics(data=text_index(FixedIncome(start_date="1990-01-01", end_date="1998-12-31").get_treasury_rates()).astype(float)[["10 Year"]].dropna(), changes="difference")
    try:
        ten_moves = text_index(ten_econometrics.get_move_significance(rounding=6)).xs("10 Year", axis=1, level=1)
        facts["10-year moves 5-13 Oct"] = ten_moves.loc["1998-10-05":"1998-10-13"].to_dict("index")
    except Exception as error:  # noqa: BLE001
        facts["10-year moves"] = f"failed: {error}"
    prem = premium["premium"]
    later_moves = text_index(later_toolkit.econometrics.get_move_significance())
    facts.update({
        "S&P closes": {d: sp[d] for d in ("1998-07-17", "1998-08-14", "1998-08-26", "1998-08-31", "1998-09-22", "1998-09-23", "1998-09-29", "1998-10-08", "1998-10-14", "1998-10-15", "1998-11-23", "1998-12-31")},
        "S&P record before 17 Jul is a record": sp.loc[:RECORD].idxmax(),
        "17 Jul to 31 Aug": sp["1998-08-31"] / sp[RECORD] - 1,
        "17 Jul to 8 Oct": sp["1998-10-08"] / sp[RECORD] - 1,
        "sessions 17 Jul to 31 Aug": sp.index.get_loc("1998-08-31") - sp.index.get_loc(RECORD),
        "26 Aug to 31 Aug": sp["1998-08-31"] / sp["1998-08-26"] - 1,
        "August 1998": sp["1998-08-31"] / sp["1998-07-31"] - 1,
        "monthly falls larger than Aug 1998 since 1990": "see long history",
        "low H2": (sp98.loc[RECORD:].idxmin(), sp98.loc[RECORD:].min()),
        "back at record": (back, sp[back], sp.index.get_loc(back) - sp.index.get_loc(RECORD)),
        "8 Oct to 23 Nov": sp["1998-11-23"] / sp["1998-10-08"] - 1,
        "1998 year": sp["1998-12-31"] / sp.loc[:"1997-12-31"].iloc[-1] - 1,
        "VIX": {d: vix[d] for d in ("1998-07-17", "1998-08-31", "1998-09-10", "1998-10-08", "1998-12-31")},
        "VIX max 1990-1998": (vix.idxmax(), vix.max()),
        "VIX max before Aug 1998": (vix.loc[:"1998-07-31"].idxmax(), vix.loc[:"1998-07-31"].max()),
        "VIX days above 40 in 1998": (int((vix.loc["1998-01-01":] > 40).sum()), vix.loc["1998-01-01":][vix.loc["1998-01-01":] > 40].index[[0, -1]].tolist()),
        "rouble": {d: fx_long["Russia"].dropna()[d] for d in ("1998-07-01", "1998-08-14", "1998-08-17", "1998-08-31", "1998-09-08", "1998-12-31")},
        "rouble max": (rouble["Russia"].idxmax(), rouble["Russia"].max()),
        "yields": treasury.loc[["1998-07-17", "1998-08-14", "1998-08-31", "1998-09-23", "1998-10-05", "1998-10-09", "1998-10-16", "1998-12-31"], ["3 Month", "2 Year", "10 Year", "20 Year", "30 Year"]].to_dict("index"),
        "10-year low 1998": (ten.loc["1998-01-01":"1998-12-31"].idxmin(), ten.loc["1998-01-01":"1998-12-31"].min()),
        "30-year low 1998": (thirty.loc["1998-01-01":"1998-12-31"].idxmin(), thirty.loc["1998-01-01":"1998-12-31"].min()),
        "10-year 5 Oct to 9 Oct bp": (ten["1998-10-09"] - ten["1998-10-05"]) * 10000,
        "10-year 17 Jul to 5 Oct bp": (ten["1998-10-05"] - ten[RECORD]) * 10000,
        "spreads": moodys.loc[["1998-07-17", "1998-08-14", "1998-08-31", "1998-09-23", "1998-10-08", "1998-10-16", "1998-12-31"]].to_dict("index"),
        "Baa spread max 1998": (moodys.loc["1998-01-01":"1998-12-31", "Baa"].idxmax(), moodys.loc["1998-01-01":"1998-12-31", "Baa"].max()),
        "Baa spread max 1997 to Jul 1998": (moodys.loc["1997-01-01":"1998-07-31", "Baa"].max(), moodys.loc["1997-01-01":"1998-07-31", "Baa"].min(), moodys.loc["1997-01-01":"1998-07-31", "Baa"].mean()),
        "Aaa spread max 1998": (moodys.loc["1998-01-01":"1998-12-31", "Aaa"].idxmax(), moodys.loc["1998-01-01":"1998-12-31", "Aaa"].max()),
        "Baa spread end 1999": moodys.loc[:"1999-12-31", "Baa"].iloc[-1],
        "Baa spread monthly 2025": baa_monthly["Baa"].loc["2025-01":].round(4).to_dict(),
        "Baa spread peaks": {period: (baa_long.loc[a:b].idxmax(), baa_long.loc[a:b].max()) for period, (a, b) in {"1998": ("1998", "1999"), "2002": ("2002", "2003"), "2008": ("2008", "2009"), "2020": ("2020", "2021")}.items()},
        "Baa spread monthly max": (baa_monthly["Baa"].idxmax(), baa_monthly["Baa"].max()),
        "Baa spread 31 Dec 2025": baa_long.loc["2025-12-31"],
        "Baa yield itself": text_index(fixed_income.get_moodys_corporate_bond_yields()).loc[["1998-07-17", "1998-10-05", "1998-10-16"]].to_dict("index"),
        "premium": {d: prem[d] for d in ("1998-07-17", "1998-08-14", "1998-08-31", "1998-09-23", "1998-10-05", "1998-10-16", "1998-12-31", "1999-12-31")},
        "premium mean 1997 to Jul 1998": (prem.loc["1997-01-01":"1998-07-31"].mean(), prem.loc["1997-01-01":"1998-07-31"].min(), prem.loc["1997-01-01":"1998-07-31"].max()),
        "premium max": (prem.idxmax(), prem.max()),
        "premium max 1998": (prem.loc["1998-01-01":"1998-12-31"].idxmax(), prem.loc["1998-01-01":"1998-12-31"].max()),
        "premium mean 1999": prem.loc["1999-01-01":].mean(),
        "premium by month 1998-99": prem.groupby(prem.index.str[:7]).mean().round(1).loc["1998-06":"1999-12"].to_dict(),
        "S&P moves beyond 3 sigma, 3 Aug to 15 Oct": big[big["Volatility Multiple"].abs() >= 3][["Return", "Volatility Multiple", "Largest Since"]].to_dict("index"),
        "sessions 3 Aug to 15 Oct": len(big),
        "S&P 31 Aug": sp_moves.loc["1998-08-31"].to_dict(),
        "S&P 27 Oct 1997": sp_moves.loc["1997-10-27"].to_dict(),
        "S&P days beyond 3 sigma 1991 to Jul 1998": (int((sp_moves.loc["1991-01-01":"1998-07-31", "Volatility Multiple"].abs() >= 3).sum()), len(sp_moves.loc["1991-01-01":"1998-07-31"])),
        "S&P trailing vol (daily) on 31 Jul, 31 Aug, 15 Oct": [sp.pct_change().loc[:d].iloc[-253:-1].std() for d in ("1998-07-31", "1998-08-31", "1998-10-15")],
        "yen closes": {d: yen[d] for d in ("1998-08-11", "1998-10-05", "1998-10-06", "1998-10-07", "1998-10-08", "1998-12-31")},
        "yen max 1990-98": (yen.idxmax(), yen.max()),
        "yen 6 to 8 Oct": yen["1998-10-08"] / yen["1998-10-06"] - 1,
        "yen 5 to 8 Oct": yen["1998-10-08"] / yen["1998-10-05"] - 1,
        "yen moves 6-8 Oct": yen_moves.loc["1998-10-06":"1998-10-08"].to_dict("index"),
        "yen larger falls 1990-98": yen.pct_change().sort_values().head(4).to_dict(),
        "yen beyond 3 sigma Jul-Oct 1998": yen_moves.loc[window][yen_moves.loc[window, "Volatility Multiple"].abs() >= 3][["Return", "Volatility Multiple"]].to_dict("index"),
        "target changes": rates["United States"].loc["1997-01-01":"1998-12-31"].dropna()[rates["United States"].loc["1997-01-01":"1998-12-31"].dropna().diff() != 0].to_dict(),
        "banks": banks.loc[[RECORD, "1998-08-31", "1998-09-23", "1998-10-07", "1998-10-08", "1998-12-31"]].to_dict("index"),
        "banks lows": {c: (banks[c].loc[RECORD:].idxmin(), banks[c].loc[RECORD:].min() / banks.loc[RECORD, c] - 1) for c in banks.columns},
        "banks 31 Dec on 17 Jul": (banks.loc["1998-12-31"] / banks.loc[RECORD] - 1).to_dict(),
        "banks 31 Aug on 17 Jul": (banks.loc["1998-08-31"] / banks.loc[RECORD] - 1).to_dict(),
        "S&P 14 to 15 Oct": sp["1998-10-15"] / sp["1998-10-14"] - 1,
        "archegos closes": later.loc[["2021-02-01", base, "2021-03-23", "2021-03-24", "2021-03-25", "2021-03-26", "2021-03-29", "2021-03-31", "2021-04-30"]].to_dict("index"),
        "archegos 22 to 26 Mar": (later.loc["2021-03-26"] / later.loc[base] - 1).to_dict(),
        "archegos 22 Mar to 30 Apr": (later.loc["2021-04-30"] / later.loc[base] - 1).to_dict(),
        "archegos 31 Dec 2020 to 22 Mar": (later_long.loc[base] / later_long.loc["2020-12-31"] - 1).to_dict(),
        "archegos day changes 24 and 26 Mar": later_moves.loc[["2021-03-24", "2021-03-26", "2021-03-29"], ["Return", "Volatility Multiple"]].to_dict("index"),
        "S&P max abs sigma 22 Mar to 30 Apr 2021": later_moves.loc[base:"2021-04-30", ("Volatility Multiple", "^GSPC")].abs().max(),
        "S&P record days 22 Mar to 30 Apr 2021": int((later_long["^GSPC"].loc[base:] >= later_long["^GSPC"].cummax().loc[base:]).sum()),
        "S&P 26 Mar record?": later_long["^GSPC"].loc[:"2021-03-26"].idxmax(),
        "lender lows": {c: (later[c].loc[base:].idxmin(), later[c].loc[base:].min() / later.loc[base, c] - 1) for c in ("CS", "NMR")},
        "counts": (len(us), len(rouble), len(yields), len(spread), len(premium), len(sp_sigma), len(yen_sigma), len(target), len(bank_frame), len(later_indexed)),
    })
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
