# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["risk/value-at-risk-var"] = lambda do |d|
    d.sorted_days(D20, 2, -1.92, "VaR", [["Returns: 20 days", "Returns: 20 days"], :a], [["Tail: 10%", "Tail: 10%"], :o])
  end

  DRAWINGS["risk/conditional-value-at-risk-cvar"] = lambda do |d|
    d.sorted_days(D20, 2, -3.5, "CVaR", [["Worst days: -4% and -3%", "Worst: -4%, -3%"], :o], [["2 days in the tail", "2 days"], :v])
  end

  DRAWINGS["risk/filtered-historical-var"] = lambda do |d|
    d.sorted_days(DocsIllustrations::Pen::SCALED, 2, -1.53, "Quantile", [["Average: 0.05%", "Average: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Tail: -1.53", "Tail: -1.53"], :o], :title => ["Returns divided by the volatility of their day, worst to best", "Scaled returns, worst to best"], :unit => "")
  end

  DRAWINGS["risk/filtered-historical-cvar"] = lambda do |d|
    d.sorted_days(DocsIllustrations::Pen::SCALED, 2, -2.1, "Average", [["Average: 0.05%", "Average: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Tail: -2.1", "Tail: -2.1"], :o], :title => ["Returns divided by the volatility of their day, worst to best", "Scaled returns, worst to best"], :unit => "")
  end

  DRAWINGS["risk/expectile-var"] = lambda do |d|
    d.sorted_days(D20, 3, -1.59, "Expectile", [["Above it, on average: 1.81", "Above: 1.81"], :a], [["Below it, on average: 0.20", "Below: 0.20"], :o], [["Alpha: 0.1", "Alpha: 0.1"], :g], :rest => :a)
  end

  DRAWINGS["risk/historic-entropic-value-at-risk"] = lambda do |d|
    d.sorted_days(D20, 2, -3.72, "EVaR", [["z: 0.59", "z: 0.59"], :a], [["Mean of the exponentials: 54.7", "Mean: 54.7"], :v], [["Tail: 10%", "Tail: 10%"], :o])
  end

  DRAWINGS["risk/gaussian-var"] = lambda do |d|
    d.loss_curve(:normal, -2.37, -2.37, "VaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Worst 5%: -1.645 deviations", "Worst 5%: -1.645"], :o], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v])
  end

  DRAWINGS["risk/cornish-fisher-var"] = lambda do |d|
    d.loss_curve(:skewed, -2.54, -2.54, "VaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Worst 5%: -1.762 deviations", "Worst 5%: -1.762"], :o], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v])
  end

  DRAWINGS["risk/student-t-var"] = lambda do |d|
    d.loss_curve(:student, -2.46, -2.46, "VaR", [["Location: 0.1%", "Location: 0.1%"], :a], [["Scale: 1.2%", "Scale: 1.2%"], :v], [["Worst days: 5%", "Worst: 5%"], :o], [["Degrees of freedom: 4", "Degrees: 4"], :g])
  end

  DRAWINGS["risk/garch-var"] = lambda do |d|
    d.loss_curve(:wild, -3.42, -3.42, "VaR", [["Average: 0.05%", "Average: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Worst 5%: -1.65 deviations", "Worst 5%: -1.65"], :o], :dashed => ["Dashed: a usual day", "Dashed: usual"])
  end

  DRAWINGS["risk/gaussian-cvar"] = lambda do |d|
    d.loss_curve(:normal, -2.37, -2.99, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Height at the edge: 0.103", "Height: 0.103"], :g], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/cornish-fisher-cvar"] = lambda do |d|
    d.loss_curve(:skewed, -2.54, -3.62, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Average of the tail: 2.48 deviations", "Tail: 2.48"], :o])
  end

  DRAWINGS["risk/student-t-cvar"] = lambda do |d|
    d.loss_curve(:student, -2.46, -3.74, "CVaR", [["Location: 0.1%", "Location: 0.1%"], :a], [["Scale: 1.2%", "Scale: 1.2%"], :v], [["Degrees of freedom: 4", "Degrees: 4"], :g], [["Place of the limit: 2.13", "Limit: 2.13"], :e], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/laplace-cvar"] = lambda do |d|
    d.loss_curve(:laplace, -2.34, -3.4, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Scale: 1.06%", "Scale: 1.06%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/logistic-cvar"] = lambda do |d|
    d.loss_curve(:logistic, -2.34, -3.18, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Scale: 0.827%", "Scale: 0.827%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/garch-cvar"] = lambda do |d|
    d.loss_curve(:wild, -3.42, -4.28, "CVaR", [["Average: 0.05%", "Average: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Average of the tail: -2.06 deviations", "Tail: -2.06"], :o], :dashed => ["Dashed: a usual day", "Dashed: usual"])
  end

  DRAWINGS["risk/entropic-value-at-risk-evar"] = lambda do |d|
    d.loss_curve(:normal, -2.37, -3.57, "EVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/evt-var"] = lambda do |d|
    d.tail_curve([["Threshold: 2%", "Threshold: 2%"], :a], [["Scale: 0.8%", "Scale: 0.8%"], :o], [["Shape: 0.2", "Shape: 0.2"], :v], [["Share beyond it: 0.05", "Beyond it: 0.05"], :g], [["Share for the VaR: 0.01", "For the VaR: 0.01"], :y])
  end

  DRAWINGS["risk/evt-cvar"] = lambda do |d|
    d.tail_curve([["VaR: 3.52%", "VaR: 3.52%"], :a], [["Scale: 0.8%", "Scale: 0.8%"], :o], [["Shape: 0.2", "Shape: 0.2"], :v], [["Threshold: 2%", "Threshold: 2%"], :g], :average => 4.9)
  end

  DRAWINGS["risk/gaussian-marginal-value-at-risk"] = lambda do |d|
    d.given(d.signed(["Risk that an extra euro in each stock adds (%)", "Risk of an extra euro (%)"], [-1.13, -2.42, -1.92], [:n, :o, :n], :labels => [d.s("Stock A: covariance 0.86", "A: 0.86"), d.s("Stock B: covariance 1.8", "B: 1.8"), d.s("Stock C: covariance 1.44", "C: 1.44")], :levels => [[-1.92, :n, nil]]), [["Average: 0.05%", "Average: 0.05%"], :a], [["Worst 5%: -1.645", "Worst 5%: -1.645"], :v], [["Covariance: 1.8", "Covariance: 1.8"], :o], [["Volatility of the portfolio: 1.2%", "Portfolio: 1.2%"], :g])
  end

  DRAWINGS["risk/hill-estimator"] = lambda do |d|
    d.given(d.signed(["Log distance of the six largest losses to the seventh", "Log distance to the 7th loss"], [1.6, 0.7, 0.4, 0.2, 0.1, 0.0], :n, :labels => %w[1 2 3 4 5 6], :levels => [[0.5, :a, nil]]), [["Average distance, the Hill shape: 0.5", "Hill shape: 0.5"], :a])
  end

  DRAWINGS["risk/parkinson-volatility"] = lambda do |d|
    d.two_days({ :low => :o, :high => :a })
  end

  DRAWINGS["risk/garman-klass-volatility"] = lambda do |d|
    d.two_days({ :open => :g, :low => :o, :high => :a, :close => :v })
  end

  DRAWINGS["risk/rogers-satchell-volatility"] = lambda do |d|
    d.two_days({ :open => :g, :low => :o, :high => :a, :close => :v })
  end

  DRAWINGS["risk/garman-klass-yang-zhang-volatility"] = lambda do |d|
    d.two_days({ :last => :y, :open => :g, :low => :o, :high => :a, :close => :v })
  end

  DRAWINGS["risk/yang-zhang-volatility"] = lambda do |d|
    d.two_days({}, [["Overnight: 0.50", "Overnight: 0.50"], :a], [["Open to close: 1.2", "Open to close: 1.2"], :o], [["Range: 1.0", "Range: 1.0"], :g], [["Weight k: 0.14", "Weight k: 0.14"], :v], :spans => [[-0.8, 98, 99, :a], [10.4, 98, 103, :o], [7, 95, 105, :g]])
  end

  DRAWINGS["risk/garch-volatility-model"] = lambda do |d|
    d.next_variance("1.47", [0.05, :g, ["Constant", "Constant"]], [0.32, :o, ["Squared shock", "Shock"]], [1.1, :a, ["Yesterday's variance", "Yesterday"], "1.10"])
  end

  DRAWINGS["risk/glosten-jagannathan-runkle-garch"] = lambda do |d|
    d.next_variance("1.87", [0.05, :g, ["Constant", "Constant"]], [0.32, :o, ["Squared shock", "Shock"]], [0.4, :v, ["Extra after a fall", "Fall"], "0.40"], [1.1, :a, ["Yesterday's variance", "Yesterday"], "1.10"])
  end

  DRAWINGS["risk/exponential-garch"] = lambda do |d|
    d.next_variance("0.56", [0.01, :g, ["Constant", "Constant"]], [0.18, :o, ["Size of the shock", "Size"]], [0.16, :v, ["Sign of the shock", "Sign"]], [0.21, :a, ["Yesterday's variance", "Yesterday"]])
  end

  DRAWINGS["risk/integrated-garch"] = lambda do |d|
    d.next_variance("1.52", [0.05, :g, ["Constant", "Constant"]], [0.32, :o, ["Squared shock", "Shock"]], [1.15, :a, ["Yesterday's variance", "Yesterday"]])
  end

  DRAWINGS["risk/asymmetric-power-arch"] = lambda do |d|
    d.next_variance("1.43", [0.05, :g, ["Constant", "Constant"]], [0.23, :o, ["The shock", "Shock"]], [0.11, :v, ["Extra after a fall", "Fall"]], [1.04, :a, ["Yesterday's volatility", "Yesterday"]])
  end

  DRAWINGS["risk/threshold-garch"] = lambda do |d|
    d.next_variance("1.24", [0.05, :g, ["Constant", "Constant"]], [0.16, :o, ["The shock", "Shock"]], [0.048, :v, ["Extra after a fall", "Fall"], "0.05"], [0.984, :a, ["Yesterday's volatility", "Yesterday"], "0.98"])
  end

  DRAWINGS["risk/nonlinear-garch"] = lambda do |d|
    d.next_variance("1.32", [0.05, :g, ["Constant", "Constant"]], [0.23, :o, ["The shock", "Shock"]], [1.04, :a, ["Yesterday's volatility", "Yesterday"]])
  end

  DRAWINGS["risk/absolute-value-garch"] = lambda do |d|
    d.next_variance("1.32", [0.05, :g, ["Constant", "Constant"]], [0.179, :o, ["The shock", "Shock"], "0.18"], [0.0447, :e, ["The shift", "Shift"], "0.04"], [0.0671, :v, ["Extra after a fall", "Fall"], "0.07"], [0.984, :a, ["Yesterday's volatility", "Yester."], "0.98"])
  end

  DRAWINGS["risk/nonlinear-asymmetric-garch"] = lambda do |d|
    d.next_variance("1.78", [0.05, :g, ["Constant", "Constant"]], [0.4, :o, ["Squared shock", "Shock"], "0.40"], [0.225, :v, ["The shift", "Shift"], "0.23"], [1.1, :a, ["Yesterday's variance", "Yesterday"], "1.10"])
  end

  DRAWINGS["risk/component-garch"] = lambda do |d|
    d.next_variance("1.46", [1.2, :v, ["The slow part", "Slow part"], "1.20"], [0.224, :o, ["Shock above it", "Shock"], "0.22"], [0.04, :a, ["Yesterday above it", "Yesterday"]])
  end

  DRAWINGS["risk/fractionally-integrated-garch"] = lambda do |d|
    d.next_variance("1.71", [0.167, :a, ["Constant", "Constant"], "0.17"], [0.8, :g, ["Yesterday's squared return", "Yesterday"], "0.80"], [0.74, :g, ["All days before it", "Before"]], :notes => [[["Omega: 0.1", "Omega: 0.1"], :a], [["Beta: 0.4", "Beta: 0.4"], :o], [["Weights: 0.20 and 0.74", "Weights: 0.20, 0.74"], :v], [["Squared returns: 4 and 1", "Squared: 4 and 1"], :g]])
  end

  DRAWINGS["risk/realized-garch"] = lambda do |d|
    d.next_variance("1.06", [0.1, :a, ["Constant", "Constant"]], [0.4, :v, ["Yesterday's variance", "Yesterday"]], [0.556, :y, ["Measured variance", "Measured"], "0.56"], :notes => [[["Beta: 0.5", "Beta: 0.5"], :o], [["Log of yesterday: 0.8", "Yesterday: 0.8"], :v], [["Gamma: 0.4", "Gamma: 0.4"], :g], [["Log of the measured one: 1.39", "Measured: 1.39"], :y]])
  end

  DRAWINGS["risk/zero-trading-days"] = lambda do |d|
    d.share(["Twenty trading days", "Twenty trading days"], [1, :a, ["6 days without a change", "6 without"], "", 6], [1, :n, ["14 days with a change", "14 with a change"], "", 14], :tone => :o)
  end

  DRAWINGS["risk/zero-volume-days"] = lambda do |d|
    d.share(["Twenty trading days", "Twenty trading days"], [1, :o, ["5 days without a trade", "5 without"], "", 5], [1, :n, ["15 days with trades", "15 with trades"], "", 15], :tone => :a)
  end

  DRAWINGS["risk/kernel-var"] = lambda do |d|
    d.smoothed(KERNEL, D20, -2.56, :a, "VaR", [["Twenty returns", "Twenty returns"], :g], [["Worst days: 10%", "Worst: 10%"], :o])
  end

  DRAWINGS["risk/kernel-cvar"] = lambda do |d|
    d.smoothed(KERNEL, D20, -3.64, :t, "CVaR", [["Average over the returns: -0.325%", "Returns: -0.325%"], :g], [["Average height: 0.0494", "Height: 0.0494"], :m], [["Worst days: 10%", "Worst: 10%"], :o])
  end
end
