---
layout: splash
title: "Jeroen Bouma"
description: "Jeroen Bouma, Quantitative AI Developer Lead and creator of the Finance Toolkit and Finance Database, open-source Python libraries for financial analysis."
excerpt: "Quantitative AI Developer Lead in asset management, connecting investment data, research and quantitative models with AI. Creator of Finance Toolkit and Finance Database."
classes: custom-splash home-v2
---
{%- assign latest_articles = site.pages | where: "collection", "article" | sort: "date" | reverse -%}
<div class="hp">

<section class="hp-hero">
  <div class="hp-hero__glow" aria-hidden="true"></div>
  <div class="hp-hero__text">
    <h1 class="hp-title">Analyzing economies and markets, <span class="hp-accent">sharpened by AI.</span></h1>
    <p class="hp-lead">I'm <strong>Jeroen Bouma</strong>, Quantitative AI Developer Lead in asset management. I lead the development of AI tools that connect investment data, research and quantitative models, building on years of work on strategic asset allocation, ALM, lifecycle investing and Solvency II internal model calculations. I also created the open-source <a href="/projects/financetoolkit">Finance Toolkit</a> and <a href="/projects/financedatabase">Finance Database</a>, used by thousands of analysts.</p>
    <div class="hp-actions">
      <a href="/playground" class="hp-btn hp-btn--primary"><i class="fas fa-comments hp-keep" aria-hidden="true"></i> Try my tools</a>
      <a href="/projects" class="hp-btn hp-btn--ghost">Explore my projects</a>
    </div>
  </div>
  <div class="hp-hero__visual">
    <div class="hp-portrait">
      <img src="/assets/images/default/bio-photo.webp" alt="Jeroen Bouma" width="640" height="654" fetchpriority="high">
    </div>
  </div>
</section>

<section data-reveal class="hp-logos" aria-label="Where I have worked and studied">
  <p class="hp-logos__label">Experience and education</p>
  <div class="hp-logos__row">
    <span class="hp-logos__tile"><img src="/assets/images/resume/asr.webp" alt="a.s.r. asset management" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/pggm.png" alt="PGGM" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/openbb.webp" alt="OpenBB" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/cfasocietynetherlands.webp" alt="CFA Society Netherlands" loading="lazy"></span>
    <span class="hp-logos__tile"><img src="/assets/images/resume/utrechtuniversity.png" alt="Utrecht University" loading="lazy"></span>
  </div>
</section>

<section data-reveal class="hp-section">
  <p class="hp-kicker">Explore</p>
  <h2 class="hp-h2">Everything in one place</h2>
  <div class="hp-pillars">
    <a class="hp-pillar" href="/resume">
      <i class="fas fa-briefcase" aria-hidden="true"></i>
      <h3>Experience</h3>
      <p>Leading AI development at a.s.r. asset management, after investment strategy, ALM at PGGM and product management at OpenBB.</p>
      <span class="hp-more">Resume <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/projects">
      <i class="fas fa-code-branch" aria-hidden="true"></i>
      <h3>Open Source Projects</h3>
      <p>The Finance Toolkit and the Finance Database, each with an MCP server for AI assistants.</p>
      <span class="hp-more">Projects <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/modelling/introduction">
      <i class="fas fa-cubes" aria-hidden="true"></i>
      <h3>Financial Modelling</h3>
      <p>A practical guide to building financial models in Python together with an AI agent.</p>
      <span class="hp-more">Guide <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/insights">
      <i class="fas fa-lightbulb" aria-hidden="true"></i>
      <h3>Insights</h3>
      <p>Analysis of markets, companies and economies, talks at universities and conferences, and a curated reading list.</p>
      <span class="hp-more">Insights <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
  </div>
</section>

