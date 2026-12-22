---
title: Getting Started with Python
seo_title: "Python for Financial Modeling: Get Started"
excerpt: "What agentic development is, why writing every line by hand no longer works for financial models, and what you need to start with Python and an AI agent."
description: "Python for financial modeling with AI agents: what agentic development is, where an agent helps, when plain code should decide and what you need to start."
permalink: /modelling/getting-started
guide_published: 2023-11-30
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

More and more financial models in Python are built with an {% include tip.html t="agent" label="AI agent" %}, and that changes what you need to learn. The short version: the agent writes most of the code, you decide what it should do and check what it did, and anything with one right answer stays in plain code.

## What Is Agentic Development?

Agentic development means building software with an agent that does the hands-on work. It is an {% include tip.html t="llm" %} in a loop with access to your files and a terminal, so it carries on until the task is done, where an autocomplete suggestion only finishes the line you are typing:

{% include mf-flow.html nodes="you~user~You describe~The task|agent~robot~It reads~Your project|agent~code~It changes~Files|logic~gauge-high~It runs~Tests and checks|you~magnifying-glass~You review~The diff" legend="you~You|agent~AI agent|logic~Plain code" %}

If a test fails, the agent reads the error and tries again before you see the result. For financial modelling this moves your time away from typing and looking up syntax, towards deciding what the model should do. I don't think writing every line of a model yourself is a realistic way to work anymore: a model rests on a long tail of libraries, data providers and conventions, and all of it has to be tested, documented and kept up to date.

How does this differ from {% include tip.html t="vibecoding" label="vibe coding" %}? The agent is the same and the rules you work by differ:

{% include mf-split.html ltitle="Agentic development" lsub="The model has to be right next year too" licon="shield-halved" logic="You keep the architecture|You read every change as a diff|Tests and linters check the result" rtitle="Vibe coding" rsub="Fine for a throwaway script" ricon="clock" rtone="you" agent="Whatever runs is accepted|The code often goes unread|Nobody writes a test" %}

## Where an Agent Helps

A model builder looks for what is going on in the data, predicts what comes next and prototypes a solution. An agent does all three faster than you can, so your job moves to asking the right statistical question and judging the answer. For the quality tilt it can show which drivers seem to matter for returns in a model you can interpret, propose cases to test with a more flexible one and produce a first version of the calculation in minutes. Whether a driver that matters in the data is one the fund can explain to its clients stays your call.

A demo that works does not mean the model should be built. It has to pass five gates, each with its own owner:

{% include mf-gates.html items="Data~Data owner~Is the data there, clean and allowed to be used?|Technical~Engineering~Can the model be built and run reliably?|Operational~The team~Does it fit how the team works?|Regulatory~Compliance~Is it allowed, and can it be explained?|Strategic~Management~Does it serve what the firm wants to be good at?" %}

For the quality tilt the first gate alone can stop the project, if the fund has no licence for the fundamentals it wants to score.

## Quick Start

Every setup needs the same three things:

{% include mf-cards.html cols="3" tone="logic" items="code~Something to run it~Python, with uv to manage the packages.|layer-group~Something that remembers~A Git repository that records every change.|robot~Something that writes~Claude Code, Codex or GitHub Copilot, in a terminal, an editor or next to your repository." %}

Whichever you choose, you describe the task, the agent proposes a change and you review it before it lands. So pick one that shows every change as a diff, asks before it runs commands and works with Git.

