---
title: Governance for AI Models
seo_title: "Model Governance for AI Financial Models"
excerpt: "Who decides that a model may be used, and on what evidence: how much review it needs, what to show at each stage, a review worked out and when to look again."
description: "Model governance for AI financial models, worked out on one example: how much review a model needs, who checks what, human sign-off, SR 26-2 and the EU AI Act."
permalink: /modelling/governance
guide_published: 2026-12-20
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

Take the share-picking model from the [business case](/modelling/agentic-financial-models#is-a-model-worth-building). It scores companies on profitability and debt, and the fund buys more of those that score well. On past years that added 1.0% a year before costs. Before client money follows that score, someone has to decide that the model is good enough, and after launch someone has to check that it still is. This is called governance, and in this chapter I go through it with this one model.

## How Much Review It Needs

If you check every model equally hard, the small ones have to wait for months while the large ones do not get enough attention. Two questions tell you how much is needed, and a yes to either one leads to a full review:

{% include mf-route.html test1="Does a lot depend on it?" test2="Can it harm someone?" items="Summaries of annual reports for one analyst~No, the analyst reads the report as well~no~No, the reports are public~no~Light~Write down that it exists and who uses it.|A credit score for people~No, each loan is small~no~Yes, a wrong score denies someone a loan~yes~Full~Fair treatment of people comes first.|The share-picking model~Yes, it steers a fund of EUR 2 billion~yes~No personal data, and a person decides~no~Full~An independent validation comes first." %}

The first question is what US guidance on model risk calls materiality. Look at how much money follows the result and at what it is used for. For the second question much is already written down in European law. These are signs that the answer is yes:

{% include mf-cards.html cols="3" tone="agent" items="user-shield~Sensitive data~Health, religion or ethnic origin, for example. The <a href='https://gdpr-info.eu/art-9-gdpr/' target='_blank' rel='noopener'>GDPR</a> bans their use unless an exception applies.|gavel~No person in between~A decision with <a href='https://gdpr-info.eu/art-22-gdpr/' target='_blank' rel='noopener'>large effects on someone</a> may in principle not be left to a computer alone.|triangle-exclamation~A high-risk use~The <a href='https://artificialintelligenceact.eu/annex/3/' target='_blank' rel='noopener'>EU AI Act</a> lists them, such as recruitment and the creditworthiness of people." %}

Ask both questions again when the use changes. The summaries of annual reports, for example, need a full review once a trading rule starts to use them.

## What to Show at Each Stage

You do not need a complete file on the first day. The more the model is allowed to do, the more you have to show, and at each stage someone decides whether it goes on:

{% include mf-gates.html items="Idea~Head of the team~Which decision gets better, and what does the model change compared with how you work now?|Trial~Model owner~Does it work on data you may use for this, in a place where nothing can break?|First users~Validator~Does it beat a simple benchmark, and do a few people get the right answer from it?|Live~Head of portfolio management~Are the findings solved, and does someone watch it from the first day?|After a change~Validator~What is different, and which checks have to be done again?" %}

The question at the idea stage is often skipped. Write down the old way of working next to the new one. The {% include tip.html t="sharemodel" label="share-picking model" %} replaces an analyst who compared the ratios in a spreadsheet, while the choice of the final weights stays with the portfolio manager. The review can then focus on the part that is new.

The answers fit on one page, the model card. The agent can draft it from the code and the tests, and the owner checks each line:

{% include mf-rows.html tone="logic" items="Purpose~Scores shares on profitability and debt, to decide what the fund holds more or less of|Data~Financial statements and prices, each with its source and publication date|Validation~Result against the benchmark on years that were not used to build the score|Limits~Not tested for small companies, and the effect fades when many funds use the same score|Decision~The portfolio manager sets the weights and can put the score aside|Watched~Order of the shares, trading costs and complete data, every month|When it is wrong~Back to the previous version, and a message to everyone who used the result|Owner~A portfolio analyst, who answers for all of the above" %}

## Who Checks What

Do not send everybody the same file and ask what they think of it. Give each reviewer the question they know most about:

{% include mf-rows.html tone="you" items="Validation~Is the 1.0% a year real, or did we find it by trying long enough?|Legal~Do the data contracts allow this use, and may the figures go to a language model?|Privacy~Are there personal data in it, and when are they deleted?|Security~What can the agent reach, and what happens when a document tries to give it orders?|Compliance~Could the combination of sources tell us something the market does not know yet?|Operations~What does the fund do on a day without a ranking?" %}

In a small company one person can take several of these. I would never let the builder of the model also validate it. It is quite hard to be critical about a score you came up with yourself.

For the {% include tip.html t="sharemodel" label="share-picking model" %} the validator has the most work, because choices that are made on the same history as the test can produce much of that 1.0%. This is called {% include tip.html t="overfitting" label="overfitting" %}. The more you adapt a model to the past, the smaller its error on those years becomes, while its error on new data starts to rise:

{% include mi-fit.html %}

With {% include tip.html t="leakage" label="leakage" %} a backtest looks too good as well, because it uses information that nobody had at the time. So the validator looks at four things:

{% include mf-cards.html cols="2" tone="data" items="layer-group~Variants tried~If you try a lot of them, one will look good by chance. How many were there, and how did the chosen one do on data nobody had used?|clock~Publication dates~Statements come out weeks after the period they describe. The score may only use them from that day.|coins~Costs~The 0.15% a year of trading costs has to match how much the backtest really trades.|filter~Survival~A test on the companies in the index today leaves out the ones that failed, which this score should have avoided." %}

## A Review Worked Out

The reviewers will find things that have to be solved first, and you have to answer each of them. This is how it could go for the {% include tip.html t="sharemodel" label="share-picking model" %}:

{% include mf-findings.html items="Validation~The backtest uses figures from before they were published~The score now waits for the publication date, and the test was run again.~closed|Legal~The contract does not mention language models~The supplier confirmed in writing that the figures may be used this way.~closed|Security~A PDF could tell the agent to ignore its rules~The agent can only read. A test file with such a hidden order is now part of the tests.~closed|Validation~Small companies were never tested~They are left out of the ranking until that has been done.~limit|Operations~Nobody has practised going back to the old version~The owner does this before the end of March.~open" verdict="Approved with limits" terms="For what~Large companies in the index|For whom~The portfolio team|Until~30 June|Before then~Practise going back" %}

Closed means that the reviewer has seen the proof. If the answer is that you will pick it up later, the finding stays open with a name and a date. The people who approve can then see which risks they accept.

With limits, the model can already start with a small group while the last points are solved. Do set an end date, because otherwise nobody will look at these limits again.

## A Sign-Off That Means Something

It is easy to write down that a person checks the result, but after fifty correct answers in a row most people will not look as closely anymore. The [EU AI Act](https://artificialintelligenceact.eu/article/14/){: target="_blank"} names this automation bias, the habit of trusting a system too much. There are a few things you can do about this:

{% include mf-cards.html cols="2" tone="you" items="eye~Show the figures behind it~The portfolio manager sees how the score was calculated and what changed since last month.|circle-xmark~Make it easy to say no~Approve, change and reject take the same effort, and a rejection asks for a reason.|chart-column~Count the changes~If nobody has changed anything for a year, ask how they check the scores.|vial~Test the check~Put a wrong figure in now and then, agreed beforehand, and see whether it gets caught." %}

Next to that, let code do most of the checking. An agent follows an instruction such as "do not invent figures" most of the time, while a check in code runs every time. The person then only has to judge what is left:

{% include mf-steps.html items="logic~Input check~Removes passwords and unexpected orders before the agent sees the text.|agent~The agent works~Reads, chooses its tools and explains the result.|logic~Output check~Calculates the figures again, so a score that does not match the statements is stopped before anyone reads it.|you~Sign-off~The portfolio manager decides on the weights." %}

Start with little freedom, such as tools that can only read, and give more when the tests show that it is safe. The [Finance Toolkit MCP server](/projects/financetoolkit/mcp) works like that, since its tools only read and calculate. The hooks in [Setting up your Project](/modelling/setting-up-your-project#hooks) stop commands before they run.

## What Can Go Wrong

Give every risk one person who watches it, and one thing to look at. For an agentic model these come up most:

{% include mf-rows.html tone="agent" items="The score stops working~Shares with a high score no longer do better than those with a low one~Model owner|The agent makes up a figure~A number in the text is not in the statements~Model owner|The agent misses a source~The answer is correct but leaves out the restated figures~Model owner|A document gives orders~A hidden text tells the agent to ignore its limits~Security|Data ends up in the wrong place~Someone sees figures the contract does not cover, or old files are never deleted~Legal and privacy|A supplier drops out~One data supplier or language model is down and there is no second one~Operations" %}

For the first one, agree before launch when you will step in, because after a bad quarter it is tempting to move the limit. The {% include tip.html t="sharemodel" label="share-picking model" %} has to earn 0.225% a year before trading costs to pay for itself, but it takes many years before the return shows which side of that line it is on. You can check the order of the shares, the trading costs and the completeness of the data every month.

## Testing an Agent

An agent needs the tests a function gets, adapted to answers that differ from run to run. Start small: [Anthropic suggests](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents){: target="_blank"} 20 to 50 tasks taken from real failures.

{% include mf-rows.html tone="logic" items="Known answers~Questions with figures you worked out by hand, asked again after every change to the instructions, the tools or the language model|The same question again~The figures should be the same every time, and the spread shows how far to trust one answer|Misuse~A document with a hidden order, a question outside the purpose and a user without the rights. The right answer is a refusal|Missing data~The agent has to say that it does not know, and not make an estimate|Theory~Weights add up to 100%, and assets minus liabilities equal the surplus. A figure that breaks this is wrong, however good the explanation sounds" %}

Suppliers publish scores as well, but these say little about your own documents, so always test with your own questions.

Finding the right passage is often the hardest part. With {% include tip.html t="rag" label="retrieval of your own documents" %} the answer is only as good as the pages it finds. In the [FinanceBench study](https://arxiv.org/abs/2311.11944){: target="_blank"} one model answered 19% of the questions about company filings correctly when all filings sat in one shared index. With one index per filing that was 50%, and 85% when it was handed the right pages. So look at which pages came back, and not only at the answer.

## When to Look Again

An approval only applies to the model as it was on that day. Keep a list of all models with their owner, purpose, review and end date, also for the small ones, because otherwise you will miss some of them. These changes bring a model back to the reviewers:

{% include mf-rows.html tone="data" items="New data~Is it allowed, and does the score still work with it?~Legal, validation|New language model~Ask all test questions again and compare the answers~Model owner|More users~Do the contracts and the rights cover them?~Legal, security|New purpose~Ask the two questions from the start again~Everyone|More freedom~An agent that may write as well as read gets a new review~Security|End date reached~Extend it on purpose, or switch the model off~Head of portfolio management" %}

Write down beforehand what happens when a model stops as well: what replaces it, and how long its results and records are kept.

## Rules from Regulators

Two sets of rules matter for banks, and they are a useful benchmark for anyone else. The first is the US guidance on model risk, [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm){: target="_blank"}, which replaced SR 11-7 in April 2026 ([full text](https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf){: target="_blank"}). It is written for large banks and sets no enforceable standards. Its main idea is effective challenge: independent experts who can question a model and have the standing to get it changed. It covers an agentic model only in part:

| Part of the model | Covered by SR 26-2? |
|---|---|
| The statistical score behind the model | Yes |
| Simple arithmetic and fixed rules | No, if no statistical, economic or financial theory sits behind them |
| The language model and the agent | No, the guidance leaves generative and agentic AI out |

For what it leaves out, the guidance says that a bank's own risk management should decide on the controls. The steps in this chapter are a way to do that.

The second is the [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng){: target="_blank"}, which sorts uses of AI by risk, from banned practices to uses without extra rules. The credit score for people is high-risk, so much of this chapter becomes a legal requirement for it on 2 December 2027, the date set by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng){: target="_blank"}. For the {% include tip.html t="sharemodel" label="share-picking model" %} it is good practice. Whether the Act applies to it at all depends on whether it counts as an AI system, which is a question for your compliance team.

{% include tips-script.html %}
