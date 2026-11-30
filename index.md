---
layout: splash
title: "Jeroen Bouma"
description: "Jeroen Bouma, Quantitative Investment Strategist and creator of the Finance Toolkit and Finance Database, open-source Python libraries for financial analysis."
excerpt: "Quantitative Investment Strategist who analyzes the economy and financial markets and turns that into investment conclusions, sharpened by deep expertise in Python and AI. Creator of Finance Toolkit and Finance Database."
classes: custom-splash home-v2
---
{%- assign latest_articles = site.pages | where: "collection", "article" | sort: "date" | reverse -%}
<div class="hp">

<section class="hp-hero">
  <div class="hp-hero__glow" aria-hidden="true"></div>
  <div class="hp-hero__text">
    <h1 class="hp-title">Analyzing economies and markets, <span class="hp-accent">sharpened by AI.</span></h1>
    <p class="hp-lead">I'm <strong>Jeroen Bouma</strong>, Quantitative Investment Strategist in asset management. I turn market developments into investment conclusions on strategic asset allocation, ALM, lifecycle investing and Solvency II internal model calculations, combined with deep expertise in AI. I also created the open-source <a href="/projects/financetoolkit">Finance Toolkit</a> and <a href="/projects/financedatabase">Finance Database</a>, used by thousands of analysts.</p>
    <div class="hp-actions">
      <a href="/projects/mcp-chat" class="hp-btn hp-btn--primary"><i class="fas fa-comments" aria-hidden="true"></i> Try my tools</a>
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
      <p>Investment strategy at a.s.r., ALM at PGGM and product management at OpenBB.</p>
      <span class="hp-more">Resume <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/projects">
      <i class="fas fa-code-branch" aria-hidden="true"></i>
      <h3>Open Source Projects</h3>
      <p>The Finance Toolkit, Finance Database and an MCP server that brings them to AI assistants.</p>
      <span class="hp-more">Projects <i class="fas fa-arrow-right" aria-hidden="true"></i></span>
    </a>
    <a class="hp-pillar" href="/modelling/introduction">
      <i class="fas fa-cubes" aria-hidden="true"></i>
      <h3>Financial Modelling</h3>
      <p>A practical guide to building financial models in Python that stay maintainable.</p>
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
    <p class="hp-kicker">Featured project</p>
    <h2 class="hp-h2">The Finance Toolkit</h2>
    <p>An open-source Python library with 1100+ financial methods, from ratios and valuation models to risk, performance and econometrics. Every formula is written out, so you can see exactly how a number is calculated. The MCP server makes all of it available to AI assistants such as Claude and ChatGPT.</p>
    <div class="hp-stats">
      {%- assign ft = site.data.projects.maintained | where: "name", "Finance Toolkit" | first %}
      {%- assign ft_stars = ft.stats | where: "icon", "fa-star" | first %}
      {%- assign ft_dl = ft.stats | where: "icon", "fa-download" | first %}
      <div><strong data-count>{{ ft_stars.value }}</strong><span>GitHub stars</span></div>
      <div><strong data-count>1100+</strong><span>metrics</span></div>
      <div><strong data-count>{{ ft_dl.value }}</strong><span>downloads</span></div>
    </div>
    <div class="hp-actions">
      <a href="/projects/financetoolkit" class="hp-btn hp-btn--primary">Explore the Toolkit</a>
      <a href="/projects/financetoolkit/mcp" class="hp-btn hp-btn--ghost">Use it with AI</a>
    </div>
  </div>
  {%- capture hp_code_ratios %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

companies.ratios.collect_profitability_ratios()
```
{% endcapture %}
  {%- capture hp_code_risk %}
```python
from financetoolkit import Toolkit

companies = Toolkit(
    ["NVDA", "AMD", "INTC"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2017-12-31",
    end_date="2025-12-31",
)

companies.performance.get_sharpe_ratio(
    period="yearly", annualize=True)
companies.risk.get_maximum_drawdown(
    period="yearly", within_period=True)
```
{% endcapture %}
  {%- capture hp_code_rates %}
```python
from financetoolkit import FixedIncome

fixedincome = FixedIncome(
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2018-01-01",
    end_date="2025-12-31",
)

treasury_rates = fixedincome.get_treasury_rates()
treasury_rates.groupby(treasury_rates.index.year).last()
```
{% endcapture %}
  {%- capture hp_code_portfolio %}
```python
from financetoolkit import Toolkit

assets = Toolkit(
    ["SMH", "XLV", "XLE", "TLT", "GLD"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2021-01-01",
    end_date="2025-12-31",
)

assets.portfolio.get_efficient_frontier(
    points=25, maximum_weight=0.4)
assets.portfolio.get_maximum_sharpe_weights(
    maximum_weight=0.4)
assets.portfolio.get_risk_parity_weights()
```
{% endcapture %}
  <div class="hp-show" data-tabs aria-label="Finance Toolkit examples">
    <div class="hp-show__tabs" role="tablist">
      <button type="button" role="tab" class="hp-show__tab is-active" aria-selected="true" data-tab="ratios"><i class="fas fa-percent" aria-hidden="true"></i> Margins</button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="risk"><i class="fas fa-shield-halved" aria-hidden="true"></i> Risk</button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="economics"><i class="fas fa-building-columns" aria-hidden="true"></i> Rates</button>
      <button type="button" role="tab" class="hp-show__tab" aria-selected="false" data-tab="optimization"><i class="fas fa-chart-pie" aria-hidden="true"></i> Portfolio</button>
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="ratios">
      {% include ft-chart.html id="ratios" label="Profitability ratios of Nvidia" code=hp_code_ratios mcp="How did Nvidia's gross, operating, net profit and EBITDA margins change each fiscal year since 2018?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="risk" hidden>
      {% include ft-chart.html id="risk" label="Sharpe ratio and maximum drawdown of Nvidia, AMD and Intel" code=hp_code_risk mcp="What were the annualized Sharpe ratio and the deepest drawdown within each year of Nvidia, AMD and Intel from 2018 to 2025?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="economics" hidden>
      {% include ft-chart.html id="economics" label="U.S. Treasury yield curve at each year end" code=hp_code_rates mcp="What did the U.S. Treasury yield curve look like on the last trading day of each year from 2018 to 2025?" %}
    </div>
    <div class="hp-show__panel" role="tabpanel" data-show="optimization" hidden>
      {% include ft-chart.html id="optimization" label="Efficient frontier of SMH, XLV, XLE, TLT and GLD" code=hp_code_portfolio mcp="Build the efficient frontier of SMH, XLV, XLE, TLT and GLD from 2021 to 2025 with at most 40 percent in one asset, and compare the maximum Sharpe ratio and risk parity portfolios." %}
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
  // Finance Toolkit chart tabs: click to switch, rotate on their own until
  // someone touches the charts
  var box = document.querySelector('[data-tabs]');
  if (!box) return;
  var tabs = [].slice.call(box.querySelectorAll('[data-tab]'));
  function show(key) {
    tabs.forEach(function (t) { var on = t.getAttribute('data-tab') === key; t.classList.toggle('is-active', on); t.setAttribute('aria-selected', on); });
    box.querySelectorAll('[data-show]').forEach(function (p) { p.hidden = p.getAttribute('data-show') !== key; });
  }
  var timer = null;
  tabs.forEach(function (t) { t.addEventListener('click', function () { clearInterval(timer); show(t.getAttribute('data-tab')); }); });
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // only side by side with the text (wide screens); stacked, a new tab would change the height
  if (!reduce && window.matchMedia('(min-width: 1025px)').matches) {
    var i = 0;
    timer = setInterval(function () { i = (i + 1) % tabs.length; show(tabs[i].getAttribute('data-tab')); }, 6000);
    // a reader looking at a chart (hover, touch, a button) keeps it
    ['mouseenter', 'touchstart', 'focusin', 'click'].forEach(function (ev) { box.addEventListener(ev, function () { clearInterval(timer); }, { passive: true }); });
  }
})();

</script>
{% include ft-charts-script.html %}
