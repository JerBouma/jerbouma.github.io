# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "META", "ORCL", "AMGN", "HD", "V"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2015-01-01",
)

# [1] The profit and the number of shares, from the income statement
income = toolkit.get_income_statement()
profit = income.xs("Net Income", level=1)
shares = income.xs("Weighted Average Shares Diluted", level=1)

# [2] The profit per share, to split into the two parts
earnings_per_share = toolkit.ratios.get_earnings_per_share()

change_in_shares = shares["2025"] / shares["2015"] - 1
change_in_profit = profit["2025"] / profit["2015"] - 1
