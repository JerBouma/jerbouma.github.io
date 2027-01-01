# pip install financetoolkit
from financetoolkit import Discovery

discovery = Discovery()

countries = [
    "Netherlands", "Germany", "France", "Switzerland", "Italy",
    "Belgium", "Austria", "Spain", "Sweden", "Finland",
    "Denmark", "Norway", "Ireland", "United Kingdom",
]
filters = {
    "country": countries,
    "industry": "Semiconductors & Chip Equipment",
    "market_cap_size": ["Large Cap", "Mega Cap"],
}

# [1] On which exchanges are these companies listed?
listings = discovery.get_stock_list(**filters)
exchanges = listings["Exchange"].unique()

# [2] Every listing, then only the ones on a European exchange
european = ["AMS", "GER", "PAR", "MIL", "VIE", "EBS", "WSE"]
listings = listings[listings["Exchange"].isin(european)]
