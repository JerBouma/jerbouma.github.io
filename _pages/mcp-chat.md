---
permalink: /projects/mcp-chat
title: Try the MCP Servers
seo_title: "MCP Chat | Finance Toolkit and Finance Database"
seo_title_suffix: false
excerpt: "Ask the Finance Toolkit and Finance Database MCP servers a question in a chat window and see how they answer: the tool calls, what is measured and the result, without installing anything."
description: "Try the Finance Toolkit and Finance Database MCP servers in your browser: ask about ratios, risk, the economy, stocks or ETFs and see the formulas and real results."
classes: wide-sidebar
author_profile: false
layout: single
sidebar:
  nav: "mcp-chat"
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

<div class="page-header-action notebook-viewer-actions"><a href="/projects/financetoolkit/mcp#installation"><i class="fas fa-calculator"></i> Set up the Finance Toolkit</a><a href="/projects/financedatabase/mcp#installation"><i class="fas fa-database"></i> Set up the Finance Database</a></div>

These are example conversations with the [Finance Toolkit](/projects/financetoolkit/mcp) and [Finance Database](/projects/financedatabase/mcp) MCP servers. I saved the answers from the real servers, so they cover only the questions I prepared and their numbers don't update. **For live data on any question, connect the servers to Claude, ChatGPT or Cursor with the buttons above.**

Pick a server at the top of the window, then pick a question or type your own, and the chat finds the closest example. Every answer starts with what it measures, such as a metric's definition and formula or the filters of a search, and then shows the result. The conversations that use both servers are there whichever server you pick.

{% include mcp-chat.html %}

## How This Works

Every answer here was prepared in advance. The featured conversations chain several tool calls into a conclusion: four use the Finance Toolkit, four the Finance Database and three use both. Every method in the [documentation](/projects/financetoolkit/docs) adds a question of its own, answered with the method's explanation, its formula and the result of its example. The Finance Database questions ran through that server's own tools, and their charts count every match. No language model runs in your browser. Your question is compared with the prepared ones by the words they share, and rare words like a ticker, a metric or a country count for more than common ones.

That also means the chat can't answer a question nobody prepared, and its numbers stay at the date they were calculated. Connected to Claude, ChatGPT or Cursor, the servers answer any question with current data. Setting up the [Finance Toolkit](/projects/financetoolkit/mcp#installation) or the [Finance Database](/projects/financedatabase/mcp#installation) takes a few minutes, and both hosted servers are free.

{% include ft-charts-script.html %}
