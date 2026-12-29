"""The charts of /articles/goodwill-impairments.

Writes assets/data/article-charts/goodwill-impairments.json and nothing else.

The members of the S&P 500 at the end of every year come from the Finance Toolkit's Discovery module, including the
companies that left the index later. Their balance sheets, company profiles and monthly total returns are read with the
Finance Toolkit, next to SPY as the S&P 500. The goodwill impairment charges come from the SEC's XBRL company facts
(us-gaap GoodwillImpairmentLoss, else GoodwillAndIntangibleAssetImpairment), as first reported for each fiscal year.
Everything is kept in GWI_CACHE:

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/goodwill-impairments.py

Banks, insurers and real estate companies are left out. Tickers whose statements at FinancialModelingPrep now belong to
another company with the same ticker are left out (BORROWED), and so is the second share class of companies listed
twice. How a charge is read from the filings is described in charge() below.
"""

import glob
import json
import logging
import os
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "goodwill-impairments"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
GWI_CACHE = Path(os.environ.get("GWI_CACHE", "/root/.cache/website-tools/goodwill-impairments"))

END = "data to 31 December 2025"
SOURCE_FMP = f"S&P 500 members and company financial statements via FinancialModelingPrep; {END}"
SOURCE_SEC = f"Goodwill impairment charges from SEC EDGAR company filings (XBRL); S&P 500 members via FinancialModelingPrep; {END}"
SOURCE_RET = f"Goodwill impairment charges from SEC EDGAR company filings (XBRL); S&P 500 members and monthly total returns via FinancialModelingPrep; {END}"
BORROWED = ["AIT", "AN", "ANSS", "AT", "BBI", "BUD", "CBB", "CPN", "CPWR", "CRK", "EP", "FCN", "FNB", "G", "GAP", "HI", "KMG", "LSI",
            "MD", "MEI", "MMI", "NL", "PCLB", "PLL", "REX", "SE", "SII", "SKY", "SNT", "SPLS", "STR", "UN",
            "ALTR", "BBBY", "BEAM", "DYN", "FRX", "MI", "POM", "S", "STI", "TE"]
BORROWED_UNTIL = {"TMUS": 2012}  # the index member until the 2013 merger was MetroPCS; the earlier figures are T-Mobile USA's
SECOND_CLASS = ["GOOG", "FOX", "NWS", "DISCK"]
LEFT_OUT_SECTORS = ["Financial Services", "Real Estate"]
BALANCE = ["Goodwill", "Total Assets", "Total Equity"]
TAGS = ["GoodwillImpairmentLoss", "GoodwillAndIntangibleAssetImpairment", "Goodwill", "Assets"]
SEC_HEADERS = {"User-Agent": "research-script admin@example.org"}
NAMES = {"GE Aerospace": "General Electric", "HP Inc.": "Hewlett-Packard", "Slb N.V.": "Schlumberger", "AT&T Inc.": "AT&T",
         "Fidelity National Information Services, Inc.": "Fidelity National Information Services", "Baker Hughes Company": "Baker Hughes",
         "Walgreens Boots Alliance, Inc.": "Walgreens Boots Alliance", "Warner Bros. Discovery, Inc.": "Warner Bros. Discovery", "T-Mobile US, Inc.": "T-Mobile", "Comcast Corporation": "Comcast"}
LARGE = 0.10  # a write-down of at least a tenth of the goodwill at the start of the year
T = pd.Timestamp


def values(series, digits: int = 4) -> list:
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


# ---------------------------------------------------------------------------------------------------------------
# data


