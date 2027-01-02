# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["ASML", "AMAT", "LRCX", "KLAC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-12-31",
    end_date="2026-12-31",
)

# [1] What each company earns on the capital it uses
roic = toolkit.ratios.get_return_on_invested_capital()

# [2] What is left of the revenue after the cost of goods
gross_margin = toolkit.ratios.get_gross_margin()

# [3] What the market pays for the EBITDA, at the end of each year
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio(show_daily=True)
ev_to_ebitda = ev_to_ebitda.ffill().resample("Y").last()

# [4] What the market pays for the earnings, at the end of each year
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio(
    show_daily=True
)
price_to_earnings = price_to_earnings.ffill().resample("Y").last()

# [5] The return of each year, with the S&P 500 as the benchmark
prices = toolkit.get_historical_data()["Adj Close"]
returns = prices.resample("Y").last().pct_change()

# [6] The largest fall from a peak over the whole period
drawdown = (prices / prices.cummax() - 1).min()
