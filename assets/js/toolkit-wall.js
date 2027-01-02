// The chart wall of the Finance Toolkit page (_includes/toolkit-wall.html): draws the six charts of
// every module in miniature from the data of the charts themselves, and opens the chosen one below its row.
(function () {
  var wall = document.querySelector('[data-wall]');
  if (!wall) return;
  var stage = wall.querySelector('.tk-wall__stage');
  var W = 120, H = 60;

  function r(n) { return Math.round(n * 10) / 10; }
  function num(v) { return typeof v === 'number' && isFinite(v); }
  function range(values) {
    var v = values.filter(num), lo = Math.min.apply(null, v), hi = Math.max.apply(null, v);
    return hi > lo ? [lo, hi] : [lo - 1, hi + 1];
  }
  function scale(d, a, b) { return function (v) { return r(a + (v - d[0]) / (d[1] - d[0]) * (b - a)); }; }
  function flat(series) { return [].concat.apply([], series.map(function (s) { return s.data; })); }
  function rect(x, y, w, h, o) { return '<rect x="' + r(x) + '" y="' + r(y) + '" width="' + r(Math.max(w, 0.6)) + '" height="' + r(Math.max(h, 0.6)) + '" rx="0.8" opacity="' + r(o * 10) / 10 + '"/>'; }
  // the first series stands out, the others step back
  function fade(i) { return [1, 0.6, 0.42, 0.3][i] || 0.22; }

  function path(data, x, y) {
    var step = Math.max(1, Math.floor(data.length / 70)), d = '', pen = false;
    for (var i = 0; i < data.length; i += step) {
      if (!num(data[i])) { pen = false; continue; }
      d += (pen ? 'L' : 'M') + x(i) + ' ' + y(data[i]);
      pen = true;
    }
    return d;
  }
  function lines(series, box, log) {
    var f = function (v) { return num(v) ? (log ? Math.log(v) : v) : null; };
    var all = series.map(function (s) { return { data: s.data.map(f) }; });
    var y = scale(range(flat(all)), box[3], box[1]);
    return all.map(function (s, i) {
      return '<path d="' + path(s.data, scale([0, s.data.length - 1], box[0], box[2]), y) + '" fill="none" stroke="currentColor" stroke-width="' + (i ? 1.1 : 1.7) + '" stroke-linejoin="round" opacity="' + fade(i) + '"/>';
    }).reverse().join('');
  }

  var draw = {
    line: function (c) { return lines(c.series.slice(0, 8), [1, 3, W - 1, H - 3], c.log); },
    bar: function (c) {
      var d = range(flat(c.series).concat(0)), y = scale(d, H - 2, 2), zero = y(0);
      var n = c.x.length, g = W / n, w = g * 0.8 / c.series.length;
      return c.series.map(function (s, i) {
        return s.data.map(function (v, k) { return num(v) ? rect(k * g + g * 0.1 + i * w, Math.min(y(v), zero), w * 0.9, Math.abs(y(v) - zero), fade(i)) : ''; }).join('');
      }).join('');
    },
    hbar: function (c) {
      var n = c.x.length, g = H / n, h = g * 0.72;
      if (c.series.length > 1) {
        // the parts of a whole, next to each other
        return c.x.map(function (_, k) {
          var vals = c.series.map(function (s) { return Math.max(0, s.data[k] || 0); }), sum = vals.reduce(function (a, b) { return a + b; }, 0) || 1, at = 0;
          return vals.map(function (v, i) { var w = v / sum * W, out = w > 0.5 ? rect(at, k * g + g * 0.14, w - 0.8, h, [1, 0.72, 0.5, 0.34, 0.24][i % 5]) : ''; at += w; return out; }).join('');
        }).join('');
      }
      var data = c.series[0].data, d = range(data.concat(0)), x = scale(d, 0, W), zero = x(0);
      return data.map(function (v, k) { return num(v) ? rect(Math.min(x(v), zero), k * g + g * 0.14, Math.abs(x(v) - zero), h, 1 - 0.6 * k / n) : ''; }).join('');
    },
    scatter: function (c) {
      var xs = range(c.points.map(function (p) { return p.x; })), ys = range(c.points.map(function (p) { return p.y; }));
      var x = scale(xs, 4, W - 4), y = scale(ys, H - 4, 4), hi = [].concat(c.highlight === undefined ? [] : c.highlight);
      return '<path d="M1 1V' + (H - 1) + 'H' + (W - 1) + '" fill="none" stroke="currentColor" stroke-width="0.8" opacity="0.35"/>' + c.points.map(function (p, i) {
        var on = hi.indexOf(i) >= 0;
        return num(p.x) && num(p.y) ? '<circle cx="' + x(p.x) + '" cy="' + y(p.y) + '" r="' + (on ? 3 : 2) + '" opacity="' + (on ? 1 : 0.5) + '"/>' : '';
      }).join('');
    },
    heatmap: function (c) {
      // the shades run between the 4th and 96th percentile, so one outlier doesn't dim the rest
      var v = [].concat.apply([], c.values).filter(num).sort(function (a, b) { return a - b; });
      var d = range([v[Math.floor(v.length * 0.04)], v[Math.floor((v.length - 1) * 0.96)]]), g = W / c.x.length, h = H / c.values.length;
      function shade(x) { return Math.round((0.1 + Math.min(1, Math.max(0, (x - d[0]) / (d[1] - d[0]))) * 0.9) * 100) / 100; }
      return c.values.map(function (row, j) {
        return row.map(function (v, i) { return num(v) ? '<rect x="' + r(i * g) + '" y="' + r(j * h) + '" width="' + r(g * 0.94) + '" height="' + r(h * 0.9) + '" opacity="' + shade(v) + '"/>' : ''; }).join('');
      }).join('');
    },
    treemap: function (c) {
      // the largest first, each cut off the longer side of what is left
      var v = c.values.slice().sort(function (a, b) { return b - a; }), left = v.reduce(function (a, b) { return a + b; }, 0), x = 0, y = 0, w = W, h = H;
      return v.map(function (a, i) {
        var part = a / left, out;
        left -= a;
        if (w >= h) { out = rect(x, y, w * part - 1.2, h - 1.2, 1 - 0.75 * i / v.length); x += w * part; w -= w * part; }
        else { out = rect(x, y, w - 1.2, h * part - 1.2, 1 - 0.75 * i / v.length); y += h * part; h -= h * part; }
        return out;
      }).join('');
    },
    // a price as candles with its bands or cloud
    ta: function (c) {
      var from = Math.max(0, c.x.length - 90), price = c.ohlc.slice(from), over = c.overlays.map(function (s) { return s.data.slice(from); });
      var d = range([].concat.apply([], price).concat([].concat.apply([], over))), y = scale(d, H - 2, 2), x = scale([0, price.length - 1], 2, W - 2), out = '';
      var pair = c.overlays.map(function (s, i) { return (c.fill || []).indexOf(s.name) >= 0 ? i : -1; }).filter(function (i) { return i >= 0; });
      if (pair.length === 2) {
        var pts = [], back = [];
        over[pair[0]].forEach(function (v, i) { var b = over[pair[1]][i]; if (num(v) && num(b)) { pts.push(x(i) + ' ' + y(v)); back.unshift(x(i) + ' ' + y(b)); } });
        out += '<path d="M' + pts.concat(back).join('L') + 'Z" opacity="0.22"/>';
      }
      for (var i = 0; i < price.length; i += 2) {
        var k = price[i], lo = Math.min.apply(null, k), hi = Math.max.apply(null, k);
        out += rect(x(i) - 0.7, y(hi), 1.4, y(lo) - y(hi), 1);
      }
      return out;
    },
    // four small comparisons
    compare: function (c) {
      return c.metrics.slice(0, 4).map(function (m, i) {
        var x = i % 2 * 62, y = Math.floor(i / 2) * 32;
        return lines(m.series, [x + 2, y + 3, x + 56, y + 25]);
      }).join('');
    },
    coef: function (c) {
      var x = scale(range(c.low.concat(c.high, 0)), 3, W - 3), g = H / c.x.length;
      return '<path d="M' + x(0) + ' 0V' + H + '" stroke="currentColor" stroke-width="0.8" stroke-dasharray="2 2" opacity="0.5"/>' + c.coef.map(function (v, i) {
        var y = r(g * (i + 0.5));
        return '<path d="M' + x(c.low[i]) + ' ' + y + 'H' + x(c.high[i]) + '" stroke="currentColor" stroke-width="1.6" opacity="0.5"/><circle cx="' + x(v) + '" cy="' + y + '" r="2.8"/>';
      }).join('');
    }
  };

  // the chart behind a miniature: the module's own panel, with that tab open
  function choose(key, i, label) {
    var panel;
    Array.prototype.forEach.call(stage.querySelectorAll('[data-show]'), function (p) {
      p.hidden = p.getAttribute('data-show') !== key;
      if (!p.hidden) panel = p;
    });
    var tries = 0;
    (function open() {
      var tab = panel.querySelectorAll('.ft-chart__tab')[i];
      if (tab) {
        tab.click();
        panel.querySelector('.ft-chart__title').textContent = label;
        return;
      }
      if (!tries && window.ftCharts) window.ftCharts.show(panel);
      if (tries++ < 100 && !panel.hidden) setTimeout(open, 80);
    })();
  }
  function open(row, button, i) {
    var top = row.getBoundingClientRect().top;
    Array.prototype.forEach.call(wall.querySelectorAll('.tk-wall__mini'), function (b) {
      b.classList.toggle('is-active', b === button);
      b.setAttribute('aria-expanded', b === button ? 'true' : 'false');
    });
    stage.style.setProperty('--h', row.style.getPropertyValue('--h'));
    row.insertAdjacentElement('afterend', stage);
    stage.hidden = false;
    stage.style.setProperty('--x', r(button.getBoundingClientRect().left + button.offsetWidth / 2 - stage.getBoundingClientRect().left) + 'px');
    choose(row.getAttribute('data-key'), i, button.textContent);
    // the chart above may have closed: the row stays where it was on the screen
    var moved = row.getBoundingClientRect().top - top;
    if (moved) window.scrollBy({ top: moved, behavior: 'instant' });
  }

  var src = stage.querySelector('.ft-chart[data-src]').getAttribute('data-src');
  fetch(src).then(function (x) { return x.json(); }).then(function (data) {
    Array.prototype.forEach.call(wall.querySelectorAll('.tk-wall__row'), function (row) {
      var chart = data.charts['home-' + row.getAttribute('data-key')], minis = row.querySelector('.tk-wall__minis');
      chart.panels.forEach(function (c, i) {
        var b = document.createElement('button');
        b.type = 'button';
        b.className = 'tk-wall__mini';
        b.title = c.label;
        b.setAttribute('aria-expanded', 'false');
        b.innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" fill="currentColor" aria-hidden="true">' + (draw[c.type] ? draw[c.type](c) : '') + '</svg><span></span>';
        b.querySelector('span').textContent = c.label;
        b.addEventListener('click', function () {
          if (b.classList.contains('is-active')) {
            stage.hidden = true;
            b.classList.remove('is-active');
            b.setAttribute('aria-expanded', 'false');
          } else open(row, b, i);
        });
        minis.appendChild(b);
      });
    });
    // one chart is open from the start, so it is clear what a miniature does
    var first = wall.querySelector('[data-key="historical"]');
    var start = function () { open(first, first.querySelector('.tk-wall__mini'), 0); };
    if (document.readyState === 'complete') start(); else window.addEventListener('load', start);
  }).catch(function () {});
})();