def load() -> dict:
    members_file = GWI_CACHE / "members.pkl"
    if not members_file.exists():
        from financetoolkit import Discovery

        discovery = Discovery(api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"])
        members = {year: list(discovery.get_index_constituents("S&P 500", date=f"{year}-12-31").index) for year in range(1990, 2026)}
        GWI_CACHE.mkdir(parents=True, exist_ok=True)
        pd.to_pickle(members, members_file)
    members = pd.read_pickle(members_file)
    tickers = sorted(set().union(*[set(members[y]) for y in range(2004, 2026)]))
    (GWI_CACHE / "s").mkdir(parents=True, exist_ok=True)
    for i in range(0, len(tickers), 40):
        path = GWI_CACHE / "s" / f"s_{i:05d}.pkl"
        if path.exists():
            continue
        from financetoolkit import Toolkit

        toolkit = Toolkit(tickers[i : i + 40], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2000-01-01", end_date="2025-12-31",
                          benchmark_ticker=None, progress_bar=False)
        balance = toolkit.get_balance_sheet_statement()
        pd.to_pickle({"bs": balance[balance.index.get_level_values(1).isin(BALANCE)], "profile": toolkit.get_profile(),
                      "px": toolkit.get_historical_data(period="monthly")}, path)
    spy_file = GWI_CACHE / "spy.pkl"
    if not spy_file.exists():
        from financetoolkit import Toolkit

        toolkit = Toolkit(["SPY"], api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"], start_date="2000-01-01", end_date="2025-12-31",
                          benchmark_ticker=None, progress_bar=False)
        pd.to_pickle(toolkit.get_historical_data(period="monthly"), spy_file)
    parts = [pd.read_pickle(p) for p in sorted(glob.glob(str(GWI_CACHE / "s" / "s_*.pkl")))]
    balance = pd.concat([p["bs"] for p in parts])
    balance = balance[~balance.index.duplicated()]
    profile = pd.concat([p["profile"] for p in parts], axis=1)
    profile = profile.loc[:, ~profile.columns.duplicated()]
    returns = pd.concat([p["px"]["Return"] for p in parts], axis=1)
    returns = returns.loc[:, ~returns.columns.duplicated()]
    spy = pd.read_pickle(spy_file)["Return"]
    spy = spy.iloc[:, 0] if isinstance(spy, pd.DataFrame) else spy
    fetch_sec(profile)

    def years(name):
        table = balance.xs(name, level=1)
        table.columns = [int(str(c)) for c in table.columns]
        return table

    return {"members": members, "profile": profile, "returns": returns, "spy": spy, **{name: years(name) for name in BALANCE}}


def cik_of(profile: pd.DataFrame, ticker: str):
    cik = profile.at["CIK", ticker] if ticker in profile.columns else None
    return cik.strip().zfill(10) if isinstance(cik, str) and cik.strip().isdigit() else None


def fetch_sec(profile: pd.DataFrame) -> None:
    import requests

    out = GWI_CACHE / "sec"
    out.mkdir(parents=True, exist_ok=True)
    for ticker in profile.columns:
        cik = cik_of(profile, ticker)
        for tag in TAGS if cik else []:
            path = out / f"{cik}_{tag}.json"
            if path.exists():
                continue
            response = requests.get(f"https://data.sec.gov/api/xbrl/companyconcept/CIK{cik}/us-gaap/{tag}.json", headers=SEC_HEADERS, timeout=60)
            if response.status_code in (200, 404):
                path.write_text(response.text if response.status_code == 200 else "{}")
            time.sleep(0.15)


def raw(cik: str, tag: str) -> list:
    path = GWI_CACHE / "sec" / f"{cik}_{tag}.json"
    facts = json.loads(path.read_text() or "{}") if path.exists() else {}
    return [f for f in facts.get("units", {}).get("USD", []) if f.get("form", "")[:4] in ("10-K", "10-Q")]


def fiscal_ends(cik: str) -> dict:
    """The end of each fiscal year, from the total assets in the company's own 10-K, labelled with its calendar year."""
    ends = {}
    for f in raw(cik, "Assets"):
        if not f["form"].startswith("10-K") or "start" in f:
            continue
        end = T(f["end"])
        if not 0 <= (T(f["filed"]) - end).days <= 300:
            continue
        label = (end - pd.Timedelta(days=15)).year
        if label not in ends or end > ends[label][0]:
            ends[label] = (end, f["val"], T(f["filed"]))
    return ends


def balance_at(cik: str, tag: str, end) -> float:
    rows = sorted([f for f in raw(cik, tag) if "start" not in f and abs((T(f["end"]) - end).days) <= 5], key=lambda f: f["filed"])
    return rows[0]["val"] if rows else None


def charge(cik: str, tag: str, end, previous_end):
    """The charge of a fiscal year: the full-year figure as first filed in absolute value (some early filings carry a
    minus sign), and the largest year-to-date figure or the sum of the quarters for companies that tag only those."""
    full, parts = None, {}
    for f in sorted(raw(cik, tag), key=lambda f: f["filed"]):
        if "start" not in f:
            continue
        start, stop = T(f["start"]), T(f["end"])
        if abs((stop - end).days) <= 5 and 330 <= (stop - start).days <= 380 and f["form"].startswith("10-K"):
            full = abs(f["val"]) if full is None else full
        elif start > previous_end - pd.Timedelta(days=10) and stop <= end + pd.Timedelta(days=5) and start < end:
            parts.setdefault((f["start"], f["end"]), abs(f["val"]))
    if not parts:
        return full, None
    to_date = [v for (s, e), v in parts.items() if abs((T(s) - previous_end).days) <= 10]
    quarters = {e: v for (s, e), v in parts.items() if 80 <= (T(e) - T(s)).days <= 100}
    return full, max(to_date + [sum(quarters.values())])


def panel(d: dict) -> pd.DataFrame:
    members, profile = d["members"], d["profile"]
    sector = profile.loc["Sector"]
    left_out = set(BORROWED) | set(SECOND_CLASS) | set(sector[sector.isin(LEFT_OUT_SECTORS)].index)
    rows = []
    for ticker in sorted(set().union(*[set(members[y]) for y in range(2006, 2026)]) - left_out):
        cik = cik_of(profile, ticker)
        if cik is None:
            continue
        ends = fiscal_ends(cik)
        for year in range(2009, 2026):
            if year not in ends or ends[year][0] > T("2026-01-15") or year <= BORROWED_UNTIL.get(ticker, 0):
                continue
            end, assets, filed = ends[year]
            previous_end = ends.get(year - 1, (end - pd.DateOffset(years=1),))[0]
            assets_before = ends[year - 1][1] if year - 1 in ends else None
            goodwill, goodwill_before = balance_at(cik, "Goodwill", end), balance_at(cik, "Goodwill", previous_end)
            amount, source = 0.0, "none"
            for tag, label in (("GoodwillImpairmentLoss", "goodwill"), ("GoodwillAndIntangibleAssetImpairment", "with intangibles")):
                full, parts = charge(cik, tag, end, previous_end)
                if full:
                    amount, source = full, label
                    break
                if parts:
                    # a figure for part of the year only counts when the goodwill balance fell by about as much
                    fall = (goodwill_before or 0) - (goodwill or 0)
                    if fall > 0 and parts <= fall * 1.25 + 1e8:
                        amount, source = parts, label + ", quarters"
                        break
                    source = "unresolved"
            first = None
            if amount > 0:
                tag = "GoodwillImpairmentLoss" if source.startswith("goodwill") else "GoodwillAndIntangibleAssetImpairment"
                dates = [T(f["filed"]) for f in raw(cik, tag) if f.get("start") and abs(f["val"]) > 0
                         and T(f["start"]) > previous_end - pd.Timedelta(days=10) and T(f["end"]) <= end + pd.Timedelta(days=5)]
                first = min(min(dates), filed) if dates else filed
                if goodwill_before and goodwill_before > 0 and amount > goodwill_before * 1.10:
                    amount, source = np.nan, "unresolved"  # more than the goodwill there was: a tagging error
            rows.append({"ticker": ticker, "year": year, "end": end, "filed": filed, "first": first, "assets": assets, "assets_before": assets_before, "goodwill": goodwill,
                         "goodwill_before": goodwill_before, "charge": amount, "source": source, "member": ticker in members[year],
                         "member_before": ticker in members.get(year - 2, []), "sector": sector.get(ticker), "name": profile.at["Company Name", ticker]})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------------------------------------------
# charts


def share_chart(d: dict, p: pd.DataFrame, out: dict, facts: dict) -> None:
    members, sector = d["members"], d["profile"].loc["Sector"]
    left_out = set(BORROWED) | set(SECOND_CLASS) | set(sector[sector.isin(LEFT_OUT_SECTORS)].index)
    goodwill, assets = d["Goodwill"], d["Total Assets"]
    years, total, median, dollars, counts = list(range(2006, 2026)), [], [], [], []
    for year in years:
        names = [t for t in members[year] if t not in left_out and t in assets.index and pd.notna(assets.at[t, year]) and assets.at[t, year] > 0]
        g = goodwill.reindex(names)[year].fillna(0)
        a = assets.reindex(names)[year]
        total.append(g.sum() / a.sum())
        median.append((g / a).median())
        dollars.append(g.sum())
        counts.append(len(names))
    x = [str(y) for y in years]
    facts["share"] = {"years": x, "total": values(total), "median": values(median), "dollars_tn": values(np.array(dollars) / 1e12, 2), "counts": counts}
    out["gwi-share"] = {
        "type": "tabs",
        "title": "Goodwill on the balance sheets of S&P 500 companies",
        "source": SOURCE_FMP,
        "tabs": [
            {"type": "line", "label": "Share of assets", "format": "percent", "title": "Goodwill on the balance sheets of S&P 500 companies",
             "subtitle": "Goodwill over total assets, members outside finance and real estate, fiscal years 2006 to 2025", "x": x,
             "series": [{"name": "Typical company (median)", "data": values(median)}, {"name": "All companies together", "data": values(total)}]},
            {"type": "bar", "label": "In dollars", "format": "usd", "title": "Goodwill on the balance sheets of S&P 500 companies",
             "subtitle": "Goodwill of all members outside finance and real estate added up, US dollars, fiscal years 2006 to 2025", "x": x,
             "series": [{"name": "Goodwill", "data": values(dollars, 0)}]},
        ],
        "note": [
            "Each year counts the companies that were in the S&P 500 at the end of that year and have accounts in the data, including those that left "
            f"the index later: {counts[0]} in 2006 and {counts[-1]} in 2025. Banks, insurers and real estate companies are left out, because their "
            "balance sheets are mostly loans, investments or buildings.",
            "Fiscal 2025 counts fewer companies, because those whose fiscal year 2025 ends in 2026 have no 2025 figure in the data. On the same "
            "companies the share fell from 2024 to 2025 too. The goodwill line in this database is incomplete before 2006, so the chart starts there.",
        ],
    }


def yearly_chart(p: pd.DataFrame, out: dict, facts: dict) -> None:
    x = p[p.member & (p.year >= 2010)]
    largest = x.sort_values("charge", ascending=False).head(10)
    years = list(range(2010, 2026))
    top = largest.groupby("year").charge.sum().reindex(years).fillna(0)
    total = x.groupby("year").charge.sum().reindex(years)
    with_goodwill = x[(x.goodwill_before > 0) | (x.charge > 0)]
    share = with_goodwill.groupby("year").apply(lambda z: (z.charge > 0).mean()).reindex(years)
    rate = with_goodwill.groupby("year").apply(lambda z: z.charge.sum() / z.goodwill_before[z.goodwill_before > 0].sum()).reindex(years)
    counts = with_goodwill.groupby("year").size().reindex(years)
    xs = [str(y) for y in years]
    facts["yearly"] = {
        "total_bn": values(total / 1e9, 1), "share": values(share, 3), "rate": values(rate, 4), "companies_with_goodwill": counts.tolist(),
        "sum_bn": round(total.sum() / 1e9, 1), "top10_share": round(largest.charge.sum() / total.sum(), 3),
        "top20_share": round(x.sort_values("charge", ascending=False).head(20).charge.sum() / total.sum(), 3),
        "largest": [(NAMES.get(r.name, r.name), int(r.year), round(r.charge / 1e9, 1)) for r in largest.itertuples()],
        "charges": int((x.charge > 0).sum()), "companies_ever": int(x[x.charge > 0].ticker.nunique()), "companies_with_goodwill_ever": int(with_goodwill.ticker.nunique()),
        "share_with_intangibles": round(x.charge[x.source.str.startswith("with intangibles")].sum() / total.sum(), 3),
        "average_share": round(float(share.mean()), 3), "average_rate": round(float(rate.mean()), 4),
    }
    markers = [{"x": "2020", "label": "Pandemic"}, {"x": "2022", "label": "Rate rises"}]
    out["gwi-yearly"] = {
        "type": "tabs",
        "title": "Goodwill written down by S&P 500 companies",
        "source": SOURCE_SEC,
        "tabs": [
            {"type": "bar", "label": "Share of companies", "format": "percent", "title": "Goodwill written down by S&P 500 companies",
             "subtitle": "Share of the members with goodwill that booked a goodwill impairment, outside finance and real estate, fiscal years 2010 to 2025",
             "x": xs, "markers": markers, "series": [{"name": "Companies with a write-down", "data": values(share)}]},
            {"type": "bar", "label": "In dollars", "format": "billions", "stack": True, "title": "Goodwill written down by S&P 500 companies",
             "subtitle": "Goodwill impairment charges added up, billions of US dollars, members outside finance and real estate, fiscal years 2010 to 2025",
             "x": xs, "markers": markers,
             "series": [{"name": "Ten largest charges", "data": values(top / 1e9, 2)}, {"name": "All other charges", "data": values((total - top) / 1e9, 2)}]},
        ],
        "note": [
            "A charge is the goodwill impairment loss of a fiscal year as the company first reported it in its 10-K, or the goodwill and intangible "
            "asset impairment where a company reports only that combined line. Each year counts the members at the end of that year with goodwill at "
            f"the start of it: {counts.iloc[0]} companies in 2010 and {counts.iloc[-1]} in 2025, because the filings are tagged for fewer companies in the early years.",
            "The ten largest charges are " + ", ".join(f"{n} {y} (${v} billion)" for n, y, v in facts["yearly"]["largest"][:5]) + " and five more of $8 billion to $13 billion.",
        ],
    }


def window(excess: pd.DataFrame, ticker: str, month, a: int, b: int):
    if ticker not in excess.columns:
        return None
    v = excess[ticker].reindex([month + pd.DateOffset(months=k) for k in range(a, b + 1)])
    return None if v.isna().any() else float(v.sum())


def event_sample(d: dict, p: pd.DataFrame):
    returns = d["returns"].copy()
    returns.index = returns.index.to_timestamp()
    spy = d["spy"].copy()
    spy.index = spy.index.to_timestamp()
    returns = returns.where(returns > -0.99)
    excess = np.log1p(returns).sub(np.log1p(spy), axis=0)  # monthly log return above the S&P 500
    b = p[p.member_before & (p.year >= 2010) & (p.year <= 2024) & (p.goodwill_before > 0) & p.charge.notna() & (p.source != "unresolved")].copy()
    b["group"] = np.where(b.charge == 0, "none", np.where(b.charge / b.goodwill_before >= LARGE, "large", "small"))
    # month 0 is the month of the first filing that shows the charge; for companies without a charge, the month of the 10-K
    b["month"] = [(r.first if r.charge > 0 else r.filed).to_period("M").to_timestamp() for r in b.itertuples()]
    return b, excess


def path_chart(d: dict, p: pd.DataFrame, out: dict, facts: dict) -> None:
    from scipy import stats

    b, excess = event_sample(d, p)
    offsets = list(range(-24, 14))
    paths = {}
    for group in ("large", "small", "none"):
        g = b[b.group == group]
        monthly = {}
        for k in offsets[1:]:
            v = pd.Series({(r.year, r.ticker): excess[r.ticker].get(r.month + pd.DateOffset(months=k), np.nan) if r.ticker in excess.columns else np.nan
                           for r in g.itertuples()}).dropna()
            monthly[k] = v.groupby(level=0).mean().mean()  # each year weighs the same
        paths[group] = [0.0] + list(np.exp(np.cumsum([monthly[k] for k in offsets[1:]])) - 1)
    windows = {"two_years_before": (-24, -2), "year_before_that": (-24, -13), "year_before": (-12, -2), "around": (-1, 1), "year_after": (2, 13)}
    result = {"counts": b.group.value_counts().to_dict()}
    for name, (a, z) in windows.items():
        b[name] = [window(excess, r.ticker, r.month, a, z) for r in b.itertuples()]
        by_year = b.dropna(subset=[name]).groupby(["year", "group"])[name].mean().unstack()
        gap = (by_year["large"] - by_year["none"]).dropna()
        result[name] = {"large": round(float(np.exp(by_year["large"].mean()) - 1), 3), "none": round(float(np.exp(by_year["none"].mean()) - 1), 3),
                        "small": round(float(np.exp(by_year["small"].mean()) - 1), 3), "gap": round(float(np.exp(gap.mean()) - 1), 3),
                        "t": round(float(stats.ttest_1samp(gap, 0).statistic), 2), "years_behind": f"{int((gap < 0).sum())} of {len(gap)}",
                        "n_large": int(b[name].notna()[b.group == "large"].sum())}
    # sensitivity: the two years before, for other cut-offs and without the energy companies or 2020
    checks = {}
    for label, sel in {"without energy": b.sector != "Energy", "without 2020": b.year != 2020, "2010 to 2017": b.year <= 2017, "2018 to 2024": b.year >= 2018}.items():
        x = b[sel].dropna(subset=["two_years_before", "year_after"]).groupby(["year", "group"])[["two_years_before", "year_after"]].mean().unstack()
        checks[label] = {w: round(float(np.exp((x[w]["large"] - x[w]["none"]).dropna().mean()) - 1), 3) for w in ("two_years_before", "year_after")}
    for cut in (0.05, 0.25, 0.5):
        c = b[(b.charge == 0) | (b.charge / b.goodwill_before >= cut)].assign(group=lambda z: np.where(z.charge == 0, "none", "large"))
        x = c.dropna(subset=["two_years_before", "year_after"]).groupby(["year", "group"])[["two_years_before", "year_after"]].mean().unstack()
        checks[f"cut {cut}"] = {w: round(float(np.exp((x[w]["large"] - x[w]["none"]).dropna().mean()) - 1), 3) for w in ("two_years_before", "year_after")}
        checks[f"cut {cut}"]["n"] = int((c.group == "large").sum())
    result["checks"] = checks
    facts["path"] = result
    two, after = result["two_years_before"], result["year_after"]
    out["gwi-path"] = {
        "type": "line",
        "format": "percent",
        "title": "Share price of S&P 500 companies around a goodwill write-down, against the S&P 500",
        "subtitle": "Cumulative total return above or below the S&P 500, months before and after the first filing that showed the charge, fiscal years 2010 to 2024",
        "source": SOURCE_RET,
        "xname": "Months from the first filing with the charge",
        "x": [str(k) for k in offsets],
        "markers": [{"x": "0", "label": "Filing with the charge"}],
        "series": [{"name": "Wrote off a tenth or more", "data": values(paths["large"])},
                   {"name": "Wrote off less", "data": values(paths["small"])},
                   {"name": "No write-down", "data": values(paths["none"])}],
        "note": [
            f"Companies outside finance and real estate that were in the S&P 500 two years before the fiscal year of the charge and had goodwill at its start: "
            f"{result['counts'].get('large', 0)} write-downs of a tenth or more of that goodwill, {result['counts'].get('small', 0)} smaller ones and "
            f"{result['counts'].get('none', 0)} company-years without one. Month 0 is the month of the first 10-Q or 10-K that showed the charge; for companies "
            "without one, the month of the 10-K. The results release usually comes a few weeks before the filing.",
            "Each month is the average monthly total return above SPY, averaged within each fiscal year and then over the 15 years, so a year with many "
            "write-downs doesn't weigh more; the lines add those months up from 24 months before. A company counts in the months it has prices.",
            f"Over the 23 months up to the month before the filing month, the large write-downs trailed the companies without one by "
            f"{abs(two['gap']):.0%} (t-value {two['t']}, behind in {two['years_behind']} years). In the twelve months from the second month after the filing "
            f"the gap was {abs(after['gap']):.1%} (t-value {after['t']}, behind in {after['years_behind']} years).",
        ],
    }


def laggards_chart(d: dict, p: pd.DataFrame, out: dict, facts: dict) -> None:
    returns = d["returns"].copy()
    returns.index = returns.index.to_timestamp()
    spy = d["spy"].copy()
    spy.index = spy.index.to_timestamp()
    excess = np.log1p(returns.where(returns > -0.99)).sub(np.log1p(spy), axis=0)
    indexed = p.set_index(["ticker", "year"])
    rows = []
    for r in p[p.member_before & (p.year >= 2010) & (p.year <= 2024) & (p.goodwill_before > 0) & (p.source != "unresolved")].itertuples():
        if not r.assets_before or r.goodwill_before / r.assets_before < 0.10:
            continue
        lag = window(excess, r.ticker, r.end.to_period("M").to_timestamp(), -23, 0)  # two years to the end of the fiscal year
        if lag is None or (r.ticker, r.year + 1) not in indexed.index:
            continue
        following = indexed.loc[(r.ticker, r.year + 1)]
        large_now = r.charge / r.goodwill_before >= LARGE
        large_next = pd.notna(following.charge) and following.goodwill_before and following.goodwill_before > 0 and following.charge / following.goodwill_before >= LARGE
        rows.append({"return": np.exp(lag) - 1, "write_down": bool(large_now or large_next), "year": r.year})
    x = pd.DataFrame(rows)
    bins = [-1, -0.5, -0.3, -0.15, 0, np.inf]
    labels = ["More than 50% behind", "30% to 50% behind", "15% to 30% behind", "Up to 15% behind", "Ahead of the index"]
    x["bucket"] = pd.cut(x["return"], bins, labels=labels)
    by = x.groupby("bucket", observed=False).write_down.agg(["mean", "size"]).reindex(labels)
    behind = x[x["return"] <= -0.3]
    facts["laggards"] = {"rows": len(x), "buckets": {k: (round(float(v["mean"]), 3), int(v["size"])) for k, v in by.iterrows()},
                         "behind_30": {"n": len(behind), "wrote_down": round(float(behind.write_down.mean()), 3)},
                         "ahead": round(float(x[x["return"] > 0].write_down.mean()), 3)}
    out["gwi-laggards"] = {
        "type": "bar",
        "stack": True,  # one series: bars rather than cards
        "format": "percent",
        "title": "S&P 500 companies that wrote goodwill down, by their share price against the S&P 500",
        "subtitle": "Share that wrote off a tenth or more of their goodwill in that fiscal year or the next, by total return against the S&P 500 over the two years to its end, fiscal years 2010 to 2024",
        "source": SOURCE_RET,
        "x": labels,
        "series": [{"name": "Wrote goodwill down", "data": values(by["mean"])}],
        "note": [
            f"Company-years of members outside finance and real estate with goodwill of at least a tenth of their assets at the start of the fiscal year, "
            f"{len(x):,} in all: from {int(by['size'].iloc[0])} more than half behind the S&P 500 to {int(by['size'].iloc[-1]):,} ahead of it. The return is the total "
            "return above or below SPY over the 24 months to the end of the fiscal year.",
            "A share price far below the index doesn't prove that the goodwill is worth less than its book value: the test compares the value of a "
            "business unit with its book value, and a share can fall a long way and still trade above the book value of the company.",
        ],
    }


def main() -> None:
    d = load()
    p = panel(d)
    out, facts = {}, {}
    share_chart(d, p, out, facts)
    yearly_chart(p, out, facts)
    path_chart(d, p, out, facts)
    laggards_chart(d, p, out, facts)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    (GWI_CACHE / "facts.json").write_text(json.dumps(facts, indent=1, default=str))
    p.to_pickle(GWI_CACHE / "panel.pkl")
    print(json.dumps(facts, indent=1, default=str))


if __name__ == "__main__":
    main()
