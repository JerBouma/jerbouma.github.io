---
permalink: /projects/financedatabase/explorer
title: Finance Database Explorer
seo_title: Explorer | Finance Database
excerpt: "Search and filter the Finance Database's equities, ETFs, indices, currencies and cryptocurrencies in your browser, and take the same selection with you as Python code or as a question for an AI assistant."
description: "Search the Finance Database in your browser: filter equities by country, sector, industry and market cap, ETFs by category and family, and indices, currencies and cryptocurrencies, then copy the selection as Python code or download it as CSV."
classes: wide-sidebar
author_profile: false
layout: single
redirect_from:
  - /projects/financedatabase/search
sidebar:
  nav: "financedatabase"
image: /assets/images/projects/FinanceDatabase.jpg
---

Search and filter the Finance Database without installing anything. Pick an asset class, type a ticker, name or ISIN, and narrow it down by country, sector, industry or category. Each dropdown shows how many matches a value would leave, and the bars break the selection down further: click one to filter on it. The Python code button shows the same selection with the `financedatabase` package, the MCP prompt button turns it into a question for Claude or ChatGPT, and the CSV button downloads it. <span class="fdx-updated"></span>

<div class="fdx-stats" aria-label="The Finance Database in numbers">
  <div class="fdx-stat"><span class="fdx-stat__n" data-stat="countries">110</span><span class="fdx-stat__l">countries</span></div>
  <div class="fdx-stat"><span class="fdx-stat__n" data-stat="exchanges">100+</span><span class="fdx-stat__l">exchanges</span></div>
  <div class="fdx-stat"><span class="fdx-stat__n" data-stat="industries">75</span><span class="fdx-stat__l">industries in 11 sectors</span></div>
  <div class="fdx-stat"><span class="fdx-stat__n" data-stat="etf_families">500+</span><span class="fdx-stat__l">ETF families</span></div>
</div>

<div id="fd-explorer" class="fdx" data-src="{{ '/assets/data/financedatabase/' | relative_url }}" data-version="{{ site.time | date: '%s' }}">
  <div class="fdx-tabs" role="tablist" aria-label="Asset class">
    <button type="button" role="tab" data-class="equities" aria-selected="true">Equities <span class="fdx-tab__count"></span></button>
    <button type="button" role="tab" data-class="etfs" aria-selected="false">ETFs <span class="fdx-tab__count"></span></button>
    <button type="button" role="tab" data-class="indices" aria-selected="false">Indices <span class="fdx-tab__count"></span></button>
    <button type="button" role="tab" data-class="currencies" aria-selected="false">Currencies <span class="fdx-tab__count"></span></button>
    <button type="button" role="tab" data-class="cryptos" aria-selected="false">Cryptocurrencies <span class="fdx-tab__count"></span></button>
  </div>
  <div class="fdx-search"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="M13 13l4 4"/></svg><input type="search" class="fdx-query" data-find placeholder="Ticker, name or ISIN, e.g. ASML or bank" aria-label="Search by ticker, name or ISIN" autocomplete="off" spellcheck="false"></div>
  <div class="fdx-filters"></div>
  <div class="fdx-bar">
    <span class="fdx-count" aria-live="polite"></span>
    <label class="fdx-primary"><input type="checkbox" checked> Only primary listings</label>
    <button type="button" class="fdx-reset" hidden>Clear filters</button>
    <button type="button" class="fdx-python" aria-expanded="false" aria-controls="fdx-code-panel"><i class="fab fa-python" aria-hidden="true"></i> Python code</button>
    <button type="button" class="fdx-mcp" aria-expanded="false" aria-controls="fdx-mcp-panel"><i class="fas fa-comments" aria-hidden="true"></i> MCP prompt</button>
    <button type="button" class="fdx-download" hidden><i class="fas fa-download" aria-hidden="true"></i> CSV</button>
  </div>
  <div class="fdx-code-panel" id="fdx-code-panel" hidden>
    <p class="fdx-code-lead">The same selection in Python:</p>
    <div class="language-python highlighter-rouge fdx-code"><div class="highlight"><pre class="highlight"><code>from financetoolkit import Discovery</code></pre></div></div>
  </div>
  <div class="fdx-code-panel fdx-mcp-panel" id="fdx-mcp-panel" hidden>
    <p class="fdx-code-lead">The same selection as a question for Claude, ChatGPT or any other assistant with the Finance Toolkit MCP server:</p>
    <button type="button" class="mcp-copy mcp-copy--wide fdx-mcp-prompt" data-copy="" title="Copy the prompt"><code></code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
    <p class="fdx-code-lead">Add the server with this URL and sign in once with an <a href="/fmp">API key from FinancialModelingPrep</a>, for which the free plan is enough:</p>
    <button type="button" class="mcp-copy mcp-copy--wide mcp-copy--url" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the server URL"><span class="mcp-copy__tag"><i class="fas fa-plug" aria-hidden="true"></i> Server URL</span><code>https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>
    <p class="fdx-mcp-links">Steps for <a href="https://claude.ai/directory/financetoolkit">Claude</a>, <a href="/projects/financetoolkit/mcp#remote-chatgpt">ChatGPT</a> and <a href="/projects/financetoolkit/mcp#installation">other assistants</a>.</p>
  </div>
  <p class="fdx-status">Loading…</p>
  <div class="fdx-insights" aria-label="Breakdown of the selection"></div>
  <div class="fdx-table-wrap"></div>
  <button type="button" class="fdx-more" hidden>Show more</button>
</div>

A company is often listed on many exchanges. ASML has 23 listings, from Amsterdam and NASDAQ to Frankfurt, Milan and Mexico City. With "Only primary listings" checked, each company shows up once, under its primary listing (ASML.AS for ASML). Uncheck it to see every listing. The [Getting Started](/projects/financedatabase/getting-started) page shows how to do this in Python with the Finance Toolkit, and its [MCP server](/projects/financedatabase/mcp) answers the same questions in plain English from Claude or ChatGPT.

<script src="{{ '/assets/js/fd-explorer.js' | relative_url }}?v={{ site.time | date: '%s' }}" defer></script>
