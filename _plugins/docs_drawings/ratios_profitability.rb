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
    d.t(w * d.s(0.8, 0.79), y.(44), ["Income left before tax", "Before tax"], "t", :mid)
    d.t(pts[1][0], y.(27), ["Bad year: 40, and 20 is left", "Bad year: 40"], "t", :mid)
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
    d.t(3.5 * sw, y.(8), ["Profit before tax: 20", "Before tax: 20"], "t", :mid)
    d.t(4.5 * sw, y.(15) - 10, ["Income tax", "Tax"], "m", :mid, :bold => false)
    unless d.big?
      %w[Revenue Goods Staff Interest Tax].each_with_index { |n, i| d.t((i + 0.5) * sw, top + h + 18, n, "m", :mid, :bold => false) }
    end
    top + h + d.s(6, 24)
  end

  # where the profit was made: every country with its own rate, the area is the tax
  DRAWINGS["ratios/return-on-assets-roa"] = lambda do |d|
    d.rows(100, [["Assets: 100", "Assets: 100"], :a, [[60, :b, nil, ["Borrowed: 60", "Borrowed: 60"]], [40, :a, nil, ["Owned: 40", "Owned: 40"]]]], [["Net income", "Net income"], :o, [[8, :o]], nil, ["8 on every 100 of assets", "8 on every 100"]])
  end

  DRAWINGS["ratios/return-on-equity-roe"] = lambda do |d|
    d.stack(["", ""], [100, :a, ["Equity of the shareholders", "Equity"]], [15, :o, ["Net income of the year", "Net income"]])
  end

  DRAWINGS["ratios/cash-return-on-equity"] = lambda do |d|
    d.pillars([["Equity", "Equity"], :a, [[100, :a]]], [["Cash from operations", "Cash"], :o, [[20, :o]]], :note => ["A fifth of the equity", "A fifth"], :note_at => 10)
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

  DRAWINGS["ratios/return-on-capital-employed-roce"] = lambda do |d|
    d.given(d.flow([200,:a,["Total assets", "Assets"]],[-50,:v,["Due within a year", "Short debts"]],[nil,:m,["Capital employed", "Capital"]]), [["Operating profit: 30", "EBIT: 30"],:o])
  end

  DRAWINGS["ratios/free-cash-flow-operating-cash-flow-ratio"] = lambda do |d|
    d.rows(100,[["Cash from operations: 100", "Cash from operations: 100"],:a,[[100,:a,nil,["100", "100"]]]],[["Free cash flow: 70", "Free cash flow: 70"],:o,[[70,:o,nil,["70", "70"]],[30,:n,nil,["Investments: 30", "30"]]]])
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

  # two squares on one scale
  DRAWINGS["ratios/gross-profitability"] = lambda do |d|
    d.rows(120, [["Total assets", "Total assets"], :a, [[120, :a]]], [["Revenue: 100", "Revenue: 100"], :o, [[60, :o, nil, ["Gross profit: 60", "Profit: 60"]], [40, :v, nil, ["Cost of goods: 40", "Goods: 40"]]]])
  end

  DRAWINGS["ratios/cash-return-on-invested-capital-croic"] = lambda do |d|
    d.rows(200,[["Capital: 200", "Capital: 200"],:t,[[120,:a,nil,["Equity: 120", "Equity: 120"]],[80,:v,nil,["Debt: 80", "Debt: 80"]]]],[["Free cash flow: 30", "Free cash flow: 30"],:o,[[30,:o,nil,["30", "30"]]]])
  end

  DRAWINGS["ratios/free-cash-flow-conversion"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [80, :o, ["Free cash flow", "Free cash flow"]], [20, :b, ["Invested or not received", "The rest"]])
  end

  DRAWINGS["ratios/free-cash-flow-to-ebitda"] = lambda do |d|
    d.pillars([["EBITDA: 100", "EBITDA: 100"],:m,[[60,:a,nil,["Income: 60", "Income: 60"]],[40,:v,nil,["Deprec.: 40", "Deprec.: 40"]]]],[["Free cash flow: 40", "Free cash: 40"],:o,[[40,:o,nil,["40", "40"]]]])
  end

  DRAWINGS["ratios/percent-accruals"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [10, :o, ["Received in cash: 80", "Cash: 80"], nil, 8], [10, :a, ["Accruals: 20", "Accruals: 20"], nil, 2])
  end

  DRAWINGS["ratios/tax-to-book-income-ratio"] = lambda do |d|
    d.rows(100, [["Income reported to the shareholders", "Reported to shareholders"], :a, [[100, :a]]], [["Income reported to the tax authority", "Reported to the tax office"], :o, [[90, :o]], 100])
  end

  DRAWINGS["ratios/tax-expense-surprise"] = lambda do |d|
    d.given(d.signed(["Income tax by quarter, over two years (million)", "Income tax by quarter (million)"],[7.0, 9.0, 8.0, 10.0, 8.0, 9.0, 10.0, 12.0],[:n,:n,:n,:v,:n,:n,:n,:o],:labels=>["Q1","Q2","Q3","Q4","Q1","Q2","Q3","Q4"]), ["Same quarter a year ago", :v, :bar], ["This quarter", :o, :bar], ["Assets of the company a year ago: 200", :a])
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
    d.big? ? d.t(w + 12, y.(20) + 5, "Operating income: 20|the same at every debt", "o-t") : d.t(0, y.(20) - 12, "Operating income: 20", "o-t")
    d.big? ? d.t(w + 12, y.(12) + 5, "Left after interest: 12|at all debt", "m") : d.t(x.(98), y.(9.6), "Left after interest: 12", "m", :end)
    d.line(x.(60), top, x.(60), top + h, "s-a dash")
    d.circle(x.(60), y.(20), 7, "o-t")
    d.t(x.(60) - 10, y.(4), ["This company: 60 of debt", "60 of debt"], "a-t", :end)
    d.t(x.(d.s(97, 98)), y.(17.4), ["Interest paid", "Interest"], "t", :end)
    [[0, "No debt", :start], [100, "All debt", :end]].each { |v, l, a| d.t(x.(v), top + h + 20, l, "m", a, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
        top + h + 26
  end
end
