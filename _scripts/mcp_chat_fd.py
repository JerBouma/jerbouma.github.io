"""Prepared answers of the Finance Database MCP server for the MCP chat demo.

    /root/.cache/website-tools/fdenv/bin/python -I _scripts/mcp_chat_fd.py [repo dir]

Runs every question below through the server's own tools, in-process (no model and no
network beyond the database download), and writes the questions, the tool calls and the
results to assets/data/mcp-chat-fd.json, with a chart per answer that counts all matches
by one column (market cap tier, country, sector, issuer or currency) and the same lookup in
Python with the Finance Toolkit. The chat (/playground)
plays them back when a typed question is close to one of them. Rerun it to refresh
the counts after a database update.

With --python only the Python code is written again, and the saved answers stay as they are.
"""
import asyncio
import datetime
import json
import sys
from pathlib import Path

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PythonLexer

from financedatabase.mcp_server.mcp_controller import _build_mcp_app

EQ = "symbol,name,industry,country,exchange,market_cap"
US = "NMS,NYQ,NGM,NCM,ASE,PCX,BTS"
US_ETF = "NMS,NYQ,NGM,NCM,PCX,BTS"

# question, tool, arguments, the answer's first sentence ({total} is the number of matches),
# keywords that help the matching, and the column whose values the chart counts over all
# matches (None for no chart)
QUESTIONS = [
    ("Which semiconductor companies are headquartered in Japan?", "equities",
     {"country": "Japan", "industry_group": "Semiconductors", "only_primary_listing": True, "show_columns": EQ},
     "The Finance Database lists {total} semiconductor companies headquartered in Japan, counting each company once at its home listing.", "chips chipmakers japanese tokyo", "market_cap"),
    ("Which banks are headquartered in Germany?", "equities",
     {"country": "Germany", "industry": "Banks", "only_primary_listing": True, "show_columns": EQ},
     "{total} German banks are in the database, each at its home listing.", "german bank banking lenders", "market_cap"),
    ("Which US companies are Mega Cap?", "equities",
     {"country": "United States", "market_cap": "Mega Cap", "only_primary_listing": True, "show_columns": "symbol,name,sector,industry,exchange", "limit": 50},
     "{total} companies headquartered in the United States are Mega Cap, worth $200 billion or more.", "largest biggest american companies stocks trillion", "sector"),
    ("Which Swiss and Danish pharmaceutical companies are Large or Mega Cap?", "equities",
     {"country": "Switzerland,Denmark", "industry": "Pharmaceuticals", "market_cap": "Large Cap,Mega Cap", "only_primary_listing": True, "show_columns": EQ},
     "{total} pharmaceutical companies from Switzerland and Denmark are Large or Mega Cap.", "pharma drug makers switzerland denmark novo roche novartis", "country"),
    ("Which oil and gas companies are headquartered in Norway?", "equities",
     {"country": "Norway", "industry_group": "Energy Production & Services", "only_primary_listing": True, "show_columns": EQ},
     "{total} Norwegian companies are in energy production and services, from oil and gas producers to the companies that serve them.", "oil gas energy norwegian equinor oslo", "industry"),
    ("Which luxury and apparel companies are headquartered in France?", "equities",
     {"country": "France", "industry": "Apparel & Luxury Goods", "only_primary_listing": True, "show_columns": EQ},
     "{total} French companies are classified under apparel and luxury goods.", "luxury fashion french lvmh hermes kering paris", "market_cap"),
    ("Which Indian software and IT services companies are Large Cap or bigger?", "equities",
     {"country": "India", "industry_group": "Software & IT Services", "market_cap": "Large Cap,Mega Cap", "only_primary_listing": True, "show_columns": EQ},
     "{total} Indian software and IT services companies are Large or Mega Cap.", "india it services outsourcing infosys tcs wipro", "market_cap"),
    ("Which Canadian mining companies are Large Cap or bigger?", "equities",
     {"country": "Canada", "industry": "Mining & Metals", "market_cap": "Large Cap,Mega Cap", "only_primary_listing": True, "show_columns": EQ},
     "{total} Canadian metals and mining companies are Large or Mega Cap.", "mining miners gold copper canada toronto", "market_cap"),
    ("Which airlines are listed in the United States?", "equities",
     {"industry": "Airlines", "exchange": US, "show_columns": EQ},
     "{total} airlines trade on the main US exchanges, including foreign carriers with a US listing.", "airline aviation flights carriers us", "country"),
    ("Which car makers are headquartered in Germany?", "equities",
     {"country": "Germany", "industry": "Automobiles", "only_primary_listing": True, "show_columns": EQ},
     "{total} German companies are classified as automobile makers.", "cars carmakers auto automotive volkswagen bmw mercedes porsche german", "market_cap"),
    ("Which electric utilities are headquartered in Spain?", "equities",
     {"country": "Spain", "industry": "Electric Utilities", "only_primary_listing": True, "show_columns": EQ},
     "{total} Spanish electric utilities are in the database.", "power electricity utility iberdrola endesa spanish madrid", None),
    ("Which REITs are headquartered in Singapore?", "equities",
     {"country": "Singapore", "industry_group": "REITs", "only_primary_listing": True, "show_columns": EQ},
     "{total} REITs are headquartered in Singapore.", "real estate investment trust property reit singapore", "market_cap"),
    ("Which Large Cap or bigger companies are headquartered in the Netherlands?", "equities",
     {"country": "Netherlands", "market_cap": "Large Cap,Mega Cap", "only_primary_listing": True, "show_columns": "symbol,name,sector,industry,exchange,market_cap"},
     "{total} Dutch companies are Large or Mega Cap.", "dutch netherlands holland amsterdam biggest largest companies", "sector"),
    ("Which banks are headquartered in Australia?", "equities",
     {"country": "Australia", "industry": "Banks", "only_primary_listing": True, "show_columns": EQ},
     "{total} Australian banks are in the database.", "australian bank banking sydney asx", "market_cap"),
    ("Which biotechnology companies on Nasdaq are Large Cap or bigger?", "equities",
     {"industry": "Biotechnology", "exchange": "NMS,NGM,NCM", "market_cap": "Large Cap,Mega Cap", "show_columns": EQ},
     "{total} biotechnology companies on Nasdaq are Large or Mega Cap.", "biotech biotechnology nasdaq vertex regeneron amgen gilead", "country"),
    ("Which aerospace and defense companies are headquartered in the United Kingdom?", "equities",
     {"country": "United Kingdom", "industry": "Aerospace & Defense", "only_primary_listing": True, "show_columns": EQ},
     "{total} British aerospace and defense companies are in the database.", "defence defense aerospace uk british bae rolls royce london", "market_cap"),
    ("Where does Nestlé trade?", "search_instruments", {"query": "Nestle"},
     "The search finds {total} instruments with Nestlé in the name. Nestlé S.A. trades at home as NESN.SW on the SIX Swiss Exchange, in francs, and in euros on several German exchanges; the others are separately listed subsidiaries such as Nestlé India.", "nestle switzerland listing listings exchanges where ticker", "country"),
    ("What is Toyota's ticker in Tokyo?", "equities", {"query": "Toyota Motor", "show_columns": "symbol,name,exchange,currency,country"},
     "Toyota Motor trades in Tokyo as 7203.T, in yen. The database has {total} listings for it, including TM on the New York Stock Exchange.", "toyota ticker symbol tokyo japan car", "country"),
    ("Which instrument has ISIN NL0010273215?", "search_instruments", {"query": "NL0010273215"},
     "ISIN NL0010273215 belongs to ASML Holding, with {total} listings in the database.", "isin identifier asml lookup ticker", "country"),
    ("Where does Samsung Electronics trade?", "search_instruments", {"query": "Samsung Electronics"},
     "The search finds {total} instruments for Samsung Electronics, including its Korean shares and its global depositary receipts.", "samsung korea korean listing listings ticker", "currency"),
    ("Which gold miner ETFs are listed in the United States?", "etfs", {"query": "Gold Miners", "exchange": US_ETF, "show_columns": "symbol,name,category,family,exchange"},
     "{total} ETFs with gold miners in their name trade on the main US exchanges, from GDX and GDXJ to leveraged versions such as NUGT and DUST.", "gold miners mining precious metals etf us gdx", "family"),
    ("Which emerging market ETFs does iShares list?", "etfs", {"family": "iShares", "category": "Emerging Markets", "show_columns": "symbol,name,category,currency,exchange"},
     "The database has {total} listings of iShares emerging market ETFs, counting each exchange a fund trades on separately.", "blackrock ishares emerging markets em etf", "currency"),
    ("Which ETFs does ARK Invest manage?", "etfs", {"family": "ARK ETF Trust", "show_columns": "symbol,name,category,exchange"},
     "ARK ETF Trust has {total} ETF listings in the database.", "ark cathie wood innovation arkk etf", "category"),
    ("Which bitcoin ETFs are there?", "etfs", {"query": "bitcoin", "show_columns": "symbol,name,family,currency,exchange"},
     "The database has {total} listings of ETFs and exchange-traded products with bitcoin in their name, counting each exchange separately.", "bitcoin btc crypto spot etf etp", "currency"),
    ("Which high yield bond ETFs trade in euros?", "etfs", {"category": "High Yield Bonds", "currency": "EUR", "show_columns": "symbol,name,family,exchange"},
     "{total} listings of high yield bond ETFs trade in euros, counting each exchange separately.", "junk bonds high yield euro europe ucits etf", "family"),
    ("Which semiconductor indices are there?", "indices", {"query": "semiconductor", "show_columns": "symbol,name,currency,exchange"},
     "{total} indices have semiconductor in their name, from the PHLX Semiconductor index (SOX) to regional chip indices.", "sox semiconductor chip index indices", "currency"),
    ("Which Nikkei indices are in the database?", "indices", {"query": "Nikkei", "show_columns": "symbol,name,currency,exchange"},
     "{total} indices carry the Nikkei name.", "nikkei 225 japan index indices tokyo", "currency"),
    ("Which volatility indices can I find?", "indices", {"query": "volatility", "show_columns": "symbol,name,currency,exchange"},
     "{total} indices have volatility in their name, such as the S&P 500 Low Volatility Index.", "vix volatility fear index indices", "currency"),
    ("Which currency pairs quote against the Swiss franc?", "currencies", {"quote_currency": "CHF", "show_columns": "symbol,name,base_currency,quote_currency"},
     "{total} currency pairs have the Swiss franc as their quote currency.", "chf swiss franc fx forex currency pairs", None),
    ("Which currency pairs have the Japanese yen as base currency?", "currencies", {"base_currency": "JPY", "show_columns": "symbol,name,base_currency,quote_currency"},
     "{total} pairs start from the Japanese yen.", "jpy yen japanese fx forex currency pairs", None),
    ("Which currency pairs have the euro as base currency?", "currencies", {"base_currency": "EUR", "show_columns": "symbol,name,base_currency,quote_currency"},
     "{total} pairs have the euro as their base currency, written as EUR followed by the other currency (EURUSD=X).", "eur euro fx forex currency pairs eurusd", None),
    ("Which Bitcoin trading pairs exist?", "cryptos", {"cryptocurrency": "BTC", "show_columns": "symbol,name,cryptocurrency,currency"},
     "Bitcoin is quoted in {total} currencies in the database.", "bitcoin btc crypto pairs quoted currencies", None),
    ("In which currencies is Ethereum quoted?", "cryptos", {"cryptocurrency": "ETH", "show_columns": "symbol,name,cryptocurrency,currency"},
     "Ethereum is quoted in {total} currencies.", "ethereum eth ether crypto pairs", None),
    ("Which cryptocurrencies are quoted in euros?", "cryptos", {"currency": "EUR", "show_columns": "symbol,name,cryptocurrency,currency"},
     "{total} cryptocurrencies have a euro pair.", "crypto coins tokens euro eur", None),
    ("Which industries are there in the Health Care sector?", "show_options",
     {"asset_class": "equities", "selection": "industry", "filters": {"sector": "Health Care"}},
     "The Health Care sector has {total} industries:", "health care healthcare industries categories classification options", None),
    ("Which sectors does the Finance Database use?", "show_options", {"asset_class": "equities", "selection": "sector"},
     "Equities are classified in {total} sectors:", "sectors classification categories list options", None),
    ("Which industry groups are there?", "show_options", {"asset_class": "equities", "selection": "industry_group"},
     "The {total} industry groups sit between the 11 sectors and the 75 industries:", "industry groups classification categories list options", None),
    ("Which ETF categories can I filter on?", "show_options", {"asset_class": "etfs", "selection": "category"},
     "ETFs are classified in {total} categories:", "etf categories classification options filter", None),
    ("On which exchanges do Japanese companies trade?", "show_options",
     {"asset_class": "equities", "selection": "exchange", "filters": {"country": "Japan"}},
     "Companies headquartered in Japan trade on {total} exchanges in the database:", "exchanges japan japanese venues listings", None),
    ("What can I search for in the Finance Database?", "search_categories", {},
     "The database covers five asset classes, each with its own filters:", "what search filters fields asset classes categories help", None),
]


