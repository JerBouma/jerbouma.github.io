# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

equities = fd.Equities()

# [1] Find the chipmakers in the Finance Database
companies = equities.select(
    country=["Taiwan", "South Korea"],
    industry_group="Semiconductors",
    market_cap=["Large Cap", "Mega Cap"],
    only_primary_listing=True,
)

# Seven of them: the large chipmakers, the memory makers and Hanmi
toolkit = Toolkit(
    [
        "2330.TW", "2454.TW", "2303.TW", "2408.TW", "3711.TW",
        "000660.KS", "042700.KS",
    ],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
    end_date="2025-12-31",
)

# [2] The operating profit, and what the capital earns
operating_margin = toolkit.ratios.get_operating_margin()
roic = toolkit.ratios.get_return_on_invested_capital()

# [3] What the market pays for it
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio()
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
