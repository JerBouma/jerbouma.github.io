# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    "IWM",
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2000-05-26",
    end_date="2026-12-18",
)

# [1] The return of every calendar year, next to the S&P 500
returns = toolkit.performance.get_returns(period="yearly")

# [2] The growth a year over the whole period
growth = toolkit.performance.get_compound_growth_rate()

# [3] How much the prices moved
volatility = toolkit.risk.get_volatility(period="all")

# [4] The largest falls, with the date of each peak and low
drawdowns = toolkit.risk.get_drawdown_table(top=3)

# The years in which small companies did better
small_wins = (returns["IWM"] > returns["Benchmark"]).loc["2001":"2025"].sum()
