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

Take the quality tilt from the business case. A model scores shares on profitability and balance sheet strength, the equity fund tilts towards the best scores, and the backtest says the tilt adds 1.0% a year before costs. Before a euro of client money follows that score, someone has to decide the model is fit for the purpose, and after launch someone has to keep checking that it still is. That work is governance, and it has to happen while the model is built, not at the end. The questions it asks, such as what the model is for, where its data comes from and who watches it, are easiest to answer while the model is being built, and an agent can keep those answers up to date in the repository next to the code.

## The Nine-Item Checklist

A model is ready for production when each of nine questions has an answer you can point to. The first is purpose: which decision the model supports and who acts on it. For the tilt that is the portfolio manager who sets the weights each month, and nothing else. The second is data lineage, which means knowing where every input comes from and every change made to it, so that a validator can rebuild the score from the raw statements without asking anyone. The third is the model card, a short file that puts the purpose, the data, the limits and the owner on one page.

The risk class comes next, and it sets how much evidence the other items need. A tilt on a EUR 2 billion fund can do real damage, so it needs more than a tilt on a model portfolio that nobody trades. Validation is the evidence that the model beats a simple benchmark on data it has not seen. Human in the loop names who signs off and on which cases. Monitoring says what is measured while the model runs and who sees the numbers. Incident response says what happens when the model is wrong, and retirement says when it is switched off and what replaces it. A model that cannot answer one of these is not ready, however good its backtest looks.

### What the Validator Checks

When a validator reads the tilt model, the first question is whether the backtest is honest. Much of the 1.0% a year can come from choices made on the same history it is tested on: which ratios went into the score, how they were weighted and how many variants were tried before one was kept. The more variants were tried, the more the best one looks like skill, which is what the {% include tip.html t="overfitting" label="overfitting" %} entry in the glossary describes. The validator asks for the number of variants and for the result of the chosen one on data that was not used to pick it.

Next comes {% include tip.html t="leakage" label="leakage" %}. Financial statements are published weeks after the period they describe, so a score built on year-end figures is only usable from the publication date. A backtest that uses those figures from the first day of the year looks better than anything an investor could have done. Costs come third: the 0.15% a year of trading costs must match the turnover the backtest really produces. The last check is survival. A backtest run on today's index members leaves out the companies that failed along the way, and for a balance sheet score those are the ones it should have avoided, so their absence flatters the result. The validator writes the outcome as a short report with one verdict: approved, approved with limits, or rejected. The limits go straight into the model card.

### Who Signs Off

The model owner, a portfolio analyst in this example, writes the model card and answers for the monitoring. A validator who did not build the model checks the evidence, and the risk function confirms the risk class. The head of portfolio management decides on the use, because that is where the money moves. I would not let one person be both owner and validator of the same model, even on a small fund, since the person who wrote the score is the last one who should judge whether it works.

The model card is the item that is easiest to keep next to the code. A short file in the repository is enough, and the agent can draft it from the code and the tests, after which the owner checks every figure against the validation report. For the tilt it could read:

```markdown
# Model card: quality tilt model

- **Purpose:** scores shares on profitability and balance sheet strength, to tilt the equity fund
- **Data:** financial statements and prices from the governed data platform
- **Validation:** adds 0.5% a year over the benchmark on the last 5 years out of sample, against 1.0% in the full backtest
- **Limits:** not validated for small caps or after a change in the index, and the edge fades when many funds use the same signal
- **Owner:** portfolio analytics, reviewed every quarter
```

The card is also the place where the monitoring thresholds are written down before launch, and that matters more than it sounds. A threshold agreed after a bad quarter tends to be set wherever the bad quarter ends.

## Nine Risks, Each with an Owner

Beyond the checklist, the model can fail in nine ways, and each has one owner, one metric that shows it and a level at which the problem goes to someone higher. The model itself is owned by model validation, which measures the error against a simple benchmark, such as equal weights across the same shares. Operations owns the failed or late runs, which for a monthly tilt means a trade list that is not ready before the dealing cut-off. Architecture owns concentration, the reliance on one data vendor or one model provider, and the design should let one of those be swapped without rebuilding the rest.

Security owns the cyber and adversarial risk. For an agent that reads documents this means instructions hidden in the text it reads, for example a PDF that tells the agent to ignore its limits. The privacy officer decides whether personal data may be sent to a language model at all, which the compliance side makes, not the analyst. Communications owns the reputational risk, the wrong statement in front of a client, and the model owner keeps the rest: fairness, hallucination, which is the share of statements the data does not back, and concept drift, which is the error on recent data compared with the past.

Fairness is the one with a real trade-off. When two groups have different base rates, a model cannot be equally accurate for both and also make the same share of false alarms for both. A tilt on shares matters less here than a credit score does, but the same choice comes up in both, and someone has to pick the criterion and write down why.

