"""The charts of /articles/first-globalisation-1870-1914.

Writes assets/data/article-charts/first-globalisation-1870-1914.json and nothing else.
No key needed: every series comes from the Finance Toolkit's Economics module.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/first-globalisation-1870-1914.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "first-globalisation-1870-1914"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

GMD = "Global Macro Database"
FOUR = ["United Kingdom", "Germany", "France", "United States"]


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    out = []
    for v in series:
        if v is None or pd.isna(v) or np.isinf(v):
            out.append(None)
        else:
            out.append(round(float(v), digits))
    return out


def line(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A line chart of the named columns of frame (column: legend name)."""
    chart = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    chart.update(extra)
    return chart


def tab(label, chart) -> dict:
    return {**chart, "label": label}


def yearly(frame) -> pd.DataFrame:
    frame = frame.astype(float)
    frame.index = frame.index.astype(str)
    return frame


def complete(exports, gdp, first, last) -> list:
    """Countries with exports and GDP in dollars in every year from first to last."""
    years = [str(y) for y in range(first, last + 1)]
    return [
        c for c in exports.columns
        if c in gdp.columns and exports.loc[years, c].notna().all() and gdp.loc[years, c].notna().all()
    ]


def charts() -> tuple[dict, dict]:
    out, facts = {}, {}
    economics = Economics(start_date="1850-01-01", end_date="2025-12-31", rounding=None)

    ratio = yearly(economics.get_exports_to_gdp_ratio())
    current_account = yearly(economics.get_current_account_balance_to_gdp_ratio())
    exports_usd = yearly(economics.get_exports(usd=True))
    trade_balance = yearly(economics.get_trade_balance())
    nominal_gdp = yearly(economics.get_gross_domestic_product())
    gdp_usd = yearly(economics.get_gross_domestic_product(usd=True))

    # 1. exports to GDP of the four largest economies of Europe and America, 1870 to 1913
    four = ratio[FOUR]
    facts["four_1870"] = four.loc["1870"].round(3).to_dict()
    facts["four_1880"] = four.loc["1880"].round(3).to_dict()
    facts["four_1913"] = four.loc["1913"].round(3).to_dict()
    facts["exports_usd_1913_vs_1872"] = (exports_usd.loc["1913", FOUR] / exports_usd.loc["1872", FOUR]).round(2).to_dict()
    out["fg-open"] = {
        "type": "line",
        "title": "Exports of four economies as a share of their GDP",
        "subtitle": "Exports of goods and services, share of GDP at current prices, 1870 to 1913",
        "note": [
            "Germany's figures start in 1871, the year of its unification, and cover the German Empire of the time.",
            "Each ratio compares exports with the country's own output, both in its own currency, so the ratios can be compared across countries without exchange rates.",
        ],
        "source": GMD,
        **{k: v for k, v in line("Exports of four economies as a share of their GDP", four.loc["1870":"1913"], {c: c for c in FOUR}, "percent",
                                 markers=[{"x": "1879", "label": "German tariff"}, {"x": "1892", "label": "Méline tariff"}]).items() if k != "title"},
    }

    # 2. Britain's current account surplus: what it lent abroad each year, 1870 to 1913
    uk_ca = current_account["United Kingdom"].loc["1870":"1913"]
    facts["uk_ca"] = uk_ca.round(3).to_dict()
    facts["uk_ca_mean_1870_1913"] = round(uk_ca.mean(), 4)
    facts["uk_ca_mean_1905_1913"] = round(uk_ca.loc["1905":"1913"].mean(), 4)
    facts["uk_ca_1913"] = round(uk_ca.loc["1913"], 4)
    facts["uk_ca_sum_1870_1913"] = round(uk_ca.sum(), 3)
    uk_tb = (trade_balance["United Kingdom"] / nominal_gdp["United Kingdom"]).loc["1870":"1913"]
    facts["uk_trade_balance_mean_1870_1913"] = round(uk_tb.mean(), 4)
    facts["uk_trade_balance_negative_years"] = int((uk_tb < 0).sum())
    facts["uk_ratio_1900_1913"] = (round(ratio.loc["1900", "United Kingdom"], 3), round(ratio.loc["1913", "United Kingdom"], 3))
    out["fg-lend"] = {
        "type": "line",
        "title": "Britain's current account balance",
        "subtitle": "Current account surplus of the United Kingdom, share of GDP, 1870 to 1913",
        "note": [
            "The current account adds the trade balance in goods and services to the income earned from abroad, such as interest and dividends. A surplus is money that a country lends or invests abroad.",
            "Britain's exports and imports of goods and services were about even over these years: they averaged a deficit of 0.1% of GDP, and in 21 of the 44 years Britain bought more than it sold. Almost all of the surplus was interest and dividends on what it had invested abroad before.",
        ],
        "source": GMD,
        "area": True,
        **{k: v for k, v in line("Britain's current account balance", pd.DataFrame({"Surplus": uk_ca}), {"Surplus": "Current account surplus"}, "percent",
                                 markers=[{"x": "1890", "label": "Baring crisis"}]).items() if k != "title"},
    }

    # 3. 21 economies with data in every year: their exports against their GDP, both in dollars
    countries = complete(exports_usd, gdp_usd, 1870, 2025)
    years = [str(y) for y in range(1870, 2026)]
    world = exports_usd.loc[years, countries].sum(axis=1) / gdp_usd.loc[years, countries].sum(axis=1)
    level_1913 = world.loc["1913"]
    touch = world.loc["1946":][world.loc["1946":] >= level_1913].index[0]
    below = world.loc["1946":][world.loc["1946":] < level_1913]
    back = str(int(below.index[-1]) + 1)
    rose = [c for c in countries if ratio.loc["1913", c] > ratio.loc["1870", c]]
    facts["rose_1870_1913"] = (len(rose), rose)
    facts["world_1920"] = round(world.loc["1920"], 4)
    facts["world_touch_1913"] = touch
    facts["countries"] = countries
    facts["n_countries"] = len(countries)
    facts["world_1870"] = round(world.loc["1870"], 4)
    facts["world_1913"] = round(level_1913, 4)
    facts["world_low"] = (world.loc["1914":"1950"].idxmin(), round(world.loc["1914":"1950"].min(), 4))
    facts["world_1929"] = round(world.loc["1929"], 4)
    facts["world_1932"] = round(world.loc["1932"], 4)
    facts["world_1938"] = round(world.loc["1938"], 4)
    facts["world_1950"] = round(world.loc["1950"], 4)
    facts["world_1970"] = round(world.loc["1970"], 4)
    facts["world_back_above_1913"] = back
    facts["world_1974"] = round(world.loc["1974"], 4)
    facts["world_2025"] = round(world.loc["2025"], 4)
    world_frame = pd.DataFrame({"World": world})
    out["fg-world"] = {
        "type": "tabs",
        "title": "Exports of 21 economies as a share of their GDP",
        "subtitle": "Exports of goods and services against GDP, both in US dollars, 21 economies with data in every year, 1870 to 1950 and 1870 to 2025",
        "note": [
            "The 21 economies are those with exports and GDP in every year from 1870 to 2025: Argentina, Australia, Brazil, Canada, Chile, Colombia, Denmark, Finland, France, Italy, Japan, New Zealand, Norway, Portugal, Spain, Sweden, Switzerland, the United Kingdom, the United States, Uruguay and Venezuela. Germany, the Netherlands, Belgium and India miss years in the wars.",
            "The ratio is the sum of their exports over the sum of their GDP, both converted to dollars, so large economies weigh more. The United States grew from 30% of the group's GDP in 1870 to 44% in 1913 and sold little of its output abroad, which pulls the ratio down before 1914. Without it the group sold about a fifth of its output abroad in both 1870 and 1913.",
            f"After 1945 the ratio first passed its level of 1913 in {touch}, with oil and other commodities at high prices, fell below it again in the 1980s and has stayed above it since {back}.",
        ],
        "source": GMD,
        "tabs": [
            tab("1870 to 1950", line("Exports of 21 economies as a share of their GDP", world_frame.loc["1870":"1950"], {"World": "Exports, share of GDP"}, "percent",
                                     markers=[{"x": "1914", "label": "War"}, {"x": "1930", "label": "Smoot-Hawley"}, {"x": "1939", "label": "War"}])),
            tab("1870 to 2025", line("Exports of 21 economies as a share of their GDP", world_frame.loc["1870":"2025"], {"World": "Exports, share of GDP"}, "percent",
                                     markers=[{"x": "1914", "label": "War"}, {"x": back, "label": "Above 1913 for good"}])),
        ],
    }
    us_share = gdp_usd.loc[years, "United States"] / gdp_usd.loc[years, countries].sum(axis=1)
    facts["us_share_1870"] = round(us_share.loc["1870"], 3)
    facts["us_share_1913"] = round(us_share.loc["1913"], 3)

    # 4. the four economies after 1913: when each got back to its own level of 1913
    back_each = {}
    for c in FOUR:
        after = ratio[c].loc["1946":].dropna()
        below = after[after < ratio[c].loc["1913"]]
        back_each[c] = None if below.index[-1] == after.index[-1] else str(int(below.index[-1]) + 1)
    us_avg = ratio["United States"].rolling(3).mean().loc["1950":]
    facts["back_each"] = back_each
    facts["us_back_three_year_average"] = us_avg[us_avg >= ratio["United States"].loc["1913"]].index[0]
    facts["uk_max_after_1946"] = (ratio["United Kingdom"].loc["1946":].idxmax(), round(ratio["United Kingdom"].loc["1946":].max(), 4))
    facts["four_1950"] = ratio.loc["1950", FOUR].round(3).to_dict()
    facts["four_2025"] = ratio.loc["2025", FOUR].round(3).to_dict()
    out["fg-back"] = {
        "type": "tabs",
        "title": "Exports of four economies as a share of their GDP, to 2025",
        "subtitle": "Exports of goods and services, share of GDP at current prices, 1870 to 2025",
        "note": [
            "Germany's figures cover the German Empire to 1913, Germany between the wars, West Germany from 1949 and united Germany from 1991. The years 1918 and 1944 to 1947 are missing, and the peak of 1923 is the year of the hyperinflation, when GDP in marks was hard to measure.",
            "In 1913 exports were 34% of GDP in Britain, 23% in Germany, 21% in France and 7% in the United States. Britain passed its level of 1913 briefly in 1920. After 1945 it came closest in 2022, at 34.1%.",
        ],
        "source": GMD,
        "tabs": [
            tab("Britain and Germany", line("Exports of Britain and Germany as a share of GDP", ratio.loc["1870":"2025", ["United Kingdom", "Germany"]], {"United Kingdom": "United Kingdom", "Germany": "Germany"}, "percent",
                                            markers=[{"x": "1913", "label": "1913"}, {"x": "1945", "label": "1945"}])),
            tab("France and the United States", line("Exports of France and the United States as a share of GDP", ratio.loc["1870":"2025", ["France", "United States"]], {"France": "France", "United States": "United States"}, "percent",
                                                     markers=[{"x": "1913", "label": "1913"}, {"x": "1945", "label": "1945"}])),
        ],
    }

    # 5. then and now: the world after 2008, every economy with data from 1990 to 2025
    now_countries = complete(exports_usd, gdp_usd, 1990, 2025)
    now_years = [str(y) for y in range(1990, 2026)]
    now = exports_usd.loc[now_years, now_countries].sum(axis=1) / gdp_usd.loc[now_years, now_countries].sum(axis=1)
    facts["now_n"] = len(now_countries)
    facts["now_gdp_2025_trillions"] = round(gdp_usd.loc["2025", now_countries].sum() / 1e6, 1)
    facts["now_1990"] = round(now.loc["1990"], 4)
    facts["now_2008"] = round(now.loc["2008"], 4)
    facts["now_2009"] = round(now.loc["2009"], 4)
    facts["now_peak"] = (now.idxmax(), round(now.max(), 4))
    facts["now_2022"] = round(now.loc["2022"], 4)
    facts["now_2025"] = round(now.loc["2025"], 4)
    facts["now_mean_2009_2025"] = round(now.loc["2009":"2025"].mean(), 4)
    out["fg-now"] = {
        "type": "line",
        "title": "World exports as a share of world GDP",
        "subtitle": f"Exports of goods and services against GDP, both in US dollars, {len(now_countries)} economies, 1990 to 2025",
        "note": [
            f"The {len(now_countries)} economies are all those with exports and GDP in every year from 1990 to 2025. Together they made ${facts['now_gdp_2025_trillions']:.0f} trillion of output in 2025, close to the whole world economy.",
            "Exports and GDP are both at current prices, so years of high oil and food prices, such as 2008 and 2022, lift the ratio.",
        ],
        "source": GMD,
        **{k: v for k, v in line("World exports as a share of world GDP", pd.DataFrame({"World": now}), {"World": "Exports, share of GDP"}, "percent",
                                 markers=[{"x": "2001", "label": "China joins WTO"}, {"x": "2008", "label": "2008"}]).items() if k != "title"},
    }

    return out, facts


def main() -> None:
    out, facts = charts()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": out}, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(facts, indent=1, default=str, ensure_ascii=False))


if __name__ == "__main__":
    main()
