# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixed_income = FixedIncome(
    start_date="2022-01-01", end_date="2026-12-31"
)
economics = Economics(start_date="2019-01-01", end_date="2026-12-31")

# [1] What the bond market expects: the yield of every maturity
treasury_rates = fixed_income.get_treasury_rates()
spread = treasury_rates["10 Year"] - treasury_rates["2 Year"]

# [2] How fast prices rise
inflation = economics.get_inflation_rate(
    countries="United States", period="monthly"
)

# [3] What the central bank charges, and what is left after inflation
policy_rate = economics.get_central_bank_policy_rate(
    countries="United States", period="monthly"
)
real_rate = policy_rate - inflation

# [4] How many people are out of work
unemployment = economics.get_unemployment_rate(
    countries="United States", period="monthly"
)

# [5] How fast the economy grows, after inflation
growth = economics.get_gross_domestic_product_growth(
    countries="United States", year_over_year=True
)
