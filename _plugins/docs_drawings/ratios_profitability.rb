# frozen_string_literal: true

# The drawings on the profitability pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/gross-margin"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Revenue"]], [-60, :o, ["Cost of goods sold", "Goods"]], [nil, :a, ["Gross profit", "Gross profit"]])
  end

  DRAWINGS["ratios/operating-margin"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Revenue"]], [-50, :m, ["Cost of goods", "Goods"]], [-30, :m, ["Operating expenses", "Expenses"]], [nil, :o, ["Operating income", "Income"]])
  end

  # years of operating income over an interest bill that never moves
  DRAWINGS["ratios/interest-burden-ratio"] = lambda do |d|
    years = [70, 40, 55, 85, 100]
    top, h, w = 30, d.s(196, 170), d.w - d.s(170, 0)
    y = ->(v) { top + h - v * h / 100.0 }
    pts = years.each_with_index.map { |v, i| [i * w / 4.0, y.(v)] }
    d.shape(pts + [[w, y.(20)], [0, y.(20)]], "u-o")
    d.rect(0, y.(20), w, y.(0) - y.(20), "u-m", 0)
    d.path(d.poly(pts), "p-a", :width => 3)
    d.t(w / 2, y.(8), "Interest: 20, every year", "t", :mid)
    d.t(w * d.s(0.8, 0.79), y.(44), ["Income before tax", "Before tax"], "t", :mid)
    d.t(pts[1][0], y.(27), ["A bad year: half is left", "Half left"], "t", :mid)
    d.t(d.s(w + 14, w), d.s(y.(100) + 6, 16), ["Operating|income: 100", "Operating income: 100"], "a-t", d.s(:start, :end))
    d.line(w - 4, y.(100), w - 4, y.(20), "s-t dash") if d.big?
    d.t(w + 14, y.(60) + 5, "80 left", "o-t") if d.big?
    %w[4 3 2 1].each_with_index { |n, i| d.t(i * w / 4.0 + (i.zero? ? 0 : 0), top + h + 20, ["#{n} years ago", "-#{n}"], "m", i.zero? ? :start : :mid, :bold => false) }
    d.t(w, top + h + 20, "Now", "m", :end)
    top + h + 26
  end

  # stairs down from revenue, with the last step not taken yet
  DRAWINGS["ratios/income-before-tax-profit-margin"] = lambda do |d|
    top, h, sw = 26, d.s(220, 190), d.w / 5.0
    y = ->(v) { top + (100 - v) * h / 100.0 }
    pts = [[0, 100], [1, 100], [1, 50], [2, 50], [2, 25], [3, 25], [3, 20], [4, 20]].map { |a, b| [a * sw, y.(b)] }
    d.path(d.poly(pts) + "L#{4 * sw} #{top + h}L0 #{top + h}Z", "f-a")
    d.rect(3 * sw, y.(20), sw, top + h - y.(20), "u-o", 0)
    d.path(d.poly(pts), "p-a", :width => 3)
    d.path(d.poly([[4 * sw, y.(20)], [4 * sw, y.(15)], [5 * sw, y.(15)]]), "p-m p-dash", :width => 2)
    d.t(0.5 * sw, y.(100) - 10, ["Revenue: 100", "100"], "a-t", :mid)
    d.t(1.5 * sw, y.(50) - 10, ["Goods: -50", "-50"], "m", :mid)
    d.t(2.5 * sw, y.(25) - 10, ["Staff: -25", "-25"], "m", :mid)
    d.t(3.5 * sw, y.(20) - d.s(26, 24), ["Interest: -5", "-5"], "m", :mid)
    d.t(3.5 * sw, y.(8), ["Before tax: 20", "20"], "t", :mid)
    d.t(4.5 * sw, y.(15) - 10, ["Tax: not yet", "Tax"], "m", :mid, :bold => false)
    unless d.big?
      %w[Revenue Goods Staff Interest Tax].each_with_index { |n, i| d.t((i + 0.5) * sw, top + h + 18, n, "m", :mid, :bold => false) }
    end
    top + h + d.s(6, 24)
  end

  # where the profit was made: every country with its own rate, the area is the tax
  DRAWINGS["ratios/effective-tax-rate"] = lambda do |d|
    top, h, w = 30, d.s(200, 170), d.w - d.s(170, 0)
    y = ->(v) { top + h - v * h / 28.0 }
    x = 0
    [[60, 25, ["60 earned at home", "60 at home"], "25% tax"], [40, 15, ["40 earned abroad", "40 abroad"], "15% tax"]].each_with_index do |(v, rate, where, tax), i|
      bw = v / 100.0 * w
      d.rect(x + 1, y.(rate), bw - 2, top + h - y.(rate), i.zero? ? "u-o" : "f-o f-more", 3)
      d.t(x + bw / 2, y.(rate / 2.0) + 2, "#{tax}|#{(v * rate / 100.0).round} to pay", "t", :mid)
      d.t(x + bw / 2, top + h + 20, where, "a-t", :mid)
      x += bw
    end
    d.line(0, y.(21), w, y.(21), "s-t dash")
    d.big? ? d.t(w + 12, y.(21) + 5, "21% over all|100 of income") : d.t(d.w, 16, "21% over all 100", "t", :end)
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/return-on-assets-roa"] = lambda do |d|
    d.rows(100, [["Assets: 100", "Assets: 100"], :a, [[60, :b, nil, ["Borrowed: 60", "Borrowed: 60"]], [40, :a, nil, ["Owned: 40", "Owned: 40"]]]], [["Net income", "Net income"], :o, [[8, :o]], nil, ["8 on every 100 of assets", "8 on every 100"]])
  end

  DRAWINGS["ratios/return-on-equity-roe"] = lambda do |d|
    d.stack(["", ""], [100, :a, ["Equity of the shareholders", "Equity"]], [15, :o, ["Net income of the year", "Net income"]])
  end

  DRAWINGS["ratios/cash-return-on-equity"] = lambda do |d|
    d.pillars([["Equity", "Equity"], :a, [[100, :a]]], [["Cash from operations", "Cash"], :o, [[20, :o]]], :note => ["A fifth of the equity", "A fifth"], :note_at => 10)
  end

  DRAWINGS["ratios/return-on-invested-capital-roic"] = lambda do |d|
    d.rows(200, [["Invested capital: 200", "Capital: 200"], :t, [[120, :a, nil, ["Equity: 120", "Equity: 120"]], [80, :g, nil, ["Debt: 80", "Debt: 80"]]]], [["Operating income of 40, of which 10 is tax", "Income: 40, of which tax 10"], :o, [[30, :o], [10, :v]], nil, ["30 is left: 15% of 200", "30: 15% of 200"]])
  end

  # profit and cash drift apart or stay together
  DRAWINGS["ratios/income-quality-ratio"] = lambda do |d|
    cash, profit = [70, 88, 84, 112, 128, 150], [62, 70, 80, 84, 95, 100]
    top, h, w = 30, d.s(196, 166), d.w - d.s(210, 74)
    y = ->(v) { top + h - (v - 40) * h / 110.0 }
    a, b = [cash, profit].map { |l| l.each_with_index.map { |v, i| [i * w / 5.0, y.(v)] } }
    d.shape(a + b.reverse, "f-o")
    d.path(d.poly(b), "p-a", :width => 3)
    d.path(d.poly(a), "p-o", :width => 3)
    a.each { |x, v| d.pile(x + (x.zero? ? 8 : 0), v + 4, 2, 18, "o-t", :thick => 6) }
    b.each { |x, v| d.sheet(x - (x.zero? ? 0 : 7), v - 9, 14, 18, "bg", :lines => 0); d.sheet(x - (x.zero? ? 0 : 7), v - 9, 14, 18, "u-a", :lines => 0) }
    d.t(w + 18, y.(150) + 4, ["Cash that came in: 150", "Cash|150"], "o-t")
    d.t(w + 18, y.(100) + 5, ["Profit on paper: 100", "Profit|100"], "a-t")
    d.t(0, top + h + 22, "5 years ago", "m", :start, :bold => false)
    d.t(w, top + h + 22, "Now", "m", :mid, :bold => false)
    top + h + 28
  end

  DRAWINGS["ratios/return-on-tangible-assets-rota"] = lambda do |d|
    d.rows(200, [["Total assets: 200", "Assets: 200"], :a, [[140, :a, nil, ["Tangible: 140", "Tangible: 140"]], [60, :v, nil, ["Goodwill: 60", "60"]]]], [["Net income", "Net income"], :o, [[14, :o]], nil, ["14, a tenth of the tangible assets", "14, a tenth of 140"]])
  end

  DRAWINGS["ratios/return-on-capital-employed-roce"] = lambda do |d|
    d.flow([200, :a, ["Total assets", "Assets"]], [-50, :b, ["Owed within a year", "Due soon"]], [nil, :a, ["Capital employed", "Capital"]], [30, :o, ["EBIT", "EBIT"], :new])
  end

  # a ring road: most of the lap is free, the rest is roadworks
  DRAWINGS["ratios/free-cash-flow-operating-cash-flow-ratio"] = lambda do |d|
    r = d.s(112, 92)
    cx, cy = d.s(330, 112), r + 14
    d.slice(cx, cy, r, 0, 0.7, "u-o", :inner => r * 0.66)
    d.slice(cx, cy, r, 0.705, 0.995, "u-a", :inner => r * 0.66)
    d.t(cx, cy + 2, "100", "t", :mid, :size => d.s(28, 22))
    d.t(cx, cy + 22, ["of cash earned", "of cash"], "m", :mid, :bold => false)
    lx = d.s(500, 222)
    d.t(lx, cy - d.s(30, 30), ["Free cash flow: 70", "Free: 70"], "o-t", :start, :size => d.s(18, 14))
    d.t(lx, cy - d.s(10, 12), ["for debt, dividends or new plans", "to spend"], "m", :start, :bold => false)
    d.t(lx, cy + d.s(34, 28), ["Capital expenditure: 30", "Capex: 30"], "a-t", :start, :size => d.s(18, 14))
    d.t(lx, cy + d.s(54, 46), ["goes back into machines and buildings", "reinvested"], "m", :start, :bold => false)
    2 * r + 28
  end

  DRAWINGS["ratios/tax-burden-ratio"] = lambda do |d|
    d.share(["Income before tax: 100", "Income before tax: 100"], [75, :o, ["Net income", "Net income"]], [25, :a, ["Income tax", "Tax"]])
  end

  DRAWINGS["ratios/cash-tax-rate"] = lambda do |d|
    d.donut(["Income|100", "Income|100"], [25, :o, ["Taxes paid in cash: 25", "Tax paid: 25"]], [75, :a, ["Left after the payment: 75", "Left: 75"]])
  end

  DRAWINGS["ratios/tax-rate-divergence"] = lambda do |d|
    d.pillars([["Tax expense: 20%", "Expense"], :a, [[20, :a, nil, "20%"]]], [["Cash taxes: 25%", "Cash: 25%"], :o, [[20, :p, nil, "20%"], [5, :o, nil, "5%"]]], :line_at => 20, :note => ["5 points more", "+5"], :note_at => 22.5)
  end

  DRAWINGS["ratios/ebitda-margin"] = lambda do |d|
    d.stack(["Revenue: 100", "Revenue: 100"], [70, :b, ["Costs paid in cash", "Costs"]], [10, :a, ["Depreciation and amortization", "Depreciation"]], [20, :o, ["Operating income", "Income"]])
  end

  DRAWINGS["ratios/free-cash-flow-margin"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Revenue"]], [-45, :m, ["Running the business", "Running"]], [-12, :m, ["Investments", "Invest"]], [-8, :m, ["Tax", "Tax"]], [nil, :o, ["Free cash flow", "Free"]])
  end

  # two squares on one scale
  DRAWINGS["ratios/cash-return-on-assets-croa"] = lambda do |d|
    a = d.s(224, 176)
    x = d.s(230, 0)
    top = 8
    d.rect(x, top, a, a * 0.25 - 2, "f-a f-more", 3)
    d.rect(x, top + a * 0.25, a * 0.62 - 2, a * 0.75, "u-a", 3)
    d.rect(x + a * 0.62, top + a * 0.25, a * 0.38, a * 0.75, "u-a", 3)
    d.t(x + a / 2, top + a * 0.125 + 5, ["Cash, stock: 25", "Stock: 25"], "t", :mid)
    d.t(x + a * 0.31, top + a * 0.62, "Buildings|46", "t", :mid)
    d.t(x + a * 0.81, top + a * 0.62, "Fleet|29", "t", :mid)
    s = a * Math.sqrt(0.2)
    bx = x + a + d.s(110, 44)
    d.rect(bx, top + a - s, s, s, "u-o", 3)
    d.t(bx + s / 2, top + a - s / 2 + 6, "20", "t", :mid, :size => d.s(20, 16))
    d.t(bx, top + a - s - d.s(12, 28), ["Cash it earned in the year", "Cash of|the year"], "o-t")
    d.t(d.s(bx + s + 16, bx), d.s(top + a - 8, 24), ["on the same scale", "Same scale"], "m", :start, :bold => false)
    top + a + 8
  end

  DRAWINGS["ratios/gross-profitability"] = lambda do |d|
    d.rows(120, [["Total assets", "Total assets"], :a, [[120, :a]]], [["Revenue: 100", "Revenue: 100"], :o, [[60, :o, nil, ["Gross profit: 60", "Profit: 60"]], [40, :v, nil, ["Cost of goods: 40", "Goods: 40"]]]])
  end

  DRAWINGS["ratios/operating-profitability"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Sales"]], [-40, :o, ["Goods", "Goods"]], [-15, :v, ["Overhead", "Staff"]], [-10, :g, ["Research", "R&D"]], [-5, :y, ["Interest", "Int."]], [nil, :m, ["Profit", "Profit"]], [100, :e, ["Book equity", "Equity"], :new])
  end

  DRAWINGS["ratios/ball-operating-profitability"] = lambda do |d|
    d.pillars([["Revenue: 100", "Revenue"], :a, [[40, :o, nil, ["Goods: 40", "40"]], [25, :v, nil, ["Overhead: 25", "25"]], [35, :a, nil, ["Left: 35", "35"]]]], [["Total assets", "Assets"], :g, [[100, :g]]])
  end

  DRAWINGS["ratios/cash-return-on-invested-capital-croic"] = lambda do |d|
    d.pillars([["Invested capital: 200", "Capital: 200"], :a, [[120, :a, nil, ["Equity: 120", "Equity: 120"]], [80, :b, nil, ["Debt: 80", "Debt: 80"]]]], [["Free cash flow", "Free cash"], :o, [[30, :o]]], :note => ["15% of the capital", "15%"], :note_at => 15)
  end

  DRAWINGS["ratios/free-cash-flow-conversion"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [80, :o, ["Free cash flow", "Free cash flow"]], [20, :b, ["Invested or not received", "The rest"]])
  end

  # centred bars that narrow step by step
  DRAWINGS["ratios/free-cash-flow-to-ebitda"] = lambda do |d|
    cx, h = d.s(d.w / 2.0, d.w / 2.0), d.s(48, 42)
    rows = [[100, "EBITDA: 100", "u-a"], [75, ["After interest and tax: 75", "After tax: 75"], "f-a f-more"], [40, ["Free cash flow: 40", "Free cash: 40"], "u-o"]]
    k = d.s(5.6, 3.3)
    rows.each_with_index do |(v, label, cls), i|
      y = 6 + i * (h + d.s(26, 24))
      d.rect(cx - v * k / 2, y, v * k, h, cls, h / 2)
      d.t(cx, y + h / 2 + 5, label, "t", :mid)
      next if i == 2
      n = rows[i + 1][0]
      [-1, 1].each { |s| d.path("M#{cx + s * v * k / 2 - s * h / 2} #{y + h}L#{cx + s * n * k / 2 - s * h / 2} #{y + h + d.s(26, 24)}", "p-m p-dash") }
      d.t(cx, y + h + d.s(18, 16), [["interest and tax: 25", "tax: 25"], ["machines and buildings: 35", "capex: 35"]][i], "m", :mid, :bold => false)
    end
    6 + 3 * h + 2 * d.s(26, 24) + 6
  end

  DRAWINGS["ratios/percent-accruals"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [10, :o, ["Received in cash: 80", "Cash: 80"], nil, 8], [10, :a, ["Accruals: 20", "Accruals: 20"], nil, 2])
  end

  DRAWINGS["ratios/tax-to-book-income-ratio"] = lambda do |d|
    d.rows(100, [["Income reported to the shareholders", "Reported to shareholders"], :a, [[100, :a]]], [["Income reported to the tax authority", "Reported to the tax office"], :o, [[90, :o]], 100])
  end

  # each quarter against the same quarter a year before
  DRAWINGS["ratios/tax-expense-surprise"] = lambda do |d|
    v = [7, 9, 8, 10, 8, 9, 10, 12]
    top, h, slot = d.s(60, 56), d.s(170, 146), d.w / 8.0
    y = ->(a) { top + h - a * h / 12.0 }
    v.each_with_index do |a, i|
      d.rect(i * slot + d.s(16, 5), y.(a), slot - d.s(32, 10), top + h - y.(a), [3, 7].include?(i) ? "u-a" : "off", 4)
      d.t((i + 0.5) * slot, top + h + 20, "Q#{i % 4 + 1}", "m", :mid, :bold => [3, 7].include?(i))
      d.t((i + 0.5) * slot, y.(a) + d.s(24, 18), a.to_s, [3, 7].include?(i) ? "t" : "m", :mid)
    end
    d.rect(7 * slot + d.s(16, 5), y.(12), slot - d.s(32, 10), y.(10) - y.(12), "o-t", 3)
    a, b = 3.5 * slot, 7.5 * slot
    d.path("M#{a} #{y.(10) - 6}C#{a} #{top - d.s(62, 56)} #{b} #{top - d.s(62, 56)} #{b} #{y.(12) - 10}", "p-o", :width => 2.5)
    d.head(b, y.(12) - 3, 90, "o-t", d.s(7, 5))
    d.t((a + b) / 2, d.s(38, 36), ["2 more than a year ago", "2 more"], "o-t", :mid)
    d.t(0, 16, ["Income tax per quarter", "Tax per quarter"])
    d.line(4 * slot, top + 20, 4 * slot, top + h + 24, "s-m thin")
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/return-on-net-operating-assets-rnoa"] = lambda do |d|
    d.grid([15, :o, ["Operating income: 15", "Income|15"]], [85, :a, ["Net assets: 100", "Assets|100"]])
  end

  DRAWINGS["ratios/net-borrowing-cost"] = lambda do |d|
    d.rows(100, [["Net financial obligations", "Net debt"], :a, [[100, :a]]], [["Net financial expense of the year", "Net expense of the year"], :o, [[3, :o]], nil, ["3 on every 100 owed", "3 on every 100"]])
  end

  DRAWINGS["ratios/financial-leverage"] = lambda do |d|
    d.flow([150, :p, ["Debt", "Debt"]], [-30, :n, ["Cash and investments", "Cash"]], [nil, :o, ["Net obligations", "Net debt"]], [100, :a, ["Common equity", "Equity"], :new])
  end

  DRAWINGS["ratios/continuing-operations-profit-margin"] = lambda do |d|
    d.stack(["Revenue: 100", "Revenue: 100"], [85, :a, ["Costs of the continuing business", "Costs"]], [15, :o, ["Net income, without what was sold", "Net income"]])
  end

  # the same business, however it is financed
  DRAWINGS["ratios/operating-return-on-assets"] = lambda do |d|
    top, h, left = 34, d.s(196, 168), 0
    w = d.w - d.s(190, 0)
    x = ->(v) { left + v * w / 100.0 }
    y = ->(v) { top + h - v * h / 24.0 }
    d.shape([[x.(0), y.(20)], [x.(100), y.(20)], [x.(100), y.(12)]], "f-m")
    d.path(d.poly([[x.(0), y.(20)], [x.(100), y.(12)]]), "p-m p-dash", :width => 2)
    d.path(d.poly([[x.(0), y.(20)], [x.(100), y.(20)]]), "p-o", :width => 4)
    d.big? ? d.t(w + 12, y.(20) + 5, "Operating income|stays 20", "o-t") : d.t(0, y.(20) - 12, "Operating income stays 20", "o-t")
    d.big? ? d.t(w + 12, y.(12) + 5, "Left after interest", "m") : d.t(x.(98), y.(9.6), "Left after interest", "m", :end)
    d.line(x.(60), top, x.(60), top + h, "s-a dash")
    d.circle(x.(60), y.(20), 7, "o-t")
    d.t(x.(60) - 10, y.(4), ["This company: 60 of debt", "60 of debt"], "a-t", :end)
    [[0, "No debt", :start], [100, "All debt", :end]].each { |v, l, a| d.t(x.(v), top + h + 20, l, "m", a, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    d.t(0, 14, ["Earned on 100 of assets", "Earned on 100 of assets"])
    top + h + 26
  end
end
