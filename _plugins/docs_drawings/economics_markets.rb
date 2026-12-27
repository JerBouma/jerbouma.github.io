# frozen_string_literal: true

# The drawings on the pages about rates, resources, work and risk, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # five steps up, two steps back
  DRAWINGS["economics/real-interest-rate"] = lambda do |d|
    base, sw, sh, x0 = d.s(232, 212), d.s(92, 48), d.s(34, 31), d.s(120, 12)
    5.times { |i| d.rect(x0 + i * sw, base - (i + 1) * sh, d.s(5 * sw + 60, d.w - x0) - i * sw, sh, i < 3 ? "u-a" : "f-o f-more", 0); d.line(x0 + i * sw, base - i * sh, x0 + i * sw, base - (i + 1) * sh, "inner") }
    px = x0 + 2.5 * sw
    d.person(px, base - 3 * sh, d.s(72, 58), "a-t")
    gx = x0 + 4.5 * sw
    d.circle(gx, base - 5 * sh - d.s(59, 47), d.s(12, 10), "g")
    d.path("M#{gx - d.s(18, 14)} #{base - 5 * sh}v#{-d.s(26, 20)}a#{d.s(18, 14)} #{d.s(17, 14)} 0 0 1 #{d.s(36, 28)} 0v#{d.s(26, 20)}Z", "g")
    d.path("M#{gx - d.s(26, 18)} #{base - 5 * sh - d.s(40, 34)}Q#{(gx + px) / 2} #{base - 5 * sh - d.s(56, 60)} #{px + d.s(22, 16)} #{base - 3 * sh - d.s(72, 58)}", "p-o", :width => 2.5)
    d.head(px + d.s(14, 10), base - 3 * sh - d.s(66, 50), 140, "o-t", d.s(9, 7))
    d.t(x0 + 5 * sw + d.s(76, 0), base - 4.4 * sh, ["The bond pays 5%: five steps up", ""], "t") if d.big?
    d.t(x0 + 5 * sw + 76, base - 3.3 * sh, "Prices rise 2%: two steps back", "o-t") if d.big?
    d.t(x0 + 5 * sw + 76, base - 2.2 * sh, "Really gained: 3%", "a-t") if d.big?
    unless d.big?
      d.t(0, 16, "The bond pays 5%: five up", "t")
      d.t(0, 36, "Prices rise 2%: two back", "o-t")
      d.t(0, base + 22, "Really gained: 3%", "a-t")
    end
    d.line(0, base, d.w, base, "l")
    base + d.s(6, 30)
  end

  # yields by maturity with the slope between two of them
  DRAWINGS["economics/yield-curve-slope"] = lambda do |d|
    left, top, h = 6, 26, d.s(190, 168)
    w = d.w - d.s(200, 30)
    x = ->(m) { left + 18 + Math.log(m / 0.25) / Math.log(120) * (w - 24) }
    y = ->(v) { top + h - (v - 2.4) * h / 2.1 }
    pts = [[0.25, 3], [0.5, 2.98], [1, 3.05], [2, 3.25], [3, 3.45], [5, 3.7], [7, 3.86], [10, 4], [20, 4.18], [30, 4.2]]
    at = pts.map { |m, v| [x.(m), y.(v)] }
    d.shape([[x.(0.25), y.(3)], [x.(10), y.(3)], [x.(10), y.(4)]], "f-a")
    d.curve(at, "p-m", :width => 3)
    at.each { |a, b| d.circle(a, b, 3.5, "m") }
    d.path("M#{x.(0.25)} #{y.(3)}H#{x.(10)}V#{y.(4)}", "p-t p-dash")
    d.circle(x.(0.25), y.(3), 8, "o-t")
    d.circle(x.(10), y.(4), 8, "a-t")
    d.t(x.(0.25) + 2, y.(3) + 28, ["3-month bill: 3%", "3 months: 3%"], "o-t")
    d.t(x.(10) - 6, y.(4) - 16, ["10-year bond: 4%", "10 years: 4%"], "a-t", :end)
    d.t(x.(10) + 12, y.(3.5) + 5, ["1 point", "+1"], "t")
    [[0.25, "3m"], [1, "1y"], [3, "3y"], [10, "10y"], [30, "30y"]].each { |m, l| d.t(x.(m), top + h + 20, l, "m", :mid, :bold => false) }
    d.line(0, top + h, left + w, top + h, "l")
    top + h + 28
  end

  # two layers of one curve
  DRAWINGS["economics/yield-decomposition"] = lambda do |d|
    top, h, w = 24, d.s(200, 176), d.w - d.s(200, 6)
    m = [5, 7, 10, 20, 30]
    real = [2.3, 2.38, 2.45, 2.6, 2.65]
    all = [4.7, 4.75, 4.8, 5.0, 4.95]
    x = ->(i) { 8 + i * (w - 16) / 4.0 }
    y = ->(v) { top + h - v * h / 5.3 }
    a, b = all.each_with_index.map { |v, i| [x.(i), y.(v)] }, real.each_with_index.map { |v, i| [x.(i), y.(v)] }
    d.shape(b + [[x.(4), y.(0)], [x.(0), y.(0)]], "u-a")
    d.shape(a + b.reverse, "u-o")
    d.path(d.poly(a), "p-t", :width => 3)
    d.line(x.(0), y.(4.7), x.(0), y.(0), "s-t")
    d.circle(x.(0), y.(4.7), 6, "t")
    d.t(x.(0) + 14, y.(1.05), ["Real return: 2.3%", "Real: 2.3%"], "t")
    d.t(x.(0) + 14, y.(3.35), ["Expected inflation: 2.4%", "Inflation: 2.4%"], "t")
    d.t(x.(0), 14, ["Yield of the five-year bond: 4.7%", "Five-year yield: 4.7%"], "t")
    m.each_with_index { |v, i| d.t(x.(i), top + h + 20, v == 5 ? "5 years" : v.to_s, v == 5 ? "t" : "m", i.zero? ? :start : i == 4 ? :end : :mid, :bold => v == 5) }
    if d.big?
      d.t(w + 12, y.(3.8), "Ordinary bond less the|inflation-linked bond", "o-t")
      d.t(w + 12, y.(1.4), "Inflation-linked bond", "a-t")
    end
    d.line(0, top + h, w, top + h, "l")
    top + h + 28
  end

  # a doughnut with two bites taken by others
  DRAWINGS["economics/net-liquidity"] = lambda do |d|
    r = d.s(114, 98)
    cx, cy = d.s(400, 128), r + 14
    d.slice(cx, cy, r, 0.31, 0.995, "u-a", :inner => r * 0.36)
    [[0.005, 0.2, 14, "u-o"], [0.205, 0.3, 20, "u-m"]].each { |a, b, o, cls| t = (a + b) * Math::PI; d.slice(cx + o * Math.sin(t), cy - o * Math.cos(t), r, a, b, cls, :inner => r * 0.36) }
    26.times { |i| a = 0.335 + (i * 0.38196 % 1) * 0.63; q = r * (0.48 + (i * 7 % 10) * 0.044); t = a * 2 * Math::PI; x, y = cx + q * Math.sin(t), cy - q * Math.cos(t); d.path("M#{x} #{y}l#{5 * Math.cos(i)} #{5 * Math.sin(i)}", i.even? ? "p-t" : "p-o", :width => 3) }
    d.t(cx, cy + 9, "70", "a-t", :mid, :size => d.s(28, 24))
    lx = cx + r + d.s(40, 28)
    d.t(lx, cy - r * 0.62, ["The Treasury's cash account: 20", "Treasury:|20"], "o-t")
    d.t(lx, cy + r * 0.06, ["Overnight reverse repos: 10", "Repos:|10"], "m")
    d.t(d.s(cx - r - 24, 0), d.s(cy + 4, 16), ["Left for the markets: 70|of the 100 in assets", ""], "a-t", d.s(:end, :start)) if d.big?
    d.t(lx, cy + r * 0.66, "Markets:|70 of 100", "a-t") unless d.big?
    2 * r + 28
  end

  # a ball that rests at the bottom of a bowl
  DRAWINGS["economics/natural-rate-of-interest"] = lambda do |d|
    cx, w, top, h = d.s(390, 170), d.s(270, 160), 26, d.s(170, 146)
    y = ->(k) { top + h - (k * k) * h }
    pts = (-20..20).map { |i| k = i / 20.0; [cx + k * w, y.(k)] }
    d.shape(pts.select { |a, _| a <= cx } + [[cx, top], [cx - w, top]], "f-a")
    d.shape(pts.select { |a, _| a >= cx } + [[cx + w, top], [cx, top]], "f-o")
    d.path(d.poly(pts), "p-t", :width => 4)
    d.circle(cx, y.(0) - d.s(20, 16), d.s(18, 14), "t")
    d.t(cx, y.(0) - d.s(52, 44), "2%", "t", :mid, :size => d.s(26, 20))
    [[-0.62, -1, "a"], [0.62, 1, "o"]].each { |k, s, c| x = cx + k * w; d.circle(x, y.(k) - d.s(20, 15), d.s(12, 9), "g"); d.arrow(x - s * 10, y.(k) - d.s(6, 4), x - s * d.s(74, 44), y.(k - s * 0.24) - d.s(16, 12), c) }
    d.t(d.s(cx - w - 16, 0), d.s(top + 40, 16), ["A lower rate:|it runs hot", "Lower: too hot"], "a-t", d.s(:end, :start))
    d.t(d.s(cx + w + 16, d.w), d.s(top + 40, 16), ["A higher rate:|it cools down", "Higher: too cold"], "o-t", d.s(:start, :end))
    d.t(cx, top + h + 26, ["Trend growth of 1.5% and other forces of 0.5%", "Growth 1.5% plus 0.5%"], "m", :mid, :bold => false)
    top + h + 34
  end

  # countries by their credit rating
  DRAWINGS["economics/market-risk-premium"] = lambda do |d|
    top, h, w = 22, d.s(196, 172), d.w - d.s(210, 4)
    names = ["Aaa", "Aa", "A", "Baa", "Ba", "B", "Caa"]
    extra = [0, 0.6, 1.1, 2.0, 3.0, 5.0, 7.4]
    y = ->(v) { top + h - v * h / 12.0 }
    x = ->(i) { (i + 0.5) * w / 7.0 }
    d.rect(0, y.(4), w, y.(0) - y.(4), "u-a", 0)
    pts = extra.each_with_index.map { |v, i| [x.(i), y.(4 + v)] }
    d.shape([[0, y.(4)]] + pts + [[w, y.(12)], [w, y.(4)]], "f-o")
    d.curve(pts, "p-o p-dash", :width => 2)
    pts.each_with_index { |(a, b), i| d.line(a, y.(4), a, b, i == 4 ? "s-o" : "s-m"); d.circle(a, b, i == 4 ? 9 : 5, i == 4 ? "o-t" : "m") }
    d.t(x.(4) - 14, y.(7) - 10, ["This country: 7%", "7%"], "o-t", :end)
    d.t(12, y.(1.8), ["Premium of a mature market: 4%", "Mature market: 4%"], "t")
    names.each_with_index { |n, i| d.t(x.(i), top + h + 20, n, i == 4 ? "o-t" : "m", :mid, :bold => i == 4) }
    d.t(d.s(w + 14, 0), d.s(y.(9), 14), ["On top: 3% for the|risk of the country", "On top: 3% for the country"], "o-t")
    d.t(d.s(w + 14, 0), top + h + d.s(20, 42), ["Credit rating", "Credit rating of the country"], "m", :start, :bold => false)
    top + h + d.s(28, 50)
  end

  # two taps, one opened further
  DRAWINGS["economics/credit-impulse"] = lambda do |d|
    base = d.s(226, 206)
    [[d.s(210, 78), 5, ["A year ago: 5", "Last year: 5"], "f-a f-more", "a-t"], [d.s(590, 248), 8, ["This year: 8", "This year: 8"], "u-a", "a-t"]].each_with_index do |(cx, v, label, cls, tc), i|
      k = d.s(1.0, 0.74)
      sw = v * d.s(6.4, 5)
      d.path("M#{cx - 150 * k + 40} 62H#{cx - 10}Q#{cx + 26 * k} 62 #{cx + 26 * k} #{62 + 34 * k}", "p-m", :width => 34 * k)
      d.rect(cx - 52 * k, 22, 10 * k, 26, "u-m", 2)
      d.out << %(<g transform="rotate(#{i.zero? ? 0 : -28} #{cx - 47 * k} 22)">)
      d.rect(cx - 82 * k, 14, 70 * k, 12, "u-m", 6)
      d.out << "</g>"
      sx = cx + 26 * k
      y1 = 62 + 34 * k
      d.shape([[sx - sw / 2, y1], [sx + sw / 2, y1], [sx + sw / 2, base], [sx - sw / 2, base]], cls)
      d.shape([[sx + sw / 2 - 3 * d.s(6.4, 5), y1], [sx + sw / 2, y1], [sx + sw / 2, base], [sx + sw / 2 - 3 * d.s(6.4, 5), base]], "u-o") if i == 1
      d.out << %(<ellipse cx="#{sx}" cy="#{base}" rx="#{sw * 1.6}" ry="#{d.s(12, 9)}" class="#{cls}"/>)
      d.t(sx - d.s(60, 34), base - 30, label, tc, :end) if d.big?
      d.t(sx, base + 30, label, tc, :mid) unless d.big?
    end
    d.t(d.s(d.w, d.w), d.s(150, base + 52), ["Impulse: 3 points|more new credit", "Impulse: 3 more"], "o-t", :end)
    base + d.s(16, 60)
  end

  # all running loans, and the rate a new one gets
  DRAWINGS["economics/outstanding-mortgage-rates"] = lambda do |d|
    n = [2, 6, 11, 15, 17, 15, 11, 6, 2]
    top, h, w = 44, d.s(170, 150), d.w - d.s(40, 6)
    slot = w / 11.0
    x = ->(rate) { (rate - 2.5) / 0.5 * slot + slot / 2 }
    y = ->(v) { top + h - v * h / 18.0 }
    n.each_with_index { |v, i| d.rect(i * slot + 2, y.(v), slot - 4, y.(0) - y.(v), "u-o", 3) }
    d.line(x.(4.5), y.(17) - 4, x.(4.5), y.(17) - 14, "s-o")
    d.t(x.(4.5), y.(17) - 20, ["Average of all running loans: 4.5%", "Running loans: 4.5%"], "o-t", :mid)
    d.line(x.(6), top - 4, x.(6), y.(0), "s-a dash")
    d.t(x.(6) + 10, top + d.s(20, 46), ["New loans: 6%", "New: 6%"], "a-t")
    d.arrow(x.(4.5) + 8, y.(14.6), x.(6) - 6, y.(14.6), "a") if d.big?
    d.t(x.(6) + 10, top + d.s(42, 64), ["Moving house would cost 1.5 points more", "1.5 more"], "m", :start, :bold => false)
    [3, 4, 5, 6, 7].each { |v| d.t(x.(v), top + h + 20, "#{v}%", "m", :mid, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    top + h + 28
  end

  # a light bulb that burns on imported energy
  DRAWINGS["economics/energy-import-dependency"] = lambda do |d|
    r = d.s(88, 78)
    cx, cy = d.s(380, 116), r + 34
    bulb = "M#{cx - r * 0.42} #{cy + r * 1.28}C#{cx - r * 0.46} #{cy + r * 0.9} #{cx - r} #{cy + r * 0.62} #{cx - r} #{cy}A#{r} #{r} 0 0 1 #{cx + r} #{cy}C#{cx + r} #{cy + r * 0.62} #{cx + r * 0.46} #{cy + r * 0.9} #{cx + r * 0.42} #{cy + r * 1.28}Z"
    id = "bulb-#{d.s("w", "n")}"
    top, h = cy - r, r * 2.28
    lv = top + h * 0.44
    d.out << %(<clipPath id="#{id}"><path d="#{bulb}"/></clipPath><g clip-path="url(##{id})">)
    d.rect(cx - r, top, 2 * r, lv - top, "f-a f-more", 0)
    d.rect(cx - r, lv, 2 * r, h, "u-o", 0)
    d.out << "</g>"
    d.path("M#{cx - r * 0.2} #{cy + r * 1.26}V#{cy + r * 0.3}L#{cx - r * 0.42} #{cy - r * 0.04}L#{cx - r * 0.1} #{cy + r * 0.12}L#{cx + r * 0.1} #{cy - r * 0.04}L#{cx + r * 0.42} #{cy + r * 0.12}L#{cx + r * 0.2} #{cy + r * 0.3}V#{cy + r * 1.26}", "p-t", :width => 2)
    3.times { |i| d.rect(cx - r * 0.4, cy + r * 1.32 + i * 9, r * 0.8, 7, "u-m", 3) }
    [-150, -118, -90, -62, -30].each { |a| t = a * Math::PI / 180; d.line(cx + (r + 9) * Math.cos(t), cy + (r + 9) * Math.sin(t), cx + (r + 24) * Math.cos(t), cy + (r + 24) * Math.sin(t), "s-m") }
    d.t(cx + r + d.s(40, 28), cy - r * 0.34, ["Made at home: 40 of the 100 it uses", "Own: 40"], "a-t")
    d.t(cx + r + d.s(40, 28), cy + r * 0.66, ["Imported, less what it exports: 60", "Imported:|60"], "o-t")
    cy + r * 1.32 + 32
  end

  # a power grid with three homes that are not on it
  DRAWINGS["economics/electricity-access"] = lambda do |d|
    rnd = Random.new(21)
    w, h, top = d.w, d.s(180, 230), 30
    pts = []
    n = 0
    while pts.size < 100 && n < 90_000
      n += 1
      a = [14 + rnd.rand * (w - 28), top + 8 + rnd.rand * (h - 16)]
      pts << a if pts.all? { |b| Math.hypot(a[0] - b[0], a[1] - b[1]) > d.s(29, 19.5) }
    end
    off = [pts.max_by { |a, b| a - b }, pts.min_by { |a, b| a - b }, pts.max_by { |a, b| a + b }].uniq
    on = pts - off
    linked, rest = [on.min_by { |a, b| Math.hypot(a - w / 2, b - top - h / 2) }], nil
    rest = on - linked
    until rest.empty?
      a, b = rest.map { |q| [linked.min_by { |z| Math.hypot(z[0] - q[0], z[1] - q[1]) }, q] }.min_by { |z, q| Math.hypot(z[0] - q[0], z[1] - q[1]) }
      d.line(a[0], a[1], b[0], b[1], "b-a")
      linked << b
      rest.delete(b)
    end
    on.each { |a, b| d.circle(a, b, d.s(6, 4.5), "o-t") }
    off.each { |a, b| d.circle(a, b, d.s(7, 5.5), "g") }
    d.t(0, 16, ["97 people with electricity at home", "With electricity: 97"], "o-t")
    d.t(d.w, 16, ["3 without", "Without: 3"], "m", :end)
    top + h + 6
  end

  # a drop of water, filled for the most part
  DRAWINGS["economics/safe-drinking-water"] = lambda do |d|
    h = d.s(226, 200)
    cx, top = d.s(360, 108), 10
    k = h / 200.0
    shape = "M#{cx} #{top}C#{cx + 20 * k} #{top + 44 * k} #{cx + 76 * k} #{top + 84 * k} #{cx + 76 * k} #{top + 126 * k}A#{76 * k} #{74 * k} 0 0 1 #{cx - 76 * k} #{top + 126 * k}C#{cx - 76 * k} #{top + 84 * k} #{cx - 20 * k} #{top + 44 * k} #{cx} #{top}Z"
    d.path(shape, "f-a")
    id = "drop-#{d.s("w", "n")}"
    lv = top + h * 0.28
    d.out << %(<clipPath id="#{id}"><path d="#{shape}"/></clipPath><g clip-path="url(##{id})">)
    d.path("M#{cx - 90 * k} #{lv}q#{30 * k} -10 #{60 * k} 0t#{60 * k} 0t#{60 * k} 0V#{top + h}H#{cx - 90 * k}Z", "u-o")
    d.out << "</g>"
    d.path("M#{cx - 50 * k} #{top + 122 * k}Q#{cx - 46 * k} #{top + 164 * k} #{cx - 12 * k} #{top + 176 * k}", "p-t", :width => 4)
    d.t(cx, top + h * 0.66, "88", "t", :mid, :size => d.s(44, 36))
    lx = cx + d.s(130, 84)
    d.t(lx, top + h * 0.2, ["12 of 100 people have to do|without safe water at home", "Without:|12"], "m")
    d.t(lx, top + h * 0.62, ["88 of 100 use water that is|safely managed", "Safe water:|88 of 100"], "o-t")
    top + h + 6
  end

  # the bed of a river, cut through
  DRAWINGS["economics/water-stress"] = lambda do |d|
    l, r, top, h = d.s(130, 4), d.s(650, 336), 44, d.s(170, 146)
    side = ->(k) { d.s(80, 38) * k }
    band = ->(a, b, cls) { d.shape([[l + side.(a), top + a * h], [r - side.(a), top + a * h], [r - side.(b), top + b * h], [l + side.(b), top + b * h]], cls) }
    d.shape([[l - d.s(80, 4), top], [l, top], [l + side.(1), top + h], [r - side.(1), top + h], [r, top], [r + d.s(80, 4), top], [r + d.s(80, 4), top + h + 20], [l - d.s(80, 4), top + h + 20]], "u-m")
    band.(0, 0.18, "u-o")
    band.(0.19, 0.76, "u-a")
    band.(0.77, 1, "f-a f-more")
    m = (l + r) / 2
    d.t(m, top + h * 0.09 + 5, ["Taken out: 20", "Taken out: 20"], "t", :mid)
    d.t(m, top + h * 0.48 + 5, ["Could still be taken: 60", "Could be taken: 60"], "t", :mid)
    d.t(m, top + h * 0.88 + 5, ["Stays for nature: 20", "For nature: 20"], "t", :mid)
    [[0.24, 0.62], [0.72, 0.5]].each { |a, b| x, y = l + (r - l) * a, top + h * b; d.path("M#{x} #{y}q12 -10 24 0l9 -7v14l-9 -7q-12 10 -24 0Z", "t") } if d.big?
    px = r - d.s(60, 44)
    d.path("M#{px} #{top + h * 0.1}V#{top - 26}H#{r + d.s(80, 4)}", "p-o", :width => d.s(12, 9))
    d.t(0, 20, ["A river of 100 a year", "A river of 100"], "t")
    top + h + 24
  end

  # two bins
  DRAWINGS["economics/municipal-recycling-rate"] = lambda do |d|
    floor = d.s(236, 212)
    [[45, d.s(230, 74), "u-m", ["Burned or dumped: 45", "Burned: 45"], "m", false], [55, d.s(560, 246), "u-o", ["Recycled: 55", "Recycled: 55"], "o-t", true]].each do |v, cx, cls, label, tc, rec|
      k = Math.sqrt(v / 55.0) * d.s(1.0, 0.86)
      w, h = 130 * k, 160 * k
      d.shape([[cx - w / 2, floor - h], [cx + w / 2, floor - h], [cx + w * 0.38, floor - 8], [cx - w * 0.38, floor - 8]], cls)
      d.path("M#{cx - w * 0.56} #{floor - h - 5}V#{floor - h - 14}Q#{cx} #{floor - h - 36 * k} #{cx + w * 0.56} #{floor - h - 14}V#{floor - h - 5}Z", cls)
      d.circle(cx + w * 0.3, floor - 9, 9 * k, "u-m")
      if rec
        c, y, q = cx, floor - h * 0.56, 27 * k
        3.times { |i| a = i * 2 * Math::PI / 3 - Math::PI / 2; b = a + 2 * Math::PI / 3 - 0.42; d.path("M#{c + q * Math.cos(a)} #{y + q * Math.sin(a)}L#{c + q * Math.cos(b + 0.1)} #{y + q * Math.sin(b + 0.1)}", "p-t", :width => 6 * k); d.head(c + q * 1.04 * Math.cos(b + 0.32), y + q * 1.04 * Math.sin(b + 0.32), (b + 0.4) * 180 / Math::PI + 60, "t", 12 * k) }
      else
        3.times { |i| d.line(cx - w * 0.2 + i * w * 0.2, floor - h * 0.8, cx - w * 0.17 + i * w * 0.17, floor - h * 0.2, "inner") }
      end
      d.t(cx, floor + 24, label, tc, :mid)
    end
    d.t(0, 16, ["100 of household waste in a year", "Waste of a year: 100"], "a-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # a stream of materials with a loop back
  DRAWINGS["economics/circular-material-use-rate"] = lambda do |d|
    u, y = d.s(0.8, 0.7), d.s(100, 96)
    x1, x2 = d.s(210, 72), d.s(620, 246)
    t = 100 * u
    d.path("M0 #{y - t / 2}H#{x1}V#{y + 20 * u}H0Z", "u-a")
    d.rect(x1, y - t / 2, x2 - x1, t, "f-m f-more", 0)
    d.path("M#{x2} #{y - t / 2}H#{d.w - 22}V#{y + 20 * u}H#{x2}Z", "u-m")
    d.head(d.w, y - 15 * u, 0, "m", d.s(26, 22))
    r = 30 * u
    b = y + d.s(118, 104)
    d.path("M#{x2} #{y + 20 * u + r / 2}h#{r * 0.8}Q#{x2 + r * 2.4} #{y + 20 * u + r / 2} #{x2 + r * 2.4} #{(y + b) / 2 + 12}T#{x2 + r * 0.6} #{b}H#{x1 - r * 0.6}Q#{x1 - r * 2.3} #{b} #{x1 - r * 2.3} #{(y + b) / 2 + 12}T#{x1 - 14} #{y + 20 * u + r / 2}", "p-o", :width => r)
    d.t((x1 + x2) / 2, y - 6, ["The economy uses 100", "Uses 100"], "t", :mid)
    d.t(8, y - t * 0.12, ["New from nature: 70", "New: 70"], "t")
    d.t((x1 + x2) / 2, b + 5, ["Comes back from waste: 30", "Back from waste: 30"], "t", :mid)
    d.t(d.w - 30, y - t * 0.12, ["Thrown away or used up", "Used up"], "t", :end) if d.big?
    b + r / 2 + 6
  end

  # who counts in the unemployment rate
  DRAWINGS["economics/unemployment-rates"] = lambda do |d|
    w, h, top = d.w, d.s(190, 200), 28
    lf = w * 100 / 160.0
    d.rect(0, top, w, h, "f-m", 6)
    d.rect(8, top + 8, lf - 12, h - 16, "f-a", 6)
    iw, ih = lf - 28, h - 32 - d.s(26, 26)
    iy = top + 16 + d.s(26, 26)
    d.rect(16, iy, iw * 0.95 - 3, ih, "u-a", 4)
    d.rect(16 + iw * 0.95, iy, iw * 0.05, ih, "o-t", 2)
    d.t(20, top + 32, ["Labour force: 100", "Labour force: 100"], "a-t")
    d.t(16 + iw * 0.47, iy + ih / 2 + 5, ["Work: 95", "Work: 95"], "t", :mid)
    d.t(lf + d.s(20, 6), iy + ih * 0.3, ["Looking for work: 5,|so the rate is 5%", "Looking: 5"], "o-t")
    d.line(16 + iw, iy + ih * 0.3 - 5, lf + d.s(14, 3), iy + ih * 0.3 - 5, "s-o")
    d.t(lf + d.s(20, 6), iy + ih * 0.75, ["Not looking: 60,|does not count", "Not looking:|60"], "m")
    d.t(0, 16, ["160 adults", "160 adults"], "t")
    top + h + 6
  end

  # an hour, two products
  DRAWINGS["economics/labour-productivity"] = lambda do |d|
    n = d.s(5, 3)
    slot, cy = d.w / n.to_f, d.s(86, 80)
    r = d.s(48, 38)
    n.times do |i|
      cx = (i + 0.5) * slot
      d.circle(cx, cy, r, "u-o")
      d.circle(cx, cy, r * 0.84, "bg")
      12.times { |k| a = k * Math::PI / 6; d.line(cx + r * 0.68 * Math.sin(a), cy - r * 0.68 * Math.cos(a), cx + r * 0.78 * Math.sin(a), cy - r * 0.78 * Math.cos(a), "s-m") }
      a = (i + 9) * Math::PI / 6
      d.path("M#{cx} #{cy}L#{cx + r * 0.42 * Math.sin(a)} #{cy - r * 0.42 * Math.cos(a)}", "p-t", :width => 4)
      d.path("M#{cx} #{cy}V#{cy - r * 0.62}", "p-t", :width => 2.5)
      s = d.s(42, 34)
      [-1, 1].each { |q| x = cx + (q.negative? ? -s - 3 : 3); d.rect(x, cy + r + 20, s, s, "u-a", 4); d.line(x + s / 2, cy + r + 20, x + s / 2, cy + r + 20 + s * 0.4, "inner"); d.t(x + s / 2, cy + r + 20 + s * 0.78, "1", "t", :mid) }
    end
    d.t(0, 18, ["500 hours of work in the year", "500 hours of work"], "o-t")
    b = cy + r + 20 + d.s(42, 34)
    d.t(0, b + 26, ["Every hour adds 2 of GDP, together 1,000", "Every hour adds 2, together 1,000"], "a-t")
    b + 34
  end

  # caps in the air
  DRAWINGS["economics/education-completion-rate"] = lambda do |d|
    floor = d.s(236, 216)
    cap = lambda do |cx, cy, k, turn, cls|
      d.out << %(<g transform="rotate(#{turn} #{cx} #{cy})">)
      d.shape([[cx - 40 * k, cy], [cx, cy - 17 * k], [cx + 40 * k, cy], [cx, cy + 17 * k]], cls)
      d.path("M#{cx - 21 * k} #{cy + 11 * k}V#{cy + 27 * k}Q#{cx} #{cy + 38 * k} #{cx + 21 * k} #{cy + 27 * k}V#{cy + 11 * k}L#{cx} #{cy + 20 * k}Z", cls)
      d.path("M#{cx} #{cy}L#{cx + 34 * k} #{cy + 6 * k}V#{cy + 28 * k}", "p-m", :width => 2)
      d.out << "</g>"
    end
    k = d.s(1.0, 0.62)
    ys = [96, 54, 110, 66, 40, 104, 58, 112, 74]
    9.times { |i| cap.((i + 0.6) * d.w / 9.6, ys[i] * d.s(1.0, 0.94) + d.s(4, 14), k, [-18, 10, 22, -8, 14, -20, 8, -12, 20][i], "u-o") }
    gx = d.w * 0.5
    cap.(gx, floor - 36 * k, k, 0, "u-m")
    d.t(d.s(0, 0), 16, ["90 of 100 finish the level. Every cap is ten young people", "A cap is ten: 90 of 100 finish"], "o-t")
    d.t(gx + 60 * k, floor - 14 * k, ["10 do not", "10 do not"], "m")
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # apps on a phone, some of them grey
  DRAWINGS["economics/internet-usage"] = lambda do |d|
    w, h = d.s(176, 156), d.s(250, 226)
    x, y = d.s(300, 20), 6
    d.rect(x, y, w, h, "u-m", 20)
    d.rect(x + 8, y + 16, w - 16, h - 32, "bg", 8)
    s = (w - 16) / 4.0
    20.times do |i|
      cx, cy = x + 8 + (i % 4 + 0.5) * s, y + 20 + (i / 4 + 0.5) * (h - 40) / 5.0
      q = s * 0.36
      d.rect(cx - q, cy - q, 2 * q, 2 * q, i < 17 ? "u-o" : "off", 7)
      d.t(cx, cy + 5, "5", i < 17 ? "t" : "m", :mid, :size => d.s(13, 12))
    end
    d.rect(x + w * 0.36, y + h - 10, w * 0.28, 4, "t", 2)
    lx = x + w + d.s(40, 18)
    d.t(lx, y + h * 0.36, ["Online in the last three months: 85", "Online:|85 of 100"], "o-t")
    d.t(lx, y + h * 0.86, ["Not online: 15", "Offline:|15"], "m")
    d.t(lx, y + h * 0.36 + d.s(24, 48), ["Every icon stands for 5 of the 100 people", "An icon|is 5 people"], "a-t")
    y + h + 8
  end

  # four piles of forms
  DRAWINGS["economics/initial-jobless-claims"] = lambda do |d|
    v = [200, 210, 220, 230]
    floor, slot = d.s(216, 196), (d.w - d.s(200, 0)) / 4.0
    y = ->(q) { floor - (q - 120) * d.s(1.5, 1.3) }
    v.each_with_index do |q, i|
      cx = (i + 0.5) * slot
      w = slot * 0.62
      n = ((floor - y.(q)) / 6.0).floor
      n.times { |k| o = ((k * 7 + i * 3) % 5 - 2) * 1.6; d.rect(cx - w / 2 + o, floor - (k + 1) * 6 + 1, w, 4.6, k == n - 1 ? "a-t" : "u-a", 1) }
      d.t(cx, floor + 20, q.to_s, "a-t", :mid)
      d.t(cx, floor + 38, "Week #{i + 1}", "m", :mid, :bold => false)
    end
    d.line(0, y.(215), 4 * slot, y.(215), "s-o dash")
    d.t(d.s(4 * slot + 10, 0), d.s(y.(215) + 5, y.(215) - 34), ["Average: 215 thousand", "Average: 215 thousand"], "o-t")
    d.t(0, 16, ["New claims in thousands", "New claims, thousands"], "a-t")
    d.line(0, floor, 4 * slot, floor, "l")
    floor + 46
  end

  # ten desks, one of them empty
  DRAWINGS["economics/job-vacancy-rate"] = lambda do |d|
    per = 5
    slot, row = d.w / 5.0, d.s(110, 98)
    10.times do |i|
      cx, floor = (i % per + 0.5) * slot, d.s(120, 116) + (i / per) * row
      w = slot * 0.68
      open = i == 7
      if open
        d.circle(cx, floor - d.s(70, 62), d.s(12, 10), "d f-none")
        d.rect(cx - w * 0.36, floor - d.s(54, 48), w * 0.72, d.s(22, 18), "u-o", 3)
        d.t(cx, floor - d.s(38, 35), "OPEN", "t", :mid, :size => d.s(13, 11))
      else
        d.person(cx, floor - d.s(24, 20), d.s(62, 52), "u-a")
      end
      d.rect(cx - w / 2, floor - d.s(28, 24), w, 6, open ? "o-t" : "t", 2)
      [-1, 1].each { |s| d.line(cx + s * w * 0.42, floor - d.s(22, 18), cx + s * w * 0.42, floor, "s-m") }
    end
    b = d.s(120, 116) + row
    d.t(0, 18, ["90 posts are filled. Every desk stands for ten", "Filled: 90, a desk is ten"], "a-t")
    d.t(d.w, 18, ["10 are open", "Open: 10"], "o-t", :end)
    b + 8
  end

  # growth and unemployment, a dot per year
  DRAWINGS["economics/okun-s-law"] = lambda do |d|
    rnd = Random.new(5)
    cx, cy = d.s(370, 158), d.s(118, 108)
    ux, uy = d.s(74, 33), d.s(42, 38)
    d.line(cx - 4.4 * ux, cy, cx + 4.4 * ux, cy, "s-m")
    d.line(cx, 12, cx, 2 * cy - 12, "s-m")
    30.times { x = (rnd.rand - 0.5) * 7.6; y = -0.5 * x + (rnd.rand - 0.5) * 1.3; next if x.between?(0.1, 4) && y > -0.5 * x; d.circle(cx + x * ux, cy - y * uy, d.s(5, 4), "u-a") }
    d.path("M#{cx - 4.2 * ux} #{cy - 2.1 * uy}L#{cx + 4.2 * ux} #{cy + 2.1 * uy}", "p-a", :width => 3)
    d.path("M#{cx} #{cy}H#{cx + 2 * ux}V#{cy + uy}", "p-o", :width => 3)
    d.circle(cx + 2 * ux, cy + uy, 8, "o-t")
    d.t(cx + ux, cy - 9, ["2 points more growth", "+2 growth"], "o-t", :mid)
    d.t(cx + 2 * ux + 14, cy + d.s(26, 18), ["1 point less|unemployment", "-1"], "o-t")
    d.t(cx + 10, 20, ["Unemployment rises", "Jobless up"], "m")
    d.t(cx + 4.4 * ux, cy - d.s(30, 26), ["Growth above potential", "Growth"], "m", :end) if d.big?
    d.t(d.w, cy - 26, "Growth", "m", :end) unless d.big?
    d.t(0, 2 * cy - 14, ["Every dot is a year", "A dot is a year"], "a-t")
    2 * cy
  end

  # vacancies against job seekers
  DRAWINGS["economics/labour-market-tightness"] = lambda do |d|
    left, base, s = d.s(200, 34), d.s(232, 208), d.s(208, 186)
    wx = d.s(1.7, 1.42)
    x = ->(v) { left + v * s * wx / 110.0 }
    y = ->(v) { base - v * s / 110.0 }
    d.shape([[x.(0), y.(0)], [x.(110), y.(110)], [x.(0), y.(110)]], "f-a")
    d.shape([[x.(0), y.(0)], [x.(110), y.(110)], [x.(110), y.(0)]], "f-o")
    d.path("M#{x.(0)} #{y.(0)}L#{x.(110)} #{y.(110)}", "p-m p-dash")
    d.curve((24..104).step(8).map { |u| [x.(u), y.(2500.0 / u)] }, "p-t", :width => 3)
    d.circle(x.(50), y.(50), 9, "t")
    d.line(x.(50), y.(50), x.(110), y.(50), "s-t dash") if d.big?
    d.t(d.s(x.(110) + 12, x.(110)), d.s(y.(50) + 5, y.(110) - 8), ["50 vacancies for|50 job seekers: 1", "50 and 50: 1"], "t", d.s(:start, :end))
    d.t(x.(32), y.(98), ["Tight: more jobs than people", "Tight"], "a-t")
    d.t(x.(107), y.(6), ["Slack: more people than jobs", "Slack"], "o-t", :end)
    d.t(x.(0) - 10, y.(104), ["Vacancies", ""], "m", :end, :bold => false) if d.big?
    d.t(0, y.(110) - 8, "Vacancies", "m", :start, :bold => false) unless d.big?
    d.t(x.(110), base + 20, "Unemployed people", "m", :end, :bold => false)
    d.line(x.(0), base, x.(110), base, "l")
    base + 28
  end

  # one large person made of three groups
  DRAWINGS["economics/labour-force-participation"] = lambda do |d|
    h, cx, top = d.s(244, 220), d.s(360, 98), 8
    r = h * 0.15
    body = "M#{cx - h * 0.24} #{top + h}V#{top + h * 0.58}A#{h * 0.24} #{h * 0.24} 0 0 1 #{cx + h * 0.24} #{top + h * 0.58}V#{top + h}Z"
    id = "body-#{d.s("w", "n")}"
    y = ->(v) { top + h - v * h / 100.0 }
    d.out << %(<clipPath id="#{id}"><path d="#{body}"/><circle cx="#{cx}" cy="#{top + r}" r="#{r}"/></clipPath><g clip-path="url(##{id})">)
    [[0, 55, "u-o"], [55, 70, "u-a"], [70, 100, "u-m"]].each { |a, b, cls| d.rect(cx - h / 2, y.(b) + 1, h, y.(a) - y.(b) - 2, cls, 0) }
    d.out << "</g>"
    lx = cx + h * 0.24 + d.s(40, 16)
    [[27, ["Have a job: 55", "Have a job: 55"], "o-t"], [62, ["Look for work: 15", "Look for work: 15"], "a-t"], [86, ["Neither, such as students: 30", "Neither: 30"], "m"]].each { |v, l, c| d.t(lx, y.(v) + 5, l, c) }
    d.path("M#{cx - h * 0.24 - 10} #{y.(0)}h-8V#{y.(70)}h8", "p-m")
    d.t(cx - h * 0.24 - 26, y.(38), ["Take part:|70 of 100", "70"], "t", :end)
    top + h + 6
  end

  # a pizza of ten slices
  DRAWINGS["economics/labour-share"] = lambda do |d|
    r = d.s(114, 96)
    cx, cy = d.s(400, 112), r + 14
    10.times do |i|
      a, b = i / 10.0 + 0.004, (i + 1) / 10.0 - 0.004
      cls = i < 5 ? "u-o" : i < 7 ? "f-o f-more" : "u-m"
      t = (a + b) * Math::PI
      o = i > 6 ? d.s(16, 10) : 0
      d.slice(cx + o * Math.sin(t), cy - o * Math.cos(t), r, a, b, cls)
      d.slice(cx + o * Math.sin(t), cy - o * Math.cos(t), r, a, b, cls, :inner => r * 0.9)
      [[0.46, 0.03], [0.7, -0.05], [0.72, 0.1]].each { |k, q| z = t + q * 2; d.circle(cx + (o + r * k) * Math.sin(z), cy - (o + r * k) * Math.cos(z), r * 0.055, "inner") }
    end
    lx = cx + r + d.s(50, 26)
    d.t(lx, cy - r * 0.3, ["Wages: 5 slices, 50", "Wages: 50"], "o-t")
    d.t(d.s(lx, lx), cy + r * 0.72, ["The self-employed: 2 slices, 20", "Self-employed:|20"], "o-t")
    d.t(d.s(cx - r - 40, lx), d.s(cy - 10, cy + r * 0.12), ["Owners of capital:|3 slices, 30", "Capital: 30"], "m", d.s(:end, :start))
    2 * r + 30
  end

  # what is inside the price of one can
  DRAWINGS["economics/unit-labour-costs"] = lambda do |d|
    cx, w, top, h = d.s(380, 90), d.s(150, 130), 28, d.s(204, 180)
    ry = d.s(16, 14)
    y = top + h * 0.4
    can = ->(a, b, cls) { d.path("M#{cx - w / 2} #{a}A#{w / 2} #{ry} 0 0 0 #{cx + w / 2} #{a}V#{b}A#{w / 2} #{ry} 0 0 1 #{cx - w / 2} #{b}Z", cls) }
    can.(top, y - 2, "f-m f-more")
    can.(y, top + h, "u-o")
    d.out << %(<ellipse cx="#{cx}" cy="#{top}" rx="#{w / 2}" ry="#{ry}" class="u-m"/>)
    d.path("M#{cx - 8} #{top}a12 5 0 1 1 20 2Z", "p-t", :width => 2)
    d.t(cx, y + (top + h - y) / 2 + ry, "0.60", "t", :mid, :size => d.s(30, 24))
    lx = cx + w / 2 + d.s(40, 22)
    d.t(lx, y + (top + h - y) / 2 + 10, ["Pay: 60 for the 100 units|that a worker makes", "Pay: 60 for|100 units"], "o-t")
    d.t(lx, top + h * 0.2 + 6, ["Materials, rent and profit|are not part of it", "Materials and|profit: not|counted"], "m", :start, :bold => false)
    d.t(d.s(cx - w / 2 - 30, 0), d.s(top + h / 2, 12), ["One unit|of output", ""], "t", :end) if d.big?
    top + h + ry + 6
  end

  # rows of people who are still on benefits
  DRAWINGS["economics/continuing-jobless-claims"] = lambda do |d|
    row, left = d.s(50, 42), d.s(100, 52)
    slot = (d.w - left - d.s(150, 0)) / 21.0
    [18, 19, 20, 21].each_with_index do |n, i|
      y = 34 + (i + 1) * row
      n.times { |k| d.person(left + (k + 0.5) * slot, y - 5, d.s(38, 24), i == 3 ? "u-a" : "f-a f-more") }
      d.t(0, y - 14, ["Week #{i + 1}", "Week #{i + 1}"], "m", :start, :bold => false)
      d.t(left + 21 * slot + 14, y - 14, "#{n / 10.0} million", "a-t") if d.big?
      d.line(left, y - 3, left + 21 * slot, y - 3, "s-m thin")
    end
    b = 34 + 4 * row
    d.line(left + 19.5 * slot, 28, left + 19.5 * slot, b, "s-o dash")
    d.t(left + 19.5 * slot, 18, ["Average: 1.95 million", "Average: 1.95 million"], "o-t", :end)
    d.t(0, b + 18, ["Each figure is 100,000 people", "Each figure is 100,000 people"], "a-t")
    b + 26
  end

  # umbrellas, some of them in use
  DRAWINGS["economics/insured-unemployment-rate"] = lambda do |d|
    per = 5
    slot, row = d.w / 5.0, d.s(110, 104)
    10.times do |i|
      cx, y = (i % per + 0.5) * slot, d.s(86, 62) + (i / per) * row
      r = slot * d.s(0.32, 0.4)
      wet = [2, 8].include?(i)
      if wet
        d.path("M#{cx - r} #{y}A#{r} #{r * 0.8} 0 0 1 #{cx + r} #{y}Q#{cx + r * 0.66} #{y - 8} #{cx + r * 0.33} #{y}Q#{cx} #{y - 8} #{cx - r * 0.33} #{y}Q#{cx - r * 0.66} #{y - 8} #{cx - r} #{y}Z", "u-o")
        d.path("M#{cx} #{y - 4}V#{y + r * 0.62}a6 6 0 0 1 -11 0", "p-m", :width => 2.5)
        [-0.7, -0.2, 0.35, 0.8].each_with_index { |k, j| d.drop(cx + k * r, y - r * 0.8 - 22 + (j.odd? ? 9 : 0), d.s(13, 11), "a-t") }
      else
        d.path("M#{cx} #{y - r * 0.8}C#{cx + r * 0.32} #{y - r * 0.2} #{cx + r * 0.22} #{y + r * 0.2} #{cx} #{y + r * 0.35}C#{cx - r * 0.22} #{y + r * 0.2} #{cx - r * 0.32} #{y - r * 0.2} #{cx} #{y - r * 0.8}Z", "u-a")
        d.path("M#{cx} #{y + r * 0.3}V#{y + r * 0.62}a6 6 0 0 1 -11 0", "p-m", :width => 2.5)
      end
    end
    b = d.s(86, 62) + row + slot * d.s(0.32, 0.4) * 0.8
    d.t(0, 16, ["Insured: 100 workers, ten to an umbrella", "Insured: 100"], "a-t")
    d.t(d.w, 16, ["Still claiming: 20", "Claiming: 20"], "o-t", :end)
    b + 8
  end

  # a cable car from the safe station to the risky one
  DRAWINGS["economics/implied-equity-risk-premium"] = lambda do |d|
    base, u = d.s(246, 226), d.s(26, 23.5)
    x1, x2 = d.s(230, 70), d.s(610, 262)
    y1, y2 = base - 4 * u, base - 8 * u
    d.shape([[x1 - d.s(170, 70), base], [x1 - d.s(60, 34), y1], [x1 + d.s(60, 34), y1], [x1 + d.s(150, 76), base]], "u-o")
    d.shape([[x2 - d.s(200, 100), base], [x2 - d.s(60, 34), y2], [x2 + d.s(60, 34), y2], [x2 + d.s(170, 78), base]], "u-m")
    d.path("M#{x1} #{y1 - 26}L#{x2} #{y2 - 26}", "p-t", :width => 2)
    [[x1, y1], [x2, y2]].each { |x, y| d.rect(x - 4, y - 28, 8, 28, "t", 1) }
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - 26
    d.line(mx, my, mx, my + 16, "s-t")
    d.rect(mx - d.s(24, 18), my + 16, d.s(48, 36), d.s(32, 26), "bg", 6)
    d.rect(mx - d.s(24, 18), my + 16, d.s(48, 36), d.s(32, 26), "u-a", 6)
    d.t(mx, my + d.s(37, 33), "+4", "t", :mid, :size => d.s(16, 13))
    d.t(x1, y1 + d.s(46, 44), ["Treasury: 4%", "Bond: 4%"], "t", :mid)
    d.t(x2, y2 + d.s(46, 44), ["Shares: 8%", "Shares: 8%"], "t", :mid)
    d.t(0, 18, ["What investors get for the climb: a premium of 4 points", "Paid for the climb: 4 points"], "t")
    d.line(0, base, d.w, base, "l")
    base + 6
  end

  # two yields through the years and the room between them
  DRAWINGS["economics/excess-cape-yield"] = lambda do |d|
    cape = [6.2, 5.4, 4.6, 3.6, 2.6, 2.3, 3.4, 4.0, 3.8, 5.8, 4.8, 4.6, 5.0]
    bond = [3.6, 3.4, 3.2, 3.6, 3.4, 4.0, 3.0, 2.2, 2.4, 1.6, 0.8, 1.2, 2.0]
    top, h, w = 20, d.s(200, 178), d.w - d.s(200, 72)
    y = ->(v) { top + h - v * h / 6.6 }
    x = ->(i) { i * w / 12.0 }
    a, b = [cape, bond].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    12.times { |i| up = cape[i] + cape[i + 1] > bond[i] + bond[i + 1]; d.shape([a[i], a[i + 1], b[i + 1], b[i]], up ? "f-a" : "f-o") }
    d.path(d.poly(a), "p-a", :width => 3.5)
    d.path(d.poly(b), "p-o", :width => 3.5)
    d.path("M#{w + 6} #{y.(5)}V#{y.(2)}", "p-t", :width => 2)
    d.t(w + 14, y.(5) + 5, ["CAPE yield: 5%", "Shares|5%"], "a-t")
    d.t(w + 14, y.(3.5) + 5, ["Excess: 3 points", "3 points"], "t")
    d.t(w + 14, y.(2) + 5, ["Real bond yield: 2%", "Bond|2%"], "o-t")
    d.t(x.(4.6), y.(1.4), ["Bonds paid more here", "Bonds paid more"], "m", :mid, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    d.t(0, top + h + 20, "Years ago", "m", :start, :bold => false)
    d.t(w, top + h + 20, "Now", "m", :end, :bold => false)
    top + h + 28
  end

  # two flags on two poles
  DRAWINGS["economics/equity-bond-yield-gap"] = lambda do |d|
    base, u = d.s(240, 218), d.s(46, 41)
    [[d.s(260, 66), 4.0, "a", ["Shares: 4%", "Shares 4%"]], [d.s(560, 214), 4.5, "o", ["Bonds: 4.5%", "Bonds 4.5%"]]].each do |x, v, c, label|
      top = base - v * u
      d.rect(x - 4, top, 8, base - top, "u-m", 2)
      d.circle(x, top - 6, 7, "m")
      w, h = d.s(180, 106), d.s(66, 52)
      d.path("M#{x + 5} #{top + 4}C#{x + w * 0.3} #{top - 10} #{x + w * 0.6} #{top + 20} #{x + w} #{top + 4}V#{top + h}C#{x + w * 0.6} #{top + h + 16} #{x + w * 0.3} #{top + h - 14} #{x + 5} #{top + h}Z", "u-#{c}")
      d.t(x + w * 0.5, top + h / 2 + 8, label, "t", :mid)
    end
    x = d.s(560, 214)
    yy = base - 4 * u
    d.line(d.s(260, 66), yy, x + 4, yy, "s-a dash")
    d.t(x - 14, yy - d.s(8, 8), ["0.5 lower", "-0.5"], "t", :end)
    d.shape([[0, base], [d.w * 0.3, base - 8], [d.w * 0.7, base - 4], [d.w, base], [d.w, base + 8], [0, base + 8]], "u-m")
    base + 12
  end

  # unemployment through a turning point, with an alarm line
  DRAWINGS["economics/sahm-rule"] = lambda do |d|
    v = [4.6, 4.5, 4.35, 4.25, 4.12, 4.05, 4.0, 4.02, 4.1, 4.24, 4.45, 4.7, 4.88, 5.0]
    top, h, w = 24, d.s(196, 172), d.w - d.s(200, 6)
    y = ->(q) { top + h - (q - 3.7) * h / 1.45 }
    x = ->(i) { i * w / 13.0 }
    pts = v.each_with_index.map { |q, i| [x.(i), y.(q)] }
    d.rect(0, top, w, y.(4.5) - top, "f-o", 0)
    d.line(0, y.(4.5), w, y.(4.5), "s-o dash")
    d.path(d.poly(pts), "p-t", :width => 4)
    d.path("M#{x.(6)} #{y.(4)}H#{w}", "p-m p-dash")
    d.circle(x.(6), y.(4), 7, "o-t")
    d.circle(w - d.s(0, 6), y.(5), 7, "a-t")
    cx, cy = x.(10.2), y.(4.5)
    d.path("M#{cx - 13} #{cy - 14}C#{cx - 9} #{cy - 20} #{cx - 11} #{cy - 38} #{cx} #{cy - 38}C#{cx + 11} #{cy - 38} #{cx + 9} #{cy - 20} #{cx + 13} #{cy - 14}Z", "o-t")
    d.circle(cx, cy - 11, 4, "o-t")
    d.t(x.(1.9), y.(4.5) - 12, ["Alarm: half a point above the low", "Alarm: 0.5 above the low"], "o-t")
    d.t(x.(6), y.(4) + 24, ["Low: 4.0%", "Low: 4.0%"], "o-t", :mid)
    d.big? ? d.t(w + 14, y.(5) + 5, "Now: 5.0%, so 1 point|above the low", "a-t") : d.t(w - 18, y.(5) + 4, "Now: 5.0%", "a-t", :end)
    d.line(0, top + h, w, top + h, "l")
    top + h + 8
  end

  # prices over the centuries and what the same money is worth
  DRAWINGS["economics/millennium-of-uk-macro-data"] = lambda do |d|
    v = [22, 24, 21, 26, 24, 30, 27, 33, 30, 38, 34, 42, 39, 50, 47, 60, 56, 68, 74, 82, 90, 100]
    top, base, w = d.s(110, 104), d.s(236, 214), d.w - 20
    y = ->(q) { base - q * (base - top) / 100.0 }
    x = ->(i) { i * w / 21.0 }
    pts = v.each_with_index.map { |q, i| [x.(i), y.(q)] }
    d.path(d.poly(pts) + "L#{w} #{base}L0 #{base}Z", "f-m f-more")
    d.path(d.poly(pts), "p-m", :width => 2.5)
    [[13, 50, 1, ["Then: prices at 50,|100 of money", "Prices 50:|100 of money"], "f-a f-more", "m"], [21, 100, 2, ["Now: prices at 100,|the same money is 200", "Prices 100:|200"], "u-a", "a-t"]].each do |i, p, n, label, cls, tc|
      px = x.(i) - (i == 21 ? d.s(26, 16) : 0)
      d.circle(x.(i), y.(p), 6, tc)
      n.times { |k| d.pile(px - k * d.s(46, 30), y.(p) - 8, 4, d.s(42, 27), cls, :thick => 8) }
      d.t(px - (n - 1) * d.s(46, 30) - d.s(30, 20), y.(p) - d.s(36, 34), label, tc, :end)
    end
    d.t(0, base + 20, "Centuries ago", "m", :start, :bold => false)
    d.t(w, base + 20, "Now", "m", :end, :bold => false)
    d.line(0, base, w, base, "l")
    base + 28
  end

  # pushes that follow each other, one of them backwards
  DRAWINGS["economics/ofr-financial-stress-index"] = lambda do |d|
    x0, u = d.s(40, 6), d.s(640, 296)
    row = d.s(36, 33)
    at = 0.0
    [[0.5, ["Credit: 0.5", "Credit 0.5"]], [0.3, ["Equity valuation: 0.3", "Shares 0.3"]], [0.2, ["Safe assets: 0.2", "Safe assets 0.2"]], [0.1, ["Funding: 0.1", "Funding 0.1"]], [-0.1, ["Volatility: -0.1", "Volatility -0.1"]]].each_with_index do |(v, label), i|
      y = 38 + i * row
      a, b = x0 + at * u, x0 + (at + v) * u
      s = v.positive? ? 1 : -1
      hw = d.s(20, 14)
      t = d.s(20, 18)
      d.shape([[a, y], [b - s * hw, y], [b, y + t / 2.0], [b - s * hw, y + t], [a, y + t]], v.positive? ? "u-o" : "u-a")
      if i < 2
        d.t((a + b - s * hw) / 2, y + t / 2 + 5, label, "t", :mid)
      else
        d.t([a, b].min - 8, y + t / 2 + 5, label, v.positive? ? "o-t" : "a-t", :end)
      end
      at += v
      d.line(b, y + t / 2, b, y + row + 2, "s-m thin") if i < 4
    end
    b = 38 + 5 * row
    d.line(x0 + u, 28, x0 + u, b + 4, "s-t dash")
    d.t(x0 + u, 18, ["The index: 1.0", "The index: 1.0"], "t", d.s(:mid, :end))
    [0, 1].each { |v| d.t(x0 + v * u, b + 20, v.zero? ? ["0: normal stress", "0: normal"] : "1", "m", v.zero? ? :start : :mid, :bold => false) }
    d.line(x0, 28, x0, b + 4, "s-m")
    b + 28
  end

  # two front pages
  DRAWINGS["economics/economic-policy-uncertainty"] = lambda do |d|
    w, h = d.s(220, 158), d.s(236, 212)
    [[d.s(110, 0), 2, ["Base period: 0.12", "Base: 0.12"], "m"], [d.s(470, 182), 3, ["Now: 0.18, index 150", "Now: 150"], "o-t"]].each do |x, hot, label, tc|
      y = 8
      d.rect(x, y, w, h, "f-m", 3)
      d.t(x + w / 2, y + d.s(26, 23), "THE DAILY", "t", :mid, :size => d.s(20, 16))
      d.line(x + 12, y + d.s(35, 31), x + w - 12, y + d.s(35, 31), "s-m")
      cw, ch = (w - 24) / 3.0, (h - d.s(46, 40)) / 4.0
      cells = [[0, 1], [2, 0], [1, 3]].first(hot)
      3.times do |c|
        4.times do |r|
          cx, cy = x + 12 + c * cw, y + d.s(42, 37) + r * ch
          on = cells.include?([c, r])
          d.rect(cx + 2, cy + 2, cw - 4, ch - 4, on ? "u-o" : "off", 2)
          3.times { |l| d.line(cx + 7, cy + ch * (0.32 + l * 0.2), cx + cw - (l == 2 ? cw * 0.4 : 8), cy + ch * (0.32 + l * 0.2), on ? "s-t" : "s-m thin") }
        end
      end
      d.t(x + w / 2, y + h + 22, label, tc, :mid)
    end
    d.t(d.s(d.w, 0), d.s(120, h + 52), ["Articles about|policy uncertainty", "Coloured: about policy uncertainty"], "o-t", d.s(:end, :start)) if d.big?
    d.t(0, h + 52, "Coloured: about policy uncertainty", "o-t") unless d.big?
    8 + h + d.s(30, 54)
  end

  # a globe with trouble spots
  DRAWINGS["economics/geopolitical-risk-index"] = lambda do |d|
    r = d.s(96, 76)
    cy = r + 14
    [[d.s(210, 78), 4, ["Base period: share of 0.04, index 100", "Base: 100"], "m"], [d.s(600, 254), 6, ["Now: share of 0.06, index 150", "Now: 150"], "o-t"]].each do |cx, n, label, tc|
      d.circle(cx, cy, r, "f-a f-more")
      [0.38, 0.78].each { |k| d.out << %(<ellipse cx="#{cx}" cy="#{cy}" rx="#{r * k}" ry="#{r}" class="b-a"/>) }
      [-0.5, 0, 0.5].each { |k| q = r * Math.sqrt(1 - k * k); d.line(cx - q, cy + k * r, cx + q, cy + k * r, "b-a") }
      d.circle(cx, cy, r, "p-a f-none")
      [[-0.4, -0.3], [0.3, -0.5], [0.12, 0.2], [-0.3, 0.55], [0.62, 0.06], [-0.05, -0.72]].first(n).each { |a, b| d.circle(cx + a * r, cy + b * r, r * 0.16, "f-o f-more"); d.circle(cx + a * r, cy + b * r, r * 0.07, "o-t") }
      d.t(cx, cy + r + 28, label, tc, :mid)
    end
    d.t(d.s(405, 0), d.s(cy + 5, cy + r + 54), ["Two trouble|spots more", "Two trouble spots more"], "t", d.s(:mid, :start))
    cy + r + d.s(36, 62)
  end

  # a contract that rolls up to the price of today
  DRAWINGS["economics/backwardation"] = lambda do |d|
    top, h, w = 30, d.s(186, 164), d.w - d.s(60, 10)
    x = ->(m) { 14 + (12 - m) * (w - 28) / 12.0 }
    y = ->(v) { top + h - (v - 69) * h / 13.0 }
    f = ->(m) { 80 * Math.exp(-0.10536 * m / 12.0) }
    pts = (0..24).map { |i| m = 12 - i / 2.0; [x.(m), y.(f.(m))] }
    d.shape(pts + [[x.(0), top + h], [x.(12), top + h]], "f-a")
    d.path(d.poly(pts), "p-a", :width => 4)
    r = d.s(16, 12)
    [12, 9, 6, 3, 0].each { |m| c = [x.(m), y.(f.(m)) - r - 2]; d.circle(c[0], c[1], r, m.zero? ? "o-t" : "u-o"); a = -m * 0.9; d.line(c[0], c[1], c[0] + r * Math.cos(a), c[1] + r * Math.sin(a), "inner") }
    d.t(x.(12) - 12, y.(72) + 26, ["Bought at 72", "At 72"], "t")
    d.t(x.(0) - r - 10, y.(80) - d.s(18, 16), ["Delivered at 80", "At 80"], "o-t", :end)
    d.t(x.(5.4), y.(73.4), ["It earns 8 on the way when prices stand still", "Earns 8 on the way"], "a-t", :mid)
    d.t(x.(12) - 12, top + h + 20, ["12 months to delivery", "12 months to go"], "m", :start, :bold => false)
    d.t(x.(0) + 12, top + h + 20, ["Delivery", "Delivery"], "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    top + h + 28
  end

  # a barrel in storage with its labels
  DRAWINGS["economics/cost-of-carry"] = lambda do |d|
    floor = d.s(240, 218)
    a, b = d.s(120, 8), d.s(650, 254)
    bw, bh = d.s(110, 72), d.s(136, 100)
    d.shape([[a - d.s(40, 8), 60], [(a + b + bw) / 2, 14], [b + bw + d.s(40, 8), 60]], "f-m")
    d.barrel(a, floor, bw, bh, "u-m")
    d.barrel(b, floor, bw, bh, "u-a")
    d.t(a + bw / 2, floor - bh / 2 + 8, "100", "t", :mid, :size => d.s(24, 17))
    d.t(b + bw / 2, floor - bh / 2 + 8, "105.1", "t", :mid, :size => d.s(24, 17))
    d.t(a + bw / 2, floor + 24, "Today", "m", :mid)
    d.t(b + bw / 2, floor + 24, ["Delivery in a year", "In a year"], "a-t", :mid)
    m = (a + b + bw) / 2
    [[["Interest: 4%", "Interest 4%"], "u-o", 0], [["Storage: 2%", "Storage 2%"], "u-o", 0], [["Handy to have: -1%", "Handy -1%"], "f-a f-more", 0]].each_with_index do |(label, cls, _), i|
      w, h = d.s(220, 116), d.s(36, 30)
      y = 74 + i * d.s(44, 38)
      d.rect(m - w / 2, y, w, h, cls, h / 2)
      d.t(m, y + h / 2 + 5, label, "t", :mid)
    end
    yy = floor - d.s(14, 12)
    d.arrow(a + bw + 14, yy, b - 14, yy, "m")
    d.line(0, floor + 4, d.w, floor + 4, "l")
    floor + 32
  end

  # a glass of beer: the foam is not the beer
  DRAWINGS["economics/real-and-nominal-interest-rates"] = lambda do |d|
    cx, top, h = d.s(370, 100), 26, d.s(214, 190)
    wt, wb = d.s(76, 66), d.s(58, 50)
    at = ->(k) { wb + (wt - wb) * k }
    y = ->(k) { top + h - k * h }
    d.shape([[cx - at.(0), y.(0)], [cx + at.(0), y.(0)], [cx + at.(0.4), y.(0.4)], [cx - at.(0.4), y.(0.4)]], "u-o")
    d.shape([[cx - at.(0.4), y.(0.4)], [cx + at.(0.4), y.(0.4)], [cx + at.(1), y.(1)], [cx - at.(1), y.(1)]], "f-m f-more")
    [-0.7, -0.25, 0.25, 0.7].each { |k| d.circle(cx + k * wt, y.(1), d.s(20, 17), "u-m") }
    14.times { |i| d.circle(cx + ((i * 0.618) % 1 - 0.5) * 1.6 * wb, y.(0.45 + (i * 0.37 % 1) * 0.48), d.s(6, 5), "inner f-none") }
    7.times { |i| d.circle(cx + ((i * 0.618 + 0.2) % 1 - 0.5) * 1.4 * wb, y.(0.05 + (i * 0.29 % 1) * 0.3), 2.5, "t") }
    d.path("M#{cx + at.(0.85)} #{y.(0.85)}C#{cx + wt + d.s(60, 46)} #{y.(0.9)} #{cx + wt + d.s(60, 46)} #{y.(0.2)} #{cx + at.(0.2)} #{y.(0.2)}", "p-m", :width => d.s(12, 10))
    lx = cx + wt + d.s(80, 62)
    d.t(lx, y.(0.72), ["Foam: 3%, only makes up|for higher prices", "Foam: 3%|for prices"], "m")
    d.t(lx, y.(0.2), ["Beer: 2%, the real rate", "Beer: 2%,|the real rate"], "o-t")
    d.path("M#{cx - wt - 12} #{y.(0)}h-8V#{y.(1)}h8", "p-t") if d.big?
    d.t(cx - wt - 32, y.(0.5), "The full glass: 5%,|the rate on the account", "t", :end) if d.big?
    d.t(lx, y.(1.0) + 4, "Glass: 5%", "t") unless d.big?
    top + h + 8
  end
end
