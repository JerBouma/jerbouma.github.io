"""The charts of /articles/nelson-siegel-yield-curve.

Writes assets/data/article-charts/nelson-siegel-yield-curve.json and nothing else. The data are the US Treasury's
zero-coupon curve, bootstrapped by the Finance Toolkit from the Treasury's daily par yield curve (month ends, January
1990 to December 2025), and the zero-coupon curves of Japan, Canada and Sweden:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/nelson-siegel-yield-curve.py

The fits on the whole curve come from FixedIncome.get_nelson_siegel_svensson. The fits on the eight maturities
published over the whole period (3 months to 10 years) use the Toolkit's own fitting model
(financetoolkit.fixedincome.curves.curve_model.fit_nelson_siegel_curves), which the public function calls
internally, on the same curve converted to continuous compounding. The fixed-decay fit of Diebold and Li (2006) is
ordinary least squares with the decay at 1 / (0.0609 * 12) years.
"""

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import FixedIncome
from financetoolkit.fixedincome.curves.curve_model import fit_nelson_siegel_curves

warnings.filterwarnings("ignore")

SLUG = "nelson-siegel-yield-curve"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
SOURCE = "US Department of the Treasury, Daily Treasury Par Yield Curve Rates; data to 31 December 2025"
YEARS = {"1M": 1 / 12, "1.5M": 1.5 / 12, "2M": 2 / 12, "3M": 0.25, "4M": 4 / 12, "6M": 0.5, "1Y": 1, "2Y": 2,
         "3Y": 3, "5Y": 5, "7Y": 7, "10Y": 10, "20Y": 20, "30Y": 30}
EIGHT = ["3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y"]
SHOWN = ["1M", "2M", "3M", "6M", "1Y", "2Y", "3Y", "5Y", "7Y", "10Y", "20Y", "30Y"]
DECAY = 1 / (0.0609 * 12)


def r(value, digits=4):
    return None if value is None or pd.isna(value) else round(float(value), digits)


def label(maturity):
    text = maturity.replace("M", " months").replace("Y", " years")
    return text.replace("1 months", "1 month").replace("1 years", "1 year")


def loadings(years, decay):
    x = np.asarray(years, dtype=float) / np.asarray(decay, dtype=float)
    slope = (1 - np.exp(-x)) / x
    return slope, slope - np.exp(-x)


def nelson_siegel(parameters, years):
    slope, curvature = loadings(years, parameters["Tau 1"])
    rate = parameters["Beta 0"] + parameters["Beta 1"] * slope + parameters["Beta 2"] * curvature
    if "Beta 3" in parameters:
        x = years / parameters["Tau 2"]
        rate = rate + parameters["Beta 3"] * ((1 - np.exp(-x)) / x - np.exp(-x))
    return np.expm1(rate)


def fixed_decay(curve):
    """Diebold and Li: the decay fixed, the three betas by least squares, every month."""
    years = np.array([YEARS[m] for m in curve.columns])
    slope, curvature = loadings(years, DECAY)
    design = np.column_stack([np.ones_like(years), slope, curvature])
    betas = np.linalg.lstsq(design, np.log1p(curve.to_numpy()).T, rcond=None)[0].T
    fitted = np.expm1(betas @ design.T)
    result = pd.DataFrame(betas, index=curve.index, columns=["Beta 0", "Beta 1", "Beta 2"])
    result["RMSE"] = np.sqrt(((fitted - curve.to_numpy()) ** 2).mean(axis=1))
    return result


