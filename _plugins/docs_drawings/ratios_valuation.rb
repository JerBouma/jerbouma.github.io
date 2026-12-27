# frozen_string_literal: true

# The drawings on the rest of the valuation pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  # a share with coupons to tear off, one for every quarter
  DRAWINGS["ratios/weighted-dividend-yield"] = lambda do |d|
    x, y, w, h = d.s(170, 10), 34, d.s(290, 210), d.s(180, 132)
    d.rect(x, y, w, h, "u-a", 6)
    d.rect(x + 9, y + 9, w - 18, h - 18, "inner f-none", 4)
    d.t(x + w / 2, y + h * 0.42, "One share", "t", :mid)
    d.t(x + w / 2, y + h * 0.7, "10", "t", :mid, :size => d.s(40, 30))
    cw, ch = d.s(110, 82), h / 4.0
    %w[March June September December].each_with_index do |m, i|
      off = d.s([0, 10, 0, 26], [0, 4, 0, 12])[i]
      yy = y + i * ch
      d.rect(x + w + 4 + off, yy + 1.5, cw, ch - 3, "u-o", 3)
      d.t(x + w + 4 + off + cw / 2, yy + ch / 2 + 5, "0.10", "t", :mid)
      d.t(x + w + cw + d.s(44, 24), yy + ch / 2 + 5, m, "m", :start, :bold => false) if d.big?
    end
    d.line(x + w + 2, y, x + w + 2, y + h, "s-m dash")
    d.t(x, 20, ["Share price", "Share price"], "a-t")
    d.t(x + w + 4, 20, ["Dividend per share: 0.40", "0.40 a year"], "o-t")
    d.t(x, y + h + 26, ["All 10 shares together received 4 of dividends", "All 10 shares together: 4"], "m", :start, :bold => false)
    y + h + 34
  end

  # the same coin, a year older and larger
  DRAWINGS["ratios/dividend-growth"] = lambda do |d|
    r = d.s(82, 60)
    k = Math.sqrt(1.2)
    cy = r * k + 30
    a, b = d.s(250, 66), d.s(620, 250)
    coin = lambda do |cx, q, cls, label|
      d.circle(cx, cy, q, cls)
      40.times { |i| t = i * Math::PI / 20; d.line(cx + q * 0.93 * Math.cos(t), cy + q * 0.93 * Math.sin(t), cx + q * Math.cos(t), cy + q * Math.sin(t), "inner") }
      d.circle(cx, cy, q * 0.8, "inner")
      d.t(cx, cy + 10, label, "t", :mid, :size => d.s(30, 22))
    end
    coin.(a, r, "u-a", "1.00")
    coin.(b, r * k, "u-o", "1.20")
    d.circle(b, cy, r, "s-t dash f-none")
    d.arrow(a + r + d.s(24, 8), cy, b - r * k - d.s(24, 8), cy, "m")
    d.t((a + b) / 2, cy - 14, ["A year later", "Later"], "m", :mid, :bold => false)
    y = cy + r * k + 24
    d.t(a, y, ["Dividend last year", "Last year"], "a-t", :mid)
    d.t(b, y, ["Dividend this year, 20% more metal", "This year: +20%"], "o-t", :mid)
    y + 8
  end

  # a price tag cut in years
  DRAWINGS["ratios/price-to-cash-flow-ratio-p-cf"] = lambda do |d|
    x, y, w, h = d.s(200, 40), 44, d.s(540, 296), d.s(130, 96)
    n = d.s(70, 36)
    d.shape([[x, y + h / 2], [x + n, y], [x + w, y], [x + w, y + h], [x + n, y + h]], "u-a")
    d.circle(x + n * 0.72, y + h / 2, d.s(10, 7), "bg")
    d.path("M#{x + n * 0.72} #{y + h / 2}C#{x - 40} #{y + h * 0.2} #{x - 60} #{y - 20} #{[x - d.s(120, 38), 0].max} #{y - 14}", "p-m", :width => 2.5)
    s = (w - n - 18) / 3.0
    3.times { |i| d.rect(x + n + 6 + i * (s + 3), y + h * 0.36, s - 2, h * 0.54, "u-o", 4); d.t(x + n + 6 + i * (s + 3) + s / 2, y + h * 0.68, ["Year #{i + 1}: 10", "10"], "t", :mid) }
    d.t(x + n + 8, y + h * 0.24, ["Price of a share: 30", "Price: 30"])
    d.t(x + n + 6, y + h + 24, ["Three years of operating cash flow per share", "Three years of cash flow"], "o-t")
    y + h + 32
  end

  # an abacus
  DRAWINGS["ratios/price-to-free-cash-flow-ratio-p-fcf"] = lambda do |d|
    x, w, top, row = d.s(170, 6), d.s(580, 328), 34, d.s(50, 44)
    d.rect(x, top, w, 4 * row + 20, "u-m", 8)
    d.rect(x + 12, top + 12, w - 24, 4 * row - 4, "bg", 3)
    bw = d.s(34, 23)
    4.times do |r|
      y = top + 10 + (r + 0.5) * row
      d.line(x + 12, y, x + w - 12, y, "s-m")
      5.times { |i| bx = x + 24 + i * (bw + 4) + (i > 2 ? d.s(16, 8) : 0); d.rect(bx, y - row * 0.38, bw, row * 0.76, "u-o", bw / 2.0) }
      d.t(x + w - 22, y - 8, ["Year #{r * 5 + 1} to #{r * 5 + 5}: 125", "125"], "m", :end, :bold => false)
    end
    d.t(x, 20, ["Every bead is one year of free cash flow: 25", "A bead: 25, one year"], "o-t")
    d.t(x + w, top + 4 * row + 44, ["Twenty beads make the market capitalization of 500", "Twenty beads: 500"], "a-t", :end)
    top + 4 * row + 52
  end

  # shares wide, price high
  DRAWINGS["ratios/market-capitalization"] = lambda do |d|
    x, top, w, h = d.s(120, 44), 30, d.s(480, 220), d.s(180, 156)
    s = w / 10.0
    d.rect(x, top, w, h, "f-o", 0)
    10.times { |i| d.rect(x + i * s + 1.5, top, s - 3, h, "u-o", 2) }
    d.path("M#{x - 10} #{top}h-7V#{top + h}h7", "p-o")
    d.t(x - d.s(28, 22), top + h / 2 + 5, ["Price: 50", "50"], "o-t", :end)
    d.path("M#{x} #{top + h + 8}v7H#{x + w}v-7", "p-m")
    d.t(x + w / 2, top + h + 34, ["10 shares", "10 shares"], "t", :mid)
    d.t(x + w / 2, top + h / 2 + 8, "500", "t", :mid, :size => d.s(38, 28))
    d.t(x + w + d.s(24, 8), top + h * 0.4, ["The area is what|all the shares|cost together", "The area|is the|value"], "m", :start, :bold => false)
    top + h + 42
  end

  # five shopping bags
  DRAWINGS["ratios/ev-to-sales-ratio"] = lambda do |d|
    floor, w, h = d.s(224, 200), d.s(124, 58), d.s(136, 96)
    gap = d.s(26, 10)
    x0 = d.s(90, 5)
    5.times do |i|
      x = x0 + i * (w + gap)
      y = floor - h
      d.path("M#{x + w * 0.3} #{y}C#{x + w * 0.3} #{y - h * 0.36} #{x + w * 0.7} #{y - h * 0.36} #{x + w * 0.7} #{y}", i.zero? ? "p-a" : "p-o", :width => d.s(4, 3))
      d.shape([[x, y], [x + w, y], [x + w - w * 0.06, floor], [x + w * 0.06, floor]], i.zero? ? "u-a" : "u-o")
      d.t(x + w / 2, y + h * 0.62, "100", "t", :mid, :size => d.s(22, 15))
    end
    d.t(x0, 18, ["The shop sells one bag a year: 100 of revenue", "One bag: a year of sales, 100"], "a-t")
    d.t(d.big? ? d.w - 90 : d.w - 5, floor + 26, ["To buy the shop you pay five bags: 500", "The shop costs five: 500"], "o-t", :end)
    d.line(d.s(60, 0), floor, d.s(870, 340), floor, "l")
    floor + 34
  end

  # a whale and the fish it lives on
  DRAWINGS["ratios/ev-to-operating-cashflow-ratio"] = lambda do |d|
    k = d.s(1.0, 0.62)
    x, y = d.s(160, 0), d.s(126, 100)
    d.path("M#{x} #{y}C#{x + 10 * k} #{y - 110 * k} #{x + 230 * k} #{y - 120 * k} #{x + 330 * k} #{y - 20 * k}C#{x + 360 * k} #{y - 10 * k} #{x + 380 * k} #{y - 50 * k} #{x + 420 * k} #{y - 70 * k}C#{x + 420 * k} #{y - 20 * k} #{x + 410 * k} #{y + 10 * k} #{x + 350 * k} #{y + 24 * k}C#{x + 270 * k} #{y + 90 * k} #{x + 20 * k} #{y + 96 * k} #{x} #{y}Z", "u-o")
    d.path("M#{x + 6 * k} #{y + 18 * k}C#{x + 70 * k} #{y + 34 * k} #{x + 150 * k} #{y + 40 * k} #{x + 210 * k} #{y + 60 * k}", "inner", :width => 2)
    d.circle(x + 56 * k, y - 14 * k, 6 * k, "bg")
    d.path("M#{x + 112 * k} #{y - 92 * k}q-4 -16 -18 -18M#{x + 112 * k} #{y - 92 * k}q4 -16 18 -18", "p-a", :width => 3)
    d.t(x + 200 * k, y - 4, ["Enterprise value: 2,000", "Value: 2,000"], "t", :mid)
    fx, fy, f = d.s(700, 280), d.s(120, 96), k * 0.95
    d.path("M#{fx} #{fy}C#{fx + 14 * f} #{fy - 24 * f} #{fx + 56 * f} #{fy - 24 * f} #{fx + 74 * f} #{fy - 2 * f}L#{fx + 92 * f} #{fy - 16 * f}V#{fy + 16 * f}L#{fx + 74 * f} #{fy + 2 * f}C#{fx + 56 * f} #{fy + 24 * f} #{fx + 14 * f} #{fy + 24 * f} #{fx} #{fy}Z", "u-a")
    d.circle(fx + 16 * f, fy - 4 * f, 3, "bg")
    d.t(fx + 40 * f, fy + 44, "Cash flow of a year: 100", "a-t", :mid) if d.big?
    d.t(d.w, fy + 40, "A year: 100", "a-t", :end) unless d.big?
    yy = y + 104 * k + d.s(16, 22)
    d.t(x + 200 * k, yy, ["It takes twenty of the small ones to fill the large one", "Twenty small ones fill the large one"], "m", d.s(:mid, :mid), :bold => false) if d.big?
    d.t(d.w / 2, yy, "Twenty small ones fill the large one", "m", :mid, :bold => false) unless d.big?
    yy + 8
  end

  # a curve: a low price is a high yield
  DRAWINGS["ratios/earnings-yield"] = lambda do |d|
    left, top, h = d.s(60, 34), 30, d.s(196, 172)
    w = d.w - left - d.s(180, 6)
    x = ->(v) { left + (v - 4) * w / 36.0 }
    y = ->(v) { top + h - v * h / 25.0 }
    pts = (0..72).map { |i| v = 4 + i * 0.5; [x.(v), y.(100.0 / v)] }
    d.path(d.poly(pts) + "L#{x.(40)} #{y.(0)}L#{x.(4)} #{y.(0)}Z", "f-m")
    d.path(d.poly(pts), "p-t", :width => 3)
    d.path("M#{left} #{y.(10)}H#{x.(10)}V#{y.(0)}", "p-m p-dash")
    d.circle(x.(10), y.(10), 8, "o-t")
    d.t(x.(10) + 16, y.(10) - 6, ["This share: a P/E of 10 yields 10%", "P/E of 10: 10%"], "o-t")
    d.circle(x.(5), y.(20), 5, "t")
    d.t(x.(5) + 14, y.(20) + 2, ["Cheap: a P/E of 5 yields 20%", "P/E of 5: 20%"], "m")
    d.circle(x.(33.3), y.(3), 5, "t")
    d.t(x.(33.3), y.(3) - 14, ["Expensive: a P/E of 33 yields 3%", "33: 3%"], "m", :mid)
    [5, 10, 20, 30, 40].each { |v| d.t(x.(v), top + h + 20, v.to_s, v == 10 ? "a-t" : "m", :mid, :bold => v == 10) }
    [10, 20].each { |v| d.t(left - 8, y.(v) + 5, "#{v}%", v == 10 ? "o-t" : "m", :end, :bold => v == 10) }
    d.t(0, 14, "Earnings yield", "t")
    d.t(d.s(d.w - 150, d.w), top + h + d.s(20, 40), "P/E", "t", d.s(:start, :end))
    d.line(left, top + h, left + w, top + h, "l")
    top + h + d.s(26, 46)
  end

  # a hand of ten cards, all of them played
  DRAWINGS["ratios/total-payout-ratio"] = lambda do |d|
    cx, cy, w, h = d.s(440, 170), d.s(330, 296), d.s(62, 46), d.s(94, 70)
    r = d.s(270, 226)
    10.times do |i|
      a = (i - 4.5) * d.s(9.4, 7.6)
      d.out << %(<g transform="rotate(#{a} #{cx} #{cy})">)
      d.rect(cx - w / 2, cy - r, w, h, "bg", 6)
      d.rect(cx - w / 2, cy - r, w, h, i < 4 ? "u-a" : "u-o", 6)
      d.rect(cx - w / 2 + 4, cy - r + 4, w - 8, h - 8, "inner f-none", 4)
      d.t(cx, cy - r + h * 0.4, "10", "t", :mid, :size => d.s(17, 13))
      d.out << "</g>"
    end
    b = cy - r + h + d.s(66, 52)
    d.t(d.s(150, 0), b + 26, ["Paid as dividends: 40", "Dividends: 40"], "a-t")
    d.t(d.s(730, 340), b + 26, ["Spent on buybacks: 60", "Buybacks: 60"], "o-t", :end)
    d.t(cx, b - d.s(20, 22), ["100 of net income,|all of it dealt out", "100 of income,|all dealt out"], "t", :mid)
    b + 34
  end

  # dolls inside dolls
  DRAWINGS["ratios/tangible-asset-value"] = lambda do |d|
    floor = d.s(262, 236)
    doll = lambda do |cx, h, cls, label, under, tc|
      w = h * 0.5
      d.path("M#{cx - w * 0.36} #{floor}C#{cx - w * 0.7} #{floor - h * 0.3} #{cx - w * 0.5} #{floor - h * 0.52} #{cx - w * 0.3} #{floor - h * 0.62}C#{cx - w * 0.42} #{floor - h * 1.02} #{cx + w * 0.42} #{floor - h * 1.02} #{cx + w * 0.3} #{floor - h * 0.62}C#{cx + w * 0.5} #{floor - h * 0.52} #{cx + w * 0.7} #{floor - h * 0.3} #{cx + w * 0.36} #{floor}Z", cls)
      d.circle(cx, floor - h * 0.75, w * 0.21, "bg")
      [-1, 1].each { |s| d.circle(cx + s * w * 0.08, floor - h * 0.76, [w * 0.025, 1.2].max, "t") }
      d.path("M#{cx - w * 0.06} #{floor - h * 0.7}q#{w * 0.06} #{w * 0.06} #{w * 0.12} 0", "p-t", :width => 1.4)
      d.t(cx, floor - h * 0.24, label, "t", :mid, :size => [h / 11.0, 13].max.clamp(13, 22))
      d.t(cx, floor + 22, under, tc, :mid)
    end
    k = d.s(1.0, 0.86)
    doll.(d.s(190, 64), 226 * k, "u-a", "300", ["Total assets", "Assets"], "a-t")
    doll.(d.s(470, 186), 158 * k, "f-a f-more", "100", ["Without 200 of liabilities", "Less debts"], "m")
    doll.(d.s(720, 288), 138 * k, "u-o", "80", ["Without 20 of goodwill", "Tangible"], "o-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 30
  end

  # a closing sale
  DRAWINGS["ratios/net-current-asset-value"] = lambda do |d|
    floor, x, w, h = d.s(252, 228), d.s(90, 0), d.s(330, 176), d.s(170, 146)
    d.rect(x, floor - h, w, h, "f-a f-more", 3)
    n = 8
    n.times { |i| a = x + i * w / n; d.path("M#{a} #{floor - h}H#{a + w / n}V#{floor - h + 26}A#{w / n / 2} 9 0 0 1 #{a} #{floor - h + 26}Z", i.even? ? "u-a" : "f-m f-more") }
    d.rect(x + w * 0.08, floor - h * 0.66, w * 0.56, h * 0.44, "bg", 2)
    d.out << %(<g transform="rotate(-6 #{x + w * 0.36} #{floor - h * 0.44})">)
    d.rect(x + w * 0.11, floor - h * 0.56, w * 0.5, h * 0.24, "u-a", 2)
    d.t(x + w * 0.36, floor - h * 0.4, "ALL SOLD", "t", :mid, :size => d.s(20, 13))
    d.out << "</g>"
    d.rect(x + w * 0.72, floor - h * 0.62, w * 0.2, h * 0.62, "bg", 2)
    d.t(x, floor - h - 12, ["Cash, receivables and stock bring in 100", "Sold for 100"], "a-t")
    px = x + w + d.s(44, 20)
    3.times { |i| cx = px + d.s(20, 10) + i * d.s(62, 34); d.person(cx, floor, d.s(82, 62), "u-o"); d.t(cx, floor - d.s(96, 74), "20", "o-t", :mid) }
    d.t(px, floor - d.s(122, 98), ["Everyone who is owed: 60", "Owed: 60"], "o-t")
    ox = d.s(d.w - 120, d.w - 28)
    d.person(ox, floor, d.s(82, 62), "t")
    d.t(ox, floor - d.s(96, 74), "40", "t", :mid) unless d.big?
    d.t(ox, floor - 110, "Left for the|owners: 40", "t", :mid) if d.big?
    d.line(0, floor, d.w, floor, "l")
    d.t(d.w, floor + 20, "The owners", "m", :end, :bold => false) unless d.big?
    floor + d.s(6, 26)
  end

  # a ladder up to the price
  DRAWINGS["ratios/ev-to-ebit"] = lambda do |d|
    floor, top = d.s(270, 250), 26
    wx = d.s(520, 214)
    d.rect(wx, top, d.s(250, 126), floor - top, "u-o", 2)
    12.times { |i| y = top + 18 + (i / 3) * (floor - top) / 4.2; d.rect(wx + d.s(30, 16) + (i % 3) * d.s(74, 36), y, d.s(40, 22), d.s(30, 28), "bg", 1) unless i / 3 == 2 }
    d.t(wx + d.s(125, 63), top + 18 + 2 * (floor - top) / 4.2 + 20, ["Enterprise value: 500", "Value: 500"], "t", :mid)
    bx, tx = wx - d.s(150, 92), wx - 4
    gap = d.s(40, 28)
    n = 10
    [0, gap].each { |g| d.path("M#{bx - gap + g} #{floor}L#{tx - gap + g} #{top - 6}", "p-a", :width => 5) }
    n.times do |i|
      k = (i + 1) / 10.0
      x, y = bx + (tx - bx) * k, floor - (floor - top) * k
      d.path("M#{x - gap} #{y}H#{x}", "p-a", :width => 4)
      d.t(x - gap - 10, y + 5, d.s("Year #{i + 1}", (i + 1).to_s), "a-t", :end) if i.odd? || i.zero?
    end
    d.t(0, 18, ["Every rung is one year of EBIT: 50", "A rung: one year|of EBIT, 50"], "a-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # a train of twenty wagons
  DRAWINGS["ratios/ev-to-free-cash-flow-ratio"] = lambda do |d|
    rows = d.s(1, 3)
    per = d.s(20, 8)
    s = d.s(36, 32)
    wagon = lambda do |x, y, first|
      d.rect(x, y - 26, s - 5, 24, first ? "u-a" : "u-o", 3)
      d.line(x + s - 5, y - 6, x + s, y - 6, "s-m")
      [0.24, 0.62].each { |a| d.circle(x + s * a, y + 2, 4, "u-m") }
      d.t(x + (s - 5) / 2, y - 9, "40", "t", :mid, :size => 11)
    end
    loco = lambda do |x, y|
      d.rect(x, y - 24, 46, 22, "u-m", 4)
      d.rect(x, y - 44, 20, 24, "u-m", 3)
      d.rect(x + 5, y - 39, 10, 10, "bg", 1)
      d.rect(x + 32, y - 38, 8, 15, "u-m", 1)
      [10, 26, 40].each { |a| d.circle(x + a, y + 2, 6, "u-m") }
      d.big? && [[44, 48, 6], [56, 58, 9], [72, 66, 12]].each { |a, b, r| d.circle(x + a, y - b, r, "f-m f-more") }
    end
    top = 104
    20.times { |i| r, c = i / per, i % per; wagon.(d.s(82, 2) + c * s, top + r * 48, i.zero?) } if d.big?
    unless d.big?
      20.times { |i| r, c = i / 8, i % 8; wagon.(4 + c * 41, top + r * 48, i.zero?) }
      3.times { |r| d.line(0, top + 7 + r * 48, d.w, top + 7 + r * 48, "s-m thin") }
      loco.(4 + 4 * 41, top + 2 * 48)
    end
    if d.big?
      loco.(82 + 20 * s, top)
      d.line(60, top + 8, d.w, top + 8, "l")
    end
    b = top + (rows - 1) * 48
    d.t(d.s(82, 4), 56, ["One wagon is a year of free cash flow: 40", "A wagon: one year, 40"], "a-t")
    d.t(d.s(82, 4), b + 34, ["Twenty wagons to carry the enterprise value of 800", "Twenty wagons: value of 800"], "o-t")
    b + 42
  end

  # a sunflower with a few seeds picked out
  DRAWINGS["ratios/buyback-yield"] = lambda do |d|
    r = d.s(112, 94)
    cx, cy = d.s(330, 104), r + 14
    out = [38, 61, 83]
    100.times do |i|
      q, a = r * Math.sqrt((i + 0.5) / 100.0), i * 2.399963
      x, y = cx + q * Math.cos(a), cy + q * Math.sin(a)
      out.include?(i) ? d.circle(x, y, d.s(8.6, 7), "d f-none") : d.circle(x, y, d.s(8.6, 7), "u-a")
    end
    lx = cx + r + d.s(60, 30)
    3.times { |k| d.circle(lx + 8 + k * d.s(24, 20), cy + d.s(6, 10), d.s(8.6, 7), "o-t") }
    d.arrow(cx + r * 0.9, cy + d.s(6, 10), lx - 6, cy + d.s(6, 10), "o")
    d.t(lx + d.s(82, 0), cy + d.s(11, 34), ["Bought back in a year: 30", "Bought|back: 30"], "o-t")
    d.t(d.s(lx, lx - 22), cy - d.s(44, 60), ["Market capitalization: 1,000. Every seed is 10", "Market cap:|1,000"], "a-t")
    d.t(lx, cy + d.s(56, 78), ["The owners of the other 97 seeds|now share the whole company", ""], "m", :start, :bold => false) if d.big?
    2 * r + 28
  end

  # a fountain with two jets
  DRAWINGS["ratios/shareholder-yield"] = lambda do |d|
    cx, y, w = d.s(430, 170), d.s(196, 180), d.s(230, 150)
    d.path("M#{cx - w} #{y}H#{cx + w}C#{cx + w * 0.8} #{y + 64} #{cx - w * 0.8} #{y + 64} #{cx - w} #{y}Z", "u-m")
    d.rect(cx - 26, y + 46, 52, 26, "u-m", 3)
    d.rect(cx - w + 6, y - 5, 2 * w - 12, 9, "u-a", 4)
    d.t(cx, y + 28, ["Market capitalization: 1,000", "Market cap: 1,000"], "t", :mid)
    [[-0.4, 20, "a", ["Dividends: 20", "Dividends|20"], :end], [0.36, 30, "o", ["Buybacks: 30", "Buybacks|30"], :start]].each do |a, v, c, label, at|
      x, h = cx + a * w, v * d.s(4.6, 3.8)
      7.times do |i|
        k = (i - 3) * d.s(15, 9)
        d.path("M#{x} #{y - 4}C#{x + k * 0.3} #{y - h * 1.2} #{x + k * 1.2} #{y - h * 1.24} #{x + k * 1.7} #{y - h * (0.12 + 0.05 * (3 - (i - 3).abs))}", "p-#{c}", :width => d.s(4, 3))
      end
      d.t(x + (at == :end ? -1 : 1) * d.s(66, 46), y - h * 0.86, label, "#{c}-t", at)
    end
    d.t(d.s(d.w, 0), 18, ["Together 50, or 5% of the basin in a year", "Together 50, or 5%"], "t", d.s(:end, :start))
    y + 76
  end

  # a cookie with a bite out of it
  DRAWINGS["ratios/sbc-adjusted-free-cash-flow"] = lambda do |d|
    r = d.s(112, 98)
    cx, cy = d.s(350, 108), r + 12
    d.circle(cx, cy, r, "u-a")
    [[-0.5, -0.4], [-0.1, -0.62], [-0.62, 0.2], [-0.2, 0.62], [0.3, 0.66], [-0.32, -0.02], [0.02, 0.36]].each { |a, b| d.circle(cx + a * r, cy + b * r, r * 0.08, "inner") }
    b = r * 0.62
    bx, by = cx + r * 0.72, cy - r * 0.42
    d.out << %(<clipPath id="bite-#{d.s("w", "n")}"><circle cx="#{cx}" cy="#{cy}" r="#{r}"/></clipPath><g clip-path="url(#bite-#{d.s("w", "n")})">)
    pts = (0..48).map { |i| a = i * Math::PI / 24; k = b * (1 + 0.05 * Math.sin(a * 9)); [bx + k * Math.cos(a), by + k * Math.sin(a)] }
    d.shape(pts, "bg")
    d.shape(pts, "f-o")
    d.out << "</g>"
    d.circle(cx, cy, r, "g")
    d.t(bx - r * 0.08, by + 6, "120", "o-t", :mid, :size => d.s(20, 16))
    d.t(cx - r * 0.1, cy + r * 0.24, "380", "t", :mid, :size => d.s(30, 24))
    lx = cx + r + d.s(28, 14)
    d.t(lx, by + 4, ["Paid to staff in shares", "To staff,|in shares"], "o-t")
    d.t(lx, cy + r * 0.34, ["Left when that counts as a cost", "Left"], "a-t")
    d.t(lx, cy + r * 0.72, ["The whole cookie: 500 of free cash flow", "Whole: 500"], "m", :start, :bold => false)
    2 * r + 24
  end

  # a hot-air balloon and its basket
  DRAWINGS["ratios/price-to-sales-ratio-ps"] = lambda do |d|
    r = d.s(98, 86)
    cx, cy = d.s(400, 112), r + 8
    d.path("M#{cx - r} #{cy}A#{r} #{r} 0 0 1 #{cx + r} #{cy}C#{cx + r} #{cy + r * 0.62} #{cx + r * 0.4} #{cy + r * 0.86} #{cx + r * 0.26} #{cy + r * 1.24}H#{cx - r * 0.26}C#{cx - r * 0.4} #{cy + r * 0.86} #{cx - r} #{cy + r * 0.62} #{cx - r} #{cy}Z", "u-o")
    [-0.55, 0.55].each { |a| d.path("M#{cx} #{cy - r}C#{cx + a * r * 1.35} #{cy - r * 0.7} #{cx + a * r * 1.35} #{cy + r * 0.5} #{cx + a * r * 0.3} #{cy + r * 1.24}", "inner", :width => 1.5) }
    d.t(cx, cy - 2, "400", "t", :mid, :size => d.s(34, 28))
    y = cy + r * 1.24
    b = d.s(34, 30)
    [-1, 1].each { |s| d.line(cx + s * r * 0.24, y, cx + s * b * 0.8, y + 22, "s-m") }
    d.rect(cx - b, y + 22, 2 * b, d.s(38, 34), "u-a", 5)
    d.t(cx, y + 22 + d.s(25, 23), "100", "t", :mid)
    d.t(cx + r + d.s(30, 16), cy, ["What investors pay for all the shares", "All shares:|400"], "o-t")
    d.t(cx + d.s(b + 30, b + 16), y + 22 + d.s(25, 23), ["Revenue of a year", "Revenue"], "a-t")
    d.t(cx + r + d.s(30, 16), cy + d.s(24, 44), ["Four times the basket: hope for growth and profit", "Four times|the basket"], "m", :start, :bold => false)
    y + d.s(68, 64)
  end

  # a piggy bank that keeps what is not paid out
  DRAWINGS["ratios/free-cash-flow-payout-ratio"] = lambda do |d|
    k = d.s(1.0, 0.8)
    cx, cy = d.s(330, 104), d.s(136, 124)
    d.out << %(<ellipse cx="#{cx}" cy="#{cy}" rx="#{110 * k}" ry="#{74 * k}" class="u-a"/>)
    [[-64, 0], [44, 0]].each { |a, _| d.rect(cx + a * k, cy + 56 * k, 24 * k, 38 * k, "u-a", 5) }
    d.shape([[cx + 62 * k, cy - 54 * k], [cx + 96 * k, cy - 82 * k], [cx + 94 * k, cy - 38 * k]], "u-a")
    d.rect(cx + 98 * k, cy - 18 * k, 24 * k, 38 * k, "u-a", 7)
    [-6, 8].each { |a| d.circle(cx + 110 * k, cy + a * k, 3, "bg") }
    d.circle(cx + 74 * k, cy - 22 * k, 5 * k, "bg")
    d.path("M#{cx - 108 * k} #{cy - 8 * k}q-26 -6 -18 -24q12 -8 12 8", "p-a", :width => 4)
    d.rect(cx - 26 * k, cy - 76 * k, 44 * k, 7, "bg", 3)
    4.times { |i| d.circle(cx + (-54 + i * 32) * k, cy + 18 * k, 13 * k, "bg"); d.t(cx + (-54 + i * 32) * k, cy + 18 * k + 4, "10", "a-t", :mid, :size => d.s(13, 10)) }
    6.times { |i| x, y = d.s(540, 238) + (i % 3) * d.s(52, 36), cy - d.s(28, 22) + (i / 3) * d.s(54, 38); d.circle(x, y, d.s(22, 15), "u-o"); d.t(x, y + 5, "10", "t", :mid, :size => d.s(14, 11)) }
    d.t(d.s(520, 222), cy - d.s(66, 50), ["Paid out as dividends: 60", "Paid out: 60"], "o-t")
    d.t(cx, cy + d.s(118, 100), ["Stays in the company: 40", "Stays: 40"], "a-t", :mid)
    d.t(0, 16, ["100 of free cash flow", "100 of free cash flow"], "t")
    cy + d.s(126, 108)
  end

  # a small thing with a long shadow
  DRAWINGS["ratios/ev-to-invested-capital"] = lambda do |d|
    floor, u = d.s(190, 172), d.s(1.7, 0.72)
    lx, ly = d.s(110, 26), 32
    bx = d.s(240, 78)
    h = 100 * d.s(0.86, 0.7)
    tip = bx + 300 * u + d.s(30, 20)
    d.shape([[lx, ly], [tip, floor], [bx, floor]], "f-m")
    d.rect(bx, floor - h, d.s(40, 24), h, "u-a", 3)
    sx = bx + d.s(40, 24)
    d.shape([[sx, floor], [sx + 300 * u, floor], [sx + 300 * u - 26, floor + d.s(34, 28)], [sx - 8, floor + d.s(34, 28)]], "u-o")
    d.circle(lx, ly, d.s(16, 11), "t")
    8.times { |i| a = i * Math::PI / 4; q = d.s(22, 16); d.line(lx + q * Math.cos(a), ly + q * Math.sin(a), lx + q * 1.4 * Math.cos(a), ly + q * 1.4 * Math.sin(a), "s-t") }
    d.t(sx + d.s(16, 10), floor - h + 10, ["Invested capital: 100 high", "Capital: 100"], "a-t")
    d.t(sx + 150 * u, floor + d.s(23, 19), ["Enterprise value: a shadow of 300", "Value: 300"], "t", :mid)
    d.t(d.s(20, 0), floor + d.s(23, 48), ["The market is the lamp", "The market is the lamp"], "m", :start, :bold => false)
    d.line(0, floor, bx, floor, "l")
    floor + d.s(42, 56)
  end

  # a large parcel with a small thing in it
  DRAWINGS["ratios/price-to-tangible-book"] = lambda do |d|
    s = d.s(228, 200)
    x, y = d.s(290, 6), 12
    d.rect(x, y, s, s, "f-o", 6)
    d.rect(x + 5, y + 5, s - 10, s - 10, "s-o f-none", 4)
    t = s / Math.sqrt(3)
    ix, iy = x + (s - t) / 2, y + (s - t) / 2
    n = d.s(10, 9)
    n.times { |a| n.times { |b| px, py = x + (a + 0.5) * s / n, y + (b + 0.5) * s / n; next if px > ix - 9 && px < ix + t + 9 && py > iy - 9 && py < iy + t + 9; d.circle(px, py, s / n * 0.36, "f-o f-more") } }
    d.rect(ix, iy, t, t, "u-a", 5)
    d.t(x + s / 2, y + s / 2 - d.s(16, 2), ["Tangible|book value", "Tangible"], "t", :mid)
    d.t(x + s / 2, y + s / 2 + d.s(36, 26), "100", "t", :mid, :size => d.s(24, 20))
    lx = x + s + d.s(24, 12)
    d.t(lx, y + 30, ["Market capitalization: a parcel of 300", "Parcel:|300"], "o-t")
    d.t(lx, y + s * 0.5, ["You can only hold a third of it", "A third|you can|hold"], "a-t")
    d.t(lx, y + s - 24, ["The rest is trust in what it will earn", "The rest|is trust"], "m", :start, :bold => false)
    y + s + 10
  end

  # more people leave through the door than come in
  DRAWINGS["ratios/net-equity-financing"] = lambda do |d|
    floor, cx = d.s(200, 176), d.s(330, 118)
    dh = d.s(156, 128)
    d.rect(cx - d.s(48, 32), floor - dh, d.s(96, 64), dh, "f-m f-more", 3)
    d.rect(cx - d.s(38, 25), floor - dh + 10, d.s(76, 50), dh - 10, "bg", 1)
    d.shape([[cx - d.s(38, 25), floor - dh + 10], [cx - d.s(4, 3), floor - dh + 26], [cx - d.s(4, 3), floor + 12], [cx - d.s(38, 25), floor]], "u-m")
    2.times { |i| d.pile(cx - d.s(120, 54) - i * d.s(64, 30), floor, 1, d.s(46, 24), "u-a", :thick => d.s(22, 16)) }
    8.times { |i| d.pile(cx + d.s(120, 58) + (i % 4) * d.s(78, 42), floor - (i / 4) * d.s(28, 20), 1, d.s(56, 32), "u-o", :thick => d.s(22, 16)) }
    ay = floor - d.s(76, 58)
    d.arrow(cx - d.s(220, 100), ay, cx - d.s(64, 42), ay, "a")
    d.arrow(cx + d.s(64, 42), ay, cx + d.s(420, 206), ay, "o")
    d.t(cx - d.s(140, 72), ay - 14, ["Raised: 20", "In: 20"], "a-t", :mid)
    d.t(cx + d.s(240, 126), ay - 14, ["Buybacks and dividends: 80", "Paid out: 80"], "o-t", :mid)
    d.t(cx, floor + 34, ["The company", "The company"], "m", :mid, :bold => false)
    d.t(d.w, floor + 34, ["60 less than before", "60 less"], "t", :end)
    d.line(0, floor, d.w, floor, "l")
    floor + 42
  end

  # a climb and most of the way down again
  DRAWINGS["ratios/net-debt-financing"] = lambda do |d|
    top, base = 40, d.s(216, 194)
    u = (base - top) / 50.0
    x = ->(v) { v * d.w }
    pts = [[x.(0.06), base], [x.(0.44), top], [x.(0.76), base - 10 * u], [x.(0.98), base - 10 * u]]
    d.shape(pts + [[x.(0.98), base]], "f-m")
    d.shape([[x.(0.76), base - 10 * u], [x.(0.98), base - 10 * u], [x.(0.98), base], [x.(0.76), base]], "u-o")
    d.path(d.poly(pts[0..1]), "p-a", :width => 5)
    d.path(d.poly(pts[1..2]), "p-t", :width => 5)
    11.times { |i| k = i / 10.0; d.line(x.(0.06 + 0.38 * k), base - 50 * u * k, x.(0.06 + 0.38 * k), base - 50 * u * k + d.s(12, 9), "s-a") }
    d.circle(x.(0.44), top, 6, "t")
    d.t(x.(0.24) - d.s(20, 14), base - 25 * u - d.s(18, 16), ["Borrowed: 50", "Borrowed|50"], "a-t", :end)
    d.t(x.(0.61) + d.s(16, 12), base - 32 * u, ["Repaid: 40", "Repaid|40"], "t")
    d.t(x.(0.87), base - 5 * u + 5, ["More debt: 10", "+10"], "t", :mid)
    d.t(x.(0.06), base + 20, ["Start of the year", "Start"], "m", :start, :bold => false)
    d.t(x.(0.98), base + 20, ["End of the year", "End"], "m", :end, :bold => false)
    d.line(0, base, d.w, base, "l")
    base + 28
  end

  # what lies above the assets, measured in cash
  DRAWINGS["ratios/cash-productivity"] = lambda do |d|
    x, w, top, u = d.s(220, 4), d.s(260, 176), 34, d.s(0.37, 0.32)
    sea = top + 200 * u
    s = w / 4.0
    4.times { |i| d.path("M#{x + i * s + 2} #{sea - 3}V#{top + 16}Q#{x + i * s + 2} #{top} #{x + i * s + 16} #{top}H#{x + (i + 1) * s - 16}Q#{x + (i + 1) * s - 2} #{top} #{x + (i + 1) * s - 2} #{top + 16}V#{sea - 3}Z", "u-o"); d.t(x + (i + 0.5) * s, (top + sea) / 2 + 6, "50", "t", :mid) }
    d.rect(x, sea, w, 400 * u, "u-a", 3)
    d.t(x + w / 2, sea + 200 * u + 5, ["Total assets: 400", "Assets: 400"], "t", :mid)
    lx = x + w + d.s(34, 14)
    d.pile(lx + d.s(22, 18), sea + 400 * u, 3, d.s(44, 36), "u-o", :thick => d.s(10, 9))
    d.t(lx + d.s(56, 44), sea + 400 * u - 10, ["Cash: 50", "Cash: 50"], "o-t")
    d.t(lx, top + d.s(24, 18), ["Above the assets: 200, or four times the cash", "Above the|assets: 200,|four times|the cash"], "o-t")
    d.t(lx, sea + d.s(40, 34), ["The market pays 600 in all: 500 for the|shares and 100 for the long-term debt", "Market: 600,|shares 500,|debt 100"], "m", :start, :bold => false)
    d.line(x - d.s(30, 0), sea + 400 * u, d.w, sea + 400 * u, "l")
    sea + 400 * u + 6
  end

  # book on the left, market on the right
  DRAWINGS["ratios/enterprise-book-to-price"] = lambda do |d|
    cx, u = d.s(330, 118), d.s(1.05, 0.5)
    h, gap = d.s(62, 52), 8
    rows = [[["Shares", "Shares"], 100, 400, "u-a", "u-o"], [["Net debt", "Net debt"], 100, 100, "f-a f-more", "f-o f-more"]]
    rows.each_with_index do |(name, l, r, a, b), i|
      y = 40 + i * (h + gap + 20)
      d.t(cx, y - 7, name, "m", :mid)
      d.rect(cx - 3 - l * u, y, l * u, h, a, 3)
      d.rect(cx + 3, y, r * u, h, b, 3)
      d.t(cx - 3 - l * u / 2, y + h / 2 + 6, l.to_s, "t", :mid, :size => d.s(18, 14))
      d.t(cx + 3 + r * u / 2, y + h / 2 + 6, r.to_s, "t", :mid, :size => d.s(18, 14))
    end
    b = 40 + 2 * h + gap + 20
    d.line(cx, 40, cx, b + 6, "s-m")
    d.t(cx - 10, b + 24, ["In the books: 200", "Books: 200"], "a-t", :end)
    d.t(cx + 10, b + 24, ["On the market: 500", "Market: 500"], "o-t")
    b + 32
  end

  # falling blocks
  DRAWINGS["ratios/net-debt-to-price"] = lambda do |d|
    s, cols, rows = d.s(24, 21), 8, 10
    x, y = d.s(330, 4), 10
    d.rect(x - 4, y - 4, cols * s + 8, rows * s + 8, "s-m f-none", 3)
    (cols * rows).times { |i| d.rect(x + (i % cols) * s + 1, y + (i / cols) * s + 1, s - 2, s - 2, "f-a", 2) }
    pieces = [[[0, 9], [1, 9], [2, 9], [1, 8]], [[3, 9], [4, 9], [3, 8], [4, 8]], [[5, 9], [6, 9], [7, 9], [7, 8]], [[0, 8], [0, 7], [0, 6], [1, 7]], [[5, 8], [6, 8], [5, 7], [6, 7]]]
    pieces.each_with_index { |p, i| p.each { |c, r| d.rect(x + c * s + 1, y + r * s + 1, s - 2, s - 2, "bg", 2); d.rect(x + c * s + 1, y + r * s + 1, s - 2, s - 2, i.odd? ? "f-o f-more" : "u-o", 2) } }
    lx = x + cols * s + d.s(28, 18)
    d.t(lx, y + 40, ["The board: a market capitalization of 200", "The board:|market cap|of 200"], "a-t")
    d.t(lx, y + rows * s - d.s(26, 46), ["Filled: net debt of 50, a quarter of the board", "Filled: net|debt of 50, a|quarter"], "o-t")
    y + rows * s + 8
  end

  # a chest of assets with a price tag on it
  DRAWINGS["ratios/assets-to-market"] = lambda do |d|
    x, w, floor = d.s(230, 4), d.s(320, 220), d.s(262, 236)
    h, lid = d.s(120, 104), d.s(74, 64)
    6.times { |i| cx = x + w * (0.13 + i * 0.148); d.circle(cx, floor - h - d.s(12, 10) - (i % 2) * 12, d.s(24, 17), "u-o") }
    d.path("M#{x + 8} #{floor - h - d.s(40, 34)}C#{x + 10} #{floor - h - lid - 46} #{x + w - 10} #{floor - h - lid - 46} #{x + w - 8} #{floor - h - d.s(40, 34)}Z", "f-o f-more")
    d.rect(x, floor - h, w, h, "bg", 4)
    d.rect(x, floor - h, w, h, "u-o", 4)
    [0.12, 0.84].each { |a| d.rect(x + w * a, floor - h, w * 0.045, h, "bg", 0) }
    d.t(x + w / 2, floor - h / 2 + 6, ["Total assets: 300", "Assets: 300"], "t", :mid)
    tx, ty = x + w + d.s(40, 26), floor - h * d.s(0.94, 1.1)
    d.path("M#{x + w * 0.98} #{ty + 4}Q#{x + w + 14} #{ty - 14} #{tx + 14} #{ty + 32}", "p-m", :width => 2)
    tw = d.s(120, 86)
    d.shape([[tx, ty + 34], [tx + 22, ty + 12], [tx + tw, ty + 12], [tx + tw, ty + 58], [tx + 22, ty + 58]], "u-a")
    d.circle(tx + 16, ty + 35, 4, "bg")
    d.t(tx + tw / 2 + 12, ty + 42, "100", "t", :mid, :size => d.s(22, 17))
    d.t(tx, ty + 84, ["What the market asks|for all the shares", "Price of|all shares"], "a-t")
    d.line(d.s(180, 0), floor, d.w, floor, "l")
    floor + 6
  end

  # three rows of twelve
  DRAWINGS["ratios/dividend-adjusted-peg-ratio-pegy"] = lambda do |d|
    s = d.s(52, 26)
    x, y = d.s(110, 4), 48
    36.times do |i|
      c, r = i % 12, i / 12
      cx, cy = x + (c + 0.5) * s, y + (r + 0.5) * (s + d.s(2, 8))
      if c < 10
        d.path("M#{cx - s * 0.36} #{cy + s * 0.3}L#{cx} #{cy - s * 0.38}L#{cx + s * 0.36} #{cy + s * 0.3}Z", "u-a")
      else
        d.circle(cx, cy, s * 0.34, "u-o")
      end
    end
    b = y + 3 * (s + d.s(2, 8))
    d.t(x, 18, ["A P/E of 36: thirty-six points to be paid for", "A P/E of 36"], "t")
    d.t(x, 38, ["Growth: 10 a row", "Growth: 10"], "a-t")
    d.t(x + 12 * s, 38, ["Dividend: 2", "Dividend: 2"], "o-t", :end)
    3.times { |r| d.t(x + 12 * s + 14, y + (r + 0.5) * (s + 2) + 5, "Row #{r + 1}", "m", :start, :bold => false) } if d.big?
    d.t(x, b + 20, ["Three rows of growth and dividend together pay for it", "Three rows of 12 pay for it"], "m", :start, :bold => false)
    b + 28
  end

  # a crate with ten bottles
  DRAWINGS["ratios/operating-cash-flow-per-share"] = lambda do |d|
    x, slot, floor = d.s(130, 4), d.s(56, 32.5), d.s(228, 202)
    bh, bw = d.s(150, 122), d.s(34, 21)
    10.times do |i|
      cx = x + (i + 0.5) * slot + 3
      sh = floor - 12 - bh * 0.62
      d.path("M#{cx - bw / 2} #{floor - 12}V#{sh}C#{cx - bw / 2} #{sh - bh * 0.14} #{cx - bw * 0.2} #{sh - bh * 0.12} #{cx - bw * 0.2} #{sh - bh * 0.24}V#{floor - 12 - bh}H#{cx + bw * 0.2}V#{sh - bh * 0.24}C#{cx + bw * 0.2} #{sh - bh * 0.12} #{cx + bw / 2} #{sh - bh * 0.14} #{cx + bw / 2} #{sh}V#{floor - 12}Z", i == 3 ? "u-o" : "u-a")
      d.t(cx, sh + bh * 0.16, "3", "t", :mid, :size => d.s(16, 12))
    end
    w = 10 * slot + 6
    d.rect(x, floor - d.s(64, 54), w, d.s(18, 15), "u-m", 2)
    d.rect(x, floor - d.s(34, 29), w, d.s(18, 15), "u-m", 2)
    [0, w - 10].each { |a| d.rect(x + a, floor - d.s(80, 66), 10, d.s(80, 66), "u-m", 2) }
    d.t(x, 18, ["30 of operating cash flow, poured into a bottle for every share", "30 of cash in ten bottles"], "a-t")
    d.t(d.s(x + w + 22, x), d.s(floor - 90, floor + 24), ["One share: 3", "One share: 3"], "o-t")
    d.line(x - 10 > 0 ? x - 10 : 0, floor, x + w + 4, floor, "l")
    floor + d.s(8, 32)
  end

  # ten pairs of cherries
  DRAWINGS["ratios/free-cash-flow-per-share"] = lambda do |d|
    per = d.s(10, 5)
    slot, row = d.w / per.to_f, d.s(120, 88)
    10.times do |i|
      cx, y = (i % per + 0.5) * slot, 34 + (i / per) * row
      r = d.s(17, 13)
      one = i.zero?
      d.path("M#{cx - r} #{y + d.s(66, 52)}Q#{cx - r * 0.4} #{y + 18} #{cx + 4} #{y}Q#{cx + r * 1.2} #{y + 24} #{cx + r * 1.1} #{y + d.s(72, 56)}", "p-m", :width => 2)
      d.path("M#{cx + 4} #{y}q16 -12 26 4q-14 10 -26 -4Z", "f-m f-more")
      [[-r, d.s(66, 52)], [r * 1.1, d.s(72, 56)]].each { |a, b| d.circle(cx + a, y + b, r, one ? "u-o" : "u-a"); d.t(cx + a, y + b + 5, "1", "t", :mid, :size => d.s(14, 11)) }
    end
    b = 34 + (10 / per - 1) * row + d.s(96, 74)
    d.t(0, 18, ["Free cash flow: 20, for 10 shares", "Free cash flow: 20, for 10 shares"], "a-t")
    d.t(0, b + 22, ["2 for each share", "2 for each share"], "o-t")
    b + 30
  end

  # an open safe
  DRAWINGS["ratios/cash-per-share"] = lambda do |d|
    x, y, w, h = d.s(280, 4), 12, d.s(230, 196), d.s(210, 184)
    d.rect(x, y, w, h, "u-m", 10)
    d.rect(x + 16, y + 16, w - 32, h - 32, "bg", 4)
    [30, w - 60].each { |a| d.rect(x + a, y + h, 30, 10, "u-m", 2) }
    cy = y + h - d.s(56, 50)
    r = d.s(40, 32)
    d.circle(x + w * 0.35, cy, r, "u-a")
    d.circle(x + w * 0.35, cy, r * 0.82, "inner")
    d.t(x + w * 0.35, cy + 7, "1", "t", :mid, :size => d.s(26, 20))
    d.slice(x + w * 0.66, cy + r, r, 0.75, 1.25, "u-a")
    d.t(x + w * 0.66, cy + r - 8, "0.5", "t", :mid, :size => d.s(16, 13))
    d.rect(x + 16, cy + r, w - 32, 4, "u-m", 0)
    d.t(x + w / 2, y + d.s(52, 48), "One share: 1.5", "o-t", :mid)
    dx = x + w + 4
    d.shape([[dx, y], [dx + d.s(74, 48), y + 18], [dx + d.s(74, 48), y + h + 14], [dx, y + h]], "f-m f-more")
    kx, ky = dx + d.s(38, 24), y + h / 2 + 8
    d.circle(kx, ky, d.s(17, 12), "u-m")
    4.times { |i| a = i * Math::PI / 4; q = d.s(24, 17); d.line(kx - q * Math.cos(a), ky - q * Math.sin(a), kx + q * Math.cos(a), ky + q * Math.sin(a), "s-m") }
    lx = dx + d.s(100, 60)
    d.t(lx, y + d.s(80, 74), ["All ten safes: 15 of cash|and short-term investments", "Ten safes:|15 of cash"], "a-t")
    y + h + 20
  end

  # a honeycomb with a cell for every share
  DRAWINGS["ratios/tangible-book-value-per-share"] = lambda do |d|
    r = d.s(42, 31)
    dx, dy = r * Math.sqrt(3), r * 1.5
    x0, y0 = d.s(250, 30), r + 26
    cells = (0..3).map { |i| [i + 0.5, 0] } + (0..2).map { |i| [i + 1, 1] } + (0..2).map { |i| [i + 0.5, 2] }
    cells.each_with_index do |(c, rr), i|
      cx, cy = x0 + c * dx - dx / 2, y0 + rr * dy
      pts = (0...6).map { |k| a = Math::PI / 6 + k * Math::PI / 3; [cx + (r - 2.5) * Math.cos(a), cy + (r - 2.5) * Math.sin(a)] }
      d.shape(pts, i == 5 ? "u-o" : "u-a")
      d.t(cx, cy + 7, "5", "t", :mid, :size => d.s(22, 18))
    end
    lx = x0 + 3.6 * dx + d.s(30, 6)
    d.t(lx, y0 - d.s(6, 2), ["Tangible book value: 50, in ten cells", "Ten cells:|50"], "a-t")
    d.t(lx, y0 + dy + 6, ["One share, one cell: 5", "One|share: 5"], "o-t")
    d.t(lx, y0 + 2 * dy + d.s(6, 16), ["Goodwill and other intangibles are not in the comb", "Goodwill|is not in it"], "m", :start, :bold => false)
    y0 + 2 * dy + r + 8
  end

  # a snowball that rolls down and grows
  DRAWINGS["ratios/retention-ratio"] = lambda do |d|
    y = ->(x) { d.s(70, 78) + (x / d.w)**1.25 * d.s(150, 124) }
    pts = (0..30).map { |i| x = i * d.w / 30.0; [x, y.(x)] }
    base = y.(d.w) + 14
    d.shape(pts + [[d.w, base], [0, base]], "f-m f-more")
    [[0.1, 13], [0.27, 19], [0.47, 27], [0.7, 37], [0.9, 49]].each_with_index do |(k, r), i|
      r *= d.s(1.0, 0.68)
      x = k * d.w - (i == 4 ? d.s(0, 6) : 0)
      cy = y.(x) - r * 0.98
      d.circle(x, cy, r, "bg")
      d.circle(x, cy, r, "u-a")
      d.path("M#{x - r * 0.5} #{cy}A#{r * 0.5} #{r * 0.5} 0 1 1 #{x} #{cy + r * 0.5}", "inner", :width => 1.5)
      d.path("M#{x - r * 1.5} #{cy - r * 0.6}q#{-r * 0.5} #{-r * 0.3} #{-r * 0.9} #{-r * 0.3}", "p-m", :width => 1.5) if i.positive?
    end
    d.t(0, 18, ["Every year 60 of the 100 earned sticks to the ball", "Each year 60 of 100 sticks"], "a-t")
    d.t(d.s(20, 0), base + 22, ["The other 40 is paid out as dividends and adds nothing to it", "The other 40 is paid as dividends"], "o-t")
    base + 30
  end

  # three rays from one point
  DRAWINGS["ratios/leverage"] = lambda do |d|
    left, top, h = d.s(60, 6), 30, d.s(200, 176)
    w = d.s(560, 210)
    base = top + h
    y = ->(v) { base - v * h / 30.0 }
    rays = [[30, "f-o", ["Net income: from 20 to 26, +30%", "Net income|+30%"], "o-t", "p-o"], [20, "f-a", ["Operating income: 30 to 36, +20%", "Operating|+20%"], "a-t", "p-a"], [10, "f-m f-more", ["Revenue: +10%", "Revenue|+10%"], "m", "p-m"]]
    rays.each_with_index do |(v, fill, label, tc, line), i|
      lower = [20, 10, 0][i]
      d.shape([[left, base], [left + w, y.(v)], [left + w, y.(lower)]], fill)
      d.path("M#{left} #{base}L#{left + w} #{y.(v)}", line, :width => 4)
      d.t(left + w + 14, y.(v) + 5, label, tc)
    end
    d.circle(left, base, 7, "t")
    d.t(left + w * 0.98, y.(23.6), ["interest", "interest"], "o-t", :end, :bold => false)
    d.t(left + w * 0.98, y.(14), ["fixed costs", "fixed costs"], "a-t", :end, :bold => false)
    d.t(left, base + 24, ["Last year", "Last year"], "m", :start, :bold => false)
    d.t(left + w, base + 24, "This year", "m", :end, :bold => false)
    base + 32
  end
end
