# Plain diagrams for the risk pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}
  # twenty daily returns from the worst to the best, eight in time order, and eight with one large fall
  D20 = [-4.0, -3.0, -1.8, -1.5, -1.1, -0.8, -0.6, -0.3, -0.1, 0.2, 0.3, 0.5, 0.6, 0.8, 1.0, 1.2, 1.5, 1.9, 2.4, 3.2].freeze
  E8 = [1.2, -0.8, 0.4, 2.0, -1.6, 0.0, 0.8, -0.4].freeze
  F8 = [1.0, 0.6, 0.4, 0.8, 0.2, -0.2, 0.6, -3.4].freeze
  # the value of a fund over twenty days and its fall below the highest value so far
  VALUE = [100, 102.0, 105.1, 100.9, 97.8, 98.8, 100.8, 104.8, 105.9, 103.7, 97.5, 94.6, 96.5, 99.4, 101.4, 100.4, 102.4, 105.4, 109.7, 110.8, 111.9].freeze
  FALLS = [0, 0, -4.0, -6.9, -5.9, -4.1, -0.2, 0, -2.0, -7.9, -10.6, -8.9, -6.1, -4.2, -5.2, -3.3, -0.4, 0, 0, 0].freeze
  # a value that peaks on day 5, is lowest on day 9 and back on day 14
  TRIP = [100, 106, 104, 112, 118, 124, 116, 108, 100, 93, 98, 104, 110, 117, 124].each_with_index.map { |v, i| [i, v] }.freeze
  # the smoothed density of the twenty returns, at most about 1
  KERNEL = ->(v) { D20.sum { |r| Math.exp(-((v - r) / 0.8)**2 / 2) } / 5.6 }

  DRAWINGS["risk/autocorrelation-acf"] = lambda do |d|
    d.correlogram([-0.45, -0.35, 0.62, -0.28, -0.1], 0.69, [:a, :b, :b, :b, :b], [["Return of a day, against", "Return of a day, against"], :a], [["the return 1 to 5 days later", "the return 1 to 5 days later"], :o], [["Average: 0.2%", "Average: 0.2%"], :v])
  end

  DRAWINGS["risk/component-value-at-risk"] = lambda do |d|
    d.given(d.share(["Value at Risk of the portfolio: 3%", "Portfolio VaR: 3%"], [1.8, :a, ["Technology", "Tech"], "1.8%"], [0.5, :o, ["Banks", "Banks"], "0.5%"], [0.4, :v, ["Energy", "Oil"], "0.4%"], [0.3, :g, ["Bonds", "Bonds"], "0.3%"], :tone => :m), ["Bonds: 0.3%", :g])
  end

  DRAWINGS["risk/copula-parameters"] = lambda do |d|
    d.given(d.plot(["Rank of share B", "Rank of share B"], [0, 1], [0, 1.02], [[:line, [[0, 0], [1, 1]], :m, true], [:dots, [2, 1, 5, 3, 4, 9, 6, 7, 11, 8, 12, 10, 16, 13, 14, 19, 15, 20, 17, 18].each_with_index.map { |v, i| [(i + 1) / 21.0, v / 21.0] }, :m], ], :xname => ["Rank of share A", "Rank of share A"], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"]]), [["One day each", "One day"], :m, :dot], [["Equal ranks", "Equal ranks"], :m, :dash], ["Ranks of A, as normal scores", :a], ["Ranks of B, as normal scores", :o])
  end

  DRAWINGS["risk/corwin-schultz-spread"] = lambda do |d|
    d.signed(["Spread estimated from each pair of days (%)", "Spread from each pair of days (%)"], [0.8, 0.2, 0, 0.6, 0.4], :a, :labels => ["1-2", "2-3", "3-4", "4-5", "5-6"], :levels => [[0.4, :m]], :notes => [[0.45, 0.45, ["Average: 0.4", "Average: 0.4"], :m]])
  end

  DRAWINGS["risk/downside-deviation"] = lambda do |d|
    d.signed(["Eight daily returns (%)", "Eight daily returns (%)"], E8, E8.map { |v| v.negative? ? :o : :n }, :notes => [[0.99, 1.85, ["Divided by all 8 days", "Divided by all 8 days"], :v, :end]])
  end

  DRAWINGS["risk/drawdown-series"] = lambda do |d|
    d.plot(["Value of the investment", "Value"], [0, 14], [86, 133], [[:fill, TRIP + (0..14).map { |i| [i, TRIP[0..i].map(&:last).max] }.reverse, :m], [:line, (0..14).map { |i| [i, TRIP[0..i].map(&:last).max] }, :o, true], [:line, TRIP, :a], [:dot, 9, 124, :o, ["Highest so far: 124", "High: 124"], :up], [:dot, 9, 93, :a, ["Day 9: 93", "Day 9: 93"], :downright], [:gap, 9, 93, 124, :m, ["-25%", "-25%"], :right]], :ticks => [[0, "0"], [5, "5"], [9, "9"], [14, ["Day 14", "14"]]])
  end

  DRAWINGS["risk/drawdown-statistics"] = lambda do |d|
    d.plot(["Fall below the highest value (%)", "Fall below the high (%)"], [0, 12], [-30, 4], [[:line, [[0, 0], [2, 0], [3, -6], [4, -13], [5, -19], [6, -25], [7, -22], [8, -18], [9, -19], [10, -14], [12, -10]], :m], [:line, [[6, -25], [12, -25]], :o, true], [:gap, 12, -25, -10, :m, ["60% recovered", "60%"], :left], [:dot, 6, -25, :o, ["Deepest: -25%", "Deepest: -25%"], :left], [:dot, 12, -10, :a, ["Today: -10%", "Today: -10%"], :upleft]], :zero => true)
  end

  DRAWINGS["risk/fat-tails"] = lambda do |d|
    d.tails(5, 1.0, ["Standard deviations", "Standard deviations"], [[-4, "-4"], [-2, "-2"], [0, "0"], [2, "2"], [4, "4"]], [[-4, "-4"], [-3, "-3"]], [["Fat tails, a kurtosis of 5", "Fat tails, a kurtosis of 5"], :a, :line], [["Normal, a kurtosis of 3", "Normal, a kurtosis of 3"], :m, :dash], [["More extreme days than normal", "More extreme days than normal"], :e, :bar])
  end

  DRAWINGS["risk/garch-parameters"] = lambda do |d|
    d.ranking([[0.88, :a, ["Beta: yesterday's variance", "Beta"]], [0.08, :o, ["Alpha: the last shock", "Alpha"]], [0.04, :g, ["Long-run variance", "Long run"]]], ["Weights in the variance of today", "Weights in today's variance"])
  end

  DRAWINGS["risk/garch-volatility-forecast"] = lambda do |d|
    d.plot(["Forecast of the variance", "Forecast of the variance"], [1, 60], [1.0, 3.05], [[:level, 1.25, :a], [:text, 36, 1.08, ["Long-run level: 1.25", "Long run: 1.25"], :a], [:line, ->(h) { 1.25 + 1.6 * 0.96**(h - 1) }, :v], [:at, 10, :g, ["10 days", "10 days"]], [:dot, 1, 2.85, :o, ["Tomorrow: 2.85", "2.85"], :upright], [:dot, 10, 2.358, :m, ["Day 10: 2.36", "2.36"], :upright], [:text, 24, 2.1, ["Distance to the long-run level: 4% less each day", "Distance: 4% less a day"], :v, :start]], :ticks => [[30, "30"], [60, ["60 days", "60"]]])
  end

  DRAWINGS["risk/gini-mean-difference-gmd"] = lambda do |d|
    d.given(d.plot(["The six pairs of four returns (%)", "Six pairs of four returns (%)"], [0.5, 6.5], [-2.3, 2.7], [*[[2.0, 0.8], [2.0, -0.4], [2.0, -1.6], [0.8, -0.4], [0.8, -1.6], [-0.4, -1.6]].each_with_index.flat_map { |(p, q), i| [[:gap, i + 1, q, p, :m, (p - q).round(1).to_s, :right], [:dot, i + 1, p, :a], [:dot, i + 1, q, :o]] }, [:text, 6.45, 1.9, ["The higher return of the pair", "Higher"], :a, :end], [:text, 0.55, -1.9, ["The lower one", "Lower"], :o, :start]]), [["The higher return of each pair", "Higher return"], :a, :dot], [["The lower return", "Lower return"], :o, :dot], [["Difference of the pair", "Difference of the pair"], :m, :line], ["Returns: 4", :v])
  end

  DRAWINGS["risk/hasbrouck-lambda"] = lambda do |d|
    d.signed(["Return, times its sign and the root of the volume", "Return, sign and root of volume"], E8.zip([50, 40, 60, 30, 80, 20, 45, 55]).map { |r, v| (r.abs * Math.sqrt(v)).round(1) }, :m, :labels => E8.map { |v| "#{v}%" }, :xname => ["Return of each day (%)", "Return (%)"], :notes => [[0.99, 14.2, ["Return: 1.2% on the first day", "Return: 1.2%"], :a, :end], [0.99, 11.9, ["More buyers than sellers: sign 1", "More buyers: sign 1"], :v, :end], [0.99, 9.6, ["Dollars traded that day: 50 million", "Traded: 50 million"], :o, :end]])
  end

  DRAWINGS["risk/higher-moment-coherent-risk-hmcr"] = lambda do |d|
    d.given(d.plot(["The measure for each level (%)", "The measure for each level (%)"], [0, 4], [3.5, 5.3], [[:line, ->(c) { c + 4 * Math.sqrt(D20.sum { |r| [-r - c, 0].max**2 } / 20) }, :m], [:line, [[2.86, 3.5], [2.86, 3.89]], :a, true], [:dot, 2.86, 3.89, :a, ["Level of 2.86: 3.89", "Level 2.86: 3.89"], :up], [:text, 3.95, 5.1, ["Curve: risk at each level", "Curve: risk"], :m, :end], [:text, 3.95, 4.82, ["Worst 25% of days: the tail", "Worst 25%"], :v, :end]], :ticks => [[0, "0"], [1, "1"], [2, "2"], [2.86, "2.86"], [4, "4"]]), ["Size of the losses beyond the level: 0.258", :o])
  end

  DRAWINGS["risk/marginal-expected-shortfall-mes"] = lambda do |d|
    d.plot(["Return of the firm (%)", "Return of the firm (%)"], [-4.6, 3.8], [-4.4, 4.2], [[:line, [[-2.4, -4.4], [-2.4, 4.2]], :v, true], [:dots, D20.drop(2).zip([-1.2, -2.0, 0.3, -1.4, 0.2, -0.9, 0.5, -0.4, 1.1, -0.3, 1.0, 0.4, 1.6, 0.5, 2.1, 1.3, 1.8, 3.0]), :n], [:dot, -4.0, -3.2, :o, ["-3.2", "-3.2"], :upright], [:dot, -3.0, -2.0, :o, ["-2.0", "-2.0"], :up], [:text, -2.55, 3.4, ["The market's 2 worst days", "2 worst|days"], :v, :end]], :xname => ["Return of the market (%)", "Return of the market (%)"], :zero => true)
  end

  DRAWINGS["risk/maximum-drawdown-duration"] = lambda do |d|
    d.plot(["Value of the investment", "Value"], [0, 14], [86, 133], [[:fill, [[5, 86], [5, 124], [6, 116], [7, 108], [8, 100], [9, 93], [9, 86]], :m], [:line, TRIP, :m], [:at, 5, :a, ["Day 5", "Day 5"]], [:at, 9, :o, ["Day 9", "Day 9"]], [:dot, 5, 124, :a, ["Peak", "Peak"], :upleft], [:dot, 9, 93, :o, ["Bottom", "Bottom"], :right]], :ticks => [[0, "0"], [14, ["Day 14", "14"]]])
  end

  DRAWINGS["risk/maximum-drawdown-mdd"] = lambda do |d|
    d.plot(["Value of the investment", "Value"], [0, 12], [74, 129], [[:line, [[0, 100], [2, 109], [3, 106], [5, 120], [6, 111], [7, 98], [8, 84], [9, 92], [10, 97], [12, 115]], :m], [:line, [[5, 120], [8, 120]], :o, true], [:gap, 8, 84, 120, :v, ["Drawdown: -30%", "-30%"], :right], [:dot, 5, 120, :o, ["Peak: 120", "Peak: 120"], :upleft], [:dot, 8, 84, :a, ["Bottom: 84", "Bottom: 84"], :downleft]])
  end

  DRAWINGS["risk/maximum-drawdown-recovery-time"] = lambda do |d|
    d.plot(["Fall below the highest value so far (%)", "Fall below the high (%)"], [0, 14], [-30, 5], [[:fill, [[9, 0], [9, -25], [10, -21], [11, -16.1], [12, -11.3], [13, -5.6], [14, 0]], :m], [:line, [[0, 0], [1, 0], [2, -1.9], [3, 0], [5, 0], [6, -6.5], [7, -12.9], [8, -19.4], [9, -25], [10, -21], [11, -16.1], [12, -11.3], [13, -5.6], [14, 0]], :m], [:at, 9, :a, ["Day 9", "Day 9"]], [:at, 14, :o, ["Day 14", "Day 14"]], [:dot, 9, -25, :a, ["Bottom: -25", "Bottom: -25"], :left], [:dot, 14, 0, :o, ["Back at the high", "Back"], :upleft]], :ticks => [[0, "0"]])
  end

  DRAWINGS["risk/mean-absolute-deviation-mad"] = lambda do |d|
    d.given(d.plot(["Eight daily returns and their average (%)", "Eight daily returns (%)"], [0.5, 8.5], [-2.6, 2.6], [[:line, [[0.5, 0.2], [8.5, 0.2]], :o], *E8.each_with_index.map { |v, i| [:gap, i + 1, 0.2, v, :m] }, *E8.each_with_index.map { |v, i| [:dot, i + 1, v, :a, v.to_s, v > 0.2 ? :up : :down] }, [:text, 6.6, 1.9, ["Average: 0.2", "Average: 0.2"], :o]], :ticks => [[1, ["Day 1", "1"]], [8, ["8 days", "8 days"]]]), ["Returns: 8", :v])
  end

  DRAWINGS["risk/mean-excess-function"] = lambda do |d|
    dots = [[0, 0.905], [0.25, 0.925], [0.5, 0.995], [0.75, 1.12], [1.25, 1.325], [1.5, 1.433], [1.75, 1.183], [2, 1.5]]
    d.given(d.plot(["Excess", "Excess"], [-0.15, 2.3], [0, 1.85], [[:line, [[0, 0.88], [2.1, 1.53]], :n, true], [:line, [[1, 0], [1, 1.28]], :a, true], [:dots, dots, :m], [:dot, 1, 1.28, :a], [:text, 1, 1.62, ["At 1%: 1.28% on average", "At 1%: 1.28% on average"], :a], [:text, 2.25, 0.3, ["Rising line: a fat tail", "Rising: a fat tail"], :m, :end]], :ticks => [[0, "0%"], [0.5, "0.5%"], [1, "1%"], [1.5, "1.5%"], [2, "2%"]], :xname => ["Threshold", "Threshold"]), [["Average loss beyond each threshold", "Average loss beyond a threshold"], :m, :dot], [["Beyond 1%: 6.4 points in total", "Beyond 1%: 6.4 points"], :a], [["5 losses", "5 losses"], :o])
  end

  DRAWINGS["risk/news-impact-curve"] = lambda do |d|
    d.plot(["Variance of the next day for each shock", "Next day's variance"], [-3, 3], [1.0, 2.0], [[:line, ->(z) { 1.25 * Math.exp(0.3 * (-0.1 * z + 0.07 * (z * z - 1))) }, :o], [:level, 1.25, :a], [:text, 2.95, 1.11, ["Long-run variance: 1.25", "Long run: 1.25"], :a, :end], [:line, [[-2, 1.0], [-2, 1.414]], :e, true], [:dot, -2, 1.414, :e, ["A shock of -2: 1.41", "Shock of -2: 1.41"], :upright], [:text, 2.95, 1.88, ["Weight of the shock: 0.3", "Weight of the shock: 0.3"], :o, :end], [:text, 2.95, 1.76, ["Effect of the sign: -0.1", "Effect of the sign: -0.1"], :v, :end], [:text, 2.95, 1.64, ["Effect of the squared shock: 0.07", "Effect of the squared shock: 0.07"], :g, :end]], :ticks => [[-3, "-3"], [-2, "-2"], [0, "0"], [3, "3"]], :xname => nil)
  end

  DRAWINGS["risk/pain-index"] = lambda do |d|
    d.given(d.plot(["Depth below the highest value so far (%)", "Depth below the high (%)"], [1, 20], [0, 12], [[:fill, [[1, 0]] + FALLS.each_with_index.map { |v, i| [i + 1, -v] } + [[20, 0]], :o], [:line, FALLS.each_with_index.map { |v, i| [i + 1, -v] }, :o], [:level, 3.5, :m, ["Average depth: 3.5%", "Average: 3.5%"]], [:text, 1.2, 10.8, ["Sum of the depths: 69.7 points", "Sum: 69.7"], :o, :start]], :ticks => [[1, ["Day 1", "1"]], [20, ["20 days", "20 days"]]]), ["Days: 20", :v])
  end

  DRAWINGS["risk/partial-moments"] = lambda do |d|
    d.signed(["Shortfall below 0%, squared", "Shortfall below 0%, squared"], E8.map { |v| ([-v, 0].max**2).round(2) }, :o, :labels => E8.map { |v| "#{v}%" }, :notes => [[0.02, 2.4, ["Order 2: each shortfall is squared", "Order 2"], :v, :start], [0.02, 2.0, ["Eight days, averaged", "Eight days"], :g, :start]])
  end

  DRAWINGS["risk/price-impact"] = lambda do |d|
    d.given(d.plot(["Change of the price (dollars)", "Price change (dollars)"], [-4, 5], [-0.62, 0.72], [[:line, [[-4, -0.537], [5, 0.671]], :m, true], [:dots, [[2, 0.3], [4, 0.5], [1, 0.1]], :g], [:dots, [[-1, -0.2], [-3, -0.4], [-2, -0.3]], :o], [:text, 1.2, -0.1, ["Bought: direction is +1", "Bought: +1"], :g, :start], [:text, -1.2, 0.12, ["Sold: direction is -1", "Sold: -1"], :o, :end], [:text, 4.95, -0.5, ["Net volume: buys minus sells", "Buys less sells"], :v, :end]], :zero => :both, :xname => ["Net volume (million shares)", "Net volume (millions)"]), [["The price change per million shares, the slope", "Slope"], :m, :dash], [["Buys and sells, one per day", "Days"], :a, :dot])
  end

  DRAWINGS["risk/realized-variance"] = lambda do |d|
    d.flow([0.16, :a, ["9:30", "9:30"]], [0.36, :a, ["10:30", "10:30"]], [0.81, :a, ["11:30", "11:30"]], [0.04, :a, ["12:30", "12:30"]], [0.25, :a, ["13:30", "13:30"]], [0.09, :a, ["14:30", "14:30"]], [nil, :m, ["The day", "Day"]])
  end

  DRAWINGS["risk/return-distribution"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 0, [[1.2, ["Bin of 1.25%: 43 days", "Bin 6: 43 days"], :a]], [["Number of days in each bin", "Number of days in each bin"], :m, :bar], [["Each bin is 0.2 points wide", "Each bin is 0.2 points wide"], :o], rest: :n, pick: 6)
  end

  DRAWINGS["risk/return-to-turnover-ratio"] = lambda do |d|
    d.signed(["Return and turnover of two days (%)", "Return and turnover (%)"], [1.2, 0.5, 0.8, 0.4], [:a, :o, :a, :o], :labels => [["Return, day 1", "Return 1"], ["Turnover, day 1", "Turn. 1"], ["Return, day 2", "Return 2"], ["Turnover, day 2", "Turn. 2"]].map { |l| d.s(*l) })
  end

  DRAWINGS["risk/roll-spread"] = lambda do |d|
    d.plot(["Price of twelve trades", "Price of twelve trades"], [1, 12], [99.78, 100.24], [[:level, 100.1, :m, ["Ask: 100.1", "Ask: 100.1"], :start], [:line, [[1, 99.9], [12, 99.9]], :m, true], [:text, 1, 99.83, ["Bid: 99.9", "Bid: 99.9"], :m, :start], [:line, [100.1, 99.9, 99.9, 100.1, 99.9, 100.1, 100.1, 99.9, 100.1, 99.9, 99.9, 100.1].each_with_index.map { |v, i| [i + 1, v] }, :m], [:line, [[4, 100.1], [5, 99.9]], :o], [:line, [[5, 99.9], [6, 100.1]], :a], [:text, 5.4, 99.83, ["Move from bid to ask and back", "Move from bid to ask and back"], :a, :start], [:text, 4.8, 100.17, ["Previous move: -0.2", "Before: -0.2"], :o, :mid]], :ticks => [[1, ["Trade 1", "1"]], [12, "12"]])
  end

  DRAWINGS["risk/semi-deviation"] = lambda do |d|
    d.given(d.signed(["Distance of each return from the average of 0.2 (points)", "Distance from the average of 0.2"], E8.map { |v| (v - 0.2).round(1) }, E8.map { |v| v < 0.2 ? :o : :n }, :notes => [[0.99, 1.65, ["Divided by 8 days less one: 7", "Divided by 7"], :v, :end]]), [["Bars: each day's distance from the average of 0.2", "Bars: distance from 0.2"], :n, :bar], [["The days below the average", "Below average"], :o, :bar])
  end

  DRAWINGS["risk/share-turnover"] = lambda do |d|
    d.share(["Share turnover over the week: 12%", "Turnover over the week: 12%"], [3, :a, ["Monday", "Mon"], "3%"], [2, :a, ["Tuesday", "Tue"], "2%"], [4, :a, ["Wednesday", "Wed"], "4%"], [1, :a, ["Thu", "Thu"], "1%"], [2, :a, ["Friday", "Fri"], "2%"])
  end

  DRAWINGS["risk/skewness"] = lambda do |d|
    d.leaning([-2.8, -1.4, -0.2, 0.4, 0.6, 1.0, 1.2, 1.2], 1.43, -1.31, [-5.2, 3.2], [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"]], [-3.1, 0.4, ["Long tail of losses", "Long tail|of losses"]], [["A daily return", "A daily return"], :a, :dot], [["Standard deviation: 1.43%", "Std. deviation: 1.43%"], :v, :line], [["8 returns", "8 returns"], :g], spread: ["1.43%", "1.43%"])
  end

  DRAWINGS["risk/tail-dependence-coefficient"] = lambda do |d|
    d.plot(["Return of share B (%)", "Return of share B (%)"], [-5, 4], [-5, 4.4], [[:fill, [[-5, -5], [-2.2, -5], [-2.2, 4.4], [-5, 4.4]], :a], [:fill, [[-5, -5], [-2.2, -5], [-2.2, -1.9], [-5, -1.9]], :o], [:dots, (0..35).map { |i| x = -1.9 + i * 0.15; [x, 0.7 * x + 1.5 * Math.sin(i * 2.4)] }, :n], [:dots, [[-4.2, -3.6], [-3.3, -2.4], [-2.6, -4.1]], :o], [:dots, [[-2.8, -0.6]], :a], [:text, -4.9, 3.4, ["Share A's 4 worst days, shaded", "A's 4 worst"], :a, :start], [:text, -2.05, -4.6, ["Share B also in its worst tenth: 3 days", "B also: 3"], :o, :start]], :xname => ["Return of share A (%)", "Return of share A (%)"])
  end

  DRAWINGS["risk/tail-ratio"] = lambda do |d|
    curve = d.lopsided(-0.04, 1.515, -0.5)
    line = (0..80).map { |i| [-5.5 + i * 0.125, curve.(-5.5 + i * 0.125)] }
    top = line.map(&:last).max
    line = line.map { |v, y| [v, y / top] }
    cut = ->(a, b) { q = (0..40).map { |i| v = a + (b - a) * i / 40.0; [v, curve.(v) / top] }; [[a, 0], *q, [b, 0]] }
    d.plot(["Returns", "Returns"], [-5.5, 4.5], [0, 1.1], [[:fill, cut.(-5.5, -2.72), :o], [:fill, cut.(2.22, 4.5), :a], [:line, line, :m], [:line, [[-2.72, 0], [-2.72, 0.42]], :o, true], [:line, [[2.22, 0], [2.22, 0.42]], :a, true], [:text, -2.8, 0.46, ["Worst 5%: below -2.72%", "Worst 5%:|below -2.72%"], :o, :end], [:text, 2.3, 0.46, ["Best 5%: above 2.22%", "Best 5%:|above 2.22%"], :a, :start]], :ticks => [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"], [4, "4%"]], :xname => ["Daily return", "Daily return"])
  end

  DRAWINGS["risk/ulcer-index-ui"] = lambda do |d|
    d.given(d.plot(["Value of a fund over twenty days", "Value over twenty days"], [0, 20], [90, 116], [[:fill, VALUE.each_with_index.map { |v, i| [i, v] } + (0..20).map { |i| [i, VALUE[0..i].max] }.reverse, :m], [:line, (0..20).map { |i| [i, VALUE[0..i].max] }, :o, true], [:line, VALUE.each_with_index.map { |v, i| [i, v] }, :a], [:dot, 11, 94.6, :a, ["Day 11: 94.6", "94.6"], :downright], [:dot, 11, 105.9, :o, ["Highest so far: 105.9", "High: 105.9"], :up]], :ticks => [[0, "0"], [11, "11"], [20, ["20 days", "20"]]]), ["Averaged over 20 days", :v])
  end

  DRAWINGS["risk/upside-deviation"] = lambda do |d|
    d.signed(["Eight daily returns (%)", "Eight daily returns (%)"], E8, E8.map { |v| v.positive? ? :a : :n }, :notes => [[0.99, -1.4, ["Divided by all 8 days", "Over 8 days"], :v, :end]])
  end

  DRAWINGS["risk/variance"] = lambda do |d|
    u = [(d.w - 30) / 5.3, d.s(92, 60)].min
    mid = 8 + 1.8 * u
    base = 40 + 1.8 * u
    [-1.8, -1.0, -0.6, -0.2, 1.8, 1.0, 0.6, 0.2].each do |v|
      size = v.abs * u
      d.shape([[mid, base], [mid + v * u, base], [mid + v * u, base - size], [mid, base - size]], "f-m")
      d.path("M#{(mid + v * u).round(1)} #{base.round(1)}V#{(base - size).round(1)}H#{mid.round(1)}", "p-m", :width => 1.5)
      d.circle(mid + v * u, base, d.s(6, 4.5), "u-m")
    end
    d.line(0, base, mid + 1.8 * u + 8, base, "l")
    d.line(mid, 30, mid, base + 8, "s-t dash")
    d.lab(mid, 22, ["Average return: 0.2%", "Average: 0.2%"], :t)
    [[-1.8, "-1.6%"], [1.8, "2%"]].each { |v, l| d.lab(mid + v * u, base + 24, l, :m, v.negative? ? :start : :mid) }
    side = 1.1515 * u
    x = mid + 1.8 * u + 0.45 * u
    d.bar(x, base - side, side, side, "u-a")
    d.lab(x + side / 2, base + 24, ["Their average: 1.33", "Average: 1.33"], :a)
    d.given(base + 36, [["Dot: a daily return", "Dot: a daily return"], :m, :dot], [["Square: its distance from the average, squared", "Square: its distance, squared"], :m, :bar], [["252 trading days in a year", "252 trading days"], :o])
  end

  DRAWINGS["risk/volatility"] = lambda do |d|
    d.plot(["Standard deviation over a longer period (%)", "Deviation over the period (%)"], [0, 262], [0, 18.5], [[:under, ->(n) { Math.sqrt(n) }, 0, 252, :m], [:line, ->(n) { Math.sqrt(n) }, :m], [:line, [[252, 0], [252, 15.87]], :o, true], [:dot, 1, 1, :a], [:text, 14, 1.5, ["One day: 1%", "One day: 1%"], :a, :start], [:dot, 252, 15.87, :m, ["A year: 15.9%", "A year: 15.9%"], :upleft]], :ticks => [[21, ["A month", "21"]], [63, ["A quarter", "63"]], [252, ["252 trading days", "252"]]])
  end

  DRAWINGS["risk/volatility-clustering"] = lambda do |d|
    d.plot(["Size of each day's move, and the volatility (%)", "Each day's move, and volatility (%)"], [1, 40], [0, 4.2], [[:dots, (1..40).map { |i| [i, (i.between?(15, 26) ? 2.3 : 0.7) * (0.55 + 0.75 * Math.sin(i * 2.4).abs)] }, :o], [:line, (1..40).inject([[0, 0.8]]) { |s, i| e = (i.between?(15, 26) ? 2.3 : 0.7) * (0.55 + 0.75 * Math.sin(i * 2.4).abs); s << [i, Math.sqrt(0.05 + 0.2 * e * e + 0.75 * s.last[1]**2)] }.drop(1), :a], [:level, 1.0, :g, nil], [:text, 1.2, 3.7, ["Size of the return", "Return"], :o, :start], [:text, 1.2, 3.1, ["Volatility", "Volatility"], :a, :start], [:text, 39.8, 1.35, ["Long-run level", "Long run"], :g, :end]], :ticks => [[1, ["Day 1", "1"]], [20, "20"], [40, "40"]])
  end

  DRAWINGS["risk/volatility-skewness"] = lambda do |d|
    d.given(d.pillars([["Gains squared: 6.24", "Gains: 6.24"], :a, [[4.0, :a], [1.44, :a], [0.64, :a], [0.16, :a]]], [["Losses squared: 3.36", "Losses: 3.36"], :o, [[2.56, :o], [0.64, :o], [0.16, :o]]]), [["The squared gains of the days", "Squared gains"], :a, :bar], [["The squared losses", "Squared losses"], :o, :bar])
  end

  DRAWINGS["risk/worst-realization"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 1, [[-4.97, ["The worst day: -4.97%", "The worst day: -4.97%"], :a]], [["Other days, 999 in total", "Other days"], :m, :bar], rest: :n, tone: :a)
  end

  DRAWINGS["risk/coefficient-of-variation-cv"] = lambda do |d|
    d.signed(["Volatility and average return of two stocks, a day (%)", "Volatility and average return of two stocks, a day (%)"],[1.2, 0.1, 1.5, 0.3],[:a,:o,:b,:p],:labels=>[d.s("Stock A: volatility", "A: volatility"),d.s("Its average", "Average"),d.s("Stock B: volatility", "B: volatility"),d.s("Its average", "Average")])
  end

  DRAWINGS["risk/compounded-volatility"] = lambda do |d|
    d.given(d.plot(["Volatility over a longer period (%)", "Volatility, longer period (%)"],[0.0, 24.4],[0.0, 78.0],[[:line,[[0,0],[1,8],[2,11.314],[3,13.856],[4,16],[5,17.889],[6,19.596],[7,21.166],[8,22.627],[9,24],[10,25.298],[11,26.533],[12,27.713],[13,28.844],[14,29.933],[15,30.984],[16,32],[17,32.985],[18,33.941],[19,34.871],[20,35.777],[21,36.661],[22,37.523],[23,38.367],[24,39.192]],:n,true],[:line,[[0,0],[1,8],[2,11.558],[3,14.461],[4,17.058],[5,19.483],[6,21.803],[7,24.058],[8,26.274],[9,28.469],[10,30.656],[11,32.846],[12,35.047],[13,37.266],[14,39.507],[15,41.777],[16,44.079],[17,46.416],[18,48.793],[19,51.213],[20,53.678],[21,56.191],[22,58.756],[23,61.374],[24,64.049]],:m],[:dot,12,35.0474,:v,["12 months: 35.0%", "35.0%"],:upleft],[:text,24,70,["With compounding", "Compounding"],:m,:end],[:dot,12,27.7,:n,["12 months: 27.7%", "27.7%"],:downright],[:text,24,24,["Square root of time", "Square root of time"],:t,:end]],:ticks=>[[0,["0", "0"]],[12,["12 months", "12"]],[24,["24 months", "24"]]]), [["Variance of a month: 0.08 squared, 0.0064", "Variance: 0.0064"],:a], [["Growth: 2% a month, earned on earlier gains", "Growth: 2% a month"],:o], [["Months: 12", "Months: 12"],:v])
  end

  DRAWINGS["risk/conditional-expected-drawdown-ced"] = lambda do |d|
    d.given(d.signed(["The 10 deepest of 25 drawdowns (%)", "The 10 deepest drawdowns (%)"],[-30.0, -24.0, -20.0, -17.0, -15.0, -14.0, -12.0, -11.0, -10.0, -9.0],[:a,:a,:o,:n,:n,:n,:n,:n,:n,:n],:labels=>["1","2","3","4","5","6","7","8","9","10"], :xname => ["Rank of the drawdown, deepest first", "Rank"]), [["The two deepest, weight of 1", "The two deepest, weight of 1"],:a,:bar], [["The third, weight of 0.5", "The third, weight of 0.5"],:o,:bar], [["The other seven, weight of 0", "The other seven, weight of 0"],:n,:bar], ["Drawdowns: 25 in all",:v], [["Counted in full: 2", "In full: 2"],:y], ["Share in the average: the worst 10%", :g])
  end

  DRAWINGS["risk/covar"] = lambda do |d|
    d.given(d.plot(["Return of bank A, for each return of bank B (%)", "Bank A, for each return of B"],[-4.0, 4.0],[-5.0, 6.0],[[:dots,[[0.051,2.29],[2.04,3.328],[1.837,2.265],[-0.765,1.114],[-0.447,2.091],[-0.791,2.427],[0.855,-0.126],[-0.084,1.948],[1.12,2.431],[-2.771,-1.325],[2.35,1.722],[-0.145,2.33],[1.021,0.365],[-0.205,1.488],[-0.569,2.042],[0.695,-0.284],[1.237,1.642],[-0.304,-0.749],[-0.229,1.097],[1.029,3.564],[-1.306,2.283],[-2.272,-2.817],[0.592,0.813],[-1.006,1.004],[-2.881,0.512],[-1.221,0.508],[-0.701,-0.419],[-1.79,-0.09],[-2.239,-0.81],[0.055,0.81],[1.346,1.232],[-0.35,1.166],[-1.115,0.462],[0.577,1.355],[1.076,1.606],[-0.45,-0.838],[0.817,1.094],[1.564,3.639],[-0.31,0.533],[-1.22,-1.632],[0.521,2.952],[0.371,1.907],[1.648,4.743],[-1.927,-0.47],[-0.992,-0.325],[-1.257,-1.671],[-2.601,0.442],[0.19,4.107],[0.792,0.689],[-1.108,-0.631],[2.078,3.348],[1.233,1.031],[0.941,1.442],[0.603,1.08],[1.434,2.368],[-1.998,0.661],[0.921,1.762],[0.904,2.78],[-2.652,-1.604],[0.521,1.793],[-0.376,-1.301],[1.172,0.27],[-0.659,1.388],[-0.027,0.299],[0.514,2.078],[-1.314,0.572],[0.898,3.239],[-0.157,1.808],[0.739,2.761],[-0.783,0.245]],:n],[:line,[[-4,-4.2],[4,2.2]],:o],[:line,[[-3,-5],[-3,-3.4]],:v,true],[:dot,-3,-3.4,:m,["CoVaR: -3.4%", "-3.4%"],:downright]],:ticks=>[[-3,["-3%", "-3%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["One day each, A against B", "One day each"],:n,:dot], [["-1% + 0.8 times the return of B", "-1% + 0.8 x B"],:o,:line], [["The VaR of B, -3%", "VaR of B -3%"],:v,:dash], ["Return of A when B is flat: -1%", :a])
  end

  DRAWINGS["risk/drawdown-table"] = lambda do |d|
    d.plot(["Value of a fund, by month", "Value, by month"],[-0.5, 17.5],[68.0, 109.0],[[:fill,[[4,100],[16,100],[16,100],[15,94],[14,87],[13,88],[12,84],[11,79],[10,75],[9,82],[8,80],[7,86],[6,90],[5,96],[4,100]],:n],[:line,[[0,88],[1,92],[2,95],[3,93],[4,100],[5,96],[6,90],[7,86],[8,80],[9,82],[10,75],[11,79],[12,84],[13,88],[14,87],[15,94],[16,101],[17,104]],:m],[:line,[[4,100],[16,100]],:o,true],[:dot,4,100,:o,["Peak: 100", "100"],:up],[:dot,10,75,:a,["Trough: 75", "75"],:down]],:ticks=>[[4,["Month 5: peak", "Peak"]],[10,["11: trough", "Trough"]],[16,["17: recovered", "Back"]]])
  end

  DRAWINGS["risk/excess-volatility"] = lambda do |d|
    d.given(d.plot(["Daily return above the risk-free rate (%)", "Daily excess return (%)"],[-1.0, 40.0],[-3.2, 3.2],[[:bar,0,0,0.275194,:b,0.34],[:bar,1,0,1.65055,:b,0.34],[:bar,2,0,-2.28603,:b,0.34],[:bar,3,0,1.86062,:b,0.34],[:bar,4,0,-0.209673,:b,0.34],[:bar,5,0,-1.10834,:b,0.34],[:bar,6,0,-1.1119,:b,0.34],[:bar,7,0,-1.44605,:b,0.34],[:bar,8,0,-0.420206,:b,0.34],[:bar,9,0,0.84247,:b,0.34],[:bar,10,0,0.544188,:b,0.34],[:bar,11,0,0.608929,:b,0.34],[:bar,12,0,-2.17676,:b,0.34],[:bar,13,0,-2.02888,:b,0.34],[:bar,14,0,1.70204,:b,0.34],[:bar,15,0,1.00366,:b,0.34],[:bar,16,0,2.45355,:b,0.34],[:bar,17,0,1.29133,:b,0.34],[:bar,18,0,-1.37629,:b,0.34],[:bar,19,0,1.38142,:b,0.34],[:bar,20,0,0.597118,:b,0.34],[:bar,21,0,0.103322,:b,0.34],[:bar,22,0,-1.13209,:b,0.34],[:bar,23,0,-0.149857,:b,0.34],[:bar,24,0,-0.328691,:b,0.34],[:bar,25,0,0.912499,:b,0.34],[:bar,26,0,-0.00452889,:b,0.34],[:bar,27,0,1.73899,:b,0.34],[:bar,28,0,-1.0779,:b,0.34],[:bar,29,0,0.409314,:b,0.34],[:bar,30,0,0.442435,:b,0.34],[:bar,31,0,-1.18519,:b,0.34],[:bar,32,0,-1.56359,:b,0.34],[:bar,33,0,1.05702,:b,0.34],[:bar,34,0,0.464641,:b,0.34],[:bar,35,0,-0.347206,:b,0.34],[:bar,36,0,0.317693,:b,0.34],[:bar,37,0,-0.959529,:b,0.34],[:bar,38,0,0.131408,:b,0.34],[:bar,39,0,-0.87569,:b,0.34],[:level,0,:n,nil],[:level,1.2,:a,["Standard deviation: 1.2%", "Standard deviation: 1.2%"],:start],[:level,-1.2,:a,["-1.2%","-1.2%"],:start]],:ticks=>[[0,["Start", "Start"]],[20,["20", "20"]],[39,["Day 40", "40"]]]), [["Bars: each day's excess return (%)", "Bars: each day"],:b,:bar], [["One standard deviation: 1.2% on each side", "One standard deviation: 1.2% on each side"],:a,:dash], [["Annual: 1.2% times the root of 252 is 19%", "Annual: 19%"],:o,nil])
  end

  DRAWINGS["risk/financial-turbulence"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, for each return of Stock A (%)", "Stock B, for each return of A"],[-3.4, 3.4],[-3.2, 3.2],[[:line, (0..60).map { |i| a, b = 3.303 * Math.cos(i * Math::PI / 30), 1.095 * Math.sin(i * Math::PI / 30); [(a + b) / Math.sqrt(2), (a - b) / Math.sqrt(2)] }, :m, true], [:text, -3.3, 1.9, ["Usual range of days", "Usual range|of days"], :m, :start], [:dots,[[-0.432,-0.105],[-1.13,-1.571],[0.674,0.214],[-1.108,-1.544],[2.014,1.252],[0.924,0.754],[-0.359,-1.059],[1.612,0.524],[-0.923,-0.754],[1.065,1.225],[0.518,0.541],[-0.28,-0.205],[1.092,1.165],[0.507,0.622],[1.076,0.273],[-0.526,-0.08],[-0.002,-0.402],[0.395,-0.385],[0.02,-0.054],[0.017,-0.303],[-0.768,-0.485],[0.126,0.26],[0.188,-0.231],[-0.061,0.121],[-0.015,-0.069],[0.696,-0.44],[-0.659,0.379],[0.697,0.531],[-0.153,-0.238],[0.056,0.533],[-0.191,-1.019],[0.899,0.281],[0.761,1.142],[0.006,-1.171],[-0.439,-0.893],[0.539,0.761],[-1.146,-1.535],[-0.004,-0.001],[-0.112,0.327],[0.722,0.075],[-0.227,-0.197],[-0.739,-0.409],[1.338,1.07],[-1.993,-0.702],[-1.414,-1.087],[-0.523,-0.534],[-0.514,-0.299],[-0.127,-0.352],[-0.011,-0.516],[0.998,0.636],[-1.52,-1.623],[-0.773,-0.861],[-0.571,-2.148],[-0.483,-0.618],[-2.232,-1.396]],:n],[:dot,2,2,:m,["Both up 2%: 2.2", "2.2"],:right],[:dot,2,-2,:a,["One up, one down: 20", "20"],:left]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[2,["2%", "2%"]]]), [["Up 2% and down 2%, turbulence 20", "Turbulence 20"],:a,:dot], [["The other days", "Other days"],:n,:dot], [["19 of 20 days lie inside this line", "19 of 20 days lie inside"],:m,:dash], ["Distance: 40", :a], ["Stocks: 2", :o])
  end

  DRAWINGS["risk/garch-simulation"] = lambda do |d|
    d.given(d.plot(["Six simulated prices from today", "Six simulated prices"],[-0.5, 30.5],[87.56, 109.6],[[:line,[[0,100],[1,101.106],[2,102.468],[3,100.277],[4,99.862],[5,98.339],[6,96.965],[7,97.812],[8,99.104],[9,101.868],[10,102.86],[11,100.812],[12,100.081],[13,100.471],[14,99.873],[15,99.809],[16,100.217],[17,100.977],[18,101.259],[19,100.944],[20,101.228],[21,100.692],[22,100.837],[23,101.961],[24,103.014],[25,102.444],[26,100.637],[27,101.674],[28,102.099],[29,102.848],[30,105.545]],:n],[:line,[[0,100],[1,100.459],[2,100.209],[3,100.885],[4,99.034],[5,97.817],[6,96.005],[7,97.222],[8,95.135],[9,93.686],[10,93.044],[11,94.068],[12,92.55],[13,92.323],[14,91.504],[15,91.938],[16,90.371],[17,90.225],[18,90.505],[19,90.271],[20,90.665],[21,90.34],[22,89.778],[23,89.664],[24,89.349],[25,89.027],[26,90.158],[27,90.587],[28,91.291],[29,92.694],[30,91.648]],:n],[:line,[[0,100],[1,100.039],[2,99.638],[3,99.143],[4,100.253],[5,99.468],[6,101.099],[7,100.109],[8,100.756],[9,100.024],[10,101.453],[11,102.651],[12,101.94],[13,103.017],[14,100.871],[15,98.981],[16,99.857],[17,99.323],[18,97.751],[19,96.469],[20,96.664],[21,97.471],[22,100.855],[23,102.617],[24,105.223],[25,107.038],[26,107.182],[27,107.113],[28,106.968],[29,106.749],[30,106.442]],:n],[:line,[[0,100],[1,98.216],[2,96.313],[3,93.607],[4,93.775],[5,94.395],[6,94.317],[7,94.348],[8,94.549],[9,95.017],[10,95.04],[11,94.532],[12,94.14],[13,93.929],[14,94.288],[15,95.058],[16,95.663],[17,95.507],[18,94.96],[19,95.119],[20,95.341],[21,95.564],[22,95.897],[23,95.228],[24,96.353],[25,95.27],[26,96.047],[27,95.567],[28,95.833],[29,97.153],[30,95.78]],:n],[:line,[[0,100],[1,101.181],[2,100.965],[3,102.979],[4,104.633],[5,104.06],[6,105.12],[7,104.301],[8,103.763],[9,101.678],[10,101.078],[11,101.659],[12,100.986],[13,102.584],[14,102.051],[15,102.237],[16,102.811],[17,103.153],[18,101.8],[19,103.494],[20,105.45],[21,105.09],[22,104.902],[23,104.115],[24,105.417],[25,106.001],[26,106.965],[27,106.035],[28,106.107],[29,106.98],[30,107.393]],:n],[:line,[[0,100],[1,98.25],[2,97.552],[3,96.426],[4,96.201],[5,97.731],[6,97.44],[7,97.05],[8,96.609],[9,96.328],[10,96.621],[11,96.378],[12,97.677],[13,96.469],[14,97.921],[15,98.685],[16,98.261],[17,97.196],[18,95.586],[19,96.522],[20,95.603],[21,96.206],[22,95.681],[23,95.554],[24,96.119],[25,95.553],[26,95.351],[27,96.995],[28,95.884],[29,94.279],[30,93.293]],:m],[:dot,1,98.25,:o]],:ticks=>[[0,["Today", "Today"]],[15,["Day 15", "15"]],[30,["Day 30", "30"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Shock on day 1: -1.8%", "Shock: -1.8%"],:o])
  end

  DRAWINGS["risk/generalized-pareto-fit-evt"] = lambda do |d|
    d.given(d.plot(["How often each loss above the threshold occurs", "Losses above the threshold"],[-0.05, 4.05],[0.0, 1.35],[[:bar,0.1,0,1.13,:n,0.09],[:bar,0.3,0,0.84,:n,0.09],[:bar,0.5,0,0.54,:n,0.09],[:bar,0.7,0,0.48,:n,0.09],[:bar,0.9,0,0.36,:n,0.09],[:bar,1.1,0,0.27,:n,0.09],[:bar,1.3,0,0.26,:n,0.09],[:bar,1.5,0,0.2,:n,0.09],[:bar,1.7,0,0.13,:n,0.09],[:bar,1.9,0,0.09,:n,0.09],[:bar,2.1,0,0.12,:n,0.09],[:bar,2.3,0,0.1,:n,0.09],[:bar,2.5,0,0.08,:n,0.09],[:bar,2.7,0,0.07,:n,0.09],[:bar,2.9,0,0.06,:n,0.09],[:bar,3.1,0,0.02,:n,0.09],[:bar,3.5,0,0.02,:n,0.09],[:bar,3.7,0,0.02,:n,0.09],[:bar,3.9,0,0.03,:n,0.09],[:line,[[0,1.25],[0.05,1.16],[0.1,1.078],[0.15,1.002],[0.2,0.933],[0.25,0.869],[0.3,0.81],[0.35,0.756],[0.4,0.706],[0.45,0.659],[0.5,0.617],[0.55,0.577],[0.6,0.54],[0.65,0.506],[0.7,0.475],[0.75,0.446],[0.8,0.419],[0.85,0.393],[0.9,0.37],[0.95,0.348],[1,0.328],[1.05,0.309],[1.1,0.291],[1.15,0.274],[1.2,0.259],[1.25,0.245],[1.3,0.231],[1.35,0.218],[1.4,0.206],[1.45,0.195],[1.5,0.185],[1.55,0.175],[1.6,0.166],[1.65,0.157],[1.7,0.149],[1.75,0.142],[1.8,0.134],[1.85,0.128],[1.9,0.121],[1.95,0.115],[2,0.11],[2.05,0.104],[2.1,0.099],[2.15,0.095],[2.2,0.09],[2.25,0.086],[2.3,0.082],[2.35,0.078],[2.4,0.075],[2.45,0.071],[2.5,0.068],[2.55,0.065],[2.6,0.062],[2.65,0.059],[2.7,0.057],[2.75,0.054],[2.8,0.052],[2.85,0.05],[2.9,0.047],[2.95,0.045],[3,0.044],[3.05,0.042],[3.1,0.04],[3.15,0.038],[3.2,0.037],[3.25,0.035],[3.3,0.034],[3.35,0.032],[3.4,0.031],[3.45,0.03],[3.5,0.029],[3.55,0.028],[3.6,0.027],[3.65,0.026],[3.7,0.025],[3.75,0.024],[3.8,0.023],[3.85,0.022],[3.9,0.021],[3.95,0.02],[4,0.02]],:m],[:dot,1,0.32768,:g]],:ticks=>[[0,["At the threshold", "Threshold"]],[1,["1% above", "1%"]],[2,["2%", "2%"]],[3.9,["4%", "4%"]]]), [["Grey bars and curve: the losses above the threshold and their fitted tail", "Grey: losses and fit"],:n,:bar], [["Scale parameter: 0.8", "Scale parameter: 0.8"],:a,nil], [["Shape parameter: 0.2", "Shape parameter: 0.2"],:o,nil], [["A loss of 1% above the threshold", "1% above"],:g,nil])
  end

  DRAWINGS["risk/har-rv-forecast"] = lambda do |d|
    d.given(d.signed(["Average variance of the last day, week and month", "Variance: day, week, month"],[4.0, 2.5, 1.5],[:a,:o,:v],:labels=>[d.s("Today", "Today"),d.s("Last 5 days", "5 days"),d.s("Last 22 days", "22 days")],:high=>d.s(150, 132)), [["Constant: 0.1", "Constant: 0.1"],:g], [["Weights: 0.3 for each", "Weights: 0.3 each"],:y])
  end

  DRAWINGS["risk/idiosyncratic-skewness"] = lambda do |d|
    d.leaning([-1.2, -0.8, -0.4, 0.0, 2.4], 1.41, 1.7, [-3.4, 5.2], [[-2, "-2%"], [0, "0%"], [2, "2%"], [4, "4%"]], [3.0, 0.4, ["Long tail of gains", "Long tail|of gains"]], [["Residual return of a day", "Residual return of a day"], :a, :dot], [["Standard deviation: 1.41%", "Std. deviation: 1.41%"], :v, :line], [["5 days", "5 days"], :o], spread: ["1.41%", "1.41%"])
  end

  DRAWINGS["risk/idiosyncratic-volatility"] = lambda do |d|
    d.given(d.plot(["Return of the stock, for each return of the market (%)", "Stock, for each market return"],[-3.6, 3.6],[-5.0, 5.0],[[:gap,0.719239,0.791163,2.81472,:a,nil],[:gap,0.282881,0.311169,-0.956263,:a,nil],[:gap,-0.075387,-0.0829257,0.457685,:a,nil],[:gap,-3.01462,-3.31608,-3.34803,:a,nil],[:gap,0.560942,0.617037,-0.0150779,:a,nil],[:gap,-2.76416,-3.04058,-5.04668,:a,nil],[:gap,1.1829,1.30119,2.30182,:a,nil],[:gap,0.787755,0.866531,-0.0410906,:a,nil],[:gap,1.07907,1.18698,1.45313,:a,nil],[:gap,1.07601,1.18361,1.22998,:a,nil],[:gap,0.388069,0.426876,2.28348,:a,nil],[:gap,-0.695502,-0.765052,0.388847,:a,nil],[:gap,-0.399181,-0.439099,-1.64514,:a,nil],[:gap,1.96049,2.15654,1.8544,:a,nil],[:gap,-0.756898,-0.832588,0.180456,:a,nil],[:gap,-0.296561,-0.326217,-1.71211,:a,nil],[:gap,-0.941869,-1.03606,-1.46968,:a,nil],[:gap,-0.672424,-0.739667,-0.545823,:a,nil],[:gap,-0.398525,-0.438378,-2.11055,:a,nil],[:gap,0.333517,0.366869,-0.920272,:a,nil],[:gap,-0.382013,-0.420214,-2.18172,:a,nil],[:gap,-0.461121,-0.507233,-0.253261,:a,nil],[:gap,-0.80186,-0.882046,-1.48697,:a,nil],[:gap,0.11646,0.128106,1.03162,:a,nil],[:gap,-1.74742,-1.92216,-1.84349,:a,nil],[:gap,0.0678404,0.0746244,0.617135,:a,nil],[:gap,1.70303,1.87334,1.75211,:a,nil],[:gap,-0.996987,-1.09669,-0.372061,:a,nil],[:gap,-0.0590093,-0.0649102,-0.20602,:a,nil],[:gap,3.2,3.52,2.48922,:a,nil],[:gap,-1.29048,-1.41952,-0.258769,:a,nil],[:gap,-2.10748,-2.31823,-1.36272,:a,nil],[:gap,-0.554852,-0.610337,1.64764,:a,nil],[:gap,2.34902,2.58392,2.40345,:a,nil],[:line,[[-3.5,-3.85],[3.5,3.85]],:m],[:dots,[[0.719,2.815],[0.283,-0.956],[-0.075,0.458],[-3.015,-3.348],[0.561,-0.015],[-2.764,-5.047],[1.183,2.302],[0.788,-0.041],[1.079,1.453],[1.076,1.23],[0.388,2.283],[-0.696,0.389],[-0.399,-1.645],[1.96,1.854],[-0.757,0.18],[-0.297,-1.712],[-0.942,-1.47],[-0.672,-0.546],[-0.399,-2.111],[0.334,-0.92],[-0.382,-2.182],[-0.461,-0.253],[-0.802,-1.487],[0.116,1.032],[-1.747,-1.843],[0.068,0.617],[1.703,1.752],[-0.997,-0.372],[-0.059,-0.206],[3.2,2.489],[-1.29,-0.259],[-2.107,-1.363],[-0.555,1.648],[2.349,2.403]],:n]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[2,["2%", "2%"]]]), [["One day each, stock against market", "One day"],:n,:dot], [["Line of best fit", "Line of best fit"],:m,:line], ["Typical distance to the line: 1.1%", :a], ["Trading days in a year: 252", :o])
  end

  DRAWINGS["risk/jump-test"] = lambda do |d|
    d.given(d.plot(["Price during one trading day", "Price during one day"],[-1.0, 79.0],[99.17, 100.63],[[:line,[[0,100.025],[1,100.024],[2,99.987],[3,99.828],[4,99.829],[5,99.894],[6,99.967],[7,99.93],[8,100.086],[9,100.222],[10,100.206],[11,100.195],[12,100.262],[13,100.244],[14,100.26],[15,100.345],[16,100.429],[17,100.391],[18,100.36],[19,100.321],[20,100.32],[21,100.325],[22,100.298],[23,100.352],[24,100.356],[25,100.357],[26,100.219],[27,100.122],[28,100.073],[29,100.099],[30,100.038],[31,100.147],[32,100.157],[33,100.175],[34,100.184],[35,100.218],[36,100.283],[37,100.244],[38,100.354],[39,100.3],[40,100.336],[41,100.322],[42,100.31],[43,100.357],[44,100.371],[45,100.483],[46,100.448],[47,100.484],[48,99.264],[49,99.412],[50,99.525],[51,99.574],[52,99.691],[53,99.75],[54,99.696],[55,99.719],[56,99.805],[57,99.768],[58,99.875],[59,99.9],[60,99.856],[61,99.888],[62,99.778],[63,99.73],[64,99.657],[65,99.692],[66,99.62],[67,99.511],[68,99.532],[69,99.499],[70,99.448],[71,99.406],[72,99.479],[73,99.491],[74,99.439],[75,99.635],[76,99.669],[77,99.803],[78,99.877]],:m],[:gap,48,100.484,99.264,:e,["Jump", "Jump"],:left]],:ticks=>[[0,["9:30", "9:30"]],[39,["12:45", "12:45"]],[78,["16:00", "16:00"]]]), [["Variance of the whole day: 4", "Whole day: 4"],:a], [["Variance of the small steps: 2.5", "Small steps: 2.5"],:o])
  end

  DRAWINGS["risk/moment-estimator"] = lambda do |d|
    d.given(d.plot(["Shape", "Shape"], [1.6, 6.4], [-0.25, 0.75], [[:line, [[2, -0.14], [3, 0.26], [4, 0.44], [5, 0.48], [6, 0.57]], :m], [:dots, [[2, -0.14], [3, 0.26], [4, 0.44], [5, 0.48]], :m], [:line, [[6, -0.25], [6, 0.57]], :m, true], [:dot, 6, 0.57, :m, ["Six losses: 0.57", "Six losses: 0.57"], :upleft], [:text, 5.85, 0.04, ["Above zero: a fat tail", "Above zero: a fat tail"], :m, :end]], :zero => true, :ticks => (2..6).map { |i| [i, i.to_s] }, :xname => ["Number of largest losses used", "Largest losses used"]), [["Estimate for each number of losses", "Estimate per number of losses"], :m, :line], [["Average log distance: 0.5", "Average log distance: 0.5"], :a], [["Average of the squared distances: 0.54", "Average squared distance: 0.54"], :o])
  end

  DRAWINGS["risk/pickands-estimator"] = lambda do |d|
    d.given(d.signed(["The 16 largest losses of a share (%)", "The 16 largest losses (%)"],[13.0, 10.5, 9.0, 8.0, 7.1, 6.3, 5.6, 5.0, 4.6, 4.3, 4.0, 3.8, 3.6, 3.4, 3.2, 3.0],[:n,:n,:n,:a,:n,:n,:n,:o,:n,:n,:n,:n,:n,:n,:n,:v],:labels=>["","","","4","","","","8","","","","","","","","16"],:show=>false), [["Bars: the 16 largest losses, in order", "Bars: largest losses"],:n,:bar], [["The 4th loss, 8%", "4th, 8%"],:a,nil], [["The 8th loss, 5%", "8th, 5%"],:o,nil], [["The 16th loss, 3%", "16th, 3%"],:v,nil])
  end

  DRAWINGS["risk/value-at-risk-backtest"] = lambda do |d|
    days = [-0.16, 0.41, -0.14, -0.21, -0.67, -0.13, 0.88, 0.36, 0.84, 0.23, 0.34, 0.18, -1.32, 0.73, 0.45, 0.45, -1.41, -1.48, -0.75, -0.39, 0.3, -0.01, 0.51, -0.57, 0.32, 0.41, -0.61, 1.72, 0.59, 1.24, -0.6, -0.73, -0.33, -0.08, 0.7, 0.29, -0.45, -1.0, -2.9, 1.36, -0.85, 0.3, 0.5, -1.61, 0.08, 1.47, -2.18, -0.32, -0.09, -0.86, 0.57, -0.04, -1.54, 0.91, 0.74, 1.02, 1.53, 0.4, 0.15, -1.28, 0.64, -0.57, -0.41, -1.19, -0.89, -0.47, 1.22, -1.82, -1.28, 0.24, 1.29, 0.53, -1.59, -2.09, 0.33, -0.57, -0.88, 0.81, 0.9, 0.15, 0.22, 0.36, 1.25, 0.5, 0.42, 0.44, -1.15, 0.99, 0.75, 0.43, -1.45, -0.45, 0.67, -1.35, -0.11, 0.82, -0.99, 1.29, 0.47, -0.09, 0.29, 0.56, 0.13, 0.99, -0.53, -0.33, 0.94, 0.05, -0.76, 0.89, 1.39, -0.39, -2.7, -0.1, -0.12, -0.26, 1.43, -1.01, 1.32, -1.28, -0.79, 0.69, 1.22, 0.95, 0.4, 0.18, 0.2, 0.66, -0.16, 0.33, 0.66, 0.03, 0.87, 0.65, 2.24, 0.39, -0.44, -0.38, 0.02, 1.03, -0.33, 0.44, 1.97, -2.2, -1.14, 0.28, 0.44, 0.27, -0.4, 0.68, 0.3, -0.76, 2.9, 0.56, -0.79, -0.12, -3.6, -0.06, -2.2, -0.66, 1.44, -2.9, -0.06, 1.34, 1.19, 2.04, -2.2, -0.44, -0.42, 0.85, 1.47, -2.2, 1.45, -1.86, -3.9, -1.91, 0.26, 1.58, -0.16, 0.28, 1.07, 0.22, -0.09, 2.06, 1.42, -0.2, 2.21, -0.89, 0.77, -0.19, 0.14, 0.62, 0.22, 0.58, -1.31, -1.31, 0.58, -0.85, -0.92, -1.35, 1.23, 0.75, 1.47, -0.9, 0.03, -1.12, 0.81, 1.67, -0.9, 1.67, 1.08, -0.16, -2.09, 1.55, -0.07, -0.63, 0.47, 0.48, 1.68, -1.09, 1.28, -2.8, 1.62, -0.17, -0.78, 1.14, 0.15, 0.16, 1.56, -0.25, -2.2, -0.38, -1.9, 0.87, 0.35, -0.59, 0.02, 0.85, 0.11, 1.3, -0.03, 1.0, 1.41, 1.5, -0.57, 0.81, -1.61, -0.9, -1.64, 0.93]
    d.given(d.plot(["Returns", "Returns"], [-3, 252], [-4.4, 3.2], days.each_with_index.map { |v, i| [:bar, i, [v, 0].max, [v, 0].min, v < -2.5 ? :a : :n, 0.4] } + [[:level, -2.5, :v, nil], [:text, 44, -3.15, ["Value at Risk: -2.5%", "VaR: -2.5%"], :v, :start], [:dots, days.each_with_index.select { |v, _| v < -2.5 }.map { |v, i| [i, v] }, :a]], :ticks => [[0, ["Day 1", "Day 1"]], [125, "125"], [249, ["Day 250", "Day 250"]]]), [["6 breaches", "6 breaches"], :a, :dot], [["250 days", "250 days"], :o], [["Expected on 1% of days", "Expected on 1% of days"], :v])
  end

  DRAWINGS["risk/copula-simulation"] = lambda do |d|
    d.given(d.plot(["Share of past days with a lower return", "Days with a lower return"],[-3.6, 3.6],[0.0, 1.12],[[:line,[[-3.6,0],[-2.8,0],[-2.8,0.05],[-1.9,0.05],[-1.9,0.1],[-1.5,0.1],[-1.5,0.15],[-1.3,0.15],[-1.3,0.2],[-1.1,0.2],[-1.1,0.25],[-0.8,0.25],[-0.8,0.3],[-0.8,0.3],[-0.8,0.35],[-0,0.35],[-0,0.4],[-0,0.4],[-0,0.45],[0.1,0.45],[0.1,0.5],[0.6,0.5],[0.6,0.55],[0.7,0.55],[0.7,0.6],[0.7,0.6],[0.7,0.65],[1,0.65],[1,0.7],[1.1,0.7],[1.1,0.75],[1.1,0.75],[1.1,0.8],[1.4,0.8],[1.4,0.85],[1.8,0.85],[1.8,0.9],[2.1,0.9],[2.1,0.95],[3,0.95],[3,1],[3.6,1]],:o],[:line,[[-3.6,0.9],[1.8,0.9],[1.8,0]],:a,true],[:dot,1.8,0.9,:m],[:text,-3.4,0.95,["Random number: 0.9", "Random number: 0.9"],:a,:start]],:xname=>["Return of Stock A (%)", "Return of A (%)"],:ticks=>[[-3,["-3%", "-3%"]],[0,["0%", "0%"]],[1.8,["1.8%", "1.8%"]]]), [["Orange steps: the share of past days with a lower return", "Orange: share of days below"],:o,:line], [["Random number of 0.9 and its return", "Random number of 0.9 and its return"],:a,:dash])
  end

  DRAWINGS["risk/fong-holden-trzcinka-spread"] = lambda do |d|
    d.given(d.plot(["How often each true daily return occurs", "How often each return occurs"],[-6.0, 6.0],[0.0, 0.23],[[:fill,[[-0.771,0],[-0.771,0.185],[-0.731,0.187],[-0.692,0.188],[-0.652,0.189],[-0.613,0.19],[-0.573,0.191],[-0.534,0.192],[-0.494,0.193],[-0.454,0.194],[-0.415,0.195],[-0.375,0.196],[-0.336,0.197],[-0.296,0.197],[-0.257,0.198],[-0.217,0.198],[-0.178,0.199],[-0.138,0.199],[-0.099,0.199],[-0.059,0.199],[-0.02,0.199],[0.02,0.199],[0.059,0.199],[0.099,0.199],[0.138,0.199],[0.178,0.199],[0.217,0.198],[0.257,0.198],[0.296,0.197],[0.336,0.197],[0.375,0.196],[0.415,0.195],[0.454,0.194],[0.494,0.193],[0.534,0.192],[0.573,0.191],[0.613,0.19],[0.652,0.189],[0.692,0.188],[0.731,0.187],[0.771,0.185],[0.771,0]],:p],[:line,[[-6,0.002],[-5.88,0.003],[-5.76,0.003],[-5.64,0.004],[-5.52,0.004],[-5.4,0.005],[-5.28,0.006],[-5.16,0.007],[-5.04,0.008],[-4.92,0.01],[-4.8,0.011],[-4.68,0.013],[-4.56,0.015],[-4.44,0.017],[-4.32,0.019],[-4.2,0.022],[-4.08,0.025],[-3.96,0.028],[-3.84,0.032],[-3.72,0.035],[-3.6,0.039],[-3.48,0.044],[-3.36,0.049],[-3.24,0.054],[-3.12,0.059],[-3,0.065],[-2.88,0.071],[-2.76,0.077],[-2.64,0.083],[-2.52,0.09],[-2.4,0.097],[-2.28,0.104],[-2.16,0.111],[-2.04,0.119],[-1.92,0.126],[-1.8,0.133],[-1.68,0.14],[-1.56,0.147],[-1.44,0.154],[-1.32,0.16],[-1.2,0.167],[-1.08,0.172],[-0.96,0.178],[-0.84,0.183],[-0.72,0.187],[-0.6,0.191],[-0.48,0.194],[-0.36,0.196],[-0.24,0.198],[-0.12,0.199],[0,0.199],[0.12,0.199],[0.24,0.198],[0.36,0.196],[0.48,0.194],[0.6,0.191],[0.72,0.187],[0.84,0.183],[0.96,0.178],[1.08,0.172],[1.2,0.167],[1.32,0.16],[1.44,0.154],[1.56,0.147],[1.68,0.14],[1.8,0.133],[1.92,0.126],[2.04,0.119],[2.16,0.111],[2.28,0.104],[2.4,0.097],[2.52,0.09],[2.64,0.083],[2.76,0.077],[2.88,0.071],[3,0.065],[3.12,0.059],[3.24,0.054],[3.36,0.049],[3.48,0.044],[3.6,0.039],[3.72,0.035],[3.84,0.032],[3.96,0.028],[4.08,0.025],[4.2,0.022],[4.32,0.019],[4.44,0.017],[4.56,0.015],[4.68,0.013],[4.8,0.011],[4.92,0.01],[5.04,0.008],[5.16,0.007],[5.28,0.006],[5.4,0.005],[5.52,0.004],[5.64,0.004],[5.76,0.003],[5.88,0.003],[6,0.002]],:m],[:text,1.1,0.212,["No trade: 30%", "30%"],:o,:start]],:ticks=>[[-4,["-4%", "-4%"]],[0,["0%", "0%"]],[4,["4%", "4%"]]]), [["How often each true daily return occurs", "How often"],:m,:line], [["Orange: no change of the price, 30% of days", "Orange: no change of the price, 30% of days"],:o,:bar], [["Volatility of the true returns: 2%", "Volatility: 2%"],:a,nil])
  end

  DRAWINGS["risk/fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Price each day, and only every eighth day", "Each day, and every eighth"],[-1.0, 49.0],[92.9, 100.61],[[:line,[[0,98.89],[1,98.602],[2,98.339],[3,98.102],[4,99.221],[5,99.354],[6,99.713],[7,99.719],[8,98.821],[9,98.992],[10,99.719],[11,99.836],[12,99.288],[13,98.067],[14,99.691],[15,98.904],[16,98.109],[17,96.797],[18,97.109],[19,97.216],[20,96.46],[21,96.282],[22,96.476],[23,96.076],[24,95.052],[25,94.763],[26,94.976],[27,93.997],[28,93.41],[29,93.999],[30,95.05],[31,95.823],[32,96.094],[33,97.242],[34,96.813],[35,96.709],[36,96.492],[37,97.35],[38,96.59],[39,96.126],[40,97.705],[41,97.23],[42,95.416],[43,96.147],[44,97.102],[45,96.199],[46,95.294],[47,94.682],[48,94.755]],:m],[:line,[[0,98.89],[8,98.821],[16,98.109],[24,95.052],[32,96.094],[40,97.705],[48,94.755]],:o,true],[:dots,[[0,98.89],[8,98.821],[16,98.109],[24,95.052],[32,96.094],[40,97.705],[48,94.755]],:o]],:ticks=>[[0,["Start", "Start"]],[24,["24", "24"]],[48,["Day 48", "48"]]]), ["Steps of 1 day", :m, :line], ["Steps of 8 days", :o, :dash], ["Length falls by 3.17 in logs", :a], ["Step grows from 1 to 8 days, 2.08 in logs", :o])
  end

  DRAWINGS["risk/hui-heubel-liquidity-ratio"] = lambda do |d|
    d.given(d.plot(["Range of the price on each of five days", "Range on each of five days"],[-0.5, 4.5],[97.5, 112.5],[[:bar,0,100,104,:n,0.3],[:bar,1,103,107,:n,0.3],[:bar,2,105,110,:n,0.3],[:bar,3,104,108,:n,0.3],[:bar,4,102,106,:n,0.3],[:level,110,:a,["Highest: 110", "110"]],[:level,100,:o,["Lowest: 100", "100"]]],:ticks=>[[0,["Day 1", "1"]],[2,["3", "3"]],[4,["Day 5", "5"]]]), [["The price range of each day", "Daily range"],:n,:bar], [["Money traded: 1,050 million", "Traded: 1,050 million"],:v,nil], [["Shares: 500 million", "Shares: 500 million"],:g,nil], [["Average price: 105", "Average price: 105"],:y,nil])
  end

  DRAWINGS["risk/hurst-exponent"] = lambda do |d|
    d.given(d.plot(["Move", "Move"], [-0.15, 3.15], [0, 1.95], [[:line, [[0, 0], [2.996, 1.498]], :n, true], [:line, [[0, 0], [2.996, 1.797]], :v], [:line, [[2.303, 0], [2.303, 1.38]], :g, true], [:dot, 2.303, 1.382, :g, ["10 days: 4%", "10 days: 4%"], :upleft], [:text, 2.36, 0.6, ["Random walk: slope 0.5", "Random:|slope 0.5"], :m, :start], [:text, 1.0, 0.9, ["This share: slope 0.6", "Slope 0.6"], :v, :end]], :ticks => [[0, ["1 day", "1 day"]], [0.693, "2"], [1.609, "5"], [2.303, "10"], [2.996, ["20 days", "20 days"]]], :xname => ["Number of days, both scales in logs", "Days, both scales in logs"]), [["Log of 10 days: 2.3", "Log of 10 days: 2.3"], :g], [["Power: 1", "Power: 1"], :o], [["Constant: 0", "Constant: 0"], :a])
  end

  DRAWINGS["risk/invariance-illiquidity"] = lambda do |d|
    d.given(d.plot(["Trading cost index, for each volume a day (million)", "Cost index, for each volume"],[0.0, 410.0],[0.0, 1.75],[[:line,[[10,1.587],[15,1.387],[20,1.26],[25,1.17],[30,1.101],[35,1.046],[40,1],[45,0.961],[50,0.928],[55,0.899],[60,0.874],[65,0.851],[70,0.83],[75,0.811],[80,0.794],[85,0.778],[90,0.763],[95,0.75],[100,0.737],[105,0.725],[110,0.714],[115,0.703],[120,0.693],[125,0.684],[130,0.675],[135,0.667],[140,0.659],[145,0.651],[150,0.644],[155,0.637],[160,0.63],[165,0.624],[170,0.617],[175,0.611],[180,0.606],[185,0.6],[190,0.595],[195,0.59],[200,0.585],[205,0.58],[210,0.575],[215,0.571],[220,0.567],[225,0.562],[230,0.558],[235,0.554],[240,0.55],[245,0.547],[250,0.543],[255,0.539],[260,0.536],[265,0.532],[270,0.529],[275,0.526],[280,0.523],[285,0.52],[290,0.517],[295,0.514],[300,0.511],[305,0.508],[310,0.505],[315,0.503],[320,0.5],[325,0.497],[330,0.495],[335,0.492],[340,0.49],[345,0.488],[350,0.485],[355,0.483],[360,0.481],[365,0.479],[370,0.476],[375,0.474],[380,0.472],[385,0.47],[390,0.468],[395,0.466],[400,0.464]],:m],[:dot,100,0.736806,:o,["100 million: 0.74", "0.74"],:upright]],:ticks=>[[10,["10", "10"]],[100,["100", "100"]],[400,["400", "400"]]]), [["The cost index for each volume a day", "Cost index"],:m,:line], [["100 million a day, cost index 0.74", "100 mln, 0.74"],:o,:dot], [["Variance of a day: 0.0004", "Variance: 0.0004"],:a,nil])
  end

  DRAWINGS["risk/katz-fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Closing price over ten days", "Price over ten days"],[-0.4, 10.6],[98.5, 110.5],[[:line,[[0,100],[10,100]],:n,true],[:line,[[0,100],[1,102],[2,101],[3,104],[4,103],[5,105],[6,103],[7,106],[8,108],[9,107],[10,109]],:o],[:gap,10,100,109,:a,["9 from the start", "9"],:left]],:ticks=>[[0,["Start", "Start"]],[5,["5", "5"]],[10,["Day 10", "10"]]]), [["Length of the path: 19", "Length of the path: 19"],:o,nil], [["Largest distance from the start: 9", "Largest distance from the start: 9"],:n,:dash], [nil,:a,nil], ["Steps: 10", :v])
  end

  DRAWINGS["risk/liu-liquidity-measure"] = lambda do |d|
    d.given(d.plot(["Shares traded on each day (thousands)", "Shares traded (thousands)"],[-0.7, 20.7],[0.0, 20.0],[[:bar,0,0,6.32071,:n,0.34],[:bar,1,0,8.73304,:n,0.34],[:bar,2,0,12.8407,:n,0.34],[:bar,3,0,5.62069,:n,0.34],[:bar,4,0,5.53436,:n,0.34],[:bar,5,0,13.7582,:n,0.34],[:bar,7,0,16.1021,:n,0.34],[:bar,8,0,9.38095,:n,0.34],[:bar,9,0,13.3171,:n,0.34],[:bar,10,0,11.8747,:n,0.34],[:bar,11,0,10.8323,:n,0.34],[:bar,12,0,12.8395,:n,0.34],[:bar,13,0,11.0577,:n,0.34],[:bar,14,0,16.2932,:n,0.34],[:bar,16,0,8.31134,:n,0.34],[:bar,17,0,12.8668,:n,0.34],[:bar,18,0,13.2816,:n,0.34],[:bar,19,0,3.66775,:n,0.34],[:bar,20,0,11.1622,:n,0.34],[:dots,[[6,0.7],[15,0.7]],:a]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[20,["Day 21", "21"]]]), ["Days without a trade: 2", :a, :dot], ["Shares traded on a day", :n, :bar], ["Part of all shares traded: 0.05", :o], ["Deflator: 11,000", :v], [["Months: 1", "Months: 1"],:g], [["Days: 21", "Days: 21"],:y])
  end

  DRAWINGS["risk/lyapunov-exponent"] = lambda do |d|
    d.given(d.plot(["Two stretches of a price that begin almost the same", "Two almost equal beginnings"],[-0.5, 20.5],[94.0, 107.5],[[:fill,[[0,100],[1,100.975],[2,101.83],[3,102.462],[4,102.799],[5,102.815],[6,102.529],[7,102.006],[8,101.342],[9,100.658],[10,100.075],[11,99.7],[12,99.61],[13,99.84],[14,100.379],[15,101.168],[16,102.116],[17,103.106],[18,104.014],[19,104.73],[20,105.171],[20,100.257],[19,100.707],[18,100.72],[17,100.409],[16,99.908],[15,99.361],[14,98.899],[13,98.629],[12,98.618],[11,98.888],[10,99.41],[9,100.114],[8,100.896],[7,101.641],[6,102.23],[5,102.57],[4,102.599],[3,102.298],[2,101.696],[1,100.866],[0,99.91]],:b],[:line,[[0,100],[1,100.975],[2,101.83],[3,102.462],[4,102.799],[5,102.815],[6,102.529],[7,102.006],[8,101.342],[9,100.658],[10,100.075],[11,99.7],[12,99.61],[13,99.84],[14,100.379],[15,101.168],[16,102.116],[17,103.106],[18,104.014],[19,104.73],[20,105.171]],:m],[:line,[[0,99.91],[1,100.866],[2,101.696],[3,102.298],[4,102.599],[5,102.57],[6,102.23],[7,101.641],[8,100.896],[9,100.114],[10,99.41],[11,98.888],[12,98.618],[13,98.629],[14,98.899],[15,99.361],[16,99.908],[17,100.409],[18,100.72],[19,100.707],[20,100.257]],:m,true]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[20,["Day 20", "20"]]]), [["Grey: the two price paths", "Grey: the two price paths"],:m,nil], [["Log distance between the two paths", "Log distance between the two paths"],:a,nil], [["Days: 20", "Days: 20"],:o,nil])
  end

  DRAWINGS["risk/pastor-stambaugh-liquidity"] = lambda do |d|
    d.given(d.plot(["Return the next day, for the volume of today with its sign (%)", "Next day, for signed volume"],[-15.0, 15.0],[-1.7, 1.7],[[:level,0,:n,nil],[:dots,[[-3.144,0.604],[2.682,-0.093],[0.386,0.013],[5.446,-0.68],[4.27,-0.442],[10.167,-0.731],[2.516,0.447],[0.783,0.282],[7.608,-0.67],[-8.105,0.466],[-11.058,0.563],[-11.606,0.465],[-0.691,-0.217],[-3.45,-0.08],[-8.97,1.111],[-4.232,-0.41],[4.734,-0.855],[5.88,0.295],[6.719,-0.264],[-5.462,0.181],[-13.417,0.906],[7.337,-0.595],[4.102,-0.28],[-1.002,-0.556],[-3.334,-0.403],[5.757,0.189],[10.789,-0.148],[-9.708,0.435],[-6.975,0.173],[-4.23,0.516],[12.65,-0.418],[-11.977,0.625],[-1.013,0.053],[-6.037,-0.01],[9.959,-0.531],[11.379,-0.639],[10.614,-0.652],[-2.175,-0.233],[-11.453,0.859],[2.506,-0.45],[2.977,-0.242],[-6.098,0.543],[-10.635,0.596],[-4.482,0.603],[-12.336,1.094]],:n],[:line,[[-15,0.75],[15,-0.75]],:g],[:dot,10,-0.5,:y]],:ticks=>[[-10,["Fall on 10 million", "-10"]],[0,["0", "0"]],[10,["Rise on 10 million", "10"]]]), [["Constant: 0.02", "Constant: 0.02"],:a], [["Phi, the effect of the return: 0.1", "Phi, the effect of the return: 0.1"],:o], [["Return: 2%", "Return: 2%"],:v], [["Gamma, the effect of the volume: -0.05", "Gamma, the effect of the volume: -0.05"],:g], [["Sign 1: buying", "Sign: 1"],:e], [["Volume 10 million shares", "Volume: 10"],:y])
  end

  DRAWINGS["risk/petrosian-fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Closing price, with each turn marked", "Price, with each turn"],[-0.5, 19.5],[-1.0, 11.5],[[:line,[[0,0],[1,2],[2,1],[3,3],[4,4],[5,3],[6,5],[7,6],[8,7],[9,6],[10,4],[11,5],[12,7],[13,8],[14,9],[15,8],[16,6],[17,7],[18,9],[19,10]],:m],[:dots,[[1,2],[2,1],[4,4],[5,3],[8,7],[10,4],[14,9],[16,6]],:o]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[19,["Day 20", "20"]]]), [["Days: 20", "Days: 20"],:a], [["Turns: 8", "Turns: 8"],:o])
  end

  DRAWINGS["risk/price-delay"] = lambda do |d|
    d.rows(1,[["Share of the move this week: 0.30, or 30%", "This week: 0.30"],:a,[[0.3,:a,nil,["0.30", "0.30"]],[0.7,:n,nil,""]]],[["With the four weeks before: 0.50", "With the four weeks before: 0.50"],:o,[[0.3,:o,nil,["0.30", "0.30"]],[0.2,:o,nil,["Difference: 0.20", "Difference: 0.20"]],[0.5,:n,nil,""]]])
  end

  DRAWINGS["risk/rescaled-range-analysis"] = lambda do |d|
    d.loglog([[2.303, 0.916], [2.996, 1.335], [3.689, 1.74], [4.382, 2.163], [5.075, 2.58]], [[2.303, ["10 days", "10 days"]], [2.996, "20"], [3.689, "40"], [4.382, "80"], [5.075, "160"]], ["Difference in log days: 2.77", "Difference in log days: 2.77"], ["Difference in log range: 1.66", "Range: 1.66"], [["Average range of each window", "Average range of each window"], :m, :dot], [["Random walk, a slope of 0.5", "Random walk, a slope of 0.5"], :m, :dash], dashed: 0.5, xname: ["Length of the window, both scales in logs", "Window, both scales in logs"])
  end

  DRAWINGS["risk/risk-range"] = lambda do |d|
    d.plot(["How often each daily return occurs", "How often each return occurs"],[-5.0, 5.0],[0.0, 0.33],[[:fill,[[-5,0],[-5,0.001],[-4.933,0.001],[-4.867,0.001],[-4.8,0.001],[-4.733,0.001],[-4.667,0.001],[-4.6,0.001],[-4.533,0.002],[-4.467,0.002],[-4.4,0.002],[-4.333,0.003],[-4.267,0.003],[-4.2,0.004],[-4.133,0.004],[-4.067,0.005],[-4,0.005],[-3.933,0.006],[-3.867,0.007],[-3.8,0.008],[-3.733,0.009],[-3.667,0.01],[-3.6,0.011],[-3.533,0.013],[-3.467,0.015],[-3.4,0.016],[-3.333,0.018],[-3.267,0.02],[-3.2,0.023],[-3.133,0.025],[-3.067,0.028],[-3,0.031],[-2.933,0.034],[-2.867,0.038],[-2.8,0.041],[-2.733,0.045],[-2.667,0.05],[-2.6,0.054],[-2.533,0.059],[-2.467,0.064],[-2.4,0.07],[-2.4,0]],:p],[:fill,[[2.1,0],[2.1,0.088],[2.174,0.081],[2.249,0.074],[2.323,0.068],[2.397,0.062],[2.472,0.056],[2.546,0.051],[2.621,0.046],[2.695,0.042],[2.769,0.038],[2.844,0.034],[2.918,0.03],[2.992,0.027],[3.067,0.024],[3.141,0.021],[3.215,0.019],[3.29,0.017],[3.364,0.015],[3.438,0.013],[3.513,0.011],[3.587,0.01],[3.662,0.008],[3.736,0.007],[3.81,0.006],[3.885,0.005],[3.959,0.005],[4.033,0.004],[4.108,0.003],[4.182,0.003],[4.256,0.003],[4.331,0.002],[4.405,0.002],[4.479,0.002],[4.554,0.001],[4.628,0.001],[4.703,0.001],[4.777,0.001],[4.851,0.001],[4.926,0.001],[5,0],[5,0]],:b],[:line,[[-5,0.001],[-4.9,0.001],[-4.8,0.001],[-4.7,0.001],[-4.6,0.001],[-4.5,0.002],[-4.4,0.002],[-4.3,0.003],[-4.2,0.004],[-4.1,0.004],[-4,0.005],[-3.9,0.006],[-3.8,0.008],[-3.7,0.01],[-3.6,0.011],[-3.5,0.014],[-3.4,0.016],[-3.3,0.019],[-3.2,0.023],[-3.1,0.027],[-3,0.031],[-2.9,0.036],[-2.8,0.041],[-2.7,0.048],[-2.6,0.054],[-2.5,0.062],[-2.4,0.07],[-2.3,0.078],[-2.2,0.088],[-2.1,0.098],[-2,0.108],[-1.9,0.119],[-1.8,0.13],[-1.7,0.142],[-1.6,0.154],[-1.5,0.167],[-1.4,0.179],[-1.3,0.191],[-1.2,0.203],[-1.1,0.215],[-1,0.226],[-0.9,0.237],[-0.8,0.247],[-0.7,0.256],[-0.6,0.264],[-0.5,0.271],[-0.4,0.276],[-0.3,0.28],[-0.2,0.283],[-0.1,0.285],[0,0.285],[0.1,0.283],[0.2,0.28],[0.3,0.276],[0.4,0.271],[0.5,0.264],[0.6,0.256],[0.7,0.247],[0.8,0.237],[0.9,0.226],[1,0.215],[1.1,0.203],[1.2,0.191],[1.3,0.179],[1.4,0.167],[1.5,0.154],[1.6,0.142],[1.7,0.13],[1.8,0.119],[1.9,0.108],[2,0.098],[2.1,0.088],[2.2,0.078],[2.3,0.07],[2.4,0.062],[2.5,0.054],[2.6,0.048],[2.7,0.041],[2.8,0.036],[2.9,0.031],[3,0.027],[3.1,0.023],[3.2,0.019],[3.3,0.016],[3.4,0.014],[3.5,0.011],[3.6,0.01],[3.7,0.008],[3.8,0.006],[3.9,0.005],[4,0.004],[4.1,0.004],[4.2,0.003],[4.3,0.002],[4.4,0.002],[4.5,0.001],[4.6,0.001],[4.7,0.001],[4.8,0.001],[4.9,0.001],[5,0]],:m],[:text,-2.7,0.1,["Worst 5%: -2.4%", "-2.4%"],:o,:end],[:text,2.4,0.1,["Best 5%: 2.1%", "2.1%"],:a,:start]],:ticks=>[[-2.4,["-2.4%", "-2.4%"]],[0,["0%", "0%"]],[2.1,["2.1%", "2.1%"]]])
  end

  DRAWINGS["risk/roll-impact"] = lambda do |d|
    d.given(d.plot(["Price of each trade, between the bid and the ask", "Trades between bid and ask"],[-1.0, 24.0],[99.8, 100.16],[[:line,[[0,100.051],[1,100.056],[2,100.051],[3,100.038],[4,100.021],[5,100.033],[6,100.039],[7,100.034],[8,100.029],[9,100.025],[10,100.015],[11,100.008],[12,100.004],[13,100.012],[14,100.014],[15,100.002],[16,100.011],[17,100.018],[18,100.019],[19,100.019],[20,100.023],[21,100.024],[22,100.018],[23,100.033]],:a,true],[:line,[[0,99.951],[1,99.956],[2,99.951],[3,99.938],[4,99.921],[5,99.933],[6,99.939],[7,99.934],[8,99.929],[9,99.925],[10,99.915],[11,99.908],[12,99.904],[13,99.912],[14,99.914],[15,99.902],[16,99.911],[17,99.918],[18,99.919],[19,99.919],[20,99.923],[21,99.924],[22,99.918],[23,99.933]],:a,true],[:line,[[0,100.051],[1,100.056],[2,99.951],[3,99.938],[4,100.021],[5,99.933],[6,99.939],[7,100.034],[8,100.029],[9,99.925],[10,100.015],[11,100.008],[12,100.004],[13,100.012],[14,100.014],[15,99.902],[16,99.911],[17,100.018],[18,100.019],[19,99.919],[20,100.023],[21,99.924],[22,100.018],[23,99.933]],:m],[:volume,[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],[6.33, 5.58, 3.77, 3.33, 6.38, 5.45, 5.77, 3.44, 5.06, 3.17, 4.36, 4.92, 7.06, 3.89, 3.31, 5.83, 6.1, 2.74, 5.88, 6.66, 4.51, 5.27, 6.25, 6.03],:p]],:ticks=>[[0,["First trade", "First"]],[12,["12", "12"]],[23,["Trade 24", "24"]]]), [["Dashed lines: the bid and the ask, 0.10 apart", "Dashed: bid and ask"],:a,:dash], [["The price of each trade", "Trade prices"],:m,:line], [["The average volume, 5 million a day", "Volume 5 million"],:o])
  end

  DRAWINGS["risk/skewness-kurtosis-ratio"] = lambda do |d|
    d.given(d.plot(["How often each return occurs, against a normal curve", "Returns, and a normal curve"],[-6.0, 4.0],[0.0, 0.4],[[:line,[[-6,0],[-5.9,0],[-5.8,0],[-5.7,0],[-5.6,0],[-5.5,0],[-5.4,0],[-5.3,0],[-5.2,0],[-5.1,0],[-5,0],[-4.9,0],[-4.8,0.001],[-4.7,0.001],[-4.6,0.001],[-4.5,0.001],[-4.4,0.002],[-4.3,0.002],[-4.2,0.003],[-4.1,0.004],[-4,0.004],[-3.9,0.006],[-3.8,0.007],[-3.7,0.009],[-3.6,0.011],[-3.5,0.013],[-3.4,0.016],[-3.3,0.02],[-3.2,0.024],[-3.1,0.028],[-3,0.034],[-2.9,0.04],[-2.8,0.047],[-2.7,0.055],[-2.6,0.063],[-2.5,0.073],[-2.4,0.083],[-2.3,0.095],[-2.2,0.107],[-2.1,0.12],[-2,0.134],[-1.9,0.148],[-1.8,0.163],[-1.7,0.178],[-1.6,0.194],[-1.5,0.209],[-1.4,0.224],[-1.3,0.239],[-1.2,0.253],[-1.1,0.267],[-1,0.279],[-0.9,0.29],[-0.8,0.299],[-0.7,0.307],[-0.6,0.313],[-0.5,0.317],[-0.4,0.319],[-0.3,0.319],[-0.2,0.317],[-0.1,0.313],[0,0.307],[0.1,0.299],[0.2,0.29],[0.3,0.279],[0.4,0.267],[0.5,0.253],[0.6,0.239],[0.7,0.224],[0.8,0.209],[0.9,0.194],[1,0.178],[1.1,0.163],[1.2,0.148],[1.3,0.134],[1.4,0.12],[1.5,0.107],[1.6,0.095],[1.7,0.083],[1.8,0.073],[1.9,0.063],[2,0.055],[2.1,0.047],[2.2,0.04],[2.3,0.034],[2.4,0.028],[2.5,0.024],[2.6,0.02],[2.7,0.016],[2.8,0.013],[2.9,0.011],[3,0.009],[3.1,0.007],[3.2,0.006],[3.3,0.004],[3.4,0.004],[3.5,0.003],[3.6,0.002],[3.7,0.002],[3.8,0.001],[3.9,0.001],[4,0.001]],:n,true],[:fill,[[-6,0],[-6,0],[-5.831,0.001],[-5.661,0.001],[-5.492,0.001],[-5.322,0.001],[-5.153,0.002],[-4.983,0.002],[-4.814,0.003],[-4.644,0.004],[-4.475,0.006],[-4.305,0.007],[-4.136,0.009],[-3.966,0.012],[-3.797,0.015],[-3.627,0.019],[-3.458,0.024],[-3.288,0.029],[-3.119,0.036],[-2.949,0.043],[-2.78,0.052],[-2.61,0.062],[-2.441,0.074],[-2.271,0.087],[-2.102,0.102],[-1.932,0.118],[-1.763,0.135],[-1.593,0.154],[-1.424,0.174],[-1.254,0.195],[-1.085,0.217],[-0.915,0.239],[-0.746,0.262],[-0.576,0.284],[-0.407,0.305],[-0.237,0.324],[-0.068,0.339],[0.102,0.349],[0.271,0.351],[0.441,0.343],[0.61,0.323],[0.78,0.292],[0.949,0.251],[1.119,0.205],[1.288,0.157],[1.458,0.113],[1.627,0.076],[1.797,0.047],[1.966,0.027],[2.136,0.015],[2.305,0.007],[2.475,0.003],[2.644,0.001],[2.814,0.001],[2.983,0],[3.153,0],[3.322,0],[3.492,0],[3.661,0],[3.831,0],[4,0],[4,0]],:b],[:line,[[-6,0],[-5.9,0],[-5.8,0.001],[-5.7,0.001],[-5.6,0.001],[-5.5,0.001],[-5.4,0.001],[-5.3,0.001],[-5.2,0.002],[-5.1,0.002],[-5,0.002],[-4.9,0.003],[-4.8,0.003],[-4.7,0.004],[-4.6,0.005],[-4.5,0.005],[-4.4,0.006],[-4.3,0.007],[-4.2,0.009],[-4.1,0.01],[-4,0.011],[-3.9,0.013],[-3.8,0.015],[-3.7,0.017],[-3.6,0.02],[-3.5,0.022],[-3.4,0.025],[-3.3,0.029],[-3.2,0.032],[-3.1,0.036],[-3,0.041],[-2.9,0.046],[-2.8,0.051],[-2.7,0.057],[-2.6,0.063],[-2.5,0.07],[-2.4,0.077],[-2.3,0.085],[-2.2,0.093],[-2.1,0.102],[-2,0.111],[-1.9,0.121],[-1.8,0.131],[-1.7,0.142],[-1.6,0.153],[-1.5,0.165],[-1.4,0.177],[-1.3,0.189],[-1.2,0.202],[-1.1,0.215],[-1,0.228],[-0.9,0.241],[-0.8,0.255],[-0.7,0.268],[-0.6,0.281],[-0.5,0.294],[-0.4,0.306],[-0.3,0.317],[-0.2,0.328],[-0.1,0.337],[0,0.344],[0.1,0.349],[0.2,0.351],[0.3,0.35],[0.4,0.346],[0.5,0.337],[0.6,0.325],[0.7,0.308],[0.8,0.288],[0.9,0.264],[1,0.238],[1.1,0.21],[1.2,0.182],[1.3,0.154],[1.4,0.127],[1.5,0.103],[1.6,0.081],[1.7,0.062],[1.8,0.047],[1.9,0.034],[2,0.024],[2.1,0.017],[2.2,0.011],[2.3,0.007],[2.4,0.005],[2.5,0.003],[2.6,0.002],[2.7,0.001],[2.8,0.001],[2.9,0],[3,0],[3.1,0],[3.2,0],[3.3,0],[3.4,0],[3.5,0],[3.6,0],[3.7,0],[3.8,0],[3.9,0],[4,0]],:m]],:ticks=>[[-4,["-4%", "-4%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["Skewness: -0.6", "Skewness: -0.6"],:a], [["Kurtosis: 4", "Kurtosis: 4"],:o])
  end

  DRAWINGS["risk/tail-gini"] = lambda do |d|
    d.given(d.signed(["Average loss on the worst days (%)", "Average on the worst days (%)"],[-5.0, -4.0, -3.5, -3.0],:a,:labels=>[d.s("Worst 1.25%", "1.25%"),d.s("Worst 2.5%", "2.5%"),d.s("Worst 3.75%", "3.75%"),d.s("Worst 5%", "5%")], :xname => ["Share of the worst days counted", "Share of worst days"]), [["Bars: the average loss of the worst share of days", "Bars: average loss"],:a,:bar], [["Weights: 0.125, 0.25, 0.375, 0.25", "Weights: 0.125, 0.25, 0.375, 0.25"],:o,nil])
  end

  DRAWINGS["risk/volume-synchronized-probability-of-informed-trading-vpin"] = lambda do |d|
    d.given(d.rows(100,[["Bucket 1", "Bucket 1"],:t,[[70,:a,nil,["Bought: 70", "70"]],[30,:o,nil,["Sold: 30", "30"]]]],[["Bucket 2", "Bucket 2"],:t,[[50,:a,nil,["50", "50"]],[50,:o,nil,["50", "50"]]]],[["Bucket 3", "Bucket 3"],:t,[[35,:a,nil,["35", "35"]],[65,:o,nil,["65", "65"]]]],[["Bucket 4", "Bucket 4"],:t,[[80,:a,nil,["80", "80"]],[20,:o,nil,["20", "20"]]]]), [["Blue: buys in the bucket, orange: sells", "Blue: buys, orange: sells"],:a,nil], [["Buckets: 4", "Buckets: 4"],:v,nil], [["Volume of each: 100", "Volume of each: 100"],:g])
  end

  DRAWINGS["risk/trading-cost"] = lambda do |d|
    items = [[:fill, [[0, 0], [1, 10], [1, 17], [0, 7]], :o], [:line, [[-0.4, 0], [0, 0], [1, 10], [1.55, 10]], :a], [:line, [[0, 7], [1, 17]], :o],
             [:line, [[0, 12], [1, 12]], :v, true], [:gap, 0.5, 0, 5, :a, ["Half of permanent: 0.05%", "Half: 0.05%"], :right], [:gap, 0.5, 5, 12, :o, nil],
             [:text, 0.47, 7.4, ["Temporary: 0.07%", "0.07%"], :o, :end], [:dot, 0.5, 12, :v, ["Average cost: 0.12%", "Cost: 0.12%"], :upleft],
             [:text, 1.52, 7.7, ["Permanent: 0.10%", "Stays: 0.10%"], :a, :end]]
    d.given(d.plot(["Rise of the price", "Rise of the price"], [-0.4, 1.55], [-1.5, 19], items, :zero => true, :ticks => [[0, ["Order starts", "Start"]], [1, ["Order is done", "Done"]]]),
            [["Price in the market", "Price in the market"], :a, :line], [["Price that the order pays", "Price the order pays"], :o, :line])
  end

  DRAWINGS["risk/execution-schedule"] = lambda do |d|
    left = [100, 60, 35, 19, 9, 0].each_with_index.map { |v, i| [i, v] }
    items = [[:line, [[0, 100], [5, 0]], :n, true], [:line, [[0, 148], [5, 148]], :v], [:text, 2.5, 153, ["5 days in total", "5 days in total"], :v, :mid], [:line, [[1, 124], [5, 124]], :o], [:text, 3, 129, ["4 days left after day 1", "4 days left after day 1"], :o, :mid],
             [:line, left, :g], [:dots, left[2..], :g], [:dot, 0, 100, :a, ["Order: 100,000 shares", "Order: 100,000"], :upright], [:dot, 1, 60, :g, ["60,000 left", "60,000"], :downleft], [:text, 3.1, 45, ["Even pace", "Even pace"], :m, :start]]
    d.given(d.plot(["Shares still to sell (thousands)", "Shares still to sell (thousands)"], [0, 5], [0, 166], items, :left => 8, :right => 8, :ticks => (0..5).map { |i| [i, i.zero? ? "Start" : i == 5 ? "Day 5" : i.to_s] }),
            [["Hyperbolic sine for 4 days: 7.25", "Hyperbolic sine for 4 days: 7.25"], :o, :line], [["Hyperbolic sine for 5 days: 12.10", "Hyperbolic sine for 5 days: 12.10"], :v, :line])
  end

  # the risk that is left for every size of the hedge, lowest at the hedge ratio
  DRAWINGS["risk/hedging"] = lambda do |d|
    left = ->(h) { Math.sqrt(9 - 2 * h * 0.8 * 3 * 1.5 + (h * 1.5)**2) }
    d.given(d.plot(["Volatility of the two together, per day (%)", "Volatility of the two, per day (%)"], [0, 3.4], [0, 4],
                   [[:under, left, 0, 3.4, :n], [:line, left, :m], [:line, [[1.6, 0], [1.6, 1.8]], :g, true], [:dot, 0, 3, :o, "No hedge: 3%", :upright], [:dot, 1.6, 1.8, :g, "Hedge of 1.6: 1.8%", :up],
                    [:dot, 3.2, 3, :m, "Too large: 3%", :upleft]],
                   :ticks => [[0, "0"], [1, "1"], [1.6, "1.6"], [2, "2"], [3, "3"]], :xname => ["Value of the hedge for each 1 of the position", "Hedge for each 1 of the position"]),
            ["Volatility of the position: 3%", :o, :dot], ["Volatility of the hedge: 1.5%", :v], ["Correlation: 0.8", :a])
  end

  # the market value of a bank in a crisis against the capital it needs
  DRAWINGS["risk/systemic-risk"] = lambda do |d|
    d.given(d.plot(["Market value of the bank against the capital it needs", "Value and needed capital"], [0.4, 3.6], [0, 118],
                   [[:bar, 1, 0, 100, :a, 0.3], [:text, 1, 104, "100", :a], [:bar, 2, 0, 60, :a, 0.3], [:bar, 2, 60, 100, :v, 0.3], [:text, 2, 104, ["Lost: 40%", "Lost: 40%"], :v], [:text, 2, 27, "60", :t],
                    [:bar, 3, 0, 60, :a, 0.3], [:bar, 3, 60, 84.8, :e, 0.3], [:text, 3, 89, ["Needed: 84.8", "84.8"], :t], [:text, 3, 69, ["Shortfall: 24.8", "24.8"], :t], [:text, 3, 27, "60", :t]],
                   :ticks => [[1, ["Today", "Today"]], [2, ["In a crisis", "In a crisis"]], [3, ["Capital needed", "Needed"]]], :high => d.s(210, 200)),
            ["Debt: 1,000", :o], ["Capital needed: 8% of the assets", :g])
  end

  # the chance that a loss above the threshold goes even further
  DRAWINGS["risk/extreme-value-theory"] = lambda do |d|
    tail = ->(x) { 100 * (1 + 0.2 * (x - 2))**-5.0 }
    thin = ->(x) { 100 * Math.exp(-(x - 2)) }
    d.given(d.plot(["Chance that a loss above 2% is even larger", "Probability of a larger loss"], [1.4, 8], [0, 112],
                   [[:under, tail, 2, 8, :b], [:line, (0..60).map { |i| [2 + i / 10.0, tail.(2 + i / 10.0)] }, :g], [:line, (0..60).map { |i| [2 + i / 10.0, thin.(2 + i / 10.0)] }, :n, true],
                    [:line, [[2, 0], [2, 100]], :a, true], [:dot, 2, 100, :a, ["Threshold: 2%", "Threshold: 2%"], :right], [:dot, 5, tail.(5), :v, ["3% further: 9.5%", "3% further: 9.5%"], :upright]],
                   :ticks => [[2, "2%"], [3, "3%"], [4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"], [8, "8%"]], :xname => ["Loss in one day", "Loss in one day"], :high => d.s(220, 200)),
            ["Heavy tail, shape 0.2", :g, :line], ["Shape 0: 5% at the same point", :n, :dash], ["Scale: 1%", :o])
  end
end
