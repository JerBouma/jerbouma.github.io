---
permalink: /projects/financedatabase/mcp
title: Finance Database MCP Server
seo_title: "Finance Database MCP Server: Find Stocks and ETFs with AI"
seo_title_suffix: false
excerpt: "Connect Claude, ChatGPT, Cursor, VS Code or any other MCP client to the Finance Database through the Finance Toolkit MCP server and find equities, ETFs, indices, currencies and cryptocurrencies in plain English."
description: "Open-source MCP server for the Finance Database: find 300,000+ stocks, ETFs and indices by sector, country or issuer in Claude, ChatGPT or Cursor."
classes: wide-sidebar
author_profile: false
layout: single
last_modified_at: 2027-01-01
redirect_from:
  - /projects/financedatabase/mcp/architecture
  - /projects/financedatabase/mcp-architecture
sidebar:
  nav: "financedatabase-mcp"
  connect:
    title: Add it to your assistant
    items:
      - { name: ChatGPT, logo: openai, url: "https://chatgpt.com/plugins/plugin_asdk_app_6b23ddd0d210819196d330324292a37e" }
      - { name: Claude, logo: claude, url: "https://claude.ai/directory/financetoolkit" }
      - { name: Gemini, logo: gemini, url: "/projects/financetoolkit/mcp#remote-gemini-app" }
      - { name: Grok, logo: grok, url: "/projects/financetoolkit/mcp#remote-grok" }
      - { name: Copilot, logo: copilot, url: "/projects/financetoolkit/mcp#remote-copilot" }
  cta:
    - label: See It in Action
      note: Example chats
      url: /playground?server=fd
      icon: fas fa-comments
      color: "#0284c7"
    - label: Database Explorer
      note: Search all 300,000+ symbols
      url: /projects/financedatabase/explorer
      icon: fas fa-magnifying-glass
      color: "#d67f05"
image: /assets/images/projects/FinanceDatabaseMCP.jpg
---

<div class="page-header-action"><a href="/playground?server=fd"><i class="fas fa-comments"></i> See It in Action</a><a href="/projects/financedatabase/explorer"><i class="fas fa-magnifying-glass"></i> Database Explorer</a><a href="https://github.com/JerBouma/FinanceToolkit#mcp-server" target="_blank" rel="noopener"><i class="fab fa-github"></i> View on GitHub</a></div>

<div class="ft-hero ft-hero--compact">
  <div class="mcp-video-wrapper ft-hero__video">
    <video class="mcp-demo-video" autoplay muted playsinline controls preload="auto" width="1920" height="1080"
           poster="/assets/images/projects/financetoolkit-mcp-launch.jpg"
           aria-label="Questions answered with charts by the Finance Toolkit MCP server: every answer fully transparent and reproducible, 1400+ metrics, and it works with Claude, Copilot, Cursor and any other MCP client.">
      <source src="/assets/video/financetoolkit-mcp-launch.mp4" type="video/mp4">
    </video>
  </div>
  <div class="mcp-facts ft-hero__facts">
    <div class="mcp-fact"><strong>300,000+</strong><span>symbols across five asset classes</span></div>
    <div class="mcp-fact"><strong>1400+</strong><span>metrics on the same server</span></div>
    <div class="mcp-fact"><strong>Free</strong><span>hosted, or run locally; MIT-licensed</span></div>
    <div class="mcp-fact"><strong>Any client</strong><span>Claude, ChatGPT, Copilot, Cursor and more</span></div>
  </div>
</div>

Ask an AI assistant for every large European semiconductor company and you will usually get a list. Whether it is complete depends on what the model remembers, and the tickers it gives may be the US over-the-counter lines rather than the shares on Euronext or Xetra. Ask for the bond ETFs of an issuer and you get the famous ones, not all of them.

