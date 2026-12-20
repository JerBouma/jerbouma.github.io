---
title: Governance for AI Models
seo_title: "Governance for AI Financial Models: Checklist and Risks | Modelling"
excerpt: "What decides whether a model reaches production: a checklist of nine items, nine risks with an owner, guardrails by design and how to treat a language model like a fallible employee."
description: "Governance for financial models and AI agents: a nine-item checklist with a model card, nine risk categories, guardrails, human sign-off, the EU AI Act tiers and how to test an agent."
permalink: /modelling/governance
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Governance is what decides whether a model that works in a notebook reaches production. It is not a final form to fill in. The questions it asks, such as what the model is for, where its data comes from and who watches it, are easiest to answer while the model is being built, and an agent can keep the answers up to date in the repository next to the code.

## The Nine-Item Checklist

A model is ready for production when each of these has an answer you can point to:

{% include mf-rows.html tone="you" check="true" items="Purpose~The decision it supports and who uses it|Data lineage~Where every input comes from and how it is changed|Model card~Purpose, data, limits and owner on one page|Risk class~How much damage a wrong answer can do|Validation~Evidence that it beats a simple benchmark on unseen data|Human in the loop~Who signs off and on which cases|Monitoring~What is measured while it runs and who sees it|Incident response~What happens when it is wrong|Retirement~When it is switched off and what replaces it" %}

The model card is the item that is easiest to keep next to the code. A short file in the repository is enough, and the agent can draft it from the code and the tests:

```markdown
# Model card: quality tilt model

- **Purpose:** scores shares on profitability and balance sheet strength, to tilt the equity fund
- **Data:** financial statements and prices from the governed data platform
- **Validation:** adds 0.5% a year over the benchmark on the last 5 years out of sample, against 1.0% in the full backtest
- **Limits:** not validated for small caps or after a change in the index, and the edge fades when many funds use the same signal
- **Owner:** portfolio analytics, reviewed every quarter
```

## Nine Risks, Each with an Owner

Every risk gets one person who owns it, one metric that shows it and a level at which it goes to someone higher:

{% include mf-rows.html tone="agent" items="Model~Error against a simple benchmark~Model validation|Operational~Failed or late runs~Operations|Concentration~Reliance on one vendor or one model~Architecture|Cyber and adversarial~Instructions hidden in the data an agent reads~Security|Privacy~Personal data sent to a language model~Privacy officer|Fairness~Outcomes that differ between groups~Model owner|Reputational~Wrong statements in front of a client~Communications|Hallucination~Share of statements not backed by the data~Model owner|Concept drift~Error on recent data against the past~Model owner" %}

Fairness is the one with a real trade-off. When two groups have different base rates, a model cannot be equally accurate for both and also make the same share of false alarms for both. Someone has to choose the criterion and write down why.

## A Language Model as a Fallible Employee

A language model writes the most plausible next words, so a {% include tip.html t="hallucination" label="made-up answer" %} is part of how it works and no bug that goes away in the next version. Managing it looks like managing a capable new colleague who sometimes sounds sure when they are wrong:

{% include mf-rows.html tone="agent" cols="2" items="Onboarding~Fine-tuning on your own material|Job description~The system prompt and the tools it may use|Reference material~Your documents, retrieved at question time|Four-eyes principle~A person signs off before it reaches a client|Performance review~Continuous evaluation on questions with known answers|Discipline~Guardrails on what goes in and what comes out|Compliance training~Alignment with your rules and values|Audit trail~A log with the model version of every answer" %}

The reference material is the weakest link. {% include tip.html t="rag" label="Retrieval of your own documents" %} can only be as good as the passages it finds, so the way documents are split, the embeddings that match them to the question and how often the index is rebuilt matter more than the model. Test it with questions you already know the answers to.

## Guardrails by Design

A guardrail is a check around the agent, not a request in its prompt. Layering them keeps one failure from reaching a decision:

{% include mf-flow.html nodes="logic~filter~Input check~Removes secrets and unexpected instructions|agent~robot~Agent~Reads, chooses tools and explains|logic~scale-balanced~Output check~Code verifies figures and format|you~user~Sign-off~A person approves what matters" legend="logic~Code|agent~AI agent|you~You" %}

Start with tight limits, such as read-only tools and a fixed list of actions, and loosen them only when the evaluation shows it is safe. This is how the [Finance Toolkit and Finance Database MCP servers](/projects/financetoolkit/mcp) are built, and why the hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) block commands before they run.

## Testing an Agent

An agent needs the kind of test a function gets, adapted to the fact that its answers vary:

{% include mf-rows.html tone="logic" items="Evaluation set~A few cases with figures you checked by hand, rerun after every change|Repeat the run~The same input several times, then look at the spread|Fail closed~Output that fails a check is flagged, not passed on|Person in the loop~Anything that reaches a decision has a log of what the agent saw|Limit the tools~Read-only tools cannot change data by mistake|Theory as the check~Identities such as assets minus liabilities or a DV01 that adds up" %}

An accuracy figure is only worth quoting when it comes from your own evaluation set, because it depends on the model, the documents and the question.

## Rules from Regulators

Regulation sorts uses of AI by risk. The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"} has four tiers: practices that are banned, high-risk systems with strict requirements, systems that must be transparent and everything else, and it applies in phases. Creditworthiness scoring of people is on its list of high-risk uses, so for credit models the nine items above are a legal requirement, and for others they are good practice. Model risk guidance such as the Federal Reserve's SR 11-7 asks for the same things: a clear purpose, validation and ongoing monitoring. Check which tier your own use falls in, because that decides how much evidence you need.

The last chapter works three models through, step by step, with these checks inside them.

[Agentic Financial Models](/modelling/agentic-financial-models){: .btn .btn--info .btn--large .align-center}

{% include tips-script.html %}
