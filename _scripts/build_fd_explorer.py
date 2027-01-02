"""Write the data of the Finance Database explorer (/projects/financedatabase/explorer).

One JSON file per asset class with the columns the explorer filters and shows.
Columns with few distinct values (sector, country, exchange, ...) are stored as
an index into a sorted list of values, which keeps the equities file under 2 MB
gzipped. The rows come from the files in the compression folder of the
FinanceDatabase repository, which the Finance Toolkit reads as well, so the
explorer and the Python code it shows give the same selection.

Runs in the deploy (.github/workflows/build-github-pages.yml) after the Jekyll
build, so the explorer is as current as the database on every daily rebuild:

    python _scripts/build_fd_explorer.py _site/assets/data/financedatabase
"""

import bz2
import csv
import io
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/JerBouma/FinanceDatabase/main/compression/{}.bz2"

# asset class -> columns; the first two are always symbol and name
CLASSES = {
    "equities": ["symbol", "name", "isin", "country", "sector", "industry_group",
                 "industry", "market_cap", "market", "exchange", "currency"],
    "etfs": ["symbol", "name", "isin", "category_group", "category", "family",
             "exchange", "currency"],
    "indices": ["symbol", "name", "category_group", "category", "exchange", "currency"],
    "currencies": ["symbol", "name", "base_currency", "quote_currency", "exchange"],
    "cryptos": ["symbol", "name", "cryptocurrency", "currency", "exchange"],
}
LISTINGS = {"equities": "equities_listings", "etfs": "etfs_listings"}
FREE_TEXT = {"symbol", "name", "isin"}
CAP_ORDER = ["Mega Cap", "Large Cap", "Mid Cap", "Small Cap", "Micro Cap", "Nano Cap"]


def read(name: str) -> list[dict]:
    """The rows of one compressed file, every value as text (the ticker NA is a symbol)."""
    request = urllib.request.Request(SOURCE.format(name), headers={"User-Agent": "jerbouma.github.io deploy"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                text = bz2.decompress(response.read()).decode("utf-8")
            return list(csv.DictReader(io.StringIO(text, newline="")))
        except OSError:
            if attempt == 2:
                raise
            time.sleep(5)
    return []


def build(name: str, columns: list[str]) -> dict:
    rows = [
        {c: r[c] or None for c in columns}
        for r in read(name)
        if r.get("delisted") != "True"
    ]
    primary = None
    if name in LISTINGS:
        primary = {r["symbol"] for r in read(LISTINGS[name]) if r["primary_listing"] == "True"}

    if name == "equities":  # the order of the MCP server: primary listings, then by size
        rank = {cap: i for i, cap in enumerate(CAP_ORDER)}
        rows.sort(key=lambda r: (r["symbol"] not in primary, rank.get(r["market_cap"], 9), r["symbol"]))
    elif primary is not None:
        rows.sort(key=lambda r: (r["symbol"] not in primary, r["symbol"]))
    else:
        rows.sort(key=lambda r: r["symbol"])

    values = {c: sorted({r[c] for r in rows if r[c] is not None}) for c in columns if c not in FREE_TEXT}
    if "market_cap" in values:
        values["market_cap"] = [c for c in CAP_ORDER if c in values["market_cap"]]
    index = {c: {v: i for i, v in enumerate(vals)} for c, vals in values.items()}

    data = []
    for r in rows:
        row = [(index[c][r[c]] if r[c] is not None else -1) if c in index else (r[c] or "") for c in columns]
        if primary is not None:
            row.append(1 if r["symbol"] in primary else 0)
        data.append(row)
    return {"columns": columns, "values": values, "primary": primary is not None, "rows": data}


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    counts, values = {}, {}
    for name, columns in CLASSES.items():
        payload = build(name, columns)
        (out / f"{name}.json").write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
        counts[name] = len(payload["rows"])
        values[name] = payload["values"]
        print(f"{name}: {counts[name]:,} rows")
    # the headline numbers above the explorer
    exchanges = {e for v in values.values() for e in v.get("exchange", [])}
    stats = {
        "countries": len(values["equities"]["country"]),
        "exchanges": len(exchanges),
        "industries": len(values["equities"]["industry"]),
        "etf_families": len(values["etfs"]["family"]),
        "index_categories": len(values["indices"]["category"]),
    }
    (out / "index.json").write_text(json.dumps({"updated": date.today().isoformat(), "counts": counts, "stats": stats}))


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "_site/assets/data/financedatabase"))
