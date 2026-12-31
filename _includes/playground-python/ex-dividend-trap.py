# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["VZ", "T", "MO", "KO", "PG", "JNJ", "XOM", "CVX"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2026-12-18",
)

# [1] The dividend for each dollar invested, and the free cash it takes
dividend_yield = toolkit.ratios.get_dividend_yield()
payout = toolkit.ratios.get_free_cash_flow_payout_ratio()

# [2] How many years of EBITDA the debt takes
net_debt = toolkit.ratios.get_net_debt_to_ebitda_ratio()

# [3] The cash flows behind the payout ratio
cash_flow = toolkit.get_cash_flow_statement()

# [4] The daily prices, with the dividends in the adjusted close
prices = toolkit.get_historical_data()["Adj Close"]

# [5] The return a year over one, three and five years
returns = toolkit.performance.get_trailing_returns()
