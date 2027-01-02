# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["DAL", "UAL", "RYA.IR", "LHA.DE", "AF.PA", "EZJ.L"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2019-12-01",
    end_date="2026-12-18",
)

# [1] How many years of EBITDA the debt takes
net_debt = toolkit.ratios.get_net_debt_to_ebitda_ratio()

# [2] What is left of the revenue as operating profit
operating_margin = toolkit.ratios.get_operating_margin()

# [3] What the market pays for the EBITDA, at the latest price
ev_to_ebitda = toolkit.ratios.get_ev_to_ebitda_ratio(show_daily=True)
latest = ev_to_ebitda.ffill().iloc[-1]

# [4] The return of every calendar year
returns = toolkit.performance.get_returns(period="yearly")

# [5] The largest fall from a peak inside 2020
drawdown = toolkit.risk.get_maximum_drawdown(
    period="yearly", within_period=True
)

# [6] The return since the end of 2019, from the daily prices
prices = toolkit.get_historical_data()["Adj Close"].ffill()
since_2019 = prices.iloc[-1] / prices.loc["2019-12-31"] - 1

# [7] The revenue and the operating income behind the margins
income = toolkit.get_income_statement()
