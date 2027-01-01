"""The charts of /articles/sports-sentiment-stock-returns.

Writes assets/data/article-charts/sports-sentiment-stock-returns.json and nothing else. Daily index prices come
through the Finance Toolkit, each index on its own so no market's holidays are filled with another's trading days:
Yahoo Finance for most markets, FinancialModelingPrep for Argentina, Poland and Russia (set
FINANCIAL_MODELING_PREP_API_KEY in the environment). The football results are Mart Jürisoo's international football
results dataset (CC0, github.com/martj42/international_results), until the Finance Toolkit has them as
get_football_results; the two files are kept in ~/.cache/international-football:

    /root/.cache/website-tools/ftenv/bin/python _scripts/article_charts/sports-sentiment-stock-returns.py
"""

import json
import logging
import os
import pickle
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from financetoolkit import Toolkit

warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)

SLUG = "sports-sentiment-stock-returns"
OUTPUT = Path(__file__).resolve().parent.parent.parent / "assets" / "data" / "article-charts" / f"{SLUG}.json"
CACHE = Path.home() / ".cache" / "international-football"
RESULTS = "https://raw.githubusercontent.com/martj42/international_results/master/"
TOURNAMENTS = ["FIFA World Cup", "UEFA Euro", "Copa América", "AFC Asian Cup"]
END = "data to 31 December 2025"
SOURCE = ("National stock index publishers, daily closing prices via Yahoo Finance and FinancialModelingPrep; "
          f"match results from Mart Jürisoo, International football results (CC0); {END}")
PAPER = "Edmans, García and Norli, Sports Sentiment and Stock Returns, Journal of Finance, 2007, Table II"

# each national team with its stock index and the source of the prices; the other markets only count in the
# world average (Hong Kong, Singapore, India, Malaysia, Indonesia, Israel, New Zealand, Canada, China)
MARKETS = {
    "United States": ("^GSPC", "YahooFinance"), "England": ("^FTSE", "YahooFinance"), "Germany": ("^GDAXI", "YahooFinance"),
    "France": ("^FCHI", "YahooFinance"), "Spain": ("^IBEX", "YahooFinance"), "Italy": ("FTSEMIB.MI", "YahooFinance"),
    "Netherlands": ("^AEX", "YahooFinance"), "Belgium": ("^BFX", "YahooFinance"), "Switzerland": ("^SSMI", "YahooFinance"),
    "Portugal": ("PSI20.LS", "YahooFinance"), "Austria": ("^ATX", "YahooFinance"), "Sweden": ("^OMX", "YahooFinance"),
    "Denmark": ("^OMXC25", "YahooFinance"), "Norway": ("OSEBX.OL", "YahooFinance"), "Finland": ("^OMXH25", "YahooFinance"),
    "Greece": ("GD.AT", "YahooFinance"), "Turkey": ("XU100.IS", "YahooFinance"), "Republic of Ireland": ("^ISEQ", "YahooFinance"),
    "Poland": ("WIG20.WA", "FinancialModelingPrep"), "Russia": ("IMOEX.ME", "FinancialModelingPrep"),
    "Brazil": ("^BVSP", "YahooFinance"), "Argentina": ("^MERV", "FinancialModelingPrep"), "Mexico": ("^MXX", "YahooFinance"),
    "Japan": ("^N225", "YahooFinance"), "South Korea": ("^KS11", "YahooFinance"), "Australia": ("^AXJO", "YahooFinance"),
    "China PR": ("000001.SS", "YahooFinance"), "Hong Kong": ("^HSI", "YahooFinance"), "Singapore": ("^STI", "YahooFinance"),
    "India": ("^BSESN", "YahooFinance"), "Malaysia": ("^KLSE", "YahooFinance"), "Indonesia": ("^JKSE", "YahooFinance"),
    "Israel": ("TA35.TA", "YahooFinance"), "New Zealand": ("^NZ50", "YahooFinance"), "Canada": ("^GSPTSE", "YahooFinance"),
}

