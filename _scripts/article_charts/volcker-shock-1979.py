"""The charts of /articles/volcker-shock-1979.

Writes assets/data/article-charts/volcker-shock-1979.json and nothing else.
The BIS, OECD and Global Macro Database series come through the Finance Toolkit without a key;
the NBER recession months and the Freddie Mac mortgage rate come from FRED and need FRED_API_KEY
in the environment.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/volcker-shock-1979.py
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

SLUG = "volcker-shock-1979"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"

BIS_RATE_SOURCE = "Bank for International Settlements, central bank policy rates"
OECD_CPI_SOURCE = "OECD, consumer price indices"
OECD_YIELD_SOURCE = "OECD, long-term interest rates"
OECD_UNEMPLOYMENT_SOURCE = "OECD, unemployment rates"
OECD_GDP_SOURCE = "OECD, quarterly national accounts"
GMDB_SOURCE = "Global Macro Database (Müller, Xu, Lehbib and Chen, 2025)"
MORTGAGE_SOURCE = "Freddie Mac, Primary Mortgage Market Survey"


def values(series, digits: int = 4) -> list:
    """A series as a JSON list, with gaps as null."""
    return [None if pd.isna(v) or np.isinf(v) else round(float(v), digits) for v in series]


def chart(kind, title, frame, names, fmt, digits=4, **extra) -> dict:
    """A line or bar chart of the named columns of frame (column: legend name)."""
    spec = {
        "type": kind,
        "title": title,
        "x": [str(label) for label in frame.index],
        "series": [{"name": name, "data": values(frame[column], digits)} for column, name in names.items()],
        "format": fmt,
    }
    spec.update(extra)
    return spec


def tab(label, spec) -> dict:
    return {**spec, "label": label}


def text_index(frame):
    frame.index = frame.index.astype(str)
    return frame


def charts() -> dict:
    out = {}
    economics = Economics(start_date="1965-01-01", end_date="1995-12-31")

    # 1. inflation: the twelve-month change of the monthly index, and the yearly rate next to two others
    index = text_index(economics.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True))
    inflation = index["United States"].pct_change(12)
    monthly = inflation.loc["1975-01":"1986-12"]
    yearly = text_index(economics.get_inflation_rate(countries=["United States", "Germany", "Japan"], period="yearly"))
    yearly_window = yearly.loc["1970":"1986"]
    out["vk-inflation"] = {
        "type": "tabs",
        "title": "Consumer price inflation in the United States",
        "subtitle": "Change of the consumer price index on the same month a year earlier, January 1975 to December 1986; and the yearly rate of the United States, Germany and Japan, 1970 to 1986",
        "note": [
            "The monthly line is the change of the OECD's monthly consumer price index for the United States over twelve months. Its highest value is 14.8% in March 1980.",
            "The yearly rate is the change of the average index of a year on that of the year before, which is why 1980 comes to 13.5% and not to the peak of the monthly line. Germany is West Germany.",
        ],
        "source": f"{OECD_CPI_SOURCE}; {GMDB_SOURCE}",
        "tabs": [
            tab("United States, monthly", chart("line", "Consumer prices, change on a year earlier", monthly.to_frame("us"), {"us": "United States"}, "percent", 4, area=True)),
            tab("Three countries, yearly", chart("line", "Consumer price inflation, yearly", yearly_window, {"United States": "United States", "Germany": "Germany", "Japan": "Japan"}, "percent", 4)),
        ],
    }

    # 2. the federal funds rate on each day, and its monthly average next to inflation
    policy_rates = text_index(economics.get_central_bank_policy_rate(period="daily"))
    funds = policy_rates["United States"].dropna()
    funds_window = funds.loc["1979-01-02":"1982-12-31"]
    funds_monthly = funds.groupby(funds.index.str[:7]).mean()
    against = pd.DataFrame({"funds": funds_monthly, "inflation": inflation}).loc["1975-01":"1986-12"]
    out["vk-rate"] = {
        "type": "tabs",
        "title": "Federal funds rate",
        "subtitle": "Effective federal funds rate, daily, 2 January 1979 to 31 December 1982; and its monthly average next to consumer price inflation, January 1975 to December 1986",
        "note": [
            "The federal funds rate is what banks pay each other for reserves overnight. For these years the Bank for International Settlements records the effective rate, the average at which the loans of a day were made, which is why the line moves every day.",
            "From 6 October 1979 to the autumn of 1982 the Federal Reserve aimed at the amount of reserves and let the rate go where the market took it. The highest day is 22.36% on 22 July 1981, and the rate closed above 20% on 21 days, between 11 December 1980 and 23 July 1981.",
            "The monthly average is the mean of the days of a month.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}",
        "tabs": [
            tab("1979 to 1982, daily", chart("line", "Effective federal funds rate, daily", funds_window.to_frame("funds"), {"funds": "Federal funds rate"}, "percent", 4)),
            tab("Against inflation, monthly", chart("line", "Federal funds rate and inflation", against, {"funds": "Federal funds rate", "inflation": "Inflation"}, "percent", 4)),
        ],
    }

    # 3. the rate after inflation, and what the long rates did
    real = (funds_monthly - inflation).loc["1975-01":"1986-12"]
    bond = text_index(economics.get_long_term_interest_rate(countries="United States", period="monthly"))["United States"]
    mortgage_weekly = text_index(economics.get_mortgage_rate_30_year())["United States"].dropna()
    mortgage = mortgage_weekly.groupby(mortgage_weekly.index.str[:7]).mean()
    long_rates = pd.DataFrame({"bond": bond, "mortgage": mortgage}).loc["1975-01":"1986-12"]
    out["vk-real"] = {
        "type": "tabs",
        "title": "Real federal funds rate",
        "subtitle": "Monthly average federal funds rate minus consumer price inflation over the previous twelve months, January 1975 to December 1986; and the yield on 10-year government bonds and the 30-year mortgage rate, monthly",
        "note": [
            "The real rate here is the funds rate of a month minus the rise in consumer prices over the twelve months before. It looks back: a lender cares about the inflation still to come, which nobody could measure at the time.",
            "The real rate was below zero in most months of 1979 and again from May to September 1980. Its highest value is 9.5% in June 1981.",
            "The bond yield is the monthly average yield on 10-year government bonds as the OECD publishes it. The mortgage rate is the average of the weekly rates on new 30-year fixed-rate loans; its highest week is 18.63% on 9 October 1981.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}; {OECD_YIELD_SOURCE}; {MORTGAGE_SOURCE}",
        "tabs": [
            tab("Real funds rate", chart("line", "Federal funds rate minus inflation", real.to_frame("real"), {"real": "Real federal funds rate"}, "percent", 4, area=True)),
            tab("Bond and mortgage rates", chart("line", "10-year bond yield and 30-year mortgage rate", long_rates, {"bond": "10-year bond yield", "mortgage": "30-year mortgage rate"}, "percent", 4)),
        ],
    }

    # 4. the cost: unemployment and output per quarter
    unemployment = text_index(economics.get_unemployment_rate(countries="United States", period="quarterly"))["United States"]
    unemployment_window = unemployment.loc["1978Q1":"1986Q4"]
    growth = text_index(economics.get_gross_domestic_product_growth(countries="United States"))["United States"]
    growth_window = growth.loc["1978Q1":"1986Q4"]
    # real GDP as an index, 1979Q4 = 100, from the quarterly growth rates
    level = (1 + growth.loc["1978Q1":"1986Q4"]).cumprod()
    level = level / level.loc["1979Q4"] * 100
    recession = text_index(economics.get_recession_indicator())["United States"]
    recession.index = recession.index.str[:7]
    out["vk-cost"] = {
        "type": "tabs",
        "title": "Unemployment and output in the United States",
        "subtitle": "Unemployment rate, share of the labour force, quarterly average, first quarter of 1978 to fourth quarter of 1986; and real GDP, change on the previous quarter and level with the fourth quarter of 1979 = 100",
        "note": [
            "The unemployment rate is the quarterly average of the seasonally adjusted monthly rate. Its highest value is 10.7% in the fourth quarter of 1982; the highest single month in the official monthly series, 10.8%, falls in the same quarter.",
            "The National Bureau of Economic Research dates two recessions in these years: from the peak of January 1980 to the trough of July 1980, and from July 1981 to November 1982. That is 22 months of recession in three years.",
            "Growth is the change of real GDP on the previous quarter, not at an annual rate.",
        ],
        "source": f"{OECD_UNEMPLOYMENT_SOURCE}; {OECD_GDP_SOURCE}",
        "tabs": [
            tab("Unemployment", chart("line", "Unemployment rate, quarterly", unemployment_window.to_frame("u"), {"u": "Unemployment rate"}, "percent", 4, area=True)),
            tab("GDP growth", chart("bar", "Real GDP, change on the previous quarter", growth_window.to_frame("g"), {"g": "Real GDP growth"}, "percent", 4)),
            tab("GDP level", chart("line", "Real GDP, fourth quarter of 1979 = 100", level.to_frame("l"), {"l": "Real GDP"}, "number", 1)),
        ],
    }

    # 5. the misery index and its two parts
    yearly_unemployment = text_index(economics.get_unemployment_rate(countries="United States", period="yearly"))["United States"]
    misery = text_index(economics.get_misery_index(countries="United States"))["United States"]
    parts = pd.DataFrame({"unemployment": yearly_unemployment, "inflation": yearly["United States"], "misery": misery}).loc["1970":"1990"]
    out["vk-misery"] = {
        "type": "tabs",
        "title": "Misery index of the United States",
        "subtitle": "Unemployment rate plus consumer price inflation, yearly, 1970 to 1990",
        "note": [
            "The misery index adds the unemployment rate of a year to its inflation rate. Arthur Okun proposed it as one number for the two things economic policy tries to keep low. It weighs a point of unemployment the same as a point of inflation, which is a choice and not a finding.",
            "Its highest value in these years is 20.7% in 1980: 7.2% unemployment and 13.5% inflation.",
        ],
        "source": GMDB_SOURCE,
        "tabs": [
            tab("Two parts", chart("bar", "Unemployment rate and inflation", parts, {"unemployment": "Unemployment rate", "inflation": "Inflation"}, "percent", 4, stack=True)),
            tab("Index", chart("line", "Misery index", parts, {"misery": "Misery index"}, "percent", 4, area=True)),
        ],
    }

    # 6. then and now: the inflation of 2021 to 2024
    later = Economics(start_date="2015-01-01", end_date="2024-12-31")
    index_later = text_index(later.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True))
    inflation_later = index_later["United States"].pct_change(12)
    policy_later = text_index(later.get_central_bank_policy_rate(period="daily"))["United States"].dropna()
    policy_later_monthly = policy_later.groupby(policy_later.index.str[:7]).mean()
    unemployment_later = text_index(later.get_unemployment_rate(countries="United States", period="monthly"))["United States"]
    recession_later = text_index(later.get_recession_indicator())["United States"]
    recession_later.index = recession_later.index.str[:7]
    real_later = policy_later_monthly - inflation_later
    window = pd.DataFrame({"policy": policy_later_monthly, "inflation": inflation_later, "unemployment": unemployment_later, "real": real_later}).loc["2021-01":"2024-12"]

    def path(series, peak, before=12, after=30):
        months = list(series.index)
        position = months.index(peak)
        part = series.iloc[position - before : position + after + 1]
        return pd.Series(part.to_numpy(), index=range(-before, after + 1))

    paths = pd.DataFrame({"1980": path(inflation, "1980-03"), "2022": path(inflation_later, "2022-06")})

    # where it stands: the policy rate and inflation from 1979 to December 2025
    longest = Economics(start_date="1965-01-01", end_date="2025-12-31")
    index_long = text_index(longest.get_consumer_price_index(countries="United States", period="monthly", oecd_source=True))
    inflation_long = index_long["United States"].pct_change(12)
    policy_long = text_index(longest.get_central_bank_policy_rate(period="daily"))["United States"].dropna()
    policy_long_monthly = policy_long.groupby(policy_long.index.str[:7]).mean()
    since_1979 = pd.DataFrame({"policy": policy_long_monthly, "inflation": inflation_long}).loc["1979-01":"2025-12"]
    real_paths = pd.DataFrame({"1980": path(funds_monthly - inflation, "1980-03"), "2022": path(real_later, "2022-06")})
    out["vk-then-now"] = {
        "type": "tabs",
        "title": "Inflation, the policy rate and unemployment in the United States",
        "subtitle": "Consumer price inflation, the Federal Reserve's policy rate and the unemployment rate, monthly, January 2021 to December 2024; inflation and the real policy rate around the peaks of March 1980 and June 2022, from 12 months before to 30 months after; and inflation and the policy rate, monthly, January 1979 to December 2025",
        "note": [
            "The policy rate of 2021 to 2024 is the middle of the Federal Reserve's target range for the federal funds rate, as a monthly average of the daily series. Its highest value, 5.375%, is the range of 5.25% to 5.5% that held from 27 July 2023 to 18 September 2024.",
            "Month 0 of the last two tabs is the month in which the twelve-month rise in consumer prices was highest: March 1980 (14.8%) and June 2022 (9.1%). The line of 2022 ends in December 2024.",
            "The real policy rate is the policy rate of a month minus the rise in consumer prices over the twelve months before.",
            "In the last tab the policy rate is the effective federal funds rate up to 1985 and the Federal Reserve's target from 1986, the middle of the target range from December 2008, as the Bank for International Settlements records them, averaged per month. Inflation for October 2025 is missing because no consumer price index was published for that month.",
        ],
        "source": f"{BIS_RATE_SOURCE}; {OECD_CPI_SOURCE}; {OECD_UNEMPLOYMENT_SOURCE}",
        "tabs": [
            tab("2021 to 2024", chart("line", "Inflation, policy rate and unemployment", window, {"inflation": "Inflation", "policy": "Policy rate", "unemployment": "Unemployment rate"}, "percent", 4)),
            tab("Inflation from its peak", chart("line", "Inflation around its peaks of 1980 and 2022", paths, {"1980": "1980", "2022": "2022"}, "percent", 4, xname="Months from the peak of inflation")),
            tab("Real policy rate", chart("line", "Real policy rate around the peaks of 1980 and 2022", real_paths, {"1980": "1980", "2022": "2022"}, "percent", 4, xname="Months from the peak of inflation")),
            tab("1979 to 2025", chart("line", "Inflation and the policy rate, 1979 to 2025", since_1979, {"inflation": "Inflation", "policy": "Policy rate"}, "percent", 4)),
        ],
    }

    # the numbers the text uses
    above = funds[funds > 0.20]
    base = yearly_unemployment["1979"]
    excess = (yearly_unemployment.loc["1980":"1985"] - base).clip(lower=0)
    fall = yearly.loc["1980", "United States"] - yearly.loc["1983", "United States"]
    quarterly_later = unemployment_later.loc["2021-01":"2024-12"]
    facts = {
        "monthly inflation peak": (monthly.idxmax(), monthly.max()),
        "monthly inflation": {d: round(inflation[d], 4) for d in ("1976-12", "1978-12", "1979-08", "1979-09", "1979-10", "1979-12", "1980-03", "1980-12", "1981-09", "1981-12", "1982-07", "1982-10", "1982-12", "1983-07", "1983-12", "1984-12", "1985-12", "1986-12")},
        "monthly inflation low 1975-86": (monthly.idxmin(), monthly.min(), monthly.loc["1976-01":"1978-12"].idxmin(), monthly.loc["1976-01":"1978-12"].min(), monthly.loc["1983-01":"1985-12"].idxmin(), monthly.loc["1983-01":"1985-12"].min()),
        "months above 10%": (int((monthly > 0.10).sum()), monthly[monthly > 0.10].index[0], monthly[monthly > 0.10].index[-1]),
        "inflation average 1983-86 / 1975-78": (monthly.loc["1983-01":"1986-12"].mean(), monthly.loc["1975-01":"1978-12"].mean()),
        "yearly inflation": yearly_window.round(4).T.to_dict(),
        "funds days": {d: round(funds[d], 4) for d in ("1979-08-06", "1979-10-05", "1979-10-08", "1979-10-09", "1979-10-22", "1979-12-31", "1980-03-14", "1980-03-31", "1980-04-03", "1980-06-25", "1980-07-31", "1980-12-31", "1981-01-02", "1981-07-22", "1981-12-31", "1982-06-30", "1982-08-20", "1982-10-08", "1982-12-31") if d in funds.index},
        "funds max": (funds.idxmax(), funds.max(), funds.loc[:"1979-10-05"].idxmax(), funds.loc[:"1979-10-05"].max()),
        "funds above 20%": (len(above), above.index[0], above.index[-1], above.groupby(above.index.str[:7]).count().to_dict()),
        "funds 1980 high and low": (funds.loc["1980-01-01":"1980-06-30"].idxmax(), funds.loc["1980-01-01":"1980-06-30"].max(), funds.loc["1980-04-01":"1980-12-31"].idxmin(), funds.loc["1980-04-01":"1980-12-31"].min()),
        "funds 1982 low": (funds.loc["1982-01-01":"1982-12-31"].idxmin(), funds.loc["1982-01-01":"1982-12-31"].min()),
        "funds daily change, std by year": {y: round(funds.diff().loc[f"{y}-01-01":f"{y}-12-31"].std(), 4) for y in ("1978", "1979", "1980", "1981", "1982", "1983")},
        "funds range Jan-Sep 1979 / Oct 1979-Sep 1982": (funds.loc["1979-01-02":"1979-10-05"].min(), funds.loc["1979-01-02":"1979-10-05"].max(), funds.loc["1979-10-09":"1982-09-30"].min(), funds.loc["1979-10-09":"1982-09-30"].max()),
        "funds monthly": funds_monthly.loc["1979-01":"1983-06"].round(4).to_dict(),
        "funds monthly max": (funds_monthly.idxmax(), funds_monthly.max()),
        "real": real.loc["1979-01":"1984-12"].round(4).to_dict(),
        "real max/min": (real.idxmax(), real.max(), real.loc["1979-01":"1980-12"].idxmin(), real.loc["1979-01":"1980-12"].min()),
        "real negative months 1979": (int((real.loc["1979-01":"1979-12"] < 0).sum()), list(real.loc["1979-01":"1980-12"][real.loc["1979-01":"1980-12"] < 0].index)),
        "real averages": {"1975-78": real.loc["1975-01":"1978-12"].mean(), "1979-01 to 1979-09": real.loc["1979-01":"1979-09"].mean(), "1981-82": real.loc["1981-01":"1982-12"].mean(), "1983-86": real.loc["1983-01":"1986-12"].mean()},
        "bond": {d: round(bond[d], 4) for d in ("1979-09", "1980-03", "1980-06", "1981-09", "1981-10", "1982-06", "1982-12", "1983-12", "1986-12")},
        "bond max": (bond.loc["1975-01":"1986-12"].idxmax(), bond.loc["1975-01":"1986-12"].max()),
        "bond real 1981-09 / 1983-12 / 1984-06": (bond["1981-09"] - inflation["1981-09"], bond["1983-12"] - inflation["1983-12"], bond["1984-06"] - inflation["1984-06"]),
        "mortgage": {d: round(mortgage[d], 4) for d in ("1979-09", "1981-10", "1982-12", "1983-12", "1986-12")},
        "mortgage max": (mortgage_weekly.idxmax(), mortgage_weekly.max(), mortgage.idxmax(), mortgage.max()),
        "unemployment q": unemployment_window.round(4).to_dict(),
        "unemployment max": (unemployment_window.idxmax(), unemployment_window.max(), unemployment.loc["1965Q1":"1995Q4"].idxmax()),
        "unemployment back under 7.5 / 6": (unemployment.loc["1983Q1":][unemployment.loc["1983Q1":] < 0.075].index[0], unemployment.loc["1983Q1":][unemployment.loc["1983Q1":] <= 0.06].index[0]),
        "growth q": growth_window.loc[:"1984Q4"].round(4).to_dict(),
        "level": level.round(1).to_dict(),
        "level low": (level.loc["1980Q1":"1983Q4"].idxmin(), level.loc["1980Q1":"1983Q4"].min(), level["1981Q3"], level["1982Q4"], level["1982Q4"] / level["1981Q3"] - 1, level["1982Q4"] / level["1979Q4"] - 1),
        "recession months": (int(recession.loc["1980-01":"1982-12"].sum()), list(recession.loc["1979-06":"1983-06"][recession.loc["1979-06":"1983-06"] == 1].index[[0, 5, 6, -1]])),
        "parts": parts.round(4).T.to_dict(),
        "misery max": (parts["misery"].idxmax(), parts["misery"].max(), parts["misery"].loc["1981":].idxmin(), parts["misery"].loc["1981":].min()),
        "sacrifice": {"base 1979": base, "excess by year": excess.round(4).to_dict(), "sum": excess.sum(), "inflation fall 1980-83": fall, "ratio": excess.sum() / fall},
        "later inflation": {d: round(inflation_later[d], 4) for d in ("2021-03", "2021-12", "2022-03", "2022-06", "2022-12", "2023-06", "2023-12", "2024-09", "2024-12")},
        "later inflation peak": (inflation_later.loc["2021-01":].idxmax(), inflation_later.loc["2021-01":].max()),
        "later policy changes": policy_later.loc["2021-12-01":][policy_later.loc["2021-12-01":].diff() != 0].to_dict(),
        "later policy monthly": policy_later_monthly.loc["2022-01":"2024-12"].round(5).to_dict(),
        "later unemployment": (quarterly_later.idxmin(), quarterly_later.min(), quarterly_later.loc["2022-03":].idxmax(), quarterly_later.loc["2022-03":].max(), quarterly_later["2022-03"], quarterly_later["2022-06"], quarterly_later["2024-12"]),
        "later real": window["real"].round(4).to_dict(),
        "later real max/min": (window["real"].idxmax(), window["real"].max(), window["real"].idxmin(), window["real"].min(), window["real"][window["real"] > 0].index[0]),
        "later recession months 2021-24": int(recession_later.loc["2021-01":"2024-12"].sum()),
        "paths": paths.loc[[-12, -6, 0, 6, 12, 18, 24, 30]].round(4).to_dict(),
        "real paths": real_paths.loc[[-12, -6, 0, 6, 12, 15, 18, 24, 30]].round(4).to_dict(),
        "path fall after 30 months": (paths.loc[0] - paths.loc[30]).round(4).to_dict(),
        "path months": ("1980-03 + 30 = 1982-09", inflation["1982-09"], "2022-06 + 30 = 2024-12", inflation_later["2024-12"]),
        "counts": (len(funds_window), len(monthly), len(unemployment_window)),
        "since 1979, December 2025": (since_1979.index[-1], since_1979["policy"].iloc[-1], since_1979["inflation"].iloc[-1]),
        "since 1979, inflation average 1983-2019 / 2025": (since_1979["inflation"].loc["1983-01":"2019-12"].mean(), since_1979["inflation"].loc["2025-01":"2025-12"].mean()),
        "since 1979, policy max after 1985 / months above 10% after 1985": (since_1979["policy"].loc["1985-01":].idxmax(), since_1979["policy"].loc["1985-01":].max(), int((since_1979["policy"].loc["1985-01":] > 0.10).sum())),
        "since 1979, inflation max after 1983": (since_1979["inflation"].loc["1983-01":].idxmax(), since_1979["inflation"].loc["1983-01":].max()),
        "since 1979 tail": since_1979.tail(14).round(4).to_dict(),
    }
    for name, value in facts.items():
        print(name, value)
    return out


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts()}, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
