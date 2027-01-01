# pip install financetoolkit
from financetoolkit import Discovery

discovery = Discovery()

# [1] Which industry groups are there among these companies?
companies = discovery.get_stock_list(
    country="Netherlands",
    sector=["Information Technology", "Communication Services"],
    exchange="AMS",
)
industry_groups = companies["Industry Group"].unique()

# [2] The large ones, with what each company does
large_companies = discovery.get_stock_list(
    country="Netherlands",
    sector=["Information Technology", "Communication Services"],
    market_cap_size=["Large Cap", "Mega Cap"],
    exchange="AMS",
    show_columns=["Name", "Industry", "Market Cap Size"],
)
