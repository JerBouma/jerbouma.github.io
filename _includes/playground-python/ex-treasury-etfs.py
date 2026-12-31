# pip install financetoolkit financedatabase
import financedatabase as fd
from financetoolkit import Toolkit

etfs = fd.ETFs()

# [1] Find the funds in the Finance Database
treasury_etfs = etfs.select(
    family="Vanguard Asset Management",
    category="Treasury Bonds",
    exchange=["NMS", "NGM", "NYQ", "PCX", "BTS"],
)

# Four of them have prices for the full five years
toolkit = Toolkit(
    ["VGSH", "VGIT", "VGLT", "EDV"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

# [2] What each fund returned in every calendar year
returns = toolkit.performance.get_returns(period="yearly")

# [3] The largest fall from a peak over the five years
drawdown = toolkit.risk.get_maximum_drawdown()
