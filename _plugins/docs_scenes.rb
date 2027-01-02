# frozen_string_literal: true

require_relative "docs_illustrations"

# Drawings that show how a metric works, next to the bars, columns and lines of
# docs_illustrations.rb: money going round, a beam in balance, a crowd of people, a price tree.
module DocsIllustrations
  SCENES = %w[areas laps grid tree waves sheet flow dotplot beam candles payoff zones
              stair saw engine days split bridge cushion change seats plane chain equal mosaic checks day].freeze

  class Pen
    def circle(x, y, r, cls)
      out << %(<circle cx="#{x.round(1)}" cy="#{y.round(1)}" r="#{r.round(1)}" class="#{cls}"/>)
    end

    def path(d, cls, width: nil)
      out << %(<path d="#{d}" class="#{cls}"#{%( style="stroke-width:#{width.round(1)}") if width}/>)
    end

    def poly(points)
      points.map.with_index { |(x, y), i| "#{i.zero? ? 'M' : 'L'}#{x.round(1)} #{y.round(1)}" }.join(" ")
    end

    # an arrowhead at a point, turned by an angle in degrees
    def head(x, y, angle, cls, size = 7)
      out << %(<path d="M0 0L#{-size * 1.5} #{-size}L#{-size * 1.5} #{size}Z" transform="translate(#{x.round(1)} #{y.round(1)}) rotate(#{angle.round(1)})" class="#{cls}"/>)
    end

    # the distance between two heights, with a label beside it
    def span(x, y1, y2, label, cls: "o", side: 1, value: nil)
      line(x, y1, x, y2, "s-#{cls}")
      line(x - 5, y1, x + 5, y1, "s-#{cls}")
      line(x - 5, y2, x + 5, y2, "s-#{cls}")
      mid = (y1 + y2) / 2 + size * 0.35
      anchor = side.positive? ? "start" : "end"
      text(x + side * 11, value ? mid - size * 0.6 : mid, label, :cls => "#{cls}-t", :anchor => anchor, :bold => true)
      text(x + side * 11, mid + size * 0.75, value, :cls => "#{cls}-t", :anchor => anchor, :bold => true) if value
    end

    def lines(x, y, words, **opts)
      Array(words).each_with_index { |w, i| text(x, y + i * (size + 4), w, **opts) }
    end
  end

  module_function

  # Layers on top of each other over time: what a price is made of
  def areas(pen, spec)
    c = spec["areas"]
    top = 34
    height = pen.big? ? 230 : 190
    right = pen.big? ? 150 : 92
    w = pen.w - right
    n = c["layers"].first["values"].size
    totals = Array.new(n) { |i| c["layers"].sum { |l| l["values"][i] } }
    low, high = c["from"], totals.max
    py = ->(v) { top + (high - v) * height / (high - low).to_f }
    px = ->(i) { i * w / (n - 1).to_f }
    under = Array.new(n, low)
    c["layers"].each_with_index do |l, k|
      over = Array.new(n) { |i| (k.zero? ? 0 : under[i]) + l["values"][i] }
      pen.path(pen.poly(over.each_with_index.map { |v, i| [px.(i), py.(v)] } + (0...n).to_a.reverse.map { |i| [px.(i), py.(under[i])] }) + "Z", "f-#{l['color']}")
      mid = (py.(over.last) + py.(under.last)) / 2 + pen.size * 0.35
      pen.text(w + 14, mid, pen.pick(l, "label"), :cls => l["color"] == "m" ? "m" : "#{l['color']}-t", :bold => true)
      under = over
    end
    pen.path(pen.poly(totals.each_with_index.map { |v, i| [px.(i), py.(v)] }), "p-#{c['line'] || 'a'}", :width => 3)
    Array(c["dots"]).each do |d|
      x, y = px.(d["at"]), py.(totals[d["at"]])
      pen.circle(x, y, 5.5, "#{c['line'] || 'a'}-t")
      _, anchor = pen.place(x, d["label"])
      pen.text(x, d["at"].zero? ? y + pen.size + 12 : y - 14, pen.pick(d, "label"), :anchor => d["at"].zero? ? "start" : anchor == "start" ? "start" : "middle", :bold => true)
    end
    axis(pen, c["below"], w / (n - 1).to_f, top + height + 6)
  end

  # Money that goes round between two parties, one ring per round
  def laps(pen, spec)
    c = spec["laps"]
    rounds = c["rounds"]
    gap = pen.big? ? 42 : 34
    ry = pen.big? ? 62 : 52
    rx = pen.big? ? 235 : 92
    cx = pen.w / 2.0
    cy = 22 + ry + gap * (rounds.size - 1) + (pen.big? ? 6 : 40)
    rounds.each_with_index do |r, i|
      a, b = rx + (gap * i * 0.8), ry + gap * i
      pen.path("M#{(cx - a).round(1)} #{cy}A#{a} #{b} 0 0 1 #{(cx + a).round(1)} #{cy}", "p-o", :width => pen.big? ? 8 : 6)
      pen.path("M#{(cx + a).round(1)} #{cy}A#{a} #{b * 0.8} 0 0 1 #{(cx - a).round(1)} #{cy}", "p-m p-dash")
      # the arrowhead sits on the ring, two thirds of the way over
      at = Math::PI * 0.27
      pen.head(cx + a * Math.cos(at) + 6, cy - b * Math.sin(at) + 3, Math.atan2(b * Math.cos(at), a * Math.sin(at)) * 180 / Math::PI, "o-t", pen.big? ? 11 : 9)
      pen.head(cx - 6, cy + b * 0.8, 180, "m-t", 5)
      label = pen.pick(r, "label")
      wide = pen.width_of(label) + 18
      pen.rect(cx - wide / 2, cy - b - 12, wide, 24, "bg", 12)
      pen.text(cx, cy - b + 5, label, :anchor => "middle", :cls => "o-t", :bold => true)
    end
    span = gap * (rounds.size - 1)
    [[-1, c["left"]], [1, c["right"]]].each do |side, name|
      half = pen.big? ? 62 : 44
      x = cx + side * (rx + span / 2.0)
      pen.rect(x - half, cy - 21, half * 2, 42, "node", 21)
      pen.text(x, cy + 5, name, :anchor => "middle", :bold => true)
    end
    pen.lines(cx, cy - 4, pen.pick(c, "middle"), :anchor => "middle", :cls => "a-t", :bold => true)
    if pen.big?
      pen.lines(0, 30, c["note"], :cls => "m")
      pen.lines(pen.w, 30, c["total"], :cls => "o-t", :anchor => "end", :bold => true)
    else
      pen.lines(0, 14, c["total"].join(": ").sub(": Nominal GDP", ", nominal GDP"), :cls => "o-t", :bold => true)
    end
    cy + (ry + span) * 0.8 + 16
  end

  # A crowd of squares or people, coloured by group; gap leaves room before a group that doesn't count
  def grid(pen, spec)
    c = spec["grid"]
    per = pen.big? ? c["per_row"] : c["per_row_short"]
    person = c["shape"] == "person"
    slot = [pen.w / per.to_f, person ? 40 : 46].min
    high = person ? slot * 1.28 : slot
    y = 0
    c["groups"].chunk_while { |_, b| !b["apart"] }.each do |groups|
      y += 14 if y.positive?
      x = 0
      groups.each do |g|
        label = pen.pick(g, "label")
        width = pen.width_of(label) + 34
        if x.positive? && x + width > pen.w
          x = 0
          y += pen.size + 8
        end
        pen.rect(x, y + 4, 12, 12, "u-#{g['color']}", 3)
        pen.text(x + 19, y + 15, label, :cls => g["color"] == "m" ? "m" : "t", :bold => true)
        x += width
      end
      y += 28
      cells = groups.flat_map { |g| [g["color"]] * g["count"] }
      cells.each_with_index do |color, i|
        x0 = (i % per) * slot
        y0 = y + (i / per) * high
        if c["shape"] == "coin"
          pen.circle(x0 + slot / 2, y0 + slot / 2, slot * 0.4, "u-#{color}")
          pen.circle(x0 + slot / 2, y0 + slot / 2, slot * 0.29, "inner")
        elsif person
          m = x0 + slot / 2
          r = slot * 0.17
          pen.circle(m, y0 + r + 2, r, "u-#{color}")
          b = slot * 0.3
          t = y0 + 2 * r + 5
          pen.path("M#{(m - b).round(1)} #{(y0 + high - 5).round(1)}V#{(t + b).round(1)}a#{b.round(1)} #{b.round(1)} 0 0 1 #{(2 * b).round(1)} 0V#{(y0 + high - 5).round(1)}Z", "u-#{color}")
        else
          pen.rect(x0 + 2, y0 + 2, slot - 4, slot - 4, "u-#{color}", 5)
        end
      end
      y += (cells.size / per.to_f).ceil * high
    end
    y + 6
  end

  # A price that can move to several values, each with what the option is worth there
  def tree(pen, spec)
    c = spec["tree"]
    steps = c["steps"]
    bw, bh = pen.big? ? [168, 58] : [92, 48]
    most = steps.map(&:size).max
    slot = pen.big? ? (most > 2 ? 78 : 104) : (most > 2 ? 66 : 92)
    top = 30
    height = slot * most
    at = steps.each_with_index.map do |nodes, i|
      x = i * (pen.w - bw) / (steps.size - 1).to_f
      nodes.each_index.map { |j| [x, top + height / 2.0 + (j - (nodes.size - 1) / 2.0) * slot] }
    end
    steps.each_cons(2).with_index do |(nodes, _), i|
      nodes.each_with_index do |node, j|
        Array(node["to"] || c["chances"]).each_with_index do |chance, k|
          x1, y1 = at[i][j]
          x2, y2 = at[i + 1][j + k]
          x1 += bw
          mx = (x1 + x2) / 2
          pen.path("M#{x1.round(1)} #{y1.round(1)}C#{mx.round(1)} #{y1.round(1)} #{mx.round(1)} #{y2.round(1)} #{x2.round(1)} #{y2.round(1)}", "b-#{k.zero? ? 'a' : 'o'}", :width => 4 + 26 * chance["share"])
          label = pen.pick(chance, "label")
          pen.text(mx, (y1 + y2) / 2 + (k.zero? ? -1 : 1) * (pen.big? ? 30 : 32) + (k.zero? ? 0 : 10), label, :anchor => "middle", :cls => "#{k.zero? ? 'a' : 'o'}-t", :bold => true)
        end
      end
    end
    steps.each_with_index do |nodes, i|
      nodes.each_with_index do |node, j|
        x, y = at[i][j]
        pen.rect(x, y - bh / 2.0, bw, bh, node["marked"] ? "node node-o" : "node", 10)
        pen.text(x + bw / 2.0, y - 5, pen.pick(node, "top"), :anchor => "middle")
        pen.text(x + bw / 2.0, y + pen.size, pen.pick(node, "bottom"), :anchor => "middle", :bold => true, :cls => node["marked"] ? "o-t" : "t")
      end
      title = Array(c["titles"])[i]
      pen.text(i.zero? ? 0 : pen.w, 14, title, :cls => "m", :anchor => i.zero? ? "start" : "end") if title && (i.zero? || i == steps.size - 1)
    end
    top + height
  end

  # Several series and their combination, each in a lane with its usual swing as a band
  def waves(pen, spec)
    c = spec["waves"]
    right = pen.big? ? 150 : 74
    w = pen.w - right
    most = c["lines"].flat_map { |l| l["values"].map(&:abs) }.max.to_f
    half = pen.big? ? 50 : 42
    y = 22
    c["lines"].each_with_index do |l, k|
      last = k == c["lines"].size - 1
      pen.text(0, y, pen.pick(l, "label"), :cls => "#{l['color']}-t", :bold => true)
      mid = y + 12 + half
      py = ->(v) { mid - v * half / most }
      band = l["swing"]
      pen.rect(0, py.(band), w, py.(-band) - py.(band), last ? "f-o" : "f-#{l['color']}", 0)
      pen.line(0, mid, w, mid, "l")
      pen.path(smooth(l["values"].each_with_index.map { |v, i| [i * w / (l["values"].size - 1).to_f, py.(v)] }), "p-#{l['color']}", :width => last ? 3.5 : 2.5)
      pen.span(w + 16, py.(band), py.(-band), l["value"], :cls => l["color"])
      y = mid + half + (pen.big? ? 30 : 28)
    end
    pen.text(pen.w, 12, pen.pick(c, "swing_title"), :cls => "m", :anchor => "end")
    y - 14
  end

  def smooth(points)
    d = +"M#{points[0][0].round(1)} #{points[0][1].round(1)}"
    points.each_cons(2) do |(x1, y1), (x2, y2)|
      m = ((x1 + x2) / 2).round(1)
      d << "C#{m} #{y1.round(1)} #{m} #{y2.round(1)} #{x2.round(1)} #{y2.round(1)}"
    end
    d
  end

  # Two sides of a balance sheet, the lines the metric uses in colour and the rest in grey
  def sheet(pen, spec)
    c = spec["sheet"]
    middle = pen.big? ? 170 : 62
    side = (pen.w - middle) / 2.0
    top = 28
    height = pen.big? ? 300 : 270
    total = c["sides"].map { |s| s["parts"].sum { |p| p["size"] } }.max.to_f
    ends = c["sides"].each_with_index.map do |s, i|
      x = i * (side + middle)
      pen.text(i.zero? ? 0 : pen.w, 14, pen.pick(s, "title"), :bold => true, :anchor => i.zero? ? "start" : "end")
      y = top
      last = top
      s["parts"].each do |p|
        h = p["size"] * height / total
        pen.rect(x + 1, y + 1.5, side - 2, h - 3, p["color"] ? "u-#{p['color']}" : "off", 6)
        label = pen.pick(p, "label")
        cls = p["color"] ? "t" : "m"
        if h > pen.size * 2.7 && !pen.big?
          pen.text(x + side / 2, y + h / 2 - 3, label, :anchor => "middle", :cls => cls, :bold => !!p["color"])
          pen.text(x + side / 2, y + h / 2 + pen.size, p["value"], :anchor => "middle", :cls => cls)
        elsif pen.big?
          pen.text(x + 16, y + h / 2 + 5, label, :cls => cls, :bold => !!p["color"])
          pen.text(x + side - 16, y + h / 2 + 5, p["value"], :anchor => "end", :cls => cls, :bold => !!p["color"])
        else
          pen.text(x + side / 2, y + h / 2 + 4, "#{label} #{p['value']}", :anchor => "middle", :cls => cls, :bold => !!p["color"])
        end
        y += h
        last = y if p["color"]
      end
      last
    end
    lo, hi = ends.min, ends.max
    if (g = c["gap"]) && hi - lo > 4
      edge = ends[0] > ends[1] ? side : side + middle
      far = ends[0] > ends[1] ? side + middle : side
      pen.line(far, lo, edge, lo, "d")
      pen.line(edge, hi, side + middle / 2.0, hi, "d")
      x = side + middle / 2.0
      pen.line(x, lo + 2, x, hi - 2, "s-o")
      pen.lines(x, hi + pen.size + 6, pen.pick(g, "label"), :anchor => "middle", :cls => "o-t", :bold => true)
    end
    top + height + 2
  end

  # An amount that costs are taken from one after the other, until the result is left
  def flow(pen, spec)
    c = spec["flow"]
    parts = c["parts"]
    total = parts.sum { |p| p["size"] }.to_f
    band = pen.big? ? 170.0 : 130.0
    top = 28
    pen.text(0, 14, pen.pick(c, "title"), :cls => "a-t", :bold => true)
    left = pen.big? ? 120 : 46
    costs = parts[0...-1]
    slot = (pen.w - left) / (costs.size + (pen.big? ? 0.75 : 0.95))
    base = top + band + (pen.big? ? 76 : 70)
    remaining = band
    # the band that stays, narrowing at each cost
    last_h = parts.last["size"] / total * band
    own = parts.last["color"] || (costs.any? { |p| p["color"] } ? "m" : "o")
    pen.rect(0, top, pen.w, last_h, own == "m" ? "f-m" : "u-#{own}", 0)
    bottom_order = costs
    offset = last_h
    # costs peel off from the bottom, the first one lowest
    heights = costs.map { |p| p["size"] / total * band }
    bottom_order.each_with_index do |p, i|
      h = heights[i]
      above = top + offset + heights[(i + 1)..].sum
      x0 = left + slot * i
      turn = [slot * 0.32, 60].min
      x1 = x0 + turn
      down = [h * (pen.big? ? 1.1 : 0.7), slot * 0.62].min
      d = "M0 #{above.round(1)}L#{x0.round(1)} #{above.round(1)}C#{(x1 + down * 0.6).round(1)} #{above.round(1)} #{(x1 + down).round(1)} #{(above + turn * 0.6).round(1)} #{(x1 + down).round(1)} #{base.round(1)}" \
          "L#{x1.round(1)} #{base.round(1)}C#{x1.round(1)} #{(above + h + turn * 0.5).round(1)} #{(x0 + turn * 0.6).round(1)} #{(above + h).round(1)} #{x0.round(1)} #{(above + h).round(1)}L0 #{(above + h).round(1)}Z"
      pen.path(d, p["color"] ? "u-#{p['color']}" : i.even? ? "f-m" : "f-m f-more")
      cx = x1 + down / 2
      pen.text(cx, base + pen.size + 6, pen.pick(p, "label"), :anchor => "middle", :cls => p["color"] ? "#{p['color']}-t" : "t", :bold => !!p["color"])
      pen.text(cx, base + 2 * pen.size + 10, "#{'-' unless c['plain']}#{p['value']}", :anchor => "middle", :cls => p["color"] ? "#{p['color']}-t" : "m", :bold => true)
    end
    pen.rect(0, top, 7, band, "a-t", 2)
    pen.text(18, top + band / 2 + (pen.big? ? 5 : 4), c["value"], :bold => true, :size => pen.big? ? 20 : 14)
    r = parts.last
    pen.rect(pen.w - 7, top, 7, last_h, "#{own}-t", 2)
    pen.text(pen.w - 16, top + last_h / 2 + 5, "#{pen.pick(r, 'label')}: #{r['value']}", :anchor => "end", :bold => true) if last_h > pen.size + 2
    base + 2 * pen.size + 16
  end

  # Every outcome as a dot, piled up by size, the worst ones in colour
  def dotplot(pen, spec)
    c = spec["dotplot"]
    values = c["values"].sort
    lo, hi, width = c["from"], c["to"], c["bin"]
    bins = ((hi - lo) / width).round
    slot = pen.w / bins.to_f
    r = [slot / 2 - 1, pen.big? ? 11 : 9].min
    piles = values.group_by { |v| ((v - lo) / width).floor }
    tallest = piles.values.map(&:size).max
    top = pen.big? ? 34 : 58
    floor = top + tallest * r * 2.1
    piles.each { |b, vs| vs.sort.each_with_index { |v, i| pen.circle((b + 0.5) * slot, floor - r - i * r * 2.1, r, (c["marked_top"] ? values.index(v) >= values.size - c["marked_top"] : values.index(v) < c["marked"]) ? "o-t" : "u-a") } }
    pen.line(0, floor + 3, pen.w, floor + 3, "l")
    px = ->(v) { (v - lo) / (hi - lo).to_f * pen.w }
    c["lines"].each_with_index do |l, i|
      x = px.(l["at"])
      y = top + (i.zero? ? (pen.big? ? 0 : -24) : (floor - top) * 0.38)
      pen.line(x, y, x, floor + 3, l["color"] == "m" ? "s-m" : "s-o")
      pen.lines(l["left"] ? x - 8 : x + 8, y + pen.size - 4, pen.pick(l, "label"), :cls => l["color"] == "m" ? "m" : "o-t", :bold => true, :anchor => l["left"] ? "end" : "start")
    end
    pen.text(0, 14, pen.pick(c, "title"), :bold => true)
    Array(c["ticks"]).each { |t| pen.text(*pen.place(px.(t["at"]), t["label"]).then { |x, _| [x, floor + 8 + pen.size] }, t["label"], :cls => "m", :anchor => pen.place(px.(t["at"]), t["label"]).last) }
    floor + pen.size + 16
  end

  # Payments as weights on a beam that balances where their average lies
  def beam(pen, spec)
    c = spec["beam"]
    n = c["until"].to_f
    pad = pen.big? ? 60 : 30
    px = ->(t) { pad + t * (pen.w - 2 * pad) / n }
    top = 46
    height = pen.big? ? 170 : 140
    scale = height / c["weights"].map { |w| w["face"] || w["size"] }.max.to_f
    floor = top + height
    pen.text(0, 14, pen.pick(c, "title"), :bold => true)
    bw = pen.big? ? 74 : 40
    c["weights"].each do |w|
      x = px.(w["at"])
      pen.rect(x - bw / 2, floor - w["face"] * scale, bw, w["face"] * scale, "g", 5) if w["face"]
      pen.rect(x - bw / 2, floor - w["size"] * scale, bw, w["size"] * scale, "u-a", 5)
      inside = w["size"] * scale > 44
      high = floor - [w["face"].to_f, w["size"]].max * scale - 7
      pen.text(x, inside ? high : high - pen.size - 4, pen.pick(w, "label"), :cls => "m", :anchor => "middle")
      pen.text(x, inside ? floor - w["size"] * scale / 2 + 5 : floor - [w["face"].to_f, w["size"]].max * scale - 7, w["value"], :anchor => "middle", :bold => true)
    end
    pen.rect(pad - 24, floor, pen.w - 2 * pad + 48, 7, "m-t", 3)
    x = px.(c["balance"]["at"])
    y = floor + 7
    s = pen.big? ? 26 : 20
    pen.path("M#{x.round(1)} #{y}L#{(x - s).round(1)} #{y + s * 1.7}L#{(x + s).round(1)} #{y + s * 1.7}Z", "o-t")
    pen.text(x - s - 8, y + s * 1.7, pen.pick(c["balance"], "label"), :cls => "o-t", :anchor => "end", :bold => true)
    y + s * 1.7 + 6
  end

  # Candles of a price with a band around it
  def candles(pen, spec)
    c = spec["candles"]
    days = c["days"] # open, high, low, close
    band = c["band"]
    all = days.flat_map { |d| [d[1], d[2]] } + (band ? band["upper"].compact + band["lower"].compact : [])
    top = 30
    height = pen.big? ? 250 : 200
    days_w = pen.w / days.size.to_f
    py = ->(v) { top + (all.max - v) * height / (all.max - all.min).to_f }
    px = ->(i) { (i + 0.5) * days_w }
    if band
      up = band["upper"].each_with_index.map { |v, i| [px.(i), py.(v)] }
      dn = band["lower"].each_with_index.map { |v, i| [px.(i), py.(v)] }
      pen.path(pen.poly(up + dn.reverse) + "Z", "f-a")
      [up, dn].each { |pts| pen.path(pen.poly(pts), "p-a", :width => 1.5) }
      pen.path(pen.poly(band["middle"].each_with_index.map { |v, i| [px.(i), py.(v)] }), "p-o p-dash", :width => 2)
    end
    body = [days_w * 0.6, 12].min
    days.each_with_index do |(o, h, l, k), i|
      up = k >= o
      hit = Array(c["marked"]).include?(i)
      pen.line(px.(i), py.(h), px.(i), py.(l), hit ? "s-o" : "s-t")
      pen.rect(px.(i) - body / 2, py.([o, k].max), body, [(py.(o) - py.(k)).abs, 1.5].max, hit ? "o-t" : up ? "c-up" : "c-dn", 1.5)
    end
    Array(c["notes"]).each do |m|
      x, y = px.(m["at"]), py.(m["y"])
      tx, anchor = pen.place(x, *Array(pen.pick(m, "label")))
      rows = Array(pen.pick(m, "label"))
      pen.lines(tx, m["under"] ? y + pen.size + 12 : y - 12 - (rows.size - 1) * (pen.size + 4), rows, :cls => "#{m['color'] || 'o'}-t", :anchor => anchor, :bold => true)
    end
    x = 0
    Array(c["legend"]).each do |l|
      label = pen.pick(l, "label")
      pen.text(x, 14, label, :cls => "#{l['color']}-t", :bold => true)
      x += pen.width_of(label) + 24
    end
    top + height + 8
  end

  # Profit and loss at expiry: gains and losses shaded, the options it is made of behind it
  def payoff(pen, spec)
    c = spec["payoff"]
    pts = c["line"]
    parts = Array(c["parts"])
    xs = pts.map(&:first)
    ys = (pts + parts.flat_map { |p| p["line"] }).map(&:last)
    top = 30
    height = pen.big? ? 240 : 200
    px = ->(v) { (v - xs.min) * pen.w / (xs.max - xs.min).to_f }
    py = ->(v) { top + (ys.max - v) * height / (ys.max - ys.min).to_f }
    # split at the crossings with zero
    full = pts.each_cons(2).flat_map do |(x1, y1), (x2, y2)|
      (y1 * y2).negative? ? [[x1, y1], [x1 - y1 * (x2 - x1) / (y2 - y1).to_f, 0]] : [[x1, y1]]
    end + [pts.last]
    [["f-a", ->(y) { [y, 0].max }], ["f-o", ->(y) { [y, 0].min }]].each do |cls, cut|
      pen.path(pen.poly(full.map { |x, y| [px.(x), py.(cut.(y))] } + [[pen.w, py.(0)], [0, py.(0)]]) + "Z", cls)
    end
    parts.each { |p| pen.path(pen.poly(p["line"].map { |x, y| [px.(x), py.(y)] }), "p-m p-dash") }
    pen.line(0, py.(0), pen.w, py.(0), "l")
    pen.path(pen.poly(full.map { |x, y| [px.(x), py.(y)] }), "p-t", :width => 3)
    full.each { |x, y| pen.circle(px.(x), py.(0), 5.5, "t") if y.zero? }
    Array(c["notes"]).each do |m|
      pen.lines(m["x"] <= 0.02 ? 0 : m["x"] >= 0.98 ? pen.w : m["x"] * pen.w, py.(m["y"]), pen.pick(m, "label"), :cls => "#{m['color'] || 't'}-t".sub("t-t", "t"), :anchor => m["x"] <= 0.02 ? "start" : m["x"] >= 0.98 ? "end" : "middle", :bold => true)
    end
    y = top + height + 6
    c["below"].each do |m|
      label = pen.pick(m, "label")
      x, anchor = pen.place(px.(m["at"]), label)
      pen.text(x, y + pen.size, label, :cls => "m", :anchor => anchor)
    end
    y + pen.size + 8
  end

  # A score built up from its terms over the zones it is read by
  def zones(pen, spec)
    c = spec["zones"]
    max = c["max"].to_f
    px = ->(v) { v / max * pen.w }
    top = 24
    height = pen.big? ? 150 : 140
    from = 0
    c["zones"].each do |z|
      x1, x2 = px.(from), px.(z["until"] || max)
      pen.rect(x1 + 1, top, x2 - x1 - 2, height, "z-#{z['color']}", 8)
      pen.text((x1 + x2) / 2, top + 24, pen.pick(z, "label"), :anchor => "middle", :bold => true, :cls => "#{z['color']}-t")
      pen.text(x2, 14, z["until"], :anchor => "middle", :cls => "m") if z["until"]
      from = z["until"]
    end
    h = pen.big? ? 52 : 46
    y = top + 44
    x = 0.0
    c["terms"].each_with_index do |t, i|
      w = px.(t["size"])
      pen.rect(x + 1, y, w - 2, h, i.even? ? "solid-1" : "solid-2", 5)
      pen.text(x + w / 2, y + h / 2 - 3, t["label"], :anchor => "middle", :bold => true)
      pen.text(x + w / 2, y + h / 2 + pen.size, t["value"], :anchor => "middle", :size => pen.big? ? 14 : 11)
      x += w
    end
    pen.line(x, y - 8, x, y + h + 14, "s-o")
    pen.circle(x, y + h + 14, 5, "o-t")
    pen.text(x - 10, y + h + 20, pen.pick(c, "score"), :cls => "o-t", :bold => true, :anchor => "end")
    y0 = top + height
    if c["key"]
      pen.big? ? pen.text(0, y0 + 22, c["key"], :cls => "m") : pen.lines(0, y0 + 18, c["key_short"], :cls => "m")
      y0 += pen.big? ? 28 : 18 + Array(c["key_short"]).size * 16
    end
    y0 + 2
  end

  # The same amount added every period until it reaches a price or a debt
  def stair(pen, spec)
    c = spec["stair"]
    one, two = c["swap"] ? %w[o a] : %w[a o]
    values = c["values"] || [c["value"]] * c["count"]
    sums = values.each_with_object([]) { |v, a| a << (a.last.to_f + v) }
    target = c["target"].to_f
    top = 30
    height = pen.big? ? 210 : 170
    scale = height / [target, sums.last].max
    floor = top + height
    slot = pen.w / values.size.to_f
    gap = [slot * 0.12, 5].min
    values.each_with_index do |v, i|
      x = i * slot + gap / 2
      under = i.zero? ? 0 : sums[i - 1]
      pen.rect(x, floor - under * scale, slot - gap, under * scale, "f-#{one}", 2) if under.positive?
      pen.rect(x, floor - sums[i] * scale, slot - gap, v * scale, "u-#{two}", 2)
    end
    y = floor - target * scale
    pen.line(0, y, pen.w, y, "s-#{one}")
    pen.text(0, y - 9, pen.pick(c, "top"), :cls => "#{one}-t", :bold => true)
    pen.line(0, floor, pen.w, floor, "l")
    pen.line(slot / 2, y + 30, slot / 2, floor - sums[0] * scale - 4, "s-m thin")
    pen.text(0, y + 24, pen.pick(c, "step"), :cls => "#{two}-t", :bold => true)
    pen.text(0, floor + pen.size + 6, pen.pick(c, "first"), :cls => "m")
    pen.text(pen.w, floor + pen.size + 6, pen.pick(c, "last"), :anchor => "end", :bold => true)
    floor + pen.size + 14
  end

  # A stock that runs down and is filled again, a number of times a year
  def saw(pen, spec)
    c = spec["saw"]
    one, two = c["swap"] ? %w[o a] : %w[a o]
    n = c["count"]
    top = 34
    height = pen.big? ? 170 : 130
    floor = top + height
    slot = pen.w / n.to_f
    n.times do |i|
      x = i * slot
      pts = c["rising"] ? [[x, floor], [x + slot, top], [x + slot, floor]] : [[x, floor], [x, top], [x + slot, floor]]
      pen.path(pen.poly(pts) + "Z", i.even? ? "f-#{one}" : "f-#{one} f-more")
      pen.path(pen.poly(c["rising"] ? pts[0, 3] : pts), "p-#{one}", :width => 2.5)
      pen.text(x + slot * (c["rising"] ? 0.7 : 0.3), floor - 14, (i + 1).to_s, :anchor => "middle", :bold => true)
    end
    mid = top + height / 2.0
    pen.line(0, mid, pen.w, mid, "s-#{two} dash")
    label = pen.pick(c, "average")
    wide = pen.width_of(label) + 14
    pen.rect(pen.w - wide, mid - 12, wide, 24, "bg", 6)
    pen.text(pen.w - 6, mid + 5, label, :cls => "#{two}-t", :anchor => "end", :bold => true)
    pen.text(0, 16, pen.pick(c, "title"), :cls => "#{one}-t", :bold => true)
    pen.line(0, floor, pen.w, floor, "l")
    pen.text(0, floor + pen.size + 6, pen.pick(c, "first"), :cls => "m")
    pen.text(pen.w, floor + pen.size + 6, pen.pick(c, "last"), :cls => "m", :anchor => "end")
    floor + pen.size + 14
  end

  # What is put in on the left, what comes out of it on the right, on one scale
  def engine(pen, spec)
    c = spec["engine"]
    top = 28
    height = pen.big? ? 230 : 210
    total = [c["from"], c["to"]].map { |s| s["parts"].sum { |p| p["size"] } }.max.to_f
    lw = pen.w * (pen.big? ? 0.36 : 0.37)
    floor = top + height
    ends = [[c["from"], 0], [c["to"], pen.w - lw]].map do |s, x|
      sum = s["parts"].sum { |p| p["size"] }
      y = floor - sum * height / total
      labels = [pen.pick(s, "title")].flatten
      pen.lines(x.zero? ? 0 : pen.w, y - 9 - (labels.size - 1) * (pen.size + 4), labels, :bold => true, :anchor => x.zero? ? "start" : "end", :cls => s["color"] ? "#{s['color']}-t" : "t")
      used = []
      s["parts"].each do |p|
        h = p["size"] * height / total
        pen.rect(x, y + (h > 6 ? 1 : 0), lw, h - (h > 6 ? 2 : 0), p["color"] ? "u-#{p['color']}" : "off", h > 14 ? 6 : 2)
        used << [y, y + h] if p["color"]
        if h > pen.size * 3 && p["label"]
          pen.text(x + lw / 2, y + h / 2 - 3, pen.pick(p, "label"), :anchor => "middle", :cls => p["color"] ? "t" : "m", :bold => !!p["color"])
          pen.text(x + lw / 2, y + h / 2 + pen.size, p["value"], :anchor => "middle", :cls => p["color"] ? "t" : "m")
        elsif h > pen.size + 3 && p["label"]
          pen.text(x + lw / 2, y + h / 2 + pen.size * 0.36, "#{pen.pick(p, 'label')} #{p['value']}", :anchor => "middle", :cls => p["color"] ? "t" : "m")
        elsif p["label"]
          raise "docs_illustrations: \"#{p['label']}\" does not fit in #{h.round}px"
        end
        y += h
      end
      used.flatten.minmax
    end
    (a1, a2), (b1, b2) = ends
    x1, x2 = lw + 5, pen.w - lw - 5
    m = (x1 + x2) / 2
    pen.path("M#{x1} #{a1.round(1)}C#{m} #{a1.round(1)} #{m} #{b1.round(1)} #{x2} #{b1.round(1)}L#{x2} #{b2.round(1)}C#{m} #{b2.round(1)} #{m} #{a2.round(1)} #{x1} #{a2.round(1)}Z", "f-a")
    words = [pen.pick(c, "each")].flatten
    pen.lines(m, (a1 + a2 + b1 + b2) / 4 + 4 - (words.size - 1) * 8, words, :anchor => "middle", :bold => true)
    floor + 4
  end

  # Days on a line: what happens when, and how long each stretch lasts
  def days(pen, spec)
    c = spec["days"]
    pad = pen.big? ? 8 : 6
    px = ->(d) { pad + d * (pen.w - 2 * pad) / c["until"].to_f }
    y = 4
    events = c["events"]
    rows = pen.big? ? 1 : 2
    line = y + rows * (2 * pen.size + 12) + 12
    lanes = c["spans"].map { |s| s["lane"].to_i }.max + 1
    lane = pen.big? ? 46 : 40
    floor = line + 14 + lanes * lane
    events.each_with_index do |e, i|
      x = px.(e["at"])
      ty = y + pen.size + (rows == 2 && i.odd? ? 2 * pen.size + 12 : 0)
      tx, anchor = pen.place(x, pen.pick(e, "label"))
      pen.text(tx, ty, pen.pick(e, "label"), :anchor => anchor, :bold => true)
      pen.text(tx, ty + pen.size + 3, e["day"] || "Day #{e['at']}", :anchor => anchor, :cls => "m")
      # the line of a day stops at the bar of a period that runs on past that day
      over = c["spans"].select { |s| s["from"] < e["at"] && e["at"] < s["to"] }.map { |s| s["lane"].to_i }
      pen.line(x, ty + pen.size + 9, x, line + 14 - 4, "s-m thin")
      lanes.times { |n| pen.line(x, line + 10 + n * lane, x, line + 10 + (n + 1) * lane, "s-m thin") unless over.include?(n) }
      pen.circle(x, line, 6, "#{e['color'] || 'a'}-t")
    end
    pen.line(0, line, pen.w, line, "s-t")
    c["spans"].each do |s|
      x1, x2 = px.(s["from"]), px.(s["to"])
      ly = line + 14 + s["lane"].to_i * lane
      pen.rect(x1 + 1, ly, x2 - x1 - 2, lane - 8, s["color"] == "g" ? "g" : "u-#{s['color'] || 'a'}", 6)
      label = pen.pick(s, "label")
      if pen.width_of(label) < x2 - x1 - 8
        pen.text((x1 + x2) / 2, ly + (lane - 8) / 2 + 5, label, :anchor => "middle", :bold => true)
      else
        pen.text(x2 + 8, ly + (lane - 8) / 2 + 5, label, :bold => true)
      end
    end
    floor + 2
  end

  # One amount divided over the shares or people it belongs to
  def split(pen, spec)
    c = spec["split"]
    n = c["count"]
    pen.rect(0, 0, pen.w, 50, "u-a", 8)
    pen.text(pen.w / 2.0, 31, pen.pick(c, "total"), :anchor => "middle", :bold => true)
    per = pen.big? || n <= 5 ? n : (n / 2.0).ceil
    gap = pen.big? ? 14 : 9
    cw = (pen.w - (per - 1) * gap) / per.to_f
    ch = pen.big? ? 74 : 58
    fan = pen.big? ? 46 : 34
    n.times do |i|
      row = i / per
      x = (i % per) * (cw + gap)
      y = 50 + fan + row * (ch + gap)
      if row.zero?
        a = (i + 0.5) * pen.w / per - pen.w / per * 0.42
        b = a + pen.w / per * 0.84
        pen.path("M#{a.round(1)} 50L#{b.round(1)} 50L#{(x + cw).round(1)} #{y}L#{x.round(1)} #{y}Z", i.zero? ? "f-o" : "f-a")
      end
      pen.rect(x, y, cw, ch, i.zero? ? "u-o" : "u-a", 8)
      if c["shape"] == "person"
        pen.circle(x + cw / 2, y + ch * 0.27, ch * 0.13, "bg")
        pen.path("M#{(x + cw / 2 - ch * 0.22).round(1)} #{(y + ch * 0.66).round(1)}a#{(ch * 0.22).round(1)} #{(ch * 0.22).round(1)} 0 0 1 #{(ch * 0.44).round(1)} 0Z", "bg")
      else
        pen.rect(x + 7, y + 7, cw - 14, ch - 14, "inner", 4)
      end
      pen.text(x + cw / 2, c["shape"] == "person" ? y + ch - 8 : y + ch / 2 + 5, c["value"], :anchor => "middle", :bold => true)
    end
    y = 50 + fan + (n / per.to_f).ceil * (ch + gap) - gap
    pen.text(0, y + pen.size + 8, pen.pick(c, "each"), :cls => "o-t", :bold => true)
    y + pen.size + 14
  end

  # From one amount to another: what is added and what is taken off
  def bridge(pen, spec)
    c = spec["bridge"]
    steps = c["steps"]
    level = 0.0
    bars = steps.map do |s|
      from = s["total"] ? 0.0 : level
      level = s["total"] ? s["size"].to_f : level + s["size"]
      [from, level]
    end
    hi, lo = bars.flatten.max, [bars.flatten.min, 0].min
    top = 24
    height = pen.big? ? 210 : 180
    scale = height / (hi - lo)
    py = ->(v) { top + (hi - v) * scale }
    slot = pen.w / steps.size.to_f
    gap = pen.big? ? 26 : 10
    steps.each_with_index do |s, i|
      a, b = bars[i]
      x = i * slot + gap / 2.0
      w = slot - gap
      cls = s["color"] ? "u-#{s['color']}" : s["total"] ? "u-a" : s["size"].negative? ? "u-m" : "u-a"
      pen.rect(x, py.([a, b].max), w, (a - b).abs * scale, cls, 5)
      pen.line(x + w, py.(b), x + w + gap, py.(b), "l") if i < steps.size - 1
      pen.text(x + w / 2, py.([a, b].max) - 7, s["value"], :anchor => "middle", :bold => true, :cls => s["color"] ? "#{s['color']}-t" : "t")
      pen.lines(x + w / 2, py.(lo) + pen.size + 7, [pen.pick(s, "label")].flatten, :anchor => "middle", :cls => s["color"] ? "#{s['color']}-t" : "m", :bold => !!s["color"])
    end
    pen.line(0, py.(0), pen.w, py.(0), "l")
    most = steps.map { |s| [pen.pick(s, "label")].flatten.size }.max
    py.(lo) + most * (pen.size + 4) + 8
  end

  # What comes in against what has to be paid from it, and the room or the hole between them
  def cushion(pen, spec)
    c = spec["cushion"]
    top = 26
    height = pen.big? ? 220 : 190
    sums = [c["have"], c["need"]].map { |s| s["parts"].sum { |p| p["size"] } }
    scale = height / sums.max.to_f
    floor = top + height
    w = pen.w * (pen.big? ? 0.32 : 0.34)
    [[c["have"], 0, c["swap"] ? "o" : "a"], [c["need"], pen.w - w, c["swap"] ? "a" : "o"]].each_with_index do |(s, x, color), k|
      y = floor - sums[k] * scale
      pen.text(k.zero? ? 0 : pen.w, y - 9, pen.pick(s, "title"), :bold => true, :cls => "#{color}-t", :anchor => k.zero? ? "start" : "end")
      s["parts"].each do |p|
        h = p["size"] * scale
        pen.rect(x, y + 1, w, h - 2, p["off"] ? "off" : "u-#{color}", h > 14 ? 6 : 2)
        pen.text(x + w / 2, y + h / 2 + pen.size * 0.36, pen.pick(p, "label"), :anchor => "middle", :bold => true) if p["label"] && h > pen.size + 2
        y += h
      end
    end
    ya, yb = sums.map { |s| floor - s * scale }
    pen.line(w, ya, pen.w / 2.0 + 12, ya, "d")
    pen.line(pen.w / 2.0 - 12, yb, pen.w - w, yb, "d")
    if (ya - yb).abs > 6
      pen.line(pen.w / 2.0, ya, pen.w / 2.0, yb, "s-o")
      words = [pen.pick(c, "gap")].flatten
      room = words.size * (pen.size + 4)
      if (ya - yb).abs > room + 24 # beside the middle of the distance, else under it
        mid = (ya + yb) / 2
        pen.rect(pen.w / 2.0 - 30, mid - room / 2.0 - 4, 60, room + 6, "bg", 0)
        pen.lines(pen.w / 2.0, mid - room / 2.0 + pen.size, words, :anchor => "middle", :bold => true)
      else
        pen.lines(pen.w / 2.0, [ya, yb].max + pen.size + 8, words, :anchor => "middle", :bold => true)
      end
    end
    pen.line(0, floor, pen.w, floor, "l")
    floor + 4
  end

  # Last year next to this year, with the parts that moved and those that stayed the same
  def change(pen, spec)
    c = spec["change"]
    cols = c["columns"]
    top = 26
    height = pen.big? ? 230 : 200
    total = cols.map { |k| k["parts"].sum { |p| p["size"] } }.max.to_f
    right = pen.big? ? 230 : 96
    w = (pen.w - right) * 0.34
    gap = pen.w - right - 2 * w
    floor = top + height
    edges = cols.each_with_index.map do |k, i|
      x = i * (w + gap)
      y = floor
      pen.text(x + w / 2, floor + pen.size + 6, pen.pick(k, "title"), :anchor => "middle", :cls => "m")
      list = k["parts"].reverse.map do |p| # drawn from the floor up, so the first part is on top
        h = p["size"] * height / total
        y -= h
        pen.rect(x, y + 1, w, h - 2, p["color"] ? "u-#{p['color']}" : "off", h > 12 ? 5 : 2) if h > 2
        if h > pen.size + 3
          label = pen.pick(p, "label")
          label = "#{label} #{p['value']}".strip
          label = p["value"] if pen.width_of(label) > w - 6
          pen.text(x + w / 2, y + h / 2 + pen.size * 0.36, label, :anchor => "middle", :bold => !!p["color"], :cls => p["color"] ? "t" : "m")
        end
        [y, y + h]
      end
      list.reverse
    end
    edges[0].each_with_index do |(a1, a2), i|
      b1, b2 = edges[1][i]
      color = cols[0]["parts"][i]["color"]
      pen.path("M#{w} #{a1.round(1)}L#{w + gap} #{b1.round(1)}L#{w + gap} #{b2.round(1)}L#{w} #{a2.round(1)}Z", color ? "f-#{color}" : "f-none")
      note = pen.pick(cols[1]["parts"][i], "note") or next
      words = [note].flatten
      pen.lines(2 * w + gap + 14, (b1 + b2) / 2 + 5 - (words.size - 1) * (pen.size + 4) / 2.0, words, :cls => color ? "#{color}-t" : "m", :bold => true)
    end
    if (n = c["total"])
      pen.text(pen.w, 14, pen.pick(c, "total"), :anchor => "end", :bold => true)
    end
    pen.line(0, floor, 2 * w + gap, floor, "l")
    floor + pen.size + 12
  end

  # The seats of a parliament in a half circle, filled from the left
  def seats(pen, spec)
    c = spec["seats"]
    n = c["count"]
    rows = 5
    outer = [pen.w / 2.0 - 12, pen.big? ? 215 : 158].min
    inner = outer * 0.42
    radii = Array.new(rows) { |i| inner + (outer - inner) * i / (rows - 1) }
    per = radii.map { |r| (n * r / radii.sum).round }
    per[-1] += n - per.sum
    all = radii.zip(per).flat_map { |r, k| Array.new(k) { |i| [Math::PI * (1 - i / (k - 1).to_f), r] } }
    cx, floor = pen.w / 2.0, 24 + outer + 10
    r = [Math::PI * outer / per.last * 0.4, (outer - inner) / (rows - 1) * 0.42].min
    all.sort_by { |a, d| [-a, d] }.each_with_index { |(a, d), i| pen.circle(cx + d * Math.cos(a), floor - d * Math.sin(a), r, i < c["marked"] ? "u-o" : "u-m") }
    pen.text(cx, floor - 6, "#{c['marked']} of #{n}", :anchor => "middle", :bold => true, :size => pen.big? ? 24 : 16)
    pen.text(0, 14, pen.pick(c, "left"), :cls => "o-t", :bold => true)
    pen.text(pen.w, 14, pen.pick(c, "right"), :cls => "m", :anchor => "end", :bold => true)
    floor + r + 6
  end

  # Points, lines and distances between two axes
  def plane(pen, spec)
    c = spec["plane"]
    (x1, x2), (y1, y2) = c["x"], c["y"]
    top = 30
    height = pen.big? ? 250 : 200
    px = ->(v) { (v - x1) * pen.w / (x2 - x1).to_f }
    if c["equal"] # one scale for both directions, in the middle
      s = [height / (y2 - y1).to_f, (pen.w - 40) / (x2 - x1).to_f].min
      height = s * (y2 - y1)
      px = ->(v) { (pen.w - s * (x2 - x1)) / 2 + (v - x1) * s }
    end
    py = ->(v) { top + (y2 - v) * height / (y2 - y1).to_f }
    unless c["equal"]
      base = y1 <= 0 && y2 >= 0 ? py.(0) : py.(y1)
      pen.line(0, base, pen.w, base, "l")
      pen.line(px.(0), top, px.(0), top + height, "l") if x1.negative? && x2.positive?
    end
    color = ->(k) { k == "m" ? "m" : "#{k}-t" }
    word = lambda do |x, y, m, side|
      words = [pen.pick(m, "label")].flatten
      far = 11
      wide = words.map { |l| pen.width_of(l) }.max
      case side
      when "right" then pen.lines(x + far, y + pen.size * 0.35 - (words.size - 1) * (pen.size + 4) / 2.0, words, :cls => color.(m["color"]), :bold => true)
      when "left" then pen.lines(x - far, y + pen.size * 0.35 - (words.size - 1) * (pen.size + 4) / 2.0, words, :cls => color.(m["color"]), :bold => true, :anchor => "end")
      else
        x = [[x, wide / 2].max, pen.w - wide / 2].min
        pen.lines(x, side == "below" ? y + pen.size + 10 : y - far - (words.size - 1) * (pen.size + 4), words, :cls => color.(m["color"]), :bold => true, :anchor => "middle")
      end
    end
    Array(c["fills"]).each { |f| pen.path(pen.poly(f["points"].map { |x, y| [px.(x), py.(y)] }) + "Z", "f-#{f['color']}") }
    Array(c["lines"]).each do |l|
      pts = l["points"].map { |x, y| [px.(x), py.(y)] }
      pen.path(pen.poly(pts), "p-#{l['color']}#{' p-dash' if l['dash']}", :width => l["dash"] || l["thin"] ? 1.8 : 3)
      word.(*pts[l["at"] || -1], l, pen.pick(l, "side") || "above") if l["label"]
    end
    Array(c["arrows"]).each do |a|
      (ax, ay), (bx, by) = [a["from"], a["to"]].map { |x, y| [px.(x), py.(y)] }
      d = Math.hypot(bx - ax, by - ay)
      ax, ay, bx, by = ax + (bx - ax) * 10 / d, ay + (by - ay) * 10 / d, bx - (bx - ax) * 10 / d, by - (by - ay) * 10 / d
      pen.line(ax, ay, bx, by, "s-#{a['color']}")
      pen.head(bx, by, Math.atan2(by - ay, bx - ax), color.(a["color"]))
      word.((ax + bx) / 2, (ay + by) / 2, a, pen.pick(a, "side") || "above") if a["label"]
    end
    Array(c["spans"]).each do |s|
      x, ya, yb = px.(s["x"]), py.(s["from"]), py.(s["to"])
      pen.line(x, ya, x, yb, "s-#{s['color']}")
      [ya, yb].each { |y| pen.line(x - 6, y, x + 6, y, "s-#{s['color']}") }
      word.(x, (ya + yb) / 2, s, pen.pick(s, "side") || "right")
    end
    Array(c["dots"]).each do |d|
      x, y = px.(d["x"]), py.(d["y"])
      if d["drop"]
        pen.line(x, y, x, py.([y1, 0].max), "s-m thin dash")
        pen.line(x, y, px.([x1, 0].max), y, "s-m thin dash")
      end
      pen.circle(x, y, d["small"] ? 4 : 6.5, color.(d["color"]) == "m" ? "u-m" : color.(d["color"]))
      word.(x, y, d, pen.pick(d, "side") || "above") if d["label"]
    end
    pen.text(0, 14, pen.pick(c, "up"), :bold => true) if c["up"]
    y = top + height
    ticks = Array(c["ticks"])
    ticks.each do |m|
      label = pen.pick(m, "label")
      x, anchor = pen.place(px.(m["at"]), label)
      pen.text(x, y + pen.size + 6, label, :cls => "m", :anchor => anchor)
    end
    y += pen.size + 10 if ticks.any?
    if c["across"]
      pen.text(pen.w, y + pen.size + 6, pen.pick(c, "across"), :cls => "m", :anchor => "end")
      y += pen.size + 10
    end
    y + 2
  end

  # A few amounts side by side with what turns one into the next
  def chain(pen, spec)
    c = spec["chain"]
    top = 26
    height = pen.big? ? 200 : 170
    n = c["columns"].size
    w = pen.w / (n + (n - 1) * (pen.big? ? 0.75 : 0.85))
    gap = (pen.w - n * w) / (n - 1)
    scale = height / c["columns"].map { |k| k["size"] }.max.to_f
    floor = top + height
    tops = c["columns"].map { |k| floor - k["size"] * scale }
    c["columns"].each_cons(2).with_index do |_, i|
      x = i * (w + gap) + w
      pen.path("M#{x.round(1)} #{tops[i].round(1)}L#{(x + gap).round(1)} #{tops[i + 1].round(1)}L#{(x + gap).round(1)} #{floor}L#{x.round(1)} #{floor}Z", "f-none")
      link = c["links"][i]
      words = [pen.pick(link, "label")].flatten
      pen.lines(x + gap / 2, floor - 12 - (words.size - 1) * (pen.size + 4), words, :anchor => "middle", :bold => true, :cls => "#{link['color'] || 'a'}-t")
    end
    c["columns"].each_with_index do |k, i|
      x = i * (w + gap)
      pen.rect(x, tops[i], w, k["size"] * scale, "u-#{k['color'] || 'a'}", 5)
      pen.text(x + w / 2, tops[i] - 7, k["value"], :anchor => "middle", :bold => true)
      pen.text(x + w / 2, floor + pen.size + 7, pen.pick(k, "label"), :anchor => "middle", :cls => k["color"] ? "#{k['color']}-t" : "m")
    end
    pen.line(0, floor, pen.w, floor, "l")
    floor + pen.size + 12
  end

  # A long rectangle and the square with the same area: what a square root of a product does
  def equal(pen, spec)
    c = spec["equal"]
    wide, high, side = c["wide"], c["high"], c["side"]
    gap = pen.big? ? 90 : 34
    top = 24
    s = [(pen.w - gap) / (wide["size"] + side["size"]).to_f, (pen.big? ? 230 : 150) / side["size"].to_f].min
    floor = top + side["size"] * s
    x0 = (pen.w - (wide["size"] + side["size"]) * s - gap) / 2
    pen.rect(x0, floor - high["size"] * s, wide["size"] * s, high["size"] * s, "u-a", 3)
    pen.text(x0 + wide["size"] * s / 2, floor + pen.size + 7, pen.pick(wide, "label"), :anchor => "middle", :cls => "a-t", :bold => true)
    pen.text(x0, floor - high["size"] * s - 9, pen.pick(high, "label"), :cls => "a-t", :bold => true)
    x = x0 + wide["size"] * s + gap
    pen.text(x - gap / 2, floor - side["size"] * s / 2 + 8, "=", :anchor => "middle", :bold => true, :size => 24)
    pen.rect(x, top, side["size"] * s, side["size"] * s, "u-o", 3)
    pen.text(x + side["size"] * s / 2, floor + pen.size + 7, pen.pick(side, "label"), :anchor => "middle", :cls => "o-t", :bold => true)
    pen.lines(x + side["size"] * s / 2, top + side["size"] * s / 2, pen.pick(c, "same"), :anchor => "middle", :bold => true)
    floor + pen.size + 12
  end

  # Shares next to each other, as wide as their weight and as high as their rate: the area is what each adds
  def mosaic(pen, spec)
    c = spec["mosaic"]
    top = 30
    height = pen.big? ? 200 : 170
    high = c["blocks"].map { |b| [b["height"], b["outline"].to_f].max }.max
    all = c["blocks"].sum { |b| b["width"] }.to_f
    right = pen.big? ? 150 : 0
    w = pen.w - right
    floor = top + height
    x = 0
    pen.text(0, 14, pen.pick(c, "title"), :bold => true)
    c["blocks"].each do |b|
      bw = b["width"] / all * w
      h = b["height"] * height / high.to_f
      pen.rect(x + 1, floor - b["outline"] * height / high.to_f, bw - 2, b["outline"] * height / high.to_f, "g", 4) if b["outline"]
      pen.rect(x + 1, floor - h, bw - 2, h, "u-#{b['color']}", 4)
      words = [pen.pick(b, "label")].flatten
      pen.lines(x + bw / 2, floor - h / 2 + pen.size * 0.35 - (words.size - 1) * (pen.size + 4) / 2.0, words, :anchor => "middle", :bold => true)
      pen.text(x + bw / 2, floor + pen.size + 7, pen.pick(b, "share"), :anchor => "middle", :cls => b["color"] == "m" ? "m" : "#{b['color']}-t")
      x += bw
    end
    if (l = c["level"])
      y = floor - l["at"] * height / high.to_f
      pen.line(0, y, w, y, "s-t dash")
      pen.big? ? pen.lines(w + 12, y + 5, [pen.pick(l, "label")].flatten, :bold => true) : pen.text(pen.w, 14, [pen.pick(l, "label")].flatten.join(" "), :bold => true, :anchor => "end")
    end
    floor + pen.size + 12
  end

  # Signs that are there or not, one tile each
  def checks(pen, spec)
    c = spec["checks"]
    cols = pen.big? ? c["columns"] || 3 : 2
    gap = 10
    w = (pen.w - gap * (cols - 1)) / cols
    h = pen.big? ? 62 : 58
    top = 28
    pen.text(0, 14, pen.pick(c, "title"), :bold => true)
    c["items"].each_with_index do |it, i|
      x, y = (i % cols) * (w + gap), top + (i / cols) * (h + gap)
      pen.rect(x, y, w, h, it["on"] ? "u-#{c['color'] || 'o'}" : "off", 7)
      words = [pen.pick(it, "label")].flatten
      pen.lines(x + 12, y + h / 2 + pen.size * 0.35 - (words.size - 1) * (pen.size + 4) / 2.0, words, :bold => it["on"], :cls => it["on"] ? "t" : "m")
      pen.text(x + w - 12, y + h / 2 + 7, it["on"] ? "1" : "0", :anchor => "end", :bold => true, :size => pen.big? ? 22 : 16, :cls => it["on"] ? "t" : "m")
    end
    top + ((c["items"].size - 1) / cols + 1) * (h + gap) - gap + 4
  end

  # One trading day: the price through the day and the distances a measure uses
  def day(pen, spec)
    c = spec["day"]
    pts = c["path"]
    all = pts + [c["before"]].compact
    top = 34
    height = pen.big? ? 220 : 180
    py = ->(v) { top + (all.max - v) * height / (all.max - all.min).to_f }
    left = c["before"] ? (pen.big? ? 150 : 74) : 0
    right = pen.big? ? 330 : 132
    w = pen.w - left - right
    px = ->(i) { left + i * w / (pts.size - 1).to_f }
    if (b = c["before"])
      pen.path(pen.poly([[0, py.(b)], [left * 0.6, py.(b)]]), "p-m", :width => 3)
      pen.circle(left * 0.6, py.(b), 5, "u-m")
      pen.text(0, py.(b) + (b < pts.first ? pen.size + 10 : -10), pen.pick(c, "before_label"), :cls => "m", :bold => true)
      pen.line(left * 0.6, py.(b), left, py.(pts.first), "s-m thin dash")
    end
    pen.path(pen.poly(pts.each_with_index.map { |v, i| [px.(i), py.(v)] }), "p-a", :width => 2.5)
    pen.text(left, 16, pen.pick(c, "title"), :cls => "a-t", :bold => true)
    [[0, pts.first, "Open"], [pts.size - 1, pts.last, "Close"]].each { |i, v, _| pen.circle(px.(i), py.(v), 5.5, "a-t") }
    step = right / c["spans"].size.to_f
    c["spans"].each_with_index do |s, i|
      x = left + w + 22 + i * step
      ya, yb = py.(s["from"]), py.(s["to"])
      col = s["color"] || "o"
      [[s["from"], ya], [s["to"], yb]].each { |v, y| k = pts.index(v) and pen.line(px.(k), y, x, y, "s-m thin dash") }
      pen.line(x, ya, x, yb, "s-#{col}")
      [ya, yb].each { |y| pen.line(x - 6, y, x + 6, y, "s-#{col}") }
      words = [pen.pick(s, "label")].flatten
      pen.lines(x + 10, (ya + yb) / 2 + pen.size * 0.35 - (words.size - 1) * (pen.size + 4) / 2.0 + (s["down"] || 0), words, :cls => "#{col}-t", :bold => true)
    end
    top + height + 12
  end
end
