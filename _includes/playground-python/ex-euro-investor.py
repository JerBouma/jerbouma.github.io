# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    "SPY",
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
    currency="EUR",
    benchmark_ticker=None,
)

# [1] The part of each year's return that came from the dollar
currency = toolkit.performance.get_currency_contribution(period="yearly")

# [2] The return of each year, in euros
returns = toolkit.performance.get_returns(period="yearly")

# What one euro grew to
growth = (1 + returns["SPY"]).prod()

# [3] The dollars in one euro at the end of each year
euro = Toolkit(
    "EURUSD=X",
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2010-01-01",
    end_date="2025-12-31",
    benchmark_ticker=None,
)
exchange_rate = euro.get_historical_data(period="yearly")["Close"]
