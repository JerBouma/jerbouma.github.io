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

  DRAWINGS["risk/absolute-value-garch"] = lambda do |d|
    d.plot(["Volatility of the next day for each shock (%)", "Next day's volatility (%)"], [-4, 4], [0.78, 1.72], [[:line, [[-4, 1.557], [0.5, 1.034], [4, 1.253]], :o], [:at, 0.5, :e, ["Shift: 0.5", "Shift: 0.5"]], [:level, 1.034, :a, nil], [:dot, -2, 1.325, :o, ["A fall of 2: 1.32", "Fall of 2: 1.32"], :upright], [:text, 3.95, 0.88, ["Without a shock: 1.03, of which 0.05 is the constant", "No shock: 1.03"], :a, :end], [:text, -3.95, 0.88, ["Constant: 0.05", "Constant: 0.05"], :g, :start], [:text, 3.95, 1.4, ["Less steep for a rise: gamma of 0.3", "Rise: less steep"], :v, :end]], :ticks => [[-4, "-4"], [-2, "-2"], [2, "2"], [4, "4"]])
  end

  DRAWINGS["risk/amihud-illiquidity"] = lambda do |d|
    d.rows(1.2, [["Move of the day: 1.2%", "Move of the day: 1.2%"], :a, [[1.2, :a, nil, "1.2%"]]], [["Traded at a price of 50", "Traded at a price of 50"], :o, [[1.2, :v, nil, ["1 million shares, so 50 million dollars", "1 million shares"]]]], [["For each million dollars: 0.024%", "Per million dollars: 0.024%"], :g, [[0.024, :g, nil, "", 50]]], :high => d.s(46, 42))
  end

  DRAWINGS["risk/amihud-lambda"] = lambda do |d|
    d.plot(["Size of the return (%)", "Size of the return (%)"], [0, 90], [0, 2.3], [[:line, [[0, 0], [90, 1.593]], :m, true], [:dots, E8.zip([50, 40, 60, 30, 80, 20, 45, 55]).map { |r, v| [v, r.abs] }, :a], [:text, 1, 2.05, ["Up: the return, without its sign", "Up: the return"], :a, :start], [:text, 89, 0.2, ["Across: dollars traded", "Across: dollars"], :o, :end], [:text, 71, 1.05, ["Slope: 0.018", "Slope: 0.018"], :m, :start]], :ticks => [[0, "0"], [40, "40"], [80, ["80 million", "80"]]])
  end

  DRAWINGS["risk/asymmetric-power-arch"] = lambda do |d|
    d.ranking([[1.04, :a, ["Yesterday's volatility", "Yesterday"]], [0.23, :o, ["The fall of 2%", "Fall of 2%"]], [0.11, :v, ["Extra, as it is a fall", "Extra: a fall"]], [0.05, :g, ["Constant", "Constant"]]], ["Parts of the volatility to the power 1.5", "Volatility to the power 1.5"])
  end

  DRAWINGS["risk/autocorrelation-acf"] = lambda do |d|
    d.plot(["Return of each day and of the day after (%)", "Each day and the day after (%)"], [1, 7], [-2.1, 2.7], [[:level, 0.2, :v], [:text, 6.95, -1.75, ["Average: 0.2", "Average: 0.2"], :v, :end], [:line, E8[0..6].each_with_index.map { |v, i| [i + 1, v] }, :a], [:line, E8[1..7].each_with_index.map { |v, i| [i + 1, v] }, :o], [:dots, E8[0..6].each_with_index.map { |v, i| [i + 1, v] }, :a], [:dots, E8[1..7].each_with_index.map { |v, i| [i + 1, v] }, :o], [:text, 1.1, 2.35, ["The day", "The day"], :a, :start], [:text, 1.1, -1.75, ["The day after", "The day after"], :o, :start]], :ticks => [[1, ["Day 1", "1"]], [4, "4"], [7, "7"]])
  end

  DRAWINGS["risk/average-drawdown"] = lambda do |d|
    d.signed(["Fall below the highest value so far, each day (%)", "Fall below the high, each day (%)"], FALLS, :o, :levels => [[-5.0, :v, ["Average of the 14 days: -5.0", "14 days: -5.0"]]])
  end

  DRAWINGS["risk/central-moments"] = lambda do |d|
    d.signed(["Distance of each return from the average, cubed", "Distance from the average, cubed"], F8.map { |v| (v**3).round(1) + 0.0 }, :a, :labels => F8.map { |v| "#{v}%" }, :levels => [[-4.66, :m, ["Average: -4.7", "-4.7"], :start]], :notes => [[0.02, -17, ["Average return: 0%", "Average return: 0%"], :o, :start], [0.02, -25, ["Order: 3, so it is cubed", "Order: 3, a cube"], :v, :start], [0.02, -33, ["8 days", "8 days"], :g, :start]])
  end

  DRAWINGS["risk/component-garch"] = lambda do |d|
    d.zoom(["Variance of today: 1.46", "Variance today: 1.46"], :t, [0.264, :m, nil, "0.26"], [1.2, :v, nil, ["The slow part: 1.20", "Slow part: 1.20"]], [[0.224, :o, ["Shock of 2%, squared, above the slow part", "Shock above it"], "0.22"], [0.04, :a, ["Yesterday", "Before"], "0.04"]])
  end

  DRAWINGS["risk/component-value-at-risk"] = lambda do |d|
    d.share(["Value at Risk of the portfolio: 3%", "Portfolio VaR: 3%"], [1.8, :a, ["Technology", "Tech"], "1.8%"], [0.5, :o, ["Banks", "Banks"], "0.5%"], [0.4, :v, ["Energy", "Oil"], "0.4%"], [0.3, :g, ["Bonds", "Bonds"], "0.3%"], :tone => :m)
  end

  DRAWINGS["risk/conditional-drawdown-at-risk-cdar"] = lambda do |d|
    d.signed(["Fall below the highest value so far, each day (%)", "Fall below the high, each day (%)"], FALLS, FALLS.map { |v| v <= -8.9 ? :o : :n }, :levels => [[-9.75, :v, ["The 2 deepest: -9.75", "2 deepest: -9.75"], :start]])
  end

  DRAWINGS["risk/conditional-value-at-risk-cvar"] = lambda do |d|
    d.signed(["Twenty daily returns, worst to best (%)", "Twenty returns, worst to best (%)"], D20, [:o] * 2 + [:n] * 18, :levels => [[-3.5, :v, ["Average of the 2 worst days: -3.5", "The 2 worst days: -3.5"]]])
  end

  DRAWINGS["risk/copula-parameters"] = lambda do |d|
    d.plot(["Rank of share B", "Rank of share B"], [0, 1], [0, 1.02], [[:line, [[0, 0], [1, 1]], :m, true], [:dots, [2, 1, 5, 3, 4, 9, 6, 7, 11, 8, 12, 10, 16, 13, 14, 19, 15, 20, 17, 18].each_with_index.map { |v, i| [(i + 1) / 21.0, v / 21.0] }, :m], [:text, 0.02, 0.9, ["Up: the rank of share B, u to v", "Up: share B"], :o, :start], [:text, 0.98, 0.1, ["Across: the rank of share A", "Across: share A"], :a, :end]], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"]])
  end

  DRAWINGS["risk/cornish-fisher-cvar"] = lambda do |d|
    d.rows(3.72, [["Standard deviation: 1.5", "Standard deviation: 1.5"], :v, [[1.5, :v]]], [["Times 2.48, for the tail with its skew and fat tails", "Times 2.48, for the tail"], :o, [[3.72, :o]]], [["Less the mean return of 0.1", "Less the mean of 0.1"], :a, [[3.62, :m, nil, ["Average loss in the tail: 3.62", "Loss: 3.62"]], [0.1, :a, nil, ""]]], :high => d.s(46, 42))
  end

  DRAWINGS["risk/cornish-fisher-var"] = lambda do |d|
    d.ruler(["Daily return (%)", "Daily return (%)"], -3.2, 0.6, [[0.1, :a, ["Mean: 0.1", "Mean: 0.1"]], [-2.54, :o, ["Cornish-Fisher, z at -1.762: -2.54", "z at -1.762: -2.54"]], [-2.37, :m, ["Normal, z at -1.645: -2.37", "Normal: -2.37"], :down]], :spans => [[-1.4, 0.1, :v, ["One standard deviation: 1.5", "Std: 1.5"]]])
  end

  DRAWINGS["risk/corwin-schultz-spread"] = lambda do |d|
    d.signed(["Spread estimated from each pair of days (%)", "Spread from each pair of days (%)"], [0.8, 0.2, 0, 0.6, 0.4], :a, :labels => ["1-2", "2-3", "3-4", "4-5", "5-6"], :levels => [[0.4, :m]], :notes => [[0.45, 0.45, ["Average: 0.4", "Average: 0.4"], :m]])
  end

  DRAWINGS["risk/downside-deviation"] = lambda do |d|
    d.signed(["Eight daily returns (%)", "Eight daily returns (%)"], E8, E8.map { |v| v.negative? ? :o : :n }, :notes => [[0.99, 1.85, ["8 days, all of them count in the average", "Divided by all 8 days"], :v, :end]])
  end

  DRAWINGS["risk/drawdown-at-risk-dar"] = lambda do |d|
    d.signed(["Fall of each day, deepest first (%)", "Fall of each day, deepest first (%)"], FALLS.sort, :a, :levels => [[-9.07, :o, ["10% of the days fall deeper: -9.1", "10% fall deeper: -9.1"]]])
  end

  DRAWINGS["risk/drawdown-series"] = lambda do |d|
    d.plot(["Value of the investment", "Value"], [0, 14], [86, 133], [[:fill, TRIP + (0..14).map { |i| [i, TRIP[0..i].map(&:last).max] }.reverse, :m], [:line, (0..14).map { |i| [i, TRIP[0..i].map(&:last).max] }, :o, true], [:line, TRIP, :a], [:dot, 9, 124, :o, ["Highest so far: 124", "High: 124"], :up], [:dot, 9, 93, :a, ["Day 9: 93", "Day 9: 93"], :downright], [:gap, 9, 93, 124, :m, ["-25%", "-25%"], :right]], :ticks => [[0, "0"], [5, "5"], [9, "9"], [14, ["Day 14", "14"]]])
  end

  DRAWINGS["risk/drawdown-statistics"] = lambda do |d|
    d.plot(["Fall below the highest value (%)", "Fall below the high (%)"], [0, 12], [-30, 4], [[:line, [[0, 0], [2, 0], [3, -6], [4, -13], [5, -19], [6, -25], [7, -22], [8, -18], [9, -19], [10, -14], [12, -10]], :m], [:line, [[6, -25], [12, -25]], :o, true], [:gap, 12, -25, -10, :m, ["60% recovered", "60%"], :left], [:dot, 6, -25, :o, ["Deepest: -25%", "Deepest: -25%"], :left], [:dot, 12, -10, :a, ["Today: -10%", "Today: -10%"], :upleft]], :zero => true)
  end

  DRAWINGS["risk/entropic-drawdown-at-risk-edar"] = lambda do |d|
    d.ruler(["Fall below the highest value (%)", "Fall below the high (%)"], -11.4, -8.4, [[-10.6, :o, ["Deepest of the 20 falls: -10.6", "Deepest: -10.6"]], [-10.17, :a, ["EDaR, with z at 0.9: -10.2", "z at 0.9: -10.2"], :down], [-9.07, :v, ["DaR for 10% of the days: -9.1", "DaR, 10%: -9.1"]]], :spans => [[-10.17, -9.07, :n, nil]])
  end

  DRAWINGS["risk/entropic-risk-measure-erm"] = lambda do |d|
    d.signed(["Weight of each return, worst to best", "Weight of each return"], D20.map { |r| Math.exp(-r).round(1) }, :o, :notes => [[0.99, 47, ["Risk aversion z: 1", "z: 1"], :a, :end], [0.99, 38, ["Average of the twenty weights: 4.95", "Average weight: 4.95"], :o, :end], [0.99, 29, ["For the worst 10% of days: 0.10", "Worst 10%: 0.10"], :v, :end]])
  end

  DRAWINGS["risk/entropic-value-at-risk-evar"] = lambda do |d|
    d.ruler(["Daily return (%)", "Daily return (%)"], -4.1, 0.6, [[0.1, :a, ["Mean: 0.1", "Mean: 0.1"]], [-3.57, :o, ["EVaR for the worst 5%: -3.57", "EVaR: -3.57"]], [-2.99, :m, ["CVaR: -2.99", "CVaR: -2.99"], :down], [-2.37, :m, ["VaR: -2.37", "-2.37"]]], :spans => [[-1.4, 0.1, :v, ["One standard deviation: 1.5", "Std: 1.5"]]])
  end

  DRAWINGS["risk/ewma-volatility"] = lambda do |d|
    d.rows(9, [["Variance of yesterday: 1.25", "Variance of yesterday: 1.25"], :o, [[1.25, :o]]], [["Yesterday's return of -3%, squared: 9", "Return of -3%, squared: 9"], :v, [[9, :v]]], [["Lambda takes 94% of the first and 6% of the second: 1.72", "94% of the first, 6% of the second: 1.72"], :a, [[1.175, :o, nil, ["1.18", ""]], [0.54, :v, nil, ["0.54", ""]]]], :high => d.s(46, 42))
  end

  DRAWINGS["risk/expected-quadratic-shortfall-eqs"] = lambda do |d|
    d.signed(["Squared loss of each day, largest first", "Squared loss, largest first"], [16.0, 9.0, 3.2, 2.3, 1.2, 0.6, 0.4, 0.1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [:o] + [:n] * 19, :levels => [[9.0, :a, ["Level: 9", "Level: 9"]]], :notes => [[0.99, 14.6, ["20 days", "20 days"], :v, :end], [0.99, 12.2, ["Worst 10% of them", "Worst 10%"], :g, :end], [0.08, 14.6, ["7 above the level", "7 above it"], :o, :start]])
  end

  DRAWINGS["risk/expectile-var"] = lambda do |d|
    d.signed(["Distance of each return from the expectile of -1.59%", "Distance from the expectile, -1.59%"], D20.map { |r| (r + 1.59).round(1) }, D20.map { |r| r < -1.59 ? :o : :a }, :notes => [[0.02, 3.6, ["Below it, times 0.9: 0.18 on average", "Below, times 0.9: 0.18"], :o, :start], [0.02, 2.6, ["Above it, times 0.1: 0.18 on average", "Above, times 0.1: 0.18"], :a, :start]])
  end

  DRAWINGS["risk/exponential-garch"] = lambda do |d|
    d.terms(["What each term adds to the log of the variance", "Added to the log variance"], [0.01, :g, ["Constant", "Constant"]], [0.18, :o, ["Size of the shock", "Size"]], [0.16, :v, ["Sign of the shock", "Sign"]], [0.21, :a, ["Yesterday's variance", "Yesterday"]], [0.56, :m, ["Log of the variance", "Log variance"]])
  end

  DRAWINGS["risk/fat-tails"] = lambda do |d|
    d.plot(["Returns in standard deviations", "Returns in deviations"], [-5, 5], [0, 1.3], [[:line, d.bell(0, 1), :m, true], [:line, ->(v) { 1.149 * (1 + (v * v * 1.4) / 7)**-4 }, :a], [:text, 0.9, 1.12, ["Fat tails, a kurtosis of 5", "Kurtosis: 5"], :a, :start], [:text, 1.5, 0.55, ["Normal, a kurtosis of 3", "Normal: 3"], :m, :start], [:text, -4.9, 0.16, ["More large falls", "More falls"], :a, :start]], :ticks => [[-4, "-4"], [-2, "-2"], [0, "0"], [2, "2"], [4, "4"]])
  end

  DRAWINGS["risk/garch-parameters"] = lambda do |d|
    d.ranking([[0.88, :a, ["Beta: yesterday's variance", "Beta"]], [0.08, :o, ["Alpha: the last shock", "Alpha"]], [0.04, :g, ["Long-run variance", "Long run"]]], ["Weights in the variance of today", "Weights in today's variance"])
  end

  DRAWINGS["risk/garch-volatility-forecast"] = lambda do |d|
    d.plot(["Forecast of the variance", "Forecast of the variance"], [1, 60], [1.0, 3.05], [[:level, 1.25, :a], [:text, 36, 1.08, ["Long-run level: 1.25", "Long run: 1.25"], :a], [:line, ->(h) { 1.25 + 1.6 * 0.96**(h - 1) }, :v], [:at, 10, :g, ["10 days", "10 days"]], [:dot, 1, 2.85, :o, ["Tomorrow: 2.85", "2.85"], :upright], [:dot, 10, 2.358, :m, ["2.36", "2.36"], :upright], [:text, 24, 2.1, ["The gap shrinks by 4% a day", "4% a day"], :v, :start]], :ticks => [[30, "30"], [60, ["60 days", "60"]]])
  end

  DRAWINGS["risk/garch-volatility-model"] = lambda do |d|
    d.rows(4, [["Yesterday's shock of -2%, squared: 4", "Shock of -2%, squared: 4"], :o, [[4, :o]]], [["Yesterday's variance: 1.25", "Yesterday's variance: 1.25"], :a, [[1.25, :a]]], [["Today's variance: a constant of 0.05, 8% of the first and 88% of the second", "Today: 0.05, 8% and 88% of these"], :g, [[0.05, :g, nil, ""], [0.32, :o, nil, "0.32"], [1.1, :a, nil, "1.10"]]], :high => d.s(46, 42))
  end

  DRAWINGS["risk/garman-klass-volatility"] = lambda do |d|
    d.plot(["Price during one day", "Price during one day"], [0, 10], [93, 107.4], [[:fill, [[0, 95], [10, 95], [10, 105], [0, 105]], :m], [:line, [[0, 98], [1, 97], [2, 95], [3, 96.5], [4, 99.5], [5, 98.5], [6, 102], [7, 105], [8, 103.6], [9, 104], [10, 103]], :m], [:dot, 0, 98, :g, ["Open: 98", "Open: 98"], :upright], [:dot, 2, 95, :o, ["Low: 95", "Low: 95"], :downright], [:dot, 7, 105, :a, ["High: 105", "High: 105"], :up], [:dot, 10, 103, :v, ["Close: 103", "Close: 103"], :downleft]])
  end

  DRAWINGS["risk/garman-klass-yang-zhang-volatility"] = lambda do |d|
    d.plot(["Price over the end of one day and the next", "Price over two days"], [0, 12], [95.6, 108.4], [[:line, [[0, 100.4], [0.7, 98.7], [1.4, 100], [2, 99]], :m], [:line, [[3, 101], [4, 99.4], [5, 98], [6, 100.5], [7, 102], [8, 104.6], [9, 106], [10, 103.8], [11, 104.4], [12, 103]], :m], [:line, [[2, 99], [3, 101]], :m, true], [:dot, 2, 99, :y, ["Last close: 99", "Last: 99"], :down], [:dot, 3, 101, :g, ["Open: 101", "Open: 101"], :up], [:dot, 5, 98, :o, ["Low: 98", "Low: 98"], :downright], [:dot, 9, 106, :a, ["High: 106", "High: 106"], :up], [:dot, 12, 103, :v, ["Close: 103", "Close: 103"], :downleft]])
  end

  DRAWINGS["risk/gaussian-cvar"] = lambda do |d|
    d.plot(["Daily returns, assumed to be normal (%)", "Daily returns, normal (%)"], [-4.6, 4.6], [0, 1.16], [[:under, d.bell(0.1, 1.5), -4.6, -2.37, :g], [:line, d.bell(0.1, 1.5), :m], [:line, [[0.1, 0], [0.1, 1]], :a], [:line, [[-2.37, 0], [-2.37, 0.2585]], :o], [:line, [[0.1, 0.46], [1.6, 0.46]], :v], [:dot, -2.99, 0, :m], [:text, 0.1, 1.07, ["Mean: 0.1", "Mean: 0.1"], :a], [:text, 2.4, 0.44, ["Standard deviation: 1.5", "Std: 1.5"], :v, :start], [:text, -2.45, 0.42, ["Height at the edge: 0.103", "Height: 0.103"], :o, :end], [:text, -3.3, 0.2, ["Worst 5%", "5%"], :g, :end]], :ticks => [[-2.99, "-2.99"], [0.1, "0.1"], [1.6, "1.6"]])
  end

  DRAWINGS["risk/gaussian-var"] = lambda do |d|
    d.plot(["Daily returns, assumed to be normal (%)", "Daily returns, normal (%)"], [-4.6, 4.6], [0, 1.16], [[:under, d.bell(0.1, 1.5), -4.6, -2.37, :m], [:line, d.bell(0.1, 1.5), :m], [:line, [[0.1, 0], [0.1, 1]], :a], [:line, [[-2.37, 0], [-2.37, 0.46]], :o], [:line, [[0.1, 0.46], [1.6, 0.46]], :v], [:text, 0.1, 1.07, ["Mean: 0.1", "Mean: 0.1"], :a], [:text, 2.4, 0.44, ["Standard deviation: 1.5", "Std: 1.5"], :v, :start], [:text, -2.5, 0.52, ["1.645 deviations below", "z: -1.645"], :o, :end], [:text, -2.95, 0.04, ["5%", "5%"], :t]], :ticks => [[-2.37, "-2.37"], [0.1, "0.1"], [1.6, "1.6"]])
  end

  DRAWINGS["risk/gini-mean-difference-gmd"] = lambda do |d|
    d.plot(["The six pairs of four returns (%)", "Six pairs of four returns (%)"], [0.5, 6.5], [-2.3, 2.7], [*[[2.0, 0.8], [2.0, -0.4], [2.0, -1.6], [0.8, -0.4], [0.8, -1.6], [-0.4, -1.6]].each_with_index.flat_map { |(p, q), i| [[:gap, i + 1, q, p, :m, (p - q).round(1).to_s, :right], [:dot, i + 1, p, :a], [:dot, i + 1, q, :o]] }, [:text, 6.45, 1.9, ["The higher return of the pair", "Higher"], :a, :end], [:text, 0.55, -1.9, ["The lower one", "Lower"], :o, :start]])
  end

  DRAWINGS["risk/glosten-jagannathan-runkle-garch"] = lambda do |d|
    d.pillars([["After a rise of 2%: 1.47", "Rise: 1.47"], :t, [[0.05, :g], [1.1, :a, nil, "1.10"], [0.32, :o, nil, "0.32"]]], [["After a fall of 2%: 1.87", "Fall: 1.87"], :t, [[0.05, :g], [1.1, :a, nil, "1.10"], [0.32, :o, nil, "0.32"], [0.4, :v, nil, "0.40"]]], :note => ["Extra for a fall", "Extra"], :note_at => 1.67, :note_tone => :v)
  end

  DRAWINGS["risk/hasbrouck-lambda"] = lambda do |d|
    d.signed(["Return, times its sign and the root of the volume", "Return, sign and root of volume"], E8.zip([50, 40, 60, 30, 80, 20, 45, 55]).map { |r, v| (r.abs * Math.sqrt(v)).round(1) }, :m, :labels => E8.map { |v| "#{v}%" }, :notes => [[0.99, 14.2, ["Return: 1.2% on the first day", "Return: 1.2%"], :a, :end], [0.99, 11.9, ["Sign: 1, as buyers led", "Sign: 1"], :v, :end], [0.99, 9.6, ["Dollars traded: 50 million", "Traded: 50 million"], :o, :end]])
  end

  DRAWINGS["risk/higher-moment-coherent-risk-hmcr"] = lambda do |d|
    d.plot(["The measure for each level (%)", "The measure for each level (%)"], [0, 4], [3.5, 5.3], [[:line, ->(c) { c + 4 * Math.sqrt(D20.sum { |r| [-r - c, 0].max**2 } / 20) }, :m], [:line, [[2.86, 3.5], [2.86, 3.89]], :a, true], [:dot, 2.86, 3.89, :a, ["Level of 2.86: 3.89", "Level 2.86: 3.89"], :up], [:text, 3.95, 5.1, ["Losses beyond the level, squared", "Beyond the level, squared"], :o, :end], [:text, 3.95, 4.82, ["For the worst 25% of days", "For the worst 25%"], :v, :end]], :ticks => [[0, "0"], [1, "1"], [2, "2"], [2.86, "2.86"], [4, "4"]])
  end

  DRAWINGS["risk/hill-estimator"] = lambda do |d|
    d.signed(["Log distance of each loss from the fifth largest, 3%", "Log distance from a loss of 3%"], [0.69, 0.51, 0.29, 0.15], :n, :labels => [["Loss of 6%", "6%"], ["Loss of 5%", "5%"], ["Loss of 4%", "4%"], ["Loss of 3.5%", "3.5%"]].map { |l| d.s(*l) }, :levels => [[0.41, :a, ["Average, the Hill shape: 0.41", "Hill shape: 0.41"]]])
  end

  DRAWINGS["risk/historic-entropic-value-at-risk"] = lambda do |d|
    d.plot(["Bound on the loss for each z (%)", "Bound for each z (%)"], [0.3, 2.4], [3.2, 6.4], [[:line, ->(z) { z * Math.log(D20.sum { |r| Math.exp(-r / z) } / 20 / 0.1) }, :m], [:line, [[0.59, 3.2], [0.59, 3.72]], :a, true], [:dot, 0.59, 3.72, :a], [:text, 0.33, 4.35, ["Lowest at a z of 0.59: 3.72", "z of 0.59: 3.72"], :a, :start], [:text, 2.36, 4.05, ["Average over the twenty returns", "From twenty returns"], :o, :end], [:text, 2.36, 3.6, ["For the worst 10% of days", "For the worst 10%"], :v, :end]], :ticks => [[0.59, "0.59"], [1, "1"], [1.5, "1.5"], [2, "2"]])
  end

  DRAWINGS["risk/integrated-garch"] = lambda do |d|
    d.flow([1.15, :a, ["92% of yesterday's 1.25", "Yesterday"]], [0.32, :o, ["8% of the squared shock", "Shock"]], [0.05, :g, ["Constant", "Constant"]], [nil, :m, ["Today", "Today"]])
  end

  DRAWINGS["risk/kernel-cvar"] = lambda do |d|
    d.plot(["Twenty daily returns, smoothed (%)", "Twenty returns, smoothed (%)"], [-7, 1], [-0.12, 1.75], [[:under, KERNEL, -7, -2.56, :g], [:line, KERNEL, :m], [:line, [[-2.56, -0.12], [-2.56, 0.55]], :m, true], [:dots, D20.select { |r| r <= 1 }.map { |r| [r, 0.0] }, :o], [:dot, -3.64, 0.65, :m, ["Average of the tail: -3.64", "Average: -3.64"], :upleft], [:line, [[-3.64, 0], [-3.64, 0.65]], :m, true], [:text, -4.9, 0.25, ["Worst 10%", "10%"], :g, :end], [:text, -6.9, 1.6, ["Width of the smoothing: 0.8", "Width: 0.8"], :v, :start], [:text, -6.9, 1.35, ["Dots: the returns", "Dots: returns"], :o, :start]], :ticks => [[-6, "-6"], [-4, "-4"], [-2.56, "-2.56"], [0, "0"]])
  end

  DRAWINGS["risk/kernel-var"] = lambda do |d|
    d.plot(["Twenty daily returns, smoothed (%)", "Twenty returns, smoothed (%)"], [-6.2, 5.4], [-0.1, 1.75], [[:under, KERNEL, -6.2, -2.56, :g], [:line, KERNEL, :m], [:line, [[-2.56, -0.1], [-2.56, 0.9]], :a], [:dots, D20.map { |r| [r, 0.0] }, :o], [:text, -2.7, 0.98, ["Kernel VaR: -2.56", "VaR: -2.56"], :a, :end], [:text, -3.3, 0.18, ["10%", "10%"], :g], [:text, 2.4, 1.2, ["Width of the smoothing: 0.8", "Width: 0.8"], :v, :start], [:text, 5.3, 0.4, ["The returns", "Returns"], :o, :end]], :ticks => [[-4, "-4"], [-2, "-2"], [0, "0"], [2, "2"], [4, "4"]])
  end

  DRAWINGS["risk/kurtosis"] = lambda do |d|
    d.signed(["Distance in standard deviations, to the fourth power", "Distance, to the fourth power"], [0.24, 0.03, 0.01, 0.1, 0.0, 0.0, 0.03, 32.7], :a, :labels => F8.map { |v| "#{v}%" }, :notes => [[0.02, 28, ["Together: 33.1", "Together: 33.1"], :a, :start], [0.02, 22, ["8 returns", "8 returns"], :o, :start]])
  end

  DRAWINGS["risk/laplace-cvar"] = lambda do |d|
    d.plot(["Daily returns, assumed to be Laplace (%)", "Daily returns, Laplace (%)"], [-5.2, 5.2], [0, 1.16], [[:under, ->(v) { Math.exp(-(v - 0.1).abs / 1.0607) }, -5.2, -2.34, :o], [:line, ->(v) { Math.exp(-(v - 0.1).abs / 1.0607) }, :m], [:line, [[0.1, 0], [0.1, 1]], :a], [:line, [[-3.4, 0.24], [-2.34, 0.24]], :v], [:dot, -3.4, 0, :m], [:text, 0.35, 0.98, ["Mean: 0.1", "Mean: 0.1"], :a, :start], [:text, -2.34, 0.31, ["Scale: 1.06", "Scale: 1.06"], :v, :end], [:text, -5.1, 0.12, ["Worst 5%", "5%"], :o, :start]], :ticks => [[-3.4, "-3.40"], [0.1, "0.1"], [4, "4"]])
  end

  DRAWINGS["risk/logistic-cvar"] = lambda do |d|
    d.plot(["Daily returns: logistic, and normal dashed (%)", "Logistic, and normal dashed (%)"], [-5.2, 5.2], [0, 1.22], [[:under, ->(v) { 1.13 / Math.cosh((v - 0.1) / 1.654)**2 }, -5.2, -2.34, :o], [:line, d.bell(0.1, 1.5), :m, true], [:line, ->(v) { 1.13 / Math.cosh((v - 0.1) / 1.654)**2 }, :m], [:line, [[0.1, 0], [0.1, 1.13]], :a], [:line, [[0.1, 0.4], [0.927, 0.4]], :v], [:dot, -3.18, 0, :m], [:text, 0.7, 1.13, ["Mean: 0.1", "Mean: 0.1"], :a, :start], [:text, 2.2, 0.55, ["Scale: 0.83", "Scale: 0.83"], :v, :start], [:text, -3.1, 0.3, ["Worst 5%", "Worst 5%"], :o, :end]], :ticks => [[-3.18, "-3.18"], [0.1, "0.1"], [4, "4"]])
  end

  DRAWINGS["risk/marginal-expected-shortfall-mes"] = lambda do |d|
    d.plot(["Return of the firm (%)", "Return of the firm (%)"], [-4.6, 3.8], [-4.4, 4.2], [[:line, [[-2.4, -4.4], [-2.4, 4.2]], :v, true], [:dots, D20.drop(2).zip([-1.2, -2.0, 0.3, -1.4, 0.2, -0.9, 0.5, -0.4, 1.1, -0.3, 1.0, 0.4, 1.6, 0.5, 2.1, 1.3, 1.8, 3.0]), :n], [:dot, -4.0, -3.2, :o, ["-3.2", "-3.2"], :upright], [:dot, -3.0, -2.0, :o, ["-2.0", "-2.0"], :up], [:text, -2.55, 3.4, ["The market's 2 worst days", "2 worst|days"], :v, :end]], :xname => ["Return of the market (%)", "Return of the market (%)"], :zero => true)
  end

  DRAWINGS["risk/martin-liquidity-index"] = lambda do |d|
    d.areas(["Width: volume, area: the price move squared", "Width: volume, area: move squared"], [2, 2, :a, ["Move of 2: 4", "4"], ["2 million shares", "2 million"], :o], [1, 1, :a, ["-1: 1", "1"], ["1 million", "1"], :o], [3, 3, :a, ["Move of 3: 9", "9"], ["3 million shares", "3 million"], :o])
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
    d.plot(["Eight daily returns and their average (%)", "Eight daily returns (%)"], [0.5, 8.5], [-2.6, 2.6], [[:line, [[0.5, 0.2], [8.5, 0.2]], :o], *E8.each_with_index.map { |v, i| [:gap, i + 1, 0.2, v, :m] }, *E8.each_with_index.map { |v, i| [:dot, i + 1, v, :a, v.to_s, v > 0.2 ? :up : :down] }, [:text, 6.6, 1.9, ["Average: 0.2", "Average: 0.2"], :o]], :ticks => [[1, ["Day 1", "1"]], [8, ["8 days", "8 days"]]])
  end

  DRAWINGS["risk/mean-excess-function"] = lambda do |d|
    d.areas(["Losses above the threshold of 1% (%)", "Losses above a threshold of 1%"], *[[4.0, 3.0], [3.0, 2.0], [1.8, 0.8], [1.5, 0.5], [1.1, 0.1]].each_with_index.map { |(l, e), i| [1, l, :n, nil, ["Loss #{i + 1}", "#{i + 1}"], :o, [e, :a, e > 0.4 ? e.to_s : nil]] })
  end

  DRAWINGS["risk/news-impact-curve"] = lambda do |d|
    d.plot(["Variance of the next day for each shock", "Next day's variance"], [-3, 3], [1.0, 2.0], [[:line, ->(z) { 1.25 * Math.exp(0.3 * (-0.1 * z + 0.07 * (z * z - 1))) }, :o], [:level, 1.25, :a], [:text, 2.95, 1.11, ["Long-run variance: 1.25", "Long run: 1.25"], :a, :end], [:line, [[-2, 1.0], [-2, 1.414]], :e, true], [:dot, -2, 1.414, :e, ["A shock of -2: 1.41", "Shock of -2: 1.41"], :upright], [:text, 2.95, 1.88, ["Weight of the news: 0.3", "Weight: 0.3"], :o, :end], [:text, 2.95, 1.76, ["Tilt for its sign: -0.1", "Tilt: -0.1"], :v, :end], [:text, 2.95, 1.64, ["Bend for its size: 0.07", "Bend: 0.07"], :g, :end]], :ticks => [[-3, "-3"], [-2, "-2"], [0, "0"], [3, "3"]], :xname => nil)
  end

  DRAWINGS["risk/nonlinear-asymmetric-garch"] = lambda do |d|
    d.plot(["Variance of the next day for each shock", "Next day's variance"], [-4, 4], [0, 3.3], [[:under, ->(z) { 0.05 }, -4, 4, :g], [:fill, [[-4, 0.05], [4, 0.05], [4, 1.15], [-4, 1.15]], :a], [:line, ->(z) { 1.15 + 0.1 * (z - 0.5)**2 }, :o], [:at, 0.5, :v, ["Shift: 0.5", "Shift: 0.5"]], [:dot, -2, 1.775, :o, ["A fall of 2: 1.78", "Fall of 2: 1.78"], :upright], [:text, 2.2, 0.55, ["Yesterday's variance: 1.10", "Yesterday: 1.10"], :t, :mid], [:text, -3.95, 0.28, ["Constant: 0.05", "Constant: 0.05"], :g, :start]], :ticks => [[-4, "-4"], [-2, "-2"], [2, "2"], [4, "4"]])
  end

  DRAWINGS["risk/nonlinear-garch"] = lambda do |d|
    d.stack(["Volatility to the power 1.5: 1.32", "To the power 1.5: 1.32"], [1.04, :a, ["Yesterday's volatility, times 0.88", "Yesterday, times 0.88"]], [0.23, :o, ["A move of 2%, up or down, times 0.08", "Move of 2%, times 0.08"]], [0.05, :g, ["Constant", "Constant"]])
  end

  DRAWINGS["risk/pain-index"] = lambda do |d|
    d.plot(["Depth below the highest value so far (%)", "Depth below the high (%)"], [1, 20], [0, 12], [[:fill, [[1, 0]] + FALLS.each_with_index.map { |v, i| [i + 1, -v] } + [[20, 0]], :o], [:line, FALLS.each_with_index.map { |v, i| [i + 1, -v] }, :o], [:level, 3.5, :m, ["Average: 3.5", "3.5"]], [:text, 1.2, 10.8, ["All depths together: 69.7", "Together: 69.7"], :o, :start]], :ticks => [[1, ["Day 1", "1"]], [20, ["20 days", "20 days"]]])
  end

  DRAWINGS["risk/parkinson-volatility"] = lambda do |d|
    d.plot(["Price during one day", "Price during one day"], [0, 10], [93, 107.4], [[:level, 105, :a, ["High: 105", "High: 105"]], [:level, 95, :o, ["Low: 95", "Low: 95"]], [:line, [[0, 99], [1, 97.5], [2, 95], [3, 97], [4, 99.5], [5, 98.5], [6, 102], [7, 105], [8, 103], [9, 103.6], [10, 102]], :m]])
  end

  DRAWINGS["risk/partial-moments"] = lambda do |d|
    d.signed(["Shortfall below 0%, squared", "Shortfall below 0%, squared"], E8.map { |v| ([-v, 0].max**2).round(2) }, :o, :labels => E8.map { |v| "#{v}%" }, :notes => [[0.02, 2.4, ["Order: 2, so it is squared", "Order: 2, a square"], :v, :start], [0.02, 2.0, ["8 days", "8 days"], :g, :start]])
  end

  DRAWINGS["risk/price-impact"] = lambda do |d|
    d.plot(["Change of the price (dollars)", "Price change (dollars)"], [-4, 5], [-0.62, 0.72], [[:line, [[-4, -0.537], [5, 0.671]], :m, true], [:dots, [[2, 0.3], [4, 0.5], [1, 0.1]], :g], [:dots, [[-1, -0.2], [-3, -0.4], [-2, -0.3]], :o], [:text, 1.2, -0.1, ["Bought: b is 1", "Bought: +1"], :g, :start], [:text, -1.2, 0.12, ["Sold: b is -1", "Sold: -1"], :o, :end], [:text, -3.95, 0.6, ["Up: the change of the price", "Up: price change"], :a, :start], [:text, 4.95, -0.5, ["Across: the volume, in millions", "Across: volume"], :v, :end]], :zero => :both, :xname => ["Net volume (million shares)", "Net volume (millions)"])
  end

  DRAWINGS["risk/realized-variance"] = lambda do |d|
    d.flow([0.16, :a, ["9:30", "9:30"]], [0.36, :a, ["10:30", "10:30"]], [0.81, :a, ["11:30", "11:30"]], [0.04, :a, ["12:30", "12:30"]], [0.25, :a, ["13:30", "13:30"]], [0.09, :a, ["14:30", "14:30"]], [nil, :m, ["The day", "Day"]])
  end

  DRAWINGS["risk/return-distribution"] = lambda do |d|
    d.signed(["Number of days in each bin", "Days in each bin"], [1, 1, 1, 4, 4, 5, 3, 1], [:n] * 6 + [:a, :n], :labels => %w[-4 -3 -2 -1 0 1 2 3], :notes => [[0.02, 4.6, ["Bins of 1 point", "Bins of 1 point"], :o, :start], [0.99, 4.6, ["A return of 1.9 falls in bin 2", "1.9: bin 2"], :a, :end]])
  end

  DRAWINGS["risk/return-to-turnover-ratio"] = lambda do |d|
    d.signed(["Move and turnover of two days (%)", "Move and turnover (%)"], [1.2, 0.5, 0.8, 0.4], [:a, :o, :a, :o], :labels => [["Move, day 1", "Move 1"], ["Turnover, day 1", "Turn. 1"], ["Move, day 2", "Move 2"], ["Turnover, day 2", "Turn. 2"]].map { |l| d.s(*l) })
  end

  DRAWINGS["risk/rogers-satchell-volatility"] = lambda do |d|
    d.ruler(["Prices of one day", "Prices of one day"], 94, 106, [[95, :o, ["Low: 95", "Low: 95"]], [98, :g, ["Open: 98", "Open: 98"], :down], [103, :v, ["Close: 103", "Close: 103"], :down], [105, :a, ["High: 105", "High: 105"]]], :spans => [[95, 98, :p, nil], [98, 103, :n, nil], [103, 105, :b, nil]])
  end

  DRAWINGS["risk/roll-spread"] = lambda do |d|
    d.plot(["Price of twelve trades", "Price of twelve trades"], [1, 12], [99.78, 100.24], [[:level, 100.1, :m, ["Ask: 100.1", "Ask: 100.1"], :start], [:line, [[1, 99.9], [12, 99.9]], :m, true], [:text, 1, 99.83, ["Bid: 99.9", "Bid: 99.9"], :m, :start], [:line, [100.1, 99.9, 99.9, 100.1, 99.9, 100.1, 100.1, 99.9, 100.1, 99.9, 99.9, 100.1].each_with_index.map { |v, i| [i + 1, v] }, :m], [:line, [[4, 100.1], [5, 99.9]], :o], [:line, [[5, 99.9], [6, 100.1]], :a], [:text, 5.4, 99.83, ["One move, and the next one back", "A move, and the next"], :a, :start], [:text, 4.8, 100.17, ["The move before: -0.2", "Before: -0.2"], :o, :mid]], :ticks => [[1, ["Trade 1", "1"]], [12, "12"]])
  end

  DRAWINGS["risk/semi-deviation"] = lambda do |d|
    d.signed(["Distance of each return from the average of 0.2 (points)", "Distance from the average of 0.2"], E8.map { |v| (v - 0.2).round(1) }, E8.map { |v| v < 0.2 ? :o : :n }, :notes => [[0.99, 1.65, ["8 days, less one", "8 days, less one"], :v, :end]])
  end

  DRAWINGS["risk/share-turnover"] = lambda do |d|
    d.share(["Share turnover over the week: 12%", "Turnover over the week: 12%"], [3, :a, ["Monday", "Mon"], "3%"], [2, :a, ["Tuesday", "Tue"], "2%"], [4, :a, ["Wednesday", "Wed"], "4%"], [1, :a, ["Thu", "Thu"], "1%"], [2, :a, ["Friday", "Fri"], "2%"])
  end

  DRAWINGS["risk/skewness"] = lambda do |d|
    d.signed(["Distance from the average in standard deviations, cubed", "Distance in deviations, cubed"], [0.35, 0.08, 0.02, 0.18, 0.0, 0.0, 0.08, -13.66], :a, :labels => F8.map { |v| "#{v}%" }, :notes => [[0.02, -5, ["Average return: 0%", "Average: 0%"], :o, :start], [0.02, -8, ["Standard deviation: 1.42%", "Std: 1.42%"], :v, :start], [0.02, -11, ["8 returns", "8 returns"], :g, :start]])
  end

  DRAWINGS["risk/srisk"] = lambda do |d|
    d.rows(900, [["Liabilities: 900", "Liabilities: 900"], :o, [[900, :o]]], [["Capital required: 8%", "Capital required: 8%"], :a, [[72, :a]]], [["Equity today: 100, of which a crisis takes 40%", "Equity: 100, a crisis takes 40%"], :g, [[60, :g], [40, :v]]], :high => d.s(46, 42))
  end

  DRAWINGS["risk/tail-dependence-coefficient"] = lambda do |d|
    d.plot(["Return of share B (%)", "Return of share B (%)"], [-5, 4], [-5, 4.4], [[:fill, [[-5, -5], [-2.2, -5], [-2.2, 4.4], [-5, 4.4]], :a], [:fill, [[-5, -5], [-2.2, -5], [-2.2, -1.9], [-5, -1.9]], :o], [:dots, (0..35).map { |i| x = -1.9 + i * 0.15; [x, 0.7 * x + 1.5 * Math.sin(i * 2.4)] }, :n], [:dots, [[-4.2, -3.6], [-3.3, -2.4], [-2.6, -4.1]], :o], [:dots, [[-2.8, -0.6]], :a], [:text, -4.9, 3.4, ["A's 4 worst days", "A: 4 days"], :a, :start], [:text, -2.05, -4.6, ["B in its worst tenth too: 3 of them", "B too: 3"], :o, :start]], :xname => ["Return of share A (%)", "Return of share A (%)"])
  end

  DRAWINGS["risk/tail-ratio"] = lambda do |d|
    d.ruler(["Daily return (%)", "Daily return (%)"], -3.4, 3.4, [[-2.72, :o, ["5th percentile: -2.72", "5th: -2.72"]], [2.22, :a, ["95th percentile: 2.22", "95th: 2.22"]], [0, :m, "0", :down]], :spans => [[-2.72, 0, :p, nil], [0, 2.22, :b, nil]])
  end

  DRAWINGS["risk/threshold-garch"] = lambda do |d|
    d.plot(["Volatility of the next day for each shock (%)", "Next day's volatility (%)"], [-4, 4], [0, 1.72], [[:fill, [[-4, 0], [4, 0], [4, 0.05], [-4, 0.05]], :g], [:fill, [[-4, 0.05], [4, 0.05], [4, 1.034], [-4, 1.034]], :a], [:fill, [[-4, 1.034], [4, 1.034], [4, 1.258], [0, 1.034], [-4, 1.45]], :o], [:line, [[-4, 1.45], [0, 1.034], [4, 1.258]], :o], [:line, [[-4, 1.354], [0, 1.034]], :v, true], [:dot, -2, 1.242, :o, ["1.24 after a fall of 2%", "Fall of 2%: 1.24"], :upright], [:text, 0, 0.5, ["Yesterday's volatility: 0.98", "Yesterday: 0.98"], :t], [:text, 3.95, 1.5, ["A rise counts for less", "A rise: less"], :v, :end], [:text, -3.95, 0.14, ["Constant: 0.05", "Constant: 0.05"], :g, :start]], :ticks => [[-4, "-4%"], [-2, "-2%"], [0, "0"], [2, "2%"], [4, "4%"]])
  end

  DRAWINGS["risk/ulcer-index-ui"] = lambda do |d|
    d.plot(["Value of a fund over twenty days", "Value over twenty days"], [0, 20], [90, 116], [[:fill, VALUE.each_with_index.map { |v, i| [i, v] } + (0..20).map { |i| [i, VALUE[0..i].max] }.reverse, :m], [:line, (0..20).map { |i| [i, VALUE[0..i].max] }, :o, true], [:line, VALUE.each_with_index.map { |v, i| [i, v] }, :a], [:dot, 11, 94.6, :a, ["Day 11: 94.6", "94.6"], :downright], [:dot, 11, 105.9, :o, ["Highest so far: 105.9", "High: 105.9"], :up]], :ticks => [[0, "0"], [11, "11"], [20, ["20 days", "20"]]])
  end

  DRAWINGS["risk/upside-deviation"] = lambda do |d|
    d.signed(["Eight daily returns (%)", "Eight daily returns (%)"], E8, E8.map { |v| v.positive? ? :a : :n }, :notes => [[0.99, -1.4, ["Divided by all 8 days", "Over 8 days"], :v, :end]])
  end

  DRAWINGS["risk/variance"] = lambda do |d|
    d.signed(["Squared distance of each day from the average", "Squared distance from the average"], E8.map { |v| ((v - 0.2)**2).round(2) }, :b, :levels => [[1.326, :a, ["Variance of a day: 1.33", "A day: 1.33"], :start]], :notes => [[0.99, 2.7, ["252 trading days in a year", "252 days a year"], :o, :end]])
  end

  DRAWINGS["risk/volatility"] = lambda do |d|
    d.plot(["Standard deviation over a longer period (%)", "Deviation over the period (%)"], [0, 262], [0, 18.5], [[:under, ->(n) { Math.sqrt(n) }, 0, 252, :m], [:line, ->(n) { Math.sqrt(n) }, :m], [:line, [[252, 0], [252, 15.87]], :o, true], [:dot, 1, 1, :a], [:text, 14, 1.5, ["One day: 1%", "One day: 1%"], :a, :start], [:dot, 252, 15.87, :m, ["A year: 15.9%", "A year: 15.9%"], :upleft]], :ticks => [[21, ["A month", "21"]], [63, ["A quarter", "63"]], [252, ["252 trading days", "252"]]])
  end

  DRAWINGS["risk/volatility-clustering"] = lambda do |d|
    d.plot(["Size of each day's move, and the volatility (%)", "Each day's move, and volatility (%)"], [1, 40], [0, 4.2], [[:dots, (1..40).map { |i| [i, (i.between?(15, 26) ? 2.3 : 0.7) * (0.55 + 0.75 * Math.sin(i * 2.4).abs)] }, :o], [:line, (1..40).inject([[0, 0.8]]) { |s, i| e = (i.between?(15, 26) ? 2.3 : 0.7) * (0.55 + 0.75 * Math.sin(i * 2.4).abs); s << [i, Math.sqrt(0.05 + 0.2 * e * e + 0.75 * s.last[1]**2)] }.drop(1), :a], [:level, 1.0, :g, nil], [:text, 1.2, 3.7, ["Size of the move", "Move"], :o, :start], [:text, 1.2, 3.1, ["Volatility", "Volatility"], :a, :start], [:text, 39.8, 1.35, ["Long-run level", "Long run"], :g, :end]], :ticks => [[1, ["Day 1", "1"]], [20, "20"], [40, "40"]])
  end

  DRAWINGS["risk/volatility-skewness"] = lambda do |d|
    d.pillars([["Gains squared: 6.24", "Gains: 6.24"], :a, [[4.0, :a], [1.44, :a], [0.64, :a], [0.16, :a]]], [["Losses squared: 3.36", "Losses: 3.36"], :o, [[2.56, :o], [0.64, :o], [0.16, :o]]])
  end

  DRAWINGS["risk/worst-realization"] = lambda do |d|
    d.signed(["Twenty daily returns, worst to best (%)", "Twenty returns, worst to best (%)"], D20, [:a] + [:b] * 19, :notes => [[0.17, -3.8, ["The worst: -4", "The worst: -4"], :a, :start]])
  end

  DRAWINGS["risk/yang-zhang-volatility"] = lambda do |d|
    d.rows(1.53, [["Variance of a day: 1.53", "Variance of a day: 1.53"], :t, [[0.5, :a, nil, ["Overnight: 0.50", "0.50"]], [0.17, :o, nil, "0.17"], [0.86, :g, nil, ["Within the day: 0.86", "Range: 0.86"]]]], [["Weight on open to close: 14%, and on the range: 86%", "Weights: 14% and 86%"], :v, [[0.214, :v, nil, "14%"], [1.316, :w, nil, "86%"]]])
  end

  DRAWINGS["risk/zero-volume-days"] = lambda do |d|
    d.share(["Twenty trading days", "Twenty trading days"], [1, :o, ["5 days without a trade", "5 without"], "", 5], [1, :b, ["15 days with trades", "15 with trades"], "", 15], :tone => :a)
  end
end
