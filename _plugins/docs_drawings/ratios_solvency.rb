# frozen_string_literal: true

# The drawings on the solvency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/debt-to-assets-ratio"] = lambda do |d|
    d.stack(["Assets: 100", "Assets: 100"], [40, :o, ["Paid for with debt", "Debt"]], [60, :a, ["Equity and other liabilities", "Equity, other"]])
  end

  DRAWINGS["ratios/debt-to-equity-ratio"] = lambda do |d|
    d.pillars([["Equity", "Equity"], :a, [[40, :a]]], [["Debt: 60", "Debt: 60"], :o, [[40, :o], [20, :o]]], :line_at => 40, :note => ["Once, and half again", "1.5x"], :note_at => 50)
  end

  DRAWINGS["ratios/interest-coverage-ratio"] = lambda do |d|
    d.share(["EBIT: 60", "EBIT: 60"], [10, :o, ["Interest", "Interest"]], [10, :a, ["Five times more than it needs", "Five times more"], nil, 5])
  end

  DRAWINGS["ratios/equity-multiplier"] = lambda do |d|
    d.rows(200, [["Assets: 200", "Assets: 200"], :a, [[100, :a, nil, nil, 2]]], [["Equity of the shareholders", "Equity"], :o, [[100, :o]], 200])
  end

  DRAWINGS["ratios/debt-service-coverage-ratio"] = lambda do |d|
    d.rows(100, [["Earned before interest: 100", "Earned: 100"], :t, [[80, :a, nil, ["Operating income: 80", "Income: 80"]], [20, :v, nil, ["Depreciation: 20", "20"]]]], [["Due to the lenders: 50", "Due: 50"], :t, [[20, :o, nil, ["Interest: 20", "20"]], [30, :g, nil, ["Repayment: 30", "30"]]], 100])
  end

  DRAWINGS["ratios/free-cash-flow-yield"] = lambda do |d|
    d.grid([6, :o, ["Free cash flow: 6", "Cash 6"]], [94, :a, ["Market value: 100", "Value|100"]])
  end

  DRAWINGS["ratios/net-debt-to-ebitda-ratio"] = lambda do |d|
    d.rows(200, [["EBITDA", "EBITDA"], :a, [[100, :a, nil, ["This year: 100", "Year 1: 100"]], [100, :b, nil, ["Next year: 100", "Year 2: 100"]]]], [["Net debt", "Net debt"], :o, [[150, :o]], nil, ["1.5 years", "1.5"]])
  end

  DRAWINGS["ratios/cash-flow-coverage-ratio"] = lambda do |d|
    d.share(["Total debt: 100", "Total debt: 100"], [10, :o, ["Cash of one year: 30", "Cash: 30"], nil, 3], [10, :a, ["Not covered: 70", "Not covered: 70"], nil, 7])
  end

  DRAWINGS["ratios/capex-coverage-ratio"] = lambda do |d|
    d.rows(120, [["Cash from operations: 120", "Cash: 120"], :a, [[80, :a], [40, :b]]], [["Capital expenditure", "Capital expenditure"], :o, [[80, :o]], nil, ["40 to spare", "40 to spare"]])
  end

  DRAWINGS["ratios/capex-dividend-coverage-ratio"] = lambda do |d|
    d.rows(120, [["Cash from operations", "Cash from operations"], :a, [[120, :a]]], [["What it is spent on: 120", "Spent: 120"], :t, [[60, :o, nil, ["Capital expenditure: 60", "Capex: 60"]], [60, :v, nil, ["Dividends: 60", "Dividends: 60"]]]])
  end

  DRAWINGS["ratios/debt-to-capital-ratio"] = lambda do |d|
    d.donut(["Capital|100", "Capital|100"], [40, :o, ["Borrowed: 40", "Debt: 40"]], [60, :a, ["From the shareholders: 60", "Equity: 60"]])
  end

  DRAWINGS["ratios/preferred-dividend-coverage-ratio"] = lambda do |d|
    d.share(["Net income: 200", "Net income: 200"], [10, :o, ["Preferred dividends", "Preferred"]], [10, :a, ["Left for the ordinary shareholders: 190", "Left: 190"], nil, 19])
  end

  # interest runs up every day and is paid in steps
  DRAWINGS["ratios/interest-paid-to-interest-expense-ratio"] = lambda do |d|
    top, h, w = 22, d.s(210, 180), d.w - d.s(200, 84)
    x, y = ->(v) { v * w / 12.0 }, ->(v) { top + h - v * h / 100.0 }
    steps = [[0, 0], [3, 0], [3, 30], [6, 30], [6, 60], [9, 60], [9, 90], [12, 90]].map { |a, b| [x.(a), y.(b)] }
    d.shape([[x.(0), y.(0)], [x.(12), y.(100)]] + steps.reverse, "f-a")
    d.path(d.poly([[x.(0), y.(0)], [x.(12), y.(100)]]), "p-a", :width => 3)
    d.path(d.poly(steps), "p-o", :width => 3)
    [3, 6, 9].each { |m| d.circle(x.(m), y.(m * 10), 6, "o-t"); d.t(x.(m) + 10, y.(m * 10 - 12), "30", "o-t") }
    d.t(w + 12, y.(100) + 5, ["Interest expense: 100", "Expense|100"], "a-t")
    d.t(w + 12, y.(90) + d.s(12, 26), ["Interest paid: 90", "Paid|90"], "o-t")
    %w[March June September December].each_with_index { |m, i| d.t(x.((i + 1) * 3), top + h + 20, [m, m[0, 3]], "m", i == 3 ? :end : :mid, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/asset-coverage-ratio"] = lambda do |d|
    d.flow([350, :a, ["Total assets", "Assets"]], [-30, :v, ["Goodwill", "Goodw."]], [-20, :g, ["Intangibles", "Other"]], [-140, :y, ["Due within a year", "Due"]], [40, :e, ["Short-term debt", "Short"]], [nil, :m, ["Left for debt", "Left"]], [100, :o, ["Total debt", "Debt"], :new])
  end

  DRAWINGS["ratios/gross-debt-to-ebitda-ratio"] = lambda do |d|
    d.rows(300, [["Total debt", "Total debt"], :o, [[300, :o]]], [["EBITDA", "EBITDA"], :a, [[100, :a, nil, ["This year: 100", "Year 1"]], [100, :b, nil, ["Year two", "Year 2"]], [100, :b, nil, ["Year three", "Year 3"]]]])
  end

  DRAWINGS["ratios/ebitda-interest-coverage"] = lambda do |d|
    d.rows(90, [["EBITDA: 90", "EBITDA: 90"], :t, [[70, :a, nil, ["Operating income: 70", "Income: 70"]], [20, :v, nil, ["Depreciation: 20", "20"]]]], [["Interest, which fits in it nine times", "Interest, nine times"], :o, [[10, :o]], 90])
  end

  DRAWINGS["ratios/ebitda-minus-capex-interest-coverage"] = lambda do |d|
    d.flow([110, :a, ["Operating income", "Income"]], [40, :v, ["Depreciation", "Depr."]], [-80, :g, ["Capital expenditure", "Capex"]], [nil, :m, ["Left", "Left"]], [10, :o, ["Interest", "Interest"], :new])
  end

  DRAWINGS["ratios/cash-interest-coverage"] = lambda do |d|
    d.rows(100, [["Cash before interest and tax: 100", "Cash before both: 100"], :t, [[60, :o, nil, ["From operations: 60", "Operations: 60"]], [20, :a, nil, ["Interest: 20", "20"]], [20, :v, nil, ["Taxes: 20", "20"]]]], [["Interest paid, which fits in it five times", "Interest paid, five times"], :a, [[20, :a]], 100])
  end

  DRAWINGS["ratios/funds-from-operations-to-debt"] = lambda do |d|
    d.pillars([["Total debt", "Debt"], :a, [[100, :a]]], [["Funds from operations", "Funds"], :o, [[30, :o]]], :note => ["30% of the debt in a year", "30%"], :note_at => 15)
  end

  DRAWINGS["ratios/discretionary-cash-flow-to-debt"] = lambda do |d|
    d.flow([100, :b, ["Operating cash", "Cash"]], [-40, :m, ["Investment", "Capex"]], [-20, :m, ["Dividends", "Paid"]], [-10, :m, ["Buybacks", "Bought"]], [nil, :o, ["Left", "Left"]], [150, :a, ["Debt", "Debt"], :new])
  end

  DRAWINGS["ratios/free-operating-cash-flow-to-debt-ratio"] = lambda do |d|
    d.rows(120, [["Total debt", "Total debt"], :a, [[120, :a]]], [["Free operating cash flow: 100 less 40", "Free cash: 100 less 40"], :o, [[60, :o]], 120])
  end

  # five loans by the year they end
  DRAWINGS["ratios/short-term-debt-ratio"] = lambda do |d|
    left, top, row = d.s(110, 54), 30, d.s(36, 32)
    u = (d.w - left - d.s(40, 12)) / 10.0
    [1, 3, 5, 7, 10].each_with_index do |v, i|
      y = top + i * row
      cls = i.zero? ? "u-o" : "u-a"
      d.t(0, y + row / 2 + 2, ["Loan of 20", "20"], i.zero? ? "o-t" : "a-t")
      d.rect(left, y + 4, v * u, row - 12, cls, 3)
      d.shape([[left + v * u, y], [left + v * u + 9, y + row / 2 - 2], [left + v * u, y + row - 4], [left + v * u - 9, y + row / 2 - 2]], i.zero? ? "o-t" : "a-t")
    end
    b = top + 5 * row
    d.rect(left, top - 8, u, 5 * row + 8, "f-o", 0)
    d.t(left, 14, ["Due within a year: 20 of 100", "Within a year: 20 of 100"], "o-t")
    [0, 2, 4, 6, 8, 10].each { |v| d.t(left + v * u, b + 18, v.zero? ? "Now" : [v == 10 ? "10 years" : v.to_s, v.to_s], "m", v == 10 ? :end : :mid, :bold => false) }
    d.line(left, b, d.w, b, "l")
    b + 24
  end

  DRAWINGS["ratios/debt-to-enterprise-value-ratio"] = lambda do |d|
    d.stack(["Enterprise value: 300", "Value: 300"], [60, :o, ["Total debt", "Debt"]], [240, :a, ["Market value of the shares", "Shares"]])
  end

  DRAWINGS["ratios/degree-of-operating-leverage-dol"] = lambda do |d|
    d.pillars([["Growth of revenue", "Revenue"], :a, [[10, :a, nil, "10%"]]], [["Growth of operating income: 30%", "Income: 30%"], :o, [[10, :o, nil, "10%", 3]]], :line_at => 10, :note => ["3 times as much", "3x"], :note_at => 20)
  end

  # earnings per share with and without debt
  DRAWINGS["ratios/degree-of-financial-leverage-dfl"] = lambda do |d|
    top, h, left, w = 30, d.s(214, 184), 0, d.w - d.s(190, 6)
    x = ->(v) { left + (v - 50) * w / 100.0 }
    y = ->(v) { top + h - v * h / 100.0 }
    a, b = [[50, 25], [150, 75]], [[50, 0], [150, 100]]
    at = ->(l) { l.map { |m, n| [x.(m), y.(n)] } }
    d.shape(at.([[100, 50], [150, 75], [150, 100]]), "f-o")
    d.shape(at.([[50, 25], [50, 0], [100, 50]]), "f-a")
    d.path(d.poly(at.(a)), "p-a", :width => 3)
    d.path(d.poly(at.(b)), "p-o", :width => 3)
    [[100, 50], [110, 60]].each { |m, n| d.circle(x.(m), y.(n), 6, "o-t") }
    d.t(x.(100) - 14, y.(50) - 8, ["Net income: 50", "50"], "o-t", :end)
    d.t(x.(110) - 10, y.(60) - 14, ["+20%, to 60", "60"], "o-t", :end)
    d.big? ? d.t(w + 12, y.(100) + 5, "With debt", "o-t") : d.t(x.(134), y.(96), "With debt", "o-t", :end)
    d.big? ? d.t(w + 12, y.(75) + 5, "Same shares,|half the business", "a-t") : d.t(d.w, y.(54), "Without", "a-t", :end)
    [[50, "50", :start], [100, "100", :mid], [110, "110", :start], [150, "150", :end]].each { |v, l, k| d.t(x.(v) + (v == 110 ? -6 : 0), top + h + 18, l, "m", k, :bold => false) }
    d.t(d.w, top + h + 36, "Operating income", "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    d.t(0, 14, "Net income")
    top + h + 42
  end

  DRAWINGS["ratios/degree-of-total-leverage-dtl"] = lambda do |d|
    d.pillars([["Revenue", "Revenue"], :a, [[10, :a, nil, "10%"]]], [["Operating income", "Operating"], :m, [[15, :m, nil, "15%"]]], [["Net income: 20%", "Net: 20%"], :o, [[10, :o, nil, "10%", 2]]], :line_at => 10, :note => ["Twice the revenue", "2x"], :note_at => 15)
  end

  DRAWINGS["ratios/net-debt-to-equity-ratio"] = lambda do |d|
    d.flow([180, :p, ["Debt", "Debt"]], [-30, :n, ["Cash", "Cash"]], [nil, :o, ["Net debt", "Net debt"]], [100, :a, ["Equity", "Equity"], :new])
  end

  DRAWINGS["ratios/intangibles-to-total-assets-ratio"] = lambda do |d|
    d.donut(["Assets|100", "Assets|100"], [40, :o, ["Goodwill, patents and others: 40", "Intangible:|40"]], [60, :a, ["Tangible assets: 60", "Tangible:|60"]])
  end

  DRAWINGS["ratios/long-term-debt-to-capitalization-ratio"] = lambda do |d|
    d.share(["Long-term capital: 100", "Long-term capital: 100"], [60, :o, ["Long-term debt", "Long-term debt"]], [40, :a, ["Equity", "Equity"]])
  end

  # a debt that stands still under a market value that does not
  DRAWINGS["ratios/debt-to-market-cap-ratio"] = lambda do |d|
    rnd = Random.new(11)
    v = [150.0]
    59.times { |i| v << v.last + (100 - 150) / 59.0 + (rnd.rand - 0.5) * 16 + (i == 24 ? 14 : 0) - (i == 40 ? 14 : 0) }
    k = (100 - v.last) / 59.0
    v = v.each_with_index.map { |a, i| a + k * i }
    top, h, w = 26, d.s(214, 184), d.w - d.s(170, 0)
    y = ->(a) { top + h - a * h / 185.0 }
    x = ->(i) { i * w / 59.0 }
    pts = v.each_with_index.map { |a, i| [x.(i), y.(a)] }
    d.path(d.poly(pts) + "L#{w} #{y.(0)}L0 #{y.(0)}Z", "f-a")
    d.path(d.poly(pts), "p-a", :width => 2.5)
    d.rect(0, y.(50), w, y.(0) - y.(50), "u-o", 0)
    d.t(12, y.(20), ["Total debt: 50, the same all the time", "Debt: 50 all the time"])
    d.circle(w - (d.big? ? 0 : 5), y.(100), 6, "a-t")
    d.t(d.s(w + 14, w), d.s(y.(100) + 5, y.(68)), ["Shares: 100 now,|debt is half of it", "Shares: 100, debt is half"], "a-t", d.s(:start, :end))
    d.t(d.s(12, 0), 16, ["Shares: 150 a while ago, debt was a third of it", "Shares were 150, debt a third"], "m")
    d.line(0, top + h, w, top + h, "l")
    top + h + 6
  end

  DRAWINGS["ratios/solvency-ratio"] = lambda do |d|
    d.rows(250, [["Total liabilities", "Total liabilities"], :a, [[250, :a]]], [["Net income of 40 and depreciation of 60", "Income 40, depreciation 60"], :t, [[40, :o], [60, :v]], nil, ["100, or 40%", "100, or 40%"]])
  end
end
