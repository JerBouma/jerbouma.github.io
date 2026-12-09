// Renders the chart images of the Medium versions (_plugins/medium_versions.rb,
// shown on /m7r4) from the built site: every chart listed in
// _site/assets/images/medium/manifest.json becomes
// _site/assets/images/medium/<chart id>.png in the light theme, a chart with
// tabs one image with every tab two to a row (<id>-tabs.png), and a dashboard of charts one
// image (<first chart id>-grid.png). Runs in the deploy workflow after the
// Jekyll build, like build-share-images.js; a failure only leaves images out.
const fs = require("fs");
const path = require("path");
const http = require("http");
const { chromium } = require("playwright");
const { Cache, hash, fileText } = require("./deploy-cache");

const site = path.resolve(__dirname, "..", "_site");
const out = path.join(site, "assets/images/medium");
const items = JSON.parse(fs.readFileSync(path.join(out, "manifest.json"), "utf8"));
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
        job.key = data && hash(version, "grid", job.grid, data);
      } else {
        const { id, tabs } = job.chart;
        job.names = tabs ? [`${id}-tabs.png`] : [`${id}.png`];
        job.key = specs[id] && hash(version, "chart", id, tabs || 0, JSON.stringify(specs[id]));
      }
    }
    for (const job of jobs) {
      if (job.key && cache.get(job.key, out, job.names)) continue;
      for (let attempt = 1; attempt <= 2; attempt++) {
        let p;
        try {
          await start();
          p = await (job.grid ? wide : ctx).newPage();
          await p.goto(base + job.page, { waitUntil: "load" });
          if (job.grid) {
            await p.addStyleTag({ content: HIDE + " .mcp-show__grid .mcp-show__cell--wide { grid-column: auto !important; }" });
            const grid = await p.$(`.mcp-show__grid:has(.ft-chart[data-chart="${job.grid}"])`);
            if (!grid) throw new Error(`no dashboard with ${job.grid}`);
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
              // every tab in one image, as small multiples: each tab drawn at half
              // width, then laid out two to a row under the chart's own title
              await el.evaluate((e) => { e.style.width = "560px"; e.style.maxWidth = "560px"; });
              await settle(p);
              const buttons = await el.$$(".ft-chart__tab");
              const panels = [];
              for (let i = 0; i < tabs; i++) {
                if (buttons[i]) { await buttons[i].click(); await settle(p); }
                const canvas = (await el.$(".ft-chart__canvas")) || el;
                const label = buttons[i] ? (await buttons[i].innerText()).trim() : "";
                panels.push({ label, src: "data:image/png;base64," + (await canvas.screenshot()).toString("base64") });
              }
              const meta = await el.evaluate((e) => {
                const t = (s) => (e.querySelector(s) || {}).innerText || "";
                return { title: t(".ft-chart__title"), subtitle: t(".ft-chart__subtitle"), source: t(".ft-chart__source"),
                  font: getComputedStyle(e).fontFamily };
              });
              const esc = (x) => String(x).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
              const cells = panels.map((q, i) => `<figure class="${tabs % 2 && i === tabs - 1 ? "wide" : ""}"><figcaption>${esc(q.label)}</figcaption><img src="${q.src}"></figure>`).join("");
              const sheet = await ctx.newPage();
              await sheet.setContent(`<html><body style="margin:0;background:#fff"><div id="m" style="width:1140px;padding:24px 28px;box-sizing:border-box;font-family:${esc(meta.font)};color:#1f2937">
                <style>#m .g{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px}#m figure{margin:0}#m figure.wide{grid-column:1/-1;justify-self:center;width:calc(50% - 12px)}
                #m figcaption{font-size:17px;font-weight:600;margin:0 0 6px}#m img{width:100%;display:block}</style>
                <div style="font-size:24px;font-weight:700">${esc(meta.title)}</div>
                ${meta.subtitle ? `<div style="font-size:16px;color:#6b7280;margin-top:4px">${esc(meta.subtitle)}</div>` : ""}
                <div class="g" style="margin-top:18px">${cells}</div>
                ${meta.source ? `<div style="font-size:14px;color:#6b7280;margin-top:14px">${esc(meta.source)}</div>` : ""}</div></body></html>`, { waitUntil: "load" });
              await (await sheet.$("#m")).screenshot({ path: path.join(out, `${id}-tabs.png`) });
              await sheet.close();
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
    cache.prune();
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
      /<figure><img src="[^"]*\/assets\/images\/medium\/([^"]+\.png)" alt="([^"]*)"[^>]*><\/figure>/g,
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