BY_LABEL = {"market_cap": "market cap tier", "country": "country", "sector": "sector", "industry": "industry",
            "family": "issuer", "currency": "currency", "category": "category"}
TIERS = ["Mega Cap", "Large Cap", "Mid Cap", "Small Cap", "Micro Cap", "Nano Cap"]


async def count(mcp, tool, args, by, total):
    """Counts all matches (not only the first page) by one column."""
    counts = {}
    args = {k: v for k, v in args.items() if k not in ("show_columns", "limit")}
    if tool != "search_instruments":
        args["show_columns"] = by
    for offset in range(0, min(total, 5000), 200):
        result = await mcp.call_tool(tool, {**args, "limit": 200, "offset": offset})
        content = result[0] if isinstance(result, tuple) else result
        for row in json.loads(content[0].text)["rows"]:
            value = row.get(by) or "Not classified"
            counts[value] = counts.get(value, 0) + 1
    return counts


def chart(counts, by):
    """A bar chart of the counts: tiers from large to small, other columns the eight largest."""
    if by == "market_cap":
        names = [t for t in TIERS if t in counts] + sorted(set(counts) - set(TIERS))
        return {"type": "bar", "title": "Matches by market cap tier", "x": names, "format": "amount", "cards": False,
                "series": [{"name": "Matches", "data": [counts[n] for n in names]}]}
    ranked = sorted(counts.items(), key=lambda kv: -kv[1])
    if len(ranked) > 8:
        ranked = ranked[:7] + [("Other", sum(v for _, v in ranked[7:]))]
    return {"type": "hbar", "title": f"Matches by {BY_LABEL[by]}", "x": [k for k, _ in ranked], "format": "amount",
            "series": [{"name": "Matches", "data": [v for _, v in ranked]}]}


