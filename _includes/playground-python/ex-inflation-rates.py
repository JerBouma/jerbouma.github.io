# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01")
countries = [
    "United States", "Euro Area", "United Kingdom",
    "Japan", "Switzerland", "Brazil",
]

# [2] What each central bank charges, month by month
policy_rate = economics.get_central_bank_policy_rate(
    countries=countries, period="monthly"
)

# [3] How fast prices rise, compared with a year earlier
inflation = economics.get_inflation_rate(
    countries=countries, period="monthly"
)

# [4] The same without energy and food
core_inflation = economics.get_inflation_rate(
    countries=countries, period="monthly", measure="core"
)

# What is left of the policy rate after inflation
real_rate = policy_rate - inflation
months_below_zero = (real_rate < 0).sum()
