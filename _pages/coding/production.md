---
title: From Project to Production
seo_title: "Azure and Databricks for Financial Models"
excerpt: "What a model needs around it before people can rely on it: data engineering, releases, scheduled jobs, a place for the agent, access rights, monitoring and an app, on Azure, Databricks or GitHub alone."
description: "Putting a financial model into production: data engineering, CI/CD, containers, scheduled jobs, agent hosting, authorization and monitoring on Azure, Databricks or GitHub."
permalink: /modelling/production
guide_published: 2026-12-23
classes: wide-sidebar
author_profile: false
sidebar:
  nav: "modelling"
---

This chapter takes the project to production on Azure, Databricks or GitHub. A project on your own machine answers you, on the day you run it. In production it answers other people, on data that changes every day, while you are not watching. One rule keeps that manageable: the calculations live in one tested package, and everything else calls it. A scheduled job, an agent and an app must give the same number for the same input, so none of them calculates anything itself.

{% include mf-arch.html %}

Below, each part comes with its product on {% include tip.html t="azure" label="Azure" %}, on {% include tip.html t="databricks" %} and on GitHub alone. The product is an example of the role, and the role is what you design for. The first two combine: Azure Databricks signs people in with Microsoft Entra ID and reads Azure Data Lake Storage through Unity Catalog, so a firm often takes storage and identity from the first column and jobs and tables from the second.

## Data Engineering

Keep the data in three layers. Raw data is stored as it arrived and never changes, so everything after it can be rebuilt. The cleaned layer has fixed columns and types, and the ready layer is what the model reads. Check ranges, duplicates and missing values on the way in and on the way out, and record a manual correction as a row of data with a reason, an owner and an end date.

{% include mf-stack.html azure="Azure Data Lake Storage" databricks="Delta Lake tables in Unity Catalog, filled by Lakeflow pipelines" github="Files or a local database, kept apart from the code" %}

## Releases and Containers

A change goes through fixed stages: check, build, development, acceptance, approval and production. Build the package once and promote exactly that build, with a different configuration per stage, so what was tested is what runs. A {% include tip.html t="container" label="container" %} is the usual way to ship it, because it carries Python and every package version with it. Going back means releasing an earlier build again.

{% include mf-stack.html azure="Azure DevOps Pipelines or GitHub Actions, with the image in Azure Container Registry" databricks="Declarative Automation Bundles describe jobs and apps as files in the repository" github="GitHub Actions on every pull request, with a lock file for the versions" %}

## Scheduled Jobs

Most financial models do not need a server that is always on. They need a job that starts when the new data is there, runs and stops. Store with every run the code version, the input, the settings, the valuation date and a run id, and never overwrite an earlier run. The agent and the app then quote a run, so a number can be traced months later.

{% include mf-stack.html azure="Azure Container Apps jobs, on a schedule or an event" databricks="Lakeflow Jobs" github="A workflow with a schedule trigger" %}

## Where the Agent Lives

First ask whether you need one. Steps that are always the same belong in a job, and you need an agent when the next step depends on what it finds. It then has three parts: a {% include tip.html t="llm" label="language model" %} behind an endpoint, tools that call your package (through {% include tip.html t="mcp" label="MCP" %} or functions) and the code that decides which tool comes next. Start with one agent and good tools.

{% include mf-stack.html azure="Microsoft Foundry: the model catalog, and Foundry Agent Service to host the agent" databricks="Agent Bricks, with MCP servers as tools" github="Claude Code, Codex or GitHub Copilot on your machine, or a script that calls a model API" %}

It helps to know what that language model does. It works on text that has been turned into {% include tip.html t="embedding" label="embeddings" %}, and it writes the most plausible next words, which are not checked facts. Reading text has four layers, and each costs more and is harder to check than the one before, so stop as early as the question allows:

