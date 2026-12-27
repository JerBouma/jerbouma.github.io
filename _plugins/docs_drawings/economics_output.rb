# frozen_string_literal: true

# The drawings on the pages about output, trade, government and prices, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # a baker who bakes one loaf more
  DRAWINGS["economics/gdp-growth"] = lambda do |d|
    w, gap, h = d.s(56, 24), d.s(12, 5), d.s(46, 28)
    x0 = d.s(110, 8)
    [10, 11].each_with_index do |n, r|
      y = d.s(100, 86) + r * d.s(100, 84)
      n.times do |i|
        x = x0 + i * (w + gap)
        cls = i == 10 ? "u-o" : r.zero? ? "f-a f-more" : "u-a"
        d.path("M#{x} #{y}V#{y - h * 0.45}A#{w / 2.0} #{h * 0.6} 0 0 1 #{x + w} #{y - h * 0.45}V#{y}Z", cls)
        [0.3, 0.55].each { |k| d.line(x + w * k, y - h * 0.85, x + w * (k + 0.16), y - h * 0.5, "inner") }
      end
      d.rect(x0 - 8, y, 11 * (w + gap) + 8, 5, "u-m", 1)
      d.t(x0, y - h - d.s(18, 16), [["This quarter: ten loaves of 10, real GDP of 100", "This quarter: 100"], ["Next quarter: 110", "Next quarter: 110"]][r], "a-t")
    end
    d.t(x0 + 11 * (w + gap) - gap, d.s(200, 170) - h - d.s(18, 16), ["One loaf more", "One more"], "o-t", :end)
    d.s(212, 182)
  end

  # the same basket with two price tags
  DRAWINGS["economics/gdp-deflator"] = lambda do |d|
    w, y = d.s(190, 116), d.s(196, 176)
    [[d.s(150, 4), 1, ["At the prices of the base year", "Base year"], "100", "u-o", "o-t"], [d.s(540, 180), 2, ["The same goods at the prices of now", "Now"], "200", "u-a", "a-t"]].each do |x, big, label, v, cls, tc|
      [[0.24, 0.17], [0.5, 0.2], [0.76, 0.17]].each { |k, r| d.circle(x + w * k, y - w * 0.44, w * r * 0.72, "u-m") }
      d.path("M#{x + w * 0.14} #{y - w * 0.4}C#{x + w * 0.14} #{y - w * 0.98} #{x + w * 0.86} #{y - w * 0.98} #{x + w * 0.86} #{y - w * 0.4}", "p-m", :width => 4)
      d.shape([[x, y - w * 0.42], [x + w, y - w * 0.42], [x + w * 0.86, y], [x + w * 0.14, y]], "bg")
      d.shape([[x, y - w * 0.42], [x + w, y - w * 0.42], [x + w * 0.86, y], [x + w * 0.14, y]], "u-m")
      3.times { |i| d.line(x + w * 0.05, y - w * (0.32 - i * 0.1), x + w * 0.95, y - w * (0.32 - i * 0.1), "inner") }
      tw, th = d.s(58, 38) * Math.sqrt(big), d.s(34, 26) * Math.sqrt(big)
      d.rect(x + w * 0.78, y - w * 0.3, tw, th, "bg", 4)
      d.rect(x + w * 0.78, y - w * 0.3, tw, th, cls, 4)
      d.t(x + w * 0.78 + tw / 2, y - w * 0.3 + th / 2 + 5, v, "t", :mid, :size => d.s(16, 13) * (big == 2 ? 1.25 : 1))
      d.t(x + w * 0.5, y + 26, label, tc, :mid)
    end
    y + 34
  end

  # a shopping cart with seven of ten parcels
  DRAWINGS["economics/consumption-to-gdp"] = lambda do |d|
    s, x, y = d.s(48, 34), d.s(220, 34), d.s(186, 164)
    [[0, 0], [1, 0], [2, 0], [3, 0], [0.5, 1], [1.5, 1], [2.5, 1]].each { |c, r| px, py = x + 22 + c * (s + 4), y - (r + 1) * (s + 4) - 4; d.rect(px, py, s, s, "u-o", 4); d.t(px + s / 2, py + s / 2 + 5, "10", "t", :mid) }
    cw = 4 * (s + 4) + 26
    d.path("M#{x - d.s(46, 34)} #{y - s * 2 - 14}h#{d.s(28, 20)}L#{x + 8} #{y}H#{x + cw}L#{x + cw + 22} #{y - s * 1.5}", "p-t", :width => 4)
    d.path("M#{x + 8} #{y}l8 22H#{x + cw - 6}", "p-t", :width => 4)
    [0.14, 0.86].each { |k| d.circle(x + cw * k + 6, y + 34, d.s(10, 8), "u-m") }
    ox = x + cw + d.s(80, 34)
    3.times { |i| px, py = d.big? ? [ox + i * (s + 6), y + 42 - s] : [ox, y + 42 - (i + 1) * (s + 4)]; d.rect(px, py, s, s, "f-a f-more", 4); d.t(px + s / 2, py + s / 2 + 5, "10", "t", :mid) }
    d.t(x + 20, d.s(48, 60), ["Consumption: 70", "Consumption: 70"], "o-t")
    d.t(d.s(ox, d.w), d.s(y + 22 - s, y + 34 - 3 * (s + 4)), ["Not consumed: 30", "Not: 30"], "a-t", d.s(:start, :end))
    d.t(0, 16, ["An output of 100", "An output of 100"], "t")
    d.line(0, y + 43, d.w, y + 43, "l")
    y + 50
  end

  # three sacks to eat, one to sow
  DRAWINGS["economics/investment-to-gdp"] = lambda do |d|
    floor, w, h = d.s(200, 184), d.s(82, 48), d.s(104, 74)
    sack = lambda do |x, cls|
      d.path("M#{x + w * 0.32} #{floor - h}C#{x + w * 0.1} #{floor - h * 0.8} #{x - w * 0.06} #{floor - h * 0.3} #{x + w * 0.04} #{floor}H#{x + w * 0.96}C#{x + w * 1.06} #{floor - h * 0.3} #{x + w * 0.9} #{floor - h * 0.8} #{x + w * 0.68} #{floor - h}Z", cls)
      d.path("M#{x + w * 0.3} #{floor - h - 1}l#{-w * 0.1} -13h#{w * 0.6}l#{-w * 0.1} 13Z", cls)
      d.t(x + w / 2, floor - h * 0.32, "25", "t", :mid, :size => d.s(20, 15))
    end
    3.times { |i| sack.(d.s(20, 0) + i * d.s(92, 51), "u-a") }
    ox = d.s(380, 168)
    sack.(ox, "u-o")
    d.t(d.s(20, 0), floor - h - 28, ["Used up in the year: 75", "Used: 75"], "a-t")
    d.t(ox, floor - h - 28, ["Invested: 25", "Invested: 25"], "o-t")
    n = d.s(9, 4)
    n.times do |i|
      x = ox + w + d.s(46, 22) + i * d.s(44, 29)
      k = 0.5 + i * d.s(0.07, 0.17)
      d.line(x, floor, x, floor - 44 * k, "s-o")
      [16, 28].each { |a| [-1, 1].each { |s| d.path("M#{x} #{floor - a * k}q#{s * 16 * k} #{-2 * k} #{s * 17 * k} #{-15 * k}q#{-s * 16 * k} 0 #{-s * 17 * k} #{15 * k}Z", "u-o") } }
      d.path("M#{x - 12} #{floor + 1}q12 -9 24 0Z", "u-m")
    end
    d.t(d.w, floor + 24, ["grows into the output of later years", "for later years"], "m", :end, :bold => false)
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # a machine, an office and a home, each as large as the money spent on it
  DRAWINGS["economics/fixed-investment-to-gdp"] = lambda do |d|
    floor, k = d.s(206, 190), d.s(16.5, 11.6)
    a, b, c = Math.sqrt(10) * k, Math.sqrt(8) * k, Math.sqrt(4) * k
    x = d.s(420, 142)
    s = 10 * k * d.s(1.12, 1.06)
    d.rect(d.s(120, 0), floor - s, s, s, "u-a", 5)
    d.t(d.s(120, 0) + s / 2, floor - s / 2 + 8, "100", "t", :mid, :size => d.s(30, 22))
    d.t(d.s(120, 0) + s / 2, floor + 22, "Output", "a-t", :mid)
    r = a * 0.56
    pts = (0...10).flat_map { |i| [[-0.26, 1], [-0.15, 1.16], [0.15, 1.16], [0.26, 1]].map { |q, m| t = (i + q) / 10.0 * 2 * Math::PI; [x + r + r * m * Math.sin(t), floor - r * 1.12 - r * m * Math.cos(t)] } }
    d.shape(pts, "u-o")
    d.circle(x + r, floor - r * 1.12, r * 0.42, "bg")
    x2 = x + 2 * r + d.s(66, 24)
    d.rect(x2, floor - b * 1.35, b * 0.8, b * 1.35, "u-o", 2)
    8.times { |i| d.rect(x2 + b * (0.14 + (i % 2) * 0.32), floor - b * (1.22 - (i / 2) * 0.3), b * 0.2, b * 0.16, "bg", 1) }
    x3 = x2 + b * 0.8 + d.s(66, 24)
    d.home(x3, floor, c * 1.15, "u-o")
    [[x + r, ["Machines: 10", "10"]], [x2 + b * 0.4, ["Buildings: 8", "8"]], [x3 + c * 0.57, ["Homes: 4", "4"]]].each { |cx, l| d.t(cx, floor + 22, l, "o-t", :mid) }
    d.t(x, 20, ["Together 22, on the same scale as the output", "Together 22, to scale"], "o-t")
    d.line(d.s(90, 0), floor, d.w, floor, "l")
    floor + 30
  end

  # three of ten containers go aboard
  DRAWINGS["economics/exports-to-gdp"] = lambda do |d|
    sea, w, h = d.s(196, 180), d.s(70, 36), d.s(36, 26)
    quay = d.s(420, 170)
    d.rect(0, sea - d.s(40, 34), quay, d.s(74, 64), "u-m", 0)
    q = sea - d.s(40, 34)
    [[0, 0], [1, 0], [2, 0], [3, 0], [0, 1], [1, 1], [2, 1]].each { |c, r| x = d.s(80, 4) + c * (w + 4); d.rect(x, q - (r + 1) * (h + 3), w, h, "u-a", 2); d.t(x + w / 2, q - (r + 1) * (h + 3) + h / 2 + 5, "10", "t", :mid) }
    sx, sw = quay + d.s(60, 14), d.s(370, 154)
    d.shape([[sx, sea - d.s(26, 22)], [sx + sw, sea - d.s(26, 22)], [sx + sw * 0.92, sea + d.s(26, 22)], [sx + sw * 0.07, sea + d.s(26, 22)]], "u-m")
    3.times { |i| x = sx + sw * 0.06 + i * (w + 4); d.rect(x, sea - d.s(26, 22) - h - 3, w, h, "u-o", 2); d.t(x + w / 2, sea - d.s(26, 22) - h / 2 + 2, "10", "t", :mid) }
    d.rect(sx + sw * 0.84, sea - d.s(26, 22) - d.s(76, 52), sw * 0.1, d.s(76, 52), "u-m", 2)
    d.curve((0..12).map { |i| [quay + 2 + i * (d.w - quay - 2) / 12.0, sea + 6 + (i.odd? ? 4 : -4)] }, "p-a")
    d.t(d.s(80, 4), q - 2 * (h + 3) - 14, ["Stays at home: 70", "At home: 70"], "a-t")
    d.t(sx + sw * 0.06, sea - d.s(26, 22) - h - d.s(16, 14), ["Sold abroad: 30", "Abroad: 30"], "o-t")
    d.t(0, 18, ["An output of 100, in ten containers", "Output: 100"], "t")
    sea + d.s(38, 34)
  end

  # parcels that come down by parachute
  DRAWINGS["economics/imports-to-gdp"] = lambda do |d|
    land = d.s(222, 206)
    k = d.s(1.0, 0.72)
    px, py = d.s(700, 262), 40
    d.path("M#{px - 80 * k} #{py}C#{px - 60 * k} #{py - 18 * k} #{px + 50 * k} #{py - 18 * k} #{px + 78 * k} #{py - 34 * k}L#{px + 92 * k} #{py - 36 * k}L#{px + 80 * k} #{py + 6 * k}C#{px + 40 * k} #{py + 18 * k} #{px - 60 * k} #{py + 16 * k} #{px - 80 * k} #{py}Z", "u-m")
    d.shape([[px - 18 * k, py + 4 * k], [px + 12 * k, py + 4 * k], [px + 44 * k, py + 40 * k], [px + 24 * k, py + 40 * k]], "u-m")
    [[d.s(560, 196), d.s(66, 74)], [d.s(440, 142), d.s(98, 100)], [d.s(320, 88), d.s(130, 126)]].each do |x, y|
      r, s = d.s(36, 23), d.s(34, 22)
      d.path("M#{x - r} #{y}A#{r} #{r * 0.9} 0 0 1 #{x + r} #{y}Q#{x + r * 0.5} #{y - r * 0.25} #{x} #{y}Q#{x - r * 0.5} #{y - r * 0.25} #{x - r} #{y}Z", "u-o")
      d.path("M#{x - r} #{y}L#{x - s / 2} #{y + 26}M#{x + r} #{y}L#{x + s / 2} #{y + 26}M#{x} #{y}V#{y + 26}", "p-m", :width => 1.2)
      d.rect(x - s / 2, y + 26, s, s, "u-o", 3)
      d.t(x, y + 26 + s / 2 + 5, "10", "t", :mid, :size => d.s(13, 10))
    end
    w = d.w / 10.0
    10.times { |i| d.rect(i * w + 2, land, w - 4, d.s(34, 28), "u-a", 3); d.t((i + 0.5) * w, land + d.s(22, 19), "10", "t", :mid) }
    d.t(0, land - 12, ["The country's own output: 100", "Output: 100"], "a-t")
    d.t(0, 18, ["Imports: 30, on top of what it makes itself", "Imports: 30 on top"], "o-t")
    land + d.s(42, 36)
  end

  # arrows across a border
  DRAWINGS["economics/account-balance-to-gdp"] = lambda do |d|
    cx, top, row = d.w / 2.0, 34, d.s(17, 15)
    len = d.s(250, 104)
    d.line(cx, 24, cx, top + 11 * row + 8, "s-m dash")
    6.times { |i| y = top + 8 + i * row; d.path("M#{cx - len} #{y}H#{cx + len - 14}", "p-a", :width => d.s(8, 6)); d.head(cx + len, y, 0, "a-t", d.s(10, 8)) }
    5.times { |i| y = top + 8 + (i + 6) * row; d.path("M#{cx + len} #{y}H#{cx - len + 14}", "p-o", :width => d.s(8, 6)); d.head(cx - len, y, 180, "o-t", d.s(10, 8)) }
    d.t(cx - len - 14, top + 2.5 * row + 13, ["Exports: 30", "Out|30"], "a-t", :end)
    d.t(cx + len + 14, top + 8 * row + 13, ["Imports: 25", "In|25"], "o-t")
    d.t(cx - 14, 16, ["The country", "Home"], "m", :end)
    d.t(cx + 14, 16, ["The rest of the world", "Abroad"], "m")
    b = top + 11 * row + 26
    d.t(cx, b + 4, ["Every arrow is 5. One more goes out than comes in: 5% of the output of 100", "Each arrow is 5: one more goes out"], "t", :mid)
    b + 12
  end

  # a clock of twelve months
  DRAWINGS["economics/debt-to-gdp"] = lambda do |d|
    r = d.s(112, 96)
    cx, cy = d.s(340, 112), r + 12
    d.circle(cx, cy, r, "u-a")
    d.circle(cx, cy, r * 0.93, "bg")
    d.circle(cx, cy, r * 0.93, "f-a")
    d.slice(cx, cy, r * 0.93, 0, 0.6, "u-o")
    12.times { |i| a = (i + 1) * Math::PI / 6; d.line(cx + r * 0.84 * Math.sin(a), cy - r * 0.84 * Math.cos(a), cx + r * 0.92 * Math.sin(a), cy - r * 0.92 * Math.cos(a), "s-t"); d.t(cx + r * 0.72 * Math.sin(a), cy - r * 0.72 * Math.cos(a) + 5, (i + 1).to_s, i < 7 ? "t" : "m", :mid, :size => d.s(13, 11)) }
    a = 0.6 * 2 * Math::PI
    d.path("M#{cx} #{cy}L#{cx + r * 0.6 * Math.sin(a)} #{cy - r * 0.6 * Math.cos(a)}", "p-t", :width => 4)
    d.circle(cx, cy, 6, "t")
    lx = cx + r + d.s(40, 14)
    d.t(lx, cy - 24, ["Debt: 60, or 7.2 months of output", "Debt: 60,|7.2 months"], "o-t")
    d.t(lx, cy + d.s(6, 24), ["The full round: 100 in twelve months", "Full round:|100 a year"], "a-t")
    2 * r + 26
  end

  # a temple with ten columns
  DRAWINGS["economics/revenue-to-gdp"] = lambda do |d|
    x, w, top, h = d.s(200, 10), d.s(530, 320), 74, d.s(128, 112)
    d.shape([[x - 10, top], [x + w / 2, 14], [x + w + 10, top]], "u-m")
    d.rect(x - 4, top + 3, w + 8, 10, "u-m", 0)
    cw = w / 10.0
    10.times do |i|
      cx = x + (i + 0.5) * cw
      cls = i < 4 ? "u-o" : "u-a"
      d.rect(cx - cw * 0.36, top + 16, cw * 0.72, 8, cls, 1)
      d.rect(cx - cw * 0.26, top + 26, cw * 0.52, h - 22, cls, 0)
      d.line(cx, top + 30, cx, top + h - 1, "inner")
      d.rect(cx - cw * 0.36, top + h + 6, cw * 0.72, 8, cls, 1)
    end
    b = top + h + 17
    [[4, 8], [14, 8]].each_with_index { |(o, hh), i| d.rect(x - o, b + i * 10, w + 2 * o, hh, "u-m", 0) }
    d.t(x + 2 * cw, b + 40, ["Government revenue: 40", "Government: 40"], "o-t", :mid)
    d.t(x + 7 * cw, b + 40, ["The rest of the economy: 60", "The rest: 60"], "a-t", :mid)
    d.t(x + w / 2, top - 14, ["Output: 100", "Output: 100"], "t", :mid)
    b + 48
  end

  # a banknote and a pair of scissors
  DRAWINGS["economics/tax-revenue-to-gdp"] = lambda do |d|
    x, y, w, h = d.s(150, 6), 40, d.s(560, 300), d.s(160, 116)
    a = w * 0.7
    d.rect(x, y, a - 4, h, "u-a", 5)
    d.rect(x + 9, y + 9, a - 22, h - 18, "inner f-none", 3)
    d.circle(x + a / 2, y + h / 2, h * 0.32, "inner")
    d.t(x + a / 2, y + h / 2 + 10, "70", "t", :mid, :size => d.s(34, 26))
    d.out << %(<g transform="rotate(5 #{x + a} #{y + h}) translate(#{d.s(16, 10)} 0)">)
    d.rect(x + a, y, w * 0.3 - 4, h, "u-o", 5)
    d.t(x + a + w * 0.15, y + h / 2 + 10, "30", "t", :mid, :size => d.s(34, 26))
    d.out << "</g>"
    cx, cy = x + a + d.s(3, 2), y + h * 0.42
    d.path("M#{cx} #{cy - h * 0.5}L#{cx + 9} #{cy + 24}M#{cx + 12} #{cy - h * 0.5}L#{cx - 3} #{cy + 24}", "p-t", :width => 4)
    [-10, 18].each { |q| d.circle(cx + q, cy + 36, 11, "p-t f-none") }
    d.t(x, 20, ["A note of 100, the output", "Output: 100"], "a-t")
    d.t(x + w + d.s(12, 10), y + h + 30, ["Cut off in taxes: 30", "Taxes: 30"], "o-t", :end)
    y + h + 38
  end

  # money that branches out
  DRAWINGS["economics/expenditure-to-gdp"] = lambda do |d|
    x1, x2, x3 = d.s(110, 44), d.s(400, 146), d.s(690, 214)
    u = d.s(1.5, 1.35)
    mid = d.s(118, 112)
    y60, y40 = mid + 62 * u, mid - 34 * u
    flow = lambda { |xa, ya, xb, yb, v, cls| m = (xa + xb) / 2; d.path("M#{xa} #{ya - v * u / 2}C#{m} #{ya - v * u / 2} #{m} #{yb - v * u / 2} #{xb} #{yb - v * u / 2}V#{yb + v * u / 2}C#{m} #{yb + v * u / 2} #{m} #{ya + v * u / 2} #{xa} #{ya + v * u / 2}Z", cls) }
    d.rect(x1 - 14, mid - 50 * u, 14, 100 * u, "u-a", 2)
    flow.(x1, mid + 20 * u, x2, y60, 60, "f-a")
    flow.(x1, mid - 30 * u, x2, y40, 40, "u-o")
    parts = [[["Pensions and benefits: 16", "Pensions: 16"], 16], [["Health care: 8", "Health: 8"], 8], [["Schools: 6", "Schools: 6"], 6], [["Everything else: 10", "The rest: 10"], 10]]
    from = y40 - 20 * u
    to = 14
    parts.each { |label, v| yb = to + v * u / 2; flow.(x2, from + v * u / 2, x3, yb, v, "f-o f-more"); d.t(x3 + 10, yb + 5, label, "o-t"); from += v * u; to += v * u + d.s(18, 17) }
    d.t(x1 - 22, mid + 5, ["Output|100", "100"], "a-t", :end)
    d.t(x2 - 8, y40 + 5, ["Government spends 40", "40"], "t", :end)
    d.t(x2 - 8, y60 + 5, ["Households and firms: 60", "Others: 60"], "a-t", :end)
    y60 + 30 * u + 8
  end

  # the jaws of a crocodile
  DRAWINGS["economics/government-deficit"] = lambda do |d|
    x, w = d.s(40, 4), d.s(640, 252)
    top, h = 20, d.s(196, 172)
    y = ->(v) { top + h - (v - 60) * h / 44.0 }
    up = [[0, 78], [0.25, 79], [0.5, 84], [0.75, 91], [1, 100]]
    dn = [[0, 76], [0.25, 77], [0.5, 77], [0.75, 79], [1, 80]]
    at = ->(l) { l.map { |a, v| [x + a * w, y.(v)] } }
    d.shape(at.(up) + at.(dn).reverse, "f-o")
    d.curve(at.(up), "p-o", :width => d.s(9, 7))
    d.curve(at.(dn), "p-a", :width => d.s(9, 7))
    teeth = lambda do |l, s, cls|
      (3..9).each { |i| a = i / 10.0 + 0.06; q = l.each_cons(2).find { |p, r| a >= p[0] && a <= r[0] } or next; v = q[0][1] + (q[1][1] - q[0][1]) * (a - q[0][0]) / (q[1][0] - q[0][0]); xx, yy = x + a * w, y.(v); z = d.s(12, 7); d.shape([[xx - z * 0.7, yy + s * 3], [xx + z * 0.7, yy + s * 3], [xx, yy + s * (3 + z * 1.4)]], cls) }
    end
    teeth.(up, 1, "o-t")
    teeth.(dn, -1, "a-t")
    d.circle(x + w * 0.12, y.(82), d.s(8, 6), "t")
    d.t(x + w + 16, y.(100) + 5, ["Spending: 100", "Spent: 100"], "o-t")
    d.t(x + w + 16, y.(80) + 5, ["Revenue: 80", "Revenue:|80"], "a-t")
    d.t(x + w + 16, y.(90) + 5, ["Deficit: 20", "Gap: 20"], "t")
    d.t(x, top + h + 6, ["Years ago", "Years ago"], "m", :start, :bold => false)
    d.t(x + w, top + h + 6, "Now", "m", :end, :bold => false)
    top + h + 14
  end

  # a small gap under a magnifying glass
  DRAWINGS["economics/deficit-to-gdp"] = lambda do |d|
    x, w, y, h = d.s(20, 0), d.s(560, 340), d.s(156, 176), d.s(48, 38)
    u = w / 100.0
    d.rect(x, y, w, h, "f-m", 4)
    d.rect(x, y, 38 * u, h, "u-a", 4)
    d.rect(x + 38 * u, y, 2 * u, h, "o-t", 0)
    d.t(x + 19 * u, y + h / 2 + 5, ["Revenue: 38", "Revenue: 38"], "t", :mid)
    d.t(x + 70 * u, y + h / 2 + 5, ["Output: 100", "Output: 100"], "m", :mid)
    r = d.s(74, 62)
    cx, cy = d.s(400, 220), r + 8
    d.path("M#{x + 39 * u} #{y - 4}L#{cx - r * 0.8} #{cy + r * 0.6}M#{x + 39 * u} #{y - 4}L#{cx + r * 0.1} #{cy + r * 0.99}", "p-m", :width => 1)
    d.circle(cx, cy, r, "bg")
    id = "zoom-#{d.s("w", "n")}"
    d.out << %(<clipPath id="#{id}"><circle cx="#{cx}" cy="#{cy}" r="#{r - 3}"/></clipPath><g clip-path="url(##{id})">)
    d.rect(cx - r, cy - r * 0.6, r * 0.62, r * 1.2, "u-a", 0)
    d.rect(cx - r * 0.38, cy - r * 0.6, r * 0.76, r * 1.2, "u-o", 0)
    d.rect(cx + r * 0.38, cy - r * 0.6, r, r * 1.2, "f-m f-more", 0)
    d.out << "</g>"
    d.circle(cx, cy, r, "p-t f-none")
    d.path("M#{cx + r * 0.71} #{cy + r * 0.71}l#{r * 0.4} #{r * 0.4}", "p-m", :width => 11)
    d.t(cx, cy + 7, "2", "t", :mid, :size => d.s(26, 21))
    d.t(cx + r + 18, cy - 6, ["Spending: 40, so 2 more than the revenue", "Spending|is 40"], "o-t") if d.big?
    d.t(cx - r - 14, cy - 6, "Spending is 40,|so 2 more", "o-t", :end) unless d.big?
    y + h + 8
  end

  # five taxpayers, one of them works for the interest
  DRAWINGS["economics/interest-expenditure-to-revenue"] = lambda do |d|
    floor, slot = d.s(186, 170), d.s(96, 48)
    5.times do |i|
      cx = d.s(100, 24) + i * slot
      d.person(cx, floor, d.s(108, 78), i == 4 ? "u-o" : "u-a")
      d.t(cx, floor - 14, "8", "t", :mid, :size => d.s(20, 15))
    end
    d.t(d.s(50, 0), floor + 26, ["Five taxpayers bring in 40", "Together: 40"], "a-t")
    x = d.s(100, 24) + 4 * slot + d.s(60, 32)
    d.arrow(x, floor - d.s(50, 36), x + d.s(100, 28), floor - d.s(50, 36), "o")
    bx, w, h = x + d.s(116, 34), d.s(150, 58), d.s(116, 84)
    d.shape([[bx, floor - h + 26], [bx + w / 2, floor - h], [bx + w, floor - h + 26]], "u-m")
    4.times { |i| d.rect(bx + 6 + i * (w - 22) / 3.0, floor - h + 32, 10, h - 44, "u-m", 1) }
    d.rect(bx, floor - 9, w, 9, "u-m", 0)
    d.t(bx + w / 2, floor + 26, ["Interest to the lenders: 8", "Interest: 8"], "o-t", d.s(:mid, :mid))
    d.line(0, floor, d.w, floor, "l")
    floor + 34
  end

  # walking on a treadmill that is faster
  DRAWINGS["economics/government-debt-dynamics"] = lambda do |d|
    x, w, y, r = d.s(230, 26), d.s(440, 288), d.s(176, 162), d.s(19, 15)
    d.path("M#{x + r} #{y}H#{x + w - r}A#{r} #{r} 0 0 1 #{x + w - r} #{y + 2 * r}H#{x + r}A#{r} #{r} 0 0 1 #{x + r} #{y}Z", "u-m")
    [x + r, x + w - r].each { |cx| d.circle(cx, y + r, r * 0.6, "bg") }
    d.path("M#{x + w - r} #{y}L#{x + w + d.s(24, 14)} #{y - d.s(120, 100)}h#{-d.s(46, 34)}", "p-m", :width => 6)
    px = x + w * 0.42
    d.person(px, y - 2, d.s(110, 92), "u-a")
    d.arrow(px + d.s(40, 32), y - d.s(66, 56), px + d.s(94, 74), y - d.s(66, 56), "a")
    d.t(px + d.s(40, 32), y - d.s(80, 68), ["Walks 1% ahead", "Walks 1%"], "a-t")
    d.arrow(px - d.s(20, 16), y + 2 * r + 16, px - d.s(128, 94), y + 2 * r + 16, "o")
    d.t(px - d.s(10, 8), y + 2 * r + 21, ["The belt runs back 2%", "The belt runs 2%"], "o-t")
    d.t(x + d.s(-40, -26), y - d.s(66, 126), ["Slides back 1 point a year:|the debt rises", "Slides back 1 point: debt rises"], "t", d.s(:end, :start)) if !d.big?
    d.t(0, y - 66, "Slides back 1 point|a year: the debt rises", "t") if d.big?
    y + 2 * r + 30
  end

  # ten people carry what they made together
  DRAWINGS["economics/real-gdp-per-capita"] = lambda do |d|
    slot, floor = d.w / 10.0, d.s(214, 178)
    ph = d.s(96, 56)
    top = floor - ph - d.s(74, 58)
    10.times do |i|
      cx = (i + 0.5) * slot
      d.rect(i * slot + 1.5, top, slot - 3, d.s(58, 44), "u-a", 3)
      d.t(cx, top + d.s(35, 27), "100", "t", :mid, :size => d.s(16, 11))
      d.person(cx, floor, ph, "u-m")
      [-1, 1].each { |s| d.path("M#{cx + s * ph * 0.24} #{floor - ph * 0.44}L#{cx + s * ph * 0.34} #{top + d.s(60, 46)}", "p-m", :width => d.s(6, 4)) }
    end
    d.t(0, 18, ["Output of the year, without the effect of prices: 1,000", "Real output: 1,000"], "a-t")
    d.t(d.w, floor + 24, ["Shared among 10 residents", "10 residents"], "m", :end)
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # output that swings around what the economy can make
  DRAWINGS["economics/output-gap"] = lambda do |d|
    w, top, h = d.w - d.s(190, 6), 24, d.s(190, 170)
    y = ->(v) { top + h - (v - 78) * h / 26.0 }
    pot = ->(t) { 82 + 18 * t }
    act = ->(t) { pot.(t) + 3.4 * Math.sin(t * 11.2 + 0.4) + (t > 0.8 ? (-3 - 3.4 * Math.sin(11.6)) * ((t - 0.8) / 0.2) : 0) }
    ts = (0..60).map { |i| i / 60.0 }
    p1, p2 = ts.map { |t| [t * w, y.(pot.(t))] }, ts.map { |t| [t * w, y.(act.(t))] }
    d.shape(p2 + p1.reverse, "f-m f-more")
    d.path(d.poly(p1), "p-o p-dash", :width => 2.5)
    d.path(d.poly(p2), "p-a", :width => 3.5)
    d.circle(w, y.(97), 6, "a-t")
    d.circle(w, y.(100), 6, "o-t")
    d.big? ? d.t(w + 14, y.(100) - 6, "Potential output: 100", "o-t") : d.t(w - 6, y.(100) - 18, "Potential: 100", "o-t", :end)
    d.big? ? d.t(w + 14, y.(97) + 16, "Actual output: 97", "a-t") : d.t(w, y.(97) + 32, "Actual: 97", "a-t", :end)
    d.t(w * 0.13, y.(pot.(0.13)) - d.s(34, 34), ["Above: overheating", "Overheating"], "m", :mid, :bold => false)
    d.t(w * 0.4, y.(pot.(0.4)) + d.s(44, 44), ["Below: spare capacity", "Spare capacity"], "m", :mid, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    top + h + 8
  end

  # a tower of ten floors, seen from the corner
  DRAWINGS["economics/corporate-profits"] = lambda do |d|
    cx, w, hh = d.s(380, 116), d.s(110, 84), d.s(19, 17)
    base = 40 + 10 * hh + w * 0.5
    10.times do |i|
      y = base - i * hh
      cls = i >= 7 ? "u-o" : "u-a"
      soft = i >= 7 ? "f-o f-more" : "f-a f-more"
      d.shape([[cx - w, y - w * 0.25], [cx, y], [cx, y - hh + 2], [cx - w, y - w * 0.25 - hh + 2]], cls)
      d.shape([[cx, y], [cx + w, y - w * 0.25], [cx + w, y - w * 0.25 - hh + 2], [cx, y - hh + 2]], soft)
    end
    t = base - 10 * hh
    d.shape([[cx, t], [cx + w, t - w * 0.25], [cx, t - w * 0.5], [cx - w, t - w * 0.25]], "o-t")
    lx = cx + w + d.s(30, 14)
    d.t(lx, base - 8.4 * hh - 12, ["The top three floors: profits of 30", "Profits:|30"], "o-t")
    d.t(lx, base - 3.6 * hh - 12, ["Wages, rent, interest and taxes: 70", "Wages and|the rest: 70"], "a-t")
    d.t(lx, base - 6, ["All income of the economy: 100", "In all: 100"], "m", :start, :bold => false)
    base + 8
  end

  # two islands that trade
  DRAWINGS["economics/trade-balance"] = lambda do |d|
    cy = d.s(120, 116)
    a, b = d.s(190, 52), d.s(740, 288)
    [[a, ["The country", "Home"]], [b, ["The world", "World"]]].each do |x, label|
      rx, ry = d.s(120, 50), d.s(52, 34)
      d.out << %(<ellipse cx="#{x}" cy="#{cy}" rx="#{rx}" ry="#{ry}" class="u-m"/>)
      d.path("M#{x + rx * 0.3} #{cy - ry * 0.3}q4 -20 -2 -36", "p-m", :width => 4)
      [[-1, 0], [1, 0], [-0.7, -10], [0.7, -10]].each { |s, q| d.path("M#{x + rx * 0.3 - 2} #{cy - ry * 0.3 - 36}q#{s * 10} #{-10 + q} #{s * 22} #{6 + q}", "p-m", :width => 3) }
      d.t(x - d.s(14, 8), cy + 12, label, "t", :mid)
    end
    m = (a + b) / 2
    d.path("M#{a + d.s(40, 20)} #{cy - d.s(58, 42)}Q#{m} #{cy - d.s(130, 104)} #{b - d.s(64, 34)} #{cy - d.s(66, 50)}", "p-a", :width => 9 * d.s(1.5, 1.1))
    d.head(b - d.s(46, 22), cy - d.s(56, 42), 28, "a-t", d.s(16, 12))
    d.path("M#{b - d.s(40, 20)} #{cy + d.s(58, 42)}Q#{m} #{cy + d.s(130, 104)} #{a + d.s(64, 34)} #{cy + d.s(66, 50)}", "p-o", :width => 10 * d.s(1.5, 1.1))
    d.head(a + d.s(46, 22), cy + d.s(56, 42), 208, "o-t", d.s(17, 13))
    d.t(m, cy - d.s(62, 44), ["Sold abroad: 90", "Sold: 90"], "a-t", :mid)
    d.t(m, cy + d.s(74, 54), ["Bought abroad: 100", "Bought: 100"], "o-t", :mid)
    d.t(m, cy + 6, ["10 more comes in", "Deficit: 10"], "t", :mid)
    cy + d.s(112, 98)
  end

  # a mountain and a deeper reflection
  DRAWINGS["economics/net-international-investment-position"] = lambda do |d|
    sea, u = d.s(112, 104), d.s(0.8, 0.7)
    l, r = d.s(200, 10), d.s(640, 238)
    x = ->(k) { l + k * (r - l) }
    peak = [[0, 0], [0.14, 0.3], [0.22, 0.26], [0.42, 1], [0.56, 0.62], [0.64, 0.7], [0.86, 0.2], [1, 0]]
    d.shape(peak.map { |k, v| [x.(k), sea - 3 - v * 120 * u] }, "u-a")
    d.shape(peak.map { |k, v| [x.(k), sea + 3 + v * 150 * u] }, "u-o")
    d.curve((0..20).map { |i| [i * d.w / 20.0, sea + (i.odd? ? 2 : -2)] }, "p-t", :width => 1.5)
    d.t(x.(0.44), sea - 26, "120", "t", :mid, :size => d.s(24, 18))
    d.t(x.(0.44), sea + 42, "150", "t", :mid, :size => d.s(24, 18))
    d.t(d.s(r + 20, d.w), sea - d.s(40, 60), ["Foreign assets: 120", "Owned: 120"], "a-t", d.s(:start, :end))
    d.t(d.s(r + 20, d.w), sea + d.s(54, 60), ["Owed to the world: 150", "Owed: 150"], "o-t", d.s(:start, :end))
    d.line(x.(0.42), sea + 3 + 120 * u, x.(0.42) + d.s(200, 104), sea + 3 + 120 * u, "s-m dash")
    d.t(d.s(x.(0.42) + 210, d.w), sea + 120 * u + d.s(12, 20), ["30 deeper than the mountain is high", "30 deeper"], "t", d.s(:start, :end))
    sea + 150 * u + 12
  end

  # a pantry with food for three months
  DRAWINGS["economics/reserves-import-cover"] = lambda do |d|
    per = d.s(12, 6)
    slot, h = d.w / per.to_f, d.s(86, 62)
    names = %w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec]
    12.times do |i|
      cx, y = (i % per + 0.5) * slot, d.s(130, 100) + (i / per) * d.s(0, 110)
      w = d.s(50, 40)
      full = i < 3
      d.path("M#{cx - w / 2} #{y - h}V#{y - 6}A#{w / 2} 7 0 0 0 #{cx + w / 2} #{y - 6}V#{y - h}Z", full ? "u-a" : "g")
      d.out << %(<ellipse cx="#{cx}" cy="#{y - h}" rx="#{w / 2}" ry="7" class="#{full ? "a-t" : "g"}"/>)
      d.t(cx, y - h / 2 + 8, "100", "t", :mid) if full
      d.rect((i % per) * slot, y + 2, slot, 5, "u-m", 0)
      d.t(cx, y + 24, names[i], full ? "t" : "m", :mid, :bold => full)
    end
    d.t(0, 18, ["Reserves of 300: enough to pay for three months of imports", "Reserves of 300: three months"], "a-t")
    b = d.s(130, 100) + (12 / per - 1) * 110
    d.t(d.w, b + 50, ["Imports: 100 a month, 1,200 a year", "Imports: 100 a month"], "o-t", :end)
    b + 58
  end

  # a calm line through a nervous one
  DRAWINGS["economics/underlying-inflation"] = lambda do |d|
    w, top, h = d.w - d.s(200, 4), 26, d.s(190, 168)
    y = ->(v) { top + h - (v - 92) * h / 30.0 }
    x = ->(m) { m * w / 12.0 }
    core = (0..12).map { |m| [x.(m), y.(100 + m * 10 / 12.0)] }
    food = [100, 104, 99, 107, 110, 101, 98, 106, 114, 110, 118, 112, 117]
    d.path(d.poly(food.each_with_index.map { |v, m| [x.(m), y.(v)] }), "p-m", :width => 2)
    food.each_with_index { |v, m| d.circle(x.(m), y.(v), 3, "m") }
    d.path(d.poly(core), "p-a", :width => d.s(8, 6))
    d.circle(0 + 7, y.(100), 7, "a-t")
    d.circle(w - (d.big? ? 0 : 7), y.(110), 7, "a-t")
    if d.big?
      d.t(w + 16, y.(117) + 5, "Food and energy", "m")
      d.t(w + 16, y.(110) + 5, "Everything else: 110", "a-t")
    else
      d.t(d.w, y.(120), "Food and energy", "m", :end)
      d.t(d.w, y.(100.5), "Everything else: 110", "a-t", :end)
    end
    d.t(2, y.(100) + 26, "100", "a-t")
    d.t(0, top + h + 20, "A year ago", "m", :start, :bold => false)
    d.t(w, top + h + 20, "Now", "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    top + h + 28
  end

  # many prices leave the same point, the basket goes through the middle
  DRAWINGS["economics/inflation-rate"] = lambda do |d|
    x0, w, top, h = d.s(110, 34), d.s(560, 206), 20, d.s(220, 196)
    y = ->(v) { top + h - (v + 10) * h / 42.0 }
    [[28, ["Energy +28%", "Energy +28"]], [17, ["Food +17%", "Food +17"]], [4, ["Rent +4%", "Rent +4"]], [-1, ["Clothes -1%", "Clothes -1"]], [-7, ["Phones -7%", "Phones -7"]]].each do |v, label|
      d.path("M#{x0} #{y.(0)}C#{x0 + w * 0.4} #{y.(v * 0.25)} #{x0 + w * 0.7} #{y.(v * 0.8)} #{x0 + w} #{y.(v)}", "b-a", :width => 2.5)
      d.circle(x0 + w, y.(v), 4, "u-a")
      d.t(x0 + w + 12, y.(v) + 5, label, "m", :start, :bold => false)
    end
    d.path("M#{x0} #{y.(0)}C#{x0 + w * 0.4} #{y.(2.5)} #{x0 + w * 0.7} #{y.(8)} #{x0 + w} #{y.(10)}", "p-o", :width => 6)
    d.circle(x0 + w, y.(10), 7, "o-t")
    d.t(x0 + w + 14, y.(10) + 5, ["The basket +10%, from 100 to 110", "Basket +10%"], "o-t")
    d.circle(x0, y.(0), 7, "t")
    d.t(x0 - 12, y.(0) + 5, "100", "t", :end)
    d.t(x0 - 6, top + h + 4, ["A year ago", "A year ago"], "m", :mid, :bold => false) if d.big?
    top + h + 10
  end

  # a banknote that shrinks
  DRAWINGS["economics/purchasing-power"] = lambda do |d|
    x = d.s(10, 0)
    cy = d.s(110, 104)
    [100, 106, 112, 118, 125].each_with_index do |p, i|
      v = 10_000.0 / p
      k = (v / 100.0)**d.s(1.6, 1.6)
      w, h = d.s(196, 74) * k, d.s(98, 74) * k
      d.note(x, cy - h / 2, w, h, i == 4 ? "u-o" : i.zero? ? "u-a" : "f-a f-more", v.round.to_s, :size => d.s(24, 15) * k)
      d.t(x + w / 2, cy + d.s(76, 62), p.to_s, i == 4 ? "o-t" : "m", :mid, :bold => i == 4)
      x += w + d.s(16, 7)
    end
    d.t(0, 18, ["The same 100 in cash, and what it still buys", "What the same 100 still buys"], "a-t")
    d.t(0, cy + d.s(100, 84), ["Price index under each note", "Price index under each note"], "m", :start, :bold => false)
    cy + d.s(108, 92)
  end

  # ten barrels for eleven crates
  DRAWINGS["economics/terms-of-trade"] = lambda do |d|
    y = d.s(180, 182)
    bw, bh = d.s(44, 26), d.s(58, 40)
    10.times { |i| c, r = i % 5, i / 5; d.barrel(d.s(40, 4) + c * d.s(62, 33), y - r * (bh + 14), bw, bh, "u-a") }
    s = d.s(48, 26)
    x0 = d.s(530, 206)
    11.times { |i| c, r = i < 10 ? [i % 5, i / 5] : [0, 2]; x, yy = x0 + c * (s + d.s(8, 2)), y - r * (s + d.s(8, 6)) - s; d.rect(x, yy, s, s, i == 10 ? "o-t" : "u-o", 3); d.path("M#{x} #{yy}l#{s} #{s}M#{x + s} #{yy}l#{-s} #{s}", "inner") }
    d.arrow(d.s(390, 176), y - d.s(72, 50), d.s(490, 198), y - d.s(72, 50), "m")
    d.arrow(d.s(490, 198), y - d.s(48, 34), d.s(390, 176), y - d.s(48, 34), "m")
    d.t(d.s(40, 0), y + 28, ["Sells ten barrels, at 110", "Sells 10 at 110"], "a-t")
    d.t(d.s(x0, d.w), y + 28, ["Buys eleven crates, at 100", "Buys 11 at 100"], "o-t", d.s(:start, :end))
    d.t(x0 + s + d.s(20, 10), y - 2 * (s + d.s(8, 6)) - s * 0.4, ["one more than before", "one more"], "o-t")
    y + 36
  end

  # four things the pay goes to
  DRAWINGS["economics/household-savings-rate"] = lambda do |d|
    floor, slot = d.s(190, 172), d.w / 4.0
    k = d.s(1.0, 0.68)
    [["Housing: 30", "Home: 30"], ["Food: 25", "Food: 25"], ["Getting around: 20", "Car: 20"], ["Saved: 25", "Saved: 25"]].each_with_index do |label, i|
      cx = (i + 0.5) * slot
      case i
      when 0 then d.home(cx - 52 * k, floor, 104 * k, "u-a")
      when 1
        d.path("M#{cx} #{floor - 78 * k}C#{cx - 60 * k} #{floor - 100 * k} #{cx - 58 * k} #{floor} #{cx - 14 * k} #{floor}Q#{cx} #{floor - 6} #{cx + 14 * k} #{floor}C#{cx + 58 * k} #{floor} #{cx + 60 * k} #{floor - 100 * k} #{cx} #{floor - 78 * k}Z", "u-a")
        d.path("M#{cx} #{floor - 78 * k}q0 -16 10 -24", "p-m", :width => 3)
      when 2
        d.path("M#{cx - 60 * k} #{floor - 14 * k}V#{floor - 40 * k}H#{cx - 40 * k}L#{cx - 24 * k} #{floor - 66 * k}H#{cx + 22 * k}L#{cx + 40 * k} #{floor - 40 * k}H#{cx + 60 * k}V#{floor - 14 * k}Z", "u-a")
        [-34, 34].each { |a| d.circle(cx + a * k, floor - 13 * k, 13 * k, "bg"); d.circle(cx + a * k, floor - 13 * k, 13 * k, "u-m") }
      else
        d.path("M#{cx - 34 * k} #{floor - 100 * k}V#{floor - 90 * k}C#{cx - 52 * k} #{floor - 80 * k} #{cx - 48 * k} #{floor - 60 * k} #{cx - 48 * k} #{floor}H#{cx + 48 * k}C#{cx + 48 * k} #{floor - 60 * k} #{cx + 52 * k} #{floor - 80 * k} #{cx + 34 * k} #{floor - 90 * k}V#{floor - 100 * k}Z", "f-o")
        9.times { |j| d.circle(cx + (-28 + (j % 4) * 19 + (j / 4) * 7) * k, floor - (11 + (j / 4) * 17) * k, 10 * k, "u-o") }
        d.circle(cx, floor - 122 * k, 11 * k, "o-t")
      end
      d.t(cx, floor + 24, label, i == 3 ? "o-t" : "a-t", :mid)
    end
    d.t(0, 18, ["Disposable income of the year: 100", "Income after tax: 100"], "a-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # a boulder against a small person
  DRAWINGS["economics/household-debt-to-income-ratio"] = lambda do |d|
    base, rise = d.s(256, 232), d.s(120, 100)
    slope = ->(x) { base - rise * x / d.w }
    d.shape([[0, base], [d.w, base - rise], [d.w, base]], "f-m f-more")
    r = d.s(72, 58)
    cx = d.s(560, 218)
    cy = slope.(cx) - r * 1.02
    pts = (0...14).map { |i| a = i * Math::PI / 7; k = r * (1 + 0.05 * Math.sin(i * 2.3)); [cx + k * Math.sin(a), cy - k * Math.cos(a)] }
    d.shape(pts, "u-o")
    d.t(cx, cy + 2, ["Debt|190", "Debt|190"], "t", :mid, :size => d.s(20, 17))
    px = cx - r - d.s(40, 28)
    d.person(px, slope.(px) + 2, d.s(104, 76), "u-a")
    d.path("M#{px + d.s(20, 14)} #{slope.(px) - d.s(38, 28)}L#{cx - r * 0.96} #{cy + r * 0.2}", "p-a", :width => d.s(9, 7))
    s = r * Math.sqrt(100 / 190.0)
    d.circle(d.s(220, 44), slope.(d.s(220, 44)) - s - d.s(0, 2), s, "u-a")
    d.t(d.s(220, 44), slope.(d.s(220, 44)) - s - d.s(-4, 0), ["Income|100", "Income|100"], "t", :mid, :size => d.s(14, 11))
    d.t(0, 18, ["Almost two years of income to push up the hill", "Almost two years of income"], "t")
    base + 6
  end

  # two rain clouds
  DRAWINGS["economics/misery-index"] = lambda do |d|
    puddle = d.s(204, 188)
    [[d.s(290, 88), 5, "a", ["Unemployment: 5%", "Jobless: 5%"]], [d.s(620, 254), 3, "o", ["Inflation: 3%", "Inflation: 3%"]]].each do |cx, n, c, label|
      w = d.s(190, 130) * Math.sqrt(n / 5.0) + d.s(30, 16)
      d.cloud(cx, d.s(62, 60), w, "u-#{c}")
      d.t(cx, d.s(70, 66), label, "t", :mid)
      n.times { |i| x = cx + (i - (n - 1) / 2.0) * d.s(32, 22); d.drop(x, d.s(112, 102) + (i.odd? ? 22 : 0), d.s(26, 21), "#{c}-t") }
    end
    d.out << %(<ellipse cx="#{d.w / 2}" cy="#{puddle}" rx="#{d.s(300, 160)}" ry="#{d.s(24, 20)}" class="f-m f-more"/>)
    d.t(d.w / 2, puddle + 6, ["Eight drops in one puddle: 8%", "Eight drops: 8%"], "t", :mid)
    puddle + d.s(30, 26)
  end

  # the same shirt with a new price
  DRAWINGS["economics/retail-sales"] = lambda do |d|
    cx, top, k = d.s(330, 104), 14, d.s(1.0, 0.8)
    shirt = [[-34, 0], [-96, 34], [-72, 82], [-50, 70], [-50, 200], [50, 200], [50, 70], [72, 82], [96, 34], [34, 0]].map { |a, b| [cx + a * k, top + b * k] }
    d.shape(shirt, "u-a")
    d.path("M#{cx - 34 * k} #{top}Q#{cx} #{top + 36 * k} #{cx + 34 * k} #{top}Z", "bg")
    [90, 120, 150, 180].each { |b| d.line(cx - 50 * k, top + b * k, cx + 50 * k, top + b * k, "inner") }
    x = cx + 112 * k
    [[56, "100", true], [124, "110", false]].each do |b, v, old|
      y = top + b * k
      d.path("M#{cx + 60 * k} #{top + 50 * k}Q#{x - 20 * k} #{y + 6} #{x + 4} #{y + 20 * k}", "p-m", :width => 1.5)
      w = d.s(120, 78)
      h = d.s(44, 36)
      d.shape([[x, y + h / 2], [x + 16, y], [x + w, y], [x + w, y + h], [x + 16, y + h]], "bg")
      d.shape([[x, y + h / 2], [x + 16, y], [x + w, y], [x + w, y + h], [x + 16, y + h]], old ? "f-m f-more" : "u-o")
      d.t(x + w / 2 + 6, y + h / 2 + 7, v, old ? "m" : "t", :mid, :size => d.s(20, 16))
      d.line(x + 24, y + h * 0.72, x + w - 8, y + h * 0.26, "s-o") if old
      d.t(x + w + 14, y + h / 2 + 5, [old ? "Price of a year ago" : "Price of now, for the same goods", old ? "Then" : "Now"], old ? "m" : "o-t")
    end
    top + 200 * k + 8
  end

  # barrels for later delivery, each a little cheaper
  DRAWINGS["economics/commodity-term-structure"] = lambda do |d|
    v = [80, 78.4, 76.9, 75.5, 74.2, 73, 72]
    slot, floor = d.w / 7.0, d.s(214, 198)
    v.each_with_index do |p, i|
      h = (p - 60) * d.s(7.2, 6.6)
      cls = i.zero? ? "u-a" : i == 6 ? "u-o" : "f-m f-more"
      d.barrel(i * slot + slot * 0.2, floor, slot * 0.6, h, cls)
      d.t((i + 0.5) * slot, floor - h - 14, i.zero? || i == 6 ? p.to_i.to_s : "", i.zero? ? "a-t" : "o-t", :mid, :size => d.s(18, 15))
      d.t((i + 0.5) * slot, floor + 26, i.zero? ? ["Now", "Now"] : ["#{i * 2} months", (i * 2).to_s], "m", :mid, :bold => false)
    end
    d.line(slot * 0.2, floor - 20 * d.s(7.2, 6.6) - 1, d.w, floor - 20 * d.s(7.2, 6.6) - 1, "s-a dash")
    d.t(d.w, floor - 20 * d.s(7.2, 6.6) - 12, ["8 cheaper for delivery in a year: backwardation", "8 cheaper"], "t", :end)
    d.t(d.w, floor + 46, "Months until delivery", "m", :end, :bold => false) unless d.big?
    floor + d.s(34, 54)
  end

  # one barrel, two currencies
  DRAWINGS["economics/commodity-prices"] = lambda do |d|
    y = d.s(196, 176)
    d.barrel(d.s(80, 8), y, d.s(110, 66), d.s(140, 96), "u-m")
    d.t(d.s(135, 41), y - d.s(62, 42), ["One barrel", "Barrel"], "t", :mid)
    d.pile(d.s(400, 144), y, 10, d.s(110, 68), "u-o", :thick => d.s(13, 9))
    d.pile(d.s(740, 296), y, 9, d.s(110, 68), "u-a", :thick => d.s(13, 9))
    d.t(d.s(400, 144), y + 26, ["50 US dollars", "50 dollars"], "o-t", :mid)
    d.t(d.s(740, 296), y + 26, ["45 euros", "45 euros"], "a-t", :mid)
    ax = [d.s(480, 184), d.s(660, 258)]
    d.arrow(ax[0], y - d.s(60, 46), ax[1], y - d.s(60, 46), "m")
    d.t((ax[0] + ax[1]) / 2, y - d.s(76, 60), ["0.9 euro per dollar", "x 0.9"], "t", :mid)
    d.t(d.s(230, 98), y - d.s(56, 40), "=", "t", :mid, :size => 26)
    d.line(0, y + 2, d.w, y + 2, "l")
    y + 34
  end

  # a mixing desk with four sliders
  DRAWINGS["economics/taylor-rule"] = lambda do |d|
    top, h, slot = 34, d.s(166, 146), d.s(140, 66)
    x0 = d.s(110, 4)
    d.rect(x0 - 4, top - 14, 4 * slot + 8, h + 28, "f-m", 8)
    [[2, ["Neutral rate|2%", "Neutral|2%"]], [4, ["Inflation|4%", "Inflation|4%"]], [1, ["Half of the 2|above target: 1%", "Above|target 1%"]], [0, ["Output gap|0%", "Gap|0%"]]].each_with_index do |(v, label), i|
      cx = x0 + (i + 0.5) * slot
      y = ->(q) { top + h - 6 - q * (h - 16) / 5.0 }
      d.rect(cx - 3, y.(5), 6, h - 10, "u-m", 3)
      d.rect(cx - 3, y.(v), 6, y.(0) - y.(v) + 4, i == 2 ? "o-t" : "a-t", 3)
      (0..5).each { |q| d.line(cx + 12, y.(q), cx + 20, y.(q), "s-m") }
      d.rect(cx - d.s(24, 17), y.(v) - 8, d.s(48, 34), 16, "bg", 4)
      d.rect(cx - d.s(24, 17), y.(v) - 8, d.s(48, 34), 16, i == 2 ? "u-o" : "u-a", 4)
      d.line(cx - d.s(16, 11), y.(v), cx + d.s(16, 11), y.(v), "inner")
      d.t(cx, top + h + 34, label, i == 2 ? "o-t" : "a-t", :mid)
    end
    x = x0 + 4 * slot + d.s(50, 14)
    dw = d.s(150, 54)
    d.rect(x, top + h / 2 - 40, dw, 72, "f-m f-more", 6)
    d.t(x + dw / 2, top + h / 2 + 9, "7%", "t", :mid, :size => d.s(38, 24))
    d.t(x + dw / 2, top + h / 2 + 54, ["Policy rate", "Rate"], "t", :mid)
    top + h + 60
  end

  # a dial that turns a little further
  DRAWINGS["economics/balanced-approach-rule"] = lambda do |d|
    r = d.s(150, 128)
    cx, cy = d.s(430, 170), r + 28
    at = ->(v, q) { a = Math::PI * (1 - v / 10.0); [cx + q * Math.cos(a), cy - q * Math.sin(a)] }
    10.times { |i| d.slice(cx, cy, r, -0.25 + i / 20.0 + 0.003, -0.25 + (i + 1) / 20.0 - 0.003, i < 6 ? "f-a f-more" : i < 8 ? "u-a" : "f-m", :inner => r * 0.8) }
    (0..10).step(2) { |v| x, y = at.(v, r + 12); d.t(x, y + 4, "#{v}%", v == 8 ? "o-t" : "m", v < 4 ? :end : v > 6 ? :start : :mid) }
    x, y = at.(7.5, r * 0.76)
    d.path("M#{cx} #{cy}L#{x.round(1)} #{y.round(1)}", "p-m p-dash", :width => 3)
    x, y = at.(8, r * 0.78)
    d.path("M#{cx} #{cy}L#{x.round(1)} #{y.round(1)}", "p-o", :width => 6)
    d.circle(cx, cy, 10, "o-t")
    d.t(cx + r + d.s(60, 0), cy - d.s(60, 0), ["This rule: 8%, because the output|gap of 1% counts in full", ""], "o-t") if d.big?
    d.t(0, cy - 60, "The Taylor rule: 7.5%,|because only half of|the gap counts", "m") if d.big?
    unless d.big?
      d.t(cx, cy + 34, "The gap of 1% counts in full: 8%", "o-t", :mid)
      d.t(cx, cy + 54, "For half in the Taylor rule: 7.5%", "m", :mid)
    end
    cy + d.s(18, 62)
  end

  # the chance of a recession against the slope of the curve
  DRAWINGS["economics/yield-curve-recession-probability"] = lambda do |d|
    left, w, top, h = d.s(60, 46), d.s(660, 280), 22, d.s(196, 172)
    n = ->(z) { 0.5 * (1 + Math.erf(z / Math.sqrt(2))) }
    x = ->(s) { left + (s + 3) * w / 7.0 }
    y = ->(p) { top + h - p * h }
    pts = (0..70).map { |i| s = -3 + i / 10.0; [x.(s), y.(n.(-0.5333 - 0.6330 * s))] }
    neg = pts.select { |q, _| q <= x.(0) }
    d.shape(neg + [[x.(0), y.(0)], [left, y.(0)]], "f-o")
    d.path(d.poly(pts), "p-a", :width => 3.5)
    d.path("M#{left} #{y.(0.198)}H#{x.(0.5)}V#{y.(0)}", "p-m p-dash")
    d.circle(x.(0.5), y.(0.198), 8, "o-t")
    d.t(x.(0.5) + 16, y.(0.198) - 10, ["Spread of 0.5: a chance of 19.8%", "0.5: 19.8%"], "o-t")
    d.t(x.(-1.5), y.(0.06), ["Curve inverted", "Inverted"], "m", :mid)
    [0.5, 1].each { |p| d.t(left - 8, y.(p) + 5, "#{(p * 100).round}%", "m", :end, :bold => false) }
    [-2, 0, 2, 4].each { |s| d.t(x.(s), top + h + 20, s.to_s, "m", s == 4 ? :end : :mid, :bold => false) }
    d.t(d.s(x.(4) + 14, d.w), top + h + d.s(20, 40), ["10-year minus|3-month yield", "10-year minus 3-month yield"], "m", d.s(:start, :end))
    d.line(left, top + h, left + w, top + h, "l")
    top + h + d.s(40, 48)
  end

  # nervous bars and a calm line
  DRAWINGS["economics/national-activity-index"] = lambda do |d|
    v = [0.1, -0.5, 0.4, -0.2, -0.7, 0.2, 0.5, -0.1, 0.3, 0.6, 0.3]
    mid, u, slot = d.s(128, 116), d.s(130, 116), (d.w - d.s(190, 0)) / 11.0
    v.each_with_index { |a, i| h = a.abs * u; d.rect(i * slot + slot * 0.18, a.positive? ? mid - h : mid, slot * 0.64, h, i > 7 ? "u-a" : "off", 3); d.t((i + 0.5) * slot, mid - 8, a.to_s, "t", :mid) if i > 7 }
    avg = (2..10).map { |i| [(i + 0.5) * slot, mid - (v[i - 2] + v[i - 1] + v[i]) / 3.0 * u] }
    d.curve(avg, "p-o", :width => 4)
    d.circle(*avg.last, 7, "o-t")
    d.big? ? d.t(11 * slot + 10, avg.last[1] + 5, "Average of three|months: 0.4", "o-t") : d.t(d.w, 14, "Average of three months: 0.4", "o-t", :end)
    d.line(0, mid, 11 * slot, mid, "s-m")
    d.t(d.s(11 * slot + 10, 0), d.s(mid + 5, mid + u * 0.7 + 20), ["0: growth at trend", "The line is growth at trend"], "m", :start, :bold => false)
    mid + u * 0.7 + d.s(6, 28)
  end

  # a big wheel with empty cabins
  DRAWINGS["economics/capacity-utilization"] = lambda do |d|
    r = d.s(104, 88)
    cx, cy = d.s(340, 120), r + 24
    d.path("M#{cx} #{cy}L#{cx - r * 0.62} #{cy + r + 26}M#{cx} #{cy}L#{cx + r * 0.62} #{cy + r + 26}", "p-m", :width => 5)
    [1, 0.62].each { |k| d.circle(cx, cy, r * k, "s-m f-none") }
    25.times do |i|
      a = i * 2 * Math::PI / 25
      x, y = cx + r * Math.sin(a), cy - r * Math.cos(a)
      d.line(cx, cy, x, y, "s-m thin")
      d.rect(x - d.s(9, 7.5), y - d.s(6, 5), d.s(18, 15), d.s(16, 13), "bg", 4)
      d.rect(x - d.s(9, 7.5), y - d.s(6, 5), d.s(18, 15), d.s(16, 13), i < 19 ? "u-o" : "g", 4)
    end
    d.circle(cx, cy, 9, "u-m")
    lx = cx + r + d.s(50, 22)
    d.t(lx, cy - 30, ["In use: 19 of 25 cabins, 76 of goods made", "In use: 76"], "o-t")
    d.t(lx, cy + 4, ["Room on the wheel: 100 of goods a year", "Room: 100"], "a-t")
    d.t(lx, cy + 38, ["Six cabins go round empty", "Six cabins|are empty"], "m", :start, :bold => false)
    d.line(cx - r - 10, cy + r + 27, cx + r + 10, cy + r + 27, "l")
    cy + r + 32
  end

  # notes in the hand and money on the phone
  DRAWINGS["economics/money-supply"] = lambda do |d|
    y = d.s(190, 172)
    3.times { |i| d.note(d.s(120, 2) + i * d.s(22, 12), 44 + i * d.s(24, 20), d.s(190, 118), d.s(92, 64), "u-a", "10", :size => d.s(20, 15)) }
    x, w, h = d.s(560, 212), d.s(112, 98), d.s(188, 168)
    d.rect(x, 12, w, h, "u-m", 14)
    d.rect(x + 7, 26, w - 14, h - 40, "bg", 5)
    d.t(x + w / 2, 52, "Account", "m", :mid, :size => d.s(13, 11))
    d.t(x + w / 2, 92, "70", "o-t", :mid, :size => d.s(36, 28))
    d.rect(x + 16, 110, w - 32, 6, "u-o", 3)
    d.rect(x + 16, 122, w - 48, 6, "f-m f-more", 3)
    d.t(d.s(215, 71), y + 28, ["Cash: 30", "Cash: 30"], "a-t", :mid)
    d.t(x + w / 2, y + 28, ["Demand deposits: 70", "Deposits: 70"], "o-t", :mid)
    d.t(d.s(450, 178), d.s(112, 108), "+", "t", :mid, :size => d.s(36, 26))
    d.t(d.s(780, 170), d.s(112, y + 52), ["= M1: 100", "Together M1: 100"], "t", d.s(:mid, :mid))
    y + d.s(36, 60)
  end

  # a race that money wins
  DRAWINGS["economics/excess-money-growth"] = lambda do |d|
    x0, u, row = d.s(110, 8), d.s(64, 28), d.s(92, 82)
    [[8, "u-a", ["Money: 108", "Money: 108"], "a-t"], [5, "u-m", ["Nominal GDP: 105", "GDP: 105"], "m"]].each_with_index do |(v, cls, label, tc), i|
      y = 26 + (i + 1) * row
      d.rect(x0, y - row + 8, d.w - x0 - 4, row - 8, "f-m", 0)
      d.path("M#{x0 + 10} #{y - 12}H#{x0 + v * u - d.s(26, 20)}", "p-m p-dash")
      d.person(x0 + v * u, y - 6, d.s(66, 52), cls)
      d.t(x0 + v * u + d.s(28, 20), y - d.s(26, 22), label, tc) if d.big? || i == 1
      d.t(x0 + v * u - d.s(28, 20), y - 36, label, tc, :end) if !d.big? && i.zero?
    end
    b = 26 + 2 * row
    [0, 5, 8].each { |v| d.line(x0 + v * u, 30, x0 + v * u, b, "s-m thin"); d.t(x0 + v * u, b + 20, (100 + v).to_s, "m", v.zero? ? :start : :mid, :bold => false) }
    d.t(x0, 18, ["A year ago both stood at 100", "Both began at 100"], "m", :start, :bold => false)
    d.path("M#{x0 + 5 * u} #{b + 30}v7H#{x0 + 8 * u}v-7", "p-o")
    d.t(x0 + 6.5 * u, b + 56, "3 ahead", "o-t", :mid)
    b + 64
  end
end
