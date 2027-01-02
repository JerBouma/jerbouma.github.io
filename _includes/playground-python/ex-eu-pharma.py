# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

equities = fd.Equities()

countries = [
    "Netherlands", "Germany", "France", "Switzerland", "Italy",
    "Belgium", "Austria", "Spain", "Sweden", "Finland",
    "Denmark", "Norway", "Ireland", "United Kingdom",
]

# [1] Find the companies in the Finance Database
companies = equities.select(
    country=countries,
    industry_group="Pharma, Biotech & Life Sciences",
    market_cap=["Large Cap", "Mega Cap"],
    only_primary_listing=True,
)

# Seven of them have their main listing in Europe
toolkit = Toolkit(
    [
        "NOVO-B.CO", "ROG.SW", "NOVN.SW", "SAN.PA", "UCB.BR",
        "REC.MI", "GMAB.CO",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2023-01-01",
    end_date="2025-12-31",
)

# [2] How heavy the debt is, and how easily the interest is paid
net_debt = toolkit.ratios.get_net_debt_to_ebitda_ratio()
interest_cover = toolkit.ratios.get_ebitda_interest_coverage_ratio()

# [3] What each company earns on its capital
roic = toolkit.ratios.get_return_on_invested_capital()

# [4] What the market pays for it
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio()
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
