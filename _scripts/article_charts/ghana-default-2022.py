"""The charts of /articles/ghana-default-2022.

Writes assets/data/article-charts/ghana-default-2022.json and nothing else.
The daily price of a US dollar in Ghanaian cedis (USDGHS) and in Kenyan shillings (USDKES) comes
from FinancialModelingPrep through the Finance Toolkit's Toolkit class (needs
FINANCIAL_MODELING_PREP_API_KEY in the environment). Government debt (Global Macro Database),
reserves (World Bank) and monthly inflation (IMF) come from the Toolkit's Economics module.

    set -a; . /etc/personal-brand/finance-toolkit.env; set +a
    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/ghana-default-2022.py
"""

import json
import logging
import os
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from financetoolkit import Economics, Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "ghana-default-2022"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

FX = "Daily closing exchange rates via FinancialModelingPrep"
GMD = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
RESERVES = "World Bank, total reserves including gold (FI.RES.TOTL.CD) and in months of imports (FI.RES.TOTL.MO)"
CPI = "International Monetary Fund, Consumer Price Index (Ghana Statistical Service)"
CPI_KE = "International Monetary Fund, Consumer Price Index (Kenya National Bureau of Statistics)"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(title, frame, names, fmt, digits=4, kind="line", **extra) -> dict:
    """A chart of the named columns of frame (column: legend name)."""
    out = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    out.update(extra)
    return out


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def markers(*pairs) -> list:
    return [{"x": x, "label": label} for x, label in pairs]


def on_axis(series: pd.Series, date: str) -> str:
    """The first date of a daily series on or after date, as it appears on the chart's axis."""
    return series.loc[date:].index[0].strftime("%Y-%m-%d")


def days(series: pd.Series) -> pd.Series:
    series = series.copy()
    series.index = series.index.strftime("%Y-%m-%d")
    return series


def clean(close: pd.Series) -> pd.Series:
    """Drops the few closes that are clearly misprinted (such as 14.50 for 12.50 on 1 October 2025),
    more than about 10% away from the median of the five days around them."""
    ratio = close / close.rolling(5, center=True, min_periods=3).median()
    return close[ratio.between(0.9, 1.12)]


def dollar(ticker: str, start: str) -> pd.Series:
    """The price of one US dollar in the local currency, daily close, to 31 December 2025."""
    toolkit = Toolkit(
        [ticker],
        api_key=os.environ["FINANCIAL_MODELING_PREP_API_KEY"],
        start_date=start,
        end_date="2025-12-31",
        benchmark_ticker=None,
        enforce_source="FinancialModelingPrep",
    )
    close = toolkit.get_historical_data()["Close"].dropna().squeeze()
    close.index = close.index.to_timestamp()
    close = close.sort_index().astype(float)
    dropped = close.index.difference(clean(close).index)
    print(ticker, "dropped", {d.strftime("%Y-%m-%d"): close.loc[d] for d in dropped})
    return clean(close)


def as_text(series: pd.Series) -> pd.Series:
    series = series.astype(float).copy()
    series.index = series.index.astype(str)
    return series