# the study's Table II, Panel A: next-day abnormal return in percent after wins and losses
PAPER_TABLE = {
    "Knockout games": (0.046, -0.384), "World Cup knockout": (0.090, -0.494),
    "Continental cup knockout": (0.013, -0.309), "Group games": (0.052, -0.168),
    "Close qualifying games": (-0.049, -0.131),
}


def values(series, digits: int = 6) -> list:
    return [None if pd.isna(v) else round(float(v), digits) for v in series]


def football() -> pd.DataFrame:
    """World Cup and continental cup matches from 1984 to 2025 with their stage and winner (penalties included)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    for name in ("results.csv", "shootouts.csv"):
        if not (CACHE / name).exists():
            request = urllib.request.Request(RESULTS + name, headers={"User-Agent": "research-script"})
            (CACHE / name).write_bytes(urllib.request.urlopen(request, timeout=120).read())
    matches = pd.read_csv(CACHE / "results.csv", parse_dates=["date"])
    shootouts = pd.read_csv(CACHE / "shootouts.csv", parse_dates=["date"]).set_index(["date", "home_team", "away_team"])["winner"]
    matches = matches[matches["tournament"].isin(TOURNAMENTS) & matches["date"].between("1984-01-01", "2025-12-31")]
    matches = matches.sort_values("date", kind="stable").reset_index(drop=True)
    matches["edition"] = matches["date"].dt.year

    # the knockout stage is the last matches of each edition: 16 at a World Cup from 1986 (third place included),
    # 3, 7 and then 15 at the European Championship, 8 at the Copa América from 1993 and so on. The 1989 and 1991
    # Copa América ended in a final group.
    knockout = {("FIFA World Cup", year): 16 for year in range(1986, 2023, 4)}
    knockout.update({("UEFA Euro", year): 3 for year in (1984, 1988, 1992)})
    knockout.update({("UEFA Euro", year): 7 for year in (1996, 2000, 2004, 2008, 2012)})
    knockout.update({("UEFA Euro", year): 15 for year in (2016, 2021, 2024)})
    knockout.update({("Copa América", 1987): 4, ("Copa América", 1989): 0, ("Copa América", 1991): 0})
    knockout.update({("Copa América", year): 8 for year in (1993, 1995, 1997, 1999, 2001, 2004, 2007, 2011, 2015, 2016, 2019, 2021, 2024)})
    knockout.update({("AFC Asian Cup", year): 4 for year in (1984, 1988, 1992)})
    knockout.update({("AFC Asian Cup", year): 8 for year in (1996, 2000, 2004, 2007, 2011, 2015)})
    knockout.update({("AFC Asian Cup", year): 15 for year in (2019, 2024)})
    matches["stage"] = "Group"
    for (tournament, year), games in matches.groupby(["tournament", "edition"]):
        count = knockout[(tournament, year)]
        if count:
            matches.loc[games.index[-count:], "stage"] = "Knockout"

    winners = []
    for _, match in matches.iterrows():
        if match["home_score"] != match["away_score"]:
            winners.append(match["home_team"] if match["home_score"] > match["away_score"] else match["away_team"])
        elif match["stage"] == "Knockout":
            winners.append(shootouts.get((match["date"], match["home_team"], match["away_team"])))
        else:
            winners.append(None)
    matches["winner"] = winners

    # a match between two teams that already lost in the knockout stage is the third-place play-off: nobody goes home
    out = set()
    for index, match in matches[matches["stage"] == "Knockout"].iterrows():
        key = (match["tournament"], match["edition"])
        if (key, match["home_team"]) in out and (key, match["away_team"]) in out:
            matches.loc[index, "stage"] = "Third place"
        elif match["winner"] is not None:
            loser = match["away_team"] if match["winner"] == match["home_team"] else match["home_team"]
            out.add((key, loser))
    return matches


def prices() -> pd.DataFrame:
    """Daily log returns of every index, 1984 to 2025, holiday repeats (a change of exactly zero) left out."""
    cached = CACHE / "index-prices.pkl"
    if cached.exists():
        closes = pickle.loads(cached.read_bytes())
    else:
        closes = {}
        for team, (ticker, source) in MARKETS.items():
            toolkit = Toolkit([ticker], api_key=os.environ.get("FINANCIAL_MODELING_PREP_API_KEY", ""), start_date="1983-12-01",
                              end_date="2025-12-31", enforce_source=source, benchmark_ticker=None)
            close = toolkit.get_historical_data(period="daily")["Close"].squeeze().dropna()
            close.index = close.index.to_timestamp()
            closes[team] = close[~close.index.duplicated()].sort_index()
        cached.write_bytes(pickle.dumps(closes))
    returns = pd.DataFrame({team: np.log(close).diff() for team, close in closes.items()}).loc["1984":"2025"]
    return returns.mask(returns == 0)


def abnormal(returns: pd.DataFrame) -> pd.DataFrame:
    """Each market's return minus what its previous day, the world's markets (the day before, the day itself and the day
    after) and the day of the week would lead you to expect, as in the study's equation (1)."""
    total, count = returns.sum(axis=1), returns.notna().sum(axis=1)
    residuals = {}
    for team in returns:
        own = returns[team].dropna()
        # the world market: the average of all the other markets that traded that day
        world = ((total - returns[team].fillna(0)) / (count - returns[team].notna())).where(count > 1)
        frame = pd.DataFrame({"own lag": own.shift(1), "world lag": world.shift(1).reindex(own.index),
                              "world": world.reindex(own.index), "world lead": world.shift(-1).reindex(own.index)})
        for day in range(4):
            frame[f"day {day}"] = (own.index.dayofweek == day).astype(float)
        frame = sm.add_constant(frame).dropna()
        residuals[team] = sm.OLS(own.loc[frame.index], frame).fit().resid
    return pd.DataFrame(residuals)


