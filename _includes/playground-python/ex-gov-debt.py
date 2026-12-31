# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="2007-01-01")
countries = [
    "Japan", "Italy", "United States", "France",
    "United Kingdom", "Germany", "Netherlands",
]

# [1] The debt against the size of the economy
debt = economics.get_government_debt_to_gdp_ratio(countries=countries)
change = debt.loc["2024"] - debt.loc["2007"]

# [2] What each government pays to borrow for ten years
fixed_income = FixedIncome(start_date="2026-01-01")
bond_yield = fixed_income.get_government_bond_yield(period="monthly")
bond_yield = bond_yield[countries]

# [3] The same for euro area countries, from the curve of the ECB
bond_curve = fixed_income.get_government_bond_yield_curve(
    countries=["Italy", "Netherlands", "France"], period="monthly"
)

# [4] The part of the revenue that goes to interest
interest = economics.get_government_interest_expenditure_to_revenue_ratio(
    countries=countries
)
