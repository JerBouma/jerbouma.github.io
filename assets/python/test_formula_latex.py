"""Checks for formula_latex.py, the strict renderer of Finance Toolkit formula lines.

Run with the website tools Python (no pytest needed):

    /root/.cache/website-tools/ftenv/bin/python assets/python/test_formula_latex.py [FT_SOURCE]

The cases below are formula bullets from the Finance Toolkit v2.4.2 docstrings. With
FT_SOURCE (a path to the financetoolkit package, or the environment variable of that
name) it also renders every formula bullet in that source: every line that passes the
grammar must render, with balanced braces and no leftover sum, hat or ".." text.
"""

import ast
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formula_latex import check_formula_line, to_latex  # noqa: E402

CASES = [
    ('Sharpe Ratio = mean(Daily Excess Return) / std(Daily Excess Return)',
     '\\text{Sharpe Ratio} = \\frac{\\operatorname{mean}\\left(\\text{Daily Excess Return}\\right)}{\\operatorname{std}\\left(\\text{Daily Excess Return}\\right)}'),
    ('Smart Sharpe Ratio = SR / sqrt(1 + 2 * sum(k=1..n-1, (n - k) / n * abs(rho)^k))',
     '\\text{Smart Sharpe Ratio} = \\frac{\\text{SR}}{\\sqrt{1 + 2 \\cdot \\sum_{k=1}^{n - 1} \\frac{n - k}{n} \\cdot \\left\\lvert \\rho\\right\\rvert^{k}}}'),
    ('PSR(SR_star) = Phi((hat(SR) - SR_star) * sqrt(n - 1) / sqrt(1 - gamma_3 * hat(SR) + (gamma_4 - 1) / 4 * hat(SR)^2))',
     '\\text{PSR}(\\text{SR}_{\\text{star}}) = \\Phi\\left(\\frac{\\left(\\widehat{\\text{SR}} - \\text{SR}_{\\text{star}}\\right) \\cdot \\sqrt{n - 1}}{\\sqrt{1 - \\gamma_{3} \\cdot \\widehat{\\text{SR}} + \\frac{\\gamma_{4} - 1}{4} \\cdot \\widehat{\\text{SR}}^{2}}}\\right)'),
    ('Omega Ratio = sum(i=1..N, max(Return_i - MAR, 0)) / sum(i=1..N, max(MAR - Return_i, 0))',
     '\\text{Omega Ratio} = \\frac{\\sum_{i=1}^{N} \\max\\left(\\text{Return}_{i} - \\text{MAR}, 0\\right)}{\\sum_{i=1}^{N} \\max\\left(\\text{MAR} - \\text{Return}_{i}, 0\\right)}'),
    ('EMA = alpha * Close + (1 - alpha) * EMA(t-1)',
     '\\text{EMA} = \\alpha \\cdot \\text{Close} + (1 - \\alpha) \\cdot \\text{EMA}_{t-1}'),
    ('Uptrend SAR = SAR(t-1) + AF * (Extreme Point - SAR(t-1))',
     '\\text{Uptrend SAR} = \\text{SAR}_{t-1} + \\text{AF} \\cdot (\\text{Extreme Point} - \\text{SAR}_{t-1})'),
    ('Price Distance = 2 * (High - Low) - abs(Close - Open) + abs(Open - Close(t-1))',
     '\\text{Price Distance} = 2 \\cdot (\\text{High} - \\text{Low}) - \\left\\lvert \\text{Close} - \\text{Open}\\right\\rvert + \\left\\lvert \\text{Open} - \\text{Close}_{t-1}\\right\\rvert'),
    ('ACF(k) = sum(t=1..n-k, (r_t - Mean) * (r(t+k) - Mean)) / sum(t=1..n, (r_t - Mean)^2)',
     '\\text{ACF}(k) = \\frac{\\sum_{t=1}^{n - k} (r_{t} - \\text{Mean}) \\cdot (r_{t+k} - \\text{Mean})}{\\sum_{t=1}^{n} (r_{t} - \\text{Mean})^{2}}'),
    ('t_rho = (hat(rho) - 1) / SE(hat(rho))',
     't_{\\rho} = \\frac{\\hat{\\rho} - 1}{\\text{SE}(\\hat{\\rho})}'),
    ("hat(theta)^2 = hat(theta_p)^2 + hat(alpha)' * hat(Sigma)^(-1) * hat(alpha)",
     "\\hat{\\theta}^{2} = \\hat{\\theta}_{p}^{2} + \\hat{\\alpha}' \\cdot \\hat{\\Sigma}^{-1} \\cdot \\hat{\\alpha}"),
    ('where d = (f - K) / (sigma * sqrt(t))',
     '\\text{where}\\;\\; d = \\frac{f - K}{\\sigma \\cdot \\sqrt{t}}'),
    ('Signal_t = -1 if Z_t > `entry_z_score`',
     '\\text{Signal}_{t} = -1 \\quad \\text{if } Z_{t} > \\texttt{entry\\_z\\_score}'),
    ('E(ln G) = -sum(i=1..n, a_i * sigma_i^2 * T / 2)',
     '\\mathbb{E}\\left[\\ln G\\right] = -\\sum_{i=1}^{n} \\frac{a_{i} \\cdot \\sigma_{i}^{2} \\cdot T}{2}'),
    ('Absorption Ratio = sum(i=1..n, sigma_{E,i}^2) / sum(j=1..N, sigma_{A,j}^2)',
     '\\text{Absorption Ratio} = \\frac{\\sum_{i=1}^{n} \\sigma_{E,i}^{2}}{\\sum_{j=1}^{N} \\sigma_{A,j}^{2}}'),
    ('d_{k,t} = Return_{k,t} - Benchmark Return_t',
     'd_{k,t} = \\text{Return}_{k,t} - \\text{Benchmark Return}_{t}'),
    ('Excess Volatility = std(Daily Return - Daily Risk Free Rate) * sqrt(Trading Days per Period)',
     '\\text{Excess Volatility} = \\operatorname{std}\\left(\\text{Daily Return} - \\text{Daily Risk Free Rate}\\right) \\cdot \\sqrt{\\text{Trading Days per Period}}'),
    ('Asset Life = Depreciating Assets / Depreciation and Amortization',
     '\\text{Asset Life} = \\frac{\\text{Depreciating Assets}}{\\text{Depreciation and Amortization}}'),
    ('Delta y_{d,t} = gamma * y_d(t-1) + sum(i=1..p, delta_i * Delta y_d(t-i)) + epsilon_t',
     '\\Delta y_{d,t} = \\gamma \\cdot y_{d,t-1} + \\sum_{i=1}^{p} \\delta_{i} \\cdot \\Delta y_{d,t-i} + \\epsilon_{t}'),
    ('I_2 = 0.2 * (I_1 - H(Q_1)) + 0.8 * I_2(t-1)',
     'I_{2} = 0.2 \\cdot (I_{1} - H(Q_{1})) + 0.8 \\cdot I_{2,t-1}'),
    ('n_1 = floor(n / 2)',
     'n_{1} = \\left\\lfloor \\frac{n}{2}\\right\\rfloor'),
    ('beta = cov(Y, X_G) / var(X_G)',
     '\\beta = \\frac{\\operatorname{cov}\\left(Y, X_{G}\\right)}{\\operatorname{var}\\left(X_{G}\\right)}'),
    ('Capped Volume = min(Volume, `volume_coefficient` * Average Volume)',
     '\\text{Capped Volume} = \\min\\left(\\text{Volume}, \\texttt{volume\\_coefficient} \\cdot \\text{Average Volume}\\right)'),
    ('Co Skewness = E((r_i - mu_i) * (r_m - mu_m)^2) / (sigma_i * sigma_m^2)',
     '\\text{Co Skewness} = \\frac{\\mathbb{E}\\left[(r_{i} - \\mu_{i}) \\cdot (r_{m} - \\mu_{m})^{2}\\right]}{\\sigma_{i} \\cdot \\sigma_{m}^{2}}'),
    ('Operating Accruals = Delta Accounts Receivable + Delta Inventory + Delta Prepaids - Delta Accounts Payable - Delta Tax Payables',
     '\\text{Operating Accruals} = \\Delta\\text{Accounts Receivable} + \\Delta\\text{Inventory} + \\Delta\\text{Prepaids} - \\Delta\\text{Accounts Payable} - \\Delta\\text{Tax Payables}'),
    ('Annuity = sum(i=1..n, tau_i * P(t_i))',
     '\\text{Annuity} = \\sum_{i=1}^{n} \\tau_{i} \\cdot P(t_{i})'),
    ('Dividends_t - Dividends_t-1 = a + b * Net Income_t - c * Dividends_t-1 + e_t',
     '\\text{Dividends}_{t} - \\text{Dividends}_{t-1} = a + b \\cdot \\text{Net Income}_{t} - c \\cdot \\text{Dividends}_{t-1} + e_{t}'),
    ('E(min(L, K)) = (1 - R) * p if K >= 1 - R',
     '\\mathbb{E}\\left[\\min\\left(L, K\\right)\\right] = (1 - R) \\cdot p \\quad \\text{if } K \\geq 1 - R'),
    ('X_k = sum(t=0..n-1, (x_t - bar(x)) * exp(-2 * pi * i * k * t / n))',
     'X_{k} = \\sum_{t=0}^{n - 1} (x_{t} - \\bar{x}) \\cdot \\exp\\left(-\\frac{2 \\cdot \\pi \\cdot i \\cdot k \\cdot t}{n}\\right)'),
    ('Mass Index = Sum(Single EMA / Double EMA, sum_window)',
     '\\text{Mass Index} = \\text{Sum}\\left(\\frac{\\text{Single EMA}}{\\text{Double EMA}}, \\texttt{sum\\_window}\\right)'),
    ('Gamma Exposure = Gamma * Open Interest * 100 * Price^2 * 0.01',
     '\\text{Gamma Exposure} = \\Gamma \\cdot \\text{Open Interest} \\cdot 100 \\cdot \\text{Price}^{2} \\cdot 0.01'),
    ('Angle = arctan(Slope) * 180 / pi',
     '\\text{Angle} = \\frac{\\arctan\\left(\\text{Slope}\\right) \\cdot 180}{\\pi}'),
    ('Seasonally Adjusted(t) = x(t) - Seasonal(t)',
     '\\text{Seasonally Adjusted}_{t} = x_{t} - \\text{Seasonal}_{t}'),
    ('Herfindahl Hirschman Index = sum(i=1..N, (w_i / sum(j=1..N, w_j))^2)',
     '\\text{Herfindahl Hirschman Index} = \\sum_{i=1}^{N} \\left(\\frac{w_{i}}{\\sum_{j=1}^{N} w_{j}}\\right)^{2}'),
    ('Annualized = (I(t) / I(t - 1))^12 - 1',
     '\\text{Annualized} = \\left(\\frac{I_{t}}{I_{t-1}}\\right)^{12} - 1'),
    ('ADXR = (ADX(t) + ADX(t - (`window` - 1))) / 2',
     '\\text{ADXR} = \\frac{\\text{ADX}_{t} + \\text{ADX}_{t-(\\texttt{window}-1)}}{2}'),
    ('Angle = arctan(Real / Imaginary) if abs(Imaginary) > 0.001',
     '\\text{Angle} = \\arctan\\left(\\frac{\\text{Real}}{\\text{Imaginary}}\\right) \\quad \\text{if } \\left\\lvert \\text{Imaginary}\\right\\rvert > 0.001'),
    # Lines outside the grammar fall back to the heuristics in docs.py.
    ("Cost of Debt = k_d = Risk Free Rate + Default Spread of the synthetic rating", None),
    ("Return = (P_1 - P_0) / P_0 \u2248 0.05", None),
    ("x = |y|", None),
    ("Return = Price / Price (t-1)", None),
]


