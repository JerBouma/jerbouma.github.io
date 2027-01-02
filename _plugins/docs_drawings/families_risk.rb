# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # a forecast built from parts, each added to the one before, with the result as its own column: parts are [value, tone, name, text]
    def build_up(result, *parts)
      list = parts.map { |v, tone, name, text| [v, tone, name, false, text] }
      flow(*list, [result[0], result[1], result[2], true, result[3]])
    end

    # columns above and below zero, as signed, but each level is named on the side that is free: levels are [value, tone, label, at, side]
    # with side :above or :below, and a label of two lines is split by |
    def day_columns(values, tones, labels: nil, levels: [], xname: nil, unit: "", high: s(176, 156), size: s(15, 11), pad: 0)
      tones = [tones] * values.size if tones.is_a?(Symbol)
      lo, hi = [0, *values.compact, *levels.map(&:first)].minmax
      axis, every = column_axis(values, [lo, hi], unit, size, :pad => pad.positive?)
      from = axis ? axis[:room] : 0
      room = 20
      top = 4 + (hi.positive? || values.compact.any?(&:zero?) ? room : 6)
      top = axis[:lines].size * (@size + 4) + s(18, 16) if axis
      u = high / (hi - lo).to_f
      y = ->(v) { top + (hi - v) * u }
      slot = (w - from - pad) / values.size.to_f
      bottom = y.(lo) + (lo.negative? && !axis ? room : 0)
      axis_of(axis, from, top, y.(lo), y) if axis
      values.each_with_index do |v, i|
        next if v.nil?
        x, h = from + i * slot + slot * 0.1, v.abs * u
        bar(x, v.positive? ? y.(v) : y.(0), slot * 0.8, h, TONES[tones[i]]) unless v.zero?
        label = "#{num(v)}#{unit}"
        at = v.negative? ? y.(v) + size + 2 : y.(v) - 6
        free = ->(spot) { levels.none? { |l| (spot - size * 0.35 - y.(l[0])).abs < size * 0.35 + 4 } }
        fits = h > size + 12 && width_of(label, size) * 1.06 + 4 < slot * 0.8
        inside = !free.(at) && fits
        at = (0..40).map { |k| at + (v.negative? ? k : -k) }.find(&free) || at unless inside
        at = v.negative? ? y.(v) - 7 : y.(v) + size + 5 if inside
        t((x + slot * 0.4).clamp(width_of(label, size) * 0.53, w - width_of(label, size) * 0.53), at, label, inside ? "t" : ink(tones[i]), :mid, :size => size) if !v.zero? && every
        l = labels && labels[i] or next
        t(from + (i + 0.5) * slot, bottom + 18, l, ink(tones[i]), :mid, :bold => labels.size < 8)
      end
      line(from, y.(0), w, y.(0), "l")
      levels.each do |v, tone, l, at, side|
        line(from, y.(v), w, y.(v), "s-#{STROKES[tone.to_sym] || tone} dash")
        next unless l
        txt = l.is_a?(Array) ? s(*l) : l
        n = txt.split("|").size
        base = side == :above ? y.(v) - 6 - (n - 1) * (size + 4) : y.(v) + size + 4
        if pad.positive? then t(w - pad + 6, base, txt, ink(tone), :start, :size => size)
        else t(at == :end ? w : from + (axis ? clear[0] : 0), base, txt, ink(tone), at == :end ? :end : :start, :size => size)
        end
      end
      lines = labels ? labels.compact.map { |l| l.to_s.count("|") }.max.to_i : 0
      named(bottom + (labels ? 26 + lines * (size + 8) : 6), xname, labels)
    end
  end

  DRAWINGS["risk/value-at-risk-var"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 50, [[-1.73, ["Value at Risk: -1.73%", "VaR: -1.73%"]]], [["Other days, 950 in total", "Other days"], :a, :bar], [["The worst 5% of days", "The worst 5% of days"], :o, :bar])
  end

  DRAWINGS["risk/conditional-value-at-risk-cvar"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 50, [[-2.48, ["Average of the worst: -2.48%", "Average: -2.48%"]]], [["The worst 5% of days", "The worst 5% of days"], :o, :bar], [["50 days in that tail", "50 days in that tail"], :v], [["Any other day", "Any other day"], :m, :bar], rest: :n)
  end

  DRAWINGS["risk/historic-entropic-value-at-risk"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 50, [[-3.39, ["Entropic Value at Risk: -3.39%", "EVaR: -3.39%"]]], [["The worst 5% of days", "The worst 5% of days"], :o, :bar], [["Any other day", "Any other day"], :m, :bar], [["Risk aversion z: 0.68", "z: 0.68"], :a], [["Average of the exponentials: 7.35", "Average exponential: 7.35"], :v], rest: :n)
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
    d.loss_curve(:wild, -3.42, -3.42, "VaR", [["Mean: 0.05%", "Mean: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Worst 5%: -1.65 deviations", "Worst 5%: -1.65"], :o], :dashed => ["Dashed: a usual day", "Dashed: usual"])
  end

  DRAWINGS["risk/gaussian-cvar"] = lambda do |d|
    d.loss_curve(:normal, -2.37, -2.99, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Density at the edge: 0.103", "Density: 0.103"], :g], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/cornish-fisher-cvar"] = lambda do |d|
    d.loss_curve(:skewed, -2.54, -3.62, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Average of the tail: 2.48 deviations", "Tail: 2.48"], :o])
  end

  DRAWINGS["risk/student-t-cvar"] = lambda do |d|
    d.loss_curve(:student, -2.46, -3.74, "CVaR", [["Location: 0.1%", "Location: 0.1%"], :a], [["Scale: 1.2%", "Scale: 1.2%"], :v], [["Degrees of freedom: 4", "Degrees: 4"], :g], [["Quantile at the limit: 2.13", "Quantile: 2.13"], :e], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/laplace-cvar"] = lambda do |d|
    d.loss_curve(:laplace, -2.34, -3.4, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Scale: 1.06%", "Scale: 1.06%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/logistic-cvar"] = lambda do |d|
    d.loss_curve(:logistic, -2.34, -3.18, "CVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Scale: 0.827%", "Scale: 0.827%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/garch-cvar"] = lambda do |d|
    d.loss_curve(:wild, -3.42, -4.28, "CVaR", [["Mean: 0.05%", "Mean: 0.05%"], :a], [["Volatility tomorrow: 2.1%", "Volatility: 2.1%"], :v], [["Average of the tail: -2.06 deviations", "Tail: -2.06"], :o], :dashed => ["Dashed: a usual day", "Dashed: usual"])
  end

  DRAWINGS["risk/entropic-value-at-risk-evar"] = lambda do |d|
    d.loss_curve(:normal, -2.37, -3.57, "EVaR", [["Mean: 0.1%", "Mean: 0.1%"], :a], [["Standard deviation: 1.5%", "Deviation: 1.5%"], :v], [["Worst days: 5%", "Worst: 5%"], :o])
  end

  DRAWINGS["risk/hill-estimator"] = lambda do |d|
    d.given(d.plot(["Shape", "Shape"], [0.6, 6.4], [0, 1.08], [[:line, [[1, 0.9], [2, 0.75], [3, 0.7], [4, 0.625], [5, 0.6], [6, 0.5]], :m], [:dots, [[1, 0.9], [2, 0.75], [3, 0.7], [4, 0.625], [5, 0.6]], :m], [:line, [[6, 0], [6, 0.5]], :a, true], [:dot, 6, 0.5, :a, ["Six losses: 0.5", "Six losses: 0.5"], :downleft]], :ticks => (1..6).map { |i| [i, i.to_s] }, :xname => ["Number of largest losses used", "Largest losses used"]), [["Hill shape for each number of losses", "Hill shape per number of losses"], :m, :line])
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
    d.given(d.two_days({}, [["Overnight: 0.50", "Overnight: 0.50"], :a], [["Open to close: 1.2", "Open to close: 1.2"], :o], [["Range: 1.0", "Range: 1.0"], :g], [["Weight k of the open-to-close variance: 0.14", "Weight k of the open-to-close variance: 0.14"], :v], :spans => [[-0.8, 98, 99, :a], [10.4, 98, 103, :o], [7, 95, 105, :g]]), ["0.50 + 0.14 x 1.2 + 0.86 x 1.0 = 1.53", :m])
  end

  DRAWINGS["risk/garch-volatility-model"] = lambda do |d|
    d.news(->(e) { 1.15 + 0.08 * e * e }, "1.47", 2.2, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.1, :a, ["Yesterday's variance: 1.10", "Yesterday: 1.10"]], [0.32, :o, ["Squared shock: 0.32", "Squared shock: 0.32"]]])
  end

  DRAWINGS["risk/glosten-jagannathan-runkle-garch"] = lambda do |d|
    d.news(->(e) { 1.15 + (0.08 + (e.negative? ? 0.1 : 0)) * e * e }, "1.87", 3.0, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.1, :a, ["Part from yesterday's variance: 1.10", "Variance: 1.10"]], [0.32, :o, ["Part from the squared shock: 0.32", "Shock: 0.32"]], [0.4, :v, ["Part from the extra after a fall: 0.40", "Extra: 0.40"]]], rise: "1.47")
  end

  DRAWINGS["risk/exponential-garch"] = lambda do |d|
    d.news(->(z) { 0.224 + 0.15 * (z.abs - 0.798) - 0.08 * z }, "0.56", 0.95, [[0.01, :g, ["Constant: 0.01", "Constant: 0.01"]], [0.214, :a, ["Part from yesterday's variance: 0.21", "Variance: 0.21"]], [0.18, :o, ["Part from the size of the shock: 0.18", "Size: 0.18"]], [0.16, :v, ["Part from the sign of the shock: 0.16", "Sign: 0.16"]]], rise: "0.24", unit: ["Yesterday's return, in standard deviations", "Yesterday's return, in deviations"], sign: "")
  end

  DRAWINGS["risk/integrated-garch"] = lambda do |d|
    d.news(->(e) { 1.2 + 0.08 * e * e }, "1.52", 2.2, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.15, :a, ["Part from yesterday's variance: 1.15", "Variance: 1.15"]], [0.32, :o, ["Part from the squared shock: 0.32", "Shock: 0.32"]]])
  end

  DRAWINGS["risk/asymmetric-power-arch"] = lambda do |d|
    d.news(->(e) { 1.09 + 0.08 * (e.abs - 0.3 * e)**1.5 }, "1.43", 2.1, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.04, :a, ["Part from yesterday's volatility: 1.04", "Volatility: 1.04"]], [0.226, :o, ["Part from the shock: 0.23", "Shock: 0.23"]], [0.109, :v, ["Part from the extra after a fall: 0.11", "Extra: 0.11"]]], rise: "1.22")
  end

  DRAWINGS["risk/threshold-garch"] = lambda do |d|
    d.news(->(e) { 1.034 + 0.08 * (e.abs - 0.3 * e) }, "1.24", 1.8, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [0.984, :a, ["Part from yesterday's volatility: 0.98", "Volatility: 0.98"]], [0.16, :o, ["Part from the shock: 0.16", "Shock: 0.16"]], [0.048, :v, ["Part from the extra after a fall: 0.05", "Extra: 0.05"]]], rise: "1.15")
  end

  DRAWINGS["risk/nonlinear-garch"] = lambda do |d|
    d.news(->(e) { 1.09 + 0.08 * e.abs**1.5 }, "1.32", 2.0, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.04, :a, ["Part from yesterday's volatility: 1.04", "Volatility: 1.04"]], [0.226, :o, ["Part from the shock: 0.23", "Shock: 0.23"]]])
  end

  DRAWINGS["risk/nonlinear-asymmetric-garch"] = lambda do |d|
    d.news(->(z) { 1.15 + 0.1 * (z - 0.5)**2 }, "1.78", 2.6, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [1.1, :a, ["Part from yesterday's variance: 1.10", "Variance: 1.10"]], [0.4, :o, ["Part from the squared shock: 0.40", "Shock: 0.40"]], [0.225, :v, ["Part from the shift: 0.23", "Shift: 0.23"]]], rise: "1.38", unit: ["Yesterday's return, in standard deviations", "Yesterday's return, in deviations"], sign: "")
  end

  DRAWINGS["risk/component-garch"] = lambda do |d|
    d.news(->(e) { 1.24 + 0.08 * (e * e - 1.2) }, "1.46", 2.2, [[1.2, :v, ["Long-run component: 1.20", "Long-run component: 1.20"]], [0.04, :a, ["Part from yesterday's variance: 0.04", "Part from yesterday's variance: 0.04"]], [0.224, :o, ["Part from the shock: 0.22", "Part from the shock: 0.22"]]])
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
    d.smoothed(KERNEL, D20, -3.64, :t, "CVaR", [["The twenty returns, and their average -0.325%", "Returns, average -0.325%"], :g], [["Average of the densities: 0.0494", "Average of the densities: 0.0494"], :m], [["Worst days: 10%", "Worst: 10%"], :o])
  end

  DRAWINGS["risk/abdi-ranaldo-spread"] = lambda do |d|
    d.given(d.plot(nil, [-0.6, 1.6], [4.58, 4.63], [[:bar,0,4.594,4.626,:n,0.16],[:bar,1,4.601,4.629,:n,0.16],[:line,[[-0.2,4.61],[0.2,4.61]],:o],[:line,[[0.8,4.615],[1.2,4.615]],:v],[:dot,0,4.62,:a]], ticks: [[0,"Day 1"],[1,"Day 2"]]), [["Close of day 1: 4.620", "Close: 4.620"], :a, :dot], [["Midpoint of day 1: 4.610", "Midpoint 1: 4.610"], :o, :line], [["Midpoint of day 2: 4.615", "Midpoint 2: 4.615"], :v, :line], [["The range from low to high", "Low to high"], :n, :bar])
  end

  DRAWINGS["risk/absolute-value-garch"] = lambda do |d|
    d.news(->(z) { 1.034 + 0.0894 * ((z - 0.5).abs - 0.3 * (z - 0.5)) }, "1.32", 1.9, [[0.05, :g, ["Constant: 0.05", "Constant: 0.05"]], [0.984, :a, ["Part from yesterday's volatility: 0.98", "Volatility: 0.98"]], [0.179, :o, ["Part from the shock: 0.18", "Shock: 0.18"]], [0.045, :e, ["Part from the shift: 0.04", "Shift: 0.04"]], [0.067, :v, ["Part from the extra after a fall: 0.07", "Extra: 0.07"]]], rise: "1.13", unit: ["Yesterday's return, in standard deviations", "Yesterday's return, in deviations"], sign: "")
  end

  DRAWINGS["risk/absorption-ratio"] = lambda do |d|
    h = d.share(["Variance by principal component", "Variance by principal component"], [3.2, :a, ["First component: 3.2", "First component: 3.2"], "3.2"], [1.8, :n, ["Other four components: 1.8", "Other four components: 1.8"], "1.8"])
    d.panel(h + 14) { d.share(["Each of the five stocks, with variance 1", "Five stocks, 1 each"], [1, :o, ["Stock A", "A"], "1"], [1, :o, ["Stock B", "B"], "1"], [1, :o, ["Stock C", "C"], "1"], [1, :o, ["Stock D", "D"], "1"], [1, :o, ["Stock E", "E"], "1"]) }
  end

  DRAWINGS["risk/amihud-illiquidity"] = lambda do |d|
    d.t(0, 14, ["The move of the day: 1.2%", "Move: 1.2%"], "a-t", :start)
    d.bar(0, 22, d.w, d.s(46, 40), DocsIllustrations::Pen::TONES[:a], "1.2%")
    d.t(0, 22 + d.s(46, 40) + 26, ["Dollars traded: 50 million, the same as 50 blocks of 1 million", "50 million dollars"], "t", :start)
    d.bar(0, 22 + d.s(46, 40) + 36, d.w, d.s(46, 40), DocsIllustrations::Pen::TONES[:n], "50 million")
    y3 = 22 + 2 * (d.s(46, 40) + 36) + 26
    d.t(0, y3, ["Move per million dollars: 1.2 divided by 50 is 0.024%", "Per million: 0.024%"], "g-t", :start)
    d.bar(0, y3 + 10, d.w / 50.0, d.s(46, 40), DocsIllustrations::Pen::TONES[:g])
    d.given(y3 + 10 + d.s(46, 40) + 8, ["Share price: 50", :o], ["Shares traded: 1 million", :v])
  end

  DRAWINGS["risk/amihud-lambda"] = lambda do |d|
    d.given(d.plot(nil, [0, 90], [0, 2.3], [[:line, [[0, 0], [90, 1.593]], :m, true], [:dots, E8.zip([50, 40, 60, 30, 80, 20, 45, 55]).map { |r, v| [v, r.abs] }, :a]], ticks: [[0, "0"], [40, "40"], [80, ["80 million", "80"]]], xname: ["Dollars traded (million)", "Dollars (million)"]), [["Each dot: one day, its return size and dollars traded", "Each dot: one day"], :a, :dot], [["Slope 0.018, the Amihud lambda", "Slope 0.018"], :m, :dash], ["Dollars traded: 50, 40, ... million", :o])
  end

  DRAWINGS["risk/amivest-liquidity-ratio"] = lambda do |d|
    d.given(d.signed(nil, [50.0, 80.0, 30.0, 40.0], :a, :labels => [d.s("Move of 1%", "1%"), d.s("Move of 2%", "2%"), d.s("Move of 0.5%", "0.5%"), d.s("Move of 1.5%", "1.5%")], :xname => ["Size of the move that day", "Size of move"]), [["Money traded, in millions", "Traded (million)"], :a, :bar], [["Moves added up: 5 points in all", "Moves: 5 points"], :o, nil], [["Traded in all: 200 million, 200 / 5 = 40", "Total: 200, 200 / 5 = 40"], :a, nil])
  end

  DRAWINGS["risk/best-fitting-copula"] = lambda do |d|
    d.given(d.series("Log likelihood, higher is better", [[42.5, :n, ["Gaussian", "Gaussian"]], [53, :a, ["Student-T", "Student-T"]], [46, :n, ["Clayton", "Clayton"]], [37, :n, ["Gumbel", "Gumbel"]]]), ["Best fit: the highest likelihood, 53", :a, :bar], ["Small charge for its 2 parameters: 4", :o], ["AIC: 4 - 2 x 53 = -102", :m])
  end

  DRAWINGS["risk/bid-ask-spread"] = lambda do |d|
    d.given(d.plot(nil, [-0.6, 4.6], [99.3, 103.9], [[:bar,0,99.9,101.5,:n,0.2],[:bar,1,100.4,101.9,:n,0.2],[:bar,2,100.5,102,:n,0.2],[:bar,3,100.6,102.4,:n,0.2],[:bar,4,101.8,103.3,:n,0.2],[:line,[[-0.22,100.7],[0.22,100.7]],:m],[:line,[[0.78,101.15],[1.22,101.15]],:m],[:line,[[1.78,101.25],[2.22,101.25]],:m],[:line,[[2.78,101.5],[3.22,101.5]],:m],[:line,[[3.78,102.55],[4.22,102.55]],:m],[:dot,-0.1,100.4,:o],[:dot,0.9,100.9,:o],[:dot,1.9,101.6,:o],[:dot,2.9,101,:o],[:dot,3.9,102.3,:o],[:dot,0.1,101,:v],[:dot,1.1,101.4,:v],[:dot,2.1,100.9,:v],[:dot,3.1,102,:v],[:dot,4.1,102.8,:v]], ticks: [[0,"Day 1"],[2,"Day 3"],[4,"Day 5"]]), [["Open", "Open"], :o, :dot], [["Close", "Close"], :v, :dot], [["The day's range, its middle a line", "Range"], :n, :bar], [["Squared spread 0.36, so the spread is 0.6%", "Squared 0.36: spread 0.6%"], :a, nil])
  end

  DRAWINGS["risk/acerbi-szekely-test"] = lambda do |d|
    d.given(d.day_columns([-3.0, -4.0, -2.5, -5.0, -3.5], [:a, :a, :a, :a, :a], labels: [d.s("Day 8", "8"), d.s("Day 27", "27"), d.s("Day 45", "45"), d.s("Day 46", "46"), d.s("Day 81", "81")], levels: [[-3, :o, ["Expected average|-3%", "Expected|-3%"], :end, :below]], pad: d.s(150, 64), unit: "%", xname: ["Day of the breach", "Day"]), [["Loss on a day below the VaR (%)", "Loss on a day (%)"], :a, :bar], [["The average loss the model expects", "Expected loss"], :o, :dash], [["Breach, counted 1 each", "Breach: 1 each"], :g, nil], [["Days: 100", "Days: 100"], :v, nil], [["Expected share of breaches: 0.05", "Share: 0.05"], :y, nil])
  end

  DRAWINGS["risk/bekker-parkinson-volatility"] = lambda do |d|
    d.given(d.day_columns([0.9, 1.4, 1.1, 0.0, 1.8, 2.0], [:n, :n, :n, :n, :n, :n], labels: [d.s("Days 1, 2", "1, 2"), "2, 3", "3, 4", "4, 5", "5, 6", "6, 7"], levels: [[1.2, :a, ["Average: 1.2%", "Average|1.2%"], :start, :above]], xname: ["Pair of days", "Pair"]), [["Volatility from one pair of days (%)", "One pair (%)"], :n, :bar], [["Their average, 1.2%", "Average 1.2%"], :a, :dash], [["Average times the root of 252 days: 19%", "Times root 252: 19%"], :o, nil], ["Days 4 and 5: 0, counted in the average", :m])
  end

  DRAWINGS["risk/average-drawdown"] = lambda do |d|
    d.given(d.day_columns(FALLS, [:o] * 20, levels: [[-5.0, :v, ["Average: -5.0%", "Average|-5.0%"], :end, :below]], xname: ["Day, in time order", "Day"]), [["Fall below the high that day (%); 0 at a new high", "Fall that day (%)"], :o, :bar], [["The average of the 14 falls, -5.0%", "Average -5.0%"], :v, :dash])
  end

  DRAWINGS["risk/conditional-drawdown-at-risk-cdar"] = lambda do |d|
    d.given(d.day_columns(FALLS, FALLS.map { |v| v <= -8.9 ? :o : :n }, levels: [[-9.75, :v, ["Average of the 2 deepest: -9.75%", "Average|-9.75%"], :start, :below]], xname: ["Day, in time order", "Day"]), [["The 2 deepest falls, -10.6 and -8.9", "The 2 deepest"], :o, :bar], [["Their average, -9.75%", "Average -9.75%"], :v, :dash])
  end

  DRAWINGS["risk/correlation-dimension"] = lambda do |d|
    d.loglog([[0, 0], [0.693, 1.386], [1.386, 2.773]], [[0, ["Distance 1", "Distance 1"]], [0.693, "2"], [1.386, "4"]], ["Difference in log distance: 1.39", "Difference in log distance: 1.39"], ["Difference in log pairs: 2.77", "Difference in log pairs: 2.77"], [["Pairs of moments within each distance: 1, 4 and 16", "Pairs within it: 1, 4 and 16"], :m, :dot], xname: ["Maximum distance, both scales in logs", "Maximum distance, both scales in logs"])
  end

  DRAWINGS["risk/detrended-fluctuation-analysis"] = lambda do |d|
    d.given(d.plot(nil, [0.5, 4.5], [8.5, 16.5], [[:line, [[1, 10.4], [4, 14.6]], :o], [:dots, [[1, 10], [2, 13], [3, 12], [4, 15]], :a]], ticks: [[1, "Day 1"], [2, "Day 2"], [3, "Day 3"], [4, "Day 4"]], xname: ["Day in the window", "Day"]), [["Cumulative returns: 10, 13, 12 and 15", "Cumulative returns: 10, 13, 12 and 15"], :a, :dot], [["The fitted line, 10.4 to 14.6", "Fitted line"], :o, :line])
  end

  DRAWINGS["risk/drawdown-at-risk-dar"] = lambda do |d|
    d.given(d.day_columns(FALLS.sort, [:a] * 20, levels: [[-9.07, :o, ["10% of days|fall deeper: -9.1%", "10%: -9.1%"], :end, :above]], pad: d.s(200, 64), xname: ["Day, deepest first", "Day"]), [["Each bar: one day's fall below its high (%)", "Each bar: one day's fall"], :a, :bar], [["The 10% level, -9.1%", "10% level"], :o, :dash])
  end

  DRAWINGS["risk/eckmann-lyapunov-exponent"] = lambda do |d|
    d.given(d.day_columns([0.4, 0.2, -0.1, 0.3, 0.5, -0.2, 0.1, 0.4], [:n] * 8, labels: [d.s("Step 1", "1"), "2", "3", "4", "5", "6", "7", "8"], levels: [[0.2, :a, ["Average: 0.2", "Average|0.2"], :end, :above]], pad: d.s(108, 64), xname: ["Step, one step is 2 days", "Step"]), [["The growth at each step, as a logarithm", "Growth at each step"], :n, :bar], [["The average growth, 0.2", "Average 0.2"], :a, :dash], [["Growth a day, as a step is 2 days: 0.1", "Growth a day: 0.1"], :o, nil])
  end

  DRAWINGS["risk/entropic-drawdown-at-risk-edar"] = lambda do |d|
    d.given(d.ruler(nil, -11.4, -8.4, [[-10.6, :o, ["Deepest fall: -10.6", "Deepest: -10.6"]], [-10.17, :a, ["Entropic measure: -10.2", "Entropic: -10.2"], :down], [-9.07, :v, ["10% level: -9.1", "10%: -9.1"]]], spans: [[-10.17, -9.07, :n, nil]]), [["Grey band: between the entropic measure and the 10% level", "Grey: between the two"], :n, :bar], [["Entropic measure: -10.2, at z = 0.9", "Entropic measure: -10.2, at z = 0.9"], :a, :line], [["The deepest fall of the 20 days", "Deepest fall"], :o, :line])
  end

  DRAWINGS["risk/entropic-risk-measure-erm"] = lambda do |d|
    d.given(d.day_columns(D20.map { |r| Math.exp(-r).round(1) }, [:o] * 20, xname: ["Return, worst to best", "Return"]), [["Bars: weight of each return, e to the power of minus the return", "Bars: weight of each return"], :o, :bar], [["Risk aversion z: 1", "z: 1"], :a, nil], [["Average weight: 4.95, of which most from one day", "Average weight: 4.95"], :o, nil], [["Worst 10% of days: 0.10", "Worst 10%: 0.10"], :v, nil], ["Risk: the log of 4.95 / 0.10 is 3.90", :m])
  end

  DRAWINGS["risk/ewma-volatility"] = lambda do |d|
    weights = (0..24).map { |i| 6 * 0.94**i }
    d.given(d.plot(["Weight", "Weight"], [0.2, 25.8], [0, 7.2], weights.each_with_index.map { |v, i| [:bar, i + 1, v, 0, i.zero? ? :v : :p, 0.38] } + [[:text, 0.6, 6.4, ["Yesterday: 6%", "Yesterday: 6%"], :v, :start], [:text, 25.4, 3.7, ["All days before: 94%", "All days before: 94%"], :o, :end]], :ticks => [[1, "1"], [10, "10"], [20, "20"]], :xname => ["Days ago", "Days ago"]), [["Decay factor: 0.94 a day", "Decay factor: 0.94 a day"], :a], [["Squared return of yesterday: 9", "Squared return: 9"], :v, :bar], [["Variance of the days before: 1.25", "Variance before: 1.25"], :o, :bar])
  end

  DRAWINGS["risk/evt-cvar"] = lambda do |d|
    f = ->(x) { 0.05 * (1 + 0.25 * (x - 2))**-5 }
    d.given(d.plot(nil, [2.0, 8.0], [0.0, 0.056], [[:line, f, :n], [:under, f, 3.52, 8.0, :a], [:line, [[2.0, 0], [2.0, 0.056]], :g, true], [:line, [[3.52, 0], [3.52, 0.056]], :a, true], [:text, 2.06, 0.054, ["Threshold 2%", "2%"], :g, :start], [:text, 3.58, 0.047, ["VaR 3.52%", "3.52%"], :a, :start], [:dot, 3.52, 0.01, :a, ["1% lose more", "1%"], :upright]], ticks: [[4, "4%"], [6, "6%"], [8, "8%"]], xname: ["Loss on a day (%)", "Loss (%)"]), [["Share of days that lose more than this", "Share of days beyond"], :n, :line], [["The tail beyond the VaR, its average 4.9%", "Tail, average 4.9%"], :a, :bar], [["Scale of the fitted tail: 0.8%", "Scale: 0.8%"], :o, nil], ["Shape of the tail: 0.2", :v])
  end

  DRAWINGS["risk/evt-var"] = lambda do |d|
    f = ->(x) { 0.05 * (1 + 0.25 * (x - 2))**-5 }
    d.given(d.plot(nil, [2.0, 8.0], [0.0, 0.056], [[:line, f, :n], [:line, [[2.0, 0], [2.0, 0.056]], :a, true], [:line, [[3.52, 0], [3.52, 0.056]], :y, true], [:text, 2.06, 0.008, ["Threshold 2%", "2%"], :a, :start], [:dot, 2.0, 0.05, :g, ["5% lose more", "5%"], :right], [:text, 3.58, 0.047, ["VaR 3.52%", "3.52%"], :y, :start], [:dot, 3.52, 0.01, :y, ["1% lose more", "1%"], :upright]], ticks: [[4, "4%"], [6, "6%"], [8, "8%"]], xname: ["Loss on a day (%)", "Loss (%)"]), [["Share of days that lose more than this", "Share of days beyond"], :n, :line], [["5% of days lose more than 2%", "5% beyond 2%"], :g, nil], [["1% of days, the VaR at 3.52%", "1%, VaR 3.52%"], :y, nil], [["Scale of the fitted tail: 0.8%", "Scale: 0.8%"], :o, nil], ["Shape of the tail: 0.2", :v])
  end

  DRAWINGS["risk/expected-quadratic-shortfall-eqs"] = lambda do |d|
    d.given(d.day_columns([16.0, 9.0, 3.2, 2.3, 1.2, 0.6, 0.4, 0.1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [:o] + [:n] * 19, levels: [[9.0, :a, ["Level: 9, the second largest", "Level: 9"], :end, :above]], pad: d.s(214, 64), xname: ["Day, largest square first", "Day"]), [["The largest square, 16, 7 above the level", "16, 7 above"], :o, :bar], [["The other squared losses", "Other losses"], :n, :bar], [["The level, 9", "Level 9"], :a, :dash], ["Days in all: 20", :v], ["Worst 10% of them: 2 days", :g], ["Level 9, plus 7 shared by 2 days: 12.5", :m])
  end

  DRAWINGS["risk/expectile-var"] = lambda do |d|
    d.histogram(-25, [1, 1, 1, 0, 0, 0, 0, 0, 2, 3, 4, 3, 4, 3, 6, 10, 15, 18, 19, 39, 47, 44, 63, 82, 80, 78, 74, 76, 52, 71, 54, 43, 29, 20, 17, 13, 9, 8, 4, 3, 0, 3, 0, 0, 0, 0, 1], 100, [[-1.26, ["Expectile: -1.26%", "Expectile: -1.26%"], :g]], [["Days below it, average distance 0.072%", "Days below it, average distance 0.072%"], :o, :bar], [["Days above it, average distance 1.36%", "Days above it, average distance 1.36%"], :a, :bar], [["Alpha 0.05: weight 0.05 above, 0.95 below", "Weight 0.05 above, 0.95 below"], :g])
  end

  DRAWINGS["risk/factor-analysis"] = lambda do |d|
    d.given(d.plot(nil, [0.5, 6.5], [0.5, 6.5], [[:line, [[1, 1], [6, 6]], :m, true], [:dots, [[1, 2], [2, 1], [3, 3], [4, 5], [5, 4], [6, 6]], :a]], ticks: [[1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"], [6, "6"]], xname: ["Rank by score (1 is the lowest)", "Rank by score"]), [["One stock: its rank by score and by return", "One stock"], :a, :dot], [["Equal ranks", "Equal ranks"], :m, :dash], [["Spearman correlation of the ranks: 0.89", "Spearman: 0.89"], :o, nil])
  end

  DRAWINGS["risk/filtered-historical-cvar"] = lambda do |d|
    d.histogram(-17, [1, 0, 0, 3, 3, 4, 6, 10, 16, 20, 29, 36, 51, 62, 64, 76, 77, 82, 81, 79, 77, 61, 40, 28, 31, 21, 14, 7, 7, 1, 2, 2, 3, 3, 1, 1, 1], 50, [[-2.05, ["Average of the worst: -2.05", "Average: -2.05"], :o]], [["The worst 5% of days", "The worst 5% of days"], :o, :bar], [["Any other day", "Any other day"], :m, :bar], [["Volatility tomorrow: 2.1%", "Volatility tomorrow: 2.1%"], :v], [["Average return: 0.05%", "Average return: 0.05%"], :a], rest: :n, unit: "", xname: ["Return, in volatilities of its day", "Return, in volatilities"])
  end

  DRAWINGS["risk/filtered-historical-var"] = lambda do |d|
    d.histogram(-17, [1, 0, 0, 3, 3, 4, 6, 10, 16, 20, 29, 36, 51, 62, 64, 76, 77, 82, 81, 79, 77, 61, 40, 28, 31, 21, 14, 7, 7, 1, 2, 2, 3, 3, 1, 1, 1], 50, [[-1.62, ["5% cut-off: -1.62", "5%: -1.62"], :o]], [["The worst 5% of days", "The worst 5% of days"], :o, :bar], [["Any other day", "Any other day"], :m, :bar], [["Volatility tomorrow: 2.1%", "Volatility tomorrow: 2.1%"], :v], [["Average return: 0.05%", "Average return: 0.05%"], :a], rest: :n, unit: "", xname: ["Return, in volatilities of its day", "Return, in volatilities"])
  end

  DRAWINGS["risk/fractionally-integrated-garch"] = lambda do |d|
    d.given(d.build_up([1.71, :n, ["Tomorrow", "Tomorrow"], "1.71"], [0.167, :a, ["Constant", "Constant"], "0.17"], [0.8, :g, ["Yesterday", "Yesterday"], "0.80"], [0.74, :v, ["Days before", "Days before"], "0.74"]), ["Constant: 0.1, divided by 1 - 0.4", :a], ["Weight of yesterday's variance: 0.4", :o], ["Weights of the days: 0.20 and 0.74", :v], ["Squared moves: 4 yesterday, 1 before that", :g])
  end

  DRAWINGS["risk/gaussian-marginal-value-at-risk"] = lambda do |d|
    d.given(d.day_columns([-1.13, -2.42, -1.92], [:n, :o, :n], labels: [d.s("Stock A|covariance 0.86", "Stock A|0.86"), d.s("Stock B|covariance 1.8", "Stock B|1.8"), d.s("Stock C|covariance 1.44", "Stock C|1.44")], unit: "%"), [["Average: 0.05%", "Average: 0.05%"], :a], [["Worst 5%: -1.645", "Worst 5%: -1.645"], :v], [["Covariance: 1.8", "Covariance: 1.8"], :o], [["Volatility of the portfolio return: 1.2%", "Portfolio: 1.2%"], :g])
  end

  DRAWINGS["risk/central-moments"] = lambda do |d|
    d.leaning([-2.8, -1.4, -0.2, 0.4, 0.6, 1.0, 1.2, 1.2], 1.43, -1.31, [-5.2, 3.2], [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"]], [-3.1, 0.4, ["Long tail of losses", "Long tail|of losses"]], [["A daily return", "A daily return"], :a, :dot], [["Order 3: each distance from the average is cubed", "Order 3: distances cubed"], :v], [["8 returns", "8 returns"], :g])
  end

  DRAWINGS["risk/kurtosis"] = lambda do |d|
    d.tails(7.93, 1.45, ["Daily return", "Daily return"], [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"], [4, "4%"]], [[-6, "-6%"], [-5, "-5%"], [-4, "-4%"]], [["Returns with fat tails", "Returns with fat tails"], :a, :line], [["Normal curve, just as volatile", "Normal curve, just as volatile"], :m, :dash], [["More extreme days than normal", "More extreme days than normal"], :e, :bar], [["A daily return", "A daily return"], :a, :dot], [["20 returns", "20 returns"], :o], dots: [-4.0, 4.0] + [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0, 1.2].flat_map { |v| [v, -v] })
  end

  DRAWINGS["risk/l-moment-risk-measure"] = lambda do |d|
    d.given(d.day_columns([1.6, -0.3, 0.4], [:a] * 3, labels: [["Spread|scale", "Spread"], ["Skew|asymmetry", "Skew"], ["Tails|extreme returns", "Tails"]], pad: d.s(200, 64)), [["Each bar: one L-moment of the returns", "Each bar: one L-moment"], :a, :bar], [["Weights: 0.5 for spread, 0.3 for skew, 0.2 for tails", "Weights: 0.5, 0.3, 0.2"], :o, nil], ["Risk: 0.80 + 0.09 + 0.08 = 0.97", :m])
  end

  DRAWINGS["risk/l-moments"] = lambda do |d|
    d.given(d.day_columns([-3.0, -1.0, 0.0, 1.0, 4.0], [:a] * 5, labels: ["1", "2", "3", "4", "5"], xname: ["Return, from the lowest", "Rank"]), [["Each bar: one of the five returns (%)", "Each bar: one return (%)"], :a, :bar], [["Weights: -0.2, -0.1, 0, 0.1, 0.2 average them", "Weights: -0.2 to 0.2"], :o, nil])
  end

  DRAWINGS["risk/martin-liquidity-index"] = lambda do |d|
    d.given(d.day_columns([2.0, 1.0, 3.0], [:a] * 3, labels: [["Day 1|2 million", "Day 1"], ["Day 2|1 million", "Day 2"], ["Day 3|3 million", "Day 3"]]), [["Each bar: the squared move per million shares", "Each bar: squared move per million"], :a, :bar], ["Moves of the price: 2, -1 and 3 dollars", :a], ["Volumes: 2, 1 and 3 million shares", :o], [["Sum of the three bars: 6", "Sum: 6"], :a, nil])
  end

  DRAWINGS["risk/marginal-value-at-risk-mvar"] = lambda do |d|
    d.given(d.day_columns([-1.2, -2.6, -2.0], [:n, :a, :n], labels: [["Stock A|beta 0.6", "A|0.6"], ["Stock B|beta 1.3", "B|1.3"], ["Stock C|beta 1", "C|1"]], levels: [[-2.0, :o, ["Portfolio VaR: -2%", "Portfolio|-2%"], :end, :below]], pad: d.s(200, 64)), [["Stock B, beta 1.3, risk -2.6%", "Stock B, beta 1.3"], :a, :bar], [["Stocks A and C", "Stocks A and C"], :n, :bar], [["Beta: sensitivity to the portfolio return", "Beta"], :a, nil], [["The portfolio's VaR, -2%", "Portfolio VaR -2%"], :o, :dash], ["Stock B: 1.3 times -2% = -2.6%", :m])
  end

  DRAWINGS["risk/srisk"] = lambda do |d|
    d.given(d.day_columns([72.0, 55.2], [:m, :n], labels: [["Needed|8% of 900", "Needed"], ["Left after|the crisis", "Left"]]), ["Needed: 0.08 x 900 = 72", :m], ["Left: 0.92 x 60 = 55.2", :m], [["Shortfall: 72 minus 55.2 is 16.8", "Shortfall: 16.8"], :m, nil], ["Fall of the shares in a crisis: 40%", :v], ["Capital ratio: 0.08", :a], ["Liabilities: 900", :o], ["Value of the shares before: 100", :g])
  end
end
