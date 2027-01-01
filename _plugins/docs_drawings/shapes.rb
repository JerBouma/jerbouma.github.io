# frozen_string_literal: true

# Building blocks for the drawings: bars, strips, steps, columns, grids and axes
module DocsIllustrations
  class Pen
    # a solid bar with its label in it
    def bar(x, y, wide, high, cls, label = nil, tc: "t", size: @size)
      rect(x, y, wide, high, cls, 3)
      text = label.is_a?(Array) ? label[big? ? 0 : 1] : label
      t(x + wide / 2.0, y + high / 2.0 + size * 0.36 - (text.include?("|") ? size * 0.65 : 0), text, tc, :mid, :size => size) if text
    end

    # a label centred on x that stays inside the frame
    def mid(x, y, label, cls = "t", bold: true)
      text = label.is_a?(Array) ? label[big? ? 0 : 1] : label
      half = text.split("|").map { |l| width_of(l) }.max.to_f * 0.54
      t(x.clamp(half, w - half), y, text, cls, :mid, :bold => bold)
    end

    def brace(x1, x2, y, up: false, cls: "p-m")
      k = up ? -7 : 7
      path("M#{x1} #{y}v#{k}H#{x2}v#{-k}", cls, :width => 1.5)
    end

    # parts of one amount next to each other: [size, class, label inside, label under, its colour]
    def strip(y, high, parts, total: nil, x: 0, wide: w, size: s(17, 14), gap: 2)
      sum = (total || parts.sum { |q| q[0] }).to_f
      parts.reduce(x.to_f) do |at, (v, cls, inside, under, tc)|
        ww = v * wide / sum
        bar(at + gap / 2.0, y, ww - gap, high, cls, inside, :size => size)
        mid(at + ww / 2, y + high + 21, under, tc || "m") if under
        at + ww
      end
    end

    # columns side by side: [value, class, label inside, label under, its colour]
    def cols(base, unit, list, x: 0, wide: w, fill: 0.72, size: s(17, 14))
      slot = wide / list.size.to_f
      ww = slot * fill
      list.each_with_index.map do |(v, cls, inside, under, tc), i|
        cx = x + (i + 0.5) * slot
        bar(cx - ww / 2, v.negative? ? base : base - v * unit, ww, v.abs * unit, cls, inside, :size => size) unless v.zero?
        t(cx, base + 22, under, tc || "m", :mid) if under
        cx
      end
    end

    # steps up and down: [from, to, class, label inside, label under, its colour]
    def steps(base, unit, list, x: 0, wide: w, size: s(17, 14))
      slot = wide / list.size.to_f
      ww = slot * 0.74
      list.each_with_index do |(a, b, cls, inside, under, tc), i|
        x0 = x + i * slot + (slot - ww) / 2
        lo, hi = [a, b].minmax
        bar(x0, base - hi * unit, ww, (hi - lo) * unit, cls, inside, :size => size)
        line(x0 + ww, base - b * unit, x0 + slot, base - b * unit, "s-m thin") if i < list.size - 1
        t(x0 + ww / 2, base + 22, under, tc || "m", :mid) if under
      end
      line(x, base, x + wide, base, "l")
    end

    # count cells in rows of per: a class for each group of cells
    def cells(x, y, size, per, groups, gap: 3)
      i = 0
      groups.each do |count, cls|
        count.times { rect(x + (i % per) * size, y + (i / per) * size, size - gap, size - gap, cls, 2); i += 1 }
      end
      y + (i / per.to_f).ceil * size
    end

    # the two scales of a chart with a line under it
    def axes(left, top, wide, high, xs, ys)
      line(left, top + high, left + wide, top + high, "l")
      [->(v) { left + (v - xs[0]) * wide / (xs[1] - xs[0]).to_f }, ->(v) { top + high - (v - ys[0]) * high / (ys[1] - ys[0]).to_f }]
    end

    def ring(cx, cy, r, parts, inner: 0.6)
      sum = parts.sum { |q| q[0] }.to_f
      parts.reduce(0.0) { |at, (v, cls)| slice(cx, cy, r, at / sum + 0.0025, [(at + v) / sum - 0.0025, 0.9985].min, cls, :inner => r * inner); at + v }
    end

    def tick(x, y, size, cls, width: 4)
      path("M#{x - size * 0.5} #{y}L#{x - size * 0.12} #{y + size * 0.38}L#{x + size * 0.55} #{y - size * 0.45}", cls, :width => width)
    end

    def cross(x, y, size, cls, width: 4)
      k = size * 0.4
      path("M#{x - k} #{y - k}L#{x + k} #{y + k}M#{x + k} #{y - k}L#{x - k} #{y + k}", cls, :width => width)
    end

    # Complete drawings, made of the blocks above. A tone is a colour: a and b are blue, o and p
    # orange, m and n grey, the second of each pair lighter. A part is [value, tone, label, inside, times].
    TONES = { :a => "u-a", :b => "f-a f-more", :o => "u-o", :p => "f-o f-more", :m => "u-m", :n => "f-m f-more",
              :v => "u-v", :w => "f-v f-more", :g => "u-g", :h => "f-g f-more", :y => "u-y", :e => "u-e" }.freeze
    INKS = { :a => "a-t", :b => "a-t", :o => "o-t", :p => "o-t", :m => "m", :n => "m",
             :v => "v-t", :w => "v-t", :g => "g-t", :h => "g-t", :y => "y-t", :e => "e-t" }.freeze

    # the largest size up to most at which a label fits in this width
    def size_in(label, wide, most)
      text = (label.is_a?(Array) ? label[big? ? 0 : 1] : label).to_s
      [most, wide / [width_of(text, 1) * 1.06, 0.1].max].min.round(1)
    end

    # a label over as many lines as it needs in this width
    def wrapped(label, wide)
      text = (label.is_a?(Array) ? s(*label) : label).to_s
      return text if text.include?("|")
      text.split.each_with_object([+""]) { |word, all| width_of("#{all.last} #{word}") * 1.06 > wide && !all.last.empty? ? all << +word : all.last << (all.last.empty? ? word : " #{word}") }.join("|")
    end

    def num(v)
      v.to_s.sub(/\.0\z/, "").sub(/\A(-?\d)(\d{3})\z/, '\1,\2')
    end

    # the label that fits in a bar this wide, or nothing
    def fit(label, wide, size)
      Array(big? ? label : Array(label).last).find { |l| width_of(l) * size / @size.to_f * 1.06 + 4 < wide }
    end

    def segments(y, high, unit, parts, x: 0, size: s(18, 14))
      at = x.to_f
      parts.each do |v, tone, label, inside, times|
        from = at
        (times || 1).times { bar(at + 1, y, v * unit - 2, high, TONES[tone], fit(inside || num(v), v * unit - 2, size), :size => size); at += v * unit }
        yield((from + at) / 2, label, INKS[tone]) if label && block_given?
      end
      at
    end

    # one amount cut into parts
    def share(label, *parts, high: s(76, 66), tone: :t, under: nil)
      brace(1, w - 1, 30, :up => true)
      mid(w / 2, 16, label, ink(tone))
      unit = w / parts.sum { |q| q[0] * (q[4] || 1) }.to_f
      segments(38, high, unit, parts) { |x, l, ink| mid(x, 38 + high + 21, l, ink) }
      return too_small(38 + high + (parts.any? { |q| q[2] } ? 30 : 6), parts, unit) unless under
      brace(1, w - 1, 44 + high)
      mid(w / 2, 70 + high, under[0], ink(under[1]))
      too_small(78 + high, parts, unit)
    end

    # what each part is worth on the books, dashed, and the share of it that counts: [books, counts, tone, label, share]
    def haircut(title, list, high: s(178, 158))
      base, slot = high + 40, w / list.size.to_f
      u = high / list.map { |q| q[0] }.max.to_f
      lab(0, 14, title, :t, :start)
      list.each_with_index do |(book, worth, tone, label, part), i|
        x, wide = i * slot + slot * 0.13, slot * 0.74
        rect(x, base - book * u, wide, book * u, "g", 3)
        bar(x, base - worth * u, wide, worth * u, TONES[tone], num(worth), :size => s(19, 15)) if worth.positive?
        t(x + wide / 2, base - book * u - 8, "#{part} of #{book}", ink(tone), :mid, :size => s(15, 12))
        t(x + wide / 2, base + 22, label, ink(tone), :mid)
      end
      line(0, base, w, base, "l")
      base + 30
    end

    # amounts under each other on one scale: [label, tone, parts, dashed up to, note]
    def rows(total, *list, high: s(56, 50))
      unit = w / total.to_f
      list.each_with_index do |(label, tone, parts, rest, note), i|
        y = 24 + i * (high + 34)
        t(0, y - 10, label, INKS[tone])
        at = segments(y, high, unit, parts)
        rect(at + 1, y, rest * unit - at - 2, high, "g", 3) if rest
        next unless note
        # a note that does not fit in the open part stands after it
        open = rest ? rest * unit - at : w
        long = width_of(note.is_a?(Array) ? s(*note) : note) * 1.06
        if long + 20 <= open then t(at + 14, y + high / 2 + 5, note, "t")
        elsif rest * unit + 12 + long <= w then t(rest * unit + 12, y + high / 2 + 5, note, "t")
        else t(at + open / 2, y + high / 2 + 5, note, "t", :mid, :size => size_in(note, open - 14, size))
        end
      end
      bottom = 24 + list.size * (high + 34) - 28
      too_small(bottom, list.flat_map { |q| q[2] }, unit)
    end

    # a part of a bar that is too small for its name gets it below the bars
    def too_small(bottom, parts, unit)
      lost = parts.select { |v, _, _, inside, _| inside.is_a?(Array) && inside.last =~ /[a-z]/i && fit(inside, v * unit - 2, s(18, 14)).nil? }
      @headed && lost.any? ? given(bottom, *lost.map { |_, tone, _, inside, _| [inside.first, tone, :bar] }.uniq) : bottom
    end

    # one column with its parts from the bottom up
    def stack(label, *parts, high: s(204, 184))
      base, x, wide = high + 18, s(290, 20), s(190, 124)
      unit = high / parts.sum { |q| q[0] }.to_f
      at = base
      parts.each do |v, tone, l, inside|
        h = v * unit
        bar(x, at - h, wide, h - 2, TONES[tone], h > 17 ? inside || num(v) : nil, :size => [s(20, 17), h * 0.62].min)
        t(x + wide + s(24, 14), at - h / 2 + 5, l, INKS[tone])
        at -= h
      end
      big? ? t(x - 16, base - high / 2 + 5, label, "t", :end) : t(x, 12, label, "t")
      line(0, base, w, base, "l")
      base + 8
    end

    # a ring with the whole in the middle
    def donut(centre, *parts)
      r = s(106, 92)
      cx, cy = s(420, 100), r + 8
      sum = parts.sum { |q| q[0] * (q[4] || 1) }.to_f
      ring(cx, cy, r, parts.flat_map { |v, tone, _, _, times| [[v, TONES[tone]]] * (times || 1) })
      t(cx, cy - 2, centre, "t", :mid, :size => s(18, 15))
      at = 0.0
      parts.select { |q| q[2] }.each_with_index do |(v, tone, l, _, times), i|
        a = (at + v * (times || 1) / 2.0) / sum * 2 * Math::PI
        at += v * (times || 1)
        left = big? && Math.sin(a) < -0.05
        big? ? t(cx + (left ? -1 : 1) * (r + 24), cy - Math.cos(a) * r * 0.7 + 5, l, INKS[tone], left ? :end : :start) : t(cx + r + 18, cy - 34 + i * 48, l, INKS[tone])
      end
      2 * r + 16
    end

    # a hundred cells
    def grid(*parts)
      per, z = s(20, 10), s(37, 25)
      x = s(20, 0)
      b = cells(x, 4, z, per, parts.map { |n, tone, _| [n, TONES[tone]] })
      at = 0
      parts.each do |n, tone, l|
        row = (at + n / 2.0) / per
        t(x + per * z + s(20, 8), 4 + z * [row, 0.6].max + 5, l, INKS[tone])
        at += n
      end
      b + 4
    end

    # columns next to each other, each built from parts: [label, tone, parts]
    def pillars(*list, line_at: nil, note: nil, note_at: nil, note_tone: :o, high: s(190, 170))
      base, wide = high + 22, s(170, list.size > 2 ? 74 : 100)
      gap = s(100, list.size > 2 ? 18 : 30)
      top = list.map { |q| q[2].sum { |v, _, _, _, n| v * (n || 1) } }.max.to_f
      unit = high / top
      x = s((w - list.size * (wide + gap)) / 2 - 40, 14)
      list.each_with_index do |(label, tone, parts), i|
        x0, at = x + i * (wide + gap), base
        parts.each { |v, k, _, inside, n| (n || 1).times { bar(x0, at - v * unit, wide, v * unit - 2, TONES[k], v * unit > 19 ? inside || num(v) : nil, :size => [size_in(inside || num(v), wide - 12, s(19, 16)), v * unit * 0.62].min); at -= v * unit } }
        t(x0 + wide / 2, base + 22, label, INKS[tone], :mid)
      end
      line(x, base - line_at * unit - 1, x + list.size * (wide + gap) - gap, base - line_at * unit - 1, "s-m dash") if line_at
      if note
        side = x + list.size * (wide + gap) - gap + s(22, 10)
        text = wrapped(note, w - side)
        t(side, base - note_at * unit + 5 - text.count("|") * (size + 4) / 2.0, text, INKS[note_tone])
      end
      line(0, base, w, base, "l")
      base + 30
    end

    # an amount that goes up and down: [change, tone, label], without a change for what is left,
    # with :new for a separate column from zero, and a text of its own where the number is rounded
    def flow(*list, high: s(196, 178), level: nil)
      return across(*list) if !big? && list.any? { |_, _, label, _| label.is_a?(Array) && label[0] != label[1] }
      at = 0
      tops = [0]
      bars = list.map do |v, tone, label, fresh, text|
        if v.nil? then [0, at, tone, text || num(at), label]
        elsif fresh || at.zero? then tops << v; at = v unless fresh; [0, v, tone, text || num(v), label]
        else from = at; at = (at + v).round(4); tops << at; [from, at, tone, v.positive? ? "+#{text || num(v)}" : text || num(v), label]
        end
      end
      base, unit, slot = high + 22, high / tops.max.to_f, w / bars.size.to_f
      wide = slot * 0.74
      lines = 0
      bars.each_with_index do |(a, b, tone, inside, label), i|
        x0, lo, hi = i * slot + slot * 0.13, *[a, b].minmax
        h = (hi - lo) * unit
        # a level that runs through the middle of a column moves its number below the level
        low = level && (level - (lo + hi) / 2.0).abs * unit < 14 && h > 50
        bar(x0, base - hi * unit, wide, h, TONES[tone], h > 17 && !low ? inside : nil, :size => [s(18, 14), h * 0.62].min)
        t(x0 + wide / 2, base - (lo + level) / 2.0 * unit + 6, inside, "t", :mid, :size => s(18, 14)) if low
        t(x0 + wide / 2, base - hi * unit - 11, inside, INKS[tone], :mid) if h <= 17
        line(x0 + wide, base - b * unit, x0 + slot, base - b * unit, "s-m thin") if bars[i + 1] && !list[i + 1][3]
        name = wrapped(label, slot - 6)
        lines = [lines, name.count("|")].max
        t(x0 + wide / 2, base + 22, name, INKS[tone], :mid)
      end
      line(0, base, w, base, "l")
      base + 30 + lines * (size + 4)
    end

    # the same steps on a phone, from top to bottom, so that each keeps its full label
    def across(*list)
      at, seen = 0, []
      steps = list.map do |v, tone, label, fresh, text|
        if v.nil? then [0, at, tone, text || num(at), label]
        elsif fresh || at.zero? then at = v unless fresh; [0, v, tone, text || num(v), label]
        else from = at; at = (at + v).round(4); [from, at, tone, v.positive? ? "+#{text || num(v)}" : text || num(v), label]
        end.tap { |q| seen.push(q[0], q[1]) }
      end
      lo, hi = [0, *seen].minmax
      names = steps.map { |q| Array(q[4]).first.to_s }
      left = [names.map { |l| width_of(l) }.max * 1.06 + 10, w * 0.46].min
      unit, row = (w - left) / (hi - lo).to_f, 34
      zero = left - lo * unit
      steps.each_with_index do |(a, b, tone, inside, _), i|
        y, from, to = 4 + i * row, *[a, b].minmax.map { |v| zero + v * unit }
        lines = names[i].split.each_with_object([+""]) { |word, all| width_of("#{all.last} #{word}") * 1.06 > left - 6 && !all.last.empty? ? all << +word : all.last << (all.last.empty? ? word : " #{word}") }
        t(0, y + 18 - (lines.size - 1) * 8, lines.join("|"), INKS[tone])
        fits = width_of(inside, 14) + 6 < to - from
        bar(from, y, [to - from, 1.5].max, row - 8, TONES[tone], fits ? inside : nil, :size => 14)
        room = to + 6 + width_of(inside) < w
        t(room ? to + 6 : from - 6, y + 18, inside, INKS[tone], room ? :start : :end) unless fits
        line(zero + b * unit, y + row - 8, zero + b * unit, y + row, "s-m thin") if steps[i + 1] && !list[i + 1][3]
      end
      line(zero, 0, zero, 4 + steps.size * row - 4, "l")
      4 + steps.size * row
    end

    # bars to the left and right of zero, one for each term: [value, tone, label]
    def terms(title, *list)
      row = s(33, 30)
      x = [s(230, 104), list.map { |_, _, l| width_of(l.is_a?(Array) ? s(*l) : l) }.max * 1.06 + 9].max
      pad = [s(62, 42), list.map { |v, _, _| width_of(num(v)) }.max * 1.06 + 14].max
      lo, hi = [0, *list.map(&:first)].minmax
      unit = (w - x - 2 * pad) / (hi - lo).to_f
      zero = x + pad - lo * unit
      lab(0, 14, title, :t, :start)
      list.each_with_index do |(v, tone, l), i|
        y = 28 + i * row
        t(x - 8, y + row / 2 + 1, l, ink(tone), :end)
        rect(v.negative? ? zero + v * unit : zero, y, [v.abs * unit, 1.5].max, row - 8, TONES[tone], 3)
        t(zero + v * unit + (v.negative? ? -8 : 8), y + row / 2 + 1, num(v), ink(tone), v.negative? ? :end : :start)
      end
      line(zero, 24, zero, 28 + list.size * row - 4, "l")
      28 + list.size * row
    end

    # columns that rise or fall: [value, tone, label]
    def series(note, list, size: s(15, 11), high: s(180, 160))
      top, base, slot = list.map { |q| q[0] }.max.to_f, high + 28, w / list.size.to_f
      list.each_with_index do |(v, tone, label), i|
        h = v * high / top
        bar(i * slot + slot * 0.08, base - h, slot * 0.84, h, TONES[tone], h > 17 ? fit(num(v), slot * 0.84, size) : nil, :size => size)
        t((i + 0.5) * slot, base + 20, label, INKS[tone], :mid, :bold => tone == :o) if label
      end
      falling = list.first[0] > list.last[0]
      t(falling ? w : 0, s(16, 14), note, "t", falling ? :end : :start)
      line(0, base, w, base, "l")
      base + 28
    end

    # a bar with one part drawn again in detail below it
    def zoom(label, tone, first, rest, parts, high: s(56, 50))
      t(0, 14, label, INKS[tone])
      unit = w / (first[0] + rest[0]).to_f
      segments(24, high, unit, [first, rest])
      y = 24 + high + s(44, 40)
      shape([[1, 26 + high], [first[0] * unit - 1, 26 + high], [w - 1, y - 2], [1, y - 2]], first[1] == :o ? "f-o" : "f-a")
      segments(y, high, w / parts.sum { |q| q[0] * (q[4] || 1) }.to_f, parts) { |x, l, ink| mid(x, y + high + 21, l, ink) }
      y + high + 30
    end

    # names on the left, bars on the right, largest first
    def ranking(list, total_label)
      row, x = s(35, 32), s(230, 112)
      unit = (w - x - [s(60, 34), width_of(num(list.max_by { |q| q[0] }[0])) * 1.06 + 12].max) / list.map { |q| q[0] }.max.to_f
      list.each_with_index do |(v, tone, l), i|
        y = 26 + i * row
        t(x - 12, y + row / 2 + 1, l, INKS[tone], :end)
        rect(x, y, v * unit, row - 8, TONES[tone], 3)
        t(x + v * unit + 10, y + row / 2 + 1, num(v), INKS[tone])
      end
      t(x, 14, total_label, "t")
      26 + list.size * row
    end

    STROKES = { :b => "a", :p => "o", :w => "v", :h => "g", :n => "m" }.freeze # thin lines: a light tone takes its dark one
    PENS = { :a => "p-a", :b => "p-a", :o => "p-o", :p => "p-o", :m => "p-m", :n => "p-m", :t => "p-t",
             :v => "p-v", :w => "p-v", :g => "p-g", :h => "p-g", :y => "p-y", :e => "p-e" }.freeze
    FILLS = { :a => "f-a", :b => "f-a", :o => "f-o", :p => "f-o", :m => "f-m", :n => "f-m",
              :v => "f-v", :w => "f-v", :g => "f-g", :h => "f-g", :y => "f-y", :e => "f-e" }.freeze

    def ink(tone)
      INKS[tone] || "t"
    end

    # a label that stays inside the drawing
    def lab(x, y, label, tone = :t, at = :mid, bold: true, size: @size)
      return @untitled = true if @headed && x.zero? && y == 14 && tone == :t && at == :start
      label = s(*label) if label.is_a?(Array)
      wide = label.to_s.split("|").map { |l| width_of(l, size) * 1.06 }.max.to_f
      left = { :start => x, :mid => x - wide / 2, :end => x - wide }[at].clamp(0, [w - wide, 0].max)
      t(left + { :start => 0, :mid => wide / 2, :end => wide }[at], y, label, ink(tone), at, :bold => bold, :size => size)
    end

    # The axis of a column graph, and whether every column has its number. Without room for all numbers
    # on a phone or a wide screen the graph needs an axis, which is left out where the numbers do fit
    def column_axis(values, range, unit, size, show = true, pad: false)
      fit = lambda do |wide, high|
        slot = wide / values.size.to_f
        values.compact.reject(&:zero?).all? { |v| width_of("#{num(v)}#{unit}", high) * 1.06 < slot * 1.1 }
      end
      every = show && fit.(w - (pad ? s(200, 64) : 0), size)
      return [nil, every] if show && fit.(340 - (pad ? 64 : 0), 11) && every
      axis = next_axis(range)
      [every ? nil : axis, every]
    end

    # columns above and below zero. tones is one tone or one for each value, nil leaves a gap, under is the tone of the labels, levels are [value, tone, label], notes [part of the width, value, label, tone, at]
    def signed(title, values, tones, labels: nil, levels: [], notes: [], unit: "", show: true, high: s(176, 156), size: s(15, 11), under: nil, xname: nil)
      tones = [tones] * values.size if tones.is_a?(Symbol)
      lo, hi = [0, *values.compact, *levels.map(&:first)].minmax
      axis, every = column_axis(values, [lo, hi], unit, size, show)
      from = axis ? axis[:room] : 0
      room = 20
      top = (title ? 26 : 4) + (hi.positive? || values.compact.any?(&:zero?) ? room : 6)
      top = axis[:lines].size * (@size + 4) + s(18, 16) if axis
      u = high / (hi - lo).to_f
      y = ->(v) { top + (hi - v) * u }
      slot = (w - from) / values.size.to_f
      bottom = y.(lo) + (lo.negative? && !axis ? room : 0)
      axis ? axis_of(axis, from, top, y.(lo), y) : title && lab(0, 14, title, :t, :start)
      hits = { :segs => [[from, y.(0), w, y.(0)], *levels.map { |l| [from, y.(l[0]), w, y.(l[0])] }], :dots => [] }
      hits[:segs] << [from, top, from, y.(lo)] if axis
      taken = title && !axis ? [box_of(0, 14, title.is_a?(Array) ? s(*title) : title, :start)] : []
      values.each_with_index do |v, i|
        next if v.nil?
        inside = false
        x, h = from + i * slot + slot * 0.1, v.abs * u
        bar(x, v.positive? ? y.(v) : y.(0), slot * 0.8, h, TONES[tones[i]]) unless v.zero?
        label = "#{num(v)}#{unit}"
        at = v.negative? ? y.(v) + size + 2 : y.(v) - 6
        # a level that would run through the number moves it inside its column, or past the level
        free = ->(spot) { levels.none? { |l| (spot - size * 0.35 - y.(l[0])).abs < size * 0.35 + 4 } }
        unless free.(at)
          within = v.negative? ? y.(v) - 7 : y.(v) + size + 5
          inside = h > size + 12 && width_of(label, size) * 1.06 + 4 < slot * 0.8 && free.(within)
          at = inside ? within : (0..40).map { |i| at + (v.negative? ? i : -i) }.find(&free) || at
        end
        hits[:segs].push([x, y.(0), x, y.(v)], [x, y.(v), x + slot * 0.8, y.(v)], [x + slot * 0.8, y.(v), x + slot * 0.8, y.(0)])
        if every
          t((x + slot * 0.4).clamp(width_of(label, size) * 0.53, w - width_of(label, size) * 0.53), at, label, inside ? "t" : ink(tones[i]), :mid, :size => size)
          taken << box_of(x + slot * 0.4, at, label, :mid, :size => size)
        end
        l = labels && labels[i] or next
        t(from + (i + 0.5) * slot, bottom + 18, l, ink(under || tones[i]), :mid, :bold => labels.size < 8)
      end
      line(from, y.(0), w, y.(0), "l")
      levels.each { |v, tone, l, at| line(from, y.(v), w, y.(v), "s-#{STROKES[tone.to_sym] || tone} dash") }
      texts = levels.select { |q| q[2] }.map { |v, tone, l, at| [at == :start ? from + (axis ? clear[0] : 0) : w, y.(v) + (v.negative? ? clear[0] + size : -clear[0] - 1), l, tone, at || :end] }
      settle(texts + notes.map { |fx, v, l, tone, at| [from + fx * (w - from), y.(v), l, tone, at || :mid] }, hits, taken, [axis ? from + clear[0] : 0, axis ? 6 : 0, w, bottom + 2])
      lines = labels ? labels.compact.map { |l| (l.is_a?(Array) ? s(*l) : l).to_s.count("|") }.max.to_i : 0
      named(bottom + (labels ? 26 + lines * (size + 8) : 6), xname, labels)
    end

    # what the numbers under the columns count, below them on the right. Returns where the drawing ends
    def named(bottom, xname, labels = true)
      return bottom unless xname
      lab(w, bottom + (labels ? 12 : 14), xname, :m, :end, :bold => false)
      bottom + 18
    end

    # columns of two parts, one per period: list is [first, second, counts?, label]. Periods that do not count are grey
    def stacked(title, list, tones: %i[a o], names: nil, high: s(168, 150), xname: nil)
      sums = list.map { |a, b, *| [[a, 0].min + [b, 0].min, [a, 0].max + [b, 0].max] }
      lo, hi = [sums.map(&:first).min, 0].min, [sums.map(&:last).max, 0].max
      u = high / (hi - lo).to_f
      axis = next_axis([lo, hi])
      left = axis ? axis[:room] : 0
      top = axis ? axis[:lines].size * (size + 4) + s(18, 16) : 28
      y = ->(v) { top + (hi - v) * u }
      slot = (w - left) / list.size.to_f
      axis ? axis_of(axis, left, top, y.(lo), y) : lab(0, 14, title, :t, :start)
      list.each_with_index do |(a, b, counts, label), i|
        up = down = 0
        [[a, tones[0]], [b, tones[1]]].each_with_index do |(v, tone), k|
          next if v.zero?
          from = v.positive? ? up : down
          shown = big? && counts && v.abs * u > 15 && slot * 0.76 > width_of(num(v.round(1)), s(15, 11))
          bar(left + i * slot + slot * 0.12, y.([from, from + v].max), slot * 0.76, v.abs * u - (k.zero? ? 1.5 : 0), TONES[counts ? tone : :n], shown ? num(v.round(1)) : nil, :size => s(15, 11))
          v.positive? ? up += v : down += v
        end
        t(left + (i + 0.5) * slot, y.(lo) + 18, label, counts ? "t" : "m", :mid, :bold => counts) if label
      end
      line(left, y.(0), w, y.(0), "l")
      named(y.(lo) + (list.any? { |x| x[3] } ? 24 : 6), xname, list.any? { |x| x[3] })
    end

    # What a drawing says under itself. The value of a term of the formula stands in the table under the
    # drawing (DocsValueTable), so here remain the samples of lines and bars, and what is no term
    def given(from, *items)
      items = items.reject { |label, _, sample| !sample && @terms && Array(label).first.to_s.match?(/\ANo dividends?\z/) }
      kept = items.reject { |label, tone, sample| !sample && @terms&.include?(ink(tone)) && Array(label).first.to_s.match?(/: [^ ]*\d|\A[-+]?[\d.,]+%?( \w+)?\z/) }
      kept.empty? ? from + 4 : legend(from, *kept)
    end

    # the labels of a picture in a line under it, for one that has no values to list. items are [label, tone],
    # with :line, :dash, :bar or :dot for a sample of the shape that the label names
    def legend(from, *items)
      x, y = 0, from + 22
      items.each do |label, tone, sample|
        mark = { nil => 0, :line => 30, :dash => 30, :bar => 20, :dot => 18 }.fetch(sample)
        # a phone gets the full wording too, when that fits on a line
        label = label.find { |l| width_of(l) * 1.06 + mark <= w } || label.last if label.is_a?(Array)
        wide = width_of(label) * 1.06 + mark
        x, y = 0, y + s(22, 18) if x.positive? && x + wide > w
        case sample
        when :line, :dash then path("M#{x.round(1)} #{y - 5}h22", "#{PENS[tone]}#{' p-dash' if sample == :dash}", :width => sample == :dash ? 2 : 3)
        when :bar then rect(x, y - 11, 13, 13, TONES[tone], 2)
        when :dot then circle(x + 6, y - 5, 5.5, TONES[tone])
        end
        lab(x + mark, y, label, tone, :start)
        x += wide + s(26, 14)
      end
      y + 8
    end

    # a curve with its slope at one point
    def slope_at(title, xs, function, at, label, tone, place: :upleft, run: 0.32, room: 0.14, **rest)
      values = (0..60).map { |i| function.(xs[0] + (xs[1] - xs[0]) * i / 60.0) }
      lo, hi = values.minmax
      pad = (hi - lo) * room
      step = (xs[1] - xs[0]) / 2000.0
      near = [at, xs[0] + step].max
      slope = (function.(near + step) - function.(near - step)) / (2 * step)
      line = [-1, 1].map { |side| v = (at + side * run * (xs[1] - xs[0])).clamp(*xs); [v, function.(at) + slope * (v - at)] }
      line = line.map { |v, height| inside = height.clamp(lo - pad, hi + pad); [slope.zero? ? v : at + (inside - function.(at)) / slope, inside] }
      plot(title, xs, [lo - pad, hi + pad], [[:line, line, :m, true], [:line, function, tone], [:dot, at, function.(at), tone, label, place]], **rest)
    end

    # a plot. xs and ys are the ranges, items are drawn in order:
    # [:line, points, tone, dash], [:fill, points, tone], [:dots, points, tone], [:dot, x, y, tone, label, place]
    # [:level, y, tone, label, at], [:at, x, tone, label], [:gap, x, y1, y2, tone, label, place], [:text, x, y, label, tone, at]
    # A function instead of points is sampled over the range, under takes [:under, function, from, to, tone]
    def plot(title, xs, ys, items, ticks: [], xname: nil, high: s(196, 172), right: 0, left: 0, zero: false, axis: nil)
      top = title ? 30 : 10
      axis = axis ? drawn_axis(*axis, ys) : next_axis(ys)
      from = (left.is_a?(Array) ? s(*left) : left) + (axis ? axis[:room] : 0)
      wide = w - (right.is_a?(Array) ? s(*right) : right) - from
      top = axis[:lines].size * (size + 4) + s(18, 16) if axis
      # a dot at either end stays clear of the axis and of the edge
      spots = items.flat_map { |kind, *q| kind == :dot ? [q[0]] : kind == :dots && q[0].is_a?(Array) ? q[0].map(&:first) : [] }
      unit = (xs[1] - xs[0]) / wide.to_f
      first = axis && spots.any? { |v| v - xs[0] < 10 * unit } ? s(14, 11) : 0
      last = from + wide > w - 4 && spots.any? { |v| xs[1] - v < 6 * unit } ? s(8, 6) : 0
      x = ->(v) { from + first + (v - xs[0]) * (wide - first - last) / (xs[1] - xs[0]).to_f }
      y = ->(v) { top + (ys[1] - v) * high / (ys[1] - ys[0]).to_f }
      sample = ->(f, a, b) { (0..80).map { |i| v = a + (b - a) * i / 80.0; [v, f.(v)] } }
      points = ->(q) { (q.respond_to?(:call) ? sample.(q, *xs) : q).map { |a, b| [x.(a), y.(b)] } }
      axis ? axis_of(axis, from, top, y.(ys[0]), y) : title && lab(0, 14, title, :t, :start)
      base = y.(ys[0])
      line(from, base, from + wide, base, "l")
      line(from, y.(0), from + wide, y.(0), "s-m thin") if zero
      line(x.(0), top, x.(0), base, "s-m thin") if zero == :both
      hits = { :segs => [[from, base, from + wide, base]], :dots => [] }
      hits[:segs] << [from, top, from, base] if axis
      hits[:segs] << [from, y.(0), from + wide, y.(0)] if zero
      hits[:segs] << [x.(0), top, x.(0), base] if zero == :both
      labels = []
      solid = ->(at) { at.each_cons(2) { |(a, b), (c, d)| hits[:segs] << [a, b, c, d] } }
      block = ->(x1, y1, x2, y2) { solid.([[x1, y1], [x2, y1], [x2, y2], [x1, y2], [x1, y1]]) }
      place = lambda do |px, py, label, tone, where|
        dx, dy, at = { :up => [0, -11, :mid], :down => [0, 21, :mid], :right => [11, 5, :start], :left => [-11, 5, :end], :upleft => [-9, -9, :end], :upright => [9, -9, :start], :downright => [9, 18, :start], :downleft => [-9, 18, :end] }[where || :up]
        labels << [px + dx, py + dy, label, tone, at]
      end
      items.each do |kind, *q|
        case kind
        when :line then solid.(points.(q[0])); path(poly(points.(q[0])), "#{PENS[q[1]]}#{' p-dash' if q[2]}", :width => q[2] ? 2 : 3)
        when :fill then shape(points.(q[0]), FILLS[q[1]])
        when :block then solid.(points.(q[0])); shape(points.(q[0]), TONES[q[1]])
        when :cloud # hundreds of thin paths over each other, darkest where most of them pass: paths, tone, shares of x
          q[0].each_slice(50) do |some|
            d = some.map do |values|
              spots = values.each_with_index.map { |v, i| [x.(q[2][i]).round, y.(v).round] }
              "M#{spots[0].join(' ')}l#{spots.each_cons(2).map { |(a, b), (e, f)| "#{e - a} #{f - b}" }.join(' ').gsub(' -', '-')}"
            end
            out << %(<path d="#{d.join}" class="#{PENS[q[1]]}" style="stroke-width:#{s(0.8, 0.6)};opacity:.13"/>)
          end
        when :under then shape([[x.(q[1]), base], *points.(sample.(q[0], q[1], q[2])), [x.(q[2]), base]], FILLS[q[3]])
        when :dots then points.(q[0]).each { |a, b| hits[:dots] << [a, b, s(6, 4.5)]; circle(a, b, s(6, 4.5), TONES[q[1]]) }
        when :dot then hits[:dots] << [x.(q[0]), y.(q[1]), s(7, 5.5)]; circle(x.(q[0]), y.(q[1]), s(7, 5.5), TONES[q[2]]); place.(x.(q[0]), y.(q[1]), q[3], q[2], q[4]) if q[3]
        when :level then solid.([[from, y.(q[0])], [from + wide, y.(q[0])]]); line(from, y.(q[0]), from + wide, y.(q[0]), "s-#{STROKES.fetch(q[1], q[1])} dash"); labels << [q[3] == :start ? from : from + wide, y.(q[0]) - clear[0] - 2, q[2], q[1], q[3] || :end] if q[2]
        when :at then solid.([[x.(q[0]), top], [x.(q[0]), base]]); line(x.(q[0]), top, x.(q[0]), base, "s-#{STROKES.fetch(q[1], q[1])} dash"); lab(x.(q[0]), base + 20, q[2], q[1]) if q[2]
        when :gap then solid.([[x.(q[0]), y.(q[1])], [x.(q[0]), y.(q[2])]]); line(x.(q[0]), y.(q[1]), x.(q[0]), y.(q[2]), "s-#{STROKES.fetch(q[3], q[3])}"); place.(x.(q[0]), (y.(q[1]) + y.(q[2])) / 2, q[4], q[3], q[5] || :right) if q[4]
        when :text then labels << [x.(q[0]), y.(q[1]), q[2], q[3] || :t, q[4] || :mid]
        when :bar then half = wide * (q[4] || 0.36) / (xs[1] - xs[0]); block.(x.(q[0]) - half, y.(q[1]), x.(q[0]) + half, y.(q[2])); bar(x.(q[0]) - half, y.([q[1], q[2]].max), half * 2, [(y.(q[1]) - y.(q[2])).abs, 1.5].max, TONES[q[3]])
        when :candle # day, open, high, low, close, tone
          half = wide * 0.32 / (xs[1] - xs[0])
          block.(x.(q[0]) - half, y.(q[2]), x.(q[0]) + half, y.(q[3]))
          line(x.(q[0]), y.(q[2]), x.(q[0]), y.(q[3]), "s-#{STROKES.fetch(q[5], q[5])}")
          bar(x.(q[0]) - half, y.([q[1], q[4]].max), half * 2, [(y.(q[1]) - y.(q[4])).abs, 2].max, TONES[q[5]])
        when :volume # the volume of each day along the bottom, in a quarter of the height: days, values, tones
          most = q[1].max.to_f
          q[0].each_with_index { |v, i| h = high * 0.26 * q[1][i] / most; bar(x.(v) - wide * 0.34 / (xs[1] - xs[0]), base - h, wide * 0.68 / (xs[1] - xs[0]), h, TONES[q[2].is_a?(Array) ? q[2][i] : q[2]]) }
        end
      end
      taken = axis ? axis[:lines].each_with_index.map { |l, i| box_of(0, 14 + i * (size + 4), l, :start, :bold => false) } : []
      settle(labels, hits, taken, [axis ? from + clear[0] : 0, axis ? 6 : 2, w, base - clear[0]])
      ticks.each { |v, l| lab(x.(v), base + s(21, 20), l, :m, x.(v) < 10 ? :start : x.(v) > w - 10 ? :end : :mid, :bold => false) }
      marked = ticks.any? || items.any? { |q| q[0] == :at && q[3] }
      lab(from + wide, base + (marked ? 38 : 20), xname, :m, :end, :bold => false) if xname
      base + (marked && xname ? 46 : marked || xname ? 28 : 6)
    end

    # The vertical axis of the next graph on the page, from the entry's yaxis: "Return | %" is its name and the
    # unit of its numbers, which come from the range unless they are given ("Rank | 1, 5, 10"). "none" is for a
    # graph whose height says nothing. Several graphs take a list
    def next_axis(ys)
      spec = @axes.is_a?(Array) ? @axes[@graph.to_i] : @axes
      @graph = @graph.to_i + 1
      DocsIllustrations::GRAPHS[@page] = [DocsIllustrations::GRAPHS[@page].to_i, @graph].max
      return if spec.nil? || spec == "none"
      name, unit = spec.split("|").map(&:strip)
      marks = unit.split(",").map { |m| v, l = m.strip.split("="); [v.to_f, l || v] } if unit.to_s.match?(/[,=]/)
      drawn_axis(name, marks || (unit == "-" ? [] : axis_marks(ys, unit.to_s)), "m", ys)
    end

    # name, marks ([value, label], or nil for round numbers in the range) and the colour of the name
    def drawn_axis(name, marks, ink, ys)
      marks ||= axis_marks(ys, "")
      lines = name.split.each_with_object([+""]) do |word, all|
        !all.last.empty? && width_of("#{all.last} #{word}") > w ? all << +word : all.last << (all.last.empty? ? word : " #{word}")
      end
      { :lines => lines, :marks => marks, :ink => ink, :room => marks.empty? ? 2 : marks.map { |_, l| width_of(l) }.max + 10 }
    end

    def axis_marks(ys, unit)
      span = (ys[1] - ys[0]).to_f
      unit_step = 10**Math.log10(span / 4).floor
      step = [1, 2, 5, 10].map { |m| m * unit_step }.find { |m| span / m <= 5.6 }
      digits = [0, 1, 2, 3, 4, 5].find { |n| (step.round(n) - step).abs < step * 1e-6 } || 5
      (((ys[0] + span * 0.01) / step).ceil..((ys[1] + span * 0.02) / step).floor).map do |i|
        v = i * step
        text = format("%.#{digits}f", v.abs).sub(/\A(\d+)(\d{3})(?=\.|\z)/, '\1,\2')
        sign = v.negative? ? "-" : ""
        [v, unit == "$" ? "#{sign}$#{text}" : "#{sign}#{text}#{unit}"]
      end
    end

    def axis_of(axis, from, top, base, y)
      axis[:lines].each_with_index { |l, i| text(0, 14 + i * (size + 4), l, :cls => axis[:ink]) }
      axis[:marks].each do |v, l|
        line(from - 4, y.(v), from, y.(v), "l")
        text(from - 8, y.(v) + size * 0.35, l, :cls => "m", :anchor => "end")
      end
      line(from, top, from, base, "l")
    end

    # one of several drawings under each other, y is where it starts. Returns where it ends
    def panel(y)
      before, headed, untitled = @out, @headed, @untitled
      @out, @headed = +"", true
      high = yield
      @out = before << %(<g transform="translate(0 #{y.round(1)})">#{@out}</g>)
      @headed, @untitled = headed, untitled
      y + high
    end

    # a scale with marks: [value, tone, label, :up or :down], and spans in colour: [from, to, tone, label]
    def ruler(title, from, to, marks, spans: [], ends: true)
      y = s(74, 72)
      x = ->(v) { 10 + (v - from) * (w - 20) / (to - from).to_f }
      lab(0, 14, title, :t, :start) if title
      rect(0, y, w, 26, "u-m", 3)
      spans.each { |a, b, tone, l| bar(x.(a), y, x.(b) - x.(a), 26, TONES[tone]); lab((x.(a) + x.(b)) / 2, y + 18, l, :t) if l }
      marks.each do |v, tone, l, side|
        up = side != :down
        line(x.(v), up ? y - 12 : y, x.(v), up ? y + 26 : y + 38, "s-#{{ :m => 't', :b => 'a', :p => 'o', :w => 'v', :h => 'g', :n => 'm' }.fetch(tone, tone)}")
        lab(x.(v), up ? y - 18 - (l.is_a?(Array) ? s(*l) : l).count("|") * (@size + 4) : y + 54, l, tone)
      end
      y + (marks.any? { |q| q[3] == :down } ? 62 : 32)
    end

    # rectangles whose width and height both count: [width, height, tone, inside, under]
    def areas(title, *list, high: s(190, 168))
      top = title ? 30 : 6
      u, v = (w - 8.0 * (list.size - 1)) / list.sum { |q| q[0] }, high / list.map { |q| q[1] }.max.to_f
      lab(0, 14, title, :t, :start) if title
      x = 0
      list.each do |wide, tall, tone, inside, under, ink, cap|
        low = tall - (cap ? cap[0] : 0)
        fits = size_in(inside, wide * u - 8, size)
        bar(x, top + high - low * v, wide * u, low * v, TONES[tone], fits < 10 ? nil : inside, :size => fits)
        lab(x + wide * u / 2, top + high - tall * v - 7, inside, tone) if fits < 10 # a bar too narrow for its number
        bar(x, top + high - tall * v, wide * u, cap[0] * v - 2, TONES[cap[1]], cap[2]) if cap
        lab(x + wide * u / 2, top + high + 21, under, ink || tone)
        x += wide * u + 8
      end
      line(0, top + high, w, top + high, "l")
      top + high + 29
    end

    # the slope and the hump of a fitted yield curve, at a maturity in years
    def slope(tau)
      ->(m) { m < 0.01 ? 1.0 : (1 - Math.exp(-m / tau.to_f)) / (m / tau.to_f) }
    end

    def hump(tau)
      ->(m) { slope(tau).(m) - Math.exp(-m / tau.to_f) }
    end

    # the height of a bell curve
    def bell(mean, sd)
      ->(v) { Math.exp(-0.5 * ((v - mean) / sd.to_f)**2) }
    end
  end
end
