# pip install financetoolkit
from financetoolkit import Discovery

discovery = Discovery()
us_exchanges = ["PCX", "NMS", "NGM", "NYQ", "BTS"]

# [1] Which kinds of bond ETFs does Vanguard have?
bond_etfs = discovery.get_etf_list(
    family="Vanguard Asset Management",
    category_group="Fixed Income",
    exchange=us_exchanges,
)
categories = bond_etfs["Category"].unique()

# [2] The ETFs themselves, counted by category
bond_etfs["Category"].value_counts()
