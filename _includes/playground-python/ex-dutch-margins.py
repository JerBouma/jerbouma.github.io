# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

equities = fd.Equities()

# [1] Find the companies in the Finance Database
companies = equities.select(
    country="Netherlands",
    sector=["Information Technology", "Communication Services"],
    market_cap=["Large Cap", "Mega Cap"],
    exchange="AMS",
)
tickers = companies.index.to_list()

# [2] Hand the tickers to the Finance Toolkit for the margins
toolkit = Toolkit(
    tickers,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
)
operating_margin = toolkit.ratios.get_operating_margin()
