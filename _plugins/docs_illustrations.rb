# frozen_string_literal: true

require "cgi"

# The illustrations on the Finance Toolkit metric pages, drawn as inline SVG from
# _data/docs_illustrations/: a price cut into the earnings behind it, a timeline of cash.
# Every figure is drawn twice, for wide and for narrow screens (_sass/_docs-illustrations.scss
# shows one of them), so labels stay readable on a phone. Colours: a (blue) and o (orange) are
# the parts, r (outlined) the result, the same as in the formula under the figure.
module DocsIllustrations
  WIDE = 930
  NARROW = 340

  module_function

  def kind(spec)
    %w[blocks rows columns paths points].find { |k| spec[k] }
  end

  def figure(spec, name)
    kind = kind(spec) or raise "docs_illustrations: #{name} has no figure"
    svgs = [[WIDE, "wide"], [NARROW, "narrow"]].map do |width, cls|
      pen = Pen.new(width)
      height = send(kind, pen, spec)
      %(<svg class="docs-ill__#{cls}" viewBox="0 0 #{width} #{height.round}" aria-hidden="true" focusable="false">#{pen.out}</svg>)
    end
    %(<figure class="docs-ill" role="img" aria-label="#{CGI.escapeHTML(spec['alt'].to_s.strip)}">#{svgs.join}</figure>)
  end

  class Pen
    attr_reader :out, :w, :size

    def initialize(width)
      @w = width
      @out = +""
      @size = big? ? 15 : 12
    end

    def big?
      w == WIDE
    end

    def pick(item, key)
      (!big? && item["#{key}_short"]) || item[key]
    end

    def text(x, y, value, cls: "t", anchor: "start", bold: false, size: @size)
      return if value.to_s.empty?
      out << %(<text x="#{x.round(1)}" y="#{y.round(1)}" class="#{cls}" text-anchor="#{anchor}" font-size="#{size}" font-weight="#{bold ? 600 : 400}">#{CGI.escapeHTML(value.to_s)}</text>)
    end

    def rect(x, y, width, height, cls, radius = 6)
      out << %(<rect x="#{x.round(1)}" y="#{y.round(1)}" width="#{[width, 1].max.round(1)}" height="#{height.round(1)}" rx="#{radius}" class="#{cls}"/>)
    end

    def line(x1, y1, x2, y2, cls)
      out << %(<line x1="#{x1.round(1)}" y1="#{y1.round(1)}" x2="#{x2.round(1)}" y2="#{y2.round(1)}" class="#{cls}"/>)
    end

    def width_of(value, size = @size)
      value.to_s.length * size * 0.56
    end

    # an anchor that keeps a label inside the drawing
    def place(x, *labels)
      half = labels.map { |l| width_of(l) }.max / 2
      return [0, "start"] if x < half
      return [w, "end"] if x > w - half
      [x, "middle"]
    end
  end

  # One amount cut into equal blocks, the first of them highlighted
  def blocks(pen, spec)
    b = spec["blocks"]
    n = b["count"]
    per_row = pen.big? || n <= 10 ? n : (n / 2.0).ceil
    gap = 5
    width = (pen.w - (per_row - 1) * gap) / per_row.to_f
    height = pen.big? ? 50 : 38
    pen.text(0, 15, pen.pick(b, "top"), :cls => "a-t", :bold => true)
    n.times do |i|
      x = (i % per_row) * (width + gap)
      y = 26 + (i / per_row) * (height + gap)
      pen.rect(x, y, width, height, i.zero? ? "o" : "a")
      pen.text(x + width / 2, y + height / 2 + 5, b["value"], :anchor => "middle", :bold => i.zero?)
    end
    y = 26 + (n / per_row.to_f).ceil * (height + gap)
    pen.text(0, y + 15, pen.pick(b, "bottom"), :cls => "o-t", :bold => true)
    y + 22
  end

  # Bars on one scale, each split into parts; marks above and below name moments on that scale
  def rows(pen, spec)
    rows = spec["rows"]
    scale = pen.w / rows.map { |r| r["start"].to_f + r["parts"].sum { |p| p["size"] } }.max.to_f
    height = pen.big? ? 54 : 48
    y = 0
    if spec["above"]
      marks(pen, spec["above"], scale, 14)
      y = 14 + pen.size + 14
    end
    rows.each_with_index do |row, i|
      if row["title"]
        pen.text(0, y + 15, pen.pick(row, "title"), :bold => true)
        y += 24
      end
      x = row["start"].to_f * scale
      row["parts"].each_with_index do |part, j|
        width = part["size"] * scale
        pen.rect(x + 1, y + 1, width - 2, height - 2, part["color"] || "a")
        label = pen.pick(part, "label")
        fits = [label, part["value"]].compact.map { |t| pen.width_of(t) }.max.to_f < width - 8
        if fits && label.nil?
          pen.text(x + width / 2, y + height / 2 + pen.size * 0.36, part["value"], :anchor => "middle", :bold => true)
        elsif fits
          pen.text(x + width / 2, y + height / 2 - 4, label, :anchor => "middle")
          pen.text(x + width / 2, y + height / 2 + pen.size, part["value"], :anchor => "middle", :bold => true)
        elsif j == row["parts"].size - 1
          pen.text(x + width + 10, y + height / 2 - 4, label)
          pen.text(x + width + 10, y + height / 2 + pen.size, part["value"], :bold => true)
        else
          raise "docs_illustrations: \"#{label}\" does not fit its bar at #{pen.w}px"
        end
        x += width
      end
      y += height + (rows[i + 1] && rows[i + 1]["title"] ? 14 : 7)
    end
    if spec["below"]
      marks(pen, spec["below"], scale, y + 14, :tick => true)
      y += 14 + pen.size + 8
    end
    y
  end

  def marks(pen, marks, scale, y, tick: false)
    marks.each do |m|
      label = pen.pick(m, "label")
      at = m["at"] * scale
      x, anchor = pen.place(at, label, m["value"])
      pen.line(at, y - 18, at, y - 13, "l") if tick
      pen.text(x, y, label, :anchor => anchor, :bold => true)
      pen.text(x, y + pen.size + 4, m["value"], :cls => "m", :anchor => anchor)
    end
  end

  # Columns in a row (days, years), some highlighted, with an outline behind each when the
  # amount counts for less than its face value
  def columns(pen, spec)
    c = spec["columns"]
    values = c["values"]
    outline = c["outline"]
    all = values + Array(outline) + [0]
    top = 26
    height = pen.big? ? 190 : 150
    scale = height / (all.max - all.min).to_f
    zero = top + all.max * scale
    slot = pen.w / values.size.to_f
    pad = pen.big? ? [slot * 0.12, 14].min : slot * 0.1
    values.each_with_index do |v, i|
      x = i * slot + pad
      if outline
        pen.rect(x, zero - outline[i] * scale, slot - 2 * pad, outline[i] * scale, "g", 4)
      end
      pen.rect(x, v.negative? ? zero : zero - v * scale, slot - 2 * pad, v.abs * scale, Array(c["marked"]).include?(i) ? "o" : "a", 4)
    end
    pen.line(0, zero, pen.w, zero, "l")
    pen.text(0, 14, pen.pick(c, "title"), :bold => true)
    if (l = c["level"])
      y = zero - l["at"] * scale
      pen.line(0, y, pen.w, y, "d")
      pen.text(pen.w, y + pen.size + 5, pen.pick(l, "label"), :cls => "o-t", :anchor => "end", :bold => true)
    end
    bottom = top + height
    Array(c["below"]).each do |m|
      at = m["at"] * slot
      label = pen.pick(m, "label")
      x, anchor = pen.place(at, label)
      pen.text(x, bottom + pen.size + 6, label, :cls => m["color"] ? "#{m['color']}-t" : "m", :anchor => anchor, :bold => !!m["color"])
      pen.line(at, bottom + 1, at, bottom + 6, "l")
    end
    bottom + (c["below"] ? pen.size + 12 : 4)
  end

  # Values over time (or a payoff over prices) as one or more lines. fall: a highlighted drop between
  # two points; levels: dashed lines across; marks: dots on a line with a label; below: the axis
  def paths(pen, spec)
    c = spec["paths"]
    levels = Array(c["levels"])
    all = c["lines"].flat_map { |l| l["values"].compact } + levels.map { |l| l["at"] }
    top = 30
    height = pen.big? ? 190 : 150
    scale = height / (all.max - all.min).to_f
    py = ->(v) { top + (all.max - v) * scale }
    c["lines"].each do |l|
      step = pen.w / (l["values"].size - 1).to_f
      points = l["values"].each_with_index.filter_map { |v, i| "#{(i * step).round(1)},#{py.(v).round(1)}" if v }
      pen.out << %(<polyline points="#{points.join(' ')}" class="p-#{l['color'] || 'a'}#{' p-dash' if l['dashed']}"/>)
    end
    levels.each do |l|
      y = py.(l["at"])
      pen.line(0, y, pen.w, y, l["color"] == "m" || l["label"].nil? ? "l" : "d")
      pen.text(l["left"] ? 0 : pen.w, l["under"] ? y + pen.size + 4 : y - 6, pen.pick(l, "label"), :cls => l["color"] == "m" ? "m" : "o-t", :anchor => l["left"] ? "start" : "end", :bold => l["color"] != "m")
    end
    if (f = c["fall"])
      values = c["lines"].first["values"]
      step = pen.w / (values.size - 1).to_f
      from, to = f["from"], f["to"]
      x1, x2 = from * step, to * step
      pen.line(x1, py.(values[from]), x2, py.(values[from]), "d")
      pen.line(x2, py.(values[from]), x2, py.(values[to]), "d")
      pen.out << [[x1, from], [x2, to]].map { |x, i| %(<circle cx="#{x.round(1)}" cy="#{py.(values[i]).round(1)}" r="5" class="o-t"/>) }.join
      pen.text(x1, py.(values[from]) - 12, f["high"], :anchor => "middle", :bold => true)
      pen.text(x2, py.(values[to]) + pen.size + 10, f["low"], :anchor => "middle", :bold => true)
      pen.text(x2 + 10, (py.(values[from]) + py.(values[to])) / 2 + 4, f["label"], :cls => "o-t", :bold => true)
    end
    Array(c["marks"]).each do |m|
      values = c["lines"][m["line"].to_i]["values"]
      x = m["at"] * pen.w / (values.size - 1).to_f
      y = py.(values[m["at"]])
      cls = "#{m['color'] || 'o'}-t"
      pen.out << %(<circle cx="#{x.round(1)}" cy="#{y.round(1)}" r="5" class="#{cls}"/>)
      label = pen.pick(m, "label")
      lx, anchor = pen.place(x, label) if label
      pen.text(lx, m["under"] ? y + pen.size + 10 : y - 12, label, :cls => cls, :anchor => anchor, :bold => true) if label
    end
    x = 0
    c["lines"].each do |l|
      next unless l["label"]
      label = pen.pick(l, "label")
      pen.text(x, 14, label, :cls => "#{l['color'] || 'a'}-t", :bold => true)
      x += pen.width_of(label) + 24
    end
    bottom = top + height + (c["fall"] || Array(c["marks"]).any? { |m| m["under"] } ? pen.size + 14 : 6)
    axis(pen, c["below"], pen.w / (c["lines"].first["values"].size - 1).to_f, bottom)
  end

  # Labels under a drawing, at a position on its horizontal axis
  def axis(pen, marks, step, y)
    return y unless marks
    marks.each do |m|
      label = pen.pick(m, "label")
      x, anchor = pen.place(m["at"] * step, label)
      pen.text(x, y + pen.size, label, :cls => "m", :anchor => anchor)
    end
    y + pen.size + 8
  end

  # Observations as dots, with the dots in marked highlighted; across and up name the axes. line is
  # one straight line from [x, y] to [x, y]; lines draws several, each with its points ("at"), so a
  # curve too, and a label
  def points(pen, spec)
    c = spec["points"]
    dots = c["dots"]
    ends = Array(c["line"])
    lines = Array(c["lines"])
    lines += [{ "at" => ends, "color" => c["line_color"], "label" => c["line_label"], "label_short" => c["line_label_short"] }] if ends.any?
    xs, ys = (dots + lines.flat_map { |l| l["at"] }).transpose
    named = lines.select { |l| l["label"] }
    # one line is named beside the axis title; several get a row of their own
    top = named.size > 1 ? 30 + pen.size + 8 : 30
    height = pen.big? ? 210 : 170
    px = ->(v) { 8 + (v - xs.min) * (pen.w - 16) / (xs.max - xs.min).to_f }
    py = ->(v) { top + 8 + (ys.max - v) * (height - 16) / (ys.max - ys.min).to_f }
    pen.text(0, 14, pen.pick(c, "up"), :bold => true)
    pen.line(0, top + height, pen.w, top + height, "l")
    if c["gaps"] && ends.size == 2 # the distance of every dot to the line
      (x1, y1), (x2, y2) = ends
      dots.each { |x, y| pen.line(px.(x), py.(y), px.(x), py.(y1 + (y2 - y1) * (x - x1) / (x2 - x1).to_f), "d") }
    end
    radius = (pen.big? ? 6 : 5) - (dots.size > 60 ? 2 : 0) - (dots.size > 200 ? 1 : 0)
    dots.each_with_index do |(x, y), i|
      pen.out << %(<circle cx="#{px.(x).round(1)}" cy="#{py.(y).round(1)}" r="#{radius}" class="#{Array(c['marked']).include?(i) ? 'o-t' : 'a-t'}"/>)
    end
    lines.each do |l|
      at = l["at"].map { |x, y| "#{px.(x).round(1)},#{py.(y).round(1)}" }.join(" ")
      pen.out << %(<polyline points="#{at}" class="p-#{l['color'] || 'o'}#{' p-dash' if l['dashed']}"/>)
    end
    x = 0
    named.each do |l|
      label = pen.pick(l, "label")
      if named.size == 1
        pen.text(pen.w, 14, label, :cls => "#{l['color'] || 'o'}-t", :anchor => "end", :bold => true)
      else
        pen.text(x, 14 + pen.size + 8, label, :cls => "#{l['color'] || 'o'}-t", :bold => true)
        x += pen.width_of(label) + 24
      end
    end
    pen.text(pen.w, top + height + pen.size + 6, pen.pick(c, "across"), :cls => "m", :anchor => "end")
    top + height + pen.size + 12
  end
end