Concept drift needs a metric that is compared with something, not read on its own. An error of 2% a month means little until it is set against the error the model made in the years it was validated on. For the tilt, the yardstick is the break-even from the business case. The edge stops paying when about 22% of the 1.0% backtest holds, which is roughly 0.22% a year, so that is the level the realised excess return is compared with each quarter. When the signal fades towards that line, the owner has a decision to take: review the score, cut the allocation or retire the model. The model owner reviews the comparison every quarter and writes the result into the card.

## A Language Model as a Fallible Employee

A language model writes the most plausible next words, so a {% include tip.html t="hallucination" label="made-up answer" %} is part of how it works and no bug that goes away in the next version. The useful way to manage it is to treat the agent like a capable new colleague who sometimes sounds sure when they are wrong. You would not give that colleague full access to the client file on day one, and you would read what they send before it leaves the building.

Onboarding is about the material the agent reads, and fine-tuning on your own documents is rarely the first step. The job description is the system prompt and the list of tools it may use, and that list should be short. The reference material is your own documents, retrieved when a question is asked. Four eyes apply as they do for any analyst: a person signs off before a statement reaches a client. Performance review means continuous evaluation on questions whose answers you already know. Discipline is the set of guardrails on what goes in and what comes out. Compliance training, in this comparison, is the alignment of the agent with your house rules, which you write into its instructions because training the model on them does not make it follow them. The audit trail is a log that records the model version behind every answer, so a wrong answer can be traced after the fact.

The reference material is the weakest link. {% include tip.html t="rag" label="Retrieval of your own documents" %} can only be as good as the passages it finds, so the way documents are split, the embeddings that match them to the question and how often the index is rebuilt matter more than the model. Test it with questions you already know the answers to, and look at which passages came back, not only at the answer that was written from them.

## Guardrails by Design

A guardrail is a check around the agent, not a request in its prompt. An instruction such as "do not invent figures" will be followed most of the time, and that is not good enough for a number that moves a portfolio. A check in code is followed every time, and it can be tested. Layering them keeps one failure from reaching a decision. An input check removes secrets and unexpected instructions before the agent sees the text. The agent then reads, chooses its tools and explains the result. An output check, written in code, recomputes the figures and checks the format, so a score that does not match the statements is rejected before anyone reads it. A person signs off on what matters last.

For the tilt, that means the agent can draft the commentary on this month's ranking, but the scores come from the tested function and the output check recomputes them from the statements. If the two disagree, the output is flagged and the portfolio manager sees the flag, not a number that looks clean.

Start with tight limits, such as read-only tools and a fixed list of actions, and loosen them only when the evaluation shows it is safe. This is how the [Finance Toolkit and Finance Database MCP servers](/projects/financetoolkit/mcp) are built, and why the hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) block commands before they run.

## Testing an Agent

An agent needs the kind of test a function gets, adapted to the fact that its answers vary from run to run. The first test is an evaluation set: a few cases with figures you checked by hand, rerun after every change to the instructions, the tools or the model version. For the tilt, that could be three shares whose scores the analyst has worked out on paper. The second is to repeat the run. The same question asked several times should give the same figures, and when the wording varies, the spread tells you how far to trust a single answer.

The rest are habits rather than tests. Fail closed, so an output that fails a check is flagged and not passed on. Keep a person in the loop for anything that reaches a decision, with a log of what the agent saw. Limit the tools, so that read-only tools cannot change data by mistake. And use theory as the check: the weights of a portfolio must add up to 100%, and assets minus liabilities must equal the surplus that the balance sheet reports. An agent that produces a figure which breaks an identity has failed, however fluent the explanation sounds.

An accuracy figure is only worth quoting when it comes from your own evaluation set, because it depends on the model, the documents and the question. A number from a vendor's benchmark tells you little about your statements and your reporting dates.

## Rules from Regulators

Regulation sorts uses of AI by risk. The [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"} has four tiers: practices that are banned, high-risk systems with strict requirements, systems that must be transparent and everything else, and it applies in phases. Creditworthiness scoring of people is on its list of high-risk uses, so for a credit model the checklist above is a legal requirement, and for a tilt on shares it is good practice. Whether the Act reaches a factor model at all depends on whether it counts as an AI system under the Act's definition, which is a question for your compliance team and not something to assume either way.

Model risk guidance in the United States is more specific about the process. The Federal Reserve and the OCC issued SR 11-7 in 2011 on model risk management. It is written for banks, but many asset managers borrow its structure: a model is developed and implemented with a clear use, it is validated by people who were not involved in building it, and the whole cycle is governed, with ongoing monitoring of the results. Its phrase for the validation step is "effective challenge", which is the idea behind the four checks above: the validator should ask the questions the builder did not want to ask.

The last chapter works three models through, step by step, with these checks inside them.

[Agentic Financial Models](/modelling/agentic-financial-models){: .btn .btn--info .btn--large .align-center}

{% include tips-script.html %}
