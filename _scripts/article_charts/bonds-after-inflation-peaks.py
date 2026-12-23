"""The charts of /articles/bonds-after-inflation-peaks.

Writes assets/data/article-charts/bonds-after-inflation-peaks.json and nothing else. Everything comes through the
Finance Toolkit:

- Robert Shiller's monthly US data: the consumer price index and the 10-year Treasury yield
  (`Economics.get_shiller_stock_market_data`);
- the yearly nominal and real returns on long-term government bonds of 16 countries from the
  Jordà-Schularick-Taylor Macrohistory Database (`Economics.get_long_run_asset_returns`).

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/bonds-after-inflation-peaks.py

An inflation peak is a month in which 12-month CPI inflation was at least 4% and the highest of the 24 months before
and after it (one peak per 24 months). The bond is a 10-year Treasury bought at par each month at Shiller's yield and
sold a month later (semi-annual coupons), deflated by the CPI. The real-time rule fires when inflation has fallen to two
thirds of its highest reading since the last signal, with that high at least 4%; it re-arms once inflation has risen
two points above its low since the signal and is at least 4% again; the return is measured from the month after the
signal, to leave time for the CPI to be published.
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "bonds-after-inflation-peaks"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SHILLER = "Robert Shiller, US stock market data (CPI and 10-year Treasury yield)"
JST = "Jordà-Schularick-Taylor Macrohistory Database (R6)"
END = "data to 31 December 2025"
PATHS = ["1974-12", "1980-03", "1990-10", "2022-06"]


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics

    economics = Economics(start_date="1871-01-01", end_date="2025-12-31")
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    shiller = shiller.loc[:"2025-12"].astype(float)
    nominal = economics.get_long_run_asset_returns(asset_class="bonds", real=False, accept_licence=True).astype(float)
    real = economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True).astype(float)
    return shiller, nominal, real


def bond_returns(shiller):
    rate = shiller["Long Interest Rate"]
    half = rate / 2
    bond = rate.shift(1) / rate * (1 - (1 + half) ** -20) + (1 + half) ** -20 - 1 + rate.shift(1) / 12
    real = (1 + bond) / (1 + shiller["Consumer Price Index"].pct_change()) - 1
    return bond, real


def forward(returns, month, n):
    x = returns.loc[month + 1 : month + n]
    return (1 + x).prod() - 1 if len(x) == n else np.nan


def ann(x, n):
    return (1 + x) ** (12 / n) - 1


def peaks(inflation, threshold=0.04, window=24, start="1950-01"):
    out = []
    for month in inflation.loc[start:].index:
        if inflation[month] == inflation.loc[month - window : month + window].max() and inflation[month] >= threshold:
            if out and (month - out[-1]).n <= window:
                continue
            out.append(month)
    return out


def signals(inflation, start="1950-01"):
    out, high, high_month, armed, low = [], -1.0, None, True, None
    for month in inflation.loc[start:].index:
        x = inflation[month]
        if not armed:
            low = min(low, x)
            if x >= low + 0.02 and x >= 0.04:
                armed, high, high_month = True, x, month
            continue
        if x > high:
            high, high_month = x, month
        if high >= 0.04 and x <= high * 2 / 3:
            out.append((month, high_month, high))
            armed, low = False, x
    return out


def main():
    shiller, jst_nominal, jst_real = load()
    rate = shiller["Long Interest Rate"]
    inflation = shiller["Consumer Price Index"].pct_change(12)
    bond, real = bond_returns(shiller)
    peak_months = peaks(inflation)
    names = [m.strftime("%b %Y") for m in peak_months]
    print("peaks", [(str(m), round(inflation[m], 3), round(rate[m], 4)) for m in peak_months])

    every = real.loc["1950-01":].index
    all12 = pd.Series({m: forward(real, m, 12) for m in every}).dropna()
    all24 = pd.Series({m: forward(real, m, 24) for m in every}).dropna()
    p12 = np.array([forward(real, m, 12) for m in peak_months])
    p24 = np.array([forward(real, m, 24) for m in peak_months])
    n12 = np.array([forward(bond, m, 12) for m in peak_months])
    typical12, typical24 = all12.mean(), ann(all24.mean(), 24)
    print("12m real", p12.round(3), "mean", p12.mean().round(4), "typical", round(typical12, 4), "above 1%", (p12 > 0.01).sum(), "share of all 12m above 1%", round((all12 > 0.01).mean(), 3))
    print("12m nominal", n12.round(3))
    print("24m real a year", ann(p24, 24).round(3), "mean", round(ann(p24.mean(), 24), 4), "typical", round(typical24, 4), "positive", (p24 > 0).sum(), "share of all 24m positive", round((all24 > 0).mean(), 3))
    print("without 1951", round(ann(p24[1:].mean(), 24), 4))
    rng = np.random.default_rng(1)
    draws = np.array([all24.iloc[rng.choice(len(all24), len(peak_months), replace=False)].mean() for _ in range(5000)])
    chance = (draws >= p24.mean()).mean()
    print("share of random draws of eight months at least as good", round(chance, 3))
    higher = [bool(rate[m + 12] > rate[m]) for m in peak_months]
    tops = [(str(m), str(rate.loc[m : m + 36].idxmax()), (rate.loc[m : m + 36].idxmax() - m).n, round(rate.loc[m : m + 36].max(), 4)) for m in peak_months]
    print("yield higher a year later", sum(higher), "tops", tops)
    print("yield minus inflation at the peak", [(str(m), round(rate[m] - inflation[m], 3)) for m in peak_months])
    sens = {}
    for th, w in [(0.03, 24), (0.05, 24), (0.04, 12), (0.04, 36)]:
        pm = peaks(inflation, th, w)
        v = np.array([forward(real, m, 24) for m in pm])
        sens[(th, w)] = (len(pm), ann(np.nanmean(v), 24))
    print("sensitivity", {k: (n, round(v, 4)) for k, (n, v) in sens.items()})

    charts = {}

    # 1. Inflation and the yield, 1950 to 2025
    span = pd.period_range("1950-01", "2025-12", freq="M")
    charts["bai-path"] = {
        "type": "line",
        "title": "US inflation and the 10-year Treasury yield",
        "subtitle": "12-month change in the consumer price index and the 10-year Treasury yield, monthly, January 1950 to December 2025",
        "source": f"{SHILLER}; {END}",
        "format": "percent",
        "x": [str(m) for m in span],
        "series": [
            {"name": "Inflation", "data": [r(inflation.get(m)) for m in span]},
            {"name": "10-year yield", "data": [r(rate.get(m)) for m in span]},
        ],
        "markers": [{"x": "1974-12", "label": "Peak 1974"}, {"x": "1980-03", "label": "Peak 1980"}, {"x": "2022-06", "label": "Peak 2022"}],
        "note": [
            f"An inflation peak here is a month in which 12-month inflation was at least 4% and higher than in any of the 24 months before and after it. Since 1950 that gives eight: {', '.join(names)}.",
            "Shiller's yield is the monthly average of the 10-year Treasury yield; his price index is the US consumer price index.",
        ],
    }

    # 2. Real returns after each peak
    def bars(values, typical, label, horizon):
        return {
            "label": label,
            "type": "bar",
            "title": "Real return of a 10-year Treasury after each US inflation peak",
            "subtitle": f"Return after inflation, {horizon}, from the month of the peak; last bar: the average of all such periods starting from 1950 to 2025",
            "source": f"{SHILLER}; {END}",
            "format": "percent",
            "cards": False,
            "x": names + ["Any month"],
            "series": [{"name": "Real return", "data": [r(v) for v in values] + [r(typical)]}],
        }

    charts["bai-after"] = {
        "type": "tabs",
        "title": "Real return of a 10-year Treasury after each US inflation peak",
        "source": f"{SHILLER}; {END}",
        "note": [
            "The bond is a 10-year Treasury bought at par at Shiller's yield, sold a month later and replaced by a new one, with its coupon; returns are deflated by the consumer price index.",
            f"Over two years the eight peaks averaged {ann(p24.mean(), 24):.1%} a year after inflation, against {typical24:.1%} for all two-year periods starting from 1950. In {chance:.0%} of 5,000 random draws of eight starting months the average was at least as high, so the gap could simply be chance. Without February 1951, when the Federal Reserve still held Treasury yields down, the average is {ann(p24[1:].mean(), 24):.1%}.",
            f"With a threshold of 3% instead of 4% there are {sens[(0.03, 24)][0]} peaks and an average of {sens[(0.03, 24)][1]:.1%} a year; with a window of 12 instead of 24 months, {sens[(0.04, 12)][0]} peaks and {sens[(0.04, 12)][1]:.1%}.",
        ],
        "tabs": [bars(ann(p24, 24), typical24, "Two years", "a year over the two years after the peak"), bars(p12, typical12, "First year", "over the twelve months after the peak")],
    }

    # 3. The yield around four peaks
    tabs = []
    for start in PATHS:
        m = pd.Period(start, "M")
        months = pd.period_range(m - 12, m + 36, freq="M")
        top = rate.loc[m : m + 36].idxmax()
        markers = [{"x": str(m), "label": "Inflation peak"}]
        if top != m:
            markers.append({"x": str(top), "label": "Yield top"})
        tabs.append(
            {
                "label": str(m.year),
                "type": "line",
                "title": f"Inflation and the 10-year yield around the {m.strftime('%B %Y')} peak",
                "subtitle": f"12-month CPI inflation and the 10-year Treasury yield, monthly, {months[0].strftime('%B %Y')} to {months[-1].strftime('%B %Y')}",
                "source": f"{SHILLER}; {END}",
                "format": "percent",
                "x": [str(x) for x in months],
                "series": [{"name": "Inflation", "data": [r(inflation.get(x)) for x in months]}, {"name": "10-year yield", "data": [r(rate.get(x)) for x in months]}],
                "markers": markers,
            }
        )
    charts["bai-yield"] = {
        "type": "tabs",
        "title": "Inflation and the 10-year yield around four inflation peaks",
        "source": f"{SHILLER}; {END}",
        "note": [
            f"A year after the peak the yield was higher than in the month of the peak {sum(higher)} times out of eight. Its highest monthly average in the three years after the peak came " + ", ".join(f"{n} months after {pd.Period(a, 'M').strftime('%b %Y')}" for a, _, n, _ in tops) + ".",
        ],
        "tabs": tabs,
    }

    # 4. Sixteen countries
    inflation_y = (1 + jst_nominal) / (1 + jst_real) - 1
    rows, pooled_peak, pooled_all = [], [], []
    for country in jst_real.columns:
        i, ret = inflation_y[country].loc["1948":"2020"], jst_real[country].loc["1950":"2020"]
        years = [y for y in i.loc["1950":"2018"].index if not np.isnan(i[y]) and i[y] >= 0.04 and i[y] == i.loc[y - 2 : y + 2].max()]
        two = lambda y: np.sqrt((1 + ret.get(y + 1, np.nan)) * (1 + ret.get(y + 2, np.nan))) - 1
        after = [v for v in (two(y) for y in years) if not np.isnan(v)]
        every_y = [v for v in (two(y) for y in ret.loc["1950":"2018"].index) if not np.isnan(v)]
        rows.append((country, len(after), np.mean(after), np.mean(every_y)))
        pooled_peak += after
        pooled_all += every_y
    world = pd.DataFrame(rows, columns=["country", "n", "after", "all"]).sort_values("after", ascending=False)
    ahead = int((world["after"] > world["all"]).sum())
    print(world.round(4).to_string(), "ahead", ahead, "pooled", round(np.mean(pooled_peak), 4), round(np.mean(pooled_all), 4), "n", len(pooled_peak))
    charts["bai-world"] = {
        "type": "bar",
        "title": "Real government bond returns after inflation peaks in 16 countries",
        "subtitle": "Return after inflation a year, over the two years after a year of peak inflation, against all two-year periods, 1950 to 2020",
        "source": f"{JST}; data to 2020",
        "format": "percent",
        "cards": False,
        "x": world["country"].tolist(),
        "series": [{"name": "After a peak", "data": [r(v) for v in world["after"]]}, {"name": "All years", "data": [r(v) for v in world["all"]]}],
        "note": [
            f"A peak year is one with consumer price inflation of at least 4% and higher than in the two years before and after it, from 1950 to 2018: {len(pooled_peak)} in all, between {world['n'].min()} and {world['n'].max()} per country. The return is that of the two calendar years after the peak year, in local currency, annualised.",
            f"Pooled over all countries, the two years after a peak returned {np.mean(pooled_peak):.1%} a year after inflation, against {np.mean(pooled_all):.1%} for all two-year periods. The database ends in 2020, so the 2022 peak is not in it.",
        ],
    }

    # 5. The real-time rule
    sig = signals(inflation)
    sig_rows = []
    for month, high_month, high in sig:
        act = month + 1
        value = forward(real, act, 24)
        later = inflation.loc[month + 1 : month + 60].max() > high
        sig_rows.append((str(month), str(high_month), round(high, 3), (month - high_month).n, r(ann(value, 24), 4) if not np.isnan(value) else None, bool(later)))
    print("signals", sig_rows)
    values = [forward(real, pd.Period(s, "M") + 1, 24) for s, *_ in sig_rows]
    values = [v for v in values if not np.isnan(v)]
    print("signal mean a year", round(ann(np.mean(values), 24), 4), "n", len(values), "without 1981", round(ann(np.mean([v for (s, *_), v in zip(sig_rows, values) if not s.startswith("1981")]), 24), 4))
    span = pd.period_range("1965-01", "1990-12", freq="M")
    charts["bai-signal"] = {
        "type": "line",
        "title": "US inflation and three moments when it had fallen a third",
        "subtitle": "12-month change in the consumer price index and the 10-year Treasury yield, monthly, January 1965 to December 1990",
        "source": f"{SHILLER}; {END}",
        "format": "percent",
        "x": [str(m) for m in span],
        "series": [{"name": "Inflation", "data": [r(inflation.get(m)) for m in span]}, {"name": "10-year yield", "data": [r(rate.get(m)) for m in span]}],
        "markers": [{"x": "1971-09", "label": "Down a third"}, {"x": "1975-09", "label": "Down a third"}, {"x": "1981-05", "label": "Down a third"}],
        "note": [
            "The rule: inflation has fallen to two thirds of its highest reading since the last signal, with that high at least 4%. It counts a new high only after inflation has risen two points above its low and is at least 4% again. Since 1950 it fired " + f"{len(sig_rows)} times: " + ", ".join(pd.Period(s, "M").strftime("%b %Y") for s, *_ in sig_rows) + ".",
            f"Bought a month after each signal, to leave time for the CPI to be published, the 10-year Treasury returned {ann(np.mean(values), 24):.1%} a year after inflation over two years on average (the signals of 2023 included), against {typical24:.1%} for any two years since 1950.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, separators=(",", ":"), ensure_ascii=False) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    main()
