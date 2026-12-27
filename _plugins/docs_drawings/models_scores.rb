# frozen_string_literal: true

# The drawings on the pages with scores, accruals and the cost of capital, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # five terms that stack up into the safe zone
  DRAWINGS["models/altman-z-score-private-firms"] = lambda do |d|
    u, base, x, wd = d.s(58, 52), d.s(222, 200), d.s(170, 0), d.s(150, 96)
    y = ->(v) { base - v * u }
    right = d.s(620, 226)
    [[0, 1.23, "f-o", "Distress", "o-t"], [1.23, 2.9, "f-m", "Grey zone", "m"], [2.9, 3.6, "f-a", "Safe", "a-t"]].each { |a, b, cls, l, tc| d.rect(x, y.(b), right - x, y.(a) - y.(b), cls, 0); d.t(right + 14, y.((a + b) / 2) + 5, l, tc) }
    at = 0.0
    [0.43, 0.42, 0.62, 0.38, 1.20].each_with_index { |v, i| d.bar(x + d.s(60, 14), y.(at + v) + 1, wd, v * u - 2, i.even? ? "u-a" : "f-a f-more", "X#{i + 1}: #{format("%.2f", v)}", :size => d.s(13, 11)); at += v }
    d.line(x + d.s(60, 14) + wd, y.(3.05), right, y.(3.05), "s-t")
    d.t(x + d.s(80, 24) + wd, y.(3.05) + d.s(20, 18), ["Score: 3.05", "Score: 3.05"], "t")
    d.t(x - 12, y.(2.9) + 5, "2.90", "m", :end, :bold => false) if d.big?
    d.t(x - 12, y.(1.23) + 5, "1.23", "m", :end, :bold => false) if d.big?
    base + 6
  end

  # a gauge with three zones
  DRAWINGS["models/altman-z-score-non-manufacturers"] = lambda do |d|
    r = d.s(160, 132)
    cx, cy = d.s(400, 170), r + 26
    top = 5.0
    [[0, 1.1, "u-o"], [1.1, 2.6, "u-m"], [2.6, top, "u-a"]].each { |a, b, cls| d.slice(cx, cy, r, -0.25 + a / top / 2 + 0.003, -0.25 + b / top / 2 - 0.003, cls, :inner => r * 0.72) }
    pt = ->(v, q) { a = Math::PI * (1 - v / top); [cx + q * Math.cos(a), cy - q * Math.sin(a)] }
    [[1.1, :end], [2.6, :start]].each { |v, a| x, y = pt.(v, r + 10); d.t(x, y, v.to_s, "m", a) }
    x, y = pt.(3.59, r * 0.84)
    d.path("M#{cx} #{cy}L#{x.round(1)} #{y.round(1)}", "p-t", :width => 6)
    d.circle(cx, cy, 11, "t")
    d.t(cx - r * 0.4, cy - 12, ["1.31 + 0.98 +|0.67 + 0.63", ""], "m", :mid, :bold => false) if d.big?
    d.t(cx + r + d.s(20, 0), cy - r * 0.55, "3.59: well into|the safe zone", "a-t") if d.big?
    d.t(cx - r - 16, cy - 8, "Distress", "o-t", :end) if d.big?
    d.t(cx + r + 16, cy - 8, "Safe", "a-t") if d.big?
    unless d.big?
      d.t(cx - r, cy + 22, "Distress", "o-t")
      d.t(cx + r, cy + 22, "Safe: 3.59", "a-t", :end)
    end
    cy + d.s(16, 30)
  end

  # a constant and four terms on one line
  DRAWINGS["models/altman-emerging-market-score"] = lambda do |d|
    u, h, y = d.w / 7.4, d.s(62, 54), 34
    parts = [[3.25, "u-m", ["Constant: 3.25", "3.25"]], [1.31, "u-a", "1.31"], [0.98, "f-a f-more", "0.98"], [0.67, "u-a", "0.67"], [0.63, "f-a f-more", "0.63"]]
    d.strip(y, h, parts, :wide => 6.84 * u, :size => d.s(16, 13))
    d.t(6.84 * u, 22, "Score: 6.84", "t", :end)
    d.line(6.84 * u, y - 4, 6.84 * u, y + h + 40, "s-t dash")
    z = y + h + 12
    [[0, 4.35, "f-o f-more", ["Distress, up to 4.35", "Distress"], "o-t"], [4.35, 5.85, "f-m f-more", ["Grey zone", "Grey"], "m"], [5.85, 7.4, "f-a f-more", ["Safe, from 5.85", "Safe"], "a-t"]].each { |a, b, cls, l, _| d.bar(a * u, z, (b - a) * u - 2, 28, cls, l, :size => d.s(13, 12)) }
    z + 34
  end

  # a swimmer who goes under once
  DRAWINGS["models/taffler-z-score"] = lambda do |d|
    sea, u = d.s(196, 176), d.s(29, 26)
    v = [3.2, 1.22, 1.25, -3.2, 2.9]
    names = [["Constant: 3.20", "3.20"], ["Profit: 1.22", "1.22"], ["Assets: 1.25", "1.25"], ["Debts due: -3.20", "-3.20"], ["Days of cash: 2.90", "2.90"]]
    slot = (d.w - d.s(150, 0)) / 5.0
    at = 0
    pts = [[0, sea]]
    d.rect(0, sea, d.w, d.s(34, 32), "f-o", 0)
    v.each_with_index do |q, i|
      a = at
      at += q
      x = i * slot
      d.shape([[x + 3, sea - a * u], [x + slot - 3, sea - at * u], [x + slot - 3, sea], [x + 3, sea]], q.negative? ? "f-o f-more" : i.even? ? "u-a" : "f-a f-more")
      d.path("M#{x + 3} #{sea - a * u}L#{x + slot - 3} #{sea - at * u}", q.negative? ? "p-o" : "p-a", :width => 4)
      d.t(x + slot / 2, sea - d.s(12, 10), names[i], "t", :mid)
      pts << [x + slot, sea - at * u]
    end
    d.circle(5 * slot - 3 - d.s(0, 4), sea - at * u, 7, "a-t")
    d.t(d.s(5 * slot + 12, d.w - 14), sea - at * u + d.s(5, -14), ["Score: 5.36", "Score: 5.36"], "a-t", d.s(:start, :end))
    d.path("M0 #{sea}H#{d.w}", "p-t", :width => 2)
    d.t(8, sea + d.s(22, 21), ["Below zero: the profile of companies that failed", "Below zero: companies that failed"], "o-t")
    sea + d.s(40, 38)
  end

  # nine tests on a sheet, seven ticks
  DRAWINGS["models/piotroski-score"] = lambda do |d|
    tests = [["Profit", 1], ["Cash flow", 1], ["Return up", 1], ["Cash above profit", 0], ["Less debt", 1], ["More liquid", 1], ["No new shares", 1], ["Margin up", 0], ["Turnover up", 1]]
    w = d.s(230, 172)
    if d.big?
      [[0, 4, "Profitability"], [4, 3, "Debt and liquidity"], [7, 2, "Efficiency"]].each_with_index do |(from, n, head), c|
        x = 40 + c * (w + 30)
        d.rect(x, 8, w, 208, "f-m", 6)
        d.t(x + 18, 36, head, "t")
        d.line(x + 18, 46, x + w - 18, 46, "s-m")
        n.times { |i| y = 72 + i * 38; ok = tests[from + i][1] == 1; ok ? d.tick(x + 30, y - 5, 18, "p-a") : d.cross(x + 30, y - 5, 18, "p-o"); d.t(x + 54, y, tests[from + i][0], ok ? "a-t" : "o-t") }
      end
      d.t(40 + 3 * (w + 30) + 4, 108, "7", "a-t", :start, :size => 64)
      d.t(40 + 3 * (w + 30) + 4, 134, "of 9", "m")
      224
    else
      d.rect(0, 4, 236, 246, "f-m", 6)
      9.times { |i| y = 28 + i * 26; ok = tests[i][1] == 1; ok ? d.tick(20, y - 4, 14, "p-a") : d.cross(20, y - 4, 14, "p-o"); d.t(40, y, tests[i][0], ok ? "a-t" : "o-t") }
      d.t(262, 128, "7", "a-t", :start, :size => 52)
      d.t(262, 150, "of 9", "m")
      256
    end
  end

  # seven indices up and down from the constant
  DRAWINGS["models/beneish-m-score"] = lambda do |d|
    off, base, u = 5, d.s(212, 194), d.s(57, 51)
    wd = d.w - d.s(230, 0)
    at = -4.84 + off
    l = [["DSRI", 0.92], ["GMI", 0.528], ["AQI", 0.404], ["SGI", 0.892], ["DEPI", 0.115], ["SGAI", -0.172], ["LVGI", -0.327]].map do |n, v|
      a = at
      at += v
      [a, at, v.negative? ? "u-o" : "u-a", v.abs > 0.3 ? format("%+.2f", v) : nil, n, v.negative? ? "o-t" : "a-t"]
    end
    d.steps(base, u, l, :wide => wd, :size => d.s(13, 10.5))
    d.line(0, base - 3.22 * u, wd, base - 3.22 * u, "s-o dash")
    d.t(d.s(wd + 12, 0), base - 3.22 * u + d.s(5, -8), ["-1.78: above this,|manipulation is likely", "Above -1.78: manipulation likely"], "o-t")
    d.t(d.s(wd + 12, wd), base - 2.52 * u + d.s(12, 38), ["The score: -2.48", "Score: -2.48"], "t", d.s(:start, :end))
    d.t(d.s(wd + 12, 0), base + d.s(5, 42), ["Starts at -4.84", "The constant to start with: -4.84"], "m", :start, :bold => false)
    base + d.s(30, 48)
  end

  # five ratios on the arms of a star
  DRAWINGS["models/five-variable-beneish-m-score"] = lambda do |d|
    r = d.s(98, 80)
    cx, cy = d.s(330, 170), r + 26
    pt = ->(i, k) { a = i * 2 * Math::PI / 5; [cx + k * r * Math.sin(a), cy - k * r * Math.cos(a)] }
    [1.0, 0.5].each { |k| d.shape((0..4).map { |i| pt.(i, k) }, k == 1 ? "f-m" : "f-a f-more") }
    5.times { |i| d.line(cx, cy, *pt.(i, 1.0), "s-m") }
    d.shape((0..4).map { |i| pt.(i, 0.5) }, "p-a f-none", :width => 3)
    5.times { |i| d.circle(*pt.(i, 0.5), 5, "a-t") }
    [["Receivables: 1", "Receivables: 1", :mid], ["Margin: 1", "Margin: 1", :start], ["Asset quality: 1", "Assets: 1", :start], ["Sales: 1", "Sales: 1", :end], ["Depreciation: 1", "Depr.: 1", :end]].each_with_index { |(a, b, at), i| x, y = pt.(i, 1.06); d.t(x + (at == :start ? 8 : at == :end ? -8 : 0), y + (i.zero? ? -6 : 8), [a, b], "a-t", at) }
    lx = cx + r + d.s(150, 0)
    d.t(d.s(lx, cx), d.s(cy - 16, 2 * r + 52), ["Nothing changed from last year:|every index is 1, the score -2.92", "No index changed: score -2.92"], "t", d.s(:start, :mid))
    d.t(d.s(lx, cx), d.s(cy + 30, 2 * r + 72), ["The alarm goes off above -2.22", "Alarm above -2.22"], "o-t", d.s(:start, :mid))
    2 * r + d.s(24, 80)
  end

  # the odds on an S-shaped curve
  DRAWINGS["models/ohlson-o-score"] = lambda do |d|
    left, top, h = d.s(110, 44), 16, d.s(196, 176)
    w = d.w - left - d.s(150, 6)
    p = ->(o) { 1 / (1 + Math.exp(-o)) }
    x = ->(o) { left + (o + 6) / 12.0 * w }
    y = ->(v) { top + h - v * h }
    pts = (0..60).map { |i| o = -6 + i * 0.2; [x.(o), y.(p.(o))] }
    d.shape(pts + [[left + w, y.(0)], [left, y.(0)]], "f-o")
    d.path(d.poly(pts), "p-o", :width => 4)
    d.path("M#{x.(-1.81)} #{y.(0)}V#{y.(p.(-1.81))}H#{left}", "p-t p-dash", :width => 2)
    d.circle(x.(-1.81), y.(p.(-1.81)), 8, "t")
    d.t(x.(-1.81) - 4, y.(0.14) - 18, ["Score -1.81: a chance of 14%", "-1.81: 14%"], "t", :end)
    [0, 0.5, 1].each { |v| d.t(left - 8, y.(v) + 5, "#{(v * 100).round}%", "m", :end, :bold => false) }
    [-6, -3, 0, 3, 6].each { |o| d.t(x.(o), top + h + 20, o.to_s, "m", o == 6 ? :end : :mid, :bold => false) }
    d.t(d.s(left + w + 14, d.w), top + h + d.s(20, 40), ["O-score", "O-score"], "m", d.s(:start, :end))
    d.t(x.(1.4), y.(0.4), ["Chance of|bankruptcy", "Chance of|bankruptcy"], "o-t")
    d.line(left, top + h, left + w, top + h, "l")
    top + h + d.s(28, 48)
  end

  # the tail of a bell
  DRAWINGS["models/zmijewski-score"] = lambda do |d|
    top, h, w, l = 20, d.s(186, 166), d.s(640, 330), d.s(110, 5)
    x = ->(z) { l + (z + 3.2) / 6.4 * w }
    y = ->(z) { top + h - Math.exp(-z * z / 2) * h }
    pts = (0..64).map { |i| z = -3.2 + i * 0.1; [x.(z), y.(z)] }
    d.shape(pts, "f-m f-more")
    cut = pts.select { |a, _| a <= x.(-1.16) } + [[x.(-1.16), y.(-1.16)], [x.(-1.16), top + h], [l, top + h]]
    d.shape(cut, "u-o")
    d.path(d.poly(pts), "p-t", :width => 3)
    d.line(x.(-1.16), y.(-1.16) - 34, x.(-1.16), top + h, "s-o")
    d.t(x.(-1.16) - 8, y.(-1.16) - 24, ["Score: -1.16", "X = -1.16"], "o-t", :end)
    d.t(x.(-1.3), top + h - 14, "12%", "t", :end, :size => d.s(20, 16))
    d.t(x.(0), top + h - d.s(62, 48), ["Probability of|bankruptcy: the area|left of the score", "The area to the|left: 12%"], "t", :mid)
    d.t(x.(0), top + h + 20, "0", "m", :mid, :bold => false)
    d.line(l, top + h, l + w, top + h, "l")
    top + h + 28
  end

  # the terms against the cut-off
  DRAWINGS["models/springate-score"] = lambda do |d|
    u, h, y = d.w / 1.2, d.s(70, 60), 38
    d.strip(y, h, [[0.412, "u-a", "0.41", ["Working capital", "Capital"], "a-t"], [0.307, "f-a f-more", "0.31", ["Operating profit", "Profit"], "a-t"], [0.198, "u-a", "0.20", ["Profit before tax", "Pre-tax"], "a-t"], [0.2, "f-a f-more", "0.20", ["Sales", "Sales"], "a-t"]], :wide => 1.117 * u, :size => d.s(17, 14))
    d.line(0.862 * u, y - 8, 0.862 * u, y + h + 4, "s-o dash")
    d.t(0.862 * u, 18, ["Cut-off: 0.862", "Cut-off: 0.862"], "o-t", d.s(:mid, :end))
    d.t(1.117 * u, 18, "1.12", "t", :end)
    y + h + 30
  end

  # the terms far above the healthy line
  DRAWINGS["models/grover-score"] = lambda do |d|
    base, u, x, wd = d.s(214, 194), d.s(275, 245), d.s(290, 20), d.s(190, 124)
    at = 0
    [[0.057, "u-m", nil, ["Constant: 0.06", "Constant: 0.06"], "m"], [0.33, "u-a", "0.33", ["Working capital", "Working capital"], "a-t"], [0.34, "f-a f-more", "0.34", ["Operating income", "Operating income"], "a-t"]].each do |v, cls, n, l, tc|
      d.bar(x, base - (at + v) * u, wd, v * u - 2, cls, n, :size => d.s(20, 17))
      d.t(x + wd + d.s(24, 14), base - (at + v / 2) * u + (at.zero? ? 0 : 5), l, tc)
      at += v
    end
    d.line(d.s(120, 0), base - 0.01 * u, d.w, base - 0.01 * u, "s-o")
    d.t(d.w, base + 20, ["Healthy from 0.01", "Healthy from 0.01"], "o-t", :end)
    d.t(x - 14, base - at * u / 2 + 5, "Score: 0.73", "t", :end) if d.big?
    d.t(x, base + 20, "Score: 0.73", "t") unless d.big?
    base + 28
  end

  # nine terms against the constant
  DRAWINGS["models/fulmer-h-score"] = lambda do |d|
    u, h = d.w / 6.3, d.s(56, 50)
    d.t(0, 14, ["The nine terms together: 6.15", "Nine terms: 6.15"], "a-t")
    v = [["V7", 2.65], ["V9", 1.24], ["V6", 0.93], ["V1", 0.55], ["V8", 0.33], ["V4", 0.25], ["V2", 0.20]]
    d.strip(24, h, v.each_with_index.map { |(n, q), i| [q, i.even? ? "u-a" : "f-a f-more", q > d.s(0.2, 0.5) ? n : nil] }, :wide => 6.15 * u, :size => d.s(15, 13))
    y = 24 + h + 34
    d.t(0, y - 10, ["The constant they have to beat: 6.08", "Constant: 6.08"], "o-t")
    d.bar(0, y, 6.075 * u, h, "u-o", "6.08", :size => d.s(17, 14))
    d.line(6.075 * u + 1, 20, 6.075 * u + 1, y + h + 6, "s-t dash")
    d.t(6.15 * u, y + h + 22, ["0.07 ahead: no failure predicted", "0.07 ahead"], "t", :end)
    y + h + 30
  end

  # what is left for the shareholders on the last day
  DRAWINGS["models/merton-distance-to-default"] = lambda do |d|
    left, base, h = d.s(130, 34), d.s(224, 202), d.s(200, 178)
    w = d.s(560, 296)
    x = ->(v) { left + v * w / 140.0 }
    y = ->(v) { base - v * h / 82.0 }
    d.shape([[x.(0), y.(0)], [x.(80), y.(0)], [x.(80), y.(80)]], "f-o")
    d.shape([[x.(80), y.(0)], [x.(140), y.(0)], [x.(140), y.(60)]], "f-a")
    d.path("M#{x.(0)} #{y.(0)}L#{x.(80)} #{y.(80)}H#{x.(140)}", "p-o", :width => 3)
    d.path("M#{x.(0)} #{y.(0)}H#{x.(80)}L#{x.(140)} #{y.(60)}", "p-a", :width => 5)
    d.line(x.(100), y.(0), x.(100), y.(20), "s-t dash")
    d.circle(x.(100), y.(20), 8, "a-t")
    d.t(x.(100) + d.s(14, 12), y.(20) + d.s(14, 14), ["Shareholders: 20", "20"], "a-t")
    d.t(x.(68), y.(80) - 10, ["Lenders: at most the debt of 80", "Lenders: at most 80"], "o-t", :start) if d.big?
    d.t(x.(0), y.(80) - 6, "Lenders: at most 80", "o-t") unless d.big?
    d.t(x.(52), y.(12), ["Default: all to the lenders", "Default"], "o-t", :mid) if d.big?
    [0, 80, 100].each { |v| d.t(x.(v), base + 20, v.to_s, v == 100 ? "t" : "m", :mid, :bold => v == 100) }
    d.t(d.s(x.(140) + 14, d.w), base + d.s(20, 40), ["Value of the assets", "Value of the assets"], "m", d.s(:start, :end))
    d.line(x.(0), base, x.(140), base, "l")
    base + d.s(28, 48)
  end

  # the assets, and how far they can fall
  DRAWINGS["models/naive-distance-to-default"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(2, 1.8), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 40 * u, wd, 40 * u, "u-o", ["Debt: 40", "Debt: 40"], :size => d.s(18, 15))
    d.bar(x, base - 100 * u, wd, 60 * u - 2, "u-a", ["Shares: 60", "Shares: 60"], :size => d.s(18, 15))
    lx = x + wd + d.s(30, 16)
    d.arrow(lx, base - 98 * u, lx, base - 42 * u, "a")
    d.t(lx + 14, base - 70 * u, ["The value can fall by 60", "Can fall|by 60"], "a-t")
    d.line(x + wd, base - 40 * u, d.w, base - 40 * u, "s-o dash")
    d.t(lx + 14, base - 40 * u + 22, ["Below the debt: default", "Default"], "o-t")
    d.t(x - 14, base - 50 * u + 5, "Assets: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # a ladder of ratings
  DRAWINGS["models/synthetic-credit-rating"] = lambda do |d|
    names = %w[AAA AA A A- BBB BB B CCC]
    top, row = 12, d.s(27, 25)
    x, w = d.s(520, 226), d.s(130, 88)
    [x, x + w].each { |a| d.path("M#{a} #{top - 4}V#{top + 8 * row + 4}", "p-m", :width => 6) }
    names.each_with_index { |n, i| y = top + (i + 0.5) * row; d.rect(x + 3, y - row * 0.36, w - 6, row * 0.72, i == 3 ? "u-a" : "f-m f-more", 2); d.t(x + w / 2, y + 5, n, i == 3 ? "t" : "m", :mid, :bold => i == 3) }
    y = top + 3.5 * row
    s = d.s(46, 27)
    4.times { |i| d.rect(d.s(90, 0) + i * (s + 4), y - s - 4, s, s, "u-a", 4); d.t(d.s(90, 0) + i * (s + 4) + s / 2, y - s / 2 + 1, "10", "t", :mid, :size => d.s(15, 11)) }
    d.rect(d.s(90, 0), y + 8, s, s, "u-m", 4)
    d.t(d.s(90, 0) + s / 2, y + 8 + s / 2 + 5, "10", "t", :mid, :size => d.s(15, 11))
    d.t(d.s(90, 0), y - s - 16, ["Operating income: 40", "Income: 40"], "a-t")
    d.t(d.s(90, 0) + s + d.s(12, 8), y + 8 + s / 2 + 5, ["Interest: 10, covered four times", "Interest: 10"], "m")
    d.arrow(d.s(90, 0) + 4 * (s + 4) + d.s(14, 6), y - d.s(4, 14), x - 10, y - d.s(0, 4), "a")
    d.t(x + w + 20, y + 5, "Coverage of 4 gives a large|company an A-", "a-t") if d.big?
    d.t(x + w + 20, top + row, "Low interest", "m", :start, :bold => false) if d.big?
    d.t(x + w + 20, top + 7.7 * row, "High interest", "m", :start, :bold => false) if d.big?
    top + 8 * row + 10
  end

  # two ranks per company, the lowest sum first
  DRAWINGS["models/magic-formula"] = lambda do |d|
    row, u, x = d.s(62, 56), d.s(110, 46), d.s(130, 30)
    [["A", 1, 2, 3], ["B", 3, 1, 4], ["C", 2, 3, 5]].each_with_index do |(n, a, b, sum), i|
      y = 28 + i * row
      d.t(x - 14, y + row * 0.36 + 5, d.big? ? "Company #{n}" : n, i.zero? ? "t" : "m", :end)
      d.bar(x, y, a * u - 2, row * 0.72, "u-a", a.to_s, :size => d.s(16, 14))
      d.bar(x + a * u, y, b * u - 2, row * 0.72, "u-o", b.to_s, :size => d.s(16, 14))
      d.t(x + sum * u + 12, y + row * 0.36 + 5, d.big? ? "Total #{sum}#{", first" if i.zero?}" : sum.to_s, i.zero? ? "t" : "m")
    end
    d.t(x, 16, ["Rank on earnings yield", "Rank on yield"], "a-t")
    d.t(d.s(x + 5 * u, d.w), 16, ["Rank on return on capital", "Rank on return"], "o-t", :end)
    28 + 3 * row
  end

  # eight signals, on or off
  DRAWINGS["models/mohanram-g-score"] = lambda do |d|
    names = [["Return on|assets", "Return"], ["Cash return|on assets", "Cash|return"], ["Cash above|profit", "Cash|flow"], ["Steady|profit", "Steady|profit"], ["Steady|sales", "Steady|sales"], ["Research", "Research"], ["Investment", "Invest-|ment"], ["Advertising", "Adver-|tising"]]
    on = [1, 1, 1, 0, 1, 1, 0, 1]
    per = d.s(8, 4)
    slot, h = d.w / per.to_f, d.s(96, 76)
    8.times do |i|
      x, y = i % per * slot, 4 + i / per * (h + 6)
      d.rect(x + 2, y, slot - 4, h, on[i] == 1 ? "u-a" : "f-o f-more", 4)
      d.t(x + slot / 2, y + d.s(36, 28), on[i].to_s, on[i] == 1 ? "t" : "o-t", :mid, :size => d.s(24, 19))
      d.t(x + slot / 2, y + d.s(62, 49), names[i], on[i] == 1 ? "t" : "o-t", :mid, :size => d.s(13, 11))
    end
    b = 4 + 8 / per * (h + 6)
    d.t(0, b + 20, ["Six of the eight signals are met. A score of 6 to 8 is high", "Six of the eight: a high score"], "t")
    b + 28
  end

  # a thousand companies and the ones that misstate
  DRAWINGS["models/dechow-f-score"] = lambda do |d|
    per = d.s(50, 40)
    s = d.w / per.to_f * d.s(0.78, 1.0)
    top = d.s(12, 30)
    hot = d.s([[7, 5], [31, 11], [42, 3]], [[6, 6], [27, 14], [33, 21]])
    1000.times do |i|
      c, r = i % per, i / per
      hit = hot.include?([c, r])
      d.circle((c + 0.5) * s, top + (r + 0.5) * s * d.s(0.78, 1.0), hit ? s * d.s(0.42, 0.62) : s * d.s(0.2, 0.26), hit ? "o-t" : "u-m")
    end
    b = top + 1000 / per * s * d.s(0.78, 1.0)
    lx = per * s + 16
    if d.big?
      d.t(lx, 80, "About 3 in 1,000|companies like this|misstate: 0.31%", "o-t")
      d.t(lx, 160, "0.84 times the|average risk", "t")
    else
      d.t(0, 16, "0.31%: about 3 in 1,000", "o-t")
      d.t(0, b + 20, "0.84 times the average risk", "t")
    end
    b + d.s(8, 28)
  end

  # six signs, four of them on
  DRAWINGS["models/montier-c-score"] = lambda do |d|
    names = [["Profit runs ahead of cash", "Profit ahead of cash"], ["Customers pay later", "Customers pay later"], ["Inventory builds up", "Inventory builds up"], ["Other current assets grow", "Other assets grow"], ["Depreciation is lowered", "Depreciation lowered"], ["Total assets grow fast", "Assets grow fast"]]
    on = [1, 1, 0, 1, 0, 1]
    cols = d.s(2, 1)
    wd, row = d.s(330, 236), d.s(46, 34)
    6.times do |i|
      x, y = i / (6 / cols) * (wd + 16), 6 + i % (6 / cols) * row
      d.rect(x, y, wd, row - 6, on[i] == 1 ? "f-o f-more" : "f-m", 4)
      on[i] == 1 ? d.cross(x + 22, y + row / 2 - 3, d.s(15, 12), "p-o") : d.line(x + 15, y + row / 2 - 3, x + 29, y + row / 2 - 3, "s-m")
      d.t(x + 44, y + row / 2 + 2, names[i], on[i] == 1 ? "o-t" : "m")
    end
    lx = cols * (wd + 16) + d.s(24, 8)
    d.t(lx, d.s(68, 104), "4", "o-t", :start, :size => d.s(56, 46))
    d.t(lx, d.s(94, 126), ["of 6 warning signs", "of 6"], "m")
    6 + 6 / cols * row
  end

  # income with and without cash behind it
  DRAWINGS["models/accruals-ratio"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Net income: 100", "Net income: 100"])
    d.strip(38, d.s(78, 66), [[80, "u-a", "80", ["Received in cash", "Received in cash"], "a-t"], [20, "u-o", "20", ["Accruals", "Accruals"], "o-t"]], :size => d.s(22, 18))
    38 + d.s(78, 66) + 30
  end

  # terms on two sides of a string
  DRAWINGS["models/kaplan-zingales-index"] = lambda do |d|
    cx, u, row = d.s(430, 166), d.s(300, 118), d.s(40, 37)
    items = [[["Debt", "Debt"], 0.94], [["Tobin's Q", "Q"], 0.42], [["Cash flow", "Cash flow"], -0.10], [["Cash", "Cash"], -0.13], [["Dividends", "Dividends"], -0.39]]
    d.path("M#{cx} 26V#{36 + 5 * row}", "p-m", :width => 3)
    items.each_with_index do |(n, v), i|
      y = 52 + i * row
      x = cx + v * u
      c = v.positive? ? "o" : "a"
      d.line(cx, y, x, y, "s-#{c}")
      d.circle(x, y, d.s(10, 8) + v.abs * d.s(12, 9), "u-#{c}")
      d.t(cx + (v.positive? ? -12 : 12), y + 5, n, "#{c}-t", v.positive? ? :end : :start)
      d.t(x + (v.positive? ? 1 : -1) * (d.s(18, 13) + v.abs * d.s(12, 9)), y + 5, format("%.2f", v), "t", v.positive? ? :start : :end)
    end
    d.t(cx - 14, 16, ["Loosens", "Loosens"], "a-t", :end)
    d.t(cx + 14, 16, ["Tightens", "Tightens"], "o-t")
    b = 52 + 5 * row
    d.t(cx, b + 4, ["Together 0.74: more tight than loose", "Together 0.74"], "t", :mid)
    b + 12
  end

  # six terms left and right of zero
  DRAWINGS["models/whited-wu-index"] = lambda do |d|
    l = [[["Size", "Size"], -0.304], [["Pays a dividend", "Dividend"], -0.062], [["Industry growth", "Industry"], 0.010], [["Cash flow", "Cash flow"], -0.009], [["Debt", "Debt"], 0.006], [["Sales growth", "Sales"], -0.004]]
    zero, u, row = d.s(620, 246), d.s(1500, 640), d.s(35, 32)
    l.each_with_index do |(n, v), i|
      y = 6 + i * row
      wd = [v.abs * u, 2].max
      d.rect(v.negative? ? zero - wd : zero, y, wd, row - 8, v.negative? ? "u-a" : "u-o", 2)
      d.t(zero + d.s(40, 22), y + row / 2 + 1, n, v.negative? ? "a-t" : "o-t")
      d.t(zero - wd - 8, y + row / 2 + 1, format("%.3f", v), "a-t", :end) if v.negative?
      d.t(d.w, y + row / 2 + 1, format("%.3f", v), "o-t", :end) if v.positive? && d.big?
    end
    b = 6 + 6 * row
    d.line(zero, 0, zero, b, "s-t")
    d.t(zero, b + 18, ["Together -0.36, nearly all of it from size", "Together -0.36"], "t", :end)
    b + 26
  end

  # the index over size, for young and old firms
  DRAWINGS["models/size-age-index"] = lambda do |d|
    left, top, h = d.s(120, 38), 18, d.s(196, 176)
    w = d.w - left - d.s(190, 56)
    f = ->(s, a) { -0.737 * s + 0.043 * s * s - 0.04 * a }
    x = ->(s) { left + (s - 1) / 7.4 * w }
    y = ->(v) { top + (0 - v) * h / 4.7 }
    [[0, "p-m", ["Just listed", "New"]], [10, "p-a", ["10 years", "10 yrs"]], [30, "p-m", ["30 years", "30 yrs"]]].each do |a, cls, l|
      pts = (0..37).map { |i| s = 1 + i * 0.2; [x.(s), y.(f.(s, a))] }
      d.path(d.poly(pts), cls, :width => a == 10 ? 5 : 2.5)
      d.t(pts.last[0] + 10, pts.last[1] + 5, l, a == 10 ? "a-t" : "m")
    end
    d.circle(x.(4.605), y.(-2.88), 9, "o-t")
    d.line(x.(4.605), y.(-2.88), x.(4.605), top + h, "s-o dash")
    d.t(x.(4.605) - 10, y.(-4.4), ["Assets of 100 million: -2.88", "100 million: -2.88"], "o-t", :end)
    [0, -2, -4].each { |v| d.t(left - 8, y.(v) + 5, v.to_s, "m", :end, :bold => false); d.line(left, y.(v), left + w, y.(v), "s-m thin") }
    d.t(x.(1), top + h + 20, ["Small", "Small"], "m", :start, :bold => false)
    d.t(x.(8.4), top + h + 20, ["Large", "Large"], "m", :end, :bold => false)
    d.t(x.(5.2), y.(-0.55), ["Higher: harder to raise money", "Higher: harder|to raise money"], "t", :mid)
    d.line(left, top + h, left + w, top + h, "l")
    top + h + 28
  end

  # three parts that add up to the total
  DRAWINGS["models/accrual-components"] = lambda do |d|
    base, u = d.s(218, 198), d.s(37, 33)
    d.steps(base, u, [[0, 3, "u-a", "3%", ["Working capital", "Working|capital"], "a-t"], [3, 5, "f-a f-more", "+2%", ["Long-term operating assets", "Long-term|assets"], "a-t"], [5, 5.04, "m", nil, ["Financial items: 0%", "Financial|0%"], "m"], [0, 5, "u-o", "5%", ["Total accruals", "Total"], "o-t"]], :size => d.s(19, 16))
    base + d.s(30, 46)
  end

  # accruals of three years below and above zero
  DRAWINGS["models/accounting-conservatism"] = lambda do |d|
    mid, u, wd = d.s(76, 70), d.s(56, 50), d.s(620, d.w)
    slot = wd / 3.0
    [[-2, ["Two years ago", "2 years ago"]], [-1, ["Last year", "Last year"]], [1, ["This year", "This year"]]].each_with_index do |(v, l), i|
      x = i * slot + slot * 0.14
      d.bar(x, v.negative? ? mid : mid - u, slot * 0.72, v.abs * u, v.negative? ? "u-a" : "u-o", format("%+d", v), :size => d.s(20, 16))
      d.t(x + slot * 0.36, mid + 2 * u + 24, l, "m", :mid)
    end
    d.line(0, mid, wd, mid, "s-t")
    d.t(d.s(wd + 24, 0), d.s(mid + u, mid + 2 * u + 48), ["Together -2|on assets of 100", "Together -2 on assets of 100"], "t")
    mid + 2 * u + d.s(32, 56)
  end

  # the expected share of each first digit
  DRAWINGS["models/benford-s-law-score"] = lambda do |d|
    base, u, slot = d.s(212, 192), d.s(620, 550), d.w / 9.0
    (1..9).each do |n|
      v = Math.log10(1 + 1.0 / n)
      x = (n - 1) * slot
      d.rect(x + slot * 0.12, base - v * u, slot * 0.76, v * u, n == 1 ? "u-o" : "u-a", 3)
      d.t(x + slot / 2, base - v * u - 8, d.big? ? "#{(v * 100).round(1)}%" : (v * 100).round(1).to_s, n == 1 ? "o-t" : "a-t", :mid)
      d.t(x + slot / 2, base + 24, n.to_s, "t", :mid, :size => d.s(18, 15))
    end
    d.t(d.w, d.s(40, 34), ["How often each digit comes first", "Share of first digits, in %"], "m", :end)
    d.line(0, base, d.w, base, "l")
    base + 32
  end

  # four changes of the earnings, up and down
  DRAWINGS["models/earnings-consistency"] = lambda do |d|
    base, u, wd = d.s(208, 188), d.s(42, 37), d.s(620, 270)
    at = 0
    l = [1, 2, 1, -1].each_with_index.map { |v, i| a = at; at += v; [a, at, v.positive? ? "u-a" : "u-o", format("%+d", v), d.big? ? "Year #{i + 1}" : (i + 1).to_s, "m"] }
    d.steps(base, u, l, :wide => wd, :size => d.s(20, 16))
    d.line(wd, base - 3 * u, wd + 16, base - 3 * u, "s-m thin")
    d.path("M#{wd + 16} #{base}V#{base - 3 * u}", "p-t", :width => 3)
    d.t(wd + d.s(30, 24), base - 1.7 * u, ["3 higher after", "3 higher"], "t")
    d.t(wd + d.s(30, 24), base - 1.7 * u + 20, ["moves of 5 in total", "of 5"], "t")
    base + 30
  end

  # points around an expected line, one far above it
  DRAWINGS["models/discretionary-accruals"] = lambda do |d|
    rnd = Random.new(11)
    left, top, h = d.s(120, 34), 16, d.s(200, 178)
    w = d.w - left - d.s(210, 6)
    x = ->(v) { left + v * w }
    y = ->(v) { top + h - v * h / 12.0 }
    line = ->(v) { 2 + v * 8 }
    34.times { v = 0.03 + rnd.rand * 0.94; q = line.(v) + (rnd.rand - 0.5) * 2.6; d.circle(x.(v), y.(q), d.s(5, 4), "u-m") unless v.between?(0.57, 0.68) && q > 6.5 }
    d.path("M#{x.(0)} #{y.(2)}L#{x.(1)} #{y.(10)}", "p-a", :width => 3)
    d.path("M#{x.(0.625)} #{y.(7)}V#{y.(10)}", "p-o", :width => 5)
    d.circle(x.(0.625), y.(10), 9, "o-t")
    d.circle(x.(0.625), y.(7), 7, "a-t")
    d.t(x.(0.625) - 14, y.(10) + 5, ["This company: 10%", "10%"], "o-t", :end)
    d.t(x.(0.625) + 14, y.(7) + d.s(18, 18), ["Expected: 7%", "7%"], "a-t")
    d.t(x.(0.625) - 10, y.(8.5) + 5, ["3% on top", "3%"], "t", :end)
    d.t(d.s(x.(1) + 12, x.(1)), d.s(y.(10) + 5, y.(11)), ["What the growth and the|fixed assets explain", "Explained"], "a-t", d.s(:start, :end))
    d.t(x.(1), top + h + 20, ["Growth and fixed assets", "Growth and fixed assets"], "m", :end, :bold => false)
    d.t(left - 8, y.(11) , ["Accruals", ""], "m", :end, :bold => false) if d.big?
    d.line(left, top + h, x.(1), top + h, "l")
    d.line(left, top, left, top + h, "l")
    top + h + 28
  end

  # seven tests on a list
  DRAWINGS["models/graham-criteria"] = lambda do |d|
    l = [[["Large enough", "Large enough"], 1], [["Strong finances", "Strong finances"], 0], [["Profit every year", "Profit every year"], 1], [["Long dividend record", "Dividend record"], 0], [["Earnings growth", "Earnings growth"], 1], [["Moderate price to earnings", "Price to earnings"], 1], [["Moderate price to assets", "Price to assets"], 1]]
    row, wd = d.s(33, 32), d.s(420, 230)
    l.each_with_index do |(n, ok), i|
      y = 4 + i * row
      d.rect(0, y, wd, row - 4, ok == 1 ? "f-a" : "f-o", 3)
      ok == 1 ? d.tick(20, y + row / 2 - 2, 14, "p-a") : d.cross(20, y + row / 2 - 2, 13, "p-o")
      d.t(42, y + row / 2 + 3, n, ok == 1 ? "a-t" : "o-t")
    end
    cx = wd + d.s(150, 56)
    r = d.s(92, 46)
    cy = 4 + 3.5 * row
    d.ring(cx, cy, r, [[1, "u-a"]] * 5 + [[1, "u-o"]] * 2, :inner => 0.66)
    d.t(cx, cy + d.s(8, 5), d.s("5 of 7", "5 of 7"), "t", :mid, :size => d.s(24, 14))
    4 + 7 * row
  end

  # what was put in and what it brings each year
  DRAWINGS["models/return-on-incremental-invested-capital-roiic"] = lambda do |d|
    u, h = d.w / 100.0, d.s(58, 52)
    d.t(0, 14, ["Extra capital invested", "Extra capital"], "o-t")
    d.strip(24, h, [[20, "u-o", "20"]] * 5, :size => d.s(17, 14))
    y = 24 + h + 34
    d.t(0, y - 10, ["Extra profit after tax", "Extra profit"], "a-t")
    d.bar(1, y, 20 * u - 2, h, "u-a", "20", :size => d.s(17, 14))
    d.t(20 * u + 14, y + h / 2 + 5, ["One fifth of the 100, a return of 20%", "One fifth: 20%"], "t")
    y + h + 6
  end

  # from net income to what the owner can take
  DRAWINGS["models/owner-earnings"] = lambda do |d|
    base, u = d.s(220, 200), d.s(2.75, 2.45)
    d.steps(base, u, [[0, 50, "u-a", "50", ["Net income", "Income"], "a-t"], [50, 70, "f-a f-more", "+20", ["Depreciation", "Depr."], "a-t"], [70, 55, "u-o", "-15", ["Maintenance", "Repairs"], "o-t"], [55, 50, "u-o", "-5", ["Working capital", "Working"], "o-t"], [0, 50, "u-m", "50", ["Owner earnings", "Owner"], "t"]], :size => d.s(17, 13))
    base + 30
  end

  # five years around their average
  DRAWINGS["models/normalized-earnings"] = lambda do |d|
    v = [60, 70, 50, 40, 30]
    mid, u, wd = d.s(112, 100), d.s(4, 3.6), d.w - d.s(170, 0)
    slot = wd / 5.0
    v.each_with_index do |q, i|
      x = (i + 0.5) * slot
      o = q - 50
      d.rect(x - slot * 0.36, o.positive? ? mid - o * u : mid, slot * 0.72, o.abs * u, o.positive? ? "u-a" : "f-a f-more", 3) unless o.zero?
      d.t(x, o.negative? ? mid - o * u + 20 : mid - o * u - 10, q.to_s, "a-t", :mid, :size => d.s(17, 14))
      d.t(x, mid + 20 * u + 44, d.big? ? "Year #{i + 1}" : (i + 1).to_s, "m", :mid, :bold => false)
    end
    d.line(0, mid, wd, mid, "s-o")
    d.t(d.s(wd + 12, wd), d.s(mid + 5, mid - 12), ["Normal level: 50", "Normal: 50"], "o-t", d.s(:start, :end))
    mid + 20 * u + 52
  end

  # a target and the dividend that follows it
  DRAWINGS["models/lintner-dividend-model"] = lambda do |d|
    wd = d.w - d.s(190, 72)
    x, y = d.axes(0, 26, wd, d.s(180, 160), [0, 5], [9, 14.4])
    a, b = [10, 10, 11, 12, 13, 14], [10, 10, 10.5, 11.25, 12.125, 13.0625]
    pa, pb = [a, b].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    d.shape(pa + pb.reverse, "f-o")
    d.path(d.poly(pa), "p-o p-dash", :width => 3)
    d.path(d.poly(pb), "p-a", :width => 4)
    (2..5).each { |i| d.line(x.(i), y.(a[i]), x.(i), y.(b[i]), "s-m"); d.circle(x.(i), y.(b[i]), 5, "a-t") }
    d.t(wd + 12, y.(14) + 5, ["Target: 14", "Target 14"], "o-t")
    d.t(wd + 12, y.(13.06) + 5, ["Dividend: 13", "Paid 13"], "a-t")
    d.t(x.(2.4), y.(9.9), ["Each year closes half of the gap", "Closes half of the gap"], "m", :start, :bold => false)
    6.times { |i| d.t(x.(i), y.(9) + 20, i.zero? ? "Today" : d.big? ? "Year #{i}" : i.to_s, "m", i.zero? ? :start : :mid, :bold => false) }
    y.(9) + 28
  end

  # the multiple that is explained and the one that is paid
  DRAWINGS["models/relative-valuation"] = lambda do |d|
    u, h = d.w / 25.0, d.s(58, 52)
    d.t(0, 14, ["What growth, payout and risk explain", "Explained by the regression"], "a-t")
    d.strip(24, h, [[5, "u-a", "5"]] * 4, :wide => 20 * u, :size => d.s(16, 13))
    y = 24 + h + 34
    d.t(0, y - 10, ["What the share trades at", "Trades at"], "o-t")
    d.strip(y, h, [[5, "f-o f-more", "5"]] * 4 + [[5, "u-o", "5"]], :size => d.s(16, 13))
    d.line(20 * u, 18, 20 * u, y + h + 8, "s-t dash")
    d.t(20 * u - 10, y + h + 24, "P/E of 20", "a-t", :end)
    d.t(d.w, y + h + 24, "25", "o-t", :end)
    y + h + 32
  end

  # how the share moves with the market, with and without debt
  DRAWINGS["models/unlevered-beta"] = lambda do |d|
    side, h = d.s(520, 236), d.s(212, 190)
    l = d.s(100, 4)
    cx, cy = l + side / 2.0, 8 + h / 2.0
    k = side / 2.0 / 10
    q = h / 2.0 / 15
    line = ->(b) { [[cx - 10 * k, cy + 10 * b * q], [cx + 10 * k, cy - 10 * b * q]] }
    a, o = line.(1.0), line.(1.5)
    d.shape([[cx, cy], a[1], o[1]], "f-o")
    d.shape([[cx, cy], a[0], o[0]], "f-o")
    d.line(l, cy, l + side, cy, "s-m")
    d.line(cx, 8, cx, 8 + h, "s-m")
    d.path(d.poly(a), "p-a", :width => 4)
    d.path(d.poly(o), "p-o", :width => 4)
    d.t(l + side + 14, o[1][1] + 10, ["With debt: 15% when the market rises 10%", "With|debt: 1.5"], "o-t")
    d.t(l + side + 14, a[1][1] + d.s(5, 14), ["Without debt: 10%", "Without|debt: 1.0"], "a-t")
    d.t(l + side, cy + 18, "Market", "m", :end, :bold => false)
    d.t(cx - 8, 22, "Share", "m", :end, :bold => false)
    8 + h + 8
  end

  # the same beta unlevered, for every debt ratio
  DRAWINGS["models/harris-pringle-unlevered-beta"] = lambda do |d|
    left, top, h = d.s(130, 34), 18, d.s(196, 174)
    w = d.w - left - d.s(260, 6)
    x = ->(q) { left + q * w / 3.0 }
    y = ->(b) { top + h - b * h / 1.65 }
    [[0.5, "p-m p-dash", 2.5], [1.0, "p-a", 5]].each { |k, cls, wd| d.path(d.poly((0..30).map { |i| q = i / 10.0; [x.(q), y.(1.5 / (1 + k * q))] }), cls, :width => wd) }
    d.path("M#{x.(1)} #{y.(0)}V#{y.(0.75)}H#{left}", "p-o p-dash", :width => 2)
    d.circle(x.(1), y.(0.75), 9, "o-t")
    d.t(x.(1) - 12, y.(0.75) + d.s(28, 26), ["0.75", "0.75"], "o-t", :end)
    d.t(d.s(x.(3) + 12, x.(3)), y.(1.5 / 4) + d.s(5, 28), ["Harris and Pringle: 1 + debt ratio", "Harris and Pringle"], "a-t", d.s(:start, :end))
    d.t(d.s(x.(3) + 12, x.(3)), y.(1.5 / 2.5) - d.s(26, 34), ["With a tax rate of 50%|taken into account", "With tax of 50%"], "m", d.s(:start, :end))
    d.t(x.(0) + 8, y.(1.5) - 8, ["Levered beta: 1.5", "Levered: 1.5"], "t")
    [0, 1, 2, 3].each { |q| d.t(x.(q), top + h + 20, q.to_s, "m", q == 3 ? :end : :mid, :bold => false) }
    d.t(x.(3), top + h + d.s(38, 38), ["Debt to equity", "Debt to equity"], "m", :end)
    [0.5, 1, 1.5].each { |b| d.t(left - 8, y.(b) + 5, b.to_s, "m", :end, :bold => false) }
    d.line(left, top + h, x.(3), top + h, "l")
    top + h + 46
  end

  # debt that is set back to its share once a year
  DRAWINGS["models/miles-ezzell-unlevered-beta"] = lambda do |d|
    mid, u, w = d.s(112, 104), d.s(9, 8), d.w - d.s(230, 0)
    slot = w / 4.0
    drift = [[0, 2, 4, 6, 8], [0, -2, -3, -5, -7], [0, 3, 4, 6, 7], [0, -1, -3, -5, -6]]
    d.path("M0 #{mid}H#{w}", "p-a", :width => 4)
    drift.each_with_index do |l, i|
      pts = l.each_with_index.map { |v, k| [i * slot + k * slot / 4.0, mid - v * u] }
      d.shape(pts + [[(i + 1) * slot, mid]], "f-o")
      d.path(d.poly(pts), "p-o", :width => 3)
      up = l.last.positive?
      d.arrow((i + 1) * slot - 1, pts.last[1], (i + 1) * slot - 1, mid + (up ? -7 : 7), "a")
      d.t((i + 0.5) * slot, mid + 8.6 * u + d.s(16, 14), "Year #{i + 1}", "m", :mid, :bold => false)
    end
    d.t(d.s(w + 14, 0), d.s(mid + 5, 14), ["The target: as much debt|as equity", "The target: a ratio of 1"], "a-t")
    d.t(d.s(w + 14, 0), d.s(mid - 60, mid + 8.6 * u + 40), ["Drifts for a year,|then goes back", "Drifts, then goes back once a year"], "o-t")
    mid + 8.6 * u + d.s(24, 48)
  end

  # peers without debt, their average and the company
  DRAWINGS["models/bottom-up-beta"] = lambda do |d|
    v = [0.6, 0.9, 0.7, 1.0, 0.8]
    base, u, wd = d.s(212, 192), d.s(165, 146), d.s(520, 216)
    d.cols(base, u, v.each_with_index.map { |q, i| [q, "f-a f-more", q.to_s, d.big? ? "Peer #{i + 1}" : (i + 1).to_s, "m"] }, :wide => wd, :size => d.s(16, 12))
    x, ww = wd + d.s(60, 24), d.s(120, 62)
    d.bar(x, base - 0.8 * u, ww, 0.8 * u, "u-a", "0.8", :size => d.s(18, 15))
    d.bar(x, base - 1.1 * u, ww, 0.3 * u - 2, "u-o", "+0.3", :size => d.s(16, 13))
    d.line(0, base - 0.8 * u, x + ww, base - 0.8 * u, "s-a dash")
    d.t(x + ww / 2, base + 22, ["The company", "Company"], "t", :mid)
    d.t(x + ww + d.s(16, 8), base - 0.95 * u + 5, ["Its own debt", "Debt"], "o-t")
    d.t(0, d.s(16, 14), ["The peers without their debt: 0.8 on average", "Peers without debt: 0.8"], "a-t")
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # three rewards next to each other
  DRAWINGS["models/fama-french-cost-of-equity"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Cost of equity: 9%", "Cost of equity: 9%"])
    h = d.s(74, 64)
    d.strip(38, h, [[3, "u-m", "3%", ["Risk-free rate", "Risk free"], "m"], [5, "u-a", "5%", ["Market: 1.0 x 5%", "Market: 1.0 x 5%"], "a-t"], [1, "u-o", "1%"]], :size => d.s(20, 16))
    d.t(d.w, 38 + h + 21, ["Size: 0.5 x 2%", "Size"], "o-t", :end)
    38 + h + 30
  end

  # research comes back in, its amortization goes out
  DRAWINGS["models/capitalized-r-and-d"] = lambda do |d|
    base, u = d.s(220, 200), d.s(1.32, 1.18)
    d.steps(base, u, [[0, 100, "u-m", "100", ["Operating income", "Income"], "m"], [100, 150, "u-a", "+50", ["Research added back", "Research"], "a-t"], [150, 120, "u-o", "-30", ["Amortization", "Amortized"], "o-t"], [0, 120, "u-a", "120", ["Adjusted income", "Adjusted"], "a-t"]])
    base + 30
  end

  # what is left of the spending of each year
  DRAWINGS["models/organization-capital"] = lambda do |d|
    n, base, u = d.s(10, 7), d.s(208, 188), d.s(17, 15)
    d.cols(base, u, (0...n).map { |i| v = 10 * 0.85**i; [v, i.zero? ? "u-o" : "u-a", v.round(1).to_s.sub(".0", ""), i.zero? ? ["This year", "Now"][d.big? ? 0 : 1] : d.big? ? "#{i} ago" : "-#{i}", i.zero? ? "o-t" : "m"] }, :fill => 0.84, :size => d.s(15, 12))
    d.path(d.poly((0...n).map { |i| [(i + 0.5) * d.w / n, base - 170 / 10.0 * 0 - 10 * u] }), "p-m p-dash", :width => 2)
    d.t(d.w, base - 10 * u - 12, ["10 was spent in every year, and 15% of what is left wears out each year", "Spent: 10 a year, 15% wears out"], "m", :end)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # the price and the four cash flows that add up to it
  DRAWINGS["models/cash-flow-return-on-investment-cfroi"] = lambda do |d|
    pv = (1..4).map { |i| 30 / 1.0771**i }
    h, y, u = d.s(56, 50), 24, d.w / 120.0
    d.t(0, 14, ["Four cash flows of 30: 120", "Four cash flows of 30"], "m")
    d.strip(y, h, [[30, "f-m f-more", "30"]] * 4, :size => d.s(16, 13))
    y2 = y + h + 34
    d.t(0, y2 - 10, ["What they are worth today at 7.7%", "Worth today at 7.7%"], "a-t")
    d.strip(y2, h, pv.each_with_index.map { |v, i| [v, i.even? ? "u-a" : "f-a f-more", v.round(1).to_s] }, :wide => pv.sum * u, :size => d.s(16, 13))
    d.line(100 * u, y2 - 6, 100 * u, y2 + h + 8, "s-o dash")
    d.t(100 * u, y2 + h + 24, ["Cost of the assets: 100", "Cost: 100"], "o-t", :end)
    y2 + h + 32
  end
end
