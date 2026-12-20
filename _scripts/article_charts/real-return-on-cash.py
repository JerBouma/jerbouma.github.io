"""The charts of /articles/real-return-on-cash.

Writes assets/data/article-charts/real-return-on-cash.json and nothing else.

- The yearly total returns on short-term government bills of sixteen countries, nominal and after inflation, from
  the Jorda-Schularick-Taylor Macrohistory Database, 1871 to 2020
  (`Economics.get_long_run_asset_returns(asset_class="bills", real=...)`).
- For the United States from 2021 to 2025: the US Treasury's 3-month bill yield (`FixedIncome.get_treasury_rates`),
  monthly averages compounded over the year, after the yearly average of the consumer price index
  (`Economics.get_consumer_price_index`), the same way the database deflates its returns.

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/real-return-on-cash.py
"""

import json
import logging
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

from financetoolkit import Economics, FixedIncome  # noqa: E402

SLUG = "real-return-on-cash"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
US_SOURCE = ("Jordà, Schularick and Taylor, Macrohistory Database (R6), to 2020; US Treasury 3-month bill yield and "
             "BLS consumer prices from 2021; data to 31 December 2025")
JST = "Jordà, Schularick and Taylor, Macrohistory Database (R6), returns on bills, data to 2020"
LICENCE = "The Macrohistory Database is used under its non-commercial licence (CC BY-NC-SA 4.0). It ends in 2020."
NAMES = {"United Kingdom": "UK", "United States": "US"}


def r(values, digits=4):
    return [None if pd.isna(v) else round(float(v), digits) for v in values]


def compounded(returns):
    returns = returns.dropna()
    return (1 + returns).prod() ** (1 / len(returns)) - 1 if len(returns) else np.nan


def years(frame):
    frame.index = [int(str(year)[:4]) for year in frame.index]
    return frame


def load():
    economics = Economics(start_date="1870-01-01", end_date="2020-12-31")
    real = years(economics.get_long_run_asset_returns(asset_class="bills", real=True, accept_licence=True, rounding=None).astype(float))
    nominal = years(economics.get_long_run_asset_returns(asset_class="bills", real=False, accept_licence=True, rounding=None).astype(float))
    shares = years(economics.get_long_run_asset_returns(asset_class="equity", real=True, accept_licence=True, rounding=None).astype(float))
    bonds = years(economics.get_long_run_asset_returns(asset_class="bonds", real=True, accept_licence=True, rounding=None).astype(float))

    # the United States from 2021 to 2025: the 3-month Treasury bill, after the yearly average of consumer prices
    bill = FixedIncome(start_date="2020-01-01", end_date="2025-12-31").get_treasury_rates(maturities="3M")["3 Month"]
    bill.index = pd.to_datetime(bill.index.astype(str))
    bill = bill.resample("ME").mean()
    bill_return = (1 + bill / 12).groupby(bill.index.year).prod() - 1
    cpi = Economics(start_date="2019-01-01", end_date="2025-12-31").get_consumer_price_index(countries="United States", period="monthly")["United States"]
    cpi = cpi.astype(float).interpolate()  # October 2025 was not published (US government shutdown)
    cpi.index = pd.PeriodIndex(cpi.index.astype(str), freq="M")
    inflation = cpi.groupby(cpi.index.year).mean().pct_change()
    extension = pd.DataFrame({"real": (1 + bill_return) / (1 + inflation) - 1, "nominal": bill_return}).loc[2021:2025]

    us_real = pd.concat([real["United States"].dropna(), extension["real"]])
    us_nominal = pd.concat([nominal["United States"].dropna(), extension["nominal"]]).loc[us_real.index]
    us_inflation = (1 + us_nominal) / (1 + us_real) - 1
    return real, shares, bonds, us_real, us_nominal, us_inflation


def drawdown_episodes(wealth, depth=-0.10):
    episodes, peak, peak_year, current = [], wealth.iloc[0], wealth.index[0], None
    for year, value in wealth.items():
        if value >= peak:
            if current and current["loss"] < depth:
                current["back"] = int(year)
                episodes.append(current)
            current, peak, peak_year = None, value, year
        else:
            loss = value / peak - 1
            if current is None or loss < current["loss"]:
                current = {"peak": int(peak_year), "trough": int(year), "loss": float(loss)}
    if current and current["loss"] < depth:
        current["back"] = None
        episodes.append(current)
    return episodes


