---
title: From Project to Production
seo_title: "Putting a Financial Model into Production"
excerpt: "What a financial model needs in production, block by block: access, data from raw to gold, CI/CD, scheduled runs, agents and apps, and monitoring, with the tools to look at."
description: "Putting a financial model into production: access, raw to gold data layers, CI/CD, scheduled runs, apps, agents and monitoring, with one worked example."
permalink: /modelling/production
guide_published: 2026-12-23
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

As long as a model runs on your laptop, you are the only one who uses it. In production other people make decisions with the result. Take the share-picking score from the earlier chapters, which ranks companies on what they earn and how much debt they carry. At some point the portfolio manager will ask where a result came from. Which data went in, which version of the model made it, who could have changed either, and can you make it again? To answer that you need more than the model. The package from [Structure your Model](/modelling/structure-your-model) stays as it is, and six building blocks go around it:

{% include mf-cards.html cols="3" items="key~Access and setup~Decides who may see the ranking and who may change the model, so that you know who changed what.|database~Data~Turns the files of the supplier into one checked table, so that you can look up which figure went into a score.|code-branch~CI/CD~Tests every change before it goes live and keeps the previous version, so that you can go back.|clock~Scheduled jobs~Runs the model on time without you, and records which data and which version it used.|robot~Agents and apps~Brings the ranking to people who do not read code. It shows the result and calculates nothing itself.|gauge-high~Monitoring and recovery~Sends a message when the ranking is late or looks wrong, and says who has to act." %}

You do not have to finish one block before you start on the next. Take one source, one formula and one result through all six first, and add the rest afterwards.

## Access and Setup

Every person and every program gets its own identity, with only the rights its work needs. For the {% include tip.html t="sharemodel" label="share-picking score" %} that could look like this:

| Who | May read | May change |
|:--|:--|:--|
| Portfolio manager | The ranking | Nothing |
| Analyst | The ranking, the data and the run records | The code and the settings, through a review |
| Approver | The same as the analyst | Releases a new version |
| Data pipeline | The files of the supplier | The data tables |
| Scheduled job | The data tables | Adds new results, never edits old ones |
| App or agent | What the person asking may see | Nothing |

Give these rights to a group and not to a person. When someone joins or leaves you change the group, and nobody has to remember which tables they could reach.

A company keeps its people and programs in one identity service. At Microsoft that is Entra ID: it signs in the analyst, and it gives the scheduled job an identity of its own, without a password that someone has to store. A job that runs under a colleague's account stops working the day that colleague leaves.

You will still need some keys, for example for the data supplier. Keep them in a vault that only the data pipeline may read, so that the code only contains the name of the key.

Keep test and production apart as well, each with its own data and rights, so that a test never overwrites the ranking the fund uses. Describe the storage, rights and schedules in files, which is called infrastructure as code. A change to them then gets the same review as a change to the model, and you can build a second copy of the whole setup to test in.

{% include mf-tools.html items="Entra ID~https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra~Signs in people and programs, and holds the groups that get the rights.|Key Vault~https://learn.microsoft.com/en-us/azure/key-vault/general/overview~Keeps keys and passwords out of the code.|Unity Catalog~https://docs.databricks.com/aws/en/data-governance/unity-catalog/~Decides who may see which table in Databricks, and shows where a table came from.|GitHub secrets~https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets~Enough for a small project with one or two keys." %}

## Data Engineering

Data arrives in a raw folder and then moves through three layers, known as the medallion structure. This is what happens to one figure of Company B, its equity:

{% include mf-medal.html example="Company B, equity" items="file~Raw~The files exactly as they were delivered. Nobody edits them.~“100,0”~in supplier-2026-02-01.csv|medal~Bronze~The same content in a table, with its source and the time it arrived. Rows are added and never changed.~“100,0”~from that file, 1 February 07:12|medal~Silver~Cleaned and checked, with the same units everywhere and the date each figure was published.~100 million euro~published 1 February|medal~Gold~Ready for one purpose, here the input of the score.~Debt to equity 1.5~150 of debt on 100 of equity" %}

Because the raw files are kept, every layer after them can be rebuilt. Between the layers sit checks, and you decide beforehand what happens when one fails:

| Check | Limit | When it fails |
|:--|:--|:--|
| Did everything arrive? | All 3 companies | The run waits and someone gets a message |
| Is it recent enough? | Prices of the last working day | The run waits and someone gets a message |
| Is it the same unit? | Millions of euros | The row is set aside and reported |
| Does it make sense? | Equity moved by less than half | The row is set aside and someone looks at it |

