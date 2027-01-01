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
    pts = [70, 40, 55, 85, 100].each_with_index.map { |v, i| [i, v] }
    d.given(d.plot(["Operating income", "Operating income"], [0, 4], [0, 116], [[:block, [[0, 20], *pts, [4, 20]], :o], [:block, [[0, 0], [0, 20], [4, 20], [4, 0]], :m], [:line, pts, :a], [:dot, 1, 40, :a, ["Bad year: 40", "40"], :up], [:dot, 4, 100, :a, ["Operating income now: 100", "Now: 100"], :upleft]],
                   :ticks => [[0, ["4 years ago", "4 years ago"]], [2, "2"], [4, "Now"]]), [["Income before tax, now 80", "Income before tax"], :o, :bar], [["Interest: 20 every year", "Interest: 20 a year"], :m, :bar])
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
    d.t(3.5 * sw, y.(8), ["Profit before tax: 20", "20"], "t", :mid)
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
    cash, profit = [[70, 88, 84, 112, 128, 150], [62, 70, 80, 84, 95, 100]].map { |l| l.each_with_index.map { |v, i| [i, v] } }
    d.plot(["Amount a year", "Amount a year"], [0, 5], [40, 160], [[:fill, cash + profit.reverse, :o], [:line, profit, :a], [:line, cash, :o], [:dots, profit[0..4], :a], [:dots, cash[0..4], :o],
                                                                  [:dot, 5, 150, :o, ["Cash from operations: 150", "Cash: 150"], :right], [:dot, 5, 100, :a, ["Net income: 100", "Income: 100"], :right]],
           :ticks => [[0, ["5 years ago", "5 years ago"]], [5, "Now"]], :right => [230, 94])
  end

  DRAWINGS["ratios/return-on-capital-employed-roce"] = lambda do |d|
    d.given(d.flow([200,:a,["Total assets", "Assets"]],[-50,:v,["Current liabilities", "Current"]],[nil,:m,["Capital employed", "Capital"]]), [["Operating profit: 30", "EBIT: 30"],:o])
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
    d.pillars([["EBITDA: 100", "EBITDA: 100"],:m,[[60,:a,nil,["Income: 60", "Income: 60"]],[40,:v,nil,["Depreciation: 40", "Depr.: 40"]]]],[["Free cash flow: 40", "Free cash: 40"],:o,[[40,:o,nil,["40", "40"]]]])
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
    d.plot(["Income", "Income"], [0, 100], [0, 25], [[:fill, [[0, 20], [100, 20], [100, 12]], :m], [:line, [[0, 20], [100, 12]], :m, true], [:line, [[0, 20], [100, 20]], :o], [:at, 60, :a, nil], [:dot, 60, 20, :o],
                                                     [:text, 2, 22, ["Operating income: 20 at any debt", "Operating income: 20"], :o, :start], [:text, 98, 9.5, ["Income after interest: 12", "Left: 12"], :m, :end], [:text, 58, 4, ["This company: 60% debt", "60% debt"], :a, :end]],
           :ticks => [[0, "0%"], [60, "60%"], [100, "100%"]], :xname => ["Share of the assets paid with debt", "Share paid with debt"])
  end
end
