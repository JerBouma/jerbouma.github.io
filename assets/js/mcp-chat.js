/*
 * The playground on /playground (?server=ft or fd picks the server it starts
 * with; the MCP pages of the two projects link to it with their own).
 *
 * It replays real answers of the Finance Toolkit and Finance Database MCP servers; nothing
 * is generated in the browser. Every answer first explains what it measures or filters
 * (the definition and formula of a metric, or the filters of a search), then shows the
 * result. There are three kinds of prepared answer:
 *
 * - featured conversations (_data/mcp_chat.yml, rendered into the page by
 *   _includes/mcp-chat.html): several tool calls, charts and a written conclusion; the
 *   metrics they use are explained from their documentation pages;
 * - every Finance Toolkit method with an MCP question in the documentation
 *   (/assets/data/mcp-chat-index.json, _plugins/mcp_chat_index.rb): the answer is read
 *   from the method's page, with its explanation, formula and the example's result;
 * - Finance Database questions run through the server's own tools
 *   (/assets/data/mcp-chat-fd.json, _scripts/mcp_chat_fd.py): a chart of all matches and
 *   the result table.
 * - the question of every article with its charts and their code
 *   (/assets/data/playground-articles.json, _plugins/playground_articles.rb).
 *
 * The conversations that use both servers are woven into either server's list.
 *
 * Next to the tool calls of an answer stands the same in Python: a script per featured
 * conversation (_includes/playground-python), the example of the method's page, or the code
 * saved with a Finance Database question.
 *
 * A typed question is matched to the nearest prepared question by the words they share,
 * each word weighted by how rare it is among all questions.
 */
