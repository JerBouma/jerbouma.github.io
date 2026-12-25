// Phone layout of the article chart images: drawn 360 px wide at 6x (2160 px), so the
// sizes of a 1080 px image are these times three. Panels are stacked, never side by
// side. The charts are drawn by assets/js/ft-charts.js from the same data as on the
// site; only sizes and labels change. Short titles and labels for the phone are in
// _scripts/phone-charts.json. Fails when text is too small, overlaps or falls outside.
//
//   node _scripts/build-phone-images.js [--cache] [--out <dir>] [--site <built site>] [chart id ...]
//
// Without ids every chart of manifest.json is drawn. report.json in the out folder
// lists each image's panels, height, smallest text and problems.
const fs = require("fs");
const path = require("path");
const http = require("http");
const { chromium } = require("playwright");
const { Cache, hash, fileText } = require("./deploy-cache");

const args = process.argv.slice(2);
const flag = (name, fallback) => { const i = args.indexOf(name); return i < 0 ? fallback : args.splice(i, 2)[1]; };
const site = path.resolve(flag("--site", path.join(__dirname, "..", "_site")));
// --cache (the nightly job): draw into the Medium images folder, only what changed, and leave no
// image where there is a problem, so build-medium-images.js draws that one the old way
const caching = args.includes("--cache") && args.splice(args.indexOf("--cache"), 1).length > 0;
const out = path.resolve(flag("--out", path.join(site, caching ? "assets/images/medium" : "assets/images/medium/phone")));
const only = args;
const words = JSON.parse(fs.readFileSync(flag("--words", path.join(__dirname, "phone-charts.json")), "utf8"));
const data = JSON.parse(fs.readFileSync(path.join(site, "assets/data/article-charts.json"), "utf8")).charts;

const WIDTH = 360;
// limits in CSS px: a third of the 1080 px image
const MIN_TEXT = 32 / 3, MIN_SOURCE = 9, MIN_LINE = 4 / 3, MAX_HEIGHT = { 1: 1000 / 3, 2: 1400 / 3 };
const PALETTE = ["#38bdf8", "#818cf8", "#f97316", "#34d399", "#f472b6", "#fbbf24", "#a78bfa"];
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json",
  ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2", ".woff": "font/woff" };
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");

// bars of shares (all between 0 and 1) that come close to 1
function isShare(p) {
  if (p.format !== "percent" || !["bar", "hbar"].includes(p.type)) return false;
  const all = p.series.flatMap((s) => s.data).filter((v) => v !== null);
  return all.every((v) => v >= 0 && v <= 1) && Math.max(...all) > 0.9;
}

// long subtitles have a two-line version for the phone, keyed by the text it replaces
const shortFile = path.join(__dirname, "phone-subtitles.json");
const shorter = JSON.parse(fs.readFileSync(shortFile, "utf8"));
const short = (text) => shorter[text] || text || "";
// a source line is looked up without the closing sentence the build adds
// (_plugins/article_chart_data.rb), which stays on the image
const shortSource = (text) => {
  const [, line, toolkit = ""] = String(text || "").match(/^([\s\S]*?)(\. (?:Calculated|Retrieved) with the Finance Toolkit)?$/);
  return short(line) + toolkit;
};

// the cells of the dashboards, from the manifest
const manifestFile = path.join(site, "assets/images/medium/manifest.json");
const manifest = fs.existsSync(manifestFile) ? JSON.parse(fs.readFileSync(manifestFile, "utf8")) : [];
const cells = Object.assign({}, ...manifest.map((m) => m.cells || {}));

// comparison cards become one line chart per measure
function asLines(chart) {
  if (!chart || chart.type !== "compare") return chart;
  const { metrics, names, ...rest } = chart;
  return { ...rest, type: "tabs", tabs: metrics.map((m) => ({ type: "line", label: m.name, x: chart.x, format: m.format || chart.format,
    series: m.series.map((s) => ({ ...s, name: (names && names[s.name]) || s.name })) })) };
}

function specOf(id) {
  if (!id.endsWith("-grid")) return asLines(data[id]);
  const ids = cells[id.slice(0, -5)] || [];
  const missing = ids.filter((c) => !data[c]);
  if (!ids.length || missing.length) throw new Error(`dashboard ${id}: ${missing.join(", ") || "no cells in the manifest"}`);
  return { type: "tabs", tabs: ids.map((c) => asLines(data[c])).flatMap((c) => (c.type === "tabs"
    ? c.tabs.map((t) => ({ source: c.source, ...t, label: `${c.title}: ${t.label}` }))
    : [{ ...c, label: c.title }])) };
}

function panelsOf(id) {
  const spec = specOf(id);
  if (!spec) throw new Error("no chart " + id);
  const list = spec.type === "tabs" ? spec.tabs : [spec];
  const w = words[id] || {};
  if (w.rows && list.length === 1) {
    const p = list[0], size = Math.ceil(p.x.length / w.rows), all = p.series.flatMap((s) => s.data).filter((v) => v !== null);
    return Array.from({ length: w.rows }, (_, i) => ({
      spec: { ...p, x: p.x.slice(i * size, (i + 1) * size), series: p.series.map((s) => ({ ...s, data: s.data.slice(i * size, (i + 1) * size) })),
        min: Math.floor(Math.min(0, ...all) * 5) / 5, max: Math.ceil(Math.max(0, ...all) * 5) / 5 },
      title: "", stagger: true, drawn: true,
    }));
  }
  return list.map((p, i) => ({
    spec: p,
    title: ((w.panels || [])[i] || {}).title || (spec.type === "tabs" ? p.label : ""),
    x: ((w.panels || [])[i] || {}).x,
    max: ((w.panels || [])[i] || {}).max || (isShare(p) ? 1 : undefined),
    // cards, tables and the like have no canvas and are not handled here
    drawn: ["line", "bar", "scatter", "heatmap", "hbar", "coef", "hist", "fan"].includes(p.type),
  }));
}