def events(matches: pd.DataFrame, residuals: pd.DataFrame, returns: pd.DataFrame) -> pd.DataFrame:
    """One row per team and match: the abnormal return on the first trading day after the match."""
    rows = []
    for _, match in matches[matches["winner"].notna() & (matches["stage"] != "Third place")].iterrows():
        for team, opponent in ((match["home_team"], match["away_team"]), (match["away_team"], match["home_team"])):
            if team not in MARKETS or team not in residuals:
                continue
            series = residuals[team].dropna()
            after = series.index[series.index > match["date"]]
            if series.empty or series.index[0] > match["date"] or len(after) == 0 or (after[0] - match["date"]).days > 5:
                continue
            rows.append({"date": match["date"], "day": after[0], "team": team, "opponent": opponent,
                         "tournament": match["tournament"], "edition": match["edition"], "stage": match["stage"],
                         "result": "Win" if match["winner"] == team else "Loss",
                         "abnormal": series[after[0]], "raw": returns.loc[after[0], team]})
    table = pd.DataFrame(rows)
    table["period"] = np.where(table["date"].dt.year <= 2004, "1984 to 2004", "2005 to 2025")
    return table


def clustered(sample: pd.DataFrame) -> tuple:
    """Average abnormal return and its t-value, with standard errors clustered by trading day."""
    fit = sm.OLS(sample["abnormal"].values, np.ones(len(sample))).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(sample["day"])[0]})
    return float(fit.params[0]), float(fit.tvalues[0])


def placebo(sample: pd.DataFrame, residuals: pd.DataFrame, draws: int = 5000) -> np.ndarray:
    """The average abnormal return when every trading day after a loss is swapped for a random trading day of the same
    weekday in 2005 to 2025, the same swap for every team that lost before that day."""
    rng = np.random.default_rng(2007)
    window = residuals.loc["2005":"2025"]
    results = np.zeros(draws)
    groups = list(sample.groupby("day"))
    for day, losses in groups:
        teams = list(losses["team"])
        pool = window[teams].dropna()
        pool = pool[pool.index.dayofweek == day.dayofweek]
        picks = rng.integers(len(pool), size=draws)
        results += pool.values[picks].sum(axis=1)
    return results / len(sample)


