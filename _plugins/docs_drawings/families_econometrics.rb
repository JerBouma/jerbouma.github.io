# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # the share of shuffled samples above each value: one design for the data snooping and reality check pages
    def beaten_plain(at, samples)
      share = samples / 1000.0
      given(plot(["Share of 1,000 random samples above each value", "Share above"], [-0.5, 3.55], [0, 1.12],
                 [[:line, ABOVE.each_with_index.map { |y, i| [(-0.5 + i * 0.05).round(2), y] }, :m], [:line, [[at, share], [at, 0.42]], :a, true], [:dot, at, share, :a],
                  [:text, at, 0.5, ["Best rule: #{samples / 10}% lies above", "Best rule: #{samples / 10}%"], :a, :mid]],
                 ticks: [[0, "0"], [1, "1"], [2, "2"], [3, "3"]], xname: "Score of a trading rule"),
            [["Grey curve: share of samples scoring above each value", "Grey: share above"], :m, :line], [["Dashed line: the best rule's score", "Dashed: best rule"], :a, :dash],
            [["Samples beating the best rule: #{samples}", "Beating: #{samples}"], :a], [["Shuffles of the data: 1,000", "Shuffles: 1,000"], :o])
    end
  end

  class Pen
    # a monthly series split into trend, season and rest, with plain names: one design for the classical and seasonal pages
    def trend_and_season_plain(dot, *notes)
      given(plot(["A monthly series over three years, and its trend", "A series and its trend"], [0, 35], [89.73, 109.45],
                 [[:line, MONTHS.each_with_index.map { |y, i| [i, y] }, :n], [:line, [[0, 94.5], [35, 103.25]], :a], [:gap, 22, 100, 104, :o, nil], [:dot, 22, 103, dot]],
                 ticks: [[0, "Year 1"], [12, "Year 2"], [24, "Year 3"]], xname: "Month"),
            ["Monthly series", :n, :line], [["Trend: the average of the year around it, 100", "Trend: 100"], :a, :line], [["Season: the usual gap in that month, 4", "Season: 4"], :o, :line], *notes)
    end
  end

  class Pen
    # the fund on the market with a weight per day: one design for the Huber and Tukey pages
    def with_weights_plain(slope, weight)
      days = [[-2, -1.3], [-1.5, -0.4], [-1, -0.8], [-0.5, 0.1], [0.5, 0.1], [1, 0.8], [1.5, 0.5], [2, 1.2]]
      line = ->(b) { [[-2.6, -2.6 * b], [2.6, 2.6 * b]] }
      given(plot(["Return of the fund, for each return of the market (%)", "Fund, for each market return (%)"], [-2.6, 2.6], [-3.6, 1.9],
                 [[:line, line.(0.1396), :m, true], [:line, line.(slope), :m], [:dots, days, :o],
                  [:dot, 1.8, -3, :o, ["Weight of this day: #{num(weight)}", "Weight: #{num(weight)}"], :left]],
                 ticks: [[-2, "-2"], [0, "0"], [2, "2"]], zero: true, xname: "Return of the market (%)"),
            [["Dashed line: the ordinary fit, slope 0.14", "Dashed: ordinary"], :m, :dash], [["Dots: the fund's return on each day", "Dots: fund"], :o, :dot],
            [["Solid line: the robust fit, slope #{'%.2f' % slope}", "Robust: #{'%.2f' % slope}"], :m, :line],
            [["Weight of the outlying day: #{num(weight)}, of the others 1", "Weight: #{num(weight)}"], :v], ["Outlying day: market up 1.8%", :a])
    end
  end

  class Pen
    # the chance of a rise for each market return: one design for the logit and the probit page
    def rise_chance(curve, share)
      given(plot(["Chance that the stock rises, for each market return (%)", "Chance of a rise (%)"], [-6, 6], [0, 112],
                 [[:line, ->(x) { 100 * curve.(x) }, :m], [:dot, 2, share, :a, ["Up 2%: #{share}%", "Up 2%: #{share}%"], :upleft]],
                 ticks: [[-6, "-6%"], [0, "0%"], [2, "2%"], [6, "6%"]], xname: "Return of the market"),
            [["Market return on the day: 2%", "Market: 2%"], :a], [["Coefficient on the market: 0.4", "Coefficient: 0.4"], :o], [["Grey curve: chance of a rise", "Grey: chance"], :m, :line])
    end
  end

  DRAWINGS["econometrics/box-pierce-test"] = lambda do |d|
    d.given(d.signed(["Correlation with the return of earlier days", "Correlation with earlier days"], [0.3, 0.1, -0.05], :o, :labels => [d.s("1 day before", "1 day"), d.s("2 days before", "2 days"), d.s("3 days before", "3 days")]), [["120 days", "120 days"], :a])
  end

  DRAWINGS["econometrics/brown-forsythe-test"] = lambda do |d|
    d.given(d.signed(["Distance of each return to the median of its stock", "Distance to the median"], [1.0, 0.0, 1.0, 0.5, 1.5, 5.0, 2.0, 0.0, 4.0, 5.0], :o, :labels => ["", "", d.s("Stock A", "Stock A"), "", "", "", "", d.s("Stock B", "Stock B"), "", ""], :levels => [[2, :v, nil]]), ["Average distance: 0.8 for A, 3.2 for B", :o], ["Days in all: 10", :a], ["Days for each stock: 5", :g], ["Distances within a stock, squared: 20.1", :y], ["Average distance of all days: 2", :v, :dash])
  end

  DRAWINGS["econometrics/forecast-error"] = lambda do |d|
    d.given(d.plot(["Actual value and forecast on four days", "Actual and forecast"], [0.5, 4.5], [8.5, 16.0], [[:gap, 1, 10, 11, :m, nil], [:gap, 2, 12, 10, :m, nil], [:gap, 4, 12, 15, :m, nil], [:dots, [[1, 10], [2, 12], [3, 13], [4, 12]], :o], [:dots, [[1, 11], [2, 10], [3, 13], [4, 15]], :a]], :ticks => [[1, ["Off by 1", "1"]], [2, ["Off by 2", "2"]], [3, ["Right", "0"]], [4, ["Off by 3", "3"]]]), [["Actual values: 11, 10, 13 and 15", "Actual values"], :a, :dot], [["Forecasts: 10, 12, 13 and 12", "Forecasts"], :o, :dot], [["Grey lines: the errors, 1, 2, 0 and 3", "Errors"], :m, :line], [["Days: 4", "Days: 4"], :v])
  end

  DRAWINGS["econometrics/mean-absolute-error"] = lambda do |d|
    d.given(d.plot(["Actual value and forecast on four days", "Actual and forecast"], [0.5, 4.5], [8.5, 16.0], [[:gap, 1, 10, 11, :m, nil], [:gap, 2, 12, 10, :m, nil], [:gap, 4, 12, 15, :m, nil], [:dots, [[1, 10], [2, 12], [3, 13], [4, 12]], :o], [:dots, [[1, 11], [2, 10], [3, 13], [4, 15]], :a]], :ticks => [[1, ["Off by 1", "1"]], [2, ["Off by 2", "2"]], [3, ["Right", "0"]], [4, ["Off by 3", "3"]]]), [["Actual values: 11, 10, 13 and 15", "Actual values"], :a, :dot], [["Forecasts: 10, 12, 13 and 12", "Forecasts"], :o, :dot], [["Grey lines: the errors, 1, 2, 0 and 3", "Errors"], :m, :line], [["Days: 4", "Days: 4"], :v])
  end

  DRAWINGS["econometrics/binary-choice-regression"] = lambda do |d|
    d.rise_chance(->(x) { 1 / (1 + Math.exp(-0.4 * x)) }, 69)
  end

  DRAWINGS["econometrics/probit-model"] = lambda do |d|
    d.rise_chance(->(x) { 0.5 * (1 + Math.erf(0.4 * x / Math.sqrt(2))) }, 79)
  end

  DRAWINGS["econometrics/huber-m-estimator"] = lambda do |d|
    d.with_weights_plain(0.452, 0.17)
  end

  DRAWINGS["econometrics/tukey-bisquare-m-estimator"] = lambda do |d|
    d.with_weights_plain(0.53, 0)
  end

  DRAWINGS["econometrics/wright-rank-score-test"] = lambda do |d|
    d.given(d.signed(["Score of each day by its rank, on a normal curve", "Score of each day"], [0.61, 0.91, -0.35, -1.34, 0.11, 1.34, -0.91, -0.11, 0.35, -0.61], %i[b b b e b b b b b b], :labels => (1..10).map(&:to_s)), [["Over two days: 0.72", "Two days: 0.72"], :a], [["Over one day: 0.69", "One day: 0.69"], :o], [["Variance of the ratio: 0.1", "Its variance: 0.1"], :v], [["The day with the fall of 20%", "The 20% fall"], :e, :bar])
  end

  DRAWINGS["econometrics/wright-sign-test"] = lambda do |d|
    d.given(d.signed(["Above (+1) or below (-1) the median return", "Above or below the median"], [1.0, 1.0, -1.0, -1.0, 1.0, 1.0, -1.0, -1.0, 1.0, -1.0], %i[b b b e b b b b b b], :labels => (1..10).map(&:to_s)), [["Over two days: 1.11", "Two days: 1.11"], :a], [["Over one day: 1.11", "One day: 1.11"], :o], [["Variance of the ratio: 0.1", "Its variance: 0.1"], :v], [["The day with the fall of 20%", "The 20% fall"], :e, :bar])
  end

  DRAWINGS["econometrics/singular-value-decomposition-entropy"] = lambda do |d|
    d.given(d.signed(["Strength of the three patterns in the series (%)", "Strength of each pattern (%)"], [70, 20, 10], :a, :labels => [d.s("First pattern", "First"), d.s("Second", "Second"), d.s("Third", "Third")]), [["Entropy of these shares: 1.16", "Entropy: 1.16"], :a], [["Patterns: 3", "Patterns: 3"], :o])
  end

  DRAWINGS["econometrics/shannon-entropy"] = lambda do |d|
    d.given(d.signed(["How often each word of two days occurs (%)", "How often each word occurs (%)"], [40, 30, 20, 10], :a, :labels => ["Up, up", "Up, down", "Down, up", d.s("Down, down", "Both down")]), [["2 days in a word", "2 days in a word"], :o])
  end

  DRAWINGS["econometrics/share-entropy"] = lambda do |d|
    d.given(d.signed(["Share of each stock in the trading volume (%)", "Share of the volume (%)"], [50, 30, 20], :a, :labels => ["Stock A", "Stock B", "Stock C"]), [["3 stocks", "3 stocks"], :o])
  end

  DRAWINGS["econometrics/data-snooping-test"] = ->(d) { d.beaten_plain(2.289, 30) }

  DRAWINGS["econometrics/reality-check"] = ->(d) { d.beaten_plain(1.66, 160) }

  DRAWINGS["econometrics/seasonal-decomposition"] = ->(d) { d.trend_and_season_plain(:v, [["Rest, what neither the trend nor the season explains: -1", "Rest: -1"], :v, :dot]) }

  DRAWINGS["econometrics/classical-decomposition"] = ->(d) { d.trend_and_season_plain(:g, [["Value of that month: 103", "Month: 103"], :g, :dot]) }

  DRAWINGS["econometrics/hjorth-parameters"] = lambda do |d|
    smooth = d.panel(0) { d.t(0, 14, "Smooth wave: complexity 1", "m"); d.plot("Smooth", [0.0, 59.0], [-1.5, 1.5], [[:line, [[0, 0.0], [1, 0.263], [2, 0.511], [3, 0.729], [4, 0.905], [5, 1.029], [6, 1.092], [7, 1.092], [8, 1.029], [9, 0.905], [10, 0.729], [11, 0.511], [12, 0.263], [13, -0.0], [14, -0.263], [15, -0.511], [16, -0.729], [17, -0.905], [18, -1.029], [19, -1.092], [20, -1.092], [21, -1.029], [22, -0.905], [23, -0.729], [24, -0.511], [25, -0.263], [26, 0.0], [27, 0.263], [28, 0.511], [29, 0.729], [30, 0.905], [31, 1.029], [32, 1.092], [33, 1.092], [34, 1.029], [35, 0.905], [36, 0.729], [37, 0.511], [38, 0.263], [39, 0.0], [40, -0.263], [41, -0.511], [42, -0.729], [43, -0.905], [44, -1.029], [45, -1.092], [46, -1.092], [47, -1.029], [48, -0.905], [49, -0.729], [50, -0.511], [51, -0.263], [52, 0.0], [53, 0.263], [54, 0.511], [55, 0.729], [56, 0.905], [57, 1.029], [58, 1.092], [59, 1.092]], :n]], high: d.s(84, 74)) }
    below = d.panel(smooth + 14) { d.t(0, 14, "Wave with noise: complexity 2", "t"); d.plot("Jagged", [0.0, 59.0], [-1.6, 1.7], [[:line, [[0,0.119],[1,0.438],[2,0.476],[3,0.907],[4,0.756],[5,0.743],[6,1.37],[7,0.778],[8,1.11],[9,1.105],[10,0.531],[11,0.927],[12,0.082],[13,-0.193],[14,-0.365],[15,-0.331],[16,-0.629],[17,-1.257],[18,-0.833],[19,-0.834],[20,-1.293],[21,-1.11],[22,-0.576],[23,-0.657],[24,-0.527],[25,0.271],[26,-0.187],[27,0.13],[28,0.098],[29,0.789],[30,1.311],[31,0.952],[32,1.021],[33,0.899],[34,1.091],[35,0.896],[36,1.04],[37,0.497],[38,0.215],[39,-0.079],[40,-0.036],[41,-0.504],[42,-0.46],[43,-0.7],[44,-0.706],[45,-0.611],[46,-1.188],[47,-0.811],[48,-0.897],[49,-0.944],[50,-0.857],[51,-0.668],[52,-0.264],[53,0.338],[54,0.459],[55,1.169],[56,0.198],[57,1.538],[58,1.069],[59,0.97]], :m]], high: d.s(104, 92), ticks: [[0, "Day 1"], [59, "Day 60"]]) }
    d.given(below, ["Variance of the steps: 0.25", :o], ["Variance of the change in steps: 0.64", :a], ["Mobility: 0.8", :v])
  end

  DRAWINGS["econometrics/lempel-ziv-complexity"] = lambda do |d|
    unit, high = d.w / 16.0, d.s(56, 46)
    at = 0
    %w[0 01 011 100 1010 111].each_with_index do |pattern, i|
    d.bar(at * unit + 1, 0, pattern.size * unit - 2, high, i.even? ? "u-a" : "f-a f-more")
    pattern.chars.each_with_index { |c, k| d.t((at + k + 0.5) * unit, high / 2 + 6, c, "t", :mid, :size => d.s(19, 15)) }
    d.t((at + pattern.size / 2.0) * unit, high + 20, (i + 1).to_s, "a-t", :mid)
    at += pattern.size
    end
    d.given(high + 24, ["6 new patterns", :a], ["16 days", :o], ["2 directions, up or down", :v])
  end

  DRAWINGS["econometrics/d-agostino-pearson-test"] = lambda do |d|
    d.given(d.signed(["Squared statistic for each departure from normal", "Squared statistic"],[4.41, 3.24],[:a,:o],:labels=>[d.s("Lean: -2.1","Lean"),d.s("Extremes: 1.8","Extremes")],:levels=>[[5.99,:e,["Limit: 5.99","Limit: 5.99"]]],:high=>d.s(150,140)), [["Lean squared: 4.41", "Lean: 4.41"],:a], [["Extremes squared: 3.24", "Extremes: 3.24"],:o], [["Total 7.65, above the limit of 5.99", "Total: 7.65"],:m])
  end

  DRAWINGS["econometrics/connectedness-diebold-yilmaz"] = lambda do |d|
    d.given(d.signed(["Parts of the forecast error of Stock A", "Parts of the error"],[0.72, 0.3, 0.18],[:n,:a,:v],:labels=>[d.s("Own shocks","Own"),d.s("Stock B","Stock B"),d.s("Stock C","Stock C")],:levels=>[[1.2,:o,["Total error of Stock A: 1.20","Total: 1.20"]]]), [["Shocks from Stock B: 0.30, a quarter of the total", "From B: 0.30"],:a], [["Own shocks of Stock A: 0.72", "Own: 0.72"],:n], [["Shocks from Stock C: 0.18", "From C: 0.18"],:v])
  end

  DRAWINGS["econometrics/level-significance"] = lambda do |d|
    d.given(d.signed(["Months when the rate was lower, equal or higher than today", "Months: lower, equal, higher"],[48,2,10],[:a,:o,:n],:labels=>[d.s("Lower","Lower"),d.s("Equal","Equal"),d.s("Higher","Higher")]), [["Equal months count for half: 49 of 60 is 82%", "Equal counts half: 49 / 60 = 82%"],:m], ["Lower: 48 months", :a, :bar], ["Equal: 2 months", :o, :bar], ["Months in all: 60", :v])
  end
end