(function () {
  var root = document.getElementById('mcp-chat');
  if (!root) return;

  var SERVERS = {
    ft: { name: 'Finance Toolkit', icon: 'fa-calculator', hello: 'What should we calculate?' },
    fd: { name: 'Finance Database', icon: 'fa-database', hello: 'What should we look up?' }
  };
  var FD_TOPICS = { equities: 'Companies', search_instruments: 'Tickers and ISINs', etfs: 'ETFs', indices: 'Indices',
    currencies: 'Currencies', cryptos: 'Cryptocurrencies', show_options: 'Categories', search_categories: 'Categories' };
  var MODULE_ICONS = { Toolkit: 'fa-table', Discovery: 'fa-compass', Ratios: 'fa-percent', Models: 'fa-diagram-project',
    Options: 'fa-chart-gantt', Technicals: 'fa-chart-line', 'Fixed Income': 'fa-file-invoice-dollar', Risk: 'fa-shield-halved',
    Performance: 'fa-trophy', Econometrics: 'fa-square-root-variable', Economics: 'fa-earth-europe', ETF: 'fa-layer-group',
    'Portfolio Optimization': 'fa-chart-pie', Portfolio: 'fa-briefcase', Companies: 'fa-building', 'Tickers and ISINs': 'fa-fingerprint',
    ETFs: 'fa-layer-group', Indices: 'fa-chart-area', Currencies: 'fa-money-bill-transfer', Cryptocurrencies: 'fa-bitcoin-sign',
    Categories: 'fa-list-ul' };
  // the Finance Toolkit's modules under names a newcomer understands, in the order of the sidebar
  var TOPIC_NAMES = { Ratios: 'Financial ratios', Models: 'Valuation and models', Toolkit: 'Company data',
    Performance: 'Performance', Risk: 'Risk', Technicals: 'Technical indicators', Options: 'Options',
    'Fixed Income': 'Bonds and rates', Economics: 'Economy', ETF: 'ETF holdings', 'Portfolio Optimization': 'Portfolios',
    Portfolio: 'Portfolios', Discovery: 'Market movers', Econometrics: 'Statistics' };
  var TOPIC_ORDER = ['Financial ratios', 'Valuation and models', 'Company data', 'Performance', 'Risk',
    'Technical indicators', 'Options', 'Bonds and rates', 'Economy', 'ETF holdings', 'Portfolios', 'Market movers', 'Statistics',
    'Companies', 'Tickers and ISINs', 'ETFs', 'Indices', 'Currencies', 'Cryptocurrencies', 'Categories'];
  // the article series, in the sidebar's own list
  var SERIES = { history: ['Economic history', 'fa-landmark'], company: ['Company history', 'fa-building'],
    ideas: ['Tested on data', 'fa-flask'], howto: ['How-to guides', 'fa-list-check'] };
  var ANSWER = 0.34;   // the lowest score that counts as the same question
  var SUGGEST = 0.12;  // the lowest score shown while typing
  var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var $ = function (sel, el) { return (el || root).querySelector(sel); };
  var thread = $('.mcpc-thread');
  var scroller = $('.mcpc-scroll');
  var input = $('#mcpc-input');
  var send = $('.mcpc-send');
  var form = $('.mcpc-composer');
  var matchBox = $('.mcpc-matches');
  var server = (location.search.match(/[?&]server=(ft|fd)\b/) || [])[1] || root.getAttribute('data-server') || 'ft';
  // a link that already names a server (the Finance Toolkit and Finance Database MCP pages, the
  // documentation) goes straight to its examples, without the introduction; read before the
  // page writes the server into its own address
  if (!SERVERS[server]) server = 'ft';
  var busy = false;
  var jump = $('.mcpc-jump');
  // an older version kept a list of recent chats here
  try { localStorage.removeItem('mcpc-recent'); } catch (e) {}
  var topic = null;
  var fdAsof = '';

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function plain(html) { return el('div', null, html).textContent; }
  // Every answer is one run. Starting another (a new chat, another question, the stop
  // button) ends the current run at once: its waits reject with CANCEL and it stops writing.
  var runId = 0, instant = false;
  var CANCEL = { cancelled: true };
  function wait(ms) {
    var id = runId;
    return new Promise(function (r, j) { setTimeout(function () { if (id === runId) r(); else j(CANCEL); }, calm || instant ? 0 : ms); });
  }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  // ---- the questions ------------------------------------------------------------
  // every prepared question as {id, kind, server, q, title, icon, topic, words, ...}
  var items = [];
  JSON.parse(root.querySelector('.mcpc-data').textContent).forEach(function (c) {
    items.push({ id: c.id, kind: 'featured', server: c.server, q: plain(c.question), title: c.title, icon: c.icon, conv: c,
      text: [c.question, c.title, c.keywords].concat(c.tools.map(function (t) { return t.detail; })).join(' ') });
  });
  // the conversations that combine the two servers belong to either
  function inPool(it) { return it.server === server || it.server === 'both'; }
  function pool() { return items.filter(inPool); }
  // the picked server's own conversations first, then those that combine both
  function featured() {
    var f = pool().filter(function (it) { return it.kind === 'featured'; });
    var own = function (it) { return it.server === server ? 0 : 1; };
    return f.map(function (it, i) { return [own(it), i, it]; }).sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; })
      .map(function (x) { return x[2]; });
  }

  // ---- matching -----------------------------------------------------------------
  var STOP = ('a an the and or of in on at to for from by with about into over than then this that these those it its is are was were be been ' +
    'do does did can could would should will shall may might must i me my we our you your they their them he she what which who whom ' +
    'how why when where there here please show tell give get find look let lets want like know just also some any all more most much ' +
    'many very really one two vs versus up down out if so as good compute calculate calculated explain mean cause caused happen happened').split(' ');
  var stop = {};
  STOP.forEach(function (w) { stop[w] = true; });
  var SYN = { holland: 'netherlands', dutch: 'netherlands', chip: 'semiconductor', chipmaker: 'semiconductor',
    stock: 'company', share: 'company', firm: 'company', fed: 'federal', profitable: 'profitability', profit: 'profitability',
    diversifier: 'diversify', diversification: 'diversify', listed: 'listing', traded: 'listing', trading: 'listing',
    ticker: 'symbol', gld: 'gold', btcusd: 'bitcoin', btc: 'bitcoin', pe: 'earning', crypto: 'cryptocurrency', coin: 'cryptocurrency', forex: 'currency', fx: 'currency',
    japanese: 'japan', german: 'germany', french: 'france', swiss: 'switzerland', danish: 'denmark', norwegian: 'norway',
    spanish: 'spain', italian: 'italy', chinese: 'china', indian: 'india', canadian: 'canada', australian: 'australia',
    british: 'kingdom', uk: 'kingdom', korean: 'korea', european: 'europe', american: 'united', usa: 'united', us: 'united',
    semiconductors: 'semiconductor', chipmakers: 'semiconductor', chips: 'semiconductor' };

  function stem(w) {
    if (/^\d/.test(w)) return w;
    if (w.length > 4 && /ies$/.test(w)) return w.slice(0, -3) + 'y';
    if (w.length > 3 && /s$/.test(w) && !/ss$/.test(w)) return w.slice(0, -1);
    return w;
  }
  function tokens(text) {
    return String(text).toLowerCase().replace(/&amp;/g, ' ').replace(/[&_]/g, ' ').replace(/['’]/g, '')
      .replace(/[^a-z0-9.À-ɏ]+/g, ' ').normalize('NFD').replace(/[̀-ͯ]/g, '').split(' ')
      .map(function (w) { return w.replace(/^\.+|\.+$/g, ''); })
      .filter(function (w) { return w && !stop[w] && (w.length > 1 || /\d/.test(w)); })
      .map(function (w) { w = stem(w); return SYN[w] || w; });
  }

  var df = {};
  function prepare(it) {
    var set = {};
    tokens(it.text).forEach(function (t) { set[t] = true; });
    it.set = set;
    it.qwords = uniq(tokens(it.q));
    // the summary of an article mentions much that the article doesn't answer
    it.main = it.kind === 'article' ? uniq(tokens(it.q + ' ' + it.title)) : null;
    // the names a metric is asked by: its title, the abbreviation in it and what else it is called,
    // each without the words that say little ("inflation" asks for the Inflation Rate)
    it.names = it.kind !== 'docs' ? [] : [it.title.replace(/\([A-Z][a-z]?[A-Z][^) ]*\)/g, ' ')].concat(it.title.match(/\([A-Z][a-z]?[A-Z][^) ]*\)/g) || [], (it.doc.k || '').split(','))
      .map(function (n, i, list) { var all = uniq(tokens(n)), core = all.filter(function (t) { return !/^(ratio|rate|index|model|indicator|analysis)$/.test(t); }); core = core.length ? core : all; core.own = i <= list.length - (it.doc.k || '').split(',').length - 1; return core; })
      .filter(function (n) { return n.length; });
    it.words = Object.keys(set);
    it.words.forEach(function (t) { df[t] = (df[t] || 0) + 1; });
  }
  items.forEach(prepare);
  // a word no question contains counts as much as the rarest word there is: "weather in Paris"
  // shares only Paris with a question about French companies, which is not enough
  function idf(t) { return Math.log(1 + items.length / (df[t] || 1)); }

  function uniq(a) { return a.filter(function (x, i) { return a.indexOf(x) === i; }); }
  // the same word with another ending (valuation, valuations, valued), not a longer word (goodwill for good)
  function near(a, b) { return a.length >= 5 && b.length >= 5 && Math.abs(a.length - b.length) <= 3 && (a.indexOf(b) === 0 || b.indexOf(a) === 0); }
  function score(q, it) {
    var total = 0, hit = 0, hits = 0, seen = {};
    q.forEach(function (t) {
      var w = idf(t);
      total += w;
      if (it.set[t]) { hit += it.main && it.main.indexOf(t) < 0 ? w / 2 : w; hits++; seen[t] = true; return; }
      var x = it.words.filter(function (x) { return near(t, x); })[0];
      if (x) { hit += 0.8 * w; hits++; seen[x] = true; }
    });
    var s = total ? hit / total : 0;
    // a short question that the query covers beats a long one that also mentions it
    var qt = 0, qh = 0;
    it.qwords.forEach(function (t) { var w = idf(t); qt += w; if (seen[t]) qh += w; });
    if (qt) s = 0.85 * s + 0.15 * (qh / qt);
    // "what is the Sharpe ratio of gold" asks for the Sharpe Ratio page, and the longer the name the surer
    var named = it.names.reduce(function (most, n) { return n.every(function (t) { return q.indexOf(t) >= 0; }) ? Math.max(most, n.length + (n.own ? 0.7 : 0)) : most; }, 0);
    if (named) s += 0.2 + 0.1 * Math.min(named - 1, 3.7);
    it.named = named > 0;
    it.hits = it.main ? q.filter(function (t) { return it.main.some(function (x) { return x === t || near(t, x); }); }).length : hits;
    // the long examples win a tie, but a lookup on the picked server beats a conversation
    // that combines both
    if (it.kind === 'featured' && it.server === server) s *= 1.08;
    if (q.length >= 2 && hits < 2 && !named) s = Math.min(s, ANSWER - 0.01);  // one shared word is a hint, not a match
    return s;
  }
  function rank(text, all) {
    var q = tokens(text);
    if (!q.length) return [];
    var list = items.filter(function (it) { return all || inPool(it); })
      .map(function (it) { return { it: it, score: score(q, it) }; })
      .sort(function (a, b) { return b.score - a.score; });
    // a question that names a metric ("inflation in Turkey") gets that metric, unless the question
    // of an article is about more of its words than one
    var metric = list.filter(function (m) { return m.it.named; })[0];
    if (!metric) return list;
    return list.filter(function (m) { return m.it.kind !== 'article' || m.it.hits > 1; })
      .concat(list.filter(function (m) { return m.it.kind === 'article' && m.it.hits < 2; }).map(function (m) { return { it: m.it, score: Math.min(m.score, metric.score - 0.01) }; }))
      .sort(function (a, b) { return b.score - a.score; });
  }
  function same(a, b) { return tokens(a).join(' ') === tokens(b).join(' '); }

  // ---- loading the larger sets ------------------------------------------------------
  function getJSON(url) { return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  var ready = Promise.all([
    getJSON(root.getAttribute('data-index')).then(function (list) {
      list.forEach(function (e, n) {
        items.push({ id: 'ft-' + e.u.split('/').slice(-2).join('-'), kind: 'docs', server: 'ft', q: e.q, title: e.t, topic: TOPIC_NAMES[e.m] || e.m,
          icon: MODULE_ICONS[e.m] || 'fa-calculator', doc: e,
          text: [e.q, e.t, e.t, e.m, TOPIC_NAMES[e.m] || '', e.k || '', e.i.replace(/^get_/, '')].join(' ') });
      });
    }).catch(function () {}),
    getJSON(root.getAttribute('data-fd')).then(function (data) {
      fdAsof = data.asof;
      data.answers.forEach(function (a) {
        var t = FD_TOPICS[a.tool] || 'Categories';
        items.push({ id: a.id, kind: 'fd', server: 'fd', q: a.q, title: a.q, topic: t, icon: MODULE_ICONS[t], fd: a,
          text: [a.q, a.k].join(' ') });
      });
    }).catch(function () {}),
    getJSON(root.getAttribute('data-articles')).then(function (list) {
      list.forEach(function (a) {
        var s = SERIES[a.s] || SERIES.ideas;
        items.push({ id: 'art-' + a.id, kind: 'article', server: 'ft', q: a.q, title: a.t, topic: s[0], icon: s[1], article: a,
          text: [a.q, a.t, a.a].join(' ') });
      });
    }).catch(function () {})
  ]).then(function () {
    df = {};
    items.forEach(prepare);
    renderTopics();
    renderWelcome();
  });

  // ---- layout -----------------------------------------------------------------------
  function setServer(s) {
    server = s;
    topic = null;
    root.setAttribute('data-server', s);
    Array.prototype.forEach.call(root.querySelectorAll('.mcpc-switch button'), function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-server') === s ? 'true' : 'false');
    });
    // the link keeps the server, so it can be shared or reloaded
    try {
      var q = location.search.replace(/[?&]server=[a-z]+/, '').replace(/^&/, '?');
      q = (q && q !== '?' ? q + '&' : '?') + 'server=' + s;
      history.replaceState(null, '', location.pathname + q + location.hash);
    } catch (e) {}
    Array.prototype.forEach.call(root.querySelectorAll('.mcpc-side__cta:not(.mcpc-side__py), .mcpc-bar__live'), function (a) { a.setAttribute('href', mcpPage(s)); });
    // the assistant buttons go to the setup steps of the same server; links to other sites open in a new tab
    Array.prototype.forEach.call(root.querySelectorAll('[data-href-ft]'), function (a) {
      var href = a.getAttribute(s === 'fd' ? 'data-href-fd' : 'data-href-ft');
      a.setAttribute('href', href);
      if (/^https?:/.test(href)) { a.target = '_blank'; a.rel = 'noopener'; } else { a.removeAttribute('target'); a.removeAttribute('rel'); }
    });
    // the Python package of the same server
    var py = root.querySelector('.mcpc-side__py');
    if (py) py.setAttribute('href', s === 'fd' ? '/projects/financedatabase' : '/projects/financetoolkit');
    renderList();
    renderTopics();
    renderWelcome();
    showMatches();
  }

  function sideButton(icon, label, onClick, attr) {
    var li = el('li');
    var b = el('button', 'mcpc-list__item', '<i class="fas ' + icon + '" aria-hidden="true"></i><span></span>');
    b.type = 'button';
    b.querySelector('span').textContent = label;
    if (attr) b.setAttribute(attr[0], attr[1]);
    b.addEventListener('click', function () { closeSide(); onClick(); });
    li.appendChild(b);
    return li;
  }
  function renderList() {
    var list = $('.mcpc-list');
    list.innerHTML = '';
    featured().forEach(function (it) {
      list.appendChild(sideButton(it.icon, it.title, function () { open(it); }, ['data-id', it.id]));
    });
    markActive();
  }
  function byId(id) { return items.filter(function (x) { return x.id === id; })[0]; }
  function topics() {
    var seen = {}, out = [];
    pool().forEach(function (it) {
      if (!it.topic) return;
      if (!seen[it.topic]) { seen[it.topic] = { name: it.topic, n: 0, server: it.server, icon: it.icon, story: it.kind === 'article' }; out.push(seen[it.topic]); }
      seen[it.topic].n++;
    });
    var rank = function (t) { var i = TOPIC_ORDER.indexOf(t.name); return i < 0 ? 99 : i; };
    return out.sort(function (a, b) { return rank(a) - rank(b); });
  }
  function renderTopics() {
    var list = $('.mcpc-topics'), stories = $('.mcpc-stories');
    list.innerHTML = '';
    stories.innerHTML = '';
    topics().forEach(function (t) {
      var li = sideButton(t.icon || 'fa-folder', t.name, function () { showTopic(t.name); }, ['data-topic', t.name]);
      li.querySelector('button').appendChild(el('small', 'mcpc-count', String(t.n)));
      (t.story ? stories : list).appendChild(li);
    });
    stories.hidden = stories.previousElementSibling.hidden = !stories.children.length;
    markActive();
  }
  function markActive() {
    var id = root.getAttribute('data-active');
    Array.prototype.forEach.call(root.querySelectorAll('.mcpc-list__item'), function (b) {
      b.classList.toggle('is-active', (id && b.getAttribute('data-id') === id) || (!!topic && b.getAttribute('data-topic') === topic && !root.classList.contains('mcpc--chatting')));
    });
  }

  function chip(it, cls) {
    var b = el('button', cls || 'mcpc-chip', '<i class="fas ' + it.icon + '" aria-hidden="true"></i><span></span>');
    b.type = 'button';
    b.querySelector('span').textContent = it.q;
    b.addEventListener('click', function () { if (busy) clear(); if (!inPool(it)) setServer(it.server); ask(it.q, it); });
    return b;
  }
  // a full analysis on the start screen: a drawing of its chart, its main figure and the question
  function card(it) {
    if (it.kind === 'article') return articleCard(it);
    var thumb = document.getElementById('mcpc-t-' + it.id);
    var fact = (it.conv && it.conv.nums || []).filter(function (x) { return !/Finance Database/.test(x.label); })[0];
    if (!thumb || !thumb.content || !fact) return chip(it);
    var b = chip(it, 'mcpc-chip mcpc-card');
    b.title = it.q;
    b.innerHTML = '<span class="mcpc-card__fact"><b>' + fact.value + '</b> ' + fact.label + '</span><span class="mcpc-card__title"></span>';
    b.querySelector('.mcpc-card__title').textContent = it.title;
    b.insertBefore(document.importNode(thumb.content, true), b.firstChild);
    return b;
  }
  // the question of an article, with a drawing of its first chart once that is loaded
  function articleCard(it) {
    var b = chip(it, 'mcpc-chip mcpc-card mcpc-card--article');
    b.innerHTML = '<svg class="mcpc-thumb" viewBox="0 0 240 72" aria-hidden="true"></svg><span class="mcpc-card__title"></span>';
    b.querySelector('.mcpc-card__title').textContent = it.q;
    fetchArticle(it.article).then(function (d) { var svg = b.querySelector('svg'); if (d.thumb) svg.outerHTML = d.thumb; else svg.remove(); }, function () {});
    return b;
  }
  // the two ways to use the tools: the Python package, and the assistants (the sidebar's own links)
  function getBox(srv, title) {
    var fd = srv === 'fd', pip = 'pip install ' + (fd ? 'financedatabase' : 'financetoolkit');
    var box = el('div', 'mcpc-get', (title ? '<p class="mcpc-get__title">' + title + '</p>' : '') +
      '<div class="mcpc-get__way"><p><b>In Python:</b> ' + (fd ? 'free, without an API key.' : 'free and open source.') + ' <a href="/projects/' + (fd ? 'financedatabase' : 'financetoolkit') + '">Get started</a></p>' +
      '<button type="button" class="mcp-copy mcpc-get__pip" data-copy="' + pip + '" title="Copy the install command"><code>' + pip + '</code><i class="fas fa-copy" aria-hidden="true"></i></button></div>' +
      '<div class="mcpc-get__way"><p><b>In your assistant:</b> ask the same question there. <a href="' + mcpPage(srv) + '">How it works</a></p></div>');
    var copy = box.querySelector('.mcpc-get__pip');
    copy.addEventListener('click', function () {
      if (navigator.clipboard) navigator.clipboard.writeText(pip).then(function () {
        copy.querySelector('i').className = 'fas fa-check';
        setTimeout(function () { copy.querySelector('i').className = 'fas fa-copy'; }, 1600);
      }, function () {});
    });
    var row = root.querySelector('.mcpc-side .sidebar-connect__row').cloneNode(true);
    Array.prototype.forEach.call(row.querySelectorAll('a'), function (a) {
      a.setAttribute('href', a.getAttribute(fd ? 'data-href-fd' : 'data-href-ft'));
      a.removeAttribute('data-href-ft');
      a.removeAttribute('data-href-fd');
    });
    var assistants = el('div', 'sidebar-connect');
    assistants.appendChild(row);
    box.lastChild.appendChild(assistants);
    return box;
  }
  function mcpPage(s) { return s === 'fd' ? '/projects/financedatabase/mcp' : '/projects/financetoolkit/mcp'; }
  // starting points by line of work: the topics and featured conversations each one asks about first
  var ROLES = [
    { name: 'Equity analyst', icon: 'fa-magnifying-glass-dollar', ids: ['ex-asml', 'ex-bank-solvency', 'ex-dutch-margins', 'ex-dutch-tech', 'ex-semiconductors', 'ex-japan-chips'],
      topics: ['Company history', 'Financial ratios', 'Valuation and models', 'Company data', 'Companies', 'Tickers and ISINs'] },
    { name: 'Portfolio manager', icon: 'fa-briefcase', ids: ['ex-diversification', 'ex-treasury-etfs', 'ex-vanguard'],
      topics: ['Tested on data', 'Portfolios', 'Performance', 'Risk', 'ETF holdings', 'ETFs'] },
    { name: 'Economist', icon: 'fa-earth-europe', ids: ['ex-us-cycle'], topics: ['Economic history', 'Economy', 'Bonds and rates', 'Currencies', 'Indices'] },
    { name: 'Trader', icon: 'fa-chart-line', ids: [], topics: ['Technical indicators', 'Options', 'Market movers', 'Cryptocurrencies', 'Currencies'] },
    { name: 'Quant', icon: 'fa-square-root-variable', ids: ['ex-diversification'], topics: ['Tested on data', 'Statistics', 'Risk', 'Portfolios', 'Categories'] }
  ];
  // the first four on the start screen, each with another kind of chart
  var START = { ft: ['ex-stocks-bonds-longrun', 'ex-mag7', 'ex-gov-debt', 'ex-diversification'],
    fd: ['ex-asia-chips', 'ex-eu-pharma', 'ex-treasury-etfs', 'ex-japan-banks'] };
  var role = null;
  function rolePicks(r) {
    var p = pool();
    var feat = shuffle(p.filter(function (it) { return r.ids.indexOf(it.id) >= 0; }));
    var rest = shuffle(p.filter(function (it) { return it.kind !== 'featured' && r.topics.indexOf(it.topic) >= 0; }));
    var seen = {}, spread = rest.filter(function (it) { if (seen[it.topic]) return false; seen[it.topic] = true; return true; });
    spread = spread.concat(rest.filter(function (it) { return spread.indexOf(it) < 0; }));
    // two full analyses first, then lookups from different topics
    var four = feat.slice(0, 2).concat(spread).slice(0, 4);
    // the cards with a drawing side by side, the questions without one below them
    var plain = function (it) { return it.kind === 'docs' || it.kind === 'fd'; };
    return four.filter(function (it) { return !plain(it); }).concat(four.filter(plain));
  }
  function renderRoles() {
    var box = $('.mcpc-roles');
    box.innerHTML = '';
    box.hidden = !!topic;
    if (topic) return;
    box.appendChild(el('span', 'mcpc-roles__label', 'Start from your work'));
    ROLES.forEach(function (r) {
      if (rolePicks(r).length < 3) return;
      var btn = el('button', 'mcpc-role', '<i class="fas ' + r.icon + '" aria-hidden="true"></i> ' + esc(r.name));
      btn.type = 'button';
      btn.setAttribute('aria-pressed', role === r ? 'true' : 'false');
      btn.addEventListener('click', function () { role = role === r ? null : r; renderWelcome(); });
      box.appendChild(btn);
    });
  }

  // n full analyses from the pool, in a random order: the picked server's own first, then the
  // ones that combine both servers
  function analyses(p, n) {
    var f = p.filter(function (it) { return it.kind === 'featured'; });
    var mine = shuffle(f.filter(function (it) { return it.server === server; }));
    var both = shuffle(f.filter(function (it) { return it.server !== server; }));
    return mine.slice(0, Math.max(n - 1, n - both.length)).concat(both).concat(mine.slice(Math.max(n - 1, n - both.length))).slice(0, n);
  }
  // two full analyses and the questions of two articles (the Finance Database has no articles)
  function startMix(p) {
    var articles = shuffle(p.filter(function (it) { return it.kind === 'article'; })).slice(0, 2);
    return analyses(p, 4 - articles.length).concat(articles);
  }
  // the two ways to get live data: the MCP server or the Python package
  function live() {
    return '<a href="' + mcpPage(server) + '">connect the MCP server</a> or <a href="' + (server === 'fd' ? '/projects/financedatabase' : '/projects/financetoolkit') + '">use Python</a>';
  }
  function renderWelcome() {
    var p = pool();
    var list = topic ? p.filter(function (it) { return it.topic === topic; }) : p;
    if (role && rolePicks(role).length < 3) role = null;
    renderRoles();
    $('.mcpc-welcome__text').textContent = topic || SERVERS[server].hello;
    $('.mcpc-welcome__sub').textContent = topic
      ? (list[0] && list[0].kind === 'article' ? list.length + ' questions from my articles, with the charts and the Python code behind them.'
        : list.length + ' example prompts on ' + topic.toLowerCase() + ', each with its answer, the Python code and the formula.')
      : 'Free and open source: ' + (server === 'fd' ? '300,000+ stocks, ETFs and indices' : '1400+ financial metrics') +
        ', for Python and for assistants like Claude and ChatGPT. Every answer shows its steps and code' + (server === 'fd' ? '.' : ', and the formulas behind it.');
    var start = $('.mcpc-start');
    start.innerHTML = '';
    if (!topic) start.appendChild(getBox(server));
    var box = $('.mcpc-chips');
    box.innerHTML = '';
    var picks;
    if (topic) picks = shuffle(list).slice(0, 4);
    else if (role) picks = rolePicks(role);
    else {
      picks = START[server].map(byId).filter(Boolean);
    }
    picks.forEach(function (it) { box.appendChild(card(it)); });
    $('.mcpc-shuffle').hidden = p.length <= 4;
  }
  function showTopic(name) {
    clear();
    topic = name;
    role = null;
    renderWelcome();
    markActive();
  }
  $('.mcpc-shuffle').addEventListener('click', function () {
    var p = topic ? pool().filter(function (it) { return it.topic === topic; }) : pool();
    var box = $('.mcpc-chips');
    box.innerHTML = '';
    var picks = role && !topic ? rolePicks(role)
      : topic ? shuffle(p).slice(0, 4)
      : startMix(p);
    picks.forEach(function (it) { box.appendChild(card(it)); });
  });

  // ---- suggestions while typing ----------------------------------------------------------
  var picked = -1, shown = [];
  function showMatches() {
    var text = input.value.trim();
    shown = text.length >= 3 ? rank(text).filter(function (m) { return m.score >= SUGGEST; }).slice(0, 4) : [];
    picked = -1;
    matchBox.innerHTML = '';
    if (!shown.length || busy || document.activeElement !== input) { matchBox.hidden = true; input.removeAttribute('aria-activedescendant'); return; }
    // on the start screen the list opens right under the question box
    matchBox.style.top = root.classList.contains('mcpc--chatting') ? '' : (form.offsetTop + form.offsetHeight + 6) + 'px';
    matchBox.appendChild(el('p', 'mcpc-matches__label', 'Closest example prompts'));
    shown.forEach(function (m, i) {
      var o = el('div', 'mcpc-match', '<i class="fas ' + m.it.icon + '" aria-hidden="true"></i><span></span>');
      o.id = 'mcpc-m' + i;
      o.setAttribute('role', 'option');
      o.querySelector('span').textContent = m.it.q;
      if (m.it.topic) o.appendChild(el('small', null, esc(m.it.topic)));
      o.addEventListener('mousedown', function (e) { e.preventDefault(); ask(m.it.q, m.it); });
      matchBox.appendChild(o);
    });
    matchBox.hidden = false;
  }
  function movePick(step) {
    if (!shown.length) return false;
    picked = (picked + step + shown.length + 1) % (shown.length + 1) - 1;
    Array.prototype.forEach.call(matchBox.querySelectorAll('.mcpc-match'), function (o, i) {
      o.classList.toggle('is-picked', i === picked);
      o.setAttribute('aria-selected', i === picked ? 'true' : 'false');
    });
    if (picked >= 0) input.setAttribute('aria-activedescendant', 'mcpc-m' + picked); else input.removeAttribute('aria-activedescendant');
    return true;
  }

  // ---- conversation -------------------------------------------------------------------------
  // while an answer plays, the send button is a stop button (as in the chat apps)
  function setBusy(on) {
    busy = on;
    root.classList.toggle('mcpc--busy', on);
    send.setAttribute('aria-label', on ? 'Stop' : 'Send');
    send.querySelector('i').className = 'fas ' + (on ? 'fa-stop' : 'fa-arrow-up');
    send.disabled = !on && !input.value.trim();
  }
  function halt() {
    runId++;
    instant = false;
    var think = thread.querySelector('.mcpc-thinking');
    if (think) think.remove();
    Array.prototype.forEach.call(thread.querySelectorAll('.is-typing'), function (p) { p.classList.remove('is-typing'); });
    setBusy(false);
  }
  function clear() {
    halt();
    thread.innerHTML = '';
    jump.hidden = true;
    root.classList.remove('mcpc--chatting');
    root.removeAttribute('data-active');
    markActive();
  }
  function open(it) {
    clear();
    ask(it.q, it);
  }
  function scrollDown() { scroller.scrollTop = scroller.scrollHeight; }
  function fromEnd() { return scroller.scrollHeight - scroller.scrollTop - scroller.clientHeight; }
  function follow() {
    // keep the newest text in view unless the reader scrolled up to read
    if (fromEnd() < 200) scrollDown();
  }
  // a button back to the newest message once the reader scrolls up
  scroller.addEventListener('scroll', function () { jump.hidden = !root.classList.contains('mcpc--chatting') || fromEnd() < 240; });
  jump.addEventListener('click', function () { scroller.scrollTo({ top: scroller.scrollHeight, behavior: calm ? 'auto' : 'smooth' }); });
  function assistant(name, icon) {
    var m = el('div', 'mcpc-msg mcpc-msg--bot');
    m.innerHTML = '<div class="mcpc-msg__who"><span class="mcpc-avatar"><i class="fas ' + icon + '" aria-hidden="true"></i></span><b></b></div><div class="mcpc-msg__body"></div>';
    m.querySelector('b').textContent = name;
    thread.appendChild(m);
    return m.querySelector('.mcpc-msg__body');
  }

  // What people type tells me which answers are missing. Recorded with the answer it led to, once
  // one is opened; without who typed it, and without what could say so
  function typed(text, it, how) {
    text = text.trim().replace(/\s+/g, ' ').replace(/\S+@\S+|(https?:\/\/|www\.)\S+|[+\d][\d\s().-]{6,}\d/g, '[removed]').slice(0, 150);
    if (text.length < 3 || typeof window.plausible !== 'function') return;
    window.plausible('Playground Question', { props: { question: text, answer: it ? it.id : 'none', how: how, server: server } });
  }

  function ask(text, it) {
    if (!text.trim()) return;
    if (busy) {
      // typed questions wait for the stop button; a picked question replaces the answer
      if (!it) return;
      halt();
    }
    // an example picked after typing; a question that was sent is recorded with its match
    if (it && input.value.trim()) typed(input.value, it, 'picked');
    input.value = '';
    resize();
    matchBox.hidden = true;
    root.classList.add('mcpc--chatting');
    var u = el('div', 'mcpc-msg mcpc-msg--user mcpc-in', '<p></p>');
    u.querySelector('p').textContent = text;
    thread.appendChild(u);
    scrollDown();
    if (it) return play(text, it);
    setBusy(true);
    var id = runId;
    ready.then(function () {
      if (id !== runId) return;
      setBusy(false);
      var all = rank(text, true);
      var mine = all.filter(function (m) { return inPool(m.it); });
      var best = mine.length ? mine[0].score : 0;
      // the other server has a clearly better answer: switch to it
      if (all[0] && all[0].score >= ANSWER && all[0].score > best + 0.15) {
        typed(text, all[0].it, 'matched');
        setServer(all[0].it.server);
        return play(text, all[0].it, true);
      }
      typed(text, best >= ANSWER ? mine[0].it : null, best >= ANSWER ? 'matched' : 'no answer');
      if (best >= ANSWER) return play(text, mine[0].it);
      miss(mine, all[0] && all[0].score >= ANSWER ? all[0].it : null);
    });
  }

  function miss(near, elsewhere) {
    var body = assistant(SERVERS[server].name, SERVERS[server].icon);
    var p = el('p');
    if (elsewhere) {
      p.textContent = 'The ' + SERVERS[elsewhere.server].name + ' has a saved answer that comes close:';
      body.appendChild(p);
      body.appendChild(chip(elsewhere, 'mcpc-chip mcpc-chip--wide'));
    } else {
      p.textContent = "There is no saved answer for that one. These example prompts come closest:";
      body.appendChild(p);
      var list = el('div', 'mcpc-chips mcpc-chips--inline');
      var picks = near.filter(function (m) { return m.score > 0; }).slice(0, 3).map(function (m) { return m.it; });
      (picks.length ? picks : featured().slice(0, 3)).forEach(function (x) { list.appendChild(chip(x)); });
      body.appendChild(list);
    }
    body.appendChild(el('p', 'mcpc-hint', '<i class="fas fa-plug" aria-hidden="true"></i> For live data, ' + live() + '.'));
    scrollDown();
  }

  function who(it) {
    if (it.server === 'both') return { name: 'Finance Toolkit + Finance Database', icon: 'fa-link' };
    return { name: SERVERS[it.server].name, icon: SERVERS[it.server].icon };
  }

  // The same answer in Python, next to the tool calls. In the code of a full analysis a comment
  // "# [2] ..." starts the lines that go with the second tool call. Both show the same number,
  // counted over the calls that have code, so a lookup in between leaves no gap.
  function python(source) {
    var code = source && (source.nodeType === 1 && source.matches('code') ? source : source.querySelector('td.rouge-code code, td.code code, td.rouge-code pre, td.code pre, code'));
    if (!code) return null;
    var box = el('div', 'mcpc-code', '<div class="mcpc-code__bar"><i class="fab fa-python" aria-hidden="true"></i> <span>In Python</span>' +
      '<button type="button" class="mcpc-action"><i class="fas fa-copy" aria-hidden="true"></i><span>Copy</span></button></div><pre class="highlight" tabindex="0"><code></code></pre>');
    var into = box.querySelector('code'), part = into;
    Array.prototype.slice.call(code.childNodes).forEach(function (n) {
      var m = n.nodeType === 1 && n.textContent.match(/^# \[(\d+)\] /);
      n = document.importNode(n, true);
      if (m) {
        part = el('span', 'mcpc-code__step');
        part.setAttribute('data-step', m[1]);
        part.setAttribute('data-no', into.querySelectorAll('.mcpc-code__step').length + 1);
        into.appendChild(part);
        n.textContent = n.textContent.replace(m[0], '# ');
      }
      part.appendChild(n);
    });
    var button = box.querySelector('button');
    button.addEventListener('click', function () {
      var label = button.querySelector('span');
      (navigator.clipboard ? navigator.clipboard.writeText(into.textContent.trim() + '\n') : Promise.reject()).then(function () {
        label.textContent = 'Copied';
        setTimeout(function () { label.textContent = 'Copy'; }, 1600);
      }, function () {});
    });
    return box;
  }

  // on a narrow screen the two stand in the same place, with a switch between them that
  // remembers the choice; side by side on a wide one (the switch is hidden there)
  var VIEW = 'mcpc-view';
  function pairSwitch(pair) {
    var box = el('div', 'mcpc-view');
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', 'Show the MCP calls or the Python code');
    var saved = null;
    try { saved = localStorage.getItem(VIEW); } catch (e) {}
    var pick = function (view) {
      pair.setAttribute('data-view', view);
      Array.prototype.forEach.call(box.children, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-view') === view ? 'true' : 'false'); });
    };
    [['mcp', 'fas fa-plug', 'MCP'], ['python', 'fab fa-python', 'Python']].forEach(function (v) {
      var b = el('button', null, '<i class="' + v[1] + '" aria-hidden="true"></i> ' + v[2]);
      b.type = 'button';
      b.setAttribute('data-view', v[0]);
      b.addEventListener('click', function () {
        pick(v[0]);
        try { localStorage.setItem(VIEW, v[0]); } catch (e) {}
      });
      box.appendChild(b);
    });
    pick(saved === 'python' ? 'python' : 'mcp');
    return box;
  }

  // a call in a few words ("Gross Margin of AAPL, MSFT and KO, 2016 to 2025"), with every
  // argument behind "Full call"; args is a list of [name, value]
  function callLine(line, args) {
    return esc(line) + (args.length ? '<details class="mcpc-call"><summary>Full call</summary><dl>' + args.map(function (a) {
      // (a long list of tickers wraps after a comma)
      return '<dt>' + esc(a[0]) + '</dt><dd>' + esc(a[1]).replace(/,(?=\S)/g, ',<wbr>') + '</dd>';
    }).join('') + '</dl></details>' : '');
  }
  function callArgs(text) {
    return (text || '').split(/, (?=[a-z_]+=)/).filter(Boolean).map(function (x) { var at = x.indexOf('='); return [x.slice(0, at), x.slice(at + 1)]; });
  }
  function names(text) {
    var all = text.split(/,\s*/), shown = all.length > 4 ? all.slice(0, 3) : all;
    if (all.length > 4) return shown.join(', ') + ' and ' + (all.length - 3) + ' more';
    return shown.length > 1 ? shown.slice(0, -1).join(', ') + ' and ' + shown[shown.length - 1] : shown[0];
  }
  function docLine(title, args) {
    var get = function (k) { return (args.filter(function (a) { return a[0] === k; })[0] || [])[1]; };
    var about = get('tickers') || get('countries') || get('country');
    var from = (get('start_date') || '').slice(0, 4), to = (get('end_date') || '').slice(0, 4);
    return title + (about ? ' of ' + names(about) : '') + (from && to ? (from === to ? ', ' + to : ', ' + from + ' to ' + to) : from ? ', since ' + from : to ? ', until ' + to : '');
  }
  // what a call returned, above its full arguments
  function addReturned(step, text) {
    var span = step.querySelector('span');
    span.insertBefore(el('small', 'mcpc-returned', '<i class="fas fa-arrow-turn-down" aria-hidden="true"></i> returned ' + text), span.querySelector('.mcpc-call'));
  }

  // the tool calls, one after the other, with the same steps in Python beside them;
  // without Python they are folded away once done
  // ("listed": the tools that go with the code, rather than calls that were recorded)
  function runTools(body, calls, source, listed) {
    var code = python(source);
    var tools = el('details', 'mcpc-tools');
    tools.open = true;
    tools.innerHTML = '<summary><i class="fas fa-wrench" aria-hidden="true"></i> <span>' + 'Calling tools…' + '</span></summary><ol></ol>';
    var ol = tools.querySelector('ol');
    ol.style.setProperty('--calls', calls.length);
    var parts = code ? Array.prototype.slice.call(code.querySelectorAll('.mcpc-code__step')) : [];
    var partOf = function (n) { return parts.filter(function (x) { return +x.getAttribute('data-step') === n; })[0]; };
    var mark = function (n, on) {
      var part = partOf(n), li = ol.children[n - 1];
      if (!part || !li) return;
      part.classList.toggle('is-on', on);
      li.classList.toggle('is-on', on);
    };
    if (code) {
      var pair = el('div', 'mcpc-pair');
      pair.appendChild(pairSwitch(pair));
      pair.appendChild(tools);
      pair.appendChild(code);
      body.appendChild(pair);
      if (parts.length) code.classList.add('is-running');
      parts.forEach(function (x) {
        var n = +x.getAttribute('data-step');
        x.addEventListener('mouseenter', function () { mark(n, true); });
        x.addEventListener('mouseleave', function () { mark(n, false); });
      });
    } else body.appendChild(tools);
    var pre = code && code.querySelector('pre');
    var show = function (part) { pre.scrollTo({ top: Math.max(0, part.offsetTop - 12), behavior: calm || instant ? 'auto' : 'smooth' }); };
    var steps = Promise.resolve();
    calls.forEach(function (t, i) {
      steps = steps.then(function () {
        var li = el('li', 'is-running', '<i class="fas fa-circle-notch" aria-hidden="true"></i><code></code><span></span>');
        if (t.tool) li.querySelector('code').textContent = t.tool; else li.querySelector('code').remove();
        li.querySelector('span').innerHTML = t.detail;
        ol.appendChild(li);
        var part = partOf(i + 1);
        if (part) {
          part.classList.add('is-done');
          show(part);
          li.classList.add('has-code');
          li.addEventListener('mouseenter', function () { mark(i + 1, true); });
          li.addEventListener('mouseleave', function () { mark(i + 1, false); });
          li.addEventListener('click', function () { show(part); });
        }
        follow();
        return wait(calls.length > 2 ? 480 : 700).then(function () {
          li.classList.replace('is-running', 'is-done');
          if (part) li.replaceChild(el('b', 'mcpc-step', part.getAttribute('data-no')), li.querySelector('i'));
          else if (parts.length) li.replaceChild(el('b', 'mcpc-step mcpc-step--extra', '<i class="fas fa-check" aria-hidden="true"></i>'), li.querySelector('i'));
          else li.querySelector('i').className = 'fas fa-check';
        });
      });
    });
    var end = function () {
      if (!code) return;
      code.classList.remove('is-running');
      if (parts.length) pre.scrollTo({ top: 0, behavior: calm || instant ? 'auto' : 'smooth' });
    };
    return steps.then(function () {
      var used = calls.length + ' tool' + (calls.length === 1 ? '' : 's');
      tools.querySelector('summary').innerHTML = code || listed
        ? '<i class="fas fa-plug" aria-hidden="true"></i> <span>With the MCP server</span> <small>' + used + (listed ? '' : ' used') + '</small>'
        : '<i class="fas fa-wrench" aria-hidden="true"></i> <span>Used ' + used + '</span>';
      return wait(250);
    }).then(function () {
      if (code) end();
      // beside the code the calls stay open; in a narrow window the answer comes first
      if (!code || scroller.clientWidth < 980) tools.open = false;
    }, function (e) { end(); throw e; });
  }

  function play(text, it, switched) {
    var id = ++runId;
    setBusy(true);
    root.setAttribute('data-active', it.id);
    markActive();
    try { history.replaceState(null, '', '#' + it.id); } catch (e) {}
    var w = who(it);
    var body = assistant(w.name, w.icon);
    if (switched) body.appendChild(el('p', 'mcpc-matched', '<i class="fas fa-shuffle" aria-hidden="true"></i> Switched to the ' + esc(SERVERS[it.server].name) + ', which has the closer answer.'));
    if (!same(text, it.q)) {
      var n = el('p', 'mcpc-matched', '<i class="fas fa-route" aria-hidden="true"></i> Closest example prompt: <q></q>');
      n.querySelector('q').textContent = it.q;
      body.appendChild(n);
    }
    var think = el('p', 'mcpc-thinking', '<span></span><span></span><span></span>');
    body.appendChild(think);
    scrollDown();

    // the docs page is fetched while the "thinking" dots show
    // (and the pages of the metrics a featured conversation uses)
    var answer = it.kind === 'docs' ? fetchDoc(it.doc)
      : it.kind === 'article' ? fetchArticle(it.article)
      : it.kind === 'featured' ? Promise.all((it.conv.metrics || []).map(function (u) { return fetchDoc({ u: u }).catch(function () { return null; }); }))
      : Promise.resolve(null);
    var done = wait(650).then(function () { return answer; }).then(function (doc) {
      think.remove();
      if (it.kind === 'featured') return playFeatured(body, it.conv, doc);
      if (it.kind === 'docs') return playDoc(body, it, doc);
      if (it.kind === 'article') return playArticle(body, it, doc);
      return playFd(body, it.fd);
    }).catch(function (e) {
      if (e === CANCEL || id !== runId) throw CANCEL;
      think.remove();
      body.appendChild(el('p', null, 'The answer could not be loaded.' + (it.doc ? ' <a href="' + it.doc.u + '">Open it in the documentation</a>.' : '')));
    });
    done.then(function () {
      if (id !== runId) return;
      var next = related(it);
      if (next.length) {
        var more = el('div', 'mcpc-next', '<p class="mcpc-next__label">Ask next</p>');
        next.forEach(function (x) { more.appendChild(chip(x, 'mcpc-chip mcpc-chip--wide')); });
        // (another chart of the same article goes by its title; its question is written out when asked)
        next.forEach(function (x, n) { if (x.part != null) more.querySelectorAll('.mcpc-chip')[n].querySelector('span').textContent = x.title; });
        body.appendChild(more);
      }
      follow();
      instant = false;
      setBusy(false);
    }, function () {});
  }

  function related(it) {
    if (it.kind === 'article' && it.data) {
      // the next charts of the article, then another article
      var later = it.data.parts.map(function (x, n) { return n; }).filter(function (n) { return n > (it.part || 0); }).slice(0, 4);
      return later.map(function (n) { return articlePart(it, it.data, n); }).concat(closest(it.base || it).slice(0, later.length ? 1 : 2));
    }
    return closest(it);
  }
  function closest(it) {
    var p = pool().filter(function (x) { return x.id !== it.id; });
    // the closest question in another topic (the same companies or countries, another measure),
    // else one from the same topic
    // (after an article, the closest question of its own series)
    var close = rank(it.q).filter(function (m) { return m.it.id !== it.id && inPool(m.it) && m.score >= 0.2 && m.score < 0.9 && (it.kind === 'article' ? m.it.topic === it.topic && m.it.hits > 1 : !it.topic || m.it.topic !== it.topic); });
    var near = close.length ? [close[Math.floor(Math.random() * Math.min(3, close.length))].it]
      : it.topic ? shuffle(p.filter(function (x) { return x.topic === it.topic; })).slice(0, 1) : [];
    var feat = shuffle(p.filter(function (x) { return x.kind === 'featured' && x.server === it.server && near.indexOf(x) < 0; }));
    var rest = shuffle(p.filter(function (x) { return x.kind !== 'featured' && near.indexOf(x) < 0; }));
    return near.concat(feat.slice(0, 1), rest).slice(0, 2);
  }

  // reveal a paragraph a few words at a time, then put the formatted text in place
  function type(p, html) {
    var words = plain(html).split(/(\s+)/);
    // (a paragraph with a formula appears at once, so its TeX is never shown half typed)
    if (calm || instant || words.length < 4 || hasTex(html)) { p.innerHTML = html; return Promise.resolve(); }
    var i = 0, id = runId;
    p.classList.add('is-typing');
    return new Promise(function (resolve, reject) {
      (function step() {
        if (id !== runId) { p.innerHTML = html; return reject(CANCEL); }
        i = Math.min(words.length, i + 6);
        p.textContent = words.slice(0, i).join('');
        follow();
        if (i < words.length) setTimeout(step, 28);
        else { p.innerHTML = html; p.classList.remove('is-typing'); resolve(); }
      })();
    });
  }
  function appear(body, node) {
    node.classList.add('mcpc-in');
    body.appendChild(node);
    follow();
    return wait(140);
  }

  // every answer ends with what it is: a saved answer, and where to get live answers
  function actions(question, extra, asof, srv) {
    var row = el('div', 'mcpc-actions');
    var copy = el('button', 'mcpc-action', '<i class="fas fa-copy" aria-hidden="true"></i><span>Copy question</span>');
    copy.type = 'button';
    copy.title = 'Copy the question to ask it in your own assistant';
    copy.addEventListener('click', function () {
      var label = copy.querySelector('span');
      (navigator.clipboard ? navigator.clipboard.writeText(question) : Promise.reject()).then(function () {
        label.textContent = 'Copied';
        setTimeout(function () { label.textContent = 'Copy question'; }, 1600);
      }, function () {});
    });
    row.appendChild(copy);
    if (extra) row.appendChild(extra);
    if (asof) row.appendChild(el('span', 'mcpc-asof', '<i class="fas fa-clock-rotate-left" aria-hidden="true"></i> ' + asof));
    var wrap = el('div', 'mcpc-end');
    wrap.appendChild(row);
    wrap.appendChild(getBox(srv, 'Get this with live data'));
    return wrap;
  }

  // ---- featured conversations -----------------------------------------------------------------
  // first what is measured (the filters, each metric's definition and formula), then the
  // charts, then the conclusion
  function playFeatured(body, c, docs) {
    var measures = (docs || []).filter(Boolean).map(function (d) { return { title: d.title, link: d.u, def: definition(d), tex: d.design.length ? [] : d.formulas.slice(0, 3), lead: d.lead, design: d.design }; });
    var py = document.getElementById('mcpc-py-' + c.id);
    return runTools(body, c.tools, py && py.content).then(function () {
      if (!c.intro) return;
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, c.intro);
    }).then(function () {
      if (c.filters && c.filters.length) return appear(body, filters(c.filters));
    }).then(function () {
      if (measures.length !== 1) return;
      var f = formulas(measures, true);
      if (f) return appear(body, f).then(function () { typeset(f); });
    }).then(function () {
      var tpl = document.getElementById('mcpc-a-' + c.id);
      if (tpl && tpl.content) {
        var box = el('div', 'mcpc-result');
        box.appendChild(document.importNode(tpl.content, true));
        body.appendChild(box);
        drawCharts(box);
      }
      return wait(300);
    }).then(function () {
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, c.answer);
    }).then(function () {
      if (c.nums && c.nums.length) {
        var nums = el('div', 'ca-nums');
        c.nums.forEach(function (x) {
          var s = el('span', null, '<b></b>');
          s.querySelector('b').innerHTML = x.value;
          s.appendChild(document.createTextNode(plain(x.label)));
          nums.appendChild(s);
        });
        body.appendChild(nums);
      }
      if (measures.length > 1) { var f = formulas(measures); if (f) body.appendChild(f); }
      body.appendChild(actions(plain(c.question), null, 'Saved answer from ' + c.asof, c.server));
    });
  }
  // ---- articles ---------------------------------------------------------------------------------
  var articles = {};
  function articleData(a, dir) { return '/assets/data/' + dir + '/' + a.id + '.json?v=' + (root.getAttribute('data-articles').split('?v=')[1] || ''); }
  function fetchArticle(a) {
    if (!articles[a.id]) {
      articles[a.id] = getJSON(articleData(a, 'playground'));
      articles[a.id].catch(function () { delete articles[a.id]; });
    }
    return articles[a.id];
  }
  // Python in the colours of the site's other code
  function highlight(code) {
    var RULES = /(#.*)|("(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')|\b(from|import|as|for|in|if|else|elif|def|return|lambda|not|and|or|is|with|while|try|except)\b|\b(True|False|None)\b|\b(\d[\d_.]*)\b|\b([A-Z]\w*)(?=\()|\b(\w+)(?=\()/g;
    var CLS = ['c1', 's2', 'kn', 'bp', 'mi', 'nc', 'nf'], out = el('code'), at = 0, m;
    var add = function (text, cls) { if (text) out.appendChild(el('span', cls)).textContent = text; };
    while ((m = RULES.exec(code))) {
      add(code.slice(at, m.index), 'n');
      for (var i = 0; i < CLS.length; i++) if (m[i + 1] != null) add(m[i + 1], CLS[i]);
      at = m.index + m[0].length;
    }
    add(code.slice(at), 'n');
    return out;
  }
  // one chart of an article as a question of its own
  function articlePart(it, d, n) {
    var base = it.base || it, x = d.parts[n];
    return { id: base.id + '.' + (n + 1), kind: 'article', server: 'ft', q: x.q, title: x.t || x.l, topic: base.topic, icon: 'fa-chart-line', article: base.article, base: base, part: n, data: d };
  }
  // the question of an article: its summary with the first chart, and its main points; each other
  // chart is a question after that: what the article says about it, and the chart
  function playArticle(body, it, d) {
    var a = it.article, n = it.part || 0, x = d.parts[n], first = it.part == null;
    it.data = d;
    var done = Promise.resolve();
    if (x && x.tools.length) done = runTools(body, x.tools.map(function (t) { return { tool: t[0], detail: esc(t[1]) }; }), x.code && highlight(x.code), true);
    else if (x && x.code) body.appendChild(python(highlight(x.code)));
    return done.then(function () {
      var words = first ? a.a : x.a;
      if (!words) return;
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, esc(words));
    }).then(function () {
      if (!x) return;
      var box = el('div', 'mcpc-result'), chart = el('div', 'ft-chart');
      chart.setAttribute('data-chart', x.c);
      chart.setAttribute('data-src', articleData(a, 'article-charts'));
      chart.setAttribute('role', 'figure');
      chart.setAttribute('aria-label', x.l || x.c);
      box.appendChild(chart);
      body.appendChild(box);
      drawCharts(box);
      return wait(300);
    }).then(function () {
      if (first && d.points) body.appendChild(el('ul', 'mcpc-points', d.points.map(function (t) { return '<li>' + esc(t) + '</li>'; }).join('')));
      var link = null;
      if (a.u) {
        link = el('a', 'mcpc-action', '<i class="fas fa-book" aria-hidden="true"></i><span>Read the article</span>');
        link.href = a.u;
      }
      body.appendChild(actions(it.q, link, a.u ? 'Saved answer from my article' : 'Saved answer from an upcoming article', 'ft'));
    });
  }
  // the filters of a Finance Database search, one per line
  function filters(list) {
    var box = el('div', 'mcpc-filters', '<p class="mcpc-label"><i class="fas fa-filter" aria-hidden="true"></i> Filters</p><ul></ul>');
    list.forEach(function (f) {
      var m = String(f).match(/^([a-z_]+) = (.*)$/);
      var li = el('li');
      if (m) { li.appendChild(el('code', null, esc(m[1]))); li.appendChild(document.createTextNode(' = ' + plain(m[2]))); }
      else li.textContent = plain(f);
      box.querySelector('ul').appendChild(li);
    });
    return box;
  }
  // what a metric is, in the first sentence of its documentation page
  function definition(d) {
    var first = d.explain.filter(function (x) { return x.html && !x.list; })[0];
    if (!first) return '';
    // ("e.g." and "i.e." don't end a sentence)
    var text = plain(el('div', null, first.html).firstChild.innerHTML).replace(/\b(e\.g|i\.e|vs|etc)\./g, '$1․');
    var cut = text.match(/^[\s\S]+?[.!?](?=\s+[A-Z(]|$)/);
    return (cut ? cut[0] : text).replace(/․/g, '.');
  }
  // the measures of an answer (definition and formula): one in the text before the charts,
  // several folded away at its end and typeset when first opened
  function formulas(list, open) {
    list = list.filter(function (x) { return x.tex.length || x.def || x.design.length; });
    if (!list.length) return null;
    var box;
    if (open) box = el('div', 'mcpc-formulas mcpc-formulas--open', '<div class="mcpc-formulas__body"></div>');
    else {
      var defs = list.some(function (x) { return x.def; });
      var n = list.reduce(function (a, x) { return a + (x.tex.length || (x.design.length ? 1 : 0)); }, 0);
      var label = defs ? (list.length === 1 ? 'Definition and formula' : 'Definitions and formulas') : n === 1 ? 'Formula' : 'Formulas';
      box = el('details', 'mcpc-formulas', '<summary><i class="fas fa-square-root-variable" aria-hidden="true"></i> <span>' +
        label + '</span><small>' + esc(list.map(function (x) { return x.title; }).join(', ')) + '</small></summary><div class="mcpc-formulas__body"></div>');
    }
    var inner = box.querySelector('.mcpc-formulas__body');
    list.forEach(function (x) {
      var f = el('div', 'mcpc-formula');
      if (list.length > 1 || x.link) {
        var a = el(x.link ? 'a' : 'p', 'mcpc-formula__name');
        if (x.link) a.href = x.link;
        a.textContent = x.title;
        f.appendChild(a);
      }
      if (x.def) f.appendChild(el('p', 'mcpc-formula__def', esc(x.def)));
      // as on the docs page: the example in words, its terms in colour and the formula with its numbers
      if (x.design.length) {
        if (x.lead) f.appendChild(el('div', 'mcpc-formula__def', x.lead));
        x.design.forEach(function (n) { f.appendChild(design(n)); });
      }
      x.tex.forEach(function (t) {
        splitTex(t).forEach(function (v) {
          var box = el('div', 'mcpc-formula__var');
          if (v.name) box.appendChild(el('p', 'mcpc-formula__varname')).textContent = v.name;
          v.eqs.forEach(function (e) { box.appendChild(el('div', 'mcpc-formula__tex')).textContent = '\\[' + e + '\\]'; });
          v.notes.forEach(function (n) { box.appendChild(el('p', 'mcpc-formula__note')).textContent = n; });
          f.appendChild(box);
        });
      });
      inner.appendChild(f);
    });
    var done = false;
    if (!open) box.addEventListener('toggle', function () { if (box.open && !done) { done = true; typeset(inner); } });
    return box;
  }
  // one documented formula as it stands in the text: each variant, equation and note on its own line
  function formulaBlock(t) {
    var f = el('div', 'mcpc-formula mcpc-formula--inline');
    var vars = splitTex(t), split = mainAndParts(vars);
    if (split) {
      // the formula itself first; the parts it is built from folded away underneath
      split.main.forEach(function (v) { f.appendChild(texLine(v.eqs[0])); });
      var d = el('details', 'mcpc-formula__parts', '<summary><span>How the parts are defined</span> <small>' + split.parts.length + ' formulas</small></summary><div class="mcpc-formula__partsbody"></div>');
      // typeset when opened: MathJax can't measure a formula that is hidden
      d.addEventListener('toggle', function () {
        if (!d.open || d.dataset.done) return;
        d.dataset.done = '1';
        var inner = d.querySelector('.mcpc-formula__partsbody');
        split.parts.forEach(function (v) { inner.appendChild(texLine(v.eqs[0])); });
        typeset(inner);
      });
      f.appendChild(d);
      return f;
    }
    vars.forEach(function (v) {
      var box = el('div', 'mcpc-formula__var');
      if (v.name) box.appendChild(el('p', 'mcpc-formula__varname')).textContent = v.name;
      v.eqs.forEach(function (e) { box.appendChild(el('div', 'mcpc-formula__tex')).textContent = '\\[' + e + '\\]'; });
      v.notes.forEach(function (n) { box.appendChild(el('p', 'mcpc-formula__note')).textContent = n; });
      f.appendChild(box);
    });
    return f;
  }
  function texLine(e) { var n = el('div', 'mcpc-formula__tex'); n.textContent = '\\[' + e + '\\]'; return n; }
  // A block of single equations (a model and the definitions of its inputs) is split into the
  // formula itself and its parts. The first equation is the formula; an equation that uses the
  // result of the formula (Failure Probability from LPFD) belongs with it. An equation whose
  // left side appears on the right of the formula, or of another part, is a part.
  function mainAndParts(vars) {
    if (vars.length < 3 || !vars.every(function (v) { return !v.name && !v.notes.length && v.eqs.length === 1; })) return null;
    var eq = vars.map(function (v) {
      var e = v.eqs[0], depth = 0, at = -1;
      for (var i = 0; i < e.length; i++) {
        var c = e.charAt(i);
        if (c === '{' || c === '(') depth++; else if (c === '}' || c === ')') depth--;
        else if (c === '=' && depth === 0) { at = i; break; }
      }
      return at < 0 ? null : { v: v, lhs: e.slice(0, at).trim(), rhs: e.slice(at + 1) };
    });
    if (eq.some(function (x) { return !x || !x.lhs; })) return null;
    var uses = function (x, y) { return x.rhs.indexOf(y.lhs) !== -1; };
    var main = [eq[0]];
    eq.slice(1).forEach(function (x) {
      if (main.some(function (m) { return uses(x, m); }) && !main.some(function (m) { return uses(m, x); })) main.push(x);
    });
    var parts = [], grew = true;
    while (grew) {
      grew = false;
      eq.forEach(function (x) {
        if (main.indexOf(x) !== -1 || parts.indexOf(x) !== -1) return;
        if (main.concat(parts).some(function (m) { return uses(m, x); })) { parts.push(x); grew = true; }
      });
    }
    var rest = eq.filter(function (x) { return main.indexOf(x) === -1 && parts.indexOf(x) === -1; });
    var shown = eq.length - parts.length;
    if (parts.length < 3 || parts.length < shown) return null; // fold only when most of the block is inputs
    // keep the order of the documentation; anything unrelated stays with the formula
    return { main: eq.filter(function (x) { return main.indexOf(x) !== -1 || rest.indexOf(x) !== -1; }).map(function (x) { return x.v; }),
             parts: eq.filter(function (x) { return parts.indexOf(x) !== -1; }).map(function (x) { return x.v; }) };
  }
  // A documented formula is often one long line: the variant's name, several equations joined
  // by ", and" and a closing "with ..." in words. On a phone that wraps into a block nobody can
  // read, so each variant gets its name as a heading, each equation its own line and the words
  // their own sentence.
  function splitTex(t) {
    var blocks = String(t).split(/\\\]\s*\\\[/).map(function (b) { return b.replace(/^\s*\\\[|\\\]\s*$/g, '').trim(); }).filter(Boolean);
    return blocks.map(function (src) {
      var v = { name: '', eqs: [], notes: [] };
      var m = src.match(/^\\text\{([^{}]+?):\}\s*(\\;)*\s*/);
      if (m) { v.name = m[1]; src = src.slice(m[0].length); }
      // split at ",\;\;" outside braces and brackets
      var parts = [], depth = 0, start = 0;
      for (var i = 0; i < src.length; i++) {
        var c = src.charAt(i);
        if (c === '{' || c === '(' || c === '[') depth++;
        else if (c === '}' || c === ')' || c === ']') depth--;
        else if (depth === 0 && src.substr(i, 5) === ',\\;\\;') { parts.push(src.slice(start, i)); start = i + 5; i += 4; }
      }
      parts.push(src.slice(start));
      parts.forEach(function (p) {
        p = p.trim().replace(/^\\text\{and\}\s*(\\;)*\s*/, '').trim();
        if (!p) return;
        // an explanation in words ("with RS the ratio of ...", "for skewed returns, with γ3 ...")
        if (/^\\text\{\s*(with|for|where)\b/.test(p)) v.notes.push(mixed(p));
        // a piece without an equals sign continues the equation before it ("else 0", the rest of a list)
        else if (v.eqs.length && !/=/.test(p)) v.eqs[v.eqs.length - 1] += ',\\;\\; ' + p;
        else v.eqs.push(p);
      });
      return v;
    });
  }

  // TeX that is mostly words, as a sentence with only the symbols typeset: \text{with } \gamma_{3} \text{ the skewness}
  // becomes "With \(\gamma_{3}\) the skewness"
  function mixed(tex) {
    var out = [], i = 0, rest = '';
    var math = function () {
      var m = rest.replace(/^(\s|\\[;,:!]|,)+|(\s|\\[;,:!])+$/g, '');
      var lead = /^\s*,/.test(rest) ? ', ' : ' ';
      if (/^[.,;:]+$/.test(m)) out.push(m + ' ');
      else if (m) out.push(lead + '\\(' + m + '\\) ');
      else if (/,/.test(rest)) out.push(', ');
      rest = '';
    };
    var level = 0;
    while (i < tex.length) {
      if (level === 0 && tex.substr(i, 6) === '\\text{') {
        math();
        var depth = 1, j = i + 6;
        while (j < tex.length && depth) { if (tex.charAt(j) === '{') depth++; else if (tex.charAt(j) === '}') depth--; j++; }
        out.push(tex.slice(i + 6, j - 1).replace(/\\_/g, '_').replace(/\\%/g, '%'));
        i = j;
      } else {
        var c = tex.charAt(i);
        if (c === '{' && tex.charAt(i - 1) !== '\\') level++;
        else if (c === '}' && tex.charAt(i - 1) !== '\\') level--;
        rest += c;
        i++;
      }
    }
    math();
    var text = out.join('').replace(/\s+/g, ' ').replace(/\s+([,.;)])/g, '$1').replace(/\(\s+/g, '(').trim();
    return cap(text) + (/[.)]$/.test(text) ? '' : '.');
  }

  function drawCharts(box) {
    if (window.ftCharts) window.ftCharts.show(box);
    else window.addEventListener('load', function () { if (window.ftCharts) window.ftCharts.show(box); });
  }

  // ---- Finance Toolkit methods, read from their documentation page ------------------------------------
  function fetchDoc(d) {
    function get(url) { return fetch(url).then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); }); }
    return get(d.u + '.html').catch(function () { return get(d.u); }).then(function (html) {
      var page = new DOMParser().parseFromString(html, 'text/html');
      var content = page.querySelector('.page__content');
      if (!content) throw new Error('no content');
      var explain = [], formulas = [], flow = [], design = [], lead = '', intro = '', read = '';
      var nodes = Array.prototype.slice.call(content.childNodes);
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        // a page with an illustration: its drawing, table of terms, coloured formula and steps come over
        // as they are (the same styles draw them here)
        if (n.nodeType === 1 && n.matches('.docs-ill, .docs-ill-terms, .docs-ill-formula, .docs-ill-steps')) {
          flow.push({ node: n });
          if (n.matches('.docs-ill-terms, .docs-ill-formula')) design.push(n);
          continue;
        }
        var beside = n.nodeType === 1 && n.nextElementSibling;
        // the sentence that introduces the chart stays with the chart
        if (beside && beside.classList.contains('docs-ill-chart')) break;
        if (beside && beside.classList.contains('docs-ill')) { lead = n.outerHTML; flow.push({ html: lead }); continue; }
        // after how to read the metric the page goes on with its background, a link away
        if (read && n.nodeType === 1 && n.tagName === 'P' && !/:$/.test(read)) break;
        if (n.nodeType === 1 && (n.id === 'formula' || n.id === 'interpretation') && n.tagName !== 'P') continue;  // the text goes on under them
        if (n.nodeType === 1 && (n.classList.contains('docs-example') || /^H[1-6]$/.test(n.tagName) || n.classList.contains('docs-next'))) break;
        if (n.nodeType === 3) {
          var t = n.textContent.trim();
          if (/^\\\[/.test(t)) { formulas.push(t); flow.push({ tex: t }); }
          continue;
        }
        if (n.nodeType !== 1) continue;
        var txt = n.textContent.trim();
        if (n.tagName === 'P' && /^\\\[/.test(txt)) { formulas.push(txt); flow.push({ tex: txt }); continue; }
        if (n.tagName === 'P' && /^Also known as/.test(txt)) { explain.push({ aka: n.innerHTML }); continue; }
        if (n.tagName === 'P' && /formula is as follows|formulas? (are|is):?$|^the formula/i.test(txt)) { flow.push({ html: n.outerHTML }); continue; }
        if (n.tagName === 'P' || n.tagName === 'UL' || n.tagName === 'OL') {
          explain.push({ html: n.outerHTML, list: n.tagName !== 'P' });
          if (read || n.id === 'interpretation') read = txt;
          flow.push({ html: n.outerHTML });
        }
      }
      var chartBox = content.querySelector('.docs-ill-chart'), before = chartBox && chartBox.previousElementSibling;
      if (before && before.tagName === 'P') intro = before.innerHTML;
      var ex = content.querySelector('.docs-example');
      var result = null, label = '';
      if (ex) {
        var lab = ex.querySelector('.docs-example__label');
        label = lab ? lab.textContent.trim() : '';
        // the result sits inside the example card or right after it, up to the next heading
        var around = Array.prototype.slice.call(ex.children);
        for (var s = ex.nextElementSibling; s && !/^H[1-6]$/.test(s.tagName) && !s.classList.contains('docs-next'); s = s.nextElementSibling) around.push(s);
        var res = null;
        around.some(function (c) { res = c.matches('.docs-result') ? c : c.querySelector('.docs-result'); return res; });
        if (res) {
          result = { chart: res.querySelector('.ft-chart'), table: res.querySelector('.docs-output') };
        } else {
          var after = false, parts = [];
          around.forEach(function (c) {
            if (after) parts.push(c);
            if (c.tagName === 'P' && /^Which returns/.test(c.textContent.trim())) after = true;
          });
          if (parts.length) result = { table: parts };
        }
      }
      var shown = content.querySelector('.docs-ill-chart');
      if (shown) result = { chart: shown.querySelector('.ft-chart'), table: shown.querySelector('.docs-ill-table__result') || shown.querySelector('.docs-output') };
      var h1 = page.querySelector('.page__title');
      return { u: d.u, title: h1 ? h1.textContent.trim() : '', explain: explain, formulas: formulas, flow: flow, design: design, lead: lead, intro: intro, label: label, result: result,
        code: content.querySelector('[data-panel="python"].ft-chart-panel .highlight') };
    });
  }

  // a part of a docs page, here; formulas that are folded away are typeset when opened
  function design(node) {
    var n = document.importNode(node, true);
    if (n.tagName === 'DETAILS') n.addEventListener('toggle', function () {
      if (!n.open || n.dataset.done) return;
      n.dataset.done = '1';
      typeset(n);
    });
    return n;
  }

  function playDoc(body, it, doc) {
    var d = it.doc;
    var asof = 'Saved answer from the documentation';
    var args = callArgs(d.a);
    return runTools(body, [{ tool: d.tool || 'search_metrics', detail: callLine(docLine(doc.title || d.t, args), [['indicator', d.i]].concat(args)) }], doc.code).then(function () {
      // the documentation's own text, in its order, each formula where the text introduces it
      var flow = doc.flow || [];
      var first = flow[0] && flow[0].html ? flow[0] : null;
      var chain = Promise.resolve();
      if (first) {
        var p = el('p', 'mcpc-answer');
        body.appendChild(p);
        var inner = el('div', null, first.html).firstChild;
        chain = type(p, inner && inner.tagName === 'P' ? inner.innerHTML : first.html).then(function () { mathIn(p); });
      }
      return chain.then(function () {
        var steps = Promise.resolve();
        flow.slice(first ? 1 : 0).forEach(function (x) {
          steps = steps.then(function () {
            var n = x.node ? design(x.node) : x.tex ? formulaBlock(x.tex) : el('div', 'mcpc-prose', x.html);
            return appear(body, n).then(function () { if (x.tex) typeset(n); else if (n.tagName !== 'DETAILS') mathIn(n); });
          });
        });
        return steps;
      });
    }).then(function () {
      var aka = doc.explain.filter(function (x) { return x.aka; })[0];
      if (aka) body.appendChild(el('p', 'mcpc-aka', aka.aka));
      if (!doc.result) return;
      var box = el('div', 'mcpc-result');
      // the docs page says what the chart shows; without that, a plain label
      if (doc.intro) { box.appendChild(el('p', 'mcpc-answer mcpc-result__intro', doc.intro)); mathIn(box); }
      else box.appendChild(el('p', 'mcpc-label', '<i class="fas fa-chart-simple" aria-hidden="true"></i> ' + esc(doc.label.replace(/^Example/, 'Result') || 'Result')));
      if (doc.result.chart) {
        var chart = document.importNode(doc.result.chart, true);
        chart.ftShown = false;
        box.appendChild(chart);
      }
      var table = doc.result.table;
      if (table) {
        var wrap = el('div', 'mcpc-table');
        (Array.isArray(table) ? table : [table]).forEach(function (t) { wrap.appendChild(document.importNode(t, true)); });
        if (doc.result.chart) {
          var tog = el('button', 'mcpc-action mcpc-table__toggle', '<i class="fas fa-table" aria-hidden="true"></i><span>Show the table</span>');
          tog.type = 'button';
          wrap.hidden = true;
          tog.addEventListener('click', function () {
            wrap.hidden = !wrap.hidden;
            tog.querySelector('span').textContent = wrap.hidden ? 'Show the table' : 'Hide the table';
          });
          box.appendChild(tog);
        }
        box.appendChild(wrap);
      }
      body.appendChild(box);
      drawCharts(box);
      if (doc.result.chart) return chartSpec(doc.result.chart).then(function (spec) {
        var got = spec && returned(spec);
        var step = body.querySelector('.mcpc-tools li');
        if (got && got.text && step) addReturned(step, esc(got.text));
        if (got && got.to) asof = 'Saved answer, data to ' + got.to;
        var said = !doc.intro && spec && takeaway(spec, doc.title || d.i);
        if (!said) return;
        var p = el('p', 'mcpc-answer');
        body.appendChild(p);
        return type(p, esc(said));
      }, function () {});
    }).then(function () {
      var link = el('a', 'mcpc-action', '<i class="fas fa-book" aria-hidden="true"></i><span>Documentation</span>');
      link.href = d.u;
      body.appendChild(actions(d.q, link, asof, 'ft'));
    });
  }

  // ---- what a tool call returned, read from the chart's own numbers ------------------------------------------
  var specs = {};
  function chartSpec(box) {
    var src = box.getAttribute('data-src'), id = box.getAttribute('data-chart');
    if (src === 'inline') {
      try { return Promise.resolve(JSON.parse(box.querySelector('script[type="application/json"]').textContent)); } catch (e) { return Promise.resolve(null); }
    }
    if (!src || !id) return Promise.resolve(null);
    specs[src] = specs[src] || getJSON(src);
    return specs[src].then(function (d) { return d.charts && d.charts[id]; });
  }
  var MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ');
  var TIME = /^\d{4}(-\d\d(-\d\d( \d\d:\d\d)?)?|Q[1-4])?$/;
  // "in 2025", "in Q3 2026", "in Sep 2026", "on 19 Nov 2025"
  function when(x) {
    var m = String(x).match(/^(\d{4})-(\d\d)(?:-(\d\d))?(?: (\d\d:\d\d))?$/);
    if (m) return (m[3] ? 'on ' + +m[3] + ' ' : 'in ') + MONTHS[+m[2] - 1] + ' ' + m[1] + (m[4] ? ' at ' + m[4] : '');
    m = String(x).match(/^(\d{4})Q([1-4])$/);
    return 'in ' + (m ? 'Q' + m[2] + ' ' + m[1] : String(x));
  }
  function since(x) { return when(x).replace(/^(in|on) /, ''); }
  function num(v) { return typeof v === 'number' && isFinite(v); }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  // companies, funds and countries are compared with each other; different measures
  // (gross and net margin, price and volume) are each described on their own
  var COUNTRIES = /^(United States|United Kingdom|Euro Area|Germany|France|Netherlands|Japan|China|India|Canada|Australia|Italy|Spain|Switzerland|Sweden|Norway|Denmark|Belgium|Austria|Ireland|Portugal|Finland|Poland|Greece|Brazil|Mexico|South Korea|Korea|New Zealand|South Africa|Turkey|Israel|Chile|Colombia|Indonesia|Czechia|Czech Republic|Hungary|Iceland|Luxembourg|Slovakia|Slovenia|Estonia|Latvia|Lithuania|Argentina|Russia|Saudi Arabia|Singapore|Hong Kong|Taiwan|Thailand|Malaysia|Philippines|Vietnam|World|OECD)$/;
  function entities(series) {
    return series.every(function (s) { return s.name === 'Benchmark' || /^[A-Z0-9^][A-Z0-9.^=\-]{0,11}$/.test(s.name) || COUNTRIES.test(s.name); });
  }

  // Tabs (one country or company per tab, often in its own currency) get one sentence that names
  // every tab, so the line under the chart holds for each tab and not only for the first.
  function tabsTakeaway(spec, title) {
    var tabs = (spec.tabs || []).filter(function (t) { return t && t.series && t.x && t.x.length; });
    if (!tabs.length) return '';
    var name = String(title).replace(/^The /, '');
    var rows = tabs.map(function (t) {
      var s = t.series.filter(function (x) { return !x.reference && x.name !== 'Benchmark' && (x.data || []).some(num); });
      if (s.length !== 1 || !t.x.every(function (v) { return TIME.test(v); })) return null;
      var d = s[0].data, j = -1, k = d.findIndex(num);
      for (var i = d.length - 1; i >= 0; i--) if (num(d[i])) { j = i; break; }
      return j > k ? { label: t.label, last: d[j], first: d[k], xj: t.x[j], xk: t.x[k], spec: t } : null;
    });
    if (tabs.length > 1 && rows.every(Boolean)) {
      var same = rows.every(function (r) { return r.xj === rows[0].xj && r.xk === rows[0].xk; });
      var and = function (a) { return a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] : a[0]; };
      if (same) return cap(when(rows[0].xj)) + ', ' + name + ' was ' + and(rows.map(function (r) { return fmtFor(r.spec)(r.last) + ' for ' + r.label; })) +
        ', against ' + and(rows.map(function (r) { return fmtFor(r.spec)(r.first); })) + ' ' + when(rows[0].xk) + '.';
      return cap(name) + ' was ' + and(rows.map(function (r) { return fmtFor(r.spec)(r.last) + ' for ' + r.label + ' ' + when(r.xj); })) + '.';
    }
    var one = takeaway(tabs[0], title);
    return one && tabs.length > 1 ? 'For ' + tabs[0].label + ': ' + one : one;
  }
  function fmtFor(spec) {
    return function (v) {
      if (spec.format === 'percent') return (v * 100).toFixed(Math.abs(v) < 0.1 ? 2 : 1) + '%';
      var a = Math.abs(v);
      return a >= 1000 ? Math.round(v).toLocaleString('en-US') : a >= 10 ? v.toFixed(1) : a >= 0.1 ? v.toFixed(2) : v.toPrecision(2);
    };
  }
  // a sentence that answers the question from the example's chart: who came out highest and
  // lowest in the last period, or how a single series moved over the whole period
  function takeaway(spec, title) {
    if (spec.type === 'tabs') return tabsTakeaway(spec, title);
    if (!spec || !spec.series || !spec.x || !spec.x.length) return '';
    var x = spec.x, time = x.every(function (v) { return TIME.test(v); });
    var series = spec.series.filter(function (s) { return !s.reference && s.name !== 'Benchmark' && (s.data || []).some(num); });
    if (!series.length || !time) return '';
    var f = function (v) {
      if (spec.format === 'percent') return (v * 100).toFixed(Math.abs(v) < 0.1 ? 2 : 1) + '%';
      var a = Math.abs(v);
      return a >= 1000 ? Math.round(v).toLocaleString('en-US') : a >= 10 ? v.toFixed(1) : a >= 0.1 ? v.toFixed(2) : v.toPrecision(2);
    };
    var name = String(title).replace(/^The /, '');
    var lastAt = function (s) { for (var i = s.data.length - 1; i >= 0; i--) if (num(s.data[i])) return i; return -1; };
    if (series.length > 1 && entities(series)) {
      var i = Math.max.apply(null, series.map(lastAt));
      var at = series.filter(function (s) { return num(s.data[i]); }).sort(function (a, b) { return b.data[i] - a.data[i]; });
      if (at.length < 2) return '';
      var top = at[0], low = at[at.length - 1];
      var avg = function (s) { var v = s.data.filter(num); return v.reduce(function (a, b) { return a + b; }, 0) / v.length; };
      var best = series.slice().sort(function (a, b) { return avg(b) - avg(a); })[0];
      var out = cap(when(x[i])) + ', ' + top.name + ' had the highest ' + name + ' (' + f(top.data[i]) + ') and ' + low.name + ' the lowest (' + f(low.data[i]) + ').';
      if (x.length > 2) out += best === top ? ' ' + best.name + ' also had the highest average over the whole period, ' + f(avg(best)) + '.'
        : ' Over the whole period, ' + best.name + ' had the highest average, ' + f(avg(best)) + '.';
      return out;
    }
    var s0 = series[0], j = lastAt(s0), k = s0.data.findIndex(num);
    if (series.length === 1 && j > k) {
      var hi = k;
      for (var m = k; m <= j; m++) if (num(s0.data[m]) && s0.data[m] > s0.data[hi]) hi = m;
      return cap(name) + ' was ' + f(s0.data[j]) + ' ' + when(x[j]) + ', against ' + f(s0.data[k]) + ' ' + when(x[k]) +
        (hi !== j && hi !== k ? ', with a high of ' + f(s0.data[hi]) + ' ' + when(x[hi]) : '') + '.';
    }
    return '';
  }

  // what the tool call gave back: how many values, for what, over which period
  function returned(spec) {
    if (spec.type === 'tabs') spec = spec.tabs[0];
    var n = 0, x = spec.x || [], per = '', to = '';
    if (spec.type === 'ta' && spec.ohlc) {
      // the chart opens on its last days (zoom); the count of the call itself is in its limit
      return { text: '', to: since(spec.x[spec.x.length - 1]) };
    } else if (spec.type === 'heatmap' && spec.values) {
      return { text: 'a table of ' + spec.y.length + ' rows × ' + spec.x.length + ' columns' };
    } else if (spec.type === 'coef') {
      n = (spec.coef || []).filter(num).length;
      per = n === 1 ? 'estimate' : 'estimates';
      return n ? { text: n + ' ' + per + ' with ' + (n === 1 ? 'its' : 'their') + ' confidence interval' } : null;
    } else if (spec.series) {
      var series = spec.series.filter(function (s) { return !s.reference; });
      series.forEach(function (s) { n += (s.data || []).filter(num).length; });
      var time = x.length && x.every(function (v) { return TIME.test(v); });
      var unit = !time ? '' : /Q/.test(x[0]) ? 'quarter' : /^\d{4}$/.test(x[0]) ? 'year' : /^\d{4}-\d\d$/.test(x[0]) ? 'month' : / /.test(x[0]) ? 'hour' : 'day';
      var plural = function (k, w) { return k + ' ' + w + (k === 1 ? '' : 's'); };
      var what = series.every(function (s) { return COUNTRIES.test(s.name); }) ? 'countries'
        : entities(series) ? 'tickers' : 'measures';
      var rows = unit ? plural(x.length, unit) : x.length + ' rows';
      if (series.length > 1) per = series.length + ' ' + what + ' × ' + rows;
      else if (unit) per = rows;
    }
    if (!n) return null;
    if (x.length && x.every(function (v) { return TIME.test(v); })) to = since(x[x.length - 1]);
    return { text: n.toLocaleString('en-US') + ' values' + (per ? ' (' + per + ')' : ''), to: to };
  }


  // inline formulas in the explanation, \( ... \), as the docs pages write them
  function hasTex(s) { return /\\\(|\\\[/.test(s); }
  function mathIn(node) { if (hasTex(node.textContent)) typeset(node); }
  // formulas are drawn with MathJax, loaded the first time one is shown and set up as on the docs
  // pages (_includes/head/custom.html)
  var mathjax = null;
  function typeset(node) {
    if (!mathjax) {
      mathjax = new Promise(function (resolve, reject) {
        if (window.MathJax && window.MathJax.typesetPromise) return resolve();
        var s = document.createElement('script');
        s.src = 'https://cdn.jsdelivr.net/npm/mathjax@4.1.3/tex-chtml.js';
        s.async = true;
        s.onload = function () { window.MathJax.startup.promise.then(resolve, reject); };
        s.onerror = reject;
        document.head.appendChild(s);
      });
    }
    mathjax.then(function () { return window.MathJax.typesetPromise([node]); }).then(follow).catch(function () {});
  }

  // ---- Finance Database answers ----------------------------------------------------------------------
  function argList(args) {
    return Object.keys(args).map(function (k) {
      var v = args[k];
      return [k, typeof v === 'object' ? JSON.stringify(v) : String(v)];
    });
  }
  // the filters of a search in words: "Netherlands, Semiconductors, primary listings only"
  function fdLine(args) {
    if (args.selection) return 'The values of ' + args.selection.replace(/_/g, ' ') + (args.asset_class ? ' for ' + args.asset_class : '');
    return fdFilters(args).map(function (f) { return f.replace(/^\w+ = /, ''); }).join(', ') || 'Every asset class';
  }
  // what the database holds for the asset class searched, before the result
  function fdIntro(a) {
    var x = a.args;
    switch (a.tool) {
      case 'equities':
        if (x.query && !x.country) return 'The Finance Database holds every listing of a company: its home listing, foreign listings in other currencies and depositary receipts. A search by name returns them all, each with its exchange and currency.';
        return 'The Finance Database classifies every company in three layers: 11 sectors, 25 industry groups and 75 industries. It also records where the company is headquartered, the exchanges it is listed on and its market cap tier' +
          (x.market_cap ? ', from Nano Cap to Mega Cap, which starts at $200 billion (Large Cap starts at $10 billion)' : '') + '. ' +
          (x.only_primary_listing ? 'Keeping only primary listings counts each company once, at its home exchange.' : 'A company listed on several exchanges appears once for every listing.');
      case 'search_instruments':
        return 'A search compares the name, ticker and ISIN of every instrument in all five asset classes at once. One company often has many listings: its home listing, foreign listings in other currencies and depositary receipts.';
      case 'etfs':
        return 'Every ETF in the Finance Database has a category, a family (its issuer, such as iShares or Vanguard) and the exchange and currency it trades in. A fund listed on several exchanges appears once for every listing.';
      case 'indices':
        return 'Indices are found by name and come with the currency and the exchange they are quoted on. The same index often appears several times, once for each currency or variant it is calculated in.';
      case 'currencies':
        return 'Currency pairs follow the notation of Yahoo Finance: the base currency, the quote currency and =X. EURUSD=X is the price of one euro in US dollars.';
      case 'cryptos':
        return 'Every cryptocurrency is listed once for each currency it is quoted in, written as the coin, a dash and the currency, such as BTC-USD.';
      case 'show_options':
        return 'Before it filters, the server can list the exact values a field takes, so a question uses the database\'s own categories instead of a guess.';
      default:
        return 'The server can also describe the database itself: which asset classes it holds and which fields each one can be filtered on.';
    }
  }
  var EXCHANGES = { NMS: 'Nasdaq', NGM: 'Nasdaq', NCM: 'Nasdaq', NYQ: 'NYSE', ASE: 'NYSE American', PCX: 'NYSE Arca', BTS: 'Cboe BZX' };
  function fdFilters(args) {
    var out = [];
    (function add(o) {
      Object.keys(o).forEach(function (k) {
        var v = o[k];
        if (k === 'show_columns' || k === 'limit' || k === 'offset') return;
        if (v && typeof v === 'object') return add(v);
        if (k === 'only_primary_listing') { if (v) out.push('primary listings only'); return; }
        if (k === 'exchange') v = String(v).split(',').map(function (e) { return EXCHANGES[e] || e; })
          .filter(function (e, i, all) { return all.indexOf(e) === i; }).join(', ');
        out.push(k + ' = ' + String(v).replace(/,(?=\S)/g, ', '));
      });
    })(args);
    return out;
  }
  function playFd(body, a) {
    return runTools(body, [{ tool: a.tool, detail: callLine(fdLine(a.args), argList(a.args)) }], a.py && el('code', null, a.py)).then(function () {
      var step = body.querySelector('.mcpc-tools li span');
      var n = a.total || (a.values && a.values.length);
      if (step && n) addReturned(step.parentNode, n.toLocaleString('en-US') + (a.total ? (n === 1 ? ' match' : ' matches') : ' values') +
        (a.rows && a.total > a.rows.length ? ', the first ' + a.rows.length + ' on this page' : ''));
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, esc(fdIntro(a)));
    }).then(function () {
      var f = fdFilters(a.args);
      if (f.length) return appear(body, filters(f));
    }).then(function () {
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, esc(a.lead));
    }).then(function () {
      if (!a.chart) return;
      // the chart counts every match, not only the rows shown
      var box = el('div', 'mcpc-result');
      var chart = el('div', 'ft-chart', '<div class="ft-chart__loading" aria-hidden="true"></div>');
      chart.setAttribute('data-chart', a.chart);
      chart.setAttribute('data-src', root.getAttribute('data-fd'));
      chart.setAttribute('role', 'figure');
      chart.setAttribute('aria-label', 'All ' + a.total + ' matches by ' + a.by);
      box.appendChild(chart);
      body.appendChild(box);
      drawCharts(box);
      return wait(200);
    }).then(function () {
      var box = el('div', 'mcpc-result');
      if (a.rows) {
        var cols = a.columns.filter(function (c) { return c !== 'asset_class'; });
        var head = cols.map(function (c) { return '<th>' + esc(c.replace(/_/g, ' ')) + '</th>'; }).join('');
        var rows = a.rows.map(function (r) {
          return '<tr>' + cols.map(function (c) { return '<td>' + esc(r[c] == null ? '' : r[c]) + '</td>'; }).join('') + '</tr>';
        }).join('');
        box.appendChild(el('div', 'mcpc-table', '<table><thead><tr>' + head + '</tr></thead><tbody>' + rows + '</tbody></table>'));
        if (a.total > a.rows.length) box.appendChild(el('p', 'mcpc-more', 'The first ' + a.rows.length + ' of ' + a.total.toLocaleString('en-US') + '. The server returns the rest page by page.'));
      } else if (a.values) {
        var vals = el('div', 'mcpc-values');
        a.values.forEach(function (v) { vals.appendChild(el('span', null, esc(v))); });
        box.appendChild(vals);
      } else if (a.md) {
        box.appendChild(el('div', 'mcpc-table', mdTable(a.md)));
      }
      return appear(body, box);
    }).then(function () {
      var link = el('a', 'mcpc-action', '<i class="fas fa-magnifying-glass" aria-hidden="true"></i><span>Explorer</span>');
      link.href = '/projects/financedatabase/explorer';
      body.appendChild(actions(a.q, link, 'Saved answer from ' + fdAsof, 'fd'));
    });
  }
  function mdTable(md) {
    var lines = md.split('\n').filter(function (l) { return /^\|/.test(l.trim()); });
    var cells = function (l) { return l.trim().replace(/^\||\|$/g, '').split('|').map(function (c) { return esc(c.trim()).replace(/`([^`]+)`/g, '<code>$1</code>'); }); };
    if (lines.length < 2) return '<pre>' + esc(md) + '</pre>';
    var head = cells(lines[0]).map(function (c) { return '<th>' + c + '</th>'; }).join('');
    var body = lines.slice(2).map(function (l) { return '<tr>' + cells(l).map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('');
    return '<table><thead><tr>' + head + '</tr></thead><tbody>' + body + '</tbody></table>';
  }

  // ---- input ------------------------------------------------------------------------------------------
  function resize() {
    // one line high, growing with the question up to 200px
    input.style.height = 'auto';
    if (input.value) input.style.height = Math.min(input.scrollHeight, 200) + 'px';
    if (!busy) send.disabled = !input.value.trim();
  }
  input.addEventListener('input', function () { resize(); showMatches(); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown' && !matchBox.hidden) { if (movePick(1)) e.preventDefault(); }
    else if (e.key === 'ArrowUp' && !matchBox.hidden) { if (movePick(-1)) e.preventDefault(); }
    else if (e.key === 'Escape') { matchBox.hidden = true; }
    else if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
      e.preventDefault();
      if (picked >= 0 && shown[picked]) ask(shown[picked].it.q, shown[picked].it);
      else if (!busy) ask(input.value.trim());
    }
  });
  input.addEventListener('blur', function () { setTimeout(function () { matchBox.hidden = true; }, 120); });
  input.addEventListener('focus', showMatches);
  form.addEventListener('submit', function (e) { e.preventDefault(); if (busy) halt(); else ask(input.value.trim()); });

  // server switch
  Array.prototype.forEach.call(root.querySelectorAll('.mcpc-switch button'), function (b) {
    b.addEventListener('click', function () {
      var s = b.getAttribute('data-server');
      if (s === server) return;
      clear();
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
      setServer(s);
    });
  });

  // sidebar (a drawer on narrow screens) and new chat
  var menuBtn = $('.mcpc-bar__menu');
  function closeSide() { root.classList.remove('mcpc--side-open'); menuBtn.setAttribute('aria-expanded', 'false'); }
  Array.prototype.forEach.call(root.querySelectorAll('[data-act="side"]'), function (b) {
    b.addEventListener('click', function () {
      var openNow = !root.classList.contains('mcpc--side-open');
      root.classList.toggle('mcpc--side-open', openNow);
      menuBtn.setAttribute('aria-expanded', openNow ? 'true' : 'false');
    });
  });
  // a tap next to the open list, or Escape, closes it
  root.addEventListener('click', function (e) { if (e.target === root) closeSide(); });
  root.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeSide(); });
  $('[data-act="new"]').addEventListener('click', function () {
    clear();
    topic = null;
    renderWelcome();
    closeSide();
    try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    input.focus();
  });

  // on the chat page the window fills the screen under the site header
  var page = root.parentNode && root.parentNode.classList.contains('mcpc-page');
  function fit() {
    var pad = parseFloat(getComputedStyle(root.parentNode).paddingBottom) || 0;
    var room = Math.floor(window.innerHeight - root.getBoundingClientRect().top - window.pageYOffset - pad);
    root.style.height = Math.max(480, room) + 'px';
    // when the chat fits, the page itself has nothing to scroll to (only very short screens scroll)
    document.documentElement.classList.toggle('mcpc-fits', room >= 480);
  }
  if (page) {
    fit();
    // measure again once the header has its final height (web fonts, the logo) and whenever
    // the screen changes (rotation, the phone's address bar), so the page never scrolls to nothing
    window.addEventListener('resize', fit);
    window.addEventListener('load', fit);
    if (window.visualViewport) window.visualViewport.addEventListener('resize', fit);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
    var head = document.querySelector('.masthead');
    if (head && window.ResizeObserver) new ResizeObserver(fit).observe(head);
  }

  // a link to another page (the documentation, the MCP setup) opens in a new tab, so the
  // conversation stays where it is
  root.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || a.target) return;
    var url = new URL(a.href, location.href);
    if (url.origin === location.origin && url.pathname === location.pathname) return;
    a.target = '_blank';
    a.rel = 'noopener';
  });

  // start; a link to #<id> plays that question once everything is loaded
  setServer(server);
  if (page && window.matchMedia && window.matchMedia('(pointer: fine)').matches) input.focus({ preventScroll: true });
  if (location.hash.length > 1) {
    var id = decodeURIComponent(location.hash.slice(1));
    ready.then(function () {
      var it = items.filter(function (x) { return x.id === id; })[0];
      var part = !it && id.match(/^(art-.+)\.(\d+)$/);
      if (part) {
        // one chart of an article
        it = items.filter(function (x) { return x.id === part[1]; })[0];
        if (!it) return;
        if (!inPool(it)) setServer(it.server);
        return fetchArticle(it.article).then(function (d) { if (d.parts[part[2] - 1]) it = articlePart(it, d, part[2] - 1); ask(it.q, it); });
      }
      if (!it) return;
      if (!inPool(it)) setServer(it.server);
      ask(it.q, it);
    });
  }
})();