def balanced(latex: str) -> bool:
    depth = 0
    for i, char in enumerate(latex):
        if char in "{}" and i > 0 and latex[i - 1] == "\\":
            continue  # \{ and \} are literal braces
        depth += {"{": 1, "}": -1}.get(char, 0)
        if depth < 0:
            return False
    return depth == 0


def check_latex(line: str, latex: str) -> None:
    assert balanced(latex), f"unbalanced braces: {line!r} -> {latex!r}"
    for leftover in (r"\operatorname{sum}", r"\operatorname{hat}", r"\operatorname{abs}", ".."):
        assert leftover not in latex, f"{leftover} left in {line!r} -> {latex!r}"


def formula_bullets(root: str):
    """Every bullet under a docstring paragraph that mentions a formula and ends in ':'."""
    for folder, _, files in os.walk(root):
        for name in sorted(files):
            if not name.endswith(".py"):
                continue
            path = os.path.join(folder, name)
            with open(path, encoding="utf-8") as f:
                tree = ast.parse(f.read())
            for node in ast.walk(tree):
                if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                doc = ast.get_docstring(node) or ""
                paragraphs = [[line.strip() for line in p.split("\n") if line.strip()]
                              for p in re.split(r"\n[ \t]*\n", doc)]
                paragraphs = [p for p in paragraphs if p]
                i = 0
                while i < len(paragraphs):
                    lines = paragraphs[i]
                    first = next((k for k, line in enumerate(lines) if line.startswith("- ")), len(lines))
                    intro = " ".join(lines[:first])
                    i += 1
                    if not (intro.endswith(":") and "formula" in intro.lower()):
                        continue
                    bullets, rest = [], lines[first:]
                    while True:
                        for line in rest:
                            if line.startswith("- "):
                                bullets.append(line[2:].strip())
                            elif bullets:
                                bullets[-1] += " " + line  # a wrapped bullet
                        if i < len(paragraphs) and paragraphs[i][0].startswith("- "):
                            rest = paragraphs[i]
                            i += 1
                        else:
                            break
                    for bullet in bullets:
                        yield path, node.name, bullet


def main() -> None:
    for line, expected in CASES:
        got = to_latex(line)
        assert got == expected, f"{line!r}\n  expected {expected!r}\n  got      {got!r}"
        if got is not None:
            check_latex(line, got)
    assert to_latex("- EMA = alpha * Close + (1 - alpha) * EMA(t-1).") == CASES[4][1]
    print(f"{len(CASES)} cases pass")

    source = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("FT_SOURCE")
    if not source:
        print("no FT_SOURCE given: skipping the sweep over every formula bullet")
        return
    total = passing = 0
    unique = set()
    for path, function, line in formula_bullets(source):
        total += 1
        if check_formula_line(line):
            continue
        passing += 1
        unique.add(line)
        latex = to_latex(line)  # must not raise
        assert latex is not None, f"{function}: {line!r} passes the grammar but did not render"
        check_latex(line, latex)
    print(f"{passing} / {total} formula bullets pass the grammar and render "
          f"({len(unique)} distinct lines)")


if __name__ == "__main__":
    main()