<section data-reveal class="hp-spotlight">
  <div class="hp-spotlight__text">
    <div class="hp-spotlight__intro">
    <p class="hp-kicker">Featured project</p>
    <h2 class="hp-h2">The Finance Toolkit</h2>
    <p>An open-source Python library with 1400+ financial methods, from ratios and valuation models to risk, performance and econometrics. Every formula is written out, so you can see exactly how a number is calculated. The MCP server makes all of it available to AI assistants such as Claude and ChatGPT.</p>
    </div>
    <div class="hp-spotlight__side">
    <div class="hp-stats">
      {%- assign ft = site.data.projects.maintained | where: "name", "Finance Toolkit" | first %}
      {%- assign ft_stars = ft.stats | where: "icon", "fa-star" | first %}
      {%- assign ft_dl = ft.stats | where: "icon", "fa-download" | first %}
      <div><strong data-count>{{ ft_stars.value }}</strong><span>GitHub stars</span></div>
      <div><strong data-count>1400+</strong><span>metrics</span></div>
      <div><strong data-count>{{ ft_dl.value }}</strong><span>downloads</span></div>
    </div>
    <div class="hp-actions">
      <a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Toolkit</a>
      <a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--ghost">Use it with AI</a>
    </div>
    </div>
  </div>
  <div class="hp-show" data-tabs aria-label="Finance Toolkit examples, one per module">
    <div class="hp-show__tabs" role="tablist" aria-label="Modules">
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="discovery"><span class="hp-show__name">Discovery</span><span class="hp-show__desc">Screens, sectors and index changes</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab is-active" aria-selected="true" data-tab="historical"><span class="hp-show__name">Prices</span><span class="hp-show__desc">Prices, returns and indicators</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="ratios"><span class="hp-show__name">Ratios</span><span class="hp-show__desc">Margins, valuation and cash flow</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="models"><span class="hp-show__name">Models</span><span class="hp-show__desc">Quality, distress and cost of capital</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="risk"><span class="hp-show__name">Risk</span><span class="hp-show__desc">Drawdowns, tails and volatility</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="performance"><span class="hp-show__name">Performance</span><span class="hp-show__desc">Risk-adjusted returns and factors</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="options"><span class="hp-show__name">Options</span><span class="hp-show__desc">Greeks, volatility and live chains</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="economics"><span class="hp-show__name">Rates</span><span class="hp-show__desc">Yield curves, policy and credit</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="econometrics"><span class="hp-show__name">Econometrics</span><span class="hp-show__desc">Betas, regimes and spillovers</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="etf"><span class="hp-show__name">ETFs</span><span class="hp-show__desc">Holdings, sectors and valuation</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="optimization"><span class="hp-show__name">Optimization</span><span class="hp-show__desc">Frontier, weights and stress tests</span><span class="hp-show__bar" aria-hidden="true"></span></button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="portfolio"><span class="hp-show__name">Attribution</span><span class="hp-show__desc">Positions, sectors and factors</span><span class="hp-show__bar" aria-hidden="true"></span></button>
    </div>
    <div class="hp-show__stage">
    {% include toolkit-panels.html %}
    </div>
  </div>
</section>

<section data-reveal class="hp-section hp-writing">
  <div class="hp-writing__head">
    <div>
      <p class="hp-kicker">Writing</p>
      <h2 class="hp-h2">Latest insights</h2>
    </div>
    <a href="/insights" class="hp-link">All insights <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
  </div>
  <div class="hp-list">
    {%- for article in latest_articles limit: 3 %}
    <a class="hp-list__item" href="{{ article.url | relative_url }}">
      <span class="hp-list__date">{{ article.date | date: "%b %Y" }}</span>
      <span class="hp-list__title">{{ article.title }}</span>
      <i class="fas fa-arrow-right" aria-hidden="true"></i>
    </a>
    {%- endfor %}
  </div>
</section>

<section data-reveal class="hp-quote">
  <blockquote>“Jeroen was at the intersection of finance, programming and open source, which is a combination that is very hard to find.”</blockquote>
  <div class="hp-quote__who">
    <img src="/assets/images/testimonials/DidierLopes.webp" alt="Didier Lopes" loading="lazy">
    <div><strong>Didier Lopes</strong><span>CEO at OpenBB</span></div>
  </div>
  <a href="/resume" class="hp-link">Read more testimonials <i class="fas fa-arrow-right" aria-hidden="true"></i></a>
