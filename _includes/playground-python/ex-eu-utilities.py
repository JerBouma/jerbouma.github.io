# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

equities = fd.Equities()

countries = [
    "Netherlands", "Germany", "France", "Switzerland", "Italy",
    "Belgium", "Austria", "Spain", "Sweden", "Finland",
    "Denmark", "Norway", "Ireland", "United Kingdom",
    "Portugal", "Greece", "Poland",
]

# [1] Find the utilities in the Finance Database
companies = equities.select(
    country=countries,
    sector="Utilities",
    market_cap=["Large Cap", "Mega Cap"],
    only_primary_listing=True,
)

# Eight of them, from the largest home markets
toolkit = Toolkit(
    [
        "EOAN.DE", "RWE.DE", "ENGI.PA", "ENEL.MI", "IBE.MC",
        "ORSTED.CO", "FORTUM.HE", "SSE.L",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2022-01-01",
    end_date="2025-12-31",
)

# [2] How many years of EBITDA the debt takes
net_debt = toolkit.ratios.get_net_debt_to_ebitda_ratio()

# [3] How many times the profit covers the interest
interest_cover = toolkit.ratios.get_interest_coverage_ratio()

# [4] The part of the profit that goes to shareholders
payout = toolkit.ratios.get_dividend_payout_ratio()

# [5] The dividend against the share price
dividend_yield = toolkit.ratios.get_dividend_yield()
