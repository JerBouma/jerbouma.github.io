# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["econometrics/box-pierce-test"] = lambda do |d|
    d.given(d.signed(["Correlation with the return of earlier days", "Correlation with earlier days"], [0.3, 0.1, -0.05], :o, :labels => [d.s("1 day before", "1 day"), d.s("2 days before", "2 days"), d.s("3 days before", "3 days")]), [["120 days", "120 days"], :a])
  end

  DRAWINGS["econometrics/brown-forsythe-test"] = lambda do |d|
    d.given(d.signed(["Distance of each return to the median of its stock", "Distance to the median"], [1.0, 0.0, 1.0, 0.5, 1.5, 5.0, 2.0, 0.0, 4.0, 5.0], :o, :labels => ["", "", d.s("Stock A", "Stock A"), "", "", "", "", d.s("Stock B", "Stock B"), "", ""], :levels => [[2, :v, nil]]), [["Average distance: 0.8 for A, 3.2 for B", "A: 0.8, B: 3.2"], :o], [["For all days: 2", "All days: 2"], :v], [["10 days", "10 days"], :a], [["5 for each stock", "5 for each"], :g], [["Spread of the distances: 20.1", "Spread: 20.1"], :y])
  end

  DRAWINGS["econometrics/forecast-error"] = lambda do |d|
    d.given(d.plot(["Actual value and forecast on four days", "Actual and forecast"], [0.5, 4.5], [8.5, 16.0], [[:gap, 1, 10, 11, :m, nil], [:gap, 2, 12, 10, :m, nil], [:gap, 4, 12, 15, :m, nil], [:dots, [[1, 10], [2, 12], [3, 13], [4, 12]], :o], [:dots, [[1, 11], [2, 10], [3, 13], [4, 15]], :a]], :ticks => [[1, ["Off by 1", "1"]], [2, ["Off by 2", "2"]], [3, ["Right", "0"]], [4, ["Off by 3", "3"]]]), [["Actual: 11, 10, 13, 15", "Actual: 11, 10, 13, 15"], :a], [["Forecast: 10, 12, 13, 12", "Forecast: 10, 12, 13, 12"], :o], [["4 days", "4 days"], :v])
  end

  DRAWINGS["econometrics/mean-absolute-error"] = lambda do |d|
    d.given(d.plot(["Actual value and forecast on four days", "Actual and forecast"], [0.5, 4.5], [8.5, 16.0], [[:gap, 1, 10, 11, :m, nil], [:gap, 2, 12, 10, :m, nil], [:gap, 4, 12, 15, :m, nil], [:dots, [[1, 10], [2, 12], [3, 13], [4, 12]], :o], [:dots, [[1, 11], [2, 10], [3, 13], [4, 15]], :a]], :ticks => [[1, ["Off by 1", "1"]], [2, ["Off by 2", "2"]], [3, ["Right", "0"]], [4, ["Off by 3", "3"]]]), [["Actual: 11, 10, 13, 15", "Actual: 11, 10, 13, 15"], :a], [["Forecast: 10, 12, 13, 12", "Forecast: 10, 12, 13, 12"], :o], [["4 days", "4 days"], :v])
  end

  DRAWINGS["econometrics/binary-choice-regression"] = lambda do |d|
    d.chance_of_a_rise(->(x) { 1 / (1 + Math.exp(-0.4 * x)) }, 69)
  end

  DRAWINGS["econometrics/probit-model"] = lambda do |d|
    d.chance_of_a_rise(->(x) { 0.5 * (1 + Math.erf(0.4 * x / Math.sqrt(2))) }, 79)
  end

  DRAWINGS["econometrics/huber-m-estimator"] = lambda do |d|
    d.with_weights(0.452, 0.17)
  end

  DRAWINGS["econometrics/tukey-bisquare-m-estimator"] = lambda do |d|
    d.with_weights(0.53, 0)
  end

  DRAWINGS["econometrics/wright-rank-score-test"] = lambda do |d|
    d.given(d.signed(["Score of each day by its rank, on a normal curve", "Score of each day"], [0.61, 0.91, -0.35, -1.34, 0.11, 1.34, -0.91, -0.11, 0.35, -0.61], %i[b b b e b b b b b b], :labels => (1..10).map(&:to_s)), [["Over two days: 0.72", "Two days: 0.72"], :a], [["Over one day: 0.69", "One day: 0.69"], :o], [["Variance of the ratio: 0.1", "Its variance: 0.1"], :v])
  end

  DRAWINGS["econometrics/wright-sign-test"] = lambda do |d|
    d.given(d.signed(["Above (+1) or below (-1) the median return", "Above or below the median"], [1.0, 1.0, -1.0, -1.0, 1.0, 1.0, -1.0, -1.0, 1.0, -1.0], %i[b b b e b b b b b b], :labels => (1..10).map(&:to_s)), [["Over two days: 1.11", "Two days: 1.11"], :a], [["Over one day: 1.11", "One day: 1.11"], :o], [["Variance of the ratio: 0.1", "Its variance: 0.1"], :v])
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

  DRAWINGS["econometrics/data-snooping-test"] = ->(d) { d.beaten_by_luck(2.289, 30) }

  DRAWINGS["econometrics/reality-check"] = ->(d) { d.beaten_by_luck(1.66, 160) }

  DRAWINGS["econometrics/seasonal-decomposition"] = ->(d) { d.trend_and_season(:v, [["Rest: -1", "Rest: -1"], :v]) }

  DRAWINGS["econometrics/classical-decomposition"] = ->(d) { d.trend_and_season(:g, [["That month itself: 103", "The month: 103"], :g]) }
end