def main():
    fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-12-31", rounding=10)
    zero = fixedincome.get_zero_coupon_curve(countries="United States", period="monthly")["United States"]
    zero.index = zero.index.astype(str)
    maturities = list(zero.columns)
    fitted = fixedincome.get_nelson_siegel_svensson(
        countries="United States", period="monthly", method="nelson_siegel", maturities=maturities
    )["United States"]
    fitted.index = fitted.index.astype(str)
    whole = fixedincome.get_nelson_siegel_svensson(countries="United States", period="monthly", method="nelson_siegel")[
        "United States"
    ]
    whole_svensson = fixedincome.get_nelson_siegel_svensson(countries="United States", period="monthly")["United States"]

    charts, printed = {}, {}

    # 1. three shapes, the zero-coupon yields and the fitted curve
    tabs = []
    for month, name in [("2020-06", "June 2020"), ("2023-06", "June 2023"), ("2025-12", "December 2025")]:
        shown = [m for m in SHOWN if pd.notna(zero.loc[month, m])]
        tabs.append({
            "label": name, "type": "line", "format": "percent", "xname": "Maturity", "directLabels": False,
            "x": [label(m) for m in shown],
            "series": [
                {"name": "Zero-coupon yield", "data": [r(zero.loc[month, m], 5) for m in shown]},
                {"name": "Nelson-Siegel curve", "dashed": True, "data": [r(fitted.loc[month, m], 5) for m in shown]},
            ],
        })
        printed[f"shape {month}"] = {m: [r(zero.loc[month, m] * 100, 2), r(fitted.loc[month, m] * 100, 2)] for m in shown}
    charts["nsc-shapes"] = {
        "type": "tabs", "title": "US Treasury zero-coupon yields and the Nelson-Siegel curve",
        "subtitle": "Zero-coupon yield by maturity at the end of the month, annually compounded",
        "source": SOURCE, "tabs": tabs,
        "note": [
            "The zero-coupon yields are bootstrapped from the Treasury's par yields. The curve is the Nelson-Siegel "
            "model fitted to every maturity quoted that month: a level, a slope, a curvature and a decay, four "
            "numbers in all.",
            "The 4-month bill, quoted from October 2022, and the 1.5-month bill, quoted from February 2025, are fitted but not shown.",
        ],
    }

    # 2. the fit error on the eight maturities quoted throughout, and by maturity on the whole curve
    continuous = np.log1p(zero[EIGHT])
    continuous.columns = [YEARS[m] for m in EIGHT]
    eight = fit_nelson_siegel_curves(continuous, svensson=False)
    eight_svensson = fit_nelson_siegel_curves(continuous, svensson=True)
    error = eight["Root Mean Squared Error"] * 10_000
    error_svensson = eight_svensson["Root Mean Squared Error"] * 10_000
    miss = ((fitted - zero) * 10_000).abs()
    by_maturity = [m for m in SHOWN if zero[m].notna().sum() > 60]
    countries = {}
    for country in ["Japan", "Canada", "Sweden"]:
        other = fixedincome.get_nelson_siegel_svensson(countries=country, period="monthly", method="nelson_siegel")[country]
        countries[country] = r(other["Root Mean Squared Error"].median() * 10_000, 1)
    printed["fit"] = {
        "eight mean": r(error.mean(), 2), "eight median": r(error.median(), 2), "share under 10bp": r((error < 10).mean(), 3),
        "svensson mean": r(error_svensson.mean(), 2), "svensson median": r(error_svensson.median(), 2),
        "worst": {k: r(v, 1) for k, v in error.sort_values().tail(6).items()},
        "whole curve rmse mean": r(whole["Root Mean Squared Error"].mean() * 10_000, 2),
        "whole curve rmse median": r(whole["Root Mean Squared Error"].median() * 10_000, 2),
        "whole curve svensson median": r(whole_svensson["Root Mean Squared Error"].median() * 10_000, 2),
        "miss by maturity": {m: r(miss[m].mean(), 1) for m in by_maturity},
        "countries median rmse": countries,
    }
    charts["nsc-fit"] = {
        "type": "tabs", "title": "Gap between the US Treasury curve and the fitted curves",
        "source": SOURCE,
        "tabs": [
            {"label": "Over time", "type": "line", "format": "number", "directLabels": False,
             "subtitle": "Root mean squared error of the fit, basis points, 3 months to 10 years, month ends, January 1990 to December 2025",
             "x": list(error.index),
             "series": [{"name": "Nelson-Siegel", "data": [r(v, 2) for v in error]},
                        {"name": "Svensson", "data": [r(v, 2) for v in error_svensson]}],
             "markers": [{"x": "2008-09", "label": "Lehman Brothers"}]},
            {"label": "By maturity", "type": "bar", "format": "number", "xname": "Maturity",
             "subtitle": "Average absolute gap between the zero-coupon yield and the Nelson-Siegel curve fitted to every quoted maturity, basis points, January 1990 to December 2025",
             "x": [label(m) for m in by_maturity],
             "series": [{"name": "Nelson-Siegel", "data": [r(miss[m].mean(), 1) for m in by_maturity]}]},
        ],
        "note": [
            "Over time: each month the Nelson-Siegel model (four parameters) and the Svensson model (six) are fitted to "
            "the zero-coupon yields of the eight maturities quoted over the whole period, 3 months to 10 years, in "
            "continuous compounding. The error is the root mean squared gap between the fitted and the actual yields.",
            "By maturity: the Nelson-Siegel curve is fitted to every maturity quoted that month, from 1 month to 30 years. "
            "The 20-year yield is quoted from October 1993 and the 30-year yield is missing from March 2002 to January "
            "2006, when the Treasury did not issue the bond.",
            f"On the whole curves of Japan, Canada and Sweden the median error was {countries['Japan']:.0f}, "
            f"{countries['Canada']:.0f} and {countries['Sweden']:.0f} basis points (Japan and Sweden from January 1990, "
            "Canada from January 2000). Their curves cover different maturities, up to 40 years for Japan and 10 years for Sweden.",
        ],
    }

    # 3. the level: decay fitted every month against a fixed decay, both on 3 months to 10 years
    dl = fixed_decay(zero[EIGHT])
    ten = zero["10Y"]
    level_free = np.expm1(eight["Beta 0"])
    level_fixed = np.expm1(dl["Beta 0"])
    slope = zero["10Y"] - zero["3M"]
    curvature = 2 * zero["2Y"] - zero["3M"] - zero["10Y"]
    printed["level"] = {
        "free corr level": r(eight["Beta 0"].corr(np.log1p(ten)), 3),
        "free corr slope": r((-eight["Beta 1"]).corr(slope), 3),
        "free corr curvature": r(eight["Beta 2"].corr(curvature), 3),
        "fixed corr level": r(dl["Beta 0"].corr(np.log1p(ten)), 3),
        "fixed corr slope": r((-dl["Beta 1"]).corr(slope), 3),
        "fixed corr curvature": r(dl["Beta 2"].corr(curvature), 3),
        "free level monthly move bp": r(level_free.diff().abs().mean() * 10_000, 1),
        "fixed level monthly move bp": r(level_fixed.diff().abs().mean() * 10_000, 1),
        "10Y monthly move bp": r(ten.diff().abs().mean() * 10_000, 1),
        "free months 2 points off": int(((level_free - ten).abs() > 0.02).sum()),
        "free max": r(level_free.max(), 4), "free max month": level_free.idxmax(),
        "free months above 15%": int((level_free > 0.15).sum()),
        "fixed rmse mean bp": r(dl["RMSE"].mean() * 10_000, 2),
        "free decay quantiles": {k: r(v, 2) for k, v in eight["Tau 1"].quantile([0.1, 0.5, 0.9]).items()},
    }
    charts["nsc-level"] = {
        "type": "tabs", "title": "Level of the Nelson-Siegel curve and the 10-year Treasury yield",
        "subtitle": "Level parameter and 10-year zero-coupon yield, annually compounded, curves fitted to 3 months to 10 years, month ends, January 1990 to December 2025",
        "source": SOURCE,
        "tabs": [
            {"label": "Decay fitted every month", "type": "line", "format": "percent", "directLabels": False, "x": list(zero.index),
             "series": [{"name": "Level", "data": [r(v, 5) for v in level_free]},
                        {"name": "10-year yield", "data": [r(v, 5) for v in ten]}]},
            {"label": "Decay fixed", "type": "line", "format": "percent", "directLabels": False, "x": list(zero.index),
             "series": [{"name": "Level", "data": [r(v, 5) for v in level_fixed]},
                        {"name": "10-year yield", "data": [r(v, 5) for v in ten]}]},
        ],
        "note": [
            "The level is the yield the Nelson-Siegel curve tends to at very long maturities. Decay fitted every month: "
            "the decay that gives the smallest error is chosen each month, as Nelson and Siegel did. Decay fixed: the "
            f"decay is set to {DECAY:.2f} years, the value of Diebold and Li (2006), at which the curvature peaks at "
            "a maturity of 30 months.",
            f"With the decay fixed, the correlation of the level with the 10-year yield is {printed['level']['fixed corr level']:.2f}, "
            f"of the slope with the 10-year minus 3-month spread {printed['level']['fixed corr slope']:.2f} and of the "
            f"curvature with twice the 2-year yield minus the 3-month and 10-year yields {printed['level']['fixed corr curvature']:.2f}. "
            f"With the decay fitted every month they are {printed['level']['free corr level']:.2f}, "
            f"{printed['level']['free corr slope']:.2f} and {printed['level']['free corr curvature']:.2f}.",
            f"The fixed decay raises the average fit error on these maturities from {printed['fit']['eight mean']:.0f} "
            f"to {printed['level']['fixed rmse mean bp']:.0f} basis points.",
        ],
    }

    # 4. beyond the fitted maturities: the 30-year yield from curves fitted up to 10 years
    thirty = zero["30Y"]
    predicted = nelson_siegel(eight, 30.0)
    predicted_svensson = nelson_siegel(eight_svensson, 30.0)
    predicted_fixed = np.expm1(dl["Beta 0"] + dl["Beta 1"] * loadings(30.0, DECAY)[0] + dl["Beta 2"] * loadings(30.0, DECAY)[1])
    valid = thirty.notna()

    def misses(prediction):
        gap = ((prediction - thirty) * 10_000)[valid]
        return {"months": int(len(gap)), "median abs": r(gap.abs().median(), 1), "mean abs": r(gap.abs().mean(), 1),
                "mean": r(gap.mean(), 1), "share over 100bp": r((gap.abs() > 100).mean(), 3),
                "share over 50bp": r((gap.abs() > 50).mean(), 3)}

    in_sample_ten = ((nelson_siegel(eight, 10.0) - ten) * 10_000).abs()
    printed["extrapolation"] = {
        "nelson-siegel": misses(predicted), "svensson": misses(predicted_svensson), "fixed decay": misses(predicted_fixed),
        "10-year yield as forecast": misses(ten), "in-sample 10Y median abs": r(in_sample_ten.median(), 1),
        "worst year": predicted.sub(thirty).abs().groupby(predicted.index.str[:4]).mean().idxmax(),
    }
    charts["nsc-extrapolate"] = {
        "type": "tabs", "title": "The 30-year Treasury yield and the fitted curves extended to 30 years",
        "subtitle": "30-year zero-coupon yield and the yield at 30 years of curves fitted to 3 months to 10 years, annually compounded, month ends, January 1990 to December 2025",
        "source": SOURCE,
        "tabs": [
            {"label": "Nelson-Siegel", "type": "line", "format": "percent", "directLabels": False, "x": list(zero.index),
             "series": [{"name": "30-year yield", "data": [r(v, 5) for v in thirty]},
                        {"name": "Nelson-Siegel at 30 years", "data": [r(v, 5) for v in predicted.where(valid)]}]},
            {"label": "Svensson", "type": "line", "format": "percent", "directLabels": False, "x": list(zero.index),
             "series": [{"name": "30-year yield", "data": [r(v, 5) for v in thirty]},
                        {"name": "Svensson at 30 years", "data": [r(v, 5) for v in predicted_svensson.where(valid)]}]},
        ],
        "note": [
            "Each month the curves are fitted to the eight maturities from 3 months to 10 years only, and their yield at "
            "30 years is set against the 30-year zero-coupon yield. The 30-year yield is missing from March 2002 to "
            "January 2006, when the Treasury did not issue the bond.",
            f"Median gap: {printed['extrapolation']['nelson-siegel']['median abs']:.0f} basis points for Nelson-Siegel, "
            f"{printed['extrapolation']['svensson']['median abs']:.0f} for Svensson, "
            f"{printed['extrapolation']['fixed decay']['median abs']:.0f} for Nelson-Siegel with the decay fixed and "
            f"{printed['extrapolation']['10-year yield as forecast']['median abs']:.0f} for simply taking the 10-year yield.",
        ],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(printed, indent=1, default=str))


if __name__ == "__main__":
    main()
