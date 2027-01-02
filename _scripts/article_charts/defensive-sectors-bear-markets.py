"""The charts of /articles/defensive-sectors-bear-markets.

Writes assets/data/article-charts/defensive-sectors-bear-markets.json and nothing else. Everything comes through the
Finance Toolkit:

- daily closes of the S&P 500 (^GSPC), 30 December 1927 to 31 December 2025 (`Toolkit.get_historical_data`, Yahoo
  Finance), which date the bear markets;
- the daily returns of Kenneth French's 12 US industry portfolios, value-weighted, from July 1926
  (`get_fama_and_french_portfolios("industries_12")`);
- the US market return, Mkt-RF plus RF, from French's daily factors (`get_factor_returns`);
- the NBER recession months (`Economics.get_recession_indicator`).

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    FINANCIAL_MODELING_PREP_KEY=$FINANCIAL_MODELING_PREP_API_KEY /root/.cache/website-tools/ftenv/bin/python \
        _scripts/article_charts/defensive-sectors-bear-markets.py

A bear market starts at a high once the S&P 500 has closed 20% below it, and ends at the lowest close before the index
has risen 20% from that low, as in /articles/bear-market-history (27 of them from 1928 to 2025). Every return over a
bear market is compounded from the French daily total returns from the day after the high to the day of the low. The
defensive mix is consumer non-durables (staples), health care and utilities in equal parts, rebalanced daily. Beta is
measured on weekly returns over the five years before each high (from July 1926 for the first bear market).
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "defensive-sectors-bear-markets"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = ("Kenneth R. French Data Library, 12 industry portfolios and US market return; S&P 500 daily closes via "
          "Yahoo Finance; data to 31 December 2025")
SOURCE_REC = ("Kenneth R. French Data Library, 12 industry portfolios and US market return; S&P 500 daily closes via "
              "Yahoo Finance; NBER business cycle dates; data to 31 December 2025")
NAMES = {"NoDur": "Consumer staples", "Hlth": "Health care", "Utils": "Utilities"}


def r(x, digits=4):
    return None if x is None or pd.isna(x) else round(float(x), digits)


def bear_markets(close, down=0.2, up=0.2):
    """Every fall of `down` or more from a high to the lowest close before a rise of `up` from that low."""
    values, dates, rows = close.to_numpy(), close.index, []
    state, peak, trough, start = "bull", 0, 0, 0
    for i in range(1, len(values)):
        if state == "bull":
            if values[i] > values[peak]:
                peak = i
            elif values[i] <= values[peak] * (1 - down):
                state, start, trough = "bear", peak, i
        else:
            if values[i] < values[trough]:
                trough = i
            elif values[i] >= values[trough] * (1 + up):
                rows.append((dates[start], dates[trough]))
                state, peak = "bull", i
    if state == "bear":
        rows.append((dates[start], dates[trough]))
    return pd.DataFrame(rows, columns=["Peak", "Trough"])


def labels(dates):
    """The year of each high, with the month where a year holds more than one."""
    years = [d.year for d in dates]
    return [d.strftime("%b %Y") if years.count(d.year) > 1 else str(d.year) for d in dates]


def compound(returns, start, end):
    window = returns.loc[start + pd.Timedelta(days=1):end]
    return (1 + window).prod() - 1


def annual(returns):
    return (1 + returns).prod() ** (252 / len(returns)) - 1


def main():
    from financetoolkit import Economics, Toolkit

    key = os.environ.get("FINANCIAL_MODELING_PREP_KEY", "")
    toolkit = Toolkit(["^GSPC"], api_key=key, start_date="1927-12-30", end_date="2025-12-31",
                      benchmark_ticker=None, enforce_source="YahooFinance", progress_bar=False)
    close = toolkit.get_historical_data(period="daily")["Close"].astype(float)
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    close.index = pd.to_datetime(close.index.astype(str))
    close = close.loc[:"2025-12-31"].dropna()

    french = Toolkit(["^GSPC"], api_key=key, start_date="1926-07-01", end_date="2025-12-31",
                     benchmark_ticker=None, progress_bar=False)
    industries = french.performance.get_fama_and_french_portfolios("industries_12", period="daily", rounding=10)
    factors = french.performance.get_factor_returns(["Mkt-RF", "RF"], period="daily", rounding=10)
    for frame in (industries, factors):
        frame.index = pd.to_datetime(frame.index.astype(str))

    economics = Economics(start_date="1850-01-01", end_date="2025-12-31")
    recession = economics.get_recession_indicator()["United States"].astype(int)
    recession.index = pd.to_datetime(recession.index.astype(str))

    returns = industries[list(NAMES)].astype(float).copy()
    returns["Mix"] = returns[list(NAMES)].mean(axis=1)
    returns["Market"] = factors["Mkt-RF"].astype(float) + factors["RF"].astype(float)
    returns = returns.loc[:"2025-12-31"]

    bears = bear_markets(close)
    bears["Label"] = labels(list(bears["Peak"]))
    bears["Recession"] = [
        recession.loc[p.to_period("M").to_timestamp():t.to_period("M").to_timestamp()].sum() > 0
        for p, t in zip(bears["Peak"], bears["Trough"])
    ]
    for column in returns:
        bears[column] = [compound(returns[column], p, t) for p, t in zip(bears["Peak"], bears["Trough"])]
    betas = []
    for p in bears["Peak"]:
        history = returns.loc[p - pd.DateOffset(years=5):p, ["Mix", "Market"]]
        weekly = (1 + history).resample("W").prod() - 1
        betas.append(np.cov(weekly["Mix"], weekly["Market"])[0, 1] / weekly["Market"].var())
    bears["Beta"] = betas
    bears["Predicted"] = bears["Beta"] * bears["Market"]
    bears["Gap"] = bears["Mix"] - bears["Market"]
    bears["Beyond beta"] = bears["Mix"] - bears["Predicted"]
    after = []
    for t in bears["Trough"]:
        after.append({c: compound(returns[c], t, t + pd.DateOffset(years=1)) for c in ["Mix", "Market"]})
    bears["Mix after"] = [a["Mix"] for a in after]
    bears["Market after"] = [a["Market"] for a in after]

    n = len(bears)
    less = int((bears["Mix"] > bears["Market"]).sum())
    rose = int((bears["Mix"] > 0).sum())
    rec, calm = bears[bears["Recession"]], bears[~bears["Recession"]]
    gap_t = stats.ttest_1samp(bears["Gap"], 0)
    rec_test = stats.mannwhitneyu(rec["Gap"], calm["Gap"])
    beyond_t = stats.ttest_1samp(bears["Beyond beta"], 0)
    beyond_rec_t = stats.ttest_1samp(rec["Beyond beta"], 0)
    early = bears[bears["Peak"] < "1950-01-01"]
    late = bears[bears["Peak"] >= "1950-01-01"]
    since_1990 = bears[bears["Peak"] >= "1990-01-01"]
    without_2000 = bears[bears["Label"] != "2000"]

    sample = returns.loc["1928-01-01":]
    in_bear = pd.Series(False, index=sample.index)
    for p, t in zip(bears["Peak"], bears["Trough"]):
        in_bear.loc[p + pd.Timedelta(days=1):t] = True
    full = {c: annual(sample[c]) for c in sample}
    outside = {c: annual(sample.loc[~in_bear, c]) for c in sample}
    inside = {c: annual(sample.loc[in_bear, c]) for c in sample}
    monthly = (1 + sample).resample("ME").prod() - 1
    volatility = monthly.std() * np.sqrt(12)
    beta_full = np.cov(monthly["Mix"], monthly["Market"])[0, 1] / monthly["Market"].var()

    excess = monthly["Mix"] - monthly["Market"]
    difference_t = stats.ttest_1samp(excess, 0).statistic
    bills = (1 + factors["RF"].astype(float).loc["1928-01-01":"2025-12-31"]).resample("ME").prod() - 1
    bills.index = monthly.index
    capm = sm.OLS(monthly["Mix"] - bills, sm.add_constant(monthly["Market"] - bills)).fit(cov_type="HAC", cov_kwds={"maxlags": 12})

    summary = {
        "bears": n, "mix lost less": less, "mix rose": rose,
        "median mix": bears["Mix"].median(), "median market": bears["Market"].median(),
        "median gap": bears["Gap"].median(), "mean gap": bears["Gap"].mean(), "gap t": gap_t.statistic,
        "recession bears": len(rec), "recession lost less": int((rec["Mix"] > rec["Market"]).sum()),
        "recession mean gap": rec["Gap"].mean(), "recession median mix": rec["Mix"].median(),
        "recession median market": rec["Market"].median(),
        "other bears": len(calm), "other lost less": int((calm["Mix"] > calm["Market"]).sum()),
        "other mean gap": calm["Gap"].mean(), "other median mix": calm["Mix"].median(),
        "other median market": calm["Market"].median(), "recession vs other p": rec_test.pvalue,
        "mean beta": bears["Beta"].mean(), "median predicted": bears["Predicted"].median(),
        "mean beyond beta": bears["Beyond beta"].mean(), "beyond beta t": beyond_t.statistic,
        "beyond beta positive": int((bears["Beyond beta"] > 0).sum()),
        "recession beyond beta": rec["Beyond beta"].mean(), "recession beyond beta t": beyond_rec_t.statistic,
        "other beyond beta": calm["Beyond beta"].mean(),
        "before 1950": len(early), "before 1950 lost less": int((early["Mix"] > early["Market"]).sum()),
        "before 1950 median mix": early["Mix"].median(), "before 1950 median market": early["Market"].median(),
        "before 1950 mean gap": early["Gap"].mean(),
        "from 1950": len(late), "from 1950 lost less": int((late["Mix"] > late["Market"]).sum()),
        "from 1950 median mix": late["Mix"].median(), "from 1950 median market": late["Market"].median(),
        "from 1950 mean gap": late["Gap"].mean(),
        "from 1990": len(since_1990), "from 1990 lost less": int((since_1990["Mix"] > since_1990["Market"]).sum()),
        "without 2000 mean gap": without_2000["Gap"].mean(), "without 2000 median gap": without_2000["Gap"].median(),
        "year after median mix": bears["Mix after"].median(), "year after median market": bears["Market after"].median(),
        "year after mix ahead": int((bears["Mix after"] > bears["Market after"]).sum()),
        "share of days in bear": in_bear.mean(),
        "mean mix": bears["Mix"].mean(), "mean market": bears["Market"].mean(), "mean predicted": bears["Predicted"].mean(),
        "within 5 points": int((bears["Beyond beta"].abs() < 0.05).sum()),
        "difference t": difference_t, "alpha": capm.params.iloc[0] * 12, "alpha t": capm.tvalues.iloc[0],
        "full": full, "outside": outside, "inside": inside,
        "volatility": volatility.to_dict(), "beta full": beta_full,
        "sector lost less": {NAMES[c]: int((bears[c] > bears["Market"]).sum()) for c in NAMES},
        "sector median": {NAMES[c]: bears[c].median() for c in NAMES},
        "sector rose": {NAMES[c]: int((bears[c] > 0).sum()) for c in NAMES},
    }

    x = list(bears["Label"])
    early_rows = bears["Peak"] < "1947-01-01"
    periods = [("1929 to 1946", early_rows), ("1948 to 2022", ~early_rows)]
    charts = {}

    def split(title, subtitle, columns):
        """One tab per period, so the labels of 27 bear markets stay readable on a phone."""
        return [
            {
                "type": "bar",
                "label": label,
                "title": title,
                "subtitle": subtitle,
                "x": list(bears.loc[rows, "Label"]),
                "series": [{"name": name, "data": [r(v) for v in values[rows]]} for name, values in columns],
                "format": "percent",
            }
            for label, rows in periods
        ]

    charts["dsb-bears"] = {
        "type": "tabs",
        "title": "US market and defensive mix in each bear market",
        "tabs": split(
            "US market and defensive mix in each bear market",
            "total return from the S&P 500's high to its low, by year of the high",
            [("US market", bears["Market"]), ("Defensive mix", bears["Mix"])],
        ),
        "source": SOURCE,
        "note": [
            f"A bear market runs from the S&P 500's high to its lowest close of a fall of 20% or more, and is over once the index has risen 20% from that low. By that rule there were {n} from 1928 to 2025; the 1929 to 1932 collapse counts as six of them.",
            "The defensive mix holds Kenneth French's consumer non-durables (food, tobacco, textiles, apparel, leather and toys), health care and utilities portfolios in equal parts, rebalanced daily. The market is his value-weighted portfolio of all US listed shares. Both include dividends.",
            f"On average the market lost {abs(bears['Market'].mean()) * 100:.1f}% in a bear market and the mix {abs(bears['Mix'].mean()) * 100:.1f}% (medians {abs(bears['Market'].median()) * 100:.1f}% and {abs(bears['Mix'].median()) * 100:.1f}%). The mix lost less in {less} of the {n} and rose in only {['none', 'one', 'two', 'three', 'four'][rose]}, those of 1980 to 1982 and 2000 to 2001.",
        ],
    }

    def gap_tab(frame, label):
        return {
            "type": "bar",
            "label": label,
            "title": "Defensive mix minus US market in each bear market",
            "subtitle": "difference in total return from the S&P 500's high to its low, percentage points, by year of the high",
            "x": list(frame["Label"]),
            "series": [{"name": "Mix minus market", "data": [r(v) for v in frame["Gap"]]}],
            "format": "percent",
        }

    charts["dsb-recession"] = {
        "type": "tabs",
        "title": "Defensive mix minus US market in each bear market",
        "tabs": [gap_tab(rec, "With a recession"), gap_tab(calm, "Without a recession")],
        "source": SOURCE_REC,
        "note": [
            f"A bear market counts as one with a recession when any month from its high to its low is an NBER recession month: {len(rec)} of the {n}. In those the mix lost {abs(rec['Gap'].mean()) * 100:.0f} percentage points less than the market on average ({abs(rec['Mix'].mean()) * 100:.0f}% against {abs(rec['Market'].mean()) * 100:.0f}%), against {calm['Gap'].mean() * 100:.0f} points in the other {len(calm)} ({abs(calm['Mix'].mean()) * 100:.0f}% against {abs(calm['Market'].mean()) * 100:.0f}%).",
            f"The gap between the two groups is unlikely to be chance (Mann-Whitney test, p = {rec_test.pvalue:.2f}). Over all {n} bear markets the gap averaged {summary['mean gap'] * 100:.1f} points (t = {gap_t.statistic:.1f}).",
        ],
    }

    lo = float(min(bears["Predicted"].min(), bears["Mix"].min())) - 0.03
    named = {"2000", "1980", "2002", "1940", "1973", "2022", "1929"}
    charts["dsb-beta"] = {
        "type": "scatter",
        "title": "Defensive mix: loss predicted by its beta and actual return",
        "subtitle": "each bear market from the S&P 500's high to its low, 1929 to 2022, total return",
        "xname": "Return predicted by beta",
        "yname": "Actual return",
        "xformat": "percent",
        "yformat": "percent",
        "points": [
            dict({"name": lab, "x": r(p), "y": r(a)}, **({} if lab in named else {"label": False}))
            for lab, p, a in zip(bears["Label"], bears["Predicted"], bears["Mix"])
        ],
        "highlight": [i for i, lab in enumerate(bears["Label"]) if lab in ("2000", "2002")],
        "curve": [[r(lo), r(lo)], [0.0, 0.0]],
        "source": SOURCE,
        "note": [
            f"The predicted return is the mix's beta times the market's return over the same bear market. Beta is measured on weekly returns over the five years before each high (from July 1926 for 1929); it averaged {summary['mean beta']:.2f}. The line marks where the actual return equals the prediction: points above it lost less than their beta predicted.",
            f"On average the beta predicted a fall of {abs(bears['Predicted'].mean()) * 100:.0f}% and the mix fell {abs(bears['Mix'].mean()) * 100:.0f}%: it did {summary['mean beyond beta'] * 100:.1f} percentage points better than predicted, a difference that could simply be chance (t = {beyond_t.statistic:.1f}). The mix came within 5 points of its prediction in {summary['within 5 points']} of the {n} bear markets. In those with a recession it did {rec['Beyond beta'].mean() * 100:.1f} points better than predicted (t = {beyond_rec_t.statistic:.1f}), in the others {abs(calm['Beyond beta'].mean()) * 100:.1f} points worse.",
        ],
    }

    growth = (1 + monthly[["Mix", "Market"]]).cumprod()
    charts["dsb-growth"] = {
        "type": "tabs",
        "title": "Defensive mix and US market",
        "tabs": [
            {
                "type": "line",
                "label": "1928 to 2025",
                "log": True,
                "title": "Value of one dollar in the defensive mix and the US market",
                "subtitle": "total return, end of December 1927 = $1, monthly, log scale, 1928 to 2025",
                "x": [d.strftime("%Y-%m") for d in growth.index],
                "series": [
                    {"name": "Defensive mix", "data": [r(v, 2) for v in growth["Mix"]]},
                    {"name": "US market", "data": [r(v, 2) for v in growth["Market"]]},
                ],
                "format": "price",
            },
        ] + [
            dict(tab, label="Year after each low, " + tab["label"])
            for tab in split(
                "Defensive mix and US market in the year after each bear market low",
                "total return over the twelve months after the S&P 500's low, by year of the high",
                [("US market", bears["Market after"]), ("Defensive mix", bears["Mix after"])],
            )
        ],
        "source": SOURCE,
        "note": [
            f"From 1928 to 2025 the mix returned {full['Mix'] * 100:.1f}% a year and the market {full['Market'] * 100:.1f}%, with a volatility of {volatility['Mix'] * 100:.0f}% against {volatility['Market'] * 100:.0f}% (monthly returns) and a beta of {beta_full:.2f}. The difference in monthly returns is no more than chance (t = {summary['difference t']:.1f}). Against the capital asset pricing model, a regression of the mix's monthly return above Treasury bills on the market's, the mix earned {summary['alpha'] * 100:.1f}% a year more than its beta predicts (t = {summary['alpha t']:.1f}, Newey-West with 12 lags).",
            f"Outside bear markets, {(1 - in_bear.mean()) * 100:.0f}% of the trading days, the mix returned {outside['Mix'] * 100:.1f}% a year and the market {outside['Market'] * 100:.1f}%. In the year after a low the mix did better than the market in {summary['year after mix ahead']} of the {n} cases.",
        ],
    }

    charts["dsb-sectors"] = {
        "type": "tabs",
        "title": "Each defensive sector minus US market in each bear market",
        "tabs": split(
            "Each defensive sector minus US market in each bear market",
            "difference in total return from the S&P 500's high to its low, percentage points, by year of the high",
            [(name, bears[column] - bears["Market"]) for column, name in NAMES.items()],
        ),
        "source": SOURCE,
        "note": [
            "Consumer staples are French's consumer non-durables: food, tobacco, textiles, apparel, leather and toys (household products such as soap sit in his chemicals portfolio). Health care holds health services, medical equipment and drugs, utilities the electricity, gas and water companies.",
            "Out of " + str(n) + " bear markets, consumer staples lost less than the market in " + str(summary["sector lost less"]["Consumer staples"]) + ", health care in " + str(summary["sector lost less"]["Health care"]) + " and utilities in " + str(summary["sector lost less"]["Utilities"]) + f"; the mix of the three lost more than the market in {n - less}.",
            f"Without 2000 to 2001 the mix lost {summary['without 2000 mean gap'] * 100:.1f} percentage points less than the market on average, instead of {summary['mean gap'] * 100:.1f}.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1) + "\n")
    table = bears.drop(columns=["Peak", "Trough"]).set_index("Label")
    pd.set_option("display.width", 250)
    print(table.round(3).to_string())
    for k, v in summary.items():
        print(k, v if not isinstance(v, float) else round(v, 4))


if __name__ == "__main__":
    main()
