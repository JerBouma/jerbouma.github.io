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
  end
end
