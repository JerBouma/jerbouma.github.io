// Renders the chart images of the Medium versions that build-phone-images.js left (_plugins/medium_versions.rb,
// shown on /m7r4) from the built site: every chart listed in
// _site/assets/images/medium/manifest.json becomes
// _site/assets/images/medium/<chart id>.png in the light theme. A chart with tabs
// is one image without the tab buttons: its tabs become panels, two side by side,
// an odd last one full width. A tab with cards takes a full row. A dashboard of charts is one
// image (<first chart id>-grid.png). Runs on the website machine
// (.claude/automation/medium-images.sh), which keeps the images on the
// medium-images branch; the deploy copies them in and runs this script with
// --finalize-only. A failure only leaves images out.
const fs = require("fs");
const path = require("path");
const http = require("http");
const { chromium } = require("playwright");
const { Cache, hash, fileText } = require("./deploy-cache");

const site = path.resolve(__dirname, "..", "_site");
const out = path.join(site, "assets/images/medium");
// --finalize-only (the deploy): draw nothing, only turn the charts without an image into a link to the original
const finalizeOnly = process.argv.includes("--finalize-only");
const items = finalizeOnly ? [] : JSON.parse(fs.readFileSync(path.join(out, "manifest.json"), "utf8"));
const types = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".json": "application/json",
  ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2", ".woff": "font/woff" };

// a small static server for _site: the charts fetch their data, which file:// blocks
const server = http.createServer((req, res) => {
  let file = path.join(site, decodeURIComponent(req.url.split("?")[0]));
  if (!file.startsWith(site)) { res.writeHead(403); return res.end(); }
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
  if (!fs.existsSync(file) && fs.existsSync(file + ".html")) file += ".html";
  fs.readFile(file, (err, data) => {
    if (err) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { "Content-Type": types[path.extname(file)] || "application/octet-stream" });
    res.end(data);
  });
});

// the chart only: no buttons over it, no menu bar, no slider handles in focus
const HIDE = ".ft-chart-actions, .masthead, .back-to-top, .progress-bar, .ft-chart-panel { display: none !important; }";

async function settle(page) {
  await page.mouse.move(0, 0);
  await page.waitForTimeout(1200);
}

// The canvas of the tab that is shown, or null when it shows cards or a table. Tabs of
// different kinds each have their own canvas, so the first one may be a hidden tab's.
async function shownCanvas(el) {
  for (const canvas of await el.$$(".ft-chart__canvas")) if (await canvas.isVisible()) return canvas;
  return null;
}