def main() -> None:
    matches = football()
    returns = prices()
    residuals = abnormal(returns)
    table = events(matches, residuals, returns)
    after = table[table["period"] == "2005 to 2025"]
    charts = {}

    # 1. the same measures from 2005 to 2025
    groups = {
        "Knockout games": after["stage"] == "Knockout",
        "World Cup knockout": (after["stage"] == "Knockout") & (after["tournament"] == "FIFA World Cup"),
        "Continental cup knockout": (after["stage"] == "Knockout") & (after["tournament"] != "FIFA World Cup"),
        "Group games": after["stage"] == "Group",
    }
    losses, wins, notes = [], [], []
    for name, mask in groups.items():
        loss_mean, loss_t = clustered(after[mask & (after["result"] == "Loss")])
        win_mean, win_t = clustered(after[mask & (after["result"] == "Win")])
        losses.append(loss_mean)
        wins.append(win_mean)
        notes.append(f"{name}: {int((mask & (after['result'] == 'Loss')).sum())} losses (t-value {loss_t:.1f}), "
                     f"{int((mask & (after['result'] == 'Win')).sum())} wins ({win_t:.1f})")
    charts["sps-after"] = {
        "type": "tabs",
        "title": "Stock markets the day after a national team's match",
        "subtitle": "Average abnormal return of the team's national stock index on the first trading day after the match, in %",
        "tabs": [
            {"label": "2005 to 2025", "type": "bar", "x": list(groups),
             "series": [{"name": "After a loss", "data": values(losses)}, {"name": "After a win", "data": values(wins)}],
             "format": "percent"},
            {"label": "The study, 1973 to 2004", "type": "bar", "x": list(groups),
             "series": [{"name": "After a loss", "data": [PAPER_TABLE[n][1] / 100 for n in groups]},
                        {"name": "After a win", "data": [PAPER_TABLE[n][0] / 100 for n in groups]}],
             "format": "percent"},
        ],
        "source": SOURCE + "; " + PAPER,
        "note": ["Abnormal returns as in the study: each index's daily log return minus a fit on its own previous day, the average of the other markets on the day before, the day itself and the day after, and the day of the week, estimated for each market from 1984 to 2025. Knockout games leave out the third-place play-offs, and a knockout game decided on penalties counts as a win and a loss.",
                 f"2005 to 2025: {after['team'].nunique()} national teams with a stock index; the study: 39 countries, 1973 to 2004, and its knockout losses gave a t-value of -3.2. Standard errors here are clustered by trading day. " + "; ".join(notes) + "."],
    }

    # 2. every knockout loss after the study
    knockout = after[(after["stage"] == "Knockout") & (after["result"] == "Loss")].sort_values("abnormal")
    label = {"UEFA Euro": "Euro", "FIFA World Cup": "World Cup", "Copa América": "Copa América", "AFC Asian Cup": "Asian Cup"}
    shown = {("Republic of Ireland", 2016)}
    points, highlight = [], []
    for _, row in knockout.iterrows():
        team = row["team"].replace("Republic of Ireland", "Ireland")
        name = f"{team} v {row['opponent']}, {label[row['tournament']]} {row['edition']}"
        point = {"name": name, "x": round(row["date"].year + row["date"].dayofyear / 366, 3), "y": round(float(row["abnormal"]), 6)}
        if (row["team"], row["edition"]) not in shown:
            point["label"] = False
        if row["team"] == "Republic of Ireland":
            highlight.append(len(points))
        points.append(point)
    mean, _ = clustered(knockout)
    without = knockout[~((knockout["team"] == "Republic of Ireland") & (knockout["edition"] == 2016))]
    trimmed = knockout["abnormal"].clip(knockout["abnormal"].quantile(0.05), knockout["abnormal"].quantile(0.95)).mean()
    charts["sps-losses"] = {
        "type": "scatter",
        "title": "National stock indices the day after a knockout loss",
        "subtitle": "Next-day abnormal return of the losing team's national stock index, each knockout loss of 2005 to 2025",
        "xname": "Year", "yname": "Next-day abnormal return", "yformat": "percent",
        "highlight": highlight,
        "points": points,
        "lines": [{"axis": "y", "value": round(mean, 6), "label": "Average"}],
        "source": SOURCE,
        "note": [f"{len(knockout)} knockout losses of {knockout['team'].nunique()} national teams in the World Cup, European Championship, Copa América and Asian Cup. The average is {mean:.2%}, the median {knockout['abnormal'].median():.2%}; without Ireland on 27 June 2016 the average is {without['abnormal'].mean():.2%}, and with the highest and lowest 5% set to the 5th and 95th percentile it is {trimmed:.2%}.",
                 "Ireland lost 2-1 to France on Sunday 26 June 2016. The next trading day was the second after the United Kingdom voted to leave the European Union, and the Irish index lost about a tenth that day."],
    }

    # 3. chance: swap each day after a loss for a random day
    draws = placebo(knockout, residuals)
    edges = np.arange(-0.0063, 0.00631, 0.0006)
    counts = np.histogram(np.clip(draws, edges[0], edges[-1] - 1e-9), bins=edges)[0]
    centres = [f"{round((edges[i] + edges[i + 1]) / 2, 6) + 0.0:.2%}".replace("-0.00%", "0.00%") for i in range(len(counts))]
    nearest = centres[int(np.argmin([abs((edges[i] + edges[i + 1]) / 2 - mean) for i in range(len(counts))]))]
    charts["sps-placebo"] = {
        "type": "bar",
        "title": "Knockout losses against random days",
        "subtitle": "Number of draws by the average next-day abnormal return, each day after a knockout loss of 2005 to 2025 swapped for a random day",
        "x": centres,
        "series": [{"name": "Draws with random days", "data": [int(c) for c in counts]}],
        "format": "count",
        "markers": [{"x": nearest, "label": "Real days"}],
        "source": SOURCE,
        "note": [f"The dashed line marks the average after the real losses, {mean:.2%}. Each of the 5,000 draws swaps every trading day after a knockout loss for a random trading day of 2005 to 2025 on the same weekday, the same day for all teams that lost before it, with a fixed seed. {(draws <= mean).mean():.0%} of the draws were as low as the real average."],
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"charts": charts}, indent=1, ensure_ascii=False) + "\n")

    # the numbers in the text
    def line(label_, sample):
        m, t = clustered(sample)
        print(f"{label_}: n={len(sample)} mean={m:.4%} t={t:.2f} median={sample['abnormal'].median():.4%} raw={sample['raw'].mean():.4%}")
    for period, part in table.groupby("period"):
        for stage in ("Knockout", "Group"):
            for result in ("Loss", "Win"):
                line(f"{period} {stage} {result}", part[(part["stage"] == stage) & (part["result"] == result)])
        line(f"{period} World Cup knockout loss", part[(part["stage"] == "Knockout") & (part["result"] == "Loss") & (part["tournament"] == "FIFA World Cup")])
    line("2005-2025 knockout loss without Ireland 2016", without)
    print(f"trimmed {trimmed:.4%}; placebo share as low {(draws <= mean).mean():.3f}; draws 5th pct {np.percentile(draws, 5):.4%}")
    print("lowest", knockout[["date", "team", "opponent", "abnormal"]].head(5).to_string())
    print("countries", sorted(table["team"].unique()), len(table["team"].unique()))
    print("knockout loss share below zero", (knockout["abnormal"] < 0).mean())
    europe = {"England", "Germany", "France", "Spain", "Italy", "Netherlands", "Belgium", "Switzerland", "Portugal", "Austria", "Sweden",
              "Denmark", "Norway", "Finland", "Greece", "Turkey", "Republic of Ireland", "Poland", "Russia"}
    line("2005-2025 Europe knockout loss", knockout[knockout["team"].isin(europe)])
    line("2005-2025 top seven knockout loss", knockout[knockout["team"].isin({"England", "Germany", "France", "Spain", "Italy", "Argentina", "Brazil"})])
    line("1984-2004 knockout loss", table[(table["period"] == "1984 to 2004") & (table["stage"] == "Knockout") & (table["result"] == "Loss")])
    line("1984-2025 knockout loss", table[(table["stage"] == "Knockout") & (table["result"] == "Loss")])
    print(matches[(matches["stage"] == "Third place")][["date", "home_team", "away_team"]].tail(4).to_string())
    print("matches 2005-2025 knockout", int(((matches["stage"] == "Knockout") & (matches["date"].dt.year >= 2005)).sum()))


if __name__ == "__main__":
    main()