A good first project for the quality tilt is one function that ranks companies on return on equity, with a test on five made-up companies. With [uv](https://docs.astral.sh/uv/){: target="_blank"} and Git installed, this creates it:

```bash
uv init --bare quality-tilt && cd quality-tilt && git init
uv add pandas
uv add --dev pytest ruff
mkdir models tests
printf '.venv/\n__pycache__/\n' > .gitignore
printf '\n[tool.pytest.ini_options]\npythonpath = ["."]\n' >> pyproject.toml
```

The calculation goes in `models/profitability.py`:

<details class="mf-code" markdown="1">
<summary>models/profitability.py</summary>

```python
import pandas as pd


def return_on_equity(net_income, equity_start, equity_end):
    """Net income over the average equity of the year, as a fraction."""
    return net_income / ((equity_start + equity_end) / 2)


def rank_by_return_on_equity(companies: pd.DataFrame) -> list[str]:
    """Company names, highest return on equity first."""
    roe = return_on_equity(
        companies["net_income"], companies["equity_start"], companies["equity_end"]
    )
    return roe.sort_values(ascending=False).index.tolist()
```

</details>

The test, in `tests/test_profitability.py`, holds answers worked out by hand:

<details class="mf-code" markdown="1">
<summary>tests/test_profitability.py</summary>

```python
import pandas as pd

from models.profitability import rank_by_return_on_equity, return_on_equity


def test_return_on_equity():
    assert return_on_equity(12, 80, 120) == 0.12  # 12 over an average of 100


def test_ranking():
    companies = pd.DataFrame(
        {
            "net_income": [12, 30, 5, -4, 18],
            "equity_start": [80, 100, 100, 50, 90],
            "equity_end": [120, 100, 100, 50, 90],
        },
        index=["A", "B", "C", "D", "E"],
    )  # by hand: A 12%, B 30%, C 5%, D -8%, E 20%
    assert rank_by_return_on_equity(companies) == ["B", "E", "A", "C", "D"]
```

</details>

`uv run pytest` should report two passing tests. From here the agent can add the next measure, and [Setting up your Project](/modelling/setting-up-your-project) shows how to configure it so that it keeps to this rhythm.

You also need enough Python to follow what the agent writes, the finance to tell whether a result is plausible and the judgement to decide what the agent gets to do.

{: .notice--info}
**New to Python?** A few hours on the free Kaggle courses [Intro to Programming](https://www.kaggle.com/learn/intro-to-programming){: target="_blank"}, [Python](https://www.kaggle.com/learn/python){: target="_blank"} and [Pandas](https://www.kaggle.com/learn/pandas){: target="_blank"} is enough to follow what an agent writes.

## AI or Logic

Before choosing any tooling, decide what the agent should do at all.

### Noise from Free Thinking

In December 2026 I asked Claude Sonnet 5.5 five questions about funds and shares, 20 times each, on its own and with the [Finance Toolkit](/projects/financetoolkit) connected. With the tools, every answer was the exact figure. On its own the answers moved from run to run:

{% include mf-runs.html %}

<details class="mf-code" markdown="1">
<summary>How this was measured</summary>

Each question was asked 20 times with and without tools, one run at a time. Without tools the model had no files or web access. With tools it called the Finance Toolkit MCP server. Every figure has a stated period and method.

XLE: annualised return, 3 March 2017 to 28 June 2024 (exact 9.02%). The other four cover 2 January 2020 to 31 December 2025, adjusted close prices. NVDA: annualised volatility, daily returns times the square root of 252 (exact 53.2%). TSLA: beta against SPY, least squares on daily returns (exact 1.70). QQQ: 5th percentile of daily returns, historical Value at Risk (exact -2.5%, one decimal). GLD: Sharpe ratio, mean daily return over its standard deviation times the square root of 252, risk-free rate zero (exact 1.12).

The answers were asked for to one decimal (beta to two), so the Value at Risk answers can differ by 0.1 point from rounding alone. This is one model and five questions, so read it as a demonstration and not as a benchmark.

</details>

**The model on its own was never exact for the energy fund, Nvidia or Tesla, and exact in only 5 of 20 runs for the Nasdaq-100 fund and 1 of 20 for gold.** A language model recalls where it should calculate, so the error shows up where its memory is blurry and nothing in the answer says so. A share's profitability quoted from memory would look plausible, and a backtest built on such figures would look fine until someone checked.

The same happens inside a long task. An agent that gets each step right most of the time still gets the whole task wrong surprisingly often:

{% include mf-chain.html %}

### Logic and Agents Apart

A function returns the same output for the same input every time, and an agent works with probabilities. So **whatever can be solved with logic should be solved with logic**, and one question sorts most tasks:

{% include mf-tree.html question="Can you write a test for it?" yes_title="Plain code" yes_items="Keep the shares that pass a liquidity filter|Compute the profitability ratio|Check that the weights add up to one|Apply the position limit" no_title="The agent" no_items="Read the annual report of a company that changed its accounting|Decide which measure fits the question|Explain why a score moved" %}

The [Finance Database](/projects/financedatabase) selects companies and the Finance Toolkit calculates the metrics, so an agent can call them where it would otherwise recall a list or do arithmetic. A question about the large Dutch banks then flows like this:

{% include mf-flow.html nodes="you~user~You ask~Compare the large Dutch banks|agent~robot~Agent chooses~Which tools, which measures|data~database~Screen~Finds the banks|logic~calculator~Calculate~Calculates the ratios|agent~robot~Agent explains~What the numbers mean" legend="you~You|agent~AI agent|data~Finance Database|logic~Finance Toolkit" %}

When the agent writes code, tests and your review protect you. When it runs the analysis, the tools protect you, because the numbers come from them. Before building any of this, check that the model is worth it, which [The Business Case](/modelling/business-case) does.

{% include mf-lab-script.html %}
{% include tips-script.html %}
