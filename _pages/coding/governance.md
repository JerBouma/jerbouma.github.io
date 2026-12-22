---
title: Governance for AI Models
seo_title: "Model Governance for AI Financial Models"
excerpt: "What decides whether a model reaches production: a checklist of nine items, nine risks with an owner, guardrails by design, how to test an agent and what SR 26-2 covers."
description: "Model governance for AI financial models: a nine-item checklist, how much review a model needs, risks with owners, guardrails, SR 26-2 and the EU AI Act."
permalink: /modelling/governance
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Take the share-picking model from the business case. It scores companies on profitability and debt, the fund buys more of those that score well, and on past years that added 1.0% a year before costs. Before a euro of client money follows that score, someone has to decide the model is fit for the purpose, and after launch someone has to keep checking that it still is. That work is governance. It happens while the model is built, and an agent can keep its answers up to date in the repository next to the code.

## The Nine-Item Checklist

A model is ready for production when each of nine questions has an answer you can point to. For the share-picking model:

{% include mf-cards.html cols="3" tone="logic" items="1~Purpose~The decision the model supports. For this model that is the portfolio manager who sets the weights each month, and nothing else.|2~Data lineage~Every input has a recorded source, so a validator can rebuild the score from the raw statements without asking anyone.|3~Model card~The model card holds the purpose, the data, the limits and the owner on one page.|4~Risk class~The risk class sets how much evidence the other items need. A model that moves a EUR 2 billion fund can do real damage, so it needs more than a model portfolio nobody trades.|5~Validation~The model has to beat a simple benchmark on data it has not seen.|6~Human in the loop~The card names who signs off, and on which cases.|7~Monitoring~The card says what is measured while the model runs, and who sees the numbers.|8~Incident response~The card says what happens when the model is wrong.|9~Retirement~The card says when the model is switched off, and what replaces it." %}

A model that cannot answer one of these is not ready, however good its backtest looks.

<div class="mf-pick" markdown="1">

### How much review

The nine answers do not need the same weight for every model. US guidance on model risk calls this materiality, which follows from how much money the output touches and what it is used for:

{% include mf-grid2.html xlabel="Exposure" ylabel="Purpose" x1="small" x2="large" y1="analysis" y2="decisions or regulation" cells="List it and watch it~Record that the model exists and note what would make it matter.|Review the drivers~A second person checks the data and the assumptions.|Validate before use~Someone independent tests it against a benchmark.|Full challenge~Independent validation, limits, monitoring and a named owner." %}

The two ends follow the guidance, and the wording of the four cells is mine. A model that sets the weights of a EUR 2 billion fund sits bottom right.

### What gets checked

The validator's first question is whether the 1.0% a year is honest, because choices made on the same history it is tested on can produce much of it. Four checks follow, starting with {% include tip.html t="overfitting" label="overfitting" %} and {% include tip.html t="leakage" label="leakage" %}:

{% include mf-cards.html cols="2" tone="data" items="layer-group~Variants tried~The more variants were tried, the more the best one looks like skill. The validator asks how many there were and how the chosen one did on data not used to pick it.|clock~Publication dates~Statements come out weeks after the period they describe, so a score built on year-end figures is only usable from the publication date.|coins~Costs~The 0.15% a year of trading costs must match the turnover the backtest really produces.~0.15% a year|filter~Survival~A backtest on today's index members leaves out the companies that failed, which a balance sheet score should have avoided." %}

The validator writes a short report with one verdict: approved, approved with limits or rejected. The limits go straight into the model card.

### Who signs off

{% include mf-rows.html tone="you" items="Model owner~A portfolio analyst, who writes the model card and answers for the monitoring|Validator~Someone who did not build the model, who checks the evidence|Risk function~Confirms the risk class|Head of portfolio management~Decides on the use, because that is where the money moves" %}

I would not let one person be both owner and validator, even on a small fund. The person who wrote the score is the last one who should judge whether it works.

</div>

The model card is the item that is easiest to keep next to the code. The agent can draft it from the code and the tests, and the owner checks every figure against the validation report. For the share-picking model it could read:

<details class="mf-code" markdown="1">
<summary>Example: the model card of the share-picking model</summary>

```markdown
# Model card: share-picking model

- **Purpose:** scores shares on profitability and debt, to decide what the fund holds more or less of
- **Data:** financial statements and prices from the governed data platform
- **Validation:** excess return over the benchmark on years not used to build the score, next to the full backtest
- **Limits:** not validated for small caps or after a change in the index, and the edge fades when many funds use the same signal
- **Owner:** portfolio analytics, reviewed every quarter
```

</details>

Write the monitoring thresholds into the card before launch. A threshold agreed after a bad quarter tends to be set wherever that quarter ended, so agree it beforehand.

## Nine Risks, Each with an Owner

Beyond the checklist the model can fail in nine ways. Each needs one owner and one thing to watch:

{% include mf-rows.html tone="agent" items="Model~Watch the error against a simple benchmark, such as equal weights across the same shares~Model validation|Operations~Watch for failed or late runs, such as a trade list that is not ready before the dealing cut-off~Operations|Concentration~Watch the reliance on one data vendor or model provider, and let the design swap either~Architecture|Security~Watch for instructions hidden in what the agent reads, such as a PDF that tells it to ignore its limits~Security|Privacy~Check whether personal data may be sent to a language model at all~Privacy officer|Reputation~Watch for a wrong statement in front of a client~Communications|Fairness~Check whether the model treats groups alike, which needs a chosen criterion~Model owner|Hallucination~Measure the share of statements the data does not back~Model owner|Concept drift~Compare the error on recent data with the error in the past~Model owner" %}

Fairness involves a real trade-off. When two groups have different base rates, a score cannot be calibrated for both and also have the same false positive and false negative rates for both. A score on shares matters less here than a credit score does, but someone has to pick the criterion and write down why.

A drift metric is only useful next to a yardstick. For the share-picking model the obvious one is the break-even from the business case: the edge stops paying when 22.5% of the 1.0% backtest holds, which is 0.225% a year of excess return before trading costs. The trouble is how slowly the realised return can tell you which side of that line the model is on:

{% include mf-watch.html %}

**The return alone cannot tell a working model from a useless one for many years.** So the card also lists what arrives sooner: whether shares with higher scores did better than shares with lower scores each month, whether turnover and trading costs stay near the 0.15% a year of the business case, and whether the inputs still arrive complete and on time. The owner reads these each quarter next to the excess return, and writes down beforehand which result leads to a review of the score, a smaller allocation or retirement.

A language model writes the most plausible next words, so a {% include tip.html t="hallucination" label="hallucination" %} is part of how it works. A guardrail is a check around the agent. An instruction in its prompt, such as "do not invent figures", is followed most of the time, while a check in code is followed every time and can be tested. Layered, the checks keep one failure from reaching a decision:

{% include mf-steps.html items="logic~Input check~Removes secrets and unexpected instructions before the agent sees the text.|agent~The agent works~Reads, chooses its tools and explains the result.|logic~Output check~Recomputes the figures and checks the format, so a score that does not match the statements is rejected before anyone reads it.|you~Sign-off~A person signs off on what matters." %}

For the share-picking model, the agent drafts the commentary on this month's ranking, but the scores come from the tested function and the output check recomputes them from the statements. If the two disagree, the portfolio manager sees a flag and not a number that looks clean.

Start with tight limits, such as read-only tools and a fixed list of actions, and loosen them only when the evaluation shows it is safe. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) starts from that position, since its tools only read and calculate. The hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) block commands before they run.

## Testing an Agent

An agent needs the tests a function gets, adapted to answers that vary from run to run. Start the evaluation set small: [Anthropic suggests](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents){: target="_blank"} 20 to 50 tasks taken from real failures.

{% include mf-rows.html tone="logic" items="Evaluation set~Cases with figures you checked by hand, rerun after every change to the instructions, tools or model version. For the share-picking model, shares whose scores the analyst worked out on paper.|Repeat the run~The same question several times should give the same figures. The spread shows how far to trust a single answer.|Fail closed~An output that fails a check is flagged and not passed on.|Limited tools~Read-only tools cannot change data by mistake.|Theory as the check~Weights add up to 100% and assets minus liabilities equal the surplus. A figure that breaks an identity has failed, however fluent the explanation." %}

An accuracy figure is only worth quoting when it comes from your own evaluation set. It depends on the model, the documents and the question, so a vendor's benchmark tells you little about your statements and your reporting dates.

The reference material is the weakest link. {% include tip.html t="rag" label="Retrieval of your own documents" %} can only be as good as the passages it finds. In the [FinanceBench study](https://arxiv.org/abs/2311.11944){: target="_blank"}, one model answered 19% of questions about company filings correctly when all filings sat in one shared search index. With one index per filing it answered 50%, and 85% when it was handed the right pages. So test retrieval with questions you know the answers to, and look at which passages came back.

## Rules from Regulators

Two frames matter for banks, and are a useful benchmark for anyone else. The first is the US guidance on model risk, [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm){: target="_blank"}, which replaced SR 11-7 in April 2026 ([full text](https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf){: target="_blank"}). It is written for large banks and sets no enforceable standards. Its central idea is effective challenge: independent experts who can question a model and have the standing to get it changed. What it covers matters for an agentic model:

| Part of the model | Covered by SR 26-2? |
|---|---|
| The statistical score behind the model | Yes |
| Simple arithmetic and fixed rules | No, if no statistical, economic or financial theory sits behind them |
| The language model and the agent | No, the guidance leaves generative and agentic AI out |

Leaving the agent out does not make it free of rules. The guidance says a bank's own risk management should decide the controls for anything it does not cover, which is what the checks in this chapter are for.

The second frame is the [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"}, which sorts uses of AI by risk: banned practices, high-risk systems with strict requirements, systems that must be transparent and everything else. Credit scoring of people is high-risk, so for a credit model much of the checklist becomes a legal requirement on 2 December 2027, the date set by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng){: target="_blank"}. For a share-picking model it is good practice. Whether the Act reaches a factor model depends on whether it counts as an AI system, which is a question for your compliance team.

{% include mf-lab-script.html %}
{% include mf-pick-script.html %}
{% include tips-script.html %}