{% include mf-ladder.html items="magnifying-glass~Word search~Counts how often words occur~Easiest to check|list-check~Topic modelling~Groups documents by the words they share|sliders~Embeddings~Compares meaning, not words|comments~Generation~Writes an answer in prose~Hardest to check" %}

## Authorization

There are four identities: the person who asks, and the job, the agent and the app that run for them. Give each the smallest set of rights that works. The agent reads and does not write unless someone approves it, and it never sees more than the person asking it. An agent follows an instruction in a prompt most of the time, but it can never use a right it does not have.

{% include mf-stack.html azure="Microsoft Entra ID, managed identities and Entra Agent ID, with secrets in Azure Key Vault" databricks="Access to tables and functions granted in Unity Catalog" github="Repository secrets, read as environment variables and never committed" %}

## Evaluation and Monitoring

Monitoring has to show that the model ran, with its failures, duration and cost, and that it is still right. For the second, watch for inputs that drift and keep a fixed set of questions with known answers that you run again at every change of model or prompt. A job can also succeed on yesterday's file, so check the date of the data too. [Governance](/modelling/governance) covers what to judge and who signs off.

{% include mf-stack.html azure="Foundry evaluations and tracing, with Azure Monitor" databricks="MLflow tracing and evaluation" github="The evaluation set in the repository, run by a workflow" %}

## The App

An app is one more caller. Its first screen shows the answer, the date of the data, the run it came from and what changed. For the share-picking model that is little more than this, here with three made-up companies:

<figure class="mf-app" aria-label="Mock app screen with the ranking of three made-up companies">
  <header><strong>Share-picking score</strong><span>data to 30 Dec · run 2026-12-31-a</span></header>
  <ol><li>A<span style="--w:100%"></span>4</li><li>C<span style="--w:75%"></span>3</li><li>B<span style="--w:3%"></span>0</li></ol>
  <p>Ranking unchanged since the previous run.</p>
</figure>

Three choices matter more than the styling. When the data is old or a run has failed, the screen says so next to the last good result. Changing a setting starts a new run with its own id, so two screens with different numbers can be told apart. The agent's explanation sits beside the figures and never replaces them.

{% include mf-stack.html azure="A web app in Azure Container Apps, behind Entra ID sign-in" databricks="Databricks Apps, for example with Streamlit, Dash or Gradio" github="A static page on GitHub Pages that the job rewrites" %}

## The Same for a Hobby Project

On your own the whole setup fits in one repository. The [project skeleton](/modelling/setting-up-your-project) comes with a workflow that runs the tests on every pull request, and a second one like this runs the model on a schedule and keeps each result:

{% raw %}
```yaml
name: Run the model
on:
  schedule:
    - cron: "0 6 * * 1-5" # weekdays, 06:00 UTC
  workflow_dispatch:
permissions:
  contents: read
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: astral-sh/setup-uv@v7
      - run: uv sync
      - run: uv run python run.py
      - uses: actions/upload-artifact@v7
        with:
          name: results-${{ github.run_id }}
          path: results/
```
{% endraw %}

The Finance Toolkit uses the same two triggers: [unit_tests.yml](https://github.com/JerBouma/FinanceToolkit/blob/main/.github/workflows/unit_tests.yml){: target="_blank"} tests pull requests, and [live_sources.yml](https://github.com/JerBouma/FinanceToolkit/blob/main/.github/workflows/live_sources.yml){: target="_blank"} checks every Sunday that the data sources still answer.

You can skip separate environments, a container registry and a data platform. Keep the tests, the pinned versions, the secrets outside the code and a record of every run. Know the limits: standard runners are [free for public repositories](https://docs.github.com/en/billing/concepts/product-billing/github-actions){: target="_blank"}, [scheduled runs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule){: target="_blank"} can start late and stop after 60 days without activity in a public repository, and a [Pages site](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits){: target="_blank"} can be 1 GB at most. Data you pay for usually may not be republished, so check the licence before a public repository or page holds it.

With these parts in place the project is ready for the models in the next chapter.

{% include tips-script.html %}
