---
permalink: /projects/mcp-chat
title: Playground
seo_title: "Playground: Finance AI with Financial Data MCP Servers"
seo_title_suffix: false
excerpt: "Finance AI with real data: see how Claude, ChatGPT and other LLMs answer finance questions with the Finance Toolkit and Finance Database MCP servers. 900+ example prompts on ratios, risk, the economy, stocks and ETFs, with the tool calls, formulas and charts."
description: "Finance AI with real data: see how Claude, ChatGPT and other LLMs answer finance questions through two free financial data MCP servers. 900+ example prompts."
classes: mcpc-app
author_profile: false
layout: default
last_modified_at: 2026-11-30
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

{%- comment -%} Only the chat: the MCP pages of the Finance Toolkit and Finance Database link here with their own server (?server=ft or fd). {%- endcomment -%}
<div class="page__content mcpc-page">
  <h1 class="visually-hidden">Playground: finance AI with the Finance Toolkit and Finance Database financial data MCP servers, and how Claude, ChatGPT and other LLMs answer finance questions with them</h1>
  {% include mcp-chat.html %}
</div>

{% include ft-charts-script.html %}

{%- comment -%} What the page is, for search engines: the chat, the two servers it shows and its featured conversations {%- endcomment -%}
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebApplication",
  "name": {{ page.title | jsonify }},
  "url": {{ page.url | absolute_url | jsonify }},
  "alternateName": "Finance AI Playground",
  "description": {{ page.description | jsonify }},
  "keywords": "finance AI, AI for finance, LLM finance, financial data MCP server, finance MCP, financial data API, Model Context Protocol, Claude, ChatGPT, stock analysis, ETF screener",
  "applicationCategory": "FinanceApplication",
  "operatingSystem": "Any",
  "browserRequirements": "Requires JavaScript",
  "isAccessibleForFree": true,
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD" },
  "dateModified": "{{ page.last_modified_at | date_to_xmlschema }}",
  "author": { "@type": "Person", "name": "Jeroen Bouma", "url": {{ "/" | absolute_url | jsonify }} },
  "about": [
    { "@type": "SoftwareApplication", "name": "Finance Toolkit MCP Server", "url": {{ "/projects/financetoolkit/mcp" | absolute_url | jsonify }}, "applicationCategory": "FinanceApplication" },
    { "@type": "SoftwareApplication", "name": "Finance Database MCP Server", "url": {{ "/projects/financedatabase/mcp" | absolute_url | jsonify }}, "applicationCategory": "FinanceApplication" }
  ],
  "hasPart": {
    "@type": "ItemList",
    "name": "Featured conversations",
    "itemListElement": [{% for c in site.data.mcp_chat %}
      { "@type": "ListItem", "position": {{ forloop.index }}, "name": {{ c.question | strip_html | jsonify }}, "url": {{ page.url | append: "#" | append: c.id | absolute_url | jsonify }} }{% unless forloop.last %},{% endunless %}{% endfor %}
    ]
  }
}
</script>

