# frozen_string_literal: true

# The drawings on the ratio pages. Every page has its own: d is the pen, d.s picks the wide or the
# narrow value, and each drawing returns its height.
module DocsIllustrations
  DRAWINGS ||= {}

  # --- Liquidity ---------------------------------------------------------------------------------

  # assets on a road to cash: how long each takes, and where the quick ratio stops looking
  DRAWINGS["ratios/quick-ratio"] = lambda do |d|
    y = d.s(118, 92)
    d.t(0, 14, ["Assets by the time it takes to turn them into cash", "Time to turn it into cash"])
    spots = [[0.07, 30, ["Cash: 30", "30"], "Today", "u-a"], [0.27, 20, ["Receivables: 20", "20"], "Weeks", "u-a"],
             [0.55, 60, ["Stock: 60", "60"], "Months", "g"], [0.86, 190, ["Buildings: 190", "190"], "Years", "g"]]
    d.line(0, y, d.w, y, "l")
    spots.each do |x, size, label, time, cls|
      r = Math.sqrt(size) * d.s(6.2, 3.3)
      d.circle(x * d.w, y, r, "bg")
      d.circle(x * d.w, y, r, cls)
      d.t(x * d.w, y + 5, d.big? && r < 45 ? label[1] : label, cls == "g" ? "m" : "t", :mid)
      d.t(x * d.w, y + d.s(108, 64), time, "m", :mid, :bold => false)
      d.t(x * d.w, y + 80, { 30 => "Cash", 20 => "Owed", 60 => "Stock", 190 => "Buildings" }[size], cls == "g" ? "m" : "a-t", :mid) unless d.big?
    end
    cut = 0.395 * d.w
    d.line(cut, 26, cut, y + d.s(108, 64), "s-o dash")
    d.t(cut + 9, d.s(40, 38), ["Too slow for bills due this year", "Too slow"], "o-t")
    y + d.s(116, 88)
  end

  # a fuel gauge: full is all the bills of the year, the needle is the cash
  DRAWINGS["ratios/cash-ratio"] = lambda do |d|
    r = d.s(190, 120)
    cx = d.w / 2.0
    cy = r + 26
    20.times { |i| d.slice(cx, cy, r, -0.25 + i * 0.025 + 0.002, -0.25 + (i + 1) * 0.025 - 0.002, i < 10 ? "u-a" : "off", :inner => r * 0.72) }
    { 0 => "Empty", 0.5 => "Half", 1 => ["All bills of the year: 100", "All: 100"] }.each do |v, label|
      v == 0.5 ? d.t(cx, cy - r - 12, label, "m", :mid, :bold => false) : d.t(v.zero? ? cx - r * 0.86 : cx + r * 0.86, cy + 20, label, v == 1 ? "a-t" : "m", :mid, :bold => v == 1)
    end
    d.shape([[cx - 8, cy], [cx + 8, cy], [cx + 2, cy - r * 0.86], [cx - 2, cy - r * 0.86]], "o-t")
    d.circle(cx, cy, 13, "o-t")
    d.t(cx + d.s(22, 16), cy - r * 0.32, ["Cash: 50", "Cash: 50"], "o-t")
    cy + 28
  end

  # a tank: the bills drain it down to a line, what stands above the line is working capital
  DRAWINGS["ratios/working-capital"] = lambda do |d|
    x, w = d.s(250, 60), d.s(430, 170)
    top, h = 20, d.s(240, 200)
    y = ->(v) { top + h - v * h / 165.0 }
    wave = ->(v, n) { (0..n * 4).map { |i| [x + i * w / (n * 4.0), y.(v) + Math.sin(i * Math::PI / 2) * 4] } }
    d.curve(wave.(100, 5), "u-o", :close => "L#{x + w} #{top + h}L#{x} #{top + h}Z")
    d.path(d.poly(wave.(150, 5)) + d.poly(wave.(100, 5).reverse).sub("M", "L") + "Z", "u-a")
    d.path("M#{x} #{top}L#{x} #{top + h}L#{x + w} #{top + h}L#{x + w} #{top}", "p-t", :width => 3)
    d.path("M#{x + w} #{top + h - 26}L#{x + w + 34} #{top + h - 26}L#{x + w + 34} #{top + h - 8}", "p-m", :width => 6)
    3.times { |i| d.circle(x + w + 34, top + h + 2 + i * 9, 3, "o-t") }
    d.t(x + w / 2, y.(122), ["Working capital: 50", "Left: 50"], "t", :mid)
    d.t(x + w / 2, y.(45), ["Needed for the bills: 100", "For the bills: 100"], "t", :mid)
    d.line(x - 12, y.(150), x, y.(150), "s-a")
    d.t(x - 18, y.(150) + 5, ["Current assets: 150", "150"], "a-t", :end)
    d.t(x + w + 48, top + h - 14, ["Paid within a year", "Bills"], "m", :start, :bold => false)
    top + h + 28
  end

  # the year's cash climbs month by month and stops halfway to the line of what is due
  DRAWINGS["ratios/operating-cash-flow-ratio"] = lambda do |d|
    paid = [3, 8, 11, 17, 20, 24, 27, 33, 36, 42, 45, 50]
    top, h, w = 34, d.s(200, 170), d.w - d.s(190, 84)
    y = ->(v) { top + h - v * h / 100.0 }
    x = ->(i) { i * w / 12.0 }
    pts = [[0, y.(0)]] + paid.each_with_index.flat_map { |v, i| [[x.(i + 0.6), y.(i.zero? ? 0 : paid[i - 1])], [x.(i + 1), y.(v)]] }
    d.path(d.poly(pts) + "L#{w} #{top + h}Z", "f-a f-more")
    d.path(d.poly(pts), "p-a", :width => 3)
    d.line(0, top, d.w, top, "s-o dash")
    d.t(0, top - 10, ["Falls due within the year: 100", "Due this year: 100"], "o-t")
    d.arrow(w + 14, y.(50), w + 14, top + 4, "o")
    d.t(w + 26, y.(74), "50|short", "o-t")
    d.circle(w, y.(50), 6, "a-t")
    d.t(w - 12, y.(50) - 12, ["Cash from operations: 50", "Cash: 50"], "a-t", :end)
    %w[J F M A M J J A S O N D].each_with_index { |m, i| d.t(x.(i + 0.5), top + h + 20, m, "m", :mid, :bold => false) }
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  # a funnel: sales pour in, only part drips out as cash
  DRAWINGS["ratios/operating-cash-flow-sales-ratio"] = lambda do |d|
    cx, top = d.s(d.w / 2.0, 128), 26
    half, neck = d.s(230, 118), d.s(92, 47.2)
    levels = [[0, half, 0], [66, half, 1], [100, half * 0.92, 2], [180, neck, 3]]
    names = [[["Sales: 100", "Sales: 100"], "u-a"], [["Not yet paid by customers: 8", "Unpaid: 8"], "f-m"], [["Paid for costs and tax: 52", "Paid out: 52"], "f-m f-more"]]
    k = d.s(1.05, 1.0)
    levels.each_cons(2).with_index do |((y1, w1, _), (y2, w2, _)), i|
      d.shape([[cx - w1, top + y1 * k], [cx + w1, top + y1 * k], [cx + w2, top + y2 * k - 4], [cx - w2, top + y2 * k - 4]], names[i][1])
      mid = top + (y1 + y2) * k / 2
      i.zero? ? d.t(cx, mid + 5, names[i][0], "t", :mid) : (d.line(cx + (w1 + w2) / 2 + 6, mid, cx + half + 6, mid, "s-m thin"); d.t(cx + half + 12, mid + 5, names[i][0], "m"))
    end
    y = top + 180 * k
    d.rect(cx - neck * 0.28, y - 4, neck * 0.56, 26, "u-o", 2)
    [[-0.14, 40], [0.12, 48], [-0.02, 60]].each { |a, b| d.circle(cx + a * neck, y + b, 7, "u-o") }
    d.t(cx + neck * 0.5 + 12, y + 50, ["Comes in as cash: 40", "Cash: 40"], "o-t")
    y + 72
  end

  # a maturity wall: the cash of this year laid over the debt that falls due first
  DRAWINGS["ratios/short-term-coverage-ratio"] = lambda do |d|
    due = [50, 25, 85, 40, 110, 65]
    top, h = 24, d.s(210, 180)
    slot = d.w / due.size.to_f
    pad = d.s(18, 6)
    y = ->(v) { top + h - v * h / 115.0 }
    due.each_with_index do |v, i|
      d.rect(i * slot + pad, y.(v), slot - 2 * pad, top + h - y.(v), i.zero? ? "u-a" : "off", 4)
      (1...(v / 12.0).ceil).each { |k| d.line(i * slot + pad, top + h - k * 12 * h / 115.0, (i + 1) * slot - pad, top + h - k * 12 * h / 115.0, "inner") }
      d.t((i + 0.5) * slot, top + h + 20, i.zero? ? ["This year", "Now"] : ["In #{i} year#{'s' if i > 1}", "+#{i}"], i.zero? ? "a-t" : "m", :mid, :bold => i.zero?)
    end
    d.rect(pad - 6, y.(60), slot - 2 * pad + 12, top + h - y.(60) + 3, "d f-none", 6)
    d.t(pad - 6, y.(60) - 28, ["Cash flow: 60", "Cash flow: 60"], "o-t")
    d.t(pad - 6, y.(60) - 10, ["covers the 50 that is due", "Due: 50"], "m", :start, :bold => false)
    d.t(d.w, 16, ["Debt by the year it has to be repaid", "Debt by year due"], "m", :end, :bold => false)
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # a candle that burns shorter by one mark a day
  DRAWINGS["ratios/defensive-interval-ratio"] = lambda do |d|
    floor = d.s(232, 204)
    slot = d.w / 10.0
    unit = d.s(19, 16)
    10.times do |i|
      left = 9 - i
      x = (i + 0.5) * slot
      w = d.s(34, 16)
      d.rect(x - w / 2, floor - left * unit, w, left * unit, i.zero? ? "u-a" : "f-a f-more", 3) if left.positive?
      if left.positive?
        fy = floor - left * unit
        d.path("M#{x.round(1)} #{fy - d.s(24, 18)}C#{x + d.s(10, 7)} #{fy - 9} #{x + d.s(6, 4)} #{fy - 3} #{x.round(1)} #{fy - 3}C#{x - d.s(6, 4)} #{fy - 3} #{x - d.s(10, 7)} #{fy - 9} #{x.round(1)} #{fy - d.s(24, 18)}Z", "o-t")
      else
        d.curve([[x, floor - 4], [x + 5, floor - 16], [x - 4, floor - 28], [x + 3, floor - 42]], "p-m")
      end
      d.t(x, floor + 20, i.zero? ? ["Today", "0"] : ["Day #{i}", i.to_s], "m", :mid, :bold => false)
    end
    d.t(slot * d.s(1.1, 1.2), 18, ["Cash, investments and receivables: 180", "Liquid assets: 180"], "a-t")
    d.t(d.w, d.s(floor - 130, 74), ["Burns 20 a day,|gone on day 9", "Burns 20 a day,|gone on day 9"], "o-t", :end)
    d.line(0, floor, d.w, floor, "l")
    floor + 26
  end

  # a pie with the cash slice pulled out
  DRAWINGS["ratios/cash-to-assets-ratio"] = lambda do |d|
    r = d.s(118, 92)
    cx, cy = d.s(d.w / 2.0, 116), r + 24
    from = 0.05
    [[20, "u-o", ["Cash and short-term investments: 20", "Cash: 20"]], [15, "u-a", "Receivables: 15"], [20, "f-a f-more", "Inventory: 20"], [45, "u-a", ["Buildings and machines: 45", "Fixed: 45"]]].each_with_index do |(v, cls, label), i|
      to = from + v / 100.0
      mid = (from + to) / 2
      out = i.zero? ? 16 : 0
      x, y = cx + out * Math.sin(mid * 2 * Math::PI), cy - out * Math.cos(mid * 2 * Math::PI)
      d.slice(x, y, r, from + 0.003, to - 0.003, cls)
      side = Math.sin(mid * 2 * Math::PI)
      if d.big?
        lx, ly = x + (r + 20) * side, y - (r + 20) * Math.cos(mid * 2 * Math::PI)
        d.t(lx, ly + 5, label, i.zero? ? "o-t" : "a-t", side.positive? ? :start : :end)
      else
        d.circle(236, 40 + i * 34, 5, cls.split.first == "u-o" ? "o-t" : cls)
        d.t(248, 45 + i * 34, label, i.zero? ? "o-t" : "t")
      end
      from = to
    end
    cy + r + 28
  end

  # each asset as wide as its book value and filled up to what a lender expects to get back
  DRAWINGS["ratios/asset-tangibility"] = lambda do |d|
    top, h = 30, d.s(190, 160)
    x = 0
    [[20, 1.0, "Cash", "100%"], [20, 0.715, ["Receivables", "Rec."], "71.5%"], [20, 0.547, ["Inventory", "Stock"], "54.7%"], [40, 0.535, ["Property and plants", "Property"], "53.5%"]].each_with_index do |(v, k, label, value), i|
      w = v / 100.0 * d.w
      pts = (0..12).map { |n| [x + 3 + n * (w - 6) / 12.0, top + h * (1 - k) + (k == 1 ? 0 : (n.odd? ? 5 : -5))] }
      d.rect(x + 3, top, w - 6, h, "g", 2)
      d.path(d.poly(pts) + "L#{x + w - 3} #{top + h}L#{x + 3} #{top + h}Z", i == 3 ? "u-o" : "u-a")
      d.t(x + w / 2, top + h - 14, value, "t", :mid)
      d.t(x + w / 2, top + h + 20, label, i == 3 ? "o-t" : "a-t", :mid)
      d.t(x + w / 2, top + h + 38, "#{v} on the books", "m", :mid, :bold => false) if d.big?
      x += w
    end
    d.t(0, 16, ["What a lender gets back of each, together 66.6 of the 100", "A lender gets back 66.6 of 100"])
    top + h + d.s(44, 26)
  end

  # thermometers: from frozen to as liquid as cash
  DRAWINGS["ratios/asset-liquidity"] = lambda do |d|
    top, h = 22, d.s(190, 160)
    left = d.s(150, 52)
    slot = (d.w - left) / 4.0
    [[1, ["Liquid: 1", "Liquid"]], [0.5, ["Half: 0.5", "Half"]], [0, ["Frozen: 0", "Frozen"]]].each do |v, label|
      y = top + 8 + (1 - v) * (h - 8)
      d.line(left - 10, y, d.w, y, "s-m thin")
      d.t(0, y + 5, label, "m", :start, :bold => false)
    end
    [[1, "Cash", 20, "u-a"], [0.75, ["Other current", "Current"], 20, "u-a"], [0.5, ["Fixed assets", "Fixed"], 40, "u-o"], [0, "Goodwill", 20, "u-m"]].each_with_index do |(v, name, size, cls), i|
      x = left + (i + 0.5) * slot
      r = d.s(22, 16)
      tube = d.s(9, 7)
      d.path("M#{x - tube} #{top + h + 8}L#{x - tube} #{top}A#{tube} #{tube} 0 0 1 #{x + tube} #{top}L#{x + tube} #{top + h + 8}", "p-t", :width => 1.6)
      d.rect(x - tube + 3, top + 8 + (1 - v) * (h - 8), 2 * tube - 6, v * (h - 8) + 16, cls, 2) if v.positive?
      d.circle(x, top + h + r, r, cls)
      d.t(x, top + h + r + 5, size.to_s, "t", :mid)
      d.t(x, top + h + 2 * r + 20, name, cls == "u-o" ? "o-t" : cls == "u-m" ? "m" : "a-t", :mid)
      d.t(x + tube + 8, top + 2 + (1 - v) * (h - 8), v.to_s, "t") if v.positive?
    end
    top + h + 2 * d.s(22, 16) + 26
  end

  # --- Valuation ---------------------------------------------------------------------------------

  # the profit as a round cake with one slice per share
  DRAWINGS["ratios/earnings-per-share-eps"] = lambda do |d|
    r = d.s(112, 96)
    cx, cy = d.s(d.w / 2.0 - 60, 120), r + 22
    10.times do |i|
      mid = (i + 0.5) / 10.0
      out = i == 2 ? d.s(42, 30) : 0
      x, y = cx + out * Math.sin(mid * 2 * Math::PI), cy - out * Math.cos(mid * 2 * Math::PI)
      d.slice(x, y, r, i / 10.0 + 0.004, (i + 1) / 10.0 - 0.004, i == 2 ? "u-o" : "u-a")
      d.t(x + r * 0.7 * Math.sin(mid * 2 * Math::PI), y - r * 0.7 * Math.cos(mid * 2 * Math::PI) + 5, "5", "t", :mid)
    end
    d.t(cx + r + d.s(58, 40), cy - 4, ["One share: 5 of the profit", "One|share: 5"], "o-t")
    d.t(cx - r - 24, cy + 5, "Net income: 50|for 10 shares", "a-t", :end) if d.big?
    d.t(cx, cy + r + 22, "Net income: 50, for 10 shares", "a-t", :mid) unless d.big?
    cy + r + d.s(12, 30)
  end

  # a strip of tickets, one torn off
  DRAWINGS["ratios/revenue-per-share-rps"] = lambda do |d|
    rows, per = d.s(1, 2), d.s(10, 5)
    w, h = d.s(82, 56), d.s(96, 66)
    d.t(0, 16, ["Revenue: 50, on a strip of 10 tickets, one for each share", "Revenue: 50, a ticket per share"], "a-t")
    10.times do |i|
      row, col = i / per, i % per
      last = i == 9
      x, y = col * w + (last ? d.s(26, 14) : 0), 40 + row * (h + 16) + (last ? d.s(22, 16) : 0)
      tilt = last ? " rotate(9 #{w / 2} #{h / 2})" : ""
      d.out << %(<g transform="translate(#{x.round(1)} #{y.round(1)})#{tilt}">)
      n = 6
      left = (0..n).map { |k| [k.odd? ? 5 : 0, k * h / n.to_f] }
      right = (0..n).to_a.reverse.map { |k| [w - (k.odd? ? 0 : 5) + 1, k * h / n.to_f] }
      d.shape(left + right, last ? "u-o" : i.even? ? "u-a" : "f-a f-more")
      d.t(w / 2, h / 2 + 8, "5", "t", :mid, :size => d.s(24, 18))
      d.out << "</g>"
    end
    d.t(d.w, 16, "One share: 5", "o-t", :end) if d.big?
    40 + rows * (h + 16) + d.s(18, 22)
  end

  # growth bends the payback line: 30 years at a standstill, 12 with growth
  DRAWINGS["ratios/price-to-earnings-growth-ratio-peg"] = lambda do |d|
    top, h, w = 34, d.s(220, 180), d.w - d.s(20, 6)
    x = ->(v) { v * w / 30.0 }
    y = ->(v) { top + h - v * h / 30.0 }
    grown = (0..60).map { |i| i / 5.0 }.push(12.2).map { |n| [x.(n), y.((1.15**n - 1) / 0.15)] }.select { |_, b| b >= top - 1 }
    d.shape(grown + [[x.(30), y.(30)]], "f-o")
    d.path(d.poly([[0, y.(0)], [x.(30), y.(30)]]), "p-m", :width => 2)
    d.path(d.poly(grown), "p-o", :width => 3.5)
    d.line(0, top, d.w, top, "s-a")
    d.t(0, top - 10, "Price: 30 times the earnings", "a-t")
    d.t(x.(d.s(8.2, 7.4)), y.(19), ["Earnings that grow|15% a year", "Growth|of 15%"], "o-t", :end)
    d.t(x.(d.s(21, 19)), y.(d.s(16, 12)), ["Earnings that stand still", "No growth"], "m")
    [[12.2, "12 years", "o-t"], [30, "30 years", "m"]].each { |v, l, c| d.line(x.(v), top, x.(v), top + h, "s-m thin"); d.t(v == 30 ? d.w : x.(v), top + h + 20, l, c, v == 30 ? :end : :mid) }
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # reported years are solid, the coming one is a sketch, and the price is read against the sketch
  DRAWINGS["ratios/forward-price-to-earnings-ratio-forward-pe"] = lambda do |d|
    eps = [5.5, 6, 7.2, 8, 10]
    floor, unit = d.s(262, 236), d.s(15, 12)
    slot = d.s(104, 50)
    x0 = d.s(60, 2)
    eps.each_with_index do |v, i|
      x = x0 + i * slot
      d.rect(x, floor - v * unit, slot - d.s(22, 10), v * unit, i == 4 ? "d f-none" : i == 3 ? "u-a" : "f-a f-more", 4)
      d.t(x + (slot - d.s(22, 10)) / 2, floor - 10, v.to_s, i == 4 ? "o-t" : "t", :mid)
      d.t(x + (slot - d.s(22, 10)) / 2, floor + 20, i == 4 ? ["Expected", "Next"] : i == 3 ? ["Last year", "Last"] : "", i == 4 ? "o-t" : "m", :mid, :bold => i == 4)
    end
    now = x0 + 4 * slot - d.s(11, 5)
    d.line(now, d.s(70, 78), now, floor + 24, "s-m thin")
    px, py = d.s(770, 288), d.s(140, 118)
    r = d.s(56, 40)
    d.circle(px, py, r, "u-a")
    d.t(px, py - 4, "Price", "t", :mid)
    d.t(px, py + 18, "200", "t", :mid, :size => d.s(20, 16))
    a, b = x0 + 3.4 * slot, x0 + 4.4 * slot
    d.path("M#{px - r * 0.7} #{py - r * 0.7}C#{px - r * 1.6} #{d.s(0, 30)} #{a} #{d.s(0, 20)} #{a} #{floor - 8 * unit - 10}", "p-m p-dash", :width => 2)
    d.path("M#{px - r} #{py + 6}C#{px - r * 2} #{py + 6} #{b} #{floor - 10 * unit - d.s(50, 20)} #{b} #{floor - 10 * unit - 8}", "p-o", :width => 3)
    d.head(b, floor - 10 * unit - 4, 90, "o-t", d.s(7, 5))
    d.t(d.s(420, 0), d.s(24, 16), ["25 times what was earned", "25 times what was earned"], "m", d.s(:end, :start))
    d.t(d.s(px, d.w), d.s(py + r + 30, floor - 40), ["20 times what is|expected", "20 times|expected"], "o-t", d.s(:mid, :end))
    d.line(0, floor, x0 + 5 * slot, floor, "l")
    floor + 26
  end

  # a map of growth and price: every ray is one PEG
  DRAWINGS["ratios/forward-price-to-earnings-growth-ratio-forward-peg"] = lambda do |d|
    left, top, h = d.s(120, 34), 30, d.s(230, 200)
    w = d.w - left - d.s(130, 10)
    x = ->(v) { left + v * w / 25.0 }
    y = ->(v) { top + h - v * h / 40.0 }
    d.shape([[x.(0), y.(0)], [x.(20), y.(40)], [x.(0), y.(40)]], "f-o")
    d.shape([[x.(0), y.(0)], [x.(25), y.(25)], [x.(25), y.(0)]], "f-a")
    [[[20, 40], "2", "s-o"], [[25, 25], "1", "s-a"]].each { |(a, b), _, cls| d.line(x.(0), y.(0), x.(a), y.(b), cls) }
    d.t(x.(20) + 8, top + 12, ["PEG of 2", "PEG 2"], "o-t")
    d.big? ? d.t(x.(25) + 8, y.(25) + 5, "PEG of 1", "a-t") : d.t(x.(25), y.(25) - 12, "PEG 1", "a-t", :end)
    d.line(x.(0), y.(20), x.(10), y.(20), "s-m thin")
    d.line(x.(10), y.(20), x.(10), y.(0), "s-m thin")
    d.circle(x.(10), y.(20), 8, "o-t")
    d.t(x.(10) - 14, y.(20) - 10, ["This share: 20 times, 10% growth", "This share"], "t", :end)
    d.t(x.(2), y.(34), ["Dear for its growth", "Dear"], "o-t")
    d.t(x.(d.s(18, 15.5)), y.(5), ["Cheap for its growth", "Cheap"], "a-t")
    [0, 10, 20].each { |v| d.t(x.(v), top + h + 18, "#{v}%", "m", :mid, :bold => false) }
    [20, 40].each { |v| d.t(left - 8, y.(v) + 5, v.to_s, "m", :end, :bold => false) }
    d.t(d.w, top + h + d.s(18, 34), "Expected growth", "m", :end, :bold => false)
    d.t(0, 14, "Forward P/E", "m", :start, :bold => false)
    d.path("M#{x.(0)} #{top}L#{x.(0)} #{top + h}L#{x.(25)} #{top + h}", "p-m")
    top + h + d.s(26, 40)
  end

  # a house with a mortgage: the owners have the roof, shared by ten keys
  DRAWINGS["ratios/book-value-per-share"] = lambda do |d|
    w, unit = d.s(300, 170), d.s(2.2, 1.9)
    x, top = d.s(110, 0), 16
    roof, body = 30 * unit, 70 * unit
    floor = top + roof + body
    d.shape([[x, top + roof - 2], [x + w / 2, top], [x + w, top + roof - 2]], "u-o")
    d.rect(x + 14, top + roof + 2, w - 28, body, "off", 2)
    [0.22, 0.62].each { |k| d.rect(x + k * w, top + roof + 28, w * 0.16, w * 0.13, "f-a f-more", 2) }
    d.rect(x + w * 0.44, floor - w * 0.22, w * 0.12, w * 0.22 + 2, "f-m f-more", 2)
    d.t(x + w / 2, top + roof - 12, "Equity: 30", "t", :mid)
    d.t(x + w / 2, top + roof + d.s(16, 17), ["Owed to others: 70", "Owed: 70"], "m", :mid)
    d.line(x - 10, floor + 2, x + w + 10, floor + 2, "l")
    kx, step = x + w + d.s(90, 32), d.s(62, 28)
    10.times do |i|
      cx, cy = kx + (i % 5) * step + 8, top + d.s(60, 34) + (i / 5) * d.s(74, 74)
      cls = i.zero? ? "o" : "a"
      d.circle(cx, cy, d.s(11, 8), "s-#{cls} f-none")
      d.line(cx, cy + d.s(11, 8), cx, cy + d.s(44, 38), "s-#{cls}")
      d.line(cx, cy + d.s(43, 37), cx + 8, cy + d.s(43, 37), "s-#{cls}")
      d.line(cx, cy + d.s(33, 28), cx + 7, cy + d.s(33, 28), "s-#{cls}")
    end
    d.t(kx, floor - d.s(12, 20), ["Ten shares, each a key to 3 of the equity", "10 shares, each|a key to 3"], "o-t")
    floor + d.s(12, 8)
  end

  # an iceberg: the books show what is above the water, the price also pays for what is below
  DRAWINGS["ratios/price-to-book-ratio-pb"] = lambda do |d|
    cx, sea = d.s(d.w / 2.0, 150), d.s(158, 138)
    k = d.s(1.35, 1.0)
    above = [[-92, 0], [-74, -46], [-40, -62], [-18, -106], [14, -88], [34, -98], [66, -40], [96, 0]]
    under = [[96, 0], [84, 34], [40, 56], [6, 72], [-38, 52], [-78, 28], [-92, 0]]
    at = ->(pts) { pts.map { |x, y| [cx + x * k, sea + y * k] } }
    d.path("M0 #{sea}L#{d.w} #{sea}L#{d.w} #{sea + d.s(112, 88)}L0 #{sea + d.s(112, 88)}Z", "f-a")
    d.shape(at.(above), "u-o")
    d.shape(at.(under), "u-a")
    d.shape(at.([[-18, -106], [14, -88], [4, -50], [-24, -40]]), "f-a f-more")
    d.curve((0..24).map { |i| [i * d.w / 24.0, sea + (i.odd? ? 3 : -3)] }, "p-a")
    d.t(cx, sea - d.s(26, 18), "40", "t", :mid, :size => d.s(24, 18))
    d.t(cx, sea + d.s(40, 32), "20", "t", :mid, :size => d.s(22, 17))
    d.t(cx + 104 * k, sea - d.s(50, 60), ["In the books, per share", "In the|books"], "o-t")
    d.t(cx + 104 * k, sea + d.s(40, 34), ["Brands, know-how, expectations", "Not in|the books"], "a-t")
    d.line(d.s(150, 24), sea - 106 * k, d.s(150, 24), sea + 72 * k, "s-m")
    [sea - 106 * k, sea + 72 * k].each { |y| d.line(d.s(144, 18), y, d.s(156, 30), y, "s-m") }
    d.t(d.s(138, 0), d.s(sea - 20, 16), "Price: 60", "a-t", d.s(:end, :start))
    sea + d.s(114, 90)
  end

  # a share with a ball and chain
  DRAWINGS["ratios/interest-debt-per-share"] = lambda do |d|
    w, h = d.s(300, 180), d.s(170, 112)
    x, y = d.s(120, 0), 14
    d.rect(x, y, w, h, "bg", 8)
    d.rect(x, y, w, h, "a", 8)
    d.rect(x + 9, y + 9, w - 18, h - 18, "s-a f-none", 4)
    d.t(x + w / 2, y + h * 0.36, "ONE SHARE", "t", :mid, :size => d.s(20, 14))
    3.times { |i| d.line(x + w * 0.2, y + h * (0.5 + i * 0.1), x + w * 0.8, y + h * (0.5 + i * 0.1), "s-m thin") }
    d.circle(x + w - 34, y + h - 32, d.s(14, 10), "u-a")
    r = d.s(66, 48)
    bx, by = d.s(650, 278), d.s(y + h + 10, y + h + 44)
    from = [x + w, y + h - 40]
    n = d.s(13, 8)
    n.times do |i|
      k = (i + 0.5) / n
      px = from[0] + (bx - r * 0.7 - from[0]) * k
      py = from[1] + (by - r * 0.7 - from[1]) * k + Math.sin(k * Math::PI) * d.s(46, 20)
      d.circle(px, py, d.s(8, 5), "s-m f-none")
    end
    d.circle(bx, by, r, "bg")
    d.circle(bx, by, r, "u-o")
    d.t(bx, by + 9, "2.1", "t", :mid, :size => d.s(30, 22))
    d.t(d.s(bx + r + 14, bx - r - 12), by - d.s(8, 2), "Debt: 1.8", "a-t", d.s(:start, :end))
    d.t(d.s(bx + r + 14, bx - r - 12), by + d.s(14, 18), "Interest: 0.3", "o-t", d.s(:start, :end))
    by + r + 8
  end

  # coins that leave each share for the factory
  DRAWINGS["ratios/capex-per-share"] = lambda do |d|
    fx, fw = d.s(600, 200), d.s(300, 140)
    floor = d.s(262, 210)
    k = fw / 300.0
    saw = [[0, 0], [0, -110], [60, -150], [60, -110], [120, -150], [120, -110], [180, -150], [180, -110], [215, -110], [222, -215], [252, -215], [259, -110], [300, -110], [300, 0]]
    d.shape(saw.map { |a, b| [fx + a * k, floor + b * k] }, "u-a")
    5.times { |i| d.rect(fx + (18 + i * 54) * k, floor - 74 * k, 30 * k, 30 * k, "bg", 2) }
    3.times { |i| d.circle(fx + (240 + i * 14) * k, floor - (232 + i * 20) * k, (10 + i * 5) * k, "f-m f-more") }
    step = d.s(46, 30)
    10.times do |i|
      x, y = 22 + (i % 5) * step, floor - d.s(140, 130) + (i / 5) * step * 1.5
      d.circle(x, y, step * 0.36, i == 4 ? "u-o" : "off")
      d.t(x, y + 5, "2", i == 4 ? "t" : "m", :mid)
    end
    sx = 22 + 4 * step + step * 0.5
    d.path("M#{sx} #{floor - d.s(140, 130)}C#{sx + d.s(130, 20)} #{floor - d.s(190, 170)} #{fx - d.s(120, 20)} #{floor - d.s(120, 90)} #{fx - 8} #{floor - d.s(50, 26)}", "p-o", :width => 3)
    d.head(fx - 2, floor - d.s(46, 22), 45, "o-t", d.s(8, 6))
    d.t(0, floor - d.s(190, 172), ["Every share puts in 2", "Every share puts in 2"], "o-t")
    d.t(fx + fw / 2, floor + 20, ["20 for new machines and buildings", "20 of investments"], "a-t", :mid)
    d.line(0, floor, d.w, floor, "l")
    floor + 26
  end

  # a tree that keeps standing and drops its fruit once a year
  DRAWINGS["ratios/dividend-yield"] = lambda do |d|
    cx, floor = d.s(d.w / 2.0, 170), d.s(258, 232)
    k = d.s(1.0, 0.86)
    d.path("M#{cx - 16 * k} #{floor}C#{cx - 8 * k} #{floor - 50 * k} #{cx - 10 * k} #{floor - 80 * k} #{cx - 34 * k} #{floor - 120 * k}L#{cx + 34 * k} #{floor - 120 * k}C#{cx + 10 * k} #{floor - 80 * k} #{cx + 8 * k} #{floor - 50 * k} #{cx + 18 * k} #{floor}Z", "u-m")
    [[-78, -140, 52], [78, -138, 54], [-36, -186, 56], [44, -190, 54], [0, -132, 58]].each { |x, y, r| d.circle(cx + x * k, floor + y * k, r * k, "bg") }
    [[-78, -140, 52], [78, -138, 54], [-36, -186, 56], [44, -190, 54], [0, -132, 58]].each { |x, y, r| d.circle(cx + x * k, floor + y * k, r * k, "f-a f-more") }
    d.t(cx, floor - 150 * k, "Share: 100", "t", :mid, :size => d.s(20, 15))
    [[-124, -12], [-88, -10], [72, -11], [112, -13]].each { |x, y| d.circle(cx + x * k, floor + y * k, 11 * k, "o-t") }
    [[-120, -76], [-84, -64], [76, -70], [116, -80]].each { |x, y| d.line(cx + x * k, floor + y * k, cx + x * k, floor + (y + 36) * k, "s-o thin") }
    d.t(d.s(cx + 146, d.w), d.s(floor - 10, floor + 22), ["Dividends of the year: 4", "Dividends of the year: 4"], "o-t", d.s(:start, :end))
    d.t(cx - 150, floor - 10, "The tree stays", "m", :end) if d.big?
    d.line(0, floor, d.w, floor, "l")
    floor + d.s(8, 28)
  end
end