def charts() -> dict:
    out = {}
    economics = Economics(start_date="2000-01-01", end_date="2025-12-31")
    cedi = dollar("USDGHS", "2019-01-01")
    shilling = dollar("USDKES", "2021-01-01")

    inflation = as_text(economics.get_inflation_rate(countries=["Ghana", "Kenya"], period="monthly")["Ghana"])
    inflation_ke = as_text(economics.get_inflation_rate(countries=["Kenya"], period="monthly")["Kenya"])
    debt = as_text(economics.get_government_debt_to_gdp_ratio(countries="Ghana")["Ghana"])
    reserves = as_text(economics.get_foreign_exchange_reserves(countries="Ghana")["Ghana"]) / 1_000
    cover = as_text(economics.get_reserves_import_cover(countries="Ghana")["Ghana"])

    # 1. Government debt to GDP, 2006 to 2022
    owed = debt.loc["2006":"2022"].to_frame("Debt")
    out["gh22-debt"] = {
        **chart(
            "Government debt of Ghana",
            owed,
            {"Debt": "Government debt"},
            "percent",
            kind="bar",
            markers=markers(("2007", "First Eurobond"), ("2020", "Pandemic")),
        ),
        "subtitle": "Gross government debt, share of GDP, yearly, 2006 to 2022",
        "note": [
            f"Debt was {debt.loc['2006']:.0%} of GDP in 2006, {debt.loc['2019']:.0%} in 2019 and {debt.loc['2022']:.0%} in 2022. It includes what the government owed at home in cedis and abroad in dollars.",
        ],
        "source": GMD,
    }

    # 2. The cedi, daily, 2021 to 2023
    fall = cedi.loc["2021-01-01":"2023-12-31"]
    out["gh22-cedi"] = {
        **chart(
            "Price of one US dollar in cedis",
            days(fall).to_frame("Dollar"),
            {"Dollar": "Cedis per US dollar"},
            "number",
            2,
            markers=markers(
                (on_axis(fall, "2022-07-01"), "Turns to the IMF"),
                (on_axis(fall, "2022-12-19"), "Payments stopped"),
                (on_axis(fall, "2023-05-17"), "IMF loan"),
            ),
        ),
        "subtitle": "Cedis per US dollar, daily close, January 2021 to December 2023",
        "note": [
            f"A dollar cost {cedi.loc[:'2021-12-31'].iloc[-1]:.2f} cedis at the end of 2021 and {cedi.loc['2022'].max():.2f} on {cedi.loc['2022'].idxmax():%-d %B %Y}, the highest close of 2022: the cedi had lost {1 - cedi.loc[:'2021-12-31'].iloc[-1] / cedi.loc['2022'].max():.0%} of its value in dollars. At the end of 2022 a dollar cost {cedi.loc[:'2022-12-31'].iloc[-1]:.2f} cedis, and at the end of 2023 {cedi.loc[:'2023-12-31'].iloc[-1]:.2f}.",
            "The rates are market closes and move in round steps on many days. Two misprinted closes, on 4 October 2024 and 1 October 2025, are left out.",
        ],
        "source": FX,
    }

    # 3. Inflation, monthly: 2021 to 2023 and 2019 to 2025
    short = inflation.loc["2021-01":"2023-12"].to_frame("Inflation")
    long = inflation.loc["2019-01":"2025-12"].to_frame("Inflation")
    out["gh22-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in Ghana",
        "subtitle": "Change in consumer prices on the same month a year earlier, monthly, 2021 to 2023 and 2019 to 2025",
        "note": [
            f"Inflation was {inflation.loc['2021-12']:.1%} in December 2021 and {inflation.loc['2022-12']:.1%} in December 2022, the highest in the chart. The statistics office reported 54.1% for that month; the monthly index collected by the IMF gives a slightly lower rate.",
            f"It was {inflation.loc['2023-12']:.1%} in December 2023, {inflation.loc['2024-12']:.1%} in December 2024 and {inflation.loc['2025-12']:.1%} in December 2025.",
        ],
        "source": CPI,
        "tabs": [
            tab(
                "2021 to 2023",
                chart(
                    "Consumer price inflation in Ghana",
                    short,
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2022-07", "Turns to the IMF"), ("2022-12", "Payments stopped"), ("2023-05", "IMF loan")),
                ),
            ),
            tab(
                "2019 to 2025",
                chart(
                    "Consumer price inflation in Ghana",
                    long,
                    {"Inflation": "Inflation"},
                    "percent",
                    markers=markers(("2022-12", "Payments stopped"), ("2024-10", "Eurobond deal")),
                ),
            ),
        ],
    }

    # 4. Reserves, 2015 to 2025: billions of dollars and months of imports
    held = reserves.loc["2015":"2025"].to_frame("Reserves")
    months = cover.loc["2015":"2025"].to_frame("Months")
    out["gh22-reserves"] = {
        "type": "tabs",
        "title": "Foreign exchange reserves of Ghana",
        "subtitle": "Total reserves including gold at the end of each year, billions of US dollars and months of imports, 2015 to 2025",
        "note": [
            f"Reserves were ${reserves.loc['2021']:.1f} billion at the end of 2021, ${reserves.loc['2022']:.1f} billion at the end of 2022 and ${reserves.loc['2023']:.1f} billion at the end of 2023, the lowest in the chart. At the end of 2025 they were ${reserves.loc['2025']:.1f} billion.",
            f"In months of imports, the measure most often used for a country's buffer, they went from {cover.loc['2021']:.1f} months in 2021 to {cover.loc['2023']:.1f} in 2023 and {cover.loc['2025']:.1f} in 2025. They include gold, which the Bank of Ghana bought in large amounts from 2021 on.",
        ],
        "source": RESERVES,
        "tabs": [
            tab(
                "Billions of dollars",
                chart(
                    "Foreign exchange reserves of Ghana",
                    held,
                    {"Reserves": "Reserves"},
                    "billions",
                    2,
                    kind="bar",
                    markers=markers(("2022", "Payments stopped"), ("2024", "Eurobond deal")),
                ),
            ),
            tab(
                "Months of imports",
                chart(
                    "Reserves in months of imports",
                    months,
                    {"Months": "Months of imports"},
                    "number",
                    2,
                    kind="bar",
                    markers=markers(("2022", "Payments stopped"), ("2024", "Eurobond deal")),
                ),
            ),
        ],
    }

    # 5. Then and Now: the cedi and the Kenyan shilling, value in dollars, 31 December 2021 = 100, weekly
    start = "2021-12-31"
    gh = cedi.loc[:start].iloc[-1] / cedi.loc["2022-01-01":"2025-12-31"] * 100
    ke = shilling.loc[:start].iloc[-1] / shilling.loc["2022-01-01":"2025-12-31"] * 100
    both = pd.DataFrame({"Ghana": gh, "Kenya": ke}).ffill()
    weekly = both.groupby(both.index.to_period("W-FRI")).tail(1)
    weekly.index = weekly.index.strftime("%Y-%m-%d")
    first_day = pd.DataFrame({"Ghana": [100.0], "Kenya": [100.0]}, index=[start])
    weekly = pd.concat([first_day, weekly])
    prices = pd.DataFrame({"Ghana": inflation.loc["2021-01":"2025-12"], "Kenya": inflation_ke.loc["2021-01":"2025-12"]})
    gh_week = weekly["Ghana"]
    out["gh22-then"] = {
        "type": "tabs",
        "title": "The cedi and the Kenyan shilling",
        "subtitle": "Value of the currency in US dollars, weekly close, 31 December 2021 = 100, to 31 December 2025, and the change in consumer prices on a year earlier, monthly, 2021 to 2025",
        "note": [
            f"A dollar cost {shilling.loc[:start].iloc[-1]:.2f} shillings at the end of 2021, {shilling.loc['2024-01'].max():.2f} at the highest close of January 2024 and {shilling.loc[:'2024-03-31'].iloc[-1]:.2f} at the end of March 2024. On 31 December 2025 it cost {shilling.iloc[-1]:.2f} shillings and {cedi.iloc[-1]:.2f} cedis.",
            f"At the end of 2025 the shilling was worth {weekly['Kenya'].iloc[-1]:.0f} and the cedi {weekly['Ghana'].iloc[-1]:.0f} (31 December 2021 = 100). The lowest weekly value of the cedi was {weekly['Ghana'].min():.0f}, and of the shilling {weekly['Kenya'].min():.0f}.",
        ],
        "source": f"{FX}; {CPI}; {CPI_KE}",
        "tabs": [
            tab(
                "Currencies",
                chart(
                    "Value of the currency in US dollars",
                    weekly,
                    {"Ghana": "Ghanaian cedi", "Kenya": "Kenyan shilling"},
                    "number",
                    1,
                    markers=markers(
                        (gh_week.index[gh_week.index >= "2022-12-19"][0], "Ghana stops paying"),
                        (gh_week.index[gh_week.index >= "2024-02-07"][0], "Kenya's new bond"),
                    ),
                ),
            ),
            tab(
                "Inflation",
                chart(
                    "Consumer price inflation in Ghana and Kenya",
                    prices,
                    {"Ghana": "Ghana", "Kenya": "Kenya"},
                    "percent",
                    markers=markers(("2022-12", "Ghana stops paying"), ("2024-02", "Kenya's new bond")),
                ),
            ),
        ],
    }

    # numbers for the text
    print("debt", debt.loc["2006":"2025"].round(3).to_dict())
    print("cedi end 2021", cedi.loc[:"2021-12-31"].iloc[-1], "max 2022", cedi.loc["2022"].max(), cedi.loc["2022"].idxmax())
    print("cedi end 2022", cedi.loc[:"2022-12-31"].iloc[-1], "end 2023", cedi.loc[:"2023-12-31"].iloc[-1], "end 2024", cedi.loc[:"2024-12-31"].iloc[-1], "end 2025", cedi.iloc[-1])
    print("cedi max overall", cedi.max(), cedi.idxmax(), "2025 max", cedi.loc["2025"].max(), cedi.loc["2025"].idxmax(), "min 2025", cedi.loc["2025"].min(), cedi.loc["2025"].idxmin())
    print("cedi 2022 lost to max", 1 - cedi.loc[:"2021-12-31"].iloc[-1] / cedi.loc["2022"].max(), "lost to end 2022", 1 - cedi.loc[:"2021-12-31"].iloc[-1] / cedi.loc[:"2022-12-31"].iloc[-1])
    print("cedi gain 2025 value in dollars", cedi.loc[:"2024-12-31"].iloc[-1] / cedi.iloc[-1] - 1, "from 2025 max", cedi.loc["2025"].max() / cedi.iloc[-1] - 1)
    print("cedi 2021 to 2025 lost", 1 - cedi.loc[:"2021-12-31"].iloc[-1] / cedi.iloc[-1], "2019 start", cedi.iloc[0])
    print("inflation", inflation.loc[["2021-12", "2022-06", "2022-12", "2023-06", "2023-12", "2024-12", "2025-06", "2025-12"]].round(3).to_dict())
    print("inflation max", inflation.max(), inflation.idxmax())
    print("kenya inflation max 2021-2025", inflation_ke.loc["2021":"2025"].max(), inflation_ke.loc["2021":"2025"].idxmax(), "dec 2025", inflation_ke.loc["2025-12"])
    print("reserves", reserves.loc["2015":"2025"].round(2).to_dict())
    print("cover", cover.loc["2015":"2025"].round(2).to_dict())
    print("shilling end 2021", shilling.loc[:start].iloc[-1], "max", shilling.max(), shilling.idxmax(), "end mar 2024", shilling.loc[:"2024-03-31"].iloc[-1], "end 2025", shilling.iloc[-1])
    print("shilling gain jan max to end mar 2024 value", shilling.loc["2024-01"].max() / shilling.loc[:"2024-03-31"].iloc[-1] - 1)
    print("weekly min", weekly.min().round(1).to_dict(), weekly.idxmin().to_dict(), "end", weekly.iloc[-1].round(1).to_dict())
    return out


def main() -> None:
    data = {"charts": charts()}
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(f"wrote {OUTPUT.relative_to(OUTPUT.parent.parent.parent.parent)}")
    for key, spec in data["charts"].items():
        print(key, "|", spec["note"] if "note" in spec else "")


if __name__ == "__main__":
    main()
