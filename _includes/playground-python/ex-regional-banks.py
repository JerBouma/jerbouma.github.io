# pip install financetoolkit
from financetoolkit import Toolkit

tickers = [
    "JPM", "BAC", "C", "WFC", "RF", "KEY",
    "ZION", "TFC", "FHN", "WAL", "KRE",
]
crisis = Toolkit(
    tickers,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2023-03-01",
    end_date="2023-05-31",
)

# [1] The prices during the crisis
prices = crisis.get_historical_data()["Adj Close"]

# [2] The largest fall from a peak
drawdown = crisis.risk.get_maximum_drawdown(period="all")

# [3] The prices since then, at the end of each month
toolkit = Toolkit(
    tickers,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
)
month_ends = toolkit.get_historical_data(period="monthly")["Close"]

# [4] What the market pays for the equity
price_to_book = toolkit.ratios.get_price_to_book_ratio()

# [5] What each bank earns on that equity
return_on_equity = toolkit.ratios.get_return_on_equity()
