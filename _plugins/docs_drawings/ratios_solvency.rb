# frozen_string_literal: true

# The drawings on the solvency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/debt-to-assets-ratio"] = lambda do |d|
    d.stack(["Assets: 100", "Assets: 100"], [40, :o, ["Paid for with debt", "Debt"]], [60, :a, ["Equity and other liabilities", "Equity, other"]])
  end

  DRAWINGS["ratios/debt-to-equity-ratio"] = lambda do |d|
    d.pillars([["Equity", "Equity"], :a, [[40, :a]]], [["Debt: 60", "Debt: 60"], :o, [[40, :o], [20, :o]]], :line_at => 40, :note => ["1.5 times the equity", "1.5 times"], :note_at => 50)
  end

  DRAWINGS["ratios/interest-coverage-ratio"] = lambda do |d|
    d.share(["EBIT: 60", "EBIT: 60"], [10, :o, ["Interest", "Interest"]], [10, :a, ["5 times the interest", "5 times the interest"], nil, 5])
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
    d.given(d.share(["Net income: 200", "Net income: 200"], [10, :o, ["Preferred dividends", "Preferred"]], [10, :b, ["Left for the ordinary shareholders: 190", "Left: 190"], nil, 19], :tone => :a), ["Preferred dividends: 10", :o])
  end

  # interest runs up every day and is paid in steps
  DRAWINGS["ratios/interest-paid-to-interest-expense-ratio"] = lambda do |d|
    top, h, w = 22, d.s(210, 180), d.w - d.s(200, 84)
    x, y = ->(v) { v * w / 12.0 }, ->(v) { top + h - v * h / 100.0 }
    steps = [[0, 0], [3, 0], [3, 30], [6, 30], [6, 60], [9, 60], [9, 90], [12, 90]].map { |a, b| [x.(a), y.(b)] }
    d.shape([[x.(0), y.(0)], [x.(12), y.(100)]] + steps.reverse, "f-a")
    d.path(d.poly([[x.(0), y.(0)], [x.(12), y.(100)]]), "p-a", :width => 3)
    d.path(d.poly(steps), "p-o", :width => 3)
    [3, 6, 9].each { |m| d.circle(x.(m), y.(m * 10), 6, "o-t"); d.t(x.(m) + 10, y.(m * 10) + d.s(24, 20), (m == 9 ? "" : "Paid:|#{m * 10}"), "o-t") }
    d.t(w + 12, y.(100) + 5, ["Interest expense: 100", "Expense|100"], "a-t")
    d.t(w + 12, y.(90) + d.s(12, 26), ["Interest paid: 90", "Paid|90"], "o-t")
    %w[March June September December].each_with_index { |m, i| d.t(x.((i + 1) * 3), top + h + 20, [m, m[0, 3]], "m", i == 3 ? :end : :mid, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/funds-from-operations-to-debt"] = lambda do |d|
    d.pillars([["Total debt", "Debt"], :a, [[100, :a]]], [["Funds from operations", "Funds"], :o, [[30, :o]]], :note => ["30% of the debt in a year", "30%"], :note_at => 15)
  end

  # five loans by the year they end
  DRAWINGS["ratios/short-term-debt-ratio"] = lambda do |d|
    left, top, row = d.s(110, 60), 30, d.s(36, 32)
    u = (d.w - left - d.s(40, 12)) / 10.0
    [1, 3, 5, 7, 10].each_with_index do |v, i|
      y = top + i * row
      cls = i.zero? ? "u-o" : "u-a"
      d.t(0, y + row / 2 + 2, ["Loan of 20", "Loan 20"], i.zero? ? "o-t" : "a-t")
      d.rect(left, y + 4, v * u, row - 12, cls, 3)
      d.shape([[left + v * u, y], [left + v * u + 9, y + row / 2 - 2], [left + v * u, y + row - 4], [left + v * u - 9, y + row / 2 - 2]], i.zero? ? "o-t" : "a-t")
    end
    b = top + 5 * row
    d.rect(left, top - 8, u, 5 * row + 8, "f-o", 0)
    d.t(left, 14, ["Due within a year", "Due within a year"], "o-t")
    [0, 2, 4, 6, 8, 10].each { |v| d.t(left + v * u, b + 18, v.zero? ? "Now" : [v == 10 ? "10 years" : v.to_s, v.to_s], "m", v == 10 ? :end : :mid, :bold => false) }
    d.line(left, b, d.w, b, "l")
    d.named(b + 24, "Years until the loan is due")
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
    d.shape(at.([[50, 25], [50, 0], [100, 50]]), "f-m f-more")
    d.path(d.poly(at.(a)), "p-m", :width => 3)
    d.path(d.poly(at.(b)), "p-o", :width => 3)
    [[100, 50], [110, 60]].each { |m, n| d.circle(x.(m), y.(n), 6, "o-t") }
    d.t(x.(100) - 14, y.(50) - 8, ["Net income: 50", "50"], "o-t", :end)
    d.t(x.(110) - 10, y.(60) - 14, ["+20%, to 60", "60"], "o-t", :end)
    d.big? ? d.t(w + 12, y.(100) + 5, "With debt", "o-t") : d.t(x.(134), y.(96), "With debt", "o-t", :end)
    d.big? ? d.t(w + 12, y.(75) + 5, "Same shares,|half the business", "m") : d.t(d.w, y.(54), "Without", "m", :end)
    [[50, "50", :start], [100, "100", :mid], [110, "110", :start], [150, "150", :end]].each { |v, l, k| d.t(x.(v) + (v == 110 ? -6 : 0), top + h + 18, l, "m", k, :bold => false) }
    d.t(d.w, top + h + 36, "Operating income", "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    d.t(0, 14, "Net income")
    d.given(top + h + 42, ["Operating income: 100 to 110, +10%", :a], ["Net income: 50 to 60, +20%", :o])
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
  DRAWINGS["ratios/solvency-ratio"] = lambda do |d|
    d.rows(250, [["Total liabilities", "Total liabilities"], :a, [[250, :a]]], [["Net income of 40 and depreciation of 60", "Income 40, depreciation 60"], :t, [[40, :o], [60, :v]], nil, ["100, or 40%", "100, or 40%"]])
  end
end
