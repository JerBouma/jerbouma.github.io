# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA", "META", "TSLA"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-12-31",
    end_date="2026-12-18",
)

# [1] What each company earns on its capital and keeps as cash
roic = toolkit.ratios.get_return_on_invested_capital()
cash_margin = toolkit.ratios.get_free_cash_flow_margin()

# [2] What the market pays for the earnings, at the latest price
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio(
    show_daily=True
)
latest = price_to_earnings.iloc[-1]

# [3] How far each share fell in 2022
returns = toolkit.performance.get_returns(period="yearly")
returns_2022 = returns.loc["2022"]
