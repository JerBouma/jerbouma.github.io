# frozen_string_literal: true

# The drawings on the pages about what a company is worth, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["models/extended-dupont-analysis"] = lambda do |d|
    d.signed(["Each column is the one before it times one factor", "Each column is a factor times the last"], [40, 80, 100, 30, 24, 18], [:m, :y, :g, :v, :a, :o], :labels => [["Equity", "Equity"], ["Assets: 2x", "2x"], ["Revenue: 1.25x", "1.25x"], ["Income: 30%", "30%"], ["Interest: 80%", "80%"], ["Tax: 75%", "75%"]], :size => d.s(18, 15))
  end

  DRAWINGS["models/enterprise-value-breakdown"] = lambda do |d|
    d.flow([100, :a, ["Shares", "Shares"]], [60, :o, ["Debt", "Debt"]], [20, :v, ["Preferred equity", "Pref."]], [15, :g, ["Minority interest", "Minor."]],
           [-25, :y, ["Cash", "Cash"]], [-10, :e, ["Short-term", "Short"]], [nil, :m, ["Enterprise value", "EV"]])
  end

  DRAWINGS["models/economic-value-added-eva"] = lambda do |d|
    d.rows(100, [["Invested capital", "Invested capital"], :g, [[100, :g]]], [["Operating profit after tax", "Operating profit after tax"], :a, [[11, :a]], nil, ["3 more than the capital costs", "3 more than the cost"]], [["Cost of the capital", "Cost of the capital"], :o, [[8, :o]], nil, ["8% of 100", "8% of 100"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/intrinsic-valuation"] = lambda do |d|
    d.rows(200, [["All cash flows, worth today: 200", "All cash flows, today: 200"], :a, [[74, :a, nil, ["First ten years: 74", "Years 1-10: 74"]], [126, :b, nil, ["Every year after that: 126", "Later: 126"]]]], [["Ten shares with 20 each", "Ten shares with 20 each"], :o, [[20, :o, nil, nil, 10]]])
  end

  DRAWINGS["models/free-cash-flow-to-equity-valuation"] = lambda do |d|
    d.share(["What the shareholders' cash is worth: 160", "Equity value: 160"], [16, :a, nil, nil, 10], :tone => :a, :under => [["Ten shares with 16 each", "Ten shares, 16 each"], :o])
  end

  DRAWINGS["models/total-payout-model"] = lambda do |d|
    d.rows(10, [["Required return: 10%", "Required return: 10%"], :v, [[10, :v, nil, "10%"]]], [["Growth: 4%, which leaves 6%", "Growth: 4%, which leaves 6%"], :o, [[4, :o, nil, "4%"]], 10], [["Paid out per share", "Paid out per share"], :a, [[4, :a, nil, ["Dividends: 4", "Div.: 4"]], [2, :a, nil, ["Buybacks: 2", "Buy: 2"]]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/walter-model"] = lambda do |d|
    d.rows(20, [["Earnings per share: 10", "Earnings per share: 10"], :o, [[4, :a, nil, ["Paid out: 4", "Paid: 4"]], [6, :o, nil, ["Kept: 6", "Kept: 6"]]]], [["The kept part earns 20%", "The kept part earns 20%"], :v, [[20, :v, nil, "20%"]]], [["Investors require 10%, so it counts twice", "Investors require 10%"], :g, [[10, :g, nil, "10%"]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/present-value-of-growth-opportunities-pvgo"] = lambda do |d|
    d.rows(100, [["Share price", "Share price"], :a, [[100, :a]]], [["Earnings per share", "Earnings per share"], :o, [[5, :o]]], [["Required return", "Required return"], :v, [[8, :v, nil, "8%"]]], [["Those earnings at 8%, without growth", "The earnings at 8%"], :m, [[62.5, :m]], 100], :high => d.s(34, 32))
  end

  DRAWINGS["models/sustainable-growth-rate-sgr"] = lambda do |d|
    d.rows(20, [["Return on equity", "Return on equity"], :a, [[20, :a, nil, "20%"]]], [["Kept: 60% of it", "Kept: 60% of it"], :o, [[12, :o, nil, "12%"]], 20])
  end

  DRAWINGS["models/internal-growth-rate-igr"] = lambda do |d|
    d.zoom(["Assets: 100", "Assets: 100"], :m, [10, :a], [90, :n, nil, ["Net income is 10 of the 100", "Net income: 10"]], [[5, :o, ["Kept: half of the net income", "Kept: half"]], [5, :b, ["Paid out", "Paid out"]]])
  end

  DRAWINGS["models/graham-number"] = lambda do |d|
    d.rows(47.4, [["Earnings per share", "Earnings per share"], :a, [[4, :a]]], [["Book value per share", "Book value per share"], :o, [[25, :o]]], [["Graham number: the most to pay", "Graham number: the most to pay"], :m, [[47.4, :m]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/free-cash-flow-to-firm-fcff"] = lambda do |d|
    d.flow([80, :a, ["NOPAT", "NOPAT"]], [20, :o, ["Depreciation", "Depr."]], [-60, :v, ["Capital expenditure", "Capex"]], [-10, :g, ["Working capital", "Working"]], [nil, :m, ["Free cash flow", "Free"]])
  end

  DRAWINGS["models/free-cash-flow-to-equity-fcfe"] = lambda do |d|
    d.rows(80, [["What comes in: 80", "What comes in: 80"], :t, [[50, :a, nil, ["Net income: 50", "Income: 50"]], [20, :o, nil, ["Depreciation: 20", "Depr.: 20"]], [10, :y, nil, ["Loans: 10", "10"]]]], [["What goes out, and what is left", "What goes out, and what is left"], :t, [[40, :v, nil, ["Capital expenditure: 40", "Capex: 40"]], [10, :g, nil, ["Stock: 10", "10"]], [30, :m, nil, ["Shareholders: 30", "Left: 30"]]]])
  end

  DRAWINGS["models/two-stage-dividend-discount-model"] = lambda do |d|
    d.rows(46.1, [["Three years of high growth, worth today", "Three years, worth today"], :a, [[6, :a]]], [["Terminal value in year three", "Terminal value in year three"], :o, [[46.1, :o]]], [["Worth today, at 10% a year", "Worth today, at 10% a year"], :v, [[34.6, :v]], 46.1], :high => d.s(46, 42))
  end

  DRAWINGS["models/residual-income"] = lambda do |d|
    d.zoom(["Equity at the start of the year: 100", "Equity at the start: 100"], :v, [10, :a], [90, :w, nil, ["Net income is 10 of the 100", "Net income: 10"]], [[8, :o, ["Required: 8% of the equity", "Required: 8%"]], [2, :m, ["Residual income", "Residual"]]])
  end

  DRAWINGS["models/market-value-added-mva"] = lambda do |d|
    d.pillars([["Market value: 150", "Market: 150"], :t, [[110, :a, nil, ["Shares: 110", "Shares: 110"]], [40, :o, nil, ["Debt: 40", "Debt: 40"]]]], [["Invested capital", "Invested"], :v, [[100, :v]]], :line_at => 100, :note => ["50 added", "+50"], :note_at => 125)
  end

  DRAWINGS["models/tobin-s-q-ratio"] = lambda do |d|
    d.rows(250, [["What the market pays: 250", "The market pays: 250"], :t, [[150, :a, nil, ["Shares: 150", "Shares: 150"]], [100, :o, nil, ["Liabilities: 100", "Owed: 100"]]]], [["What the assets cost to replace", "Cost of the assets"], :v, [[125, :v]], 250])
  end

  DRAWINGS["models/reverse-discounted-cash-flow"] = lambda do |d|
    d.rows(1000, [["Equity value without growth: too low", "Value without growth"], :a, [[937, :b]], 1000], [["Equity value at a growth of 1.5%", "Value at 1.5% growth"], :a, [[1000, :a]]], [["Ten shares at the price of 100", "Ten shares at 100"], :o, [[100, :o, nil, nil, 10]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/earnings-power-value"] = lambda do |d|
    d.share(["Earnings power value: 100", "Earnings power value: 100"], [10, :a, nil, nil, 10], :tone => :m, :under => [["Ten times the yearly profit of 10, at a cost of capital of 10%", "Ten years of 10, at 10%"], :o])
  end

  DRAWINGS["models/monte-carlo-intrinsic-valuation"] = lambda do |d|
    d.rows(1400, [["A low run: 600", "A low run: 600"], :t, [[550, :a], [50, :o]]], [["The middle run: 950", "The middle run: 950"], :t, [[900, :a], [50, :o]], nil, ["Net cash: 50", "Cash: 50"]], [["A high run: 1,400", "A high run: 1,400"], :t, [[1350, :a], [50, :o]]], [["Ten shares, worth 95 each in the middle run", "Ten shares, 95 each in the middle"], :v, [[95, :v, nil, nil, 10]]], :high => d.s(34, 32))
  end

  DRAWINGS["models/h-model"] = lambda do |d|
    d.plot(["Growth of the dividend of 2 (%)", "Growth of the dividend (%)"], [0, 14], [3, 11.4], [[:fill, [[0, 5], [0, 8], [8, 5]], :h], [:line, [[0, 8], [8, 5]], :g], [:line, [[8, 5], [14, 5]], :o], [:line, [[0, 5], [8, 5]], :o, true], [:level, 10, :y, ["Required return: 10%", "Required return: 10%"], :end], [:at, 4, :v, ["Halfway: 4 years", "4 years"]], [:dot, 0, 8, :g, ["High growth: 8%", "High: 8%"], :upright], [:dot, 8, 5, :o, ["Stable growth: 5%", "Stable: 5%"], :upright]], :ticks => [[0, "0"], [8, "8"], [14, "14"]], :xname => ["Years from now", "Years"])
  end

  DRAWINGS["models/justified-multiples"] = lambda do |d|
    d.rows(13, [["The price: 13 times the earnings", "The price: 13 times the earnings"], :m, [[1, :m, nil, nil, 13]]], [["Paid out: half of the earnings", "Paid out: half of the earnings"], :a, [[0.5, :a]]], [["Required return", "Required return"], :v, [[8, :v, nil, "8%"]]], [["Growth", "Growth"], :o, [[4, :o, nil, "4%"]]], :high => d.s(34, 32))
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
    d.plot(["Cost a year (%)", "Cost a year (%)"], [0, 60], [1.5, 14.5], [[:line, ->(x) { 8.79 + 1.21 * (x / 30.0)**2 }, :v], [:line, ->(x) { 3.1 + 0.9 * (x / 30.0)**2 }, :g], [:line, ->(x) { 0.75 * (3.1 + 0.9 * (x / 30.0)**2) }, :y, true], [:line, ->(x) { (1 - x / 100.0) * (8.79 + 1.21 * (x / 30.0)**2) + 0.75 * x / 100.0 * (3.1 + 0.9 * (x / 30.0)**2) }, :m], [:at, 30, :o, ["Debt: 30%", "Debt: 30%"]], [:dot, 30, 10, :v, ["Cost of equity: 10%", "Equity costs 10%"], :upleft], [:dot, 30, 7.9, :m, ["Cost of capital: 7.9%", "Capital: 7.9%"], :downright], [:dot, 30, 4, :g, ["Cost of debt: 4%", "Debt costs 4%"], :upleft], [:dot, 30, 3, :y, ["After tax: 3%", "After tax: 3%"], :downright], [:text, 10, 12.4, ["The other 70% is equity", "70% is equity"], :a]], :ticks => [[0, "0%"], [60, "60%"]], :xname => ["Share of debt", "Share of debt"], :high => d.s(230, 210))
  end

  DRAWINGS["models/implied-cost-of-capital"] = lambda do |d|
    d.rows(25, [["Share price", "Share price"], :v, [[25, :v]]], [["Earnings next year", "Earnings next year"], :o, [[5, :o]]], [["Earnings the year after", "Earnings the year after"], :a, [[6, :a]], nil, ["1 more, or 4% of the price", "1 more, or 4%"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/gebhardt-lee-swaminathan-model"] = lambda do |d|
    d.plot(["Return on equity (%)", "Return on equity (%)"], [1, 15], [5, 19], [[:line, [[1, 17], [2, 15.5], [3, 14]], :a], [:line, [[3, 14], [12, 8]], :m], [:line, [[12, 8], [15, 8]], :o], [:at, 6, :v, ["Year 6: 12%", "Year 6: 12%"]], [:dot, 6, 12, :v], [:dot, 3, 14, :a, ["Year 3: 14%", "Year 3: 14%"], :downleft], [:dot, 12, 8, :o, ["Target: 8%", "Target: 8%"], :up]], :ticks => [[1, "1"], [3, "3"], [12, "12"]], :xname => ["Year", "Year"])
  end

  DRAWINGS["models/claus-thomas-model"] = lambda do |d|
    d.rows(54.6, [["Price at a required return of 10%: 54.6", "Price at a return of 10%: 54.6"], :v, [[20, :a, nil, ["Book value: 20", "Book: 20"]], [9, :o, nil, ["Five years: 9", "9"]], [25.6, :g, nil, ["Later, growing 3%: 25.6", "Later: 25.6"]]]], [["Abnormal earnings of those five years, before discounting", "Abnormal earnings, five years"], :o, [[12, :o]], nil, ["From 2 in the first year to 2.8 in the fifth", "From 2 to 2.8 a year"]])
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

  DRAWINGS["models/average-implied-cost-of-capital"] = lambda do |d|
    d.signed(nil, [6, 7, 8, 6, 5], [:a, :o, :v, :g, :y], :labels => [["Easton", "Easton"], ["GLS", "GLS"], ["Claus-Thomas", "CT"], ["OJN", "OJN"], ["Gordon", "Gordon"]], :unit => "%", :levels => [[6.4, :t, nil]], :size => d.s(18, 15))
  end

  # the price stays under the value
  DRAWINGS["models/frankel-lee-value"] = lambda do |d|
    u, h = d.w / 120.0, d.s(58, 52)
    d.t(0, 14, ["What the forecasts make it worth", "Worth by the forecasts"], "a-t")
    d.bar(0, 24, d.w, h, "u-a", "120", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["What the share costs", "Price of the share"], "o-t")
    d.bar(0, y, 100 * u, h, "u-o", "100", :size => d.s(18, 15))
    d.rect(100 * u + 2, y, 20 * u - 2, h, "g", 3)
    d.t(110 * u, y + h / 2 + 5, "20", "t", :mid, :size => d.s(16, 13))
    y + h + 6
  end

  DRAWINGS["models/equity-duration"] = lambda do |d|
    d.rows(100, [["Share price", "Share price"], :o, [[100, :o]]], [["Five payments of 20", "Five payments of 20"], :a, [[20, :a, nil, nil, 5]]], [["Worth today, at 10% a year", "Worth today, at 10%"], :v, [[18.2, :a], [16.5, :a], [15, :a], [13.7, :a], [12.4, :a], [24.2, :v, nil, ["After year five: 24.2", "24.2"]]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/analyst-growth-forecast"] = lambda do |d|
    d.pillars([["This year", "This year"], :a, [[1.0, :a, nil, "1.00"]]], [["Expected next year", "Next year"], :o, [[1.2, :o, nil, "1.20"]]], :line_at => 1.0, :note => ["20% more", "+20%"], :note_at => 1.1)
  end

  DRAWINGS["models/analyst-forecast-dispersion"] = lambda do |d|
    d.rows(1.1, [["Highest estimate", "Highest estimate"], :o, [[1.1, :o, nil, "1.10"]]], [["Average estimate", "Average estimate"], :v, [[1.0, :v, nil, "1.00"]]], [["Lowest estimate", "Lowest estimate"], :a, [[0.9, :a, nil, "0.90"]], 1.1], :high => d.s(46, 42))
  end

  DRAWINGS["models/graham-intrinsic-value"] = lambda do |d|
    d.rows(18.5, [["18.5 times the earnings of 4", "18.5 times the earnings of 4"], :a, [[8.5, :a, nil, ["8.5 for no growth", "8.5"]], [10, :o, nil, ["10 for a growth of 5%", "10 for growth"]]]], [["Bond yield, equal to Graham's 4.4%", "Bond yield, as Graham's 4.4%"], :v, [[4.4, :v, nil, "4.4%"]]])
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
    d.rows(120, [["Cash and short-term investments", "Cash and investments"], :a, [[120, :a]]], [["Twelve months of 10", "Twelve months of 10"], :o, [[10, :o, nil, nil, 12]]])
  end

  DRAWINGS["models/fundamental-growth-rate"] = lambda do |d|
    d.rows(100, [["Operating profit after tax", "Operating profit after tax"], :m, [[100, :m]]], [["Reinvested: 40% of it", "Reinvested: 40% of it"], :a, [[40, :a]]], [["Earned on that: 15%", "Earned on that: 15%"], :o, [[6, :o]], nil, ["The profit grows by 6%", "6% growth"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/rule-of-40"] = lambda do |d|
    d.rows(45, [["Score: 45%", "Score: 45%"], :t, [[30, :a, nil, ["Revenue growth: 30%", "Growth: 30%"]], [15, :o, nil, ["Cash flow margin: 15%", "Margin: 15%"]]]], [["The rule", "The rule"], :m, [[40, :n, nil, "40%"]], 45])
  end

  # spent and earned on one scale
  DRAWINGS["models/sales-efficiency"] = lambda do |d|
    u, h = d.w / 100.0, d.s(58, 52)
    d.t(0, 14, ["Spent on selling and marketing last period", "Spent last period"], "o-t")
    d.bar(0, 24, d.w, h, "u-o", "100", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["New revenue this period", "New revenue"], "a-t")
    d.bar(0, y, 90 * u, h, "u-a", "90", :size => d.s(18, 15))
    d.rect(90 * u + 2, y, 10 * u - 2, h, "g", 3)
    y + h + 6
  end

  DRAWINGS["models/calculated-billings"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Revenue"]], [60, :o, ["Deferred revenue now", "Def. now"]], [-50, :v, ["Deferred revenue before", "Before"]], [nil, :m, ["Billings", "Billings"]])
  end

  DRAWINGS["models/economic-value-added-momentum"] = lambda do |d|
    d.pillars([["Added last year", "Last year"], :a, [[10, :a]]], [["Added this year", "This year"], :o, [[13, :o]]], [["Revenue last year", "Revenue"], :g, [[100, :g]]])
  end

  DRAWINGS["models/weighted-average-cost-of-capital-wacc"] = lambda do |d|
    d.areas(["The width is the share of the financing, the height what it costs a year", "Width: share, height: cost"], [60, 9, :v, ["Cost of equity: 9%", "Costs 9%"], ["Equity: 60%", "Equity: 60%"], :a], [40, 4, :g, ["After tax: 3%", "After tax: 3%"], ["Debt: 40%, at a cost of 4%", "Debt: 40%, at 4%"], :o, [1, :y, ["Saved on tax: 1%", "Tax: 1%"]]])
  end
end
