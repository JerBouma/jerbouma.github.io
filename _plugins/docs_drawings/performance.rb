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
    u = d.s(5.4, 4.6)
    x, y = d.s(300, 66), 30 * u + 14
    d.shape([[x, y], [x + 40 * u, y], [x + 40 * u, y - 30 * u]], "f-m")
    d.line(x, y, x + 40 * u, y, "p-a")
    d.line(x + 40 * u, y, x + 40 * u, y - 30 * u, "p-o")
    d.line(x, y, x + 40 * u, y - 30 * u, "p-t")
    d.shape([[x + 40 * u - 14, y], [x + 40 * u - 14, y - 14], [x + 40 * u, y - 14]], "f-none")
    d.t(x + 20 * u, y + 24, ["Specific risk: 40%", "Specific: 40%"], "a-t", :mid)
    d.t(x + 40 * u + d.s(16, -10), y - 14 * u, d.big? ? "Systematic risk: 30%" : "30%", "o-t", d.big? ? :start : :end)
    d.t(x + 40 * u, 8, "Systematic", "o-t", :end) unless d.big?
    d.t(x + 18 * u, y - 17 * u, ["Total risk: 50%", "Total: 50%"], "t", :end)
    y + 32
  end

  DRAWINGS["performance/blume-adjusted-beta"] = lambda do |d|
    d.ruler(["Beta", "Beta"], 0.9, 1.6, [[1.0, :m, ["Market: 1", "Market: 1"], :down], [1.335, :a, ["Blume: 1.335", "Blume: 1.335"], :down], [1.5, :o, ["Measured: 1.5", "Measured: 1.5"]]], :spans => [[1.0, 1.335, :b, nil], [1.335, 1.5, :p, nil]])
  end

  DRAWINGS["performance/vasicek-beta"] = lambda do |d|
    d.areas(["The width is the weight, the height the Beta", "Width: weight, height: Beta"], [0.25, 1.5, :o, ["Measured: 1.5", "1.5"], ["Variance of the betas: 0.25", "Betas: 0.25"], :v], [0.75, 1.0, :a, ["Average: 1.0", "Average: 1.0"], ["Variance of the estimate: 0.75", "Estimate: 0.75"], :g])
  end

  DRAWINGS["performance/dimson-beta"] = lambda do |d|
    d.flow([0.3, :b, ["The day before", "Before"]], [0.6, :a, ["The same day", "Same day"]], [0.3, :b, ["The day after", "After"]], [nil, :o, ["Dimson Beta", "Dimson"]])
  end

  DRAWINGS["performance/scholes-williams-beta"] = lambda do |d|
    d.rows(1.2, [["Slopes on the market: 1.2", "Slopes: 1.2"], :t, [[0.3, :a, nil, ["Day before: 0.3", "0.3"]], [0.6, :o, nil, ["Same day: 0.6", "0.6"]], [0.3, :v, nil, ["Day after: 0.3", "0.3"]]]], [["Divided by 1 and twice the autocorrelation of 0.1", "Divided by 1 and twice 0.1"], :g, [[1.0, :n, nil, "1"], [0.1, :g, nil, "0.1", 2]]])
  end

  DRAWINGS["performance/upside-beta"] = lambda do |d|
    d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-3, 3.4], [-4, 4.4], [[:line, [[0.5, 0.74], [3.0, 3.68]], :o], [:dots, [[-1.5, -2.25], [-2.5, -2.85], [-0.5, -0.35], [-1.0, -1.1]], :b], [:dots, [[2.0, 2.8], [1.0, 1.4], [3.0, 3.7], [0.5, 0.65], [1.5, 1.85], [2.5, 2.85]], :o], [:text, 1.7, 3.1, ["Slope: 1.2", "Slope: 1.2"], :o, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/downside-beta"] = lambda do |d|
    d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-3, 3.4], [-4, 4.4], [[:fill, [[-3, -4], [0, -4], [0, 4.4], [-3, 4.4]], :m], [:line, [[-2.5, -3.06], [-0.5, -0.53]], :o], [:dots, [[-1.5, -2.25], [-2.5, -2.85], [-0.5, -0.35], [-1.0, -1.1]], :o], [:dots, [[2.0, 2.8], [1.0, 1.4], [3.0, 3.7], [0.5, 0.65], [1.5, 1.85], [2.5, 2.85]], :b], [:text, -1.9, -1.3, ["Slope: 1.3", "Slope: 1.3"], :o, :end], [:text, -1.5, 3.2, ["Market falls", "Market falls"], :m]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/fama-beta"] = lambda do |d|
    d.pillars([["Market", "Market"], :a, [[20, :a, nil, "20%"]]], [["Share: 30%", "Share: 30%"], :o, [[20, :o, nil, "20%"], [10, :o, nil, "10%"]]], :line_at => 20, :note => ["1.5 times the market", "1.5x"], :note_at => 25)
  end

  DRAWINGS["performance/capital-asset-pricing-model-capm"] = lambda do |d|
    d.plot(["Expected return", "Expected return"], [0, 2], [0, 17], [[:line, [[0, 4], [2, 16]], :m], [:dot, 0, 4, :a, ["Risk free rate: 4%", "Risk free: 4%"], :downright], [:dot, 1, 10, :v, ["Market: 10%", "Market: 10%"], :upleft], [:at, 1.2, :o, ["Beta: 1.2", "Beta: 1.2"]], [:dot, 1.2, 11.2, :m, ["Stock: 11.2%", "Stock: 11.2%"], :downright]], :ticks => [[0, "0"], [0.5, "0.5"], [2, ["Beta of 2", "2"]]])
  end

  DRAWINGS["performance/fama-and-french-model-ff"] = lambda do |d|
    d.terms(["What each part adds to the excess return (%)", "What each part adds (%)"], [0.5, :e, ["Intercept", "Intercept"]], [5, :a, ["Market", "Market"]], [0.8, :o, ["Size", "Size"]], [0.2, :v, ["Value", "Value"]], [0.3, :g, ["Profitability", "Profit"]], [-0.2, :y, ["Investment", "Investment"]], [-0.1, :m, ["Residual", "Residual"]], [6.5, :m, ["Excess return", "Together"]])
  end

  DRAWINGS["performance/q5-model"] = lambda do |d|
    d.zoom(["Excess return: 6.3%", "Excess return: 6.3%"], :t, [1.3, :m, nil, "1.3%"], [5, :a, nil, ["Market: 1.0 times 5%", "Market: 5%"]], [[0.6, :o, ["Size", "Size"], "0.6%"], [0.2, :v, ["Investment", "Invest."], "0.2%"], [0.1, :g, ["Profit", "ROE"], "0.1%"], [0.1, :y, ["Growth", "Gr."], "0.1%"], [0.2, :e, ["Intercept", "Alpha"], "0.2%"], [0.1, :m, ["Rest", "Rest"], "0.1%"]])
  end

  DRAWINGS["performance/carhart-four-factor-model"] = lambda do |d|
    d.ranking([[5, :a, ["Market", "Market"]], [0.5, :o, ["Size", "Size"]], [0.4, :v, ["Value", "Value"]], [0.1, :g, ["Momentum", "Momentum"]], [0.2, :e, ["Intercept", "Intercept"]], [0.1, :m, ["Residual", "Residual"]]], ["Excess return: 6.3%", "Excess return: 6.3%"])
  end

  DRAWINGS["performance/alpha"] = lambda do |d|
    d.pillars([["Benchmark", "Benchmark"], :a, [[10, :a, nil, "10%"]]], [["Fund: 14%", "Fund: 14%"], :o, [[10, :b, nil, "10%"], [4, :o, nil, "4%"]]], :line_at => 10, :note => ["Alpha", "Alpha"], :note_at => 12)
  end

  DRAWINGS["performance/active-premium"] = lambda do |d|
    d.plot(["Growth of 100", "Growth of 100"], [0, 5], [90, 182], [[:fill, (0..5).map { |i| [i, 100 * 1.12**i] } + (0..5).map { |i| [5 - i, 100 * 1.09**(5 - i)] }, :o], [:line, ->(v) { 100 * 1.12**v }, :o], [:line, ->(v) { 100 * 1.09**v }, :a], [:text, 5.1, 174, ["Fund: 12% a year", "12%"], :o, :start], [:text, 5.1, 150, ["Benchmark: 9% a year", "9%"], :a, :start]], :ticks => (0..5).map { |i| [i, i.zero? ? "Start" : d.big? ? "Year #{i}" : i.to_s] }, :right => [190, 44])
  end

  DRAWINGS["performance/jensen-alpha"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 2], [0, 16], [[:line, [[0, 2], [2, 14]], :m], [:gap, 1.5, 11.2, 12.8, :t, ["Jensen Alpha: 2%", "Alpha: 2%"], :left], [:dot, 0, 2, :a, ["Risk free rate: 2%", "Risk free: 2%"], :downright], [:dot, 1, 8, :g, ["Benchmark: 8%", "Market: 8%"], :downright], [:dot, 1.5, 11, :m, ["Expected: 11%", "Expected: 11%"], :downright], [:dot, 1.5, 13, :o, ["Fund: 13%", "Fund: 13%"], :up], [:text, 1.5, 1, ["Beta: 1.5", "Beta: 1.5"], :v]], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"], [1.5, "1.5"], [2, ["Beta of 2", "2"]]])
  end

  DRAWINGS["performance/market-timing-model"] = lambda do |d|
    d.plot(["Excess return of the fund (%)", "Excess return of the fund (%)"], [-4, 4], [-3.2, 5.8], [[:line, ->(v) { 0.5 + 0.8 * v }, :a], [:line, ->(v) { 0.5 + 0.8 * v + 0.1 * v * v }, :v], [:at, 2, :o, ["Market: 2%", "2%"]], [:dot, 0, 0.5, :e, ["Alpha: 0.5", "Alpha: 0.5"], :upleft], [:dot, 2, 2.7, :g, ["The month: 2.7", "Month: 2.7"], :upleft], [:text, 2.15, 0.9, ["Straight line: Beta 0.8", "Beta: 0.8"], :a, :start], [:text, -2.2, 0.3, ["Bend: Gamma 0.1", "Gamma: 0.1"], :v, :mid]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/henriksson-merton-model"] = lambda do |d|
    d.plot(["Excess return of the fund (%)", "Excess return of the fund (%)"], [-4, 4], [-2.4, 4.8], [[:line, [[-4, -1.8], [4, 2.2]], :a], [:line, [[0, 0.2], [4, 4.2]], :v], [:at, 2, :o, ["Market: 2%", "2%"]], [:dot, 0, 0.2, :e, ["Alpha: 0.2", "Alpha: 0.2"], :upleft], [:dot, 2, 2.5, :g, ["The month: 2.5", "Month: 2.5"], :upleft], [:text, 2.15, 0.45, ["Beta: 0.5", "Beta: 0.5"], :a, :start], [:text, 3.95, 4.5, ["Up market: 0.5 more", "Up: +0.5"], :v, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/fama-decomposition"] = lambda do |d|
    d.signed(nil, [13, 2, 10, 24, 20, 1.4], [:o, :a, :y, :v, :g, :m], :labels => [["Fund's return", "Fund"], ["Risk free rate", "Free"], ["Market's return", "Market"], ["Fund's risk", "Risk"], ["Market's risk", "M. risk"], ["Selectivity", "Result"]], :unit => "%", :size => d.s(17, 13))
  end

  DRAWINGS["performance/style-analysis"] = lambda do |d|
    d.areas(["Width: weight, height: return", "Width: weight, height: return"], [60, 12, :a, ["60% at 12% = 7.2%", "60% at|12% = 7.2%"], ["Large growth stocks", "Growth stocks"]], [40, 7, :o, ["40% at 7% = 2.8%", "40% at|7% = 2.8%"], ["Bonds", "Bonds"]])
  end

  DRAWINGS["performance/beta-implied-return"] = lambda do |d|
    d.signed(nil, [-4, -9, -7.2, -1.8], [:n, :o, :a, :m], :labels => [["The market", "Market"], ["The stock", "Stock"], ["1.8 times the market", "By Beta"], ["Its own fall", "Its own"]], :unit => "%", :size => d.s(18, 14))
  end

  DRAWINGS["performance/bull-and-bear-beta"] = lambda do |d|
    d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-3, 3], [-4.2, 4], [[:line, [[-3, -3.8], [0, 0]], :o], [:line, [[0, 0], [3, 3.52]], :a], [:line, [[-3, -3], [3, 3]], :m, true], [:dots, [[-2.5, -2.85], [-1.5, -2.25], [-1, -1.1], [-0.5, -0.35]], :o], [:dots, [[0.5, 0.65], [1, 1.4], [1.5, 1.85], [2, 2.8], [2.5, 2.85]], :a], [:text, -1.8, -1, ["Bear Beta: 1.27", "Bear: 1.27"], :o, :end], [:text, 1.6, 3.2, ["Bull Beta: 1.17", "Bull: 1.17"], :a, :end]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/r-squared"] = lambda do |d|
    d.plot(["Return of the fund (%)", "Return of the fund (%)"], [-5, 7], [-6, 9], [[:line, [[-4.6, -5.55], [6.6, 8.22]], :a]] + [[-4, -5], [-2, -2.5], [0, 1], [2, 1.5], [4, 6], [6, 7]].flat_map { |a, b| [[:gap, a, b, 0.106 + 1.229 * a, :o]] } + [[:dots, [[-4, -5], [-2, -2.5], [0, 1], [2, 1.5], [4, 6], [6, 7]], :o], [:text, 0.4, 5.6, ["Explained by the market", "The market"], :a, :end], [:text, 2.3, 0.2, ["Not explained", "Unexplained"], :o, :start]], :xname => ["Return of the market (%)", "Market (%)"])
  end

  DRAWINGS["performance/capital-market-line"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 25], [0, 12.5], [[:line, [[0, 2], [25, 11.375]], :m], [:line, [[0, 2], [16, 2]], :o], [:text, 16, 0.75, ["Volatility: 16%", "Volatility: 16%"], :o, :end], [:gap, 16, 2, 8, :a, ["6% above the risk free rate", "6% above"], :right], [:dot, 16, 8, :a, ["Market: 8%", "Market: 8%"], :upleft], [:dot, 0, 2, :m, ["Risk free rate: 2%", "Risk free: 2%"], :downright]], :xname => ["Volatility", "Volatility"], :ticks => [[0, "0%"], [8, "8%"], [16, "16%"], [24, "24%"]])
  end

  DRAWINGS["performance/smart-sharpe-ratio"] = lambda do |d|
    d.flow([1.0, :a, ["Sharpe Ratio", "Sharpe"]], [-0.2, :o, ["Autocorrelation", "Autocorr."]], [nil, :m, ["Smart Sharpe Ratio", "Smart"]])
  end

  DRAWINGS["performance/lo-annualized-sharpe-ratio"] = lambda do |d|
    d.rows(1.0, [["Sharpe Ratio of a quarter", "Sharpe Ratio of a quarter"], :a, [[0.5, :a]]], [["Of a year with Lo's factor: 1.6 times", "Of a year, by Lo: 1.6 times"], :o, [[0.8, :o]], 1.0], [["Of a year with the square root of 4: 2 times", "By the square root of 4: 2 times"], :m, [[1.0, :n]]], :high => d.s(46, 42))
  end

  DRAWINGS["performance/adjusted-sharpe-ratio"] = lambda do |d|
    d.flow([0.5, :a, ["Sharpe Ratio", "Sharpe"]], [-0.04, :o, ["Skewness of -1", "Skew"]], [-0.02, :v, ["Kurtosis of 6", "Kurtosis"]], [nil, :m, ["Adjusted", "Adjusted"]])
  end

  DRAWINGS["performance/probabilistic-sharpe-ratio-psr"] = lambda do |d|
    d.plot(["Where the true ratio may lie", "Where the true ratio may lie"], [-0.6, 1.9], [0, 1.16], [[:under, d.bell(0.5, 0.3), 0, 1.9, :a], [:under, d.bell(0.5, 0.3), -0.6, 0, :m], [:line, d.bell(0.5, 0.3), :a], [:at, 0, :o, ["Benchmark: 0", "0"]], [:text, 0.5, 0.4, ["95% above it", "95%"], :a], [:text, 0.5, 1.06, ["Measured: 0.5", "Ratio: 0.5"], :a], [:text, 1.9, 0.9, ["20 returns", "20 returns"], :v, :end], [:text, 1.9, 0.72, ["Skewness: -1", "Skew: -1"], :g, :end], [:text, 1.9, 0.54, ["Kurtosis: 5", "Kurtosis: 5"], :y, :end]], :ticks => [[-0.5, "-0.5"], [0.5, "0.5"], [1, "1.0"], [1.5, "1.5"]])
  end

  DRAWINGS["performance/deflated-sharpe-ratio-dsr"] = lambda do |d|
    d.plot(["Where the true ratio may lie", "Where the true ratio may lie"], [-0.5, 1.5], [0, 1.08], [[:under, d.bell(0.5, 0.3), 0.25, 1.5, :a], [:under, d.bell(0.5, 0.3), -0.5, 0.25, :o], [:line, d.bell(0.5, 0.3), :a], [:at, 0.25, :o], [:text, 0.6, 0.4, ["80% better than luck", "80%"], :a], [:text, 0.21, 0.92, ["Best of 20 by luck: 0.25", "Luck: 0.25"], :o, :end]], :ticks => [[-0.5, "-0.5"], [0, "0"], [0.5, "0.5"], [1, "1.0"], [1.5, "1.5"]])
  end

  DRAWINGS["performance/sharpe-ratio-standard-error"] = lambda do |d|
    d.plot(["Where the true daily ratio may lie", "Where the true ratio may lie"], [-0.16, 0.26], [0, 1.08], [[:under, d.bell(0.05, 0.063), -0.013, 0.113, :a], [:line, d.bell(0.05, 0.063), :a], [:gap, 0.05, 0, 1, :a], [:text, 0.13, 0.75, ["One standard error: 0.063", "Error: 0.063"], :o, :start], [:line, [[0.05, 0.607], [0.113, 0.607]], :o]], :ticks => [[-0.1, "-0.10"], [0, "0"], [0.05, "0.05"], [0.113, "0.11"], [0.2, "0.20"]])
  end

  DRAWINGS["performance/minimum-track-record-length"] = lambda do |d|
    d.plot(["Lowest plausible Sharpe Ratio", "Lowest plausible ratio"], [60, 600], [-0.13, 0.075], [[:line, ->(v) { 0.1 - 1.645 * Math.sqrt(1.005 / (v - 1)) }, :a], [:line, [[60, 0], [600, 0]], :o], [:line, [[273, -0.13], [273, 0]], :m, true], [:dot, 273, 0, :m, ["273 returns: above zero", "273 returns"], :downright], [:text, 595, 0.052, ["Measured ratio: 0.1", "Ratio: 0.1"], :a, :end], [:text, 70, 0.012, ["Ratio to beat: 0", "To beat: 0"], :o, :start], [:text, 595, -0.05, ["95% confidence: 1.645", "95%: 1.645"], :v, :end], [:text, 595, -0.08, ["Skewness: 0", "Skewness: 0"], :g, :end], [:text, 595, -0.11, ["Kurtosis: 3", "Kurtosis: 3"], :y, :end]], :ticks => [[100, "100"], [273, "273"], [400, "400"], [600, "600"]], :xname => [nil, "Returns"], :high => d.s(210, 200))
  end

  DRAWINGS["performance/sortino-ratio"] = lambda do |d|
    d.signed(["Excess return of eight years", "Excess return of eight years"], [10, -20, 22, 8, 18, -20, 14, 16], [:b, :o, :b, :b, :b, :o, :b, :b], :unit => "%", :levels => [[6, :a, nil]])
  end

  DRAWINGS["performance/treynor-ratio"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 1.8], [0, 16], [[:line, [[0, 4], [1.5, 13]], :m], [:line, [[0, 4], [1, 4], [1, 10]], :m, true], [:at, 1.5, :v, ["Beta: 1.5", "Beta: 1.5"]], [:dot, 0, 4, :a, ["Risk free rate: 4%", "Risk free: 4%"], :down], [:dot, 1.5, 13, :o, ["Fund: 13%", "Fund: 13%"], :upleft], [:text, 1.03, 6.6, ["6% for a Beta of 1", "6% for|Beta 1"], :t, :start]], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"]])
  end

  DRAWINGS["performance/m2-ratio"] = lambda do |d|
    d.plot(["Return", "Return"], [0, 24], [0, 14.5], [[:line, [[0, 2], [20, 12]], :m], [:at, 15, :g, ["Market: 15%", "15%"]], [:at, 20, :v, ["Fund: 20%", "20%"]], [:dot, 0, 2, :a, ["Risk free rate: 2%", "Risk free: 2%"], :downright], [:dot, 20, 12, :o, ["Fund: 12%", "Fund: 12%"], :up], [:dot, 15, 9.5, :m, ["M2: 9.5%", "M2: 9.5%"], :upleft]], :ticks => [[0, "0%"], [5, "5%"], [10, "10%"]], :xname => ["Volatility", "Volatility"])
  end

  DRAWINGS["performance/m2-for-sortino"] = lambda do |d|
    d.rows(12, [["The fund: 10% above the risk free rate, a Sortino Ratio of 1", "The fund, with a ratio of 1: 12%"], :o, [[2, :a, nil, "2%"], [10, :o, nil, "10%"]]], [["Downside deviation of the benchmark", "Benchmark's downside deviation"], :v, [[6, :v, nil, "6%"]]], [["The fund at that downside risk: 8%", "Matched to that: 8%"], :m, [[2, :a, nil, "2%"], [6, :m, nil, "6%"]], 12], :high => d.s(46, 42))
  end

  DRAWINGS["performance/appraisal-ratio"] = lambda do |d|
    d.ruler(["Return beyond the market", "Return beyond the market"], -8, 14, [[0, :m, "0%", :down], [3, :a, ["Alpha: 3%", "Alpha: 3%"]], [9, :o, ["Swings of 6%", "6% swing"], :down], [-3, :o, "-3%", :down]], :spans => [[-3, 9, :p, nil]])
  end

  DRAWINGS["performance/kappa-ratio"] = lambda do |d|
    d.rows(2.95, [["Average return: 15.5 over twelve months", "Average return"], :a, [[1.29, :a]], 2.95], [["Cube root of the average cubed loss: 308 over twelve", "Root of the average cubed loss"], :o, [[2.95, :o]]])
  end

  DRAWINGS["performance/omega-ratio"] = lambda do |d|
    d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:o] * 5 + [:n] + [:a] * 6, :levels => [[1, :v, ["Threshold: 1", "Threshold: 1"], :start]])
  end

  DRAWINGS["performance/rachev-ratio"] = lambda do |d|
    d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:o] * 2 + [:n] * 8 + [:a] * 2, :levels => [[7, :a, ["Best two: 7 on average", "Best two: 7"], :start], [-5, :o, ["Worst two: -5 on average", "Worst two: -5"]]])
  end

  DRAWINGS["performance/starr-ratio"] = lambda do |d|
    d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:o] * 2 + [:b] * 10, :levels => [[1.29, :a, ["Average: 1.3", "Average: 1.3"], :start], [-5, :o, ["Worst two: -5 on average", "Worst two: -5"]]])
  end

  DRAWINGS["performance/roy-s-safety-first-ratio"] = lambda do |d|
    d.signed(["Twelve monthly returns, worst to best (%)", "Twelve months, worst to best (%)"], TWELVE, [:n] * 12, :levels => [[1.29, :a], [2, :o, ["Threshold: 2", "Threshold: 2"], :start], [5.52, :g, ["One deviation of 4.23 above the average", "Average plus 4.23"], :start], [1.29, :a, nil]])
  end

  DRAWINGS["performance/upside-potential-ratio"] = lambda do |d|
    d.rows(2.46, [["Average gain: 29.5 over twelve months", "Average gain"], :a, [[2.46, :a]]], [["Downside deviation: the root of 62 over twelve", "Downside deviation"], :o, [[2.27, :o]], 2.46])
  end

  DRAWINGS["performance/farinelli-tibiletti-ratio"] = lambda do |d|
    d.rows(62, [["Gains: 29.5", "Gains: 29.5"], :a, [8, 6, 5, 4, 3, 2, 1, 0.5].map { |v| [v, :a] }], [["Losses of 6, 4, 3 and 1, squared: 62", "Losses squared: 62"], :o, [36, 16, 9, 1].map { |v| [v, :o] }])
  end

  DRAWINGS["performance/risk-return-ratio"] = lambda do |d|
    d.plot(["Returns of a year", "Returns of a year"], [-50, 70], [0, 1.08], [[:under, d.bell(10, 20), -10, 30, :a], [:line, d.bell(10, 20), :a], [:gap, 10, 0, 1, :a], [:line, [[10, 0.607], [30, 0.607]], :o], [:text, 33, 0.66, ["Standard deviation: 20%", "Deviation: 20%"], :o, :start]], :ticks => [[-50, "-50%"], [-10, "-10%"], [10, ["Mean: 10%", "10%"]], [30, "30%"], [70, "70%"]])
  end

  DRAWINGS["performance/d-ratio"] = lambda do |d|
    d.areas(["Width: number of months, height: points", "Width: months, height: points"], [4, 14, :o, ["Losses: 14", "Losses:|14"], ["4 months", "4 months"], :v], [8, 29.5, :a, ["Gains: 29.5", "Gains: 29.5"], ["8 months", "8 months"], :g])
  end

  DRAWINGS["performance/prospect-ratio"] = lambda do |d|
    d.signed(nil, [29.5, -14, -31.5, -2, 0, 2.27], [:a, :o, :v, :m, :g, :y], :labels => [["Gains", "Gains"], ["Losses", "Losses"], ["Times 2.25", "x 2.25"], ["Net", "Net"], ["Threshold", "Thres."], ["Downside", "Down"]], :size => d.s(18, 14))
  end

  DRAWINGS["performance/omega-excess-return"] = lambda do |d|
    d.rows(10, [["Return of the fund", "Return of the fund"], :a, [[10, :a, nil, "10%"]]], [["Downside risk of the benchmark", "Benchmark's downside risk"], :v, [[10, :v, nil, "10%"]]], [["Charge for a downside Beta of 1.2", "Charge for a Beta of 1.2"], :o, [[3.6, :o, nil, "3.6%"]]], [["Omega Excess Return", "Omega Excess Return"], :m, [[6.4, :m, nil, "6.4%"]], 10], :high => d.s(34, 32))
  end

  DRAWINGS["performance/maximum-daily-return"] = lambda do |d|
    d.signed(["Twenty daily returns of a month (%)", "Twenty daily returns (%)"], [0.4, -1.2, 0.8, 2.1, -0.6, 0.3, 6.0, -0.9, 1.1, -2.0, 0.5, -0.3, 1.4, -0.7, 0.6, -1.5, 0.9, -0.2, 1.3, -0.8], (0..19).map { |i| i == 6 ? :o : :b }, :levels => [[6, :o, ["MAX: 6%", "MAX: 6%"]]], :size => 13)
  end

  DRAWINGS["performance/52-week-high-ratio"] = lambda do |d|
    d.plot(["Price over a year", "Price over a year"], [0, 52], [70, 128], [[:line, [[0, 80], [6, 86], [12, 97], [18, 104], [24, 112], [30, 120], [36, 114], [42, 108], [47, 104], [52, 100]], :a], [:level, 120, :o, ["Highest close: 120", "High: 120"], :start], [:dot, 30, 120, :o], [:gap, 52, 101, 119, :o], [:dot, 52, 100, :a, ["Last close: 100", "Last: 100"], :down]], :ticks => [[0, ["A year ago", "Year ago"]], [26, "26 weeks"]])
  end

  DRAWINGS["performance/information-discreteness"] = lambda do |d|
    d.share(["Twenty trading days, together +3%", "Twenty days, together +3%"], [1, :o, ["9 days up", "9 up"], "", 9], [1, :a, ["11 days down", "11 down"], "", 11], :tone => :v)
  end

  DRAWINGS["performance/time-series-momentum"] = lambda do |d|
    d.plot(["Excess return added up over the year", "Excess return added up"], [0, 12], [-1, 9.5], [[:fill, [[0, 0]] + [1, 0.5, 2.5, 3, 4.5, 3.5, 5.5, 6, 7, 6.5, 7, 7.5].each_with_index.map { |v, i| [i + 1, v] } + [[12, 0]], :a], [:line, [[0, 0]] + [1, 0.5, 2.5, 3, 4.5, 3.5, 5.5, 6, 7, 6.5, 7, 7.5].each_with_index.map { |v, i| [i + 1, v] }, :a], [:level, 0, :m], [:dot, 12, 7.5, :a, ["Above zero, so long: 7.5%", "7.5%: long"], :upleft], [:text, 0.3, 7.5, ["Volatility: 20% a year", "Volatility: 20%"], :o, :start]], :ticks => [[0, "Start"], [6, "6 months"], [12, "12 months"]])
  end

  DRAWINGS["performance/residual-momentum"] = lambda do |d|
    d.signed(["Monthly returns the factors do not explain (%)", "Unexplained by factors (%)"], [0.5, -0.8, 1.2, 0.3, -0.4, 0.9, 1.5, -0.6, 0.7, 1.1, -1.3, 0.8], [:o] * 11 + [:n])
  end

  DRAWINGS["performance/momentum"] = lambda do |d|
    d.plot(["Price of the share", "Price of the share"], [0, 12], [96, 114], [[:fill, [[11, 96], [12, 96], [12, 114], [11, 114]], :m], [:line, MONTHS[0..11], :o], [:line, MONTHS[11..12], :m], [:dot, 0, 100, :o], [:dot, 11, MONTHS[11][1], :o, ["Momentum ends here", "Ends here"], :downleft], [:text, 11.5, 112.6, ["Skipped", "Skip"], :m]], :ticks => [[0, ["12 months ago", "12 ago"]], [6, ["6 months ago", "6 ago"]], [11, ["1 month ago", "1 ago"]]])
  end

  DRAWINGS["performance/six-minus-one-momentum"] = lambda do |d|
    d.signed(["Last six monthly returns", "Last six monthly returns"], [1, 4, -2, 3, -5, 2], [:o] * 5 + [:n], :unit => "%", :labels => [["6 months ago", "6 ago"], ["5", "5"], ["4", "4"], ["3", "3"], ["2", "2"], ["Last month", "Last"]], :size => d.s(17, 13))
  end

  DRAWINGS["performance/intermediate-momentum"] = lambda do |d|
    d.plot(["Price of the share", "Price of the share"], [0, 12], [97, 114], [[:fill, [[0, 97], [6, 97], [6, 114], [0, 114]], :o], [:line, HALVES[0..6], :o], [:line, HALVES[6..12], :m], [:dot, 0, 100, :o], [:dot, 6, HALVES[6][1], :o], [:text, 3, 112.4, ["Counted", "Counted"], :o], [:text, 9, 112.8, ["Left out", "Left out"], :m]], :ticks => [[0, ["12 months ago", "12 ago"]], [6, ["6 months ago", "6 ago"]], [12, "Now"]])
  end

  DRAWINGS["performance/short-term-reversal"] = lambda do |d|
    d.signed(["Monthly returns, oldest first", "Monthly returns, oldest first"], [2, -3, 4, 1, -2, 5, 3, -1, 2, 4, -6, 1], [:n] * 11 + [:o], :unit => "%")
  end

  DRAWINGS["performance/medium-term-reversal"] = lambda do |d|
    d.signed(["Eighteen monthly returns, oldest first (%)", "Eighteen months (%)"], [1, -2, 3, 2, -1, 4, -3, 2, 1, -2, 3, -1, 2, -4, 1, 3, -2, 2], [:o] * 6 + [:n] * 12)
  end

  DRAWINGS["performance/long-term-reversal"] = lambda do |d|
    d.signed(["Yearly returns", "Yearly returns"], [20, -10, 35, 15, 8], [:o] * 4 + [:n], :unit => "%", :labels => [["5 years ago", "5 ago"], ["4", "4"], ["3", "3"], ["2", "2"], ["Last year", "Last"]], :size => d.s(17, 14))
  end

  DRAWINGS["performance/return-seasonality"] = lambda do |d|
    d.signed(["Return in the same month of each year", "Same month of each year"], [2, -6, 3, 5, 4], [:o] * 4 + [:n], :unit => "%", :labels => [["5 years ago", "5 ago"], ["4", "4"], ["3", "3"], ["2", "2"], ["Last year", "Last"]], :levels => [[1, :o, nil]], :size => d.s(17, 14))
  end

  DRAWINGS["performance/off-season-return"] = lambda do |d|
    d.signed(["Average return of each calendar month (%)", "Average of each month (%)"], [1.2, 0.4, -0.6, 1.5, 0.8, -0.2, 1.0, 0.3, 0.9, -0.4, 1.1, 0.6], [:o] * 11 + [:a], :labels => d.s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec], %w[J F M A M J J A S O N D]))
  end

  DRAWINGS["performance/variability-weighted-return-vwr"] = lambda do |d|
    d.plot(["Value", "Value"], [0, 12], [0.97, 1.24], [[:fill, STEADY + SWING.reverse, :o], [:line, STEADY, :a, true], [:line, SWING, :o], [:text, 4.2, 1.135, ["Swings around the path: 2.3%", "Swings: 2.3%"], :o, :end], [:text, 0.1, 1.2, ["Tau: 2", "Tau: 2"], :g, :start], [:text, 11.9, 1.02, ["The most it may swing: 20%", "The most: 20%"], :v, :end], [:dot, 12, 1.2, :a, ["Up 20% in a year", "+20%"], :up]], :ticks => [[0, "Start"], [6, "6 months"], [12, "12 months"]])
  end

  DRAWINGS["performance/calmar-ratio"] = lambda do |d|
    d.plot(["Value of the fund", "Value of the fund"], [0, 7], [82, 132], [[:line, [100, 108, 121, 103, 90, 99, 112, 120].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[2, 121], [4, 121]], :o, true], [:gap, 4, 120, 91, :o, ["Largest fall: 26%", "-26%"], :right], [:dot, 0, 100, :a, "100", :up], [:dot, 2, 121, :o, "121", :up], [:dot, 4, 90, :o, "90", :down], [:dot, 7, 120, :a, ["120: up 20%", "120"], :up]])
  end

  DRAWINGS["performance/sterling-ratio"] = lambda do |d|
    d.rows(33.2, [["Return: 22%", "Return: 22%"], :a, [[22, :a, nil, "22%"]]], [["Average of the deepest falls, and 10 points", "Deepest falls, and 10 points"], :o, [[23.2, :o, nil, "23.2%"], [10, :v, nil, "10%"]]])
  end

  DRAWINGS["performance/burke-ratio"] = lambda do |d|
    d.plot(["Value of the fund", "Value of the fund"], [0, 7], [72, 118], [[:line, [100, 95, 104, 80, 92, 101, 96, 110].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[0, 100], [1, 95]], :o], [:line, [[2, 104], [3, 80]], :o], [:line, [[5, 101], [6, 96]], :o], [:line, [[0, 100], [7, 102]], :v, true], [:text, 0.05, 90, "-5%", :o, :start], [:text, 2.7, 94, "-23%", :o, :start], [:text, 5.05, 94, "-5%", :o, :start], [:text, 6.9, 81, ["Risk free: 102", "Risk free: 102"], :v, :end], [:dot, 7, 110, :a, "110", :up]])
  end

  DRAWINGS["performance/ulcer-performance-index-upi"] = lambda do |d|
    d.signed(["Returns, and falls below the highest value (%)", "Returns, and falls (%)"], [8, 2, -5.8, -1.9, -9.4, -5.7], [:a, :v, :o, :o, :o, :o], :labels => [["Return", "Return"], ["Risk free", "Free"], ["Date 3", "3"], ["Date 4", "4"], ["Date 6", "6"], ["Date 7", "7"]], :levels => [[-4.4, :o, ["Ulcer Index: 4.4", "Ulcer: 4.4"], :start]], :size => d.s(16, 12))
  end

  DRAWINGS["performance/gain-to-pain-ratio"] = lambda do |d|
    d.flow([6, :a, ["Daily gains", "Gains"]], [-4, :o, ["Daily losses", "Losses"]], [nil, :m, ["Net return", "Net"]])
  end

  DRAWINGS["performance/omega-sharpe-ratio"] = lambda do |d|
    d.flow([15.5, :a, ["Returns added up", "Returns"]], [-12, :v, ["Threshold of 1 a month", "Threshold"]], [nil, :m, ["Left", "Left"]], [18.5, :o, ["Shortfalls", "Shortfalls"], :new])
  end

  DRAWINGS["performance/pain-ratio"] = lambda do |d|
    d.plot(["Value of the fund and its highest value so far", "Fund and highest value"], [0, 7], [97, 114], [[:fill, [[0, 100], [1, 108], [2.71, 108], [3, 110], [5.75, 110], [6, 111], [7, 111]] + [104, 111, 107, 101, 110, 103, 108].each_with_index.map { |v, i| [7 - i, v] }, :o], [:line, [[0, 100], [1, 108], [2.71, 108], [3, 110], [5.75, 110], [6, 111], [7, 111]], :o, true], [:line, [100, 108, 103, 110, 101, 107, 111, 104].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[0, 100], [7, 101]], :v, true], [:text, 4.3, 107.6, ["Pain", "Pain"], :o], [:text, 6.95, 99, ["Risk free: up 1%", "Risk free: 1%"], :v, :end], [:dot, 7, 104, :a, ["Up 4%", "4%"], :down]])
  end

  DRAWINGS["performance/serenity-index"] = lambda do |d|
    d.plot(["Value of the fund", "Value of the fund"], [0, 7], [80, 132], [[:line, [100, 114, 93, 108, 101, 120, 96, 124].each_with_index.map { |v, i| [i, v] }, :a], [:line, [[1, 114], [2, 93]], :o], [:line, [[5, 120], [6, 96]], :g], [:line, [[0, 100], [7, 104]], :v, true], [:text, 1.6, 108, "-18%", :o, :start], [:text, 5.55, 112, "-20%", :g, :start], [:text, 6.95, 99, ["Risk free: 4%", "4%"], :v, :end], [:text, 0.05, 86, ["Ulcer Index: 10.6%", "Ulcer: 10.6%"], :o, :start], [:text, 6.95, 86, ["Pitfall, from the deepest fall: 1.0", "Pitfall: 1.0"], :g, :end], [:dot, 7, 124, :a, ["Up 24%", "24%"], :upleft]])
  end

  DRAWINGS["performance/tracking-error"] = lambda do |d|
    d.plot(["Return of each month (%)", "Return of each month (%)"], [1, 12], [-4.5, 5.5], [[:fill, [2, 0, 1, 2, 0, 1, -1, 2, 0, 1, 2, 0].each_with_index.map { |v, i| [i + 1, v] } + [1, 2, -2, 3, 0, -1, 2, 1, -2, 3, 1, 0].each_with_index.map { |v, i| [i + 1, v] }.reverse, :m], [:line, [1, 2, -2, 3, 0, -1, 2, 1, -2, 3, 1, 0].each_with_index.map { |v, i| [i + 1, v] }, :a], [:line, [2, 0, 1, 2, 0, 1, -1, 2, 0, 1, 2, 0].each_with_index.map { |v, i| [i + 1, v] }, :o], [:text, 1.1, 4.6, ["Benchmark", "Benchmark"], :a, :start], [:text, 11.9, 4.6, ["Fund", "Fund"], :o, :end], [:text, 6.5, -3.8, ["The gap varies by 1.85 points", "The gap varies by 1.85"], :t]], :ticks => [[1, d.s("Month 1", "1")], [6, "6"], [12, "12"]], :zero => true)
  end

  DRAWINGS["performance/information-ratio"] = lambda do |d|
    d.pillars([["Fund", "Fund"], :a, [[1.5, :a, nil, "1.5%"]]], [["Benchmark", "Benchmark"], :v, [[1.0, :v, nil, "1%"]]], [["Tracking error", "Tracking"], :o, [[2, :o, nil, "2%"]]])
  end

  DRAWINGS["performance/upside-capture-ratio"] = lambda do |d|
    d.pillars([["Benchmark", "Benchmark"], :a, [[8, :a, nil, "8%"]]], [["Fund: 10%", "Fund: 10%"], :o, [[8, :o, nil, "8%"], [2, :o, nil, "2%"]]], :line_at => 8, :note => ["125% of the gain", "125%"], :note_at => 9)
  end

  DRAWINGS["performance/downside-capture-ratio"] = lambda do |d|
    d.signed(["When the benchmark falls", "When the benchmark falls"], [-10, -8], [:a, :o], :labels => [["Benchmark", "Benchmark"], ["Fund: 80% of the fall", "Fund"]], :unit => "%", :size => d.s(18, 15), :high => d.s(150, 140))
  end

  DRAWINGS["performance/win-rate"] = lambda do |d|
    d.share(["Ten trading days", "Ten trading days"], [1, :a, ["6 days ahead of the benchmark", "6 ahead"], "", 6], [1, :n, ["4 days behind it", "4 behind"], "", 4], :tone => :o)
  end

  DRAWINGS["performance/capture-ratios"] = lambda do |d|
    d.rows(10, [["Gain of the benchmark", "Benchmark"], :a, [[10, :a, nil, "10%"]]], [["Gain of the fund", "Fund"], :o, [[6, :o, nil, "6%"]], 10])
  end

  DRAWINGS["performance/outperformance-probability"] = lambda do |d|
    d.signed(["Asset minus benchmark in each of ten windows (%)", "Asset minus benchmark (%)"], [2, -1, 3, 1, -2, 4, -1, 2, 1, -3], [:a, :n, :a, :a, :n, :a, :n, :a, :a, :n])
  end

  DRAWINGS["performance/sharpe-ratio-difference-test"] = lambda do |d|
    d.plot(["Differences that chance alone gives", "Differences by chance"], [-0.65, 0.65], [0, 1.08], [[:under, d.bell(0, 0.15), -0.65, -0.2, :m], [:under, d.bell(0, 0.15), 0.2, 0.65, :m], [:line, d.bell(0, 0.15), :m], [:line, [[0.2, 0], [0.2, 0.75]], :t, true], [:text, 0.23, 0.68, ["Difference: 0.2", "0.2"], :t, :start], [:text, 0.65, 0.4, ["18% lies this far out", "18% in|the tails"], :t, :end], [:text, -0.64, 0.95, ["Fund A: 0.3", "Fund A: 0.3"], :o, :start], [:text, -0.64, 0.79, ["Fund B: 0.1", "Fund B: 0.1"], :a, :start], [:text, -0.64, 0.63, ["Correlation: 0.5", "Corr.: 0.5"], :v, :start], [:text, -0.64, 0.47, ["46 months", "46 months"], :g, :start]], :ticks => [[-0.5, "-0.5"], [0, "0"], [0.5, "0.5"]])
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
    d.rows(200, [["Value at the start", "Value at the start"], :a, [[100, :a]]], [["Five years at 14.9% a year", "Five years at 14.9% a year"], :v, [[100, :n], [15, :v], [17, :v], [20, :v], [22, :v], [26, :v]]], [["Value at the end", "Value at the end"], :o, [[200, :o]]], :high => d.s(46, 42))
  end

  DRAWINGS["performance/correlation-matrix"] = lambda do |d|
    d.plot(["Return of asset B (%)", "Asset B (%)"], [-1.9, 2.4], [-1.9, 2.6], [[:line, [[-1.7, -1.63], [2.2, 2.06]], :m, true], [:dots, [[1.2, 1.26], [-0.8, -1.04], [2.0, 2.2], [0.5, -0.1], [-1.5, -1.0], [1.8, 1.14], [0.2, 0.66], [-0.6, -0.68], [1.1, 0.98], [-1.0, -1.4], [0.9, 1.12], [0.3, 0.44]], :a], [:text, 0.9, 2.0, ["Correlation: 0.9", "Correlation: 0.9"], :o, :end]], :xname => ["Return of asset A (%)", "Asset A (%)"], :zero => :both)
  end

  DRAWINGS["performance/kelly-criterion"] = lambda do |d|
    d.rows(60, [["Trades that win", "Trades that win"], :a, [[60, :a, nil, "60%"]]], [["Trades that lose, over a payoff ratio of 1", "Losses, over a ratio of 1"], :o, [[40, :o, nil, "40%"]], 60], [["The Kelly share", "The Kelly share"], :m, [[20, :m, nil, "20%"]]], :high => d.s(46, 42))
  end

  DRAWINGS["performance/coskewness"] = lambda do |d|
    d.plot(["Return of the stock (%)", "Return of the stock (%)"], [-5, 5], [-7, 6.4], [[:dots, [[2.1, 1.5], [1.0, 0.8], [-0.5, -0.2], [-1.5, -2.0], [0.8, 0.5], [1.6, 1.0], [-0.2, 0.1]], :b], [:dots, [[-3.2, -4.5], [4.0, 5.0], [-4.1, -6.0]], :o], [:text, -2.9, -4.7, ["Large falls count most", "Large falls"], :o, :start]], :xname => ["Return of the market (%)", "Market (%)"], :zero => :both)
  end

  DRAWINGS["performance/cokurtosis"] = lambda do |d|
    d.signed(["Market return cubed, by month", "Market return cubed"], [-43, 2, 14, 0, 55, -11, 0, -74, 1, -1], [:o, :n, :n, :n, :o, :n, :n, :o, :n, :n], :labels => [-3.5, 1.2, 2.4, -0.6, 3.8, -2.2, 0.4, -4.2, 1.1, -1.0].map { |v| d.big? ? "#{v}%" : v.to_s })
  end

  DRAWINGS["performance/stability-of-returns"] = lambda do |d|
    d.plot(["Cumulative log return", "Cumulative log return"], [0, 9], [0, 0.1], [[:line, [[0, 0.0135], [9, 0.0855]], :o], [:dots, [0.02, 0.01, 0.039, 0.049, 0.029, 0.054, 0.069, 0.059, 0.078, 0.088].each_with_index.map { |v, i| [i, v] }, :a], [:text, 5.6, 0.085, ["Straight fit", "Straight fit"], :o, :end]], :ticks => [[0, "Month 0"], [3, "3"], [6, "6"], [9, "9"]])
  end

  DRAWINGS["performance/trailing-returns"] = lambda do |d|
    d.signed(nil, [100, 104.3, 111.3, 108.5], [:o, :p, :p, :a], :labels => [["A year ago", "1 year"], ["Three months ago", "3 months"], ["A month ago", "1 month"], ["Latest close", "Latest"]], :size => d.s(18, 14))
  end

  DRAWINGS["performance/calendar-returns"] = lambda do |d|
    d.signed(["Return of each month (%)", "Return of each month (%)"], [1, -2, 3, 2, -1, 4, 0, -3, 2, 1, -1, 2], [:a, :o, :a, :a, :o, :a, :a, :o, :a, :a, :o, :a], :labels => d.s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec], %w[J F M A M J J A S O N D]))
  end

  DRAWINGS["performance/forecast-cone"] = lambda do |d|
    d.plot(["Growth of 1", "Growth of 1"], [0, 20], [0.97, 1.15], [[:fill, CONE.map { |v| [v[0], v[1]] } + CONE.reverse.map { |v| [v[0], v[2]] }, :o], [:line, CONE.map { |v| [v[0], v[1]] }, :o], [:line, CONE.map { |v| [v[0], v[2]] }, :o], [:line, [[0, 1], [20, 1.08]], :a], [:text, 20.2, 1.13, ["One deviation up", "Up"], :o, :start], [:text, 20.2, 1.077, ["Average path", "Mean"], :a, :start], [:text, 20.2, 1.022, ["One deviation down", "Down"], :o, :start]], :ticks => [[0, "Today"], [10, "10 days"], [20, "20 days"]], :right => [170, 44])
  end

  DRAWINGS["performance/smoothing-index"] = lambda do |d|
    d.plot(["Monthly return (%)", "Monthly return (%)"], [0, 9], [-6, 7.5], [[:line, [3, -4, 5, -2, 6, -5, 4, -3, 2, 1].each_with_index.map { |v, i| [i, v] }, :a], [:line, [2.1, -1.9, 2.3, 0.1, 3.6, -1.7, 1.3, -0.9, 0.5, 1.3].each_with_index.map { |v, i| [i, v] }, :o], [:text, 4.25, 6.2, ["True return", "True"], :a, :start], [:text, 9.1, -1, ["Reported return", "Reported"], :o, :end]], :zero => true)
  end

  DRAWINGS["performance/return-concentration"] = lambda do |d|
    d.share(["Total gain: 8", "Total gain: 8"], [1, :a, ["Three days with a gain of 1", "Three days"], nil, 3], [5, :o, ["The best day", "The best day"]])
  end

  DRAWINGS["performance/probability-of-backtest-overfitting-pbo"] = lambda do |d|
    d.plot(["Rank of the winner in the second part", "Rank in the second part"], [0.5, 10.5], [0, 1.08], [[:fill, [[0.5, 0], [10.5, 0], [10.5, 0.5], [0.5, 0.5]], :o], [:level, 0.5, :m], [:dots, [[1, 0.9], [2, 0.7], [4, 0.8], [5, 0.6], [6, 0.95], [8, 0.75], [10, 0.65]], :a], [:dots, [[3, 0.3], [7, 0.2], [9, 0.4]], :o], [:text, 0.7, 0.08, ["Worse half: 3 of 10", "Worse half: 3"], :o, :start]], :ticks => (1..10).map { |i| [i, i == 1 && d.big? ? "Split 1" : i.to_s] })
  end

  DRAWINGS["performance/risk-free-rate"] = lambda do |d|
    d.share(["Return of the fund: 10%", "Return: 10%"], [4, :a, ["Treasury bills", "Treasury bills"], "4%"], [6, :o, ["Reward for the risk", "Reward for risk"], "6%"])
  end

  DRAWINGS["performance/risk-premium"] = lambda do |d|
    d.pillars([["Market: 8%", "Market: 8%"], :v, [[3, :a, nil, "3%"], [5, :v, nil, "5%"]]], [["Share: 9%", "Share: 9%"], :o, [[3, :a, nil, "3%"], [6, :o, nil, "6%"]]], :line_at => 3, :note => ["Beta of 1.2", "1.2x"], :note_at => 6)
  end

  DRAWINGS["performance/annualization"] = lambda do |d|
    d.rows(12, [["Periods in a year: 12 months", "A year: 12 months"], :o, [[12, :o]]], [["Periods measured: 6 months", "Measured: 6 months"], :v, [[6, :v]], 12], [["Growth on 100, with 10% each half year: 21 together", "Growth on 100: 21 together"], :a, [[6, :a, nil, "+10"], [6, :a, nil, "+11"]]], :high => d.s(46, 42))
  end

  DRAWINGS["performance/benchmark"] = lambda do |d|
    d.rows(12, [["Return of the fund: 12%", "Fund: 12%"], :o, [[9, :p, nil, "9%"], [3, :o, nil, ["Its own: 3%", "3%"]]]], [["Return of the index", "Index"], :a, [[9, :a, nil, "9%"]]])
  end

  DRAWINGS["performance/factor-models"] = lambda do |d|
    d.flow([5, :a, ["Market", "Mkt"]], [2, :o, ["Size", "Size"]], [0.5, :v, ["Value", "Val."]], [0.5, :g, ["Profit", "Prof."]], [-0.5, :y, ["Investing", "Inv."]], [1, :e, ["Alpha", "Alpha"]], [-0.5, :m, ["Residual", "Rest"]], [nil, :m, ["Together", "All"]])
  end
end
