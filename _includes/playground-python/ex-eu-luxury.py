# pip install financetoolkit
from financetoolkit import Discovery, Toolkit

discovery = Discovery()

# [1] Find the luxury companies in the Finance Database
companies = discovery.get_stock_list(
    country=["France", "Italy", "Switzerland", "Germany", "United Kingdom"],
    industry="Apparel & Luxury Goods",
    market_cap_size=["Large Cap", "Mega Cap"],
    primary_only=True,
)

# Six of them have their main listing in Europe
toolkit = Toolkit(
    ["RMS.PA", "MC.PA", "KER.PA", "MONC.MI", "CFR.SW", "UHR.SW"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-01",
)

# [2] The margins, and what the capital earns
gross_margin = toolkit.ratios.get_gross_margin()
operating_margin = toolkit.ratios.get_operating_margin()
roic = toolkit.ratios.get_return_on_invested_capital()

# [3] What the market pays for it
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio()
price_to_earnings = toolkit.ratios.get_price_to_earnings_ratio()
