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

  DRAWINGS["risk/absorption-ratio"] = lambda do |d|
    d.rows(5,[["Variance by common source: the first explains 3.2", "By source: the first 3.2"],:a,[[3.2,:a,nil,["First: 3.2", "First: 3.2"]],[0.9,:n,nil,["0.9", "0.9"]],[0.5,:n,nil,""],[0.3,:n,nil,""],[0.1,:n,nil,""]]],[["Variance of the five stocks: 5", "Variance of the stocks: 5"],:o,[[1,:o,nil,["Stock A", "A"]],[1,:o,nil,["Stock B", "B"]],[1,:o,nil,["Stock C", "C"]],[1,:o,nil,["Stock D", "D"]],[1,:o,nil,["Stock E", "E"]]]])
  end

  DRAWINGS["risk/acerbi-szekely-test"] = lambda do |d|
    d.given(d.signed(["Returns on the five days below the VaR (%)", "Days below the VaR (%)"],[-3.0, -4.0, -2.5, -5.0, -3.5],:a,:labels=>[d.s("Day 8", "8"),d.s("Day 27", "27"),d.s("Day 45", "45"),d.s("Day 46", "46"),d.s("Day 81", "81")],:levels=>[[-3,:o,nil]]), [["Expected average loss: -3%", "Expected: -3%"],:o], [["Counted days: 1 each", "Counted: 1 each"],:g], [["Days: 100", "Days: 100"],:v], [["Expected share: 0.05", "Share: 0.05"],:y])
  end

  DRAWINGS["risk/coefficient-of-variation-cv"] = lambda do |d|
    d.signed(["Swings and average return of two stocks, a day (%)", "Swings and average (%)"],[1.2, 0.1, 1.5, 0.3],[:a,:o,:b,:p],:labels=>[d.s("Stock A: swings", "A: swings"),d.s("Its average", "Average"),d.s("Stock B: swings", "B: swings"),d.s("Its average", "Average")])
  end

  DRAWINGS["risk/compounded-volatility"] = lambda do |d|
    d.given(d.plot(["Volatility over a longer period (%)", "Volatility, longer period (%)"],[0.0, 24.4],[0.0, 78.0],[[:line,[[0,0],[1,8],[2,11.314],[3,13.856],[4,16],[5,17.889],[6,19.596],[7,21.166],[8,22.627],[9,24],[10,25.298],[11,26.533],[12,27.713],[13,28.844],[14,29.933],[15,30.984],[16,32],[17,32.985],[18,33.941],[19,34.871],[20,35.777],[21,36.661],[22,37.523],[23,38.367],[24,39.192]],:n,true],[:line,[[0,0],[1,8],[2,11.558],[3,14.461],[4,17.058],[5,19.483],[6,21.803],[7,24.058],[8,26.274],[9,28.469],[10,30.656],[11,32.846],[12,35.047],[13,37.266],[14,39.507],[15,41.777],[16,44.079],[17,46.416],[18,48.793],[19,51.213],[20,53.678],[21,56.191],[22,58.756],[23,61.374],[24,64.049]],:m],[:dot,12,35.0474,:v,["12 months: 35.0%", "35.0%"],:upleft],[:text,17,24,["Dashed: root of time", "Dashed: root"],:t,:start]],:ticks=>[[0,["0", "0"]],[12,["12 months", "12"]],[24,["24 months", "24"]]]), [["Variance of a month: 0.0064", "Variance: 0.0064"],:a], [["Growth of a month: 0.02", "Growth: 0.02"],:o], [["Months: 12", "Months: 12"],:v])
  end

  DRAWINGS["risk/conditional-expected-drawdown-ced"] = lambda do |d|
    d.given(d.signed(["The 10 deepest of 25 drawdowns (%)", "The 10 deepest drawdowns (%)"],[-30.0, -24.0, -20.0, -17.0, -15.0, -14.0, -12.0, -11.0, -10.0, -9.0],[:a,:a,:o,:n,:n,:n,:n,:n,:n,:n],:labels=>["1","2","3","4","5","6","7","8","9","10"]), [["Drawdowns: 25", "Drawdowns: 25"],:v], [["Worst share: 0.1", "Worst share: 0.1"],:g], [["Counted in full: 2", "In full: 2"],:y])
  end

  DRAWINGS["risk/covar"] = lambda do |d|
    d.given(d.plot(["Return of bank A, for each return of bank B (%)", "Bank A, for each return of B"],[-4.0, 4.0],[-5.0, 6.0],[[:dots,[[0.051,2.29],[2.04,3.328],[1.837,2.265],[-0.765,1.114],[-0.447,2.091],[-0.791,2.427],[0.855,-0.126],[-0.084,1.948],[1.12,2.431],[-2.771,-1.325],[2.35,1.722],[-0.145,2.33],[1.021,0.365],[-0.205,1.488],[-0.569,2.042],[0.695,-0.284],[1.237,1.642],[-0.304,-0.749],[-0.229,1.097],[1.029,3.564],[-1.306,2.283],[-2.272,-2.817],[0.592,0.813],[-1.006,1.004],[-2.881,0.512],[-1.221,0.508],[-0.701,-0.419],[-1.79,-0.09],[-2.239,-0.81],[0.055,0.81],[1.346,1.232],[-0.35,1.166],[-1.115,0.462],[0.577,1.355],[1.076,1.606],[-0.45,-0.838],[0.817,1.094],[1.564,3.639],[-0.31,0.533],[-1.22,-1.632],[0.521,2.952],[0.371,1.907],[1.648,4.743],[-1.927,-0.47],[-0.992,-0.325],[-1.257,-1.671],[-2.601,0.442],[0.19,4.107],[0.792,0.689],[-1.108,-0.631],[2.078,3.348],[1.233,1.031],[0.941,1.442],[0.603,1.08],[1.434,2.368],[-1.998,0.661],[0.921,1.762],[0.904,2.78],[-2.652,-1.604],[0.521,1.793],[-0.376,-1.301],[1.172,0.27],[-0.659,1.388],[-0.027,0.299],[0.514,2.078],[-1.314,0.572],[0.898,3.239],[-0.157,1.808],[0.739,2.761],[-0.783,0.245]],:n],[:line,[[-4,-4.2],[4,2.2]],:o],[:line,[[-3,-5],[-3,-3.4]],:v,true],[:dot,-3,-3.4,:m,["CoVaR: -3.4%", "-3.4%"],:downright]],:ticks=>[[-3,["-3%", "-3%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["Start of the line: -1%", "Start: -1%"],:a], [["Slope: 0.8", "Slope: 0.8"],:o], [["VaR of bank B: -3%", "VaR of B: -3%"],:v])
  end

  DRAWINGS["risk/drawdown-table"] = lambda do |d|
    d.plot(["Value of a fund, by month", "Value, by month"],[-0.5, 17.5],[68.0, 109.0],[[:fill,[[4,100],[16,100],[16,100],[15,94],[14,87],[13,88],[12,84],[11,79],[10,75],[9,82],[8,80],[7,86],[6,90],[5,96],[4,100]],:n],[:line,[[0,88],[1,92],[2,95],[3,93],[4,100],[5,96],[6,90],[7,86],[8,80],[9,82],[10,75],[11,79],[12,84],[13,88],[14,87],[15,94],[16,101],[17,104]],:m],[:line,[[4,100],[16,100]],:o,true],[:dot,4,100,:o,["Peak: 100", "100"],:up],[:dot,10,75,:a,["Trough: 75", "75"],:down]],:ticks=>[[4,["Month 5: peak", "Peak"]],[10,["11: trough", "Trough"]],[16,["17: recovered", "Back"]]])
  end

  DRAWINGS["risk/evt-cvar"] = lambda do |d|
    d.given(d.plot(["How often each loss above the threshold occurs", "Losses above the threshold"],[1.8, 7.0],[0.0, 1.4],[[:fill,[[3.52,0],[3.52,0.181],[3.609,0.164],[3.698,0.15],[3.788,0.136],[3.877,0.124],[3.966,0.114],[4.055,0.104],[4.145,0.095],[4.234,0.087],[4.323,0.08],[4.412,0.074],[4.502,0.068],[4.591,0.062],[4.68,0.058],[4.769,0.053],[4.858,0.049],[4.948,0.046],[5.037,0.042],[5.126,0.039],[5.215,0.036],[5.305,0.034],[5.394,0.031],[5.483,0.029],[5.572,0.027],[5.662,0.025],[5.751,0.024],[5.84,0.022],[5.929,0.021],[6.018,0.019],[6.108,0.018],[6.197,0.017],[6.286,0.016],[6.375,0.015],[6.465,0.014],[6.554,0.013],[6.643,0.012],[6.732,0.012],[6.822,0.011],[6.911,0.01],[7,0.01],[7,0]],:b],[:line,[[2,1.25],[2.062,1.139],[2.125,1.039],[2.188,0.95],[2.25,0.869],[2.312,0.796],[2.375,0.73],[2.438,0.671],[2.5,0.617],[2.562,0.568],[2.625,0.523],[2.688,0.483],[2.75,0.446],[2.812,0.412],[2.875,0.381],[2.938,0.353],[3,0.328],[3.062,0.304],[3.125,0.283],[3.188,0.263],[3.25,0.245],[3.312,0.228],[3.375,0.212],[3.438,0.198],[3.5,0.185],[3.562,0.173],[3.625,0.162],[3.688,0.151],[3.75,0.142],[3.812,0.133],[3.875,0.125],[3.938,0.117],[4,0.11],[4.062,0.103],[4.125,0.097],[4.188,0.091],[4.25,0.086],[4.312,0.081],[4.375,0.076],[4.438,0.072],[4.5,0.068],[4.562,0.064],[4.625,0.061],[4.688,0.057],[4.75,0.054],[4.812,0.051],[4.875,0.048],[4.938,0.046],[5,0.044],[5.062,0.041],[5.125,0.039],[5.188,0.037],[5.25,0.035],[5.312,0.033],[5.375,0.032],[5.438,0.03],[5.5,0.029],[5.562,0.027],[5.625,0.026],[5.688,0.025],[5.75,0.024],[5.812,0.023],[5.875,0.021],[5.938,0.02],[6,0.02],[6.062,0.019],[6.125,0.018],[6.188,0.017],[6.25,0.016],[6.312,0.016],[6.375,0.015],[6.438,0.014],[6.5,0.014],[6.562,0.013],[6.625,0.012],[6.688,0.012],[6.75,0.011],[6.812,0.011],[6.875,0.01],[6.938,0.01],[7,0.01]],:m],[:line,[[3.52,0],[3.52,0.181]],:a],[:line,[[4.9,0],[4.9,0.6]],:m,true],[:text,4.9,0.68,["Average: 4.9%", "Average: 4.9%"],:m,:start]],:ticks=>[[2,["2%", "2%"]],[3.52,["3.52%", "3.52%"]],[7,["7%", "7%"]]]), [["VaR: 3.52%", "VaR: 3.52%"],:a], [["Scale: 0.8%", "Scale: 0.8%"],:o], [["Shape: 0.2", "Shape: 0.2"],:v], [["Threshold: 2%", "Threshold: 2%"],:g])
  end

  DRAWINGS["risk/evt-var"] = lambda do |d|
    d.given(d.plot(["Share of days with a larger loss (%)", "Days with a larger loss (%)"],[1.8, 6.0],[0.0, 5.6],[[:line,[[2,5],[2.05,4.699],[2.1,4.419],[2.15,4.159],[2.2,3.918],[2.25,3.693],[2.3,3.483],[2.35,3.287],[2.4,3.105],[2.45,2.934],[2.5,2.775],[2.55,2.626],[2.6,2.486],[2.65,2.355],[2.7,2.232],[2.75,2.117],[2.8,2.009],[2.85,1.908],[2.9,1.813],[2.95,1.723],[3,1.638],[3.05,1.559],[3.1,1.484],[3.15,1.413],[3.2,1.347],[3.25,1.284],[3.3,1.224],[3.35,1.168],[3.4,1.115],[3.45,1.065],[3.5,1.017],[3.55,0.972],[3.6,0.93],[3.65,0.889],[3.7,0.851],[3.75,0.815],[3.8,0.78],[3.85,0.747],[3.9,0.716],[3.95,0.687],[4,0.658],[4.05,0.632],[4.1,0.606],[4.15,0.582],[4.2,0.559],[4.25,0.537],[4.3,0.516],[4.35,0.496],[4.4,0.477],[4.45,0.459],[4.5,0.441],[4.55,0.425],[4.6,0.409],[4.65,0.394],[4.7,0.379],[4.75,0.365],[4.8,0.352],[4.85,0.339],[4.9,0.327],[4.95,0.316],[5,0.305],[5.05,0.294],[5.1,0.284],[5.15,0.274],[5.2,0.265],[5.25,0.256],[5.3,0.247],[5.35,0.239],[5.4,0.231],[5.45,0.223],[5.5,0.216],[5.55,0.209],[5.6,0.202],[5.65,0.195],[5.7,0.189],[5.75,0.183],[5.8,0.177],[5.85,0.172],[5.9,0.166],[5.95,0.161],[6,0.156]],:m],[:line,[[2,1],[3.52,1],[3.52,0]],:y,true],[:dot,2,5,:g,["5% lose more than 2%", "5% above 2%"],:right],[:dot,3.52,1,:y,["1% lose more", "1%"],:upright]],:ticks=>[[2,["2%", "2%"]],[3.52,["3.52%", "3.52%"]],[6,["6%", "6%"]]]), [["Threshold: 2%", "Threshold: 2%"],:a], [["Scale: 0.8%", "Scale: 0.8%"],:o], [["Shape: 0.2", "Shape: 0.2"],:v], [["Share beyond it: 0.05", "Beyond it: 0.05"],:g], [["Share for the VaR: 0.01", "For the VaR: 0.01"],:y])
  end

  DRAWINGS["risk/excess-volatility"] = lambda do |d|
    d.given(d.plot(["Daily return above the risk free rate (%)", "Daily excess return (%)"],[-1.0, 40.0],[-3.2, 3.2],[[:bar,0,0,0.275194,:b,0.34],[:bar,1,0,1.65055,:b,0.34],[:bar,2,0,-2.28603,:b,0.34],[:bar,3,0,1.86062,:b,0.34],[:bar,4,0,-0.209673,:b,0.34],[:bar,5,0,-1.10834,:b,0.34],[:bar,6,0,-1.1119,:b,0.34],[:bar,7,0,-1.44605,:b,0.34],[:bar,8,0,-0.420206,:b,0.34],[:bar,9,0,0.84247,:b,0.34],[:bar,10,0,0.544188,:b,0.34],[:bar,11,0,0.608929,:b,0.34],[:bar,12,0,-2.17676,:b,0.34],[:bar,13,0,-2.02888,:b,0.34],[:bar,14,0,1.70204,:b,0.34],[:bar,15,0,1.00366,:b,0.34],[:bar,16,0,2.45355,:b,0.34],[:bar,17,0,1.29133,:b,0.34],[:bar,18,0,-1.37629,:b,0.34],[:bar,19,0,1.38142,:b,0.34],[:bar,20,0,0.597118,:b,0.34],[:bar,21,0,0.103322,:b,0.34],[:bar,22,0,-1.13209,:b,0.34],[:bar,23,0,-0.149857,:b,0.34],[:bar,24,0,-0.328691,:b,0.34],[:bar,25,0,0.912499,:b,0.34],[:bar,26,0,-0.00452889,:b,0.34],[:bar,27,0,1.73899,:b,0.34],[:bar,28,0,-1.0779,:b,0.34],[:bar,29,0,0.409314,:b,0.34],[:bar,30,0,0.442435,:b,0.34],[:bar,31,0,-1.18519,:b,0.34],[:bar,32,0,-1.56359,:b,0.34],[:bar,33,0,1.05702,:b,0.34],[:bar,34,0,0.464641,:b,0.34],[:bar,35,0,-0.347206,:b,0.34],[:bar,36,0,0.317693,:b,0.34],[:bar,37,0,-0.959529,:b,0.34],[:bar,38,0,0.131408,:b,0.34],[:bar,39,0,-0.87569,:b,0.34],[:level,0,:n,nil],[:level,1.2,:a,nil],[:level,-1.2,:a,nil]],:ticks=>[[0,["Start", "Start"]],[20,["20", "20"]],[39,["Day 40", "40"]]]), [["Typical distance: 1.2%", "Typical distance: 1.2%"],:a], [["Trading days: 252", "Trading days: 252"],:o])
  end

  DRAWINGS["risk/filtered-historical-cvar"] = lambda do |d|
    d.given(d.plot(["Returns divided by the volatility of their day", "Scaled returns"],[-1.0, 40.0],[-2.8, 2.3],[[:dots,[[0,-1.391],[1,-1.069],[2,-1.089],[3,-0.281],[4,-1.55],[5,-0.151],[6,-0.766],[7,0.715],[8,0.765],[9,1.114],[10,0.614],[12,0.688],[13,1.204],[14,-0.523],[15,0.488],[16,-0.034],[17,1.152],[18,-0.67],[19,-0.241],[20,0.29],[21,0.206],[22,-1.312],[23,0.288],[24,-0.095],[25,-0.192],[26,-0.124],[27,0.175],[28,-1.453],[30,-0.689],[31,-1.55],[32,-0.066],[33,1.166],[34,-0.415],[35,1.241],[36,1.246],[37,-0.69],[38,-1.55],[39,-0.988]],:n],[:level,0,:n,nil],[:dots,[[11,-2.4],[29,-1.8]],:v],[:line,[[11,-2.1],[29,-2.1]],:v,true],[:text,30,-2.35,["Average: -2.1", "-2.1"],:v,:start]],:ticks=>[[0,["Start", "Start"]],[20,["20", "20"]],[39,["Day 40", "40"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"],:o])
  end

  DRAWINGS["risk/filtered-historical-var"] = lambda do |d|
    d.given(d.signed(["Returns divided by the volatility of their day, sorted", "Scaled returns, sorted"],[-1.8, -1.5, -1.2, -1.1, -0.9, -0.7, -0.6, -0.4, -0.3, -0.1, 0.1, 0.2, 0.4, 0.5, 0.7, 0.8, 1.0, 1.2, 1.5, 2.0],[:v,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n,:n],:labels=>["1","","","","","","","","","10","","","","","","","","","","20"],:show=>false), [["Lowest 5%: -1.8", "Lowest 5%: -1.8"],:v], [["Average: 0.05%", "Average: 0.05%"],:a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"],:o])
  end

  DRAWINGS["risk/financial-turbulence"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, for each return of Stock A (%)", "Stock B, for each return of A"],[-3.4, 3.4],[-3.2, 3.2],[[:dots,[[-0.432,-0.105],[-1.13,-1.571],[0.674,0.214],[-1.108,-1.544],[2.014,1.252],[0.924,0.754],[-0.359,-1.059],[1.612,0.524],[-0.923,-0.754],[1.065,1.225],[0.518,0.541],[-0.28,-0.205],[1.092,1.165],[0.507,0.622],[1.076,0.273],[-0.526,-0.08],[-0.002,-0.402],[0.395,-0.385],[0.02,-0.054],[0.017,-0.303],[-0.768,-0.485],[0.126,0.26],[0.188,-0.231],[-0.061,0.121],[-0.015,-0.069],[0.696,-0.44],[-0.659,0.379],[0.697,0.531],[-0.153,-0.238],[0.056,0.533],[-0.191,-1.019],[0.899,0.281],[0.761,1.142],[0.006,-1.171],[-0.439,-0.893],[0.539,0.761],[-1.146,-1.535],[-0.004,-0.001],[-0.112,0.327],[0.722,0.075],[-0.227,-0.197],[-0.739,-0.409],[1.338,1.07],[-1.993,-0.702],[-1.414,-1.087],[-0.523,-0.534],[-0.514,-0.299],[-0.127,-0.352],[-0.011,-0.516],[0.998,0.636],[-1.52,-1.623],[-0.773,-0.861],[-0.571,-2.148],[-0.483,-0.618],[-2.232,-1.396]],:n],[:dot,2,2,:m,["Both up 2%: 2.2", "2.2"],:upleft],[:dot,2,-2,:a,["One up, one down: 20", "20"],:left]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[2,["2%", "2%"]]]), [["Unusual distance: 40", "Distance: 40"],:a], [["Stocks: 2", "Stocks: 2"],:o])
  end

  DRAWINGS["risk/fractionally-integrated-garch"] = lambda do |d|
    d.given(d.plot(["Weight of the squared return of each past day", "Weight of each past day"],[0.3, 20.7],[0.0, 0.23],[[:bar,1,0,0.2,:v,0.36],[:bar,2,0,0.12,:v,0.36],[:bar,3,0,0.088,:v,0.36],[:bar,4,0,0.064,:v,0.36],[:bar,5,0,0.047232,:v,0.36],[:bar,6,0,0.0358656,:v,0.36],[:bar,7,0,0.0281242,:v,0.36],[:bar,8,0,0.0227313,:v,0.36],[:bar,9,0,0.0188595,:v,0.36],[:bar,10,0,0.0159906,:v,0.36],[:bar,11,0,0.0138006,:v,0.36],[:bar,12,0,0.012084,:v,0.36],[:bar,13,0,0.0107078,:v,0.36],[:bar,14,0,0.00958295,:v,0.36],[:bar,15,0,0.00864845,:v,0.36],[:bar,16,0,0.00786127,:v,0.36],[:bar,17,0,0.00719024,:v,0.36],[:bar,18,0,0.00661232,:v,0.36],[:bar,19,0,0.00611009,:v,0.36],[:bar,20,0,0.00567015,:v,0.36],[:line,[[1,0.2],[2,0.124],[3,0.077],[4,0.048],[5,0.03],[6,0.018],[7,0.011],[8,0.007],[9,0.004],[10,0.003],[11,0.002],[12,0.001],[13,0.001],[14,0],[15,0],[16,0],[17,0],[18,0],[19,0],[20,0]],:n,true]],:ticks=>[[1,["1 day ago", "1 ago"]],[10,["10", "10"]],[20,["20", "20"]]]), [["Omega: 0.1", "Omega: 0.1"],:a], [["Beta: 0.4", "Beta: 0.4"],:o], [["Weights: 0.20 for yesterday, 0.74 for the rest", "Weights: 0.20, rest 0.74"],:v], [["Squared returns: 4 yesterday, 1 before", "Squares: 4, then 1"],:g])
  end

  DRAWINGS["risk/garch-cvar"] = lambda do |d|
    d.given(d.plot(["Returns of a calm and of a volatile day (%)", "A calm and a volatile day (%)"],[-7.0, 7.0],[0.0, 0.56],[[:fill,[[-7,0],[-7,0.001],[-6.908,0.001],[-6.816,0.001],[-6.723,0.001],[-6.631,0.001],[-6.539,0.001],[-6.447,0.002],[-6.355,0.002],[-6.262,0.002],[-6.17,0.002],[-6.078,0.003],[-5.986,0.003],[-5.894,0.003],[-5.801,0.004],[-5.709,0.004],[-5.617,0.005],[-5.525,0.006],[-5.433,0.006],[-5.341,0.007],[-5.248,0.008],[-5.156,0.009],[-5.064,0.01],[-4.972,0.011],[-4.88,0.012],[-4.787,0.013],[-4.695,0.015],[-4.603,0.016],[-4.511,0.018],[-4.419,0.02],[-4.326,0.022],[-4.234,0.024],[-4.142,0.026],[-4.05,0.028],[-3.958,0.031],[-3.865,0.033],[-3.773,0.036],[-3.681,0.039],[-3.589,0.042],[-3.497,0.046],[-3.405,0.049],[-3.405,0]],:p],[:fill,[[-3.5,0],[-3.5,0],[-3.443,0],[-3.385,0],[-3.328,0],[-3.271,0],[-3.214,0],[-3.156,0],[-3.099,0],[-3.042,0],[-2.984,0],[-2.927,0],[-2.87,0.001],[-2.813,0.001],[-2.755,0.001],[-2.698,0.001],[-2.641,0.002],[-2.583,0.002],[-2.526,0.003],[-2.469,0.004],[-2.412,0.004],[-2.354,0.005],[-2.297,0.007],[-2.24,0.008],[-2.183,0.01],[-2.125,0.012],[-2.068,0.015],[-2.011,0.018],[-1.953,0.022],[-1.896,0.026],[-1.839,0.031],[-1.782,0.036],[-1.724,0.043],[-1.667,0.05],[-1.61,0.058],[-1.552,0.067],[-1.495,0.077],[-1.438,0.088],[-1.381,0.101],[-1.323,0.114],[-1.266,0.129],[-1.266,0]],:n],[:line,[[-7,0],[-6.883,0],[-6.767,0],[-6.65,0],[-6.533,0],[-6.417,0],[-6.3,0],[-6.183,0],[-6.067,0],[-5.95,0],[-5.833,0],[-5.717,0],[-5.6,0],[-5.483,0],[-5.367,0],[-5.25,0],[-5.133,0],[-5.017,0],[-4.9,0],[-4.783,0],[-4.667,0],[-4.55,0],[-4.433,0],[-4.317,0],[-4.2,0],[-4.083,0],[-3.967,0],[-3.85,0],[-3.733,0],[-3.617,0],[-3.5,0],[-3.383,0],[-3.267,0],[-3.15,0],[-3.033,0],[-2.917,0.001],[-2.8,0.001],[-2.683,0.001],[-2.567,0.002],[-2.45,0.004],[-2.333,0.006],[-2.217,0.009],[-2.1,0.013],[-1.983,0.02],[-1.867,0.028],[-1.75,0.04],[-1.633,0.055],[-1.517,0.073],[-1.4,0.096],[-1.283,0.124],[-1.167,0.157],[-1.05,0.194],[-0.933,0.234],[-0.817,0.277],[-0.7,0.321],[-0.583,0.365],[-0.467,0.405],[-0.35,0.44],[-0.233,0.468],[-0.117,0.488],[0,0.498],[0.117,0.497],[0.233,0.486],[0.35,0.465],[0.467,0.435],[0.583,0.399],[0.7,0.358],[0.817,0.315],[0.933,0.271],[1.05,0.228],[1.167,0.188],[1.283,0.152],[1.4,0.12],[1.517,0.093],[1.633,0.07],[1.75,0.052],[1.867,0.038],[1.983,0.027],[2.1,0.019],[2.217,0.013],[2.333,0.008],[2.45,0.006],[2.567,0.004],[2.683,0.002],[2.8,0.001],[2.917,0.001],[3.033,0],[3.15,0],[3.267,0],[3.383,0],[3.5,0],[3.617,0],[3.733,0],[3.85,0],[3.967,0],[4.083,0],[4.2,0],[4.317,0],[4.433,0],[4.55,0],[4.667,0],[4.783,0],[4.9,0],[5.017,0],[5.133,0],[5.25,0],[5.367,0],[5.483,0],[5.6,0],[5.717,0],[5.833,0],[5.95,0],[6.067,0],[6.183,0],[6.3,0],[6.417,0],[6.533,0],[6.65,0],[6.767,0],[6.883,0],[7,0]],:n],[:line,[[-7,0.001],[-6.883,0.001],[-6.767,0.001],[-6.65,0.001],[-6.533,0.001],[-6.417,0.002],[-6.3,0.002],[-6.183,0.002],[-6.067,0.003],[-5.95,0.003],[-5.833,0.004],[-5.717,0.004],[-5.6,0.005],[-5.483,0.006],[-5.367,0.007],[-5.25,0.008],[-5.133,0.009],[-5.017,0.01],[-4.9,0.012],[-4.783,0.013],[-4.667,0.015],[-4.55,0.017],[-4.433,0.019],[-4.317,0.022],[-4.2,0.025],[-4.083,0.027],[-3.967,0.03],[-3.85,0.034],[-3.733,0.037],[-3.617,0.041],[-3.5,0.046],[-3.383,0.05],[-3.267,0.055],[-3.15,0.059],[-3.033,0.065],[-2.917,0.07],[-2.8,0.076],[-2.683,0.081],[-2.567,0.087],[-2.45,0.094],[-2.333,0.1],[-2.217,0.106],[-2.1,0.112],[-1.983,0.119],[-1.867,0.125],[-1.75,0.132],[-1.633,0.138],[-1.517,0.144],[-1.4,0.15],[-1.283,0.155],[-1.167,0.161],[-1.05,0.166],[-0.933,0.17],[-0.817,0.174],[-0.7,0.178],[-0.583,0.182],[-0.467,0.184],[-0.35,0.187],[-0.233,0.188],[-0.117,0.189],[0,0.19],[0.117,0.19],[0.233,0.189],[0.35,0.188],[0.467,0.186],[0.583,0.184],[0.7,0.181],[0.817,0.178],[0.933,0.174],[1.05,0.17],[1.167,0.165],[1.283,0.16],[1.4,0.155],[1.517,0.149],[1.633,0.143],[1.75,0.137],[1.867,0.131],[1.983,0.124],[2.1,0.118],[2.217,0.112],[2.333,0.105],[2.45,0.099],[2.567,0.093],[2.683,0.087],[2.8,0.081],[2.917,0.075],[3.033,0.069],[3.15,0.064],[3.267,0.059],[3.383,0.054],[3.5,0.049],[3.617,0.045],[3.733,0.041],[3.85,0.037],[3.967,0.033],[4.083,0.03],[4.2,0.027],[4.317,0.024],[4.433,0.022],[4.55,0.019],[4.667,0.017],[4.783,0.015],[4.9,0.013],[5.017,0.012],[5.133,0.01],[5.25,0.009],[5.367,0.008],[5.483,0.007],[5.6,0.006],[5.717,0.005],[5.833,0.004],[5.95,0.004],[6.067,0.003],[6.183,0.003],[6.3,0.002],[6.417,0.002],[6.533,0.002],[6.65,0.001],[6.767,0.001],[6.883,0.001],[7,0.001]],:o],[:text,1.1,0.4,["Calm: volatility 0.8%", "Calm: 0.8%"],:t,:start],[:text,2.6,0.13,["Tomorrow: volatility 2.1%", "Next: 2.1%"],:o,:start]],:ticks=>[[-4.28,["-4.28%", "-4.28%"]],[0,["0%", "0%"]],[6,["6%", "6%"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"],:o], [["Average of the worst 5% of a standard day: -2.06", "Worst 5%, average: -2.06"],:v])
  end

  DRAWINGS["risk/garch-simulation"] = lambda do |d|
    d.given(d.plot(["Six simulated prices from today", "Six simulated prices"],[-0.5, 30.5],[87.56, 109.6],[[:line,[[0,100],[1,101.106],[2,102.468],[3,100.277],[4,99.862],[5,98.339],[6,96.965],[7,97.812],[8,99.104],[9,101.868],[10,102.86],[11,100.812],[12,100.081],[13,100.471],[14,99.873],[15,99.809],[16,100.217],[17,100.977],[18,101.259],[19,100.944],[20,101.228],[21,100.692],[22,100.837],[23,101.961],[24,103.014],[25,102.444],[26,100.637],[27,101.674],[28,102.099],[29,102.848],[30,105.545]],:n],[:line,[[0,100],[1,100.459],[2,100.209],[3,100.885],[4,99.034],[5,97.817],[6,96.005],[7,97.222],[8,95.135],[9,93.686],[10,93.044],[11,94.068],[12,92.55],[13,92.323],[14,91.504],[15,91.938],[16,90.371],[17,90.225],[18,90.505],[19,90.271],[20,90.665],[21,90.34],[22,89.778],[23,89.664],[24,89.349],[25,89.027],[26,90.158],[27,90.587],[28,91.291],[29,92.694],[30,91.648]],:n],[:line,[[0,100],[1,100.039],[2,99.638],[3,99.143],[4,100.253],[5,99.468],[6,101.099],[7,100.109],[8,100.756],[9,100.024],[10,101.453],[11,102.651],[12,101.94],[13,103.017],[14,100.871],[15,98.981],[16,99.857],[17,99.323],[18,97.751],[19,96.469],[20,96.664],[21,97.471],[22,100.855],[23,102.617],[24,105.223],[25,107.038],[26,107.182],[27,107.113],[28,106.968],[29,106.749],[30,106.442]],:n],[:line,[[0,100],[1,98.216],[2,96.313],[3,93.607],[4,93.775],[5,94.395],[6,94.317],[7,94.348],[8,94.549],[9,95.017],[10,95.04],[11,94.532],[12,94.14],[13,93.929],[14,94.288],[15,95.058],[16,95.663],[17,95.507],[18,94.96],[19,95.119],[20,95.341],[21,95.564],[22,95.897],[23,95.228],[24,96.353],[25,95.27],[26,96.047],[27,95.567],[28,95.833],[29,97.153],[30,95.78]],:n],[:line,[[0,100],[1,101.181],[2,100.965],[3,102.979],[4,104.633],[5,104.06],[6,105.12],[7,104.301],[8,103.763],[9,101.678],[10,101.078],[11,101.659],[12,100.986],[13,102.584],[14,102.051],[15,102.237],[16,102.811],[17,103.153],[18,101.8],[19,103.494],[20,105.45],[21,105.09],[22,104.902],[23,104.115],[24,105.417],[25,106.001],[26,106.965],[27,106.035],[28,106.107],[29,106.98],[30,107.393]],:n],[:line,[[0,100],[1,98.25],[2,97.552],[3,96.426],[4,96.201],[5,97.731],[6,97.44],[7,97.05],[8,96.609],[9,96.328],[10,96.621],[11,96.378],[12,97.677],[13,96.469],[14,97.921],[15,98.685],[16,98.261],[17,97.196],[18,95.586],[19,96.522],[20,95.603],[21,96.206],[22,95.681],[23,95.554],[24,96.119],[25,95.553],[26,95.351],[27,96.995],[28,95.884],[29,94.279],[30,93.293]],:m],[:dot,1,98.25,:o]],:ticks=>[[0,["Today", "Today"]],[15,["Day 15", "15"]],[30,["Day 30", "30"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Shock on day 1: -1.8%", "Shock: -1.8%"],:o])
  end

  DRAWINGS["risk/garch-var"] = lambda do |d|
    d.given(d.plot(["Daily returns, with the loss limit for each day (%)", "Returns, with the limit (%)"],[-1.0, 61.0],[-6.99, 3.3],[[:bar,0,0,-0.886443,:n,0.32],[:bar,1,0,0.54823,:n,0.32],[:bar,2,0,1.16217,:n,0.32],[:bar,3,0,-1.77642,:n,0.32],[:bar,4,0,1.41695,:n,0.32],[:bar,5,0,0.460099,:n,0.32],[:bar,6,0,1.3125,:n,0.32],[:bar,7,0,0.450198,:n,0.32],[:bar,8,0,1.79837,:n,0.32],[:bar,9,0,-1.53388,:n,0.32],[:bar,10,0,2.93904,:n,0.32],[:bar,11,0,2.38037,:n,0.32],[:bar,12,0,-1.24659,:n,0.32],[:bar,13,0,1.3023,:n,0.32],[:bar,14,0,0.841619,:n,0.32],[:bar,15,0,-3.10205,:n,0.32],[:bar,16,0,1.25244,:n,0.32],[:bar,17,0,-1.16805,:n,0.32],[:bar,18,0,-0.473835,:n,0.32],[:bar,19,0,-1.05704,:n,0.32],[:bar,20,0,-0.720761,:n,0.32],[:bar,21,0,0.114195,:n,0.32],[:bar,22,0,0.143636,:n,0.32],[:bar,23,0,-2.17566,:n,0.32],[:bar,24,0,-0.432562,:n,0.32],[:bar,25,0,-2.03154,:n,0.32],[:bar,26,0,-2.10614,:n,0.32],[:bar,27,0,-0.617696,:n,0.32],[:bar,28,0,1.42448,:n,0.32],[:bar,29,0,1.04762,:n,0.32],[:bar,30,0,-0.970714,:n,0.32],[:bar,31,0,-1.10214,:n,0.32],[:bar,32,0,-1.26059,:n,0.32],[:bar,33,0,0.217458,:n,0.32],[:bar,34,0,1.33884,:n,0.32],[:bar,35,0,0.0263917,:n,0.32],[:bar,36,0,0.952449,:n,0.32],[:bar,37,0,0.429894,:n,0.32],[:bar,38,0,1.96236,:n,0.32],[:bar,39,0,-3.00258,:n,0.32],[:bar,40,0,-4.03922,:n,0.32],[:bar,41,0,-0.485106,:n,0.32],[:bar,42,0,1.4183,:n,0.32],[:bar,43,0,-0.86948,:n,0.32],[:bar,44,0,0.838754,:n,0.32],[:bar,45,0,-3.50591,:n,0.32],[:bar,46,0,-3.87437,:n,0.32],[:bar,47,0,-2.30865,:n,0.32],[:bar,48,0,2.57403,:n,0.32],[:bar,49,0,2.0644,:n,0.32],[:bar,50,0,-2.00616,:n,0.32],[:bar,51,0,0.485166,:n,0.32],[:bar,52,0,-1.57456,:n,0.32],[:bar,53,0,0.0462595,:n,0.32],[:bar,54,0,-2.3381,:n,0.32],[:bar,55,0,-0.100533,:n,0.32],[:bar,56,0,-1.45057,:n,0.32],[:bar,57,0,-0.0847558,:n,0.32],[:bar,58,0,-1.14552,:n,0.32],[:bar,59,0,-1.39348,:n,0.32],[:line,[[0,-4.575],[1,-4.234],[2,-3.898],[3,-3.719],[4,-3.757],[5,-3.671],[6,-3.407],[7,-3.358],[8,-3.142],[9,-3.324],[10,-3.363],[11,-4.033],[12,-4.235],[13,-4.019],[14,-3.853],[15,-3.615],[16,-4.29],[17,-4.065],[18,-3.859],[19,-3.569],[20,-3.423],[21,-3.233],[22,-3.013],[23,-2.828],[24,-3.27],[25,-3.066],[26,-3.368],[27,-3.622],[28,-3.385],[29,-3.375],[30,-3.261],[31,-3.15],[32,-3.092],[33,-3.092],[34,-2.898],[35,-2.966],[36,-2.786],[37,-2.761],[38,-2.641],[39,-3.036],[40,-3.859],[41,-4.992],[42,-4.546],[43,-4.318],[44,-4.013],[45,-6.112],[46,-6.295],[47,-6.595],[48,-6.26],[49,-6.064],[50,-5.751],[51,-5.475],[52,-4.965],[53,-4.706],[54,-4.278],[55,-4.404],[56,-4.016],[57,-3.891],[58,-3.573],[59,-3.448],[60,-3.415]],:e],[:level,0,:n,nil],[:dot,60,-3.415,:e]],:ticks=>[[0,["Start", "Start"]],[30,["30", "30"]],[60,["Tomorrow", "Next"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"],:o], [["Worst 5% of a standard day: -1.65", "Worst 5%: -1.65"],:v])
  end

  DRAWINGS["risk/gaussian-marginal-value-at-risk"] = lambda do |d|
    d.given(d.plot(["Return of the stock, for each return of the portfolio (%)", "Stock, for each portfolio return"],[-3.3, 3.3],[-5.2, 5.2],[[:dots,[[-1.324,-2.801],[-0.87,-0.574],[-0.938,-1.433],[0.32,0.097],[-0.298,0.208],[0.152,-1.734],[1.012,0.165],[1.03,0.955],[0.57,0.987],[-0.541,-1.225],[-0.906,-1.979],[-0.978,-2.119],[-0.413,-0.571],[-0.062,0.58],[-1.167,-2.713],[-1.361,-3.524],[0.367,0.241],[-2.222,-3.071],[-0.212,-1.034],[0.511,1.239],[-1.182,-0.704],[-1.336,-2.127],[-0.913,-1.401],[0.778,1.535],[-0.156,-0.531],[-2.244,-4.017],[-0.508,-0.646],[1.217,0.757],[1.18,1.818],[0.756,0.54],[-0.286,-0.477],[-2.214,-2.25],[0.203,0.192],[-0.211,-0.785],[0.092,-0.741],[1.851,3.912],[0.22,1.321],[0.332,-0.889],[0.726,0.01],[-0.308,0.191],[-0.797,-1.476],[-0.885,-1.042],[0.92,1.933],[0.605,0.923],[-0.587,-0.801],[1.383,1.353],[0.221,0.249],[-1.608,-1.612],[0.727,2.52],[-0.167,0.799]],:n],[:level,0,:n,nil],[:line,[[-3.2,-3.95],[3.2,4.05]],:o]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[2,["2%", "2%"]]]), [["Average: 0.05%", "Average: 0.05%"],:a], [["Worst 5%: -1.645", "Worst 5%: -1.645"],:v], [["Covariance: 1.8", "Covariance: 1.8"],:o], [["Volatility of the portfolio: 1.2%", "Portfolio: 1.2%"],:g])
  end

  DRAWINGS["risk/generalized-pareto-fit-evt"] = lambda do |d|
    d.given(d.plot(["How often each loss above the threshold occurs", "Losses above the threshold"],[-0.05, 4.05],[0.0, 1.35],[[:bar,0.25,0,1.02,:n,0.23],[:bar,0.75,0,0.55,:n,0.23],[:bar,1.25,0,0.36,:n,0.23],[:bar,1.75,0,0.2,:n,0.23],[:bar,2.25,0,0.09,:n,0.23],[:bar,2.75,0,0.08,:n,0.23],[:bar,3.75,0,0.05,:n,0.23],[:line,[[0,1.25],[0.05,1.16],[0.1,1.078],[0.15,1.002],[0.2,0.933],[0.25,0.869],[0.3,0.81],[0.35,0.756],[0.4,0.706],[0.45,0.659],[0.5,0.617],[0.55,0.577],[0.6,0.54],[0.65,0.506],[0.7,0.475],[0.75,0.446],[0.8,0.419],[0.85,0.393],[0.9,0.37],[0.95,0.348],[1,0.328],[1.05,0.309],[1.1,0.291],[1.15,0.274],[1.2,0.259],[1.25,0.245],[1.3,0.231],[1.35,0.218],[1.4,0.206],[1.45,0.195],[1.5,0.185],[1.55,0.175],[1.6,0.166],[1.65,0.157],[1.7,0.149],[1.75,0.142],[1.8,0.134],[1.85,0.128],[1.9,0.121],[1.95,0.115],[2,0.11],[2.05,0.104],[2.1,0.099],[2.15,0.095],[2.2,0.09],[2.25,0.086],[2.3,0.082],[2.35,0.078],[2.4,0.075],[2.45,0.071],[2.5,0.068],[2.55,0.065],[2.6,0.062],[2.65,0.059],[2.7,0.057],[2.75,0.054],[2.8,0.052],[2.85,0.05],[2.9,0.047],[2.95,0.045],[3,0.044],[3.05,0.042],[3.1,0.04],[3.15,0.038],[3.2,0.037],[3.25,0.035],[3.3,0.034],[3.35,0.032],[3.4,0.031],[3.45,0.03],[3.5,0.029],[3.55,0.028],[3.6,0.027],[3.65,0.026],[3.7,0.025],[3.75,0.024],[3.8,0.023],[3.85,0.022],[3.9,0.021],[3.95,0.02],[4,0.02]],:m],[:dot,1,0.32768,:g]],:ticks=>[[0,["At the threshold", "Threshold"]],[1,["1% above", "1%"]],[2,["2%", "2%"]],[3.9,["4%", "4%"]]]), [["Scale: 0.8", "Scale: 0.8"],:a], [["Shape: 0.2", "Shape: 0.2"],:o], [["This loss: 1", "This loss: 1"],:g])
  end

  DRAWINGS["risk/har-rv-forecast"] = lambda do |d|
    d.given(d.signed(["Average variance of the last day, week and month", "Variance: day, week, month"],[4.0, 2.5, 1.5],[:a,:o,:v],:labels=>[d.s("Today", "Today"),d.s("Last 5 days", "5 days"),d.s("Last 22 days", "22 days")],:high=>d.s(150, 132)), [["Constant: 0.1", "Constant: 0.1"],:g], [["Weights: 0.3 for each", "Weights: 0.3 each"],:y])
  end

  DRAWINGS["risk/idiosyncratic-skewness"] = lambda do |d|
    d.given(d.signed(["Return that the market does not explain, on five days (%)", "Own return on five days (%)"],[-1.0, -1.0, 4.0, -1.0, -1.0],:a,:labels=>[d.s("Day 1", "1"),"2","3","4",d.s("Day 5", "5")]), [["Days: 5", "Days: 5"],:o], [["Standard deviation: 2.24", "Std. deviation: 2.24"],:v])
  end

  DRAWINGS["risk/idiosyncratic-volatility"] = lambda do |d|
    d.given(d.plot(["Return of the stock, for each return of the market (%)", "Stock, for each market return"],[-3.6, 3.6],[-5.0, 5.0],[[:gap,0.719239,0.791163,2.81472,:a,nil],[:gap,0.282881,0.311169,-0.956263,:a,nil],[:gap,-0.075387,-0.0829257,0.457685,:a,nil],[:gap,-3.01462,-3.31608,-3.34803,:a,nil],[:gap,0.560942,0.617037,-0.0150779,:a,nil],[:gap,-2.76416,-3.04058,-5.04668,:a,nil],[:gap,1.1829,1.30119,2.30182,:a,nil],[:gap,0.787755,0.866531,-0.0410906,:a,nil],[:gap,1.07907,1.18698,1.45313,:a,nil],[:gap,1.07601,1.18361,1.22998,:a,nil],[:gap,0.388069,0.426876,2.28348,:a,nil],[:gap,-0.695502,-0.765052,0.388847,:a,nil],[:gap,-0.399181,-0.439099,-1.64514,:a,nil],[:gap,1.96049,2.15654,1.8544,:a,nil],[:gap,-0.756898,-0.832588,0.180456,:a,nil],[:gap,-0.296561,-0.326217,-1.71211,:a,nil],[:gap,-0.941869,-1.03606,-1.46968,:a,nil],[:gap,-0.672424,-0.739667,-0.545823,:a,nil],[:gap,-0.398525,-0.438378,-2.11055,:a,nil],[:gap,0.333517,0.366869,-0.920272,:a,nil],[:gap,-0.382013,-0.420214,-2.18172,:a,nil],[:gap,-0.461121,-0.507233,-0.253261,:a,nil],[:gap,-0.80186,-0.882046,-1.48697,:a,nil],[:gap,0.11646,0.128106,1.03162,:a,nil],[:gap,-1.74742,-1.92216,-1.84349,:a,nil],[:gap,0.0678404,0.0746244,0.617135,:a,nil],[:gap,1.70303,1.87334,1.75211,:a,nil],[:gap,-0.996987,-1.09669,-0.372061,:a,nil],[:gap,-0.0590093,-0.0649102,-0.20602,:a,nil],[:gap,3.2,3.52,2.48922,:a,nil],[:gap,-1.29048,-1.41952,-0.258769,:a,nil],[:gap,-2.10748,-2.31823,-1.36272,:a,nil],[:gap,-0.554852,-0.610337,1.64764,:a,nil],[:gap,2.34902,2.58392,2.40345,:a,nil],[:line,[[-3.5,-3.85],[3.5,3.85]],:m],[:dots,[[0.719,2.815],[0.283,-0.956],[-0.075,0.458],[-3.015,-3.348],[0.561,-0.015],[-2.764,-5.047],[1.183,2.302],[0.788,-0.041],[1.079,1.453],[1.076,1.23],[0.388,2.283],[-0.696,0.389],[-0.399,-1.645],[1.96,1.854],[-0.757,0.18],[-0.297,-1.712],[-0.942,-1.47],[-0.672,-0.546],[-0.399,-2.111],[0.334,-0.92],[-0.382,-2.182],[-0.461,-0.253],[-0.802,-1.487],[0.116,1.032],[-1.747,-1.843],[0.068,0.617],[1.703,1.752],[-0.997,-0.372],[-0.059,-0.206],[3.2,2.489],[-1.29,-0.259],[-2.107,-1.363],[-0.555,1.648],[2.349,2.403]],:n]],:ticks=>[[-2,["-2%", "-2%"]],[0,["0%", "0%"]],[2,["2%", "2%"]]]), [["Typical distance to the line: 1.1%", "To the line: 1.1%"],:a], [["Trading days: 252", "Trading days: 252"],:o])
  end

  DRAWINGS["risk/jump-test"] = lambda do |d|
    d.given(d.plot(["Price during one trading day", "Price during one day"],[-1.0, 79.0],[99.17, 100.63],[[:line,[[0,100.025],[1,100.024],[2,99.987],[3,99.828],[4,99.829],[5,99.894],[6,99.967],[7,99.93],[8,100.086],[9,100.222],[10,100.206],[11,100.195],[12,100.262],[13,100.244],[14,100.26],[15,100.345],[16,100.429],[17,100.391],[18,100.36],[19,100.321],[20,100.32],[21,100.325],[22,100.298],[23,100.352],[24,100.356],[25,100.357],[26,100.219],[27,100.122],[28,100.073],[29,100.099],[30,100.038],[31,100.147],[32,100.157],[33,100.175],[34,100.184],[35,100.218],[36,100.283],[37,100.244],[38,100.354],[39,100.3],[40,100.336],[41,100.322],[42,100.31],[43,100.357],[44,100.371],[45,100.483],[46,100.448],[47,100.484],[48,99.264],[49,99.412],[50,99.525],[51,99.574],[52,99.691],[53,99.75],[54,99.696],[55,99.719],[56,99.805],[57,99.768],[58,99.875],[59,99.9],[60,99.856],[61,99.888],[62,99.778],[63,99.73],[64,99.657],[65,99.692],[66,99.62],[67,99.511],[68,99.532],[69,99.499],[70,99.448],[71,99.406],[72,99.479],[73,99.491],[74,99.439],[75,99.635],[76,99.669],[77,99.803],[78,99.877]],:m],[:gap,48,100.484,99.264,:e,["Jump", "Jump"],:left]],:ticks=>[[0,["9:30", "9:30"]],[39,["12:45", "12:45"]],[78,["16:00", "16:00"]]]), [["Variance of the whole day: 4", "Whole day: 4"],:a], [["Variance of the small steps: 2.5", "Small steps: 2.5"],:o])
  end

  DRAWINGS["risk/marginal-value-at-risk-mvar"] = lambda do |d|
    d.given(d.signed(["Risk that an extra euro in each stock adds (%)", "Risk of an extra euro (%)"],[-1.2, -2.6, -2.0],[:n,:a,:n],:labels=>[d.s("Stock A: beta 0.6", "A: 0.6"),d.s("Stock B: beta 1.3", "B: 1.3"),d.s("Stock C: beta 1", "C: 1")],:levels=>[[-2,:o,nil]]), [["Beta: 1.3", "Beta: 1.3"],:a], [["VaR of the portfolio: -2%", "Portfolio VaR: -2%"],:o])
  end

  DRAWINGS["risk/moment-estimator"] = lambda do |d|
    d.given(d.signed(["Log distance of the six largest losses to the seventh", "Log distance to the 7th loss"],[1.6, 0.7, 0.4, 0.2, 0.1, 0.0],:n,:labels=>["1","2","3","4","5","6"],:levels=>[[0.5,:a,nil]]), [["Average distance: 0.5", "Average: 0.5"],:a], [["Average square: 0.54", "Average square: 0.54"],:o])
  end

  DRAWINGS["risk/pickands-estimator"] = lambda do |d|
    d.given(d.signed(["The 16 largest losses of a share (%)", "The 16 largest losses (%)"],[13.0, 10.5, 9.0, 8.0, 7.1, 6.3, 5.6, 5.0, 4.6, 4.3, 4.0, 3.8, 3.6, 3.4, 3.2, 3.0],[:n,:n,:n,:a,:n,:n,:n,:o,:n,:n,:n,:n,:n,:n,:n,:v],:labels=>["","","","4","","","","8","","","","","","","","16"],:show=>false), [["4th loss: 8%", "4th: 8%"],:a], [["8th loss: 5%", "8th: 5%"],:o], [["16th loss: 3%", "16th: 3%"],:v])
  end

  DRAWINGS["risk/realized-garch"] = lambda do |d|
    d.given(d.plot(["Variance measured from the high and low, and the model", "Measured variance, and model"],[-1.0, 31.0],[0.0, 4.6],[[:bar,0,0,1.33906,:n,0.36],[:bar,1,0,1.17192,:n,0.36],[:bar,2,0,1.23771,:n,0.36],[:bar,3,0,0.521238,:n,0.36],[:bar,4,0,1.20346,:n,0.36],[:bar,5,0,0.841144,:n,0.36],[:bar,6,0,0.833619,:n,0.36],[:bar,7,0,1.2922,:n,0.36],[:bar,8,0,0.747127,:n,0.36],[:bar,9,0,0.452124,:n,0.36],[:bar,10,0,0.735675,:n,0.36],[:bar,11,0,0.48111,:n,0.36],[:bar,12,0,0.25605,:n,0.36],[:bar,13,0,0.849055,:n,0.36],[:bar,14,0,1.0394,:n,0.36],[:bar,15,0,0.143279,:n,0.36],[:bar,16,0,0.905067,:n,0.36],[:bar,17,0,0.989319,:n,0.36],[:bar,18,0,0.960617,:n,0.36],[:bar,19,0,0.455467,:n,0.36],[:bar,20,0,1.65588,:n,0.36],[:bar,21,0,3.21891,:n,0.36],[:bar,22,0,2.24569,:n,0.36],[:bar,23,0,2.83623,:n,0.36],[:bar,24,0,1.36258,:n,0.36],[:bar,25,0,2.56842,:n,0.36],[:bar,26,0,3.3379,:n,0.36],[:bar,27,0,1.63419,:n,0.36],[:bar,28,0,2.7327,:n,0.36],[:bar,29,0,4,:y,0.36],[:line,[[0,1],[1,1.242],[2,1.312],[3,1.379],[4,1],[5,1.19],[6,1.125],[7,1.09],[8,1.278],[9,1.112],[10,0.848],[11,0.9],[12,0.783],[13,0.567],[14,0.779],[15,0.991],[16,0.578],[17,0.807],[18,0.989],[19,1.081],[20,0.839],[21,1.239],[22,1.963],[23,2.14],[24,2.453],[25,1.959],[26,2.256],[27,2.688],[28,2.205],[29,2.454]],:m],[:dot,29,2.45364,:v],[:dot,30,2.87485,:m]],:ticks=>[[0,["Start", "Start"]],[15,["15", "15"]],[30,["Tomorrow", "Next"]]]), [["Omega: 0.1", "Omega: 0.1"],:a], [["Beta: 0.5", "Beta: 0.5"],:o], [["Log variance today: 0.8", "Today: 0.8"],:v], [["Gamma: 0.4", "Gamma: 0.4"],:g], [["Log of the measured variance: 1.39", "Measured: 1.39"],:y])
  end

  DRAWINGS["risk/student-t-cvar"] = lambda do |d|
    d.given(d.signed(["Average loss on the worst 5% of days, by degrees of freedom (%)", "Average loss, by degrees (%)"],[-4.55, -3.74, -3.15, -2.79, -2.5],[:n,:g,:n,:n,:n],:labels=>["3","4","6","10","30"]), [["Location: 0.1%", "Location: 0.1%"],:a], [["Scale: 1.2%", "Scale: 1.2%"],:o], [["Place of the 5% limit: 2.13", "Limit: 2.13"],:e], [["Share of days: 0.05", "Share: 0.05"],:v])
  end

  DRAWINGS["risk/student-t-var"] = lambda do |d|
    d.given(d.plot(["How often each daily return occurs", "How often each return occurs"],[-6.0, 5.0],[0.0, 0.37],[[:fill,[[-6,0],[-6,0.002],[-5.909,0.002],[-5.818,0.002],[-5.728,0.003],[-5.637,0.003],[-5.546,0.003],[-5.455,0.003],[-5.365,0.003],[-5.274,0.004],[-5.183,0.004],[-5.092,0.004],[-5.002,0.004],[-4.911,0.005],[-4.82,0.005],[-4.729,0.005],[-4.638,0.006],[-4.548,0.006],[-4.457,0.007],[-4.366,0.007],[-4.275,0.008],[-4.185,0.009],[-4.094,0.009],[-4.003,0.01],[-3.912,0.011],[-3.822,0.012],[-3.731,0.013],[-3.64,0.014],[-3.549,0.016],[-3.458,0.017],[-3.368,0.019],[-3.277,0.02],[-3.186,0.022],[-3.095,0.024],[-3.005,0.027],[-2.914,0.029],[-2.823,0.032],[-2.732,0.035],[-2.642,0.039],[-2.551,0.043],[-2.46,0.047],[-2.46,0]],:v],[:line,[[-6,0.002],[-5.862,0.002],[-5.725,0.003],[-5.588,0.003],[-5.45,0.003],[-5.312,0.003],[-5.175,0.004],[-5.037,0.004],[-4.9,0.005],[-4.763,0.005],[-4.625,0.006],[-4.487,0.007],[-4.35,0.008],[-4.213,0.008],[-4.075,0.01],[-3.938,0.011],[-3.8,0.012],[-3.662,0.014],[-3.525,0.016],[-3.387,0.018],[-3.25,0.021],[-3.112,0.024],[-2.975,0.028],[-2.837,0.032],[-2.7,0.036],[-2.562,0.042],[-2.425,0.049],[-2.287,0.056],[-2.15,0.065],[-2.012,0.074],[-1.875,0.086],[-1.737,0.099],[-1.6,0.113],[-1.462,0.129],[-1.325,0.147],[-1.188,0.166],[-1.05,0.186],[-0.912,0.207],[-0.775,0.229],[-0.637,0.249],[-0.5,0.269],[-0.362,0.285],[-0.225,0.299],[-0.087,0.308],[0.05,0.312],[0.188,0.311],[0.325,0.306],[0.463,0.295],[0.6,0.281],[0.738,0.264],[0.875,0.244],[1.013,0.223],[1.15,0.202],[1.288,0.181],[1.425,0.161],[1.563,0.142],[1.7,0.125],[1.838,0.109],[1.975,0.095],[2.113,0.083],[2.25,0.072],[2.388,0.062],[2.525,0.054],[2.663,0.047],[2.8,0.04],[2.938,0.035],[3.075,0.03],[3.213,0.027],[3.35,0.023],[3.488,0.02],[3.625,0.018],[3.763,0.015],[3.9,0.014],[4.038,0.012],[4.175,0.011],[4.312,0.009],[4.45,0.008],[4.588,0.007],[4.725,0.006],[4.863,0.006],[5,0.005]],:m],[:line,[[-6,0],[-5.862,0],[-5.725,0],[-5.588,0],[-5.45,0],[-5.312,0],[-5.175,0],[-5.037,0],[-4.9,0],[-4.763,0],[-4.625,0],[-4.487,0],[-4.35,0],[-4.213,0.001],[-4.075,0.001],[-3.938,0.001],[-3.8,0.002],[-3.662,0.002],[-3.525,0.003],[-3.387,0.005],[-3.25,0.007],[-3.112,0.009],[-2.975,0.012],[-2.837,0.017],[-2.7,0.022],[-2.562,0.028],[-2.425,0.036],[-2.287,0.046],[-2.15,0.057],[-2.012,0.071],[-1.875,0.086],[-1.737,0.103],[-1.6,0.122],[-1.462,0.142],[-1.325,0.164],[-1.188,0.187],[-1.05,0.21],[-0.912,0.233],[-0.775,0.255],[-0.637,0.275],[-0.5,0.293],[-0.362,0.309],[-0.225,0.32],[-0.087,0.328],[0.05,0.332],[0.188,0.332],[0.325,0.327],[0.463,0.318],[0.6,0.305],[0.738,0.289],[0.875,0.27],[1.013,0.249],[1.15,0.227],[1.288,0.204],[1.425,0.181],[1.563,0.158],[1.7,0.137],[1.838,0.117],[1.975,0.098],[2.113,0.081],[2.25,0.067],[2.388,0.054],[2.525,0.043],[2.663,0.034],[2.8,0.026],[2.938,0.02],[3.075,0.015],[3.213,0.012],[3.35,0.008],[3.488,0.006],[3.625,0.004],[3.763,0.003],[3.9,0.002],[4.038,0.002],[4.175,0.001],[4.312,0.001],[4.45,0],[4.588,0],[4.725,0],[4.863,0],[5,0]],:n,true],[:text,-2.61,0.12,["5% of the days", "5%"],:v,:end],[:text,1.9,0.27,["Dashed: normal", "Normal"],:t,:start]],:ticks=>[[-2.46,["-2.46%", "-2.46%"]],[0,["0%", "0%"]],[4,["4%", "4%"]]]), [["Location: 0.1%", "Location: 0.1%"],:a], [["Scale: 1.2%", "Scale: 1.2%"],:o], [["Share of days: 0.05", "Share: 0.05"],:v], [["Degrees of freedom: 4", "Degrees: 4"],:g])
  end

  DRAWINGS["risk/value-at-risk-backtest"] = lambda do |d|
    d.given(d.signed(["Chance of each number of breaches in 250 days (%)", "Chance of each number (%)"],[8.1, 20.5, 25.7, 21.5, 13.4, 6.7, 2.7, 1.0, 0.3],[:n,:n,:n,:n,:n,:n,:a,:n,:n],:labels=>["0","1","2","3","4","5","6","7","8"]), [["Breaches: 6", "Breaches: 6"],:a], [["Days: 250", "Days: 250"],:o], [["Expected share: 0.01", "Expected: 0.01"],:v])
  end

  DRAWINGS["risk/abdi-ranaldo-spread"] = lambda do |d|
    d.plot(["Log price: the range of two days, and the first close", "Log price of two days"],[-0.6, 1.6],[4.58, 4.63],[[:bar,0,4.594,4.626,:n,0.16],[:bar,1,4.601,4.629,:n,0.16],[:line,[[-0.2,4.61],[0.2,4.61]],:o],[:line,[[0.8,4.615],[1.2,4.615]],:v],[:text,0.24,4.6085,["Middle: 4.610", "4.610"],:o,:start],[:text,1.24,4.6135,["Middle: 4.615", "4.615"],:v,:start],[:dot,0,4.62,:a,["Close: 4.620", "4.620"],:upright]],:ticks=>[[0,["Day 1", "Day 1"]],[1,["Day 2", "Day 2"]]])
  end

  DRAWINGS["risk/amivest-liquidity-ratio"] = lambda do |d|
    d.given(d.signed(["Money traded each day (million)", "Traded each day (million)"],[50.0, 80.0, 30.0, 40.0],:a,:labels=>[d.s("Move of 1%", "1%"),d.s("Move of 2%", "2%"),d.s("Move of 0.5%", "0.5%"),d.s("Move of 1.5%", "1.5%")]), [["Moves together: 5%", "Moves together: 5%"],:o])
  end

  DRAWINGS["risk/bekker-parkinson-volatility"] = lambda do |d|
    d.given(d.signed(["Volatility from each pair of days (%)", "Volatility from each pair (%)"],[0.9, 1.4, 1.1, 0.0, 1.8, 2.0],:n,:labels=>[d.s("Days 1, 2", "1, 2"),"2, 3","3, 4","4, 5","5, 6","6, 7"],:levels=>[[1.2,:a,nil]]), [["Average: 1.2%", "Average: 1.2%"],:a], [["Trading days: 252", "Trading days: 252"],:o])
  end

  DRAWINGS["risk/best-fitting-copula"] = lambda do |d|
    d.given(d.signed(["Score of each copula, where the lowest is the best", "Score, the lowest is best"],[-81.0, -102.0, -88.0, -70.0],[:n,:a,:n,:n],:labels=>[d.s("Gaussian", "Gaussian"),d.s("Student-T", "Student-T"),d.s("Clayton", "Clayton"),d.s("Gumbel", "Gumbel")]), [["Log likelihood: 53", "Log likelihood: 53"],:a], [["Parameters: 2", "Parameters: 2"],:o])
  end

  DRAWINGS["risk/bid-ask-spread"] = lambda do |d|
    d.given(d.plot(["Range of each day, with the open, the close and the middle", "Range, open and close"],[-0.6, 4.6],[99.3, 103.9],[[:bar,0,99.9,101.5,:n,0.2],[:bar,1,100.4,101.9,:n,0.2],[:bar,2,100.5,102,:n,0.2],[:bar,3,100.6,102.4,:n,0.2],[:bar,4,101.8,103.3,:n,0.2],[:line,[[-0.22,100.7],[0.22,100.7]],:m],[:line,[[0.78,101.15],[1.22,101.15]],:m],[:line,[[1.78,101.25],[2.22,101.25]],:m],[:line,[[2.78,101.5],[3.22,101.5]],:m],[:line,[[3.78,102.55],[4.22,102.55]],:m],[:dot,-0.1,100.4,:o],[:dot,0.9,100.9,:o],[:dot,1.9,101.6,:o],[:dot,2.9,101,:o],[:dot,3.9,102.3,:o],[:dot,0.1,101,:v],[:dot,1.1,101.4,:v],[:dot,2.1,100.9,:v],[:dot,3.1,102,:v],[:dot,4.1,102.8,:v]],:ticks=>[[0,["Day 1", "1"]],[2,["3", "3"]],[4,["Day 5", "5"]]]), [["Open", "Open"],:o], [["Close", "Close"],:v], [["Squared spread: 0.36", "Squared spread: 0.36"],:a])
  end

  DRAWINGS["risk/copula-simulation"] = lambda do |d|
    d.given(d.plot(["Share of past days with a lower return", "Days with a lower return"],[-3.6, 3.6],[0.0, 1.12],[[:line,[[-3.6,0],[-2.8,0],[-2.8,0.05],[-1.9,0.05],[-1.9,0.1],[-1.5,0.1],[-1.5,0.15],[-1.3,0.15],[-1.3,0.2],[-1.1,0.2],[-1.1,0.25],[-0.8,0.25],[-0.8,0.3],[-0.8,0.3],[-0.8,0.35],[-0,0.35],[-0,0.4],[-0,0.4],[-0,0.45],[0.1,0.45],[0.1,0.5],[0.6,0.5],[0.6,0.55],[0.7,0.55],[0.7,0.6],[0.7,0.6],[0.7,0.65],[1,0.65],[1,0.7],[1.1,0.7],[1.1,0.75],[1.1,0.75],[1.1,0.8],[1.4,0.8],[1.4,0.85],[1.8,0.85],[1.8,0.9],[2.1,0.9],[2.1,0.95],[3,0.95],[3,1],[3.6,1]],:o],[:line,[[-3.6,0.9],[1.8,0.9],[1.8,0]],:a,true],[:dot,1.8,0.9,:m],[:text,-3.4,0.95,["Drawn: 0.9", "Drawn: 0.9"],:a,:start]],:ticks=>[[-3,["-3%", "-3%"]],[0,["0%", "0%"]],[1.8,["1.8%", "1.8%"]]]), [["Past returns of Stock A", "Returns of A"],:o])
  end

  DRAWINGS["risk/correlation-dimension"] = lambda do |d|
    d.given(d.signed(["Pairs of moments that lie within each distance (%)", "Pairs within each distance (%)"],[1.0, 4.0, 16.0, 64.0],[:a,:n,:a,:n],:labels=>[d.s("Distance 1", "1"),"2","4","8"]), [["Rise in the log of the share: 2.77", "Log share: 2.77"],:a], [["Rise in the log of the distance: 1.39", "Log distance: 1.39"],:o])
  end

  DRAWINGS["risk/detrended-fluctuation-analysis"] = lambda do |d|
    d.given(d.plot(["Returns less their average, added up, with a line per window", "Added up, a line per window"],[-1.0, 32.0],[-3.14, 3.15],[[:at,7.5,:n,nil],[:at,15.5,:n,nil],[:at,23.5,:n,nil],[:line,[[0,0.15],[1,0.112],[2,0.074],[3,0.036],[4,-0.002],[5,-0.04],[6,-0.078],[7,-0.116]],:o],[:line,[[8,2.21],[9,1.96],[10,1.71],[11,1.459],[12,1.209],[13,0.959],[14,0.709],[15,0.458]],:o],[:line,[[16,0.471],[17,0.173],[18,-0.125],[19,-0.422],[20,-0.72],[21,-1.018],[22,-1.316],[23,-1.613]],:o],[:line,[[24,-1.971],[25,-1.885],[26,-1.799],[27,-1.713],[28,-1.627],[29,-1.54],[30,-1.454],[31,-1.368]],:o],[:line,[[0,0.398],[1,-0.164],[2,0.424],[3,0.466],[4,-1.104],[5,-0.103],[6,-0.201],[7,0.419],[8,2.256],[9,2.524],[10,1.45],[11,0.769],[12,1.786],[13,0.329],[14,0.593],[15,0.968],[16,-0.182],[17,-0.013],[18,0.543],[19,-0.23],[20,-0.71],[21,-0.166],[22,-1.465],[23,-2.345],[24,-1.392],[25,-1.306],[26,-2.722],[27,-2.711],[28,-0.77],[29,-2.283],[30,-1.467],[31,-0.708]],:a]],:ticks=>[[0,["Start", "Start"]],[16,["16", "16"]],[31,["Day 32", "32"]]]), [["Total: 10, 13, 12, 15", "Total: 10, 13, 12, 15"],:a], [["Line: 10.4, 11.8, 13.2, 14.6", "Line: 10.4, 11.8, 13.2, 14.6"],:o])
  end

  DRAWINGS["risk/eckmann-lyapunov-exponent"] = lambda do |d|
    d.given(d.signed(["Growth of a small difference at each step, as a logarithm", "Growth at each step (log)"],[0.4, 0.2, -0.1, 0.3, 0.5, -0.2, 0.1, 0.4],:n,:labels=>[d.s("Step 1", "1"),"2","3","4","5","6","7","8"],:levels=>[[0.2,:a,nil]]), [["Average growth: 0.2", "Average: 0.2"],:a], [["Days in a step: 2", "Days in a step: 2"],:o])
  end

  DRAWINGS["risk/factor-analysis"] = lambda do |d|
    d.given(d.signed(["Weight of five stocks, from low to high volatility", "Weight of five stocks"],[0.4, 0.1, 0.0, -0.2, -0.3],:a,:labels=>[d.s("Stock A", "A"),d.s("Stock B", "B"),d.s("Stock C", "C"),d.s("Stock D", "D"),d.s("Stock E", "E")]), [["Returns: 3%, 1%, 0%, -1%, -2%", "Returns: 3, 1, 0, -1, -2%"],:o])
  end

  DRAWINGS["risk/fong-holden-trzcinka-spread"] = lambda do |d|
    d.given(d.plot(["How often each true daily return occurs", "How often each return occurs"],[-6.0, 6.0],[0.0, 0.23],[[:fill,[[-0.771,0],[-0.771,0.185],[-0.731,0.187],[-0.692,0.188],[-0.652,0.189],[-0.613,0.19],[-0.573,0.191],[-0.534,0.192],[-0.494,0.193],[-0.454,0.194],[-0.415,0.195],[-0.375,0.196],[-0.336,0.197],[-0.296,0.197],[-0.257,0.198],[-0.217,0.198],[-0.178,0.199],[-0.138,0.199],[-0.099,0.199],[-0.059,0.199],[-0.02,0.199],[0.02,0.199],[0.059,0.199],[0.099,0.199],[0.138,0.199],[0.178,0.199],[0.217,0.198],[0.257,0.198],[0.296,0.197],[0.336,0.197],[0.375,0.196],[0.415,0.195],[0.454,0.194],[0.494,0.193],[0.534,0.192],[0.573,0.191],[0.613,0.19],[0.652,0.189],[0.692,0.188],[0.731,0.187],[0.771,0.185],[0.771,0]],:p],[:line,[[-6,0.002],[-5.88,0.003],[-5.76,0.003],[-5.64,0.004],[-5.52,0.004],[-5.4,0.005],[-5.28,0.006],[-5.16,0.007],[-5.04,0.008],[-4.92,0.01],[-4.8,0.011],[-4.68,0.013],[-4.56,0.015],[-4.44,0.017],[-4.32,0.019],[-4.2,0.022],[-4.08,0.025],[-3.96,0.028],[-3.84,0.032],[-3.72,0.035],[-3.6,0.039],[-3.48,0.044],[-3.36,0.049],[-3.24,0.054],[-3.12,0.059],[-3,0.065],[-2.88,0.071],[-2.76,0.077],[-2.64,0.083],[-2.52,0.09],[-2.4,0.097],[-2.28,0.104],[-2.16,0.111],[-2.04,0.119],[-1.92,0.126],[-1.8,0.133],[-1.68,0.14],[-1.56,0.147],[-1.44,0.154],[-1.32,0.16],[-1.2,0.167],[-1.08,0.172],[-0.96,0.178],[-0.84,0.183],[-0.72,0.187],[-0.6,0.191],[-0.48,0.194],[-0.36,0.196],[-0.24,0.198],[-0.12,0.199],[0,0.199],[0.12,0.199],[0.24,0.198],[0.36,0.196],[0.48,0.194],[0.6,0.191],[0.72,0.187],[0.84,0.183],[0.96,0.178],[1.08,0.172],[1.2,0.167],[1.32,0.16],[1.44,0.154],[1.56,0.147],[1.68,0.14],[1.8,0.133],[1.92,0.126],[2.04,0.119],[2.16,0.111],[2.28,0.104],[2.4,0.097],[2.52,0.09],[2.64,0.083],[2.76,0.077],[2.88,0.071],[3,0.065],[3.12,0.059],[3.24,0.054],[3.36,0.049],[3.48,0.044],[3.6,0.039],[3.72,0.035],[3.84,0.032],[3.96,0.028],[4.08,0.025],[4.2,0.022],[4.32,0.019],[4.44,0.017],[4.56,0.015],[4.68,0.013],[4.8,0.011],[4.92,0.01],[5.04,0.008],[5.16,0.007],[5.28,0.006],[5.4,0.005],[5.52,0.004],[5.64,0.004],[5.76,0.003],[5.88,0.003],[6,0.002]],:m],[:text,1.1,0.212,["No trade: 30%", "30%"],:o,:start]],:ticks=>[[-4,["-4%", "-4%"]],[0,["0%", "0%"]],[4,["4%", "4%"]]]), [["Volatility: 2%", "Volatility: 2%"],:a], [["Days without a change: 0.3", "No change: 0.3"],:o])
  end

  DRAWINGS["risk/fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Price each day, and only every eighth day", "Each day, and every eighth"],[-1.0, 49.0],[92.9, 100.61],[[:line,[[0,98.89],[1,98.602],[2,98.339],[3,98.102],[4,99.221],[5,99.354],[6,99.713],[7,99.719],[8,98.821],[9,98.992],[10,99.719],[11,99.836],[12,99.288],[13,98.067],[14,99.691],[15,98.904],[16,98.109],[17,96.797],[18,97.109],[19,97.216],[20,96.46],[21,96.282],[22,96.476],[23,96.076],[24,95.052],[25,94.763],[26,94.976],[27,93.997],[28,93.41],[29,93.999],[30,95.05],[31,95.823],[32,96.094],[33,97.242],[34,96.813],[35,96.709],[36,96.492],[37,97.35],[38,96.59],[39,96.126],[40,97.705],[41,97.23],[42,95.416],[43,96.147],[44,97.102],[45,96.199],[46,95.294],[47,94.682],[48,94.755]],:m],[:line,[[0,98.89],[8,98.821],[16,98.109],[24,95.052],[32,96.094],[40,97.705],[48,94.755]],:o,true],[:dots,[[0,98.89],[8,98.821],[16,98.109],[24,95.052],[32,96.094],[40,97.705],[48,94.755]],:o]],:ticks=>[[0,["Start", "Start"]],[24,["24", "24"]],[48,["Day 48", "48"]]]), [["Change in the log of the length: -3.17", "Log length: -3.17"],:a], [["Change in the log of the step: 2.08", "Log step: 2.08"],:o])
  end

  DRAWINGS["risk/hui-heubel-liquidity-ratio"] = lambda do |d|
    d.given(d.plot(["Range of the price on each of five days", "Range on each of five days"],[-0.5, 4.5],[97.5, 112.5],[[:bar,0,100,104,:n,0.3],[:bar,1,103,107,:n,0.3],[:bar,2,105,110,:n,0.3],[:bar,3,104,108,:n,0.3],[:bar,4,102,106,:n,0.3],[:level,110,:a,["Highest: 110", "110"]],[:level,100,:o,["Lowest: 100", "100"]]],:ticks=>[[0,["Day 1", "1"]],[2,["3", "3"]],[4,["Day 5", "5"]]]), [["Money traded: 1,050 million", "Traded: 1,050 million"],:v], [["Shares: 500 million", "Shares: 500 million"],:g], [["Average price: 105", "Average price: 105"],:y])
  end

  DRAWINGS["risk/hurst-exponent"] = lambda do |d|
    d.given(d.plot(["Typical move over a number of days (%)", "Typical move over days (%)"],[0.0, 20.6],[0.0, 7.0],[[:line,[[1,1],[2,1.414],[3,1.732],[4,2],[5,2.236],[6,2.449],[7,2.646],[8,2.828],[9,3],[10,3.162],[11,3.317],[12,3.464],[13,3.606],[14,3.742],[15,3.873],[16,4],[17,4.123],[18,4.243],[19,4.359],[20,4.472]],:n,true],[:line,[[1,1],[2,1.516],[3,1.933],[4,2.297],[5,2.627],[6,2.93],[7,3.214],[8,3.482],[9,3.737],[10,3.981],[11,4.215],[12,4.441],[13,4.66],[14,4.872],[15,5.078],[16,5.278],[17,5.474],[18,5.665],[19,5.851],[20,6.034]],:m],[:dot,10,3.98107,:g,["10 days: 4%", "4%"],:upleft],[:text,13,2.9,["Dashed: random walk", "Dashed: random"],:t,:start]],:ticks=>[[1,["1 day", "1"]],[10,["10", "10"]],[20,["20 days", "20"]]]), [["Constant: 0", "Constant: 0"],:a], [["Power: 1", "Power: 1"],:o], [["Exponent: 0.6", "Exponent: 0.6"],:v], [["Log of 10 days: 2.3", "Log of 10: 2.3"],:g])
  end

  DRAWINGS["risk/invariance-illiquidity"] = lambda do |d|
    d.given(d.plot(["Trading cost index, for each volume a day (million)", "Cost index, for each volume"],[0.0, 410.0],[0.0, 1.75],[[:line,[[10,1.587],[15,1.387],[20,1.26],[25,1.17],[30,1.101],[35,1.046],[40,1],[45,0.961],[50,0.928],[55,0.899],[60,0.874],[65,0.851],[70,0.83],[75,0.811],[80,0.794],[85,0.778],[90,0.763],[95,0.75],[100,0.737],[105,0.725],[110,0.714],[115,0.703],[120,0.693],[125,0.684],[130,0.675],[135,0.667],[140,0.659],[145,0.651],[150,0.644],[155,0.637],[160,0.63],[165,0.624],[170,0.617],[175,0.611],[180,0.606],[185,0.6],[190,0.595],[195,0.59],[200,0.585],[205,0.58],[210,0.575],[215,0.571],[220,0.567],[225,0.562],[230,0.558],[235,0.554],[240,0.55],[245,0.547],[250,0.543],[255,0.539],[260,0.536],[265,0.532],[270,0.529],[275,0.526],[280,0.523],[285,0.52],[290,0.517],[295,0.514],[300,0.511],[305,0.508],[310,0.505],[315,0.503],[320,0.5],[325,0.497],[330,0.495],[335,0.492],[340,0.49],[345,0.488],[350,0.485],[355,0.483],[360,0.481],[365,0.479],[370,0.476],[375,0.474],[380,0.472],[385,0.47],[390,0.468],[395,0.466],[400,0.464]],:m],[:dot,100,0.736806,:o,["100 million: 0.74", "0.74"],:upright]],:ticks=>[[10,["10", "10"]],[100,["100", "100"]],[400,["400", "400"]]]), [["Variance of a day: 0.0004", "Variance: 0.0004"],:a], [["Volume a day: 100 million", "Volume: 100 million"],:o])
  end

  DRAWINGS["risk/katz-fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Closing price over ten days", "Price over ten days"],[-0.4, 10.6],[98.5, 110.5],[[:line,[[0,100],[10,100]],:n,true],[:line,[[0,100],[1,102],[2,101],[3,104],[4,103],[5,105],[6,103],[7,106],[8,108],[9,107],[10,109]],:o],[:gap,10,100,109,:a,["9 from the start", "9"],:left]],:ticks=>[[0,["Start", "Start"]],[5,["5", "5"]],[10,["Day 10", "10"]]]), [["Path in total: 19", "Path: 19"],:o], [["Steps: 10", "Steps: 10"],:v])
  end

  DRAWINGS["risk/l-moment-risk-measure"] = lambda do |d|
    d.given(d.signed(["L-moments of the returns of a share", "L-moments of the returns"],[1.6, -0.3, 0.4],:a,:labels=>[d.s("Spread", "Spread"),d.s("Skew", "Skew"),d.s("Tails", "Tails")]), [["Weights: 0.5, 0.3, 0.2", "Weights: 0.5, 0.3, 0.2"],:o])
  end

  DRAWINGS["risk/l-moments"] = lambda do |d|
    d.given(d.signed(["Five returns, from the lowest to the highest (%)", "Five returns, sorted (%)"],[-3.0, -1.0, 0.0, 1.0, 4.0],:a,:labels=>["1","2","3","4","5"]), [["Weights: -0.2, -0.1, 0, 0.1, 0.2", "Weights: -0.2, -0.1, 0, 0.1, 0.2"],:o])
  end

  DRAWINGS["risk/liu-liquidity-measure"] = lambda do |d|
    d.given(d.plot(["Shares traded on each day (thousands)", "Shares traded (thousands)"],[-0.7, 20.7],[0.0, 20.0],[[:bar,0,0,6.32071,:n,0.34],[:bar,1,0,8.73304,:n,0.34],[:bar,2,0,12.8407,:n,0.34],[:bar,3,0,5.62069,:n,0.34],[:bar,4,0,5.53436,:n,0.34],[:bar,5,0,13.7582,:n,0.34],[:bar,7,0,16.1021,:n,0.34],[:bar,8,0,9.38095,:n,0.34],[:bar,9,0,13.3171,:n,0.34],[:bar,10,0,11.8747,:n,0.34],[:bar,11,0,10.8323,:n,0.34],[:bar,12,0,12.8395,:n,0.34],[:bar,13,0,11.0577,:n,0.34],[:bar,14,0,16.2932,:n,0.34],[:bar,16,0,8.31134,:n,0.34],[:bar,17,0,12.8668,:n,0.34],[:bar,18,0,13.2816,:n,0.34],[:bar,19,0,3.66775,:n,0.34],[:bar,20,0,11.1622,:n,0.34],[:dots,[[6,0.7],[15,0.7]],:a]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[20,["Day 21", "21"]]]), [["Days without trades: 2", "No trades: 2"],:a], [["Turnover: 0.05", "Turnover: 0.05"],:o], [["Deflator: 11,000", "Deflator: 11,000"],:v], [["Months: 1", "Months: 1"],:g], [["Days: 21", "Days: 21"],:y])
  end

  DRAWINGS["risk/lyapunov-exponent"] = lambda do |d|
    d.given(d.plot(["Two stretches of a price that begin almost the same", "Two almost equal beginnings"],[-0.5, 20.5],[94.0, 107.5],[[:fill,[[0,100],[1,100.975],[2,101.83],[3,102.462],[4,102.799],[5,102.815],[6,102.529],[7,102.006],[8,101.342],[9,100.658],[10,100.075],[11,99.7],[12,99.61],[13,99.84],[14,100.379],[15,101.168],[16,102.116],[17,103.106],[18,104.014],[19,104.73],[20,105.171],[20,100.257],[19,100.707],[18,100.72],[17,100.409],[16,99.908],[15,99.361],[14,98.899],[13,98.629],[12,98.618],[11,98.888],[10,99.41],[9,100.114],[8,100.896],[7,101.641],[6,102.23],[5,102.57],[4,102.599],[3,102.298],[2,101.696],[1,100.866],[0,99.91]],:b],[:line,[[0,100],[1,100.975],[2,101.83],[3,102.462],[4,102.799],[5,102.815],[6,102.529],[7,102.006],[8,101.342],[9,100.658],[10,100.075],[11,99.7],[12,99.61],[13,99.84],[14,100.379],[15,101.168],[16,102.116],[17,103.106],[18,104.014],[19,104.73],[20,105.171]],:m],[:line,[[0,99.91],[1,100.866],[2,101.696],[3,102.298],[4,102.599],[5,102.57],[6,102.23],[7,101.641],[8,100.896],[9,100.114],[10,99.41],[11,98.888],[12,98.618],[13,98.629],[14,98.899],[15,99.361],[16,99.908],[17,100.409],[18,100.72],[19,100.707],[20,100.257]],:m,true]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[20,["Day 20", "20"]]]), [["Rise in the log of the distance: 4", "Log distance: 4"],:a], [["Days: 20", "Days: 20"],:o])
  end

  DRAWINGS["risk/pastor-stambaugh-liquidity"] = lambda do |d|
    d.given(d.plot(["Return the next day, for the volume of today with its sign (%)", "Next day, for signed volume"],[-15.0, 15.0],[-1.7, 1.7],[[:level,0,:n,nil],[:dots,[[-3.144,0.604],[2.682,-0.093],[0.386,0.013],[5.446,-0.68],[4.27,-0.442],[10.167,-0.731],[2.516,0.447],[0.783,0.282],[7.608,-0.67],[-8.105,0.466],[-11.058,0.563],[-11.606,0.465],[-0.691,-0.217],[-3.45,-0.08],[-8.97,1.111],[-4.232,-0.41],[4.734,-0.855],[5.88,0.295],[6.719,-0.264],[-5.462,0.181],[-13.417,0.906],[7.337,-0.595],[4.102,-0.28],[-1.002,-0.556],[-3.334,-0.403],[5.757,0.189],[10.789,-0.148],[-9.708,0.435],[-6.975,0.173],[-4.23,0.516],[12.65,-0.418],[-11.977,0.625],[-1.013,0.053],[-6.037,-0.01],[9.959,-0.531],[11.379,-0.639],[10.614,-0.652],[-2.175,-0.233],[-11.453,0.859],[2.506,-0.45],[2.977,-0.242],[-6.098,0.543],[-10.635,0.596],[-4.482,0.603],[-12.336,1.094]],:n],[:line,[[-15,0.75],[15,-0.75]],:g],[:dot,10,-0.5,:y]],:ticks=>[[-10,["Fall on 10 million", "-10"]],[0,["0", "0"]],[10,["Rise on 10 million", "10"]]]), [["Constant: 0.02", "Constant: 0.02"],:a], [["Phi: 0.1", "Phi: 0.1"],:o], [["Return: 2%", "Return: 2%"],:v], [["Gamma: -0.05", "Gamma: -0.05"],:g], [["Sign: 1", "Sign: 1"],:e], [["Volume: 10", "Volume: 10"],:y])
  end

  DRAWINGS["risk/petrosian-fractal-dimension"] = lambda do |d|
    d.given(d.plot(["Closing price, with each turn marked", "Price, with each turn"],[-0.5, 19.5],[-1.0, 11.5],[[:line,[[0,0],[1,2],[2,1],[3,3],[4,4],[5,3],[6,5],[7,6],[8,7],[9,6],[10,4],[11,5],[12,7],[13,8],[14,9],[15,8],[16,6],[17,7],[18,9],[19,10]],:m],[:dots,[[1,2],[2,1],[4,4],[5,3],[8,7],[10,4],[14,9],[16,6]],:o]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[19,["Day 20", "20"]]]), [["Days: 20", "Days: 20"],:a], [["Turns: 8", "Turns: 8"],:o])
  end

  DRAWINGS["risk/price-delay"] = lambda do |d|
    d.rows(1,[["Explained by the market of this week: 0.30", "Market of this week: 0.30"],:a,[[0.3,:a,nil,["0.30", "0.30"]],[0.7,:n,nil,""]]],[["With the four weeks before it: 0.50", "With 4 weeks before: 0.50"],:o,[[0.3,:o,nil,["0.30", "0.30"]],[0.2,:o,nil,["0.20 later", "0.20"]],[0.5,:n,nil,""]]])
  end

  DRAWINGS["risk/rescaled-range-analysis"] = lambda do |d|
    d.given(d.signed(["Average range, in standard deviations, by window", "Average range, by window"],[2.5, 3.8, 5.7, 8.7, 13.2],[:a,:n,:n,:n,:a],:labels=>[d.s("10 days", "10"),"20","40","80",d.s("160 days", "160")]), [["Rise in the log of the range: 1.66", "Log range: 1.66"],:a], [["Rise in the log of the days: 2.77", "Log days: 2.77"],:o])
  end

  DRAWINGS["risk/risk-range"] = lambda do |d|
    d.plot(["How often each daily return occurs", "How often each return occurs"],[-5.0, 5.0],[0.0, 0.33],[[:fill,[[-5,0],[-5,0.001],[-4.933,0.001],[-4.867,0.001],[-4.8,0.001],[-4.733,0.001],[-4.667,0.001],[-4.6,0.001],[-4.533,0.002],[-4.467,0.002],[-4.4,0.002],[-4.333,0.003],[-4.267,0.003],[-4.2,0.004],[-4.133,0.004],[-4.067,0.005],[-4,0.005],[-3.933,0.006],[-3.867,0.007],[-3.8,0.008],[-3.733,0.009],[-3.667,0.01],[-3.6,0.011],[-3.533,0.013],[-3.467,0.015],[-3.4,0.016],[-3.333,0.018],[-3.267,0.02],[-3.2,0.023],[-3.133,0.025],[-3.067,0.028],[-3,0.031],[-2.933,0.034],[-2.867,0.038],[-2.8,0.041],[-2.733,0.045],[-2.667,0.05],[-2.6,0.054],[-2.533,0.059],[-2.467,0.064],[-2.4,0.07],[-2.4,0]],:p],[:fill,[[2.1,0],[2.1,0.088],[2.174,0.081],[2.249,0.074],[2.323,0.068],[2.397,0.062],[2.472,0.056],[2.546,0.051],[2.621,0.046],[2.695,0.042],[2.769,0.038],[2.844,0.034],[2.918,0.03],[2.992,0.027],[3.067,0.024],[3.141,0.021],[3.215,0.019],[3.29,0.017],[3.364,0.015],[3.438,0.013],[3.513,0.011],[3.587,0.01],[3.662,0.008],[3.736,0.007],[3.81,0.006],[3.885,0.005],[3.959,0.005],[4.033,0.004],[4.108,0.003],[4.182,0.003],[4.256,0.003],[4.331,0.002],[4.405,0.002],[4.479,0.002],[4.554,0.001],[4.628,0.001],[4.703,0.001],[4.777,0.001],[4.851,0.001],[4.926,0.001],[5,0],[5,0]],:b],[:line,[[-5,0.001],[-4.9,0.001],[-4.8,0.001],[-4.7,0.001],[-4.6,0.001],[-4.5,0.002],[-4.4,0.002],[-4.3,0.003],[-4.2,0.004],[-4.1,0.004],[-4,0.005],[-3.9,0.006],[-3.8,0.008],[-3.7,0.01],[-3.6,0.011],[-3.5,0.014],[-3.4,0.016],[-3.3,0.019],[-3.2,0.023],[-3.1,0.027],[-3,0.031],[-2.9,0.036],[-2.8,0.041],[-2.7,0.048],[-2.6,0.054],[-2.5,0.062],[-2.4,0.07],[-2.3,0.078],[-2.2,0.088],[-2.1,0.098],[-2,0.108],[-1.9,0.119],[-1.8,0.13],[-1.7,0.142],[-1.6,0.154],[-1.5,0.167],[-1.4,0.179],[-1.3,0.191],[-1.2,0.203],[-1.1,0.215],[-1,0.226],[-0.9,0.237],[-0.8,0.247],[-0.7,0.256],[-0.6,0.264],[-0.5,0.271],[-0.4,0.276],[-0.3,0.28],[-0.2,0.283],[-0.1,0.285],[0,0.285],[0.1,0.283],[0.2,0.28],[0.3,0.276],[0.4,0.271],[0.5,0.264],[0.6,0.256],[0.7,0.247],[0.8,0.237],[0.9,0.226],[1,0.215],[1.1,0.203],[1.2,0.191],[1.3,0.179],[1.4,0.167],[1.5,0.154],[1.6,0.142],[1.7,0.13],[1.8,0.119],[1.9,0.108],[2,0.098],[2.1,0.088],[2.2,0.078],[2.3,0.07],[2.4,0.062],[2.5,0.054],[2.6,0.048],[2.7,0.041],[2.8,0.036],[2.9,0.031],[3,0.027],[3.1,0.023],[3.2,0.019],[3.3,0.016],[3.4,0.014],[3.5,0.011],[3.6,0.01],[3.7,0.008],[3.8,0.006],[3.9,0.005],[4,0.004],[4.1,0.004],[4.2,0.003],[4.3,0.002],[4.4,0.002],[4.5,0.001],[4.6,0.001],[4.7,0.001],[4.8,0.001],[4.9,0.001],[5,0]],:m],[:text,-2.7,0.1,["Worst 5%: -2.4%", "-2.4%"],:o,:end],[:text,2.4,0.1,["Best 5%: 2.1%", "2.1%"],:a,:start]],:ticks=>[[-2.4,["-2.4%", "-2.4%"]],[0,["0%", "0%"]],[2.1,["2.1%", "2.1%"]]])
  end

  DRAWINGS["risk/roll-impact"] = lambda do |d|
    d.given(d.plot(["Price of each trade, between the bid and the ask", "Trades between bid and ask"],[-1.0, 24.0],[99.8, 100.16],[[:line,[[0,100.051],[1,100.056],[2,100.051],[3,100.038],[4,100.021],[5,100.033],[6,100.039],[7,100.034],[8,100.029],[9,100.025],[10,100.015],[11,100.008],[12,100.004],[13,100.012],[14,100.014],[15,100.002],[16,100.011],[17,100.018],[18,100.019],[19,100.019],[20,100.023],[21,100.024],[22,100.018],[23,100.033]],:a,true],[:line,[[0,99.951],[1,99.956],[2,99.951],[3,99.938],[4,99.921],[5,99.933],[6,99.939],[7,99.934],[8,99.929],[9,99.925],[10,99.915],[11,99.908],[12,99.904],[13,99.912],[14,99.914],[15,99.902],[16,99.911],[17,99.918],[18,99.919],[19,99.919],[20,99.923],[21,99.924],[22,99.918],[23,99.933]],:a,true],[:line,[[0,100.051],[1,100.056],[2,99.951],[3,99.938],[4,100.021],[5,99.933],[6,99.939],[7,100.034],[8,100.029],[9,99.925],[10,100.015],[11,100.008],[12,100.004],[13,100.012],[14,100.014],[15,99.902],[16,99.911],[17,100.018],[18,100.019],[19,99.919],[20,100.023],[21,99.924],[22,100.018],[23,99.933]],:m],[:volume,[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],[6.33, 5.58, 3.77, 3.33, 6.38, 5.45, 5.77, 3.44, 5.06, 3.17, 4.36, 4.92, 7.06, 3.89, 3.31, 5.83, 6.1, 2.74, 5.88, 6.66, 4.51, 5.27, 6.25, 6.03],:p]],:ticks=>[[0,["First trade", "First"]],[12,["12", "12"]],[23,["Trade 24", "24"]]]), [["Spread: 0.10", "Spread: 0.10"],:a], [["Average volume: 5 million a day", "Volume: 5 million"],:o])
  end

  DRAWINGS["risk/skewness-kurtosis-ratio"] = lambda do |d|
    d.given(d.plot(["How often each return occurs, against a normal curve", "Returns, and a normal curve"],[-6.0, 4.0],[0.0, 0.4],[[:line,[[-6,0],[-5.9,0],[-5.8,0],[-5.7,0],[-5.6,0],[-5.5,0],[-5.4,0],[-5.3,0],[-5.2,0],[-5.1,0],[-5,0],[-4.9,0],[-4.8,0.001],[-4.7,0.001],[-4.6,0.001],[-4.5,0.001],[-4.4,0.002],[-4.3,0.002],[-4.2,0.003],[-4.1,0.004],[-4,0.004],[-3.9,0.006],[-3.8,0.007],[-3.7,0.009],[-3.6,0.011],[-3.5,0.013],[-3.4,0.016],[-3.3,0.02],[-3.2,0.024],[-3.1,0.028],[-3,0.034],[-2.9,0.04],[-2.8,0.047],[-2.7,0.055],[-2.6,0.063],[-2.5,0.073],[-2.4,0.083],[-2.3,0.095],[-2.2,0.107],[-2.1,0.12],[-2,0.134],[-1.9,0.148],[-1.8,0.163],[-1.7,0.178],[-1.6,0.194],[-1.5,0.209],[-1.4,0.224],[-1.3,0.239],[-1.2,0.253],[-1.1,0.267],[-1,0.279],[-0.9,0.29],[-0.8,0.299],[-0.7,0.307],[-0.6,0.313],[-0.5,0.317],[-0.4,0.319],[-0.3,0.319],[-0.2,0.317],[-0.1,0.313],[0,0.307],[0.1,0.299],[0.2,0.29],[0.3,0.279],[0.4,0.267],[0.5,0.253],[0.6,0.239],[0.7,0.224],[0.8,0.209],[0.9,0.194],[1,0.178],[1.1,0.163],[1.2,0.148],[1.3,0.134],[1.4,0.12],[1.5,0.107],[1.6,0.095],[1.7,0.083],[1.8,0.073],[1.9,0.063],[2,0.055],[2.1,0.047],[2.2,0.04],[2.3,0.034],[2.4,0.028],[2.5,0.024],[2.6,0.02],[2.7,0.016],[2.8,0.013],[2.9,0.011],[3,0.009],[3.1,0.007],[3.2,0.006],[3.3,0.004],[3.4,0.004],[3.5,0.003],[3.6,0.002],[3.7,0.002],[3.8,0.001],[3.9,0.001],[4,0.001]],:n,true],[:fill,[[-6,0],[-6,0],[-5.831,0.001],[-5.661,0.001],[-5.492,0.001],[-5.322,0.001],[-5.153,0.002],[-4.983,0.002],[-4.814,0.003],[-4.644,0.004],[-4.475,0.006],[-4.305,0.007],[-4.136,0.009],[-3.966,0.012],[-3.797,0.015],[-3.627,0.019],[-3.458,0.024],[-3.288,0.029],[-3.119,0.036],[-2.949,0.043],[-2.78,0.052],[-2.61,0.062],[-2.441,0.074],[-2.271,0.087],[-2.102,0.102],[-1.932,0.118],[-1.763,0.135],[-1.593,0.154],[-1.424,0.174],[-1.254,0.195],[-1.085,0.217],[-0.915,0.239],[-0.746,0.262],[-0.576,0.284],[-0.407,0.305],[-0.237,0.324],[-0.068,0.339],[0.102,0.349],[0.271,0.351],[0.441,0.343],[0.61,0.323],[0.78,0.292],[0.949,0.251],[1.119,0.205],[1.288,0.157],[1.458,0.113],[1.627,0.076],[1.797,0.047],[1.966,0.027],[2.136,0.015],[2.305,0.007],[2.475,0.003],[2.644,0.001],[2.814,0.001],[2.983,0],[3.153,0],[3.322,0],[3.492,0],[3.661,0],[3.831,0],[4,0],[4,0]],:b],[:line,[[-6,0],[-5.9,0],[-5.8,0.001],[-5.7,0.001],[-5.6,0.001],[-5.5,0.001],[-5.4,0.001],[-5.3,0.001],[-5.2,0.002],[-5.1,0.002],[-5,0.002],[-4.9,0.003],[-4.8,0.003],[-4.7,0.004],[-4.6,0.005],[-4.5,0.005],[-4.4,0.006],[-4.3,0.007],[-4.2,0.009],[-4.1,0.01],[-4,0.011],[-3.9,0.013],[-3.8,0.015],[-3.7,0.017],[-3.6,0.02],[-3.5,0.022],[-3.4,0.025],[-3.3,0.029],[-3.2,0.032],[-3.1,0.036],[-3,0.041],[-2.9,0.046],[-2.8,0.051],[-2.7,0.057],[-2.6,0.063],[-2.5,0.07],[-2.4,0.077],[-2.3,0.085],[-2.2,0.093],[-2.1,0.102],[-2,0.111],[-1.9,0.121],[-1.8,0.131],[-1.7,0.142],[-1.6,0.153],[-1.5,0.165],[-1.4,0.177],[-1.3,0.189],[-1.2,0.202],[-1.1,0.215],[-1,0.228],[-0.9,0.241],[-0.8,0.255],[-0.7,0.268],[-0.6,0.281],[-0.5,0.294],[-0.4,0.306],[-0.3,0.317],[-0.2,0.328],[-0.1,0.337],[0,0.344],[0.1,0.349],[0.2,0.351],[0.3,0.35],[0.4,0.346],[0.5,0.337],[0.6,0.325],[0.7,0.308],[0.8,0.288],[0.9,0.264],[1,0.238],[1.1,0.21],[1.2,0.182],[1.3,0.154],[1.4,0.127],[1.5,0.103],[1.6,0.081],[1.7,0.062],[1.8,0.047],[1.9,0.034],[2,0.024],[2.1,0.017],[2.2,0.011],[2.3,0.007],[2.4,0.005],[2.5,0.003],[2.6,0.002],[2.7,0.001],[2.8,0.001],[2.9,0],[3,0],[3.1,0],[3.2,0],[3.3,0],[3.4,0],[3.5,0],[3.6,0],[3.7,0],[3.8,0],[3.9,0],[4,0]],:m]],:ticks=>[[-4,["-4%", "-4%"]],[0,["0%", "0%"]],[3,["3%", "3%"]]]), [["Skewness: -0.6", "Skewness: -0.6"],:a], [["Kurtosis: 4", "Kurtosis: 4"],:o])
  end

  DRAWINGS["risk/tail-gini"] = lambda do |d|
    d.given(d.signed(["Average loss on the worst days (%)", "Average on the worst days (%)"],[-5.0, -4.0, -3.5, -3.0],:a,:labels=>[d.s("Worst 1.25%", "1.25%"),d.s("Worst 2.5%", "2.5%"),d.s("Worst 3.75%", "3.75%"),d.s("Worst 5%", "5%")]), [["Weights: 0.125, 0.25, 0.375, 0.25", "Weights: 0.125, 0.25, 0.375, 0.25"],:o])
  end

  DRAWINGS["risk/volume-synchronized-probability-of-informed-trading-vpin"] = lambda do |d|
    d.given(d.rows(100,[["Bucket 1", "Bucket 1"],:t,[[70,:a,nil,["Bought: 70", "70"]],[30,:o,nil,["Sold: 30", "30"]]]],[["Bucket 2", "Bucket 2"],:t,[[50,:a,nil,["50", "50"]],[50,:o,nil,["50", "50"]]]],[["Bucket 3", "Bucket 3"],:t,[[35,:a,nil,["35", "35"]],[65,:o,nil,["65", "65"]]]],[["Bucket 4", "Bucket 4"],:t,[[80,:a,nil,["80", "80"]],[20,:o,nil,["20", "20"]]]]), [["Buckets: 4", "Buckets: 4"],:v], [["Volume of each: 100", "Volume of each: 100"],:g])
  end

  DRAWINGS["risk/zero-trading-days"] = lambda do |d|
    d.given(d.plot(["Return on each of 20 days (%)", "Return on 20 days (%)"],[-0.7, 19.7],[-1.8, 1.9],[[:level,0,:n,nil],[:bar,0,0,0.8,:n,0.32],[:bar,2,0,-1.1,:n,0.32],[:bar,3,0,0.4,:n,0.32],[:bar,6,0,1.5,:n,0.32],[:bar,7,0,-0.6,:n,0.32],[:bar,8,0,0.9,:n,0.32],[:bar,10,0,-1.4,:n,0.32],[:bar,11,0,0.5,:n,0.32],[:bar,12,0,0.7,:n,0.32],[:bar,14,0,-0.3,:n,0.32],[:bar,15,0,1.2,:n,0.32],[:bar,16,0,-0.8,:n,0.32],[:bar,18,0,0.6,:n,0.32],[:bar,19,0,-0.5,:n,0.32],[:dots,[[1,0],[4,0],[5,0],[9,0],[13,0],[17,0]],:a]],:ticks=>[[0,["Start", "Start"]],[10,["10", "10"]],[19,["Day 20", "20"]]]), [["Days without a change: 6", "No change: 6"],:a], [["Days: 20", "Days: 20"],:o])
  end
end
