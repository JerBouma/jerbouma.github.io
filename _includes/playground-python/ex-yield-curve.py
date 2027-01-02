# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

economics = Economics(start_date="1976-01-01")

# [1] The 10-year yield minus the 3-month rate, month by month
spread = economics.get_yield_curve_slope(
    countries="United States", period="monthly"
)
inverted = spread[spread < 0].dropna()

# [2] The months in which the US was in a recession
recessions = economics.get_recession_indicator()

# [3] The S&P 500 over the same years
stocks = economics.get_shiller_stock_market_data()

# [5] The 10-year minus the 2-year yield, for today
fixed_income = FixedIncome(start_date="2020-01-01")
latest = fixed_income.get_yield_curve_spread(
    long_maturity="10y", short_maturity="2y", period="monthly"
)
