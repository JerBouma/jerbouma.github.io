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
  end
end
