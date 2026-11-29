/*
 * The MCP chat demo on /projects/financetoolkit/mcp/try and /projects/financedatabase/mcp/try.
 *
 * It replays real answers of the Finance Toolkit and Finance Database MCP servers; nothing
 * is generated in the browser. There are three kinds of prepared answer:
 *
 * - featured conversations (_data/mcp_chat.yml, rendered into the page by
 *   _includes/mcp-chat.html): several tool calls, charts and a written conclusion;
 * - every Finance Toolkit method with an MCP question in the documentation
 *   (/assets/data/mcp-chat-index.json, _plugins/mcp_chat_index.rb): the answer is read
 *   from the method's page, with its explanation, formula and the example's result;
 * - Finance Database questions run through the server's own tools
 *   (/assets/data/mcp-chat-fd.json, _scripts/mcp_chat_fd.py): the result table.
 *
 * A typed question is matched to the nearest prepared question by the words they share,
 * each word weighted by how rare it is among all questions.
 */
(function () {
  var root = document.getElementById('mcp-chat');
  if (!root) return;

  var SERVERS = {
    ft: { name: 'Finance Toolkit', icon: 'fa-calculator', hello: 'What should we calculate?' },
    fd: { name: 'Finance Database', icon: 'fa-database', hello: 'What should we look up?' },
    both: { name: 'Both servers', icon: 'fa-link', hello: 'Find it, then analyse it' }
  };
  var FD_TOPICS = { equities: 'Companies', search_instruments: 'Tickers and ISINs', etfs: 'ETFs', indices: 'Indices',
    currencies: 'Currencies', cryptos: 'Cryptocurrencies', show_options: 'Categories', search_categories: 'Categories' };
  var MODULE_ICONS = { Toolkit: 'fa-table', Discovery: 'fa-compass', Ratios: 'fa-percent', Models: 'fa-diagram-project',
    Options: 'fa-chart-gantt', Technicals: 'fa-chart-line', 'Fixed Income': 'fa-file-invoice-dollar', Risk: 'fa-shield-halved',
    Performance: 'fa-trophy', Econometrics: 'fa-square-root-variable', Economics: 'fa-earth-europe', ETF: 'fa-layer-group',
    'Portfolio Optimization': 'fa-chart-pie', Portfolio: 'fa-briefcase', Companies: 'fa-building', 'Tickers and ISINs': 'fa-fingerprint',
    ETFs: 'fa-layer-group', Indices: 'fa-chart-area', Currencies: 'fa-money-bill-transfer', Cryptocurrencies: 'fa-bitcoin-sign',
    Categories: 'fa-list-ul' };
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
  var server = root.getAttribute('data-server') || 'ft';
  var busy = false;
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
  function wait(ms) { return new Promise(function (r) { setTimeout(r, calm ? 0 : ms); }); }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  // ---- the questions ------------------------------------------------------------
  // every prepared question as {id, kind, server, q, title, icon, topic, words, ...}
  var items = [];
  JSON.parse(root.querySelector('.mcpc-data').textContent).forEach(function (c) {
    items.push({ id: c.id, kind: 'featured', server: c.server, q: plain(c.question), title: c.title, icon: c.icon, conv: c,
      text: [c.question, c.title, c.keywords].concat(c.tools.map(function (t) { return t.detail; })).join(' ') });
  });
  function inPool(it) { return server === 'both' || it.server === server; }
  function pool() { return items.filter(inPool); }
  function featured() { return pool().filter(function (it) { return it.kind === 'featured'; }); }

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
    if (it.kind === 'featured') s *= 1.08;  // the long examples win a tie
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
        items.push({ id: 'ft-' + e.u.split('/').slice(-2).join('-'), kind: 'docs', server: 'ft', q: e.q, title: e.t, topic: e.m,
          icon: MODULE_ICONS[e.m] || 'fa-calculator', doc: e,
          text: [e.q, e.t, e.t, e.m, e.k || '', e.i.replace(/^get_/, '')].join(' ') });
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
    renderWelcome();
  });

  // ---- layout -----------------------------------------------------------------------
  function setServer(s) {
    server = s;
    topic = null;
    root.setAttribute('data-server', s);
    $('.mcpc-picker__name').textContent = SERVERS[s].name;
    $('.mcpc-composer__server span').textContent = SERVERS[s].name;
    Array.prototype.forEach.call(root.querySelectorAll('.mcpc-picker__menu li'), function (li) {
      li.setAttribute('aria-selected', li.getAttribute('data-server') === s ? 'true' : 'false');
    });
    var cta = $('.mcpc-side__cta');
    cta.setAttribute('href', s === 'fd' ? '/projects/financedatabase/mcp#installation' : '/projects/financetoolkit/mcp#installation');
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
    featured().forEach(function (it) { list.appendChild(sideButton(it.icon, it.title, function () { open(it); }, ['data-id', it.id])); });
    markActive();
  }
  function topics() {
    var seen = {}, out = [];
    pool().forEach(function (it) {
      if (!it.topic) return;
      if (!seen[it.topic]) { seen[it.topic] = { name: it.topic, n: 0, server: it.server }; out.push(seen[it.topic]); }
      seen[it.topic].n++;
    });
    return out;
  }
  function renderTopics() {
    var list = $('.mcpc-topics');
    list.innerHTML = '';
    topics().forEach(function (t) {
      var li = sideButton(MODULE_ICONS[t.name] || 'fa-folder', t.name, function () { showTopic(t.name); }, ['data-topic', t.name]);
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
    b.addEventListener('click', function () { if (busy) return; if (!inPool(it)) setServer(it.server); ask(it.q, it); });
    return b;
  }
  function renderWelcome() {
    var p = pool();
    var list = topic ? p.filter(function (it) { return it.topic === topic; }) : p;
    $('.mcpc-welcome__text').textContent = topic || SERVERS[server].hello;
    $('.mcpc-welcome__sub').textContent = topic
      ? list.length + ' prepared questions on ' + topic.toLowerCase() + '. Pick one, or type your own.'
      : p.length + ' prepared questions with real answers. Type your own and I will find the closest one.';
    var box = $('.mcpc-chips');
    box.innerHTML = '';
    var picks;
    if (topic) picks = shuffle(list).slice(0, 4);
    else {
      var f = featured();
      if (server === 'both') f.sort(function (a, b) { return (b.server === 'both') - (a.server === 'both'); });
      picks = f.slice(0, 2).concat(shuffle(p.filter(function (it) { return it.kind !== 'featured'; })).slice(0, 2));
      if (picks.length < 4) picks = picks.concat(f.slice(2, 2 + 4 - picks.length));
    }
    picks.forEach(function (it) { box.appendChild(chip(it)); });
    $('.mcpc-shuffle').hidden = p.length <= 4;
  }
  function showTopic(name) {
    if (busy) return;
    clear();
    topic = name;
    renderWelcome();
    markActive();
  }
  $('.mcpc-shuffle').addEventListener('click', function () {
    var p = topic ? pool().filter(function (it) { return it.topic === topic; }) : pool();
    var box = $('.mcpc-chips');
    box.innerHTML = '';
    shuffle(p).slice(0, 4).forEach(function (it) { box.appendChild(chip(it)); });
  });

  // ---- suggestions while typing ----------------------------------------------------------
  var picked = -1, shown = [];
  function showMatches() {
    var text = input.value.trim();
    shown = text.length >= 3 ? rank(text).filter(function (m) { return m.score >= SUGGEST; }).slice(0, 4) : [];
    picked = -1;
    matchBox.innerHTML = '';
    if (!shown.length || busy || document.activeElement !== input) { matchBox.hidden = true; input.removeAttribute('aria-activedescendant'); return; }
    matchBox.appendChild(el('p', 'mcpc-matches__label', 'Closest prepared questions'));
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
  function clear() {
    thread.innerHTML = '';
    root.classList.remove('mcpc--chatting');
    root.removeAttribute('data-active');
    markActive();
  }
  function open(it) {
    if (busy) return;
    clear();
    ask(it.q, it);
  }
  function scrollDown() { scroller.scrollTop = scroller.scrollHeight; }
  function follow() {
    // keep the newest text in view unless the reader scrolled up to read
    if (scroller.scrollHeight - scroller.scrollTop - scroller.clientHeight < 200) scrollDown();
  }
  function assistant(name, icon) {
    var m = el('div', 'mcpc-msg mcpc-msg--bot');
    m.innerHTML = '<div class="mcpc-msg__who"><span class="mcpc-avatar"><i class="fas ' + icon + '" aria-hidden="true"></i></span><b></b></div><div class="mcpc-msg__body"></div>';
    m.querySelector('b').textContent = name;
    thread.appendChild(m);
    return m.querySelector('.mcpc-msg__body');
  }

  function ask(text, it) {
    if (busy || !text.trim()) return;
    input.value = '';
    resize();
    matchBox.hidden = true;
    root.classList.add('mcpc--chatting');
    var u = el('div', 'mcpc-msg mcpc-msg--user', '<p></p>');
    u.querySelector('p').textContent = text;
    thread.appendChild(u);
    scrollDown();
    if (it) return play(text, it);
    busy = true;
    ready.then(function () {
      busy = false;
      var all = rank(text, true);
      var mine = all.filter(function (m) { return inPool(m.it); });
      var best = mine.length ? mine[0].score : 0;
      // the other server has a clearly better answer: switch to it
      if (all[0] && all[0].score >= ANSWER && all[0].score > best + 0.15) {
        setServer(all[0].it.server === 'both' ? 'both' : all[0].it.server);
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
      p.textContent = 'The ' + (elsewhere.server === 'both' ? 'two servers together have' : SERVERS[elsewhere.server].name + ' server has') + ' a prepared answer that comes close:';
      body.appendChild(p);
      body.appendChild(chip(elsewhere, 'mcpc-chip mcpc-chip--wide'));
    } else {
      p.textContent = "I don't have a prepared answer for that one. Connected to your own assistant, the server answers questions like it with live data. These prepared questions come closest:";
      body.appendChild(p);
      var list = el('div', 'mcpc-chips mcpc-chips--inline');
      var picks = near.filter(function (m) { return m.score > 0; }).slice(0, 3).map(function (m) { return m.it; });
      (picks.length ? picks : featured().slice(0, 3)).forEach(function (x) { list.appendChild(chip(x)); });
      body.appendChild(list);
    }
    body.appendChild(el('p', 'mcpc-hint', '<i class="fas fa-plug" aria-hidden="true"></i> <a href="' + $('.mcpc-side__cta').getAttribute('href') + '">Set up the server</a> to ask anything.'));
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
    busy = true;
    send.disabled = true;
    root.setAttribute('data-active', it.id);
    markActive();
    try { history.replaceState(null, '', '#' + it.id); } catch (e) {}
    var w = who(it);
    var body = assistant(w.name, w.icon);
    if (switched) body.appendChild(el('p', 'mcpc-matched', '<i class="fas fa-shuffle" aria-hidden="true"></i> Switched to the ' + esc(it.server === 'both' ? 'two servers together' : SERVERS[it.server].name + ' server') + ', which has the closer answer.'));
    if (!same(text, it.q)) {
      var n = el('p', 'mcpc-matched', '<i class="fas fa-route" aria-hidden="true"></i> Closest prepared question: <q></q>');
      n.querySelector('q').textContent = it.q;
      body.appendChild(n);
    }
    var think = el('p', 'mcpc-thinking', '<span></span><span></span><span></span>');
    body.appendChild(think);
    scrollDown();

    // the docs page is fetched while the "thinking" dots show
    var answer = it.kind === 'docs' ? fetchDoc(it.doc) : Promise.resolve(null);
    var done = wait(650).then(function () { return answer; }).then(function (doc) {
      think.remove();
      if (it.kind === 'featured') return playFeatured(body, it.conv);
      if (it.kind === 'docs') return playDoc(body, it, doc);
      return playFd(body, it.fd);
    }).catch(function () {
      think.remove();
      body.appendChild(el('p', null, 'The answer could not be loaded. <a href="' + (it.doc ? it.doc.u : '#') + '">Open it in the documentation</a>.'));
    });
    done.then(function () {
      var next = related(it);
      if (next.length) {
        var more = el('div', 'mcpc-next', '<p class="mcpc-next__label">Ask next</p>');
        next.forEach(function (x) { more.appendChild(chip(x, 'mcpc-chip mcpc-chip--wide')); });
        body.appendChild(more);
      }
      follow();
      busy = false;
      send.disabled = !input.value.trim();
    });
  }

  function related(it) {
    var p = pool().filter(function (x) { return x.id !== it.id; });
    var near = it.topic ? shuffle(p.filter(function (x) { return x.topic === it.topic; })).slice(0, 1) : [];
    var feat = shuffle(p.filter(function (x) { return x.kind === 'featured' && x.server === it.server; }));
    var rest = shuffle(p.filter(function (x) { return x.kind !== 'featured' && near.indexOf(x) < 0; }));
    return near.concat(feat.slice(0, 1), rest).slice(0, 2);
  }

  // reveal a paragraph a few words at a time, then put the formatted text in place
  function type(p, html) {
    var words = plain(html).split(/(\s+)/);
    if (calm || words.length < 4) { p.innerHTML = html; return Promise.resolve(); }
    var i = 0;
    p.classList.add('is-typing');
    return new Promise(function (resolve) {
      (function step() {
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

  function actions(question, extra, asof) {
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
    return row;
  }

  // ---- featured conversations -----------------------------------------------------------------
  function playFeatured(body, c) {
    return runTools(body, c.tools).then(function () {
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, c.answer);
    }).then(function () {
      var tpl = document.getElementById('mcpc-a-' + c.id);
      if (tpl && tpl.content) {
        var box = el('div', 'mcpc-result');
        box.appendChild(document.importNode(tpl.content, true));
        body.appendChild(box);
        drawCharts(box);
      }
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
      body.appendChild(actions(plain(c.question), null, 'Real server output, ' + c.asof));
    });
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
      return { explain: explain, formulas: formulas, label: label, result: result };
    });
  }

  function playDoc(body, it, doc) {
    var d = it.doc;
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
      if (!doc.formulas.length) return;
      var f = el('div', 'mcpc-formula', '<p class="mcpc-label"><i class="fas fa-square-root-variable" aria-hidden="true"></i> Formula</p>');
      doc.formulas.slice(0, 3).forEach(function (t) { f.appendChild(el('div', 'mcpc-formula__tex')).textContent = t; });
      return appear(body, f).then(function () { typeset(f); });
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
      var link = el('a', 'mcpc-action', '<i class="fas fa-book" aria-hidden="true"></i><span>Documentation</span>');
      link.href = d.u;
      body.appendChild(actions(d.q, link, 'Output of the documented example'));
    });
  }

  // docstrings open with an instruction ("Calculate the current ratio, a liquidity ratio
  // that ..."); an answer opens with what the metric is ("The current ratio is a liquidity
  // ratio that ...")
  function asAnswer(html) {
    var m = html.match(/^(?:Calculate|Calculates|Compute|Computes)\s+(the\s+)?([^,]+?),\s+(an?\s+[\s\S]*)$/);
    if (m) return (m[1] ? 'The ' : '') + m[2] + (/s$/.test(m[2]) && !/ratio|ss$/i.test(m[2]) ? ' are ' : ' is ') + m[3];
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
  function playFd(body, a) {
    return runTools(body, [{ tool: a.tool, detail: esc(argText(a.args)) || 'every asset class' }]).then(function () {
      var p = el('p', 'mcpc-answer');
      body.appendChild(p);
      return type(p, esc(a.lead));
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
      body.appendChild(actions(a.q, link, 'Real server output, ' + fdAsof));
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
    input.style.height = 'auto';
    input.style.height = Math.min(input.scrollHeight, 160) + 'px';
    send.disabled = busy || !input.value.trim();
  }
  input.addEventListener('input', function () { resize(); showMatches(); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown' && !matchBox.hidden) { if (movePick(1)) e.preventDefault(); }
    else if (e.key === 'ArrowUp' && !matchBox.hidden) { if (movePick(-1)) e.preventDefault(); }
    else if (e.key === 'Escape') { matchBox.hidden = true; }
    else if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
      e.preventDefault();
      if (picked >= 0 && shown[picked]) ask(shown[picked].it.q, shown[picked].it);
      else ask(input.value.trim());
    }
  });
  input.addEventListener('blur', function () { setTimeout(function () { matchBox.hidden = true; }, 120); });
  input.addEventListener('focus', showMatches);
  form.addEventListener('submit', function (e) { e.preventDefault(); ask(input.value.trim()); });

  // server picker
  var pickBtn = $('.mcpc-picker__btn');
  var menu = $('.mcpc-picker__menu');
  function toggleMenu(show) {
    menu.hidden = !show;
    pickBtn.setAttribute('aria-expanded', show ? 'true' : 'false');
    if (show) (menu.querySelector('[aria-selected="true"]') || menu.querySelector('li')).focus();
  }
  pickBtn.addEventListener('click', function () { toggleMenu(menu.hidden); });
  Array.prototype.forEach.call(menu.querySelectorAll('li'), function (li) {
    function choose() {
      toggleMenu(false);
      pickBtn.focus();
      if (li.getAttribute('data-server') !== server && !busy) { clear(); setServer(li.getAttribute('data-server')); }
    }
    li.addEventListener('click', choose);
    li.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(); }
      else if (e.key === 'ArrowDown') { e.preventDefault(); (li.nextElementSibling || menu.firstElementChild).focus(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); (li.previousElementSibling || menu.lastElementChild).focus(); }
      else if (e.key === 'Escape') { toggleMenu(false); pickBtn.focus(); }
    });
  });
  document.addEventListener('click', function (e) { if (!menu.hidden && !e.target.closest('.mcpc-picker')) toggleMenu(false); });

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
  $('[data-act="new"]').addEventListener('click', function () {
    if (busy) return;
    clear();
    topic = null;
    renderWelcome();
    closeSide();
    try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    input.focus();
  });

  // start; a link to #<id> plays that question once everything is loaded
  setServer(server);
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