Always report a row that is left out, because the ranking will look fine without it.

Financial figures also get restated, so record when each one became known:

{% include mf-cards.html cols="2" style="figure" tone="data" items="~Published 1 February~Company B reports its equity. A ranking made in March uses this figure, also when you make it again in December.~100|~Restated 1 August~B corrects the figure. It is added as a new row and the old one stays.~90" %}

The table can now answer two questions: what the equity is, and what we thought it was in March. If you overwrite the 100 you can no longer explain the old ranking, and a backtest would use a figure that was not known at the time.

{% include mf-tools.html items="Data Lake Storage~https://learn.microsoft.com/en-us/azure/storage/blobs/data-lake-storage-introduction~Holds the raw files, and the tables if you like.|Delta tables~https://docs.databricks.com/aws/en/tables/history~Tables that remember their earlier versions for a while. For the long term, keep the publication date in the table itself.|Lakeflow pipelines~https://docs.databricks.com/aws/en/ldp/expectations~Moves data through the layers and runs the checks." %}

Databricks pays off with a lot of data or several teams that share tables. For a score of three companies a folder with dated files is enough.

## CI/CD

{% include tip.html t="cicd" label="CI/CD" %} stands for continuous integration and continuous delivery. The first checks every change automatically, and the second moves the checked version to production. A change that fails a check goes no further:

{% include mf-rows.html numbered="true" items="Code quality~The layout, the style rules and whether each function gets what it expects|Tests~Unit, integration, end-to-end and performance tests, and the output compared with the previous version|Security~No keys in the code, no known weaknesses in the packages, the code or the container|Build~One package with a version that is never reused. Jobs, apps and agents all call it, so the same input gives the same number everywhere" %}

That one build then moves through the environments. It is not built again, so what you tested is what runs:

{% include mf-ladder.html items="code~Development~Free to break, with sample data|flask~Acceptance~Like production, with a fixed copy of real data|user-check~Approval~Someone other than the author agrees|rocket~Production~Only the pipeline can write here" %}

The [starter project](/modelling/setting-up-your-project) comes with the checks already in place. For a model I would add one more. All tests can pass while every score has changed, so run the old and the new version on the same data and show the approver the difference. Say that leases now count as debt:

| Company | Old score | New score | Reason |
|:--|--:|--:|:--|
| A | 4 | 4 | No leases |
| C | 3 | 2 | Debt rises from 10 to 15 |
| B | 0 | 0 | No leases |

The approver can follow this one: only C leases its buildings, so only C moves. If A had moved as well, the release would stop until someone can say why. A new weight for debt in the settings goes through the same steps, because it changes the outcome just as much as new code does.

When a release turns out to be wrong, a score that someone has already used cannot be taken back. Therefore, agree beforehand how you go back:

{% include mf-rows.html numbered="true" items="Put the previous version back~It was kept, so nothing has to be built again|Make a new run~With the previous version, on the same data|Mark the wrong run as replaced~It stays in the records, with a link to the new one|Tell the people who used it~Which scores changed, and by how much" %}

{% include mf-tools.html items="GitHub Actions~https://docs.github.com/en/actions~Runs the checks on every change and can wait for an approver before a release.|Azure Pipelines~https://learn.microsoft.com/en-us/azure/devops/pipelines/get-started/what-is-azure-pipelines~The same within Azure DevOps.|Declarative Automation Bundles~https://docs.databricks.com/aws/en/dev-tools/bundles/~Describes jobs and pipelines in Databricks as files, so they are released like code." %}

## Scheduled Jobs

Most financial models do not need a server that is always on. A job starts, runs and stops. Deciding what should happen when something goes wrong takes more time:

{% include mf-cards.html cols="2" items="play~What starts it~A new delivery of the supplier, or a fixed time such as the first working day of the month.|hourglass-half~The data is late~The job waits until a set time and then sends a message. The previous ranking stays up, with its own date.|rotate-right~Something fails~Try again when a connection dropped. When a data check failed, the same data will fail again, so a person has to look.|clone~It runs twice~The same data and the same version give the same result, so the second run does not add another ranking." %}

Keep a record of each run next to its result, and never overwrite an earlier one:

{% include mf-rows.html tone="data" items="Run~2026-12-31-a|Started by~The scheduled job, 31 December 06:00|Data~The delivery of 30 December|Model~Version 1.4|Settings~The weight of debt is 0.2|Checks~4 of 4 passed|Companies~3 expected, 3 scored" %}

With that record you can answer the questions from the start of this chapter. The portfolio manager can see which data and which version made the ranking, and the analyst can make it again.