</section>

<section data-reveal class="hp-cta">
  <h2 class="hp-h2">Let's talk</h2>
  <p>A question about the projects, an idea for a collaboration or a talk? I'm always happy to hear from you.</p>
  <div class="hp-actions hp-actions--center">
    <a href="/contact" class="hp-btn hp-btn--primary">Get in touch</a>
    <a href="https://www.linkedin.com/in/boumajeroen/" class="hp-btn hp-btn--ghost" target="_blank"><i class="fab fa-linkedin" aria-hidden="true"></i> LinkedIn</a>
  </div>
</section>

</div>

<script>
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // fade sections in as they scroll into view
  var sections = document.querySelectorAll('[data-reveal]');
  if (!reduce && 'IntersectionObserver' in window) {
    document.documentElement.classList.add('hp-js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    sections.forEach(function (s) { io.observe(s); });
  }

  // count the spotlight numbers up once they are visible
  function countUp(el) {
    var text = el.textContent, target = parseInt(text.replace(/[^0-9]/g, ''), 10);
    if (!target || reduce) return;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / 1400, 1), v = Math.round(target * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('en-US') + (p === 1 ? '+' : '');
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll('[data-count]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.6 });
    counters.forEach(function (c) { co.observe(c); });
  }
})();

(function () {
  // Finance Toolkit modules: click one to see its chart. On tablets and wider
  // they also take turns once the block is in view, every six seconds, with a
  // bar under the active module filling up to the next; hovering, tapping or
  // clicking the block stops that and keeps the chart in front.
  var box = document.querySelector('[data-tabs]');
  if (!box) return;
  var tabs = [].slice.call(box.querySelectorAll('[data-tab]'));
  var strip = box.querySelector('.hp-show__tabs');
  var STEP = 6000, timer = null;
  function show(key) {
    tabs.forEach(function (t) {
      var on = t.getAttribute('data-tab') === key;
      t.classList.toggle('is-active', on);
      t.setAttribute('aria-selected', on);
      // restart the bar on the new module
      if (on) { t.classList.remove('is-active'); void t.offsetWidth; t.classList.add('is-active'); }
      // on phones the modules are one row that scrolls: bring the active one in
      if (on && strip.scrollWidth > strip.clientWidth) {
        strip.scrollTo({ left: t.offsetLeft - (strip.clientWidth - t.offsetWidth) / 2, behavior: 'smooth' });
      }
    });
    box.querySelectorAll('[data-show]').forEach(function (p) {
      p.hidden = p.getAttribute('data-show') !== key;
      // the chart of the module that comes in draws itself again
      if (!p.hidden && window.ftCharts && window.ftCharts.replay) window.ftCharts.replay(p);
    });
  }
  function stop() { clearInterval(timer); timer = null; box.classList.remove('is-rotating'); }
  tabs.forEach(function (t) { t.addEventListener('click', function () { stop(); show(t.getAttribute('data-tab')); }); });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce && window.matchMedia('(min-width: 761px)').matches && 'IntersectionObserver' in window) {
    var started = false;
    var seen = new IntersectionObserver(function (entries) {
      if (started || !entries[0].isIntersecting) return;
      started = true;
      seen.disconnect();
      var i = tabs.findIndex(function (t) { return t.classList.contains('is-active'); });
      box.classList.add('is-rotating');
      show(tabs[i].getAttribute('data-tab'));
      timer = setInterval(function () { i = (i + 1) % tabs.length; show(tabs[i].getAttribute('data-tab')); }, STEP);
    }, { threshold: 0.5 });
    seen.observe(box);
    ['mouseenter', 'touchstart', 'focusin'].forEach(function (ev) { box.addEventListener(ev, function () { started = true; seen.disconnect(); stop(); }, { passive: true }); });
  }
})();

</script>
{% include ft-charts-script.html %}
