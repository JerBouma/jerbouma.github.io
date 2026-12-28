# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["portfolio-optimization/exponentially-weighted-mean"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%)", "Return of Stock A (%)"], RA, %i[n n n n n b b a a a], :labels => YEARS, :levels => [[4.9, :a, nil]]), [["Weighted average, the dashed line: 4.9%", "Weighted: 4.9%"], :a], [["1 return a year", "1 a year"], :g])
  end

  DRAWINGS["portfolio-optimization/bayes-stein-shrinkage"] = lambda do |d|
    d.shrunk(["Average return, before and after shrinking (%)", "Before and after shrinking (%)"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]], [[3.1, 1.37], [1.6, 1.21], [2.2, 1.27]], [1.16, :o, nil], [["Lowest-risk mix, the dashed line: 1.16%", "Lowest risk: 1.16%"], :o], [["Pull: 0.89", "Pull: 0.89"], :v], [["1 return a year", "1 a year"], :g])
  end

  DRAWINGS["portfolio-optimization/james-stein-shrinkage"] = lambda do |d|
    d.shrunk(["Average return, before and after shrinking (%)", "Before and after shrinking (%)"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]], [[3.1, 2.7], [1.6, 1.95], [2.2, 2.25]], [2.3, :o, nil], [["Average of the three, the dashed line: 2.3%", "Average of all: 2.3%"], :o], [["Pull: 0.5", "Pull: 0.5"], :v], [["1 return a year", "1 a year"], :g])
  end

  DRAWINGS["portfolio-optimization/bodnar-okhrin-parolya-shrinkage"] = lambda do |d|
    d.shrunk(["Average return a month, before and after shrinking (%)", "Before and after shrinking (%)"], [["Stock A", "A"], ["Stock B", "B"], ["Stock C", "C"]], [[1.2, 0.81], [0.2, 0.41], [0.4, 0.49]], [0.6, :o, nil], [["Target, the dashed line: 0.6%", "Target: 0.6%"], :o], [["Weight of the average: 0.4", "Weight: 0.4"], :v], [["Weight of the target: 0.55", "Of target: 0.55"], :g], [["Months in a year: 12", "Months: 12"], :y])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-shrinkage"] = lambda do |d|
    d.shrunk_covariance([195.3, 48.8, 56.7], [122.1, :o, ["Average variance: 122.1", "Average: 122.1"]], [["Shrinkage: 0.231", "Shrinkage: 0.231"], :v])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-constant-correlation-shrinkage"] = lambda do |d|
    d.shrunk_covariance([217.3, 26.8, 62.3], [53.7, :o, nil], [["Target of the covariance, the dashed line: 53.7", "Target: 53.7"], :o], [["Shrinkage: 0.57", "Shrinkage: 0.57"], :v])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-single-factor-shrinkage"] = lambda do |d|
    d.shrunk(["Covariance of three pairs of stocks, before and after shrinking", "Covariance, before and after"], [["Stock A and B", "A, B"], ["Stock A and C", "A, C"], ["Stock B and C", "B, C"]], [[0.04, 0.037], [0.01, 0.015], [0.02, 0.023]], nil, [["Market model for A and B: 0.03", "Model for A, B: 0.03"], :o], [["Shrinkage: 0.3", "Shrinkage: 0.3"], :v])
  end

  DRAWINGS["portfolio-optimization/oracle-approximating-shrinkage"] = lambda do |d|
    d.shrunk_covariance([182.0, 62.2, 46.4], [122.1, :o, ["Average variance: 122.1", "Average: 122.1"]], [["Shrinkage: 0.371", "Shrinkage: 0.371"], :v], [["On the diagonal: 1", "Diagonal: 1"], :g])
  end

  DRAWINGS["portfolio-optimization/fixed-shrinkage"] = lambda do |d|
    d.shrunk_covariance([198.2, 45.9, 59.0], [122.1, :o, ["Average variance: 122.1", "Average: 122.1"]], [["Shrinkage: 0.2", "Shrinkage: 0.2"], :v], [["On the diagonal: 1", "Diagonal: 1"], :g])
  end

  DRAWINGS["portfolio-optimization/denoised-covariance"] = lambda do |d|
    d.patterns([2.42, 0.29, 0.29], [["Left for the pair: 0.808", "Left: 0.808"], :a], [["On the diagonal: 1.096", "Diagonal: 1.096"], :o], [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Of Stock B: 5.46%", "B: 5.46%"], :g])
  end

  DRAWINGS["portfolio-optimization/spectral-denoised-covariance"] = lambda do |d|
    d.patterns([2.42, 0, 0], [["Left for the pair: 0.917", "Left: 0.917"], :a], [["On the diagonal: 0.917", "Diagonal: 0.917"], :o], [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Of Stock B: 5.46%", "B: 5.46%"], :g])
  end

  DRAWINGS["portfolio-optimization/detoned-covariance"] = lambda do |d|
    d.patterns([0, 0.54, 0.03], [["Left for the pair: 0.049", "Left: 0.049"], :a], [["On the diagonal: 0.083", "Diagonal: 0.083"], :o], [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Of Stock B: 5.46%", "B: 5.46%"], :g], :noise => false)
  end

  DRAWINGS["portfolio-optimization/denoised-and-detoned-covariance"] = lambda do |d|
    d.patterns([0, 0.29, 0.29], [["Left for the pair: -0.109", "Left: -0.109"], :a], [["On the diagonal: 0.179", "Diagonal: 0.179"], :o], [["Volatility of Stock A: 15.5%", "A: 15.5%"], :v], [["Of Stock B: 5.46%", "B: 5.46%"], :g])
  end

  DRAWINGS["portfolio-optimization/detoned-correlation"] = lambda do |d|
    d.patterns([0, 0.54, 0.03], [["Left for the pair: -0.164", "Left: -0.164"], :a], [["Left for Stock A: 0.083", "Stock A: 0.083"], :o], [["For Stock C: 0.410", "Stock C: 0.410"], :v], :noise => false)
  end

  DRAWINGS["portfolio-optimization/targeted-shrinkage-covariance"] = lambda do |d|
    d.patterns([2.42, 0.162, 0.009], [["Kept as it is: 0.917", "Kept: 0.917"], :a], [["Noise: 0.049", "Noise: 0.049"], :o], [["Share of the noise that stays: 0.3", "Share that stays: 0.3"], :v])
  end

  DRAWINGS["portfolio-optimization/absolute-angular-codependence"] = lambda do |d|
    d.without_sign(->(x) { x.abs }, 0.97, 0.3)
  end

  DRAWINGS["portfolio-optimization/squared-angular-codependence"] = lambda do |d|
    d.without_sign(->(x) { x * x }, 0.94, 0.09)
  end

  DRAWINGS["portfolio-optimization/mean-risk-weights"] = lambda do |d|
    d.given(d.ten_years(:a, :levels => [[2.5, :o, nil]]), [["Return in each year", "Return"], :a], [["Average: 2.5%", "Average: 2.5%"], :o], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-semideviation-optimization"] = lambda do |d|
    d.given(d.ten_years({ 2 => :a, 5 => :a, 8 => :a, 10 => :a }, :levels => [[2.5, :o, nil]]), [["Years below the average", "Below the average"], :a], [["Average: 2.5%", "Average: 2.5%"], :o], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-lower-partial-moment-optimization"] = lambda do |d|
    d.given(d.ten_years({ 2 => :a, 5 => :a, 8 => :a }, :levels => [[0, :o, nil]]), [["Years with a loss", "Years with a loss"], :a], [["Measured from: 0%", "From: 0%"], :o], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-worst-realization-optimization"] = lambda do |d|
    d.given(d.ten_years({ 5 => :a }), [["Worst year: -17%", "Worst year: -17%"], :a])
  end

  DRAWINGS["portfolio-optimization/mean-gini-mean-difference-optimization"] = lambda do |d|
    d.given(d.ten_years({ 5 => :a, 4 => :o }), [["One year: -17%", "One year: -17%"], :a], [["Another year: 16.8%", "Another: 16.8%"], :o], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-optimization"] = lambda do |d|
    d.given(d.ten_years({ 2 => :a, 5 => :a }), [["Worst year: 17%", "Worst: 17%"], :a], [["Two worst years: 15.5%", "Two worst: 15.5%"], :a], [["Weights: 0.5 and 0.5", "Weights: 0.5, 0.5"], :o])
  end

  DRAWINGS["portfolio-optimization/mean-range-optimization"] = lambda do |d|
    d.given(d.ten_years({ 4 => :a, 5 => :o }), [["Best year: 16.8%", "Best: 16.8%"], :a], [["Worst year: -17%", "Worst: -17%"], :o])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-range-optimization"] = lambda do |d|
    d.given(d.ten_years({ 4 => :a, 9 => :a, 2 => :o, 5 => :o }), [["Two best years: 14.9%", "Two best: 14.9%"], :a], [["Two worst years: -15.5%", "Two worst: -15.5%"], :o])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-range-optimization"] = lambda do |d|
    d.given(d.ten_years({ 4 => :a, 9 => :a, 2 => :v, 5 => :v }), [["Best year and two best: 16.8% and 14.9%", "Best: 16.8%, 14.9%"], :a], [["Worst year and two worst: 17% and 15.5%", "Worst: 17%, 15.5%"], :v], [["Weights: 0.5 and 0.5", "Weights: 0.5, 0.5"], :o])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-optimization"] = lambda do |d|
    d.given(d.ten_years({ 5 => :a, 2 => :o }, :levels => [[-14, :o, nil]]), [["Edge of the tail, the dashed line: a loss of 14%", "Edge: a loss of 14%"], :o], [["Beyond the edge: 3", "Beyond: 3"], :a], [["Tail: 0.2 of the years", "Tail: 0.2"], :v], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-ulcer-index-optimization"] = lambda do |d|
    d.given(d.ten_years(:a, :fell => true), [["Distances: 14, 7.4, 17, 6.2, 1.8 and 8.4", "14, 7.4, 17, 6.2, 1.8, 8.4"], :a], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-drawdown-at-risk-optimization"] = lambda do |d|
    d.given(d.ten_years({ 5 => :a, 2 => :o }, :fell => true, :levels => [[14, :o, nil]]), [["Edge of the tail, the dashed line: 14", "Edge: 14"], :o], [["Beyond it: 3", "Beyond: 3"], :a], [["Tail: 0.2 of the years", "Tail: 0.2"], :v], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/mean-maximum-drawdown-optimization"] = lambda do |d|
    d.given(d.ten_years({ 5 => :a }, :fell => true), [["Largest distance: 17", "Largest: 17"], :a])
  end

  DRAWINGS["portfolio-optimization/mean-average-drawdown-optimization"] = lambda do |d|
    d.given(d.ten_years(:a, :fell => true, :levels => [[5.48, :m, nil]]), [["All distances: 54.8", "All: 54.8"], :a], [["Average, the dashed line: 5.5", "Average: 5.5"], :m], [["10 years", "10 years"], :g])
  end

  DRAWINGS["portfolio-optimization/risk-contributions"] = lambda do |d|
    d.contribution(:distance, 1..10, "15.52")
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-contribution"] = lambda do |d|
    d.contribution(:distance, 1..10, "12.28")
  end

  DRAWINGS["portfolio-optimization/kurtosis-contribution"] = lambda do |d|
    d.contribution(:distance, 1..10, "464")
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-contribution"] = lambda do |d|
    d.contribution(:returns, 1..10, "18.07")
  end

  DRAWINGS["portfolio-optimization/semideviation-contribution"] = lambda do |d|
    d.contribution(:returns, [2, 5, 8], "10.13")
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-contribution"] = lambda do |d|
    d.contribution(:returns, [2, 5, 8], "5.2")
  end

  DRAWINGS["portfolio-optimization/tail-gini-contribution"] = lambda do |d|
    d.contribution(:returns, [2, 5, 8], "20.9%")
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-contribution"] = lambda do |d|
    d.contribution(:returns, [2, 5], "21.5")
  end

  DRAWINGS["portfolio-optimization/entropic-value-at-risk-contribution"] = lambda do |d|
    d.contribution(:returns, [2, 5], "22.7%", [["Year 5 counts for 71%, year 2 for 26%", "Year 5: 71%, year 2: 26%"], :m])
  end

  DRAWINGS["portfolio-optimization/value-at-risk-contribution"] = lambda do |d|
    d.contribution(:returns, [2], "18")
  end

  DRAWINGS["portfolio-optimization/worst-realization-contribution"] = lambda do |d|
    d.contribution(:returns, [5], "25")
  end

  DRAWINGS["portfolio-optimization/ulcer-index-contribution"] = lambda do |d|
    d.contribution(:fall, 1..10, "11.62")
  end

  DRAWINGS["portfolio-optimization/average-drawdown-contribution"] = lambda do |d|
    d.contribution(:fall, 1..10, "8.2")
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-contribution"] = lambda do |d|
    d.contribution(:fall, [2, 5], "21.5")
  end

  DRAWINGS["portfolio-optimization/entropic-drawdown-at-risk-contribution"] = lambda do |d|
    d.contribution(:fall, [2, 5], "23.1%", [["Year 5 counts for 76%, year 2 for 20%", "Year 5: 76%, year 2: 20%"], :m])
  end

  DRAWINGS["portfolio-optimization/drawdown-at-risk-contribution"] = lambda do |d|
    d.contribution(:fall, [2], "18%")
  end

  DRAWINGS["portfolio-optimization/maximum-drawdown-contribution"] = lambda do |d|
    d.contribution(:fall, [5], "25")
  end

  DRAWINGS["portfolio-optimization/risk-parity"] = lambda do |d|
    d.same_risk(0.26, :distance, 1..10, ["Volatility of the mix", "Volatility"], "8.01%")
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-risk-parity"] = lambda do |d|
    d.same_risk(0.26, :distance, 1..10, ["Average distance", "Average distance"], "6.35%")
  end

  DRAWINGS["portfolio-optimization/semideviation-risk-parity"] = lambda do |d|
    d.same_risk(0.24, :returns, [2, 5, 8], ["Semideviation", "Semideviation"], "4.70%")
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-risk-parity"] = lambda do |d|
    d.same_risk(0.24, :returns, [2, 5, 8], ["Average shortfall", "Shortfall"], "2.45%")
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-risk-parity"] = lambda do |d|
    d.same_risk(0.27, :returns, 1..10, ["Average gap", "Average gap"], "9.50%")
  end

  DRAWINGS["portfolio-optimization/tail-gini-risk-parity"] = lambda do |d|
    d.same_risk(0.25, :returns, [2, 5, 8], ["Tail Gini", "Tail Gini"], "9.67%")
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-range-parity"] = lambda do |d|
    d.same_risk(0.26, :returns, [2, 4, 5, 9], ["Range", "Range"], "21.4%")
  end

  DRAWINGS["portfolio-optimization/tail-gini-range-risk-parity"] = lambda do |d|
    d.same_risk(0.27, :returns, [2, 4, 5, 6, 8, 9], ["Tail Gini range", "Range"], "21.05%")
  end

  DRAWINGS["portfolio-optimization/ulcer-index-risk-parity"] = lambda do |d|
    d.same_risk(0.24, :fall, 1..10, ["Ulcer Index", "Ulcer Index"], "5.13%")
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-parity"] = lambda do |d|
    d.same_risk(0.23, :returns, [2, 5], ["Average of the two", "Average"], "9.98%")
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-parity"] = lambda do |d|
    d.same_risk(0.23, :fall, [2, 5], ["Average of the two falls", "Average fall"], "9.98%")
  end
end
