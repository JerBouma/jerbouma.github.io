/*
 * The playground on /projects/mcp-chat (?server=ft or fd picks the server it starts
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
 *
 * The conversations that use both servers are woven into either server's list.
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
  if (!SERVERS[server]) server = 'ft';
  var busy = false;
  var jump = $('.mcpc-jump');
  var RECENT_KEY = 'mcpc-recent';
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
    'many very really one two vs versus up down out if so as good compute calculate calculated explain mean').split(' ');
  var stop = {};
  STOP.forEach(function (w) { stop[w] = true; });
  var SYN = { holland: 'netherlands', dutch: 'netherlands', chip: 'semiconductor', chipmaker: 'semiconductor',
    stock: 'company', share: 'company', firm: 'company', fed: 'federal', profitable: 'profitability', profit: 'profitability',
    diversifier: 'diversify', diversification: 'diversify', listed: 'listing', traded: 'listing', trading: 'listing',
    ticker: 'symbol', pe: 'earning', crypto: 'cryptocurrency', coin: 'cryptocurrency', forex: 'currency', fx: 'currency',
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
    it.twords = it.kind === 'docs' ? uniq(tokens(it.title)) : [];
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
      if (it.set[t]) { hit += w; hits++; seen[t] = true; return; }
      var x = it.words.filter(function (x) { return near(t, x); })[0];
      if (x) { hit += 0.8 * w; hits++; seen[x] = true; }
    });
    var s = total ? hit / total : 0;
    // a short question that the query covers beats a long one that also mentions it
    var qt = 0, qh = 0;
    it.qwords.forEach(function (t) { var w = idf(t); qt += w; if (seen[t]) qh += w; });
    if (qt) s = 0.85 * s + 0.15 * (qh / qt);
    // "what is the Sharpe ratio" asks for the Sharpe Ratio page
    if (it.twords.length && it.twords.every(function (t) { return seen[t] || q.indexOf(t) >= 0; })) s += 0.12;
    // the long examples win a tie, but a lookup on the picked server beats a conversation
    // that combines both
    if (it.kind === 'featured' && it.server === server) s *= 1.08;
    if (q.length >= 3 && hits < 2) s = Math.min(s, ANSWER - 0.01);  // one shared word is a hint, not a match
    return s;
  }
  function rank(text, all) {
    var q = tokens(text);
    if (!q.length) return [];
    return items.filter(function (it) { return all || inPool(it); })
      .map(function (it) { return { it: it, score: score(q, it) }; })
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
    }).catch(function () {})
  ]).then(function () {
    df = {};
    items.forEach(prepare);
    renderTopics();
    renderRecent();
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
    Array.prototype.forEach.call(root.querySelectorAll('.mcpc-side__cta, .mcpc-bar__live'), function (a) { a.setAttribute('href', install(s)); });
    renderList();
    renderRecent();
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
  // the chats of this reader, newest first, as in the chat apps' sidebar; reopening one
  // shows the answer at once
  var recent = [];
  try { recent = JSON.parse(localStorage.getItem(RECENT_KEY) || '[]').filter(function (x) { return x && x.id && x.q; }); } catch (e) {}
  function remember(text, it) {
    recent = [{ id: it.id, q: text }].concat(recent.filter(function (x) { return x.id !== it.id; })).slice(0, 8);
    try { localStorage.setItem(RECENT_KEY, JSON.stringify(recent)); } catch (e) {}
    renderRecent();
  }
  function renderRecent() {
    var list = $('.mcpc-recent');
    list.innerHTML = '';
    recent.forEach(function (x) {
      var it = byId(x.id);
      if (!it) return;
      list.appendChild(sideButton('fa-message', x.q, function () {
        clear();
        if (!inPool(it)) setServer(it.server);
        instant = true;
        ask(x.q, it);
      }, ['data-id', it.id]));
    });
    $('.mcpc-recent-label').hidden = !list.children.length;
    markActive();
  }
  function byId(id) { return items.filter(function (x) { return x.id === id; })[0]; }
  function topics() {
    var seen = {}, out = [];
    pool().forEach(function (it) {
      if (!it.topic) return;
      if (!seen[it.topic]) { seen[it.topic] = { name: it.topic, n: 0, server: it.server, icon: it.icon }; out.push(seen[it.topic]); }
      seen[it.topic].n++;
    });
    var rank = function (t) { var i = TOPIC_ORDER.indexOf(t.name); return i < 0 ? 99 : i; };
    return out.sort(function (a, b) { return rank(a) - rank(b); });
  }
  function renderTopics() {
    var list = $('.mcpc-topics');
    list.innerHTML = '';
    topics().forEach(function (t) {
      var li = sideButton(t.icon || 'fa-folder', t.name, function () { showTopic(t.name); }, ['data-topic', t.name]);
      li.querySelector('button').appendChild(el('small', 'mcpc-count', String(t.n)));
      list.appendChild(li);
    });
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
  function install(s) { return s === 'fd' ? '/projects/financedatabase/mcp#installation' : '/projects/financetoolkit/mcp#installation'; }
  // starting points by line of work: the topics and featured conversations each one asks about first
  var ROLES = [
    { name: 'Equity analyst', icon: 'fa-magnifying-glass-dollar', ids: ['ex-asml', 'ex-bank-solvency', 'ex-dutch-margins', 'ex-dutch-tech', 'ex-semiconductors', 'ex-japan-chips'],
      topics: ['Financial ratios', 'Valuation and models', 'Company data', 'Companies', 'Tickers and ISINs'] },
    { name: 'Portfolio manager', icon: 'fa-briefcase', ids: ['ex-diversification', 'ex-treasury-etfs', 'ex-vanguard'],
      topics: ['Portfolios', 'Performance', 'Risk', 'ETF holdings', 'ETFs'] },
    { name: 'Economist', icon: 'fa-earth-europe', ids: ['ex-us-cycle'], topics: ['Economy', 'Bonds and rates', 'Currencies', 'Indices'] },
    { name: 'Trader', icon: 'fa-chart-line', ids: [], topics: ['Technical indicators', 'Options', 'Market movers', 'Cryptocurrencies', 'Currencies'] },
    { name: 'Quant', icon: 'fa-square-root-variable', ids: ['ex-diversification'], topics: ['Statistics', 'Risk', 'Portfolios', 'Categories'] }
  ];
  var role = null;
  function rolePicks(r) {
    var p = pool();
    var feat = shuffle(p.filter(function (it) { return r.ids.indexOf(it.id) >= 0; }));
    var rest = shuffle(p.filter(function (it) { return it.kind !== 'featured' && r.topics.indexOf(it.topic) >= 0; }));
    // a conversation first, then lookups from different topics
    var seen = {}, spread = rest.filter(function (it) { if (seen[it.topic]) return false; seen[it.topic] = true; return true; });
    spread = spread.concat(rest.filter(function (it) { return spread.indexOf(it) < 0; }));
    return feat.slice(0, 1).concat(spread).slice(0, 4);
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

  function renderWelcome() {
    var p = pool();
    var list = topic ? p.filter(function (it) { return it.topic === topic; }) : p;
    if (role && rolePicks(role).length < 3) role = null;
    renderRoles();
    $('.mcpc-welcome__text').textContent = topic || SERVERS[server].hello;
    $('.mcpc-welcome__sub').innerHTML = (topic
      ? list.length + ' example prompts on ' + esc(topic.toLowerCase()) + ', with answers saved from the real server.'
      : p.length + ' example prompts, with answers saved from the real server. Type your own and I will find the closest one.') +
      ' <a href="' + install(server) + '">Connect the server</a> to ask anything with live data.';
    var box = $('.mcpc-chips');
    box.innerHTML = '';
    var picks;
    if (topic) picks = shuffle(list).slice(0, 4);
    else if (role) picks = rolePicks(role);
    else {
      // one of the picked server's conversations, one that combines both servers, two others
      var f = featured();
      var mine = shuffle(f.filter(function (it) { return it.server === server; }));
      var both = shuffle(f.filter(function (it) { return it.server === 'both'; }));
      picks = mine.slice(0, 1).concat(both.slice(0, 1))
        .concat(shuffle(p.filter(function (it) { return it.kind !== 'featured'; })).slice(0, 2));
      if (picks.length < 4) picks = picks.concat(f.filter(function (it) { return picks.indexOf(it) < 0; }).slice(0, 4 - picks.length));
    }
    picks.forEach(function (it) { box.appendChild(chip(it)); });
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
    (role && !topic ? rolePicks(role) : shuffle(p).slice(0, 4)).forEach(function (it) { box.appendChild(chip(it)); });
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

  function ask(text, it) {
    if (!text.trim()) return;
    if (busy) {
      // typed questions wait for the stop button; a picked question replaces the answer
      if (!it) return;
      halt();
    }
    input.value = '';
    resize();
    matchBox.hidden = true;
    intro(false);
    introDone();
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
        setServer(all[0].it.server);
        return play(text, all[0].it, true);
      }
      if (best >= ANSWER) return play(text, mine[0].it);
      miss(mine, all[0] && all[0].score >= ANSWER ? all[0].it : null);
    });
  }

  function miss(near, elsewhere) {
    var body = assistant(SERVERS[server].name + ' MCP', SERVERS[server].icon);
    var p = el('p');
    if (elsewhere) {
      p.textContent = 'The ' + SERVERS[elsewhere.server].name + ' server has a saved answer that comes close:';
      body.appendChild(p);
      body.appendChild(chip(elsewhere, 'mcpc-chip mcpc-chip--wide'));
    } else {
      p.textContent = "There is no saved answer for that one. Connected to your own assistant, the server answers questions like it with live data. These example prompts come closest:";
      body.appendChild(p);
      var list = el('div', 'mcpc-chips mcpc-chips--inline');
      var picks = near.filter(function (m) { return m.score > 0; }).slice(0, 3).map(function (m) { return m.it; });
      (picks.length ? picks : featured().slice(0, 3)).forEach(function (x) { list.appendChild(chip(x)); });
      body.appendChild(list);
    }
    body.appendChild(el('p', 'mcpc-hint', '<i class="fas fa-plug" aria-hidden="true"></i> <a href="' + install(server) + '">Connect the server</a> to ask anything with live data.'));
    scrollDown();
  }

  function who(it) {
    if (it.server === 'both') return { name: 'Finance Toolkit + Finance Database', icon: 'fa-link' };
    return { name: SERVERS[it.server].name + ' MCP', icon: SERVERS[it.server].icon };
  }

  // the tool calls, one after the other, folded away once done
  function runTools(body, calls) {
    var tools = el('details', 'mcpc-tools');
    tools.open = true;
    tools.innerHTML = '<summary><i class="fas fa-wrench" aria-hidden="true"></i> <span>Calling tools…</span></summary><ol></ol>';
    var ol = tools.querySelector('ol');
    body.appendChild(tools);
    var steps = Promise.resolve();
    calls.forEach(function (t) {
      steps = steps.then(function () {
        var li = el('li', 'is-running', '<i class="fas fa-circle-notch" aria-hidden="true"></i><code></code><span></span>');
        li.querySelector('code').textContent = t.tool;
        li.querySelector('span').innerHTML = t.detail;
        ol.appendChild(li);
        follow();
        return wait(calls.length > 2 ? 480 : 700).then(function () {
          li.className = 'is-done';
          li.querySelector('i').className = 'fas fa-check';
        });
      });
    });
    return steps.then(function () {
      tools.querySelector('summary span').textContent = 'Used ' + calls.length + ' tool' + (calls.length === 1 ? '' : 's');
      return wait(250);
    }).then(function () { tools.open = false; });
  }

  function play(text, it, switched) {
    var id = ++runId;
    setBusy(true);
    remember(text, it);
    root.setAttribute('data-active', it.id);
    markActive();
    try { history.replaceState(null, '', '#' + it.id); } catch (e) {}
    var w = who(it);
    var body = assistant(w.name, w.icon);
    if (switched) body.appendChild(el('p', 'mcpc-matched', '<i class="fas fa-shuffle" aria-hidden="true"></i> Switched to the ' + esc(SERVERS[it.server].name) + ' server, which has the closer answer.'));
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
      : it.kind === 'featured' ? Promise.all((it.conv.metrics || []).map(function (u) { return fetchDoc({ u: u }).catch(function () { return null; }); }))
      : Promise.resolve(null);
    var done = wait(650).then(function () { return answer; }).then(function (doc) {
      think.remove();
      if (it.kind === 'featured') return playFeatured(body, it.conv, doc);
      if (it.kind === 'docs') return playDoc(body, it, doc);
      return playFd(body, it.fd);
    }).catch(function (e) {
      if (e === CANCEL || id !== runId) throw CANCEL;
      think.remove();
      body.appendChild(el('p', null, 'The answer could not be loaded. <a href="' + (it.doc ? it.doc.u : '#') + '">Open it in the documentation</a>.'));
    });
    done.then(function () {
      if (id !== runId) return;
      var next = related(it);
      if (next.length) {
        var more = el('div', 'mcpc-next', '<p class="mcpc-next__label">Ask next</p>');
        next.forEach(function (x) { more.appendChild(chip(x, 'mcpc-chip mcpc-chip--wide')); });
        body.appendChild(more);
      }
      follow();
      instant = false;
      setBusy(false);
    }, function () {});
  }

  function related(it) {
    var p = pool().filter(function (x) { return x.id !== it.id; });
    // the closest question in another topic (the same companies or countries, another measure),
    // else one from the same topic
    var close = rank(it.q).filter(function (m) { return m.it.id !== it.id && inPool(m.it) && m.score >= 0.2 && m.score < 0.9 && (!it.topic || m.it.topic !== it.topic); });
    var near = close.length ? [close[Math.floor(Math.random() * Math.min(3, close.length))].it]
      : it.topic ? shuffle(p.filter(function (x) { return x.topic === it.topic; })).slice(0, 1) : [];
    var feat = shuffle(p.filter(function (x) { return x.kind === 'featured' && x.server === it.server && near.indexOf(x) < 0; }));
    var rest = shuffle(p.filter(function (x) { return x.kind !== 'featured' && near.indexOf(x) < 0; }));
    return near.concat(feat.slice(0, 1), rest).slice(0, 2);
  }

  // reveal a paragraph a few words at a time, then put the formatted text in place
  function type(p, html) {
    var words = plain(html).split(/(\s+)/);
    if (calm || instant || words.length < 4) { p.innerHTML = html; return Promise.resolve(); }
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
    var name = srv === 'both' ? 'the Finance Toolkit and Finance Database MCP servers' : 'the ' + SERVERS[srv].name + ' MCP server';
    var live = el('a', 'mcpc-live', '<i class="fas fa-plug" aria-hidden="true"></i><span>This answer was saved from the real server. Connect ' + name +
      ' to Claude, ChatGPT or Cursor to ask this, or anything else, with live data.</span><b>Set it up <i class="fas fa-arrow-right" aria-hidden="true"></i></b>');
    live.href = install(srv === 'fd' ? 'fd' : 'ft');
    var wrap = el('div', 'mcpc-end');
    wrap.appendChild(row);
    wrap.appendChild(live);
    return wrap;
  }

  // ---- featured conversations -----------------------------------------------------------------
  // first what is measured (the filters, each metric's definition and formula), then the
  // charts, then the conclusion
  function playFeatured(body, c, docs) {
    return runTools(body, c.tools).then(function () {
      if (!c.intro) return;
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, c.intro);
    }).then(function () {
      if (c.filters && c.filters.length) return appear(body, filters(c.filters));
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
      var f = formulas((docs || []).filter(Boolean).map(function (d) { return { title: d.title, link: d.u, def: definition(d), tex: d.formulas.slice(0, 3) }; }));
      if (f) body.appendChild(f);
      body.appendChild(actions(plain(c.question), null, 'Saved answer from ' + c.asof, c.server));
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
    var text = plain(asAnswer(el('div', null, first.html).firstChild.innerHTML)).replace(/\b(e\.g|i\.e|vs|etc)\./g, '$1․');
    var cut = text.match(/^[\s\S]+?[.!?](?=\s+[A-Z(]|$)/);
    return (cut ? cut[0] : text).replace(/․/g, '.');
  }
  // the measures of an answer (definition and formula), folded away at its end;
  // typeset when first opened
  function formulas(list) {
    list = list.filter(function (x) { return x.tex.length || x.def; });
    if (!list.length) return null;
    var defs = list.some(function (x) { return x.def; });
    var n = list.reduce(function (a, x) { return a + x.tex.length; }, 0);
    var label = defs ? (list.length === 1 ? 'Definition and formula' : 'Definitions and formulas') : n === 1 ? 'Formula' : 'Formulas';
    var box = el('details', 'mcpc-formulas', '<summary><i class="fas fa-square-root-variable" aria-hidden="true"></i> <span>' +
      label + '</span><small>' + esc(list.map(function (x) { return x.title; }).join(', ')) + '</small></summary><div class="mcpc-formulas__body"></div>');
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
    box.addEventListener('toggle', function () { if (box.open && !done) { done = true; typeset(inner); } });
    return box;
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
      var explain = [], formulas = [];
      var nodes = Array.prototype.slice.call(content.childNodes);
      for (var i = 0; i < nodes.length; i++) {
        var n = nodes[i];
        if (n.nodeType === 1 && (n.classList.contains('docs-example') || /^H[1-6]$/.test(n.tagName) || n.classList.contains('docs-next'))) break;
        if (n.nodeType === 3) {
          var t = n.textContent.trim();
          if (/^\\\[/.test(t)) formulas.push(t);
          continue;
        }
        if (n.nodeType !== 1) continue;
        var txt = n.textContent.trim();
        if (n.tagName === 'P' && /^\\\[/.test(txt)) { formulas.push(txt); continue; }
        if (n.tagName === 'P' && /formula is as follows|formulas? (are|is):?$|^the formula/i.test(txt)) continue;
        if (n.tagName === 'P' && /^Also known as:/.test(txt)) { explain.push({ aka: n.innerHTML }); continue; }
        if (n.tagName === 'P' || n.tagName === 'UL' || n.tagName === 'OL') explain.push({ html: n.outerHTML, list: n.tagName !== 'P' });
      }
      var ex = content.querySelector('.docs-example');
      var result = null, label = '';
      if (ex) {
        var lab = ex.querySelector('.docs-example__label');
        label = lab ? lab.textContent.trim() : '';
        var res = ex.querySelector('.docs-result');
        if (res) {
          result = { chart: res.querySelector('.ft-chart'), table: res.querySelector('.docs-output') };
        } else {
          var after = false, parts = [];
          Array.prototype.forEach.call(ex.children, function (c) {
            if (after) parts.push(c);
            if (c.tagName === 'P' && /^Which returns/.test(c.textContent.trim())) after = true;
          });
          if (parts.length) result = { table: parts };
        }
      }
      var h1 = page.querySelector('.page__title');
      return { u: d.u, title: h1 ? h1.textContent.trim() : '', explain: explain, formulas: formulas, label: label, result: result };
    });
  }

  function playDoc(body, it, doc) {
    var d = it.doc;
    var asof = 'Saved answer from the documentation';
    var args = d.a ? ', ' + esc(d.a) : '';
    return runTools(body, [{ tool: d.tool || 'search_metrics', detail: 'indicator=' + esc(d.i) + args }]).then(function () {
      var paras = doc.explain.filter(function (x) { return x.html; });
      var first = paras[0];
      var chain = Promise.resolve();
      if (first) {
        var p = el('p', 'mcpc-answer');
        body.appendChild(p);
        var inner = el('div', null, first.html).firstChild;
        chain = type(p, inner && !first.list ? asAnswer(inner.innerHTML) : first.html);
      }
      return chain.then(function () {
        // the rest of the explanation: the next paragraph and, if any, a list
        var rest = paras.slice(1, 3);
        var steps = Promise.resolve();
        rest.forEach(function (x) { steps = steps.then(function () { return appear(body, el('div', 'mcpc-prose', x.html)); }); });
        return steps;
      });
    }).then(function () {
      var aka = doc.explain.filter(function (x) { return x.aka; })[0];
      if (aka) body.appendChild(el('p', 'mcpc-aka', aka.aka));
      if (!doc.result) return;
      var box = el('div', 'mcpc-result');
      box.appendChild(el('p', 'mcpc-label', '<i class="fas fa-chart-simple" aria-hidden="true"></i> ' + esc(doc.label.replace(/^Example/, 'Result'))));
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
        if (got && got.text && step) step.querySelector('span').appendChild(el('small', 'mcpc-returned', '<i class="fas fa-arrow-turn-down" aria-hidden="true"></i> returned ' + esc(got.text)));
        if (got && got.to) asof = 'Saved answer, data to ' + got.to;
        var r = spec && reading(spec);
        if (r) box.insertBefore(el('div', 'mcpc-reading', '<p class="mcpc-label"><i class="fas fa-magnifying-glass-chart" aria-hidden="true"></i> What the result shows</p><p>' + r + '</p>'),
          box.querySelector('.mcpc-table__toggle'));
      }, function () {});
    }).then(function () {
      var f = formulas([{ title: doc.title || d.i, tex: doc.formulas.slice(0, 3) }]);
      if (f) body.appendChild(f);
      var link = el('a', 'mcpc-action', '<i class="fas fa-book" aria-hidden="true"></i><span>Documentation</span>');
      link.href = d.u;
      body.appendChild(actions(d.q, link, asof, 'ft'));
    });
  }

  // ---- what a result shows, read from the chart's own numbers ------------------------------------------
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

  // two to four plain sentences read from the numbers of a chart: where a series ended,
  // which was highest and lowest, what moved most
  function reading(spec) {
    var tab = '';
    if (spec.type === 'tabs') { tab = spec.tabs[0].label || spec.tabs[0].title || ''; spec = spec.tabs[0]; }
    var fmt = function (k) { return window.ftCharts && window.ftCharts.format ? window.ftCharts.format(k) : function (v) { return String(Number(v.toPrecision(3))); }; };
    var f = fmt(spec.format);
    var b = function (s) { return '<b>' + esc(s) + '</b>'; };
    var out = [];
    // one series over time: where it ended against where it started, and its high and low in between
    function path(s, x, f) {
      var d = s.data, idx = d.map(function (v, i) { return num(v) ? i : -1; }).filter(function (i) { return i >= 0; });
      if (idx.length < 2) return;
      var a = idx[0], z = idx[idx.length - 1], hi = a, lo = a;
      idx.forEach(function (i) { if (d[i] > d[hi]) hi = i; if (d[i] < d[lo]) lo = i; });
      if (f(d[hi]) === f(d[lo])) { out.push(b(s.name) + ' stayed at ' + f(d[z]) + ' throughout.'); return; }
      out.push(b(s.name) + ' ended at ' + f(d[z]) + ' ' + when(x[z]) + ', against ' + f(d[a]) + ' ' + when(x[a]) + '.');
      var ext = [];
      if (hi !== a && hi !== z && f(d[hi]) !== f(d[a]) && f(d[hi]) !== f(d[z])) ext.push('a high of ' + f(d[hi]) + ' ' + when(x[hi]));
      if (lo !== a && lo !== z && f(d[lo]) !== f(d[a]) && f(d[lo]) !== f(d[z])) ext.push('a low of ' + f(d[lo]) + ' ' + when(x[lo]));
      if (ext.length) out.push('In between it reached ' + ext.join(' and ') + '.');
    }

    if (spec.type === 'coef') {
      spec.x.slice(0, 3).forEach(function (x, i) {
        if (!num(spec.coef[i])) return;
        out.push(b(x) + ': ' + f(spec.coef[i]) + (num(spec.low[i]) && num(spec.high[i]) ? ', with a 95% interval of ' + f(spec.low[i]) + ' to ' + f(spec.high[i]) : '') +
          (num(spec.p[i]) ? (spec.p[i] < 0.05 ? ', significant at the 5% level' : ', not significant at the 5% level') : '') + '.');
      });
    } else if (spec.type === 'ta' && spec.ohlc && spec.x) {
      // a technical indicator: the price over the period, then where the indicator ended
      var close = spec.ohlc.map(function (r) { return r && r[1]; });
      // the window the chart opens on
      var zt = close.length - 1, at = spec.zoom ? Math.max(0, close.length - spec.zoom) : 0, from = at;
      while (zt > 0 && !num(close[zt])) zt--;
      while (at < zt && !num(close[at])) at++;
      // the price in its own currency (an index, a currency pair or a stock)
      var pf = function (v) { return Math.abs(v) >= 1000 ? Math.round(v).toLocaleString('en-US') : v.toFixed(2); };
      if (zt > at) out.push(b(spec.priceName || 'The price') + ' went from ' + pf(close[at]) + ' ' + when(spec.x[at]) + ' to ' + pf(close[zt]) + ' ' + when(spec.x[zt]) + '.');
      var low = spec.lower && spec.lower.series && spec.lower.series[0];
      if (low && low.data) {
        var lf = fmt(spec.lower.format || spec.format), ld = low.data.slice(from), zl = ld.length - 1;
        while (zl > 0 && !num(ld[zl])) zl--;
        if (num(ld[zl])) {
          var lv = spec.lower.levels || [], s = b(low.name) + ' ended at ' + lf(ld[zl]);
          var vals = ld.filter(num);
          if (lv.length >= 2 && vals.length) {
            var top = Math.max.apply(null, lv), bot = Math.min.apply(null, lv);
            var pct = function (n) { return Math.round(100 * n / vals.length) + '%'; };
            s += '. Over the period it was above ' + top + ' on ' + pct(vals.filter(function (v) { return v > top; }).length) +
              ' of the days and below ' + bot + ' on ' + pct(vals.filter(function (v) { return v < bot; }).length);
          }
          out.push(s + '.');
        }
      } else if (spec.overlays && spec.overlays.length && num(close[zt])) {
        var o = spec.overlays[0], ov = o.data && o.data[zt];
        if (num(ov)) out.push('On the last day the price was ' + (close[zt] >= ov ? 'above' : 'below') + ' its ' + b(o.name) + ' (' + pf(ov) + ').');
      }
    } else if (/^(line|bar|hbar)$/.test(spec.type) && spec.x && spec.x.length > 1) {
      var series = (spec.series || []).filter(function (s) { return !s.reference && s.data && s.data.some(num); });
      if (!series.length) return '';
      var x = spec.x, time = x.every(function (v) { return TIME.test(v); });
      if (time && (series.length === 1 || !entities(series))) {
        series.slice(0, 2).forEach(function (s) { path(s, x, f); });
      } else if (time) {
        // the last and first periods most series have a value for
        var enough = function (i) { return series.filter(function (s) { return num(s.data[i]); }).length * 2 >= series.length; };
        var z = x.length - 1, a = 0;
        while (z > 0 && !enough(z)) z--;
        while (a < z && !enough(a)) a++;
        var last = series.filter(function (s) { return num(s.data[z]); }).sort(function (p, q) { return q.data[z] - p.data[z]; });
        // prices of different stocks are compared by how much they moved, not by their level
        var prices = /\b(close|closing)\b/i.test(spec.title || '');
        if (prices && a < z) {
          var ch = series.filter(function (s) { return num(s.data[a]) && num(s.data[z]) && s.data[a] > 0; }).slice(0, 4).map(function (s) {
            var r = s.data[z] / s.data[a] - 1;
            return b(s.name) + ' ' + (r >= 0 ? 'rose ' : 'fell ') + Math.abs(r * 100).toFixed(1) + '%';
          });
          if (ch.length) out.push('From ' + since(x[a]) + ' to ' + since(x[z]) + ', ' + ch.slice(0, -1).join(', ') + (ch.length > 1 ? ' and ' : '') + ch[ch.length - 1] + '.');
          last = [];
          a = z;
        }
        if (last.length > 1 && f(last[0].data[z]) !== f(last[last.length - 1].data[z])) out.push(cap(when(x[z])) + ', ' + b(last[0].name) + ' was highest at ' + f(last[0].data[z]) + ' and ' +
          b(last[last.length - 1].name) + ' lowest at ' + f(last[last.length - 1].data[z]) + '.');
        if (a < z) {
          var moves = series.filter(function (s) { return num(s.data[a]) && num(s.data[z]) && f(s.data[a]) !== f(s.data[z]); })
            .map(function (s) { return { s: s, d: s.data[z] - s.data[a] }; }).sort(function (p, q) { return q.d - p.d; });
          var up = moves[0], down = moves[moves.length - 1];
          var move = function (m, verb) { return b(m.s.name) + ' ' + verb + ' the most, from ' + f(m.s.data[a]) + ' to ' + f(m.s.data[z]); };
          var parts = [];
          if (up && up.d > 0) parts.push(move(up, 'rose'));
          if (down && down.d < 0 && down !== up) parts.push(move(down, 'fell'));
          if (parts.length) out.push('Since ' + since(x[a]) + ', ' + parts.join(', and ') + '.');
        }
        // the lowest single reading, when it is not at either end
        var min = null;
        series.forEach(function (s) { s.data.forEach(function (v, i) { if (num(v) && (!min || v < min.v)) min = { s: s, v: v, i: i }; }); });
        if (min && !prices && min.i !== z && min.i !== a && series.length <= 6) out.push('The lowest single reading was ' + b(min.s.name) + ' ' + when(x[min.i]) + ', at ' + f(min.v) + '.');
      } else {
        // a cross-section (companies, sectors) or a curve (maturities, horizons, strikes)
        var curve = spec.type === 'line' && x.every(function (v) { return /^\d/.test(v); });
        series.slice(0, 3).forEach(function (s) {
          var pts = x.map(function (n, i) { return { n: n, v: s.data[i] }; }).filter(function (p) { return num(p.v); });
          if (pts.length < 2) return;
          var lead = series.length > 1 ? b(s.name) + ': ' : '';
          var say = function (t) { return lead ? lead + t : cap(t); };
          var first = pts[0], end = pts[pts.length - 1];
          if (curve && f(first.v) === f(end.v)) return;
          if (curve) { out.push(say((lead ? '' : 'it ') + 'runs from ' + f(first.v) + ' at ' + esc(first.n) + ' to ' + f(end.v) + ' at ' + esc(end.n) + '.')); return; }
          pts.sort(function (p, q) { return q.v - p.v; });
          if (f(pts[0].v) === f(pts[pts.length - 1].v)) { out.push(say('the same for all, at ' + f(pts[0].v) + '.')); return; }
          out.push(say('highest for ' + b(pts[0].n) + ' (' + f(pts[0].v) + '), lowest for ' + b(pts[pts.length - 1].n) + ' (' + f(pts[pts.length - 1].v) + ').'));
        });
      }
    }
    if (!out.length) return '';
    return (tab ? 'First tab, ' + esc(tab) + ': ' : '') + out.join(' ');
  }

  // docstrings open with an instruction ("Calculate the current ratio, a liquidity ratio
  // that ..."); an answer opens with what the metric is ("The current ratio is a liquidity
  // ratio that ...")
  function asAnswer(html) {
    var m = html.match(/^(?:Calculate|Calculates|Compute|Computes)\s+(the\s+)?([^,]+?),\s+(an?\s+[\s\S]*)$/);
    if (m) return (m[1] ? 'The ' : '') + m[2] + (/s$/.test(m[2]) && !/ratio|ss$/i.test(m[2]) ? ' are ' : ' is ') + m[3];
    // "Calculate the maximum drawdown of ...: the largest decline ..."
    m = html.match(/^(?:Calculate|Calculates|Compute|Computes)\s+the\s+([^:<]+?):\s+([\s\S]*)$/);
    if (m) {
      var head = m[1].split(/\s+(?:of|for|in|on|between)\s+/)[0].replace(/\s*\([^)]*\)/g, '').trim();
      return 'The ' + m[1] + (/s$/.test(head) && !/(ss|ratio|is|us)$/i.test(head) ? ' are ' : ' is ') + m[2];
    }
    m = html.match(/^(?:Calculate|Calculates|Compute|Computes|Get|Gets|Retrieve|Retrieves|Obtain|Return|Returns)\s+([\s\S]*)$/);
    if (m) return 'This returns ' + m[1];
    return html;
  }

  // formulas are drawn with MathJax, loaded the first time one is shown
  var mathjax = null;
  function typeset(node) {
    if (!mathjax) {
      mathjax = new Promise(function (resolve, reject) {
        if (window.MathJax && window.MathJax.typesetPromise) return resolve();
        window.MathJax = {
          output: { displayOverflow: 'linebreak' },
          options: { menuOptions: { settings: { enrich: false, speech: false, braille: false, assistiveMml: true } } },
          startup: { typeset: false, ready: function () { window.MathJax.startup.defaultReady(); window.MathJax.startup.promise.then(resolve); } }
        };
        var s = document.createElement('script');
        s.src = 'https://cdn.jsdelivr.net/npm/mathjax@4.1.3/tex-chtml.js';
        s.async = true;
        s.onerror = reject;
        document.head.appendChild(s);
      });
    }
    mathjax.then(function () { return window.MathJax.typesetPromise([node]); }).then(follow).catch(function () {});
  }

  // ---- Finance Database answers ----------------------------------------------------------------------
  function argText(args) {
    return Object.keys(args).filter(function (k) { return k !== 'show_columns'; }).map(function (k) {
      var v = args[k];
      return k + '=' + (typeof v === 'object' ? JSON.stringify(v) : v);
    }).join(', ');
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
    return runTools(body, [{ tool: a.tool, detail: esc(argText(a.args)) || 'every asset class' }]).then(function () {
      var step = body.querySelector('.mcpc-tools li span');
      var n = a.total || (a.values && a.values.length);
      if (step && n) step.appendChild(el('small', 'mcpc-returned', '<i class="fas fa-arrow-turn-down" aria-hidden="true"></i> returned ' +
        n.toLocaleString('en-US') + (a.total ? (n === 1 ? ' match' : ' matches') : ' values') + (a.rows && a.total > a.rows.length ? ', the first ' + a.rows.length + ' on this page' : '')));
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
  // the introduction: on every visit until a first question is asked or it is closed, and from the (i) button in the top bar
  var INTRO_KEY = 'mcpc-intro-done';
  function introDone() { try { localStorage.setItem(INTRO_KEY, '1'); } catch (e) {} }
  var introBox = $('.mcpc-intro');
  function intro(show) {
    if (introBox.hidden === !show) return;
    introBox.hidden = !show;
    root.classList.toggle('mcpc--intro', show);
  }
  $('[data-act="about"]').addEventListener('click', function () {
    var show = introBox.hidden || root.classList.contains('mcpc--chatting');
    clear();
    topic = null;
    renderWelcome();
    intro(show);
    if (show) $('.mcpc-scroll').scrollTop = 0;
  });
  $('[data-act="intro-close"]').addEventListener('click', function () { intro(false); introDone(); input.focus(); });
  Array.prototype.forEach.call(root.querySelectorAll('.mcpc-intro__card'), function (b) {
    b.addEventListener('click', function () {
      setServer(b.getAttribute('data-server'));
      intro(false);
      input.focus();
    });
  });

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
    root.style.height = Math.max(480, Math.floor(window.innerHeight - root.getBoundingClientRect().top - window.pageYOffset - pad)) + 'px';
  }
  if (page) { fit(); window.addEventListener('resize', fit); }

  // start; a link to #<id> plays that question once everything is loaded
  setServer(server);
  var seen = false;
  try { seen = !!localStorage.getItem(INTRO_KEY); } catch (e) {}
  if (!seen && location.hash.length < 2) intro(true);
  if (page && window.matchMedia && window.matchMedia('(pointer: fine)').matches) input.focus({ preventScroll: true });
  if (location.hash.length > 1) {
    var id = decodeURIComponent(location.hash.slice(1));
    ready.then(function () {
      var it = items.filter(function (x) { return x.id === id; })[0];
      if (!it) return;
      if (!inPool(it)) setServer(it.server);
      ask(it.q, it);
    });
  }
})();
