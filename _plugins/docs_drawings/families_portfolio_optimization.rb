# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours.
# Every shape is named in words, the years are on a "Year" axis, and each stock has a legend sample.
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # the ten years of Stock A and Stock B in the mix, as [stock A, stock B, counts?, label] columns
    def pf_years(share, what, counted)
      list = RA.zip(RB).map { |a, b| [share * a, (1 - share) * b] }
      list = send("#{what}_by_stock", list) unless what == :returns
      list.each_with_index.map { |(a, b), i| [a, b, counted.include?(i + 1), (i + 1).to_s] }
    end

    # the legend line for the years that do not count, shown only when some years are left out
    def pf_grey(counted)
      counted.size < 10 ? [[["Grey: years that do not count", "Grey: not counted"], :n, :bar]] : []
    end

    # a year-by-year split of the mix into Stock A and Stock B, with what Stock A adds to the risk
    def pf_contribution(title, what, counted, adds, extra = nil)
      items = [[["Stock A", "Stock A"], :a, :bar], [["Stock B", "Stock B"], :v, :bar]] + pf_grey(counted)
      items << [["Weight of Stock A: 60% of the money", "Weight of A: 60%"], :o]
      items << adds
      items << extra if extra
      given(stacked(title, pf_years(0.6, what, counted), tones: %i[a v], xname: "Year"), *items)
    end

    # a mix in which both stocks bring the same share of the risk
    def pf_parity(title, share, what, counted, name, value)
      items = [[["Stock A, #{(share * 100).round}% of the money", "Stock A: #{(share * 100).round}%"], :a, :bar],
               [["Stock B, #{((1 - share) * 100).round}% of the money", "Stock B: #{((1 - share) * 100).round}%"], :o, :bar]] + pf_grey(counted)
      items << [["Each stock brings half of the risk: 0.5", "Each stock: 0.5"], :g]
      items << [["#{name}: #{value}", "#{name}: #{value}"], :v]
      given(stacked(title, pf_years(share, what, counted), tones: %i[a o], xname: "Year"), *items)
    end

    # ten yearly returns (or distances below the highest point) of the mix, with the years of the measure in colour
    def pf_ten(title, marks, fell: false, levels: [], items: [])
      values = fell ? FELL : MIXED
      tones = (1..10).map { |i| marks.is_a?(Hash) ? marks[i] || :n : marks }
      given(signed(title, values, tones, labels: YEARS, levels: levels, xname: "Year"), *items)
    end

    # the strength of three patterns in the returns, before and after a method, as pairs of bars
    def pf_patterns(title, after, notes, noise: true)
      labels = %w[Before After Before After Before After]
      key = [[["Three pairs of bars: patterns 1, 2 and 3, the strongest first", "Pairs: patterns 1, 2, 3"], nil]]
      given(signed(title, [2.42, 0.54, 0.03].zip(after).flatten, %i[n m n m n m], labels: labels, levels: noise ? [[2.4, :e, nil]] : [],
                   notes: noise ? [[1.0, 2.1, ["Noise reaches up to 2.40", "Noise: up to 2.40"], :e, :end]] : []), *key, *notes)
    end

    # the codependence that is left for each correlation, with two pairs marked
    def pf_codependence(curve, first, second)
      plot(["Codependence for each correlation", "Codependence"], [-1.05, 1.05], [0, 1.14],
           [[:line, (-20..20).map { |i| [i / 20.0, curve.(i / 20.0)] }, :m], [:line, [[-0.97, 0], [-0.97, first]], :a, true], [:dot, -0.97, first, :a],
            [:text, -0.84, 0.97, ["Correlation -0.97 gives #{num(first)}", "-0.97 gives #{num(first)}"], :a, :start], [:dot, 0.3, second, :m],
            [:text, 0.2, 0.42, ["Correlation 0.3 gives #{num(second)}", "0.3 gives #{num(second)}"], :m, :end]],
           ticks: [[-0.97, "-0.97"], [0, "0"], [0.3, "0.3"], [1, "1"]], xname: "Correlation")
    end
  end

  # contribution pages: the distance, return or fall of each year, split by stock, with the years that count in colour
  DRAWINGS["portfolio-optimization/risk-contributions"] = lambda do |d|
    d.pf_contribution(["Yearly distance from the average, by stock: Stock A brings 81% of the risk", "Yearly distance from the average, by stock: Stock A brings 81% of the risk"], :distance, 1..10,
                      [["Each unit of Stock A adds 15.52 to the risk", "Each unit adds 15.52"], :a])
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly distance from the average, by stock: Stock A brings 81% of the risk", "Yearly distance from the average, by stock: Stock A brings 81% of the risk"], :distance, 1..10,
                      [["Stock A's own average distance: 12.28", "A's own distance: 12.28"], :a])
  end

  DRAWINGS["portfolio-optimization/kurtosis-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly distance from the average, by stock: Stock A brings 82% of it", "Yearly distance from the average, by stock: Stock A brings 82% of it"], :distance, 1..10,
                      [["Each unit of Stock A adds 464", "Each unit adds 464"], :a])
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 81% of the gap", "Yearly returns of the mix, by stock: Stock A brings 81% of the gap"], :returns, 1..10,
                      [["Each unit of Stock A adds 18.07 to the gap", "Each unit adds 18.07"], :a])
  end

  DRAWINGS["portfolio-optimization/average-drawdown-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point each year, by stock: Stock A brings 90%", "Fall below the highest point each year, by stock: Stock A brings 90%"], :fall, 1..10,
                      [["Stock A's own average fall: 8.2", "A's own fall: 8.2"], :a])
  end

  DRAWINGS["portfolio-optimization/ulcer-index-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point each year, by stock: Stock A brings 86%", "Fall below the highest point each year, by stock: Stock A brings 86%"], :fall, 1..10,
                      [["Each unit of Stock A adds 11.62", "Each unit adds 11.62"], :a])
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point, by stock: Stock A brings 83% of the risk", "Fall below the highest point, by stock: Stock A brings 83% of the risk"], :fall, [2, 5],
                      [["Stock A's fall in those two years: 21.5", "A's fall in them: 21.5"], :a])
  end

  DRAWINGS["portfolio-optimization/entropic-drawdown-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point, by stock: Stock A brings 86% of the risk", "Fall below the highest point, by stock: Stock A brings 86% of the risk"], :fall, [2, 5],
                      [["Stock A's weighted fall: 23.1%", "A's weighted fall: 23.1%"], :a],
                      [["Year 5 counts for 76%, year 2 for 20%", "Year 5: 76%, year 2: 20%"], :m])
  end

  DRAWINGS["portfolio-optimization/drawdown-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point, by stock: Stock A brings 77% of the risk", "Fall below the highest point, by stock: Stock A brings 77% of the risk"], :fall, [2],
                      [["Stock A's fall in that year: 18%", "A's fall in that year: 18%"], :a])
  end

  DRAWINGS["portfolio-optimization/maximum-drawdown-contribution"] = lambda do |d|
    d.pf_contribution(["Fall below the highest point, by stock: Stock A brings 88% of the fall", "Fall below the highest point, by stock: Stock A brings 88% of the fall"], :fall, [5],
                      [["Stock A's fall in that stretch: 25", "A's fall in it: 25"], :a])
  end

  DRAWINGS["portfolio-optimization/semideviation-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 84% of the downside", "Yearly returns of the mix, by stock: Stock A brings 84% of the downside"], :returns, [2, 5, 8],
                      [["Stock A's own semideviation: 10.13", "A's own: 10.13"], :a])
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 83% of the shortfall", "Yearly returns of the mix, by stock: Stock A brings 83% of the shortfall"], :returns, [2, 5, 8],
                      [["Each unit of Stock A adds 5.2", "Each unit adds 5.2"], :a])
  end

  DRAWINGS["portfolio-optimization/tail-gini-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 84% of the risk", "Yearly returns of the mix, by stock: Stock A brings 84% of the risk"], :returns, [2, 5, 8],
                      [["Each unit of Stock A adds 20.9%", "Each unit adds 20.9%"], :a])
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 83% of the risk", "Yearly returns of the mix, by stock: Stock A brings 83% of the risk"], :returns, [2, 5],
                      [["Stock A's loss in those two years: 21.5", "A's loss in them: 21.5"], :a])
  end

  DRAWINGS["portfolio-optimization/entropic-value-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 86% of the risk", "Yearly returns of the mix, by stock: Stock A brings 86% of the risk"], :returns, [2, 5],
                      [["Stock A's weighted loss: 22.7%", "A's weighted loss: 22.7%"], :a],
                      [["Year 5 counts for 71%, year 2 for 26%", "Year 5: 71%, year 2: 26%"], :m])
  end

  DRAWINGS["portfolio-optimization/value-at-risk-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A brings 77% of the risk", "Yearly returns of the mix, by stock: Stock A brings 77% of the risk"], :returns, [2],
                      [["Stock A's loss in that year: 18", "A's loss in that year: 18"], :a])
  end

  DRAWINGS["portfolio-optimization/worst-realization-contribution"] = lambda do |d|
    d.pf_contribution(["Yearly returns of the mix, by stock: Stock A causes 15 of the 17 points", "Yearly returns of the mix, by stock: Stock A causes 15 of the 17 points"], :returns, [5],
                      [["Stock A's loss in that year: 25", "A's loss in that year: 25"], :a])
  end

  # parity pages: each stock brings half of the risk
  DRAWINGS["portfolio-optimization/risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly distance from the average, by stock: both bring half the risk", "Yearly distance from the average, by stock: both bring half the risk"], 0.26, :distance, 1..10, "Volatility of the mix", "8.01%")
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly distance from the average, by stock: both bring half the risk", "Yearly distance from the average, by stock: both bring half the risk"], 0.26, :distance, 1..10, "Average distance", "6.35%")
  end

  DRAWINGS["portfolio-optimization/semideviation-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: only the three losses count, and both bring half", "Yearly returns, by stock: only the three losses count, and both bring half"], 0.24, :returns, [2, 5, 8], "Semideviation", "4.70%")
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: only the three losses count, and both bring half", "Yearly returns, by stock: only the three losses count, and both bring half"], 0.24, :returns, [2, 5, 8], "Average shortfall", "2.45%")
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: both bring half of the average gap between years", "Yearly returns, by stock: both bring half of the average gap between years"], 0.27, :returns, 1..10, "Average gap", "9.50%")
  end

  DRAWINGS["portfolio-optimization/tail-gini-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: the worst years count, and both bring half", "Yearly returns, by stock: the worst years count, and both bring half"], 0.25, :returns, [2, 5, 8], "Tail Gini", "9.67%")
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-range-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: the two best and two worst years count, both bring half", "Yearly returns, by stock: the two best and two worst years count, both bring half"], 0.26, :returns, [2, 4, 5, 9], "Range", "21.4%")
  end

  DRAWINGS["portfolio-optimization/tail-gini-range-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: the three best and three worst years count", "Yearly returns, by stock: the three best and three worst years count"], 0.27, :returns, [2, 4, 5, 6, 8, 9], "Tail Gini range", "21.05%")
  end

  DRAWINGS["portfolio-optimization/ulcer-index-risk-parity"] = lambda do |d|
    d.pf_parity(["Fall below the highest point, by stock: both bring half of the Ulcer Index", "Fall below the highest point, by stock: both bring half of the Ulcer Index"], 0.24, :fall, 1..10, "Ulcer Index", "5.13%")
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-parity"] = lambda do |d|
    d.pf_parity(["Yearly returns, by stock: the two worst years count, and both bring half", "Yearly returns, by stock: the two worst years count, and both bring half"], 0.23, :returns, [2, 5], "Average of the two", "9.98%")
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-parity"] = lambda do |d|
    d.pf_parity(["Fall below the highest point, by stock: the two deepest falls count, both bring half", "Fall below the highest point, by stock: the two deepest falls count, both bring half"], 0.23, :fall, [2, 5], "Average of the two falls", "9.98%")
  end

  # ten yearly returns of the mix, with the years of each measure in colour
  DRAWINGS["portfolio-optimization/mean-risk-weights"] = lambda do |d|
    d.pf_ten(["Each year's return of the mix (%), against the average of 2.5%", "Each year's return of the mix (%), against the average of 2.5%"], :a, levels: [[2.5, :o, nil]],
             items: [[["Return of the mix in each year", "Return in each year"], :a, :bar], [["Dashed: the average, 2.5%", "Dashed: average"], :o], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-semideviation-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): four years lie below the average of 2.5%", "Yearly return of the mix (%): four years lie below the average of 2.5%"], { 2 => :a, 5 => :a, 8 => :a, 10 => :a },
             levels: [[2.5, :o, nil]],
             items: [[["Years below the average", "Below the average"], :a, :bar], [["Other years", "Other years"], :n, :bar], [["Dashed: the average, 2.5%", "Dashed: average"], :o], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-lower-partial-moment-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the three losses count from zero", "Yearly return of the mix (%): the three losses count from zero"], { 2 => :a, 5 => :a, 8 => :a }, levels: [[0, :o, nil]],
             items: [[["Years with a loss", "Years with a loss"], :a, :bar], [["Other years", "Other years"], :n, :bar], [["Dashed: zero, no return", "Dashed: zero"], :o], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-worst-realization-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the worst year is year 5, at -17%", "Yearly return of the mix (%): the worst year is year 5, at -17%"], { 5 => :a },
             items: [[["Worst year: -17%", "Worst year: -17%"], :a, :bar], [["Other years", "Other years"], :n, :bar]])
  end

  DRAWINGS["portfolio-optimization/mean-gini-mean-difference-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the best and worst years are 33.8 points apart", "Yearly return of the mix (%): the best and worst years are 33.8 points apart"], { 5 => :a, 4 => :o },
             items: [[["Worst year: -17%", "Worst: -17%"], :a, :bar], [["Best year: 16.8%", "Best: 16.8%"], :o, :bar], [["Other years", "Other years"], :n, :bar], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the worst years make up the measure", "Yearly return of the mix (%): the worst years make up the measure"], { 2 => :b, 5 => :a },
             items: [[["Worst year, year 5: -17%", "Worst: -17%"], :a, :bar], [["Second worst, year 2: -14%", "Second: -14%"], :b, :bar],
                     [["Other years", "Other years"], :n, :bar], [["Each of the two depths counts 0.5", "Each depth: 0.5"], :o], ["Average of the two: -15.5%", :a]])
  end

  DRAWINGS["portfolio-optimization/mean-range-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the range runs from the best to the worst year", "Yearly return of the mix (%): the range runs from the best to the worst year"], { 4 => :a, 5 => :o },
             items: [[["Best year: 16.8%", "Best: 16.8%"], :a, :bar], [["Worst year: -17%", "Worst: -17%"], :o, :bar], [["Other years", "Other years"], :n, :bar]])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-range-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the two best and the two worst years count", "Yearly return of the mix (%): the two best and the two worst years count"], { 4 => :a, 9 => :a, 2 => :o, 5 => :o },
             items: [[["Two best years: 14.9% on average", "Two best: 14.9%"], :a, :bar], [["Two worst years: -15.5% on average", "Two worst: -15.5%"], :o, :bar],
                     [["Other years", "Other years"], :n, :bar]])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-range-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the best and worst years, at two depths", "Yearly return of the mix (%): the best and worst years, at two depths"], { 4 => :a, 9 => :a, 2 => :v, 5 => :v },
             items: [[["Best year 16.8%, two best 14.9%", "Best: 16.8, 14.9"], :a, :bar], [["Worst year -17%, two worst -15.5%", "Worst: -17, -15.5"], :v, :bar],
                     [["Each depth counts 0.5", "Each depth: 0.5"], :o], [["Other years", "Other years"], :n, :bar]])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-optimization"] = lambda do |d|
    d.pf_ten(["Yearly return of the mix (%): the tail starts at a loss of 14%", "Yearly return of the mix (%): the tail starts at a loss of 14%"], { 5 => :a, 2 => :o }, levels: [[-14, :o, nil]],
             items: [[["Edge of the tail, dashed: a loss of 14%", "Edge: a loss of 14%"], :o], [["Worst year: 3 points beyond the edge", "Beyond the edge: 3"], :a, :bar],
                     [["Tail: the worst 20% of the years", "Tail: worst 20%"], :v], [["Other years", "Other years"], :n, :bar], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-ulcer-index-optimization"] = lambda do |d|
    d.pf_ten(["Distance below the highest point each year (points), for the Ulcer Index", "Distance below the highest point each year (points), for the Ulcer Index"], :a, fell: true,
             items: [[["Years below the highest point", "Below the high"], :a, :bar], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-drawdown-at-risk-optimization"] = lambda do |d|
    d.pf_ten(["Distance below the highest point each year (points): the tail starts at 14", "Distance below the highest point each year (points): the tail starts at 14"], { 5 => :a, 2 => :o }, fell: true, levels: [[14, :o, nil]],
             items: [[["Edge of the tail, dashed: 14 points", "Edge: 14 points"], :o], [["Worst year: 3 points beyond the edge", "Beyond the edge: 3"], :a, :bar],
                     [["Tail: the worst 20% of the years", "Tail: worst 20%"], :v], [["Other years", "Other years"], :n, :bar], ["Years: 10", :g]])
  end

  DRAWINGS["portfolio-optimization/mean-maximum-drawdown-optimization"] = lambda do |d|
    d.pf_ten(["Distance below the highest point each year (points): the largest is 17", "Distance below the highest point each year (points): the largest is 17"], { 5 => :a }, fell: true,
             items: [[["Largest fall: 17 points, in year 5", "Largest: 17 points"], :a, :bar], [["Other years", "Other years"], :n, :bar]])
  end

  DRAWINGS["portfolio-optimization/mean-average-drawdown-optimization"] = lambda do |d|
    d.pf_ten(["Distance below the highest point each year (points), and their average", "Distance below the highest point each year (points), and their average"], :a, fell: true, levels: [[5.48, :m, nil]],
             items: [[["Sum of the ten distances: 54.8 points", "Sum: 54.8"], :a, :bar], [["Dashed: their average, 5.5 points", "Dashed: average 5.5"], :m], ["Years: 10", :g]])
  end

  # shrinkage pages: the averages or covariances before and after
  DRAWINGS["portfolio-optimization/bayes-stein-shrinkage"] = lambda do |d|
    d.shrunk(["Average return a year (%) of three stocks, before and after the pull", "Average return a year (%) of three stocks, before and after the pull"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]],
             [[3.1, 1.37], [1.6, 1.21], [2.2, 1.27]], [1.16, :o, nil], [["Dashed: the lowest-risk mix, 1.16%", "Dashed: lowest risk 1.16%"], :o],
             [["Pulled 89% toward it", "Pulled 89%"], :v], [["One return a year", "One a year"], :g])
  end

  DRAWINGS["portfolio-optimization/james-stein-shrinkage"] = lambda do |d|
    d.shrunk(["Average return a year (%) of three stocks, before and after the pull", "Average return a year (%) of three stocks, before and after the pull"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]],
             [[3.1, 2.7], [1.6, 1.95], [2.2, 2.25]], [2.3, :o, nil], [["Dashed: the average of all three, 2.3%", "Dashed: average 2.3%"], :o],
             [["Pulled halfway toward it", "Pulled halfway"], :v], [["One return a year", "One a year"], :g])
  end

  DRAWINGS["portfolio-optimization/bodnar-okhrin-parolya-shrinkage"] = lambda do |d|
    d.shrunk(["Average return a month (%) of three stocks, before and after shrinking", "Average return a month (%) of three stocks, before and after shrinking"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]],
             [[1.2, 0.81], [0.2, 0.41], [0.4, 0.49]], [0.6, :o, nil], [["Dashed: the target, 0.6%", "Dashed: target 0.6%"], :o],
             [["Counts for 0.4: a stock's own average", "Own average: 0.4"], :v], [["Counts for 0.55: the target", "Target: 0.55"], :g], [["Times 12 months for a year", "Months: 12"], :y])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-shrinkage"] = lambda do |d|
    d.shrunk_covariance([195.3, 48.8, 56.7], [122.1, :o, ["Dashed: average variance, 122.1", "Dashed: average 122.1"]],
                        [["Moves 23% of the way to the average", "Moves 23%"], :v])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-constant-correlation-shrinkage"] = lambda do |d|
    d.shrunk_covariance([217.3, 26.8, 62.3], [53.7, :o, nil], [["Dashed: the target covariance, 53.7", "Dashed: target 53.7"], :o],
                        [["Moves 57% of the way to the target", "Moves 57%"], :v])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-single-factor-shrinkage"] = lambda do |d|
    d.shrunk(["Covariance of three pairs of stocks, before and after shrinking", "Covariance of three pairs of stocks, before and after shrinking"], [["Stock A and B", "A, B"], ["Stock A and C", "A, C"], ["Stock B and C", "B, C"]],
             [[0.04, 0.037], [0.01, 0.015], [0.02, 0.023]], nil, [["Market model for A and B: 0.03", "Model for A, B: 0.03"], :o],
             [["Moves 30% of the way to the model", "Moves 30%"], :v])
  end

  DRAWINGS["portfolio-optimization/oracle-approximating-shrinkage"] = lambda do |d|
    d.shrunk_covariance([182.0, 62.2, 46.4], [122.1, :o, ["Dashed: average variance, 122.1", "Dashed: average 122.1"]],
                        [["Moves 37% of the way to the average", "Moves 37%"], :v], [["Diagonal kept at 1", "Diagonal: 1"], :g])
  end

  DRAWINGS["portfolio-optimization/fixed-shrinkage"] = lambda do |d|
    d.shrunk_covariance([198.2, 45.9, 59.0], [122.1, :o, ["Dashed: average variance, 122.1", "Dashed: average 122.1"]],
                        [["Moves 20% of the way to the average", "Moves 20%"], :v], [["Diagonal kept at 1", "Diagonal: 1"], :g])
  end

  # the patterns in the correlations of three stocks, before and after the method
  DRAWINGS["portfolio-optimization/denoised-covariance"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, before and after denoising", "Strength of three patterns in the returns, before and after denoising"], [2.42, 0.29, 0.29],
                  [[["Correlation left for the pair: 0.808", "Pair left: 0.808"], :a], [["Diagonal, a stock with itself: 1.096", "Diagonal: 1.096"], :o],
                   [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Volatility of Stock B: 5.46%", "B: 5.46%"], :g]])
  end

  DRAWINGS["portfolio-optimization/spectral-denoised-covariance"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, before and after spectral denoising", "Strength of three patterns in the returns, before and after spectral denoising"], [2.42, 0, 0],
                  [[["Correlation left for the pair: 0.917", "Pair left: 0.917"], :a], [["Diagonal, a stock with itself: 0.917", "Diagonal: 0.917"], :o],
                   [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Volatility of Stock B: 5.46%", "B: 5.46%"], :g]])
  end

  DRAWINGS["portfolio-optimization/detoned-covariance"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, before and after detoning", "Strength of three patterns in the returns, before and after detoning"], [0, 0.54, 0.03],
                  [[["Correlation left for the pair: 0.049", "Pair left: 0.049"], :a], [["Diagonal, a stock with itself: 0.083", "Diagonal: 0.083"], :o],
                   [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Volatility of Stock B: 5.46%", "B: 5.46%"], :g]], noise: false)
  end

  DRAWINGS["portfolio-optimization/denoised-and-detoned-covariance"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, after denoising and detoning", "Strength of three patterns in the returns, after denoising and detoning"], [0, 0.29, 0.29],
                  [[["Correlation left for the pair: -0.109", "Pair left: -0.109"], :a], [["Diagonal, a stock with itself: 0.179", "Diagonal: 0.179"], :o],
                   [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Volatility of Stock B: 5.46%", "B: 5.46%"], :g]])
  end

  DRAWINGS["portfolio-optimization/detoned-correlation"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, before and after detoning", "Strength of three patterns in the returns, before and after detoning"], [0, 0.54, 0.03],
                  [[["Correlation left for the pair: -0.164", "Pair left: -0.164"], :a], [["Left for Stock A: 0.083", "Stock A: 0.083"], :o],
                   [["Left for Stock C: 0.410", "Stock C: 0.410"], :v]], noise: false)
  end

  DRAWINGS["portfolio-optimization/targeted-shrinkage-covariance"] = lambda do |d|
    d.pf_patterns(["Strength of three patterns in the returns, before and after shrinking", "Strength of three patterns in the returns, before and after shrinking"], [2.42, 0.162, 0.009],
                  [[["Kept as it is: 0.917", "Kept: 0.917"], :a], [["Noise: 0.049", "Noise: 0.049"], :o],
                   [["Share of the noise that stays: 0.3", "Share that stays: 0.3"], :v]])
  end

  DRAWINGS["portfolio-optimization/absolute-angular-codependence"] = lambda do |d|
    d.pf_codependence(->(x) { x.abs }, 0.97, 0.3)
  end

  DRAWINGS["portfolio-optimization/squared-angular-codependence"] = lambda do |d|
    d.pf_codependence(->(x) { x * x }, 0.94, 0.09)
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-mean"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%), and its weighted average", "Return of Stock A (%)"], RA, %i[n n n n n b b a a a], :labels => YEARS,
                     :levels => [[4.9, :a, nil]], :xname => "Year"), [["Dashed: the weighted average, 4.9%", "Dashed: weighted 4.9%"], :a], [["One return a year", "One a year"], :g])
  end
end
