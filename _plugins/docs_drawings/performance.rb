# Plain diagrams for the performance pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}
  TWELVE = [-6, -4, -3, -1, 0.5, 1, 2, 3, 4, 5, 6, 8].freeze
  PRICES = ->(list) { list.each_with_index.inject([[0, 100.0]]) { |all, (v, i)| all << [i + 1, all.last[1] * (1 + v / 100.0)] } }
  MONTHS = PRICES.([2, -3, 4, 1, -2, 5, 3, -1, 2, 4, -6, 1]).freeze
  HALVES = PRICES.([3, -1, 2, 5, -2, 4, 1, -3, 2, 1, -4, 2]).freeze
  STEADY = (0..12).map { |i| [i, 1.2**(i / 12.0)] }.freeze
  SWING = [1.0, 1.0221, 1.0171, 1.0676, 1.0343, 1.1149, 1.0516, 1.1493, 1.0991, 1.1695, 1.1486, 1.1898, 1.2].each_with_index.map { |v, i| [i, v] }.freeze
  CONE = (0..20).map { |i| [i, 1 + 0.004 * i + 0.012 * Math.sqrt(i), 1 + 0.004 * i - 0.012 * Math.sqrt(i)] }.freeze

  DRAWINGS["performance/risk-decomposition"] = lambda do |d|
    d.given(d.areas(["Squares of the two risks", "Squares"], [30, 30, :o, ["30% x 30% = 0.09", "0.09"], ["Systematic: 30%", "Market"], :o], [40, 40, :a, ["40% x 40% = 0.16", "0.16"], ["Specific: 40%", "Specific"], :a], [50, 50, :n, ["50% x 50% = 0.25", "0.25"], ["Total: 50%", "Total"], :m]),
            ["Systematic risk, from the market: 30%", :o, :bar], [["Specific risk, of the company itself: 40%", "Specific risk: 40%"], :a, :bar], ["Total risk: 50%, less than 30% + 40%", :m, :bar])
  end

  DRAWINGS["performance/fama-beta"] = lambda do |d|
    d.pillars([["Market: 20%", "Market: 20%"], :a, [[20, :a, nil, "20%"]]], [["Share: 30%", "Share: 30%"], :o, [[20, :o, nil, "20%"], [10, :o, nil, "10%"]]], :line_at => 20, :note => ["1.5 times the market", "1.5x"], :note_at => 25)
  end

  DRAWINGS["performance/capital-asset-pricing-model-capm"] = lambda do |d|
    d.plot(["Expected return", "Expected return"], [0, 2], [0, 17], [[:line, [[0, 4], [2, 16]], :m], [:dot, 0, 4, :a, ["Risk free rate: 4%", "Risk free: 4%"], :downright], [:dot, 1, 10, :v, ["Market: 10%", "Market: 10%"], :upleft], [:at, 1.2, :o, ["Beta: 1.2", "Beta: 1.2"]], [:dot, 1.2, 11.2, :m, ["Stock: 11.2%", "Stock: 11.2%"], :downright]], :ticks => [[0, "0"], [0.5, "0.5"], [2, ["Beta of 2", "2"]]])
  end

  DRAWINGS["performance/fama-and-french-model-ff"] = lambda do |d|
    d.terms(["What each part adds to the excess return (%)", "What each part adds (%)"], [0.5, :e, ["Intercept", "Intercept"]], [5, :a, ["Market", "Market"]], [0.8, :o, ["Size", "Size"]], [0.2, :v, ["Value", "Value"]], [0.3, :g, ["Profitability", "Profit"]], [-0.2, :y, ["Investment", "Investment"]], [-0.1, :m, ["Residual", "Residual"]], [6.5, :m, ["Excess return", "Together"]])
  end

  DRAWINGS["performance/carhart-four-factor-model"] = lambda do |d|
    d.ranking([[5, :a, ["Market", "Market"]], [0.5, :o, ["Size", "Size"]], [0.4, :v, ["Value", "Value"]], [0.1, :g, ["Momentum", "Momentum"]], [0.2, :e, ["Intercept", "Intercept"]], [0.1, :m, ["Residual", "Residual"]]], ["Excess return: 6.3%", "Excess return: 6.3%"])
  end

  DRAWINGS["performance/alpha"] = lambda do |d|
    d.signed(["Return in a year (%)", "Return in a year (%)"],[14.0, 10.0, 4.0],[:a,:o,:m],:labels=>[d.s("Fund", "Fund"),d.s("Benchmark", "Benchmark"),d.s("Alpha", "Alpha")])
  end

  DRAWINGS["performance/jensen-alpha"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 2], [0, 16], [[:line, [[0, 2], [2, 14]], :m], [:gap, 1.5, 11.2, 12.8, :t, ["Jensen Alpha: 2%", "Alpha: 2%"], :left], [:dot, 0, 2, :a, ["Risk free rate: 2%", "Risk free: 2%"], :downright], [:dot, 1, 8, :g, ["Benchmark: 8%", "Market: 8%"], :downright], [:dot, 1.5, 11, :m, ["Expected: 11%", "Expected: 11%"], :downright], [:dot, 1.5, 13, :o, ["Fund: 13%", "Fund: 13%"], :up], [:text, 1.5, 1, ["Beta: 1.5", "Beta: 1.5"], :v]], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"], [1.5, "1.5"], [2, ["Beta of 2", "2"]]])
  end

  DRAWINGS["performance/market-timing-model"] = lambda do |d|
    d.given(d.plot(["Excess return of the fund (%)", "Excess return of the fund (%)"], [-4, 4], [-3.2, 5.8], [[:line, ->(v) { 0.5 + 0.8 * v }, :a], [:line, ->(v) { 0.5 + 0.8 * v + 0.1 * v * v }, :v], [:at, 2, :o, ["Market: 2%", "2%"]], [:dot, 0, 0.5, :e, nil, :upleft], [:dot, 2, 2.7, :g, nil, :upleft], [:text, 2.15, 0.9, ["Without timing: Beta 0.8", "No timing"], :a, :start], [:text, 2.95, 4.9, ["The fund", "Fund"], :v, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both), ["At a market return of zero: Alpha of 0.5", :e, :dot], ["Without timing: Beta of 0.8", :a, :line], [["Curvature, from good timing: Gamma of 0.1", "Curvature: Gamma of 0.1"], :v, :line], ["A month with the market up 2%: fund 2.7%", :g, :dot])
  end

  DRAWINGS["performance/henriksson-merton-model"] = lambda do |d|
    d.given(d.plot(["Excess return of the fund (%)", "Excess return of the fund (%)"], [-4, 4], [-2.4, 4.8], [[:line, [[-4, -1.8], [4, 2.2]], :a], [:line, [[0, 0.2], [4, 4.2]], :v], [:at, 2, :o, ["Market: 2%", "2%"]], [:dot, 0, 0.2, :e, nil, :upleft], [:dot, 2, 2.5, :g, nil, :upleft], [:text, 2.15, 0.45, ["Without timing", "No timing"], :a, :start], [:text, 3.95, 4.5, ["The fund", "Fund"], :v, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both), ["At a market return of zero: Alpha of 0.2", :e, :dot], ["Without timing: the same Beta of 0.5", :a, :line], ["Extra Beta of 0.5 when the market rises", :v, :line], ["A month with the market up 2%: fund 2.5%", :g, :dot])
  end

  DRAWINGS["performance/fama-decomposition"] = lambda do |d|
    d.given(d.plot(["Return", "Return"], [0, 30], [0, 16], [[:line, [[0, 2], [30, 14]], :m], [:line, [[20, 0], [20, 10]], :g, true], [:line, [[24, 0], [24, 11.6]], :v, true], [:gap, 24, 11.7, 12.8, :t, nil], [:text, 24.5, 9.2, ["Selectivity: 1.4%", "Extra: 1.4%"], :t, :start], [:dot, 0, 2, :a, ["Risk free rate: 2%", "Risk free: 2%"], :downright], [:dot, 20, 10, :y, ["Market: 10%", "Market: 10%"], :upleft], [:dot, 24, 11.6, :m], [:dot, 24, 13, :o, ["Fund: 13%", "Fund: 13%"], :up]], :ticks => [[0, "0%"], [10, "10%"], [20, "20%"], [30, "30%"]], :xname => ["Total risk", "Total risk"]), [["Risk of the market: 20%", "Risk of the market: 20%"], :g, :dash], [["Risk of the fund: 24%", "Risk of the fund: 24%"], :v, :dash], [["Line: expected return for each level of risk", "Line: expected return"], :m, :line])
  end

  DRAWINGS["performance/style-analysis"] = lambda do |d|
    d.areas(["Width: weight, height: return", "Width: weight, height: return"], [60, 12, :a, ["60% at 12% = 7.2%", "60% at|12% = 7.2%"], ["Large growth stocks", "Growth stocks"]], [40, 7, :o, ["40% at 7% = 2.8%", "40% at|7% = 2.8%"], ["Bonds", "Bonds"]])
  end

  DRAWINGS["performance/beta-implied-return"] = lambda do |d|
    d.given(d.signed(nil, [-4, -7.2, -1.8, -9], %i[o m n n], labels: [["Market return", "Market"], ["Beta effect", "Beta"], ["Stock-specific return", "Specific"], ["Stock return", "Stock"]].map { |l| d.s(*l) }, unit: "%", size: d.s(18, 14)), [["Beta of 1.8: the stock moves 1.8 times the market", "Beta: 1.8"], :v])
  end

  DRAWINGS["performance/bull-and-bear-beta"] = lambda do |d|
    d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-3, 3], [-4.2, 4], [[:line, [[-3, -3.8], [0, 0]], :o], [:line, [[0, 0], [3, 3.52]], :a], [:line, [[-3, -3], [3, 3]], :m, true], [:dots, [[-2.5, -2.85], [-1.5, -2.25], [-1, -1.1], [-0.5, -0.35]], :o], [:dots, [[0.5, 0.65], [1, 1.4], [1.5, 1.85], [2, 2.8], [2.5, 2.85]], :a], [:text, -1.8, -1, ["Bear Beta: 1.27", "Bear: 1.27"], :o, :end], [:text, 1.6, 3.2, ["Bull Beta: 1.17", "Bull: 1.17"], :a, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/r-squared"] = lambda do |d|
    d.given(d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-5, 7], [-6, 9], [[:line, [[-4.6, -5.55], [6.6, 8.22]], :a]] + [[-4, -5], [-2, -2.5], [0, 1], [2, 1.5], [4, 6], [6, 7]].flat_map { |a, b| [[:gap, a, b, 0.106 + 1.229 * a, :o]] } + [[:dots, [[-4, -5], [-2, -2.5], [0, 1], [2, 1.5], [4, 6], [6, 7]], :o], [:text, 0.4, 5.6, ["Explained by the market", "Expected"], :a, :end], [:text, 2.3, 0.2, ["Not explained", "Unexplained"], :o, :start]], :xname => ["Return of the market (%)", "Market (%)"]), [["Fund's return of each month: a dot", "Fund: dots"], :o], [["R-squared: 17.2 squared / (21.8 x 14.0) = 0.97", "R-squared: 0.97"], :m])
  end

  DRAWINGS["performance/capital-market-line"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 25], [0, 12.5], [[:line, [[0, 2], [25, 11.375]], :m], [:line, [[0, 2], [16, 2]], :o], [:text, 16, 0.75, ["Volatility: 16%", "Volatility: 16%"], :o, :end], [:gap, 16, 2, 8, :a, ["6% above the risk-free rate", "6% above"], :right], [:dot, 16, 8, :a, ["Market: 8%", "Market: 8%"], :upleft], [:dot, 0, 2, :m, ["Risk free rate: 2%", "Risk free: 2%"], :downright]], :xname => ["Volatility", "Volatility"], :ticks => [[0, "0%"], [8, "8%"], [16, "16%"], [24, "24%"]])
  end

  DRAWINGS["performance/adjusted-sharpe-ratio"] = lambda do |d|
    d.flow([0.5, :a, ["Sharpe Ratio", "Sharpe"]], [-0.04, :o, ["Skewness of -1", "Skew"]], [-0.02, :v, ["Kurtosis of 6", "Kurtosis"]], [nil, :m, ["Adjusted", "Adjusted"]])
  end

  DRAWINGS["performance/sharpe-ratio-standard-error"] = lambda do |d|
    d.given(d.plot(["Where the true daily Sharpe Ratio may lie", "Where the true ratio may lie"],[-0.18, 0.28],[0.0, 7.28],[[:fill,[[-0.013,0],[-0.013,3.841],[-0.009,4.105],[-0.004,4.367],[0,4.624],[0.004,4.872],[0.009,5.109],[0.013,5.333],[0.017,5.54],[0.022,5.727],[0.026,5.893],[0.03,6.035],[0.035,6.151],[0.039,6.239],[0.043,6.299],[0.048,6.329],[0.052,6.329],[0.057,6.299],[0.061,6.239],[0.065,6.151],[0.07,6.035],[0.074,5.893],[0.078,5.727],[0.083,5.54],[0.087,5.333],[0.091,5.109],[0.096,4.872],[0.1,4.624],[0.104,4.367],[0.109,4.105],[0.113,3.841],[0.113,0]],:n],[:line,[[-0.18,0.008],[-0.174,0.011],[-0.168,0.015],[-0.163,0.021],[-0.157,0.029],[-0.151,0.039],[-0.145,0.051],[-0.14,0.068],[-0.134,0.089],[-0.128,0.116],[-0.122,0.149],[-0.117,0.191],[-0.111,0.242],[-0.105,0.304],[-0.099,0.379],[-0.094,0.469],[-0.088,0.575],[-0.082,0.699],[-0.076,0.843],[-0.071,1.009],[-0.065,1.197],[-0.059,1.408],[-0.053,1.642],[-0.048,1.9],[-0.042,2.18],[-0.036,2.481],[-0.03,2.799],[-0.025,3.132],[-0.019,3.476],[-0.013,3.826],[-0.008,4.175],[-0.002,4.519],[0.004,4.851],[0.01,5.163],[0.016,5.451],[0.021,5.706],[0.027,5.924],[0.033,6.099],[0.039,6.228],[0.044,6.306],[0.05,6.332],[0.056,6.306],[0.061,6.228],[0.067,6.099],[0.073,5.924],[0.079,5.706],[0.085,5.451],[0.09,5.163],[0.096,4.851],[0.102,4.519],[0.107,4.175],[0.113,3.826],[0.119,3.476],[0.125,3.132],[0.131,2.799],[0.136,2.481],[0.142,2.18],[0.148,1.9],[0.154,1.642],[0.159,1.408],[0.165,1.197],[0.171,1.009],[0.176,0.843],[0.182,0.699],[0.188,0.575],[0.194,0.469],[0.2,0.379],[0.205,0.304],[0.211,0.242],[0.217,0.191],[0.222,0.149],[0.228,0.116],[0.234,0.089],[0.24,0.068],[0.245,0.051],[0.251,0.039],[0.257,0.029],[0.263,0.021],[0.269,0.015],[0.274,0.011],[0.28,0.008]],:m],[:at,0.05,:a,nil],[:text,0.14,3.0,["Standard error range","Standard error"],:m,:start]],:ticks=>[[-0.013,["-0.01", "-0.01"]],[0.05,["Measured: 0.05", "0.05"]],[0.113,["0.11", "0.11"]]]), [["Sharpe Ratio: 0.05", "Sharpe: 0.05"],:a], [["Days: 252", "Days: 252"],:o])
  end

  DRAWINGS["performance/minimum-track-record-length"] = lambda do |d|
    d.given(d.plot(["Lowest plausible Sharpe Ratio", "Lowest plausible ratio"], [60, 600], [-0.13, 0.075], [[:line, ->(v) { 0.1 - 1.645 * Math.sqrt(1.005 / (v - 1)) }, :a], [:line, [[60, 0], [600, 0]], :o], [:line, [[273, -0.13], [273, 0]], :m, true], [:dot, 273, 0, :m, ["273 returns: above zero", "273 returns"], :downright], [:text, 595, 0.052, ["Measured ratio: 0.1", "Ratio: 0.1"], :a, :end], [:text, 70, 0.012, ["Benchmark ratio: 0", "Benchmark ratio: 0"], :o, :start], [:text,590,-0.05,["Lower confidence limit", "Lower confidence limit"],:a,:end]], :ticks => [[100, "100"], [273, "273"], [400, "400"], [600, "600"]], :xname => [nil, "Returns"], :high => d.s(210, 200)), ["To be 95% sure: 1.645 standard errors", :v], ["Skewness of the returns: 0", :g], [["Kurtosis of the returns: 3, as in a normal distribution", "Kurtosis of the returns: 3"], :y])
  end

  DRAWINGS["performance/sortino-ratio"] = lambda do |d|
    d.given(d.signed(["Excess return of eight years", "Excess return of eight years"], [10, -20, 22, 8, 18, -20, 14, 16], [:b, :o, :b, :b, :b, :o, :b, :b], :unit => "%", :levels => [[6, :a, nil]], :labels => (1..8).map { |y| d.s("Year #{y}", y.to_s) }), ["Average of the eight years: 6%", :a, :dash], ["Downside deviation, from the two losses: 10%", :o, :bar])
  end

  DRAWINGS["performance/kappa-ratio"] = lambda do |d|
    d.rows(2.95, [["Average return: 15.5 over twelve months", "Average return"], :a, [[1.29, :a]], 2.95], [["Cube root of the average cubed loss: 308 over twelve", "Root of the average cubed loss"], :o, [[2.95, :o]]])
  end

  DRAWINGS["performance/omega-ratio"] = lambda do |d|
    below = ->(v) { TWELVE.count { |r| r <= v } / 12.0 * 100 }
    edges = [-7, *TWELVE, 9].uniq
    steps = edges.each_cons(2).flat_map { |a, b| [[a, below.(a)], [b, below.(a)]] }
    left = steps.select { |x, _| x <= 1 }
    right = [[1, below.(1)]] + steps.drop(left.size)
    d.given(d.plot(["Share", "Share"], [-7, 9], [0, 112], [[:fill, left + [[1, 0], [-7, 0]], :o], [:fill, right + [[9, 100], [1, 100]], :a], [:line, steps, :t], [:line, [[1, 0], [1, 100]], :v, true], [:text, 1, 104, ["Threshold: 1%", "Threshold: 1%"], :v, :mid], [:text, -1.5, 8, ["Losses: 18.5", "Losses: 18.5"], :o, :mid], [:text, 3.2, 84, ["Gains: 22", "Gains: 22"], :a, :mid]], :ticks => [[-6, "-6%"], [-3, "-3%"], [0, "0%"], [3, "3%"], [6, "6%"]], :xname => ["Return of a month", "Return of a month"]), [["Share of the 12 months at or below each return", "Months at or below a return"], :m, :line])
  end

  DRAWINGS["performance/rachev-ratio"] = lambda do |d|
    d.given(d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:o] * 2 + [:n] * 8 + [:a] * 2, :levels => [[7, :a, ["Average of best two: 7", "Best two: 7"], :start], [-5, :o, ["Average of worst two: -5", "Worst two: -5"]]]), [["Ratio: 7 / 5 = 1.4", "7 / 5 = 1.4"], :m])
  end

  DRAWINGS["performance/starr-ratio"] = lambda do |d|
    d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:o] * 2 + [:b] * 10, :levels => [[1.29, :a, ["Average: 1.3", "Average: 1.3"], :start], [-5, :o, ["Average of the worst two: -5", "Average of the worst two: -5"]]])
  end

  DRAWINGS["performance/roy-s-safety-first-ratio"] = lambda do |d|
    curve = d.bell(1.29, 4.23)
    d.given(d.plot(["Returns", "Returns"], [-12, 15], [0, 1.18], [[:under, curve, -12, 2, :o], [:line, curve, :m], [:line, [[1.29, 0], [1.29, 1]], :a], [:line, [[2, 0], [2, 1.1]], :o, true], [:line, [[1.29, 0.6], [5.52, 0.6]], :g], [:text, 6.6, 0.66, ["Deviation: 4.23%", "Deviation:|4.23%"], :g, :start], [:text, 0.9, 1.06, ["Average: 1.29%", "Average: 1.29%"], :a, :end], [:text, 2.4, 1.1, ["Lowest accepted: 2%", "Lowest: 2%"], :o, :start]], :ticks => [[-10, "-10%"], [-5, "-5%"], [0, "0%"], [5, "5%"], [10, "10%"]], :xname => ["Return of a month", "Return of a month"]), [["Months that fall short of 2%", "Months that fall short of 2%"], :o, :bar])
  end

  DRAWINGS["performance/upside-potential-ratio"] = lambda do |d|
    d.given(d.rows(2.46, [["Average gain: 29.5 over twelve months", "Average gain"], :a, [[2.46, :a]]], [["Downside deviation: the root of 62 over twelve", "Downside deviation"], :o, [[2.27, :o]], 2.46]), [["Ratio: 2.46 / 2.27 = 1.08", "2.46 / 2.27 = 1.08"], :m])
  end

  DRAWINGS["performance/risk-return-ratio"] = lambda do |d|
    d.given(d.plot(["Returns of a year", "Returns of a year"], [-50, 70], [0, 1.08], [[:under, d.bell(10, 20), -10, 30, :a], [:line, d.bell(10, 20), :a], [:gap, 10, 0, 1, :a], [:line, [[10, 0.607], [30, 0.607]], :o], [:text, 33, 0.66, ["Standard deviation: 20%", "Deviation: 20%"], :o, :start]], :ticks => [[-50, "-50%"], [-10, "-10%"], [10, ["Mean: 10%", "10%"]], [30, "30%"], [70, "70%"]]), [["Within one standard deviation of the mean: 68% of the years", "Within one standard deviation: 68%"], :a], [["Ratio: 10% / 20% = 0.5", "10% / 20% = 0.5"], :m])
  end

  DRAWINGS["performance/d-ratio"] = lambda do |d|
    d.areas(["Width: number of months, height: points", "Width: months, height: points"], [4, 14, :o, ["Losses: 14", "Losses:|14"], ["4 months", "4 months"], :v], [8, 29.5, :a, ["Gains: 29.5", "Gains: 29.5"], ["8 months", "8 months"], :g])
  end

  DRAWINGS["performance/prospect-ratio"] = lambda do |d|
    d.given(d.signed(nil, [29.5, -14, -31.5, -2, 0, 2.27], [:a, :o, :v, :m, :g, :y], :labels => [["Gains", "Gains"], ["Losses", "Losses"], ["Losses times 2.25", "x 2.25"], ["Net", "Net"], ["Threshold", "Zero"], ["Downside deviation", "Downside"]], :size => d.s(18, 14)), ["Losses count 2.25 times", :v], ["Net: 29.5 - 31.5 = -2, or -0.17 a month", :m], ["Divided by the downside deviation of 2.27: -0.07", :y])
  end

  DRAWINGS["performance/omega-excess-return"] = lambda do |d|
    d.rows(10, [["Return of the fund", "Return of the fund"], :a, [[10, :a, nil, "10%"]]], [["Downside risk of the benchmark", "Benchmark's downside risk"], :v, [[10, :v, nil, "10%"]]], [["Charge for a downside Beta of 1.2", "Charge, Beta 1.2"], :o, [[3.6, :o, nil, "3.6%"]]], [["Omega Excess Return", "Omega Excess Return"], :m, [[6.4, :m, nil, "6.4%"]], 10], :high => d.s(34, 32))
  end

  DRAWINGS["performance/maximum-daily-return"] = lambda do |d|
    d.given(d.signed(["Return on each day of a month (%)", "Return on each day (%)"],[1.0, -2.0, 0.5, 4.0, -1.0, -0.5, 2.0, -3.0, 1.5, 3.0, -1.5, 0.5, 6.0, -2.0, 1.0, -0.5, 3.0, 1.0, -1.0, 2.0],[:n,:n,:n,:a,:n,:n,:a,:n,:n,:a,:n,:n,:a,:n,:n,:n,:a,:n,:n,:n],:labels=>[d.s("Day 1", "1"),"","","","","","","","","10","","","","","","","","","","20"],:show=>false), [["The five highest days, average 3.6%", "Top five: average 3.6%"],:a], [["The other fifteen days", "Other fifteen days"],:n], ["Days counted: 5", :o])
  end

  DRAWINGS["performance/52-week-high-ratio"] = lambda do |d|
    d.plot(["Price over a year", "Price over a year"], [0, 52], [70, 128], [[:line, [[0, 80], [6, 86], [12, 97], [18, 104], [24, 112], [30, 120], [36, 114], [42, 108], [47, 104], [52, 100]], :a], [:level, 120, :o, ["Highest close: 120", "High: 120"], :start], [:dot, 30, 120, :o], [:gap, 52, 101, 119, :o, ["Ratio 0.83", "0.83"], :left], [:dot, 52, 100, :a, ["Last close: 100", "Last: 100"], :down]], :ticks => [[0, ["A year ago", "Year ago"]], [26, "26 weeks"]])
  end

  DRAWINGS["performance/information-discreteness"] = lambda do |d|
    d.share(["Twenty trading days, together +3%", "Twenty days, together +3%"], [1, :o, ["9 days up", "9 up"], "", 9], [1, :a, ["11 days down", "11 down"], "", 11], :tone => :v)
  end

  DRAWINGS["performance/time-series-momentum"] = lambda do |d|
    d.plot(["Excess return added up over the year", "Excess return added up"], [0, 12], [-1, 9.5], [[:fill, [[0, 0]] + [1, 0.5, 2.5, 3, 4.5, 3.5, 5.5, 6, 7, 6.5, 7, 7.5].each_with_index.map { |v, i| [i + 1, v] } + [[12, 0]], :a], [:line, [[0, 0]] + [1, 0.5, 2.5, 3, 4.5, 3.5, 5.5, 6, 7, 6.5, 7, 7.5].each_with_index.map { |v, i| [i + 1, v] }, :a], [:level, 0, :m, nil], [:dot, 12, 7.5, :a, ["Above zero: go long, 7.5%", "Above zero: 7.5%"], :upleft], [:text, 0.3, 7.5, ["Volatility: 20% a year", "Volatility: 20%"], :o, :start]], :ticks => [[0, "Start"], [6, "6 months"], [12, "12 months"]])
  end

  DRAWINGS["performance/residual-momentum"] = lambda do |d|
    d.given(d.signed(["Return that the three factors do not explain, by month (%)", "Return not explained (%)"],[2.0, -1.0, 1.5, 0.5, 2.5, -0.5, 1.0, 3.0, -1.5, 1.0, 1.5, -2.0],[:a,:a,:a,:a,:a,:a,:a,:a,:a,:a,:a,:n],:labels=>[d.s("12 back", "12"),"11","10","9","8","7","6","5","4","3","2",d.s("Last month", "1")]), [["Sum of eleven months: 10%", "Sum: 10%"],:a], [["Their volatility: 1.43%", "Volatility: 1.43%"],:o])
  end

  DRAWINGS["performance/return-seasonality"] = lambda do |d|
    d.given(d.signed(["Return of a stock in January, for each of five years (%)", "Return in January, five years (%)"],[2.0, -6.0, 3.0, 5.0, -1.0],[:a,:a,:a,:a,:n],:labels=>[d.s("5 years ago", "5 ago"),"4","3","2",d.s("Last year", "Last")]), [["First year that counts: 2", "First year: 2"],:o], [["Last year that counts: 5", "Last year: 5"],:v])
  end

  DRAWINGS["performance/off-season-return"] = lambda do |d|
    d.signed(["Average return of each calendar month (%)", "Average of each month (%)"], [1.2, 0.4, -0.6, 1.5, 0.8, -0.2, 1.0, 0.3, 0.9, -0.4, 1.1, 0.6], [:o] * 11 + [:a], :labels => d.s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec], %w[J F M A M J J A S O N D]))
  end

  DRAWINGS["performance/variability-weighted-return-vwr"] = lambda do |d|
    d.given(d.plot(["Value", "Value"], [0, 12], [0.97, 1.24], [[:fill, STEADY + SWING.reverse, :o], [:line, STEADY, :a, true], [:line, SWING, :o], [:text, 4.2, 1.135, ["Standard deviation: 2.3%", "Standard deviation: 2.3%"], :o, :end], [:dot, 12, 1.2, :a, ["Up 20% in a year", "+20%"], :up]], :ticks => [[0, "Start"], [6, "6 months"], [12, "12 months"]]), ["Steady path to the same 20%", :a, :dash], [["Value of the fund, 2.3% standard deviation around the path", "Value of the fund"], :o, :line], ["Swings that would cost the whole return: 20%", :v], ["Power that makes large swings count more: 2", :g])
  end

  DRAWINGS["performance/calmar-ratio"] = lambda do |d|
    d.plot(["Value of the fund", "Value of the fund"], [0, 7], [82, 132], [[:line, [100, 108, 121, 103, 90, 99, 112, 120].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[2, 121], [4, 121]], :o, true], [:gap, 4, 120, 91, :o, ["Largest fall: 26%", "Fall: 26%"], :right], [:dot, 0, 100, :a, "100", :up], [:dot, 2, 121, :o, "121", :up], [:dot, 4, 90, :o, "90", :down], [:dot, 7, 120, :a, ["120: up 20%", "120"], :up]])
  end

  DRAWINGS["performance/sterling-ratio"] = lambda do |d|
    d.rows(33.2, [["Return: 22%", "Return: 22%"], :a, [[22, :a, nil, "22%"]]], [["Average of the deepest falls, plus 10 points", "Falls, plus 10"], :o, [[23.2, :o, nil, ["Falls: 23.2%", "23.2%"]], [10, :v, nil, ["Adjustment: 10%", "10%"]]]])
  end

  DRAWINGS["performance/ulcer-performance-index-upi"] = lambda do |d|
    falls = [0, 0, -5.8, -1.9, 0, -9.4, -5.7, 0].each_with_index.map { |v, i| [i + 1, v] }
    d.given(d.plot(["Falls", "Falls"], [0.8, 8.2], [-11.5, 1.5], [[:fill, falls + [[1, 0]], :o], [:line, falls, :o], [:level, -4.4, :o, ["Ulcer Index: 4.4%", "Ulcer: 4.4%"], :start], [:text, 6, -10.6, ["-9.4%", "-9.4%"], :o]], :zero => true, :ticks => (1..8).map { |i| [i, i.to_s] }, :xname => ["Date", "Date"]), [["Fall below the highest value", "Fall below the highest value"], :o, :bar], [["Return of the fund: 8%", "Return: 8%"], :a], [["Risk free rate: 2%", "Risk free rate: 2%"], :v])
  end

  DRAWINGS["performance/gain-to-pain-ratio"] = lambda do |d|
    d.flow([6, :a, ["Daily gains", "Gains"]], [-4, :o, ["Daily losses", "Losses"]], [nil, :m, ["Net return", "Net"]])
  end

  DRAWINGS["performance/omega-sharpe-ratio"] = lambda do |d|
    d.flow([15.5, :a, ["Returns added up", "Returns"]], [-12, :v, ["Threshold: 1 a month, 12 in all", "Threshold: 12"]], [nil, :m, ["Gain above the threshold: 3.5", "Gain: 3.5"]], [18.5, :o, ["Shortfalls below it", "Shortfalls"], :new])
  end

  DRAWINGS["performance/pain-ratio"] = lambda do |d|
    d.given(d.plot(["Value of the fund and its highest value so far", "Fund and highest value"], [0, 7], [97, 114], [[:fill, [[0, 100], [1, 108], [2.71, 108], [3, 110], [5.75, 110], [6, 111], [7, 111]] + [104, 111, 107, 101, 110, 103, 108].each_with_index.map { |v, i| [7 - i, v] }, :o], [:line, [[0, 100], [1, 108], [2.71, 108], [3, 110], [5.75, 110], [6, 111], [7, 111]], :o, true], [:line, [100, 108, 103, 110, 101, 107, 111, 104].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[0, 100], [7, 101]], :v, true], [:text, 4.3, 107.6, ["Pain", "Pain"], :o], [:text, 6.95, 99, ["Risk free: up 1%", "Risk free: 1%"], :v, :end], [:dot, 7, 104, :a, ["Up 4%", "4%"], :down]]), ["Average depth: 2.7%", :o])
  end

  DRAWINGS["performance/serenity-index"] = lambda do |d|
    d.given(d.plot(["Value of the fund", "Value of the fund"], [0, 7], [80, 132], [[:line, [100, 114, 93, 108, 101, 120, 96, 124].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[1, 114], [2, 93]], :o], [:line, [[5, 120], [6, 96]], :g], [:line, [[0, 100], [7, 104]], :v, true], [:text, 1.6, 108, "-18%", :o, :start], [:text, 5.55, 112, "-20%", :g, :start], [:text, 6.95, 99, ["Risk free: 4%", "4%"], :v, :end], [:text,3.3,128,["Fund value", "Fund"],:a,:start],[:dot, 7, 124, :a, ["Up 24%", "24%"], :upleft]]), ["Risk free rate: 4%", :v, :dash], ["Depth of all falls, the Ulcer Index: 10.6%", :o], ["Weight of the deepest falls, the Pitfall: 1.0", :g], ["(24 - 4) / (10.6 x 1.0) = 1.89", :m])
  end

  DRAWINGS["performance/tracking-error"] = lambda do |d|
    d.plot(["Return of each month (%)", "Return of each month (%)"], [1, 12], [-4.5, 5.5], [[:fill, [2, 0, 1, 2, 0, 1, -1, 2, 0, 1, 2, 0].each_with_index.map { |v, i| [i + 1, v] } + [1, 2, -2, 3, 0, -1, 2, 1, -2, 3, 1, 0].each_with_index.map { |v, i| [i + 1, v] }.reverse, :m], [:line, [1, 2, -2, 3, 0, -1, 2, 1, -2, 3, 1, 0].each_with_index.map { |v, i| [i + 1, v] }, :a], [:line, [2, 0, 1, 2, 0, 1, -1, 2, 0, 1, 2, 0].each_with_index.map { |v, i| [i + 1, v] }, :o], [:text, 1.1, 4.6, ["Benchmark", "Benchmark"], :a, :start], [:text, 11.9, 4.6, ["Fund", "Fund"], :o, :end], [:text, 6.5, -3.8, ["Standard deviation of the difference: 1.85", "Standard deviation: 1.85"], :t]], :ticks => [[1, d.s("Month 1", "1")], [6, "6"], [12, "12"]], :zero => true)
  end

  DRAWINGS["performance/information-ratio"] = lambda do |d|
    d.given(d.pillars([["Fund", "Fund"], :a, [[1.5, :a, nil, "1.5%"]]], [["Benchmark", "Benchmark"], :v, [[1.0, :v, nil, "1%"]]], [["Tracking error", "Tracking"], :o, [[2, :o, nil, "2%"]]]), [["Ratio: (1.5 - 1) / 2 = 0.25", "0.5 / 2 = 0.25"], :m])
  end

  DRAWINGS["performance/upside-capture-ratio"] = lambda do |d|
    d.pillars([["Benchmark", "Benchmark"], :a, [[8, :a, nil, "8%"]]], [["Fund: 10%", "Fund: 10%"], :o, [[8, :o, nil, ["Base: 8%", "8%"]], [2, :o, nil, ["Extra: 2%", "2%"]]]], :line_at => 8, :note => ["10 is 125% of the 8", "125%"], :note_at => 9)
  end

  DRAWINGS["performance/downside-capture-ratio"] = lambda do |d|
    d.signed(["When the benchmark falls", "When the benchmark falls"], [-10, -8], [:a, :o], :labels => [["Benchmark", "Benchmark"], ["Fund: 80% of the fall", "Fund"]], :unit => "%", :size => d.s(18, 15), :high => d.s(150, 140))
  end

  DRAWINGS["performance/win-rate"] = lambda do |d|
    d.share(["Ten trading days", "Ten trading days"], [1, :a, ["6 days ahead of the benchmark", "6 ahead"], "", 6], [1, :n, ["4 days behind it", "4 behind"], "", 4], :tone => :o)
  end

  DRAWINGS["performance/capture-ratios"] = lambda do |d|
    d.given(d.rows(10, [["Benchmark's gain on rising days", "Benchmark"], :a, [[10, :a, nil, "10%"]]], [["Fund's gain on the same days", "Fund"], :o, [[6, :o, nil, "6%"]], 10]), [["Up-capture: 6 / 10 = 0.6", "6 / 10 = 0.6"], :m])
  end

  DRAWINGS["performance/outperformance-probability"] = lambda do |d|
    d.given(d.signed(["Asset minus benchmark in each of ten windows (%)", "Asset minus benchmark (%)"], [2, -1, 3, 1, -2, 4, -1, 2, 1, -3], [:a, :n, :a, :a, :n, :a, :n, :a, :a, :n]), ["Windows ahead of the benchmark: 6", :a], ["Windows: 10", :m])
  end

  DRAWINGS["performance/sharpe-ratio-difference-test"] = lambda do |d|
    d.plot(["Differences that chance alone gives", "Differences by chance"], [-0.65, 0.65], [0, 1.08], [[:under, d.bell(0, 0.15), -0.65, -0.2, :m], [:under, d.bell(0, 0.15), 0.2, 0.65, :m], [:line, d.bell(0, 0.15), :m], [:line, [[0.2, 0], [0.2, 0.75]], :t, true], [:text, 0.23, 0.68, ["Difference: 0.2", "0.2"], :t, :start], [:text, 0.65, 0.4, ["18% is at least this far from zero", "18% beyond this"], :t, :end], [:text, -0.64, 0.95, ["Sharpe Ratio of Fund A: 0.3", "Fund A: 0.3"], :o, :start], [:text, -0.64, 0.79, ["Sharpe Ratio of Fund B: 0.1", "Fund B: 0.1"], :a, :start], [:text, -0.64, 0.63, ["Correlation: 0.5", "Correlation: 0.5"], :v, :start], [:text, -0.64, 0.47, ["Months of data: 46", "Months: 46"], :g, :start]], :ticks => [[-0.5, "-0.5"], [0, "0"], [0.5, "0.5"]])
  end

  DRAWINGS["performance/returns"] = lambda do |d|
    d.flow([100, :m, ["Start", "Start"]], [10, :a, ["Month 1: +10%", "+10%"]], [-5.5, :o, ["Month 2: -5%", "-5%"]], [nil, :m, ["End", "End"]])
  end

  DRAWINGS["performance/excess-return"] = lambda do |d|
    d.flow([10, :o, ["Return", "Return"]], [-4, :a, ["Risk free rate", "Risk free"]], [nil, :m, ["Excess return", "Excess"]])
  end

  DRAWINGS["performance/currency-contribution"] = lambda do |d|
    d.signed(nil, [4.5, 10, -5.5], [:o, :a, :m], :labels => [["In the investor's currency", "Investor's"], ["In its own currency", "Its own"], ["Currency contribution", "Currency"]], :unit => "%", :size => d.s(18, 15))
  end

  DRAWINGS["performance/compound-growth-rate"] = lambda do |d|
    d.given(d.signed(["Value at the end of each year, from 100", "Value at each year end"], [100, 114.9, 132.0, 151.7, 174.3, 200], [:a, :v, :v, :v, :v, :o], :labels => [d.s("Start", "Start"), d.s("Year 1", "1"), d.s("Year 2", "2"), d.s("Year 3", "3"), d.s("Year 4", "4"), d.s("Year 5", "5")]), [["Each year multiplies the value by 1.149", "Times 1.149 a year"], :v])
  end

  DRAWINGS["performance/correlation-matrix"] = lambda do |d|
    d.given(d.heat([["Stock A", :a], ["Stock B", :o], ["Bonds", :m], ["Gold", :m]], [[1.0, 0.94, -0.2, 0.1], [0.94, 1.0, -0.3, 0.2], [-0.2, -0.3, 1.0, 0.4], [0.1, 0.2, 0.4, 1.0]], [0, 1]), [["Move together", "Move together"], :g, :bar], [["Move in opposite directions", "Move oppositely"], :e, :bar], [["Usual move of A: 1.13", "Usual move of A: 1.13"], :a], [["of B: 1.13", "of B: 1.13"], :o])
  end

  DRAWINGS["performance/kelly-criterion"] = lambda do |d|
    grow = ->(f) { 100 * (0.6 * Math.log(1 + f) + 0.4 * Math.log(1 - f)) }
    d.given(d.plot(["Growth", "Growth"], [0, 0.5], [-3.6, 3.0], [[:fill, [[0, 0], *(0..40).map { |i| [i * 0.00973, grow.(i * 0.00973)] }, [0.389, 0]], :g], [:fill, [[0.389, 0], *(0..20).map { |i| v = 0.389 + i * 0.00555; [v, grow.(v)] }, [0.5, 0]], :e], [:line, grow, :t], [:line, [[0.2, 0], [0.2, grow.(0.2)]], :m, true], [:dot, 0.2, grow.(0.2), :m, ["Kelly: 20%", "Kelly: 20%"], :up], [:text, 0.13, 0.55, ["Capital grows", "Grows"], :g, :mid], [:text, 0.415, -2.6, ["Too much:|capital shrinks", "Too much:|shrinks"], :e, :end]], :zero => true, :ticks => [[0, "0%"], [0.1, "10%"], [0.2, "20%"], [0.3, "30%"], [0.4, "40%"], [0.5, "50%"]], :xname => ["Share of capital at risk in each trade", "Capital at risk in each trade"]), [["Win rate: 60%", "Win rate: 60%"], :a], [["A win gains 1 times what a loss costs", "Payoff ratio: 1"], :o])
  end

  DRAWINGS["performance/coskewness"] = lambda do |d|
    d.far_month([["Month 6, stock below its average by 5.5", "Stock: -5.5"], :a], [["Month 6, market below its average by 2.8", "Market: -2.8"], :o], [["Stock volatility: 2.65", "Stock: 2.65"], :v], [["Market volatility: 1.73", "Market: 1.73"], :g], curve: ->(v) { -0.03 + 1.498 * v - 0.295 * v * v })
  end

  DRAWINGS["performance/cokurtosis"] = lambda do |d|
    d.far_month([["Month 6, stock below its average by 5.5", "Stock: -5.5"], :a], [["Month 6, market below its average by 2.8", "Market: -2.8"], :o], [["Stock volatility: 2.65", "Stock: 2.65"], :v], [["Market volatility: 1.73", "Market: 1.73"], :g])
  end

  DRAWINGS["performance/stability-of-returns"] = lambda do |d|
    d.given(d.plot(["Total return since the start, by month (%)", "Total return, by month (%)"],[-0.3, 9.4],[-0.4, 10.0],[[:line,[[0,1.44],[9,8.46]],:m],[:dots,[[0,2],[1,1],[2,3.9],[3,4.9],[4,2.9],[5,5.4],[6,6.9],[7,5.9],[8,7.8],[9,8.8]],:a],[:text,6.2,8.6,["Trend: a straight line", "Trend"],:m,:end]],:ticks=>[[0,["Month 1", "1"]],[4,["Month 5", "5"]],[9,["Month 10", "10"]]], :xname=>["Month", "Month"]), ["Months: 1 to 10", :o])
  end

  DRAWINGS["performance/trailing-returns"] = lambda do |d|
    d.signed(nil, [100, 104.3, 111.3, 108.5], [:o, :p, :p, :a], :labels => [["A year ago: 100", "Year ago"], ["Three months ago", "3 months"], ["A month ago", "1 month"], ["Latest close", "Latest"]], :size => d.s(18, 14))
  end

  DRAWINGS["performance/calendar-returns"] = lambda do |d|
    d.calendar({ "2025" => [1, -2, 3, 2, -1, 4, 0, -3, 2, 1, -1, 2], "2024" => [2, 1, 3, -4, 2, 1, 1, 2, 2, -1, 5, -2], "2023" => [6, -3, 2, 1, 0, 5, 3, -2, -5, -2, 8, 4], "2022" => [-5, -3, 3, -8, 0, -8, 8, -4, -9, 7, 5, -6] })
  end

  DRAWINGS["performance/forecast-cone"] = lambda do |d|
    d.given(d.plot(["Growth of 1 over the next 20 days", "Growth of 1 over 20 days"],[-0.4, 20.8],[0.95, 1.22],[[:line,[[0,1],[1,1.018],[2,1.026],[3,1.031],[4,1.039],[5,1.049],[6,1.057],[7,1.059],[8,1.063],[9,1.073],[10,1.083],[11,1.086],[12,1.086],[13,1.093],[14,1.105],[15,1.112],[16,1.111],[17,1.113],[18,1.124],[19,1.135],[20,1.136]],:n],[:line,[[0,1],[1,1.002],[2,1.003],[3,1.004],[4,1.011],[5,1.015],[6,1.014],[7,1.017],[8,1.026],[9,1.028],[10,1.026],[11,1.033],[12,1.042],[13,1.04],[14,1.039],[15,1.05],[16,1.056],[17,1.052],[18,1.055],[19,1.067],[20,1.069]],:n],[:line,[[0,1],[1,0.994],[2,0.99],[3,0.992],[4,0.996],[5,0.993],[6,0.994],[7,1.001],[8,0.999],[9,0.999],[10,1.008],[11,1.006],[12,1.004],[13,1.015],[14,1.015],[15,1.011],[16,1.021],[17,1.024],[18,1.018],[19,1.028],[20,1.034]],:n],[:line,[[0,1],[1,1.011],[2,1.015],[3,1.024],[4,1.029],[5,1.031],[6,1.042],[7,1.043],[8,1.048],[9,1.058],[10,1.056],[11,1.065],[12,1.072],[13,1.069],[14,1.082],[15,1.084],[16,1.084],[17,1.099],[18,1.095],[19,1.101],[20,1.113]],:n],[:line,[[0,1],[1,1.004],[2,1.008],[3,1.012],[4,1.016],[5,1.02],[6,1.024],[7,1.028],[8,1.032],[9,1.036],[10,1.04],[11,1.044],[12,1.048],[13,1.052],[14,1.056],[15,1.06],[16,1.064],[17,1.068],[18,1.072],[19,1.076],[20,1.08]],:a],[:line,[[0,1],[1,1.026],[2,1.04],[3,1.051],[4,1.061],[5,1.07],[6,1.079],[7,1.087],[8,1.095],[9,1.103],[10,1.111],[11,1.118],[12,1.125],[13,1.133],[14,1.14],[15,1.147],[16,1.153],[17,1.16],[18,1.167],[19,1.173],[20,1.18]],:m,true],[:gap,20,1.08,1.18,:v,nil],[:text,17,1.192,["Upper line: 1.18", "1.18"],:m,:end],[:text,12,0.965,["Simulated paths", "Paths"],:m,:mid]],:ticks=>[[0,["Today", "Today"]],[10,["Day 10", "10"]],[20,["Day 20", "20"]]]), ["Average path, ending at 1.08", :a, :line], [["Upper line, two standard deviations up: 1.18", "Upper line: 1.18"], :m, :dash], ["Usual distance from the average: 0.05", :v], ["Distance: 2 standard deviations", :o])
  end

  DRAWINGS["performance/smoothing-index"] = lambda do |d|
    d.areas(["What a reported month is made of: each share across and up", "Each share across and up"],[60,60,:a,["0.36", "0.36"],["This month: 60%", "60%"],:a],[30,30,:o,["0.09", "0.09"],["A month ago: 30%", "30%"],:o],[16,10,:v,["0.01", "0.01"],["Two months ago: 10%", "Two months ago: 10%"],:v])
  end

  DRAWINGS["performance/return-concentration"] = lambda do |d|
    d.given(d.signed(["Share of each day in the total gain (%)", "Share in the total gain (%)"],[12.5, 12.5, 62.5, 12.5],:a,:labels=>[d.s("Day 1", "1"),"2","3","4"],:levels=>[[25,:n,["Equal shares: 25%", "Equal shares: 25%"],:end]]), [["Days: 4", "Days: 4"],:o])
  end

  DRAWINGS["performance/probability-of-backtest-overfitting-pbo"] = lambda do |d|
    d.given(d.signed(["Rank of the winner in the second part, 100 is the best", "Rank of the winner, 100 = best"],[72.0, 64.0, 31.0, 88.0, 55.0, 42.0, 79.0, 61.0, 18.0, 70.0],[:n,:n,:a,:n,:n,:a,:n,:n,:a,:n],:labels=>[d.s("Split 1", "1"),"2","3","4","5","6","7","8","9","10"],:levels=>[[50,:m,nil]]), [["Middle rank: 50", "Middle: 50"],:m], [["Splits where it ranks below the middle: 3", "Below the middle: 3"],:a], [["Splits in all: 10", "Splits: 10"],:o])
  end

  DRAWINGS["performance/risk-free-rate"] = lambda do |d|
    d.share(["Return of the fund: 10%", "Return: 10%"], [4, :a, ["Treasury bills", "Treasury bills"], "4%"], [6, :o, ["Reward for the risk", "Reward for the risk"], "6%"])
  end

  DRAWINGS["performance/risk-premium"] = lambda do |d|
    d.given(d.pillars([["Market: 8%", "Market: 8%"], :v, [[3, :a, nil, ["Risk-free: 3%", "3%"]], [5, :v, nil, ["Premium: 5%", "5%"]]]], [["Share: 9%", "Share: 9%"], :o, [[3, :a, nil, ["Risk-free: 3%", "3%"]], [6, :o, nil, ["1.2 x 5%: 6%", "6%"]]]], :line_at => 3, :note => ["Beta of 1.2 times the premium", "1.2x"], :note_at => 6), ["Risk free rate: 3%", :a, :bar], ["Premium of the market: 5%", :v, :bar], ["Premium of the share: 1.2 x 5% = 6%", :o, :bar])
  end

  DRAWINGS["performance/annualization"] = lambda do |d|
    d.rows(12, [["Periods in a year: 12 months", "A year: 12 months"], :o, [[12, :o]]], [["Periods measured: 6 months", "Measured: 6 months"], :v, [[6, :v]], 12], [["Gain in months 1 to 6, then in 7 to 12", "Gain in each half"], :a, [[6, :a, nil, "+10"], [6, :a, nil, "+11"]]], :high => d.s(46, 42))
  end

  DRAWINGS["performance/benchmark"] = lambda do |d|
    d.rows(12, [["Return of the fund: 12%", "Fund: 12%"], :o, [[9, :p, nil, ["From the index: 9%", "Index: 9%"]], [3, :o, nil, ["Own choices: 3%", "Own choices: 3%"]]]], [["Return of the index: 9%", "Index"], :a, [[9, :a, nil, "9%"]]])
  end

  DRAWINGS["performance/factor-models"] = lambda do |d|
    d.flow([5, :a, ["Market", "Market"]], [2, :o, ["Size", "Size"]], [0.5, :v, ["Value", "Value"]], [0.5, :g, ["Profitability", "Profit"]], [-0.5, :y, ["Investment", "Invest"]], [1, :e, ["Alpha", "Alpha"]], [-0.5, :m, ["Residual", "Residual"]], [nil, :m, ["Excess return", "Total"]])
  end

  DRAWINGS["performance/beta-fragility"] = lambda do |d|
    d.given(d.plot(["Return of the fund, for each return of the market (%)", "Fund, for each market return"],[-11.5, 11.5],[-17.0, 11.0],[[:line,[[-11,-13.63],[-10.5,-12.808],[-10,-12],[-9.5,-11.207],[-9,-10.43],[-8.5,-9.668],[-8,-8.92],[-7.5,-8.188],[-7,-7.47],[-6.5,-6.768],[-6,-6.08],[-5.5,-5.407],[-5,-4.75],[-4.5,-4.107],[-4,-3.48],[-3.5,-2.868],[-3,-2.27],[-2.5,-1.688],[-2,-1.12],[-1.5,-0.568],[-1,-0.03],[-0.5,0.492],[0,1],[0.5,1.492],[1,1.97],[1.5,2.433],[2,2.88],[2.5,3.312],[3,3.73],[3.5,4.133],[4,4.52],[4.5,4.893],[5,5.25],[5.5,5.593],[6,5.92],[6.5,6.232],[7,6.53],[7.5,6.812],[8,7.08],[8.5,7.332],[9,7.57],[9.5,7.793],[10,8],[10.5,8.192],[11,8.37]],:m],[:line,[[-10,-12],[10,8]],:v,true],[:dot,-10,-12,:a,["Market -10%: fund -12%", "-12%"],:down],[:dot,10,8,:o,["Market +10%: fund 8%", "8%"],:up],[:dot,0,1,:g,["Flat day: 1%", "1%"],:up],[:gap,0,1,-2,:e,nil,:left],[:text,5,-4.5,["Dashed: average of the two ends, -2%", "Dashed: -2%"],:v,:mid]],:ticks=>[[-10,["-10%", "-10%"]],[0,["0%", "0%"]],[10,["10%", "10%"]]], :xname=>["Market return (%)", "Market (%)"]), ["Average of the two ends, half each: -2%", :v, :dash], [["Difference with the flat day: -3%", "Difference: -3%"], :e])
  end

  DRAWINGS["performance/bootstrap-statistics"] = lambda do |d|
    bars = [2, 1, 1, 0, 2, 2, 1, 2, 1, 8, 7, 8, 10, 9, 19, 12, 22, 22, 21, 24, 17, 26, 24, 31, 33, 28, 31, 34, 32, 43, 26, 33, 47, 35, 45, 32, 23, 20, 28, 24, 28, 25, 19, 18, 17, 15, 11, 11, 8, 6, 9, 6, 7, 9, 1, 3, 2, 7, 1, 3, 3, 2, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1].each_with_index.map { |n, i| [:bar, i - 20, n, 0, :n, 0.44] }.reject { |q| q[2].zero? }
    d.given(d.plot(["Returns", "Returns"], [-22, 55], [0, 54], bars + [[:line, [[10, 0], [10, 50]], :t, true], [:text, 11, 50.5, ["Real history: 10%", "Real history: 10%"], :t, :start]], :ticks => [[-20, "-20%"], [0, "0%"], [20, "20%"], [40, "40%"]], :xname => ["Return a year", "Return a year"]), [["Number of histories, 1,000 in total", "Number of histories, 1,000 in total"], :m, :bar], [["Total return over the 36 months: 33%", "Total: 33%"], :a], [["Months in a year: 12", "12 a year"], :o], [["Months of history: 36", "36 months"], :v])
  end

  DRAWINGS["performance/covariance-matrix"] = lambda do |d|
    d.given(d.heat([["Stock A", :a], ["Stock B", :o], ["Bonds", :m]], [[5.5, 3.25, -0.5], [3.25, 2.5, -0.3], [-0.5, -0.3, 0.2]], [0, 1], most: 5.5, plus: "m"), [["Move together", "Move together"], :m, :bar], [["Move in opposite directions", "Move oppositely"], :e, :bar], [["5 days", "5 days"], :y], [["Average of A: 0", "Average of A: 0"], :v], [["Average of B: 0", "Average of B: 0"], :g])
  end

  DRAWINGS["performance/factor-analysis"] = lambda do |d|
    d.rank_named
  end

  DRAWINGS["performance/factor-asset-correlations"] = lambda do |d|
    d.against([2.041, -2.556, 0.418, -0.568, -0.453, -0.216, -2.02, -0.232, -0.865, 3.323, 0.226, -0.353, -0.281, -0.668, -1.055, -0.391, 0.482, -0.239, 0.958, -0.2, 0.024, 1.546, 0.545, -0.505, -0.183, 0.541, 1.935, -0.27, -0.244, 1.002], [1.101, -2.22, 0.864, -0.106, -0.307, 0.23, -3.313, 0.427, -1.268, 1.657, 0.346, 0.138, -0.492, -1.18, -0.828, -0.344, 1.229, 0.258, 0.882, 0.507, -0.104, 0.681, 0.787, -0.055, -0.275, -0.037, 1.686, -1.712, 0.219, 1.097], ["Return of the size factor", "Size factor"], ["Return of the share", "Share"], 3.6, [["A day, 30 in total", "A day, 30 in total"], :m, :dot], [["Line of best fit", "Line of best fit"], :m, :dash])
  end

  DRAWINGS["performance/factor-correlations"] = lambda do |d|
    d.against([-1.5, 1.6, 0.2, 1.1, -1.2, -0.4], [2.1, -1.0, 0.6, -1.8, 1.4, 0.3], ["Return of momentum", "Momentum"], ["Return of value", "Value"], 2.6, [["A month, 6 in total", "A month, 6 in total"], :m, :dot], [["Line of best fit", "Line of best fit"], :m, :dash])
  end

  DRAWINGS["performance/factor-returns"] = lambda do |d|
    d.given(d.signed(["Return of cheap and of expensive stocks in three years (%)", "Cheap and expensive stocks (%)"], [9, 5, 4, nil, 2, 5, -3, nil, 14, 8, 6], %i[a o v n] * 3,
                 labels: ["", "Year 1", "", "", "", "Year 2", "", "", "", "Year 3", ""], under: :m),
            [["Cheap stocks", "Cheap"], :a], [["Expensive stocks", "Expensive"], :o], [["The value factor, their difference", "The factor"], :v])
  end

  DRAWINGS["performance/fama-and-french-portfolios"] = lambda do |d|
    d.given(d.signed(["Return of four portfolios in a year (%)", "Return of four portfolios (%)"],[14.0, 10.0, 7.0, 9.0],[:a,:a,:o,:o],:labels=>[d.s("Small and cheap", "Small"),d.s("Large and cheap", "Large"),d.s("Small and expensive", "Small"),d.s("Large and expensive", "Large")]), [["Value, the average: 12%", "Value: 12%"],:a], [["Growth, the average: 8%", "Growth: 8%"],:o])
  end

  DRAWINGS["performance/grs-test-gibbons-ross-shanken"] = lambda do |d|
    d.given(d.signed(["Return a month that the model does not explain, for ten portfolios (%)", "Unexplained, ten portfolios (%)"],[0.3, -0.1, 0.2, 0.1, -0.2, 0.1, 0.0, 0.2, -0.1, 0.3],:g,:labels=>["1","2","3","4","5","6","7","8","9","10"], :xname=>["Portfolio", "Portfolio"]), [["Months of data: 63", "Months: 63"],:a], [["Portfolios: 10", "Portfolios: 10"],:o], [["Factors in the model: 3", "Factors: 3"],:v], [["Alphas together: 0.25", "Alphas together: 0.25"],:g], [["Squared Sharpe of the factors: 0.1", "Squared Sharpe: 0.1"],:y])
  end

  DRAWINGS["performance/intermediary-beta"] = lambda do |d|
    d.given(d.plot(["Return of a stock, for each change in the leverage of brokers (%)", "Stock, for broker leverage"],[-7.0, 7.0],[-4.8, 4.8],[[:dots,[[-0.935,0.125],[3.13,1.114],[3.632,1.464],[0.825,-1.769],[1.077,1.167],[-1.273,0.916],[-2.377,-0.403],[-2.341,-3.65],[-2.596,-1.481],[2.416,1.315],[-0.146,-0.308],[0.334,1.297],[-1.664,-2.202],[-2.828,-1.86],[-3.125,-0.827],[-2.188,-0.002],[1.558,1.131],[0.048,1.174],[-1.188,0.074],[-0.622,-1.064],[-3.711,-0.491],[3.2,1.345],[-3.163,-2.849],[0.11,0.649],[5.556,4.611],[-6.633,-2.253],[-3.658,-0.731],[-1.882,-0.569],[0.303,-1.867],[-4.459,-1.417],[-0.612,0.036],[-0.074,-2.214],[0.443,-0.165],[-6.21,-3.697],[1.681,1.995],[4.152,2.387]],:n],[:level,0,:n,nil],[:line,[[-6.8,-3.2],[6.8,3.6]],:o],[:text,-6.9,4.2,["Stock return (%)", "Stock (%)"],:m,:start],[:gap,4,2.2,1.4,:v,nil],[:dot,4,1.4,:m,nil,:downright]],:ticks=>[[-5,["-5%", "-5%"]],[0,["0%", "0%"]],[5,["5%", "5%"]]], :xname=>["Change in broker leverage (%)", "Leverage (%)"]), [["Return when leverage stays the same: 0.2", "Start: 0.2"],:a], ["Slope, the Intermediary Beta: 0.5", :o, :line], ["Leverage in the marked quarter: up 4%", :g], ["Residual of that quarter: -0.8", :v])
  end

  DRAWINGS["performance/ledoit-wolf-test"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk, by month (%)", "Return for each risk, a month"],[-0.1, 5.0],[0.0, 1.05],[[:line,[[0,0],[5,1]],:m],[:line,[[0,0],[4.2,1.05]],:n,true],[:dot,4,0.8,:a,["Fund A: 0.8%", "A: 0.8%"],:downright],[:dot,2,0.5,:o,["Fund B: 0.5%", "B: 0.5%"],:upleft]],:ticks=>[[0,["0", "0"]],[2,["Risk of B: 2%", "2%"]],[4,["Risk of A: 4%", "4%"]]], :xname=>["Risk (%)", "Risk (%)"]), [["Average square of A: 16.64", "Square of A: 16.64"],:v], [["Average square of B: 4.25", "Square of B: 4.25"],:g])
  end

  DRAWINGS["performance/liquidity-beta"] = lambda do |d|
    d.signed(["Where the return of a stock in one month comes from (%)", "Sources of one month (%)"],[0.1, 0.8, 1.65, -0.3, 0.1, 0.05],[:g,:a,:o,:v,:y,:n],:labels=>[d.s("Constant", "Constant"),d.s("Liquidity", "Liquidity"),d.s("Market", "Market"),d.s("Size", "Size"),d.s("Value", "Value"),d.s("Residual", "Residual")])
  end

  DRAWINGS["performance/morningstar-risk"] = lambda do |d|
    d.given(d.pillars([["Stable fund", "Stable fund"],:t,[[8.2,:b,nil,["Kept: 8.2%", "8.2%"]],[0.8,:n,nil,["Lost to risk: 0.8%", "Lost: 0.8%"]]]],[["Volatile fund", "Volatile"],:t,[[6.5,:o,nil,["Kept: 6.5%", "6.5%"]],[2.5,:n,nil,["Lost to risk: 2.5%", "Lost: 2.5%"]]]]), ["Both funds earn 9% above cash", :a], ["Volatile fund, after its risk: 6.5%", :o, :bar], ["Penalty for the risk", :n, :bar])
  end

  DRAWINGS["performance/morningstar-risk-adjusted-return-mrar"] = lambda do |d|
    d.given(d.signed(["Return above the risk free rate, by month (%)", "Excess return, by month (%)"],[3.0, -6.0, 5.0, 2.0],:a,:labels=>[d.s("Month 1", "1"),"2","3","4"]), [["A loss counts more than a gain of the same size: 2", "Aversion: 2"],:o], [["Months of history: 4", "Months: 4"],:v])
  end

  DRAWINGS["performance/probabilistic-momentum"] = lambda do |d|
    d.given(d.plot(["Return since the start, against the benchmark (%)", "Against the benchmark (%)"],[-1.0, 61.0],[-7.81, 9.53],[[:fill,[[0,0],[1,-0.974],[2,-1.988],[3,-3.577],[4,-5.466],[5,-5.004],[6,-4.265],[7,-3.296],[8,-2.871],[9,-3.722],[10,-2.419],[11,-1.313],[12,-1.435],[13,-1.902],[14,-2.981],[15,-1.187],[16,-1.769],[17,-2.025],[18,-2.2],[19,-3.359],[20,-3.517],[21,-2.559],[22,-4.425],[23,-5.205],[24,-4.658],[25,-5.441],[26,-5.6],[27,-6.653],[28,-6.417],[29,-6.423],[30,-5.026],[31,-4.673],[32,-4.285],[33,-4.102],[34,-3.817],[35,-3.903],[36,-3.915],[37,-2.386],[38,-1.644],[39,-2.397],[40,-2.02],[41,-0.273],[42,0.72],[43,1.486],[44,2.308],[45,2.248],[46,2.597],[47,2.786],[48,2.984],[49,2.965],[50,4],[51,3.701],[52,4.442],[53,3.175],[54,4.185],[55,4.278],[56,5.167],[57,6.461],[58,6.894],[59,7.793],[60,7.674],[60,2.274],[59,3.387],[58,2.678],[57,3.056],[56,2.546],[55,2.057],[54,1.925],[53,0.91],[52,2.133],[51,1.536],[50,1.425],[49,1.023],[48,0.544],[47,0.27],[46,0.618],[45,0.171],[44,0.937],[43,0.349],[42,0.497],[41,0.177],[40,-0.715],[39,-0.552],[38,0.189],[37,-0.486],[36,-1.598],[35,-1.384],[34,-1.303],[33,-1.687],[32,-1.52],[31,-1.157],[30,-0.74],[29,-2.148],[28,-1.96],[27,-1.867],[26,-1.49],[25,-1.736],[24,-2.101],[23,-2.528],[22,-1.902],[21,-1.615],[20,-2.062],[19,-1.99],[18,-0.9],[17,-1.146],[16,-1.372],[15,-1.072],[14,-2.063],[13,-1.909],[12,-2.436],[11,-1.525],[10,-1.36],[9,-2.279],[8,-1.927],[7,-3.22],[6,-3.102],[5,-3.725],[4,-3.63],[3,-2.191],[2,-1.277],[1,-0.407],[0,0]],:b],[:line,[[0,0],[1,-0.407],[2,-1.277],[3,-2.191],[4,-3.63],[5,-3.725],[6,-3.102],[7,-3.22],[8,-1.927],[9,-2.279],[10,-1.36],[11,-1.525],[12,-2.436],[13,-1.909],[14,-2.063],[15,-1.072],[16,-1.372],[17,-1.146],[18,-0.9],[19,-1.99],[20,-2.062],[21,-1.615],[22,-1.902],[23,-2.528],[24,-2.101],[25,-1.736],[26,-1.49],[27,-1.867],[28,-1.96],[29,-2.148],[30,-0.74],[31,-1.157],[32,-1.52],[33,-1.687],[34,-1.303],[35,-1.384],[36,-1.598],[37,-0.486],[38,0.189],[39,-0.552],[40,-0.715],[41,0.177],[42,0.497],[43,0.349],[44,0.937],[45,0.171],[46,0.618],[47,0.27],[48,0.544],[49,1.023],[50,1.425],[51,1.536],[52,2.133],[53,0.91],[54,1.925],[55,2.057],[56,2.546],[57,3.056],[58,2.678],[59,3.387],[60,2.274]],:n,true],[:line,[[0,0],[1,-0.974],[2,-1.988],[3,-3.577],[4,-5.466],[5,-5.004],[6,-4.265],[7,-3.296],[8,-2.871],[9,-3.722],[10,-2.419],[11,-1.313],[12,-1.435],[13,-1.902],[14,-2.981],[15,-1.187],[16,-1.769],[17,-2.025],[18,-2.2],[19,-3.359],[20,-3.517],[21,-2.559],[22,-4.425],[23,-5.205],[24,-4.658],[25,-5.441],[26,-5.6],[27,-6.653],[28,-6.417],[29,-6.423],[30,-5.026],[31,-4.673],[32,-4.285],[33,-4.102],[34,-3.817],[35,-3.903],[36,-3.915],[37,-2.386],[38,-1.644],[39,-2.397],[40,-2.02],[41,-0.273],[42,0.72],[43,1.486],[44,2.308],[45,2.248],[46,2.597],[47,2.786],[48,2.984],[49,2.965],[50,4],[51,3.701],[52,4.442],[53,3.175],[54,4.185],[55,4.278],[56,5.167],[57,6.461],[58,6.894],[59,7.793],[60,7.674]],:m],[:text,57,8.9,["Share","Share"],:m,:mid],[:text,54,-2.6,["Benchmark, dashed","Benchmark"],:m,:mid]],:ticks=>[[0,["Start", "Start"]],[30,["30", "30"]],[60,["Day 61", "61"]]]), [["Lead over its swings: 0.15 a day", "Lead: 0.15 a day"],:a], [["Days: 61", "Days: 61"],:o])
  end

  DRAWINGS["performance/return-statistics"] = lambda do |d|
    d.given(d.signed(["Result of each of 20 trades (%)", "Result of 20 trades (%)"],[2.0, -1.0, 5.0, 3.0, -3.0, 1.0, 4.0, -2.0, -1.5, 3.0, 2.0, -2.5, 6.0, -1.0, 2.0, -3.0, 3.0, -2.0, 2.0, -2.0],[:o,:v,:o,:o,:v,:o,:o,:v,:v,:o,:o,:v,:o,:v,:o,:v,:o,:v,:o,:v],:labels=>["1","","","","","","","","","10","","","","","","","","","","20"],:levels=>[[3,:o,["Average win: 3%", "Average win: 3%"]],[-2,:v,["Average loss: -2%", "Average loss: -2%"]]],:show=>false), [["Win rate: 0.55", "Win rate: 0.55"],:a], [["Average win: 3%", "Average win: 3%"],:o], [["Average loss: -2%", "Average loss: -2%"],:v])
  end

  DRAWINGS["performance/risk-measure-ratio"] = lambda do |d|
    d.plot(["How often each daily return occurs", "How often each return occurs"],[-4.0, 4.2],[0.0, 0.37],[[:fill,[[-4,0],[-4,0.002],[-3.949,0.002],[-3.897,0.002],[-3.846,0.002],[-3.795,0.003],[-3.744,0.003],[-3.692,0.004],[-3.641,0.004],[-3.59,0.005],[-3.538,0.005],[-3.487,0.006],[-3.436,0.007],[-3.385,0.007],[-3.333,0.008],[-3.282,0.009],[-3.231,0.01],[-3.179,0.011],[-3.128,0.013],[-3.077,0.014],[-3.026,0.015],[-2.974,0.017],[-2.923,0.019],[-2.872,0.021],[-2.821,0.023],[-2.769,0.025],[-2.718,0.027],[-2.667,0.03],[-2.615,0.033],[-2.564,0.036],[-2.513,0.039],[-2.462,0.042],[-2.41,0.046],[-2.359,0.05],[-2.308,0.054],[-2.256,0.058],[-2.205,0.063],[-2.154,0.067],[-2.103,0.072],[-2.051,0.078],[-2,0.083],[-2,0]],:p],[:line,[[-4,0.002],[-3.897,0.002],[-3.795,0.003],[-3.692,0.004],[-3.59,0.005],[-3.487,0.006],[-3.385,0.007],[-3.283,0.009],[-3.18,0.011],[-3.078,0.014],[-2.975,0.017],[-2.873,0.021],[-2.77,0.025],[-2.667,0.03],[-2.565,0.036],[-2.463,0.042],[-2.36,0.05],[-2.258,0.058],[-2.155,0.067],[-2.053,0.078],[-1.95,0.089],[-1.848,0.101],[-1.745,0.114],[-1.643,0.128],[-1.54,0.142],[-1.438,0.157],[-1.335,0.173],[-1.233,0.189],[-1.13,0.204],[-1.028,0.22],[-0.925,0.235],[-0.823,0.25],[-0.72,0.264],[-0.618,0.277],[-0.515,0.288],[-0.413,0.298],[-0.31,0.306],[-0.208,0.312],[-0.105,0.317],[-0.003,0.319],[0.1,0.319],[0.202,0.317],[0.305,0.313],[0.407,0.306],[0.51,0.298],[0.612,0.288],[0.715,0.277],[0.817,0.264],[0.92,0.251],[1.022,0.236],[1.125,0.22],[1.228,0.205],[1.33,0.189],[1.433,0.173],[1.535,0.158],[1.637,0.142],[1.74,0.128],[1.842,0.114],[1.945,0.101],[2.047,0.089],[2.15,0.078],[2.252,0.068],[2.355,0.058],[2.457,0.05],[2.56,0.043],[2.662,0.036],[2.765,0.03],[2.867,0.025],[2.97,0.021],[3.072,0.017],[3.175,0.014],[3.277,0.011],[3.38,0.009],[3.482,0.007],[3.585,0.006],[3.687,0.005],[3.79,0.004],[3.892,0.003],[3.995,0.002],[4.098,0.002],[4.2,0.001]],:m],[:line,[[0.05,0],[0.05,0.319]],:a],[:text,0.2,0.05,["Average: 0.05%", "0.05%"],:a,:start],[:text,-2.2,0.1,["Value at Risk: 2%", "VaR: 2%"],:o,:end]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]])
  end

  DRAWINGS["performance/strategy-risk"] = lambda do |d|
    d.given(d.plot(["Share of winning bets in a year of 250 bets", "Winning bets in a year"],[0.44, 0.68],[0.0, 14.5],[[:fill,[[0.44,0],[0.44,0.009],[0.442,0.011],[0.444,0.014],[0.446,0.018],[0.448,0.022],[0.45,0.028],[0.452,0.035],[0.454,0.044],[0.456,0.055],[0.458,0.068],[0.461,0.084],[0.463,0.103],[0.465,0.126],[0.467,0.153],[0.469,0.185],[0.471,0.224],[0.473,0.269],[0.475,0.322],[0.477,0.383],[0.479,0.455],[0.481,0.537],[0.483,0.632],[0.485,0.74],[0.487,0.862],[0.489,1.001],[0.491,1.158],[0.493,1.333],[0.495,1.528],[0.497,1.744],[0.499,1.983],[0.502,2.244],[0.504,2.529],[0.506,2.838],[0.508,3.171],[0.51,3.529],[0.512,3.909],[0.514,4.313],[0.516,4.737],[0.518,5.182],[0.52,5.643],[0.52,0]],:e],[:line,[[0.44,0.009],[0.443,0.012],[0.446,0.017],[0.449,0.025],[0.452,0.034],[0.455,0.047],[0.458,0.065],[0.461,0.088],[0.464,0.118],[0.467,0.158],[0.47,0.209],[0.473,0.273],[0.476,0.354],[0.479,0.456],[0.482,0.58],[0.485,0.732],[0.488,0.916],[0.491,1.135],[0.494,1.394],[0.497,1.697],[0.5,2.046],[0.503,2.445],[0.506,2.895],[0.509,3.396],[0.512,3.949],[0.515,4.549],[0.518,5.193],[0.521,5.874],[0.524,6.585],[0.527,7.314],[0.53,8.05],[0.533,8.779],[0.536,9.488],[0.539,10.16],[0.542,10.781],[0.545,11.337],[0.548,11.812],[0.551,12.196],[0.554,12.478],[0.557,12.65],[0.56,12.707],[0.563,12.65],[0.566,12.478],[0.569,12.196],[0.572,11.812],[0.575,11.337],[0.578,10.781],[0.581,10.16],[0.584,9.488],[0.587,8.779],[0.59,8.05],[0.593,7.314],[0.596,6.585],[0.599,5.874],[0.602,5.193],[0.605,4.549],[0.608,3.949],[0.611,3.396],[0.614,2.895],[0.617,2.445],[0.62,2.046],[0.623,1.697],[0.626,1.394],[0.629,1.135],[0.632,0.916],[0.635,0.732],[0.638,0.58],[0.641,0.456],[0.644,0.354],[0.647,0.273],[0.65,0.209],[0.653,0.158],[0.656,0.118],[0.659,0.088],[0.662,0.065],[0.665,0.047],[0.668,0.034],[0.671,0.025],[0.674,0.017],[0.677,0.012],[0.68,0.009]],:m],[:text,0.5,6.5,["Falls short of 52%: 10%", "Short: 10%"],:e,:end]],:ticks=>[[0.52,["Target 52%", "52%"]],[0.56,["Expected 56%", "56%"]],[0.65,["65%", "65%"]]], :xname=>["Win rate of the bets", "Win rate"]), [["Target: 52% to win", "Target: 52%"],:a], [["Expected win rate: 56%", "Expected: 56%"],:o], [["Bets in a year: 250", "Bets: 250"],:v])
  end

  DRAWINGS["performance/sharpe-ratio"] = lambda do |d|
    d.given(d.plot(["Return", "Return"], [0, 18], [-0.9, 9.6], [[:line, [[0, 0], [9, 9]], :n, true], [:line, [[0, 0], [18, 9]], :m], [:line, [[0, 0], [12, 0]], :o], [:gap, 12, 0, 6, :v, ["Return: 6%", "6%"], :right], [:text, 11.7, 0.45, ["Volatility: 12%", "Volatility: 12%"], :o, :end], [:dot, 6, 6, :n, ["Second fund: Sharpe Ratio of 1", "Second|fund: 1"], :upleft], [:dot, 12, 6, :m, ["Fund: Sharpe Ratio of 0.5", "Fund: 0.5"], :upleft]], :ticks => [[0, "0%"], [6, "6%"], [12, "12%"], [18, "18%"]], :xname => ["Volatility", "Volatility"]))
  end

  # the prices that follow from normal log returns, above those log returns
  DRAWINGS["performance/log-normal-distribution-and-log-returns"] = lambda do |d|
    bell = ->(x) { Math.exp(-(x / 0.5)**2 / 2) }
    price = ->(p) { p <= 1 ? 0.0 : Math.exp(-(Math.log(p / 100.0) / 0.5)**2 / 2) * 100 / p }
    marks = lambda do |points, curve, labels|
      points.each_with_index.flat_map { |x, i| [[:line, [[x, 0], [x, curve.(x)]], i == 2 ? :a : i == 1 ? :o : :m], [:dot, x, curve.(x), i == 2 ? :a : i == 1 ? :o : :m, labels[i], %i[left up upright][i]]] }
    end
    y = d.plot(["Price, log-normal: 50 and 200 are not equally far from 100", "Price: 50 and 200 are not equally far"], [0, 380], [0, 1.45],
               [[:text, 380, 1.3, ["Price: log-normal", "Price: log-normal"], :m, :end], [:under, price, 1, 380, :n], [:line, price, :m], *marks.([50, 100, 200], price, %w[50 100 200])], :high => d.s(130, 120),
               :ticks => [[0, "0"], [100, "100"], [200, "200"], [300, "300"]])
    y = d.panel(y + 8) do
      d.plot(["Log return, normal: both are 69.3% away", "Log return: both are 69.3% away"], [-1.7, 1.7], [0, 1.3],
             [[:text, 1.7, 1.15, ["Log return: normal", "Log return:|normal"], :m, :end], [:under, bell, -1.7, 1.7, :n], [:line, bell, :m], *marks.([-0.693, 0, 0.693], bell, ["-69.3%", "0%", "+69.3%"])], :high => d.s(116, 108))
    end
    d.given(y, ["Price before: 100", :o, :dot], ["Price doubled to 200", :a, :dot], ["Price halved to 50", :m, :dot])
  end

  # the error on known and on new data for models that get more flexible
  DRAWINGS["performance/overfitting"] = lambda do |d|
    known = ->(x) { 10 * Math.exp(-0.16094 * x) }
    fresh = ->(x) { known.(x) + 5 * (x / 10.0)**3 }
    d.given(d.plot(["Error of the model (%)", "Error (%)"], [0, 11.4], [0, 11],
                   [[:line, (0..50).map { |i| [i / 5.0, known.(i / 5.0)] }, :a], [:line, (0..50).map { |i| [i / 5.0, fresh.(i / 5.0)] }, :v], [:gap, 10, 2, 7, :o, ["Gap: 5%", "5%"], :left],
                    [:dot, 10, 2, :a, "2%", :right], [:dot, 10, 7, :v, "7%", :right], [:dot, 6.25, fresh.(6.25), :g, ["Best model", "Best model"], :up]],
                   :ticks => [[0.02, ["Simple model", "Simple"]], [10, ["Flexible model", "Flexible"]]], :high => d.s(220, 200)),
            ["Error on new data", :v, :line], ["Error on known data", :a, :line], ["Overfitting gap", :o, :line])
  end

  # the average of every sample that can be drawn from five returns
  DRAWINGS["performance/bootstrapping"] = lambda do |d|
    counts = { 0 => 1 }
    5.times { counts = counts.each_with_object(Hash.new(0)) { |(sum, n), h| [2, -1, 3, 1, 0].each { |v| h[sum + v] += n } } }
    total = counts.values.sum.to_f
    bars = counts.sort.map { |sum, n| [:bar, sum / 5.0, 0, n / total * 100, sum == 6 ? :a : sum.between?(0, 10) ? :g : :n, 0.085] }
    d.given(d.plot(["Share of the new samples with each average", "Share of the new samples"], [-1.2, 3.2], [0, 15.5],
                   [*bars, [:line, [[1.2, counts[6] / total * 100], [1.2, 13.6]], :a], [:text, 1.25, 14.2, ["The sample 3, 3, -1, 0, 1: average 1.2%", "3, 3, -1, 0, 1: 1.2%"], :a, :start]],
                   :ticks => [[-1, "-1%"], [0, "0%"], [1, "1%"], [2, "2%"], [3, "3%"]], :high => d.s(210, 190)),
            ["Original returns: 2, -1, 3, 1 and 0, average 1%", :t], ["92% of the samples: 0% to 2%", :g])
  end

  # a month of a stock: what the market explains and what is left
  DRAWINGS["performance/systematic-and-idiosyncratic-risk"] = lambda do |d|
    d.given(d.plot(["Monthly return of the stock against the market (%)", "Stock against the market (%)"], [-6, 6.6], [-10, 11],
                   [[:dot, -3.0, -2.0, :n], [:dot, -3.9, -3.5, :n], [:dot, 3.0, 4.0, :n], [:dot, -2.5, -0.6, :n], [:dot, -3.7, -3.3, :n], [:dot, 3.7, 5.7, :n], [:dot, -3.4, -7.4, :n], [:dot, -2.1, -4.8, :n], [:dot, 4.0, 2.5, :n], [:dot, 1.9, 3.7, :n], [:dot, 0.1, 1.1, :n], [:dot, -4.6, -3.5, :n], [:dot, -2.2, -4.5, :n], [:dot, 3.9, 2.9, :n], [:dot, 0.1, -2.2, :n], [:dot, -0.8, 0.4, :n], [:dot, -3.8, -5.8, :n], [:dot, -5.1, -2.7, :n], [:dot, -5.1, -7.3, :n], [:dot, 0.4, -0.7, :n], [:dot, -0.3, -4.1, :n], [:dot, -3.4, 1.7, :n], [:dot, -1.0, -0.4, :n], [:dot, -2.5, -0.3, :n], [:dot, -1.6, -2.0, :n], [:dot, 0.7, -0.9, :n], [:dot, -3.0, -3.2, :n], [:dot, 3.0, 2.5, :n], [:dot, -1.9, -3.3, :n], [:dot, -3.6, -4.9, :n], [:dot, 2.2, 2.8, :n], [:dot, -5.4, -7.7, :n],
                    [:line, [[-6, -7.2], [6.6, 7.92]], :a], [:gap, 5, 6, 8, :o, ["Idiosyncratic: 2%", "Idiosyncratic: 2%"], :left], [:dot, 5, 6, :a], [:dot, 5, 8, :v, ["This month: 8%", "8%"], :up]],
                   :ticks => [[-5, "-5%"], [0, "0%"], [5, "5%"]], :xname => ["Return of the market", "Return of the market"], :zero => true, :high => d.s(230, 210)),
            ["Systematic: 1.2 times the market", :a, :line], ["Idiosyncratic: the distance to the line", :o, :line], ["Market this month: 5%", :g])
  end
end
