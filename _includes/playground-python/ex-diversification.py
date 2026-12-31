# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(
    ["NVDA", "MSFT", "JPM", "XOM", "JNJ"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2023-10-01",
    end_date="2026-10-02",
)

# [1] How closely the weekly returns move together
correlation = toolkit.performance.get_correlation_matrix(period="weekly")

# [2] The quarters: what each share did when the others fell
returns = toolkit.performance.get_returns(period="quarterly")

# [3] Three equally weighted portfolios, built from the same returns
tech = returns[["NVDA", "MSFT"]].mean(axis=1)
with_bank = returns[["NVDA", "MSFT", "JPM"]].mean(axis=1)
diversified = returns[["NVDA", "MSFT", "XOM", "JNJ"]].mean(axis=1)

worst_quarter = [tech.min(), with_bank.min(), diversified.min()]
