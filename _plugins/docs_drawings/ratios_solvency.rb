# frozen_string_literal: true

# The drawings on the solvency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  # a ship: the more debt it carries, the deeper it lies
  DRAWINGS["ratios/debt-to-assets-ratio"] = lambda do |d|
    cx, top, h = d.w / 2.0, 62, d.s(170, 146)
    sea = top + h * 0.6
    half = d.s(250, 146)
    at = ->(v) { half - v * half * 0.32 }
    hull = ->(a, b) { [[cx - at.(a), top + a * h], [cx + at.(a), top + a * h], [cx + at.(b), top + b * h], [cx - at.(b), top + b * h]] }
    d.rect(cx - half * 0.5, top - 40, half * 0.5, 40, "f-a f-more", 3)
    3.times { |i| d.circle(cx - half * 0.42 + i * half * 0.16, top - 20, d.s(7, 5), "u-a") }
    d.shape(hull.(0, 0.6), "u-a")
    d.shape(hull.(0.6, 1), "u-o")
    d.rect(0, sea, d.w, h * 0.4 + 14, "f-a", 0)
    d.curve((0..20).map { |i| [i * d.w / 20.0, sea + (i.odd? ? 4 : -4)] }, "p-a")
    d.t(cx, top + h * 0.34, ["Equity and suppliers: 60", "Equity, suppliers: 60"], "t", :mid)
    d.t(cx, top + h * 0.84, "Debt: 40", "t", :mid)
    d.big? ? d.t(cx + half + 24, sea - 34, "The waterline rises|with every loan", "a-t") : d.t(d.w, 14, "Waterline rises with debt", "a-t", :end)
    d.t(0, 14, ["A ship of 100 in assets", "Assets: 100"])
    top + h + 16
  end

  # a seesaw
  DRAWINGS["ratios/debt-to-equity-ratio"] = lambda do |d|
    cx, y, arm = d.w / 2.0, d.s(158, 142), d.s(300, 150)
    tilt = d.s(34, 22)
    d.shape([[cx, y], [cx - 34, y + 66], [cx + 34, y + 66]], "u-m")
    on = ->(k) { y - 4 - k * tilt }
    d.path("M#{cx - arm} #{on.(-1)}L#{cx + arm} #{on.(1)}", "p-t", :width => 6)
    n = d.s(38, 25)
    6.times { |i| k = -0.86 + (i % 3) * n * 1.06 / arm; d.rect(cx + k * arm - n / 2, on.(k) - 6 - n * (i / 3 + 1), n, n - 2, "u-o", 3) }
    4.times { |i| k = 0.7 + (i % 2) * n * 1.06 / arm; d.rect(cx + k * arm - n / 2, on.(k) - 6 - n * (i / 2 + 1), n, n - 2, "u-a", 3) }
    d.t(cx - arm * 0.72, on.(-0.72) - 2 * n - d.s(20, 18), ["Debt: 60", "Debt: 60"], "o-t", :mid)
    d.t(cx + arm * 0.76, on.(0.76) - 2 * n - d.s(20, 18), ["Equity: 40", "Equity: 40"], "a-t", :mid)
    d.t(cx, d.s(30, 18), ["1.5 on the left for every 1 on the right", "1.5 for every 1"], "t", :mid)
    d.line(d.s(100, 0), y + 66, d.w - d.s(100, 0), y + 66, "l")
    y + 72
  end

  # a dike that holds back the interest
  DRAWINGS["ratios/interest-coverage-ratio"] = lambda do |d|
    floor, u = d.s(236, 214), d.s(3.2, 2.9)
    a, b = d.s(330, 118), d.s(620, 228)
    crest = floor - 60 * u
    d.shape([[a, floor], [a + d.s(100, 34), crest], [b - d.s(120, 40), crest], [b, floor]], "u-a")
    sea = floor - 10 * u
    d.rect(0, sea, a + d.s(100, 34) * 10 / 60.0, 10 * u, "u-o", 0)
    d.curve((0..10).map { |i| [i * (a + 12) / 10.0, sea + (i.odd? ? 3 : -3)] }, "p-o")
    d.t((a + b) / 2 - 8, crest + d.s(100, 96), ["Operating|income: 60", "EBIT|60"], "t", :mid)
    d.t(d.s(20, 2), sea - 14, ["Interest: 10", "Interest: 10"], "o-t")
    x = d.s(250, 80)
    d.arrow(x, sea - d.s(34, 34), x, crest + 4, "m")
    d.line(x - 14, crest, a + d.s(100, 34), crest, "s-m thin")
    d.t(x - 12, crest + d.s(50, 40), ["Income can fall this far|before the dike is too low", "Room|to fall"], "m", :end)
    hx = d.s(740, 262)
    d.shape([[hx, floor - 40], [hx + 30, floor - 66], [hx + 60, floor - 40]], "u-m")
    d.rect(hx + 6, floor - 40, 48, 40, "f-m f-more", 1)
    d.t(hx + 30, floor - 78, ["The company", "Safe"], "m", :mid, :bold => false)
    d.line(a, floor, d.w, floor, "l")
    floor + 6
  end

  # a magnifying glass
  DRAWINGS["ratios/equity-multiplier"] = lambda do |d|
    floor = d.s(236, 206)
    d.person(d.s(170, 44), floor, d.s(92, 74), "u-o")
    d.t(d.s(170, 44), floor + 20, ["Equity: 100", "Equity: 100"], "o-t", :mid)
    cx, cy, r = d.s(520, 208), d.s(122, 104), d.s(108, 84)
    [[-0.5, 1], [0.5, 1]].each { |s, _| d.line(d.s(170, 44) + 20, floor - d.s(50, 40) + s * 60, cx - r * 0.86, cy + s * r * 1.0, "s-m thin") }
    d.circle(cx, cy, r, "f-a")
    d.person(cx, cy + d.s(92, 74), d.s(184, 148), "u-a")
    d.circle(cx, cy, r, "p-t f-none")
    d.path("M#{cx + r * 0.72} #{cy + r * 0.72}L#{cx + r * 1.22} #{cy + r * 1.22}", "p-m", :width => 13)
    d.t(cx + r + d.s(26, 0), d.s(cy - 10, floor + 20), ["Assets it works with: 200,|twice its own size", "Assets: 200"], "a-t", d.s(:start, :mid))
    floor + 28
  end

  # cash up, payments down, quarter by quarter
  DRAWINGS["ratios/debt-service-coverage-ratio"] = lambda do |d|
    mid, u, slot = d.s(118, 104), d.s(3.0, 2.5), d.w / 4.0
    4.times do |i|
      x, w = i * slot + slot * 0.2, slot * 0.6
      d.rect(x, mid - 25 * u, w, 25 * u - 1, "u-a", 4)
      d.t(x + w / 2, mid - 25 * u / 2 + 5, "+25", "t", :mid)
      d.rect(x, mid + 1, w, 5 * u, "u-o", 3)
      d.t(x + w / 2, mid + 5 * u + 18, i == 3 ? "" : "-5", "o-t", :mid)
      d.t(x + w / 2, 16, ["Quarter #{i + 1}", "Q#{i + 1}"], "m", :mid, :bold => false)
    end
    x, w = 3 * slot + slot * 0.2, slot * 0.6
    d.rect(x, mid + 2 + 5 * u, w, 30 * u, "f-o f-more", 3)
    d.t(x + w / 2, mid + 22 * u, ["Loan: -30", "-30"], "t", :mid)
    d.t(x + w / 2, mid + 4 * u + 2, "-5", "t", :mid) if d.big?
    d.line(0, mid, d.w, mid, "l")
    d.t(0, mid + d.s(70, 64), ["EBITDA of the year: 100", "EBITDA: 100"], "a-t")
    d.t(0, mid + d.s(94, 84), ["Interest and repayment: 50, most of it in the last quarter", "Interest and loan: 50"], "o-t")
    mid + 35 * u + 10
  end

  # a solar panel: what it costs and what it gives each year
  DRAWINGS["ratios/free-cash-flow-yield"] = lambda do |d|
    x, y, w, h = d.s(330, 74), d.s(70, 72), d.s(300, 190), d.s(130, 104)
    skew = d.s(70, 40)
    at = ->(a, b) { [x + a * w + (1 - b) * skew, y + b * h] }
    sx, sy = d.s(170, 34), d.s(56, 36)
    d.circle(sx, sy, d.s(30, 20), "o-t")
    8.times { |i| a = i * Math::PI / 4; r = d.s(40, 27); d.line(sx + r * Math.cos(a), sy + r * Math.sin(a), sx + r * 1.35 * Math.cos(a), sy + r * 1.35 * Math.sin(a), "s-o") }
    5.times { |c| 4.times { |r| d.shape([at.(c / 5.0 + 0.008, r / 4.0 + 0.015), at.((c + 1) / 5.0 - 0.008, r / 4.0 + 0.015), at.((c + 1) / 5.0 - 0.008, (r + 1) / 4.0 - 0.015), at.(c / 5.0 + 0.008, (r + 1) / 4.0 - 0.015)], "u-a") } }
    d.path("M#{x + w / 2} #{y + h}V#{y + h + 34}", "p-m", :width => 6)
    d.t(x + w / 2, y - 14, ["Price of all the shares: 100", "All shares: 100"], "a-t", :mid)
    ex, ey = d.s(760, 292), y + h + 20
    d.path("M#{x + w / 2 + 6} #{ey}H#{ex - d.s(34, 26)}", "p-o", :width => 3)
    d.circle(ex, ey, d.s(28, 21), "u-o")
    d.t(ex, ey + 7, "6", "t", :mid, :size => d.s(22, 16))
    d.t(ex, ey - d.s(56, 30), ["Free cash flow|a year", "A year"], "o-t", :mid)
    y + h + d.s(54, 46)
  end

  # eighteen months on a calendar
  DRAWINGS["ratios/net-debt-to-ebitda-ratio"] = lambda do |d|
    per, gap = d.s(12, 6), d.s(10, 8)
    w = (d.w - gap * (per - 1)) / per
    h = d.s(66, 48)
    names = %w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec]
    24.times do |i|
      x, y = (i % per) * (w + gap), 28 + (i / per) * (h + d.s(34, 10))
      on = i < 18
      d.rect(x, y, w, h, on ? "f-a f-more" : "off", 5)
      d.rect(x, y, w, d.s(16, 12), i == 17 ? "u-o" : on ? "u-a" : "u-m", 4)
      d.t(x + w / 2, y + h - d.s(18, 12), names[i % 12], on ? "t" : "m", :mid, :bold => false)
      d.path("M#{x + w * 0.24} #{y + h * 0.42}L#{x + w * 0.76} #{y + h * 0.88}M#{x + w * 0.76} #{y + h * 0.42}L#{x + w * 0.24} #{y + h * 0.88}", "p-a", :width => 1.2) if on
    end
    d.t(0, 16, ["Year 1: a full year of EBITDA goes to the net debt of 150", "Months of EBITDA to repay 150"], "a-t")
    d.t(0, 28 + h + 24, ["Year 2: and half of the next", ""], "a-t") if d.big?
    b = 28 + d.s(2, 4) * (h + d.s(34, 10)) - d.s(34, 10)
    d.t(d.big? ? 6 * (w + gap) : d.w, b + (d.big? ? -h - 10 : 20), ["Free of net debt", "Debt free after 18 months"], "o-t", d.s(:start, :end))
    b + d.s(6, 28)
  end

  # a jigsaw with three of ten pieces in place
  DRAWINGS["ratios/cash-flow-coverage-ratio"] = lambda do |d|
    s = d.s(92, 62)
    x0, y0 = d.s(110, 6), 30
    piece = lambda do |c, r, cls, dx = 0, dy = 0|
      x, y, k = x0 + c * s + dx, y0 + r * s + dy, s * 0.17
      o = +"M#{x} #{y}H#{x + s}"
      o << (c < 4 ? "V#{y + s * 0.36}a#{k} #{k} 0 1 1 0 #{s * 0.28}V#{y + s}" : "V#{y + s}")
      o << "H#{x}"
      o << (c.positive? ? "V#{y + s * 0.64}a#{k} #{k} 0 1 0 0 #{-s * 0.28}V#{y}Z" : "V#{y}Z")
      d.path(o, cls)
    end
    10.times { |i| piece.(i % 5, i / 5, i < 3 ? "u-o" : "g") }
    3.times { |i| d.t(x0 + (i % 5 + 0.45) * s, y0 + s * 0.55, "10", "t", :mid) }
    d.t(x0, 16, ["The whole puzzle: 100 of debt", "Whole puzzle: 100 of debt"], "a-t")
    d.t(x0, y0 + 2 * s + 24, ["One year of operating cash flow lays 3 pieces of the 10", "One year of cash: 3 pieces of 10"], "o-t")
    y0 + 2 * s + 32
  end

  # a plank over a river
  DRAWINGS["ratios/capex-coverage-ratio"] = lambda do |d|
    u = d.s(5.0, 2.3)
    x, y = (d.w - 80 * u) / 2, d.s(86, 84)
    h = d.s(130, 108)
    d.shape([[0, y], [x, y], [x + 12, y + h], [0, y + h]], "u-m")
    d.shape([[x + 80 * u, y], [d.w, y], [d.w, y + h], [x + 80 * u - 12, y + h]], "u-m")
    3.times { |i| yy = y + h * (0.56 + i * 0.17); d.curve((0..8).map { |k| [x + 12 + k * (80 * u - 24) / 8.0, yy + (k.odd? ? 4 : -4)] }, i.zero? ? "p-a" : "b-a") }
    d.rect(x - 20 * u, y - d.s(16, 13), 120 * u, d.s(16, 13), "u-a", 3)
    11.times { |i| d.line(x - 20 * u + (i + 1) * 10 * u, y - d.s(16, 13), x - 20 * u + (i + 1) * 10 * u, y, "inner") }
    d.person(d.w / 2.0, y - d.s(16, 13), d.s(50, 42), "t")
    d.t(x - 20 * u, y - d.s(32, 28), ["Cash from operations: 120", "Cash: 120"], "a-t")
    d.arrow(d.w / 2.0, y + d.s(34, 30), x + 6, y + d.s(34, 30), "o")
    d.arrow(d.w / 2.0, y + d.s(34, 30), x + 80 * u - 6, y + d.s(34, 30), "o")
    d.t(d.w / 2.0, y + d.s(28, 25), ["Capital expenditure: 80", "Capex: 80"], "o-t", :mid)
    y + h + 4
  end

  # a jug that fills two glasses to the last drop
  DRAWINGS["ratios/capex-dividend-coverage-ratio"] = lambda do |d|
    floor = d.s(250, 226)
    jx, jw, jh = d.s(200, 6), d.s(150, 92), d.s(170, 140)
    d.path("M#{jx} #{floor - jh}L#{jx + 10} #{floor}H#{jx + jw - 10}L#{jx + jw} #{floor - jh}L#{jx + jw + 22} #{floor - jh - 14}", "p-t", :width => 3)
    d.path("M#{jx} #{floor - jh * 0.8}C#{jx - 50} #{floor - jh * 0.9} #{jx - 44} #{floor - jh * 0.2} #{jx + 7} #{floor - jh * 0.25}", "p-t", :width => 3) if d.big?
    d.rect(jx + 5, floor - jh * 0.86, jw - 10, jh * 0.86 - 2, "g", 4)
    d.t(jx + jw / 2, floor - jh * 0.5, ["Was 120,|now empty", "Was 120,|now empty"], "a-t", :mid)
    [["Capital expenditure: 60", "Capex: 60"], ["Dividends: 60", "Dividends: 60"]].each_with_index do |label, i|
      x, w, h = d.s(470, 122) + i * d.s(200, 112), d.s(110, 88), d.s(150, 122)
      d.shape([[x + 3, floor - h + 5], [x + w - 3, floor - h + 5], [x + w - 13, floor - 3], [x + 13, floor - 3]], i.zero? ? "u-o" : "f-o f-more")
      d.path("M#{x} #{floor - h}L#{x + 10} #{floor}H#{x + w - 10}L#{x + w} #{floor - h}", "p-t", :width => 3)
      d.t(x + w / 2, floor - h / 2, "60", "t", :mid, :size => d.s(22, 17))
      d.t(x + w / 2, floor + 22, label, "o-t", :mid)
    end
    d.t(jx + jw / 2, floor + 22, ["Cash from operations", "Cash"], "a-t", :mid)
    d.line(jx, floor + 2, d.w - d.s(150, 0), floor + 2, "l")
    floor + 30
  end

  # a brick wall
  DRAWINGS["ratios/debt-to-capital-ratio"] = lambda do |d|
    x0, w, h = d.s(200, 24), d.s(96, 56), d.s(40, 34)
    laid = 0
    5.times do |r|
      off = r.odd? ? w / 2 : 0
      4.times do |c|
        y = 24 + (4 - r) * (h + 4)
        d.rect(x0 + off + c * (w + 4), y, w, h, laid < 8 ? "u-o" : "u-a", 2)
        laid += 1
      end
    end
    yy = ->(r) { 24 + (4 - r) * (h + 4) }
    x = x0 + 4.5 * (w + 4) + d.s(24, 4)
    d.t(x, yy.(3) + h * 0.6, ["Shareholders laid 12 bricks of 5: 60", "Equity|60"], "a-t")
    d.t(x, yy.(0) + h * 0.1, ["Lenders laid the first 8 bricks: 40", "Debt|40"], "o-t")
    d.line(x0 - 20, yy.(0) + h + 3, x0 + 4.5 * (w + 4) + 16, yy.(0) + h + 3, "l")
    yy.(0) + h + 8
  end

  # a queue at the counter
  DRAWINGS["ratios/preferred-dividend-coverage-ratio"] = lambda do |d|
    floor = d.s(226, 214)
    cw = d.s(230, 112)
    d.rect(0, floor - d.s(80, 74), cw, d.s(80, 74), "u-a", 5)
    d.rect(-0, floor - d.s(92, 86), cw + 12, 14, "u-a", 3)
    d.t(cw / 2, floor - d.s(36, 34), ["Net income: 200", "Income: 200"], "t", :mid)
    d.pile(cw * 0.3, floor - d.s(92, 86), 7, d.s(54, 34), "f-a f-more", :thick => 8)
    d.pile(cw * 0.72, floor - d.s(92, 86), 6, d.s(54, 34), "f-a f-more", :thick => 8)
    d.person(cw + d.s(80, 44), floor, d.s(120, 96), "u-o")
    d.circle(cw + d.s(34, 20), floor - d.s(60, 54), d.s(13, 10), "u-o")
    d.t(cw + d.s(34, 20), floor - d.s(55, 50), "10", "t", :mid, :size => d.s(12, 10))
    d.t(cw + d.s(80, 44), floor - d.s(134, 108), ["Preferred: first in line, 10", "Preferred|first: 10"].then { |a, b| d.s(a, b) }, "o-t", :mid) if d.big?
    d.t(cw + 20, floor - d.s(134, 118), "Preferred: 10", "o-t") unless d.big?
    n = d.s(6, 4)
    n.times { |i| d.person(cw + d.s(230, 98) + i * d.s(74, 36), floor, d.s(104, 80), "u-m") }
    d.t(d.w, floor - d.s(122, 96), ["Ordinary shareholders wait for the 190 that is left", "Then the rest: 190"], "m", :end)
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # interest runs up every day and is paid in steps
  DRAWINGS["ratios/interest-paid-to-interest-expense-ratio"] = lambda do |d|
    top, h, w = 22, d.s(210, 180), d.w - d.s(200, 84)
    x, y = ->(v) { v * w / 12.0 }, ->(v) { top + h - v * h / 100.0 }
    steps = [[0, 0], [3, 0], [3, 30], [6, 30], [6, 60], [9, 60], [9, 90], [12, 90]].map { |a, b| [x.(a), y.(b)] }
    d.shape([[x.(0), y.(0)], [x.(12), y.(100)]] + steps.reverse, "f-a")
    d.path(d.poly([[x.(0), y.(0)], [x.(12), y.(100)]]), "p-a", :width => 3)
    d.path(d.poly(steps), "p-o", :width => 3)
    [3, 6, 9].each { |m| d.circle(x.(m), y.(m * 10), 6, "o-t"); d.t(x.(m) + 10, y.(m * 10 - 12), "30", "o-t") }
    d.t(w + 12, y.(100) + 5, ["Interest expense: 100", "Expense|100"], "a-t")
    d.t(w + 12, y.(90) + d.s(12, 26), ["Interest paid: 90", "Paid|90"], "o-t")
    %w[March June September December].each_with_index { |m, i| d.t(x.((i + 1) * 3), top + h + 20, [m, m[0, 3]], "m", i == 3 ? :end : :mid, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  # basins that fill one after the other
  DRAWINGS["ratios/asset-coverage-ratio"] = lambda do |d|
    w, h = d.s(210, 108), d.s(62, 54)
    d.rect(0, 8, d.s(150, 92), 26, "u-a", 3)
    d.t(d.s(75, 46), 26, ["Assets: 300", "Assets 300"], "t", :mid, :size => d.s(15, 11))
    [[["Suppliers and|others: 100", "Others|100"], "u-m", "t"], [["Lenders: 100", "Lenders|100"], "u-o", "t"], [["Left over: 100,|a second time the debt", "Left over|100"], "f-a f-more", "a-t"]].each_with_index do |(label, cls, _), i|
      x, y = d.s(120, 6) + i * d.s(262, 112), 64 + i * d.s(52, 50)
      px = i.zero? ? x + d.s(30, 16) : x - d.s(262, 112) + w
      py = i.zero? ? 34 : y - d.s(52, 50) + 5
      d.path("M#{px} #{py}C#{px + d.s(50, 12)} #{py} #{x + d.s(30, 16)} #{py + 6} #{x + d.s(30, 16)} #{y + h - 4}", "p-a", :width => d.s(12, 7) - i * 2)
      d.shape([[x + 4, y + 6], [x + w - 4, y + 6], [x + w - 13, y + h - 3], [x + 13, y + h - 3]], cls)
      d.path("M#{x} #{y}L#{x + 10} #{y + h}H#{x + w - 10}L#{x + w} #{y}", "p-t", :width => 3)
      d.t(x + w / 2 + d.s(14, 10), y + d.s(30, 25), label, "t", :mid, :size => d.s(14, 11))
    end
    64 + 2 * d.s(52, 50) + h + 8
  end

  # a mountain with a camp for every year
  DRAWINGS["ratios/gross-debt-to-ebitda-ratio"] = lambda do |d|
    floor, h, cx = d.s(262, 230), d.s(230, 196), d.s(480, 178)
    d.shape([[cx - d.s(300, 172), floor], [cx - d.s(190, 104), floor - h * 0.42], [cx - d.s(130, 74), floor - h * 0.38], [cx, floor - h], [cx + d.s(90, 46), floor - h * 0.62], [cx + d.s(130, 72), floor - h * 0.66], [cx + d.s(300, 160), floor]], "f-o")
    d.shape([[cx - d.s(43, 25), floor - h * 0.795], [cx, floor - h], [cx + d.s(43, 22), floor - h * 0.82], [cx + 14, floor - h * 0.76], [cx - 8, floor - h * 0.84]], "u-o")
    path = [[cx - d.s(270, 150), floor], [cx - d.s(120, 60), floor - h * 0.2], [cx - d.s(170, 96), floor - h * 0.333], [cx + d.s(30, 10), floor - h * 0.5], [cx - d.s(40, 26), floor - h * 0.667], [cx + d.s(22, 10), floor - h * 0.82], [cx, floor - h]]
    d.curve(path, "p-a p-dash", :width => 2.5)
    [[2, ["Year 1: 100", "1"]], [4, ["Year 2: 200", "2"]], [6, ["Year 3: 300, all debt repaid", "Year 3: 300"]]].each do |i, label|
      x, y = path[i]
      d.shape([[x, y - 22], [x + 18, y - 15], [x, y - 8]], "a-t")
      d.line(x, y, x, y - 22, "s-a")
      d.t(x - 10, y - 10, label, "a-t", :end)
    end
    d.t(d.s(680, 256), d.s(60, 60), ["Total debt: 300 high|EBITDA: a climb of 100 a year", "Climbs 100|a year"], "o-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # nine shields for one arrow
  DRAWINGS["ratios/ebitda-interest-coverage"] = lambda do |d|
    n, s = 9, d.s(66, 26)
    y = d.s(48, 60)
    h = d.s(130, 84)
    x0 = d.s(236, 74)
    n.times do |i|
      x = x0 + i * (s + d.s(8, 3))
      d.path("M#{x} #{y}H#{x + s}V#{y + h * 0.5}C#{x + s} #{y + h * 0.8} #{x + s * 0.7} #{y + h * 0.92} #{x + s / 2} #{y + h}C#{x + s * 0.3} #{y + h * 0.92} #{x} #{y + h * 0.8} #{x} #{y + h * 0.5}Z", i.zero? ? "u-a" : "f-a f-more")
      d.t(x + s / 2, y + h * 0.48, "10", "t", :mid, :size => d.s(16, 11))
    end
    d.path("M0 #{y + h * 0.4}H#{x0 - 14}", "p-o", :width => 4)
    d.head(x0 - 3, y + h * 0.4, 0, "o-t", d.s(11, 8))
    [0, 12, 24].each { |k| d.path("M#{k} #{y + h * 0.4}l-8 -10M#{k} #{y + h * 0.4}l-8 10", "p-o") } if d.big?
    d.t(d.s(20, 0), y + h * 0.4 - d.s(18, 14), ["Interest: 10", "Interest|10"].then { |a, b| d.s(a, "Interest") }, "o-t")
    d.t(d.w - 6, y - 16, ["EBITDA: 90, nine shields of 10", "EBITDA: 90, nine shields"], "a-t", :end)
    d.t(x0, y + h + 22, ["One is enough, eight are spare", "Eight are spare"], "m", :start, :bold => false)
    y + h + 28
  end

  # a sliced loaf of bread: first the slices for investment, then the interest
  DRAWINGS["ratios/ebitda-minus-capex-interest-coverage"] = lambda do |d|
    per, s = d.s(15, 8), d.s(46, 38)
    h, row = s * 1.12, s * 1.12 + 40
    top = 32
    15.times do |i|
      late = i >= 8
      x = (i % per) * (s + 3.5) + (d.big? && late ? 34 : 0)
      y = top + (i / per) * row
      cls = i < 8 ? "off" : i == 8 ? "u-o" : "u-a"
      d.path("M#{x + s * 0.1} #{y + h}V#{y + h * 0.48}A#{s * 0.24} #{s * 0.24} 0 0 1 #{x + s * 0.2} #{y}H#{x + s * 0.8}A#{s * 0.24} #{s * 0.24} 0 0 1 #{x + s * 0.9} #{y + h * 0.48}V#{y + h}Z", cls)
      d.t(x + s / 2, y + h * 0.62, "10", i < 8 ? "m" : "t", :mid, :size => d.s(14, 12))
    end
    a = d.s(8 * (s + 3.5) + 34, 0)
    y = d.s(top, top + row)
    d.t(0, top - 14, ["EBITDA of 150: 80 is cut off for capital expenditure", "EBITDA 150: capex takes 80"], "m")
    d.t(a, y - 14, ["Left: 70", "Left: 70"], "a-t")
    d.t(a, y + h + 22, ["One slice pays the interest of 10", "One slice pays the interest of 10"], "o-t")
    y + h + 30
  end

  # three streams that meet before the interest is tapped
  DRAWINGS["ratios/cash-interest-coverage"] = lambda do |d|
    u = d.s(1.3, 1.1)
    mid, mx = d.s(130, 122), d.s(440, 170)
    flows = [[20, d.s(26, 24), ["Taxes added back: 20", "Taxes: 20"]], [60, mid, ["Operating cash flow: 60", "Cash flow: 60"]], [20, d.s(234, 212), ["Interest added back: 20", "Interest: 20"]]]
    at = mid - 50 * u
    flows.each_with_index do |(v, y, label), i|
      t = v * u
      d.path("M0 #{y - t / 2}C#{mx * 0.6} #{y - t / 2} #{mx * 0.5} #{at} #{mx} #{at}V#{at + t}C#{mx * 0.5} #{at + t} #{mx * 0.6} #{y + t / 2} 0 #{y + t / 2}Z", i == 1 ? "u-a" : "f-a f-more")
      d.t(6, y + 5, label)
      at += t
    end
    d.rect(mx, mid - 50 * u, d.w - mx, 80 * u, "u-a", 0)
    ex = d.w - d.s(220, 60)
    d.path("M#{mx} #{mid + 30 * u}H#{ex - 30}C#{ex} #{mid + 30 * u} #{ex} #{mid + 60 * u} #{ex} #{mid + 80 * u}H#{ex - 20 * u}C#{ex - 20 * u} #{mid + 60 * u} #{ex - 40} #{mid + 50 * u} #{ex - 56} #{mid + 50 * u}H#{mx}Z", "u-o")
    d.t(mx + d.s(30, 8), mid - 10 * u, ["Cash before interest and tax: 100", "Together: 100"])
    d.t(ex + 14, mid + 72 * u, ["Interest paid: 20", "Paid|20"], "o-t")
    mid + 80 * u + 8
  end

  # a snow plough on the road out of debt
  DRAWINGS["ratios/funds-from-operations-to-debt"] = lambda do |d|
    y, h = d.s(120, 112), d.s(76, 62)
    m = d.w * 0.3
    d.rect(0, y, d.w, h, "u-m", 0)
    10.times { |i| d.rect(i * d.w / 10.0 + d.w * 0.03, y + h / 2 - 2, d.w * 0.04, 4, i < 3 ? "t" : "off", 0) }
    pts = (0..14).map { |i| [m + 20 + i * (d.w - m - 20) / 14.0, y - 14 - (i.odd? ? 9 : 0)] }
    d.curve([[m + 10, y + h]] + pts + [[d.w, y + h]], "bg", :close => "Z")
    d.curve([[m + 10, y + h]] + pts + [[d.w, y + h]], "f-a f-more", :close => "Z")
    bw, bh = d.s(110, 62), d.s(56, 40)
    d.rect(m - bw - 6, y + h / 2 - bh - 4, bw * 0.62, bh, "u-o", 5)
    d.rect(m - bw * 0.42, y + h / 2 - bh * 0.62 - 4, bw * 0.34, bh * 0.62, "u-o", 4)
    d.rect(m - bw * 0.36, y + h / 2 - bh * 0.54 - 4, bw * 0.17, bh * 0.24, "bg", 2)
    [m - bw * 0.8, m - bw * 0.25].each { |x| d.circle(x, y + h / 2 - 2, d.s(12, 8), "bg"); d.circle(x, y + h / 2 - 2, d.s(12, 8), "u-m") }
    d.path("M#{m + 2} #{y + h / 2 - bh * 0.7}Q#{m - 8} #{y + h / 2 - 8} #{m + 14} #{y + h / 2 + 6}", "p-o", :width => 5)
    d.t(0, y - d.s(40, 38), ["Cleared in one year: 30", "One year:|30 cleared"], "o-t")
    d.t(d.w, y - d.s(40, 38), ["Total debt: 100, the whole road", "Debt: 100, the road"], "a-t", :end)
    y + h + 6
  end

  # a chest of drawers, with only the last one for the lenders
  DRAWINGS["ratios/discretionary-cash-flow-to-debt"] = lambda do |d|
    x, w, u = d.s(240, 4), d.s(330, 210), d.s(2.3, 2.0)
    y = 26
    d.t(x, 16, "Operating cash flow: 100", "a-t")
    [[40, "Capital expenditure: 40", "f-a f-more"], [20, "Dividends: 20", "f-a f-more"], [10, "Buybacks: 10", "f-a f-more"], [30, "Left: 30", "u-o"]].each_with_index do |(v, label, cls), i|
      h = v * u
      out = i == 3 ? d.s(26, 14) : 0
      d.rect(x + out, y + 2, w, h - 4, "bg", 4)
      d.rect(x + out, y + 2, w, h - 4, cls, 4)
      d.rect(x + out + w - 46, y + h / 2 - 2, 26, 4, "t", 2)
      d.t(x + out + 16, y + h / 2 + 5, label)
            y += h
    end
    d.path("M#{x} 26V#{y}M#{x + w} 26V#{y - 30 * u}", "p-m", :width => 3)
    d.t(x + w + d.s(44, 28), y - 30 * u + d.s(30, 28), ["Against 150 of debt,|a fifth of it", "For 150|of debt"], "o-t")
    y + 6
  end

  # a half moon
  DRAWINGS["ratios/free-operating-cash-flow-to-debt-ratio"] = lambda do |d|
    r = d.s(108, 90)
    cx, cy = d.s(420, 130), r + 10
    rnd = Random.new(4)
    40.times { x, y = rnd.rand * d.w, rnd.rand * (2 * r + 20); d.circle(x, y, rnd.rand * 1.2 + 0.6, "m") if Math.hypot(x - cx, y - cy) > r + 14 && x < (d.big? ? d.w : 232) && !(d.big? && x > cx + r && (y - cy).abs < 60) }
    d.circle(cx, cy, r, "f-m")
    d.path("M#{cx} #{cy - r}A#{r} #{r} 0 0 1 #{cx} #{cy + r}Z", "u-o")
    [[-0.5, -0.3, 0.13], [-0.35, 0.4, 0.18], [-0.7, 0.2, 0.08], [0.4, -0.45, 0.12], [0.55, 0.2, 0.17], [0.25, 0.65, 0.08]].each { |a, b, s| d.circle(cx + a * r, cy + b * r, s * r, a.positive? ? "bg-soft f-m f-more" : "f-m f-more") }
    d.t(cx + r + d.s(24, 10), cy - d.s(12, 30), ["Lit: 60 of free operating cash flow", "Lit: 60 of|free cash"], "o-t")
    d.t(cx + r + d.s(24, 10), cy + d.s(16, 20), ["The full moon: 120 of debt", "Full moon:|120 of debt"], "a-t")
    2 * r + 20
  end

  # five loans by the year they end
  DRAWINGS["ratios/short-term-debt-ratio"] = lambda do |d|
    left, top, row = d.s(110, 54), 30, d.s(36, 32)
    u = (d.w - left - d.s(40, 12)) / 10.0
    [1, 3, 5, 7, 10].each_with_index do |v, i|
      y = top + i * row
      cls = i.zero? ? "u-o" : "u-a"
      d.t(0, y + row / 2 + 2, ["Loan of 20", "20"], i.zero? ? "o-t" : "a-t")
      d.rect(left, y + 4, v * u, row - 12, cls, 3)
      d.shape([[left + v * u, y], [left + v * u + 9, y + row / 2 - 2], [left + v * u, y + row - 4], [left + v * u - 9, y + row / 2 - 2]], i.zero? ? "o-t" : "a-t")
    end
    b = top + 5 * row
    d.rect(left, top - 8, u, 5 * row + 8, "f-o", 0)
    d.t(left, 14, ["Due within a year: 20 of 100", "Within a year: 20 of 100"], "o-t")
    [0, 2, 4, 6, 8, 10].each { |v| d.t(left + v * u, b + 18, v.zero? ? "Now" : [v == 10 ? "10 years" : v.to_s, v.to_s], "m", v == 10 ? :end : :mid, :bold => false) }
    d.line(left, b, d.w, b, "l")
    b + 24
  end

  # a cake in layers
  DRAWINGS["ratios/debt-to-enterprise-value-ratio"] = lambda do |d|
    cx, rx, ry = d.s(410, 122), d.s(190, 116), d.s(30, 20)
    top, h = d.s(56, 52), d.s(180, 158)
    cut = top + h * 0.8
    layer = ->(y1, y2, cls) { d.path("M#{cx - rx} #{y1}A#{rx} #{ry} 0 0 0 #{cx + rx} #{y1}V#{y2}A#{rx} #{ry} 0 0 1 #{cx - rx} #{y2}Z", cls) }
    layer.(top, cut - 2, "u-a")
    layer.(cut, top + h, "u-o")
    d.out << %(<ellipse cx="#{cx}" cy="#{top}" rx="#{rx}" ry="#{ry}" class="f-a f-more"/>)
    d.path("M#{cx - rx} #{top}C#{cx - rx * 0.9} #{top + 40} #{cx - rx * 0.7} #{top + 8} #{cx - rx * 0.6} #{top + 34}S#{cx - rx * 0.3} #{top + 24} #{cx - rx * 0.2} #{top + 52}S#{cx + rx * 0.2} #{top + 26} #{cx + rx * 0.3} #{top + 48}S#{cx + rx * 0.7} #{top + 16} #{cx + rx * 0.75} #{top + 36}S#{cx + rx * 0.95} #{top + 14} #{cx + rx} #{top}", "b-a", :width => 2)
    d.rect(cx - 4, top - 42, 8, 40, "a-t", 2)
    d.circle(cx, top - 48, 5, "o-t")
    d.t(cx, top + h * 0.56, ["Value of the shares: 240", "Shares: 240"], "t", :mid)
    d.t(cx, cut + ry + d.s(12, 10), "Debt: 60", "t", :mid)
    d.t(cx + rx + 24, d.s(top + h * 0.5, top + 40), ["Enterprise value: 300,|the whole cake", "Enterprise|value: 300"], "a-t")
    top + h + ry + 6
  end

  # a lever with a short and a long arm
  DRAWINGS["ratios/degree-of-operating-leverage-dol"] = lambda do |d|
    px, y = d.s(300, 100), d.s(150, 142)
    a, b = d.s(200, 72), d.s(480, 196)
    rise = d.s(120, 92)
    d.shape([[px, y], [px - 30, y + 60], [px + 30, y + 60]], "u-m")
    d.t(px, y + 80, ["Pivot: the fixed costs", "Fixed costs"], "m", :mid)
    d.path("M#{px - a} #{y - 4}H#{px + b}", "p-m p-dash", :width => 3)
    d.path("M#{px - a} #{y - 4 + rise * a / b}L#{px + b} #{y - 4 - rise}", "p-t", :width => 6)
    d.arrow(px - a + 6, y - d.s(70, 52), px - a + 6, y - 4 + rise * a / b - 10, "a")
    d.t(px - a + d.s(22, 0), y - d.s(62, 64), ["Revenue|+10%", "Revenue +10%"], "a-t")
    d.arrow(px + b, y - 8, px + b, y - rise + 8, "o")
    d.t(px + b - d.s(30, 12), y - rise - d.s(10, 14), ["Operating income +30%", "Income +30%"], "o-t", :end)
    y + 88
  end

  # earnings per share with and without debt
  DRAWINGS["ratios/degree-of-financial-leverage-dfl"] = lambda do |d|
    top, h, left, w = 30, d.s(214, 184), 0, d.w - d.s(190, 6)
    x = ->(v) { left + (v - 50) * w / 100.0 }
    y = ->(v) { top + h - v * h / 100.0 }
    a, b = [[50, 25], [150, 75]], [[50, 0], [150, 100]]
    at = ->(l) { l.map { |m, n| [x.(m), y.(n)] } }
    d.shape(at.([[100, 50], [150, 75], [150, 100]]), "f-o")
    d.shape(at.([[50, 25], [50, 0], [100, 50]]), "f-a")
    d.path(d.poly(at.(a)), "p-a", :width => 3)
    d.path(d.poly(at.(b)), "p-o", :width => 3)
    [[100, 50], [110, 60]].each { |m, n| d.circle(x.(m), y.(n), 6, "o-t") }
    d.t(x.(100) - 14, y.(50) - 8, ["Net income: 50", "50"], "o-t", :end)
    d.t(x.(110) - 10, y.(60) - 14, ["+20%, to 60", "60"], "o-t", :end)
    d.big? ? d.t(w + 12, y.(100) + 5, "With debt", "o-t") : d.t(x.(134), y.(96), "With debt", "o-t", :end)
    d.big? ? d.t(w + 12, y.(75) + 5, "Same shares,|half the business", "a-t") : d.t(d.w, y.(54), "Without", "a-t", :end)
    [[50, "50", :start], [100, "100", :mid], [110, "110", :start], [150, "150", :end]].each { |v, l, k| d.t(x.(v) + (v == 110 ? -6 : 0), top + h + 18, l, "m", k, :bold => false) }
    d.t(d.w, top + h + 36, "Operating income", "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    d.t(0, 14, "Net income")
    top + h + 42
  end

  # dominoes that grow
  DRAWINGS["ratios/degree-of-total-leverage-dtl"] = lambda do |d|
    floor, u = d.s(246, 222), d.s(10.4, 9.0)
    [[10, ["Revenue", "Revenue"], "a", 0.12], [15, ["Operating income", "Operating"], "a", 0.42], [20, ["Net income", "Net income"], "o", 0.76]].each_with_index do |(v, label, c, at), i|
      x, h, w = at * d.w, v * u, d.s(26, 15) + i * d.s(8, 5)
      d.out << %(<g transform="rotate(#{[24, 16, 7][i]} #{x + w} #{floor})">)
      d.rect(x, floor - h, w, h, "u-#{c}", 4)
      d.line(x + 4, floor - h / 2, x + w - 4, floor - h / 2, "inner")
      d.circle(x + w / 2, floor - h * 0.75, d.s(5, 3), "t")
      d.circle(x + w / 2, floor - h * 0.25, d.s(5, 3), "t")
      d.out << "</g>"
      d.t(x + w / 2, floor + 22, label, "#{c}-t", :mid)
      d.t(x + w / 2, floor + 42, ["+10%", "+15%", "+20%"][i], "#{c}-t", :mid)
    end
    [[0.29, ["fixed costs|push harder", "fixed|costs"]], [0.6, ["interest pushes|once more", "interest"]]].each { |x, l| d.t((x + d.s(0.02, 0.02)) * d.w, floor - d.s(32, 34), l, "m", :mid, :bold => false) }
    d.line(0, floor, d.w, floor, "l")
    floor + 48
  end

  # tug of war
  DRAWINGS["ratios/net-debt-to-equity-ratio"] = lambda do |d|
    floor, h = d.s(196, 176), d.s(110, 76)
    cx = d.s(440, 180)
    y = floor - h * 0.42
    d.path("M#{d.s(60, 4)} #{y}H#{d.w - d.s(60, 4)}", "p-m", :width => 5)
    step = d.s(92, 44)
    3.times { |i| d.person(cx - d.s(110, 46) - i * step, floor, h, "u-o") }
    2.times { |i| d.person(cx + d.s(160, 52) + i * step, floor, h, "u-a") }
    d.line(cx + 20, floor - h * 1.2, cx + 20, floor + 8, "s-m dash")
    d.shape([[cx - d.s(24, 12), y], [cx - d.s(8, 2), y + 26], [cx - d.s(40, 22), y + 26]], "o-t")
    d.t(cx - d.s(110, 46) - step, floor - h - d.s(20, 16), ["Net debt: 150", "Net debt: 150"], "o-t", :mid)
    d.t(cx + d.s(160, 52) + step / 2, floor - h - d.s(20, 16), ["Equity: 100", "Equity: 100"], "a-t", :mid)
    d.t(cx - d.s(110, 46) - step, floor + 24, ["180 of debt, with 30 of cash off the rope", "180 less 30 of cash"], "m", :mid, :bold => false)
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # things on a shelf, some of which you cannot hold
  DRAWINGS["ratios/intangibles-to-total-assets-ratio"] = lambda do |d|
    per = 5
    slot, sh = d.w / per.to_f, d.s(106, 88)
    shapes = %w[box drum van box tall glow glow drum glow glow]
    10.times do |i|
      cx, floor = (i % per + 0.5) * slot, 22 + (i / per + 1) * sh
      k = d.s(1.0, 0.72)
      ghost = shapes[i] == "glow"
      case shapes[i]
      when "box" then d.rect(cx - 36 * k, floor - 58 * k, 72 * k, 58 * k, "u-a", 3); d.line(cx, floor - 58 * k, cx, floor - 36 * k, "inner")
      when "drum" then d.rect(cx - 26 * k, floor - 66 * k, 52 * k, 66 * k, "u-a", 12); d.line(cx - 26 * k, floor - 44 * k, cx + 26 * k, floor - 44 * k, "inner"); d.line(cx - 26 * k, floor - 22 * k, cx + 26 * k, floor - 22 * k, "inner")
      when "van" then d.rect(cx - 44 * k, floor - 56 * k, 56 * k, 44 * k, "u-a", 3); d.rect(cx + 14 * k, floor - 42 * k, 28 * k, 30 * k, "u-a", 4); [-24, 24].each { |a| d.circle(cx + a * k, floor - 9 * k, 9 * k, "u-m") }
      when "tall" then d.rect(cx - 20 * k, floor - 76 * k, 40 * k, 76 * k, "u-a", 3); 3.times { |r| d.rect(cx - 12 * k, floor - (66 - r * 20) * k, 24 * k, 10 * k, "bg", 1) }
      else
        d.circle(cx, floor - 44 * k, 24 * k, "d f-none")
        d.rect(cx - 9 * k, floor - 20 * k, 18 * k, 12 * k, "d f-none", 2)
        8.times { |a| t = a * Math::PI / 4; d.line(cx + 31 * k * Math.cos(t), floor - 44 * k + 31 * k * Math.sin(t), cx + 38 * k * Math.cos(t), floor - 44 * k + 38 * k * Math.sin(t), "s-o") if t < 0.1 || t > 3.1 }
      end
      d.t(cx, floor - 40 * k, "10", ghost ? "o-t" : "t", :mid, :size => d.s(13, 10)) if ghost
      d.line(0, floor + 1, d.w, floor + 1, "l") if (i % per).zero?
    end
    d.t(0, 12, ["Things you can hold: 60", "Solid: 60"], "a-t")
    d.t(d.w, 12, ["Goodwill, patents and brands: 40", "Goodwill, patents: 40"], "o-t", :end)
    22 + 2 * sh + 6
  end

  # layers of ground
  DRAWINGS["ratios/long-term-debt-to-capitalization-ratio"] = lambda do |d|
    top, h = d.s(58, 56), d.s(200, 176)
    wavy = ->(y, k) { (0..12).map { |i| [i * d.w / 12.0, y + Math.sin(i * k) * 5] } }
    a, b, c, e = top, top + h * 0.13, top + h * 0.48, top + h
    [[a, b, "f-m"], [b, c, "u-a"], [c, e, "u-o"]].each_with_index { |(y1, y2, cls), i| lo = i == 2 ? [[0, y2], [d.w, y2]] : wavy.(y2 - 2, 1.3 + i * 0.4); up = i.zero? ? wavy.(y1, 0.9) : wavy.(y1 + 1, 1.3 + (i - 1) * 0.4); d.shape(up + lo.reverse, cls) }
    14.times { |i| x = (i * 0.071 + 0.03) * d.w; d.line(x, c + h * (0.12 + (i * 7 % 5) * 0.08), x + d.s(26, 12), c + h * (0.12 + (i * 7 % 5) * 0.08), "inner") }
    tx = d.w * d.s(0.8, 0.86)
    d.line(tx, a + 4, tx, a - 26, "s-m")
    d.circle(tx, a - 36, d.s(16, 14), "u-m")
    d.t(16, a - 12, ["On the surface: short-term debt, washed away within a year and not counted", "Short-term debt: not counted"], "m", :start, :bold => false)
    d.t(16, (b + c) / 2 + 8, "Equity: 40")
    d.t(16, (c + e) / 2 + 8, ["Long-term debt: 60, the deep layer", "Long-term debt: 60"])
    e + 4
  end

  # a debt that stands still under a market value that does not
  DRAWINGS["ratios/debt-to-market-cap-ratio"] = lambda do |d|
    rnd = Random.new(11)
    v = [150.0]
    59.times { |i| v << v.last + (100 - 150) / 59.0 + (rnd.rand - 0.5) * 16 + (i == 24 ? 14 : 0) - (i == 40 ? 14 : 0) }
    k = (100 - v.last) / 59.0
    v = v.each_with_index.map { |a, i| a + k * i }
    top, h, w = 26, d.s(214, 184), d.w - d.s(170, 0)
    y = ->(a) { top + h - a * h / 185.0 }
    x = ->(i) { i * w / 59.0 }
    pts = v.each_with_index.map { |a, i| [x.(i), y.(a)] }
    d.path(d.poly(pts) + "L#{w} #{y.(0)}L0 #{y.(0)}Z", "f-a")
    d.path(d.poly(pts), "p-a", :width => 2.5)
    d.rect(0, y.(50), w, y.(0) - y.(50), "u-o", 0)
    d.t(12, y.(20), ["Total debt: 50, the same all the time", "Debt: 50 all the time"])
    d.circle(w - (d.big? ? 0 : 5), y.(100), 6, "a-t")
    d.t(d.s(w + 14, w), d.s(y.(100) + 5, y.(68)), ["Shares: 100 now,|debt is half of it", "Shares: 100, debt is half"], "a-t", d.s(:start, :end))
    d.t(d.s(12, 0), 16, ["Shares: 150 a while ago, debt was a third of it", "Shares were 150, debt a third"], "m")
    d.line(0, top + h, w, top + h, "l")
    top + h + 6
  end

  # a pool that two hoses fill
  DRAWINGS["ratios/solvency-ratio"] = lambda do |d|
    x, w, top, h = d.s(260, 60), d.s(440, 220), d.s(84, 82), d.s(150, 128)
    lvl = top + h * 0.6
    d.rect(x, top, w, h, "g", 0)
    d.rect(x + 2, lvl, w - 4, h * 0.4 - 2, "u-a", 0)
    d.curve((0..10).map { |i| [x + 2 + i * (w - 4) / 10.0, lvl + (i.odd? ? 3 : -3)] }, "p-a")
    d.path("M#{x} #{top - 8}V#{top + h}H#{x + w}V#{top - 8}", "p-t", :width => 4)
    d.path("M0 #{d.s(34, 34)}H#{x + 26}Q#{x + 40} #{d.s(34, 34)} #{x + 40} #{top - 14}", "p-m", :width => 10)
    d.path("M#{d.w} #{d.s(34, 34)}H#{x + w - 26}Q#{x + w - 40} #{d.s(34, 34)} #{x + w - 40} #{top - 14}", "p-m", :width => 13)
    d.path("M#{x + 40} #{top - 10}V#{lvl}", "p-a", :width => 5)
    d.path("M#{x + w - 40} #{top - 10}V#{lvl}", "p-a", :width => 8)
    d.t(0, 18, ["Net income: 40", "Income: 40"], "a-t")
    d.t(d.w, 18, ["Depreciation added back: 60", "Depreciation: 60"], "a-t", :end)
    d.t(x + w / 2, lvl + h * 0.24, ["100 in a year", "100 in a year"], "t", :mid)
    d.t(x + w / 2, top + h * 0.34, ["Total liabilities: a pool of 250", "Liabilities: 250"], "m", :mid)
    top + h + 8
  end
end
