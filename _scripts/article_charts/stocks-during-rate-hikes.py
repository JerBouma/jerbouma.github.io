"""The charts of /articles/stocks-during-rate-hikes.

Writes assets/data/article-charts/stocks-during-rate-hikes.json and nothing else. Everything comes through the
Finance Toolkit:

- the US policy rate of the Bank for International Settlements (`Economics.get_central_bank_policy_rate`): the
  effective federal funds rate until the Federal Reserve's target begins in December 1985, the target from then on
  (the midpoint of the target range from December 2008);
- daily closes of the S&P 500 (^GSPC) via Yahoo Finance (`Toolkit.get_historical_data`);
- Robert Shiller's US stock market data (`Economics.get_shiller_stock_market_data`): earnings, the price-earnings
  ratio and the S&P 500 with dividends after inflation.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/stocks-during-rate-hikes.py

A hiking cycle is the mirror of the first cut in /articles/stocks-after-first-rate-cut: a rise in the policy rate
that lasted at least six months and ended in a first cut.
- until November 1985, on the monthly average of the effective rate, a low is the lowest month before the rate rises
  by at least 0.75 percentage points and a peak the highest month before it falls by as much; a cycle runs from the
  first trading day after the low month to the first trading day of the peak month, when the peak came at least six
  months after the low;
- from December 1985, on the target, the hikes of a fifth of a point or more (the series has four decimals, so the
  quarter-point hike of December 2016 shows as 0.24 points) between the first hike after a cut and the next cut, when
  that cut came at least six months after the first hike and the cycle had at least two hikes (the single hike of
  March 1997 is left out).
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "stocks-during-rate-hikes"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US = "United States"
BIS = "Bank for International Settlements, central bank policy rates"
SPX = "S&P Dow Jones Indices, S&P 500 (daily closes) via Yahoo Finance"
SHILLER = "Robert Shiller, US stock market data"
END = "data to 31 December 2025"


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def load():
    from financetoolkit import Economics, Toolkit

    economics = Economics(start_date="1950-01-01", end_date="2025-12-31")
    rate = economics.get_central_bank_policy_rate(countries=US)[US].astype(float).dropna()
    rate.index = pd.to_datetime(rate.index.astype(str))
    shiller = economics.get_shiller_stock_market_data()
    shiller.index = pd.PeriodIndex(shiller.index.astype(str), freq="M")
    toolkit = Toolkit(
        ["^GSPC"], api_key=os.environ.get("FINANCIAL_MODELING_PREP_KEY", ""), start_date="1954-01-04",
        end_date="2025-12-31", benchmark_ticker=None, enforce_source="YahooFinance",
    )
    close = toolkit.get_historical_data()["Close"].astype(float)
    close.index = pd.to_datetime(close.index.astype(str))
    close = close[close.index.dayofweek < 5].dropna()
    return rate, shiller, close


def turns(series, size):
    """Peaks and lows of a series that turns by at least `size` (a zigzag)."""
    points, direction, best, best_at = [("low", series.index[0], series.iloc[0])], 1, series.iloc[0], series.index[0]
    for at, value in series.items():
        if direction > 0:
            if value > best:
                best, best_at = value, at
            elif best - value >= size - 1e-9:
                points.append(("peak", best_at, best))
                direction, best, best_at = -1, value, at
        else:
            if value < best:
                best, best_at = value, at
            elif value - best >= size - 1e-9:
                points.append(("low", best_at, best))
                direction, best, best_at = 1, value, at
    return points


def cycles(rate, close):
    def trading(day):
        return close.index[close.index.searchsorted(pd.Timestamp(day))]

    found, short = [], []
    average = rate.resample("ME").mean()
    average.index = average.index.to_period("M")
    low = None
    for kind, at, _ in turns(average.loc[:"1985-11"], 0.0075):
        if kind == "low":
            low = at
        else:
            span = (trading((low + 1).start_time), trading(at.start_time))
            (found if (at - low).n >= 6 else short).append(span)
    target = rate.loc["1985-12-19":]
    changes = target.diff().dropna()
    changes = changes[changes.abs() >= 0.002]
    last, hikes = -1, []
    for day, change in changes.items():
        if change > 0 and last < 0:
            hikes = []
        if change > 0:
            hikes.append(day)
        if change < 0 and last > 0 and (day - hikes[0]).days >= 182 and len(hikes) >= 2:
            found.append((trading(hikes[0]), trading(hikes[-1])))
        last = np.sign(change)
    return found, short, average


def label(first, last):
    return f"{first.year}-{str(last.year)[2:]}" if first.year != last.year else str(first.year)


def after(close, day, months):
    end = day + pd.DateOffset(months=months)
    if end > close.index[-1]:
        return np.nan
    return close.loc[:end].iloc[-1] / close.loc[day] - 1


def pooled(close, found, short=(), mode="base", start=None, end=None):
    """Annual rate of the S&P 500 on days inside and outside the hiking cycles."""
    returns = np.log(close).diff().loc["1954-08-03":]
    phase = pd.Series("other", index=returns.index)
    for first, last in found:
        phase[(phase.index > first) & (phase.index <= last)] = "hiking"
    for first, last in short:
        inside = (phase.index > first) & (phase.index <= last)
        phase[inside] = {"add": "hiking", "drop": "drop", "base": "other"}[mode]
    keep = pd.Series(True, index=returns.index)
    if start:
        keep &= returns.index >= pd.Timestamp(start)
    if end:
        keep &= returns.index <= pd.Timestamp(end)
    hiking = returns[keep & (phase == "hiking")]
    other = returns[keep & (phase == "other")]
    test = stats.ttest_ind(hiking, other, equal_var=False)
    return np.expm1(hiking.mean() * 252), np.expm1(other.mean() * 252), len(hiking) / 252, test.statistic


def build():
    rate, shiller, close = load()
    found, short, average = cycles(rate, close)
    real = shiller["Real Total Return Price"].astype(float)
    price, earnings = shiller["Price"].astype(float), shiller["Earnings"].astype(float)
    pe = price / earnings

    rows = []
    for first, last in found:
        a, b = pd.Period(first, "M"), pd.Period(last, "M")
        rows.append({
            "label": label(first, last), "first": first, "last": last,
            "price": close[last] / close[first] - 1,
            "real": real[b] / real[a] - 1,
            "earnings": earnings[b] / earnings[a] - 1,
            "pe": pe[b] / pe[a] - 1,
            "first12": after(close, first, 12),
            "after12": after(close, last, 12),
        })
    table = pd.DataFrame(rows)
    pd.set_option("display.width", 200)
    print(table.round(3).to_string())
    print(len(table), "cycles; up first to last hike", (table.price > 0).sum(), "| real up", (table.real > 0).sum())
    print("earnings up", (table.earnings > 0).sum(), "| P/E down", (table.pe < 0).sum(),
          "| median earnings %.3f P/E %.3f" % (table.earnings.median(), table.pe.median()))
    print("first 12 months: mean %.3f up %d | after last hike: mean %.3f up %d" % (
        table.first12.mean(), (table.first12 > 0).sum(), table.after12.mean(), (table.after12 > 0).sum()))
    typical = pd.Series([after(close, day, 12) for day in close.loc["1954-08-02":"2024-12-31"].index]).mean()
    print("typical 12 months 1954-2024: %.3f" % typical)
    checks = {
        "all": pooled(close, found, short),
        "short rises left out": pooled(close, found, short, "drop"),
        "short rises as hiking": pooled(close, found, short, "add"),
        "from 1958": pooled(close, found, short, start="1958-01-01"),
        "to 1985": pooled(close, found, short, end="1985-12-31"),
        "from 1986": pooled(close, found, short, start="1986-01-01"),
        "from 1997": pooled(close, found, short, start="1997-01-01"),
    }
    for name, (hiking, other, years, t) in checks.items():
        print(f"{name}: hiking {hiking:.3f} other {other:.3f} ({years:.1f} years of hikes, t {t:.2f})")
    # with dividends after inflation, monthly
    monthly = np.log(real).diff().loc["1954-09":"2025-12"]
    inside = pd.Series(False, index=monthly.index)
    for first, last in found:
        inside[(inside.index > pd.Period(first, "M")) & (inside.index <= pd.Period(last, "M"))] = True
    print("real total return: hiking %.3f other %.3f" % (np.expm1(monthly[inside].mean() * 12), np.expm1(monthly[~inside].mean() * 12)))

    labels = list(table.label)
    note_cycles = (
        "A hiking cycle is a rise in the policy rate that lasted at least six months and ended in a first cut. "
        "Until 1985 it runs from the month after the low of the effective federal funds rate to the month of its "
        "peak, on monthly averages and turns of at least 0.75 percentage points; from 1986 from the first to the "
        "last hike of the Fed's target. Shorter rises, such as those of 1974 and 1981, are left out, and so is the "
        "single hike of March 1997."
    )
    charts = {}
    charts["hik-rate"] = {
        "type": "line",
        "title": "US policy rate and the hiking cycles",
        "subtitle": "Monthly average, hiking cycles shaded, July 1954 to December 2025",
        "source": f"{BIS}; {END}",
        "format": "percent",
        "x": [str(p) for p in average.index],
        "series": [{"name": "US policy rate", "data": [r(v) for v in average.values]}],
        "bands": [{"from": str(pd.Period(f, "M")), "to": str(pd.Period(l, "M"))} for f, l in found],
        "markers": [{"x": "1977-02", "label": "Hikes begin, 1977"}, {"x": "2022-03", "label": "Hikes begin, 2022"}],
        "note": [
            "The policy rate is the effective federal funds rate until the Federal Reserve's target begins in the "
            "data in December 1985, and the target from then on; from December 2008 it is the midpoint of the "
            "target range.",
            note_cycles,
        ],
    }
    charts["hik-cycles"] = {
        "type": "tabs",
        "title": "S&P 500 from the first hike to the last",
        "source": f"{SPX}; {SHILLER}; {BIS}; {END}",
        "tabs": [
            {
                "type": "bar", "label": "Price",
                "title": "S&P 500 from the first hike to the last",
                "subtitle": "Price return from the first hike to the last of each cycle, 1954 to 2023",
                "source": f"{SPX}; {BIS}; {END}",
                "format": "percent", "x": labels,
                "series": [{"name": "S&P 500", "data": [r(v) for v in table.price]}],
            },
            {
                "type": "bar", "label": "With dividends, after inflation",
                "title": "S&P 500 from the first hike to the last",
                "subtitle": "Return with dividends after inflation, first to last month of each cycle, 1954 to 2023",
                "source": f"{SHILLER}; {BIS}; {END}",
                "format": "percent", "x": labels,
                "series": [{"name": "S&P 500 with dividends, after inflation", "data": [r(v) for v in table.real]}],
            },
        ],
        "note": [
            "The price return runs from the close on the day of the first hike to the close on the day of the last, "
            "and before 1986 between the first trading days of the months that start and end the cycle. The return "
            "with dividends after inflation uses Shiller's monthly averages of daily prices and the consumer price "
            "index.",
            note_cycles,
        ],
    }
    charts["hik-sources"] = {
        "type": "bar",
        "title": "Earnings and the price-earnings ratio in each hiking cycle",
        "subtitle": "Change from the first to the last month of each cycle, 1954 to 2023",
        "source": f"{SHILLER}; {BIS}; {END}",
        "format": "percent",
        "x": labels,
        "series": [
            {"name": "Earnings per share", "color": "#38bdf8", "data": [r(v) for v in table.earnings]},
            {"name": "Price-earnings ratio", "color": "#f97316", "data": [r(v) for v in table.pe]},
        ],
        "note": [
            "Earnings are the S&P 500's reported earnings per share over the past 12 months, and the price-earnings "
            "ratio is the monthly average price over those earnings, both from Shiller's data. The price change "
            "is about the earnings change and the change in the ratio together.",
            "Shiller's prices are monthly averages, so a cycle's price change can differ a little from the daily "
            "closes in the previous chart: from 1977 to 1980 it is a 2% rise here and a fall of less than 1% there.",
        ],
    }
    charts["hik-windows"] = {
        "type": "tabs",
        "title": "S&P 500 in the year after the first hike and after the last",
        "source": f"{SPX}; {BIS}; {END}",
        "tabs": [
            {
                "type": "bar", "label": "After the first hike",
                "title": "S&P 500 in the 12 months after the first hike",
                "subtitle": "Price return over the 12 months after the first hike of each cycle, 1954 to 2022",
                "source": f"{SPX}; {BIS}; {END}",
                "format": "percent", "x": labels,
                "series": [{"name": "S&P 500", "data": [r(v) for v in table.first12]}],
            },
            {
                "type": "bar", "label": "After the last hike",
                "title": "S&P 500 in the 12 months after the last hike",
                "subtitle": "Price return over the 12 months after the last hike of each cycle, 1957 to 2023",
                "source": f"{SPX}; {BIS}; {END}",
                "format": "percent", "x": labels,
                "series": [{"name": "S&P 500", "data": [r(v) for v in table.after12]}],
            },
        ],
        "note": [
            "Each bar runs from the close on the day of the hike to the last close 12 months later. The last hike "
            "of a cycle is only known once the Fed has started to cut, which since 1986 came two to 15 months later.",
            f"The S&P 500 rose {typical:.0%} in the average 12 months from 1954 to 2024.",
        ],
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    print("wrote", OUTPUT)


if __name__ == "__main__":
    build()