def main():
    real, shares, bonds, us, us_nominal, us_inflation = load()
    facts, charts = {}, {}

    # 1. The buying power of $1 in bills, and each year's real return
    wealth = (1 + us).cumprod()
    wealth = pd.concat([pd.Series({int(us.index[0]) - 1: 1.0}), wealth])
    facts.update(first=int(us.index[0]), last=int(us.index[-1]), years=len(us), compounded=compounded(us),
                 average=us.mean(), volatility=us.std(), loss_years=int((us < 0).sum()), loss_share=(us < 0).mean(),
                 end_wealth=wealth.iloc[-1], shares_volatility_to_2020=shares["United States"].std(),
                 bonds_volatility_to_2020=bonds["United States"].std(), bills_volatility_to_2020=real["United States"].std(),
                 shares_compounded_to_2020=compounded(shares["United States"]),
                 since_1926=compounded(us.loc[1926:]), since_1900=compounded(us.loc[1900:]),
                 to_1913=compounded(us.loc[:1913]), inflation_to_1913=compounded(us_inflation.loc[:1913]),
                 nominal_to_1913=compounded(us_nominal.loc[:1913]),
                 extension=us.loc[2021:].round(4).to_dict())
    charts["rrc-growth"] = {
        "type": "tabs",
        "title": "Buying power of US Treasury bills",
        "subtitle": "Real total return, after consumer price inflation, 1871 to 2025",
        "source": US_SOURCE,
        "note": [
            f"Each year the bills are rolled over at the going rate. After inflation, $1 at the start of 1871 grew to about ${wealth.iloc[-1]:.0f} by the end of 2025, {compounded(us):.1%} a year.",
            "Treasury bills were first sold in December 1929. Before that the database uses other short-term rates for the United States, such as the rate on commercial paper.",
            "From 2021 the series is the Treasury's 3-month bill yield, averaged per month and compounded over the year, after the yearly average of the consumer price index, the way the database builds its returns. " + LICENCE,
        ],
        "tabs": [
            {"label": "Buying power of $1", "type": "line", "log": True,
             "x": [str(y) for y in wealth.index], "series": [{"name": "Treasury bills", "data": r(wealth.values, 3), "area": False}],
             "format": "number"},
            {"label": "Each year", "type": "bar", "x": [str(y) for y in us.index],
             "series": [{"name": "Return after inflation", "data": r(us.values)}], "format": "percent"},
        ],
    }

    # 2. Decade by decade: the rate, inflation and what was left
    labels, d_real, d_nominal, d_inflation, d_loss = [], [], [], [], []
    for start in range(1870, 2030, 10):
        part = us.loc[start:start + 9]
        if part.empty:
            continue
        labels.append("1871 to 1879" if start == 1870 else ("2020 to 2025" if start == 2020 else f"{start}s"))
        d_real.append(compounded(part))
        d_nominal.append(compounded(us_nominal.loc[start:start + 9]))
        d_inflation.append(compounded(us_inflation.loc[start:start + 9]))
        d_loss.append(int((part < 0).sum()))
    facts.update(decades={l: (round(a, 4), round(b, 4), round(c, 4), d) for l, a, b, c, d in zip(labels, d_real, d_nominal, d_inflation, d_loss)})
    charts["rrc-decades"] = {
        "type": "tabs",
        "title": "US Treasury bills by decade",
        "subtitle": "Compounded return per year within each decade, 1871 to 2025",
        "source": US_SOURCE,
        "note": [
            "The return after inflation is the interest rate earned on the bills, net of the rise in consumer prices: (1 + rate) / (1 + inflation) - 1.",
            "The first decade starts in 1871 and the last runs from 2020 to 2025.",
        ],
        "tabs": [
            {"label": "After inflation", "type": "bar", "x": labels,
             "series": [{"name": "Return after inflation", "data": r(d_real)}], "format": "percent"},
            {"label": "Rate and inflation", "type": "bar", "x": labels,
             "series": [{"name": "Interest rate", "data": r(d_nominal)}, {"name": "Inflation", "data": r(d_inflation)}], "format": "percent"},
        ],
    }

    # 3. Losses from the previous peak of buying power
    loss = wealth / wealth.cummax() - 1
    episodes = drawdown_episodes(wealth)
    since_2009 = wealth.loc[2025] / wealth.loc[:2025].loc[2000:].max() - 1
    facts.update(episodes=episodes, loss_end_2025=float(loss.iloc[-1]), stretch_1940s=compounded(us.loc[1941:1952]),
                 stretch_2010s=compounded(us.loc[2010:2022]))
    charts["rrc-drawdown"] = {
        "type": "line",
        "title": "Loss of buying power of US Treasury bills from its previous high",
        "subtitle": "Real total return, after consumer price inflation, end of each year, 1870 to 2025",
        "source": US_SOURCE,
        "note": [
            f"The loss is the buying power of money kept in bills against its highest earlier level. Three times it fell more than a tenth: from 1915 to 1920 ({episodes[0]['loss']:.0%}, back by {episodes[0]['back']}), from 1940 to 1952 ({episodes[1]['loss']:.0%}, back by {episodes[1]['back']}) and from 2009 to 2022 ({episodes[2]['loss']:.0%}, still {abs(loss.iloc[-1]):.0%} short at the end of 2025).",
        ],
        "x": [str(y) for y in loss.index],
        "series": [{"name": "Loss from previous high", "data": r(loss.values), "area": True}],
        "markers": [{"x": "1942", "label": "Rate capped"}, {"x": "1951", "label": "Accord"},
                    {"x": "1984", "label": "Loss made back"}, {"x": "2009", "label": "Rates near zero"}],
        "format": "percent",
    }

    # 4. Did the rate follow inflation? Fisher's prediction by era, with Fama's 1953 to 1971 sample
    eras = {"1871 to 1913": (1871, 1913), "1914 to 1952": (1914, 1952), "1953 to 1971": (1953, 1971), "1972 to 2025": (1972, 2025), "1976 to 2025": (1976, 2025)}
    fisher = {}
    for label, (a, b) in eras.items():
        x, y, z = us_inflation.loc[a:b], us_nominal.loc[a:b], us.loc[a:b]
        nxt = us_inflation.shift(-1).loc[a:min(b, 2024)]
        fisher[label] = {"slope": float(np.polyfit(x, y, 1)[0]), "correlation": float(x.corr(y)),
                         "slope_next_year": float(np.polyfit(nxt, y.loc[nxt.index], 1)[0]),
                         "real_volatility": float(z.std()), "real_compounded": compounded(z), "loss_share": float((z < 0).mean())}
    facts.update(fisher=fisher)
    charts["rrc-fisher"] = {
        "type": "line",
        "title": "US Treasury bill rate and inflation",
        "subtitle": "Yearly return on bills before inflation and yearly change in consumer prices, 1871 to 2025",
        "source": US_SOURCE,
        "note": [
            f"The slope of the bill rate on the same year's inflation was {fisher['1871 to 1913']['slope']:.2f} from 1871 to 1913, {fisher['1914 to 1952']['slope']:.2f} from 1914 to 1952, {fisher['1953 to 1971']['slope']:.2f} from 1953 to 1971 (Fama's sample) and {fisher['1976 to 2025']['slope']:.2f} from 1976 to 2025; Fisher's theory predicts 1. Against the next year's inflation it was {fisher['1953 to 1971']['slope_next_year']:.2f} from 1953 to 1971 and {fisher['1976 to 2025']['slope_next_year']:.2f} from 1976 to 2024.",
            f"The standard deviation of the yearly return after inflation was {fisher['1953 to 1971']['real_volatility']:.1%} from 1953 to 1971, {fisher['1976 to 2025']['real_volatility']:.1%} from 1976 to 2025 and {fisher['1914 to 1952']['real_volatility']:.1%} from 1914 to 1952. This is a simple yearly regression, not Fama's monthly test.",
        ],
        "x": [str(y) for y in us.index],
        "series": [{"name": "Bill rate", "data": r(us_nominal.values)}, {"name": "Inflation", "data": r(us_inflation.values)}],
        "markers": [{"x": "1914", "label": "War"}, {"x": "1953", "label": "Fama's test begins"}, {"x": "1971", "label": "Fama's test ends"}],
        "format": "percent",
    }

    # 5. Sixteen countries, and the US after costs
    rate = real.apply(compounded)
    worst = real.apply(lambda c: ((1 + c.dropna()).cumprod() / (1 + c.dropna()).cumprod().cummax() - 1).min())
    order = rate.sort_values(ascending=False).index
    order_worst = worst.sort_values(ascending=False).index
    costs = {c: compounded(us - c) for c in [0.0025, 0.005, 0.01]}
    end_with_cost = {c: float((1 + us - c).prod()) for c in [0.0025, 0.005, 0.01]}
    missing = {c: [int(y) for y in range(1871, 2021) if pd.isna(real.loc[y, c])] for c in ["Germany", "France", "Italy", "Japan"]}
    facts.update(countries=rate.round(4).to_dict(), median_country=rate.median(), below_zero=rate.index[rate < 0].tolist(),
                 us_rank=int(list(order).index("United States") + 1), worst=worst.round(3).to_dict(), median_worst=worst.median(),
                 us_to_2020=rate["United States"], loss_share_median=(real < 0).mean().median(), costs=costs,
                 end_with_cost=end_with_cost, missing=missing,
                 median_since_1950=real.loc[1950:].apply(compounded).median())
    charts["rrc-countries"] = {
        "type": "tabs",
        "title": "Treasury bills after inflation in sixteen countries",
        "subtitle": "Real total return on short-term government bills, after each country's consumer price inflation, 1871 to 2020",
        "source": JST,
        "note": [
            f"Each country in its own currency over the years the database has, from 1871 (from 1876 for Japan and 1880 for Portugal) to 2020. The typical country is the median: {rate.median():.1%} a year.",
            "The database leaves out years of hyperinflation and war in which there was no working bill market, such as Germany in 1923 and 1945 to 1949 and France and Italy during the First World War, so the losses of those countries are larger than shown. " + LICENCE,
        ],
        "tabs": [
            {"label": "Return per year", "type": "hbar", "x": [NAMES.get(c, c) for c in order],
             "series": [{"name": "Return per year after inflation", "data": r(rate[order].values)}],
             "highlight": list(order).index("United States"), "format": "percent"},
            {"label": "Worst loss of buying power", "type": "hbar", "x": [NAMES.get(c, c) for c in order_worst],
             "series": [{"name": "Worst loss from a previous high", "data": r(worst[order_worst].values)}],
             "highlight": list(order_worst).index("United States"), "format": "percent"},
        ],
    }

    OUTPUT.write_text(json.dumps({"charts": charts}, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(facts, indent=1, default=lambda v: float(v) if isinstance(v, (np.floating, np.integer)) else str(v)))


if __name__ == "__main__":
    main()
