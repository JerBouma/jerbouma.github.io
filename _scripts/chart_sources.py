"""Which charts the Finance Toolkit calculated, read from the code behind their Python buttons.

Prints {"<chart id>": "calculated" | "via"}. A chart is "calculated" when its code takes the
plotted numbers from a Toolkit calculation and does no arithmetic of its own; "via" when the
Toolkit only supplies the data, or the code also computes something. In doubt it is "via".
Charts whose code doesn't use the Toolkit are left out.
"""
import ast
import glob
import json
import re
import sys

CAPTURE = re.compile(r"\{%-? capture (\w+) -?%\}(.*?)\{%-? endcapture -?%\}", re.S)
CHART = re.compile(r"\{%-? include ft-chart\.html (.*?)-?%\}", re.S)

# modules whose methods calculate something; the data series under "performance" are not among them
MODULES = {"ratios", "models", "performance", "risk", "technicals", "econometrics", "portfolio",
           "options", "bond_model", "black_scholes_model", "binomial_trees_model", "seasonality_model"}
DATA = {"get_factor_returns", "get_jkp_factor_returns", "get_fama_and_french_portfolios",
        "get_fama_and_french_country_returns", "get_fama_and_french_portfolio_market_values",
        "get_fama_and_french_portfolio_firm_counts", "get_fama_and_french_breakpoints",
        "get_liquidity_factors"}
# columns of get_historical_data that the Toolkit works out from the prices
DERIVED = {"Return", "Cumulative Return", "Excess Return", "Volatility"}
# pandas and numpy steps that compute a new number
MATHS = {"pct_change", "cumprod", "cumsum", "cummax", "cummin", "diff", "mean", "median", "sum",
         "std", "var", "corr", "cov", "quantile", "rank", "rolling", "expanding", "ewm", "groupby",
         "resample", "agg", "aggregate", "apply", "map", "transform", "max", "min", "idxmax",
         "idxmin", "count", "value_counts", "skew", "kurt", "prod", "div", "mul", "sub", "add",
         "log", "exp", "sqrt", "power", "where", "polyfit", "cut", "qcut", "mode", "nlargest",
         "nsmallest", "clip", "abs"}


def number(node):
    if isinstance(node, ast.UnaryOp):
        node = node.operand
    return isinstance(node, ast.Constant) and isinstance(node.value, (int, float))


def own_maths(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div,
                                                               ast.FloorDiv, ast.Mod, ast.Pow)):
            sides = (node.left, node.right)
            if all(number(s) for s in sides):
                continue
            # counting along years or rows ("year + 1") is not a calculation either
            if isinstance(node.op, (ast.Add, ast.Sub)) and any(
                    isinstance(s, ast.Constant) and isinstance(s.value, int) and s.value != 0 for s in sides):
                if not any(isinstance(s, ast.Constant) and s.value == 1 and isinstance(node.op, ast.Sub) for s in sides):
                    continue
            # a change of unit (into billions, into percent) is not a calculation
            if isinstance(node.op, (ast.Mult, ast.Div)) and any(
                    number(s) and abs(ast.literal_eval(s)) in (100, 1000, 1e6, 1e9, 1e12) for s in sides):
                continue
            return True
        if isinstance(node, ast.AugAssign):
            return True
        if isinstance(node, ast.Call):
            name = getattr(node.func, "attr", getattr(node.func, "id", ""))
            if name in MATHS or name in ("sum", "max", "min", "len"):
                return True
    return False


def toolkit_calculates(tree):
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        name, owner = node.func.attr, node.func.value
        module = getattr(owner, "attr", getattr(owner, "id", ""))
        if name.startswith(("get_", "collect_")) and module in MODULES and name not in DATA:
            return True
    return any(isinstance(n, ast.Constant) and n.value in DERIVED for n in ast.walk(tree))


def classify(code):
    python = "".join(re.findall(r"```python\n(.*?)```", code, re.S))
    if "financetoolkit" not in python:
        return None
    try:
        tree = ast.parse(python)
    except SyntaxError:
        return "via"
    return "calculated" if toolkit_calculates(tree) and not own_maths(tree) else "via"


def main():
    out = {}
    for page in sorted(glob.glob("_pages/**/*.md", recursive=True)):
        with open(page, encoding="utf-8") as handle:
            text = handle.read()
        captures = dict(CAPTURE.findall(text))
        for include in CHART.findall(text):
            args = {k: v.strip('"') for k, v in re.findall(r'(\w+)=("[^"]*"|\S+)', include)}
            kind = classify(captures.get(args.get("code", ""), ""))
            if kind:
                out[args.get("id")] = kind
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
