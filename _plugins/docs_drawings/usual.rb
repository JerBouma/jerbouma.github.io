# frozen_string_literal: true

# Shared pieces for pages that use the picture their metric is known by: a lopsided curve, a histogram of days, a news impact curve
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # the density of a curve with a mean, a standard deviation and a skewness (a gamma curve, mirrored when the skewness is negative)
    def lopsided(mean, sd, skew)
      k = 4 / skew.to_f**2
      th = sd / Math.sqrt(k)
      side = skew.negative? ? -1 : 1
      ->(v) { g = side * (v - mean) + k * th; g <= 0 ? 0.0 : (g / th)**(k - 1) * Math.exp(-g / th) }
    end

    # returns along the base under a lopsided curve of the same skewness, with the average, the middle and the most common return
    def leaning(returns, sd, skew, xs, ticks, tail, *notes, spread: nil)
      mean = (returns.sum / returns.size.to_f).round(2)
      curve = lopsided(mean, sd, skew)
      mode, middle = mean - skew * sd / 2.0, mean - skew * sd / 6.0
      top = curve.(mode)
      shape = (0..120).map { |i| v = xs[0] + (xs[1] - xs[0]) * i / 120.0; [v, curve.(v) / top] }
      out = skew.negative? ? [:start, :end, 1] : [:end, :start, -1]
      near = (xs[1] - xs[0]) * 0.012 * out[2]
      piles = Hash.new(0)
      dots = returns.map { |v| y = piles[v] * 0.09; piles[v] += 1; [v, y] }
      items = [[:fill, [[xs[0], 0], *shape, [xs[1], 0]], :a], [:line, shape, :a],
               [:line, [[mode, 0], [mode, 1.08]], :m, true], [:line, [[middle, 0], [middle, 1.2]], :m, true], [:line, [[mean, 0], [mean, 1.02]], :o],
               [:text, mode + near, 1.08, ["Most common", "Most common"], :m, out[0]], [:text, middle + near, 1.24, ["Middle", "Middle"], :m, out[0]],
               [:text, mean - near, 1.02, ["Average: #{num(mean)}%", "Average: #{num(mean)}%"], :o, out[1]], [:text, tail[0], tail[1], tail[2], :a, :mid], [:dots, dots, :a]]
      items << [:line, [[mean - out[2] * sd, 0.13], [mean, 0.13]], :v] << [:text, mean - out[2] * sd / 2.0, 0.18, spread, :v, :mid] if spread
      given(plot(["Returns", "Returns"], xs, [-0.05, 1.34], items, :ticks => ticks, :xname => ["Daily return", "Daily return"]), *notes)
    end

    # a curve with fat tails over a normal one that is just as volatile, and below it the left tail with the height enlarged
    def tails(kurtosis, sd, unit, ticks, zoomed, *notes, dots: [])
      df = 4 + 6 / (kurtosis - 3.0)
      c = Math.gamma((df + 1) / 2) / (Math.sqrt((df - 2) * Math::PI) * Math.gamma(df / 2))
      fat = ->(v) { c * (1 + (v / sd)**2 / (df - 2))**(-(df + 1) / 2) }
      normal = ->(v) { Math.exp(-0.5 * (v / sd)**2) / Math.sqrt(2 * Math::PI) }
      edge = (150..400).map { |i| i / 100.0 * sd }.find { |v| v > 2 * sd && fat.(v) > normal.(v) }
      far = 5.0 * sd
      piles = Hash.new(0)
      stack = dots.map { |v| x = (v / (sd * 0.3)).round * sd * 0.3; y = piles[x] * 0.036; piles[x] += 1; [x, y] }
      over = ->(a, b) { q = (0..40).map { |i| a + (b - a) * i / 40.0 }; [:fill, q.map { |v| [v, fat.(v)] } + q.reverse.map { |v| [v, normal.(v)] }, :e] }
      items = [over.(-far, -edge), over.(edge, far), [:line, normal, :m, true], [:line, fat, :a]]
      items << [:dots, stack, :a] if dots.any?
      items << [:text, -0.62 * far, 0.12, ["Fat tail", "Fat tail"], :e, :mid] << [:text, 0.62 * far, 0.12, ["Fat tail", "Fat tail"], :e, :mid]
      y = plot(["Returns", "Returns"], [-far, far], [-0.012, 0.54], items, :ticks => ticks, :high => s(150, 134))
      left = [-far, -edge * 0.9]
      line = ->(f) { (0..50).map { |i| v = left[0] + (left[1] - left[0]) * i / 50.0; [v, f.(v)] } }
      zoom = [over.(-far, -edge), [:line, line.(normal), :m, true], [:line, line.(fat), :a], [:text, left[0], 0.031, ["The left tail, enlarged", "The left tail, enlarged"], :t, :start]]
      y = panel(y + 6) { plot(nil, left, [0, 0.034], zoom, :ticks => zoomed, :high => s(84, 76), :xname => unit) }
      given(y, *notes)
    end

    # a histogram in bins of 0.2: from is the number of the first bin, counts the days in each. The worst days, as many as tail, have their own tone,
    # as has the bin in pick. marks are [value, label, tone]
    def histogram(from, counts, tail, marks, *notes, rest: :b, tone: :o, unit: "%", xname: ["Return of the day", "Return of the day"], pick: nil)
      left = tail
      bars = counts.each_with_index.flat_map do |n, i|
        worst = [left, n].min
        left -= worst
        at = (from + i) * 0.2
        [([:bar, at, worst, 0, tone, 0.088] if worst.positive?), ([:bar, at, n, worst, from + i == pick ? :a : rest, 0.088] if n > worst)].compact
      end
      low, high = (from - 1.5) * 0.2, (from + counts.size + 0.5) * 0.2
      top = counts.max * 1.06
      lines = marks.flat_map { |v, label, ink| [[:line, [[v, 0], [v, top * 0.74]], ink || :t, true], [:text, v, top * 0.79, label, ink || :t, pick || v < low + (high - low) * 0.2 ? :start : :end]] }
      ticks = (low.ceil..high.floor).select(&:even?).map { |v| [v, "#{v}#{unit}"] }
      given(plot(["Days", "Days"], [low, high], [0, top], bars + lines, :ticks => ticks, :xname => xname), *notes)
    end

    # a grid of correlations or covariances: green above zero, pink below, darker when stronger, with one cell outlined
    def heat(names, values, mark, high: s(46, 44), most: 1.0, plus: "g")
      left = s(96, 74)
      wide = (w - left) / names.size.to_f
      names.each_with_index { |(name, tone), i| lab(left + (i + 0.5) * wide, 42, name, tone) }
      names.each_with_index do |(name, tone), r|
        y = 52 + r * high
        lab(0, y + high / 2.0 + 5, name, tone, :start)
        values[r].each_with_index do |v, c|
          @out << %(<rect class="#{v.negative? ? 'f-e' : "f-#{plus}"}" style="fill-opacity:#{(0.08 + v.abs / most * 0.62).round(2)}" x="#{(left + c * wide + 1).round(1)}" y="#{y + 1}" width="#{(wide - 2).round(1)}" height="#{high - 2}" rx="3"/>)
          t(left + (c + 0.5) * wide, y + high / 2.0 + 5, v.to_s, "t", :mid)
        end
      end
      r, c = mark
      x, y = left + c * wide, 52 + r * high
      path("M#{(x + 1).round(1)} #{y + 1}h#{(wide - 2).round(1)}v#{high - 2}h-#{(wide - 2).round(1)}z", "p-t", :width => 2.5)
      52 + names.size * high + 6
    end

    # the news impact curve: the next variance for each shock, with the parts it is built from stacked at a fall of 2.
    # parts are [value, tone, label], from the bottom up; rise is the result after a rise of 2, when that differs
    def news(curve, total, top, parts, unit: ["Yesterday's return", "Yesterday's return"], sign: "%", rise: nil, name: "After a fall")
      y = 0
      bars = parts.map { |v, tone, _| y += v; [:bar, -2, y, y - v, tone, 0.2] }
      items = [[:line, (0..100).map { |i| v = -3 + i * 0.06; [v, curve.(v)] }, :m], *bars, [:text, -1.72, y * 0.28, ["#{name}: #{total}", "#{name}: #{total}"], :t, :start]]
      items << [:dot, 2, curve.(2), :m, ["After a rise: #{rise}", "Rise: #{rise}"], :down] if rise
      from = plot(["Variance", "Variance"], [-3, 3], [0, top], items, :ticks => [[-2, "-2#{sign}"], [0, "0#{sign}"], [2, "2#{sign}"]], :xname => unit)
      given(from, [["Curve: the result for each shock", "Curve: the result for each shock"], :m, :line], *parts.map { |_, tone, label| [label, tone, :bar] })
    end

    # points on logarithmic axes with a straight line through them, and how far it rises over how far it runs
    def loglog(points, ticks, run, rise, *notes, dashed: nil, xname:)
      (x0, y0), (x1, y1) = points.first, points.last
      px, py = (x1 - x0) * 0.09, (y1 - y0) * 0.12
      items = []
      items << [:line, [[x0, y0], [x1, y0 + dashed * (x1 - x0)]], :n, true] if dashed
      items += [[:line, [[x0, y0], [x1, y0]], :o], [:line, [[x1, y0], [x1, y1]], :a], [:line, [[x0, y0], [x1, y1]], :m], [:dots, points, :m]]
      items << [:text, (x0 + x1) / 2.0, y0 - py * 0.75, run, :o, :mid] << [:text, x1 - px * 0.25, y0 + (y1 - y0) * 0.22, rise, :a, :end]
      given(plot(["Range", "Range"], [x0 - px, x1 + px], [y0 - py * 1.3, y1 + py], items, :ticks => ticks, :xname => xname), *notes)
    end

    # a table of monthly returns with a row for each year, green above zero and pink below; the first row is outlined
    def calendar(years)
      left, high = s(52, 32), s(34, 28)
      wide = (w - left) / 13.0
      most = years.values.flatten.map(&:abs).max.to_f
      months = s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec Year], %w[J F M A M J J A S O N D Yr])
      months.each_with_index { |m, i| lab(left + (i + 0.5) * wide, 16, m, i == 12 ? :t : :m) }
      years.each_with_index do |(year, values), r|
        y = 24 + r * high
        lab(0, y + high / 2.0 + 5, year, :m, :start)
        total = ((values.inject(1.0) { |a, v| a * (1 + v / 100.0) } - 1) * 100).round
        [*values, total].each_with_index do |v, c|
          @out << %(<rect class="#{v.zero? ? 'f-m' : v.negative? ? 'f-e' : 'f-g'}" style="fill-opacity:#{(0.12 + [v.abs / most, 1].min * 0.6).round(2)}" x="#{(left + c * wide + 1).round(1)}" y="#{y + 1}" width="#{(wide - 2).round(1)}" height="#{high - 2}" rx="2"/>)
          lab(left + (c + 0.5) * wide, y + high / 2.0 + 5, v.to_s, r.zero? && c < 12 ? :a : :t, :mid, :bold => c == 12 || r.zero?)
        end
      end
      path("M#{(left + 1).round(1)} 25h#{(12 * wide - 2).round(1)}v#{high - 2}h-#{(12 * wide - 2).round(1)}z", "p-a", :width => 2.5)
      24 + years.size * high + 6
    end

    # returns of two things on the same days as dots, with the line that fits them best: xs along the base in orange, ys up in blue
    def against(xs, ys, xname, yname, limit, *notes)
      mx, my = xs.sum / xs.size, ys.sum / ys.size
      slope = xs.zip(ys).sum { |x, y| (x - mx) * (y - my) } / xs.sum { |x| (x - mx)**2 }
      side = slope.negative? ? -1 : 1
      ends = [-limit, limit].map { |x| [x, my + slope * (x - mx)] }
      cut = ends.map { |x, y| v = y.clamp(-limit, limit); [mx + (v - my) / slope, v] }
      items = [[:line, cut, :n, true], [:dots, xs.zip(ys), :m], [:text, -limit * 0.98 * side, limit * 0.86, yname, :a, side.positive? ? :start : :end], [:text, limit * 0.98 * side, -limit * 0.93, xname, :o, side.positive? ? :end : :start]]
      half = (limit / 2.0).ceil
      given(plot(["Returns", "Returns"], [-limit, limit], [-limit, limit], items, :zero => :both, :ticks => [[-half, "-#{half}%"], [0, "0%"], [half, "#{half}%"]]), *notes)
    end

    # ten months of a stock against the market, with the month in which both fell furthest; a curve through them when it is given
    def far_month(*notes, curve: nil)
      items = [[:level, -0.53, :n, "Stock average"], [:at, 0.27, :n, "Market average"]]
      items << [:line, (0..40).map { |i| v = -3.0 + i * 0.16; [v, curve.(v)] }, :m] if curve
      items += [[:dots, [[2, 1.5], [-1.5, -3.6], [1, 1], [-0.5, -0.4], [1.5, 1.9], [0.5, 0.8], [3, 2], [1.2, 0.9], [-2, -3.4]], :n], [:gap, -2.5, -6, -0.53, :a, nil], [:line, [[-2.5, -6], [0.27, -6]], :o], [:dot, -2.5, -6, :m, ["Month 6", "6"], :down]]
      given(plot(["Stock against the market", "Stock against the market"], [-3.4, 3.8], [-7.6, 3.6], items, :ticks => [[-2.5, "-2.5%"], [3, "3%"]], :xname => ["Market return (%)", "Market (%)"]), *notes)
    end

    # a fund above the line of expected returns, with its alpha and the market risk it took
    def above_line(risk, *notes, xname:, ticks:)
      base = risk / 1.2
      line = ->(v) { 3 + 5 * v / base }
      items = [[:line, [[0, 3], [base * 1.6, line.(base * 1.6)]], :m], [:line, [[risk, 0], [risk, 9]], :o, true], [:gap, risk, 9.2, 11.8, :a, ["Alpha: 3%", "Alpha: 3%"], :left], [:dot, risk, 9, :m, ["Expected for its risk: 9%", "Expected: 9%"], :downright], [:dot, risk, 12, :m, ["Fund: 12%", "Fund: 12%"], :up]]
      given(plot(["Return", "Return"], [0, base * 2], [0, 14.5], items, :ticks => ticks, :xname => xname), *notes)
    end

    # a correlogram: the correlation of a series with itself one, two and more days apart, and the band that chance alone stays in
    def correlogram(lags, band, tones, *notes)
      reach = [lags.map(&:abs).max, band].max * 1.45
      far = lags.size + 0.6
      items = [[:fill, [[0.4, band], [far, band], [far, -band], [0.4, -band]], :m]]
      lags.each_with_index do |v, i|
        items << [:bar, i + 1, [v, 0].max, [v, 0].min, tones[i], 0.16]
        items << [:text, i + 1, v.negative? ? v - reach * 0.15 : v + reach * 0.07, num(v), tones[i], :mid]
      end
      from = plot(["Correlation", "Correlation"], [0.4, far], [-reach, reach], items, :zero => true, :ticks => lags.each_index.map { |i| [i + 1, i.zero? ? ["1 day apart", "1 day"] : "#{i + 1}"] }, :xname => ["Days apart", "Days apart"])
      given(from, *notes, [["Range that chance alone stays in", "Range that chance stays in"], :m, :bar])
    end

    # the money in two stocks against the risk that each of them brings
    def money_and_risk(share, name, total, part)
      a = (share * 100).round
      b = 100 - a
      from = rows(100, [["Money", "Money"], :t, [[a, :b, nil, ["Stock A: #{a}%", "A: #{a}%"]], [b, :p, nil, ["Stock B: #{b}%", "B: #{b}%"]]]],
                  [["Risk (#{name}): #{total}", "#{name[0].upcase}#{name[1..]}: #{total}"], :v, [[50, :a, nil, ["Stock A: #{part}", "A: #{part}"]], [50, :o, nil, ["Stock B: #{part}", "B: #{part}"]]]])
      given(from, [["Part of the risk for each stock: 0.5", "Part of the risk for each: 0.5"], :g])
    end

    # an underwater chart: how far a mix lies below its highest point so far, with the years that count
    def underwater(tone, marks, *notes, level: nil, average: nil)
      line = FELL.each_with_index.map { |v, i| [i + 1, -v] }
      items = [[:fill, line + [[10, 0], [1, 0]], tone], [:line, line, tone == :n ? :m : tone]]
      items << [:level, -level, :o, nil] if level
      items << [:level, -average, :m, nil] if average
      marks.each { |year, mark| items << [:dot, year, -FELL[year - 1], mark] << [:text, year, -FELL[year - 1] - 2.4, num(FELL[year - 1]), mark, :mid] }
      items << [:text, 1, 1.0, ["Highest point so far", "Highest point so far"], :m, :start]
      given(plot(["Points", "Points"], [0.8, 10.2], [-21, 3], items, zero: true, ticks: [[1, "1"], [5, "5"], [10, "10"]], xname: "Year"), *notes)
    end

    # a tree that joins stocks which move together first, with a name under each leaf
    def tree(joins, texts, ticks, *notes)
      items = joins.map { |x1, y1, x2, y2, y| [:line, [[x1, y1], [x1, y], [x2, y], [x2, y2]], :m] }
      given(plot(["Distance", "Distance"], [0.4, 4.6], [0, 1.2], items + texts.map { |x, y, l, tone, at| [:text, x, y, l, tone, at || :mid] }, ticks: ticks), *notes)
    end

    # an indicator under the price, the way a trading screen shows it: the days, the price, the lines below it with
    # their tones, the levels that matter and the shaded zones beyond them
    def under_price(from, price, lines, range, levels, *notes, name:, top: [], more: [], zones: false, zero: false, last: nil, dashed: true, priced: "Price")
      xs = [from - 0.6, from + price.size - 0.4]
      days = ->(list) { list.each_with_index.filter_map { |v, i| [from + i, v] if v } }
      shown = price.compact + top.select { |q| q[0] == :line }.flat_map { |q| q[1].map(&:last) }
      least, most = shown.minmax
      tall = most - least
      up = panel(0) do
        plot(nil, xs, [least - tall * 0.08, most + tall * 0.24], (dashed ? [[:line, days.(price), :m, true]] : []) + top + [[:text, from, most + tall * 0.14, [priced, priced], :m, :start]], :high => s(116, 100), :right => 34)
      end
      items = zones ? [[:fill, [[xs[0], levels.max], [xs[1], levels.max], [xs[1], range[1]], [xs[0], range[1]]], :n], [:fill, [[xs[0], levels.min], [xs[1], levels.min], [xs[1], range[0]], [xs[0], range[0]]], :n]] : []
      items += levels.flat_map { |v| [[:level, v, :m, nil], [:text, xs[1] + (xs[1] - xs[0]) * 0.02, v - (range[1] - range[0]) * 0.035, num(v), :m, :start]] }
      items += more + lines.map { |list, tone| [:line, days.(list), tone] }
      items << [:dot, from + price.size - 1, lines[0][0].last, lines[0][1]] if last
      name = name.map { |l| "#{l}: #{last}" } if last
      items << [:text, from, range[1] + (range[1] - range[0]) * 0.08, name, lines[0] ? lines[0][1] : :m, :start]
      far = from + price.size - 1
      down = panel(up + 10) do
        plot(nil, xs, [range[0], range[1] + (range[1] - range[0]) * 0.2], items, :zero => zero, :high => s(150, 132), :right => 34, :ticks => [[from, ["Start", "Start"]], [(from + far) / 2, ["#{price.size / 2}", "#{price.size / 2}"]], [far, ["Day #{price.size}", price.size.to_s]]])
      end
      given(down, *notes)
    end

    # the moves of the last days in the price line: rises in one tone and falls in another
    def last_moves(from, price, days, rise = :a, fall = :o)
      far = price.size - 1
      ((far - days + 1)..far).map { |i| [:line, [[from + i - 1, price[i - 1]], [from + i, price[i]]], price[i] >= price[i - 1] ? rise : fall] }
    end
  end
end
