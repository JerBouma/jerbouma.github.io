# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    [
        "XLK", "XLU", "XLV", "XLI", "XLP", "XLC", "XLF", "XLY",
        "XLE", "XLB", "XLRE",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-06-19",
    end_date="2026-12-18",
)

# [1] The return of every calendar year, next to the S&P 500
returns = toolkit.performance.get_returns(period="yearly")

# [2] The yearly growth, and the return for each unit of risk
growth = toolkit.performance.get_compound_growth_rate()
sharpe_ratio = toolkit.performance.get_sharpe_ratio(
    period="all", annualize=True
)
sortino_ratio = toolkit.performance.get_sortino_ratio(
    period="all", annualize=True
)

# [3] How much the prices moved
volatility = toolkit.risk.get_volatility(period="all")

# [4] The largest fall from a peak
drawdown = toolkit.risk.get_maximum_drawdown(period="all")
