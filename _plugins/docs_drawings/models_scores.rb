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

  DRAWINGS["models/beneish-m-score"] = lambda do |d|
    d.terms(["What each index adds to the score", "What each index adds"], [-4.84, :n, ["Constant", "Constant"]], [0.92, :a, ["Receivables", "Receivables"]], [0.528, :o, ["Gross margin", "Margin"]], [0.404, :v, ["Asset quality", "Assets"]], [0.892, :g, ["Sales growth", "Sales"]], [0.115, :y, ["Depreciation", "Depreciation"]], [-0.172, :e, ["Overhead", "Overhead"]], [0.094, :m, ["Accruals", "Accruals"]], [-0.327, :a, ["Leverage", "Leverage"]], [-2.39, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/five-variable-beneish-m-score"] = lambda do |d|
    d.ranking([[0.82, :a, ["Receivables", "Receivables"]], [0.91, :o, ["Gross margin", "Margin"]], [0.59, :v, ["Asset quality", "Assets"]], [0.72, :g, ["Sales growth", "Sales"]], [0.11, :y, ["Depreciation", "Depreciation"]]], ["What each index adds to the -6.065", "Added to the -6.065"])
  end

  DRAWINGS["models/ohlson-o-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [-1.32, :n, ["Constant", "Constant"]], [-2.81, :a, ["Size", "Size"]], [3.02, :o, ["Liabilities to assets", "Liabilities"]], [-0.29, :v, ["Working capital", "Working cap."]], [0.08, :g, ["Current ratio, inverted", "Current"]], [0, :y, ["Negative equity: no", "Neg. equity"]], [-0.12, :e, ["Return on assets", "Return"]], [-0.37, :m, ["Cash flow to liabilities", "Cash flow"]], [0, :a, ["Two years of losses: no", "Losses"]], [-0.05, :o, ["Change in income", "Income"]], [-1.86, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/zmijewski-score"] = lambda do |d|
    d.terms(["What each ratio adds to the score", "What each ratio adds"], [-4.34, :n, ["Constant", "Constant"]], [-0.23, :a, ["Return on assets", "Return"]], [3.41, :o, ["Liabilities to assets", "Liabilities"]], [-0.01, :v, ["Current ratio", "Current ratio"]], [-1.16, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/springate-score"] = lambda do |d|
    d.flow([0.41, :a, ["Working capital", "Working"]], [0.31, :o, ["Operating profit", "Profit"]], [0.2, :v, ["Profit before tax", "Pre-tax"]], [0.2, :g, ["Sales", "Sales"]], [nil, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/grover-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [0.057, :n, ["Constant", "Constant"]], [0.33, :a, ["Working capital", "Working cap."]], [0.34, :o, ["Operating income", "Income"]], [-0.001, :v, ["Return on assets", "Return"]], [0.73, :m, ["Score", "Score"]])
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

  DRAWINGS["models/synthetic-credit-rating"] = lambda do |d|
    d.rows(8.5, [["Operating income: 40, or 4 times the interest", "Operating income: 40"], :a, [[4, :a, nil, "4x"]]], [["Interest expense: 10", "Interest expense: 10"], :o, [[1, :o, nil, "1x"]]], [["Rating that belongs to each coverage", "Rating at each coverage"], :m, [[3, :n, nil, ["BBB or lower", "BBB or lower"]], [1.25, :v, nil, "A-"], [1.25, :n, nil, "A"], [1, :n, nil, "A+"], [2, :n, nil, "AA"]]], :high => d.s(46, 42))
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

  DRAWINGS["models/dechow-f-score"] = lambda do |d|
    d.rows(0.37, [["The average company", "The average company"], :o, [[0.37, :o, nil, "0.37%"]]], [["This company", "This company"], :a, [[0.31, :a, nil, "0.31%"]], 0.37])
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

  DRAWINGS["models/accruals-ratio"] = lambda do |d|
    d.flow([100, :a, ["Net income", "Income"]], [-80, :o, ["From operations", "Operating"]], [30, :v, ["Invested", "Invested"]], [nil, :m, ["Accruals", "Accruals"]], [500, :g, ["Average total assets", "Assets"], :new])
  end

  DRAWINGS["models/kaplan-zingales-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.1, :a, ["Cash flow", "Cash flow"]], [0.42, :o, ["Tobin's Q", "Tobin's Q"]], [0.94, :v, ["Debt", "Debt"]], [-0.39, :g, ["Dividends", "Dividends"]], [-0.13, :y, ["Cash", "Cash"]], [0.74, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/whited-wu-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.009, :a, ["Cash flow", "Cash flow"]], [-0.062, :o, ["Pays a dividend", "Dividend"]], [0.006, :v, ["Long-term debt", "Debt"]], [-0.304, :g, ["Size", "Size"]], [0.01, :y, ["Industry sales growth", "Industry"]], [-0.004, :e, ["Sales growth", "Sales"]], [-0.36, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/size-age-index"] = lambda do |d|
    d.signed(nil, [-3.39, 0.91, -0.4, -2.88], [:a, :o, :v, :m], :labels => [["Size", "Size"], ["Size squared", "Squared"], ["Age", "Age"], ["Index", "Index"]], :size => d.s(18, 15))
  end

  DRAWINGS["models/accrual-components"] = lambda do |d|
    d.share(["Total accruals: 6%", "Total accruals: 6%"], [3, :a, ["Working capital", "Working"], "3%"], [2, :o, ["Non-current operating", "Non-current"], "2%"], [1, :v, ["Financial", "Financial"], "1%"], :tone => :m)
  end

  DRAWINGS["models/accounting-conservatism"] = lambda do |d|
    d.signed(nil, [-2, -1, 1, -2, 20], [:a, :a, :a, :m, :o], :labels => [["Two years ago", "2 ago"], ["Last year", "Last"], ["This year", "Now"], ["Together", "Sum"], ["Total assets", "Assets"]], :size => d.s(18, 15))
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

  DRAWINGS["models/discretionary-accruals"] = lambda do |d|
    d.flow([10, :a, ["Total accruals", "Total"]], [-7, :o, ["Expected by the model", "Expected"]], [nil, :m, ["Discretionary accruals", "Left"]])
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

  DRAWINGS["models/return-on-incremental-invested-capital-roiic"] = lambda do |d|
    d.rows(400, [["Capital before", "Capital before"], :g, [[300, :g]]], [["Capital now", "Capital now"], :v, [[400, :v]], nil], [["After-tax profit before", "After-tax profit before"], :o, [[60, :o]]], [["After-tax profit now", "After-tax profit now"], :a, [[80, :a]], nil, ["20 more, on 100 more capital", "20 more, on 100"]], :high => d.s(34, 32))
  end

  DRAWINGS["models/owner-earnings"] = lambda do |d|
    d.flow([50, :a, ["Net income", "Income"]], [20, :o, ["Depreciation", "Depr."]], [-15, :v, ["Maintenance", "Upkeep"]], [-5, :g, ["Working capital", "Working"]], [nil, :m, ["Owner earnings", "Owner"]])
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

  DRAWINGS["models/unlevered-beta"] = lambda do |d|
    d.rows(2.2, [["Risk of the shares, and of the debt after tax: 1.65", "Shares, and debt after tax: 1.65"], :t, [[1.5, :a, nil, ["Levered beta: 1.5", "Levered: 1.5"]], [0.15, :v]], nil, ["Debt: 0.15", "0.15"]], [["Spread over 1.5 of financing: 1 of equity and 0.5 of debt after tax", "Over 1.5: equity and debt after tax"], :t, [[1.1, :m, nil, ["Equity: 1", "Equity: 1"]], [0.55, :o, nil, ["Debt: 0.5", "Debt: 0.5"]], [0.55, :h, nil, ["Tax: 0.5", "Tax: 0.5"]]]])
  end

  DRAWINGS["models/harris-pringle-unlevered-beta"] = lambda do |d|
    d.pillars([["Risk of both: 1.8", "Risk: 1.8"], :t, [[1.5, :a, nil, ["Shares: 1.5", "Shares: 1.5"]], [0.3, :v, nil, ["Debt: 0.3", "Debt: 0.3"]]]], [["Spread over both", "Over both"], :t, [[0.9, :m, nil, ["1 of equity: 0.9", "Equity: 0.9"]], [0.9, :o, nil, ["1 of debt: 0.9", "Debt: 0.9"]]]])
  end

  DRAWINGS["models/miles-ezzell-unlevered-beta"] = lambda do |d|
    d.signed(nil, [1.5, 0.3, 1, 0.988, 0.9], [:a, :v, :o, :g, :m], :labels => [["Levered beta", "Levered"], ["Debt beta", "Debt"], ["Debt to equity", "Ratio"], ["Tax factor", "Tax"], ["Unlevered beta", "Result"]], :size => d.s(18, 15))
  end

  DRAWINGS["models/bottom-up-beta"] = lambda do |d|
    d.flow([0.8, :a, ["Industry beta", "Industry"]], [0.4, :o, ["Debt to equity of 0.5", "Debt"]], [-0.1, :g, ["Tax rate of 25%", "Tax"]], [nil, :m, ["Bottom-up beta", "Result"]])
  end

  DRAWINGS["models/fama-french-cost-of-equity"] = lambda do |d|
    d.share(["Cost of equity: 10%", "Cost of equity: 10%"], [3, :a, ["Risk free rate", "Risk free"], "3%"], [5, :o, ["Market: 1.0 x 5%", "Market"], "5%"], [1, :v, ["Size", "Size"], "1%"], [1, :g, ["Value", "Value"], "1%"], :tone => :m)
  end

  DRAWINGS["models/capitalized-r-and-d"] = lambda do |d|
    d.rows(600, [["Invested capital, with the research as an asset", "Capital, with the research"], :v, [[600, :v]]], [["Adjusted operating income: 120, of which 30 is tax", "Adjusted income: 120, tax 30"], :a, [[90, :a], [30, :o]], nil, ["90 is left: 15% of 600", "90: 15% of 600"]])
  end

  DRAWINGS["models/organization-capital"] = lambda do |d|
    d.flow([50, :a, ["Stock last year", "Stock"]], [-7.5, :g, ["Wears out: 15%", "Wears"]], [11, :o, ["Spending", "Spending"]], [-1, :v, ["Price rise", "Prices"]], [nil, :m, ["Stock this year", "Now"]])
  end

  DRAWINGS["models/cash-flow-return-on-investment-cfroi"] = lambda do |d|
    d.rows(134, [["Four years of 30, and 14 of assets at the end", "Four years of 30, 14 at the end"], :a, [[30, :a, nil, nil, 4], [14, :v]]], [["Worth today at 12% a year: 100, what the assets cost", "Worth today at 12%: 100"], :o, [[26.8, :o], [23.9, :o], [21.4, :o], [19.1, :o], [8.9, :w]], 134])
  end
end
