# The start page of the Playground (_includes/mcp-chat.html) shows results, so each example prompt
# there carries a small drawing of one of its own charts: {{ "mcp-mag7-value" | chart_thumb }}.
# Drawn here as SVG, so the page needs neither the chart library nor the chart data to show it.
require_relative "article_chart_data"

module PlaygroundThumbs
  W = 240
  H = 72
  PAD = 5
  TONES = %w[a o m m].freeze

  module_function

  def svg(chart)
    part = chart["tabs"] ? chart["tabs"].first : chart
    body = case part["type"]
           when "line" then line(part)
           when "bar" then bars(part)
           when "hbar" then rows(part)
           when "scatter" then dots(part)
           when "heatmap" then cells(part)
           end
    body && %(<svg class="mcpc-thumb" viewBox="0 0 #{W} #{H}" aria-hidden="true" focusable="false">#{body}</svg>)
  end

  def n(value) = value.round(1).to_s.sub(/\.0\z/, "")

  # from a value to its height, with zero in view for a bar or when the values cross it
  def scale(values, from, to, zero: false)
    low, high = values.minmax
    low = [low, 0].min if zero
    high = [high, 0].max if zero
    span = (high - low).zero? ? 1 : (high - low).to_f
    ->(v) { from + (v - low) / span * (to - from) }
  end

  def line(part)
    series = part["series"].first(4)
    y = scale(series.flat_map { |s| s["data"].compact }, H - PAD, PAD)
    last = [part["x"].size - 1, 1].max.to_f
    drawn = series.map do |s|
      s["data"].each_with_index.filter_map { |v, i| v && [PAD + i / last * (W - 2 * PAD), y.(v)] }
    end
    out = drawn.zip(TONES).reverse.map { |pts, tone| %(<polyline class="th-l th-#{tone}" points="#{pts.map { |x, v| "#{n(x)},#{n(v)}" }.join(' ')}"/>) }
    values = series.flat_map { |s| s["data"].compact }
    out.unshift(%(<line class="th-0" x1="#{PAD}" x2="#{W - PAD}" y1="#{n(y.(0))}" y2="#{n(y.(0))}"/>)) if values.min.negative? && values.max.positive?
    out.join
  end

  def bars(part)
    series = part["series"].first(2)
    y = scale(series.flat_map { |s| s["data"].compact }, H - PAD, PAD, zero: true)
    group = (W - 2.0 * PAD) / part["x"].size
    wide = group * 0.7 / series.size
    out = +""
    series.each_with_index do |s, j|
      s["data"].each_with_index do |v, i|
        next unless v

        top, base = [y.(v), y.(0)].minmax
        out << %(<rect class="th-#{TONES[j]}" x="#{n(PAD + group * (i + 0.15) + j * wide)}" y="#{n(top)}" width="#{n(wide * 0.92)}" height="#{n([base - top, 1].max)}" rx="1.5"/>)
      end
    end
    out << %(<line class="th-0" x1="#{PAD}" x2="#{W - PAD}" y1="#{n(y.(0))}" y2="#{n(y.(0))}"/>)
  end

  def rows(part)
    all = part["series"].first["data"].each_with_index.reject { |v, _| v.nil? }.sort_by { |v, _| -v }.first(6)
    x = scale(all.map(&:first), PAD, W - PAD, zero: true)
    high = (H - 2.0 * PAD) / all.size
    marked = part["highlight"] || all.first.last
    all.each_with_index.map do |(v, i), row|
      left, right = [x.(v), x.(0)].minmax
      %(<rect class="th-#{i == marked ? 'a' : 'm'}" x="#{n(left)}" y="#{n(PAD + row * high)}" width="#{n([right - left, 1].max)}" height="#{n(high * 0.66)}" rx="1.5"/>)
    end.join
  end

  def dots(part)
    points = part["points"]
    x = scale(points.map { |p| p["x"] }, 16, W - 12)
    y = scale(points.map { |p| p["y"] }, H - 14, 9)
    axes = %(<polyline class="th-0" points="#{PAD},#{PAD} #{PAD},#{H - PAD} #{W - PAD},#{H - PAD}"/>)
    axes + points.each_with_index.map { |p, i| %(<circle class="th-#{i == part['highlight'] ? 'o' : 'a'}" cx="#{n(x.(p['x']))}" cy="#{n(y.(p['y']))}" r="4.5"/>) }.join
  end

  def cells(part)
    flat = part["values"].flatten.compact
    flat = flat.reject { |v| v >= 1 } if flat.max <= 1
    tone = scale(flat, 0.12, 0.95)
    wide = (W - 2.0 * PAD) / part["x"].size
    high = (H - 2.0 * PAD) / part["values"].size
    part["values"].each_with_index.flat_map do |row, j|
      row.each_with_index.filter_map do |v, i|
        v && %(<rect class="th-a" x="#{n(PAD + i * wide)}" y="#{n(PAD + j * high)}" width="#{n(wide - 1.5)}" height="#{n(high - 1.5)}" rx="1.5" fill-opacity="#{tone.(v).clamp(0.12, 1).round(2)}"/>)
      end
    end.join
  end

  module Filter
    def chart_thumb(id)
      chart = ArticleChartData.charts(@context.registers[:site])[id] or raise "playground: no chart #{id}"
      PlaygroundThumbs.svg(chart).to_s
    end
  end
end

Liquid::Template.register_filter(PlaygroundThumbs::Filter)
