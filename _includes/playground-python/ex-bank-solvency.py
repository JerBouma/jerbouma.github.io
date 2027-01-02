# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    [
        "UCG.MI", "HSBA.L", "SAN.MC", "DBK.DE", "BARC.L", "INGA.AS",
        "BNP.PA", "GLE.PA",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2026-12-31",
)

# [1] Total assets for every unit of equity: lower is more solid
equity_multiplier = toolkit.ratios.get_equity_multiplier()

# [2] What each bank earns on its equity
return_on_equity = toolkit.ratios.get_return_on_equity()

# [3] What the market pays for the equity, at the end of each year
price_to_book = toolkit.ratios.get_price_to_book_ratio(show_daily=True)
price_to_book = price_to_book.ffill().resample("Y").last()
