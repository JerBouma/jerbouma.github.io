---
title: Governance for AI Models
seo_title: "Model Governance for AI Financial Models"
excerpt: "What decides whether a model reaches production: a checklist of nine items, nine risks with an owner, guardrails by design and how to treat a language model like a fallible employee."
description: "Model governance for AI financial models: a nine-item checklist, how much review a model needs, risks with owners, guardrails, SR 26-2 and the EU AI Act."
permalink: /modelling/governance
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Take the quality tilt from the business case. A model scores shares on profitability and balance sheet strength, the equity fund tilts towards the best scores, and the backtest says the tilt adds 1.0% a year before costs. Before a euro of client money follows that score, someone has to decide the model is fit for the purpose, and after launch someone has to keep checking that it still is. That work is governance. It happens while the model is built, and an agent can keep its answers up to date in the repository next to the code.

## The Nine-Item Checklist

A model is ready for production when each of nine questions has an answer you can point to. For the tilt:

{% include mf-cards.html cols="3" tone="logic" items="1~Purpose~The decision the model supports. For the tilt that is the portfolio manager who sets the weights each month, and nothing else.|2~Data lineage~Where every input comes from, so a validator can rebuild the score from the raw statements without asking anyone.|3~Model card~A short file with the purpose, the data, the limits and the owner on one page.|4~Risk class~How much evidence the other items need. A tilt on a EUR 2 billion fund can do real damage, so it needs more than a model portfolio nobody trades.|5~Validation~Evidence that the model beats a simple benchmark on data it has not seen.|6~Human in the loop~Who signs off, and on which cases.|7~Monitoring~What is measured while the model runs, and who sees the numbers.|8~Incident response~What happens when the model is wrong.|9~Retirement~When the model is switched off, and what replaces it." %}

A model that cannot answer one of these is not ready, however good its backtest looks.

### How Much Review a Model Gets

The nine answers do not need the same weight for every model. US guidance on model risk calls this materiality, which follows from how much money the output touches and what it is used for:

{% include mf-grid2.html xlabel="Exposure" ylabel="Purpose" x1="small" x2="large" y1="analysis" y2="decisions or regulation" cells="List it and watch it~Record that the model exists and note what would make it matter.|Review the drivers~A second person checks the data and the assumptions.|Validate before use~Someone independent tests it against a benchmark.|Full challenge~Independent validation, limits, monitoring and a named owner." %}

The two ends follow the guidance, and the wording of the four cells is mine. A tilt that sets the weights of a EUR 2 billion fund sits bottom right.

### What the Validator Checks

The validator's first question is whether the 1.0% a year is honest, because choices made on the same history it is tested on can produce much of it. Four checks follow, starting with {% include tip.html t="overfitting" label="overfitting" %} and {% include tip.html t="leakage" label="leakage" %}:

{% include mf-cards.html cols="2" tone="data" items="layer-group~Variants tried~The more variants were tried, the more the best one looks like skill. The validator asks how many there were and how the chosen one did on data not used to pick it.|clock~Publication dates~Statements come out weeks after the period they describe, so a score built on year-end figures is only usable from the publication date.|coins~Costs~The 0.15% a year of trading costs must match the turnover the backtest really produces.~0.15% a year|filter~Survival~A backtest on today's index members leaves out the companies that failed, which a balance sheet score should have avoided." %}

The validator writes a short report with one verdict: approved, approved with limits or rejected. The limits go straight into the model card.

### Who Signs Off

{% include mf-rows.html tone="you" items="Model owner~A portfolio analyst, who writes the model card and answers for the monitoring|Validator~Someone who did not build the model, who checks the evidence|Risk function~Confirms the risk class|Head of portfolio management~Decides on the use, because that is where the money moves" %}

I would not let one person be both owner and validator, even on a small fund. The person who wrote the score is the last one who should judge whether it works.

The model card is the item that is easiest to keep next to the code. The agent can draft it from the code and the tests, and the owner checks every figure against the validation report. For the tilt it could read:

```markdown
# Model card: quality tilt model

- **Purpose:** scores shares on profitability and balance sheet strength, to tilt the equity fund
- **Data:** financial statements and prices from the governed data platform
- **Validation:** excess return over the benchmark on years not used to build the score, next to the full backtest
- **Limits:** not validated for small caps or after a change in the index, and the edge fades when many funds use the same signal
- **Owner:** portfolio analytics, reviewed every quarter
```

Write the monitoring thresholds into the card before launch. A threshold agreed after a bad quarter tends to be set wherever that quarter ended.

## Nine Risks, Each with an Owner

Beyond the checklist the model can fail in nine ways. Each needs one owner and one thing to watch:

{% include mf-rows.html tone="agent" items="Model~Error against a simple benchmark, such as equal weights across the same shares~Model validation|Operations~Failed or late runs, such as a trade list that is not ready before the dealing cut-off~Operations|Concentration~Reliance on one data vendor or one model provider, so the design should let either be swapped~Architecture|Security~Instructions hidden in what the agent reads, such as a PDF that tells it to ignore its limits~Security|Privacy~Whether personal data may be sent to a language model at all~Privacy officer|Reputation~The wrong statement in front of a client~Communications|Fairness~Whether the model treats groups alike, which needs a chosen criterion~Model owner|Hallucination~The share of statements the data does not back~Model owner|Concept drift~The error on recent data compared with the past~Model owner" %}