{% include mf-tools.html items="Container Apps jobs~https://learn.microsoft.com/en-us/azure/container-apps/jobs~Starts a container on a schedule or an event in Azure, and tries again when it fails.|Lakeflow Jobs~https://docs.databricks.com/aws/en/jobs/~The same for work in Databricks, also when new data arrives.|Scheduled GitHub workflow~https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows~Fine for something small that may start a little late." %}

## Agents and Apps

People reach the results in one of three ways. None of them calculates anything itself: they read a finished run or call the package.

{% include mf-cards.html cols="3" items="file-lines~A report~The same readers have the same question every month.|table-columns~An app~People want to look things up themselves, such as one company or an earlier month.|robot~An agent~The questions differ, and the next step depends on what it finds." %}

An app shows the answer together with the date of the data and the run it came from:

<figure class="mf-app" aria-label="Mock app screen with the ranking of three made-up companies">
  <header><strong>Share-picking score</strong><span>data to 30 Dec · run 2026-12-31-a</span></header>
  <ol><li>A<span style="--w:100%"></span>4</li><li>C<span style="--w:75%"></span>3</li><li>B<span style="--w:3%"></span>0</li></ol>
  <p>Ranking unchanged since the previous run.</p>
</figure>

An agent takes the question from there. It consists of a {% include tip.html t="llm" label="language model" %}, tools that call your package (often through {% include tip.html t="mcp" label="MCP" %}) and the code that decides what happens next:

{% include mf-steps.html items="you~The portfolio manager asks~The question is about one company in the ranking.~Why is company B at the bottom?|agent~The agent chooses a tool~It asks for the latest run and for the parts that make up the score of B.|logic~The code answers~Run 2026-12-31-a gives a return on equity of 30, of which debt takes away 30. The score is 0.|agent~The agent explains~It puts the figures into a sentence and names the run.~B earns the most of the three, 30% on its equity, but its debt takes all of that away. This is from the run of 31 December." %}

A language model does not check whether what it writes is true, so every figure it quotes has to come from a tool. When the tool has no answer, the agent says so and does not estimate one. It can only read, it sees no more than the person asking may see, and it stops after a set number of steps, so that a question it cannot solve does not run up the bill.

{% include mf-tools.html items="Microsoft Foundry~https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry~Builds and runs agents in Azure.|Agent Bricks~https://docs.databricks.com/aws/en/agents~The same on Databricks, close to the tables.|Container Apps~https://learn.microsoft.com/en-us/azure/container-apps/overview~Hosts an app or an MCP server in Azure.|Databricks Apps~https://docs.databricks.com/aws/en/dev-tools/databricks-apps/~Hosts an app that can use the rights of the person who signed in." %}

## Monitoring and Recovery

A job can finish without errors and still give a wrong ranking, so you have to check more than that. Every alert has a limit, a person and a first thing to do:

| What you watch | Limit | Who | First action |
|:--|:--|:--|:--|
| Did it run? | A new ranking by 08:00 | Data engineer | See whether the delivery came in |
| Was the data complete? | 3 of 3 companies | Data engineer | Ask the supplier for the missing one |
| Does it still make sense? | No score moves by more than 2 | Model owner | Compare the data with the previous run |
| Is the agent still right? | All test questions answered correctly | Model owner | Go back to the previous version |

If you get too many alerts you will start to ignore them, so begin with these few. [Governance](/modelling/governance#testing-an-agent) covers the test questions for an agent and who signs off.

Some errors still get through all of these checks. Suppose the supplier delivers last year's debt for company C:

{% include mf-rows.html numbered="true" items="Noticed~The portfolio manager knows that C took out a large loan, and its score has not moved|Traced~The run record points to the delivery, and the raw file has last year's date on the debt of C|Corrected~The supplier sends the right file, a new run is made and the old one is marked as replaced|Told~The portfolio manager gets both rankings with the difference|Prevented~A fifth check now compares the reporting date of every figure with the one before" %}

This only works when the old data, code and records can still be found. Practise it at least once a year: take a run record of some months ago and see whether the same ranking comes out.

{% include mf-tools.html items="Azure Monitor~https://learn.microsoft.com/en-us/azure/azure-monitor/fundamentals/overview~Collects the logs and warns the right person when a limit is passed.|MLflow~https://docs.databricks.com/aws/en/mlflow3/genai/tracing/overview~Records every step an agent took, so you can see where an answer came from.|GitHub notifications~https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows~Sends a message when a scheduled workflow fails, to the person who last changed its schedule." %}

{% include tips-script.html %}
