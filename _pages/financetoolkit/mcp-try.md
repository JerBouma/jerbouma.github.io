---
permalink: /projects/financetoolkit/mcp/try
title: Try the Finance Toolkit MCP
seo_title: "Try It | Finance Toolkit MCP"
seo_title_suffix: false
excerpt: "Ask the Finance Toolkit MCP server a question in a chat window and see how it answers: the tool calls, the formula and the calculated result, without installing anything."
description: "Try the Finance Toolkit MCP server in your browser: ask about ratios, valuation, risk or the economy and see the tool calls, formulas and real results."
classes: wide-sidebar
author_profile: false
layout: single
sidebar:
  nav: "financetoolkit-mcp"
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

<div class="page-header-action notebook-viewer-actions"><a href="/projects/financetoolkit/mcp"><i class="fas fa-plug"></i> Set up the server</a><a href="/projects/financedatabase/mcp/try"><i class="fas fa-database"></i> Try the Finance Database</a></div>

This is what a conversation with the [Finance Toolkit MCP server](/projects/financetoolkit/mcp) looks like, without installing anything. Pick a question or type your own: the chat finds the closest of its prepared questions and shows the tool calls, how the metric is calculated and the result. Switch to the Finance Database or to both servers at the top of the window.

{% include mcp-chat.html server="ft" %}

## How This Works

Every answer here was prepared in advance. Four are longer conversations in which Claude chained several calculations into a conclusion. Every method in the [documentation](/projects/financetoolkit/docs) adds a question of its own, answered with the method's explanation, its formula and the result of its example, and the [Finance Database](/projects/financedatabase/mcp) questions ran through that server's own tools. No language model runs in your browser. Your question is compared with the prepared ones by the words they share, with rare words like a ticker or a metric counting for more than common ones.

That also means the chat can't answer a question nobody prepared, and its numbers stay at the date they were calculated. Connected to Claude, ChatGPT or Cursor, the server answers any question in the same way with current data: the [installation guide](/projects/financetoolkit/mcp#installation) takes a few minutes, and the hosted server is free.

{% include ft-charts-script.html %}
