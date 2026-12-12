---
permalink: /links
redirect_from:
  - /bio
  - /link
title: Links
seo_title: "Jeroen Bouma: Articles, the Finance Toolkit and its MCP Server"
seo_title_suffix: false
description: "Every article on economic history, company history and finance tested on data, plus the Finance Toolkit and its MCP server for Claude, ChatGPT, Gemini, Grok and Copilot."
excerpt: "Every article, plus the Finance Toolkit and its MCP server."
layout: default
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
    <a href="https://www.linkedin.com/in/boumajeroen/" target="_blank" rel="noopener" aria-label="LinkedIn"><i class="fab fa-linkedin" aria-hidden="true"></i></a>
    <a href="https://github.com/JerBouma" target="_blank" rel="noopener" aria-label="GitHub"><i class="fab fa-github" aria-hidden="true"></i></a>
  </div>
</header>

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
  <p class="lk-label">Try it yourself</p>
  <div class="lk-tool lk-tool--mcp">
    <div class="lk-tool__head">
      <img src="/assets/images/projects/FinanceToolkitMCP.webp" alt="" width="1280" height="720" loading="lazy">
    </div>
    <div class="lk-tool__body">
      <h2>Finance Toolkit MCP server</h2>
      <p>Ask your AI assistant the questions from the videos and it calculates the answer with real data. The server is free; you only need an FMP API key, and the free plan is enough to try it.</p>
      <div class="sidebar-connect lk-connect">
        <strong class="sidebar-connect__title">Add it to your assistant</strong>
        <div class="sidebar-connect__row">
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="ChatGPT"><span class="sidebar-connect__icon"><img src="/assets/images/logos/openai.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">ChatGPT</span></a>
          <a class="sidebar-connect__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener" title="Claude"><span class="sidebar-connect__icon"><img src="/assets/images/logos/claude.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Claude</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Gemini"><span class="sidebar-connect__icon"><img src="/assets/images/logos/gemini.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Gemini</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Grok"><span class="sidebar-connect__icon"><img src="/assets/images/logos/grok.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Grok</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Copilot"><span class="sidebar-connect__icon"><img src="/assets/images/logos/copilot.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Copilot</span></a>
        </div>
      </div>
      <div class="lk-tool__actions">
        <a class="lk-btn lk-btn--primary" href="/projects/financetoolkit/mcp#installation">Set it up <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
        <a class="lk-btn" href="/projects/mcp-chat?server=ft">See example chats</a>
      </div>
    </div>
  </div>
  <div class="lk-tool">
    <div class="lk-tool__head">
      <img src="/assets/images/projects/FinanceToolkit.webp" alt="" width="1280" height="463" loading="lazy">
    </div>
    <div class="lk-tool__body">
      <h2>Finance Toolkit</h2>
      <p>The open-source Python library behind every chart: 1400+ financial metrics, from ratios and risk to economic data by country. Each chart in an article has a Python button with the code that made it.</p>
      <button type="button" class="lk-pip" data-copy="pip install financetoolkit" title="Copy"><code>pip install financetoolkit</code><i class="fas fa-copy" aria-hidden="true"></i></button>
      <div class="lk-tool__actions">
        <a class="lk-btn lk-btn--primary" href="/projects/financetoolkit">Explore the Toolkit <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
        <a class="lk-btn" href="https://github.com/JerBouma/FinanceToolkit" target="_blank" rel="noopener"><i class="fab fa-github" aria-hidden="true"></i> GitHub</a>
      </div>
    </div>
  </div>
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
  var pip = document.querySelector('.lk-pip');
  pip.addEventListener('click', function () {
    if (!navigator.clipboard) return;
    navigator.clipboard.writeText(pip.getAttribute('data-copy')).then(function () {
      pip.classList.add('is-copied'); setTimeout(function () { pip.classList.remove('is-copied'); }, 1500);
    });
  });
})();
</script>
