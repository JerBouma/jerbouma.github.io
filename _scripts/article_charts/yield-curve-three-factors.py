"""The charts of /articles/yield-curve-three-factors.

Writes assets/data/article-charts/yield-curve-three-factors.json and nothing else. The data are the US Treasury's
daily par yield curve (January 1990 to December 2025) and the Federal Reserve Board's zero-coupon Treasury curve of
Gurkaynak, Sack and Wright (August 1971 to December 2025), both through the Finance Toolkit's FixedIncome class:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/yield-curve-three-factors.py

The principal components of the par curve come from get_yield_curve_principal_components, which keeps the maturities
published for the whole period (3 months to 10 years). The same analysis on the Federal Reserve curve, on other
countries' curves restricted to the same maturities, and in rolling windows uses the Toolkit's own principal
component model (financetoolkit.fixedincome.curves.curve_model.get_principal_components), which the public function
calls internally. A move's size in a typical month is its loading times the standard deviation of its scores.
The share of each yield explained is one minus the variance of what the components leave out over the variance of
that yield's monthly change (both around their mean).
"""

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import FixedIncome
from financetoolkit.fixedincome.curves.curve_model import get_principal_components

warnings.filterwarnings("ignore")

SLUG = "yield-curve-three-factors"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
PAR_SOURCE = "US Department of the Treasury, Daily Treasury Par Yield Curve Rates; data to 31 December 2025"
FED_SOURCE = "Federal Reserve Board, The U.S. Treasury Yield Curve: 1961 to the Present (Gürkaynak, Sack and Wright); data to 31 December 2025"
NAMES = {"PC1": "Level", "PC2": "Slope", "PC3": "Curvature"}
COMMON = ["1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]


def r(value, digits=4):
    return None if value is None or pd.isna(value) else round(float(value), digits)


def label(maturity):
    return maturity.replace("M", " months").replace("Y", " years").replace("1 years", "1 year")


def explained_per_maturity(curve, loadings):
    """Share of the variance of each maturity's change that the given loadings explain."""
    changes = curve.dropna().diff().dropna()
    centered = changes - changes.mean()
    fitted = centered.to_numpy() @ loadings.to_numpy() @ loadings.to_numpy().T
    residual = centered.to_numpy() - fitted
    return pd.Series(1 - residual.var(axis=0) / centered.to_numpy().var(axis=0), index=curve.columns)


def explained_total(curve, loadings):
    changes = curve.dropna().diff().dropna()
    centered = (changes - changes.mean()).to_numpy()
    residual = centered - centered @ loadings.to_numpy() @ loadings.to_numpy().T
    return 1 - (residual**2).sum() / (centered**2).sum()


def typical_move(loadings, scores):
    """Basis points each yield moves in a month with a one-standard-deviation move of each component."""
    return loadings * scores.std() * 10_000


def main():
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31")
    loadings_table = fixedincome.get_yield_curve_principal_components(period="monthly")
    scores = fixedincome.get_yield_curve_principal_components(period="monthly", scores=True)
    explained = loadings_table.loc["Explained Variance"]
    loadings = loadings_table.drop(index="Explained Variance")
    maturities = list(loadings.index)

    curve = fixedincome.get_government_bond_yield_curve("United States", period="monthly")["United States"]
    curve = curve[maturities].dropna()
    daily = fixedincome.get_government_bond_yield_curve("United States", period="daily")["United States"]
    daily = daily[maturities].dropna()
    daily_table = fixedincome.get_yield_curve_principal_components(period="daily")
    daily_loadings = daily_table.drop(index="Explained Variance")

    charts = {}
    printed = {}

    # 1. The three moves, in basis points for a typical month
    moves = typical_move(loadings, scores)
    charts["ycf-shapes"] = {
        "type": "line",
        "format": "number",
        "title": "The three moves of the US Treasury curve",
        "subtitle": "Change in each yield in a typical month of each move, basis points, monthly, January 1990 to December 2025",
        "xname": "Maturity",
        "x": [label(m) for m in maturities],
        "series": [{"name": NAMES[k], "data": [r(v, 1) for v in moves[k]]} for k in ["PC1", "PC2", "PC3"]],
        "source": PAR_SOURCE,
        "note": [
            f"Principal components of the monthly changes of the par yields from 3 months to 10 years (the maturities published over the whole period). The level explains {explained['PC1']:.1%} of the variation, the slope {explained['PC2']:.1%} and the curvature {explained['PC3']:.1%}, together {explained.sum():.1%}.",
            "A typical month is a move of one standard deviation of that component. The sign of each component is arbitrary: the level is shown as a rise of all yields, the slope as a rise of long yields against short ones.",
        ],
    }
    printed["explained"] = explained.round(4).to_dict()
    printed["typical move bp"] = moves.round(1).to_dict()

    changes_bp = curve.diff().dropna() * 10_000
    centered = changes_bp - changes_bp.mean()
    residual = centered.to_numpy() - centered.to_numpy() @ loadings.to_numpy() @ loadings.to_numpy().T
    printed["rms monthly move bp"] = float(np.sqrt((centered.to_numpy() ** 2).mean()))
    printed["rms left out bp"] = float(np.sqrt((residual**2).mean()))

    # 2. Two months: the actual change against the level alone and all three moves
    tabs = []
    for month, name in [("2022-09", "September 2022"), ("2001-01", "January 2001")]:
        period = pd.Period(month, "M")
        actual = changes_bp.loc[period]
        mean = changes_bp.mean()
        score = scores.loc[period] * 10_000
        level_only = mean + loadings["PC1"] * score["PC1"]
        three = mean + loadings[["PC1", "PC2", "PC3"]].to_numpy() @ score[["PC1", "PC2", "PC3"]].to_numpy()
        tabs.append({
            "label": name,
            "type": "line",
            "format": "number",
            "xname": "Maturity",
            "x": [label(m) for m in maturities],
            "series": [
                {"name": "Actual change", "data": [r(v, 1) for v in actual]},
                {"name": "Level only", "data": [r(v, 1) for v in level_only]},
                {"name": "Three moves", "data": [r(v, 1) for v in three]},
            ],
        })
        printed[f"month {month}"] = {"actual": actual.round(0).to_dict(), "three": pd.Series(three, index=maturities).round(0).to_dict(),
                                     "level": level_only.round(0).to_dict()}
    charts["ycf-months"] = {
        "type": "tabs",
        "title": "Monthly change of US Treasury yields and the three moves",
        "subtitle": "Change over the month, basis points, par yields from 3 months to 10 years",
        "tabs": tabs,
        "source": PAR_SOURCE,
        "note": [
            "The three moves are the principal components fitted on the monthly changes from January 1990 to December 2025. Level only adds the average monthly change and the level move of that month; three moves adds the slope and curvature moves as well.",
        ],
    }

    # 3. Share of each yield's monthly changes explained by one, two and three moves
    fits = {count: explained_per_maturity(curve, loadings.iloc[:, :count]) for count in (1, 2, 3)}
    charts["ycf-fit"] = {
        "type": "line",
        "format": "percent",
        "title": "Share of each Treasury yield's moves explained by the three moves",
        "max": 1,
        "subtitle": "Share of the variance of the monthly change of each par yield, January 1990 to December 2025",
        "xname": "Maturity",
        "x": [label(m) for m in maturities],
        "series": [
            {"name": "Level", "data": [r(v) for v in fits[1]]},
            {"name": "Level and slope", "data": [r(v) for v in fits[2]]},
            {"name": "All three", "data": [r(v) for v in fits[3]]},
        ],
        "source": PAR_SOURCE,
        "note": [
            "For each maturity: one minus the variance of what the moves leave out of its monthly change, divided by the variance of that change. The moves are the principal components fitted on all eight maturities together.",
        ],
    }
    printed["fit per maturity"] = {k: v.round(3).to_dict() for k, v in fits.items()}

    # 4. The Federal Reserve curve from 1971: rolling ten-year windows and the level move before and after 1992
    fed = FixedIncome(start_date="1961-01-01", end_date="2025-12-31")
    zero = fed.get_federal_reserve_yield_curve(period="monthly")
    zero = zero[COMMON].loc["1971-08":"2025-12"].dropna()
    rolling = {}
    for year in range(1981, 2026):
        window = zero.loc[f"{year - 9}-01":f"{year}-12"]
        _, _, share = get_principal_components(window, 3)
        rolling[year] = (share["PC1"], share.sum())
    rolling = pd.DataFrame(rolling, index=["Level", "All three"]).T
    before_loadings, before_scores, before_share = get_principal_components(zero.loc[:"1991-12"], 3)
    after_loadings, after_scores, after_share = get_principal_components(zero.loc["1991-12":], 3)
    out_of_sample = explained_total(zero.loc["1991-12":], before_loadings)
    before_move = typical_move(before_loadings, before_scores)["PC1"]
    after_move = typical_move(after_loadings, after_scores)["PC1"]
    charts["ycf-stable"] = {
        "type": "tabs",
        "title": "The three moves of the US Treasury zero-coupon curve over time",
        "source": FED_SOURCE,
        "tabs": [
            {
                "label": "Share explained",
                "type": "line",
                "format": "percent",
                "max": 1,
                "subtitle": "Share of the variance of monthly yield changes, 1 to 10 years, ten-year windows ending in December of each year, 1972-1981 to 2016-2025",
                "xname": "Last year of the window",
                "x": [str(y) for y in rolling.index],
                "series": [{"name": col, "data": [r(v) for v in rolling[col]]} for col in rolling.columns],
                "markers": [{"x": "1991", "label": "Litterman and Scheinkman"}, {"x": "2015", "label": "End of zero rates"}],
            },
            {
                "label": "Shape of the level move",
                "type": "line",
                "format": "number",
                "subtitle": "Change in each zero-coupon yield in a typical month of the level move, basis points, August 1971 to December 1991 and January 1992 to December 2025",
                "xname": "Maturity",
                "x": [label(m) for m in COMMON],
                "series": [
                    {"name": "1971 to 1991", "data": [r(v, 1) for v in before_move]},
                    {"name": "1992 to 2025", "data": [r(v, 1) for v in after_move]},
                ],
            },
        ],
        "note": [
            "Principal components of the monthly changes of the zero-coupon yields of 1, 2, 3, 5, 7 and 10 years. The Board fits its curve with the Svensson model, a smooth curve with six parameters, which irons out the quirks of single bonds and lifts the share the three moves explain a little above that of the par yields.",
            f"Fitted on August 1971 to December 1991 only, the three moves explain {out_of_sample:.1%} of the monthly changes from 1992 to 2025, against {after_share.sum():.1%} when fitted on those years themselves.",
        ],
    }
    printed["fed rolling"] = rolling.round(4).to_dict()
    printed["fed before share"] = before_share.round(4).to_dict()
    printed["fed after share"] = after_share.round(4).to_dict()
    printed["fed out of sample"] = round(float(out_of_sample), 4)
    printed["fed level move before"] = before_move.round(1).to_dict()
    printed["fed level move after"] = after_move.round(1).to_dict()
    same_window = zero.loc["1990-01":]
    printed["fed 1990-2025 1-10y"] = get_principal_components(same_window, 3)[2].round(4).to_dict()
    printed["par 1990-2025 1-10y"] = get_principal_components(curve[COMMON], 3)[2].round(4).to_dict()

    # other countries on the same six maturities
    countries = {}
    for country, start in [("United States", "1990-01-01"), ("Germany", "1997-01-01"), ("Euro Area", "2004-09-01"),
                           ("Japan", "1990-01-01"), ("Canada", "1990-01-01")]:
        country_curve = FixedIncome(start_date=start, end_date="2025-12-31").get_government_bond_yield_curve(country, period="monthly")[country]
        country_curve = country_curve[COMMON].dropna()
        share = get_principal_components(country_curve, 3)[2]
        countries[country] = {"from": str(country_curve.index[0]), "level": round(float(share["PC1"]), 4), "three": round(float(share.sum()), 4)}
    printed["countries"] = countries

    # 5. Where it misleads: daily data and the zero-rate years
    zero_rates = curve.loc["2009-01":"2015-11"]
    zero_loadings = get_principal_components(zero_rates, 3)[0]
    variants = {
        "Monthly": fits[3],
        "Daily": explained_per_maturity(daily, daily_loadings),
        "Zero rates": explained_per_maturity(zero_rates, zero_loadings),
    }
    charts["ycf-misleads"] = {
        "type": "line",
        "format": "percent",
        "title": "Share of each Treasury yield's moves explained by three moves, by frequency and period",
        "max": 1,
        "subtitle": "Share of the variance of the change of each par yield, components fitted on each sample: monthly and daily January 1990 to December 2025, zero rates January 2009 to November 2015",
        "xname": "Maturity",
        "x": [label(m) for m in maturities],
        "series": [{"name": name, "data": [r(v) for v in values]} for name, values in variants.items()],
        "source": PAR_SOURCE,
        "note": [
            f"Daily changes, January 1990 to December 2025: the three moves explain {daily_table.loc['Explained Variance'].sum():.1%} of all yield changes, against {explained.sum():.1%} for monthly changes.",
            "January 2009 to November 2015 are the months the Federal Reserve held its target range at 0 to 0.25%. The 3-month bill then moved by about 4 basis points in a typical month, against about 21 over the whole period.",
        ],
    }
    zero_changes = zero_rates.diff().dropna() * 10_000
    printed["zero-rate std bp"] = zero_changes.std().round(1).to_dict()
    printed["all std bp"] = changes_bp.std().round(1).to_dict()
    zc = zero_changes - zero_changes.mean()
    zres = zc.to_numpy() - zc.to_numpy() @ zero_loadings.to_numpy() @ zero_loadings.to_numpy().T
    printed["zero-rate left out std bp"] = pd.Series(zres.std(axis=0), index=maturities).round(1).to_dict()
    printed["daily explained"] = daily_table.loc["Explained Variance"].round(4).to_dict()
    printed["variants"] = {k: v.round(3).to_dict() for k, v in variants.items()}
    printed["largest scores"] = {k: {str(i): r(v * 10_000, 0) for i, v in scores[k].abs().nlargest(3).items()} for k in scores.columns}

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(printed, indent=1, default=str))


if __name__ == "__main__":
    main()