// All tabs of a chart in one image without tab buttons. Each tab is drawn at the
// size of its panel (half the width, or the full width for an odd last one), then
// the panels are laid out under the chart's title with the source line below.
async function composeTabs(p, el, id, tabs, context) {
  const full = 1000, half = 488;
  const shots = [];
  const buttons = await el.$$(".ft-chart__tab");
  // cards are low and wide: beside a chart they leave half the image empty, so they get a
  // row of their own, and an odd number of the other panels ends with a full-width one
  const cards = [];
  for (let i = 0; i < tabs; i++) {
    if (buttons[i]) await buttons[i].evaluate((b) => b.click());
    await settle(p);
    cards.push(!(await shownCanvas(el)));
  }
  const charts = cards.map((c, i) => (c ? -1 : i)).filter((i) => i >= 0);
  const oddOne = charts.length % 2 === 1 ? charts[charts.length - 1] : -1;
  for (let i = 0; i < tabs; i++) {
    const wide = cards[i] || i === oddOne;
    await el.evaluate((e, w) => { e.style.width = w + "px"; e.style.maxWidth = "none"; }, wide ? full : half);
    if (buttons[i]) await buttons[i].evaluate((b) => b.click());
    await settle(p);
    const info = await el.evaluate((e, i) => ({
      label: (e.querySelectorAll(".ft-chart__tab")[i] || {}).textContent || "",
      subtitle: (e.querySelector(".ft-chart__subtitle") || {}).textContent || "",
    }), i);
    // a tab without a canvas (cards, a table) is shot as the chart without its head, subtitle and source
    let target = await shownCanvas(el);
    let hidden = [];
    if (!target) {
      hidden = await el.$$(".ft-chart__head, .ft-chart__subtitle, .ft-chart__source, .ft-chart__title");
      for (const h of hidden) await h.evaluate((n) => { n.dataset.was = n.style.display; n.style.display = "none"; });
      await settle(p);
      // the cards themselves, without the chart's frame around them
      target = el;
      for (const grid of await el.$$(".ft-cards, .ft-kpis, .ft-compare, .ft-dupont")) if (await grid.isVisible()) { target = grid; break; }
    }
    // a clip of the page, not the element's own screenshot, which waits for the element to be stable and timed out
    const at = await target.boundingBox();
    const scroll = await p.evaluate(() => ({ x: window.scrollX, y: window.scrollY }));
    const box = at && { x: at.x + scroll.x, y: at.y + scroll.y, width: at.width, height: at.height };
    if (!box || box.width < 10 || box.height < 10) throw new Error("tab " + i + " has no visible area");
    const buf = await p.screenshot({ clip: box, fullPage: true, timeout: 120000 });
    for (const h of hidden) await h.evaluate((n) => { n.style.display = n.dataset.was || ""; });
    shots.push({ ...info, wide, src: "data:image/png;base64," + buf.toString("base64") });
  }
  const meta = await el.evaluate((e) => ({
    title: (e.querySelector(".ft-chart__title") || {}).textContent || "",
    source: (e.querySelector(".ft-chart__source") || {}).textContent || "",
  }));
  // the panels are laid out on a blank page: the article column would clip a wider image
  // a subtitle that is the same for every tab goes under the title, once
  const same = shots.every((s) => s.subtitle === shots[0].subtitle);
  const q = await context.newPage();
  try {
    const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");
    const panels = shots.map((s) => `<div class="p${s.wide ? " w" : ""}"><p class="c">${esc(s.label)}</p>${!same && s.subtitle ? `<p class="s">${esc(s.subtitle)}</p>` : ""}<img src="${s.src}"></div>`).join("");
    await q.setContent(`<!doctype html><meta charset="utf-8"><style>
      body{margin:0;background:#fff;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#0f172a}
      #card{width:${full}px;box-sizing:border-box;padding:22px 24px 16px;background:#fff;border:1px solid #e2e8f0;border-radius:14px}
      h1{margin:0 0 6px;font-size:20px;font-weight:700}
      .top{margin:0 0 12px}
      .g{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:dense;gap:18px 24px}
      .w{grid-column:1/-1}
      .c{margin:0;font-weight:600;font-size:15px;color:#334155}
      .s{margin:2px 0 6px;font-size:13px;color:#64748b}
      img{width:100%;display:block}
      .src{margin:12px 0 0;font-size:12px;color:#64748b}
    </style><div id="card"><h1>${esc(meta.title)}</h1>${same && shots[0].subtitle ? `<p class="s top">${esc(shots[0].subtitle)}</p>` : ""}<div class="g">${panels}</div>${meta.source ? `<p class="src">${esc(meta.source)}</p>` : ""}</div>`);
    await q.waitForTimeout(400);
    await (await q.$("#card")).screenshot({ path: path.join(out, `${id}.png`), timeout: 120000 });
  } finally {
    await q.close().catch(() => {});
  }
}

