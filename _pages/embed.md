---
title: Embedded chart
permalink: /embed
layout: embed
sitemap: false
---
<main class="embed" id="embed">
  <div class="page__content embed__chart" id="embed-chart"></div>
  <p class="embed__credit" id="embed-credit"></p>
</main>

<script>
(function () {
  var q = new URLSearchParams(location.search);
  var slug = q.get("a") || "", id = q.get("c") || "", docs = q.get("d") || "";
  // the charts on the Finance Toolkit metric pages: their title and data file
  var metrics = {
    {%- for p in site.pages -%}{%- if p.docs_chart %}
    {{ p.url | remove: "/projects/financetoolkit/docs/" | jsonify }}: [{{ p.title | jsonify }}, {{ p.docs_chart | jsonify }}],
    {%- endif -%}{%- endfor %}
  };
  var metric = Object.prototype.hasOwnProperty.call(metrics, docs) ? metrics[docs] : null;
  var root = document.getElementById("embed-chart");
  if (!(metric || /^[a-z0-9-]+$/.test(slug)) || !/^[A-Za-z0-9_-]+$/.test(id)) {
    root.innerHTML = '<p class="ft-chart__error">This chart address is not complete. Use the Embed button under a chart on <a href="/insights" target="_blank" rel="noopener">jeroenbouma.com</a>.</p>';
    return;
  }
  var box = document.createElement("div");
  box.className = "ft-chart";
  box.setAttribute("data-chart", id);
  box.setAttribute("data-src", (metric ? metric[1] : "/assets/data/charts/articles-" + slug + ".json") + "?v={{ site.time | date: '%s' }}");
  box.setAttribute("data-tab", /^[0-9]{1,2}$/.test(q.get("tab") || "") ? q.get("tab") : "0");
  box.setAttribute("role", "figure");
  box.innerHTML = '<div class="ft-chart__loading" aria-hidden="true"></div>';
  root.appendChild(box);
  var titles = {
    {%- for p in site.pages -%}{%- if p.url contains "/articles/" and p.title and p.collection == "article" %}
    {{ p.url | remove: "/articles/" | jsonify }}: {{ p.title | jsonify }},
    {%- endif -%}{%- endfor %}
  };
  var credit = document.getElementById("embed-credit");
  var a = document.createElement("a");
  a.href = metric ? "/projects/financetoolkit/docs/" + docs : "/articles/" + slug;
  a.target = "_blank";
  a.rel = "noopener";
  a.textContent = metric ? metric[0] : titles[slug] ? "\u201C" + titles[slug] + "\u201D" : "Read the article";
  credit.appendChild(document.createTextNode("From "));
  credit.appendChild(a);
  credit.appendChild(document.createTextNode(" on "));
  var site = document.createElement("a");
  site.href = "/";
  site.target = "_blank";
  site.rel = "noopener";
  site.textContent = "jeroenbouma.com";
  credit.appendChild(site);
  credit.appendChild(document.createTextNode(" \u00B7 "));
  var lic = document.createElement("a");
  lic.href = "/terms#reuse";
  lic.target = "_blank";
  lic.rel = "noopener";
  lic.textContent = "CC BY 4.0";
  credit.appendChild(lic);
})();
</script>
{% include ft-charts-script.html %}