With the [Finance Database](/projects/financedatabase) the assistant searches a database instead of its memory: 300,000+ equities, ETFs, indices, currencies and cryptocurrencies, each categorized by sector, industry, country, exchange, market cap, issuer or category. It is part of the [Finance Toolkit MCP server](/projects/financetoolkit/mcp), an open-source [Model Context Protocol](https://modelcontextprotocol.io){:target="_blank"} (MCP) server for Claude, ChatGPT, GitHub Copilot, Cursor, Gemini and other assistants. Ask in plain English, and the assistant filters the database and continues with the prices, financial statements and ratios of what it found.

## Why the Finance Database MCP

Language models are good at reasoning about companies and poor at listing them. A list from memory misses smaller names, mixes up share classes and listings, and stops at whatever the training data happened to contain. A web search finds articles about companies, not a complete universe you can filter.

### The Model Remembers, the Database Lists

<div class="mcp-compare">
<table>
<thead><tr><th><span class="visually-hidden">Aspect</span></th><th>The model's memory</th><th>Finance Database MCP</th></tr></thead>
<tbody>
<tr><th scope="row">Where the list comes from</th><td data-label="The model's memory">Whatever the model remembers</td><td data-label="Finance Database MCP">300,000+ categorized symbols</td></tr>
<tr><th scope="row">Completeness</th><td data-label="The model's memory">The well-known names</td><td data-label="Finance Database MCP">Every match, with the total count</td></tr>
<tr><th scope="row">Tickers</th><td data-label="The model's memory">Often one listing, not always the right one</td><td data-label="Finance Database MCP">Every listing, with exchange and currency</td></tr>
<tr><th scope="row">Identifiers</th><td data-label="The model's memory">Guessed</td><td data-label="Finance Database MCP">Search by ISIN, CUSIP, FIGI, LEI or CIK</td></tr>
<tr><th scope="row">Same question, two chats</th><td data-label="The model's memory">Two different lists</td><td data-label="Finance Database MCP">The same list</td></tr>
</tbody>
</table>
</div>

### First the Companies, Then the Numbers

The Finance Database holds classifications, not prices or financial statements. That makes it the first step of an analysis: it finds the companies, and the Finance Toolkit calculates what you want to know about them. Both are on the same server, so one question can use both:

<div class="mcp-flow">
  <p class="mcp-flow__q"><i class="fas fa-comment-dots" aria-hidden="true"></i> Which large Dutch technology companies earn the most on the capital they invest?</p>
  <p class="mcp-flow__legend"><span class="mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i> Model</span><span class="mcp-flow__who--server"><i class="fas fa-database" aria-hidden="true"></i> Finance Database</span><span class="mcp-flow__who--ft"><i class="fas fa-calculator" aria-hidden="true"></i> Finance Toolkit</span></p>
  <div class="mcp-flow__lanes mcp-flow__lanes--two">
  <div class="mcp-flow__lane mcp-flow__lane--none">
    <div class="mcp-flow__head"><strong>Model alone</strong></div>
    <ol>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Reads your question</span></li>
    <li class="mcp-flow__step mcp-flow__step--risk"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Lists companies from memory</span><b class="mcp-flow__mark" aria-label="Room for error">!</b></li>
    <li class="mcp-flow__step mcp-flow__step--risk"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Looks up the numbers on the web</span><b class="mcp-flow__mark" aria-label="Room for error">!</b></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Explains the result</span></li>
    </ol>
    <p class="mcp-flow__sum">A list that misses names, with numbers of unknown definition</p>
  </div>
  <div class="mcp-flow__lane mcp-flow__lane--ft">
    <div class="mcp-flow__head"><strong>Finance Toolkit server</strong></div>
    <ol>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Reads your question</span></li>
    <li class="mcp-flow__step mcp-flow__step--safe"><span class="mcp-flow__who mcp-flow__who--server"><i class="fas fa-database" aria-hidden="true"></i><span class="visually-hidden">Finance Database</span></span><span class="mcp-flow__text">Finds every matching company and its listings</span><b class="mcp-flow__mark"><i class="fas fa-check" aria-hidden="true"></i></b></li>
    <li class="mcp-flow__step mcp-flow__step--safe"><span class="mcp-flow__who mcp-flow__who--ft"><i class="fas fa-calculator" aria-hidden="true"></i><span class="visually-hidden">Finance Toolkit</span></span><span class="mcp-flow__text">Calculates the return on invested capital</span><b class="mcp-flow__mark"><i class="fas fa-check" aria-hidden="true"></i></b></li>
    <li class="mcp-flow__step"><span class="mcp-flow__who mcp-flow__who--model"><i class="fas fa-brain" aria-hidden="true"></i><span class="visually-hidden">Model</span></span><span class="mcp-flow__text">Explains the result</span></li>
    </ol>
    <p class="mcp-flow__sum">The full list first, then documented numbers</p>
  </div>
  </div>
</div>

The model still decides what to ask and writes the answer. The Database makes sure no company is missing and that each ticker is the right listing, and the Toolkit does the calculation.

## Installation

You add one server, the [Finance Toolkit MCP server](/projects/financetoolkit/mcp). It is hosted and free, and needs nothing installed. You sign in once with an [API key from FinancialModelingPrep](/fmp){:target="_blank"}, for which the free plan is enough. Searching the database uses none of the requests of that plan.

Each assistant connects to the same server URL:

<button type="button" class="mcp-copy mcp-copy--wide mcp-copy--url" data-copy="https://financetoolkit.jeroenbouma.com/mcp" title="Copy the server URL"><span class="mcp-copy__tag"><i class="fas fa-plug" aria-hidden="true"></i> Server URL</span><code>https://financetoolkit.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>

<div class="mcp-main" id="remote-server">
  <div class="mcp-main__card mcp-main__card--chatgpt">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/openai.svg" alt="" width="26" height="26"></span><div><strong>ChatGPT</strong><span>From the plugin directory</span></div></div>
    <p>The Finance Toolkit is in ChatGPT's plugin directory. Open it, add the plugin and enter your FMP API key.</p>
    <a class="mcp-main__btn" href="https://chatgpt.com/plugins/plugin_asdk_app_6b23ddd0d210819196d330324292a37e" target="_blank" rel="noopener">Add to ChatGPT <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="/projects/financetoolkit/mcp#remote-chatgpt">Or add it by hand as a custom plugin</a>
  </div>
  <div class="mcp-main__card mcp-main__card--claude">
    <div class="mcp-main__head"><span class="mcp-main__icon"><img src="/assets/images/logos/claude.svg" alt="" width="26" height="26"></span><div><strong>Claude</strong><span>Claude.ai and Claude Desktop</span></div></div>
    <p>The Finance Toolkit is in Claude's connector directory. Open it, click <b>Connect</b> and enter your FMP API key.</p>
    <a class="mcp-main__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener">Connect in Claude <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <a class="mcp-main__alt" href="/projects/financetoolkit/mcp#remote-claude-desktop">Or add it by hand as a custom connector</a>
  </div>
</div>

Do you use Gemini, Grok, Microsoft Copilot, Cursor, VS Code or another assistant, or do you want to run the server on your own machine? The [Finance Toolkit MCP page](/projects/financetoolkit/mcp#installation) has the steps for each of them. To see what the answers look like first, the [Playground](/playground?server=fd) replays real ones.

### The Finance Database Server

The Finance Database also has an MCP server of its own. It only searches the database and needs no API key or sign-in. It keeps working, but new features go to the Finance Toolkit server. Connect one of the two, so that your assistant doesn't have to choose between two servers with the same data.

<button type="button" class="mcp-copy mcp-copy--wide mcp-copy--url" data-copy="https://financedatabase.jeroenbouma.com/mcp" title="Copy the server URL"><span class="mcp-copy__tag"><i class="fas fa-plug" aria-hidden="true"></i> Server URL</span><code>https://financedatabase.jeroenbouma.com/mcp</code><span class="mcp-copy__label"><i class="far fa-copy" aria-hidden="true"></i> Copy</span></button>

In Claude, you connect it from the [connector directory](https://claude.ai/directory/finance-database){:target="_blank"}. In ChatGPT, open [Plugins](https://chatgpt.com/plugins){:target="_blank"}, click **+**, choose **Add custom MCP server**, paste the URL and select **No authentication**. Any other assistant takes the same URL, added in the way the [Finance Toolkit guides](/projects/financetoolkit/mcp#installation) describe, without the step for the API key. The [privacy policy](https://github.com/JerBouma/FinanceDatabase/blob/main/PRIVACY.md){:target="_blank"} describes what the server processes.

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Finance Database MCP Server",
  "alternateName": "FinanceDatabase MCP",
  "url": "https://www.jeroenbouma.com/projects/financedatabase/mcp",
  "applicationCategory": "FinanceApplication",
  "operatingSystem": "Any",
  "license": "https://github.com/JerBouma/FinanceToolkit/blob/main/LICENSE",
  "codeRepository": "https://github.com/JerBouma/FinanceToolkit",
  "installUrl": "https://claude.ai/directory/financetoolkit",
  "sameAs": ["https://claude.ai/directory/financetoolkit"],
  "offers": {
    "@type": "Offer",
    "price": "0",
    "priceCurrency": "USD"
  },
  "author": {
    "@type": "Person",
    "name": "Jeroen Bouma",
    "url": "https://www.jeroenbouma.com"
  },
  "description": "Open-source Model Context Protocol server that gives Claude, ChatGPT, Cursor, VS Code and other AI assistants access to the Finance Database: 300,000+ equities, ETFs, indices, currencies and cryptocurrencies, searchable by sector, industry, country, exchange, issuer and ISIN.",
  "featureList": [
    "300,000+ categorized financial instruments",
    "Hosted server, no installation required",
    "Search by ticker, name, ISIN, CUSIP or FIGI",
    "Understands accents and common synonyms",
    "Works with any MCP-compatible client"
  ]
}
</script>

{% include mcp-page-script.html %}
