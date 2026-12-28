---
permalink: /links
redirect_from:
  - /bio
  - /link
title: Links
seo_title: "Jeroen Bouma: Articles and the Finance Toolkit"
seo_title_suffix: false
description: "Every article on economic history, company history and finance tested on data, plus the Finance Toolkit and its MCP server for Claude, ChatGPT, Gemini, Grok and Copilot."
excerpt: "Every article, plus the Finance Toolkit and its MCP server."
layout: links
classes: lk-app
author_profile: false
image: /assets/images/projects/FinanceToolkitMCP.jpg
---

{%- comment -%}
  The page the YouTube and Instagram shorts point to ("link in bio"). It shows what a viewer has
  just seen: the article (cover, series and part, title, as in the short), then the Finance
  Toolkit and its MCP server with the same assistant buttons as the site, then every article.
{%- endcomment -%}
{%- assign articles = site.pages | where: "collection", "article" | sort: "date" | reverse %}
{%- assign latest = articles | first %}

<div class="page__content lk">

<header class="lk-head">
  <img class="lk-head__avatar" src="{{ site.author.avatar | relative_url }}" alt="Jeroen Bouma" width="96" height="96">
  <h1 class="lk-head__name">Jeroen Bouma</h1>
  <p class="lk-head__line">Economic history, company history and finance, tested on data. Every number comes from the Finance Toolkit.</p>
  <div class="lk-head__social">
    <a href="{{ site.data.youtube.channel }}" target="_blank" rel="noopener" aria-label="YouTube"><i class="fab fa-youtube" aria-hidden="true"></i></a>
    <a href="https://www.instagram.com/finance.toolkit/" target="_blank" rel="noopener" aria-label="Instagram"><i class="fab fa-instagram" aria-hidden="true"></i></a>
    <a href="https://www.linkedin.com/in/boumajeroen/" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="fab fa-linkedin" aria-hidden="true"></i></a>
    <a href="https://github.com/JerBouma" target="_blank" rel="noopener" aria-label="GitHub"><i class="fab fa-github" aria-hidden="true"></i></a>
    <a href="mailto:info@jeroenbouma.com" aria-label="Email"><i class="fas fa-envelope" aria-hidden="true"></i></a>
  </div>
</header>

<section class="lk-section">
  <p class="lk-label">Try it yourself</p>
  <div class="lk-tool">
    <p>Ask your AI assistant for the same data, through the free Finance Toolkit MCP server.</p>
    <div class="sidebar-connect lk-connect">
        <div class="sidebar-connect__row">
          <a class="sidebar-connect__btn" href="https://chatgpt.com/plugins/plugin_asdk_app_6b23ddd0d210819196d330324292a37e" target="_blank" rel="noopener" title="ChatGPT"><span class="sidebar-connect__icon"><img src="/assets/images/logos/openai.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">ChatGPT</span></a>
          <a class="sidebar-connect__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener" title="Claude"><span class="sidebar-connect__icon"><img src="/assets/images/logos/claude.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Claude</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp" title="Gemini"><span class="sidebar-connect__icon"><img src="/assets/images/logos/gemini.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Gemini</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp" title="Grok"><span class="sidebar-connect__icon"><img src="/assets/images/logos/grok.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Grok</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp" title="Copilot"><span class="sidebar-connect__icon"><img src="/assets/images/logos/copilot.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Copilot</span></a>
        </div>
    </div>
    <div class="lk-tool__actions">
      <a class="lk-btn" href="/projects/financetoolkit/mcp">Set it up <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    </div>
  </div>
  <p class="lk-py">Prefer Python? <a href="/projects/financetoolkit">See here</a></p>
</section>

{%- capture kicker %}{% include links-kicker.html art=latest %}{% endcapture %}
<section class="lk-section">
  <p class="lk-label">Latest article</p>
  <a class="lk-feature" href="{{ latest.url | relative_url }}">
    {%- if latest.cover.image %}<div class="lk-feature__img">{% include article__thumb.html art=latest sizes="(min-width: 640px) 600px, 100vw" eager=true %}</div>{% endif %}
    <div class="lk-feature__body">
      <p class="lk-kicker">{{ kicker }}</p>
      <h2>{{ latest.title }}</h2>
      <p class="lk-meta">{{ latest.date | date: "%B %-d, %Y" }} · {{ latest.reading_minutes | default: 1 }} min read</p>
    </div>
  </a>
</section>


<section class="lk-section">
  <p class="lk-label">All articles <span class="lk-count">{{ articles | size }}</span></p>
  <label class="lk-search"><i class="fas fa-search" aria-hidden="true"></i><input type="search" id="lk-q" placeholder="Search by topic, company or year" autocomplete="off"></label>
  <ul class="lk-list" id="lk-list">
  {%- for article in articles %}
    {%- capture k %}{% include links-kicker.html art=article %}{% endcapture %}
    <li><a href="{{ article.url | relative_url }}" data-q="{{ article.title | downcase | escape }} {{ k | strip_html | downcase }} {{ article.date | date: '%Y' }}">
      <span class="lk-list__img">{% include article__thumb.html art=article sizes="96px" %}</span>
      <span class="lk-list__text"><span class="lk-kicker">{{ k }}</span><span class="lk-list__title">{{ article.title }}</span><span class="lk-meta">{{ article.date | date: "%b %-d, %Y" }}</span></span>
    </a></li>
  {%- endfor %}
  </ul>
  <p class="lk-empty" id="lk-empty" hidden>No article matches that search.</p>
</section>

<p class="lk-foot"><a href="/">jeroenbouma.com</a></p>

</div>

<script>
(function () {
  var q = document.getElementById('lk-q'), items = document.querySelectorAll('#lk-list li'), empty = document.getElementById('lk-empty');
  q.addEventListener('input', function () {
    var words = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean), n = 0;
    items.forEach(function (li) {
      var t = li.firstElementChild.getAttribute('data-q');
      var show = words.every(function (w) { return t.indexOf(w) !== -1; });
      li.hidden = !show; if (show) n++;
    });
    empty.hidden = n > 0;
  });
})();
</script>