# the function of the Finance Toolkit's Discovery class, and its name for the asset class
LISTS = {
    "equities": ("get_stock_list", "stocks"),
    "etfs": ("get_etf_list", "etfs"),
    "indices": ("get_index_list", "indices"),
    "currencies": ("get_forex_list", "currencies"),
    "cryptos": ("get_crypto_list", "cryptocurrencies"),
}
# arguments and columns with another name in the Finance Toolkit
NAMES = {"only_primary_listing": "primary_only", "market_cap": "market_cap_size"}
# values the server finds from a part of the name, written out in full in Python
FULL = {"iShares": "BlackRock Asset Management"}


def call(method, positional, arguments):
    """One call, on one line when it fits and with an argument per line when it doesn't."""
    parts = [json.dumps(value, ensure_ascii=False) for value in positional]
    for name, value in arguments.items():
        if isinstance(value, str) and "," in value:
            value = value.split(",")
        value = FULL.get(value, value) if isinstance(value, str) else value
        parts.append(f"{NAMES.get(name, name)}={value if isinstance(value, bool) else json.dumps(value, ensure_ascii=False)}")
    line = f"discovery.{method}({', '.join(parts)})"
    return line if len(line) <= 66 else f"discovery.{method}(\n" + "".join(f"    {p},\n" for p in parts) + ")"


