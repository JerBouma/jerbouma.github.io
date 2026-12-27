# frozen_string_literal: true

# The drawings on the efficiency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  # six deliveries to a small shop
  DRAWINGS["ratios/inventory-turnover-ratio"] = lambda do |d|
    floor, per, sw = d.s(170, 122), d.s(6, 3), d.s(190, 340)
    slot = (d.big? ? d.w - sw - 30 : d.w) / per.to_f
    6.times do |i|
      x, y = (i % per) * slot, floor - d.s(20, 40) + (i / per) * d.s(0, 74)
      k = d.s(1.0, 0.92)
      d.rect(x, y - 58 * k, 58 * k, 46 * k, "u-a", 3)
      d.shape([[x + 61 * k, y - 42 * k], [x + 74 * k, y - 42 * k], [x + 84 * k, y - 28 * k], [x + 84 * k, y - 12 * k], [x + 61 * k, y - 12 * k]], "f-a f-more")
      [16, 66].each { |a| d.circle(x + a * k, y - 9 * k, 9 * k, "u-m") }
      d.t(x + 29 * k, y - 30 * k, "20", "t", :mid)
      d.line(x, y + 1, x + slot - 8, y + 1, "s-m thin")
    end
    d.t(0, d.s(70, 16), ["Six deliveries in the year: 120", "Six deliveries: 120"], "a-t")
    x, y = d.s(d.w - sw, 90), d.s(floor - 20, floor + 154)
    w = d.s(190, 160)
    d.rect(x, y - 86, w, 86, "f-m", 3)
    6.times { |i| d.shape([[x + i * w / 6, y - 110], [x + (i + 1) * w / 6, y - 110], [x + (i + 1) * w / 6, y - 84], [x + i * w / 6, y - 84]], i.even? ? "u-o" : "f-o") }
    4.times { |i| d.rect(x + w * 0.12 + i * w * 0.2, y - 40, w * 0.15, 26, "u-o", 2) }
    d.line(x + 12, y - 13, x + w - 12, y - 13, "s-m")
    d.t(x + w / 2, y - 54, "In stock: 20", "o-t", :mid)
    y + 8
  end

  # a wheel that rolls one and a half turns
  DRAWINGS["ratios/asset-turnover-ratio"] = lambda do |d|
    dist = d.s(720, 268)
    r = dist / 1.5 / (2 * Math::PI)
    x0, y = d.s(90, 36), 2 * r + 40
    trail = (0..60).map { |i| t = i / 60.0 * 3 * Math::PI; [x0 + r * (t - Math.sin(t)), y - r + r * Math.cos(t)] }
    d.path(d.poly(trail), "p-o p-dash", :width => 2.5)
    [[0, "u-a"], [2 * Math::PI, "f-a f-more"], [3 * Math::PI, "u-a"]].each do |t, cls|
      cx = x0 + r * t
      d.circle(cx, y - r, r, cls)
      6.times { |i| a = t + i * Math::PI / 3; d.line(cx, y - r, cx + r * 0.86 * Math.sin(a), y - r - r * 0.86 * -Math.cos(a), "inner") }
      d.circle(cx, y - r, r * 0.16, "bg")
      px, py = cx - r * Math.sin(t), y - r + r * Math.cos(t)
      d.circle(px, py, d.s(7, 5), "o-t")
    end
    d.line(0, y + 1, d.w, y + 1, "l")
    d.path("M#{x0} #{y + 10}v8H#{x0 + dist}v-8", "p-o")
    d.t(x0 + dist / 2, y + 36, ["Distance covered: 300 of sales, one and a half turns", "300 of sales, 1.5 turns"], "o-t", :mid)
    d.t(0, 16, ["The wheel: 200 of assets, 200 around", "The wheel: 200 of assets"], "a-t")
    y + 44
  end

  # one coin that bounces five times
  DRAWINGS["ratios/cash-turnover-ratio"] = lambda do |d|
    y, slot, h = d.s(200, 170), d.w / 5.4, d.s(120, 92)
    d.line(0, y, d.w, y, "l")
    5.times do |i|
      a = i * slot + d.s(24, 14)
      d.path("M#{a} #{y - 14}C#{a + slot * 0.2} #{y - h * 1.5} #{a + slot * 0.8} #{y - h * 1.5} #{a + slot} #{y - 14}", "p-o p-dash", :width => 2.5)
      d.circle(a + slot / 2, y - 14 - h * 1.12, d.s(24, 16), i.zero? ? "u-a" : "f-a f-more")
      d.t(a + slot / 2, y - 8 - h * 1.12, "20", "t", :mid, :size => d.s(16, 12))
      d.t(a + slot, y + 22, ((i + 1) * 20).to_s, "o-t", :mid)
    end
    d.t(0, 16, ["The same 20 of cash, spent and earned back five times", "The same 20 of cash, five times"], "a-t")
    d.t(d.s(24, 14), y + 22, "0", "m", :mid)
    d.t(d.w, y + 44, ["Revenue so far", "Revenue so far"], "o-t", :end)
    y + 52
  end

  # an hourglass
  DRAWINGS["ratios/days-of-inventory-outstanding"] = lambda do |d|
    cx, top, h, w = d.s(330, 92), 14, d.s(224, 206), d.s(84, 72)
    mid = top + h / 2.0
    glass = "M#{cx - w} #{top}C#{cx - w} #{top + h * 0.34} #{cx - 7} #{mid - 18} #{cx - 6} #{mid}C#{cx - 7} #{mid + 18} #{cx - w} #{top + h * 0.66} #{cx - w} #{top + h}H#{cx + w}C#{cx + w} #{top + h * 0.66} #{cx + 7} #{mid + 18} #{cx + 6} #{mid}C#{cx + 7} #{mid - 18} #{cx + w} #{top + h * 0.34} #{cx + w} #{top}Z"
    d.path(glass, "f-m")
    d.path("M#{cx - w * 0.8} #{top + h * 0.2}C#{cx - w * 0.6} #{top + h * 0.36} #{cx - 7} #{mid - 14} #{cx - 5} #{mid}H#{cx + 5}C#{cx + 7} #{mid - 14} #{cx + w * 0.6} #{top + h * 0.36} #{cx + w * 0.8} #{top + h * 0.2}Q#{cx} #{top + h * 0.27} #{cx - w * 0.8} #{top + h * 0.2}Z", "u-o")
    d.path("M#{cx - w * 0.92} #{top + h}C#{cx - w * 0.5} #{top + h - 6} #{cx - 16} #{top + h * 0.8} #{cx} #{top + h * 0.79}C#{cx + 16} #{top + h * 0.8} #{cx + w * 0.5} #{top + h - 6} #{cx + w * 0.92} #{top + h}Z", "u-a")
    d.line(cx, mid, cx, top + h * 0.8, "s-o")
    d.path(glass, "p-t", :width => 2.5)
    [top, top + h].each { |y| d.rect(cx - w - 10, y - 5, 2 * w + 20, 9, "u-m", 3) }
    lx = cx + w + d.s(40, 18)
    d.t(lx, top + h * 0.26, ["In the shop: 40 of goods", "Stock: 40"], "o-t")
    d.t(lx, mid + 4, ["runs out in 50 days", "gone in 50 days"], "t")
    d.t(lx, top + h * 0.84, ["Sold: 0.8 a day, or 292 a year", "Sold: 0.8 a day,|292 a year"], "a-t")
    top + h + 12
  end

  # every dot is an invoice, placed on the day it was paid
  DRAWINGS["ratios/days-of-sales-outstanding"] = lambda do |d|
    counts = { 10 => 1, 20 => 3, 30 => 6, 40 => 7, 50 => 5, 60 => 3, 70 => 4, 80 => 3, 90 => 2, 100 => 2 }
    r = d.s(9.5, 7.5)
    x = ->(v) { d.s(20, 10) + v * (d.w - d.s(60, 24)) / 110.0 }
    y = d.s(204, 176)
    counts.each { |v, n| n.times { |i| d.circle(x.(v), y - r - 3 - i * (2 * r + 3), r, v > 50 ? "u-o" : "u-a") } }
    d.line(0, y, d.w, y, "l")
    d.line(x.(50), y + 4, x.(50), 26, "s-t dash")
    d.t(x.(50), 18, ["On average paid after 50 days", "Average: 50 days"], "o-t", d.s(:mid, :mid))
    [0, 30, 60, 90].each { |v| d.t(x.(v), y + 20, v.zero? ? ["Sold", "Sold"] : ["Day #{v}", v.to_s], "m", v.zero? ? :start : :mid, :bold => false) }
    d.t(d.w, d.s(80, 60), ["A few late payers|pull the average up", "Late payers"], "o-t", :end)
    d.t(0, d.s(80, 60), ["Every dot is|an invoice", "A dot is|an invoice"], "a-t")
    y + 28
  end

  # a winding road from the warehouse to the money
  DRAWINGS["ratios/operating-cycle"] = lambda do |d|
    a, b, c = [d.s(60, 26), d.s(196, 186)], [d.s(470, 176), d.s(84, 78)], [d.s(850, 304), d.s(180, 176)]
    one = "M#{a[0]} #{a[1]}C#{a[0] + d.s(200, 100)} #{a[1] + 20} #{b[0] - d.s(210, 90)} #{b[1] - 10} #{b[0]} #{b[1]}"
    two = "M#{b[0]} #{b[1]}C#{b[0] + d.s(200, 80)} #{b[1] + 10} #{c[0] - d.s(160, 90)} #{c[1] + 30} #{c[0]} #{c[1]}"
    d.path(one, "p-a", :width => d.s(26, 18))
    d.path(two, "p-o", :width => d.s(26, 18))
    [one, two].each { |p| d.path(p, "inner f-none", :width => 2) }
    [[a, "Day 0", ["Goods arrive", "Arrive"], :start, 1], [b, "Day 50", ["Goods are sold", "Sold"], :mid, -1], [c, "Day 90", ["Customer pays", "Paid"], :end, -1]].each do |(x, y), day, what, at, side|
      d.circle(x, y, d.s(16, 12), "bg")
      d.circle(x, y, d.s(16, 12), "f-m f-more")
      d.circle(x, y, d.s(7, 5), "t")
      lx = at == :start ? x - 16 : at == :end ? x + 20 : x
      d.t(lx, y + (side.positive? ? 38 : -44), day, "t", at)
      d.t(lx, y + (side.positive? ? 56 : -26), what, "m", at, :bold => false)
    end
    d.t(d.s(230, 78), d.s(100, 98), ["50 days on the shelf", "50 days"], "a-t", :mid)
    d.t(d.s(640, 240), d.s(232, 236), ["40 days of waiting for the money", "40 days"], "o-t", :mid)
    d.s(262, 250)
  end

  # a spiral of five turns
  DRAWINGS["ratios/accounts-payables-turnover-ratio"] = lambda do |d|
    r = d.s(118, 100)
    cx, cy = d.s(340, 108), r + 10
    pts = (0..200).map { |i| t = i / 200.0 * 5; k = r * (0.18 + 0.82 * t / 5); [cx + k * Math.sin(t * 2 * Math::PI), cy - k * Math.cos(t * 2 * Math::PI)] }
    d.path(d.poly(pts[0..40]), "p-a", :width => d.s(9, 7))
    d.path(d.poly(pts[40..200]), "p-o", :width => d.s(9, 7))
    5.times { |i| k = r * (0.18 + 0.82 * (i + 1) / 5.0); d.circle(cx, cy - k, d.s(10, 8), "bg"); d.t(cx, cy - k + 4, (i + 1).to_s, "t", :mid, :size => d.s(13, 10)) }
    lx = cx + r + d.s(50, 20)
    d.t(lx, cy - d.s(34, 40), ["One turn: the 60 owed to suppliers is paid", "One turn:|60 paid off"], "a-t")
    d.t(lx, cy + d.s(4, 10), ["Five turns in the year: 300 of goods bought", "Five turns:|300 bought"], "o-t")
    d.t(lx, cy + d.s(42, 60), ["and at the end of every turn, a new 60 is owed", "and 60 is|owed again"], "m", :start, :bold => false)
    2 * r + 24
  end

  # goods bought and bills paid, sixty days apart
  DRAWINGS["ratios/days-of-accounts-payable-outstanding"] = lambda do |d|
    top, h, w = 24, d.s(206, 180), d.w - d.s(170, 4)
    x, y = ->(v) { v * w / 200.0 }, ->(v) { top + h - v * h / 200.0 }
    d.shape([[x.(0), y.(0)], [x.(200), y.(200)], [x.(200), y.(140)], [x.(60), y.(0)]], "f-o")
    d.path(d.poly([[x.(0), y.(0)], [x.(200), y.(200)]]), "p-a", :width => 3)
    d.path(d.poly([[x.(60), y.(0)], [x.(200), y.(140)]]), "p-m", :width => 3)
    d.arrow(x.(130), y.(100), x.(103), y.(100), "o")
    d.arrow(x.(130), y.(100), x.(157), y.(100), "o")
    d.t(x.(130), y.(100) - 9, "60 days", "o-t", :mid)
    d.arrow(x.(60), y.(30), x.(60), y.(57), "o")
    d.arrow(x.(60), y.(30), x.(60), y.(3), "o")
    d.t(x.(60) + 9, y.(30) + 5, ["60 owed", "60 owed"], "o-t")
    d.big? ? d.t(w + 14, y.(200) + 8, "Goods bought:|1 a day", "a-t") : d.t(0, y.(150), "Bought:|1 a day", "a-t")
    d.big? ? d.t(w + 14, y.(140) + 5, "Bills paid", "m") : d.t(d.w, y.(60), "Bills paid", "m", :end)
    d.t(0, top + h + 20, "Day 0", "m", :start, :bold => false)
    d.t(w, top + h + 20, "Day 200", "m", :end, :bold => false)
    d.line(0, top + h, w, top + h, "l")
    top + h + 26
  end

  # a battery
  DRAWINGS["ratios/cash-conversion-efficiency"] = lambda do |d|
    x, y, w, h = d.s(190, 6), 36, d.s(500, 306), d.s(140, 112)
    d.rect(x, y, w, h, "f-m", 16)
    d.rect(x + w + 3, y + h * 0.32, d.s(18, 13), h * 0.36, "u-m", 4)
    cw = (w - 24) / 10.0
    10.times { |i| d.rect(x + 12 + i * cw + 2, y + 12, cw - 4, h - 24, i < 4 ? "u-o" : "off", 4) }
    d.path("M#{x + 12 + 2.2 * cw} #{y + h * 0.22}l#{-0.5 * cw} #{h * 0.32}h#{0.5 * cw}l#{-0.3 * cw} #{h * 0.28}l#{0.75 * cw} #{-h * 0.38}h#{-0.5 * cw}l#{0.35 * cw} #{-h * 0.22}Z", "t")
    d.t(x, 20, ["Fully charged: 100 of revenue", "Full: 100 of revenue"], "a-t")
    d.t(x + 12, y + h + 24, ["Charged: 40 of operating cash flow", "Charged: 40 of cash"], "o-t")
    y + h + 32
  end

  # invoices that go out and come back as money, six loops
  DRAWINGS["ratios/receivables-turnover"] = lambda do |d|
    r = d.s(122, 104)
    cx, cy = d.s(370, 116), r + 8
    6.times do |i|
      a = i * Math::PI / 3
      ux, uy = Math.sin(a), -Math.cos(a)
      vx, vy = -uy, ux
      pt = ->(f, s) { "#{(cx + r * (f * ux + s * vx)).round(1)} #{(cy + r * (f * uy + s * vy)).round(1)}" }
      d.path("M#{pt.(0.2, 0)}C#{pt.(0.6, -0.56)} #{pt.(1.0, -0.4)} #{pt.(0.98, 0)}C#{pt.(1.0, 0.4)} #{pt.(0.6, 0.56)} #{pt.(0.2, 0)}Z", i.zero? ? "u-o" : "f-o f-more")
      tx, ty = cx + r * 0.72 * ux, cy + r * 0.72 * uy
      d.t(tx, ty + 5, "60", "t", :mid)
    end
    d.circle(cx, cy, r * 0.23, "bg")
    d.circle(cx, cy, r * 0.23, "u-a")
    d.t(cx, cy + 5, "60", "t", :mid)
    lx = cx + r + d.s(36, 10)
    d.t(lx, cy - d.s(28, 40), ["In the middle: 60 that customers owe", "Owed: 60"], "a-t")
    d.t(lx, cy, ["Every loop: 60 goes out on an invoice|and comes back as money", "Each loop:|out as an|invoice, back|as money"], "m", :start, :bold => false)
    d.t(lx, cy + d.s(52, 90), ["Six loops a year: 360 of revenue", "Six: 360"], "o-t")
    2 * r + 18
  end

  # the floors of a company
  DRAWINGS["ratios/sga-to-revenue-ratio"] = lambda do |d|
    x, w, top, u = d.s(250, 60), d.s(400, 266), 40, d.s(2.1, 1.9)
    d.shape([[x - 8, top], [x + w / 2, 10], [x + w + 8, top]], "u-m")
    floors = [[20, [["Left as profit: 20", 1.0]], "f-m f-more"], [30, [["Sales|14", 0.46], ["Offices|10", 0.33], ["IT|6", 0.21]], "u-o"], [50, [["Making the goods: 50", 1.0]], "f-a f-more"]]
    y = top
    floors.each_with_index do |(v, rooms, cls), i|
      at = x
      rooms.each { |label, share| d.rect(at + 1.5, y + 2, w * share - 3, v * u - 3, cls, 2); d.t(at + w * share / 2, y + v * u / 2 + (label.include?("|") ? -3 : 5), label, "t", :mid); at += w * share }
      if i == 1
        d.path("M#{x - 6} #{y + 3}h-7V#{y + v * u - 2}h7", "p-o")
        d.t(x - d.s(22, 18), y + v * u / 2 + d.s(-4, 0), ["Selling and running|the company: 30", "30"], "o-t", :end)
      end
      y += v * u
    end
    d.rect(x + w / 2 - 12, y - 30, 24, 28, "bg", 2)
    d.t(x + w + d.s(24, 0), d.s(y - 40, 20), ["The whole building: 100", "All: 100"], "a-t", d.s(:start, :end))
    d.line(x - 40, y, x + w + 20, y, "l")
    y + 6
  end

  # a factory and the cloud it puffs out, to scale
  DRAWINGS["ratios/fixed-asset-turnover"] = lambda do |d|
    floor, k = d.s(262, 226), d.s(1.0, 0.68)
    x, w, h = d.s(180, 0), 230 * k, 96 * k
    d.shape([[x, floor], [x, floor - h], [x + w * 0.25, floor - h - 34 * k], [x + w * 0.25, floor - h], [x + w * 0.5, floor - h - 34 * k], [x + w * 0.5, floor - h], [x + w * 0.75, floor - h - 34 * k], [x + w * 0.75, floor - h], [x + w, floor - h - 34 * k], [x + w, floor]], "u-a")
    d.rect(x + w * 0.8, floor - h - 86 * k, 24 * k, 80 * k, "u-a", 2)
    d.t(x + w * 0.45, floor - h * 0.36, ["Plant and machines: 200", "Plant: 200"], "t", :mid)
    cx, cy = x + w + 130 * k, floor - 190 * k
    [[-78, 26, 34], [-40, -6, 48], [16, -14, 56], [70, 6, 48], [106, 30, 32], [30, 34, 48], [-26, 36, 40]].each { |a, b, r| d.circle(cx + a * k, cy + b * k, r * k, "bg"); d.circle(cx + a * k, cy + b * k, r * k, "u-o") }
    d.circle(x + w * 0.88, floor - h - 104 * k, 12 * k, "u-o")
    d.circle(x + w * 0.96, floor - h - 128 * k, 17 * k, "u-o")
    d.t(cx + 10 * k, cy + 14 * k, "Revenue: 280", "t", :mid)
    d.t(cx + 10 * k, cy + 124 * k, ["1.4 for every 1 of plant", "1.4 for every 1"], "o-t", :mid)
    d.line(x, floor, d.s(d.w - 120, d.w), floor, "l")
    floor + 6
  end

  # a hundred seats
  DRAWINGS["ratios/operating-ratio"] = lambda do |d|
    rows = [11, 14, 16, 18, 20, 21]
    r0, step = d.s(74, 50), d.s(27, 20)
    cx, cy = d.s(430, 170), r0 + 5 * step + 18
    seats = rows.each_with_index.flat_map { |n, i| (0...n).map { |j| [j / (n - 1.0), r0 + i * step] } }.sort_by { |a, r| [a, r] }
    seats.each_with_index do |(a, r), i|
      t = Math::PI * (1 - a)
      d.circle(cx + r * Math.cos(t), cy - r * Math.sin(t), d.s(9.5, 6.6), i < 60 ? "u-o" : i < 85 ? "f-o f-more" : "f-m f-more")
    end
    d.t(cx, cy, "85", "t", :mid, :size => d.s(34, 24))
    d.t(cx, cy + 20, ["of 100 seats taken by costs", "of 100 go to costs"], "m", :mid, :bold => false)
    y = cy + 48
    [[d.s(200, 0), ["Goods sold: 60", "Goods: 60"], "o-t", :start], [d.s(430, 178), ["Operating expenses: 25", "Expenses: 25"], "o-t", :mid], [d.s(700, 340), ["Left: 15", "Left: 15"], "m", :end]].each { |x, l, c, a| d.t(x, y, l, c, a) }
    y + 8
  end

  # a flask, a fifth full
  DRAWINGS["ratios/research-and-development-ratio"] = lambda do |d|
    cx, top, h = d.s(400, 120), 12, d.s(236, 210)
    w = d.s(120, 104)
    neck = 20
    wall = ->(s) { [[cx + s * neck, top], [cx + s * neck, top + h * 0.32], [cx + s * w, top + h]] }
    lv = top + h * 0.845
    k = neck + (w - neck) * (lv - top - h * 0.32) / (h * 0.68)
    d.shape(wall.(-1) + wall.(1).reverse, "f-a")
    d.shape([[cx - k, lv], [cx + k, lv], [cx + w, top + h], [cx - w, top + h]], "u-o")
    d.path(d.poly(wall.(-1) + wall.(1).reverse), "p-t", :width => 3)
    d.rect(cx - neck - 8, top - 6, 2 * neck + 16, 10, "u-m", 4)
    [[-0.3, 0.72, 7], [0.1, 0.64, 10], [0.26, 0.77, 5], [-0.06, 0.5, 6], [0.06, 0.38, 4]].each { |a, b, r| d.circle(cx + a * w, top + h * b, r, "o-t") }
    d.t(cx, top + h - 11, "20", "t", :mid, :size => d.s(20, 17))
    d.t(cx + d.s(80, 60), top + h * 0.3, ["Revenue: 100 fills the flask", "Full flask:|100 of revenue"], "a-t")
    d.t(cx + w + d.s(16, 6), top + h - 12, ["Research and development: 20", "Research:|20"], "o-t")
    top + h + 8
  end

  # an office tower at night with a few lights on
  DRAWINGS["ratios/research-and-development-to-market-cap"] = lambda do |d|
    cols, rows = d.s(20, 10), d.s(5, 10)
    x, top, cw, ch = d.s(150, 24), 34, d.s(28, 23), d.s(38, 20)
    w, h = cols * cw + 16, rows * ch + 26
    d.rect(x, top, w, h, "f-a f-more", 3)
    d.rect(x + w * 0.46, top - 20, 4, 20, "u-m", 0)
    lit = d.s([7, 33, 52, 74, 91], [13, 28, 46, 67, 81])
    (cols * rows).times { |i| on = lit.include?(i); d.rect(x + 8 + (i % cols) * cw + 4, top + 10 + (i / cols) * ch + 4, cw - 8, ch - 8, on ? "o-t" : "bg", 1) }
    d.rect(x + w / 2 - 14, top + h - 18, 28, 18, "bg", 1)
    d.circle(d.s(70, 310), 40, d.s(20, 14), "f-m f-more")
    d.t(x + w + 18, d.s(top + 60, top + 84), ["The market pays 100|for the building", "Price:|100"], "a-t")
    d.t(x + w + 18, d.s(top + 124, top + 144), ["The lights that are on:|5 of research a year", "Labs:|5"], "o-t")
    d.line(d.s(40, 0), top + h, d.w - 4, top + h, "l")
    top + h + 6
  end

  # five vintages of research, each worn a little further
  DRAWINGS["ratios/research-and-development-capital-to-assets"] = lambda do |d|
    x0, slot, u, base = d.s(30, 0), d.s(104, 47), d.s(13, 12), 34 + 10 * d.s(13, 12)
    [2, 4, 6, 8, 10].each_with_index do |v, i|
      x = x0 + i * slot
      w = slot - d.s(26, 9)
      d.rect(x, base - 10 * u, w, 10 * u, "g", 3)
      d.rect(x, base - v * u, w, v * u, "u-a", 3)
      d.t(x + w / 2, base - v * u / 2 + 5, v.to_s, "t", :mid)
      d.t(x + w / 2, base + 20, i == 4 ? "Now" : ["#{4 - i} years ago", "-#{4 - i}"], "m", :mid, :bold => false)
    end
    d.t(x0, 18, ["10 of research in every year. The dashed part has lost its value", "10 a year, dashed is worn off"])
    ax = d.s(620, 248)
    s = d.s(150, 90)
    ay = base - s
    d.rect(ax, ay, s, s, "f-o f-more", 3)
    k = s / 2.0
    d.rect(ax, base - k, k, k, "bg", 3)
    d.rect(ax, base - k, k, k, "u-a", 3)
    d.t(ax + k / 2, base - k / 2 + 6, "30", "t", :mid)
    d.t(ax + s / 2, ay + k * 0.6, ["Assets: 120", "120"], "t", :mid)
    d.t(ax, base + 20, ["Research capital is a quarter", "a quarter"], "a-t")
    base + 28
  end

  # a radar with a circle that every corner has to pass
  DRAWINGS["ratios/research-and-development-surprise"] = lambda do |d|
    r = d.s(118, 96)
    cx, cy = d.s(440, 170), r + 34
    k = ->(v) { r * Math.sqrt(v / 30.0) }
    at = ->(i, v) { a = i * Math::PI / 2; [cx + k.(v) * Math.sin(a), cy - k.(v) * Math.cos(a)] }
    [10, 20, 30].each { |v| d.circle(cx, cy, k.(v), "s-m thin f-none") }
    4.times { |i| d.line(cx, cy, *at.(i, 30), "s-m thin") }
    v = [30, 12, 8, 6]
    d.shape(v.each_with_index.map { |a, i| at.(i, a) }, "u-a")
    d.circle(cx, cy, k.(5), "f-o")
    d.circle(cx, cy, k.(5), "d f-none")
    v.each_with_index { |a, i| d.circle(*at.(i, a), 5, "a-t") }
    d.t(cx + 12, cy - r + 4, ["Growth of research: 30%", "Research growth: 30%"], "a-t")
    d.t(cx + r + 8, cy - 8, ["Share of revenue: 12%", "Of revenue|12%"], "a-t")
    d.t(cx + 10, cy + k.(8) + 22, ["Growth relative to assets: 8%", "Growth to assets: 8%"], "a-t")
    d.t(cx - r - 8, cy - 8, ["Share of assets: 6%", "Of assets|6%"], "a-t", :end)
    d.t(d.s(d.w, 0), 16, ["All four pass the dashed 5%: the flag is 1", "All pass the dashed 5%: flag 1"], "o-t", d.s(:end, :start))
    cy + k.(8) + d.s(60, 40)
  end

  # a megaphone
  DRAWINGS["ratios/selling-and-marketing-ratio"] = lambda do |d|
    cy, x, k = d.s(130, 116), d.s(130, 4), d.s(1.0, 0.62)
    d.rect(x, cy - 28 * k, 40 * k, 56 * k, "u-o", 6)
    d.shape([[x + 44 * k, cy - 28 * k], [x + 190 * k, cy - 88 * k], [x + 190 * k, cy + 88 * k], [x + 44 * k, cy + 28 * k]], "u-o")
    d.shape([[x + 12 * k, cy + 30 * k], [x + 44 * k, cy + 30 * k], [x + 60 * k, cy + 92 * k], [x + 30 * k, cy + 92 * k]], "u-o")
    d.t(x + 128 * k, cy + 7, "25", "t", :mid, :size => d.s(30, 20))
    d.t(x, cy + d.s(122, 92), ["Selling and marketing: 25", "Marketing: 25"], "o-t")
    ox = x + 100 * k
    4.times do |i|
      r = (130 + i * 52) * k + d.s(0, 6)
      d.path("M#{ox + r * 0.86} #{cy - r * 0.5}A#{r} #{r} 0 0 1 #{ox + r * 0.86} #{cy + r * 0.5}", "p-a", :width => d.s(12, 9))
    end
    lx = ox + 330 * k
    d.t(lx, cy - 4, ["Revenue that comes back: 100,|4 for every 1 spent", "Revenue:|100, or 4|for every 1"], "a-t")
    cy + d.s(130, 100)
  end

  # an umbrella: the overhead over the business
  DRAWINGS["ratios/general-and-administrative-ratio"] = lambda do |d|
    cx, top, r = d.s(430, 170), 14, d.s(210, 150)
    y = top + r * 0.52
    d.path("M#{cx - r} #{y}A#{r} #{r * 0.52} 0 0 1 #{cx + r} #{y}#{(0..3).map { |i| "q#{-r / 4} -16 #{-r / 2} 0" }.join}Z", "u-o")
    [-0.5, 0, 0.5].each { |a| d.path("M#{cx} #{top}Q#{cx + a * r * 1.1} #{top + r * 0.2} #{cx + a * r} #{y - 2}", "inner", :width => 1.5) }
    d.t(cx + d.s(300, 0), d.s(y - 40, y - 28), ["Overhead: 10", ""], "o-t") if d.big?
    d.t(cx - r * 0.25, y - 24, "Overhead: 10", "t", :mid) unless d.big?
    base = y + d.s(140, 130)
    d.path("M#{cx} #{y - 4}V#{base - 14}a13 13 0 0 1 -26 0", "p-m", :width => 5)
    u = d.s(33, 26)
    10.times { |i| x = cx - 5 * u + i * u; hgt = d.s([64, 84, 70, 92, 76], [54, 74, 62, 80, 66])[i % 5]; d.rect(x + 2, base - hgt, u - 4, hgt, "u-a", 3) unless [4].include?(i) }
    d.t(cx + (d.big? ? 230 : 0), d.s(base - 30, base + 20), ["The business that has to pay for it:|100 of revenue", "Business below: 100 of revenue"], "a-t", d.s(:start, :mid))
    d.line(cx - r, base, cx + r, base, "l")
    base + d.s(6, 28)
  end

  # two pay packets, one with notes and one with a share in it
  DRAWINGS["ratios/stock-based-compensation-ratio"] = lambda do |d|
    x, y, w, h = d.s(250, 40), 14, d.s(330, 260), d.s(190, 166)
    d.rect(x, y, w, h, "f-o", 4)
    d.rect(x + 8, y + 8, w - 16, h - 16, "s-o f-none", 3)
    d.rect(x + 14, y + 14, w - 28, h - 28, "d f-none", 3)
    [[0, 0], [1, 0], [0, 1], [1, 1]].each { |a, b| d.circle(x + 24 + a * (w - 48), y + 24 + b * (h - 48), 7, "o-t") }
    d.t(x + w / 2, y + d.s(46, 42), "SHARES INSTEAD OF SALARY", "m", :mid, :size => d.s(13, 11))
    d.t(x + w / 2, y + d.s(104, 92), "8", "o-t", :mid, :size => d.s(54, 42))
    d.t(x + w / 2, y + d.s(130, 114), "of 100 in revenue", "a-t", :mid)
    d.curve([[x + w * 0.24, y + h * 0.84], [x + w * 0.3, y + h * 0.76], [x + w * 0.34, y + h * 0.86], [x + w * 0.4, y + h * 0.77], [x + w * 0.5, y + h * 0.84]], "p-t", :width => 1.5)
    sx, sy = x + w * 0.8, y + h * 0.78
    pts = (0...32).map { |i| a = i * Math::PI / 16; k = i.even? ? 21 : 16; [sx + k * Math.sin(a), sy - k * Math.cos(a)] }
    d.shape(pts, "u-o")
    d.t(d.s(x + w + 24, d.w / 2), d.s(y + h - 34, y + h + 24), ["No cash leaves the company,|but the owners get a smaller share", "No cash leaves, owners are diluted"], "m", d.s(:start, :mid), :bold => false)
    y + h + d.s(8, 32)
  end

  # parcels that were delivered and parcels still to go
  DRAWINGS["ratios/deferred-revenue-ratio"] = lambda do |d|
    s, gap = d.s(56, 38), d.s(10, 8)
    per = d.s(10, 7)
    y = 34
    box = lambda do |x, yy, bow|
      d.rect(x, yy + s * 0.2, s, s * 0.8, bow ? "u-o" : "f-a f-more", 3)
      d.rect(x - 2, yy + s * 0.2, s + 4, s * 0.2, bow ? "u-o" : "f-a f-more", 2)
      if bow
        d.rect(x + s * 0.42, yy + s * 0.2, s * 0.16, s * 0.8, "bg", 0)
        [-1, 1].each { |k| d.path("M#{x + s / 2} #{yy + s * 0.2}c#{k * s * 0.1} #{-s * 0.34} #{k * s * 0.42} #{-s * 0.3} #{k * s * 0.32} #{-s * 0.08}Z", "o-t") }
      else
        d.path("M#{x + s * 0.3} #{yy + s * 0.7}l#{s * 0.15} #{s * 0.14}l#{s * 0.27} #{-s * 0.3}", "p-a", :width => 3)
      end
    end
    10.times { |i| box.((i % per) * (s + gap), y + (i / per) * (s + 12), false) }
    d.t(0, 18, ["Delivered in the year, so counted as revenue: 100", "Delivered: 100 of revenue"], "a-t")
    if d.big?
      3.times { |i| box.(10 * (s + gap) + 24 + i * (s + gap), y, true) }
      d.t(10 * (s + gap) + 24, y + s + 28, "Paid, still to deliver: 30", "o-t")
      d.line(10 * (s + gap) + 6, 20, 10 * (s + gap) + 6, y + s + 32, "s-m dash")
      return_y = y + s + 40
    else
      yy = y + 2 * (s + 12) + 24
      3.times { |i| box.(i * (s + gap), yy, true) }
      d.t(3 * (s + gap) + 10, yy + s * 0.7, "Paid, to deliver: 30", "o-t")
      return_y = yy + s + 8
    end
    return_y
  end

  # three laps on a track
  DRAWINGS["ratios/working-capital-turnover-ratio"] = lambda do |d|
    cx, cy, a, b = d.s(420, 170), d.s(130, 116), d.s(170, 66), d.s(108, 98)
    oval = ->(k) { r = b * k; "M#{cx - a} #{cy - r}H#{cx + a}A#{r} #{r} 0 0 1 #{cx + a} #{cy + r}H#{cx - a}A#{r} #{r} 0 0 1 #{cx - a} #{cy - r}Z" }
    [1.0, 0.8, 0.6].each_with_index { |k, i| d.path(oval.(k), i == 2 ? "p-a" : "p-o", :width => b * 0.15) }
    d.rect(cx - 3, cy + b * 0.5, 6, b * 0.6, "t", 0)
    [1.0, 0.8, 0.6].each_with_index { |k, i| x = cx + a * 0.4; d.circle(x, cy - b * k, b * 0.085, "bg"); d.t(x, cy - b * k + 4, (3 - i).to_s, "t", :mid, :size => d.s(13, 11)) }
    d.t(cx, cy - 6, ["One lap: 50 of working capital", "A lap: 50"], "a-t", :mid)
    d.t(cx, cy + 16, ["Three laps: 150 of revenue", "3 laps: 150"], "o-t", :mid)
    cy + b * 1.1 + 8
  end

  # a crane that lifts one block of five
  DRAWINGS["ratios/capex-intensity"] = lambda do |d|
    floor, mx, top = d.s(256, 236), d.s(300, 104), 24
    s = d.s(60, 42)
    d.path("M#{mx - 10} #{floor}V#{top + 16}M#{mx + 10} #{floor}V#{top + 16}" + (0..8).map { |i| y = top + 16 + i * (floor - top - 16) / 9.0; h = (floor - top - 16) / 9.0; "M#{mx - 10} #{y}L#{mx + 10} #{y + h}" }.join, "p-m", :width => 2)
    d.path("M#{mx - d.s(90, 62)} #{top + 16}H#{mx + d.s(330, 210)}M#{mx} #{top - 8}L#{mx + d.s(330, 210)} #{top + 16}M#{mx} #{top - 8}L#{mx - d.s(90, 62)} #{top + 16}", "p-m", :width => 2.5)
    d.rect(mx - d.s(90, 62), top + 16, d.s(34, 24), d.s(28, 22), "u-m", 2)
    hx = mx + d.s(230, 150)
    d.line(hx, top + 16, hx, top + d.s(66, 60), "s-m")
    d.rect(hx - s / 2, top + d.s(66, 60), s, s, "u-o", 4)
    d.t(hx, top + d.s(66, 60) + s / 2 + 5, "20", "t", :mid)
    d.t(hx + s / 2 + 12, top + d.s(66, 60) + s / 2 + 5, ["Capital expenditure", "Capex"], "o-t")
    4.times { |i| d.rect(mx + d.s(80, 40) + i * (s + 5), floor - s, s, s, "u-a", 4); d.t(mx + d.s(80, 40) + i * (s + 5) + s / 2, floor - s / 2 + 5, "20", "t", :mid) }
    d.t(d.s(mx + 80 + 4 * (s + 5) + 14, 0), d.s(floor - 26, floor + 20), ["100 of revenue|in all", "100 of revenue in all"], "a-t")
    d.line(0, floor, d.w, floor, "l")
    floor + d.s(6, 28)
  end

  # a waterfall of the asset base
  DRAWINGS["ratios/capex-to-depreciation"] = lambda do |d|
    top, h, slot = 26, d.s(200, 176), d.w / 4.0
    y = ->(v) { top + h - (v - 100) * h / 140.0 }
    bars = [[200, 100, "f-m f-more", ["Start of year", "Start"], "", "m"], [200, 150, "u-a", ["Lost to depreciation", "Lost"], "-50", "a-t"], [225, 150, "u-o", ["New investment", "Invested"], "+75", "o-t"], [225, 100, "f-m f-more", ["End of year", "End"], "+25", "m"]]
    bars.each_with_index do |(a, b, cls, label, v, tc), i|
      x, w = i * slot + slot * 0.13, slot * 0.74
      d.rect(x, y.(a), w, y.(b) - y.(a), cls, 3)
      d.t(x + w / 2, i == 3 ? y.(a) - 9 : (y.(a) + y.(b)) / 2 + 6, v, i == 3 ? "o-t" : "t", :mid, :size => d.s(18, 15)) unless v.empty?
      d.t(x + w / 2, top + h + 20, label, tc, :mid)
      next if i == 3
      lv = [200, 150, 225][i]
      d.line(x + w, y.(lv), (i + 1) * slot + slot * 0.13, y.(lv), "s-m dash")
    end
    d.line(3 * slot + slot * 0.13, y.(200), d.w - slot * 0.13, y.(200), "inner")
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # the rings of a tree trunk
  DRAWINGS["ratios/asset-growth"] = lambda do |d|
    r = d.s(118, 100)
    cx, cy = d.s(330, 106), r + 10
    inner = r * Math.sqrt(200 / 230.0)
    wob = ->(q, s) { (0...40).map { |i| a = i * Math::PI / 20; k = q * (1 + 0.018 * Math.sin(3 * a + s) + 0.012 * Math.sin(5 * a)); [cx + k * Math.sin(a), cy - k * Math.cos(a)] } }
    d.curve(wob.(r, 0.4) + [wob.(r, 0.4)[0]], "u-o", :close => "Z")
    d.curve(wob.(inner, 0.4) + [wob.(inner, 0.4)[0]], "bg", :close => "Z")
    d.curve(wob.(inner, 0.4) + [wob.(inner, 0.4)[0]], "u-a", :close => "Z")
    [0.84, 0.68, 0.5, 0.36, 0.2].each { |k| pts = wob.(inner * k, 0.4 + k); d.curve(pts + [pts[0]], "inner", :width => 1.5) }
    d.line(cx + inner * 0.6, cy - inner * 0.3, cx + r + d.s(30, 10), cy - inner * 0.3, "s-m thin")
    d.t(cx + r + d.s(36, 14), cy - inner * 0.3 + 5, ["All the years before: 200 of assets", "Before: 200"], "a-t")
    d.line(cx + r * 0.94, cy + r * 0.3, cx + r + d.s(30, 10), cy + r * 0.3, "s-o")
    d.t(cx + r + d.s(36, 14), cy + r * 0.3 + 5, ["The ring of this year: 30, which makes 230", "This year:|+30, so 230"], "o-t")
    2 * r + 22
  end

  # a bar of chocolate with a corner broken off
  DRAWINGS["ratios/net-operating-assets"] = lambda do |d|
    s, x0, y0 = d.s(42, 27), d.s(150, 0), 34
    gone = ->(c, r) { c < 3 }
    50.times do |i|
      c, r = i % 10, i / 10
      cls = c >= 8 ? "g" : "u-a"
      cx, cy = gone.(c, r) ? [-d.s(30, 0), d.s(0, 0)] : [0, 0]
      cls = "u-o" if gone.(c, r)
      x, y = x0 + c * s + cx + (gone.(c, r) ? 0 : d.s(0, 8)), y0 + r * s + cy + (gone.(c, r) ? 8 : 0)
      d.rect(x + 1, y + 1, s - 2, s - 2, cls, 4)
      d.rect(x + s * 0.2, y + s * 0.2, s * 0.6, s * 0.6, "inner f-none", 2) unless c >= 8
    end
    b = y0 + 5 * s
    d.t(d.s(x0 - 30, 0), 20, ["Suppliers: 30", "Off: 30"], "o-t")
    d.t(x0 + 3 * s + d.s(0, 8), 20, ["Left: 50 of net operating assets", "Left: 50"], "a-t")
    d.t(d.s(d.w, d.w), d.s(y0 + 2.4 * s, 20), ["Cash and investments: 20,|not part of the operations", "Cash: 20"], "m", :end)
    d.t(x0 + d.s(0, 0), b + 28, ["The whole bar was 100 of total assets", "The whole bar: 100 of assets"], "t")
    b + 36
  end

  # a steady pulse with one strong beat
  DRAWINGS["ratios/abnormal-capital-investment"] = lambda do |d|
    base, u, slot = d.s(196, 172), d.s(10.5, 9.4), d.w / 4.0
    pts = [[0, base]]
    [10, 10, 10, 15].each_with_index do |v, i|
      c = (i + 0.5) * slot
      k = slot * 0.09
      pts += [[c - 3 * k, base], [c - 2 * k, base + 12], [c, base - v * u], [c + 2 * k, base + 20], [c + 3 * k, base]]
    end
    pts << [d.w, base]
    d.rect(0, base - 10 * u, d.w, 10 * u, "f-a", 0)
    d.line(0, base - 10 * u, d.w, base - 10 * u, "s-a dash")
    d.path(d.poly(pts[0..15]), "p-a", :width => 3)
    d.path(d.poly(pts[15..-1]), "p-o", :width => 4)
    3.times { |i| d.t((i + 0.5) * slot, base - 10 * u - 10, "10%", "a-t", :mid) }
    d.t(3.5 * slot, base - 15 * u - 10, "15%", "o-t", :mid)
    d.t(3.5 * slot - 34, base - 12.6 * u, "Half as much again", "o-t", :end) if d.big?
    %w[3 2 1].each_with_index { |n, i| d.t((i + 0.5) * slot, base + 44, ["#{n} years ago", "-#{n}"], "m", :mid, :bold => false) }
    d.t(3.5 * slot, base + 44, "This year", "o-t", :mid)
    d.t(0, 16, ["Capital expenditure as a share of sales", "Capex as a share of sales"])
    base + 52
  end

  # a house that gets an extension
  DRAWINGS["ratios/investment-to-assets"] = lambda do |d|
    floor, k = d.s(252, 226), d.s(1.0, 0.8)
    x, w, h = d.s(230, 6), 240 * k, 120 * k
    d.shape([[x - 14, floor - h], [x + w / 2, floor - h - 76 * k], [x + w + 14, floor - h]], "u-a")
    d.rect(x, floor - h, w, h, "u-a", 1)
    [[0.12, 0.2], [0.62, 0.2]].each { |a, b| d.rect(x + w * a, floor - h * (1 - b), w * 0.26, h * 0.3, "bg", 1); d.line(x + w * (a + 0.13), floor - h * (1 - b), x + w * (a + 0.13), floor - h * (0.7 - b), "s-a") }
    d.rect(x + w * 0.42, floor - h * 0.4, w * 0.16, h * 0.4, "bg", 1)
    d.t(x + w / 2, floor - h - 18 * k, ["Assets: 200", "Assets: 200"], "t", :mid)
    ew, eh = 66 * k, 88 * k
    ex = x + w + 6
    d.rect(ex, floor - eh * 0.8, ew, eh * 0.8, "u-o", 1)
    d.rect(ex, floor - eh, ew, eh * 0.17, "f-o f-more", 1)
    3.times { |i| yy = floor - eh * (0.3 + i * 0.32); d.line(ex - 2, yy, ex + ew + 16, yy, "s-m") }
    [0, 0.5, 1].each { |a| d.line(ex + a * (ew + 12), floor, ex + a * (ew + 12), floor - eh - 16, "s-m") }
    lx = ex + ew + d.s(34, 20)
    d.t(lx, floor - eh * 0.4, ["Property, plant and equipment: 16", "Plant: 16"], "o-t")
    d.t(lx, floor - eh * 0.9, ["Inventory: 4", "Stock: 4"], "o-t")
    d.t(lx, floor - eh - d.s(38, 34), ["Added this year: 20", "Added: 20"], "o-t")
    d.line(d.s(160, 0), floor, d.w, floor, "l")
    floor + 6
  end

  # a forklift that brings one more pallet to the rack
  DRAWINGS["ratios/inventory-investment"] = lambda do |d|
    floor = d.s(252, 226)
    cols, rows = 5, 4
    cw, ch = d.s(76, 36), d.s(54, 48)
    5.times do |r|
      break if r == rows
      cols.times { |c| d.rect(c * cw + 7, floor - r * ch - ch + 13, cw - 14, ch - 18, "f-a f-more", 2); d.t(c * cw + cw / 2, floor - r * ch - ch / 2 + 8, "10", "t", :mid, :size => d.s(13, 10)) }
      d.line(0, floor - r * ch - 3, cols * cw, floor - r * ch - 3, "s-m")
    end
    (cols + 1).times { |c| d.line(c * cw, floor, c * cw, floor - rows * ch, "s-m") }
    d.t(0, floor - rows * ch - 12, ["Total assets: 200", "Assets: 200"], "a-t")
    k = d.s(1.0, 0.74)
    x = d.s(520, 206)
    d.path("M#{x + 74 * k} #{floor - 8}V#{floor - 140 * k}", "p-m", :width => 6)
    d.path("M#{x} #{floor - 62 * k}H#{x + 72 * k}", "p-m", :width => 5)
    d.rect(x + 2, floor - 66 * k - 44 * k, 62 * k, 44 * k, "u-o", 3)
    d.t(x + 33 * k, floor - 82 * k, "10", "t", :mid)
    d.rect(x + 82 * k, floor - 58 * k, 84 * k, 42 * k, "u-m", 6)
    d.path("M#{x + 92 * k} #{floor - 58 * k}V#{floor - 112 * k}H#{x + 140 * k}L#{x + 156 * k} #{floor - 58 * k}", "p-m", :width => 5)
    d.circle(x + 118 * k, floor - 88 * k, 10 * k, "f-m f-more")
    [98, 150].each { |a| d.circle(x + a * k, floor - 12 * k, 12 * k, "bg"); d.circle(x + a * k, floor - 12 * k, 12 * k, "u-m") }
    d.t(x + d.s(0, 0), floor - 140 * k - d.s(18, 16), ["Inventory added this year: 10", "Stock added: 10"], "o-t")
    d.line(0, floor, d.w, floor, "l")
    floor + 6
  end

  # a rose with a petal for every use of the money
  DRAWINGS["ratios/capital-allocation"] = lambda do |d|
    r = d.s(128, 104)
    cx, cy = d.s(430, 170), d.s(152, 134)
    [["Research", 30], ["Dividends", 25], ["Capital expenditure", 20], ["Working capital", 10], ["Acquisitions", 10], ["Buybacks", 5]].each_with_index do |(name, v), i|
      k = r * Math.sqrt(v / 30.0)
      a, b = i / 6.0 - 1 / 12.0, i / 6.0 + 1 / 12.0
      d.slice(cx, cy, k, a + 0.004, b - 0.004, i.zero? ? "u-o" : i.odd? ? "u-a" : "f-a f-more")
      t = i / 6.0 * 2 * Math::PI
      d.t(cx + k * 0.68 * Math.sin(t), cy - k * 0.68 * Math.cos(t) + 5, v.to_s, "t", :mid, :size => d.s(14, 12)) if v > 5
      side = Math.sin(t).abs < 0.1 ? 0 : (Math.sin(t) <=> 0)
      lx, ly = cx + (k + 12) * Math.sin(t), cy - (k + 12) * Math.cos(t)
      short = { "Capital expenditure" => "Capex", "Working capital" => "Working capital", "Research" => "Research" }[name] || name
      ly += Math.cos(t).negative? ? 14 : 0
      d.t(lx, ly + (side.zero? ? (i.zero? ? 6 : 4) : 0), [v == 5 ? "#{name} 5" : name, v == 5 ? "#{short} 5" : short], i.zero? ? "o-t" : "m", { 0 => :mid, 1 => :start, -1 => :end }[side])
    end
    d.t(0, d.s(20, cy + r * 0.92 + 26), ["100 spent in the year", "100 spent in the year"], "t")
    cy + r * 0.92 + d.s(4, 34)
  end

  # a loaded truck
  DRAWINGS["ratios/operating-leverage"] = lambda do |d|
    x, y, w, h = d.s(140, 4), d.s(30, 34), d.s(470, 250), d.s(150, 118)
    d.rect(x, y, w, h, "g", 4)
    d.rect(x + 4, y + 4, (w - 8) * 0.6 - 2, h - 8, "u-o", 3)
    d.rect(x + 4 + (w - 8) * 0.6, y + 4, (w - 8) * 0.2, h - 8, "f-o f-more", 3)
    d.t(x + w * 0.3, y + h / 2 + 5, ["Goods sold: 60", "Goods: 60"], "t", :mid)
    d.t(x + w * 0.7, y + h / 2 - 4, ["Selling and|offices: 20", "Offices|20"], "t", :mid)
    d.t(x + w * 0.9, y + h / 2 - 4, ["Empty|20", "20"], "m", :mid)
    cx = x + w + 6
    cw = d.s(110, 74)
    d.path("M#{cx} #{y + h}V#{y + h * 0.3}H#{cx + cw * 0.62}L#{cx + cw} #{y + h * 0.62}V#{y + h}Z", "u-a")
    d.path("M#{cx + cw * 0.3} #{y + h * 0.4}H#{cx + cw * 0.58}L#{cx + cw * 0.82} #{y + h * 0.62}H#{cx + cw * 0.3}Z", "bg")
    [0.12, 0.26].each { |a| d.circle(x + w * a, y + h + 14, d.s(20, 15), "u-m") }
    d.circle(cx + cw * 0.55, y + h + 14, d.s(20, 15), "u-m")
    d.rect(x, y + h + 1, w + 6, 6, "u-m", 0)
    f = y + h + 14 + d.s(20, 15)
    d.line(0, f, d.w, f, "l")
    d.t(d.s(cx + cw + 16, 4), d.s(y + h * 0.5, 20), ["The truck: 100|of total assets", "The truck: 100 of assets"], "a-t")
    f + 6
  end

  # a pencil that gets shorter
  DRAWINGS["ratios/fixed-asset-age"] = lambda do |d|
    len, th = d.s(640, 268), d.s(30, 24)
    5.times do |i|
      y = 34 + i * d.s(44, 38)
      l = len * (1 - i * 0.1)
      tip = d.s(34, 24)
      d.rect(0, y, d.s(26, 16), th, "u-m", 5)
      d.rect(d.s(28, 18), y, l - tip - d.s(28, 18), th, i.zero? ? "u-a" : "f-a f-more", 0)
      d.line(d.s(28, 18), y + th / 2, l - tip, y + th / 2, "inner")
      d.shape([[l - tip, y], [l, y + th / 2], [l - tip, y + th]], "f-m f-more")
      d.shape([[l - tip * 0.3, y + th * 0.35], [l, y + th / 2], [l - tip * 0.3, y + th * 0.65]], "t")
      d.rect(l + 3, y, len * 0.1 - 6, th, "d f-none", 3) if i.positive?
      d.t(len + d.s(24, 12), y + th / 2 + 5, i.zero? ? ["This year: 100", "100"] : ["After #{i} year#{"s" if i > 1}: #{100 - i * 10}", (100 - i * 10).to_s], i.zero? ? "a-t" : "m")
    end
    d.t(0, 18, ["Every year 10 is sharpened off", "Every year 10 is sharpened off"], "o-t")
    34 + 4 * d.s(44, 38) + th + 8
  end

  # five machines of different ages
  DRAWINGS["ratios/average-age-of-fixed-assets"] = lambda do |d|
    slot, floor, h = d.w / 5.0, d.s(200, 178), d.s(120, 98)
    [2, 4, 6, 8, 10].each_with_index do |age, i|
      cx = (i + 0.5) * slot
      w = slot * 0.62
      worn = age / 12.0
      d.path("M#{cx - w / 2} #{floor}V#{floor - h * 0.7}H#{cx - w * 0.2}V#{floor - h}H#{cx + w * 0.1}V#{floor - h * 0.7}H#{cx + w / 2}V#{floor}Z", "f-m f-more")
      d.rect(cx - w / 2 + 4, floor - 4 - (h * 0.7 - 8) * worn, w - 8, (h * 0.7 - 8) * worn, "u-a", 2)
      [-0.28, 0.28].each { |a| d.circle(cx + a * w, floor + 2, d.s(9, 6), "u-m") }
      d.circle(cx + w * 0.3, floor - h * 0.86, d.s(17, 12), i == 2 ? "o-t" : "off")
      d.t(cx + w * 0.3, floor - h * 0.86 + 5, age.to_s, i == 2 ? "bg" : "t", :mid, :size => d.s(15, 11))
      d.t(cx, floor + 32, (age * 2).to_s, "a-t", :mid)
    end
    d.t(0, 18, ["Five machines and their age in years. On average they are 6", "Five machines, 6 years on average"], "o-t")
    d.t(0, floor + 54, ["Written off on each so far, 60 together. Each of them loses 2 a year, 10 together", "Written off so far: 60 together"], "a-t")
    d.line(0, floor + d.s(12, 9), d.w, floor + d.s(12, 9), "l")
    floor + 62
  end

  # a film of a machine that wears out
  DRAWINGS["ratios/useful-life-of-fixed-assets"] = lambda do |d|
    per, gap = d.s(12, 6), 5
    w = (d.w - gap * (per - 1)) / per
    h = d.s(118, 78)
    12.times do |i|
      x, y = (i % per) * (w + gap), 32 + (i / per) * (h + 22)
      d.rect(x, y, w, h, "u-m", 2)
      4.times { |k| [y + 4, y + h - 10].each { |yy| d.rect(x + 5 + k * (w - 8) / 4.0, yy, (w - 8) / 4.0 - 5, 6, "bg", 1) } }
      d.rect(x + 3, y + 15, w - 6, h - 30, "bg", 1)
      full = h - 42
      hh = full * (12 - i) / 12.0
      d.rect(x + w * 0.22, y + h - 19 - hh, w * 0.56, hh, "u-a", 2)
      d.rect(x + w * 0.22, y + h - 19 - hh - full / 12.0, w * 0.56, full / 12.0 - 1, "o-t", 1) if i.positive?
      d.t(x + w / 2, y + h + 16, (i + 1).to_s, "m", :mid, :bold => false)
    end
    d.t(0, 18, ["Year 1: worth the 120 it cost", "Year 1: worth 120"], "a-t")
    d.t(d.w, 18, ["10 gone every year, until nothing is left after year 12", "10 gone a year"], "o-t", :end)
    32 + (12 / per) * (h + 22) + 2
  end

  # a slope that reaches the ground
  DRAWINGS["ratios/remaining-life-of-fixed-assets"] = lambda do |d|
    top, h, left = 34, d.s(200, 176), d.s(250, 80)
    w = d.w - left - 12
    x, y = ->(v) { left + v * w / 10.0 }, ->(v) { top + h - v * h / 100.0 }
    d.shape([[0, y.(136)], [x.(0), y.(100)], [x.(0), y.(0)], [0, y.(0)]].map { |a, b| [a, [b, 4].max] }, "f-m")
    d.shape([[x.(0), y.(100)], [x.(10), y.(0)], [x.(0), y.(0)]], "f-a f-more")
    d.path(d.poly([[x.(0), y.(100)], [x.(10), y.(0)]]), "p-a", :width => 3)
    d.path("M#{x.(3)} #{y.(70)}H#{x.(4)}V#{y.(60)}", "p-o", :width => 2.5)
    d.t(x.(4) + 8, y.(66), ["10 a year", "10 a year"], "o-t")
    d.circle(x.(0), y.(100), 7, "a-t")
    d.t(x.(0) + 14, y.(100) + 2, ["Worth 100 now", "100 now"], "a-t")
    d.t(x.(5), y.(16), ["10 years left", "10 years left"], "t", d.s(:mid, :end))
    d.t(d.s(20, 6), y.(24), ["Already|depreciated", "Past"], "m", :start, :bold => false)
    [0, 5, 10].each { |v| d.t(x.(v), top + h + 20, v.zero? ? "Now" : ["Year #{v}", v.to_s], "m", v == 10 ? :end : :mid, :bold => false) }
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # a beehive and its jars of honey
  DRAWINGS["ratios/net-long-term-asset-turnover"] = lambda do |d|
    floor, k = d.s(238, 212), d.s(1.0, 0.78)
    cx = d.s(260, 74)
    [[150, 0], [170, 1], [156, 2], [124, 3], [80, 4]].each { |w, i| d.rect(cx - w * k / 2, floor - (i + 1) * 38 * k, w * k, 36 * k, "u-a", 17 * k) }
    d.circle(cx, floor - 20 * k, 13 * k, "bg")
    d.t(cx, floor - 82 * k, ["Assets: 100", "Assets"], "t", :mid)
    d.t(cx, floor - 62 * k, "100", "t", :mid) unless d.big?
    [[126, 150], [150, 96], [108, 196]].each { |a, b| d.circle(cx + a * k, floor - (b + d.s(0, 44)) * k, 4, "o-t"); d.path("M#{cx + a * k - 4} #{floor - (b + d.s(0, 44)) * k - 3}q-6 -9 3 -7M#{cx + a * k + 2} #{floor - (b + d.s(0, 44)) * k - 3}q6 -9 4 0", "p-m", :width => 1.2) }
    3.times do |i|
      x, w, h = d.s(470, 156) + i * d.s(130, 62), d.s(100, 54), d.s(120, 92)
      fill = i < 2 ? 1.0 : 0.5
      d.rect(x, floor - h, w, h, "f-m", 10)
      d.rect(x + 4, floor - 4 - (h - 12) * fill, w - 8, (h - 12) * fill, "u-o", 7)
      d.rect(x + 6, floor - h - 14, w - 12, 13, "u-m", 3)
      d.t(x + w / 2, floor - 4 - (h - 12) * fill / 2 + 5, ["100", "100", "50"][i], "t", :mid)
    end
    d.t(d.s(470, 156), floor - d.s(150, 122), ["Revenue of the year: 250, two and a half jars", "Revenue: 250"], "o-t")
    d.line(d.s(140, 0), floor, d.w, floor, "l")
    floor + 6
  end

  # a traffic light
  DRAWINGS["ratios/fundamental-signals"] = lambda do |d|
    x, w, h = d.s(190, 0), d.s(86, 66), d.s(212, 180)
    d.rect(x, 8, w, h, "f-m f-more", 14)
    [["o-t", 0], ["off", 1], ["off", 2]].each { |cls, i| d.circle(x + w / 2, 8 + h * (0.19 + i * 0.31), w * 0.32, cls) }
    d.rect(x + w / 2 - 6, 8 + h, 12, 22, "u-m", 0)
    left, base = d.s(400, 116), 8 + h
    top = d.s(34, 34)
    r = d.s(300, 128)
    y = ->(v) { base - 24 - v * (base - 24 - top) / 30.0 }
    d.shape([[left, y.(0)], [left + r, y.(30)], [left + r, y.(10)]], "f-o")
    d.path(d.poly([[left, y.(0)], [left + r, y.(30)]]), "p-o", :width => 4)
    d.path(d.poly([[left, y.(0)], [left + r, y.(10)]]), "p-a", :width => 4)
    d.t(left + r + 12, y.(30) + 5, ["Receivables: +30%", "Receivables|+30%"], "o-t")
    d.t(left + r + 12, y.(10) + 5, ["Revenue: +10%", "Revenue|+10%"], "a-t")
    d.t(left + r - 8, y.(17.5), ["20 points", "20"], "t", :end)
    d.t(left, base + 12, ["A year ago", "Last year"], "m", :start, :bold => false)
    d.t(left + r, base + 12, "Now", "m", :end, :bold => false)
    base + 24
  end

  # a fence: new boards for old ones, and two more
  DRAWINGS["ratios/net-capital-expenditure"] = lambda do |d|
    slot, floor, h = d.w / 12.0, d.s(200, 176), d.s(140, 112)
    [0.3, 0.72].each { |a| d.rect(0, floor - h * a - 6, 10 * slot - 4, d.s(14, 10), "f-a f-more", 0); d.rect(10 * slot, floor - h * a - 6, 2 * slot - 4, d.s(14, 10), "f-o f-more", 0) }
    12.times do |i|
      x, w = i * slot + slot * 0.12, slot * 0.7
      d.shape([[x, floor], [x, floor - h + w * 0.5], [x + w / 2, floor - h], [x + w, floor - h + w * 0.5], [x + w, floor]], i < 10 ? "u-a" : "u-o")
      d.t(x + w / 2, floor - h / 2 + 5, "10", "t", :mid, :size => d.s(14, 10))
    end
    d.t(0, 18, ["120 spent in the year", "120 spent in the year"], "t")
    d.t(0, floor + 24, ["Replaces worn-out boards, the depreciation: 100", "Replaces old ones: 100"], "a-t")
    d.t(d.w, floor + 24, ["New length: 20", "New: 20"], "o-t", :end)
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # a hungry mouth and ten coins
  DRAWINGS["ratios/capex-to-operating-cash-flow-ratio"] = lambda do |d|
    r, cy = d.s(66, 38), d.s(104, 78)
    step = d.s(82, 31)
    cx = 5.75 * step
    d.slice(cx, cy, r, 0.34, 1.16, "u-o")
    d.circle(cx + r * 0.08, cy - r * 0.5, r * 0.11, "bg")
    10.times do |i|
      x = (i + 0.5) * step
      next if i == 5
      d.circle(x, cy, d.s(20, 11), i < 5 ? "g" : "u-a")
      d.t(x, cy + 5, "10", "t", :mid, :size => d.s(14, 9)) if i > 5
    end
    d.rect(0, cy + r + 12, 6 * step - 6, 4, "o-t", 2)
    d.rect(6 * step, cy + r + 12, 4 * step, 4, "a-t", 2)
    d.t(0, cy + r + 36, ["Eaten by capital expenditure: 60", "Eaten by capex: 60"], "o-t")
    d.t(d.big? ? 6 * step : d.w, cy + r + 36, ["Still there: 40", "Left: 40"], "a-t", d.s(:start, :end))
    d.t(0, 16, ["Operating cash flow of the year: 100", "Operating cash flow: 100"], "a-t")
    cy + r + 44
  end

  # five people, each with a heap of coins
  DRAWINGS["ratios/revenue-per-employee"] = lambda do |d|
    slot, floor = d.w / 5.0, d.s(214, 196)
    5.times do |i|
      cx = (i + 0.5) * slot
      d.person(cx - slot * 0.2, floor, d.s(104, 70), "u-o")
      [4, 6, 5].each_with_index { |n, k| d.pile(cx + slot * (0.06 + k * 0.15), floor, n + (i + k) % 2, slot * 0.14, "u-a", :thick => d.s(11, 9)) }
      d.t(cx + slot * 0.2, floor - d.s(92, 76), "100", "a-t", :mid)
    end
    d.t(0, 16, ["Revenue of 500, brought in by 5 people", "Revenue: 500, by 5 people"], "a-t")
    d.t(d.w / 2.0, floor + 24, ["100 for each employee", "100 for each employee"], "o-t", :mid)
    d.line(0, floor, d.w, floor, "l")
    floor + 32
  end

  # a round table, seen from above
  DRAWINGS["ratios/net-income-per-employee"] = lambda do |d|
    r = d.s(84, 72)
    cx, cy = d.s(400, 128), r + d.s(48, 42)
    5.times do |i|
      a = (i + 0.5) / 5.0 * 2 * Math::PI
      px, py = cx + (r + d.s(26, 22)) * Math.sin(a), cy - (r + d.s(26, 22)) * Math.cos(a)
      d.out << %(<ellipse cx="#{px.round(1)}" cy="#{py.round(1)}" rx="#{d.s(27, 22)}" ry="#{d.s(13, 11)}" transform="rotate(#{(a * 180 / Math::PI).round(1)} #{px.round(1)} #{py.round(1)})" class="u-o"/>)
      d.circle(px, py, d.s(12, 10), "o-t")
      d.slice(cx, cy, r, i / 5.0 + 0.006, (i + 1) / 5.0 - 0.006, "u-a")
      d.t(cx + r * 0.6 * Math.sin(a), cy - r * 0.6 * Math.cos(a) + 6, "20", "t", :mid, :size => d.s(17, 14))
    end
    lx = cx + r + d.s(86, 50)
    d.t(lx, cy - 10, ["On the table: 100 of net income", "Profit:|100"], "a-t")
    d.t(lx, cy + d.s(18, 34), ["Around it: 5 employees", "Staff: 5"], "o-t")
    2 * r + d.s(96, 84)
  end
end
