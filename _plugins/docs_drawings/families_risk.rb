# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # the density of a curve with a mean, a standard deviation and a negative skewness (a mirrored gamma curve)
    def lopsided(mean, sd, skew)
      k = 4 / skew.to_f**2
      th = sd / Math.sqrt(k)
      ->(v) { g = mean + k * th - v; g <= 0 ? 0.0 : (g / th)**(k - 1) * Math.exp(-g / th) }
    end

    # a histogram of daily returns with a block for each day; the worst ones are in orange
    def day_blocks(values, tail, marks, *notes, rest: :b)
      piles = Hash.new(0)
      blocks = values.sort.each_with_index.map { |v, i| x = v.floor; n = piles[x]; piles[x] += 1; [:bar, x + 0.5, n + 0.95, n + 0.05, i < tail ? :o : rest, 0.47] }
      lines = marks.flat_map { |v, label| [[:line, [[v, 0], [v, 3.6]], :t, true], [:text, v, 3.8, label, :t, v < -3 ? :start : :end]] }
      given(plot(["Days", "Days"], [-4.6, 4.6], [0, 5.3], blocks + lines, :ticks => [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"], [4, "4%"]], :xname => ["Return of the day", "Return of the day"]), *notes)
    end

    # a grid of correlations: blue above zero, orange below, darker when stronger, with one cell outlined
    def heat(names, values, mark, high: s(46, 44))
      left = s(96, 74)
      wide = (w - left) / names.size.to_f
      names.each_with_index { |(name, tone), i| lab(left + (i + 0.5) * wide, 42, name, tone) }
      names.each_with_index do |(name, tone), r|
        y = 52 + r * high
        lab(0, y + high / 2.0 + 5, name, tone, :start)
        values[r].each_with_index do |v, c|
          @out << %(<rect class="#{v.negative? ? 'f-o' : 'f-a'}" style="fill-opacity:#{(0.08 + v.abs * 0.62).round(2)}" x="#{(left + c * wide + 1).round(1)}" y="#{y + 1}" width="#{(wide - 2).round(1)}" height="#{high - 2}" rx="3"/>)
          t(left + (c + 0.5) * wide, y + high / 2.0 + 5, v.to_s, "t", :mid)
        end
      end
      r, c = mark
      x, y = left + c * wide, 52 + r * high
      path("M#{(x + 1).round(1)} #{y + 1}h#{(wide - 2).round(1)}v#{high - 2}h-#{(wide - 2).round(1)}z", "p-t", :width => 2.5)
      52 + names.size * high + 6
    end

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
      room = 20
      top = 4 + (hi.positive? || values.compact.any?(&:zero?) ? room : 6)
      u = high / (hi - lo).to_f
      y = ->(v) { top + (hi - v) * u }
      slot = (w - pad) / values.size.to_f
      bottom = y.(lo) + (lo.negative? ? room : 0)
      values.each_with_index do |v, i|
        next if v.nil?
        x, h = i * slot + slot * 0.1, v.abs * u
        bar(x, v.positive? ? y.(v) : y.(0), slot * 0.8, h, TONES[tones[i]]) unless v.zero?
        label = "#{num(v)}#{unit}"
        at = v.negative? ? y.(v) + size + 1 : y.(v) - 5
        inside = h > size + 10 && levels.any? { |l| (at - size / 2 - y.(l[0])).abs < size * 0.8 }
        at = v.negative? ? y.(v) - 7 : y.(v) + size + 4 if inside
        t(x + slot * 0.4, at, label, inside ? "t" : ink(tones[i]), :mid, :size => size) if !v.zero? && width_of(label, size) < slot * 1.05
        l = labels && labels[i] or next
        t((i + 0.5) * slot, bottom + 18, l, ink(tones[i]), :mid, :bold => labels.size < 8)
      end
      line(0, y.(0), w, y.(0), "l")
      levels.each do |v, tone, l, at, side|
        line(0, y.(v), w, y.(v), "s-#{STROKES[tone.to_sym] || tone} dash")
        next unless l
        txt = l.is_a?(Array) ? s(*l) : l
        n = txt.split("|").size
        base = side == :above ? y.(v) - 6 - (n - 1) * (size + 4) : y.(v) + size + 4
        if pad.positive? then t(w - pad + 6, base, txt, ink(tone), :start, :size => size)
        else t(at == :end ? w : 0, base, txt, ink(tone), at == :end ? :end : :start, :size => size)
        end
      end
      named(bottom + (labels ? 26 : 6), xname, labels)
    end
  end

  DRAWINGS["risk/value-at-risk-var"] = lambda do |d|
    d.day_blocks(D20, 2, [[-1.92, ["Value at Risk: -1.92%", "VaR: -1.92%"]]], [["A day, 20 in total", "A day, 20 in total"], :a, :bar], [["The worst 10% of days", "The worst 10% of days"], :o, :bar])
  end

  DRAWINGS["risk/conditional-value-at-risk-cvar"] = lambda do |d|
    d.day_blocks(D20, 2, [[-3.5, ["Average of the worst: -3.5%", "Average: -3.5%"]]], [["The worst 10% of days: -4% and -3%", "The worst days: -4%, -3%"], :o, :bar], [["2 days in that tail", "2 days in that tail"], :v], [["Any other day", "Any other day"], :m, :bar], rest: :n)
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

  DRAWINGS["risk/hill-estimator"] = lambda do |d|
    d.given(d.signed(["Log distance of the six largest losses to the seventh", "Log distance to the 7th loss"], [1.6, 0.7, 0.4, 0.2, 0.1, 0.0], :n, :labels => %w[1 2 3 4 5 6], :levels => [[0.5, :a, ["Average: 0.5", "Average: 0.5"], :end]]), [["Bars: how far each of the 6 largest losses lies beyond the 7th", "Bars: distance to 7th"], :n, :bar], [["The average, 0.5, the Hill shape", "Hill shape 0.5"], :a, :dash])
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
    d.given(d.two_days({}, [["Overnight: 0.50", "Overnight: 0.50"], :a], [["Open to close: 1.2", "Open to close: 1.2"], :o], [["Range: 1.0", "Range: 1.0"], :g], [["Weight k, 0.14: how much of the open-to-close move counts", "Weight k: 0.14"], :v], :spans => [[-0.8, 98, 99, :a], [10.4, 98, 103, :o], [7, 95, 105, :g]]), ["0.50 + 0.14 x 1.2 + 0.86 x 1.0 = 1.53", :m])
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

  DRAWINGS["risk/nonlinear-asymmetric-garch"] = lambda do |d|
    d.next_variance("1.78", [0.05, :g, ["Constant", "Constant"]], [0.4, :o, ["Squared shock", "Shock"], "0.40"], [0.225, :v, ["The shift", "Shift"], "0.23"], [1.1, :a, ["Yesterday's variance", "Yesterday"], "1.10"])
  end

  DRAWINGS["risk/component-garch"] = lambda do |d|
    d.next_variance("1.46", [1.2, :v, ["The slow part", "Slow part"], "1.20"], [0.224, :o, ["Shock above it", "Shock"], "0.22"], [0.04, :a, ["Yesterday above it", "Yesterday"]])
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
    d.smoothed(KERNEL, D20, -3.64, :t, "CVaR", [["The twenty returns, and their average -0.325%", "Returns, average -0.325%"], :g], [["The average height of the curve, 0.0494", "Average height"], :m], [["Worst days: 10%", "Worst: 10%"], :o])
  end

  DRAWINGS["risk/abdi-ranaldo-spread"] = lambda do |d|
    d.given(d.plot(nil, [-0.6, 1.6], [4.58, 4.63], [[:bar,0,4.594,4.626,:n,0.16],[:bar,1,4.601,4.629,:n,0.16],[:line,[[-0.2,4.61],[0.2,4.61]],:o],[:line,[[0.8,4.615],[1.2,4.615]],:v],[:dot,0,4.62,:a]], ticks: [[0,"Day 1"],[1,"Day 2"]]), [["Close of day 1: 4.620", "Close: 4.620"], :a, :dot], [["Middle of day 1: 4.610", "Middle 1: 4.610"], :o, :line], [["Middle of day 2: 4.615", "Middle 2: 4.615"], :v, :line], [["The range from low to high", "Low to high"], :n, :bar])
  end

  DRAWINGS["risk/absolute-value-garch"] = lambda do |d|
    d.build_up([1.32, :n, ["Tomorrow", "Tomorrow"], "1.32"], [0.05, :g, ["Constant", "Constant"], "0.05"], [0.179, :o, ["Shock: 2 deviations", "Shock"], "0.18"], [0.0447, :e, ["Shift: 0.5 more", "Shift"], "0.04"], [0.0671, :v, ["Extra after a fall", "Fall"], "0.07"], [0.984, :a, ["Yesterday's volatility", "Yesterday"], "0.98"])
  end

  DRAWINGS["risk/absorption-ratio"] = lambda do |d|
    h = d.share(["Variance of the five stocks, by common source", "Five stocks, by source"], [3.2, :a, ["First source: 3.2", "First: 3.2"], "3.2"], [1.8, :n, ["Other four sources: 1.8", "Other four: 1.8"], "1.8"])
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
    d.given(d.series("Log likelihood, higher is better", [[42.5, :n, ["Gaussian", "Gaussian"]], [53, :a, ["Student-T", "Student-T"]], [46, :n, ["Clayton", "Clayton"]], [37, :n, ["Gumbel", "Gumbel"]]]), ["Best fit: the highest likelihood, 53", :a, :bar], ["Small charge for its 2 parameters: 4", :o], ["Score, the AIC: 4 - 2 x 53 = -102", :m])
  end

  DRAWINGS["risk/bid-ask-spread"] = lambda do |d|
    d.given(d.plot(nil, [-0.6, 4.6], [99.3, 103.9], [[:bar,0,99.9,101.5,:n,0.2],[:bar,1,100.4,101.9,:n,0.2],[:bar,2,100.5,102,:n,0.2],[:bar,3,100.6,102.4,:n,0.2],[:bar,4,101.8,103.3,:n,0.2],[:line,[[-0.22,100.7],[0.22,100.7]],:m],[:line,[[0.78,101.15],[1.22,101.15]],:m],[:line,[[1.78,101.25],[2.22,101.25]],:m],[:line,[[2.78,101.5],[3.22,101.5]],:m],[:line,[[3.78,102.55],[4.22,102.55]],:m],[:dot,-0.1,100.4,:o],[:dot,0.9,100.9,:o],[:dot,1.9,101.6,:o],[:dot,2.9,101,:o],[:dot,3.9,102.3,:o],[:dot,0.1,101,:v],[:dot,1.1,101.4,:v],[:dot,2.1,100.9,:v],[:dot,3.1,102,:v],[:dot,4.1,102.8,:v]], ticks: [[0,"Day 1"],[2,"Day 3"],[4,"Day 5"]]), [["Open", "Open"], :o, :dot], [["Close", "Close"], :v, :dot], [["The day's range, its middle a line", "Range"], :n, :bar], [["Squared spread 0.36, so the spread is 0.6%", "Squared 0.36: spread 0.6%"], :a, nil])
  end

  DRAWINGS["risk/acerbi-szekely-test"] = lambda do |d|
    d.given(d.day_columns([-3.0, -4.0, -2.5, -5.0, -3.5], [:a, :a, :a, :a, :a], labels: [d.s("Day 8", "8"), d.s("Day 27", "27"), d.s("Day 45", "45"), d.s("Day 46", "46"), d.s("Day 81", "81")], levels: [[-3, :o, ["Expected average: -3%", "Expected|-3%"], :start, :below]], unit: "%", xname: ["Day of the breach", "Day"]), [["Loss on a day below the VaR (%)", "Loss on a day (%)"], :a, :bar], [["The average loss the model expects", "Expected loss"], :o, :dash], [["Breach, counted 1 each", "Breach: 1 each"], :g, nil], [["Days: 100", "Days: 100"], :v, nil], [["Expected share of breaches: 0.05", "Share: 0.05"], :y, nil])
  end

  DRAWINGS["risk/bekker-parkinson-volatility"] = lambda do |d|
    d.given(d.day_columns([0.9, 1.4, 1.1, 0.0, 1.8, 2.0], [:n, :n, :n, :n, :n, :n], labels: [d.s("Days 1, 2", "1, 2"), "2, 3", "3, 4", "4, 5", "5, 6", "6, 7"], levels: [[1.2, :a, ["Average: 1.2%", "Average|1.2%"], :start, :above]], xname: ["Pair of days", "Pair"]), [["Volatility from one pair of days (%)", "One pair (%)"], :n, :bar], [["Their average, 1.2%", "Average 1.2%"], :a, :dash], [["Average times the root of 252 days: 19%", "Times root 252: 19%"], :o, nil], ["Days 4 and 5: 0, counted in the average", :m])
  end

  DRAWINGS["risk/average-drawdown"] = lambda do |d|
    d.given(d.day_columns(FALLS, [:o] * 20, levels: [[-5.0, :v, ["Average: -5.0%", "Average|-5.0%"], :start, :below]], xname: ["Day, in time order", "Day"]), [["Fall below the high that day (%); 0 at a new high", "Fall that day (%)"], :o, :bar], [["The average of the 14 falls, -5.0%", "Average -5.0%"], :v, :dash])
  end

  DRAWINGS["risk/conditional-drawdown-at-risk-cdar"] = lambda do |d|
    d.given(d.day_columns(FALLS, FALLS.map { |v| v <= -8.9 ? :o : :n }, levels: [[-9.75, :v, ["Average of the 2 deepest: -9.75%", "Average|-9.75%"], :start, :below]], xname: ["Day, in time order", "Day"]), [["The 2 deepest falls, -10.6 and -8.9", "The 2 deepest"], :o, :bar], [["Their average, -9.75%", "Average -9.75%"], :v, :dash])
  end

  DRAWINGS["risk/correlation-dimension"] = lambda do |d|
    d.given(d.day_columns([1.0, 4.0, 16.0, 64.0], [:n, :n, :a, :n], labels: [d.s("Distance 1", "1"), "2", "4", "8"], xname: ["Distance that counts as alike", "Distance"]), [["Pairs within distance 4, 16 of them", "16 pairs at 4"], :a, :bar], [["The other distances", "Other distances"], :n, :bar], ["Log of 16 pairs: 2.77", :a], ["Log of distance 4: 1.39", :o])
  end

  DRAWINGS["risk/detrended-fluctuation-analysis"] = lambda do |d|
    d.given(d.plot(nil, [0.5, 4.5], [8.5, 16.5], [[:line, [[1, 10.4], [4, 14.6]], :o], [:dots, [[1, 10], [2, 13], [3, 12], [4, 15]], :a]], ticks: [[1, "Day 1"], [2, "Day 2"], [3, "Day 3"], [4, "Day 4"]], xname: ["Day in the window", "Day"]), [["The added-up returns, 10, 13, 12, 15", "Added-up returns"], :a, :dot], [["The fitted line, 10.4 to 14.6", "Fitted line"], :o, :line])
  end

  DRAWINGS["risk/drawdown-at-risk-dar"] = lambda do |d|
    d.given(d.day_columns(FALLS.sort, [:a] * 20, levels: [[-9.07, :o, ["10% of days|fall deeper: -9.1%", "10%: -9.1%"], :end, :above]], pad: d.s(200, 64), xname: ["Day, deepest first", "Day"]), [["Each bar: one day's fall below its high (%)", "Each bar: one day's fall"], :a, :bar], [["The 10% level, -9.1%", "10% level"], :o, :dash])
  end

  DRAWINGS["risk/eckmann-lyapunov-exponent"] = lambda do |d|
    d.given(d.day_columns([0.4, 0.2, -0.1, 0.3, 0.5, -0.2, 0.1, 0.4], [:n] * 8, labels: [d.s("Step 1", "1"), "2", "3", "4", "5", "6", "7", "8"], levels: [[0.2, :a, ["Average: 0.2", "Average|0.2"], :end, :above]], pad: d.s(96, 64), xname: ["Step, one step is 2 days", "Step"]), [["The growth at each step, as a logarithm", "Growth at each step"], :n, :bar], [["The average growth, 0.2", "Average 0.2"], :a, :dash], [["Growth a day, as a step is 2 days: 0.1", "Growth a day: 0.1"], :o, nil])
  end

  DRAWINGS["risk/entropic-drawdown-at-risk-edar"] = lambda do |d|
    d.given(d.ruler(nil, -11.4, -8.4, [[-10.6, :o, ["Deepest fall: -10.6", "Deepest: -10.6"]], [-10.17, :a, ["Entropic measure: -10.2", "Entropic: -10.2"], :down], [-9.07, :v, ["10% level: -9.1", "10%: -9.1"]]], spans: [[-10.17, -9.07, :n, nil]]), [["Grey band: between the entropic measure and the 10% level", "Grey: between the two"], :n, :bar], [["The entropic measure, z at 0.9, -10.2", "Entropic, -10.2"], :a, :line], [["The deepest fall of the 20 days", "Deepest fall"], :o, :line])
  end

  DRAWINGS["risk/entropic-risk-measure-erm"] = lambda do |d|
    d.given(d.day_columns(D20.map { |r| Math.exp(-r).round(1) }, [:o] * 20, xname: ["Return, worst to best", "Return"]), [["Bars: weight of each return, e to the power of minus the return", "Bars: weight of each return"], :o, :bar], [["Risk aversion z: 1", "z: 1"], :a, nil], [["Average weight: 4.95, of which most from one day", "Average weight: 4.95"], :o, nil], [["Worst 10% of days: 0.10", "Worst 10%: 0.10"], :v, nil], ["Risk: the log of 4.95 / 0.10 is 3.90", :m])
  end

  DRAWINGS["risk/ewma-volatility"] = lambda do |d|
    d.given(d.share(["Variance: 1.72, so the volatility is 1.3% a day", "Variance 1.72: volatility 1.3%"], [1.175, :o, ["94% of yesterday: 1.18", "94%: 1.18"], "1.18"], [0.54, :v, ["6% of the squared return: 0.54", "6%: 0.54"], "0.54"]), ["Weight of the day before: 0.94", :a])
  end

  DRAWINGS["risk/evt-cvar"] = lambda do |d|
    f = ->(x) { 0.05 * (1 + 0.25 * (x - 2))**-5 }
    d.given(d.plot(nil, [2.0, 8.0], [0.0, 0.056], [[:line, f, :n], [:under, f, 3.52, 8.0, :a], [:line, [[2.0, 0], [2.0, 0.056]], :g, true], [:line, [[3.52, 0], [3.52, 0.056]], :a, true], [:text, 2.06, 0.054, ["Threshold 2%", "2%"], :g, :start], [:text, 3.58, 0.047, ["VaR 3.52%", "3.52%"], :a, :start], [:dot, 3.52, 0.01, :a, ["1% lose more", "1%"], :upright]], ticks: [[4, "4%"], [6, "6%"], [8, "8%"]], xname: ["Loss on a day (%)", "Loss (%)"]), [["Share of days that lose more than this", "Share of days beyond"], :n, :line], [["The tail beyond the VaR, its average 4.9%", "Tail, average 4.9%"], :a, :bar], [["Scale of the curve: 0.8%", "Scale: 0.8%"], :o, nil], ["Shape of the tail: 0.2", :v])
  end

  DRAWINGS["risk/evt-var"] = lambda do |d|
    f = ->(x) { 0.05 * (1 + 0.25 * (x - 2))**-5 }
    d.given(d.plot(nil, [2.0, 8.0], [0.0, 0.056], [[:line, f, :n], [:line, [[2.0, 0], [2.0, 0.056]], :a, true], [:line, [[3.52, 0], [3.52, 0.056]], :y, true], [:text, 2.06, 0.008, ["Threshold 2%", "2%"], :a, :start], [:dot, 2.0, 0.05, :g, ["5% lose more", "5%"], :right], [:text, 3.58, 0.047, ["VaR 3.52%", "3.52%"], :y, :start], [:dot, 3.52, 0.01, :y, ["1% lose more", "1%"], :upright]], ticks: [[4, "4%"], [6, "6%"], [8, "8%"]], xname: ["Loss on a day (%)", "Loss (%)"]), [["Share of days that lose more than this", "Share of days beyond"], :n, :line], [["5% of days lose more than 2%", "5% beyond 2%"], :g, nil], [["1% of days, the VaR at 3.52%", "1%, VaR 3.52%"], :y, nil], [["Scale of the curve: 0.8%", "Scale: 0.8%"], :o, nil], ["Shape of the tail: 0.2", :v])
  end

  DRAWINGS["risk/expected-quadratic-shortfall-eqs"] = lambda do |d|
    d.given(d.day_columns([16.0, 9.0, 3.2, 2.3, 1.2, 0.6, 0.4, 0.1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [:o] + [:n] * 19, levels: [[9.0, :a, ["Level: 9, the second largest", "Level: 9"], :end, :above]], pad: d.s(200, 64), xname: ["Day, largest square first", "Day"]), [["The largest square, 16, 7 above the level", "16, 7 above"], :o, :bar], [["The other squared losses", "Other losses"], :n, :bar], [["The level, 9", "Level 9"], :a, :dash], ["Days in all: 20", :v], ["Worst 10% of them: 2 days", :g], ["Level 9, plus 7 shared by 2 days: 12.5", :m])
  end

  DRAWINGS["risk/expectile-var"] = lambda do |d|
    d.given(d.day_columns(D20, [:o, :o, :o] + [:a] * 17, levels: [[-1.59, :g, ["Expectile: -1.59%", "Expectile|-1.59%"], :end, :above]], pad: d.s(200, 64), xname: ["Return, worst to best", "Return"]), [["The three returns below it", "Three below"], :o, :bar], [["The seventeen above it", "Seventeen above"], :a, :bar], [["The expectile, -1.59%", "Expectile"], :g, :dash], [["Alpha 0.1: weight 0.1 below, 0.9 above", "Alpha 0.1"], :g, nil], ["Average gap above it: 1.81", :a], ["Average gap below it: 0.20", :o])
  end

  DRAWINGS["risk/factor-analysis"] = lambda do |d|
    d.given(d.plot(nil, [0.5, 6.5], [0.5, 6.5], [[:line, [[1, 1], [6, 6]], :m, true], [:dots, [[1, 2], [2, 1], [3, 3], [4, 5], [5, 4], [6, 6]], :a]], ticks: [[1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"], [6, "6"]], xname: ["Rank by score (1 is the lowest)", "Rank by score"]), [["Each dot: one stock, by score (across) and return (up)", "Each dot: one stock"], :a, :dot], [["Equal ranks", "Equal ranks"], :m, :dash], [["Spearman correlation of the ranks: 0.89", "Spearman: 0.89"], :o, nil])
  end

  DRAWINGS["risk/filtered-historical-cvar"] = lambda do |d|
    d.given(d.day_columns(DocsIllustrations::Pen::SCALED.sort, [:p, :p] + [:n] * 18, levels: [[-2.1, :o, ["Average of the|worst two: -2.1", "Average|-2.1"], :end, :below]], pad: d.s(200, 64), xname: ["Day, worst to best", "Day"]), [["The two worst, in volatilities", "Two worst"], :p, :bar], [["The other returns", "Other returns"], :n, :bar], [["Their average, -2.1", "Average -2.1"], :o, :dash], ["Volatility today: 2.1%", :v], ["Average return: 0.05%", :a])
  end

  DRAWINGS["risk/filtered-historical-var"] = lambda do |d|
    d.given(d.day_columns(DocsIllustrations::Pen::SCALED.sort, [:p, :p] + [:n] * 18, levels: [[-1.53, :o, ["10% cut-off: -1.53", "10%|-1.53"], :end, :above]], pad: d.s(200, 64), xname: ["Day, worst to best", "Day"]), [["The two worst, below the cut-off", "Below cut-off"], :p, :bar], [["The other returns", "Other returns"], :n, :bar], [["The cut-off, -1.53 volatilities", "Cut-off -1.53"], :o, :dash], ["Volatility today: 2.1%", :v], ["Average return: 0.05%", :a])
  end

  DRAWINGS["risk/fractionally-integrated-garch"] = lambda do |d|
    d.given(d.build_up([1.71, :n, ["Tomorrow", "Tomorrow"], "1.71"], [0.167, :a, ["Constant", "Constant"], "0.17"], [0.8, :g, ["Yesterday", "Yesterday"], "0.80"], [0.74, :v, ["Days before", "Days before"], "0.74"]), ["Constant: 0.1, divided by 1 - 0.4", :a], ["Yesterday's variance counts for 0.4", :o], ["Weights of the days: 0.20 and 0.74", :v], ["Squared moves: 4 yesterday, 1 before that", :g])
  end

  DRAWINGS["risk/gaussian-marginal-value-at-risk"] = lambda do |d|
    d.given(d.day_columns([-1.13, -2.42, -1.92], [:n, :o, :n], labels: [d.s("Stock A|covariance 0.86", "Stock A|0.86"), d.s("Stock B|covariance 1.8", "Stock B|1.8"), d.s("Stock C|covariance 1.44", "Stock C|1.44")], unit: "%"), [["Average: 0.05%", "Average: 0.05%"], :a], [["Worst 5%: -1.645", "Worst 5%: -1.645"], :v], [["Covariance: 1.8", "Covariance: 1.8"], :o], [["Volatility of the portfolio: 1.2%", "Portfolio: 1.2%"], :g])
  end

  DRAWINGS["risk/central-moments"] = lambda do |d|
    d.given(d.day_columns(F8.map { |v| (v**3).round(2) }, [:b] * 7 + [:a], labels: F8.map { |v| "#{v}%" }, levels: [[-4.66, :m, ["Average of the eight: -4.7", "Average|-4.7"], :end, :below]], pad: d.s(200, 64), xname: ["Daily return", "Return"]), [["Each bar: a return's distance from 0%, cubed", "Each bar: distance cubed"], :b, :bar], [["The fall of 3.4%, which decides the sum", "The fall"], :a, :bar], [["The average of the eight, -4.7", "Average -4.7"], :m, :dash], [["Order 3: cubed, so the sign stays", "Order: 3, cubed"], :v, nil], ["Returns: 8", :g], ["Average return: 0%", :o])
  end

  DRAWINGS["risk/kurtosis"] = lambda do |d|
    fat = ->(v) { z = v / 1.63 * Math.sqrt(1.5); 0.4686 * (1 + z * z / 6)**-3.5 }
    normal = ->(v) { 0.3989 * Math.exp(-0.5 * (v / 1.63)**2) }
    left, right = [[-7.0, -2.0 * 1.63], [2.0 * 1.63, 7.0]].map { |a, b| (0..30).map { |i| a + (b - a) * i / 30.0 } }
    tails = [left, right].map { |q| [:fill, q.map { |v| [v, fat.(v)] } + [[q.last, 0], [q.first, 0]], :e] }
    d.given(d.plot(["Returns", "Returns"], [-7, 7], [-0.02, 0.5], tails + [[:line, normal, :m, true], [:line, fat, :a], [:text, -4.7, 0.07, ["Fat tail", "Fat tail"], :e, :mid], [:text, 4.7, 0.07, ["Fat tail", "Fat tail"], :e, :mid], [:dots, [-3, -0.5, 0.5, 3].map { |v| [v, 0] } + [[-0.1, 0.02], [0.3, 0.035], [-0.3, 0.035], [0.1, 0.05]], :a]], :ticks => [[-6, "-6%"], [-3, "-3%"], [0, "0%"], [3, "3%"], [6, "6%"]], :xname => ["Daily return", "Daily return"]), [["Returns with fat tails", "Returns with fat tails"], :a, :line], [["Normal curve, just as volatile", "Normal curve"], :m, :dash], [["Returns beyond two standard deviations", "Beyond two deviations"], :e, :bar], [["A daily return", "A daily return"], :a, :dot], [["8 returns", "8 returns"], :o])
  end

  DRAWINGS["risk/l-moment-risk-measure"] = lambda do |d|
    d.given(d.day_columns([1.6, -0.3, 0.4], [:a] * 3, labels: [["Spread|how far apart", "Spread"], ["Skew|lopsided, here negative", "Skew"], ["Tails|size of the extremes", "Tails"]], pad: d.s(200, 64)), [["Each bar: one L-moment of the returns", "Each bar: one L-moment"], :a, :bar], [["Weights: 0.5 for spread, 0.3 for skew, 0.2 for tails", "Weights: 0.5, 0.3, 0.2"], :o, nil], ["A lean to losses adds: 0.80 + 0.09 + 0.08 = 0.97", :m])
  end

  DRAWINGS["risk/l-moments"] = lambda do |d|
    d.given(d.day_columns([-3.0, -1.0, 0.0, 1.0, 4.0], [:a] * 5, labels: ["1", "2", "3", "4", "5"], xname: ["Return, from the lowest", "Rank"]), [["Each bar: one of the five returns (%)", "Each bar: one return (%)"], :a, :bar], [["Weights: -0.2, -0.1, 0, 0.1, 0.2 average them", "Weights: -0.2 to 0.2"], :o, nil])
  end

  DRAWINGS["risk/martin-liquidity-index"] = lambda do |d|
    d.given(d.day_columns([2.0, 1.0, 3.0], [:a] * 3, labels: [["Day 1|2 million", "Day 1"], ["Day 2|1 million", "Day 2"], ["Day 3|3 million", "Day 3"]]), [["Each bar: the squared move per million shares", "Each bar: squared move per million"], :a, :bar], ["Moves of the price: 2, -1 and 3 dollars", :a], ["Volumes: 2, 1 and 3 million shares", :o], [["Sum of the three bars: 6", "Sum: 6"], :a, nil])
  end

  DRAWINGS["risk/marginal-value-at-risk-mvar"] = lambda do |d|
    d.given(d.day_columns([-1.2, -2.6, -2.0], [:n, :a, :n], labels: [["Stock A|beta 0.6", "A|0.6"], ["Stock B|beta 1.3", "B|1.3"], ["Stock C|beta 1", "C|1"]], levels: [[-2.0, :o, ["Portfolio VaR: -2%", "Portfolio|-2%"], :end, :below]], pad: d.s(200, 64)), [["Stock B, beta 1.3, risk -2.6%", "Stock B, beta 1.3"], :a, :bar], [["Stocks A and C", "Stocks A and C"], :n, :bar], [["Beta: how much a stock moves with the portfolio", "Beta"], :a, nil], [["The portfolio's VaR, -2%", "Portfolio VaR -2%"], :o, :dash], ["Stock B: 1.3 times -2% = -2.6%", :m])
  end

  DRAWINGS["risk/srisk"] = lambda do |d|
    d.given(d.day_columns([72.0, 55.2], [:m, :n], labels: [["Needed|8% of 900", "Needed"], ["Left after|the crisis", "Left"]]), ["Needed: 0.08 x 900 = 72", :m], ["Left: 0.92 x 60 = 55.2", :m], [["Shortfall: 72 minus 55.2 is 16.8", "Shortfall: 16.8"], :m, nil], ["Fall of the shares in a crisis: 40%", :v], ["Capital ratio: 0.08", :a], ["Liabilities: 900", :o], ["Value of the shares before: 100", :g])
  end
end
