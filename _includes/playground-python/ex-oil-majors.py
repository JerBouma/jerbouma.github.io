# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["XOM", "CVX", "SHEL", "TTE", "BP"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-01-01",
    end_date="2025-12-31",
)

# [1] The revenue that ends up as free cash, and the return on capital
cash_margin = toolkit.ratios.get_free_cash_flow_margin()
roic = toolkit.ratios.get_return_on_invested_capital()

# [2] How many years of EBITDA the debt takes
net_debt = toolkit.ratios.get_net_debt_to_ebitda_ratio()

# [3] What the market pays for the EBITDA
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio()

# The average cash margin over the full oil cycle
cash_margin.mean(axis=1)
