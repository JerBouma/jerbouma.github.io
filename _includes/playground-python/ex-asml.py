# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ASML", "AMAT", "LRCX", "KLAC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
)

# [1] What each company earns on the capital it uses
roic = toolkit.ratios.get_return_on_invested_capital()

# [2] What is left of the revenue after the cost of goods
gross_margin = toolkit.ratios.get_gross_margin()

# [3] What the market pays for the EBITDA
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio()

# [4] What the market pays for the earnings
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()

# [5] The return of each year, with the S&P 500 as the benchmark
returns = toolkit.performance.get_returns(period="yearly")

# [6] The largest fall from a peak, inside each year
drawdown = toolkit.risk.get_maximum_drawdown(period="yearly")
