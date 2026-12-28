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

  DRAWINGS["models/frankel-lee-value"] = lambda do |d|
    d.given(d.flow([60,:b,["Book value", "Book"]],[8,:b,["Extra profit year 1", "Year 1"]],[10,:b,["Year 2", "Year 2"]],[42,:b,["All later years", "Later"]],[nil,:a,["Value", "Value"]]), [["Price: 100", "Price: 100"],:o])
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

  DRAWINGS["models/accrual-quality"] = lambda do |d|
    d.signed(["Change in working capital that the cash flows do not explain (% of assets)", "Not explained by cash (%)"],[1.0, -2.0, 0.5, 1.5, -1.0],:a,:labels=>[d.s("Year 1", "1"),"2","3","4","5"])
  end

  DRAWINGS["models/campbell-hilscher-szilagyi-score"] = lambda do |d|
    d.plot(["Chance of failure within a month, for each score (%)", "Chance of failure, by score (%)"],[-10.0, -2.0],[-0.8, 13.0],[[:line,[[-10,0.005],[-9.9,0.005],[-9.8,0.006],[-9.7,0.006],[-9.6,0.007],[-9.5,0.007],[-9.4,0.008],[-9.3,0.009],[-9.2,0.01],[-9.1,0.011],[-9,0.012],[-8.9,0.014],[-8.8,0.015],[-8.7,0.017],[-8.6,0.018],[-8.5,0.02],[-8.4,0.022],[-8.3,0.025],[-8.2,0.027],[-8.1,0.03],[-8,0.034],[-7.9,0.037],[-7.8,0.041],[-7.7,0.045],[-7.6,0.05],[-7.5,0.055],[-7.4,0.061],[-7.3,0.068],[-7.2,0.075],[-7.1,0.082],[-7,0.091],[-6.9,0.101],[-6.8,0.111],[-6.7,0.123],[-6.6,0.136],[-6.5,0.15],[-6.4,0.166],[-6.3,0.183],[-6.2,0.203],[-6.1,0.224],[-6,0.247],[-5.9,0.273],[-5.8,0.302],[-5.7,0.333],[-5.6,0.368],[-5.5,0.407],[-5.4,0.45],[-5.3,0.497],[-5.2,0.549],[-5.1,0.606],[-5,0.669],[-4.9,0.739],[-4.8,0.816],[-4.7,0.901],[-4.6,0.995],[-4.5,1.099],[-4.4,1.213],[-4.3,1.339],[-4.2,1.477],[-4.1,1.63],[-4,1.799],[-3.9,1.984],[-3.8,2.188],[-3.7,2.413],[-3.6,2.66],[-3.5,2.931],[-3.4,3.23],[-3.3,3.557],[-3.2,3.917],[-3.1,4.311],[-3,4.743],[-2.9,5.215],[-2.8,5.732],[-2.7,6.297],[-2.6,6.914],[-2.5,7.586],[-2.4,8.317],[-2.3,9.112],[-2.2,9.975],[-2.1,10.91],[-2,11.92]],:m],[:dot,-7,0.0911051,:a,["Score of -7: 0.09%", "-7: 0.09%"],:up],[:dot,-4,1.8,:n,["Weaker company: 1.8%", "-4: 1.8%"],:upleft]],:ticks=>[[-10,["-10", "-10"]],[-7,["-7", "-7"]],[-4,["-4", "-4"]],[-2.3,["-2", "-2"]]])
  end

  DRAWINGS["models/creditgrades-model"] = lambda do |d|
    d.given(d.plot(["Chance that the company still pays, by year (%)", "Chance that it still pays (%)"],[-0.15, 5.3],[84.5, 102.5],[[:line,[[0,100],[1,99.8],[2,98.6],[3,96.2],[4,93],[5,89.3]],:m],[:dot,0,100,:v,["Today: 100%", "100%"],:downright],[:dot,5,89.3,:y,["After 5 years: 89.3%", "89.3%"],:downleft]],:ticks=>[[0,["Today", "Today"]],[2,["2 years", "2"]],[5,["5 years", "5"]]]), [["Interest rate: 0.04", "Interest: 0.04"],:a], [["Paid back after a default: 0.5", "Paid back: 0.5"],:o], [["Years: 5", "Years: 5"],:e], [["H, defaults so far: 0.093", "H: 0.093"],:g])
  end

  DRAWINGS["models/earnings-attributes"] = lambda do |d|
    d.given(d.plot(["Earnings per share, for those of the year before", "Earnings, for the year before"],[0.4, 5.8],[0.6, 5.4],[[:dots,[[1.024,1.38],[1.112,1.245],[1.274,1.825],[2.205,2.152],[2.836,3.115],[3.037,2.842],[3.533,3.367],[4.008,3.371],[4.266,4.428],[4.489,4.07],[4.614,4.106],[4.655,4.402],[4.845,4.18],[4.857,4.554],[5.13,4.346]],:n],[:line,[[0.5,0.9],[5.6,4.98]],:o],[:gap,4,3.7,4,:g,nil],[:dot,4,4,:m,["This year: 4.00", "4.00"],:upleft]],:ticks=>[[1,["1", "1"]],[4,["Last year: 4", "4"]],[5.4,["5.4", "5.4"]]]), [["Constant: 0.50", "Constant: 0.50"],:a], [["Persistence: 0.80", "Persistence: 0.80"],:o], [["Last year: 4", "Last year: 4"],:v], [["Not explained: 0.30", "The rest: 0.30"],:g])
  end

  DRAWINGS["models/factor-analysis"] = lambda do |d|
    d.given(d.flow([0.5,:a,["Alpha", "Alpha"]],[0.6,:o,["Beta times the stocks", "Beta"]],[0.1,:g,["The rest", "Rest"]],[nil,:m,["Return of the factor", "Factor"]]), [["Beta: -0.2", "Beta: -0.2"],:o], [["All stocks: -3%", "Stocks: -3%"],:v])
  end

  DRAWINGS["models/iterative-distance-to-default"] = lambda do |d|
    d.given(d.plot(["Value of the company: last year and the expected path", "Value of the company"],[-1.0, 122.0],[85.0, 175.0],[[:line,[[0,138],[1,140.653],[2,142.801],[3,144.094],[4,144.451],[5,144.069],[6,143.351],[7,142.765],[8,142.68],[9,143.235],[10,144.298],[11,145.508],[12,146.4],[13,146.569],[14,145.813],[15,144.21],[16,142.104],[17,139.998],[18,138.401],[19,137.663],[20,137.874],[21,138.839],[22,140.157],[23,141.356],[24,142.064],[25,142.129],[26,141.678],[27,141.065],[28,140.752],[29,141.146],[30,142.452],[31,144.598],[32,147.244],[33,149.89],[34,152.025],[35,153.294],[36,153.604],[37,153.145],[38,152.318],[39,151.595],[40,151.356],[41,151.761],[42,152.692],[43,153.8],[44,154.627],[45,154.765],[46,154.003],[47,152.408],[48,150.316],[49,148.225],[50,146.646],[51,145.938],[52,146.201],[53,147.247],[54,148.676],[55,150.013],[56,150.873],[57,151.088],[58,150.767],[59,150.252],[60,150]],:a],[:line,[[60,150],[61,150.15],[62,150.3],[63,150.451],[64,150.601],[65,150.752],[66,150.903],[67,151.054],[68,151.205],[69,151.356],[70,151.508],[71,151.659],[72,151.811],[73,151.963],[74,152.115],[75,152.267],[76,152.419],[77,152.572],[78,152.724],[79,152.877],[80,153.03],[81,153.183],[82,153.337],[83,153.49],[84,153.644],[85,153.797],[86,153.951],[87,154.105],[88,154.259],[89,154.414],[90,154.568],[91,154.723],[92,154.878],[93,155.033],[94,155.188],[95,155.343],[96,155.498],[97,155.654],[98,155.81],[99,155.966],[100,156.122],[101,156.278],[102,156.434],[103,156.591],[104,156.747],[105,156.904],[106,157.061],[107,157.218],[108,157.376],[109,157.533],[110,157.691],[111,157.848],[112,158.006],[113,158.164],[114,158.323],[115,158.481],[116,158.64],[117,158.798],[118,158.957],[119,159.116],[120,159.275]],:v,true],[:dot,60,150,:a,["Assets today: 150", "150"],:up],[:level,100,:o,["Debt: 100", "Debt: 100"],:start],[:gap,120,100,159.275,:n,nil]],:ticks=>[[0,["A year ago", "Last year"]],[60,["Today", "Today"]],[116,["In a year", "Next year"]]]), [["Growth of the assets: 8%", "Growth: 8%"],:v], [["Their volatility: 20%", "Volatility: 20%"],:g], [["Years: 1", "Years: 1"],:y])
  end

  DRAWINGS["models/leuz-earnings-management-measures"] = lambda do |d|
    d.given(d.signed(["Operating income and cash flow, by year (million)", "Income and cash flow (million)"],[9.0, 4.0, 10.0, 10.0, 11.0, 16.0],[:a,:o,:a,:o,:a,:o],:labels=>[d.s("Year 1", "1"),"",d.s("Year 2", "2"),"",d.s("Year 3", "3"),""]), [["Operating income", "Income"],:a], [["Cash flow", "Cash"],:o], [["Assets in each year: 100", "Assets: 100"],:v])
  end

  DRAWINGS["models/mcnichols-accrual-quality"] = lambda do |d|
    d.given(d.signed(["What stays unexplained each year (% of assets)", "Not explained (% of assets)"],[2.0, 0.8, -3.0, -1.2, 1.0, 0.3, 2.5, 1.0, -2.5, -0.9],[:n,:a,:n,:a,:n,:a,:n,:a,:n,:a],:labels=>[d.s("Year 1", "1"),"","2","","3","","4","","5",""]), [["Cash flows only", "Cash only"],:m], [["With sales and buildings", "With sales"],:a])
  end

  DRAWINGS["models/ohlson-juettner-nauroth-model"] = lambda do |d|
    d.given(d.signed(["Expected earnings per share, by year", "Expected earnings per share"],[5.0, 5.5, 5.95, 6.3, 6.55, 6.7, 6.79],[:o,:g,:n,:n,:n,:n,:n],:labels=>[d.s("Year 1", "1"),"2","3","4","5","6","7"]), [["Price: 100", "Price: 100"],:v], [["Growth in year 2: 0.10", "Year 2: 0.10"],:g], [["Growth in the end: 0.01", "In the end: 0.01"],:y], [["A, from dividend and growth: 0.02", "A: 0.02"],:a])
  end

  DRAWINGS["models/quality-score-qmj"] = lambda do |d|
    d.flow([1.2,:a,["Profitability", "Profit"]],[0.3,:o,["Growth", "Growth"]],[0.8,:v,["Safety", "Safety"]],[-0.1,:g,["Payout", "Payout"]],[nil,:m,["Together", "Sum"]])
  end

  DRAWINGS["models/shumway-hazard-model"] = lambda do |d|
    d.signed(["Chance of bankruptcy within a year, for each score (%)", "Chance of bankruptcy, by score (%)"],[0.03, 0.09, 0.25, 0.67, 1.8, 4.74],[:n,:n,:n,:n,:a,:n],:labels=>[d.s("Score -8", "-8"),"-7","-6","-5","-4","-3"])
  end

  DRAWINGS["models/value-score"] = lambda do |d|
    d.given(d.flow([100,:o,["Market value", "Market"]],[30,:v,["Debt", "Debt"]],[10,:g,["Minorities", "Minority"]],[5,:y,["Preferred stock", "Pref."]],[-25,:e,["Cash", "Cash"]],[nil,:m,["Enterprise value", "Value"]]), [["EBITDA: 12", "EBITDA: 12"],:a])
  end

  DRAWINGS["models/altman-z-score"] = lambda do |d|
    d.given(d.flow([0.36,:a,["Working capital", "Capital"]],[0.56,:o,["Retained earnings", "Retained"]],[0.66,:v,["Operating profit", "EBIT"]],[0.54,:g,["Market value", "Value"]],[1.2,:y,["Sales", "Sales"]],[nil,:m,["Z-Score", "Score"]]), [["Safe above 2.99, distress below 1.81", "Safe: above 2.99"],:m])
  end

  DRAWINGS["models/black-cox-model"] = lambda do |d|
    d.given(d.plot(["Value of the assets over two years, on two possible paths", "Value of the assets, two paths"],[-0.03, 2.05],[60.0, 133.0],[[:line,[[0,100],[0.1,103],[0.2,101],[0.3,106],[0.4,109],[0.5,105],[0.6,108],[0.7,112],[0.8,110],[0.9,107],[1,111],[1.1,115],[1.2,118],[1.3,114],[1.4,117],[1.5,121],[1.6,119],[1.7,124],[1.8,122],[1.9,126],[2,128]],:n],[:line,[[0,100],[0.1,97],[0.2,99],[0.3,94],[0.4,90],[0.5,92],[0.6,86],[0.7,82],[0.8,84],[0.9,79],[1,74],[1.1,76],[1.2,70],[1.3,72],[1.4,75],[1.5,79],[1.6,77],[1.7,82],[1.8,85],[1.9,83],[2,88]],:m],[:level,70,:y,["Limit: 70", "70"],:start],[:dot,1.2,70,:e,["Default", "Default"],:downright],[:dot,0,100,:e]],:ticks=>[[0,["Today", "Today"]],[1,["1 year", "1"]],[1.95,["2 years", "2"]]]), [["x, the log of 100 over 70: 0.357", "x: 0.357"],:a], [["Drift: 0.03", "Drift: 0.03"],:o], [["Years: 2", "Years: 2"],:v], [["Volatility: 0.2", "Volatility: 0.2"],:g], [["Debt limit: 70", "Limit: 70"],:y], [["Assets: 100", "Assets: 100"],:e])
  end
end