// the levels drawn across a chart (hlines) are named above it, not on top of the bars
function levelsOf(spec) {
  if (!spec.hlines) return "";
  return `<p class="ph-legend">${spec.hlines.map((h, i) => `<span><b class="${i === spec.hlines.length - 1 ? "hot" : ""}"></b>${esc(h.label || "")}</span>`).join("")}</p>`;
}

// the events marked on a chart, numbered in the order they happened
function eventsOf(spec) {
  if (!spec.markers) return "";
  const when = (x) => /^\d{4}-\d{2}/.test(x) ? `${["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][x.slice(5, 7) - 1]} ${x.slice(0, 4)}` : x;
  return `<p class="ph-legend">${spec.markers.map((m, i) => `<span><em>${i + 1}</em>${esc(m.label || "")}, ${esc(when(String(m.x)))}</span>`).join("")}</p>`;
}

function legendOf(spec) {
  if (!["line", "bar"].includes(spec.type) && !(spec.type === "hbar" && spec.stack)) return "";
  const series = spec.series.map((s, i) => ({ ...s, color: s.color || PALETTE[i % PALETTE.length] }))
    .filter((s) => !s.reference && !s.background);
  if (series.length < 2) return "";
  return `<p class="ph-legend">${series.map((s) => `<span><i style="background:${s.color}"></i>${esc(s.name)}</span>`).join("")}</p>`;
}

function pageFor(id) {
  const spec = specOf(id), w = words[id] || {}, panels = panelsOf(id);
  const legends = panels.map((p) => legendOf(p.spec));
  const shared = legends.every((l) => l === legends[0]);
  const unique = (list) => [...new Set(list.filter(Boolean))];
  // tabs with their own subtitles keep them under their panel title
  const subs = unique(panels.map((p) => p.spec.subtitle));
  const subtitle = w.subtitle || short(spec.subtitle || (subs.length === 1 ? subs[0] : ""));
  const own = (p) => !w.subtitle && p.spec.subtitle && short(p.spec.subtitle) !== subtitle ? `<p class="ph-note">${esc(short(p.spec.subtitle))}</p>` : "";
  const source = w.source || shortSource(spec.source) || unique(panels.map((p) => shortSource(p.spec.source))).join("; ");
  const events = panels.map((p) => eventsOf(p.spec));
  const sameEvents = events.every((e) => e === events[0]);
  return `<!doctype html><html lang="en" data-theme="light"><head><meta charset="utf-8">
<meta name="viewport" content="width=${WIDTH}">
<link rel="stylesheet" href="/assets/css/main.css">
<style>
  @font-face { font-family: "PhoneInter"; font-weight: 100 900; src: url("/assets/fonts/inter/inter-latin.woff2") format("woff2"); }
  @font-face { font-family: "PhoneInter"; font-weight: 100 900; src: url("/assets/fonts/inter/inter-latin-ext.woff2") format("woff2"); unicode-range: U+0100-024F; }
  html, body { margin: 0 !important; padding: 0 !important; background: #fff !important; min-height: 0 !important; }
  #card { width: ${WIDTH}px; box-sizing: border-box; padding: 12px 10px 9px; background: #fff; color: #0f172a; font-family: PhoneInter, sans-serif; overflow: hidden; }
  #card * { font-family: PhoneInter, sans-serif; }
  #card p { margin: 0; padding: 0; line-height: 1.3; letter-spacing: normal; text-transform: none; }
  .ph-title { font-size: 16px; font-weight: 700; line-height: 1.2 !important; text-wrap: balance; }
  .ph-sub { font-size: 11px; color: #475569; margin-top: 3px !important; text-wrap: balance; }
  .ph-legend { display: flex; flex-wrap: wrap; gap: 2px 12px; font-size: 11px; color: #334155; margin-top: 6px !important; }
  .ph-legend i { display: inline-block; width: 10px; height: 8px; border-radius: 2px; margin-right: 4px; }
  .ph-legend b { display: inline-block; width: 14px; border-top: 2px dashed #64748b; vertical-align: middle; margin-right: 4px; }
  .ph-legend b.hot { border-top: 2px solid #f97316; }
  .ph-legend em { display: inline-block; min-width: 14px; height: 14px; line-height: 14px; border-radius: 7px; background: #334155; color: #fff; font-style: normal; font-size: 11px; font-weight: 700; text-align: center; margin-right: 4px; }
  .ph-panel { font-size: 11.5px; font-weight: 700; color: #1e293b; margin-top: 8px !important; }
  .ph-note { font-size: 11px; color: #475569; margin-top: 2px !important; }
  .ph-source { font-size: 9px; color: #64748b; margin-top: 4px !important; }
  #card .ft-chart { border: 0 !important; padding: 0 !important; margin: 0 !important; background: none !important; box-shadow: none !important; min-height: 0 !important; width: auto !important; }
  #card .ft-chart__head, #card .ft-chart__title, #card .ft-chart__subtitle, #card .ft-chart__source, #card .ft-chart__legend { display: none !important; }
  #card .ft-chart__canvas { width: ${WIDTH - 20}px !important; min-height: 0 !important; }
</style></head><body>
<div id="card">
${w.title || spec.title || (!id.endsWith("-grid") && panels[0].spec.title) ? `<p class="ph-title">${esc(w.title || spec.title || panels[0].spec.title)}</p>` : ""}
${subtitle ? `<p class="ph-sub">${esc(subtitle)}</p>` : ""}
${shared ? legends[0] : ""}${sameEvents ? events[0] : ""}
${panels.map((p, i) => `${p.title ? `<p class="ph-panel">${esc(p.title)}</p>` : ""}${own(p)}${shared ? "" : legends[i]}${levelsOf(p.spec)}${sameEvents ? "" : events[i]}
<div class="ft-chart" data-chart="${id}__${i}" data-src="/__phone/data/${id}.json"></div>`).join("\n")}
${source ? `<p class="ph-source">Source: ${esc(source)}</p>` : ""}
</div>
<script src="/assets/js/lib/echarts-5.5.1-site.min.js"></script>
<script>(${adapt})(${JSON.stringify({
    labels: panels.map((p) => p.x || null), stagger: !!panels[0].stagger, max: panels.map((p) => p.max), flip: !!w.flip, every: w.labelEvery || 0, events: panels.map((p) => !!p.spec.markers),
  })});</script>
<script>
  // the font first: ECharts measures labels once and keeps the widths
  Promise.all(["400", "600", "700"].map((w) => document.fonts.load(w + " 11px PhoneInter"))).then(() => {
    const s = document.createElement("script");
    s.src = "/assets/js/ft-charts.js";
    document.body.appendChild(s);
  });
</script>
</body></html>`;
}

