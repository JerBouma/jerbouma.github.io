---
permalink: /projects/financedatabase/mcp/try
title: Try the Finance Database MCP
seo_title: "Try It | Finance Database MCP"
seo_title_suffix: false
excerpt: "Ask the Finance Database MCP server a question in a chat window and see how it answers: the tool call and the stocks, ETFs or indices it finds, without installing anything."
description: "Try the Finance Database MCP server in your browser: find stocks, ETFs, indices, currencies and crypto by country, sector or issuer and see the real results."
classes: wide-sidebar
author_profile: false
layout: single
sidebar:
  nav: "financedatabase-mcp"
image: /assets/images/projects/FinanceDatabaseMCP.jpg
---

<div class="page-header-action notebook-viewer-actions"><a href="/projects/financedatabase/mcp"><i class="fas fa-plug"></i> Set up the server</a><a href="/projects/financetoolkit/mcp/try"><i class="fas fa-calculator"></i> Try the Finance Toolkit</a></div>

This is what a conversation with the [Finance Database MCP server](/projects/financedatabase/mcp) looks like, without installing anything. Pick a question or type your own: the chat finds the closest of its prepared questions and shows the tool call and what the server returned. Switch to the Finance Toolkit, or to both servers together, at the top of the window.

{% include mcp-chat.html server="fd" %}

## How This Works

Every answer here is the server's real output to a prepared question, from companies by country and industry to ETFs, indices, currency pairs and cryptocurrencies. No language model runs in your browser. Your question is compared with the prepared ones by the words they share, with rare words like a country or an issuer counting for more than common ones.

That also means the chat can't answer a question nobody prepared, and the counts are those of the day they were run; the database is updated every week. Connected to Claude, ChatGPT or Cursor, the server answers any question with the current database: the [installation guide](/projects/financedatabase/mcp#installation) takes a few minutes and needs no API key. To filter the database yourself, use the [Database Explorer](/projects/financedatabase/explorer).

{% include ft-charts-script.html %}