def source(tool, args):
    """The same lookup with the Finance Toolkit; None where it has no single call."""
    args = dict(args)
    columns = [c for c in args.pop("show_columns", "").split(",") if c and c != "symbol"]
    args.pop("limit", None)
    code = "# pip install financetoolkit\nfrom financetoolkit import Discovery\n\ndiscovery = Discovery()\n\n"
    if tool == "show_options":
        code += "# Every value of this column, with the number of instruments\n"
        code += "options = " + call(
            "get_instrument_categories", [LISTS[args["asset_class"]][1]],
            {"category": NAMES.get(args["selection"], args["selection"]), **args.get("filters", {})},
        )
    elif tool == "search_instruments":
        query = args["query"]
        isin = len(query) == 12 and query[:2].isalpha() and query[2:].isdigit()
        code += f"# Every listing with this {'ISIN' if isin else 'name'}\n"
        code += "matches = " + call("search_instruments", [query], {"limit": 50})
    elif tool in LISTS:
        query = args.pop("query", None)
        method, asset_class = LISTS[tool]
        shown = [NAMES.get(c, c).replace("_", " ").title() for c in columns]
        if query and not args:
            code += "# Every match on the name\n"
            code += "matches = " + call("search_instruments", [query], {"asset_class": asset_class, "limit": 200})
        else:
            code += "# Every match on these words\n" if query else "# Every match on these filters\n"
            code += "matches = " + call(method, [], {**({"description": query} if query else {}), **args})
            if shown:
                code += "\n\n# The columns shown here\nmatches[" + json.dumps(shown) + "]"
    else:
        return None
    return code + "\n"


