# pip install financedatabase
import financedatabase as fd

equities = fd.Equities()

countries = [
    "Netherlands", "Germany", "France", "Switzerland", "Italy",
    "Belgium", "Austria", "Spain", "Sweden", "Finland",
    "Denmark", "Norway", "Ireland", "United Kingdom",
]
filters = {
    "country": countries,
    "industry": "Semiconductors & Chip Equipment",
    "market_cap": ["Large Cap", "Mega Cap"],
}

# [1] On which exchanges are these companies listed?
exchanges = equities.show_options(selection="exchange", **filters)

# [2] Every listing, then only the ones on a European exchange
listings = equities.select(**filters)
european = ["AMS", "GER", "PAR", "MIL", "VIE", "EBS", "WSE"]
listings = listings[listings["exchange"].isin(european)]
