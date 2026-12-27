# frozen_string_literal: true

# The drawings on the profitability pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  # a till receipt
  DRAWINGS["ratios/gross-margin"] = lambda do |d|
    w, x, h = d.s(330, 230), d.s(300, 55), d.s(226, 200)
    teeth = (0..16).map { |i| [x + w - i * w / 16.0, 10 + h + (i.odd? ? 9 : 0)] }
    d.shape([[x, 10], [x + w, 10]] + teeth, "f-m")
    d.t(x + w / 2, 36, "RECEIPT", "m", :mid)
    d.line(x + 20, 48, x + w - 20, 48, "s-m dash")
    [["Sales", "100", "a-t"], ["Cost of goods sold", "-60", "o-t"]].each_with_index { |(a, b, c), i| d.t(x + 20, 78 + i * 30, a, c); d.t(x + w - 20, 78 + i * 30, b, c, :end) }
    d.line(x + 20, 124, x + w - 20, 124, "s-t")
    d.t(x + 20, 152, "Gross profit", "t", :start, :size => d.s(18, 14))
    d.t(x + w - 20, 152, "40", "t", :end, :size => d.s(18, 14))
    26.times { |i| d.rect(x + 20 + i * (w - 40) / 26.0, h - 34, i % 3 == 0 ? 4 : 2, 24, "u-m", 0) }
    d.t(d.w, 152, "for rent, staff,|tax and profit", "m", :end, :bold => false) if d.big?
    d.line(x + w + 8, 147, d.w - 120, 147, "s-m thin") if d.big?
    h + 26
  end

  # toll gates that each take their part of a pile of coins
  DRAWINGS["ratios/operating-margin"] = lambda do |d|
    y, slot = d.s(214, 196), d.w / 3.0
    d.line(0, y, d.w, y, "l")
    [[20, "Revenue: 100", "u-a"], [9, ["Left: 45", "Left: 45"], "f-a f-more"], [4, ["Operating income: 20", "Income: 20"], "u-o"]].each_with_index do |(n, label, cls), i|
      x = i * slot + slot * (i == 2 ? 0.6 : 0.36)
      d.pile(x, y, n, d.s(76, 38), cls, :thick => d.s(9, 8))
      d.t(x, y + 22, label, i.zero? ? "a-t" : i == 2 ? "o-t" : "m", :mid)
    end
    [["Goods|55", 1], ["Staff and|offices 25", 2]].each do |label, i|
      x = i * slot - slot * d.s(0.16, 0.13)
      d.rect(x - 5, y - 74, 10, 74, "u-m", 2)
      6.times { |k| d.shape([[x + k * d.s(17, 7), y - 62], [x + (k + 1) * d.s(17, 7), y - 62], [x + (k + 1) * d.s(17, 7), y - 53], [x + k * d.s(17, 7), y - 53]], k.even? ? "u-o" : "u-m") }
      d.t(x, y - 100, label, "m", :mid)
    end
    y + 30
  end

  # years of operating income over an interest bill that never moves
  DRAWINGS["ratios/interest-burden-ratio"] = lambda do |d|
    years = [70, 40, 55, 85, 100]
    top, h, w = 30, d.s(196, 170), d.w - d.s(170, 0)
    y = ->(v) { top + h - v * h / 100.0 }
    pts = years.each_with_index.map { |v, i| [i * w / 4.0, y.(v)] }
    d.shape(pts + [[w, y.(20)], [0, y.(20)]], "u-o")
    d.rect(0, y.(20), w, y.(0) - y.(20), "u-m", 0)
    d.path(d.poly(pts), "p-a", :width => 3)
    d.t(w / 2, y.(8), "Interest: 20, every year", "t", :mid)
    d.t(w * d.s(0.8, 0.79), y.(44), ["Income before tax", "Before tax"], "t", :mid)
    d.t(pts[1][0], y.(27), ["A bad year: half is left", "Half left"], "t", :mid)
    d.t(d.s(w + 14, w), d.s(y.(100) + 6, 16), ["Operating|income: 100", "Operating income: 100"], "a-t", d.s(:start, :end))
    d.line(w - 4, y.(100), w - 4, y.(20), "s-t dash") if d.big?
    d.t(w + 14, y.(60) + 5, "80 left", "o-t") if d.big?
    %w[4 3 2 1].each_with_index { |n, i| d.t(i * w / 4.0 + (i.zero? ? 0 : 0), top + h + 20, ["#{n} years ago", "-#{n}"], "m", i.zero? ? :start : :mid, :bold => false) }
    d.t(w, top + h + 20, "Now", "m", :end)
    top + h + 26
  end

  # stairs down from revenue, with the last step not taken yet
  DRAWINGS["ratios/income-before-tax-profit-margin"] = lambda do |d|
    top, h, sw = 26, d.s(220, 190), d.w / 5.0
    y = ->(v) { top + (100 - v) * h / 100.0 }
    pts = [[0, 100], [1, 100], [1, 50], [2, 50], [2, 25], [3, 25], [3, 20], [4, 20]].map { |a, b| [a * sw, y.(b)] }
    d.path(d.poly(pts) + "L#{4 * sw} #{top + h}L0 #{top + h}Z", "f-a")
    d.rect(3 * sw, y.(20), sw, top + h - y.(20), "u-o", 0)
    d.path(d.poly(pts), "p-a", :width => 3)
    d.path(d.poly([[4 * sw, y.(20)], [4 * sw, y.(15)], [5 * sw, y.(15)]]), "p-m p-dash", :width => 2)
    d.t(0.5 * sw, y.(100) - 10, ["Revenue: 100", "100"], "a-t", :mid)
    d.t(1.5 * sw, y.(50) - 10, ["Goods: -50", "-50"], "m", :mid)
    d.t(2.5 * sw, y.(25) - 10, ["Staff: -25", "-25"], "m", :mid)
    d.t(3.5 * sw, y.(20) - d.s(26, 24), ["Interest: -5", "-5"], "m", :mid)
    d.t(3.5 * sw, y.(8), ["Before tax: 20", "20"], "t", :mid)
    d.t(4.5 * sw, y.(15) - 10, ["Tax: not yet", "Tax"], "m", :mid, :bold => false)
    unless d.big?
      %w[Revenue Goods Staff Interest Tax].each_with_index { |n, i| d.t((i + 0.5) * sw, top + h + 18, n, "m", :mid, :bold => false) }
    end
    top + h + d.s(6, 24)
  end

  # where the profit was made: every country with its own rate, the area is the tax
  DRAWINGS["ratios/effective-tax-rate"] = lambda do |d|
    top, h, w = 30, d.s(200, 170), d.w - d.s(170, 0)
    y = ->(v) { top + h - v * h / 28.0 }
    x = 0
    [[60, 25, ["60 earned at home", "60 at home"], "25% tax"], [40, 15, ["40 earned abroad", "40 abroad"], "15% tax"]].each_with_index do |(v, rate, where, tax), i|
      bw = v / 100.0 * w
      d.rect(x + 1, y.(rate), bw - 2, top + h - y.(rate), i.zero? ? "u-o" : "f-o f-more", 3)
      d.t(x + bw / 2, y.(rate / 2.0) + 2, "#{tax}|#{(v * rate / 100.0).round} to pay", "t", :mid)
      d.t(x + bw / 2, top + h + 20, where, "a-t", :mid)
      x += bw
    end
    d.line(0, y.(21), w, y.(21), "s-t dash")
    d.big? ? d.t(w + 12, y.(21) + 5, "21% over all|100 of income") : d.t(d.w, 16, "21% over all 100", "t", :end)
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  # a field of assets, most of it on borrowed ground, with this year's crop
  DRAWINGS["ratios/return-on-assets-roa"] = lambda do |d|
    cols, rows = d.s(20, 10), d.s(5, 10)
    c = d.w / cols.to_f
    ch = d.s(38, 22)
    crop = [7, 18, 29, 41, 52, 66, 78, 93]
    top = 28
    d.t(0, 16, ["100 of assets, a plot for every 1. The darker plots are paid for with debt", "100 of assets, a plot each"], "a-t")
    100.times do |i|
      x, y = (i % cols) * c, top + (i / cols) * ch
      owed = d.big? ? i % cols < 12 : i < 60
      d.rect(x + 2, y + 2, c - 4, ch - 4, owed ? "f-a" : "f-a f-more", 3)
      next unless crop.include?(i)
      cx, cy, k = x + c / 2, y + ch - 5, d.s(1.0, 0.62)
      d.line(cx, cy, cx, cy - 22 * k, "s-o")
      d.path("M#{cx} #{cy - 10 * k}q#{12 * k} #{-2 * k} #{13 * k} #{-13 * k}q#{-13 * k} 0 #{-13 * k} #{13 * k}M#{cx} #{cy - 14 * k}q#{-12 * k} #{-2 * k} #{-13 * k} #{-13 * k}q#{13 * k} 0 #{13 * k} #{13 * k}Z", "o-t")
    end
    b = top + rows * ch
    d.t(0, b + 20, ["Borrowed: 60", "Debt: 60"], "m")
    d.t(d.s(12.2 * c, d.w * 0.36), b + 20, ["Own money: 40", "Own: 40"], "a-t")
    d.t(d.w, b + 20, ["Crop of the year: 8", "Crop: 8"], "o-t", :end)
    b + 26
  end

  # a plant in a pot: the pot is what the owners put in, the plant what it grew
  DRAWINGS["ratios/return-on-equity-roe"] = lambda do |d|
    cx, floor = d.s(d.w / 2.0, 150), d.s(256, 226)
    k = d.s(1.0, 0.86)
    pot = floor - 104 * k
    d.shape([[cx - 74 * k, pot], [cx + 74 * k, pot], [cx + 56 * k, floor], [cx - 56 * k, floor]], "u-a")
    d.rect(cx - 82 * k, pot - 18 * k, 164 * k, 20 * k, "u-a", 3)
    d.t(cx, pot + 52 * k, "Equity: 100", "t", :mid)
    d.curve([[cx, pot - 18 * k], [cx + 5, pot - 50 * k], [cx - 3, pot - 84 * k], [cx + 2, pot - 122 * k]], "p-o", :width => 4)
    [[0.25, 1], [0.45, -1], [0.62, 1], [0.8, -1], [1.0, 1]].each_with_index do |(a, side), i|
      y, l = pot - 18 * k - 104 * k * a, (52 - i * 5) * k
      d.path("M#{cx} #{y}q#{side * l * 0.35} #{-l * 0.6} #{side * l} #{-l * 0.42}q#{-side * l * 0.2} #{l * 0.62} #{-side * l} #{l * 0.42}Z", "u-o")
    end
    d.t(cx + d.s(96, 66), pot - 74 * k, ["Net income: 15,|grown in one year", "Net income:|15 in a year"], "o-t")
    d.t(cx - 104, floor - 40, "Belongs to the|shareholders", "m", :end, :bold => false) if d.big?
    d.line(d.s(200, 40), floor, d.s(730, 300), floor, "l")
    floor + 6
  end

  # a cash machine
  DRAWINGS["ratios/cash-return-on-equity"] = lambda do |d|
    x, w = d.s(300, 60), d.s(330, 220)
    d.rect(x, 10, w, d.s(150, 130), "f-a f-more", 10)
    d.rect(x + 22, 28, w * 0.5, d.s(62, 52), "u-a", 4)
    d.t(x + 22 + w * 0.25, d.s(54, 50), "Equity in|the machine", "t", :mid, :bold => false)
    d.t(x + 22 + w * 0.25, d.s(130, 114), "100", "a-t", :mid, :size => d.s(26, 20))
    12.times { |i| d.rect(x + w * 0.66 + (i % 3) * d.s(28, 20), 30 + (i / 3) * d.s(24, 18), d.s(20, 14), d.s(16, 12), "u-m", 2) }
    y = d.s(172, 150)
    d.rect(x + 14, y - 14, w - 28, 10, "bg", 4)
    d.rect(x + 14, y - 14, w - 28, 10, "u-m", 4)
    4.times do |i|
      nx, ny = x + w * 0.2 + i * d.s(26, 16), y - 8 + i * d.s(11, 10)
      d.rect(nx, ny, d.s(110, 84), d.s(46, 36), "bg", 3)
      d.rect(nx, ny, d.s(110, 84), d.s(46, 36), "u-o", 3)
      d.circle(nx + d.s(55, 42), ny + d.s(23, 18), d.s(13, 10), "inner")
    end
    d.t(x + w * 0.2 + 3 * d.s(26, 16) + d.s(55, 42), y - 8 + 3 * d.s(11, 10) + d.s(28, 22), "5", "t", :mid)
    d.t(d.s(x + w + 24, d.w), d.s(y + 20, y + 84), ["20 comes out in|cash in a year", "20 comes out in cash in a year"], "o-t", d.s(:start, :end))
    y + d.s(76, 92)
  end

  # two pipes in, a valve for tax, one pipe out
  DRAWINGS["ratios/return-on-invested-capital-roic"] = lambda do |d|
    mid = d.s(118, 104)
    x, w = d.s(330, 118), d.s(220, 100)
    [[-44, 120, ["Equity: 120", "Equity|120"], 34], [40, 80, ["Debt: 80", "Debt|80"], 23]].each do |dy, _, label, thick|
      d.rect(0, mid + dy * d.s(1, 0.9) - thick / 2.0, x + 4, thick, "u-a", 0)
      d.big? ? d.t(16, mid + dy + 5, label) : d.t(0, mid + dy * 0.9 - thick / 2.0 - 6, label[1].sub("|", ": "), "a-t")
    end
    d.rect(x, mid - 78, w, 156, "bg", 10)
    d.rect(x, mid - 78, w, 156, "f-m f-more", 10)
    cx, r = x + w / 2, d.s(46, 32)
    8.times { |i| d.slice(cx, mid, r + 9, i / 8.0 - 0.03, i / 8.0 + 0.03, "u-m", :inner => r - 4) }
    d.circle(cx, mid, r, "u-m")
    d.t(cx, mid - 3, "Earns|40", "t", :mid)
    out = x + w
    d.rect(out - 2, mid - 6, d.w - out - d.s(20, 6), 12, "u-o", 0)
    d.head(d.w, mid, 0, "o-t", 13)
    vx = out + d.s(90, 30)
    d.rect(vx - 4, mid + 6, 8, d.s(52, 44), "u-m", 0)
    d.t(vx, mid + d.s(78, 68), "Tax: 10", "m", :mid)
    d.t(d.w, mid - 20, ["30 a year for 200 of capital", "30 left"], "o-t", :end)
    mid + 86
  end

  # profit and cash drift apart or stay together
  DRAWINGS["ratios/income-quality-ratio"] = lambda do |d|
    cash, profit = [70, 88, 84, 112, 128, 150], [62, 70, 80, 84, 95, 100]
    top, h, w = 30, d.s(196, 166), d.w - d.s(210, 74)
    y = ->(v) { top + h - (v - 40) * h / 110.0 }
    a, b = [cash, profit].map { |l| l.each_with_index.map { |v, i| [i * w / 5.0, y.(v)] } }
    d.shape(a + b.reverse, "f-o")
    d.path(d.poly(b), "p-a", :width => 3)
    d.path(d.poly(a), "p-o", :width => 3)
    a.each { |x, v| d.pile(x + (x.zero? ? 8 : 0), v + 4, 2, 18, "o-t", :thick => 6) }
    b.each { |x, v| d.sheet(x - (x.zero? ? 0 : 7), v - 9, 14, 18, "bg", :lines => 0); d.sheet(x - (x.zero? ? 0 : 7), v - 9, 14, 18, "u-a", :lines => 0) }
    d.t(w + 18, y.(150) + 4, ["Cash that came in: 150", "Cash|150"], "o-t")
    d.t(w + 18, y.(100) + 5, ["Profit on paper: 100", "Profit|100"], "a-t")
    d.t(0, top + h + 22, "5 years ago", "m", :start, :bold => false)
    d.t(w, top + h + 22, "Now", "m", :mid, :bold => false)
    top + h + 28
  end

  # a solid building and the goodwill that floats beside it as a balloon
  DRAWINGS["ratios/return-on-tangible-assets-rota"] = lambda do |d|
    floor, x, w = d.s(250, 232), d.s(180, 6), d.s(300, 168)
    h = d.s(150, 128)
    d.rect(x, floor - h, w, h, "u-a", 3)
    18.times { |i| d.rect(x + 16 + (i % 6) * (w - 32) / 6.0, floor - h + 14 + (i / 6) * d.s(28, 23), (w - 32) / 6.0 - 7, d.s(16, 12), "bg", 1) }
    d.t(x + w / 2, floor - 22, ["Tangible assets: 140", "Tangible: 140"], "t", :mid)
    bx, by, r = d.s(620, 262), d.s(72, 62), d.s(58, 44)
    d.circle(bx, by, r, "g")
    d.shape([[bx - 6, by + r + 8], [bx + 6, by + r + 8], [bx, by + r]], "u-m")
    d.curve([[bx, by + r + 8], [bx - 10, by + r + 36], [bx + 6, by + r + 62], [bx - 4, by + r + 92]], "p-m")
    d.t(bx, by - 2, "Goodwill|60", "m", :mid)
    d.t(bx + r + 14, by + 5, "Left out", "m", :start, :bold => false) if d.big?
    d.pile(d.s(540, 206), floor, 2, d.s(60, 40), "u-o", :thick => 10)
    d.t(d.s(584, 232), floor - 6, ["Net income: 14, or 1 for every 10", "Income: 14"], "o-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # a pyramid of money by how long it stays, with the top cut off
  DRAWINGS["ratios/return-on-capital-employed-roce"] = lambda do |d|
    cx, top, h = d.s(380, 124), 12, d.s(236, 200)
    half = d.s(190, 118)
    m = top + h / 2.0
    d.shape([[cx, top], [cx + half / 2, m - 5], [cx - half / 2, m - 5]], "g")
    d.shape([[cx - half / 2, m + 5], [cx + half / 2, m + 5], [cx + half, top + h], [cx - half, top + h]], "u-a")
    d.t(cx, m - 24, "50", "m", :mid, :size => d.s(20, 16))
    d.t(cx, top + h - d.s(46, 38), "150", "t", :mid, :size => d.s(26, 20))
    d.t(cx + half / 2 + d.s(20, 4), m - d.s(44, 52), ["Has to be repaid this year, not counted", "Repaid this|year: out"], "m")
    d.t(cx + half * 0.8 + d.s(20, 6), m + d.s(48, 34), ["Stays in the business: capital employed", "Stays:|employed"], "a-t")
    d.t(cx + half + d.s(20, 6), top + h - d.s(16, 22), ["earns 30 a year, 20%", "earns 30"], "o-t")
    top + h + 6
  end

  # a ring road: most of the lap is free, the rest is roadworks
  DRAWINGS["ratios/free-cash-flow-operating-cash-flow-ratio"] = lambda do |d|
    r = d.s(112, 92)
    cx, cy = d.s(330, 112), r + 14
    d.slice(cx, cy, r, 0, 0.7, "u-o", :inner => r * 0.66)
    d.slice(cx, cy, r, 0.705, 0.995, "u-a", :inner => r * 0.66)
    d.t(cx, cy + 2, "100", "t", :mid, :size => d.s(28, 22))
    d.t(cx, cy + 22, ["of cash earned", "of cash"], "m", :mid, :bold => false)
    lx = d.s(500, 222)
    d.t(lx, cy - d.s(30, 30), ["Free cash flow: 70", "Free: 70"], "o-t", :start, :size => d.s(18, 14))
    d.t(lx, cy - d.s(10, 12), ["for debt, dividends or new plans", "to spend"], "m", :start, :bold => false)
    d.t(lx, cy + d.s(34, 28), ["Capital expenditure: 30", "Capex: 30"], "a-t", :start, :size => d.s(18, 14))
    d.t(lx, cy + d.s(54, 46), ["goes back into machines and buildings", "reinvested"], "m", :start, :bold => false)
    2 * r + 28
  end

  # four coins of 25, one of them for the tax office
  DRAWINGS["ratios/tax-burden-ratio"] = lambda do |d|
    y, r = d.s(110, 74), d.s(56, 36)
    3.times do |i|
      x = r + 4 + i * (2 * r + d.s(16, 6))
      d.circle(x, y, r, "u-o")
      d.circle(x, y, r * 0.82, "inner")
      d.t(x, y + 8, "25", "t", :mid, :size => d.s(24, 18))
    end
    d.t(d.s(190, 118), d.s(y + r + 26, 26), "Net income: 75", "o-t", :mid)
    bx, by, w = d.s(640, 90), d.s(186, 224), d.s(230, 160)
    top = by - d.s(140, 96)
    d.shape([[bx, top + 34], [bx + w / 2, top], [bx + w, top + 34]], "u-m")
    5.times { |i| d.rect(bx + 14 + i * (w - 42) / 4.0, top + 40, 14, by - top - 52, "u-m", 2) }
    d.rect(bx, by - 10, w, 10, "u-m", 1)
    d.t(bx + w / 2, by + 20, "Tax office: 25", "a-t", :mid)
    cx, cy = d.s(540, 306), d.s(y + 10, 150)
    d.circle(cx, cy, d.s(36, 26), "u-a")
    d.t(cx, cy + 6, "25", "t", :mid, :size => d.s(18, 15))
    d.arrow(cx + d.s(42, -28), cy + d.s(0, 12), d.s(bx - 6, bx + w + 6), d.s(cy + 14, cy + 36), "a")
    by + 28
  end

  # tax paid through the year, in four envelopes
  DRAWINGS["ratios/cash-tax-rate"] = lambda do |d|
    y, slot = d.s(130, 118), d.w / 4.0
    d.t(0, 16, ["Income before tax of the year: 100", "Income before tax: 100"], "a-t")
    d.line(0, y, d.w, y, "s-a")
    sum = 0
    [["April", 5], ["June", 6], ["September", 6], ["December", 8]].each_with_index do |(m, v), i|
      sum += v
      x, w, h = i * slot + slot * 0.5, d.s(120, 66), d.s(74, 44)
      top = y - h - 14
      d.rect(x - w / 2, top, w, h, "u-o", 3)
      d.path("M#{x - w / 2} #{top}L#{x} #{top + h * 0.55}L#{x + w / 2} #{top}", "inner", :width => 2)
      d.t(x, top + h - 7, v.to_s, "t", :mid, :size => d.s(20, 15))
      d.circle(x, y, 5, "a-t")
      d.t(x, y + 22, [m, m[0, 3]], "m", :mid, :bold => false)
      d.t(x, y + 46, ["paid so far: #{sum}", sum.to_s], i == 3 ? "o-t" : "m", :mid, :bold => i == 3)
    end
    d.t(0, y + 66, "Paid so far, under each month", "m", :start, :bold => false) unless d.big?
    y + d.s(54, 72)
  end

  # a pair of scales that does not balance
  DRAWINGS["ratios/tax-rate-divergence"] = lambda do |d|
    cx, top, arm = d.w / 2.0, 34, d.s(230, 112)
    drop = d.s(26, 16)
    base = top + d.s(206, 186)
    d.shape([[cx - 5, top], [cx + 5, top], [cx + 9, base], [cx - 9, base]], "u-m")
    d.rect(cx - 60, base, 120, 8, "u-m", 3)
    d.path("M#{cx - arm} #{top + drop}L#{cx + arm} #{top - drop + 8}", "p-t", :width => 5)
    d.circle(cx, top + 4, 8, "t")
    [[-1, drop, "u-a", "25%", ["Tax paid in cash", "Paid"], 25, "a-t"], [1, 8 - drop, "u-o", "20%", ["Tax in the accounts", "Reported"], 20, "o-t"]].each do |side, dy, cls, v, label, size, tc|
      x, y = cx + side * arm, top + dy
      pan = y + d.s(120, 112)
      w = d.s(150, 96)
      d.path("M#{x} #{y}L#{x - w / 2} #{pan}M#{x} #{y}L#{x + w / 2} #{pan}", "p-m")
      b = size * d.s(2.9, 2.4)
      d.shape([[x - b * 0.7, pan], [x + b * 0.7, pan], [x + b * 0.45, pan - b], [x - b * 0.45, pan - b]], cls)
      d.t(x, pan - b * 0.35, v, "t", :mid)
      d.path("M#{x - w / 2} #{pan}Q#{x} #{pan + 26} #{x + w / 2} #{pan}Z", "u-m")
      d.t(x, pan + 34, label, tc, :mid)
    end
    d.t(cx + d.s(20, 14), top + d.s(70, 62), ["5 points", "5 points"], "t")
    base + 12
  end

  # rings on one scale, like a target cut open
  DRAWINGS["ratios/ebitda-margin"] = lambda do |d|
    r = d.s(120, 98)
    cx, cy = d.s(420, 120), r + 12
    [[1.0, 1.0, "u-a"], [0.74, 0.3, "u-o"], [0.48, 0.2, "f-o f-more"]].each_with_index do |(k, share, cls), i|
      d.slice(cx, cy, r * k, 0, 0.999, "f-m", :inner => r * (k - 0.2))
      d.slice(cx, cy, r * k, 0, [share, 0.999].min, cls, :inner => r * (k - 0.2))
      ly = d.s(40, 34) + i * d.s(44, 34)
      d.circle(d.s(600, 236), ly - 5, 6, cls)
      d.t(d.s(616, 248), ly, [["Revenue: 100", "Revenue 100"], ["EBITDA: 30", "EBITDA 30"], ["Operating income: 20", "Income 20"]][i], i.zero? ? "a-t" : "o-t")
    end
    d.t(d.s(616, 226), d.s(182, 146), ["The 10 between the last two is depreciation:|a cost, but no cash leaves", "The 10 between|is depreciation"], "m", :start, :bold => false)
    2 * r + 24
  end

  # a leaking bucket
  DRAWINGS["ratios/free-cash-flow-margin"] = lambda do |d|
    cx, top, h = d.s(400, 112), 40, d.s(200, 176)
    half = ->(v) { d.s(108, 78) + v * d.s(0.36, 0.26) }
    y = ->(v) { top + h - v * h / 100.0 }
    side = ->(v, s) { [cx + s * half.(v), y.(v)] }
    d.shape([side.(100, -1), side.(100, 1), side.(35, 1), side.(35, -1)], "f-a")
    d.shape([side.(35, -1), side.(35, 1), side.(0, 1), side.(0, -1)], "u-o")
    d.path(d.poly([side.(104, -1), side.(0, -1), side.(0, 1), side.(104, 1)]), "p-t", :width => 3)
    d.path("M#{cx - half.(104)} #{y.(104)}Q#{cx} #{y.(104) - 44} #{cx + half.(104)} #{y.(104)}", "p-m", :width => 2)
    d.t(cx, y.(94), "Revenue: 100", "a-t", :mid)
    d.t(cx, y.(13), ["Free cash flow: 35", "Left: 35"], "t", :mid)
    [[90, ["Running the business: 45", "Business|45"], 9], [62, ["Investments: 12", "Invested|12"], 4], [44, ["Tax: 8", "Tax 8"], 3]].each do |v, label, thick|
      x, yy = side.(v, 1)
      reach = d.s(90, 40)
      d.path("M#{x} #{yy}q#{reach * 0.7} 2 #{reach} #{d.s(26, 20)}", "p-a", :width => thick)
      d.t(x + reach + 12, yy + d.s(24, 14), label, "m")
    end
    top + h + 8
  end

  # two squares on one scale
  DRAWINGS["ratios/cash-return-on-assets-croa"] = lambda do |d|
    a = d.s(224, 176)
    x = d.s(230, 0)
    top = 8
    d.rect(x, top, a, a * 0.25 - 2, "f-a f-more", 3)
    d.rect(x, top + a * 0.25, a * 0.62 - 2, a * 0.75, "u-a", 3)
    d.rect(x + a * 0.62, top + a * 0.25, a * 0.38, a * 0.75, "u-a", 3)
    d.t(x + a / 2, top + a * 0.125 + 5, ["Cash, stock: 25", "Stock: 25"], "t", :mid)
    d.t(x + a * 0.31, top + a * 0.62, "Buildings|46", "t", :mid)
    d.t(x + a * 0.81, top + a * 0.62, "Fleet|29", "t", :mid)
    s = a * Math.sqrt(0.2)
    bx = x + a + d.s(110, 44)
    d.rect(bx, top + a - s, s, s, "u-o", 3)
    d.t(bx + s / 2, top + a - s / 2 + 6, "20", "t", :mid, :size => d.s(20, 16))
    d.t(bx, top + a - s - d.s(12, 28), ["Cash it earned in the year", "Cash of|the year"], "o-t")
    d.t(d.s(bx + s + 16, bx), d.s(top + a - 8, 24), ["on the same scale", "Same scale"], "m", :start, :bold => false)
    top + a + 8
  end

  # boxes on a conveyor belt
  DRAWINGS["ratios/gross-profitability"] = lambda do |d|
    y, r = d.s(140, 128), d.s(26, 17)
    x1, x2 = r + 2, d.w - r - 2
    d.path("M#{x1} #{y}L#{x2} #{y}A#{r} #{r} 0 0 1 #{x2} #{y + 2 * r}L#{x1} #{y + 2 * r}A#{r} #{r} 0 0 1 #{x1} #{y}Z", "f-a f-more")
    5.times { |i| d.circle(x1 + i * (x2 - x1) / 4.0, y + r, r * 0.68, "u-a") }
    s = d.s(62, 25)
    10.times do |i|
      x = d.s(70, 16) + i * d.s(80, 31)
      d.rect(x, y - s, s, s, i < 4 ? "u-m" : "u-o", 3)
      d.line(x + s / 2, y - s, x + s / 2, y - s * 0.65, "inner")
      d.t(x + s / 2, y - s * 0.22, "10", "t", :mid) if d.big?
    end
    d.t(d.s(70, 16), y - s - 14, ["Goods sold cost 40", "Goods: 40"], "m")
    d.t(d.s(390, 140), y - s - 14, ["Gross profit: 60", "Gross profit: 60"], "o-t")
    d.t(d.w / 2, y + 2 * r + 24, ["The belt, 120 of assets, moves 100 of sales in a year", "Belt: 120 of assets, 100 of sales"], "a-t", :mid)
    y + 2 * r + 32
  end

  # all companies in a row from weak to robust
  DRAWINGS["ratios/operating-profitability"] = lambda do |d|
    v = [-14, -8, -3, 1, 4, 6, 8, 10, 12, 13, 15, 17, 19, 21, 23, 26, 30, 34, 39, 46]
    top, h, slot = 30, d.s(200, 170), d.w / v.size.to_f
    y = ->(a) { top + (48 - a) * h / 64.0 }
    v.each_with_index do |a, i|
      cls = i == 16 ? "u-o" : i >= 14 ? "u-a" : i < 6 ? "u-m" : "off"
      d.rect(i * slot + 2, [y.(a), y.(0)].min, slot - 4, (y.(a) - y.(0)).abs, cls, 2)
    end
    d.line(0, y.(0), d.w, y.(0), "l")
    d.t(16.5 * slot, y.(30) - 10, ["This company: 30%", "30%"], "o-t", d.s(:end, :mid))
    [[0, 6, ["Weak: sold", "Weak"], "m"], [14, 20, ["Robust: bought", "Robust"], "a-t"]].each do |a, b, l, c|
      yy = top + h + 6
      d.path("M#{a * slot + 3} #{yy - 5}v5H#{b * slot - 3}v-5", "p-m")
      d.t((a + b) * slot / 2, yy + 18, l, c, :mid)
    end
    d.t(0, 16, ["Twenty companies by operating profit over book equity", "Operating profit over book equity"])
    top + h + 32
  end

  # a page of the ledger, with the line that is left out struck through
  DRAWINGS["ratios/ball-operating-profitability"] = lambda do |d|
    x, w = d.s(210, 0), d.s(510, 340)
    rows = [["Revenue", "100", "a-t"], ["Cost of goods sold", "-40", "t"], [["Selling and overhead, without R&D", "Selling and overhead"], "-25", "t"], ["Research and development", "-12", "m"], ["Operating profit", "35", "o-t"]]
    h = d.s(42, 36)
    rows.each_with_index do |(a, b, c), i|
      y = 6 + i * h
      d.rect(x, y, w, h - 3, i == 4 ? "f-o" : i.even? ? "f-m" : "off", 3)
      d.t(x + 16, y + h / 2 + 4, a, c)
      d.t(x + w - 16, y + h / 2 + 4, b, c, :end)
    end
    y = 6 + 3 * h + h / 2 - 1
    d.line(x + 12, y, x + w - 12, y, "s-o")
    d.t(x + w + 14, y + 5, "an investment,|so not a cost here", "o-t") if d.big?
    d.t(d.w, 6 + 5 * h + 16, "Research counts as an investment", "o-t", :end) unless d.big?
    6 + 5 * h + d.s(4, 24)
  end

  # a small bubble inside a large one, both to scale
  DRAWINGS["ratios/cash-return-on-invested-capital-croic"] = lambda do |d|
    r = d.s(120, 102)
    cx, cy = d.s(400, 108), r + 8
    dy = r * 0.16
    half = Math.sqrt(r * r - dy * dy)
    d.path("M#{cx - half} #{cy + dy}A#{r} #{r} 0 0 1 #{cx + half} #{cy + dy}Z", "u-a")
    d.path("M#{cx - half} #{cy + dy + 3}A#{r} #{r} 0 0 0 #{cx + half} #{cy + dy + 3}Z", "f-a f-more")
    d.t(cx, cy - r * 0.5, "Equity: 120", "t", :mid)
    d.t(cx, cy + r * 0.86, "Debt: 80", "t", :mid)
    s = r * Math.sqrt(0.15)
    d.circle(cx, cy + dy, s, "bg")
    d.circle(cx, cy + dy, s, "o-t")
    d.line(cx + s, cy + dy, cx + r + d.s(40, 12), cy + dy, "s-o")
    d.t(cx + r + d.s(48, 16), cy + dy + d.s(5, -8), ["30 of free cash flow, 15% of the 200", "30 of free|cash flow,|15% of 200"], "o-t")
    2 * r + 16
  end

  # a pipe with a leak on the way from profit to cash
  DRAWINGS["ratios/free-cash-flow-conversion"] = lambda do |d|
    y, a = d.s(70, 62), d.s(56, 44)
    m = d.s(430, 156)
    d.shape([[0, y - a / 2], [m, y - a / 2], [m, y + a / 2], [0, y + a / 2]], "u-a")
    b = a * 0.8
    d.rect(m + 12, y - b / 2, d.w - m - 12, b, "u-o", 0)
    d.rect(m - 6, y - a / 2 - 8, 24, a + 16, "u-m", 3)
    5.times { |i| d.path("M#{m + 6 + (i.odd? ? 9 : -8) + i} #{y + a / 2 + 14 + i * d.s(17, 14)}q7 11 0 16q-7 -5 0 -16Z", "a-t") }
    d.t(16, y + 5, ["Net income: 100", "Profit: 100"])
    d.t(d.w - 14, y + 5, ["Free cash flow: 80", "Free cash: 80"], "t", :end)
    d.t(m + 34, y + a / 2 + d.s(50, 42), ["20 leaks away: invested in machines,|stock and unpaid bills", "20 leaks away:|machines, stock,|unpaid bills"], "a-t")
    y + a / 2 + d.s(106, 92)
  end

  # centred bars that narrow step by step
  DRAWINGS["ratios/free-cash-flow-to-ebitda"] = lambda do |d|
    cx, h = d.s(d.w / 2.0, d.w / 2.0), d.s(48, 42)
    rows = [[100, "EBITDA: 100", "u-a"], [75, ["After interest and tax: 75", "After tax: 75"], "f-a f-more"], [40, ["Free cash flow: 40", "Free cash: 40"], "u-o"]]
    k = d.s(5.6, 3.3)
    rows.each_with_index do |(v, label, cls), i|
      y = 6 + i * (h + d.s(26, 24))
      d.rect(cx - v * k / 2, y, v * k, h, cls, h / 2)
      d.t(cx, y + h / 2 + 5, label, "t", :mid)
      next if i == 2
      n = rows[i + 1][0]
      [-1, 1].each { |s| d.path("M#{cx + s * v * k / 2 - s * h / 2} #{y + h}L#{cx + s * n * k / 2 - s * h / 2} #{y + h + d.s(26, 24)}", "p-m p-dash") }
      d.t(cx, y + h + d.s(18, 16), [["interest and tax: 25", "tax: 25"], ["machines and buildings: 35", "capex: 35"]][i], "m", :mid, :bold => false)
    end
    6 + 3 * h + 2 * d.s(26, 24) + 6
  end

  # ten invoices, two without a stamp
  DRAWINGS["ratios/percent-accruals"] = lambda do |d|
    per = 5
    w, h = d.s(76, 50), d.s(96, 66)
    x0, sx, sy = d.s(170, 0), d.s(122, 72), d.s(114, 80)
    10.times do |i|
      x, y = x0 + (i % per) * sx, 6 + (i / per) * sy
      open = i >= 8
      d.sheet(x, y, w, h, open ? "f-o" : "f-a f-more")
      d.t(x + w * 0.14, y + h * 0.22, "10", "t", :start, :size => d.s(14, 11))
      next if open
      d.out << %(<g transform="rotate(-18 #{x + w / 2} #{y + h * 0.62})">)
      d.rect(x + w * 0.1, y + h * 0.5, w * 0.8, h * 0.24, "s-a f-none", 3)
      d.t(x + w / 2, y + h * 0.67, "PAID", "a-t", :mid, :size => d.s(15, 11))
      d.out << "</g>"
    end
    b = 6 + 2 * sy
    d.t(d.s(x0, 0), b + 14, ["Profit received in cash: 80", "In cash: 80"], "a-t")
    d.t(d.s(x0 + 3 * sx, d.w), b + 14, ["Booked, not received: 20", "Not received: 20"], "o-t", d.s(:start, :end))
    b + 22
  end

  # two open books about the same year
  DRAWINGS["ratios/tax-to-book-income-ratio"] = lambda do |d|
    w, h = d.s(330, 160), d.s(170, 128)
    gap = d.w - 2 * w
    x0 = d.s(80, 0)
    gap = d.s(110, 20)
    [[["For the shareholders", "Shareholders"], "100", "u-a", "a-t"], [["For the tax authority", "Tax authority"], "90", "u-o", "o-t"]].each_with_index do |(who, v, cls, tc), i|
      x, y = x0 + i * (w + gap), 34
      c = x + w / 2
      d.path("M#{c} #{y + 12}C#{c - w * 0.2} #{y - 8} #{x + w * 0.1} #{y - 4} #{x} #{y + 6}V#{y + h}C#{x + w * 0.1} #{y + h - 10} #{c - w * 0.2} #{y + h - 14} #{c} #{y + h + 6}Z", cls)
      d.path("M#{c} #{y + 12}C#{c + w * 0.2} #{y - 8} #{x + w * 0.9} #{y - 4} #{x + w} #{y + 6}V#{y + h}C#{x + w * 0.9} #{y + h - 10} #{c + w * 0.2} #{y + h - 14} #{c} #{y + h + 6}Z", cls)
      d.line(c, y + 12, c, y + h + 6, "inner")
      4.times { |k| d.line(x + w * 0.08, y + h * (0.28 + k * 0.16), c - w * 0.08, y + h * (0.28 + k * 0.16), "s-m thin") }
      d.t(c + w * 0.25, y + h * 0.42, "Income", "t", :mid, :bold => false)
      d.t(c + w * 0.25, y + h * 0.68, v, "t", :mid, :size => d.s(32, 22))
      d.t(c, 16, who, tc, :mid)
    end
    34 + h + 14
  end

  # each quarter against the same quarter a year before
  DRAWINGS["ratios/tax-expense-surprise"] = lambda do |d|
    v = [7, 9, 8, 10, 8, 9, 10, 12]
    top, h, slot = d.s(60, 56), d.s(170, 146), d.w / 8.0
    y = ->(a) { top + h - a * h / 12.0 }
    v.each_with_index do |a, i|
      d.rect(i * slot + d.s(16, 5), y.(a), slot - d.s(32, 10), top + h - y.(a), [3, 7].include?(i) ? "u-a" : "off", 4)
      d.t((i + 0.5) * slot, top + h + 20, "Q#{i % 4 + 1}", "m", :mid, :bold => [3, 7].include?(i))
      d.t((i + 0.5) * slot, y.(a) + d.s(24, 18), a.to_s, [3, 7].include?(i) ? "t" : "m", :mid)
    end
    d.rect(7 * slot + d.s(16, 5), y.(12), slot - d.s(32, 10), y.(10) - y.(12), "o-t", 3)
    a, b = 3.5 * slot, 7.5 * slot
    d.path("M#{a} #{y.(10) - 6}C#{a} #{top - d.s(62, 56)} #{b} #{top - d.s(62, 56)} #{b} #{y.(12) - 10}", "p-o", :width => 2.5)
    d.head(b, y.(12) - 3, 90, "o-t", d.s(7, 5))
    d.t((a + b) / 2, d.s(38, 36), ["2 more than a year ago", "2 more"], "o-t", :mid)
    d.t(0, 16, ["Income tax per quarter", "Tax per quarter"])
    d.line(4 * slot, top + 20, 4 * slot, top + h + 24, "s-m thin")
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # a large and a small gear
  DRAWINGS["ratios/return-on-net-operating-assets-rnoa"] = lambda do |d|
    gear = lambda do |cx, cy, r, n, cls, turn|
      pts = (0...n).flat_map { |i| [[-0.26, 1], [-0.14, 1.13], [0.14, 1.13], [0.26, 1]].map { |a, k| t = (i + a + turn) / n * 2 * Math::PI; [cx + r * k * Math.sin(t), cy - r * k * Math.cos(t)] } }
      d.shape(pts, cls)
      d.circle(cx, cy, r * 0.2, "bg")
    end
    r = d.s(108, 84)
    q = r * Math.sqrt(0.15)
    cx, cy = d.s(330, 98), r * 1.13 + 6
    gear.(cx, cy, r, 22, "u-a", 0)
    a = d.s(0.32, 0.32)
    gx, gy = cx + (r + q * 1.12) * Math.cos(a), cy + (r + q * 1.12) * Math.sin(a)
    gear.(gx, gy, q, 9, "u-o", 0.35)
    d.t(cx, cy - r * 0.46, ["Net operating assets", "Net operating"], "t", :mid)
    d.t(cx, cy + r * 0.56, "100", "t", :mid, :size => d.s(24, 18))
    d.t(gx + q * 1.2 + 14, gy - 2, ["15 of operating income|after tax, every turn of a year", "15 after|tax, each|year"], "o-t")
    2 * r * 1.13 + 12
  end

  # a ruler as long as the debt
  DRAWINGS["ratios/net-borrowing-cost"] = lambda do |d|
    y, h = d.s(56, 54), d.s(74, 64)
    u = (d.w - 8) / 100.0
    d.rect(0, y, d.w, h, "f-a f-more", 5)
    d.rect(4, y, 3 * u, h, "o-t", 2)
    101.times do |i|
      l = i % 10 == 0 ? h * 0.42 : i % 5 == 0 ? h * 0.3 : h * 0.17
      next if !d.big? && i % 5 != 0
      d.line(4 + i * u, y, 4 + i * u, y + l, "s-t")
      d.t(4 + i * u, y + h - 12, i.to_s, "t", i.zero? ? :start : i == 100 ? :end : :mid) if i % d.s(10, 20) == 0 && i.positive?
    end
    d.t(d.w, y - 14, ["Net debt: 100", "Net debt: 100"], "a-t", :end)
    d.t(0, y - 14, ["Interest after tax: 3", "Interest: 3"], "o-t")
    d.arrow(4 + 1.5 * u, y + h + 26, 4 + 1.5 * u, y + h + 5, "o")
    d.t(d.s(26, 18), y + h + 26, ["What a year of borrowing costs", "One year of borrowing"], "m", :start, :bold => false)
    y + h + 34
  end

  # someone who carries more than their own weight
  DRAWINGS["ratios/financial-leverage"] = lambda do |d|
    floor, cx = d.s(260, 236), d.s(400, 150)
    d.person(cx, floor, d.s(136, 122), "u-a")
    d.t(cx, floor - 16, "Equity 100", "t", :mid, :size => d.s(13, 11))
    top = floor - d.s(136, 122) - 4
    w, h = d.s(210, 160), d.s(92, 82)
    d.rect(cx - w / 2, top - h, w, h, "u-o", 5)
    d.rect(cx - w / 2, top - h, w, h * 0.2, "bg", 5)
    d.rect(cx - w / 2, top - h, w, h * 0.2, "g", 5)
    d.t(cx, top - h * 0.36, "Net debt: 120", "t", :mid)
    [-1, 1].each { |s| d.path("M#{cx + s * d.s(33, 30)} #{floor - d.s(62, 56)}L#{cx + s * d.s(70, 58)} #{top}", "p-a", :width => 9) }
    d.t(cx + w / 2 + d.s(18, 8), top - h * 0.86 + 4, ["30 of cash is taken off the 150 of debt", "Debt 150|less cash 30"], "m", :start, :bold => false)
    d.t(cx + w / 2 + d.s(18, 8), top - h * 0.3 + d.s(4, 12), ["1.2 times their own weight", "1.2 times|own weight"], "o-t")
    d.line(d.s(200, 0), floor, d.s(620, 340), floor, "l")
    floor + 6
  end

  # a street with one building sold
  DRAWINGS["ratios/continuing-operations-profit-margin"] = lambda do |d|
    floor, k = d.s(246, 216), d.s(1.0, 0.86)
    x = 0
    [[150, 120], [120, 184], [170, 96], [130, 150], [140, 128]].each_with_index do |(w, h), i|
      w *= d.w / 780.0
      h *= k
      sold = i == 3
      d.rect(x, floor - h, w, h, sold ? "g" : "f-a f-more", 2)
      (h / d.s(30, 26)).floor.times { |r| 3.times { |c| d.rect(x + w * (0.14 + c * 0.27), floor - h + 12 + r * d.s(30, 26), w * 0.17, d.s(14, 11), "u-a", 1) } } unless sold
      if sold
        d.out << %(<g transform="rotate(-10 #{x + w / 2} #{floor - h / 2})">)
        d.rect(x + w * 0.04, floor - h / 2 - 18, w * 0.92, 34, "u-o", 4)
        d.t(x + w / 2, floor - h / 2 + 5, "SOLD", "t", :mid, :size => d.s(20, 13))
        d.out << "</g>"
        d.t(x + w / 2, floor + 20, ["Left out", "Out"], "m", :mid, :bold => false)
      end
      x += w + d.s(17, 6)
    end
    d.t(0, 16, ["What stays: 100 of revenue, 15 of net income", "What stays: revenue 100, income 15"], "a-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 26
  end

  # the same business, however it is financed
  DRAWINGS["ratios/operating-return-on-assets"] = lambda do |d|
    top, h, left = 34, d.s(196, 168), 0
    w = d.w - d.s(190, 0)
    x = ->(v) { left + v * w / 100.0 }
    y = ->(v) { top + h - v * h / 24.0 }
    d.shape([[x.(0), y.(20)], [x.(100), y.(20)], [x.(100), y.(12)]], "f-m")
    d.path(d.poly([[x.(0), y.(20)], [x.(100), y.(12)]]), "p-m p-dash", :width => 2)
    d.path(d.poly([[x.(0), y.(20)], [x.(100), y.(20)]]), "p-o", :width => 4)
    d.big? ? d.t(w + 12, y.(20) + 5, "Operating income|stays 20", "o-t") : d.t(0, y.(20) - 12, "Operating income stays 20", "o-t")
    d.big? ? d.t(w + 12, y.(12) + 5, "Left after interest", "m") : d.t(x.(98), y.(9.6), "Left after interest", "m", :end)
    d.line(x.(60), top, x.(60), top + h, "s-a dash")
    d.circle(x.(60), y.(20), 7, "o-t")
    d.t(x.(60) - 10, y.(4), ["This company: 60 of debt", "60 of debt"], "a-t", :end)
    [[0, "No debt", :start], [100, "All debt", :end]].each { |v, l, a| d.t(x.(v), top + h + 20, l, "m", a, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    d.t(0, 14, ["Earned on 100 of assets", "Earned on 100 of assets"])
    top + h + 26
  end
end
