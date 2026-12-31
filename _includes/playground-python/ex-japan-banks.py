# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

equities = fd.Equities()

# [1] Find the banks in the Finance Database
banks = equities.select(
    country="Japan",
    industry="Banks",
    market_cap=["Large Cap", "Mega Cap"],
    only_primary_listing=True,
)
tickers = banks.index.to_list()

toolkit = Toolkit(
    tickers,
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
)

# [2] What each bank earns on its equity
return_on_equity = toolkit.ratios.get_return_on_equity()

# [3] What the market pays for that equity
price_to_book = toolkit.ratios.get_price_to_book_ratio()