(async () => {
  let saved = 0, failed = 0;
  const cache = new Cache("medium");
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${server.address().port}`;
  let browser, ctx, wide;
  // (re)starts Chrome: on a small machine it can go down halfway, and the
  // remaining charts then get a new one
  async function start() {
    if (browser && browser.isConnected()) return;
    if (browser) await browser.close().catch(() => {});
    browser = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ["--no-sandbox", "--disable-dev-shm-usage"] });
    ctx = await browser.newContext({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 1.5, colorScheme: "light" });
    await ctx.addInitScript(() => { try { localStorage.setItem("theme", "light"); } catch (e) {} });
    // dashboards at desktop width, every chart half width so they sit side by side
    wide = await browser.newContext({ viewport: { width: 1440, height: 2400 }, deviceScaleFactor: 1.5, colorScheme: "light" });
    await wide.addInitScript(() => { try { localStorage.setItem("theme", "light"); } catch (e) {} });
  }
  try {
    // one job per chart or dashboard, each in a fresh tab and tried twice: a long
    // article with many charts can crash a tab that draws them all
    const jobs = [];
    for (const item of items) {
      for (const chart of item.charts) jobs.push({ page: item.page, chart });
      for (const id of item.grids) jobs.push({ page: item.page, grid: id });
    }
    // an image is drawn again only when its chart data, the chart renderer or
    // this script changed: one chart is keyed on its own spec, a dashboard on
    // the chart data of its whole page
    const version = hash(fileText(path.join(site, "assets/js/ft-charts.js")), fs.readFileSync(__filename));
    // a dashboard is also redrawn when its layout changes (bump GRID_LAYOUT), without redrawing every single chart
    const GRID_LAYOUT = 2;
    const specs = JSON.parse(fileText(path.join(site, "assets/data/article-charts.json")) || "{}").charts || {};
    const pageData = (page) => {
      const html = fileText(path.join(site, page));
      const src = (html.match(/data-src="([^"]+\.json)/) || [])[1];
      return src ? fileText(path.join(site, src)) : "";
    };
    for (const job of jobs) {
      if (job.grid) {
        job.names = [`${job.grid}-grid.png`];
        const data = pageData(job.page);
        job.key = data && hash(fileText(path.join(site, "assets/js/ft-charts.js")), "grid", GRID_LAYOUT, job.grid, data);
      } else {
        const { id, tabs } = job.chart;
        job.names = [`${id}.png`];
        job.key = specs[id] && hash(version, "chart", id, tabs || 0, JSON.stringify(specs[id]));
      }
    }
    for (const job of jobs) {
      // already drawn in the phone layout (build-phone-images.js)
      if (job.names.every((n) => fs.existsSync(path.join(out, n)))) continue;
      if (job.key && cache.get(job.key, out, job.names)) continue;
      for (let attempt = 1; attempt <= 2; attempt++) {
        let p;
        try {
          await start();
          p = await (job.grid || job.chart.tabs ? wide : ctx).newPage();
          await p.goto(base + job.page, { waitUntil: "load" });
          if (job.grid) {
            await p.addStyleTag({ content: HIDE + " .mcp-show__grid .mcp-show__cell--wide { grid-column: auto !important; }" });
            const grid = await p.$(`.mcp-show__grid:has(.ft-chart[data-chart="${job.grid}"])`);
            if (!grid) throw new Error(`no dashboard with ${job.grid}`);
            // two columns; with an odd number of charts the last one runs the full width
            await grid.evaluate((g) => {
              const cells = [...g.querySelectorAll(":scope > .mcp-show__cell")].filter((c) => getComputedStyle(c).display !== "none");
              if (cells.length % 2) cells[cells.length - 1].style.gridColumn = "1 / -1";
            });
            await grid.scrollIntoViewIfNeeded();
            await p.waitForTimeout(2500);
            await p.mouse.move(0, 0);
            await grid.screenshot({ path: path.join(out, `${job.grid}-grid.png`) });
            saved++;
          } else {
            const { id, tabs } = job.chart;
            await p.addStyleTag({ content: HIDE });
            const el = await p.$(`.ft-chart[data-chart="${id}"]`);
            if (!el) throw new Error(`no chart ${id}`);
            await el.scrollIntoViewIfNeeded();
            await p.waitForFunction((e) => !!e.querySelector("canvas"), el, { timeout: 15000 }).catch(() => {});
            await settle(p);
            if (!tabs) {
              await el.screenshot({ path: path.join(out, `${id}.png`) });
              saved++;
            } else {
              await composeTabs(p, el, id, tabs, wide);
              saved++;
            }
          }
          if (job.key) cache.put(job.key, out, job.names);
          break;
        } catch (e) {
          if (attempt === 2) {
            failed++;
            console.error(`Medium images: ${job.page} ${job.grid || job.chart.id}: ${e.message.split("\n")[0]}`);
          }
        } finally {
          if (p) await p.close().catch(() => {});
        }
      }
    }
    if (!finalizeOnly) cache.prune();
  } catch (e) {
    console.error("Medium images: rendering failed:", e.message);
  } finally {
    if (browser) await browser.close();
    server.close();
  }
  // a chart without an image becomes a line that points to the original, so
  // the story never shows a broken image
  const pageFile = ["m7r4.html", "m7r4/index.html"].map((f) => path.join(site, f)).find((f) => fs.existsSync(f) && fs.statSync(f).size > 2000);
  if (pageFile) {
    let missing = 0;
    const html = fs.readFileSync(pageFile, "utf8").replace(
      /<figure><img src="[^"]*\/assets\/images\/medium\/([^"?]+\.png)(?:\?[^"]*)?" alt="([^"]*)"[^>]*><\/figure>/g,
      (m, file, alt) => {
        if (fs.existsSync(path.join(out, file))) return m;
        missing++;
        return `<p><em>${alt}: see the interactive chart in the original article.</em></p>`;
      });
    fs.writeFileSync(pageFile, html);
    if (missing) console.log(`Medium images: ${missing} chart(s) without an image point to the original`);
  }
  console.log(`Medium images: ${saved} rendered, ${cache.hits} from the cache, ${failed} failed`);
})();
