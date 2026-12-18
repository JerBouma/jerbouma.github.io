"""The charts of /articles/plaza-accord-1985.

Writes assets/data/article-charts/plaza-accord-1985.json and nothing else.
The Nikkei 225 closes need a FinancialModelingPrep key in the environment; the other series
(BIS, Global Macro Database, OECD) come through the Finance Toolkit without one.

    FINANCIAL_MODELING_PREP_KEY=... /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/plaza-accord-1985.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "plaza-accord-1985"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
API_KEY = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")

BIS_FX_SOURCE = "Bank for International Settlements, US dollar exchange rates"
BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
OECD_SOURCE = "OECD, quarterly national accounts"
NIKKEI_SOURCE = "Nikkei Inc., daily closes of the Nikkei 225 via FinancialModelingPrep"

MARKS_PER_EURO = 1.95583

COUNTRIES = ["United States", "Japan", "Germany"]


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


def charts() -> dict:
    if not API_KEY:
        raise SystemExit("Set FINANCIAL_MODELING_PREP_KEY first.")
    out = {}
    economics = Economics(start_date="1975-01-01", end_date="2002-12-31")

    rates = economics.get_exchange_rates(period="daily")
    rates.index = rates.index.astype(str)
    yen = rates["Japan"].dropna()
    # the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
    mark = rates["Germany"].dropna() * MARKS_PER_EURO
    euro = rates["Euro Area"].dropna()

    # 1. the rise of the dollar before the Plaza: the real effective exchange rate and the currencies
    reer = economics.get_real_effective_exchange_rate(countries=COUNTRIES)
    reer.index = reer.index.astype(str)
    reer = reer.loc["1980":"1990"]
    reer_1980 = reer / reer.loc["1980"] * 100
    rise = pd.DataFrame({"Japan": yen, "Germany": mark}).loc["1980-01-02":"1985-09-20"].dropna()
    out["plz-rise"] = {
        "type": "tabs",
        "title": "The US dollar before the Plaza Accord",
        "subtitle": "Real effective exchange rate of the United States, Japan and Germany, yearly, 1980 to 1990, 1980 = 100; and yen and D-marks per US dollar, daily, 2 January 1980 to 20 September 1985",
        "note": [
            "The real effective exchange rate is the value of a currency against the currencies of the country's trading partners, weighted by trade and adjusted for the difference in inflation. A higher value means the country's goods have become dearer abroad. It is a yearly average.",
            "In the second and third tab the rate is the number of yen or D-marks one dollar buys, so a higher line is a stronger dollar. The D-mark series is the BIS series for Germany, which is expressed in euros before 1999, multiplied by the fixed rate of 1.95583 D-marks per euro. The dollar's highest level in D-marks was 3.4749 on 26 February 1985.",
        ],
        "source": f"{GMDB_SOURCE}; {BIS_FX_SOURCE}",
        "tabs": [
            tab("Against trading partners", chart("line", "Real effective exchange rate", reer_1980, {"United States": "United States", "Japan": "Japan", "Germany": "Germany"}, "number", 1)),
            tab("Yen per dollar", chart("line", "Yen per US dollar", rise, {"Japan": "Yen per dollar"}, "ratio", 2)),
            tab("D-marks per dollar", chart("line", "D-marks per US dollar", rise, {"Germany": "D-marks per dollar"}, "ratio", 4)),
        ],
    }

    # 2. the fall: yen and D-marks per dollar from 1985 to 1988
    fall = pd.DataFrame({"Japan": yen, "Germany": mark}).loc["1985-01-02":"1988-12-30"].dropna()
    indexed = fall / fall.loc["1985-09-20"] * 100
    # where it stands: yen per dollar at the end of each month up to December 2025
    long_rates = Economics(start_date="1975-01-01", end_date="2025-12-31").get_exchange_rates(period="daily")
    long_rates.index = long_rates.index.astype(str)
    long_yen = long_rates["Japan"].dropna().loc["1985-01-02":"2025-12-31"]
    month_end = long_yen.groupby(long_yen.index.str[:7]).last()
    out["plz-dollar"] = {
        "type": "tabs",
        "title": "Yen and D-marks per US dollar",
        "subtitle": "Daily, 2 January 1985 to 30 December 1988; in the third tab 20 September 1985 = 100; in the fourth tab yen per dollar at the end of each month, January 1985 to December 2025",
        "note": [
            "The rate is the number of yen or D-marks one dollar buys, so a falling line is a dollar that loses value. 20 September 1985 is the last trading day before the announcement of Sunday 22 September.",
            "A dollar cost 242.05 yen on 20 September 1985 and 230.50 on 23 September, 4.8% less. In D-marks it went from 2.8841 to 2.7075, 6.1% less. The D-mark series is the BIS series for Germany multiplied by the fixed rate of 1.95583 D-marks per euro.",
            "The fourth tab shows the last daily rate of each month. The dollar's lowest daily level in yen was 75.77 on 28 October 2011, and on 31 December 2025 it cost 156.67 yen, 35.3% less than on 20 September 1985.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Yen", chart("line", "Yen per US dollar", fall, {"Japan": "Yen per dollar"}, "ratio", 2)),
            tab("D-mark", chart("line", "D-marks per US dollar", fall, {"Germany": "D-marks per dollar"}, "ratio", 4)),
            tab("Both, indexed", chart("line", "Price of a US dollar in yen and D-marks", indexed, {"Japan": "In yen", "Germany": "In D-marks"}, "number", 1)),
            tab("Yen, 1985 to 2025", chart("line", "Yen per US dollar, 1985 to 2025", month_end.to_frame("yen"), {"yen": "Yen per dollar"}, "ratio", 2, subtitle="End of each month, January 1985 to December 2025", markers=[{"x": "1985-09", "label": "Plaza Accord"}])),
        ],
    }

    # 3. the trade imbalance: current account balances as a share of GDP
    current = economics.get_current_account_balance_to_gdp_ratio(countries=COUNTRIES)
    current.index = current.index.astype(str)
    current = current.loc["1980":"1991"]
    exports = economics.get_exports_to_gdp_ratio(countries=COUNTRIES)
    exports.index = exports.index.astype(str)
    exports = exports.loc["1980":"1991"]
    out["plz-current"] = {
        "type": "tabs",
        "title": "Current account balance and exports of the United States, Japan and Germany",
        "subtitle": "Share of GDP, yearly, 1980 to 1991",
        "note": [
            "The current account is the balance of a country's trade in goods and services and its income from abroad. A negative value means the country spends more abroad than it earns there.",
            "Germany is West Germany until 1990. Its balance of 1991 is the first of the united country, which explains most of the turn from a surplus of 3.0% to a deficit of 1.5%.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Current account", chart("line", "Current account balance", current, {"United States": "United States", "Japan": "Japan", "Germany": "Germany"}, "percent", 4)),
            tab("Exports", chart("line", "Exports of goods and services", exports, {"United States": "United States", "Japan": "Japan", "Germany": "Germany"}, "percent", 4)),
        ],
    }

    # 4. the Bank of Japan's discount rate and the slowdown of 1986
    policy_rates = economics.get_central_bank_policy_rate(period="daily")
    policy_rates.index = policy_rates.index.astype(str)
    policy = policy_rates["Japan"].dropna()
    german = policy_rates["Germany"].dropna().loc["1987-11-25":"1989-12-29"]
    policy_window = policy.loc["1985-01-01":"1990-12-31"]
    growth = economics.get_gross_domestic_product_growth(countries="Japan")
    growth = growth["Japan"] if isinstance(growth, pd.DataFrame) else growth
    growth.index = growth.index.astype(str)
    growth = growth.loc["1984Q1":"1989Q4"]
    out["plz-rate"] = {
        "type": "tabs",
        "title": "Bank of Japan discount rate and Japanese output",
        "subtitle": "Official discount rate, daily, 1 January 1985 to 31 December 1990; and real GDP growth on the previous quarter, 1984 to 1989",
        "note": [
            "The official discount rate was the rate at which the Bank of Japan lent to commercial banks and its main policy rate in these years.",
            "The rate went from 5% to 2.5% in five steps between 30 January 1986 and 23 February 1987 and stayed there until 31 May 1989.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_SOURCE}",
        "tabs": [
            tab("Discount rate", chart("line", "Official discount rate of the Bank of Japan", policy_window.to_frame("rate"), {"rate": "Discount rate"}, "percent", 4)),
            tab("Output", chart("bar", "Real GDP growth of Japan on the previous quarter", growth.to_frame("growth"), {"growth": "GDP growth"}, "percent", 4)),
        ],
    }

    # 5. the Nikkei 225 from 1985 to 1992
    toolkit = Toolkit(["^N225"], api_key=API_KEY, start_date="1980-01-04", end_date="2002-12-31", benchmark_ticker=None, progress_bar=False)
    nikkei = toolkit.get_historical_data()["Close"].dropna().astype(float).sort_index()
    nikkei.index = nikkei.index.astype(str)
    window = nikkei.loc["1985-01-04":"1992-12-30"]
    below_high = window / window.cummax() - 1
    out["plz-nikkei"] = {
        "type": "tabs",
        "title": "Nikkei 225 index",
        "subtitle": "Daily close, and each close as a percentage below the highest close since 4 January 1985, 4 January 1985 to 30 December 1992",
        "note": [
            "The Nikkei 225 is a price-weighted index of 225 shares on the Tokyo Stock Exchange, without dividends.",
            "The index closed at 12,666.95 on 20 September 1985 and at its high of 38,915.87 on 29 December 1989. The lowest close of the period is the 14,309.41 of 18 August 1992.",
        ],
        "source": NIKKEI_SOURCE,
        "tabs": [
            tab("Index", chart("line", "Nikkei 225, daily close", window.to_frame("index"), {"index": "Nikkei 225"}, "number", 2)),
            tab("Below its high", chart("line", "Nikkei 225 below its highest close", below_high.to_frame("gap"), {"gap": "Nikkei 225"}, "percent", 4)),
        ],
    }

    # 6. then and now: the joint purchase of euros on 22 September 2000
    dollars_per_euro = (1 / euro).loc["1999-01-04":"2002-12-31"]

    def path(series, last_before, before=120, after=520):
        days = list(series.index)
        position = days.index(last_before)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series((part / series.loc[last_before] * 100).to_numpy(), index=range(-before, after + 1))

    # the currency that was sold in 1985 (the dollar, in yen) and the one that was bought in 2000 (the euro, in dollars)
    paths = pd.DataFrame({"1985": path(yen, "1985-09-20"), "2000": path(1 / euro, "2000-09-21")})
    out["plz-then-now"] = {
        "type": "tabs",
        "title": "The euro after the intervention of 2000 and the dollar after the Plaza Accord",
        "subtitle": "US dollars per euro, daily, 4 January 1999 to 31 December 2002; and the dollar in yen around 22 September 1985 and the euro in dollars around 22 September 2000, from 120 trading days before to 520 after, last close before = 100",
        "note": [
            "Day 0 is the last close before the intervention: 20 September 1985 and 21 September 2000. In 1985 the central banks sold the currency shown, in 2000 they bought it.",
            "A euro cost $0.8524 on 21 September 2000 and $0.8890 on 22 September, 4.3% more. Its lowest level was $0.8252 on 26 October 2000, 3.2% below the level of 21 September.",
        ],
        "source": BIS_FX_SOURCE,
        "tabs": [
            tab("Euro", chart("line", "US dollars per euro", dollars_per_euro.to_frame("euro"), {"euro": "Dollars per euro"}, "ratio", 4)),
            tab("Both interventions", chart("line", "The dollar in yen after September 1985 and the euro in dollars after September 2000", paths, {"1985": "Dollar in yen, 1985", "2000": "Euro in dollars, 2000"}, "number", 1, xname="Trading days from the last close before the intervention")),
        ],
    }

    # the numbers the text uses
    def facts_for(series, name):
        change = series.pct_change()
        after = series.loc["1985-09-20":]
        half = after[after <= series["1985-09-20"] / 2]
        peak = series.loc["1980-01-02":"1985-09-20"]
        low80 = series.loc["1980-01-02":"1980-12-31"]
        low = series.loc["1985-09-20":"1988-12-30"]
        return {
            f"{name} 2 Jan 1980": series["1980-01-02"],
            f"{name} low of 1980": (low80.idxmin(), low80.min()),
            f"{name} peak": (peak.idxmax(), peak.max(), peak.max() / series["1980-01-02"] - 1),
            f"{name} peak to 20 Sep": series["1985-09-20"] / peak.max() - 1,
            f"{name} 20, 23 Sep 1985": (series["1985-09-20"], series["1985-09-23"], change["1985-09-23"]),
            f"{name} largest one-day falls 1975-1995": change.nsmallest(4).round(4).to_dict(),
            f"{name} largest one-day moves before": change.loc[:"1985-09-20"].abs().nlargest(3).round(4).to_dict(),
            f"{name} end 1985, 20 Feb 1987, 31 Dec 1987": {d: (series[d], series[d] / series["1985-09-20"] - 1) for d in ("1985-10-31", "1985-12-31", "1986-09-22", "1987-02-20", "1987-09-22", "1987-12-31", "1988-12-30")},
            f"{name} first at half": (half.index[0], half.iloc[0]) if len(half) else None,
            f"{name} low to 1988": (low.idxmin(), low.min(), low.min() / series["1985-09-20"] - 1, low.min() / peak.max() - 1),
            f"{name} after Louvre": (series["1987-02-20"], low.min() / series["1987-02-20"] - 1),
        }

    days = list(yen.index)
    facts = {
        **facts_for(yen, "yen"),
        **facts_for(mark, "mark"),
        "trading days 20 Sep 1985 to yen low": days.index(yen.loc["1985-09-20":"1988-12-30"].idxmin()) - days.index("1985-09-20"),
        "share of the fall before the Plaza": {
            "yen": (yen.loc["1980-01-02":"1985-09-20"].max() - yen["1985-09-20"]) / (yen.loc["1980-01-02":"1985-09-20"].max() - yen.loc["1985-09-20":"1988-12-30"].min()),
            "mark": (mark.loc["1980-01-02":"1985-09-20"].max() - mark["1985-09-20"]) / (mark.loc["1980-01-02":"1985-09-20"].max() - mark.loc["1985-09-20":"1988-12-30"].min()),
        },
        "reer": reer.round(1).T.to_dict(),
        "reer us 1985/1980, 1988/1985": (reer.loc["1985", "United States"] / reer.loc["1980", "United States"] - 1, reer.loc["1988", "United States"] / reer.loc["1985", "United States"] - 1),
        "reer japan 1988/1985": reer.loc["1988", "Japan"] / reer.loc["1985", "Japan"] - 1,
        "reer germany 1987/1985": reer.loc["1987", "Germany"] / reer.loc["1985", "Germany"] - 1,
        "current": current.round(4).T.to_dict(),
        "exports": exports.round(4).T.to_dict(),
        "policy changes": policy.loc["1980-01-01":"1991-12-31"][policy.loc["1980-01-01":"1991-12-31"].diff() != 0].to_dict(),
        "growth": growth.round(4).to_dict(),
        "nikkei": {d: round(nikkei[d], 2) for d in ("1985-09-20", "1985-09-24", "1985-12-27", "1986-12-26", "1987-10-14", "1987-10-19", "1987-10-20", "1987-12-28", "1989-12-29", "1990-10-01", "1990-12-28", "1992-08-18", "1992-12-30") if d in nikkei.index},
        "nikkei max, min after": (window.idxmax(), window.max(), window.loc["1989-12-29":].idxmin(), window.loc["1989-12-29":].min(), below_high.min()),
        "nikkei times": (window.max() / nikkei["1985-09-20"], window.max() / nikkei["1985-09-20"] - 1),
        "nikkei 1987": (nikkei.loc["1987-01-01":"1987-12-31"].idxmax(), nikkei.loc["1987-01-01":"1987-12-31"].max(), nikkei.loc["1987-10-01":"1987-12-31"].idxmin(), nikkei.loc["1987-10-01":"1987-12-31"].min(), nikkei.pct_change()["1987-10-20"]),
        "nikkei at first rate rise": (nikkei.loc[:"1989-05-31"].iloc[-1], nikkei.loc[:"1987-02-23"].iloc[-1]),
        "euro": {d: round(1 / euro[d], 4) for d in ("1999-01-04", "2000-09-20", "2000-09-21", "2000-09-22", "2000-09-25", "2000-10-26", "2000-12-29", "2002-12-31") if d in euro.index},
        "euro changes": ((1 / euro).pct_change()["2000-09-22"], (1 / euro)["2000-10-26"] / (1 / euro)["2000-09-21"] - 1, (1 / euro)["2000-09-21"] / (1 / euro)["1999-01-04"] - 1, (1 / euro)["2002-12-31"] / (1 / euro)["2000-09-21"] - 1),
        "euro low, high to 2002": (dollars_per_euro.idxmin(), dollars_per_euro.min(), dollars_per_euro.idxmax(), dollars_per_euro.max()),
        "euro first above parity after 2000": dollars_per_euro.loc["2000-09-22":][dollars_per_euro.loc["2000-09-22":] >= 1].index[0],
        "euro back above 21 Sep 2000 for good": dollars_per_euro[dollars_per_euro < (1 / euro)["2000-09-21"]].index[-1],
        "paths": paths.loc[[1, 5, 25, 60, 120, 250, 500, 520]].round(1).to_dict(),
        "paths min": (paths.idxmin().to_dict(), paths.min().round(1).to_dict()),
        "yen 1985 max": (yen.loc["1985-01-02":"1985-09-20"].idxmax(), yen.loc["1985-01-02":"1985-09-20"].max(), yen["1985-09-20"] / yen.loc["1985-01-02":"1985-09-20"].max() - 1),
        "yen falls before": yen.pct_change().loc[:"1985-09-20"].nsmallest(3).round(4).to_dict(),
        "mark falls before": mark.pct_change().loc[:"1985-09-20"].nsmallest(3).round(4).to_dict(),
        "mark levels": {d: round(mark[d], 4) for d in ("1980-01-02", "1985-02-26", "1985-09-20", "1985-09-23", "1985-12-31", "1987-02-20", "1987-12-31", "1988-12-30")},
        "week after": (yen["1985-09-27"], yen["1985-09-27"] / yen["1985-09-20"] - 1, mark["1985-09-27"], mark["1985-09-27"] / mark["1985-09-20"] - 1),
        "growth averages 1985, 1986": (growth.loc["1985Q1":"1985Q4"].mean(), growth.loc["1986Q1":"1986Q4"].mean(), (1 + growth.loc["1985Q1":"1985Q4"]).prod() - 1, (1 + growth.loc["1986Q1":"1986Q4"]).prod() - 1, (1 + growth.loc["1987Q2":"1989Q4"]).prod() ** (4 / 11) - 1),
        "euro mid-2001 low": (dollars_per_euro.loc["2001-01-01":"2001-12-31"].idxmin(), dollars_per_euro.loc["2001-01-01":"2001-12-31"].min()),
        "euro Jan 2002": (dollars_per_euro.loc["2002-01-01":"2002-03-29"].idxmin(), dollars_per_euro.loc["2002-01-01":"2002-03-29"].min()),
        "first German increase": (german[german.diff() > 0].index[0], german.iloc[0], german[german.diff() > 0].iloc[0]),
        "nikkei on rate days": (nikkei.get("1987-02-23"), nikkei.get("1989-05-31"), nikkei.get("1985-09-23")),
        "counts": (len(yen), len(mark), len(nikkei), len(euro)),
        "yen to 2025": (long_yen.idxmin(), long_yen.min(), month_end.idxmin(), month_end.min(), long_yen.index[-1], long_yen.iloc[-1], long_yen.iloc[-1] / long_yen["1985-09-20"] - 1),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
