# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    [
        "UCG.MI", "HSBA.L", "SAN.MC", "DBK.DE", "BARC.L", "INGA.AS",
        "BNP.PA", "GLE.PA",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# [1] Total assets for every unit of equity: lower is more solid
equity_multiplier = toolkit.ratios.get_equity_multiplier()

# [2] The debt against the equity, and the income that has to pay for it
debt_to_equity = toolkit.ratios.get_debt_to_equity_ratio()
debt_coverage = toolkit.ratios.get_debt_service_coverage_ratio()

# [3] What each bank earns on its equity
return_on_equity = toolkit.ratios.get_return_on_equity()

# [4] What the market pays for the equity
price_to_book = toolkit.ratios.get_price_to_book_ratio()

# [5] The balance sheets behind the ratios
balance_sheet = toolkit.get_balance_sheet_statement()
