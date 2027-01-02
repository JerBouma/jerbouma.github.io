# pip install financetoolkit
from financetoolkit import Discovery

discovery = Discovery()

# [1] Every listing of the share with this ISIN
listings = discovery.search_instruments("US0378331005", limit=50)

# The exchanges and the currencies it trades in
listings.groupby("Exchange")["Currency"].unique()
