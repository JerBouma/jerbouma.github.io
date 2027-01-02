"""Prepared answers from the Finance Database for the playground (/playground).

    /root/.cache/website-tools/ftenv/bin/python _scripts/mcp_chat_fd.py [repo dir]

Runs every question below with the Discovery module of the Finance Toolkit, which the discovery
tool of its MCP server calls too, and writes the questions, the tool calls and the results to
assets/data/mcp-chat-fd.json, with a chart per answer that counts all matches by one column
(size, country, sector, issuer or currency) and the same lookup in Python. The playground plays
them back when a typed question is close to one of them. Rerun it to refresh the counts after
a database update. Nothing but the database is downloaded and no API key is needed.
"""
import datetime
import json
import sys
from pathlib import Path

from financetoolkit import Discovery
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

# question, method, arguments, the columns shown (empty for all), the answer's first sentence
# ({total} is the number of matches), keywords that help the matching, and the column whose
# values the chart counts over all matches (None for no chart)
QUESTIONS = [
    ("Which semiconductor companies are headquartered in Japan?", "get_stock_list",
     {"country": "Japan", "industry_group": "Semiconductors", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "The Finance Database lists {total} semiconductor companies headquartered in Japan, counting each company once at its home listing.", "chips chipmakers japanese tokyo", "Market Cap Size"),
    ("Which banks are headquartered in Germany?", "get_stock_list",
     {"country": "Germany", "industry": "Banks", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} German banks are in the database, each at its home listing.", "german bank banking lenders", "Market Cap Size"),
    ("Which US companies are Mega Cap?", "get_stock_list",
     {"country": "United States", "market_cap_size": "Mega Cap", "primary_only": True}, ["Name", "Sector", "Industry", "Exchange"],
     "{total} companies headquartered in the United States are Mega Cap, worth $200 billion or more.", "largest biggest american companies stocks trillion", "Sector"),
    ("Which Swiss and Danish pharmaceutical companies are Large or Mega Cap?", "get_stock_list",
     {"country": ["Switzerland", "Denmark"], "industry": "Pharmaceuticals", "market_cap_size": ["Large Cap", "Mega Cap"], "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} pharmaceutical companies from Switzerland and Denmark are Large or Mega Cap.", "pharma drug makers switzerland denmark novo roche novartis", "Country"),
    ("Which oil and gas companies are headquartered in Norway?", "get_stock_list",
     {"country": "Norway", "industry_group": "Energy Production & Services", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} Norwegian companies are in energy production and services, from oil and gas producers to the companies that serve them.", "oil gas energy norwegian equinor oslo", "Industry"),
    ("Which luxury and apparel companies are headquartered in France?", "get_stock_list",
     {"country": "France", "industry": "Apparel & Luxury Goods", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} French companies are classified under apparel and luxury goods.", "luxury fashion french lvmh hermes kering paris", "Market Cap Size"),
    ("Which Indian software and IT services companies are Large Cap or bigger?", "get_stock_list",
     {"country": "India", "industry_group": "Software & IT Services", "market_cap_size": ["Large Cap", "Mega Cap"], "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} Indian software and IT services companies are Large or Mega Cap.", "india it services outsourcing infosys tcs wipro", "Market Cap Size"),
    ("Which Canadian mining companies are Large Cap or bigger?", "get_stock_list",
     {"country": "Canada", "industry": "Mining & Metals", "market_cap_size": ["Large Cap", "Mega Cap"], "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} Canadian metals and mining companies are Large or Mega Cap.", "mining miners gold copper canada toronto", "Market Cap Size"),
    ("Which airlines are listed in the United States?", "get_stock_list",
     {"industry": "Airlines", "exchange": ["NMS", "NYQ", "NGM", "NCM", "ASE", "PCX", "BTS"]}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} airlines trade on the main US exchanges, including foreign carriers with a US listing.", "airline aviation flights carriers us", "Country"),
    ("Which car makers are headquartered in Germany?", "get_stock_list",
     {"country": "Germany", "industry": "Automobiles", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} German companies are classified as automobile makers.", "cars carmakers auto automotive volkswagen bmw mercedes porsche german", "Market Cap Size"),
    ("Which electric utilities are headquartered in Spain?", "get_stock_list",
     {"country": "Spain", "industry": "Electric Utilities", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} Spanish electric utilities are in the database.", "power electricity utility iberdrola endesa spanish madrid", None),
    ("Which REITs are headquartered in Singapore?", "get_stock_list",
     {"country": "Singapore", "industry_group": "REITs", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} REITs are headquartered in Singapore.", "real estate investment trust property reit singapore", "Market Cap Size"),
    ("Which Large Cap or bigger companies are headquartered in the Netherlands?", "get_stock_list",
     {"country": "Netherlands", "market_cap_size": ["Large Cap", "Mega Cap"], "primary_only": True}, ["Name", "Sector", "Industry", "Exchange", "Market Cap Size"],
     "{total} Dutch companies are Large or Mega Cap.", "dutch netherlands holland amsterdam biggest largest companies", "Sector"),
    ("Which banks are headquartered in Australia?", "get_stock_list",
     {"country": "Australia", "industry": "Banks", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} Australian banks are in the database.", "australian bank banking sydney asx", "Market Cap Size"),
    ("Which biotechnology companies on Nasdaq are Large Cap or bigger?", "get_stock_list",
     {"industry": "Biotechnology", "exchange": ["NMS", "NGM", "NCM"], "market_cap_size": ["Large Cap", "Mega Cap"]}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} biotechnology companies on Nasdaq are Large or Mega Cap.", "biotech biotechnology nasdaq vertex regeneron amgen gilead", "Country"),
    ("Which aerospace and defense companies are headquartered in the United Kingdom?", "get_stock_list",
     {"country": "United Kingdom", "industry": "Aerospace & Defense", "primary_only": True}, ["Name", "Industry", "Country", "Exchange", "Market Cap Size"],
     "{total} British aerospace and defense companies are in the database.", "defence defense aerospace uk british bae rolls royce london", "Market Cap Size"),
    ("Where does Nestlé trade?", "search_instruments",
     {"query": "Nestle", "limit": 200}, [],
     "The search finds {total} instruments with Nestlé in the name. Nestlé S.A. trades at home as NESN.SW on the SIX Swiss Exchange, in francs, and in euros on several German exchanges; the others are separately listed subsidiaries such as Nestlé India.", "nestle switzerland listing listings exchanges where ticker", "Exchange"),
    ("What is Toyota's ticker in Tokyo?", "search_instruments",
     {"query": "Toyota Motor", "asset_class": "stocks", "limit": 200}, [],
     "Toyota Motor trades in Tokyo as 7203.T, in yen. The database has {total} listings for it, including TM on the New York Stock Exchange.", "toyota ticker symbol tokyo japan car", "Exchange"),
    ("Which instrument has ISIN NL0010273215?", "search_instruments",
     {"query": "NL0010273215", "limit": 200}, [],
     "ISIN NL0010273215 belongs to ASML Holding, with {total} listings in the database.", "isin identifier asml lookup ticker", "Exchange"),
    ("Where does Samsung Electronics trade?", "search_instruments",
     {"query": "Samsung Electronics", "limit": 200}, [],
     "The search finds {total} instruments for Samsung Electronics, including its Korean shares and its global depositary receipts.", "samsung korea korean listing listings ticker", "Currency"),
    ("Which gold miner ETFs are listed in the United States?", "get_etf_list",
     {"description": "Gold Miners", "exchange": ["NMS", "NYQ", "NGM", "NCM", "PCX", "BTS"]}, ["Name", "Category", "Family", "Exchange"],
     "{total} ETFs with gold miners in their name trade on the main US exchanges, from GDX and GDXJ to leveraged versions such as NUGT and DUST.", "gold miners mining precious metals etf us gdx", "Family"),
    ("Which emerging market ETFs does iShares list?", "get_etf_list",
     {"family": "BlackRock Asset Management", "category": "Emerging Markets"}, ["Name", "Category", "Currency", "Exchange"],
     "The database has {total} listings of iShares emerging market ETFs, counting each exchange a fund trades on separately.", "blackrock ishares emerging markets em etf", "Currency"),
    ("Which ETFs does ARK Invest manage?", "get_etf_list",
     {"family": "ARK ETF Trust"}, ["Name", "Category", "Exchange"],
     "ARK ETF Trust has {total} ETF listings in the database.", "ark cathie wood innovation arkk etf", "Category"),
    ("Which bitcoin ETFs are there?", "search_instruments",
     {"query": "bitcoin", "asset_class": "etfs", "limit": 200}, [],
     "The database has {total} listings of ETFs and exchange-traded products with bitcoin in their name, counting each exchange separately.", "bitcoin btc crypto spot etf etp", "Currency"),
    ("Which high yield bond ETFs trade in euros?", "get_etf_list",
     {"category": "High Yield Bonds", "currency": "EUR"}, ["Name", "Family", "Exchange"],
     "{total} listings of high yield bond ETFs trade in euros, counting each exchange separately.", "junk bonds high yield euro europe ucits etf", "Family"),
    ("Which semiconductor indices are there?", "search_instruments",
     {"query": "semiconductor", "asset_class": "indices", "limit": 200}, [],
     "{total} indices have semiconductor in their name, from the PHLX Semiconductor index (SOX) to regional chip indices.", "sox semiconductor chip index indices", "Currency"),
    ("Which Nikkei indices are in the database?", "search_instruments",
     {"query": "Nikkei", "asset_class": "indices", "limit": 200}, [],
     "{total} indices carry the Nikkei name.", "nikkei 225 japan index indices tokyo", "Currency"),
    ("Which volatility indices can I find?", "search_instruments",
     {"query": "volatility", "asset_class": "indices", "limit": 200}, [],
     "{total} indices have volatility in their name, such as the S&P 500 Low Volatility Index.", "vix volatility fear index indices", "Currency"),
    ("Which currency pairs quote against the Swiss franc?", "get_forex_list",
     {"quote_currency": "CHF"}, ["Name", "Base Currency", "Quote Currency"],
     "{total} currency pairs have the Swiss franc as their quote currency.", "chf swiss franc fx forex currency pairs", None),
    ("Which currency pairs have the Japanese yen as base currency?", "get_forex_list",
     {"base_currency": "JPY"}, ["Name", "Base Currency", "Quote Currency"],
     "{total} pairs start from the Japanese yen.", "jpy yen japanese fx forex currency pairs", None),
    ("Which currency pairs have the euro as base currency?", "get_forex_list",
     {"base_currency": "EUR"}, ["Name", "Base Currency", "Quote Currency"],
     "{total} pairs have the euro as their base currency, written as EUR followed by the other currency (EURUSD=X).", "eur euro fx forex currency pairs eurusd", None),
    ("Which Bitcoin trading pairs exist?", "get_crypto_list",
     {"cryptocurrency": "BTC"}, ["Name", "Cryptocurrency", "Currency"],
     "Bitcoin is quoted in {total} currencies in the database.", "bitcoin btc crypto pairs quoted currencies", None),
    ("In which currencies is Ethereum quoted?", "get_crypto_list",
     {"cryptocurrency": "ETH"}, ["Name", "Cryptocurrency", "Currency"],
     "Ethereum is quoted in {total} currencies.", "ethereum eth ether crypto pairs", None),
    ("Which cryptocurrencies are quoted in euros?", "get_crypto_list",
     {"currency": "EUR"}, ["Name", "Cryptocurrency", "Currency"],
     "{total} cryptocurrencies have a euro pair.", "crypto coins tokens euro eur", None),
    ("Which industries are there in the Health Care sector?", "get_instrument_categories",
     {"asset_class": "stocks", "category": "industry", "sector": "Health Care"}, [],
     "The Health Care sector has {total} industries:", "health care healthcare industries categories classification options", None),
    ("Which sectors does the Finance Database use?", "get_instrument_categories",
     {"asset_class": "stocks", "category": "sector"}, [],
     "Equities are classified in {total} sectors:", "sectors classification categories list options", None),
    ("Which industry groups are there?", "get_instrument_categories",
     {"asset_class": "stocks", "category": "industry_group"}, [],
     "The {total} industry groups sit between the 11 sectors and the 75 industries:", "industry groups classification categories list options", None),
    ("Which ETF categories can I filter on?", "get_instrument_categories",
     {"asset_class": "etfs", "category": "category"}, [],
     "ETFs are classified in {total} categories:", "etf categories classification options filter", None),
    ("On which exchanges do Japanese companies trade?", "get_instrument_categories",
     {"asset_class": "stocks", "category": "exchange", "country": "Japan"}, [],
     "Companies headquartered in Japan trade on {total} exchanges in the database:", "exchanges japan japanese venues listings", None),
]

BY_LABEL = {"Market Cap Size": "size", "Family": "issuer"}
SIZES = ["Mega Cap", "Large Cap", "Mid Cap", "Small Cap", "Micro Cap", "Nano Cap"]


def chart(counts, by):
    """A bar chart of the counts: sizes from large to small, other columns the eight largest."""
    if by == "Market Cap Size":
        names = [t for t in SIZES if t in counts] + sorted(set(counts) - set(SIZES))
        return {"type": "bar", "title": "Matches by size", "x": names, "format": "amount", "cards": False,
                "series": [{"name": "Matches", "data": [counts[n] for n in names]}]}
    ranked = sorted(counts.items(), key=lambda kv: -kv[1])
    if len(ranked) > 8:
        ranked = ranked[:7] + [("Other", sum(v for _, v in ranked[7:]))]
    return {"type": "hbar", "title": f"Matches by {BY_LABEL.get(by, by.lower())}", "x": [k for k, _ in ranked],
            "format": "amount", "series": [{"name": "Matches", "data": [v for _, v in ranked]}]}


def source(method, args, columns):
    """The lookup in Python: a call on one line when it fits, else an argument per line."""
    args = dict(args)
    isin = str(args.get("query", "")).startswith("NL00")
    about, name = ("# Every value of this column, with the number of instruments", "options") if method == "get_instrument_categories" else (
        "# Every listing with this ISIN" if isin else "# Every match on the name" if "query" in args else
        "# Every match on these words" if "description" in args else "# Every match on these filters", "matches")
    parts = [json.dumps(args.pop(key), ensure_ascii=False) for key in ("query", "asset_class") if key in args and not (key == "asset_class" and "query" not in args and method != "get_instrument_categories")][:1]
    parts += [f"{k}={v if isinstance(v, bool) else json.dumps(v, ensure_ascii=False)}" for k, v in args.items()]
    line = f"{name} = discovery.{method}({', '.join(parts)})"
    if len(line) > 76:
        line = f"{name} = discovery.{method}(\n" + "".join(f"    {p},\n" for p in parts) + ")"
    code = f"# pip install financetoolkit\nfrom financetoolkit import Discovery\n\ndiscovery = Discovery()\n\n{about}\n{line}"
    return code + ("\n\n# The columns shown here\nmatches[" + json.dumps(columns) + "]" if columns and name == "matches" else "") + "\n"


def main(out):
    discovery = Discovery()
    entries, charts = [], {}
    for i, (question, method, args, columns, lead, keywords, by) in enumerate(QUESTIONS):
        result = getattr(discovery, method)(**args)
        if result is None or result.empty:
            sys.exit(f"No result, nothing written: {question}")
        entry = {"id": f"fd-{i + 1}", "q": question, "i": method, "k": keywords, "total": len(result),
                 "args": {k: ",".join(v) if isinstance(v, list) else v for k, v in args.items() if k != "limit"}}
        if method == "get_instrument_categories":
            entry["values"] = [str(v) for v in result.index]
        else:
            table = (result[columns] if columns else result).head(15).reset_index()
            entry["columns"] = [str(c) for c in table.columns]
            entry["rows"] = [[None if v != v or v is None else v for v in row] for row in table.values.tolist()]
        if columns:
            entry["args"]["show_columns"] = ",".join(columns)
        entry["lead"] = lead.format(total=f"{len(result):,}")
        entry["py"] = highlight(source(method, args, columns), PythonLexer(), HtmlFormatter(nowrap=True)).strip()
        if by:
            counts = result[by].fillna("Not classified").replace("", "Not classified").value_counts().to_dict()
            if len(counts) >= 2:
                entry["by"] = BY_LABEL.get(by, by.lower())
                charts[entry["id"]] = chart(counts, by)
        entries.append(entry)
        print(f"{entry['id']} {method} total={entry['total']}  {question}")
    asof = datetime.date.today()
    out.write_text(json.dumps({"asof": f"{asof.day} {asof:%B %Y}", "answers": entries, "charts": charts}, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else ".") / "assets/data/mcp-chat-fd.json")
