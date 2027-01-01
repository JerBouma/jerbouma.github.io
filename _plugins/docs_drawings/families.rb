# frozen_string_literal: true

# Drawings for pages about variants of one metric. They keep the same layout, order and colours,
# so a reader who goes from one variant to the next sees only what the variant changes.
module DocsIllustrations
  class Pen
    # the weighted ratios of an Altman score as steps, then the score and its limits
    def altman(parts, score, limits, limits_short, book: true, start: nil)
      names = [["Working capital", "Capital"], ["Retained earnings", "Retained"], ["Operating profit", "EBIT"], book ? ["Book value", "Book"] : ["Market value", "Value"], ["Sales", "Sales"]]
      steps = parts.each_with_index.map { |v, i| [v, %i[a o v g y][i], names[i], nil, format("%.2f", v)] }
      steps.unshift([start, :n, ["Constant", "Start"], nil, format("%.2f", start)]) if start
      given(flow(*steps, [nil, :m, ["Score", "Score"], nil, score]), [[limits, limits_short], :m])
    end

    # the risk of the shares and the debt, above the financing that it is spread over
    def unlever(debt_risk, debt, *notes)
      total, base = [1.5 + debt_risk, 1 + debt].map { |v| num(v.round(2)) }
      from = rows(2, [["Risk of the shares and of the debt: #{total}", "Risk of both: #{total}"], :t, [[1.5, :a, nil, ["Levered beta: 1.5", "Beta: 1.5"]], [debt_risk, :v, nil, [num(debt_risk), num(debt_risk.round(2))]]]],
                  [["Spread over #{base} of financing", "Spread over #{base} of financing"], :t, [[1, :m, nil, ["Equity: 1", "Equity: 1"]], [debt, :o, nil, ["Debt: #{num(debt)}", "Debt: #{num(debt.round(2))}"]]]])
      given(from, [["Debt beta: 0.3", "Debt beta: 0.3"], :v], [["Debt to equity: 1", "Debt/equity: 1"], :o], *notes.map { |n| [n, :g] })
    end

    # from the equity to the net income, each column a factor times the one before
    def dupont(*ends)
      list = [[40, :m, %w[Equity Equity]], [80, :y, ["Assets: 2x", "2x"]], [100, :g, ["Revenue: 1.25x", "1.25x"]], *ends]
      signed(["Each column is the one before it times one factor", "Each column is a factor times the last"], list.map { |q| q[0] }, list.map { |q| q[1] }, :labels => list.map { |q| s(*q[2]) }, :size => s(18, 15))
    end

    # the return that is required, the part that growth gives and the payout that covers the rest
    def payout_value(*paid)
      rows(10, [["Required return: 10%", "Required return: 10%"], :v, [[10, :v, nil, "10%"]]],
           [["Growth: 4%, which leaves 6%", "Growth: 4%, which leaves 6%"], :o, [[4, :o, nil, "4%"]], 10],
           [["Paid out per share", "Paid out per share"], :a, paid], :high => s(46, 42))
    end

    # the value of assets of 100 in a year, with the part below a debt of 80 shaded
    def default_curve(drift, vol, *notes)
      centre = Math.log(100) + drift - vol**2 / 2
      height = ->(v) { Math.exp(-((Math.log(v) - centre) / vol)**2 / 2) / (v * vol * Math.sqrt(2 * Math::PI)) }
      top = height.(Math.exp(centre - vol**2))
      given(plot(["How likely each value of the assets is in a year", "Value of the assets in a year"], [45, 190], [0, top * 1.12],
                 [[:under, height, 45, 80, :o], [:line, height, :m], [:at, 100, :a], [:text, 52, top * 0.5, %w[Default Default], :o, :start]],
                 :ticks => [[80, ["Debt: 80", "80"]], [100, ["Today: 100", "100"]], [170, "170"]]), *notes)
    end

    # money raised from shareholders and lenders, and paid back to them
    def raised(*list, net:)
      from = signed(["Money raised and paid back in a year (million)", "Raised and paid back (million)"], list.map { |q| q[0] }, list.map { |q| q[1] }, :labels => list.map { |q| s(q[2], q[3]) })
      given(from, *net, [["Average assets: 200", "Assets: 200"], :v])
    end

    # one day of a stock, with the price that sums it up
    def one_day(name, value, close: true, open: false)
      top = 110
      marks = [[:text, 1.2, 109.4, ["High: 110", "High: 110"], :a, :start], [:text, 1.2, 99.6, ["Low: 100", "Low: 100"], :o, :start],
               [:text, 1.2, value - 0.6, ["#{name}: #{num(value)}", num(value)], :m, :start]]
      marks << [:text, 1.2, 107.4, ["Close: 108", "Close: 108"], :v, :start] if close
      marks << [:text, 1.2, 101.4, ["Open: 102", "Open: 102"], :g, :start] if open
      plot(["One day, with its #{name.downcase}", "One day"], [-1.2, 3], [98.5, top + 2], [[:candle, 0.4, 102, top, 100, 108, :n], [:line, [[-0.4, value], [1.05, value]], :m], *marks])
    end

    # yesterday, and the levels that follow from it for today: [value, name or nil, tone, solid?]
    def levels_from(list, *notes)
      items = list.flat_map do |v, name, tone, solid|
        line = [:line, [[1, v], [9.6, v]], tone || :n, !solid]
        name ? [line, [:text, 9.8, v - 0.5, ["#{name}: #{num(v.round(2))}", num(v.round(2))], tone || :t, :start]] : [line]
      end
      from = plot(["Yesterday, and the levels it gives for today", "Yesterday and today"], [-0.8, 12.5], [94.5, 117.5], [[:candle, 0, 104, 110, 100, 108, :n], *items], :ticks => [[0, ["Yesterday", "Yesterday"]], [5.3, ["Today", "Today"]]])
      given(from, *notes)
    end

    # a price with its middle line and a band on both sides, all for the same stock
    def bands(kind, *notes)
      middle, width, times = Market.band(kind)
      days = (40..79).to_a
      upper, lower = [1, -1].map { |k| days.map { |i| [i - 40, middle[i] + k * times * width[i]] } }
      from = plot(["Price, dashed, with its middle line and the bands", "Price and bands"], [-0.6, 39.6], [95.5, 118], [
                    [:fill, upper + lower.reverse, :n], [:line, upper, :m], [:line, lower, :m], [:line, days.map { |i| [i - 40, middle[i]] }, :a],
                    [:line, days.map { |i| [i - 40, Market::CLOSE[i]] }, :n, true], [:gap, 39, middle[-1], upper[-1][1], :o, nil]
                  ], :ticks => [[0, %w[Start Start]], [20, %w[20 20]], [39, ["Day 40", "40"]]])
      given(from, *notes)
    end

    # a price with a trend, waves and noise, and what a filter leaves of it. used are the days back whose
    # price or output the formula takes, with their colours. An output around zero is drawn below the price
    def filtered(kind, prices: {}, outputs: {}, notes: [])
      out = Market.waves(kind).last(60)
      low = out.last > 50
      base = low ? 0 : 92
      price = Market::WAVES.last(60)
      items = [[:line, price.each_with_index.map { |v, i| [i, v] }, :n, true], [:line, out.each_with_index.map { |v, i| [i, v + base] }, :m]]
      items.unshift([:line, [[0, base], [59, base]], :n, true]) unless low
      prices.each { |back, tone| items << [:dot, 59 - back, price[59 - back], tone] }
      outputs.each { |back, tone| items << [:dot, 59 - back, out[59 - back] + base, tone] }
      title = low ? ["Price, dashed, and the filtered line", "Price, and filtered line"] : ["Price, dashed, and what the filter leaves, around zero", "Price, and what is left"]
      given(plot(title, [-0.6, 60], [low ? 95.5 : 88.5, 108], items, :ticks => [[0, %w[Start Start]], [30, %w[30 30]], [59, ["Day 60", "60"]]]), *notes)
    end

    # an oscillator with its signal line, and the gap between them as bars
    def crossing(title, line, signal, *notes)
      lo, hi = (line + signal).minmax
      pad = (hi - lo) * 0.06
      bars = line.each_index.map { |i| [:bar, i, 0, line[i] - signal[i], :n, 0.32] }
      from = plot(title, [-0.6, line.size - 0.4], [lo - pad, hi + pad], [*bars, [:line, line.each_with_index.map { |v, i| [i, v] }, :a], [:line, signal.each_with_index.map { |v, i| [i, v] }, :o]],
                  :ticks => [[0, %w[Start Start]], [30, %w[30 30]], [line.size - 1, ["Day #{line.size}", line.size.to_s]]], :zero => true)
      given(from, *notes)
    end

    # the price today against that of ten days ago
    def ten_days(change)
      days = [50.9, 50, 53.6, 53, 53.3, 54.4, 55, 55.6, 56.3, 55.4, 54, 52.2, 52, 50]
      plot(["Price over two weeks", "Price over two weeks"], [-0.6, 13.6], [48.8, 57.2], [
             [:line, days.each_with_index.map { |v, i| [i, v] }, :m], [:line, [[3, 53], [13, 53]], :n, true], [:gap, 13, 50.3, 53, :m, nil],
             [:dot, 3, 53, :o, ["10 days ago: 53", "53"], :down], [:dot, 13, 50, :a, ["Today: 50", "50"], :left], [:text, 13.5, 53.35, change, :t, :end]
           ], :ticks => [[0, %w[Start Start]], [7, %w[7 7]], [13, ["Day 14", "14"]]])
    end

    # the highest and lowest price of twenty days, with the line halfway
    def halfway(kind)
      last = ->(list) { list.last(20) }
      close, high, low = last.(Market::CLOSE), last.(Market::HIGH), last.(Market::LOW)
      top, bottom = kind == :close ? [close.max, close.min] : [high.max, low.min]
      items = kind == :close ? [[:line, close.each_with_index.map { |v, i| [i, v] }, :n]] : close.each_index.map { |i| [:bar, i, low[i], high[i], :n, 0.26] }
      items += [[:level, top, :a, nil], [:level, bottom, :o, nil], [:line, [[-0.4, (top + bottom) / 2], [19.4, (top + bottom) / 2]], :m]]
      title = kind == :close ? ["Close over 20 days, with the middle of its range", "Close, and its middle"] : ["Daily ranges over 20 days, with the middle", "Daily ranges, middle"]
      given(plot(title, [-0.6, 19.6], [106, 117], items, :ticks => [[0, %w[Start Start]], [10, %w[10 10]], [19, ["Day 20", "20"]]]),
            [[kind == :close ? "Highest close: #{num(top)}" : "Highest high: #{num(top)}", "Highest: #{num(top)}"], :a], [[kind == :close ? "Lowest close: #{num(bottom)}" : "Lowest low: #{num(bottom)}", "Lowest: #{num(bottom)}"], :o])
    end

    # the range of each day as bars, with the average as a line
    def day_ranges(title, values, average, ticks, *notes)
      line = average.is_a?(Array) ? average.each_with_index.map { |v, i| [i, v] } : [[-0.5, average], [values.size - 0.5, average]]
      given(plot(title, [-0.6, values.size - 0.4], [0, values.max * 1.1], [*values.each_with_index.map { |v, i| [:bar, i, 0, v, :b, 0.32] }, [:line, line, :m]], :ticks => ticks), *notes)
    end

    # the days that rose in blue and those that fell in orange, without the days that do not count
    def rises_and_falls(title, values, *notes, labels: nil, from: 0, **rest)
      tones = values.each_with_index.map { |v, i| i < from ? :n : v.negative? ? :o : :a }
      given(signed(title, values, tones, :labels => labels, **rest), *notes)
    end

    # how much each day counts in an average
    def weights(values, *notes, tones: :a, labels: nil, title: ["Weight of each day", "Weight of each day"])
      labels ||= values.each_index.map { |i| i.zero? || i == values.size - 1 ? "Day #{i + 1}" : (i + 1).to_s }
      given(signed(title, values, tones, :labels => labels), *notes)
    end

    # heights of the curves that daily returns can follow, on the scale of a normal curve with a mean of 0.1 and a deviation of 1.5
    CURVES = {
      :normal => ->(v) { Math.exp(-0.5 * ((v - 0.1) / 1.5)**2) },
      :skewed => ->(v) { z = (v - 0.1) / 1.5; Math.exp(-0.5 * z * z) * (1 - (z**3 - 3 * z) / 12.0 + (z**4 - 6 * z * z + 3) / 24.0) },
      :student => ->(v) { 1.175 * (1 + ((v - 0.1) / 1.2)**2 / 4)**-2.5 },
      :laplace => ->(v) { 1.7725 * Math.exp(-(v - 0.1).abs / 1.0607) },
      :logistic => ->(v) { 1.1366 / Math.cosh((v - 0.1) / 1.654)**2 },
      :wild => ->(v) { Math.exp(-0.5 * ((v - 0.05) / 2.1)**2) / 1.4 }
    }.freeze
    SCALED = [-2.4, -1.8, -1.5, -1.2, -1.1, -0.9, -0.7, -0.4, -0.3, -0.1, 0.1, 0.2, 0.4, 0.5, 0.7, 0.9, 1.1, 1.4, 1.7, 2.1].freeze

    # a curve of daily returns with its worst days in orange, and the loss that a measure takes from it
    def loss_curve(kind, edge, loss, name, *notes, dashed: ["Dashed: normal", "Dashed: normal"])
      curve = CURVES[kind]
      items = [[:under, curve, -6.5, edge, :o], [:line, (0..65).map { |i| [-6.5 + i * 0.2, curve.(-6.5 + i * 0.2)] }, :m]]
      items << [:line, CURVES[:normal], :n, true] << [:text, 2.3, 0.72, dashed, :t, :start] unless kind == :normal
      items << [:line, [[loss, 0], [loss, 0.52]], :t, true] << [:text, loss - 0.12, 0.56, ["#{name}: #{num(loss)}%", "#{name}: #{num(loss)}%"], :t, :end]
      high = [1.2, curve.(0.1) * 1.06].max
      given(plot(["Daily returns, with the worst days in orange", "Returns, worst days in orange"], [-6.5, 6.5], [0, high], items,
                 :ticks => [[-4, "-4%"], [-2, "-2%"], [0, "0%"], [2, "2%"], [4, "4%"]]), *notes)
    end

    # past days from the worst to the best, with the days in the tail in orange and the loss that follows from them
    def sorted_days(values, tail, loss, name, *notes, title: ["Twenty daily returns, worst to best (%)", "Twenty returns, worst to best (%)"], rest: :n, unit: "%")
      given(signed(title, values, [:o] * tail + [rest] * (values.size - tail), :levels => [[loss, :t, ["#{name}: #{num(loss)}#{unit}", "#{name}: #{num(loss)}#{unit}"]]]), *notes)
    end

    # the share of days that lose more than an amount, from a curve fitted to the losses above 2%
    def tail_curve(*notes, average: nil)
      more = ->(v) { 5 * (1 + 0.25 * (v - 2))**-5 }
      items = [[:line, (0..50).map { |i| [2 + i * 0.1, more.(2 + i * 0.1)] }, :m], [:line, [[2, 1], [3.52, 1], [3.52, 0]], :n, true], [:dot, 3.52, 1, average ? :a : :y, ["1% lose more than 3.52%", "1% lose more"], :upright]]
      items.unshift([:under, more, 3.52, 7, :b]) << [:line, [[average, 0], [average, 0.62]], :t, true] << [:text, average, 0.75, ["Their average: 4.9%", "Average: 4.9%"], :t, :start] if average
      items << [:dot, 2, 5, average ? :g : :a, ["5% lose more than 2%", "5% above 2%"], :right]
      given(plot(["Share of days with a larger loss (%)", "Days with a larger loss (%)"], [1.8, 7], [0, 5.6], items, :ticks => [[2, "2%"], [3.52, "3.52%"], [6, "6%"]]), *notes)
    end

    # twenty returns as dots under the curve that smooths them, with the worst tenth and a loss
    def smoothed(curve, returns, loss, tone, name, *notes)
      items = [[:under, curve, -6.2, -2.56, :o], [:line, curve, :m], [:line, [[loss, -0.1], [loss, 0.9]], tone, tone == :t], [:dots, returns.map { |r| [r, 0.0] }, :g],
               [:text, loss - 0.14, 0.98, ["#{name}: #{num(loss)}", "#{name}: #{num(loss)}"], tone, :end], [:text, 2.4, 1.2, ["Width of the smoothing: 0.8", "Width: 0.8"], :v, :start]]
      given(plot(["Twenty daily returns, smoothed (%)", "Twenty returns, smoothed (%)"], [-6.2, 5.4], [-0.1, 1.75], items, :ticks => [[-4, "-4"], [-2, "-2"], [0, "0"], [2, "2"], [4, "4"]]), *notes)
    end

    # the end of one day and the whole of the next, with the prices that an estimate uses in their colours
    def two_days(used, *notes, spans: [])
      before = [[-3.6, 100.2], [-3, 98.9], [-2.3, 99.9], [-1.6, 99]]
      day = [[0, 98], [0.8, 96.4], [1.4, 97], [2, 95], [3, 97.6], [4, 99.2], [5, 98.6], [6, 102], [7, 105], [8, 102.6], [9, 104], [10, 103]]
      marks = { :last => [-1.6, 99, ["Last close: 99", "Last: 99"], :up], :open => [0, 98, ["Open: 98", "Open: 98"], :upright], :low => [2, 95, ["Low: 95", "Low: 95"], :downright],
                :high => [7, 105, ["High: 105", "High: 105"], :up], :close => [10, 103, ["Close: 103", "Close: 103"], :downleft] }
      items = [[:line, before, :n], [:line, [[-1.6, 99], [0, 98]], :n, true], [:line, day, :m]]
      items += spans.map { |x, from, to, tone| [:gap, x, from, to, tone, nil] }
      items += used.map { |k, tone| x, y, label, at = marks[k]; [:dot, x, y, tone, label, at] }
      from = plot(["Price at the end of one day and during the next", "Price over the end of a day and the next"], [-3.9, 11], [92.6, 107.6], items, :ticks => [[-2.6, "Yesterday"], [5, "Today"]])
      notes.empty? ? from : given(from, *notes)
    end

    # what the variance of today is made of: [amount, tone, label, text]
    def next_variance(total, *parts, notes: [])
      list = parts.map { |v, tone, label, text| [v, tone, label, nil, text] }
      from = flow(*list, [nil, :m, ["Today", "Today"], nil, total])
      notes.empty? ? from : given(from, *notes)
    end

    # ten days of a stock against the market, with a line through the days that count
    def beta_days(tones, *notes)
      days = [[2, 2.9], [1, 1], [1.5, 2.2], [0.5, 1.1], [3, 3.6], [1.2, 1.4], [-1.5, -1.6], [-0.5, -0.8], [-2.5, -3.2], [-2, -2.3]]
      kept, left = days.partition { |x, _| x.positive? ? tones != :down : tones != :up }
      mx, my = [0, 1].map { |i| kept.sum { |q| q[i] } / kept.size.to_f }
      slope = kept.sum { |x, y| (x - mx) * (y - my) } / kept.sum { |x, _| (x - mx)**2 }
      ends = [kept.map(&:first).min - 0.3, kept.map(&:first).max + 0.3].map { |x| [x, my + slope * (x - mx)] }
      items = [[:level, 0, :n, nil], [:at, 0, :n, nil], [:dots, left, :n], [:dots, kept, :m], [:line, ends, :m]]
      items << [:text, tones == :down ? -2.9 : 0.12, tones == :down ? 1.2 : 3.9, ["Slope: #{num(slope.round(2))}", "Slope: #{num(slope.round(2))}"], :m, :start]
      given(plot(["Return of the stock, for each return of the market (%)", "Stock, for the market (%)"], [-3.2, 3.6], [-4.4, 5], items, :ticks => [[-2.5, "-2.5%"], [0, "0%"], [3, "3%"]]), *notes)
    end

    # a measured beta that is pulled towards the average of 1
    def pulled(used, name, *notes, average: :m)
      from = ruler(["Beta", "Beta"], 0.9, 1.6, [[1, average, ["Average: 1", "1"], :down], [used, :t, ["#{name}: #{num(used)}", num(used)], :down], [1.5, :o, ["Measured: 1.5", "Measured: 1.5"]]],
                   :spans => [[1, used, :n, nil], [used, 1.5, :p, nil]])
      notes.empty? ? from : given(from, *notes)
    end

    # where the true ratio may lie around the measured one, and the part of the curve above a limit
    def true_ratio(ratio, error, limit, share, name, *notes, line: :o)
      curve = bell(ratio, error)
      lo, hi = ratio - 3.6 * error, ratio + 3.6 * error
      step = error > 0.25 ? 0.5 : 0.2
      ticks = ((lo / step).ceil..(hi / step).floor).map { |i| [(i * step).round(1), num((i * step).round(1))] }.reject { |v, _| (v - limit).abs < step * 0.4 && v != limit }
      items = [[:under, curve, limit, hi, :a], [:under, curve, lo, limit, :n], [:line, curve, :m], [:at, limit, line, nil],
               [:text, ratio, 0.4, ["#{share} above it", share], :a], [:text, ratio - 0.6 * error, 1.06, ["Measured: #{num(ratio)}", "Measured: #{num(ratio)}"], :a, :start], [:text, limit - 0.12 * error, 0.86, name, line, :end]]
      from = plot(["Where the true ratio may lie", "Where the true ratio may lie"], [lo, hi], [0, 1.16], items, :ticks => ticks)
      notes.empty? ? from : given(from, *notes)
    end

    # return against risk, from the risk-free rate to the fund, with the return for one unit of risk
    def per_risk(fund, unit, slope, words, *notes, ticks:)
      items = [[:line, [[0, 4], [fund, 13]], :m], [:line, [[0, 4], [unit, 4], [unit, 4 + slope]], :m, true], [:at, fund, :v, nil], [:dot, 0, 4, :a, ["Risk-free rate: 4%", "Risk-free: 4%"], :downright],
               [:dot, fund, 13, :o, ["Fund: 13%", "Fund: 13%"], :upleft], [:text, unit * 1.03, 6.4, words, :t, :start]]
      given(plot(["Return, for each level of market risk (%)", "Return, for each market risk (%)"], [0, fund * 1.2], [0, 16], items, :ticks => ticks), *notes)
    end

    # the return a fund would have had with the risk of the market
    def matched(fund, market, result, risk, tones, *notes)
      items = [[:line, [[0, 2], [fund, 12]], :m], [:at, market, tones[:market], nil], [:at, fund, tones[:risk], nil], [:dot, 0, 2, :a, ["Risk-free rate: 2%", "Risk-free: 2%"], :downright],
               [:dot, fund, 12, tones[:fund], ["Fund: 12%", "Fund: 12%"], :upleft], [:dot, market, result, :m, ["Matched: #{num(result)}%", "Matched: #{num(result)}%"], :upleft]]
      from = plot(["Return, for each level of risk (%)", "Return, for each risk (%)"], [0, fund * 1.2], [0, 14.5], items, :ticks => [[0, "0%"], [market, "#{market}%"], [fund, "#{fund}%"]], :xname => risk)
      given(from, *notes)
    end

    # the falls of a fund on its way from 100 to 110
    def falls(tones, *notes)
      items = [[:line, [100, 95, 104, 80, 92, 101, 96, 110].each_with_index.map { |v, i| [i, v] }, :m]]
      items += [[[0, 100], [1, 95]], [[2, 104], [3, 80]], [[5, 101], [6, 96]]].map { |l| [:line, l, tones[:fall]] }
      items += [[:line, [[0, 100], [7, 102]], tones[:free], true], [:text, 0.05, 90, "-5%", tones[:fall], :start], [:text, 2.7, 94, "-23%", tones[:fall], :start], [:text, 5.05, 94, "-5%", tones[:fall], :start],
                [:text, 6.9, 81, ["Risk-free: 102", "Risk-free: 102"], tones[:free], :end], [:dot, 7, 110, tones[:fund], "110", :up]]
      from = plot(["Value of the fund over seven months", "Value of the fund"], [0, 7], [72, 118], items)
      notes.empty? ? from : given(from, *notes)
    end

    YEAR = [3, -2, 4, 1, 5, -1, 3, 2, -1, 4, 2, -4].freeze
    FIVE_YEARS = [-5, 4, -5, 4, -1, 0, 2, -1, -4, -5, -7, 2, -2, -5, 4, -4, -2, -4, 1, 0, 0, -4, -4, -4, -3, -6, -5, 5, 5, -5, -7, -5, 2, 3, -7, 0, -8, -1, 1, 5, -4, 3, 4, 4, -8, -1, 5, -2,
                  4, 1, 4, 1, -4, -4, -3, -2, 6, 2, 4, 2].freeze

    # monthly returns up to now, with the months that count in blue
    def months(count, list = YEAR)
      n = list.size
      every = n > 18 ? 12 : n > 12 ? 6 : 1
      labels = list.each_index.map { |i| back = n - i; back == 1 || ((back % every).zero? && back < 60) ? back.to_s : "" }
      signed(["Return of a stock in each of the last #{n} months, by months ago (%)", "Return, by months ago (%)"], list, list.each_index.map { |i| count.cover?(i) ? :a : :n }, :labels => labels, :show => n <= 12)
    end

    # nine days of a fund against the market, one of them far off: the ordinary line dashed, and the line with a weight for that day
    def with_weights(slope, weight)
      days = [[-2, -1.3], [-1.5, -0.4], [-1, -0.8], [-0.5, 0.1], [0.5, 0.1], [1, 0.8], [1.5, 0.5], [2, 1.2]]
      line = ->(b) { [[-2.6, -2.6 * b], [2.6, 2.6 * b]] }
      given(plot(["Return of the fund, for each return of the market (%)", "Fund, for each market return (%)"], [-2.6, 2.6], [-3.6, 1.9],
                 [[:line, line.(0.1396), :m, true], [:line, line.(slope), :v], [:dots, days, :o],
                  [:dot, 1.8, -3, :o, ["Weight: #{num(weight)}", "Weight: #{num(weight)}"], :left],
                  [:text, 2.4, -1.6, ["Dashed: ordinary line", "Dashed: ordinary"], :m, :end]],
                 ticks: [[-2, "-2"], [0, "0"], [2, "2"]], zero: true),
            [["Returns of the market", "Market"], :a], [["Returns of the fund", "Fund"], :o],
            [["Weights: up to 1, and #{num(weight)}", "Weights: 1 and #{num(weight)}"], :v])
    end

    # the chance of a rise for each return of the market, by one of two curves
    def chance_of_a_rise(curve, share)
      given(plot(["Chance that the stock rises, for each market return (%)", "Chance of a rise (%)"], [-6, 6], [0, 112],
                 [[:line, ->(x) { 100 * curve.(x) }, :m], [:dot, 2, share, :a, ["Market up 2%: #{share}%", "Up 2%: #{share}%"], :upleft]],
                 ticks: [[-6, "-6%"], [0, "0%"], [2, "2%"], [6, "6%"]]),
            [["Return of the market: 2", "Market: 2"], :a], [["Coefficient: 0.4", "Coefficient: 0.4"], :o])
    end

    # ten years of a mix of Stock A and Stock B, every column split by stock. counted are the years that the measure looks at
    def by_stock(share, what, counted, *notes, tones: %i[a o])
      titles = { :returns => ["Return of the mix in each year, by stock (points)", "Return of the mix, by stock"],
                 :distance => ["Distance of the mix from its average, by stock (points)", "Distance from the average"],
                 :fall => ["Fall of the mix since its highest point, by stock (points)", "Fall since the highest point"] }
      list = RA.zip(RB).map { |a, b| [share * a, (1 - share) * b] }
      list = send("#{what}_by_stock", list) unless what == :returns
      given(stacked(titles.fetch(what), list.each_with_index.map { |(a, b), i| [a, b, counted.include?(i + 1), (i + 1).to_s] }, tones: tones), *notes)
    end

    # each year against the average, with the sign of the mix
    def distance_by_stock(list)
      first, second = list.transpose.map { |x| x.sum / x.size.to_f }
      list.map { |a, b| sign = a - first + b - second <=> 0; [sign * (a - first), sign * (b - second)] }
    end

    # how much each stock lost since the last highest point of the two together
    def fall_by_stock(list)
      sums = list.each_with_object([[0.0, 0.0]]) { |(a, b), all| all << [all[-1][0] + a, all[-1][1] + b] }
      top = sums[0]
      sums.drop(1).map { |now| top = now if now.sum >= top.sum - 1e-9; [top[0] - now[0], top[1] - now[1]] }
    end

    # what Stock A adds to the risk of a mix of 60% and 40%
    def contribution(what, counted, adds, *notes)
      by_stock(0.6, what, counted, [["Weight of Stock A: 0.6", "Weight: 0.6"], :o], [["Stock A adds for its weight: #{adds}", "A, for its weight: #{adds}"], :a],
               [["Stock B", "Stock B"], :v], *notes, tones: %i[a v])
    end

    # a mix in which both stocks bring the same risk
    def same_risk(share, what, counted, name, value)
      by_stock(share, what, counted, [["Stock A", "Stock A"], :a], [["Stock B", "Stock B"], :o], [["#{name[0]}: #{value}", "#{name[1]}: #{value}"], :v],
               [["Share of each: 0.5", "Each: 0.5"], :g])
    end

    # ten yearly returns of a mix, or how far it lies below its highest point, with the years that count in colour
    def ten_years(marks, fell: false, levels: [])
      title = fell ? ["Distance below the highest point so far (points)", "Below the highest point"] : ["Return of the mix (%)", "Return of the mix (%)"]
      signed(title, fell ? FELL : MIXED, (1..10).map { |i| marks.is_a?(Hash) ? marks[i] || :n : marks }, labels: YEARS, levels: levels)
    end

    # numbers before and after shrinking, two columns each, with the target as a level
    def shrunk(title, names, pairs, target, *notes)
      labels = names.flat_map { |x| [s(*x), s("After shrinking", "After")] }
      given(signed(title, pairs.flatten, pairs.flat_map { %i[a m] }, labels: labels, levels: [target].compact), *notes)
    end

    def shrunk_covariance(after, target, *notes)
      shrunk(["Before and after shrinking", "Before and after"], [["Variance of A", "Var. A"], ["Variance of B", "Var. B"], ["Covariance", "Cov."]],
             [217.3, 26.8, 73.7].zip(after), target, *notes)
    end

    # the three patterns in the returns of three stocks, before and after a method that takes out noise or the common one
    def patterns(after, *notes, noise: true)
      labels = [["First pattern", "1st"], ["Second", "2nd"], ["Third", "3rd"]].flat_map { |x| [s(*x), "After"] }
      given(signed(["Strength of the three patterns in the returns, before and after", "Strength of the patterns"], [2.42, 0.54, 0.03].zip(after).flatten,
                   %i[n m n m n m], labels: labels, levels: noise ? [[2.4, :e, nil]] : [],
                   notes: noise ? [[1.0, 2.1, ["Largest eigenvalue of noise: 2.40", "Noise: up to 2.40"], :e, :end]] : []), *notes)
    end

    # the relation that is left for each correlation, with the same two pairs marked
    def without_sign(curve, first, second)
      plot(["Codependence for each correlation", "Codependence"], [-1.05, 1.05], [0, 1.14],
           [[:line, (-20..20).map { |i| [i / 20.0, curve.(i / 20.0)] }, :m], [:line, [[-0.97, 0], [-0.97, first]], :a, true], [:dot, -0.97, first, :a],
            [:text, -0.84, 0.97, ["Correlation of -0.97: #{num(first)}", "-0.97: #{num(first)}"], :a, :start], [:dot, 0.3, second, :m],
            [:text, 0.2, 0.42, ["Correlation of 0.3: #{num(second)}", "0.3: #{num(second)}"], :m, :end]],
           ticks: [[-0.97, "-0.97"], [0, "0"], [0.3, "0.3"], [1, "1"]])
    end
    # the share of random samples that do better than each value, with the best rule marked where that share is read off
    ABOVE = [0.995, 0.991, 0.989, 0.987, 0.984, 0.979, 0.971, 0.963, 0.953, 0.945, 0.933, 0.928, 0.909, 0.896, 0.882, 0.869, 0.843, 0.831, 0.804, 0.787,
                 0.763, 0.735, 0.704, 0.685, 0.651, 0.628, 0.603, 0.575, 0.549, 0.525, 0.494, 0.465, 0.432, 0.407, 0.38, 0.346, 0.314, 0.291, 0.268, 0.243,
                 0.219, 0.199, 0.177, 0.163, 0.148, 0.132, 0.119, 0.106, 0.092, 0.089, 0.081, 0.075, 0.061, 0.049, 0.044, 0.038, 0.026, 0.023, 0.018, 0.017,
                 0.016, 0.014, 0.013, 0.009, 0.009, 0.009, 0.006, 0.005, 0.005, 0.003, 0.002, 0.002, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                 0].freeze

    def beaten_by_luck(at, samples)
      share = samples / 1000.0
      given(plot(["Share of 1,000 random samples above each value", "Share of samples above"], [-0.5, 3.55], [0, 1.12],
                 [[:line, ABOVE.each_with_index.map { |y, i| [(-0.5 + i * 0.05).round(2), y] }, :m], [:line, [[at, share], [at, 0.42]], :a, true], [:dot, at, share, :a],
                  [:text, at, 0.5, ["Best rule: #{samples / 10}% lies above", "Best rule: #{samples / 10}%"], :a, :mid]],
                 ticks: [[0, "0"], [1, "1"], [2, "2"], [3, "3"]]),
            [["Samples above the best rule: #{samples}", "Samples above: #{samples}"], :a], [["Samples: 1,000", "Samples: 1,000"], :o])
    end

    # three years of a monthly series, with one month split into its trend, its season and the rest
    MONTHS = [96.769, 94.707, 93.574, 91.229, 91.997, 92.2, 94.218, 96.594, 98.277, 100.371, 100.173, 101.238, 99.928, 96.964, 96.971, 95.016, 94.196,
                 95.243, 96.821, 99.551, 101.457, 103.428, 103, 103.298, 102.818, 98.97, 98.653, 98.085, 98.382, 98.531, 100.304, 102.466, 104.439, 106.423,
                 106.447,
                 106.285].freeze

    def trend_and_season(dot, *notes)
      given(plot(["A monthly series over three years, and its trend", "A series and its trend"], [0, 35], [89.73, 109.45],
                 [[:line, MONTHS.each_with_index.map { |y, i| [i, y] }, :n], [:line, [[0, 94.5], [35, 103.25]], :a], [:gap, 22, 100, 104, :o, nil], [:dot, 22, 103, dot]],
                 ticks: [[0, "Year 1"], [12, "Year 2"], [24, "Year 3"]]),
            [["Trend in that month: 100", "Trend: 100"], :a], [["Season: 4", "Season: 4"], :o], *notes)
    end

    # six stocks ranked by a score and by what they returned afterwards
    def rank_by_rank
      given(plot(["Rank of six stocks by their return afterwards, for each rank by score", "Rank by return and by score"], [0.4, 6.6], [0.3, 6.7],
                 [[:line, [[0.6, 0.6], [6.4, 6.4]], :n, true], [:dots, [2, 1, 3, 5, 4, 6].each_with_index.map { |r, i| [i + 1, r] }, :a]],
                 ticks: [[1, ["Lowest score", "Lowest"]], [6, ["Highest score", "Highest"]]]),
            [["Rank by score: 1 to 6", "By score: 1 to 6"], :a], [["Rank by return: 2, 1, 3, 5, 4, 6", "By return: 2, 1, 3, 5, 4, 6"], :o])
    end
  end
end
