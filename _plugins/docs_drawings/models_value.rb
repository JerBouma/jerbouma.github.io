# frozen_string_literal: true

# The drawings on the pages about what a company is worth, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["models/economic-value-added-eva"] = lambda do |d|
    d.rows(100, [["Invested capital", "Invested capital"], :g, [[100, :g]]], [["Operating profit after tax", "Operating profit after tax"], :a, [[11, :a]], nil, ["Economic value added: 3", "Value added: 3"]], [["Weighted average cost of capital", "Cost of capital"], :o, [[8, :o]], nil, ["8% of 100", "8% of 100"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/internal-growth-rate-igr"] = lambda do |d|
    d.given(d.zoom(["Assets: 100", "Assets: 100"], :m, [10, :a], [90, :n, nil, ["Net income is 10 of the 100", "Net income: 10"]], [[5, :o, ["Kept: half of the net income", "Kept: half"]], [5, :n, ["Paid out", "Paid out"]]]), ["Return on assets: 10%", :a])
  end

  DRAWINGS["models/graham-number"] = lambda do |d|
    d.rows(47.4, [["Earnings per share", "Earnings per share"], :a, [[4, :a]]], [["Book value per share", "Book value per share"], :o, [[25, :o]]], [["Graham number: the maximum price", "Graham number: the maximum price"], :m, [[47.4, :m]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/free-cash-flow-to-firm-fcff"] = lambda do |d|
    d.flow([80, :a, ["NOPAT", "NOPAT"]], [20, :o, ["Depreciation", "Depr."]], [-60, :v, ["Capital expenditure", "Capex"]], [-10, :g, ["Change in working capital", "Working"]], [nil, :m, ["Free cash flow", "Free"]])
  end

  DRAWINGS["models/free-cash-flow-to-equity-fcfe"] = lambda do |d|
    d.rows(80, [["Sources of the cash: 80", "Sources of the cash: 80"], :t, [[50, :a, nil, ["Net income: 50", "Income: 50"]], [20, :o, nil, ["Depreciation: 20", "Depr.: 20"]], [10, :y, nil, ["Loans: 10", "10"]]]], [["Uses of the cash: 80", "Uses of the cash: 80"], :t, [[40, :v, nil, ["Capital expenditure: 40", "Capex: 40"]], [10, :g, nil, ["Inventory: 10", "Inventory: 10"]], [30, :m, nil, ["Shareholders: 30", "Left: 30"]]]])
  end

  DRAWINGS["models/residual-income"] = lambda do |d|
    d.zoom(["Equity at the start of the year: 100", "Equity at the start: 100"], :v, [10, :a], [90, :w, nil, ["Net income is 10 of the 100", "Net income: 10"]], [[8, :o, ["Required: 8% of the equity", "Required: 8%"]], [2, :m, ["Residual income", "Residual"]]])
  end

  DRAWINGS["models/market-value-added-mva"] = lambda do |d|
    d.pillars([["Market value: 150", "Market: 150"], :t, [[110, :a, nil, ["Shares: 110", "Shares: 110"]], [40, :o, nil, ["Debt: 40", "Debt: 40"]]]], [["Invested capital", "Invested"], :v, [[100, :v]]], :line_at => 100, :note => ["50 added", "+50"], :note_at => 125)
  end

  DRAWINGS["models/earnings-power-value"] = lambda do |d|
    d.given(d.share(["Earnings power value: 100", "Earnings power value: 100"], [10, :a, nil, nil, 10], :tone => :m, :under => [["Ten times the yearly profit, at a cost of capital of 10%", "Ten years, at a cost of 10%"], :o]), ["Profit each year: 10", :a])
  end

  DRAWINGS["models/h-model"] = lambda do |d|
    d.given(d.plot(["Growth of the dividend of 2 (%)", "Growth of the dividend (%)"], [0, 14], [3, 11.4], [[:fill, [[0, 5], [0, 8], [8, 5]], :h], [:line, [[0, 8], [8, 5]], :g], [:line, [[8, 5], [14, 5]], :o], [:line, [[0, 5], [8, 5]], :o, true], [:level, 10, :y, ["Required return: 10%", "Required return: 10%"], :end], [:at, 4, :v, ["Halfway: 4 years", "4 years"]], [:dot, 0, 8, :g, ["High growth: 8%", "High: 8%"], :upright], [:dot, 8, 5, :o, ["Stable growth: 5%", "Stable: 5%"], :upright]], :ticks => [[0, "0"], [8, "8"], [14, "14"]], :xname => ["Years from now", "Years"]), ["Dividend now: 2", :a])
  end

  # a year of holding the share
  DRAWINGS["models/return-decomposition"] = lambda do |d|
    base, u, off = d.s(220, 200), d.s(4, 3.6), 80
    d.steps(base, u, [[0, 100 - off, "u-m", "100", ["Price", "Price"], "m"], [100 - off, 120 - off, "u-a", "+20", ["Earnings growth", "Growth"], "a-t"], [120 - off, 125 - off, "u-o", "+5", ["Dividend", "Dividend"], "o-t"], [0, 125 - off, "u-m", "125", ["After a year", "A year on"], "t"]])
    slot = d.w / 4.0
    [0, 3].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 9}l#{slot * 0.74 + 6} -8", "inner", :width => 4) }
    base + 30
  end

  DRAWINGS["models/optimal-capital-structure"] = lambda do |d|
    d.plot(["Cost a year (%)", "Cost a year (%)"], [0, 60], [1.5, 14.5], [[:line, ->(x) { 8.79 + 1.21 * (x / 30.0)**2 }, :v], [:line, ->(x) { 3.1 + 0.9 * (x / 30.0)**2 }, :g], [:line, ->(x) { 0.75 * (3.1 + 0.9 * (x / 30.0)**2) }, :y, true], [:line, ->(x) { (1 - x / 100.0) * (8.79 + 1.21 * (x / 30.0)**2) + 0.75 * x / 100.0 * (3.1 + 0.9 * (x / 30.0)**2) }, :m], [:at, 30, :o, ["Debt: 30%", "Debt: 30%"]], [:dot, 30, 10, :v, ["Cost of equity: 10%", "Equity costs 10%"], :upleft], [:dot, 30, 7.9, :m, ["Cost of capital: 7.9%", "Capital: 7.9%"], :downright], [:dot, 30, 4, :g, ["Cost of debt: 4%", "Debt costs 4%"], :upleft], [:dot, 30, 3, :y, ["After tax of 25%: 3%", "After 25% tax: 3%"], :downright], [:text, 10, 12.4, ["The other 70% is equity", "70% is equity"], :a]], :ticks => [[0, "0%"], [60, "60%"]], :xname => ["Share of debt", "Share of debt"], :high => d.s(230, 210))
  end

  DRAWINGS["models/gebhardt-lee-swaminathan-model"] = lambda do |d|
    d.flow([20, :a, ["Book value", "Book value"]], [14.25, :o, ["Years 1 to 11", "Years 1-11"]], [6.05, :v, ["Year 12 and after", "After"]], [nil, :m, ["Share price", "Price"]])
  end

  # the return of the operations, lifted by borrowing
  DRAWINGS["models/nissim-penman-decomposition"] = lambda do |d|
    base, u = d.s(220, 200), d.s(5, 4.5)
    d.steps(base, u, [[0, 30, "u-a", "30%", ["Operations", "Operations"], "a-t"], [30, 40, "u-o", "+10%", ["Borrowing: 0.4 x 25%", "0.4 x 25%"], "o-t"], [0, 40, "u-m", "40%", ["Return on common equity", "On equity"], "t"]], :size => d.s(20, 16))
    base + 30
  end

  DRAWINGS["models/gordon-growth-implied-cost-of-capital"] = lambda do |d|
    d.rows(50, [["Share price", "Share price"], :o, [[50, :o]]], [["Earnings per share next year", "Earnings next year"], :a, [[4, :a]], nil, ["8% of the price", "8% of the price"]])
  end

  DRAWINGS["models/analyst-growth-forecast"] = lambda do |d|
    d.pillars([["This year", "This year"], :a, [[1.0, :a, nil, "1.00"]]], [["Expected next year", "Next year"], :o, [[1.2, :o, nil, "1.20"]]], :line_at => 1.0, :note => ["20% more", "+20%"], :note_at => 1.1)
  end

  # the company, with the tax it saves on top
  DRAWINGS["models/adjusted-present-value"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(1.7, 1.52), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 100 * u, wd, 100 * u, "u-a", "100", :size => d.s(20, 17))
    d.bar(x, base - 120 * u, wd, 20 * u - 2, "u-o", "20", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 110 * u + 5, ["Tax saved by the debt", "Tax saved"], "o-t")
    d.t(lx, base - 50 * u + 5, ["Value of the operations without debt", "Without debt"], "a-t")
    d.t(x - 14, base - 60 * u + 5, "Adjusted value: 120", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  DRAWINGS["models/cash-runway"] = lambda do |d|
    items = (0..11).map { |i| [:bar, i, 120 - i * 10, 0, :b, 0.36] } + [[:line, [[0, 120], [12, 0]], :o], [:dot, 0, 120, :a, ["Cash: 120", "Cash: 120"], :upright], [:dot, 12, 0, :m], [:text, 12.3, 38, ["Out of cash after 12 months", "Out of cash"], :m, :end], [:text, 6.4, 66, ["10 less each month", "10 less each month"], :o, :start]]
    d.plot(["Remaining cash", "Remaining cash"], [-0.6, 12.4], [0, 144], items, :ticks => [[0, "Now"], [3, "3"], [6, "6"], [9, "9"], [12, ["12", "12"]]], :xname => "Month")
  end

  DRAWINGS["models/fundamental-growth-rate"] = lambda do |d|
    d.rows(100, [["Operating profit after tax", "Operating profit after tax"], :m, [[100, :m]]], [["Reinvested: 40% of it", "Reinvested: 40% of it"], :a, [[40, :a]]], [["Earned on that: 15%", "Earned on that: 15%"], :o, [[6, :o]], nil, ["The profit grows by 6%", "6% growth"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/rule-of-40"] = lambda do |d|
    others = [[8, 22], [12, 12], [18, 8], [22, 24], [38, -6], [48, -12], [5, 28], [14, 34], [42, 8], [26, 4]]
    items = [[:fill, [[0, 40], [55, -15], [55, 45], [0, 45]], :n], [:line, [[0, 40], [55, -15]], :m, true], [:dots, others, :n], [:line, [[30, -20], [30, 15]], :a, true], [:line, [[0, 15], [30, 15]], :o, true], [:dot, 30, 15, :v, ["30% + 15% = 45%", "30 + 15 = 45%"], :upright],
             [:text, 53, 40, ["Sum above 40%", "Sum above 40%"], :m, :end], [:text, 2, -15, ["Sum below 40%", "Sum below 40%"], :m, :start], [:text, 1, 17, ["Margin: 15%", "15%"], :o, :start], [:text, 31, -17, ["Growth: 30%", "Growth: 30%"], :a, :start]]
    d.given(d.plot(["Free cash flow margin", "Free cash flow margin"], [0, 55], [-20, 45], items, :ticks => [[10, "10%"], [30, "30%"], [50, "50%"]], :xname => ["Growth of revenue", "Growth of revenue"]), [["Other companies", "Other companies"], :n, :dot])
  end

  # spent and earned on one scale
  DRAWINGS["models/mcnichols-accrual-quality"] = lambda do |d|
    d.given(d.signed(["What stays unexplained each year (% of assets)", "Not explained (% of assets)"],[2.0, 0.8, -3.0, -1.2, 1.0, 0.3, 2.5, 1.0, -2.5, -0.9],[:n,:a,:n,:a,:n,:a,:n,:a,:n,:a],:labels=>[d.s("Year 1", "1"),"","2","","3","","4","","5",""]), [["Cash flows only", "Cash only"],:m], [["With sales and buildings", "With sales"],:a])
  end

  DRAWINGS["models/quality-score-qmj"] = lambda do |d|
    d.flow([1.2,:a,["Profitability", "Profit"]],[0.3,:o,["Growth", "Growth"]],[0.8,:v,["Safety", "Safety"]],[-0.1,:g,["Payout", "Payout"]],[nil,:m,["Together", "Sum"]])
  end

  # the cash flows that are forecast and the value of all later ones
  DRAWINGS["models/terminal-value"] = lambda do |d|
    flows = [82, 86, 91, 95, 100]
    bars = flows.each_with_index.flat_map { |v, i| [[:bar, i + 1, 0, v, i == 4 ? :a : :n, 0.32], [:text, i + 1, v + 45, v.to_s, i == 4 ? :a : :n]] }
    d.given(d.plot(["Cash flow per year and the value of all years after it", "Cash flows and terminal value"], [0.4, 6.6], [0, 1950],
                   [*bars, [:bar, 6, 0, 1700, :e, 0.32], [:text, 6, 1745, "1,700", :e]],
                   :ticks => [*(1..5).map { |i| [i, ["Year #{i}", i.to_s]] }, [6, ["After year 5", "After"]]], :high => d.s(220, 210)),
            ["Terminal value", :e, :bar], ["Growth after year 5: 2%", :g], ["Cost of capital: 8%", :o])
  end
end
