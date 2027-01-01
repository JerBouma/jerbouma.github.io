# pip install financedatabase
import financedatabase as fd

equities = fd.Equities()

# [1] Every listing of the share with this ISIN
listings = equities.search(isin="US0378331005")

# The exchanges and the currencies it trades in
listings.groupby("exchange")["currency"].unique()
