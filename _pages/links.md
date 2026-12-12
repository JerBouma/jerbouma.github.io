---
permalink: /links
redirect_from:
  - /bio
  - /link
title: Links
seo_title: "Jeroen Bouma: Articles, Finance Toolkit and Finance Database"
seo_title_suffix: false
description: "Every article on economic history, company history and finance tested on data, plus the Finance Toolkit and Finance Database and their MCP servers for AI assistants."
excerpt: "Every article, plus the Finance Toolkit, the Finance Database and their MCP servers."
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
  <div class="lk-tool">
    <h2>Ask your AI assistant</h2>
    <p>Two free MCP servers give your assistant real financial data: the Finance Toolkit for 1400+ metrics and economic data, the Finance Database for 300,000+ stocks, ETFs and indices.</p>
    <div class="sidebar-connect lk-connect">
        <div class="sidebar-connect__row">
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="ChatGPT"><span class="sidebar-connect__icon"><img src="/assets/images/logos/openai.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">ChatGPT</span></a>
          <a class="sidebar-connect__btn" href="https://claude.ai/directory/financetoolkit" target="_blank" rel="noopener" title="Claude"><span class="sidebar-connect__icon"><img src="/assets/images/logos/claude.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Claude</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Gemini"><span class="sidebar-connect__icon"><img src="/assets/images/logos/gemini.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Gemini</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Grok"><span class="sidebar-connect__icon"><img src="/assets/images/logos/grok.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Grok</span></a>
          <a class="sidebar-connect__btn" href="/projects/financetoolkit/mcp#installation" title="Copilot"><span class="sidebar-connect__icon"><img src="/assets/images/logos/copilot.svg" alt="" width="24" height="24"></span><span class="sidebar-connect__name">Copilot</span></a>
        </div>
    </div>
    <div class="lk-tool__actions">
      <a class="lk-btn" href="/projects/financetoolkit/mcp#installation">Finance Toolkit MCP <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
      <a class="lk-btn" href="/projects/financedatabase/mcp#installation">Finance Database MCP <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    </div>
    <a class="lk-more" href="/projects/mcp-chat">See example chats</a>
  </div>
  <div class="lk-tool">
    <h2>Use it in Python</h2>
    <p>Both are open-source Python libraries. Each chart in an article has a Python button with the code that made it.</p>
    <a class="lk-lib" href="/projects/financetoolkit"><span><b>Finance Toolkit</b> ratios, risk, valuation and economic data</span><i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <button type="button" class="lk-pip" data-copy="pip install financetoolkit" title="Copy"><code>pip install financetoolkit</code><i class="fas fa-copy" aria-hidden="true"></i></button>
    <a class="lk-lib" href="/projects/financedatabase"><span><b>Finance Database</b> stocks, ETFs and indices by sector, industry and country</span><i class="fas fa-arrow-right" aria-hidden="true"></i></a>
    <button type="button" class="lk-pip" data-copy="pip install financedatabase" title="Copy"><code>pip install financedatabase</code><i class="fas fa-copy" aria-hidden="true"></i></button>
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
  document.querySelectorAll('.lk-pip').forEach(function (pip) {
    pip.addEventListener('click', function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(pip.getAttribute('data-copy')).then(function () {
        pip.classList.add('is-copied'); setTimeout(function () { pip.classList.remove('is-copied'); }, 1500);
      });
    });
  });
})();
</script>
