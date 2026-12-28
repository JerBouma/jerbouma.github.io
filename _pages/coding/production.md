---
title: From Project to Production
seo_title: "Azure and Databricks for Financial Models"
excerpt: "The building blocks of a financial model in production: access, data in bronze, silver and gold, the model, CI/CD, scheduled runs, agents and apps, and monitoring."
description: "Putting a financial model into production: medallion data layers, CI/CD with tests and security checks, scheduled runs, access and monitoring."
permalink: /modelling/production
guide_published: 2026-12-23
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

A model on your laptop answers you. In production it answers other people, and they act on the answer. Sooner or later one of them asks about the ranking of 31 March: which data was it made of, which version of the model made it, who could change either and can you make it again? Each block in this chapter exists because one of these questions, or the daily running of the model, depends on it:

{% include mf-tower.html items="key~Access and setup~Who may do what, and where it runs~#access-and-setup|database~Data~From raw delivery to a table the model trusts~#data-engineering|cube~The model~One tested package and its settings~#the-model|code-branch~CI/CD~Every change is checked before it goes live~#cicd|clock~Runs~The model runs on its own and records what it did~#scheduled-jobs|robot~Agents and apps~How people reach the answers~#agents-and-apps|gauge-high~Monitoring and recovery~You hear it when something is wrong~#monitoring-and-recovery" %}

Read the figure from the bottom up, as each block rests on the ones below it. Building goes differently: take one source, one formula and one result through all seven first, and widen from there.

## Access and Setup

Every person and every program gets its own identity, with only the rights its work needs. A scheduled job that runs under a colleague's account stops working the day that colleague leaves. Passwords and keys live in a vault or in the platform, never in the code.

{% include mf-cards.html items="user~People~Read results. They do not change production by hand.|gear~Jobs and pipelines~Write the data and release new versions.|robot~Agents and apps~Read only, and never more than the person who is asking may see." %}

Describe the storage, rights and schedules in files too, which is called infrastructure as code. A change then gets the same review as a change to the model, and you can build a second copy of the whole setup to test in.

## Data Engineering

Data moves through three layers, known as the medallion structure:

{% include mf-cards.html items="box-archive~Bronze~What arrived, exactly as it arrived, with its source and date. It is added to and never changed.|filter~Silver~Cleaned and checked: the same units and identifiers, no duplicates, every figure with the date it was published.|bullseye~Gold~Ready for one purpose, such as the input of the model or the scores it produced." %}

Because bronze keeps the original, the other two can always be rebuilt. Between the layers sit checks that ask whether everything arrived, whether it is today's data and whether the figures make sense. When one fails, decide up front whether the run stops or the row is set aside and reported. A row that disappears without a message is the dangerous case, because the ranking still looks fine.

Financial figures also get restated, so record when each one became known:

{% include mf-cards.html cols="2" style="figure" tone="data" items="~Published 1 February~Company B reports its equity. A ranking of 31 March uses this figure, also when you make it again in December.~100|~Restated 1 August~B corrects the figure. It is added as a new row and the old one stays.~90" %}

Overwrite the 100 and the old ranking can no longer be explained, and a backtest uses knowledge nobody had at the time.

## The Model

This is the project from the earlier chapters, built into one package with a version number. Jobs, agents and apps all call that package, so the same input gives the same number everywhere. Settings that change the outcome, such as the weights of a score, are kept in a file and reviewed like code.

## CI/CD

{% include tip.html t="cicd" label="CI/CD" %} stands for continuous integration and continuous delivery. The first checks every change automatically, and the second moves the checked version to production. A change that fails a check goes no further:

{% include mf-rows.html numbered="true" items="Code quality~The layout, the style rules and whether each function gets what it expects|Tests~Unit, integration, end-to-end and performance tests, and the output compared with the previous version|Security~No keys in the code, no known weaknesses in the packages, the code or the container|Build~One package, often inside a container, with a version that is never reused" %}

That one build then moves through the environments. It is not built again, so what you tested is what runs:

{% include mf-ladder.html items="code~Development~Free to break, with sample data|flask~Acceptance~Like production, with a fixed copy of real data|user-check~Approval~Someone other than the author agrees|rocket~Production~Only the pipeline can write here" %}

