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
    d.signed(["Reaction of the share to the market of three days", "Reaction to three days"],[0.3, 0.6, 0.3],:a,:labels=>[d.s("Market the day before", "Before"),d.s("Same day", "Same day"),d.s("Day after", "After")])
  end

  DRAWINGS["performance/scholes-williams-beta"] = lambda do |d|
    d.rows(1.2, [["Slopes on the market: 1.2", "Slopes: 1.2"], :t, [[0.3, :a, nil, ["Day before: 0.3", "0.3"]], [0.6, :o, nil, ["Same day: 0.6", "0.6"]], [0.3, :v, nil, ["Day after: 0.3", "0.3"]]]], [["Divided by 1 and twice the autocorrelation of 0.1", "Divided by 1 and twice 0.1"], :g, [[1.0, :n, nil, "1"], [0.1, :g, nil, "0.1", 2]]])
  end

  DRAWINGS["performance/upside-beta"] = lambda do |d|
    d.given(d.signed(["The six days on which the market rose: fund and market (%)", "Days the market rose (%)"],[2.9, 2.0, 1.0, 1.0, 2.2, 1.5, 1.1, 0.5, 3.6, 3.0, 1.4, 1.2],[:b,:p,:b,:p,:b,:p,:b,:p,:b,:p,:b,:p],:labels=>[d.s("Day 1", "1"),"","3","","5","","7","","8","","9",""]), [["Blue: fund. Orange: market", "Blue: fund, orange: market"],:m], [["How the two move together: 0.88", "Together: 0.88"],:a], [["How the market moves: 0.77", "Market: 0.77"],:o])
  end

  DRAWINGS["performance/downside-beta"] = lambda do |d|
    d.given(d.plot(["Return of the fund, for each return of the market (%)", "Fund, for the market (%)"],[-3.2, 3.6],[-4.4, 5.0],[[:fill,[[-3.2,-4.4],[0,-4.4],[0,5],[-3.2,5]],:n],[:dots,[[2,2.9],[1,1],[1.5,2.2],[0.5,1.1],[3,3.6],[1.2,1.4]],:n],[:dots,[[-1.5,-1.6],[-0.5,-0.8],[-2.5,-3.2],[-2,-2.3]],:a],[:line,[[-2.8,-3.351],[-0.3,-0.423]],:m],[:text,-1.6,3.9,["Market falls", "Falls"],:t,:mid],[:text,-0.55,-3.4,["Slope: 1.17", "1.17"],:m,:start]],:ticks=>[[-2.5,["-2.5%", "-2.5%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["How the two move together: 0.85", "Together: 0.85"],:a], [["How the market moves: 0.73", "Market: 0.73"],:o])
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
    d.signed(["Return in a year (%)", "Return in a year (%)"],[14.0, 10.0, 4.0],[:a,:o,:m],:labels=>[d.s("Fund", "Fund"),d.s("Benchmark", "Benchmark"),d.s("Alpha", "Alpha")])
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
    d.given(d.plot(["Where the true daily Sharpe Ratio may lie", "Where the true ratio may lie"],[-0.18, 0.28],[0.0, 7.28],[[:fill,[[-0.013,0],[-0.013,3.841],[-0.009,4.105],[-0.004,4.367],[0,4.624],[0.004,4.872],[0.009,5.109],[0.013,5.333],[0.017,5.54],[0.022,5.727],[0.026,5.893],[0.03,6.035],[0.035,6.151],[0.039,6.239],[0.043,6.299],[0.048,6.329],[0.052,6.329],[0.057,6.299],[0.061,6.239],[0.065,6.151],[0.07,6.035],[0.074,5.893],[0.078,5.727],[0.083,5.54],[0.087,5.333],[0.091,5.109],[0.096,4.872],[0.1,4.624],[0.104,4.367],[0.109,4.105],[0.113,3.841],[0.113,0]],:n],[:line,[[-0.18,0.008],[-0.174,0.011],[-0.168,0.015],[-0.163,0.021],[-0.157,0.029],[-0.151,0.039],[-0.145,0.051],[-0.14,0.068],[-0.134,0.089],[-0.128,0.116],[-0.122,0.149],[-0.117,0.191],[-0.111,0.242],[-0.105,0.304],[-0.099,0.379],[-0.094,0.469],[-0.088,0.575],[-0.082,0.699],[-0.076,0.843],[-0.071,1.009],[-0.065,1.197],[-0.059,1.408],[-0.053,1.642],[-0.048,1.9],[-0.042,2.18],[-0.036,2.481],[-0.03,2.799],[-0.025,3.132],[-0.019,3.476],[-0.013,3.826],[-0.008,4.175],[-0.002,4.519],[0.004,4.851],[0.01,5.163],[0.016,5.451],[0.021,5.706],[0.027,5.924],[0.033,6.099],[0.039,6.228],[0.044,6.306],[0.05,6.332],[0.056,6.306],[0.061,6.228],[0.067,6.099],[0.073,5.924],[0.079,5.706],[0.085,5.451],[0.09,5.163],[0.096,4.851],[0.102,4.519],[0.107,4.175],[0.113,3.826],[0.119,3.476],[0.125,3.132],[0.131,2.799],[0.136,2.481],[0.142,2.18],[0.148,1.9],[0.154,1.642],[0.159,1.408],[0.165,1.197],[0.171,1.009],[0.176,0.843],[0.182,0.699],[0.188,0.575],[0.194,0.469],[0.2,0.379],[0.205,0.304],[0.211,0.242],[0.217,0.191],[0.222,0.149],[0.228,0.116],[0.234,0.089],[0.24,0.068],[0.245,0.051],[0.251,0.039],[0.257,0.029],[0.263,0.021],[0.269,0.015],[0.274,0.011],[0.28,0.008]],:m],[:at,0.05,:a,nil]],:ticks=>[[-0.013,["-0.01", "-0.01"]],[0.05,["Measured: 0.05", "0.05"]],[0.113,["0.11", "0.11"]]]), [["Sharpe Ratio: 0.05", "Sharpe: 0.05"],:a], [["Days: 252", "Days: 252"],:o])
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
    d.given(d.signed(["Return on each day of a month (%)", "Return on each day (%)"],[1.0, -2.0, 0.5, 4.0, -1.0, -0.5, 2.0, -3.0, 1.5, 3.0, -1.5, 0.5, 6.0, -2.0, 1.0, -0.5, 3.0, 1.0, -1.0, 2.0],[:n,:n,:n,:a,:n,:n,:a,:n,:n,:a,:n,:n,:a,:n,:n,:n,:a,:n,:n,:n],:labels=>[d.s("Day 1", "1"),"","","","","","","","","10","","","","","","","","","","20"],:show=>false), [["Five highest: 6, 4, 3, 3 and 2%", "Highest: 6, 4, 3, 3, 2%"],:a], [["Days that count: 5", "Days: 5"],:o])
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
    d.given(d.signed(["Return that the three factors do not explain, by month (%)", "Return not explained (%)"],[2.0, -1.0, 1.5, 0.5, 2.5, -0.5, 1.0, 3.0, -1.5, 1.0, 1.5, -2.0],[:a,:a,:a,:a,:a,:a,:a,:a,:a,:a,:a,:n],:labels=>[d.s("12 back", "12"),"11","10","9","8","7","6","5","4","3","2",d.s("Last month", "1")]), [["Sum of eleven months: 10%", "Sum: 10%"],:a], [["Their volatility: 1.43%", "Volatility: 1.43%"],:o])
  end

  DRAWINGS["performance/momentum"] = lambda do |d|
    d.plot(["Price of a stock over a year, start = 100", "Price over a year, start = 100"],[-0.3, 12.5],[94.0, 130.0],[[:fill,[[0,100],[1,103],[2,100.94],[3,104.978],[4,107.077],[5,112.431],[6,111.307],[7,114.646],[8,116.939],[9,121.616],[10,117.968],[11,122.687],[11,94],[0,94]],:a],[:line,[[0,100],[1,103],[2,100.94],[3,104.978],[4,107.077],[5,112.431],[6,111.307],[7,114.646],[8,116.939],[9,121.616],[10,117.968],[11,122.687]],:a],[:line,[[11,122.687],[12,117.779]],:m],[:dot,11,122.687,:a,["A month ago: 122.7", "122.7"],:upleft],[:dot,12,117.779,:m]],:ticks=>[[0,["A year ago", "Start"]],[6,["6 months ago", "6 ago"]],[12,["Now", "Now"]]])
  end

  DRAWINGS["performance/six-minus-one-momentum"] = lambda do |d|
    d.signed(["Return of a stock in each of the last six months (%)", "Return in the last six months (%)"],[2.0, 3.0, -1.0, 4.0, 2.0, -3.0],[:a,:a,:a,:a,:a,:n],:labels=>[d.s("6 months ago", "6 ago"),"5","4","3","2",d.s("Last month", "Last")])
  end

  DRAWINGS["performance/intermediate-momentum"] = lambda do |d|
    d.signed(["Gain since the start of the year, by month (%)", "Gain since the start (%)"],[3.0, 5.1, 4.0, 8.2, 9.3, 12.5, 11.4, 12.5, 12.5, 11.4, 13.6, 12.5],[:a,:a,:a,:a,:a,:a,:n,:n,:n,:n,:n,:n],:labels=>[d.s("Month 1", "1"),"2","3","4","5","6","7","8","9","10","11",d.s("Month 12", "12")])
  end

  DRAWINGS["performance/short-term-reversal"] = lambda do |d|
    d.signed(["Return of a stock in each of the last twelve months (%)", "Return by month (%)"],[2.0, 1.0, -1.0, 3.0, 2.0, -2.0, 1.0, 4.0, 0.0, 2.0, 1.0, -6.0],[:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:a],:labels=>[d.s("12 back", "12"),"11","10","9","8","7","6","5","4","3","2",d.s("Last month", "1")])
  end

  DRAWINGS["performance/medium-term-reversal"] = lambda do |d|
    d.signed(["Return of a stock in each of the last eighteen months (%)", "Return in the last 18 months (%)"],[4.0, -2.0, 5.0, 3.0, -1.0, 4.0, 2.0, -1.0, 1.0, 3.0, 0.0, -2.0, 1.0, 2.0, -1.0, 1.0, -3.0, 2.0],[:a,:a,:a,:a,:a,:a,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n],:labels=>[d.s("18 back", "18"),"","","","","13","","","","","","","6","","","","",d.s("Last", "1")],:show=>false)
  end

  DRAWINGS["performance/long-term-reversal"] = lambda do |d|
    d.plot(["Price of a stock over five years, start = 100", "Price over five years, start = 100"],[-1.0, 62.0],[48.0, 112.0],[[:line,[[0,100],[1,97.89],[2,96.672],[3,95.734],[4,94.774],[5,93.554],[6,91.928],[7,89.849],[8,87.799],[9,85.946],[10,84.428],[11,83.324],[12,82.644],[13,82.324],[14,82.241],[15,82.238],[16,82.148],[17,81.829],[18,81.189],[19,80.197],[20,78.895],[21,77.38],[22,75.793],[23,74.285],[24,72.995],[25,72.019],[26,71.399],[27,71.11],[28,71.071],[29,71.156],[30,71.224],[31,71.138],[32,70.797],[33,70.15],[34,69.206],[35,68.031],[36,66.735],[37,65.452],[38,64.312],[39,63.417],[40,62.821],[41,62.515],[42,62.429],[43,62.444],[44,62.414],[45,62.201],[46,61.713],[47,60.943],[48,60]],:a],[:line,[[48,60],[49,60.997],[50,61.644],[51,62.021],[52,62.279],[53,62.588],[54,63.09],[55,63.874],[56,64.96],[57,66.298],[58,67.788],[59,69.294],[60,70.68]],:m],[:dot,48,60,:a,["A year ago: 60", "60"],:down],[:dot,0,100,:a]],:ticks=>[[0,["Five years ago", "Start"]],[24,["Three years ago", "3 years"]],[48,["One year ago", "1 year"]]])
  end

  DRAWINGS["performance/return-seasonality"] = lambda do |d|
    d.given(d.signed(["Return of a stock in January, for each of five years (%)", "Return in January, five years (%)"],[2.0, -6.0, 3.0, 5.0, -1.0],[:a,:a,:a,:a,:n],:labels=>[d.s("5 years ago", "5 ago"),"4","3","2",d.s("Last year", "Last")]), [["First year that counts: 2", "First year: 2"],:o], [["Last year that counts: 5", "Last year: 5"],:v])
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
    d.given(d.signed(["Move of the stock times the squared move of the market, by month", "Stock times market squared"],[6.1, -9.6, 0.8, 0.1, 3.7, -42.0, 0.1, 18.9, 1.2, -14.8],[:n,:n,:n,:n,:n,:m,:n,:n,:n,:n],:labels=>[d.s("Month 1", "1"),"2","3","4","5","6","7","8","9","10"]), [["Stock in month 6: -5.5", "Stock: -5.5"],:a], [["Market in month 6: -2.8", "Market: -2.8"],:o], [["Volatility of the stock: 2.65", "Of the stock: 2.65"],:v], [["Of the market: 1.73", "Of the market: 1.73"],:g])
  end

  DRAWINGS["performance/cokurtosis"] = lambda do |d|
    d.given(d.plot(["Return of the stock, for each return of the market (%)", "Stock, for the market (%)"],[-3.4, 3.8],[-7.6, 3.6],[[:level,-0.53,:n,nil],[:at,0.27,:n,nil],[:dots,[[2,1.5],[-1.5,-3.6],[1,1],[-0.5,-0.4],[1.5,1.9],[0.5,0.8],[3,2],[1.2,0.9],[-2,-3.4]],:n],[:gap,-2.5,-6,-0.53,:a,nil],[:line,[[-2.5,-6],[0.27,-6]],:o],[:dot,-2.5,-6,:m,["Month 6", "6"],:down]],:ticks=>[[-2.5,["-2.5%", "-2.5%"]],[0.27,["Average", "Average"]],[3,["3%", "3%"]]]), [["Stock in month 6: -5.5", "Stock: -5.5"],:a], [["Market in month 6: -2.8", "Market: -2.8"],:o], [["Volatility of the stock: 2.65", "Of the stock: 2.65"],:v], [["Of the market: 1.73", "Of the market: 1.73"],:g])
  end

  DRAWINGS["performance/stability-of-returns"] = lambda do |d|
    d.plot(["Total return since the start, by month (%)", "Total return, by month (%)"],[-0.3, 9.4],[-0.4, 10.0],[[:line,[[0,1.44],[9,8.46]],:m],[:dots,[[0,2],[1,1],[2,3.9],[3,4.9],[4,2.9],[5,5.4],[6,6.9],[7,5.9],[8,7.8],[9,8.8]],:a],[:text,6.2,8.6,["Straight line", "Line"],:m,:end]],:ticks=>[[0,["Month 1", "1"]],[4,["Month 5", "5"]],[9,["Month 10", "10"]]])
  end

  DRAWINGS["performance/trailing-returns"] = lambda do |d|
    d.signed(nil, [100, 104.3, 111.3, 108.5], [:o, :p, :p, :a], :labels => [["A year ago", "1 year"], ["Three months ago", "3 months"], ["A month ago", "1 month"], ["Latest close", "Latest"]], :size => d.s(18, 14))
  end

  DRAWINGS["performance/calendar-returns"] = lambda do |d|
    d.signed(["Return of each month (%)", "Return of each month (%)"],[1.0, -2.0, 3.0, 2.0, -1.0, 4.0, 0.0, -3.0, 2.0, 1.0, -1.0, 2.0],:a,:labels=>[d.s("Jan", "J"),d.s("Feb", "F"),d.s("Mar", "M"),d.s("Apr", "A"),d.s("May", "M"),d.s("Jun", "J"),d.s("Jul", "J"),d.s("Aug", "A"),d.s("Sep", "S"),d.s("Oct", "O"),d.s("Nov", "N"),d.s("Dec", "D")])
  end

  DRAWINGS["performance/forecast-cone"] = lambda do |d|
    d.given(d.plot(["Growth of 1 over the next 20 days", "Growth of 1 over 20 days"],[-0.4, 20.8],[0.95, 1.22],[[:line,[[0,1],[1,1.018],[2,1.026],[3,1.031],[4,1.039],[5,1.049],[6,1.057],[7,1.059],[8,1.063],[9,1.073],[10,1.083],[11,1.086],[12,1.086],[13,1.093],[14,1.105],[15,1.112],[16,1.111],[17,1.113],[18,1.124],[19,1.135],[20,1.136]],:n],[:line,[[0,1],[1,1.002],[2,1.003],[3,1.004],[4,1.011],[5,1.015],[6,1.014],[7,1.017],[8,1.026],[9,1.028],[10,1.026],[11,1.033],[12,1.042],[13,1.04],[14,1.039],[15,1.05],[16,1.056],[17,1.052],[18,1.055],[19,1.067],[20,1.069]],:n],[:line,[[0,1],[1,0.994],[2,0.99],[3,0.992],[4,0.996],[5,0.993],[6,0.994],[7,1.001],[8,0.999],[9,0.999],[10,1.008],[11,1.006],[12,1.004],[13,1.015],[14,1.015],[15,1.011],[16,1.021],[17,1.024],[18,1.018],[19,1.028],[20,1.034]],:n],[:line,[[0,1],[1,1.011],[2,1.015],[3,1.024],[4,1.029],[5,1.031],[6,1.042],[7,1.043],[8,1.048],[9,1.058],[10,1.056],[11,1.065],[12,1.072],[13,1.069],[14,1.082],[15,1.084],[16,1.084],[17,1.099],[18,1.095],[19,1.101],[20,1.113]],:n],[:line,[[0,1],[1,1.004],[2,1.008],[3,1.012],[4,1.016],[5,1.02],[6,1.024],[7,1.028],[8,1.032],[9,1.036],[10,1.04],[11,1.044],[12,1.048],[13,1.052],[14,1.056],[15,1.06],[16,1.064],[17,1.068],[18,1.072],[19,1.076],[20,1.08]],:a],[:line,[[0,1],[1,1.026],[2,1.04],[3,1.051],[4,1.061],[5,1.07],[6,1.079],[7,1.087],[8,1.095],[9,1.103],[10,1.111],[11,1.118],[12,1.125],[13,1.133],[14,1.14],[15,1.147],[16,1.153],[17,1.16],[18,1.167],[19,1.173],[20,1.18]],:m,true],[:gap,20,1.08,1.18,:v,nil],[:text,17,1.192,["Upper line: 1.18", "1.18"],:m,:end]],:ticks=>[[0,["Today", "Today"]],[10,["Day 10", "10"]],[20,["Day 20", "20"]]]), [["Average: 1.08", "Average: 1.08"],:a], [["Number of deviations: 2", "Deviations: 2"],:o], [["Standard deviation: 0.05", "Deviation: 0.05"],:v])
  end

  DRAWINGS["performance/smoothing-index"] = lambda do |d|
    d.areas(["What a reported month is made of: each share across and up", "Each share across and up"],[60,60,:a,["0.36", "0.36"],["This month: 60%", "60%"],:a],[30,30,:o,["0.09", "0.09"],["A month ago: 30%", "30%"],:o],[16,10,:v,["0.01", "0.01"],["Two ago: 10%", "10%"],:v])
  end

  DRAWINGS["performance/return-concentration"] = lambda do |d|
    d.given(d.signed(["Share of each day in the total gain (%)", "Share in the total gain (%)"],[12.5, 12.5, 62.5, 12.5],:a,:labels=>[d.s("Day 1", "1"),"2","3","4"],:levels=>[[25,:n,["Even: 25%", "25%"],:end]]), [["Days: 4", "Days: 4"],:o])
  end

  DRAWINGS["performance/probability-of-backtest-overfitting-pbo"] = lambda do |d|
    d.given(d.signed(["Rank of the winner in the second part, 100 is the best", "Rank of the winner, 100 = best"],[72.0, 64.0, 31.0, 88.0, 55.0, 42.0, 79.0, 61.0, 18.0, 70.0],[:n,:n,:a,:n,:n,:a,:n,:n,:a,:n],:labels=>[d.s("Split 1", "1"),"2","3","4","5","6","7","8","9","10"],:levels=>[[50,:m,nil]]), [["Middle: 50", "Middle: 50"],:m], [["Splits below the middle: 3", "Below the middle: 3"],:a], [["Splits: 10", "Splits: 10"],:o])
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

  DRAWINGS["performance/adjusted-sortino-ratio"] = lambda do |d|
    d.signed(["Three ratios of a fund with even gains and losses", "Three ratios of one fund"],[0.85, 1.2, 0.85],[:n,:a,:m],:labels=>[d.s("Sharpe Ratio", "Sharpe"),d.s("Sortino Ratio", "Sortino"),d.s("Adjusted Sortino", "Adjusted")])
  end

  DRAWINGS["performance/alternative-jensen-alpha"] = lambda do |d|
    d.given(d.plot(["Return, for each level of market risk (%)", "Return, for each market risk (%)"],[-0.5, 25.0],[0.0, 14.5],[[:line,[[0,2],[25,10.25]],:m],[:gap,18,7.94,10.94,:a,["Alpha: 3%", "3%"],:right],[:dot,18,10.94,:n,["The fund", "Fund"],:upleft],[:text,4,1.2,["Line: what the model predicts", "Line: the model"],:t,:start]],:ticks=>[[0,["0", "0"]],[18,["18", "18"]],[24,["24", "24"]]]), [["Beta: 1.2", "Beta: 1.2"],:o], [["Volatility of the market: 15%", "Market: 15%"],:v])
  end

  DRAWINGS["performance/beta-fragility"] = lambda do |d|
    d.given(d.plot(["Return of the fund, for each return of the market (%)", "Fund, for each market return"],[-11.5, 11.5],[-17.0, 11.0],[[:line,[[-11,-13.63],[-10.5,-12.808],[-10,-12],[-9.5,-11.207],[-9,-10.43],[-8.5,-9.668],[-8,-8.92],[-7.5,-8.188],[-7,-7.47],[-6.5,-6.768],[-6,-6.08],[-5.5,-5.407],[-5,-4.75],[-4.5,-4.107],[-4,-3.48],[-3.5,-2.868],[-3,-2.27],[-2.5,-1.688],[-2,-1.12],[-1.5,-0.568],[-1,-0.03],[-0.5,0.492],[0,1],[0.5,1.492],[1,1.97],[1.5,2.433],[2,2.88],[2.5,3.312],[3,3.73],[3.5,4.133],[4,4.52],[4.5,4.893],[5,5.25],[5.5,5.593],[6,5.92],[6.5,6.232],[7,6.53],[7.5,6.812],[8,7.08],[8.5,7.332],[9,7.57],[9.5,7.793],[10,8],[10.5,8.192],[11,8.37]],:m],[:line,[[-10,-12],[10,8]],:v,true],[:dot,-10,-12,:a,["-12%", "-12%"],:down],[:dot,10,8,:o,["8%", "8%"],:up],[:dot,0,1,:g,["1%", "1%"],:up],[:gap,0,1,-2,:e,nil]],:ticks=>[[-10,["-10%", "-10%"]],[0,["0%", "0%"]],[10,["10%", "10%"]]]), [["Weights: 0.5 and 0.5", "Weights: 0.5, 0.5"],:v])
  end

  DRAWINGS["performance/bootstrap-statistics"] = lambda do |d|
    d.given(d.plot(["Return a year in 1,000 shuffled histories", "Return in 1,000 histories"],[-21.0, 39.0],[0.0, 201.6],[[:bar,-18,0,1,:n,1.8],[:bar,-14,0,3,:n,1.8],[:bar,-10,0,17,:n,1.8],[:bar,-6,0,35,:n,1.8],[:bar,-2,0,58,:n,1.8],[:bar,2,0,117,:n,1.8],[:bar,6,0,156,:n,1.8],[:bar,10,0,180,:n,1.8],[:bar,14,0,169,:n,1.8],[:bar,18,0,128,:n,1.8],[:bar,22,0,83,:n,1.8],[:bar,26,0,38,:n,1.8],[:bar,30,0,9,:n,1.8],[:bar,34,0,1,:n,1.8],[:bar,38,0,4,:n,1.8],[:at,10,:m,nil]],:ticks=>[[-10,["-10%", "-10%"]],[10,["Real history: 10%", "Real: 10%"]],[30,["30%", "30%"]]]), [["Return in total: 33%", "In total: 33%"],:a], [["Months in a year: 12", "In a year: 12"],:o], [["Months: 36", "Months: 36"],:v])
  end

  DRAWINGS["performance/covariance-matrix"] = lambda do |d|
    d.given(d.signed(["Return of two stocks on five days (%)", "Two stocks on five days (%)"],[2.0, 1.0, -1.0, -1.0, 3.0, 2.0, -2.0, 0.0, -2.0, -2.0],[:a,:o,:a,:o,:a,:o,:a,:o,:a,:o],:labels=>[d.s("Day 1", "1"),"","2","","3","","4","","5",""]), [["Average of A: 0", "Average of A: 0"],:v], [["Average of B: 0", "Average of B: 0"],:g], [["Days: 5", "Days: 5"],:y])
  end

  DRAWINGS["performance/factor-analysis"] = lambda do |d|
    d.given(d.plot(["Return of the factor that the market does not explain (%)", "Return beyond the market (%)"],[-0.3, 12.6],[-0.6, 7.4],[[:line,[[0,0],[1,0.7],[2,0.9],[3,1.8],[4,1.7],[5,2.6],[6,3.5],[7,3.2],[8,4.1],[9,4.8],[10,4.7],[11,5.6],[12,6.17]],:m],[:line,[[0,0],[1,0.5],[2,1.002],[3,1.508],[4,2.015],[5,2.525],[6,3.038],[7,3.553],[8,4.071],[9,4.591],[10,5.114],[11,5.64],[12,6.168]],:a,true],[:dot,12,6.17,:m,["6.2%", "6.2%"],:upleft]],:ticks=>[[0,["Start", "Start"]],[6,["Month 6", "6"]],[12,["Month 12", "12"]]]), [["Alpha: 0.5%", "Alpha: 0.5%"],:a], [["Months in a year: 12", "In a year: 12"],:o], [["Months held: 1", "Months held: 1"],:v])
  end

  DRAWINGS["performance/factor-asset-correlations"] = lambda do |d|
    d.given(d.plot(["Daily return of a share and of the size factor (%)", "A share and the size factor (%)"],[-0.5, 29.5],[-3.84, 4.12],[[:level,0,:n,nil],[:line,[[0,1.101],[1,-2.22],[2,0.864],[3,-0.106],[4,-0.307],[5,0.23],[6,-3.313],[7,0.427],[8,-1.268],[9,1.657],[10,0.346],[11,0.138],[12,-0.492],[13,-1.18],[14,-0.828],[15,-0.344],[16,1.229],[17,0.258],[18,0.882],[19,0.507],[20,-0.104],[21,0.681],[22,0.787],[23,-0.055],[24,-0.275],[25,-0.037],[26,1.686],[27,-1.712],[28,0.219],[29,1.097]],:a],[:line,[[0,2.041],[1,-2.556],[2,0.418],[3,-0.568],[4,-0.453],[5,-0.216],[6,-2.02],[7,-0.232],[8,-0.865],[9,3.323],[10,0.226],[11,-0.353],[12,-0.281],[13,-0.668],[14,-1.055],[15,-0.391],[16,0.482],[17,-0.239],[18,0.958],[19,-0.2],[20,0.024],[21,1.546],[22,0.545],[23,-0.505],[24,-0.183],[25,0.541],[26,1.935],[27,-0.27],[28,-0.244],[29,1.002]],:o]],:ticks=>[[0,["Start", "Start"]],[15,["15", "15"]],[29,["Day 30", "30"]]]), [["Excess return of the share", "Share"],:a], [["Return of the factor", "Factor"],:o])
  end

  DRAWINGS["performance/factor-correlations"] = lambda do |d|
    d.given(d.signed(["Return of two factors over six months (%)", "Two factors, six months (%)"],[2.1, -1.5, -1.0, 1.6, 0.6, 0.2, -1.8, 1.1, 1.4, -1.2, 0.3, -0.4],[:a,:o,:a,:o,:a,:o,:a,:o,:a,:o,:a,:o],:labels=>[d.s("Month 1", "1"),"","2","","3","","4","","5","","6",""]), [["Value", "Value"],:a], [["Momentum", "Momentum"],:o])
  end

  DRAWINGS["performance/factor-returns"] = lambda do |d|
    d.plot(["Growth of 1 euro in the value factor", "1 euro in the value factor"],[-0.25, 3.35],[0.97, 1.09],[[:line,[[0,1],[1,1.04],[2,1.009],[3,1.069]],:m],[:dot,1,1.04,:a,["+4%", "+4%"],:up],[:dot,2,1.0088,:a,["-3%", "-3%"],:down],[:dot,3,1.06933,:a,["+6%", "+6%"],:up]],:ticks=>[[0,["Start", "Start"]],[1,["Year 1", "1"]],[2,["Year 2", "2"]],[3,["Year 3", "3"]]])
  end

  DRAWINGS["performance/fama-and-french-portfolios"] = lambda do |d|
    d.given(d.signed(["Return of four portfolios in a year (%)", "Return of four portfolios (%)"],[14.0, 10.0, 7.0, 9.0],[:a,:a,:o,:o],:labels=>[d.s("Small and cheap", "Small"),d.s("Large and cheap", "Large"),d.s("Small and expensive", "Small"),d.s("Large and expensive", "Large")]), [["Value, the average: 12%", "Value: 12%"],:a], [["Growth, the average: 8%", "Growth: 8%"],:o])
  end

  DRAWINGS["performance/frazzini-pedersen-beta"] = lambda do |d|
    d.plot(["Beta that is used, for each beta that is measured", "Beta used, for each measured"],[-0.05, 2.55],[-0.1, 2.7],[[:line,[[0,0],[2.5,2.5]],:n,true],[:line,[[0,0.4],[2.5,1.9]],:m],[:gap,1.4,1.4,1.24,:e,nil],[:dot,1.4,1.4,:a,["Measured: 1.4", "1.4"],:upleft],[:dot,1.4,1.24,:m,["Used: 1.24", "1.24"],:downright]],:ticks=>[[0,["0", "0"]],[1,["1", "1"]],[2,["2", "2"]]])
  end

  DRAWINGS["performance/grs-test-gibbons-ross-shanken"] = lambda do |d|
    d.given(d.signed(["Return a month that the model does not explain, for ten portfolios (%)", "Unexplained, ten portfolios (%)"],[0.3, -0.1, 0.2, 0.1, -0.2, 0.1, 0.0, 0.2, -0.1, 0.3],:g,:labels=>["1","2","3","4","5","6","7","8","9","10"]), [["Months: 63", "Months: 63"],:a], [["Portfolios: 10", "Portfolios: 10"],:o], [["Factors: 3", "Factors: 3"],:v], [["Alphas together: 0.25", "Alphas together: 0.25"],:g], [["Squared Sharpe of the factors: 0.1", "Squared Sharpe: 0.1"],:y])
  end

  DRAWINGS["performance/intermediary-beta"] = lambda do |d|
    d.given(d.plot(["Return of a stock, for each change in the leverage of brokers (%)", "Stock, for broker leverage"],[-7.0, 7.0],[-4.8, 4.8],[[:dots,[[-0.935,0.125],[3.13,1.114],[3.632,1.464],[0.825,-1.769],[1.077,1.167],[-1.273,0.916],[-2.377,-0.403],[-2.341,-3.65],[-2.596,-1.481],[2.416,1.315],[-0.146,-0.308],[0.334,1.297],[-1.664,-2.202],[-2.828,-1.86],[-3.125,-0.827],[-2.188,-0.002],[1.558,1.131],[0.048,1.174],[-1.188,0.074],[-0.622,-1.064],[-3.711,-0.491],[3.2,1.345],[-3.163,-2.849],[0.11,0.649],[5.556,4.611],[-6.633,-2.253],[-3.658,-0.731],[-1.882,-0.569],[0.303,-1.867],[-4.459,-1.417],[-0.612,0.036],[-0.074,-2.214],[0.443,-0.165],[-6.21,-3.697],[1.681,1.995],[4.152,2.387]],:n],[:level,0,:n,nil],[:line,[[-6.8,-3.2],[6.8,3.6]],:o],[:gap,4,2.2,1.4,:v,nil],[:dot,4,1.4,:m,["This quarter", "Now"],:downright]],:ticks=>[[-5,["-5%", "-5%"]],[0,["0%", "0%"]],[5,["5%", "5%"]]]), [["Start of the line: 0.2", "Start: 0.2"],:a], [["Slope: 0.5", "Slope: 0.5"],:o], [["Leverage factor: 4", "Leverage: 4"],:g], [["Gap to the line: -0.8", "Gap: -0.8"],:v])
  end

  DRAWINGS["performance/ledoit-wolf-test"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk, by month (%)", "Return for each risk, a month"],[-0.1, 5.0],[0.0, 1.05],[[:line,[[0,0],[5,1]],:m],[:line,[[0,0],[4.2,1.05]],:n,true],[:dot,4,0.8,:a,["Fund A: 0.8%", "A: 0.8%"],:downright],[:dot,2,0.5,:o,["Fund B: 0.5%", "B: 0.5%"],:upleft]],:ticks=>[[0,["0", "0"]],[2,["Risk of B: 2%", "2%"]],[4,["Risk of A: 4%", "4%"]]]), [["Average square of A: 16.64", "Square of A: 16.64"],:v], [["Of B: 4.25", "Of B: 4.25"],:g])
  end

  DRAWINGS["performance/liquidity-beta"] = lambda do |d|
    d.signed(["Where the return of a stock in one month comes from (%)", "Sources of one month (%)"],[0.1, 0.8, 1.65, -0.3, 0.1, 0.05],[:g,:a,:o,:v,:y,:n],:labels=>[d.s("Constant", "Const."),d.s("Liquidity", "Liquid."),d.s("Market", "Market"),d.s("Size", "Size"),d.s("Value", "Value"),d.s("The rest", "Rest")])
  end

  DRAWINGS["performance/modified-burke-ratio"] = lambda do |d|
    d.given(d.signed(["Drawdowns of a fund (%)", "Drawdowns of a fund (%)"],[-10.0, -5.0, -8.0],:v,:labels=>[d.s("First", "First"),d.s("Second", "Second"),d.s("Third", "Third")],:high=>d.s(150, 132)), [["Return: 9%", "Return: 9%"],:a], [["Risk free rate: 3%", "Risk free: 3%"],:o], [["Months: 21", "Months: 21"],:g])
  end

  DRAWINGS["performance/modified-jensen-alpha"] = lambda do |d|
    d.signed(["Alpha (%) and beta of two funds", "Alpha and beta, two funds"],[2.4, 1.2, 1.5, 0.5],[:a,:o,:b,:p],:labels=>[d.s("Fund A: alpha", "A: alpha"),d.s("Its beta", "Beta"),d.s("Fund B: alpha", "B: alpha"),d.s("Its beta", "Beta")])
  end

  DRAWINGS["performance/modified-treynor-ratio"] = lambda do |d|
    d.given(d.plot(["Return, for each level of market risk (%)", "Return, for each market risk (%)"],[-0.5, 22.0],[0.0, 11.5],[[:line,[[0,3],[22,10.333]],:m],[:line,[[0,9],[18,9]],:n,true],[:dot,0,3,:o,["Risk free: 3%", "3%"],:downright],[:dot,18,9,:a,["Portfolio: 9%", "9%"],:upleft]],:ticks=>[[0,["0", "0"]],[18,["18: beta times volatility", "18"]]]), [["Beta: 1.2", "Beta: 1.2"],:v], [["Volatility of the market: 15%", "Market: 15%"],:g])
  end

  DRAWINGS["performance/morningstar-risk"] = lambda do |d|
    d.given(d.pillars([["Calm fund", "Calm"],:t,[[8.2,:b,nil,["8.2%", "8.2%"]],[0.8,:n,nil,["0.8%", "0.8%"]]]],[["Volatile fund", "Volatile"],:t,[[6.5,:o,nil,["6.5%", "6.5%"]],[2.5,:n,nil,["Risk: 2.5%", "2.5%"]]]]), [["Return without risk aversion: 9%", "Without aversion: 9%"],:a], [["With risk aversion: 6.5%", "With aversion: 6.5%"],:o])
  end

  DRAWINGS["performance/morningstar-risk-adjusted-return-mrar"] = lambda do |d|
    d.given(d.signed(["Return above the risk free rate, by month (%)", "Excess return, by month (%)"],[3.0, -6.0, 5.0, 2.0],:a,:labels=>[d.s("Month 1", "1"),"2","3","4"]), [["Risk aversion: 2", "Risk aversion: 2"],:o], [["Months: 4", "Months: 4"],:v])
  end

  DRAWINGS["performance/probabilistic-adjusted-sortino-ratio"] = lambda do |d|
    d.given(d.plot(["Chance that the true ratio is above zero, by months of data (%)", "Chance, by months of data (%)"],[0.0, 122.0],[55.0, 101.0],[[:level,95,:n,["95%", "95%"]],[:line,[[6,61.813],[9,64.81],[12,67.214],[15,69.251],[18,71.029],[21,72.613],[24,74.043],[27,75.346],[30,76.543],[33,77.65],[36,78.677],[39,79.635],[42,80.531],[45,81.371],[48,82.162],[51,82.907],[54,83.611],[57,84.278],[60,84.909],[63,85.507],[66,86.076],[69,86.617],[72,87.132],[75,87.623],[78,88.091],[81,88.538],[84,88.965],[87,89.373],[90,89.763],[93,90.136],[96,90.493],[99,90.836],[102,91.164],[105,91.479],[108,91.781],[111,92.071],[114,92.349],[117,92.616],[120,92.873]],:m],[:dot,37,79.0033,:o,["37 months: 79%", "79%"],:downright]],:ticks=>[[6,["6", "6"]],[37,["37", "37"]],[120,["120 months", "120"]]]), [["Adjusted ratio: 0.14", "Adjusted: 0.14"],:a], [["Skewness: -0.5", "Skewness: -0.5"],:v], [["Kurtosis: 4", "Kurtosis: 4"],:g])
  end

  DRAWINGS["performance/probabilistic-momentum"] = lambda do |d|
    d.given(d.plot(["Return since the start, against the benchmark (%)", "Against the benchmark (%)"],[-1.0, 61.0],[-7.81, 9.53],[[:fill,[[0,0],[1,-0.974],[2,-1.988],[3,-3.577],[4,-5.466],[5,-5.004],[6,-4.265],[7,-3.296],[8,-2.871],[9,-3.722],[10,-2.419],[11,-1.313],[12,-1.435],[13,-1.902],[14,-2.981],[15,-1.187],[16,-1.769],[17,-2.025],[18,-2.2],[19,-3.359],[20,-3.517],[21,-2.559],[22,-4.425],[23,-5.205],[24,-4.658],[25,-5.441],[26,-5.6],[27,-6.653],[28,-6.417],[29,-6.423],[30,-5.026],[31,-4.673],[32,-4.285],[33,-4.102],[34,-3.817],[35,-3.903],[36,-3.915],[37,-2.386],[38,-1.644],[39,-2.397],[40,-2.02],[41,-0.273],[42,0.72],[43,1.486],[44,2.308],[45,2.248],[46,2.597],[47,2.786],[48,2.984],[49,2.965],[50,4],[51,3.701],[52,4.442],[53,3.175],[54,4.185],[55,4.278],[56,5.167],[57,6.461],[58,6.894],[59,7.793],[60,7.674],[60,2.274],[59,3.387],[58,2.678],[57,3.056],[56,2.546],[55,2.057],[54,1.925],[53,0.91],[52,2.133],[51,1.536],[50,1.425],[49,1.023],[48,0.544],[47,0.27],[46,0.618],[45,0.171],[44,0.937],[43,0.349],[42,0.497],[41,0.177],[40,-0.715],[39,-0.552],[38,0.189],[37,-0.486],[36,-1.598],[35,-1.384],[34,-1.303],[33,-1.687],[32,-1.52],[31,-1.157],[30,-0.74],[29,-2.148],[28,-1.96],[27,-1.867],[26,-1.49],[25,-1.736],[24,-2.101],[23,-2.528],[22,-1.902],[21,-1.615],[20,-2.062],[19,-1.99],[18,-0.9],[17,-1.146],[16,-1.372],[15,-1.072],[14,-2.063],[13,-1.909],[12,-2.436],[11,-1.525],[10,-1.36],[9,-2.279],[8,-1.927],[7,-3.22],[6,-3.102],[5,-3.725],[4,-3.63],[3,-2.191],[2,-1.277],[1,-0.407],[0,0]],:b],[:line,[[0,0],[1,-0.407],[2,-1.277],[3,-2.191],[4,-3.63],[5,-3.725],[6,-3.102],[7,-3.22],[8,-1.927],[9,-2.279],[10,-1.36],[11,-1.525],[12,-2.436],[13,-1.909],[14,-2.063],[15,-1.072],[16,-1.372],[17,-1.146],[18,-0.9],[19,-1.99],[20,-2.062],[21,-1.615],[22,-1.902],[23,-2.528],[24,-2.101],[25,-1.736],[26,-1.49],[27,-1.867],[28,-1.96],[29,-2.148],[30,-0.74],[31,-1.157],[32,-1.52],[33,-1.687],[34,-1.303],[35,-1.384],[36,-1.598],[37,-0.486],[38,0.189],[39,-0.552],[40,-0.715],[41,0.177],[42,0.497],[43,0.349],[44,0.937],[45,0.171],[46,0.618],[47,0.27],[48,0.544],[49,1.023],[50,1.425],[51,1.536],[52,2.133],[53,0.91],[54,1.925],[55,2.057],[56,2.546],[57,3.056],[58,2.678],[59,3.387],[60,2.274]],:n,true],[:line,[[0,0],[1,-0.974],[2,-1.988],[3,-3.577],[4,-5.466],[5,-5.004],[6,-4.265],[7,-3.296],[8,-2.871],[9,-3.722],[10,-2.419],[11,-1.313],[12,-1.435],[13,-1.902],[14,-2.981],[15,-1.187],[16,-1.769],[17,-2.025],[18,-2.2],[19,-3.359],[20,-3.517],[21,-2.559],[22,-4.425],[23,-5.205],[24,-4.658],[25,-5.441],[26,-5.6],[27,-6.653],[28,-6.417],[29,-6.423],[30,-5.026],[31,-4.673],[32,-4.285],[33,-4.102],[34,-3.817],[35,-3.903],[36,-3.915],[37,-2.386],[38,-1.644],[39,-2.397],[40,-2.02],[41,-0.273],[42,0.72],[43,1.486],[44,2.308],[45,2.248],[46,2.597],[47,2.786],[48,2.984],[49,2.965],[50,4],[51,3.701],[52,4.442],[53,3.175],[54,4.185],[55,4.278],[56,5.167],[57,6.461],[58,6.894],[59,7.793],[60,7.674]],:m]],:ticks=>[[0,["Start", "Start"]],[30,["30", "30"]],[60,["Day 61", "61"]]]), [["Lead over its swings: 0.15 a day", "Lead: 0.15 a day"],:a], [["Days: 61", "Days: 61"],:o])
  end

  DRAWINGS["performance/probabilistic-sortino-ratio"] = lambda do |d|
    d.given(d.plot(["Normal curve, with the area that is the probability", "Normal curve, with the area"],[-3.4, 3.4],[0.0, 0.46],[[:fill,[[-3.4,0],[-3.4,0.001],[-3.323,0.002],[-3.246,0.002],[-3.17,0.003],[-3.093,0.003],[-3.016,0.004],[-2.939,0.005],[-2.863,0.007],[-2.786,0.008],[-2.709,0.01],[-2.632,0.012],[-2.556,0.015],[-2.479,0.018],[-2.402,0.022],[-2.325,0.027],[-2.249,0.032],[-2.172,0.038],[-2.095,0.044],[-2.018,0.052],[-1.942,0.061],[-1.865,0.07],[-1.788,0.081],[-1.711,0.092],[-1.635,0.105],[-1.558,0.119],[-1.481,0.133],[-1.404,0.149],[-1.327,0.165],[-1.251,0.182],[-1.174,0.2],[-1.097,0.219],[-1.02,0.237],[-0.944,0.256],[-0.867,0.274],[-0.79,0.292],[-0.713,0.309],[-0.637,0.326],[-0.56,0.341],[-0.483,0.355],[-0.406,0.367],[-0.33,0.378],[-0.253,0.386],[-0.176,0.393],[-0.099,0.397],[-0.023,0.399],[0.054,0.398],[0.131,0.396],[0.208,0.39],[0.285,0.383],[0.361,0.374],[0.438,0.362],[0.515,0.349],[0.592,0.335],[0.668,0.319],[0.745,0.302],[0.822,0.285],[0.899,0.266],[0.975,0.248],[1.052,0.229],[1.129,0.211],[1.129,0]],:n],[:line,[[-3.4,0.001],[-3.315,0.002],[-3.23,0.002],[-3.145,0.003],[-3.06,0.004],[-2.975,0.005],[-2.89,0.006],[-2.805,0.008],[-2.72,0.01],[-2.635,0.012],[-2.55,0.015],[-2.465,0.019],[-2.38,0.023],[-2.295,0.029],[-2.21,0.035],[-2.125,0.042],[-2.04,0.05],[-1.955,0.059],[-1.87,0.069],[-1.785,0.081],[-1.7,0.094],[-1.615,0.108],[-1.53,0.124],[-1.445,0.14],[-1.36,0.158],[-1.275,0.177],[-1.19,0.197],[-1.105,0.217],[-1.02,0.237],[-0.935,0.258],[-0.85,0.278],[-0.765,0.298],[-0.68,0.317],[-0.595,0.334],[-0.51,0.35],[-0.425,0.364],[-0.34,0.377],[-0.255,0.386],[-0.17,0.393],[-0.085,0.398],[-0,0.399],[0.085,0.398],[0.17,0.393],[0.255,0.386],[0.34,0.377],[0.425,0.364],[0.51,0.35],[0.595,0.334],[0.68,0.317],[0.765,0.298],[0.85,0.278],[0.935,0.258],[1.02,0.237],[1.105,0.217],[1.19,0.197],[1.275,0.177],[1.36,0.158],[1.445,0.14],[1.53,0.124],[1.615,0.108],[1.7,0.094],[1.785,0.081],[1.87,0.069],[1.955,0.059],[2.04,0.05],[2.125,0.042],[2.21,0.035],[2.295,0.029],[2.38,0.023],[2.465,0.019],[2.55,0.015],[2.635,0.012],[2.72,0.01],[2.805,0.008],[2.89,0.006],[2.975,0.005],[3.06,0.004],[3.145,0.003],[3.23,0.002],[3.315,0.002],[3.4,0.001]],:m],[:text,-0.1,0.16,["87%", "87%"],:t,:mid]],:ticks=>[[-2,["-2", "-2"]],[0,["0", "0"]],[1.13,["1.13", "1.13"]]]), [["Sortino Ratio: 0.2", "Sortino: 0.2"],:a], [["Months: 37", "Months: 37"],:o], [["Skewness: -0.5", "Skewness: -0.5"],:v], [["Kurtosis: 4", "Kurtosis: 4"],:g])
  end

  DRAWINGS["performance/return-statistics"] = lambda do |d|
    d.given(d.signed(["Result of each of 20 trades (%)", "Result of 20 trades (%)"],[2.0, -1.0, 5.0, 3.0, -3.0, 1.0, 4.0, -2.0, -1.5, 3.0, 2.0, -2.5, 6.0, -1.0, 2.0, -3.0, 3.0, -2.0, 2.0, -2.0],[:o,:v,:o,:o,:v,:o,:o,:v,:v,:o,:o,:v,:o,:v,:o,:v,:o,:v,:o,:v],:labels=>["1","","","","","","","","","10","","","","","","","","","","20"],:levels=>[[3,:o,nil],[-2,:v,nil]],:show=>false), [["Win rate: 0.55", "Win rate: 0.55"],:a], [["Average win: 3%", "Average win: 3%"],:o], [["Average loss: -2%", "Average loss: -2%"],:v])
  end

  DRAWINGS["performance/risk-measure-ratio"] = lambda do |d|
    d.plot(["How often each daily return occurs", "How often each return occurs"],[-4.0, 4.2],[0.0, 0.37],[[:fill,[[-4,0],[-4,0.002],[-3.949,0.002],[-3.897,0.002],[-3.846,0.002],[-3.795,0.003],[-3.744,0.003],[-3.692,0.004],[-3.641,0.004],[-3.59,0.005],[-3.538,0.005],[-3.487,0.006],[-3.436,0.007],[-3.385,0.007],[-3.333,0.008],[-3.282,0.009],[-3.231,0.01],[-3.179,0.011],[-3.128,0.013],[-3.077,0.014],[-3.026,0.015],[-2.974,0.017],[-2.923,0.019],[-2.872,0.021],[-2.821,0.023],[-2.769,0.025],[-2.718,0.027],[-2.667,0.03],[-2.615,0.033],[-2.564,0.036],[-2.513,0.039],[-2.462,0.042],[-2.41,0.046],[-2.359,0.05],[-2.308,0.054],[-2.256,0.058],[-2.205,0.063],[-2.154,0.067],[-2.103,0.072],[-2.051,0.078],[-2,0.083],[-2,0]],:p],[:line,[[-4,0.002],[-3.897,0.002],[-3.795,0.003],[-3.692,0.004],[-3.59,0.005],[-3.487,0.006],[-3.385,0.007],[-3.283,0.009],[-3.18,0.011],[-3.078,0.014],[-2.975,0.017],[-2.873,0.021],[-2.77,0.025],[-2.667,0.03],[-2.565,0.036],[-2.463,0.042],[-2.36,0.05],[-2.258,0.058],[-2.155,0.067],[-2.053,0.078],[-1.95,0.089],[-1.848,0.101],[-1.745,0.114],[-1.643,0.128],[-1.54,0.142],[-1.438,0.157],[-1.335,0.173],[-1.233,0.189],[-1.13,0.204],[-1.028,0.22],[-0.925,0.235],[-0.823,0.25],[-0.72,0.264],[-0.618,0.277],[-0.515,0.288],[-0.413,0.298],[-0.31,0.306],[-0.208,0.312],[-0.105,0.317],[-0.003,0.319],[0.1,0.319],[0.202,0.317],[0.305,0.313],[0.407,0.306],[0.51,0.298],[0.612,0.288],[0.715,0.277],[0.817,0.264],[0.92,0.251],[1.022,0.236],[1.125,0.22],[1.228,0.205],[1.33,0.189],[1.433,0.173],[1.535,0.158],[1.637,0.142],[1.74,0.128],[1.842,0.114],[1.945,0.101],[2.047,0.089],[2.15,0.078],[2.252,0.068],[2.355,0.058],[2.457,0.05],[2.56,0.043],[2.662,0.036],[2.765,0.03],[2.867,0.025],[2.97,0.021],[3.072,0.017],[3.175,0.014],[3.277,0.011],[3.38,0.009],[3.482,0.007],[3.585,0.006],[3.687,0.005],[3.79,0.004],[3.892,0.003],[3.995,0.002],[4.098,0.002],[4.2,0.001]],:m],[:line,[[0.05,0],[0.05,0.319]],:a],[:text,0.2,0.05,["Average: 0.05%", "0.05%"],:a,:start],[:text,-2.2,0.1,["Value at Risk: 2%", "VaR: 2%"],:o,:end]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]])
  end

  DRAWINGS["performance/smart-sortino-ratio"] = lambda do |d|
    d.given(d.plot(["Value of two funds with the same Sortino Ratio", "Two funds, same Sortino"],[-0.3, 24.3],[96.0, 121.0],[[:line,[[0,100],[1,100.5],[2,101.4],[3,102.6],[4,103.9],[5,105],[6,105.6],[7,105.7],[8,105.5],[9,105.4],[10,105.8],[11,106.7],[12,108],[13,109.5],[14,110.9],[15,111.8],[16,112.1],[17,112],[18,111.9],[19,112.2],[20,113.1],[21,114.4],[22,115.9],[23,117.2],[24,118]],:a],[:line,[[0,100],[1,102],[2,100.3],[3,103.2],[4,102.1],[5,104.8],[6,103.6],[7,106.5],[8,104.4],[9,107.4],[10,105.6],[11,108.4],[12,107.3],[13,110.3],[14,108.6],[15,111.5],[16,109.8],[17,112.6],[18,111.2],[19,114.3],[20,112.4],[21,115.2],[22,114],[23,117],[24,118]],:n,true]],:ticks=>[[0,["Start", "Start"]],[12,["Month 12", "12"]],[24,["Month 24", "24"]]]), [["Sortino Ratio: 1.2", "Sortino: 1.2"],:a], [["Link between months: 0.3", "Link: 0.3"],:o], [["Months: 12", "Months: 12"],:v])
  end

  DRAWINGS["performance/strategy-risk"] = lambda do |d|
    d.given(d.plot(["Share of winning bets in a year of 250 bets", "Winning bets in a year"],[0.44, 0.68],[0.0, 14.5],[[:fill,[[0.44,0],[0.44,0.009],[0.442,0.011],[0.444,0.014],[0.446,0.018],[0.448,0.022],[0.45,0.028],[0.452,0.035],[0.454,0.044],[0.456,0.055],[0.458,0.068],[0.461,0.084],[0.463,0.103],[0.465,0.126],[0.467,0.153],[0.469,0.185],[0.471,0.224],[0.473,0.269],[0.475,0.322],[0.477,0.383],[0.479,0.455],[0.481,0.537],[0.483,0.632],[0.485,0.74],[0.487,0.862],[0.489,1.001],[0.491,1.158],[0.493,1.333],[0.495,1.528],[0.497,1.744],[0.499,1.983],[0.502,2.244],[0.504,2.529],[0.506,2.838],[0.508,3.171],[0.51,3.529],[0.512,3.909],[0.514,4.313],[0.516,4.737],[0.518,5.182],[0.52,5.643],[0.52,0]],:e],[:line,[[0.44,0.009],[0.443,0.012],[0.446,0.017],[0.449,0.025],[0.452,0.034],[0.455,0.047],[0.458,0.065],[0.461,0.088],[0.464,0.118],[0.467,0.158],[0.47,0.209],[0.473,0.273],[0.476,0.354],[0.479,0.456],[0.482,0.58],[0.485,0.732],[0.488,0.916],[0.491,1.135],[0.494,1.394],[0.497,1.697],[0.5,2.046],[0.503,2.445],[0.506,2.895],[0.509,3.396],[0.512,3.949],[0.515,4.549],[0.518,5.193],[0.521,5.874],[0.524,6.585],[0.527,7.314],[0.53,8.05],[0.533,8.779],[0.536,9.488],[0.539,10.16],[0.542,10.781],[0.545,11.337],[0.548,11.812],[0.551,12.196],[0.554,12.478],[0.557,12.65],[0.56,12.707],[0.563,12.65],[0.566,12.478],[0.569,12.196],[0.572,11.812],[0.575,11.337],[0.578,10.781],[0.581,10.16],[0.584,9.488],[0.587,8.779],[0.59,8.05],[0.593,7.314],[0.596,6.585],[0.599,5.874],[0.602,5.193],[0.605,4.549],[0.608,3.949],[0.611,3.396],[0.614,2.895],[0.617,2.445],[0.62,2.046],[0.623,1.697],[0.626,1.394],[0.629,1.135],[0.632,0.916],[0.635,0.732],[0.638,0.58],[0.641,0.456],[0.644,0.354],[0.647,0.273],[0.65,0.209],[0.653,0.158],[0.656,0.118],[0.659,0.088],[0.662,0.065],[0.665,0.047],[0.668,0.034],[0.671,0.025],[0.674,0.017],[0.677,0.012],[0.68,0.009]],:m]],:ticks=>[[0.52,["Needed: 52%", "52%"]],[0.56,["Expected: 56%", "56%"]],[0.65,["65%", "65%"]]]), [["Needed share: 0.52", "Needed: 0.52"],:a], [["Expected share: 0.56", "Expected: 0.56"],:o], [["Bets: 250", "Bets: 250"],:v])
  end

  DRAWINGS["performance/beta"] = lambda do |d|
    d.given(d.plot(["Return of the stock, for each return of the market (%)", "Stock, for the market (%)"],[-3.2, 3.6],[-4.4, 5.0],[[:level,0,:n,nil],[:dots,[[2,2.9],[-1.5,-1.6],[1,1],[-0.5,-0.8],[1.5,2.2],[-2.5,-3.2],[0.5,1.1],[3,3.6],[1.2,1.4],[-2,-2.3]],:n],[:line,[[-3,-3.648],[3.4,4.333]],:m],[:text,1.15,3.9,["Slope: 1.25", "1.25"],:m,:end]],:ticks=>[[-2.5,["-2.5%", "-2.5%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["How the two move together: 4.15", "Together: 4.15"],:a], [["How the market moves: 3.33", "Market: 3.33"],:o])
  end

  DRAWINGS["performance/sharpe-ratio"] = lambda do |d|
    d.given(d.plot(["Return above the risk free rate, over a year (%)", "Return above the risk free rate (%)"],[-0.3, 14.3],[-8.0, 13.0],[[:line,[[0,0],[1,4],[2,-1.5],[3,-6],[4,1],[5,7.5],[6,2],[7,-4],[8,4],[9,10],[10,3],[11,-1],[12,5],[13,11],[14,6]],:o],[:line,[[0,0],[14,6]],:v]],:ticks=>[[0,["Start of the year", "Start"]],[14,["End", "End"]]]), [["Average: 6%", "Average: 6%"],:v], [["Volatility: 12%", "Volatility: 12%"],:o])
  end
end
