"""The charts of /articles/history-of-banking-crises.

Writes assets/data/article-charts/history-of-banking-crises.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/history-of-banking-crises.py
"""

import json
import logging
import warnings
from pathlib import Path

import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "history-of-banking-crises"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

SOURCE = "Global Macro Database, crisis chronology"
ERAS = {
    "1800 to 1913": ("1800", "1913"),
    "1914 to 1939": ("1914", "1939"),
    "1940 to 1969": ("1940", "1969"),
    "1970 to 2016": ("1970", "2016"),
}


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def chart(kind, title, x, series, fmt, **extra) -> dict:
    """A chart of the named series (legend name: values)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in x],
        "series": [{"name": name, **data[0], "data": data[1]} if isinstance(data[0], dict) else {"name": name, "data": data} for name, data in series.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def load() -> tuple:
    """The year each banking, currency and sovereign debt crisis started, per country, 1800 to 2025."""
    economics = Economics(start_date="1800-01-01", end_date="2025-12-31")
    frames = []
    for name in ("get_banking_crisis", "get_currency_crisis", "get_sovereign_debt_crisis"):
        frame = getattr(economics, name)().astype(float)
        frame.index = frame.index.astype(str)
        frames.append(frame)
    return tuple(frames)


def decade(year: str) -> str:
    return year[:3] + "0s"


def within_a_year(starts: pd.DataFrame) -> pd.DataFrame:
    """True where a crisis of this kind started in the year before, the same year or the year after."""
    filled = starts.fillna(0)
    return (filled.shift(1).fillna(0) + filled + filled.shift(-1).fillna(0)) > 0


def charts() -> tuple:
    banking_long, currency_all, debt_all = load()
    # the article's own period ends in 2024; 2025 is only used for where it stands
    banking_all = banking_long.loc[:"2024"]

    # the 68 countries with a banking record from 1800
    panel = [c for c in banking_all.columns if banking_all[c].first_valid_index() == "1800"]
    banking = banking_all[panel]
    per_year = banking.sum(axis=1)
    recorded = banking.notna().sum(axis=1)
    share = per_year / recorded
    per_decade = per_year.groupby(decade).sum()
    per_country = banking.sum().sort_values(ascending=False)

    facts = {
        "countries in the panel": len(panel),
        "countries in the dataset": banking_all.shape[1],
        "crises 1800 to 2024": int(per_year.sum()),
        "years with a crisis start": int((per_year > 0).sum()),
        "most in one year": {y: (int(per_year[y]), int(recorded[y]), round(share[y], 4)) for y in per_year.sort_values().index[-5:]},
        "per decade": per_decade.astype(int).to_dict(),
        "crisis years 1935 to 1976": {y: [c for c in panel if banking.loc[y, c] == 1] for y in banking.loc["1935":"1976"].index if per_year[y] > 0},
    }
    for label, (first, last) in {**ERAS, "1800 to 1869": ("1800", "1869"), "1870 to 1913": ("1870", "1913"), "1970 to 2008": ("1970", "2008"), "1980 to 1999": ("1980", "1999"), "2009 to 2024": ("2009", "2024"), "1800 to 2024": ("1800", "2024")}.items():
        part = banking.loc[first:last]
        count = part.sum().sum()
        facts[f"banking {label}"] = (int(count), round(count / part.notna().sum().sum() * 100, 2), "per 100 country-years")
    facts["per country"] = per_country.astype(int).to_dict()
    facts["median per country"] = float(per_country.median())
    facts["mean per country"] = round(per_country.mean(), 2)
    for country in ("United States", "United Kingdom", "France"):
        years = [y for y in banking.index if banking.loc[y, country] == 1]
        facts[f"{country} crisis years"] = years
        facts[f"{country} before 1914"] = sum(y < "1914" for y in years)
    crisis_years = [int(y) for y in per_year.index if per_year[y] > 0]
    facts["longest gaps (years without a start, last start before, first after)"] = sorted(((b - a - 1, a, b) for a, b in zip(crisis_years, crisis_years[1:])), reverse=True)[:3]
    facts["South Korea crisis years"] = [y for y in banking.index if banking.loc[y, "South Korea"] == 1]
    since_1970 = banking_all.loc["1970":"2024"].sum().sort_values(ascending=False)
    facts["all countries 1970 to 2024, most"] = since_1970.head(4).astype(int).to_dict()
    facts["all countries 1970 to 2024, none"] = int((since_1970 == 0).sum())
    facts["2008 countries"] = [c for c in panel if banking.loc["2008", c] == 1]
    facts["1931 countries"] = [c for c in panel if banking.loc["1931", c] == 1]
    facts["1914 countries"] = [c for c in panel if banking.loc["1914", c] == 1]

    out = {}
    out["bc-share"] = {
        "type": "tabs",
        "title": "Banking crises in 68 countries",
        "subtitle": "Share of the 68 countries in which a systemic banking crisis started, yearly, 1800 to 2024; and the number of crises that started per decade, 1800 to 2024 (the 2020s run from 2020 to 2024)",
        "note": [
            "A crisis is counted once, in the year it started. The 68 countries are those with a record from 1800 in the dataset. The record also runs from 1800 for countries that became independent later, so the low shares of the early nineteenth century partly reflect that many of them had no banks that could fail.",
            "Five countries have no record for the last 4 to 10 years (Australia, Canada, Mauritius, Singapore and Taiwan). The share is taken over the countries with a record in that year.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Per year", chart("line", "Share of 68 countries with a banking crisis starting", share.index, {"Share of countries": values(share)}, "percent")),
            tab("Per decade", chart("bar", "Banking crises started per decade", per_decade.index, {"Banking crises": values(per_decade, 0)}, "amount")),
        ],
    }
    out["bc-share"]["tabs"][0]["series"][0]["area"] = True

    top = per_country.head(15)
    spread = per_country.astype(int).value_counts().reindex(range(int(per_country.max()) + 1), fill_value=0)
    facts["countries by number of crises"] = spread.to_dict()
    out["bc-countries"] = {
        "type": "tabs",
        "title": "Banking crises per country",
        "subtitle": "Number of systemic banking crises that started between 1800 and 2024: the 15 countries with the most, and the number of countries by their number of crises, 68 countries",
        "note": [
            "A country with an old banking system and a well-documented history has more crises on record. The count says how often a crisis started, not how deep it was or how long it lasted.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Most crises", chart("hbar", "Countries with the most banking crises", top.index, {"Banking crises": values(top, 0)}, "amount")),
            tab("All 68 countries", chart("bar", "Number of countries by number of banking crises", spread.index, {"Countries": values(spread, 0)}, "amount", xname="Banking crises between 1800 and 2024")),
        ],
    }

    # the three kinds of crisis next to each other, 1800 to 2016 (the last year with all three for every country)
    bank = banking.loc["1800":"2016"]
    currency = currency_all[panel].loc["1800":"2016"]
    debt = debt_all[panel].loc["1800":"2016"]
    kinds = {"Banking": bank, "Currency": currency, "Default": debt}
    # whole decades only: the chart of the decades stops at the 2000s
    by_decade = pd.DataFrame({name: frame.loc["1800":"2009"].sum(axis=1).groupby(decade).sum() for name, frame in kinds.items()})

    near_currency, near_debt = within_a_year(currency), within_a_year(debt)
    started = bank == 1
    overlap = {}
    for label, (first, last) in {**ERAS, "1800 to 2016": ("1800", "2016")}.items():
        crises = started.loc[first:last]
        count = int(crises.sum().sum())
        with_currency = int((crises & near_currency.loc[first:last]).sum().sum())
        with_debt = int((crises & near_debt.loc[first:last]).sum().sum())
        with_both = int((crises & near_currency.loc[first:last] & near_debt.loc[first:last]).sum().sum())
        overlap[label] = {
            "banking": count,
            "currency": int(currency.loc[first:last].sum().sum()),
            "debt": int(debt.loc[first:last].sum().sum()),
            "per 100 country-years": [round(frame.loc[first:last].sum().sum() / frame.loc[first:last].notna().sum().sum() * 100, 2) for frame in kinds.values()],
            "with currency": with_currency,
            "with debt": with_debt,
            "with both": with_both,
            "alone": count - with_currency - with_debt + with_both,
            "share with currency": round(with_currency / count, 4) if count else None,
            "share with debt": round(with_debt / count, 4) if count else None,
            "any country-year with currency": round(float(near_currency.loc[first:last].values.mean()), 4),
            "any country-year with debt": round(float(near_debt.loc[first:last].values.mean()), 4),
        }
    facts["overlap"] = overlap
    facts["all three within a year"] = [(y, c) for c in panel for y in bank.index if started.loc[y, c] and near_currency.loc[y, c] and near_debt.loc[y, c]]
    facts["Mexico"] = {name: [y for y in frame.index if frame.loc[y, "Mexico"] == 1 and "1990" <= y <= "1999"] for name, frame in kinds.items()}
    facts["by decade"] = by_decade.astype(int).to_dict()

    eras = [label for label in ERAS if overlap[label]["banking"]]
    out["bc-kinds"] = {
        "type": "tabs",
        "title": "Banking crises, currency crises and sovereign defaults",
        "subtitle": "Number of banking crises, currency crises and sovereign defaults that started per decade in 68 countries, 1800 to 2009; and the share of the banking crises of 1800 to 2016 with a currency crisis or a sovereign default starting in the year before, the same year or the year after",
        "note": [
            "A currency crisis is a year with a sharp, disorderly fall of the exchange rate, and a sovereign default a year in which a government stopped paying or restructured its debt. Each is counted in the year it started.",
            "The comparison stops in 2016, the last year with a record of all three kinds for every country, and the decades stop at the 2000s, the last complete one. No banking crisis started between 1940 and 1969, so that period has no bar on the second tab.",
            "Of all country-years between 1800 and 2016, 8.6% have a currency crisis and 4.6% a sovereign default starting within a year. Of the 275 banking crises up to 2016, 52 (18.9%) had a currency crisis and 30 a default starting within a year, 15 had both and 208 had neither. Before 1914 a currency crisis came with 8.7% of banking crises, between 1970 and 2016 with 23.6%.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("Per decade", chart("line", "Crises started per decade, by kind", by_decade.index, {name: values(by_decade[name], 0) for name in kinds}, "amount")),
            tab(
                "Alongside a banking crisis",
                chart(
                    "bar",
                    "Share of banking crises with another crisis within a year",
                    eras,
                    {
                        "With a currency crisis": [overlap[label]["share with currency"] for label in eras],
                        "With a sovereign default": [overlap[label]["share with debt"] for label in eras],
                    },
                    "percent",
                ),
            ),
        ],
    }

    # after 2008: the panel of 68 and every country in the dataset
    recent_panel = banking.loc["1970":"2024"].sum(axis=1)
    recent_all = banking_all.loc["1970":"2024"].sum(axis=1)
    to_2025 = banking_long.loc["1970":"2025"].sum(axis=1)
    facts["where it stands"] = {
        "starts 2024 and 2025": {y: [c for c in banking_long.columns if banking_long.loc[y, c] == 1] for y in ("2024", "2025")},
        "countries with a record in 2025": int(banking_long.loc["2025"].notna().sum()),
        "last start": max(y for y in banking_long.index if banking_long.loc[y].sum() > 0),
    }
    facts["all countries since 1970"] = {
        "crises 1970 to 2008": int(recent_all.loc["1970":"2008"].sum()),
        "crises 2009 to 2024": int(recent_all.loc["2009":"2024"].sum()),
        "in 2008": int(recent_all["2008"]),
        "1970 to 2008 per 100 country-years": round(recent_all.loc["1970":"2008"].sum() / banking_all.loc["1970":"2008"].notna().sum().sum() * 100, 2),
        "2009 to 2024 per 100 country-years": round(recent_all.loc["2009":"2024"].sum() / banking_all.loc["2009":"2024"].notna().sum().sum() * 100, 2),
        "countries with a record in 2024": int(banking_all.loc["2024"].notna().sum()),
    }
    facts["starts 2009 to 2024"] = {y: [c for c in banking_all.columns if banking_all.loc[y, c] == 1] for y in banking_all.loc["2009":"2024"].index if recent_all[y] > 0}
    facts["panel starts 2009 to 2024"] = {y: [c for c in panel if banking.loc[y, c] == 1] for y in banking.loc["2009":"2024"].index if recent_panel[y] > 0}
    facts["2023"] = {c: banking_all.loc["2023", c] for c in ("United States", "Switzerland")}

    out["bc-after"] = {
        "type": "tabs",
        "title": "Banking crises before and after 2008",
        "subtitle": "Number of systemic banking crises that started per year, 1970 to 2024, in the 68 countries with a record from 1800 and in all 162 countries of the dataset, and for the 162 countries up to 2025",
        "note": [
            "The dataset covers 162 countries from 1970, against 68 from 1800. Seven of them have no record for the last years, so 155 remain in 2024 and 2025.",
            "In the 68 countries 105 crises started between 1970 and 2008 (4.0 per 100 country-years) and 7 between 2009 and 2024 (0.7): Nigeria, Portugal, Ghana, Angola, Italy, Nicaragua and Sri Lanka. In all 162 countries the numbers are 176, 24 of them in 2008, and 20.",
            "A chronology of crises is written afterwards, and the last years of one are the most likely to change. The bank failures of March 2023 in the United States and Switzerland are not counted as a systemic crisis in this one.",
        ],
        "source": SOURCE,
        "tabs": [
            tab("68 countries", chart("line", "Banking crises started per year in 68 countries", recent_panel.index, {"Banking crises": [{"area": True}, values(recent_panel, 0)]}, "amount")),
            tab("162 countries", chart("line", "Banking crises started per year in 162 countries", recent_all.index, {"Banking crises": [{"area": True}, values(recent_all, 0)]}, "amount")),
            tab("1970 to 2025", chart("line", "Banking crises started per year in 162 countries, 1970 to 2025", to_2025.index, {"Banking crises": [{"area": True}, values(to_2025, 0)]}, "amount")),
        ],
    }
    return out, facts


if __name__ == "__main__":
    built, numbers = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": built}, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps(numbers, indent=1, ensure_ascii=False, default=str))
    print(f"wrote {len(built)} charts to {OUTPUT}")
