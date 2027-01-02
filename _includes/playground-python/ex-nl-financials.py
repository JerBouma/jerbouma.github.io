# pip install financetoolkit
from financetoolkit import Discovery, Toolkit

discovery = Discovery()

# [1] Find the banks and insurers in the Finance Database
companies = discovery.get_stock_list(
    country="Netherlands",
    sector="Financials",
    market_cap_size=["Large Cap", "Mega Cap"],
    exchange="AMS",
    primary_only=True,
)

# The banks and insurers compared here
toolkit = Toolkit(
    ["INGA.AS", "ABN.AS", "AGN.AS", "NN.AS"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

# [2] What each company earns on its equity
return_on_equity = toolkit.ratios.get_return_on_equity()

# [3] What the market pays for that equity
price_to_book = toolkit.ratios.get_price_to_book_ratio()
