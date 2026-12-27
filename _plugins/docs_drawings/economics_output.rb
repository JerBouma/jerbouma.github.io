# frozen_string_literal: true

# The drawings on the pages about output, trade, government and prices, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # two quarters, the second one a little higher
  DRAWINGS["economics/gdp-growth"] = lambda do |d|
    base, u, wd = d.s(222, 202), d.s(1.7, 1.55), d.s(200, 104)
    x1, x2 = d.s(180, 20), d.s(500, 170)
    [x1, x2].each { |x| d.bar(x, base - 100 * u, wd, 100 * u, "u-a", "100", :size => d.s(20, 17)) }
    d.bar(x2, base - 110 * u, wd, 10 * u - 2, "u-o")
    d.line(x1, base - 100 * u - 1, x2 + wd + d.s(20, 10), base - 100 * u - 1, "s-m dash")
    d.t(x2 + wd + d.s(24, 10), base - 104 * u + 3, ["+10, so 10% growth", "+10%"], "o-t")
    d.t(x1 + wd / 2, base + 22, "One quarter", "m", :mid)
    d.t(x2 + wd / 2, base + 22, "The next", "m", :mid)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # quantity along, price up
  DRAWINGS["economics/gdp-deflator"] = lambda do |d|
    base, x, wd, u = d.s(216, 196), d.s(180, 62), d.s(420, 200), d.s(94, 84)
    d.bar(x, base - u, wd, u - 1, "u-o", ["Output at the prices of the base year: 100", "Base prices: 100"], :size => d.s(15, 13))
    d.bar(x, base - 2 * u, wd, u - 1, "u-a", ["Higher prices: another 100", "Higher prices: 100"], :size => d.s(15, 13))
    d.t(x - 12, base - u + 5, ["Price 1", "Price 1"], "o-t", :end)
    d.t(x - 12, base - 2 * u + 9, ["Price 2", "Price 2"], "a-t", :end)
    d.brace(x, x + wd, base + 5)
    d.t(x + wd / 2, base + 30, ["The same goods", "The same goods"], "t", :mid)
    d.t(x + wd + d.s(24, 10), base - u + 5, ["At current prices: 200,|so the deflator is 200", "Now:|200"], "a-t")
    base + 38
  end

  # output cut in two
  DRAWINGS["economics/consumption-to-gdp"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, "Output: 100")
    d.strip(38, d.s(78, 66), [[70, "u-o", "70", ["Consumed by households and government", "Consumption"], "o-t"], [30, "f-a f-more", "30", ["Invested or sold abroad", "The rest"], "a-t"]], :size => d.s(22, 18))
    38 + d.s(78, 66) + 30
  end

  # a column of output with the part for later years on top
  DRAWINGS["economics/investment-to-gdp"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(2, 1.8), d.s(280, 30), d.s(170, 120)
    d.bar(x, base - 75 * u, wd, 75 * u, "u-a", "75", :size => d.s(20, 17))
    d.bar(x, base - 100 * u, wd, 25 * u - 2, "u-o", "25", :size => d.s(20, 17))
    d.t(x + wd + d.s(24, 14), base - 87.5 * u + 5, ["Invested in machinery, buildings and stock", "Invested"], "o-t")
    d.t(x + wd + d.s(24, 14), base - 37.5 * u + 5, ["Used in the year itself", "Used this year"], "a-t")
    d.path("M#{x - 10} #{base}h-7V#{base - 100 * u}h7", "p-m", :width => 1.5)
    d.t(x - 26, base - 50 * u + 5, ["Output: 100", ""], "t", :end) if d.big?
    d.t(x, base - 100 * u - 10, "Output: 100", "t") unless d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # a part of the output, opened up below
  DRAWINGS["economics/fixed-investment-to-gdp"] = lambda do |d|
    h, u = d.s(56, 50), d.w / 100.0
    d.strip(24, h, [[22, "u-o", "22"], [78, "f-a f-more", ["The rest of the output: 78", "The rest: 78"]]])
    d.t(0, 14, "Output: 100", "a-t")
    y = 24 + h + d.s(44, 40)
    d.shape([[1, 24 + h + 2], [22 * u - 1, 24 + h + 2], [d.w - 1, y - 2], [1, y - 2]], "f-o")
    d.strip(y, h, [[10, "u-o", "10", ["Machinery and equipment", "Machinery"], "o-t"], [8, "u-o", "8", ["Buildings", "Buildings"], "o-t"], [4, "u-o", "4", ["Homes", "Homes"], "o-t"]])
    y + h + 30
  end

  # the border runs through the output
  DRAWINGS["economics/exports-to-gdp"] = lambda do |d|
    y, h = 40, d.s(74, 64)
    x = d.w * 0.7
    d.strip(y, h, [[70, "u-a", ["Sold at home: 70", "At home: 70"]], [30, "u-o", ["Abroad: 30", "Abroad: 30"]]], :wide => d.w - 18, :size => d.s(17, 13))
    d.shape([[d.w - 18, y - 8], [d.w, y + h / 2.0], [d.w - 18, y + h + 8]], "u-o")
    bx = (d.w - 18) * 0.7
    d.line(bx, 12, bx, y + h + 28, "s-t dash")
    d.t(bx - 10, 22, ["The country", "The country"], "m", :end)
    d.t(bx + 10, 22, ["Other countries", "Abroad"], "m")
    d.t(0, y + h + 24, ["Everything the country produces: 100", "Output: 100"], "a-t") if x
    y + h + 32
  end

  # what a country makes and what it brings in, on one scale
  DRAWINGS["economics/imports-to-gdp"] = lambda do |d|
    u, h = d.w / 130.0, d.s(66, 58)
    d.bar(0, 28, 100 * u - 2, h, "u-a", ["Produced in the country: 100", "Produced here: 100"], :size => d.s(17, 14))
    d.bar(100 * u, 28, 30 * u, h, "u-o", "30", :size => d.s(17, 14))
    d.t(d.w, 18, ["Bought from abroad", "From abroad"], "o-t", :end)
    d.brace(0, d.w, 28 + h + 6)
    d.t(d.w / 2, 28 + h + 32, ["Available in the country: 130", "Available: 130"], "m", :mid)
    28 + h + 40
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

  # the debt under twelve months of output
  DRAWINGS["economics/debt-to-gdp"] = lambda do |d|
    m, h = d.w / 12.0, d.s(56, 50)
    d.t(0, 16, ["What the country produces in a year: 100", "Output of a year: 100"], "a-t")
    names = d.s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec], %w[J F M A M J J A S O N D])
    12.times { |i| d.bar(i * m + 1, 26, m - 2, h, "u-a", names[i]) }
    y = 36 + h
    d.bar(1, y, 7.2 * m - 1, h, "u-o", ["Government debt: 60", "Debt: 60"], :size => d.s(16, 14))
    d.line(7.2 * m, 20, 7.2 * m, y + h + 8, "s-t dash")
    d.t(7.2 * m + 10, y + h / 2 + 5, ["7.2 months of output", "7.2 months"], "t")
    y + h + 12
  end

  # forty squares of a hundred
  DRAWINGS["economics/revenue-to-gdp"] = lambda do |d|
    per, z = d.s(20, 10), d.s(38, 25)
    x = d.s(20, 0)
    b = d.cells(x, 4, z, per, [[40, "u-o"], [60, "f-a f-more"]])
    lx = x + per * z + d.s(20, 6)
    d.t(lx, 4 + z * d.s(1, 2) + 5, ["Collected: 40", "Collected|40"], "o-t")
    d.t(lx, 4 + z * d.s(3.5, 7) + 5, ["Not collected: 60", "The rest|60"], "a-t")
    b + 4
  end

  # a ring of output with the taxes marked
  DRAWINGS["economics/tax-revenue-to-gdp"] = lambda do |d|
    r = d.s(108, 92)
    cx, cy = d.s(380, 102), r + 8
    d.ring(cx, cy, r, [[30, "u-o"], [70, "u-a"]])
    d.t(cx, cy - 2, ["Output|100", "Output|100"], "t", :mid, :size => d.s(18, 15))
    lx = cx + r + d.s(40, 20)
    d.t(lx, cy - r * 0.45, ["Paid in taxes: 30", "Taxes: 30"], "o-t")
    d.t(lx, cy + r * 0.6, ["Left to households and companies: 70", "Kept: 70"], "a-t")
    2 * r + 16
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

  # spending and revenue that drift apart
  DRAWINGS["economics/government-deficit"] = lambda do |d|
    wd = d.w - d.s(200, 82)
    x, y = d.axes(0, 16, wd, d.s(190, 168), [0, 4], [60, 104])
    up, dn = [78, 79, 84, 91, 100], [76, 77, 77, 79, 80]
    a, b = [up, dn].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    d.shape(a + b.reverse, "f-o")
    d.path(d.poly(a), "p-o", :width => 4)
    d.path(d.poly(b), "p-a", :width => 4)
    d.path("M#{wd + 5} #{y.(100)}h6V#{y.(80)}h-6", "p-t", :width => 1.5)
    d.t(wd + 20, y.(100) + 5, ["Spending: 100", "Spent 100"], "o-t")
    d.t(wd + 20, y.(90) + 5, ["Deficit: 20", "Gap 20"], "t")
    d.t(wd + 20, y.(80) + 5, ["Revenue: 80", "Taxes 80"], "a-t")
    b0 = y.(60) + 20
    d.t(0, b0, "Four years ago", "m", :start, :bold => false)
    d.t(wd, b0, "Now", "m", :end, :bold => false)
    b0 + 8
  end

  # the last bit of the bar, enlarged
  DRAWINGS["economics/deficit-to-gdp"] = lambda do |d|
    u, h = d.w / 100.0, d.s(54, 48)
    d.t(0, 14, "Output: 100", "m")
    d.rect(0, 24, d.w, h, "f-m", 3)
    d.bar(0, 24, 38 * u, h, "u-a", "38", :size => d.s(17, 14))
    d.rect(38 * u, 24, 2 * u, h, "o-t", 0)
    y = 24 + h + d.s(46, 42)
    x1, x2 = 30 * u, 50 * u
    bx, bw = d.s(200, 0), d.s(530, d.w)
    d.shape([[x1, 24 + h + 3], [x2, 24 + h + 3], [bx + bw, y - 3], [bx, y - 3]], "f-m")
    k = bw / 20.0
    d.rect(bx, y, bw, h, "f-m", 3)
    d.bar(bx, y, 8 * k, h, "u-a", ["Revenue: 38", "Revenue: 38"], :size => d.s(15, 13))
    d.bar(bx + 8 * k + 1, y, 2 * k - 1, h, "o-t")
    d.t(bx + 10 * k + 12, y + h / 2 + 5, ["Deficit: 2, spending ends at 40", "Deficit: 2"], "o-t")
    y + h + 8
  end

  # five equal parts of the revenue
  DRAWINGS["economics/interest-expenditure-to-revenue"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true, :cls => "p-a")
    d.mid(d.w / 2, 16, ["What the government collects: 40", "Revenue: 40"], "a-t")
    d.strip(38, d.s(74, 64), [[8, "u-o", "8", ["Interest on the debt", "Interest"], "o-t"]] + [[8, "u-a", "8"]] * 4, :size => d.s(20, 17))
    d.mid(d.w * 0.6, 38 + d.s(74, 64) + 21, ["Left for everything else: 32", "Everything else: 32"], "a-t")
    38 + d.s(74, 64) + 30
  end

  # the balance that is needed and the one there is
  DRAWINGS["economics/government-debt-dynamics"] = lambda do |d|
    wd = d.w - d.s(250, 0)
    x, y = d.axes(0, d.s(20, 40), wd, d.s(176, 150), [0, 8], [98, 109])
    need, have = (0..8).map { |i| [x.(i), y.(100)] }, (0..8).map { |i| [x.(i), y.(100 + i)] }
    d.shape(have + need.reverse, "f-a")
    d.path(d.poly(need), "p-o p-dash", :width => 3)
    d.path(d.poly(have), "p-a", :width => 4)
    d.t(d.s(wd + 14, 0), d.s(y.(108) + 5, 16), ["With the balance of 1%:|debt rises a point a year", "At 1%: up a point a year"], "a-t")
    d.t(d.s(wd + 14, wd), d.s(y.(100) + 5, y.(100) + 20), ["With a balance of 2%:|debt stays the same", "At 2%: debt stays the same"], "o-t", d.s(:start, :end))
    d.t(0, y.(98) + 20, "Now", "m", :start, :bold => false)
    d.t(wd, y.(98) + 20, "Year 8", "m", :end, :bold => false)
    y.(98) + 28
  end

  # output cut into ten equal shares
  DRAWINGS["economics/real-gdp-per-capita"] = lambda do |d|
    slot, h = d.w / 10.0, d.s(78, 66)
    d.brace(1, d.w - 1, 30, :up => true, :cls => "p-a")
    d.mid(d.w / 2, 16, ["Real output of the year: 1,000", "Real output: 1,000"], "a-t")
    d.strip(38, h, [[1, "u-o", "100"]] + [[1, "u-a", "100"]] * 9, :size => d.s(16, 11))
    10.times { |i| d.person((i + 0.5) * slot, 38 + h + d.s(50, 40), d.s(40, 30), i.zero? ? "u-o" : "u-m") }
    d.mid(slot / 2, 38 + h + d.s(72, 60), ["100 per person", "100 per person"], "o-t")
    38 + h + d.s(80, 68)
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

  # who receives the income of the economy
  DRAWINGS["economics/corporate-profits"] = lambda do |d|
    base, u, x, wd = d.s(226, 206), d.s(2.05, 1.85), d.s(290, 20), d.s(190, 130)
    d.bar(x, base - 100 * u, wd, 30 * u - 2, "u-o", "30", :size => d.s(20, 17))
    d.bar(x, base - 70 * u, wd, 70 * u, "u-a", "70", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 85 * u + 5, ["Profits of the companies", "Profits"], "o-t")
    d.t(lx, base - 35 * u + 5, ["Wages, rent, interest and taxes", "Wages, rent,|interest, taxes"], "a-t")
    d.t(x - 14, base - 50 * u + 5, "All income: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # two bars from one line
  DRAWINGS["economics/trade-balance"] = lambda do |d|
    u, h = d.w / 100.0, d.s(56, 50)
    d.t(0, 14, ["Sold abroad", "Sold abroad"], "a-t")
    d.bar(0, 24, 90 * u, h, "u-a", "90", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["Bought abroad", "Bought abroad"], "o-t")
    d.bar(0, y, 100 * u, h, "u-o", "100", :size => d.s(18, 15))
    d.rect(90 * u + 1, 24, 10 * u - 2, h, "g", 3)
    d.t(95 * u, 24 + h / 2 + 6, "-10", "t", :mid, :size => d.s(16, 12))
    y + h + 6
  end

  # what is owned above the line, what is owed below it
  DRAWINGS["economics/net-international-investment-position"] = lambda do |d|
    mid, u, x, wd = d.s(112, 102), d.s(0.8, 0.72), d.s(230, 12), d.s(150, 98)
    d.bar(x, mid - 120 * u, wd, 120 * u - 1, "u-a", "120", :size => d.s(20, 17))
    d.bar(x, mid + 1, wd, 150 * u, "u-o", "150", :size => d.s(20, 17))
    x2 = x + wd + d.s(70, 34)
    d.bar(x2, mid + 1, wd, 30 * u, "u-m", "-30", :size => d.s(17, 14))
    lx = x2 + wd + d.s(24, 0)
    if d.big?
      d.t(lx, mid - 60 * u + 5, "Assets in other countries", "a-t")
      d.t(lx, mid + 90 * u, "Owed to other countries", "o-t")
      d.t(lx, mid + 15 * u + 6, "The position: 120 - 150", "t")
    else
      d.t(x2, mid - 60 * u + 5, "Owned abroad", "a-t")
      d.t(x2, mid + 100 * u, "Owed abroad", "o-t")
      d.t(x2 + wd + 8, mid + 15 * u + 5, "Position", "t")
    end
    d.line(x - 20, mid, d.s(lx - 10, d.w), mid, "s-t")
    mid + 150 * u + 8
  end

  # the reserves run down month by month
  DRAWINGS["economics/reserves-import-cover"] = lambda do |d|
    base, u = d.s(214, 194), d.s(0.58, 0.51)
    list = [300, 200, 100, 0, 0, 0, 0, 0, 0, 0, 0, 0].first(d.s(12, 7))
    slot = d.w / list.size.to_f
    list.each_with_index do |v, i|
      x = i * slot + slot * 0.12
      d.rect(x, base - 300 * u, slot * 0.76, 300 * u, "off", 3) if v.zero?
      (v / 100).times { |k| d.bar(x, base - (k + 1) * 100 * u + 1, slot * 0.76, 100 * u - 2, k == v / 100 - 1 ? "u-o" : "u-a", "100") }
      d.t(x + slot * 0.38, base + 20, d.big? ? "Month #{i + 1}" : (i + 1).to_s, i < 3 ? "t" : "m", :mid, :bold => i < 3) if d.big? && i < 9 || !d.big?
    end
    d.t(0, base - 300 * u - 12, ["Reserves at the start: 300", "Reserves: 300"], "a-t")
    d.t(d.w, base - 300 * u - 12, ["Imports of each month: 100", "Imports a month: 100"], "o-t", :end)
    d.t(slot * 3.2, base - 150 * u + 5, ["After three months the reserves are gone", "Gone after three"], "t")
    d.line(0, base, d.w, base, "l")
    base + 28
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

  # what 100 of cash buys as prices rise
  DRAWINGS["economics/purchasing-power"] = lambda do |d|
    left = d.s(60, 30)
    wd = d.w - left - d.s(190, 56)
    x, y = d.axes(left, 20, wd, d.s(184, 164), [0, 25], [60, 130])
    pr = (0..25).map { |i| [x.(i), y.(100 + i)] }
    bu = (0..25).map { |i| [x.(i), y.(10_000.0 / (100 + i))] }
    d.shape(pr + bu.reverse, "f-m")
    d.path(d.poly(pr), "p-o", :width => 4)
    d.path(d.poly(bu), "p-a", :width => 4)
    d.t(left - 8, y.(100) + 5, "100", "t", :end)
    d.t(left + wd + 12, y.(125) + 5, ["Price index: 125", "Prices|125"], "o-t")
    d.t(left + wd + 12, y.(80) + 5, ["Cash of 100 buys 80", "Buys|80"], "a-t")
    d.t(left, y.(60) + 20, "At the start", "m", :start, :bold => false)
    d.t(left + wd, y.(60) + 20, "Now", "m", :end, :bold => false)
    y.(60) + 28
  end

  # the prices of exports and imports from the same start
  DRAWINGS["economics/terms-of-trade"] = lambda do |d|
    wd = d.w - d.s(230, 76)
    x, y = d.axes(0, 16, wd, d.s(180, 160), [0, 6], [92, 112])
    ex, im = [100, 101, 103, 104, 107, 108, 110], [100, 100.6, 99.7, 100.4, 99.8, 100.2, 100]
    a, b = [ex, im].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    d.shape(a + b.reverse, "f-a")
    d.path(d.poly(a), "p-a", :width => 4)
    d.path(d.poly(b), "p-o", :width => 4)
    d.t(4, y.(100) + 26, "Both at 100", "m", :start, :bold => false)
    d.t(wd + 12, y.(110) + 5, ["Export prices: 110", "Exports|110"], "a-t")
    d.t(wd + 12, y.(100) + 5, ["Import prices: 100", "Imports|100"], "o-t")
    d.t(x.(4.7), y.(103.2), ["10% more imports|for each unit sold", ""], "t", :mid) if d.big?
    y.(92) + 8
  end

  # where the income goes
  DRAWINGS["economics/household-savings-rate"] = lambda do |d|
    base, u, x, wd = d.s(226, 206), d.s(2.05, 1.85), d.s(290, 20), d.s(190, 120)
    at = 0
    [[30, "u-a", "Housing"], [25, "f-a f-more", "Food"], [20, "u-a", "Everything else"], [25, "u-o", "Saved"]].each do |v, cls, l|
      d.bar(x, base - (at + v) * u, wd, v * u - 2, cls, v.to_s, :size => d.s(17, 15))
      d.t(x + wd + d.s(24, 14), base - (at + v / 2.0) * u + 5, l, cls == "u-o" ? "o-t" : "a-t")
      at += v
    end
    d.t(x - 14, base - 50 * u + 5, "Income after tax: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # the debt in years of income
  DRAWINGS["economics/household-debt-to-income-ratio"] = lambda do |d|
    u, h = d.w / 200.0, d.s(60, 54)
    d.t(0, 14, ["Income", "Income"], "a-t")
    d.bar(0, 24, 100 * u - 1, h, "u-a", ["This year: 100", "This year: 100"], :size => d.s(16, 13))
    d.bar(100 * u + 1, 24, 100 * u - 1, h, "f-a f-more", ["Next year: 100", "Next year: 100"], :size => d.s(16, 13))
    y = 24 + h + 32
    d.t(0, y - 10, "Debt", "o-t")
    d.bar(0, y, 190 * u, h, "u-o", "190", :size => d.s(18, 15))
    d.line(100 * u, 18, 100 * u, y + h + 8, "s-t dash")
    d.t(100 * u, y + h + 24, "One year", "m", :mid, :bold => false)
    d.t(190 * u, y + h + 24, "1.9 years", "t", :end)
    y + h + 32
  end

  # two rates on top of each other through the years
  DRAWINGS["economics/misery-index"] = lambda do |d|
    wd = d.w - d.s(210, 86)
    x, y = d.axes(0, 14, wd, d.s(196, 174), [0, 8], [0, 14])
    un = [4, 5.5, 8, 7, 6, 5, 4.5, 4.6, 5]
    inf = [2, 1, 0.8, 1.5, 2, 3, 6, 4, 3]
    a = un.each_with_index.map { |v, i| [x.(i), y.(v)] }
    b = un.each_with_index.map { |v, i| [x.(i), y.(v + inf[i])] }
    d.shape(a + [[wd, y.(0)], [0, y.(0)]], "u-a")
    d.shape(b + a.reverse, "u-o")
    d.path(d.poly(b), "p-t", :width => 3)
    d.circle(wd, y.(8), 6, "t")
    d.t(wd + 14, y.(8.6), ["The index: 8", "Index 8"], "t")
    d.t(wd + 14, y.(6.2) + 5, ["Inflation: 3%", "Prices 3%"], "o-t")
    d.t(wd + 14, y.(2.5) + 5, ["Unemployment: 5%", "Jobless 5%"], "a-t")
    d.t(wd, y.(0) + 20, "Now", "m", :end, :bold => false)
    y.(0) + 28
  end

  # the same goods at two prices
  DRAWINGS["economics/retail-sales"] = lambda do |d|
    u, h = d.w / 110.0, d.s(60, 54)
    d.t(0, 14, ["Sales at the prices of a year ago", "At last year's prices"], "a-t")
    d.bar(0, 24, 100 * u, h, "u-a", "100", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["The same goods at the latest prices", "At today's prices"], "o-t")
    d.bar(0, y, 100 * u - 1, h, "u-o", "100", :size => d.s(18, 15))
    d.bar(100 * u + 1, y, 10 * u - 1, h, "o-t")
    d.line(100 * u, 20, 100 * u, y + h + 6, "s-t dash")
    d.t(d.w, 24 + h / 2 + 5, ["+10", "+10"], "o-t", :end)
    y + h + 10
  end

  # the price for each month of delivery
  DRAWINGS["economics/commodity-term-structure"] = lambda do |d|
    v = [80, 78.4, 76.9, 75.5, 74.2, 73, 72]
    base, u = d.s(206, 188), d.s(8, 7.2)
    d.cols(base, u, v.each_with_index.map { |q, i| [q - 60, i.zero? ? "u-a" : i == 6 ? "u-o" : "f-a f-more", i.zero? || i == 6 ? q.to_i.to_s : nil, i.zero? ? "Now" : d.big? ? "#{i * 2} months" : (i * 2).to_s, i.zero? ? "a-t" : i == 6 ? "o-t" : "m"] }, :fill => 0.8)
    d.line(0, base - 20 * u - 1, d.w, base - 20 * u - 1, "s-a dash")
    d.t(d.w, base - 20 * u - 12, ["8 cheaper for delivery in a year", "8 cheaper in a year"], "t", :end)
    d.t(d.w, base + 42, "Months until delivery", "m", :end, :bold => false) unless d.big?
    d.line(0, base, d.w, base, "l")
    base + d.s(30, 50)
  end

  # a conversion scale
  DRAWINGS["economics/commodity-prices"] = lambda do |d|
    u, h = d.w / 50.0, d.s(60, 54)
    d.t(0, 14, ["The barrel in US dollars", "In US dollars"], "o-t")
    d.bar(0, 24, d.w, h, "u-o", "50", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["The same barrel in euros, at 0.9 per dollar", "In euros, at 0.9"], "a-t")
    d.bar(0, y, 45 * u, h, "u-a", "45", :size => d.s(18, 15))
    d.rect(45 * u + 2, y, 5 * u - 2, h, "g", 3)
    y + h + 6
  end

  # four parts that add up to the rate
  DRAWINGS["economics/taylor-rule"] = lambda do |d|
    base, u = d.s(224, 204), d.s(27, 24)
    d.steps(base, u, [[0, 2, "u-a", "2%", ["Neutral rate", "Neutral"], "a-t"], [2, 6, "u-o", "+4%", ["Inflation", "Inflation"], "o-t"], [6, 7, "f-o f-more", "+1%", ["Half of 2 above target", "Above target"], "o-t"], [0, 7, "u-m", "7%", "Policy rate", "t"]])
    base + 30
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

  # what could be made and what is made
  DRAWINGS["economics/capacity-utilization"] = lambda do |d|
    r = d.s(150, 128)
    cx, cy = d.s(400, 170), r + 12
    d.slice(cx, cy, r, -0.25, 0.25, "f-a f-more", :inner => r * 0.62)
    d.slice(cx, cy, r, -0.25, -0.25 + 0.38, "u-o", :inner => r * 0.62)
    d.t(cx, cy - 14, "76%", "t", :mid, :size => d.s(34, 28))
    d.t(cx - r, cy + 22, "0", "m", :start, :bold => false)
    d.t(cx + r, cy + 22, ["Full capacity: 100", "Full: 100"], "a-t", d.s(:mid, :end))
    d.t(d.s(cx - r - 20, cx), d.s(cy - r * 0.6, cy + 22), ["Made: 76", "Made: 76"], "o-t", d.s(:end, :mid))
    d.t(cx + r + 20, cy - r * 0.35, "Not used: 24", "a-t") if d.big?
    cy + 30
  end

  # the parts of the money
  DRAWINGS["economics/money-supply"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, "M1: 100")
    d.strip(38, d.s(78, 66), [[30, "u-a", "30", ["Cash: notes and coins", "Cash"], "a-t"], [70, "u-o", "70", ["Demand deposits: money on bank accounts", "Money on accounts"], "o-t"]], :size => d.s(22, 18))
    38 + d.s(78, 66) + 30
  end

  # two lines from 100
  DRAWINGS["economics/excess-money-growth"] = lambda do |d|
    wd = d.w - d.s(200, 76)
    x, y = d.axes(0, 14, wd, d.s(190, 168), [0, 4], [98, 109])
    a, b = [[100, 102.2, 104, 106.3, 108], [100, 101, 102.6, 103.7, 105]].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    d.shape(a + b.reverse, "f-o")
    d.path(d.poly(a), "p-a", :width => 4)
    d.path(d.poly(b), "p-m", :width => 4)
    d.t(4, y.(100) + 24, "Both at 100", "m", :start, :bold => false)
    d.t(wd + 12, y.(108) + 5, ["Money: 108", "Money|108"], "a-t")
    d.t(wd + 12, y.(105) + d.s(5, 5), ["Nominal GDP: 105", "GDP|105"], "m")
    d.t(d.s(wd + 12, x.(2.6)), d.s(y.(106.5) + 5, y.(107.4)), ["3 points faster", "3 points faster"], "o-t", d.s(:start, :end))
    d.t(wd, y.(98) + 20, "One year later", "m", :end, :bold => false)
    y.(98) + 28
  end
end
