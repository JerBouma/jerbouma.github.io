# pip install financetoolkit
from financetoolkit import Toolkit

# Bonds, long Treasuries, gold, commodities, bills, energy shares,
# value shares and the dollar. The S&P 500 is added as the benchmark
toolkit = Toolkit(
    ["AGG", "TLT", "GLD", "DBC", "BIL", "XLE", "VTV", "UUP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-12-31",
    end_date="2023-12-31",
)

# [1] The return of each calendar year
returns = toolkit.performance.get_returns(period="yearly")

# [2] The largest fall from a peak, inside each year
drawdown = toolkit.risk.get_maximum_drawdown(
    period="yearly", within_period=True
)

# [3] How closely the monthly returns of 2022 move with shares
monthly_returns = toolkit.performance.get_returns(period="monthly")
correlation = monthly_returns.loc["2022"].corr()
