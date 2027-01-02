# pip install financedatabase
import financedatabase as fd

equities = fd.Equities()

# [1] Which industry groups are there among these companies?
industry_groups = equities.show_options(
    selection="industry_group",
    country="Netherlands",
    sector=["Information Technology", "Communication Services"],
    exchange="AMS",
)

# [2] The large ones, with what each company does
companies = equities.select(
    country="Netherlands",
    sector=["Information Technology", "Communication Services"],
    market_cap=["Large Cap", "Mega Cap"],
    exchange="AMS",
)
companies[["name", "industry", "market_cap"]]
