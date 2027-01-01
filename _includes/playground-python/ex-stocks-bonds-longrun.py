# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01")

# The data is free for non-commercial use: accept_licence confirms that

# [4] The return on US shares each year, after inflation
stocks = economics.get_long_run_asset_returns(
    asset_class="equity",
    countries="United States",
    real=True,
    accept_licence=True,
)

# [5] The same for US government bonds
bonds = economics.get_long_run_asset_returns(
    asset_class="bonds",
    countries="United States",
    real=True,
    accept_licence=True,
)

# How often shares won, over every stretch of 1, 5, 10 and 20 years
stocks, bonds = stocks["United States"], bonds["United States"]
for years in [1, 5, 10, 20]:
    stocks_total = (1 + stocks).rolling(years).apply(lambda x: x.prod())
    bonds_total = (1 + bonds).rolling(years).apply(lambda x: x.prod())
    wins = (stocks_total > bonds_total)[stocks_total.notna()]
    print(years, wins.sum(), "of", len(wins))