// runs in the page: changes the sizes and labels of every option ft-charts.js sets
function adapt(cfg) {
  // the library's own init can't be reassigned: ft-charts.js gets a copy that inherits the rest
  const library = window.echarts, init = library.init;
  const bigger = (o) => {
    if (!o || typeof o !== "object" || o.colorStops) return;
    for (const k of Object.keys(o)) {
      if (k === "data" && o.type !== undefined) continue;
      if (k === "fontSize" && o[k] < 11) o[k] = 11;
      else if (k === "fontFamily") o[k] = "PhoneInter";
      else bigger(o[k]);
    }
  };
  // labels that are names rather than periods or numbers: all of them have to show
  const named = (list) => !(list || []).every((v) => /^(['’]?\d[\d\s,.:\/–-]*(to \d+)?s?|\d{4}[ -]?Q\d|Q\d[ -]?\d{4}|(\d+ )?(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*( -?\+?\d+)?|[-+]?\d+(\.\d+)?%?( to [-+]?\d+(\.\d+)?%?)?)$/.test(String(v)));
  const wrapped = function (el) {
    const inst = init.apply(library, arguments);
    const set = inst.setOption.bind(inst);
    const k = +el.closest(".ft-chart").dataset.chart.split("__").pop();
    inst.setOption = function (o) {
      if (!o || !o.series) return set.apply(null, arguments);
      o.animation = false;
      o.textStyle = Object.assign({}, o.textStyle, { fontFamily: "PhoneInter", fontSize: 11 });
      const scatterKey = o.series.some((s) => s.type === "scatter");
      if (o.legend && !scatterKey) o.legend.show = false;
      const xs = [].concat(o.xAxis || []), ys = [].concat(o.yAxis || []);
      for (const a of xs.concat(ys)) {
        a.axisLabel = Object.assign({ fontSize: 11 }, a.axisLabel);
        a.axisLabel.fontSize = Math.max(11, a.axisLabel.fontSize || 11);
        if (a.type === "value" || a.type === "log") a.splitNumber = 3;
        // value labels never run into each other
        if (a.type !== "category") a.axisLabel.hideOverlap = true;
      }
      for (const a of xs) {
        if (a.type !== "category") continue;
        if (!o.series.some((s) => s.type === "bar")) a.axisLabel.alignMaxLabel = "right";
        const names = cfg.labels[k];
        a.axisLabel.rotate = 0;
        a.axisLabel.lineHeight = 13;
        if (names) a.axisLabel.formatter = (v, i) => names[i];
        else if (a.data && a.data.length > 8 && a.data.every((v) => /^(FY)?\d{4}$/.test(v))) {
          const step = Math.ceil((a.data.length - 1) / 6);
          a.axisLabel.interval = (i) => i % step === 0;
          a.axisLabel.hideOverlap = false;
          delete a.axisLabel.alignMaxLabel;
        }
        else if (a.data && a.data.every((v) => /^\d{4}-\d{2}-\d{2}$/.test(v)) && new Date(a.data[a.data.length - 1]) - new Date(a.data[0]) < 150 * 864e5) {
          a.axisLabel.formatter = (v) => +v.slice(8) + " " + ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][v.slice(5, 7) - 1] + "\n" + v.slice(0, 4);
          a.axisLabel.hideOverlap = true;
        }
        else if (a.data && a.data.every((v) => /^\d{4}-\d{2}(-\d{2})?$/.test(v)) && a.data[a.data.length - 1].slice(0, 4) - a.data[0].slice(0, 4) <= 3) {
          a.axisLabel.formatter = (v) => ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][v.slice(5, 7) - 1] + "\n" + v.slice(0, 4);
          a.axisLabel.hideOverlap = true;
        }
        // dates read as years once they span more than three of them
        else if (a.data && a.data.every((v) => /^\d{4}-\d{2}(-\d{2})?$/.test(v)) && a.data[a.data.length - 1].slice(0, 4) - a.data[0].slice(0, 4) > 3)
        {
          const years = [...new Set(a.data.map((v) => v.slice(0, 4)))], step = Math.ceil((years.length - 1) / 5);
          a.axisLabel.formatter = (v) => String(v).slice(0, 4);
          a.axisLabel.hideOverlap = true;
          a.axisLabel.interval = (i) => i === 0 || (a.data[i].slice(0, 4) !== a.data[i - 1].slice(0, 4) && (a.data[i].slice(0, 4) - years[0]) % step === 0);
        }
        if (/years/i.test(a.name || "") && (a.data || []).every((v) => /^\d+ years?$/.test(v))) a.axisLabel.formatter = (v) => String(v).split(" ")[0];
        if (cfg.stagger) { a.axisLabel.interval = 0; a.axisLabel.hideOverlap = false; a.axisLabel.formatter = (v, i) => (i % 2 ? "\n" : "") + v; }
        if (cfg.every) { a.axisLabel.interval = cfg.every - 1; a.axisLabel.hideOverlap = false; }
      }
      const cat = xs[0];
      if (cat && cat.type === "category" && !cfg.labels[k] && !cfg.every && !cfg.stagger && !cfg.flip && o.series.every((s) => s.type === "bar")
        && !cat.data.every((v) => /^(\d{4}(-\d{2}){0,2}|\d{4}s?)$/.test(v))) {
        const room = Math.floor(270 / cat.data.length / 6.4);
        // words on at most two lines, or null when they don't fit
        const wrap = (v) => {
          const range = String(v).match(/^(\d{4}) to (\d{4})$/);
          const lines = range ? [range[1], "–" + range[2]] : String(v).split(/\s+/).reduce((out, word) => {
            const last = out[out.length - 1];
            if (last !== undefined && last.length + word.length + 1 <= room) out[out.length - 1] = last + " " + word; else out.push(word);
            return out;
          }, []);
          return lines.length <= 2 && lines.every((l) => l.length <= room) ? lines.join("\n") : null;
        };
        if (cat.data.every((v) => wrap(v) !== null)) { cat.axisLabel.formatter = wrap; cat.axisLabel.interval = 0; cat.axisLabel.hideOverlap = false; }
        else if (cat.data.length <= 30) el.ftFlip = cat.data.length * Math.max(20, o.series.length * 11) + 50;
      }
      // quarters, decades and other runs of periods: every nth label, quarters on two lines
      if (cat && cat.type === "category" && !cfg.labels[k] && !cfg.stagger && !named(cat.data) && cat.data.length > 3 && !cat.axisLabel.formatter) {
        const show = (v) => String(v).replace(/^(\d{4})[- ]?(Q\d)$/, "$2\n$1").replace(/^(\d{4}) ?(?:-|–|to) ?(\d{4})$/, "$1\n–$2").replace(/^([\d.%+-]+) to ([\d.%+-]+)$/, "$1\nto $2");
        const wide = Math.max(...cat.data.map((v) => Math.max(...show(v).split("\n").map((l) => l.length)))) * 6.4 + 8;
        const step = Math.ceil(cat.data.length / Math.max(2, Math.floor(270 / wide)));
        cat.axisLabel.formatter = show;
        cat.axisLabel.interval = step - 1;
        cat.axisLabel.hideOverlap = true;
      }
      // long names on lines: on two heights
      if (cat && cat.type === "category" && !cfg.labels[k] && !el.ftFlip && named(cat.data) && cat.data.length <= 16 && !cat.axisLabel.formatter && !o.series.some((s) => s.type === "heatmap")) {
        if (cat.data.some((v) => String(v).length > Math.floor(270 / cat.data.length / 6))) {
          cat.axisLabel.formatter = (v, i) => (i % 2 ? "\n" : "") + v;
          cat.axisLabel.interval = 0;
          cat.axisLabel.hideOverlap = false;
        }
      }
      // long amounts on the value axis: $10,000,000 reads as $10M
      for (const a of ys) {
        const f = a.type !== "category" && a.axisLabel.formatter;
        // a log axis that starts far below one has no honest "0"
        if (a.type === "log") a.axisLabel.formatter = (v) => (!(v >= 1e-12) ? "" : typeof f === "function" ? String(f(v)) : String(v));
        else if (typeof f === "function") a.axisLabel.formatter = (v) => String(f(v)).replace(/,000,000,000$/, "B").replace(/,000,000$/, "M");
      }
      const amounts = ys[0] && ys[0].type === "category" ? xs[0] : ys[0];
      if (cfg.max[k] != null && amounts) { amounts.max = cfg.max[k]; if (amounts.type !== "log") amounts.interval = cfg.max[k] / 4; }
      for (const s of o.series) {
        if (s.type === "scatter") s.labelLayout = { moveOverlap: "shiftY" };
        if (s.lineStyle && s.lineStyle.width) s.lineStyle.width = Math.max(1.6, s.lineStyle.width);
        if (s.type === "line" && s.symbolSize) s.symbolSize = Math.min(s.symbolSize, 5);
      }
      if (o.grid && !Array.isArray(o.grid) && !scatterKey) {
        o.grid.left = 6;
        o.grid.right = o.series.some((s) => s.type === "line") ? 22 : 10;
        o.grid.top = 10;
        o.grid.bottom = xs[0] && xs[0].name ? 22 : Math.min(o.grid.bottom === undefined ? 4 : o.grid.bottom, o.grid.bottom > 30 ? 40 : 4);
        o.grid.containLabel = true;
      }
      if (o.series.some((s) => s.type === "heatmap")) {
        const columns = xs[0].data.length, rows = ys[0].data.length;
        if (columns > 8 && columns > rows) {
          [xs[0].data, ys[0].data] = [ys[0].data, xs[0].data];
          ys[0].inverse = true;
          for (const s of o.series) s.data = s.data.map((d) => [d[1], d[0], d[2]]);
        }
        el.ftMin = ys[0].data.length * 20 + 100;
        ys[0].axisLabel.formatter = (v) => String(v).split(" (")[0];
        delete ys[0].axisLabel.width;
        delete ys[0].axisLabel.overflow;
        delete xs[0].axisLabel.width;
        delete xs[0].axisLabel.overflow;
        if (xs[0].data.length > 5 || xs[0].data.some((v) => String(v).length * 6.4 > 140 / xs[0].data.length)) xs[0].axisLabel.formatter = (v, i) => (i % 2 ? "\n" : "") + v;
        const long = xs[0].data.some((v) => String(v).length * 6.4 > 420 / xs[0].data.length);
        if (long && String(xs[0].data) === String(ys[0].data)) {
          ys[0].axisLabel.formatter = (v, i) => `${i + 1}. ${v}`;
          xs[0].axisLabel.formatter = (v, i) => String(i + 1);
        }
        o.grid.left = 6;
        o.grid.bottom = 48;
      }
      // horizontal bars: names on as many lines as they need, room for the value at the end
      if (ys[0] && ys[0].type === "category" && !o.series.some((s) => s.type === "heatmap")) {
        delete ys[0].axisLabel.width;
        delete ys[0].axisLabel.overflow;
        o.grid.left = 14;
        o.grid.right = 48;
      }
      if (ys[0] && ys[0].type === "category") for (const s of o.series) for (const d of s.data || []) if (d && d.label && d.label.position === "left") d.label.position = "right";
      // every row of a horizontal bar chart gets the room it needs
      if (ys[0] && ys[0].type === "category" && !o.series.some((s) => s.type === "heatmap") && !el.ftFlip) {
        const stacked = o.series.some((s) => s.stack);
        el.ftFlip = ys[0].data.length * Math.max(17, stacked ? 17 : o.series.length * 10) + 50;
      }
      // horizontal bars for many long category names
      if ((cfg.flip || el.ftFlip) && xs[0].type === "category") {
        const cat = xs[0], value = ys[0];
        cat.inverse = true;
        cat.axisLabel = { color: cat.axisLabel.color, fontSize: 11, interval: 0, };
        o.xAxis = value;
        o.yAxis = cat;
        for (const s of o.series) { s.barMaxWidth = 12; s.barGap = "10%"; if (s.itemStyle) s.itemStyle.borderRadius = 2; }
        o.grid.right = 14;
      }
      for (const s of o.series) if (s.markLine) for (const m of s.markLine.data) if (m.yAxis !== undefined) m.label = { show: false };
      // event markers: no sideways names
      for (const s of o.series) {
        if (!s.markLine || !cfg.events[k]) continue;
        const events = s.markLine.data.filter((m) => m.xAxis !== undefined);
        if (!events.length) continue;
        const dates = xs[0].data || [];
        let last = -Infinity, level = 0, highest = 0;
        events.forEach((m, i) => {
          const at = dates.indexOf(m.xAxis);
          level = at - last < dates.length * 0.06 ? level + 1 : 0;
          last = at;
          highest = Math.max(highest, level);
          m.label = { show: true, formatter: String(i + 1), position: "end", rotate: 0, distance: 2 + level * 16, align: "center", verticalAlign: "bottom",
            color: "#fff", fontSize: 11, fontWeight: 700, backgroundColor: "#334155", borderRadius: 7, padding: [2, 4, 1, 4] };
        });
        o.grid.top = 22 + 16 * highest;
      }
      for (const a of [].concat(o.xAxis || [])) if (a.type === "category" && a.name && !(cfg.flip || el.ftFlip)) {
        const f = a.axisLabel.formatter;
        const lines = Math.max(...(a.data || []).map((v, i) => String(typeof f === "function" ? f(v, i) : v).split("\n").length), 1);
        a.nameGap = 17 + 13 * lines;
        o.grid.bottom = (o.grid.bottom || 0) + 4;
      }
      // a title above a category axis starts at the axis, so a long one stays in the image
      for (const a of [].concat(o.yAxis || [])) if (a.type === "category" && a.name) {
        Object.assign(a, { nameLocation: "start", nameRotate: 0, nameGap: 8, nameTextStyle: { align: "left", color: "#64748b" } });
        a.axisLine = Object.assign({}, a.axisLine, { onZero: false });
        o.grid.top = Math.max(o.grid.top || 0, 24);
      }
      for (const [axes, side] of [[o.xAxis, "bottom"], [o.yAxis, "top"]]) for (const a of [].concat(axes || [])) if (a.name && a.name.length > 40) {
        a.name = a.name.replace(/^(.{20,44}) /, "$1\n");
        a.nameTextStyle = Object.assign({ lineHeight: 13 }, a.nameTextStyle);
        if (o.grid && !Array.isArray(o.grid)) o.grid[side] = (parseFloat(o.grid[side]) || 30) + 13;
      }
      bigger(o);
      return set.apply(null, arguments);
    };
    return inst;
  };
  window.echarts = Object.create(library, { init: { value: wrapped } });
}

// runs in the page: the names at scatter points each take the first free spot around their point
function placeNames() {
  const measure = document.createElement("canvas").getContext("2d");
  measure.font = "11px PhoneInter";
  for (const b of document.querySelectorAll(".ft-chart__canvas")) {
    const inst = window.echarts.getInstanceByDom(b);
    if (!inst) continue;
    const series = inst.getOption().series;
    if (!series.some((s) => s.type === "scatter")) continue;
    const taken = [];
    series.forEach((s, si) => { if (s.type === "scatter") s.data.forEach((d) => {
      const [x, y] = inst.convertToPixel({ seriesIndex: si }, d.value || d);
      taken.push({ x: x - 5, y: y - 5, w: 10, h: 10 });
    }); });
    // the axis titles and labels are taken too
    const names = new Set(series.flatMap((s) => (s.type === "scatter" ? s.data.map((d) => d.name) : [])));
    for (const item of inst.getZr().storage.getDisplayList(true)) {
      if (item.type !== "tspan" || names.has(String(item.style.text))) continue;
      const r = item.getBoundingRect().clone();
      if (item.transform) r.applyTransform(item.transform);
      taken.push({ x: r.x, y: r.y, w: r.width, h: r.height });
    }
    const free = (box) => box.x >= 0 && box.x + box.w <= inst.getWidth() && box.y >= 0 && box.y + box.h <= inst.getHeight()
      && !taken.some((t) => box.x < t.x + t.w && t.x < box.x + box.w && box.y < t.y + t.h && t.y < box.y + box.h);
    const update = series.map((s, si) => (s.type !== "scatter" ? {} : { labelLayout: null, data: s.data.map((d) => {
      if (!d.name || (d.label && d.label.show === false)) return d;
      const [x, y] = inst.convertToPixel({ seriesIndex: si }, d.value), w = measure.measureText(d.name).width + 2, h = 13, r = (s.symbolSize || 10) / 2 + 3;
      for (const far of [0, 12, 24, 36, 48]) {
        const spots = [["right", x + r + far, y - h / 2], ["left", x - r - far - w, y - h / 2], ["top", x - w / 2, y - r - far - h], ["bottom", x - w / 2, y + r + far]];
        if (far) spots.push(["right", x + r, y - h / 2 - far, [0, -far]], ["right", x + r, y - h / 2 + far, [0, far]], ["left", x - r - w, y - h / 2 - far, [0, -far]], ["left", x - r - w, y - h / 2 + far, [0, far]]);
        for (const [position, left, top, shift] of spots) {
          const box = { x: left, y: top, w, h };
          if (!free(box)) continue;
          taken.push(box);
          const offset = shift || (!far ? [0, 0] : position === "right" ? [far, 0] : position === "left" ? [-far, 0] : position === "top" ? [0, -far] : [0, far]);
          return { ...d, label: { ...d.label, show: true, position, offset, align: null, verticalAlign: null } };
        }
      }
      return { ...d, label: { ...d.label, show: false } };
    }) }));
    inst.setOption({ series: update });
  }
}

// runs in the page: every text of the card and its charts, and what is wrong with it
function inspect(limits) {
  const problems = [], card = document.getElementById("card");
  let smallest = 99;
  for (const el of card.querySelectorAll("p, span, em")) {
    if (el.closest(".ft-chart")) continue;
    const size = parseFloat(getComputedStyle(el).fontSize);
    const min = el.classList.contains("ph-source") ? limits.source : limits.text;
    if (size < min - 0.05) problems.push(`text of ${size.toFixed(1)}px: ${el.textContent.slice(0, 40)}`);
    if (!el.classList.contains("ph-source")) smallest = Math.min(smallest, size);
    const r = el.getBoundingClientRect();
    if (r.right > limits.width + 0.5 || el.scrollWidth > el.clientWidth + 1) problems.push(`text outside the image: ${el.textContent.slice(0, 40)}`);
  }
  const title = card.querySelector(".ph-title");
  if (title && title.offsetHeight > 2 * 16 * 1.2 + 2) problems.push("title longer than two lines");
  [...card.querySelectorAll(".ft-chart")].forEach((box, k) => {
    const el = box.querySelector("[_echarts_instance_]");
    if (!el) { problems.push(`panel ${k + 1}: not drawn`); return; }
    const inst = window.echarts.getInstanceByDom(el), W = inst.getWidth(), H = inst.getHeight();
    const texts = [];
    for (const item of inst.getZr().storage.getDisplayList(true)) {
      if (item.type !== "tspan" || item.invisible || item.style.opacity === 0 || !String(item.style.text).trim()) continue;
      const size = parseFloat((String(item.style.font).match(/([\d.]+)px/) || [])[1] || item.style.fontSize);
      const r = item.getBoundingRect().clone();
      if (item.transform) r.applyTransform(item.transform);
      const t = { s: String(item.style.text), size, x: r.x, y: r.y, w: r.width, h: r.height, turned: !!item.transform && Math.abs(item.transform[1]) > 0.1 };
      texts.push(t);
      smallest = Math.min(smallest, size);
      if (size < limits.text - 0.05) problems.push(`panel ${k + 1}: text of ${size}px: ${t.s}`);
      if (t.x < -1 || t.y < -2 || t.x + t.w > W + 1 || t.y + t.h > H + 2) problems.push(`panel ${k + 1}: outside the image: ${t.s}`);
    }
    for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
      const a = texts[i], b = texts[j];
      const ox = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
      if (ox > 1 && oy > 2.5) problems.push(`panel ${k + 1}: "${a.s}" overlaps "${b.s}"`);
    }
    if (texts.some((t) => t.turned)) problems.push(`panel ${k + 1}: turned text (${texts.filter((t) => t.turned).length} labels)`);
    const model = inst.getModel();
    const option = inst.getOption();
    for (const dim of ["xAxis", "yAxis"]) {
      model.eachComponent(dim, (axis) => {
        const scale = axis.axis.scale;
        if (axis.get("type") !== "category") {
          const steps = scale.getTicks().length - 1;
          const log = axis.get("type") === "log";
          if (log ? steps < 1 || steps > 7 : steps < 3 || steps > 5) problems.push(`panel ${k + 1}: ${steps} steps on the value axis`);
        } else if (axis.get("type") === "category") {
          const all = option[dim][0].data.length, shown = axis.axis.getViewLabels().length;
          // a run of years or dates may label only some; names may not
          const ordered = option[dim][0].data.every((v) => /\d{4}|^[-+]?\d|^'?\d{2}|^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)/.test(String(v)));
          if (!ordered && all <= 16 && shown < all) problems.push(`panel ${k + 1}: ${all - shown} of ${all} labels hidden`);
        }
      });
    }
  });
  const height = card.getBoundingClientRect().height;
  return { problems: [...new Set(problems)], smallest, height };
}

// the plotted series must be the ones in the chart data, untouched
function checkData(plotted, panels) {
  const problems = [];
  panels.forEach((p, k) => {
    if (!["line", "bar"].includes(p.spec.type)) return;
    for (const s of p.spec.series) {
      const got = (plotted[k] || []).find((g) => g.name === s.name);
      if (!got || JSON.stringify(got.data) !== JSON.stringify(s.data)) problems.push(`panel ${k + 1}: data of ${s.name} differs`);
    }
  });
  return problems;
}

const server = http.createServer((req, res) => {
  const url = decodeURIComponent(req.url.split("?")[0]);
  const send = (type, body) => { res.writeHead(200, { "Content-Type": type }); res.end(body); };
  if (url.startsWith("/__phone/page/")) return send("text/html; charset=utf-8", pageFor(url.split("/").pop()));
  if (url.startsWith("/__phone/data/")) {
    const charts = {}, id = url.split("/").pop().replace(/\.json$/, "");
    panelsOf(id).forEach((p, i) => {
      const { title, subtitle, source, note, label, height, ...spec } = p.spec;
      // notes, titles and sources are the card's; the panel holds only the plot
      // small bar charts are cards on the site: in an image they stay bars
      charts[`${id}__${i}`] = { ...spec, label, cards: false };
    });
    return send("application/json", JSON.stringify({ charts }));
  }
  const file = path.join(site, url);
  if (!file.startsWith(site + path.sep)) { res.writeHead(403); return res.end(); }
  fs.readFile(file, (err, body) => {
    if (err) { res.writeHead(404); return res.end(); }
    send(types[path.extname(file)] || "application/octet-stream", body);
  });
});

(async () => {
  fs.mkdirSync(out, { recursive: true });
  let ids = only;
  if (!ids.length) {
    const manifest = JSON.parse(fs.readFileSync(path.join(site, "assets/images/medium/manifest.json"), "utf8"));
    ids = [...new Set(manifest.flatMap((m) => [...m.charts.map((c) => c.id), ...m.grids.map((g) => `${g}-grid`)]))];
  }
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${server.address().port}`;
  let browser, context;
  // (re)starts Chrome: on a small machine it can go down halfway
  const start = async () => {
    if (browser && browser.isConnected()) return;
    browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ["--no-sandbox", "--disable-dev-shm-usage"] });
    context = await browser.newContext({ viewport: { width: WIDTH, height: 2400 }, deviceScaleFactor: 6, colorScheme: "light" });
  };
  const wordy = new Set();
  const report = [], cache = caching ? new Cache("medium-phone") : null;
  const version = hash(fileText(path.join(site, "assets/js/ft-charts.js")), fs.readFileSync(__filename), fs.readFileSync(shortFile));
  for (const id of ids) {
    let page, key;
    const file = path.join(out, `${id}.png`);
    if (cache) {
      key = hash(version, id, JSON.stringify(specOf(id) || null), JSON.stringify(words[id] || null));
      if (cache.get(key, out, [`${id}.png`])) continue;
      fs.rmSync(file, { force: true });
    }
    try {
      await start();
      const panels = panelsOf(id);
      if (panels.some((p) => !p.drawn)) throw new Error("has cards or a table: " + panels.map((p) => p.spec.type).join(", "));
      if (panels.some((p) => !(words[id] || {}).subtitle && short(p.spec.subtitle).length > 110) || (!(words[id] || {}).subtitle && short((specOf(id) || {}).subtitle).length > 110)) wordy.add(id);
      page = await context.newPage();
      const errors = [];
      page.on("pageerror", (e) => errors.push(e.message));
      await page.goto(`${base}/__phone/page/${id}`, { waitUntil: "load" });
      await page.waitForFunction((n) => document.querySelectorAll("#card [_echarts_instance_] canvas").length >= n, panels.length, { timeout: 20000 });
      // share the height that is left between the panels
      const fit = (max) => page.evaluate(async ({ max, flip }) => {
        await document.fonts.ready;
        // a title that needs a third line is set a little smaller
        const title = document.querySelector(".ph-title");
        for (const size of [15, 14]) if (title && title.offsetHeight > 2 * 16 * 1.2 + 2) title.style.fontSize = size + "px";
        const card = document.getElementById("card"), boxes = [...card.querySelectorAll(".ft-chart__canvas")];
        const rest = card.getBoundingClientRect().height - boxes.reduce((a, b) => a + b.offsetHeight, 0);
        const share = Math.floor(Math.max(flip ? 200 : 165, Math.min(250, (max - rest) / boxes.length)));
        for (const b of boxes) {
          // horizontal bars take the room their rows need
          const each = Math.max(share, b.ftFlip || 0, b.ftMin || 0);
          b.style.height = each + "px";
          const inst = window.echarts.getInstanceByDom(b);
          inst.resize();
          for (const dim of ["xAxis", "yAxis"]) inst.getModel().eachComponent(dim, (axis) => {
            const type = axis.get("type"), steps = () => inst.getModel().getComponent(dim, axis.componentIndex).axis.scale.getTicks().length - 1;
            // a log axis steps in powers of ten: left as it is
            if (type === "category" || type === "log") return;
            if (type !== "log") for (const splitNumber of [2, 4, 5]) if (steps() < 3 || steps() > 5) inst.setOption({ [dim]: { splitNumber } });
            const scale = () => inst.getModel().getComponent(dim, axis.componentIndex).axis.scale;
            if (steps() >= 3 && steps() <= 5) return;
            const [low, high] = scale().getExtent();
            const unit = Math.pow(10, Math.floor(Math.log10((high - low) / 4)));
            for (const nice of [1, 2, 2.5, 5, 10, 20]) {
              const step = nice * unit, min = Math.floor(low / step + 1e-9) * step, max = Math.ceil(high / step - 1e-9) * step, n = Math.round((max - min) / step);
              if (n >= 3 && n <= 5) { inst.setOption({ [dim]: { min, max, interval: step } }); return; }
            }
          });
        }
      }, { max, flip: !!(words[id] || {}).flip });
      const limit = MAX_HEIGHT[panels.length] || panels.length * 700 / 3;
      await fit(limit);
      await page.waitForTimeout(200);
      // anything that still crosses an edge gets the room it needs
      for (let round = 0; round < 2; round++) {
        await page.evaluate(() => {
          for (const b of document.querySelectorAll(".ft-chart__canvas")) {
            const inst = window.echarts.getInstanceByDom(b);
            if (!inst || !inst.getOption().grid) continue;
            let left = 0, right = 0;
            for (const item of inst.getZr().storage.getDisplayList(true)) {
              if (item.type !== "tspan" || item.invisible) continue;
              const r = item.getBoundingRect().clone();
              if (item.transform) r.applyTransform(item.transform);
              // a point far off a log scale has no place
              if (!Number.isFinite(r.x + r.width)) continue;
              left = Math.max(left, -r.x);
              right = Math.max(right, r.x + r.width - inst.getWidth());
            }
            if (left <= 1 && right <= 1) continue;
            const grid = inst.getOption().grid[0];
            inst.setOption({ grid: { left: parseFloat(grid.left) + (left > 1 ? Math.ceil(left) + 2 : 0), right: parseFloat(grid.right) + (right > 1 ? Math.ceil(right) + 2 : 0) } });
          }
        });
        await page.waitForTimeout(80);
      }
      await page.evaluate(placeNames);
      const result = await page.evaluate(inspect, { text: MIN_TEXT, source: MIN_SOURCE, line: MIN_LINE, width: WIDTH });
      const plotted = await page.evaluate(() => [...document.querySelectorAll("#card [_echarts_instance_]")].map((el) =>
        window.echarts.getInstanceByDom(el).getOption().series.map((s) => ({ name: s.name, data: s.data.map((d) => (d && typeof d === "object" && "value" in d ? d.value : d)) }))));
      result.problems.push(...checkData(plotted, panels), ...errors);
      const long = await page.evaluate(() => [...document.querySelectorAll(".ft-chart__canvas")].some((b) => b.ftFlip || b.ftMin));
      // a little over the height limit is still readable: far over is a failure
      if (!long && panels.length <= 2 && result.height > MAX_HEIGHT[panels.length] * 1.6) result.problems.push(`${Math.round(result.height * 3)} px high, more than ${Math.round(MAX_HEIGHT[panels.length] * 3)}`);
      await (await page.$("#card")).screenshot({ path: file, timeout: 120000 });
      if (cache && result.problems.length) fs.rmSync(file);
      else if (cache) cache.put(key, out, [`${id}.png`]);
      report.push({ id, over: panels.length <= 2 && result.height > MAX_HEIGHT[panels.length] + 1, panels: panels.length, height: Math.round(result.height * 3), smallest: Math.round(result.smallest * 30) / 10, bytes: fs.existsSync(file) ? fs.statSync(file).size : 0, problems: result.problems });
    } catch (e) {
      report.push({ id, problems: [e.message.split("\n")[0]] });
    } finally {
      if (page) await page.close().catch(() => {});
    }
    fs.writeFileSync(path.join(out, "report.json"), JSON.stringify(report, null, 1));
  }
  if (cache && !only.length) cache.prune();
  if (browser) await browser.close();
  server.close();
  fs.writeFileSync(path.join(out, "report.json"), JSON.stringify(report, null, 1));
  if (wordy.size) console.log(`Phone images: ${wordy.size} charts with subtitles longer than two lines, without a short version in phone-subtitles.json: ${[...wordy].slice(0, 8).join(", ")}`);
  const bad = report.filter((r) => r.problems.length);
  for (const r of bad) console.error(`Phone images: ${r.id}: ${r.problems.slice(0, 6).join("; ")}${r.problems.length > 6 ? ` (+${r.problems.length - 6})` : ""}`);
  console.log(`Phone images: ${report.length - bad.length} fine, ${bad.length} with problems`);
  if (cache) console.log(`Phone images: ${cache.hits} from the cache`);
  // in the nightly job a chart with a problem is not a failed run: it gets the old layout
  process.exit(bad.length && !cache ? 1 : 0);
})();
