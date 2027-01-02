---
permalink: /playground
title: Playground
seo_title: "Playground: Financial Analysis in Python and with AI (MCP)"
seo_title_suffix: false
excerpt: "Financial analysis in Python and with AI: 1,400+ questions on ratios, risk, the economy, stocks and ETFs, each answered with real data from the Finance Toolkit and Finance Database. See the Python code, the calls an AI assistant makes, the formulas and the charts."
description: "Financial analysis in Python and with AI: 1,400+ questions answered with real data, with the Python code and the MCP calls Claude or ChatGPT makes."
classes: mcpc-app
author_profile: false
layout: default
last_modified_at: 2027-01-01
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

{%- comment -%} Only the chat, with every answer in Python and through the MCP servers: the MCP pages of the Finance Toolkit and Finance Database link here with their own server (?server=ft or fd). {%- endcomment -%}
<div class="page__content mcpc-page">
  <h1 class="visually-hidden">Playground: financial analysis in Python and with AI, using the Finance Toolkit and Finance Database</h1>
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
  "alternateName": "Finance Playground",
  "description": {{ page.description | jsonify }},
  "keywords": "financial analysis in Python, Python finance library, finance AI, AI for finance, LLM finance, financial data MCP server, finance MCP, financial data API, Model Context Protocol, Claude, ChatGPT, stock analysis, ETF screener",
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

