# pip install financedatabase
import financedatabase as fd

etfs = fd.ETFs()
us_exchanges = ["PCX", "NMS", "NGM", "NYQ", "BTS"]

# [1] Which kinds of bond ETFs does Vanguard have?
categories = etfs.show_options(
    selection="category",
    family="Vanguard Asset Management",
    category_group="Fixed Income",
    exchange=us_exchanges,
)

# [2] The ETFs themselves, counted by category
bond_etfs = etfs.select(
    family="Vanguard Asset Management",
    category_group="Fixed Income",
    exchange=us_exchanges,
)
bond_etfs["category"].value_counts()