Fairness is the one with a real trade-off. When two groups have different base rates, a model cannot be equally accurate for both and also give both the same share of false alarms. A tilt on shares matters less here than a credit score does, but someone has to pick the criterion and write down why.

A drift metric is only useful next to a yardstick. For the tilt the obvious one is the break-even from the business case: the edge stops paying when 22.5% of the 1.0% backtest holds, which is 0.225% a year. The trouble is how slowly the realised return can tell you which side of that line the model is on:

{% include mf-watch.html %}

**The return alone cannot tell a working tilt from a useless one for many years.** So the card also lists what arrives sooner: whether shares with higher scores did better than shares with lower scores each month, whether turnover and trading costs stay near the 0.15% a year of the business case, and whether the inputs still arrive complete and on time. The owner reads these each quarter next to the excess return, and writes down beforehand which result leads to a review of the score, a smaller allocation or retirement.

## A Language Model as a Fallible Employee

A language model writes the most plausible next words, so a {% include tip.html t="hallucination" label="made-up answer" %} is part of how it works and not a bug that goes away in the next version. Treat the agent like a new colleague who sometimes sounds sure when they are wrong, and give it what you would give that colleague:

{% include mf-rows.html tone="agent" items="Onboarding~A short job description, a short list of tools and your own documents as reference. Fine-tuning is rarely the first step.|Four eyes~A person signs off before a statement reaches a client.|Performance review~Questions whose answers you already know, asked again and again.|Discipline~Guardrails on what goes in and what comes out.|House rules~Written into its instructions, because training on them does not make it follow them.|Audit trail~A log of the model version behind every answer." %}

The reference material is the weakest link. {% include tip.html t="rag" label="Retrieval of your own documents" %} can only be as good as the passages it finds. In the [FinanceBench study](https://arxiv.org/abs/2311.11944){: target="_blank"}, one model answered 19% of questions about company filings correctly when all filings sat in one shared search index, 50% with one index per filing and 85% when it was handed the right passage. So test retrieval with questions you know the answers to, and look at which passages came back.

## Guardrails by Design

A guardrail is a check around the agent, not a request in its prompt. An instruction such as "do not invent figures" is followed most of the time. A check in code is followed every time, and it can be tested. Layered, the checks keep one failure from reaching a decision:

{% include mf-steps.html items="logic~Input check~Removes secrets and unexpected instructions before the agent sees the text.|agent~The agent works~Reads, chooses its tools and explains the result.|logic~Output check~Recomputes the figures and checks the format, so a score that does not match the statements is rejected before anyone reads it.|you~Sign-off~A person signs off on what matters." %}

For the tilt, the agent drafts the commentary on this month's ranking, but the scores come from the tested function and the output check recomputes them from the statements. If the two disagree, the portfolio manager sees a flag and not a number that looks clean.

Start with tight limits, such as read-only tools and a fixed list of actions, and loosen them only when the evaluation shows it is safe. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) starts from that position, since its tools only read and calculate, and it is also why the hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) block commands before they run.

## Testing an Agent

An agent needs the tests a function gets, adapted to answers that vary from run to run. Start the evaluation set small: [Anthropic suggests](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents){: target="_blank"} 20 to 50 tasks taken from real failures.

{% include mf-rows.html tone="logic" items="Evaluation set~Cases with figures you checked by hand, rerun after every change to the instructions, tools or model version. For the tilt, shares whose scores the analyst worked out on paper.|Repeat the run~The same question several times should give the same figures. The spread shows how far to trust a single answer.|Fail closed~An output that fails a check is flagged and not passed on.|Limited tools~Read-only tools cannot change data by mistake.|Theory as the check~Weights add up to 100% and assets minus liabilities equal the surplus. A figure that breaks an identity has failed, however fluent the explanation." %}

An accuracy figure is only worth quoting when it comes from your own evaluation set. It depends on the model, the documents and the question, so a vendor's benchmark tells you little about your statements and your reporting dates.

## Rules from Regulators

Two frames matter for most asset managers and banks. The first is the US guidance on model risk, [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm){: target="_blank"}, which replaced SR 11-7 in April 2026. It is written for large banks, sets no enforceable standards and is a useful checklist for anyone else. Its central idea is effective challenge: independent experts who can question a model and have the standing to get it changed. What it covers matters for an agentic model:

| Part of the model | Covered by SR 26-2? |
|---|---|
| The statistical score behind the tilt | Yes |
| Plain code with fixed rules and simple arithmetic | No, it does not count as a model |
| The language model and the agent | No, the guidance leaves generative and agentic AI out |

Leaving the agent out does not make it free of rules. The guidance says a bank's own risk management should decide the controls for anything it does not cover, which is what the checks in this chapter are for.

The second frame is the [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"}, which sorts uses of AI by risk: banned practices, high-risk systems with strict requirements, systems that must be transparent and everything else. Credit scoring of people is high-risk, so for a credit model much of the checklist is a legal requirement, while for a tilt it is good practice. Whether the Act reaches a factor model depends on whether it counts as an AI system, which is a question for your compliance team.

{% include mf-lab-script.html %}
{% include tips-script.html %}
