---
paths:
  - "**/*_model.py"
---
# Model files
- Functions take plain series or numbers, not a table with particular columns.
- Annualise daily returns with 252 trading days unless the function takes `periods`.
- Name the definition in the docstring, for example "trailing twelve months earnings".