def python(tool, args):
    """The code of source(), highlighted."""
    code = source(tool, args)
    return highlight(code, PythonLexer(), HtmlFormatter(nowrap=True)).strip() if code else None


async def main(out):
    mcp, _ = _build_mcp_app()
    entries = []
    failed = []
    charts = {}
    for i, (question, tool, args, lead, keywords, by) in enumerate(QUESTIONS):
        result = await mcp.call_tool(tool, args)
        content = result[0] if isinstance(result, tuple) else result
        text = content[0].text
        try:
            data = json.loads(text)
        except ValueError:
            data = None
        if tool == "search_categories" and data is None:
            data = {"md": text}
        if data is None:
            print(f"FAILED {question}: {content[0].text[:300]}")
            failed.append(question)
            continue
        entry = {"id": f"fd-{i + 1}", "q": question, "tool": tool, "args": args, "k": keywords}
        if code := python(tool, args):
            entry["py"] = code
        if "rows" in data:
            entry.update(total=data["total"], columns=data["columns"], rows=data["rows"][:15])
        elif "values" in data:
            entry.update(total=data["total"], values=data["values"])
        else:
            entry.update(total=5, md=data["md"])
        entry["lead"] = lead.format(total=f"{entry['total']:,}")
        if by and "rows" in data:
            counts = await count(mcp, tool, args, by, entry["total"])
            if len(counts) >= 2:
                entry["chart"] = entry["id"]
                entry["by"] = BY_LABEL[by]
                charts[entry["id"]] = chart(counts, by)
        entries.append(entry)
        print(f"{entry['id']} {tool} total={entry['total']}  {question}")
    if failed:
        sys.exit(f"{len(failed)} questions failed; nothing written")
    out.write_text(json.dumps({"asof": datetime.date.today().strftime("%-d %B %Y"), "answers": entries, "charts": charts}, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = Path(paths[0] if paths else ".") / "assets/data/mcp-chat-fd.json"
    if "--python" in sys.argv:
        saved = json.loads(target.read_text())
        for answer in saved["answers"]:
            if code := python(answer["tool"], answer["args"]):
                answer["py"] = code
        target.write_text(json.dumps(saved, ensure_ascii=False, separators=(",", ":")))
    else:
        asyncio.run(main(target))
