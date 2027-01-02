# frozen_string_literal: true

require "cgi"

# The illustrations on the Finance Toolkit metric pages, drawn as inline SVG from
# _data/docs_illustrations/: a price cut into the earnings behind it, a timeline of cash.
# Every figure is drawn twice, for wide and for narrow screens (_sass/_docs-illustrations.scss
# shows one of them), so labels stay readable on a phone. Colours: a (blue) and o (orange) are
# the parts, r (outlined) the result, the same as in the formula under the figure.
module DocsIllustrations
  DRAWINGS ||= {} # filled by docs_drawings/, one drawing per page
  WIDE = 930
  NARROW = 340
  @strict = true # an offline check turns it off to list everything that is missing at once
  singleton_class.send(:attr_accessor, :strict)
  GRAPHS = {} # page => number of graphs drawn, each of which needs an axis

  module_function

  def kind(spec)
    return "draw" if spec["draw"]
    (%w[blocks rows columns paths points] + SCENES).find { |k| spec[k] }
  end

  def figure(spec, name)
    own = DRAWINGS[name] if spec["draw"]
    kind = kind(spec)
    raise "docs_illustrations: #{name} has no figure" if kind.nil? || (kind == "draw" && own.nil?)
    svgs = [[WIDE, "wide"], [NARROW, "narrow"]].map do |width, cls|
      pen = Pen.new(width, name, spec)
      heading, down = pen.heading(spec["title"])
      height = own ? own.call(pen) : send(kind, pen, spec)
      down -= 20 if pen.untitled
      body = down.zero? ? pen.out : %(#{heading}<g transform="translate(0 #{down})">#{pen.out}</g>)
      %(<svg class="docs-ill__#{cls}" viewBox="0 0 #{width} #{(height + down).round}" aria-hidden="true" focusable="false">#{body}</svg>)
    end
    axes = spec["yaxis"].is_a?(Array) ? spec["yaxis"].size : GRAPHS[name].to_i
    raise "docs_illustrations: #{name} has a graph without a named vertical axis (yaxis:)" if @strict && (spec["yaxis"].nil? ? GRAPHS[name].to_i.positive? : axes < GRAPHS[name].to_i)
    %(<figure class="docs-ill" role="img" aria-label="#{CGI.escapeHTML(spec['alt'].to_s.strip)}">#{svgs.join}</figure>)
  end

  class Pen
    attr_reader :out, :w, :size, :untitled

    # the page's entry says which colours are terms of its formula and names the axes of its graphs
    def initialize(width, page = nil, spec = {})
      @page = page
      @terms = DocsValueTable.terms(spec).map { |_, tone| self.class::INKS[tone.to_sym] } if DocsValueTable.any?(spec)
      @axes = spec["yaxis"]
      @w = width
      @page = page
      @out = +""
      @size = big? ? 15 : 12
    end

    def big?
      w == WIDE
    end

    # The heading of the page's entry (title), over as many lines as it needs. It replaces the
    # drawing's own short title. Returns the text and the room it takes.
    def heading(title)
      return ["", 0] unless title
      @headed = true
      lines = title.strip.split.each_with_object([+""]) { |word, all| width_of("#{all.last} #{word}") * 1.06 > w && !all.last.empty? ? all << +word : all.last << (all.last.empty? ? word : " #{word}") }
      t(0, 14, lines.join("|"))
      text = @out
      @out = +""
      [text, lines.size * (size + 4) + s(16, 14)]
    end

    def pick(item, key)
      (!big? && item["#{key}_short"]) || item[key]
    end

    def text(x, y, value, cls: "t", anchor: "start", bold: false, size: @size)
      return if value.to_s.empty?
      cls = "t" if cls.to_s.empty? # without a style a label is black, which can't be read on the dark theme
      out << %(<text x="#{x.round(1)}" y="#{y.round(1)}" class="#{cls}" text-anchor="#{anchor}" font-size="#{size}" font-weight="#{bold ? 600 : 400}">#{CGI.escapeHTML(value.to_s)}</text>)
    end

    def rect(x, y, width, height, cls, radius = 6)
      out << %(<rect x="#{x.round(1)}" y="#{y.round(1)}" width="#{[width, 1].max.round(1)}" height="#{height.round(1)}" rx="#{radius}" class="#{cls}"/>)
    end

    def line(x1, y1, x2, y2, cls)
      out << %(<line x1="#{x1.round(1)}" y1="#{y1.round(1)}" x2="#{x2.round(1)}" y2="#{y2.round(1)}" class="#{cls}"/>)
    end

    # the width of each character in semibold Inter, the font of the site, in thousandths of the size
    WIDTHS = " !\"\#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_abcdefghijklmnopqrstuvwxyz{}²¹Φ⁻".chars.zip(%w[
      252 321 523 644 650 1004 663 326 373 373 540 673 319 465 319 379 660 423 623 636 666 612 640 576 640 640 319
      329 673 673 673 543 999 728 659 737 722 605 588 749 746 277 580 703 565 922 759 769 645 773 652 650 660 736
      728 1020 720 713 652 373 379 373 481 469 574 624 583 624 591 389 625 612 262 262 569 262 900 612 609 624 624
      397 549 353 612 587 839 569 588 566 455 455 454 324 821 338
    ].map(&:to_i)).to_h

    # a little under the semibold width, which is 1.06 times this
    def width_of(value, size = @size)
      value.to_s.each_char.sum { |c| WIDTHS.fetch(c, 640) } * size / 1060.0
    end

    # one of two values, for the wide and the narrow drawing
    def s(wide, narrow)
      big? ? wide : narrow
    end

    # A label. Two strings are the wide and the narrow wording, | starts a new line
    def t(x, y, value, cls = "t", at = :start, bold: true, size: @size)
      value = s(*value) if value.is_a?(Array)
      value.to_s.split("|").each_with_index { |v, i| text(x, y + i * (size + 4), v, :cls => cls, :anchor => { :start => "start", :mid => "middle", :end => "end" }[at], :bold => bold, :size => size) }
    end

    def shape(points, cls, width: nil)
      path("#{poly(points)}Z", cls, :width => width)
    end

    # a flowing line through points
    def curve(points, cls, width: nil, close: "")
      d = +"M#{points[0].map { |v| v.round(1) }.join(' ')}"
      points.each_cons(2).with_index do |((x1, y1), (x2, y2)), i|
        x0, y0 = points[[i - 1, 0].max]
        x3, y3 = points[[i + 2, points.size - 1].min]
        d << "C#{(x1 + (x2 - x0) / 6.0).round(1)} #{(y1 + (y2 - y0) / 6.0).round(1)} #{(x2 - (x3 - x1) / 6.0).round(1)} #{(y2 - (y3 - y1) / 6.0).round(1)} #{x2.round(1)} #{y2.round(1)}"
      end
      path(d + close, cls, :width => width)
    end

    # a slice between two angles (0 is up, clockwise, 1 is a full turn); inner cuts out a ring
    def slice(cx, cy, radius, from, to, cls, inner: 0)
      at = ->(r, a) { [(cx + r * Math.sin(a * 2 * Math::PI)).round(1), (cy - r * Math.cos(a * 2 * Math::PI)).round(1)].join(" ") }
      big = to - from > 0.5 ? 1 : 0
      back = inner.zero? ? "L#{cx.round(1)} #{cy.round(1)}" : "L#{at.(inner, to)}A#{inner} #{inner} 0 #{big} 0 #{at.(inner, from)}"
      path("M#{at.(radius, from)}A#{radius} #{radius} 0 #{big} 1 #{at.(radius, to)}#{back}Z", cls)
    end

    def arrow(x1, y1, x2, y2, color = "m")
      line(x1, y1, x2, y2, "s-#{color}")
      head(x2, y2, Math.atan2(y2 - y1, x2 - x1) * 180 / Math::PI, "#{color}-t", s(7, 5))
    end

    # a person of a given height, standing on y
    def person(x, y, high, cls)
      circle(x, y - high * 0.82, high * 0.17, cls)
      path("M#{(x - high * 0.25).round(1)} #{y.round(1)}v#{(-high * 0.36).round(1)}a#{(high * 0.25).round(1)} #{(high * 0.24).round(1)} 0 0 1 #{(high * 0.5).round(1)} 0v#{(high * 0.36).round(1)}Z", cls)
    end

    # a sheet of paper with a folded corner and a few written lines
    def sheet(x, y, wide, high, cls, lines: 4)
      f = wide * 0.2
      shape([[x, y], [x + wide - f, y], [x + wide, y + f], [x + wide, y + high], [x, y + high]], cls)
      shape([[x + wide - f, y], [x + wide, y + f], [x + wide - f, y + f]], "f-m f-more")
      lines.times { |i| line(x + wide * 0.15, y + high * (0.34 + i * 0.13), x + wide * (i == lines - 1 ? 0.6 : 0.85), y + high * (0.34 + i * 0.13), "s-m thin") }
    end

    # a pile of coins seen from the side
    def pile(x, y, count, wide, cls, thick: 9)
      count.times { |i| rect(x - wide / 2, y - (i + 1) * thick, wide, thick - 1.5, cls, thick / 2.5) }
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
      lx, anchor = x + 10, "start" if label && m["right"] # beside the point, clear of a falling line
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