A model needs one check that ordinary software does not have. All tests can pass while every score has moved, so the old and new version run on the same data and the approver sees the difference. With made-up figures:

| Company | Old score | New score | Reason |
|:--|--:|--:|:--|
| A | 4 | 4 | |
| C | 3 | 2 | Debt now counts |
| B | 0 | 0 | |

When a release turns out to be wrong, put the previous version back. A score that someone has already used cannot be taken back, so make a new run, mark the old one as replaced and tell the users.

## Scheduled Jobs

Most financial models do not need a server that is always on. A job starts when new data has arrived, runs and stops. It keeps a record with every result:

{% include mf-rows.html tone="data" items="Run~31 December, first run|Data~Published up to 30 December|Model~Version 1.4|Companies~3 expected, 3 scored|Started by~The scheduled job" %}

Running the same job twice should give one result, not two, and a new run never overwrites an earlier one. With that record the four questions from the start have an answer.

## Agents and Apps

People reach the results through a report, an app or an agent. None of them calculates anything itself: they read a finished run or call the package.

An app shows the answer together with the date of the data and the run it came from:

<figure class="mf-app" aria-label="Mock app screen with the ranking of three made-up companies">
  <header><strong>Share-picking score</strong><span>data to 30 Dec · run 2026-12-31-a</span></header>
  <ol><li>A<span style="--w:100%"></span>4</li><li>C<span style="--w:75%"></span>3</li><li>B<span style="--w:3%"></span>0</li></ol>
  <p>Ranking unchanged since the previous run.</p>
</figure>

An agent is worth it when the next step depends on what it finds, and steps that are always the same belong in a job. It consists of a {% include tip.html t="llm" label="language model" %}, tools that call your package (often through {% include tip.html t="mcp" label="MCP" %}) and the code that decides what happens next. The model writes plausible words and does not check them, so every figure it quotes has to come from a tool.

## Monitoring and Recovery

A job that reports success can still be wrong, so watch more than that:

{% include mf-cards.html cols="2" items="play~Did it run?~Failures and duration, and an alarm when a run never started.|calendar-check~Was the data good?~The date of the data, how many companies came in and how many were set aside.|gauge-high~Does it still make sense?~Scores that jump, or input outside what the model was made for.|clock-rotate-left~Can you get it back?~A copy of the original data, the code and the run records that you have restored at least once." %}

Every alert needs a person who acts on it. An agent also gets a fixed set of questions with known answers, run again whenever the language model or the prompt changes. [Governance](/modelling/governance#testing-an-agent) covers this and who signs off.

## Azure, Databricks and GitHub

The blocks stay the same on every platform, only the names differ:

| Block | {% include tip.html t="azure" label="Azure" %} | {% include tip.html t="databricks" %} | GitHub only |
|:--|:--|:--|:--|
| Access and setup | Entra ID, Key Vault | Unity Catalog | Repository secrets |
| Data | Data Lake Storage | Delta tables, Lakeflow pipelines | Dated files |
| CI/CD | Azure DevOps | Declarative Automation Bundles | GitHub Actions |
| Runs | Container Apps jobs | Lakeflow Jobs | Scheduled workflow |
| Agents and apps | Foundry, Container Apps | Agent Bricks, Databricks Apps | A static page |
| Monitoring | Azure Monitor | MLflow | Workflow failure e-mails |

The first two combine well: Azure Databricks signs people in with Entra ID and can keep its tables in the Data Lake. Databricks earns its place with a lot of data or several teams sharing tables. A score for three companies does not need it.

## The Same for a Hobby Project

On your own, one repository on GitHub holds everything. The [project skeleton](/modelling/setting-up-your-project) comes with a workflow that checks each pull request and one that runs the model on a schedule.

{% include mf-cards.html cols="2" items="check~Keep~Tests with one value worked out by hand, fixed package versions, secrets outside the code, the original data and a record of each run.|forward~Skip for now~Separate environments, a second approver, infrastructure as code, a data platform and containers." %}

Scheduled workflows on GitHub [can start late](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule){: target="_blank"} and are switched off after 60 days without activity in a public repository, so check the date of the last result. Once someone else relies on your score, or money moves because of it, add what you skipped.

{% include tips-script.html %}
