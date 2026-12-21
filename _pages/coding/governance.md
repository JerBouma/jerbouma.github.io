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

Take the quality tilt from the business case. A model scores shares on profitability and balance sheet strength, the equity fund tilts towards the best scores, and the backtest says the tilt adds 1.0% a year before costs. Before a euro of client money follows that score, someone has to decide the model is fit for the purpose, and after launch someone has to keep checking that it still is. That work is governance. It happens while the model is built, and an agent can keep its answers up to date in the repository next to the code.

## The Nine-Item Checklist

A model is ready for production when each of nine questions has an answer you can point to. For the tilt:

{% include mf-cards.html cols="3" tone="logic" items="1~Purpose~The decision the model supports. For the tilt that is the portfolio manager who sets the weights each month, and nothing else.|2~Data lineage~Where every input comes from, so a validator can rebuild the score from the raw statements without asking anyone.|3~Model card~A short file with the purpose, the data, the limits and the owner on one page.|4~Risk class~How much evidence the other items need. A tilt on a EUR 2 billion fund can do real damage, so it needs more than a model portfolio nobody trades.|5~Validation~Evidence that the model beats a simple benchmark on data it has not seen.|6~Human in the loop~Who signs off, and on which cases.|7~Monitoring~What is measured while the model runs, and who sees the numbers.|8~Incident response~What happens when the model is wrong.|9~Retirement~When the model is switched off, and what replaces it." %}

A model that cannot answer one of these is not ready, however good its backtest looks.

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
- **Validation:** adds 0.5% a year over the benchmark on the last 5 years out of sample, against 1.0% in the full backtest
- **Limits:** not validated for small caps or after a change in the index, and the edge fades when many funds use the same signal
- **Owner:** portfolio analytics, reviewed every quarter
```

Write the monitoring thresholds into the card before launch. A threshold agreed after a bad quarter tends to be set wherever that quarter ended.

## Nine Risks, Each with an Owner

Beyond the checklist the model can fail in nine ways. Each has one owner, one metric that shows it and a level at which the problem goes to someone higher:

{% include mf-rows.html tone="agent" items="Model~Error against a simple benchmark, such as equal weights across the same shares~Model validation|Operations~Failed or late runs, such as a trade list that is not ready before the dealing cut-off~Operations|Concentration~Reliance on one data vendor or one model provider, so the design should let either be swapped~Architecture|Security~Instructions hidden in what the agent reads, such as a PDF that tells it to ignore its limits~Security|Privacy~Whether personal data may be sent to a language model at all~Privacy officer|Reputation~The wrong statement in front of a client~Communications|Fairness~Whether the model treats groups alike, which needs a chosen criterion~Model owner|Hallucination~The share of statements the data does not back~Model owner|Concept drift~The error on recent data compared with the past~Model owner" %}

Fairness is the one with a real trade-off. When two groups have different base rates, a model cannot be equally accurate for both and also give both the same share of false alarms. A tilt on shares matters less here than a credit score does, but someone has to pick the criterion and write down why.

A drift metric is only useful next to a yardstick. For the tilt it is the break-even from the business case: the edge stops paying when about 22% of the 1.0% backtest holds, which is roughly 0.22% a year. Each quarter the owner compares the realised excess return with that line and writes the result into the card. When the signal fades towards it, the choice is to review the score, cut the allocation or retire the model.

## A Language Model as a Fallible Employee

A language model writes the most plausible next words, so a {% include tip.html t="hallucination" label="made-up answer" %} is part of how it works and no bug that goes away in the next version. Treat the agent like a capable new colleague who sometimes sounds sure when they are wrong. You would not give that colleague full access to the client file on day one, and you would read what they send before it leaves the building:

{% include mf-cards.html cols="3" tone="agent" items="file-lines~Onboarding~The job description is the system prompt and a short list of tools. The reference material is your own documents, and fine-tuning on them is rarely the first step.|user~Four eyes~A person signs off before a statement reaches a client.|chart-line~Performance review~Continuous evaluation on questions whose answers you already know.|shield-halved~Discipline~Guardrails on what goes in and what comes out.|book~Compliance training~Your house rules go into its instructions, because training the model on them does not make it follow them.|list-check~Audit trail~A log of the model version behind every answer, so a wrong answer can be traced." %}

The reference material is the weakest link. {% include tip.html t="rag" label="Retrieval of your own documents" %} can only be as good as the passages it finds, so the way documents are split, the embeddings and how often the index is rebuilt matter more than the model. Test it with questions you know the answers to, and look at which passages came back as well as the answer.

## Guardrails by Design

A guardrail is a check around the agent, not a request in its prompt. An instruction such as "do not invent figures" is followed most of the time. A check in code is followed every time, and it can be tested. Layered, the checks keep one failure from reaching a decision:

{% include mf-steps.html items="logic~Input check~Removes secrets and unexpected instructions before the agent sees the text.|agent~The agent works~Reads, chooses its tools and explains the result.|logic~Output check~Recomputes the figures and checks the format, so a score that does not match the statements is rejected before anyone reads it.|you~Sign-off~A person signs off on what matters." %}

For the tilt, the agent drafts the commentary on this month's ranking, but the scores come from the tested function and the output check recomputes them from the statements. If the two disagree, the portfolio manager sees a flag and not a number that looks clean.

Start with tight limits, such as read-only tools and a fixed list of actions, and loosen them only when the evaluation shows it is safe. This is how the [Finance Toolkit and Finance Database MCP servers](/projects/financetoolkit/mcp) are built, and why the hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) block commands before they run.

## Testing an Agent

An agent needs the tests a function gets, adapted to answers that vary from run to run:

{% include mf-cards.html cols="3" tone="logic" items="vial~Evaluation set~A few cases with figures you checked by hand, rerun after every change to the instructions, the tools or the model version. For the tilt, three shares whose scores the analyst has worked out on paper.|clock~Repeat the run~The same question asked several times should give the same figures. When the wording varies, the spread shows how far to trust a single answer.|filter~Fail closed~An output that fails a check is flagged and not passed on.|user~Person in the loop~Anything that reaches a decision, with a log of what the agent saw.|key~Limited tools~Read-only tools cannot change data by mistake.|scale-balanced~Theory as the check~Weights add up to 100%, and assets minus liabilities equal the surplus the balance sheet reports. A figure that breaks an identity has failed, however fluent the explanation." %}

An accuracy figure is only worth quoting when it comes from your own evaluation set. It depends on the model, the documents and the question, so a vendor's benchmark tells you little about your statements and your reporting dates.

## Rules from Regulators

Regulation sorts uses of AI by risk. The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"} and SR 11-7 are the two frames to know:

{% include mf-cards.html cols="2" tone="you" items="landmark~EU AI Act~Four tiers: banned practices, high-risk systems with strict requirements, systems that must be transparent, and everything else, applied in phases. Creditworthiness scoring of people is high-risk, so for a credit model the checklist is a legal requirement and for a tilt it is good practice. Whether the Act reaches a factor model depends on whether it counts as an AI system, which is a question for your compliance team.|building-columns~SR 11-7~Model risk guidance from the Federal Reserve and the OCC, issued in 2011 for banks and borrowed by many asset managers. A model is developed with a clear use, validated by people who did not build it, and governed with ongoing monitoring. Its phrase for validation is effective challenge: the validator should ask the questions the builder did not want to ask." %}

The last chapter works three models through, step by step, with these checks inside them.

[Agentic Financial Models](/modelling/agentic-financial-models){: .btn .btn--info .btn--large .align-center}

{% include tips-script.html %}
