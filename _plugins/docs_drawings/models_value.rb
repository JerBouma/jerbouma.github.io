# frozen_string_literal: true

# The drawings on the pages about what a company is worth, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # revenue that narrows down on its way to the shareholders
  DRAWINGS["models/extended-dupont-analysis"] = lambda do |d|
    v, u, mid = [100, 30, 24, 18], d.s(1.5, 1.3), d.s(110, 102)
    x = d.s([90, 330, 570, 800], [4, 98, 190, 276])
    3.times do |i|
      a, b, m = x[i], x[i + 1], (x[i] + x[i + 1]) / 2
      ya, yb = v[i] * u / 2, v[i + 1] * u / 2
      d.path("M#{a} #{mid - ya}C#{m} #{mid - ya} #{m} #{mid - yb} #{b} #{mid - yb}V#{mid + yb}C#{m} #{mid + yb} #{m} #{mid + ya} #{a} #{mid + ya}Z", i == 2 ? "u-o" : i.zero? ? "f-a f-more" : "u-a")
    end
    ["Revenue|100", "Operating|income 30", "Before|tax 24", "Net|income 18"].each_with_index { |l, i| d.line(x[i], mid - v[i] * u / 2 - 6, x[i], mid + v[i] * u / 2 + 6, "s-t"); d.t(x[i] + (i.zero? ? d.s(8, 6) : 0), i.zero? ? mid - 2 : mid - v[i] * u / 2 - d.s(30, 30), l, "t", i.zero? ? :start : i == 3 ? d.s(:mid, :mid) : :mid) }
    [["Costs: keeps 30%", "Costs:|keeps 30%"], ["Interest: keeps 80%", "Interest:|keeps 80%"], ["Tax: keeps 75%", "Tax:|keeps 75%"]].each_with_index { |l, i| d.t((x[i] + x[i + 1]) / 2 + (i.zero? ? d.s(20, 20) : 0), mid + d.s(62, 56) + (i.zero? ? d.s(14, 14) : 0), l, "o-t", :mid) }
    mid + d.s(90, 96)
  end

  # a price put together and taken apart
  DRAWINGS["models/enterprise-value-breakdown"] = lambda do |d|
    base, u = d.s(222, 202), d.s(0.9, 0.8)
    d.steps(base, u, [[0, 50, "u-a", "50", ["Shares", "Shares"], "a-t"], [50, 220, "u-o", "+170", ["Debt", "Debt"], "o-t"], [220, 200, "f-m f-more", "-20", ["Cash", "Cash"], "m"], [0, 200, "u-m", "200", ["Enterprise value", "EV"], "t"]])
    base + 30
  end

  # what the capital earns above what it costs
  DRAWINGS["models/economic-value-added-eva"] = lambda do |d|
    x, wd, base, u = d.s(150, 34), d.s(480, 190), d.s(216, 196), d.s(17, 15.5)
    d.bar(x, base - 8 * u, wd, 8 * u, "u-o", ["Cost of the capital: 8", "Cost: 8"], :size => d.s(17, 14))
    d.bar(x, base - 11 * u, wd, 3 * u - 2, "u-a", ["Economic value added: 3", "Value added: 3"], :size => d.s(17, 13))
    d.t(x - 10, base - 11 * u + 5, "11%", "a-t", :end)
    d.t(x - 10, base - 8 * u + 5, "8%", "o-t", :end)
    d.t(x - 10, base + 4, "0%", "m", :end, :bold => false)
    d.t(x + wd + 16, base - 9.5 * u + 5, ["What it earns on the capital", "Earned"], "a-t")
    d.t(x + wd + 16, base - 4 * u + 5, ["What the capital costs", "Required"], "o-t")
    d.brace(x, x + wd, base + 6)
    d.t(x + wd / 2, base + 32, ["Invested capital: 100", "Capital: 100"], "t", :mid)
    base + 40
  end

  # cash flows that grow, and what they are worth today
  DRAWINGS["models/intrinsic-valuation"] = lambda do |d|
    base, u, n = d.s(206, 186), d.s(10.5, 9.4), d.s(10, 7)
    slot = d.w / n.to_f
    n.times do |i|
      cf = 10 * 1.05**i
      pv = cf / 1.1**(i + 1)
      d.rect(i * slot + 3, base - cf * u, slot - 6, cf * u, "g", 3)
      d.bar(i * slot + 3, base - pv * u, slot - 6, pv * u, "u-a", pv.round(1).to_s, :size => d.s(14, 11))
      d.t(i * slot + slot / 2, base - cf * u - 8, cf.round(1).to_s.sub(".0", ""), "m", :mid, :bold => false)
      d.t(i * slot + slot / 2, base + 20, d.big? ? "Year #{i + 1}" : (i + 1).to_s, "m", :mid, :bold => false)
    end
    d.line(0, base, d.w, base, "l")
    d.t(0, base + 44, ["Dashed: the cash flow. Filled: what it is worth today", "Dashed: cash flow. Filled: worth today"], "t")
    base + 52
  end

  # what is paid out and what it is worth now, drifting apart
  DRAWINGS["models/free-cash-flow-to-equity-valuation"] = lambda do |d|
    top, h, w = 30, d.s(180, 158), d.w - d.s(240, 8)
    n = 20
    cash = ->(t) { 8 * 1.05**t }
    now = ->(t) { cash.(t) / 1.1**(t + 1) }
    x = ->(t) { t * w / n.to_f }
    y = ->(v) { top + h - v * h / 21.5 }
    a, b = (0..n).map { |t| [x.(t), y.(cash.(t))] }, (0..n).map { |t| [x.(t), y.(now.(t))] }
    d.shape(b + [[w, y.(0)], [0, y.(0)]], "u-a")
    d.shape(a + b.reverse, "f-o")
    d.path(d.poly(a), "p-o p-dash", :width => 2.5)
    d.path(d.poly(b), "p-a", :width => 3)
    d.t(6, y.(8) - d.s(10, 24), ["Year 1: 8", "Year 1: 8"], "o-t")
    d.t(x.(9.5), y.(1.7), ["Added up: the value of the shares", "Added up: the value"], "t", :mid)
    d.big? ? d.t(w + 12, y.(20) + 5, "Cash to the shareholders,|5% more every year", "o-t") : d.t(d.w, 16, "Cash to shareholders, +5% a year", "o-t", :end)
    d.big? ? d.t(w + 12, y.(3), "The same cash today,|at a return of 10%", "a-t") : d.t(x.(13.5), y.(7.4), "Worth today", "a-t", :mid)
    d.line(0, y.(0), w, y.(0), "l")
    d.t(w, y.(0) + 20, "Year 20, and so on", "m", :end, :bold => false)
    y.(0) + 28
  end

  # two ways to pay the shareholders
  DRAWINGS["models/total-payout-model"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Paid to the shareholders: 6 per share", "Paid out: 6 per share"])
    d.strip(38, d.s(78, 66), [[4, "u-a", "4", ["Dividends", "Dividends"], "a-t"], [2, "u-o", "2", ["Shares bought back", "Buybacks"], "o-t"]], :size => d.s(22, 18))
    38 + d.s(78, 66) + 30
  end

  # the part of the earnings that is kept, and what becomes of it
  DRAWINGS["models/walter-model"] = lambda do |d|
    base, u, wd = d.s(218, 198), d.s(14, 12.4), d.s(170, 76)
    d.bar(0, base - 10 * u, wd, 4 * u - 2, "u-o", ["Paid out: 4", "Paid: 4"], :size => d.s(16, 13))
    d.bar(0, base - 6 * u, wd, 6 * u, "u-a", ["Kept: 6", "Kept: 6"], :size => d.s(16, 13))
    d.t(wd / 2, base + 22, ["Earnings: 10", "Earnings"], "t", :mid)
    x = wd + d.s(40, 14)
    d.cols(base, u, (1..5).map { |i| v = 6 * 1.2**i; [v, "f-a f-more", v.round(1).to_s, d.big? ? "Year #{i}" : i.to_s, "m"] }, :x => x, :wide => d.w - x, :size => d.s(16, 12))
    d.t(d.w * d.s(0.62, 0.36), d.s(20, 14), ["The 6 that is kept grows by 20% a year", "The 6 grows by 20% a year"], "a-t", d.s(:end, :start))
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # the price without growth and what is paid on top
  DRAWINGS["models/present-value-of-growth-opportunities-pvgo"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(2, 1.8), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 62.5 * u, wd, 62.5 * u, "u-a", "62.5", :size => d.s(20, 17))
    d.bar(x, base - 100 * u, wd, 37.5 * u - 2, "u-o", "37.5", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 81 * u + 5, ["Paid for growth", "Growth"], "o-t")
    d.t(lx, base - 31 * u + 5, ["The earnings of 5 at 8%, without growth", "Without growth"], "a-t")
    d.t(x - 14, base - 50 * u + 5, "Price of the share: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # a year of the equity
  DRAWINGS["models/sustainable-growth-rate-sgr"] = lambda do |d|
    base, u, off = d.s(220, 200), d.s(4.4, 3.9), 80
    d.steps(base, u, [[0, 100 - off, "u-m", "100", ["Equity", "Equity"], "m"], [100 - off, 120 - off, "u-a", "+20", ["Earned", "Earned"], "a-t"], [120 - off, 112 - off, "u-o", "-8", ["Dividends", "Dividends"], "o-t"], [0, 112 - off, "u-a", "112", ["A year later", "Next year"], "a-t"]])
    slot = d.w / 4.0
    [0, 3].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 9}l#{slot * 0.74 + 6} -8", "inner", :width => 4) }
    d.line(slot * 0.13, base - 20 * u, d.w - slot * 0.13, base - 20 * u, "s-t dash")
    base + 30
  end

  # the assets at the end of the year, with the part that growth added
  DRAWINGS["models/internal-growth-rate-igr"] = lambda do |d|
    per, z = d.s(20, 10), d.s(36, 25)
    b = d.cells(d.s(20, 0), 4, z, per, [[95, "u-a"], [5, "u-o"]])
    lx = d.s(20, 0) + per * z + d.s(20, 8)
    d.t(lx, 4 + z * d.s(1.6, 4), ["Assets it had: 95", "Had|95"], "a-t")
    d.t(lx, 4 + z * d.s(4.6, 9.2), ["Added from earnings: 5", "Added|5"], "o-t")
    b + 4
  end

  # a rectangle turned into a square of the same size
  DRAWINGS["models/graham-number"] = lambda do |d|
    u, y = d.s(4, 1.95), d.s(218, 164)
    x = d.s(90, 0)
    d.rect(x, y - 25 * u, 90 * u, 25 * u, "u-a", 2)
    d.t(x + 45 * u, y - 12.5 * u + 6, ["90 x 25 = 2,250", "2,250"], "t", :mid, :size => d.s(20, 15))
    d.t(x + 45 * u, y + 22, ["22.5 times the earnings of 4: 90", "22.5 x earnings: 90"], "a-t", :mid)
    d.t(x, y - 25 * u - 12, ["Book value: 25", "Book value: 25"], "a-t")
    s = 47.43 * u
    x2 = d.s(620, 226)
    d.rect(x2, y - s, s, s, "u-o", 2)
    d.t(x2 + s / 2, y - s / 2 + 6, "2,250", "t", :mid, :size => d.s(20, 15))
    d.t(x2 + s / 2, y + 22, ["Graham number: 47.4", "Graham: 47.4"], "o-t", :mid)
    d.arrow(x + 90 * u + d.s(16, 6), y - 12.5 * u, x2 - d.s(16, 6), y - 12.5 * u, "m")
    d.t(d.s(0, 0), y + d.s(46, 46), ["The same area as a square: its side is the price", "Same area, as a square"], "m", :start, :bold => false)
    y + 54
  end

  # money in and money out
  DRAWINGS["models/free-cash-flow-to-firm-fcff"] = lambda do |d|
    base, u = d.s(220, 200), d.s(2, 1.8)
    d.steps(base, u, [[0, 80, "u-a", "80", ["NOPAT", "NOPAT"], "a-t"], [80, 100, "f-a f-more", "+20", ["Depreciation", "Depr."], "a-t"], [100, 40, "u-o", "-60", ["Investment", "Invest"], "o-t"], [40, 30, "u-o", "-10", ["Working capital", "Working"], "o-t"], [0, 30, "u-m", "30", ["Free cash flow", "Free"], "t"]], :size => d.s(17, 13))
    base + 30
  end

  # sources of cash above what they are used for
  DRAWINGS["models/free-cash-flow-to-equity-fcfe"] = lambda do |d|
    u, h = d.w / 80.0, d.s(56, 50)
    d.t(0, 14, "Cash that comes in: 80", "a-t")
    d.strip(24, h, [[50, "u-a", ["Net income: 50", "Income: 50"]], [20, "f-a f-more", ["Depreciation: 20", "20"]], [10, "u-a", ["Loans: 10", "10"]]], :size => d.s(15, 13))
    y = 24 + h + 34
    d.t(0, y - 10, "What happens with it", "o-t")
    d.strip(y, h, [[60, "u-o", ["Capital expenditure: 60", "Capex: 60"]], [20, "u-m", "20"]], :size => d.s(15, 13))
    d.mid(70 * u, y + h + 22, ["For the shareholders", "Shareholders"], "t")
    y + h + 30
  end

  # dividends in two phases
  DRAWINGS["models/two-stage-dividend-discount-model"] = lambda do |d|
    v = [2, 2.2, 2.42, 2.66, 2.74, 2.82, 2.91, 3.0]
    base, u, slot = d.s(210, 190), d.s(56, 50), d.w / 8.0
    d.cols(base, u, v.each_with_index.map { |q, i| [q, i.between?(1, 3) ? "u-o" : i.zero? ? "u-m" : "u-a", i < 4 ? format("%.2f", q) : nil, i.zero? ? "Now" : d.big? ? "Year #{i}" : i.to_s, "m"] }, :size => d.s(15, 11))
    d.brace(slot, 4 * slot - 3, 30, :up => true, :cls => "p-o")
    d.brace(4 * slot + 3, d.w, 30, :up => true, :cls => "p-a")
    d.t(2.5 * slot, 16, ["High growth: 10% a year", "10% a year"], "o-t", :mid)
    d.t(6 * slot, 16, ["Slower growth, for good", "Slower, for good"], "a-t", :mid)
    d.line(0, base, d.w, base, "l")
    base + 28
  end

  # the first eight are for the shareholders' required return
  DRAWINGS["models/residual-income"] = lambda do |d|
    h, y, slot = d.s(74, 64), 38, d.w / 10.0
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Net income: 10", "Net income: 10"])
    d.strip(y, h, [[1, "u-o", "1"]] * 8 + [[1, "u-a", "1"]] * 2, :size => d.s(17, 14))
    d.mid(4 * slot, y + h + 21, ["Required by the shareholders: 8", "Required: 8"], "o-t")
    d.mid(9 * slot, y + h + 21, ["Residual: 2", "Left: 2"], "a-t")
    y + h + 30
  end

  # what went in and what it is worth
  DRAWINGS["models/market-value-added-mva"] = lambda do |d|
    base, u, wd = d.s(218, 198), d.s(1.3, 1.17), d.s(190, 104)
    x1, x2 = d.s(190, 20), d.s(470, 150)
    d.bar(x1, base - 100 * u, wd, 100 * u, "u-m", "100", :size => d.s(20, 17))
    d.bar(x2, base - 100 * u, wd, 100 * u, "u-m", "100", :size => d.s(20, 17))
    d.bar(x2, base - 150 * u, wd, 50 * u - 2, "u-a", "50", :size => d.s(20, 17))
    d.line(x1, base - 100 * u - 1, x2, base - 100 * u - 1, "s-m dash")
    d.t(x2 + wd + d.s(20, 10), base - 125 * u + 5, ["Added by the market", "Added"], "a-t")
    d.t(x1 + wd / 2, base + 22, ["Invested capital", "Invested"], "m", :mid)
    d.t(x2 + wd / 2, base + 22, ["Market value: 150", "Worth: 150"], "t", :mid)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # the market value against the cost of the assets, twice
  DRAWINGS["models/tobin-s-q-ratio"] = lambda do |d|
    u, h = d.w / 250.0, d.s(56, 50)
    d.t(0, 14, ["What the market pays: 250", "Market value: 250"], "a-t")
    d.strip(24, h, [[150, "u-a", ["Shares: 150", "Shares: 150"]], [100, "u-o", ["Liabilities: 100", "Debts: 100"]]], :size => d.s(17, 14))
    y = 24 + h + 34
    d.t(0, y - 10, ["What the assets cost to replace: 125", "Replacement cost: 125"], "m")
    d.bar(1, y, 125 * u - 2, h, "u-m", "125", :size => d.s(17, 14))
    d.rect(125 * u + 1, y, 125 * u - 2, h, "g", 3)
    d.t(187.5 * u, y + h / 2 + 6, ["and once more", "once more"], "m", :mid)
    d.line(125 * u, 18, 125 * u, y + h + 8, "s-t dash")
    y + h + 12
  end

  # reading the growth off the price
  DRAWINGS["models/reverse-discounted-cash-flow"] = lambda do |d|
    left, top, h = d.s(150, 40), 22, d.s(190, 168)
    w = d.w - left - d.s(130, 6)
    val = ->(g) { a = 8.0; s = 0; (1..5).each { |t| s += a * (1 + g)**t / 1.1**t }; s + a * (1 + g)**5 * 1.02 / 0.08 / 1.1**5 }
    x = ->(g) { left + (g + 0.05) / 0.15 * w }
    y = ->(v) { top + h - (v - 66) * h / 84.0 }
    pts = (0..30).map { |i| g = -0.05 + i * 0.005; [x.(g), y.(val.(g))] }
    d.path(d.poly(pts), "p-a", :width => 4)
    d.arrow(left, y.(100), x.(0.0146) - 12, y.(100), "o")
    d.arrow(x.(0.0146), y.(100) + 10, x.(0.0146), top + h - 4, "o")
    d.circle(x.(0.0146), y.(100), 8, "o-t")
    d.t(left - 10, y.(100) + 5, ["The price: 100", "100"], "o-t", :end)
    d.t(x.(0.0146) + 12, top + h - 14, ["The growth it assumes: 1.5% a year", "Growth: 1.5%"], "o-t")
    d.t(x.(0.085), y.(val.(0.085)) - d.s(20, 34), ["Value at each|growth rate", "Value at|each rate"], "a-t", :end)
    [-0.05, 0, 0.05, 0.1].each { |g| d.t(x.(g), top + h + 20, "#{(g * 100).round}%", "m", g == 0.1 ? :end : :mid, :bold => false) }
    d.line(left, top + h, left + w, top + h, "l")
    d.line(left, top, left, top + h, "l")
    d.t(d.w, top + h + 40, ["Growth of the cash flow", "Growth of the cash flow"], "m", :end, :bold => false)
    top + h + 48
  end

  # the same earnings every year, worth less the longer they take
  DRAWINGS["models/earnings-power-value"] = lambda do |d|
    base, u, n = d.s(196, 176), d.s(14, 12.5), 20
    slot = d.w / n.to_f
    n.times { |i| v = 10 / 1.1**(i + 1); d.rect(i * slot + 1.5, base - 10 * u, slot - 3, 10 * u, "g", 2); d.rect(i * slot + 1.5, base - v * u, slot - 3, v * u, "u-a", 2) }
    d.t(0, base - 10 * u - 14, ["Earnings of 10 every year", "10 every year"], "m")
    d.t(d.w, base - 10 * u - 14, ["Filled: worth today. All years together: 100", "Worth today: 100 in all"], "a-t", :end)
    d.t(0, base + 20, "Year 1", "m", :start, :bold => false)
    d.t(d.w, base + 20, ["Year 20, and so on", "Year 20, etc."], "m", :end, :bold => false)
    d.line(0, base, d.w, base, "l")
    base + 28
  end

  # a hundred simulated values, piled up, and the share price
  DRAWINGS["models/monte-carlo-intrinsic-valuation"] = lambda do |d|
    q = [[0.0, 45], [0.05, 60], [0.25, 80], [0.5, 95], [0.75, 110], [0.95, 140], [1.0, 158]]
    vals = (0...100).map { |i| p = (i + 0.5) / 100; a, b = q.each_cons(2).find { |m, n| p >= m[0] && p <= n[0] }; a[1] + (b[1] - a[1]) * (p - a[0]) / (b[0] - a[0]) }
    lo, hi, bins = 42.0, 162.0, 20
    w = d.w - d.s(120, 0)
    r = d.s(9.4, 7.6)
    base = d.s(236, 226)
    x = ->(v) { (v - lo) / (hi - lo) * w }
    count = Hash.new(0)
    vals.each { |v| b = ((v - lo) / (hi - lo) * bins).floor; c = lo + (b + 0.5) * (hi - lo) / bins; d.circle(x.(c), base - 4 - r - count[b] * 2 * r * d.s(0.98, 1.0), r - 0.8, c > 120 ? "u-o" : "u-a"); count[b] += 1 }
    d.line(x.(120), 40, x.(120), base, "s-t dash")
    d.t(x.(120) + 8, d.s(52, 52), ["Share price: 120", "Price: 120"], "t")
    d.t(x.(120) + 8, d.s(72, 70), ["fewer than 20 of 100|simulations are higher", "few are higher"], "o-t")
    d.t(0, 18, ["100 simulated values per share", "100 simulated values"], "a-t")
    [[60, "60"], [95, ["Middle: 95", "95"]], [140, "140"]].each { |v, l| d.line(x.(v), base, x.(v), base + 7, "s-m"); d.t(x.(v), base + 24, l, "m", :mid) }
    d.line(0, base, w, base, "l")
    base + 32
  end

  # growth that falls to its stable rate
  DRAWINGS["models/h-model"] = lambda do |d|
    base, u, w = d.s(236, 214), d.s(18, 16), d.w - d.s(210, 0)
    x = ->(t) { d.s(60, 34) + t * (w - d.s(60, 34)) / 11.0 }
    y = ->(g) { base - g * u }
    d.shape([[x.(0), y.(5)], [x.(8), y.(5)], [x.(0), y.(10)]], "u-o")
    d.rect(x.(0), y.(5), x.(11) - x.(0), 5 * u, "u-a", 0)
    d.path("M#{x.(0)} #{y.(10)}L#{x.(8)} #{y.(5)}H#{x.(11)}", "p-t", :width => 5)
    [5, 10].each { |g| d.t(x.(0) - 8, y.(g) + 5, "#{g}%", "m", :end, :bold => false) }
    d.t(x.(0) + 12, y.(5.4) - 2, ["Extra value while growth fades: 8", "Extra: 8"], "t")
    d.t(x.(0) + 12, y.(2.2), ["Value at 5% growth for good: 42", "At 5% for good: 42"], "t")
    d.t(x.(0) + d.s(14, 60), y.(10) - d.s(8, 14), ["", ""], "t")
    d.t(d.s(x.(3.4), d.w), d.s(y.(9), y.(9.6)), ["Growth starts at 10% and falls over eight years", "Growth: from 10%"], "o-t", d.s(:start, :end))
    d.t(x.(11), y.(5) - 12, ["and stays at 5%", "to 5%"], "a-t", :end)
    d.t(x.(8), base + 20, "Year 8", "m", :mid, :bold => false)
    d.t(x.(0), base + 20, "Now", "m", :start, :bold => false)
    base + 28
  end

  # the price in years of earnings
  DRAWINGS["models/justified-multiples"] = lambda do |d|
    h, y, slot = d.s(74, 64), 38, d.w / 13.0
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["What the share is worth: 13", "Worth: 13"])
    d.strip(y, h, [[1, "u-o", "1"]] + [[1, "u-a", "1"]] * 12, :size => d.s(17, 13))
    d.mid(slot / 2, y + h + 21, ["Earnings", "Earnings"], "o-t")
    d.t(d.w, y + h + 21, ["13 times the earnings", "13 times the earnings"], "a-t", :end)
    y + h + 30
  end

  # a year of holding the share
  DRAWINGS["models/return-decomposition"] = lambda do |d|
    base, u, off = d.s(220, 200), d.s(4, 3.6), 80
    d.steps(base, u, [[0, 100 - off, "u-m", "100", ["Price", "Price"], "m"], [100 - off, 120 - off, "u-a", "+20", ["Earnings growth", "Growth"], "a-t"], [120 - off, 125 - off, "u-o", "+5", ["Dividend", "Dividend"], "o-t"], [0, 125 - off, "u-m", "125", ["After a year", "A year on"], "t"]])
    slot = d.w / 4.0
    [0, 3].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 9}l#{slot * 0.74 + 6} -8", "inner", :width => 4) }
    base + 30
  end

  # a cable that hangs between no debt and too much debt
  DRAWINGS["models/optimal-capital-structure"] = lambda do |d|
    left, top, h = d.s(120, 36), 24, d.s(190, 170)
    w = d.w - left - d.s(220, 6)
    x = ->(p) { left + p / 90.0 * w }
    y = ->(v) { top + h - (v - 7.2) * h / 4.4 }
    f = ->(p) { 7.9 + ((p - 30)**2) * (p < 30 ? 0.00122 : 0.00092) }
    pts = (0..45).map { |i| [x.(i * 2), y.(f.(i * 2))] }
    d.shape(pts.select { |a, _| a <= x.(30) } + [[x.(30), y.(7.2)], [left, y.(7.2)]], "f-a")
    d.shape(pts.select { |a, _| a >= x.(30) } + [[left + w, y.(7.2)], [x.(30), y.(7.2)]], "f-o")
    d.path(d.poly(pts), "p-t", :width => 4)
    d.line(x.(30), y.(7.9), x.(30), y.(7.2), "s-t dash")
    d.circle(x.(30), y.(7.9), 9, "t")
    d.t(x.(30), y.(7.9) - 20, ["30% debt: 7.9%", "7.9%"], "t", :mid)
    d.t(x.(14), y.(7.42), ["Debt is cheaper", "Cheaper"], "a-t", :mid)
    d.t(x.(60), y.(7.42), ["Debt gets risky", "Riskier"], "o-t", :mid)
    d.t(left - 10, y.(9) + 5, ["Cost of|capital", "9%"], "m", :end, :bold => false)
    [0, 30, 60, 90].each { |p| d.t(x.(p), top + h + 20, "#{p}%", "m", p == 90 ? :end : :mid, :bold => false) }
    d.t(d.s(left + w + 14, d.w), top + h + d.s(20, 40), ["Debt in the financing", "Debt in the financing"], "m", d.s(:start, :end), :bold => false)
    d.line(left, top + h, left + w, top + h, "l")
    top + h + d.s(28, 48)
  end

  # a square of 4% inside a square of 100%
  DRAWINGS["models/implied-cost-of-capital"] = lambda do |d|
    s = d.s(230, 200)
    x, y = d.s(280, 30), 14
    q = s / 5
    d.rect(x, y, s, s, "f-m", 0)
    (1..4).each { |i| d.line(x + i * q, y, x + i * q, y + s, "s-m thin"); d.line(x, y + i * q, x + s, y + i * q, "s-m thin") }
    d.rect(x, y + s - q, q, q, "u-o", 0)
    d.t(x + q / 2, y + s - q / 2 + 5, "4%", "t", :mid, :size => d.s(17, 15))
    d.path("M#{x} #{y + s + 8}v7h#{q}v-7", "p-a", :width => 3)
    d.path("M#{x - 8} #{y + s}h-7v#{-q}h7", "p-a", :width => 3)
    d.t(x + q + d.s(10, 8), y + s + 18, ["Its side is 20%: the return", "Its side: 20%"], "a-t")
    d.t(x + s + d.s(30, 12), y + s - q / 2 + 5, ["The extra earnings of 1 on a price of 25: 4%", "1 on 25:|4%"], "o-t")
    d.t(x + s + d.s(30, 12), y + d.s(24, 20), ["The full square: 100% by 100%", "100% by|100%"], "m", :start, :bold => false)
    y + s + 26
  end

  # a return that fades to its target
  DRAWINGS["models/gebhardt-lee-swaminathan-model"] = lambda do |d|
    left = d.s(60, 34)
    wd = d.w - left - d.s(170, 60)
    x, y = d.axes(left, 20, wd, d.s(184, 164), [1, 12], [5, 18])
    a = [[1, 17], [2, 15.5], [3, 14]].map { |i, v| [x.(i), y.(v)] }
    b = [[3, 14], [12, 8]].map { |i, v| [x.(i), y.(v)] }
    d.shape(a + b + [[x.(12), y.(5)], [x.(1), y.(5)]], "f-a")
    d.line(left, y.(8), x.(12), y.(8), "s-o dash")
    d.path(d.poly(a), "p-a", :width => 5)
    d.path(d.poly(b), "p-a p-dash", :width => 3)
    [[1, 17], [3, 14]].each { |i, v| d.circle(x.(i), y.(v), 6, "a-t"); d.t(x.(i) + 10, y.(v) - 8, "#{v}%", "a-t") }
    d.circle(x.(12), y.(8), 7, "o-t")
    d.t(x.(12) + 12, y.(8) + 5, ["Target: 8%", "8%"], "o-t")
    d.t(x.(7.4), y.(11.6) - 14, ["Fades in a straight line", "Fades to the target"], "m", :start, :bold => false)
    [1, 3, 12].each { |i| d.t(x.(i), y.(5) + 20, d.big? || i == 1 ? "Year #{i}" : i.to_s, "m", :mid, :bold => false) }
    y.(5) + 28
  end

  # the book value with a layer for each year next to it
  DRAWINGS["models/claus-thomas-model"] = lambda do |d|
    base, u, wd = d.s(216, 196), d.s(50, 45), d.s(180, 82)
    d.bar(0, base - 3.4 * u, wd, 3.4 * u, "u-m", ["Book value", "Book value"], :size => d.s(16, 12))
    d.path("M-3 #{base - 14}l#{wd + 6} -8", "inner", :width => 4)
    d.t(wd / 2, base + 22, "Now", "m", :mid)
    x = wd + d.s(40, 12)
    d.cols(base, u, (1..5).map { |i| v = 1.8 + 0.2 * i; [v, "u-a", format("%.1f", v), d.big? ? "Year #{i}" : i.to_s, "m"] }, :x => x, :wide => d.w - x, :size => d.s(17, 13))
    d.t(d.w, base - 2.8 * u - 14, ["Earned above the required return", "Above the required return"], "a-t", :end)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # the return of the operations, lifted by borrowing
  DRAWINGS["models/nissim-penman-decomposition"] = lambda do |d|
    base, u = d.s(220, 200), d.s(5, 4.5)
    d.steps(base, u, [[0, 30, "u-a", "30%", ["Operations", "Operations"], "a-t"], [30, 40, "u-o", "+10%", ["Borrowing: 0.4 x 25%", "0.4 x 25%"], "o-t"], [0, 40, "u-m", "40%", ["Return on common equity", "On equity"], "t"]], :size => d.s(20, 16))
    base + 30
  end

  # four of the fifty come back each year
  DRAWINGS["models/gordon-growth-implied-cost-of-capital"] = lambda do |d|
    per, z = d.s(10, 10), d.s(42, 27)
    x = d.s(150, 0)
    b = d.cells(x, 4, z, per, [[4, "u-o"], [46, "u-a"]], :gap => 4)
    lx = x + per * z + d.s(28, 8)
    d.t(lx, 4 + z * d.s(0.6, 0.7), ["Earnings of a year: 4", "4 a|year"], "o-t")
    d.t(lx, 4 + z * d.s(3, 3.2), ["Price of the share: 50", "Price|50"], "a-t")
    b + 4
  end

  # five estimates and their average
  DRAWINGS["models/average-implied-cost-of-capital"] = lambda do |d|
    v = [6, 7, 8, 6, 5]
    base, u, wd = d.s(206, 188), d.s(22, 19.5), d.w - d.s(160, 0)
    d.cols(base, u, v.each_with_index.map { |q, i| [q, "u-a", "#{q}%", d.big? ? "Model #{i + 1}" : (i + 1).to_s, "m"] }, :wide => wd)
    d.line(0, base - 6.4 * u, wd, base - 6.4 * u, "s-o dash")
    d.t(d.s(wd + 12, 0), d.s(base - 6.4 * u + 5, 16), ["Average: 6.4%", "Average: 6.4%"], "o-t")
    d.line(0, base, wd, base, "l")
    base + 28
  end

  # the price stays under the value
  DRAWINGS["models/frankel-lee-value"] = lambda do |d|
    u, h = d.w / 120.0, d.s(58, 52)
    d.t(0, 14, ["What the forecasts make it worth", "Worth by the forecasts"], "a-t")
    d.bar(0, 24, d.w, h, "u-a", "120", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["What the share costs", "Price of the share"], "o-t")
    d.bar(0, y, 100 * u, h, "u-o", "100", :size => d.s(18, 15))
    d.rect(100 * u + 2, y, 20 * u - 2, h, "g", 3)
    d.t(110 * u, y + h / 2 + 5, "20", "t", :mid, :size => d.s(16, 13))
    y + h + 6
  end

  # the point where the present values balance
  DRAWINGS["models/equity-duration"] = lambda do |d|
    v = (1..5).map { |i| 20 / 1.1**i }
    base, u, slot = d.s(196, 178), d.s(8.8, 7.8), d.w / 5.0
    d.cols(base, u, v.map { |q| [q, "u-a", q.round(1).to_s] }, :fill => 0.7)
    d.rect(0, base, d.w, 5, "t", 2)
    px = (2.81 - 0.5) * slot
    d.shape([[px, base + 6], [px - 13, base + 28], [px + 13, base + 28]], "o-t")
    d.t(px + 22, base + 26, ["The weights balance at 2.8 years", "Balance: 2.8 years"], "o-t")
    d.t(0, d.s(16, 14), ["Present value of the 20 that is received each year", "Present value of each year"], "a-t")
    [1, 5].each { |i| d.t((i - 0.5) * slot, base + d.s(24, 50), "Year #{i}", "m", :mid, :bold => false) }

    base + d.s(36, 58)
  end

  # this year and what is expected
  DRAWINGS["models/analyst-growth-forecast"] = lambda do |d|
    base, u, wd = d.s(218, 198), d.s(160, 143), d.s(190, 104)
    x1, x2 = d.s(190, 20), d.s(470, 150)
    d.bar(x1, base - u, wd, u, "u-a", "1.00", :size => d.s(20, 17))
    d.rect(x2, base - 1.2 * u, wd, 1.2 * u, "g", 3)
    d.bar(x2, base - u, wd, u, "f-a f-more", "1.20", :size => d.s(20, 17))
    d.bar(x2, base - 1.2 * u, wd, 0.2 * u - 2, "u-o", "+0.20", :size => d.s(16, 14))
    d.line(x1, base - u - 1, x2, base - u - 1, "s-m dash")
    d.t(x2 + wd + d.s(20, 10), base - 1.1 * u + 5, ["20% more", "+20%"], "o-t")
    d.t(x1 + wd / 2, base + 22, ["Earnings per share now", "This year"], "a-t", :mid)
    d.t(x2 + wd / 2, base + 22, ["Expected next year", "Next year"], "m", :mid)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # estimates spread around their average
  DRAWINGS["models/analyst-forecast-dispersion"] = lambda do |d|
    y, l, wd = d.s(104, 96), d.s(120, 26), d.w - d.s(240, 52)
    x = ->(v) { l + (v - 0.88) / 0.24 * wd }
    d.rect(x.(0.9), y - 26, x.(1.1) - x.(0.9), 52, "f-a", 3)
    d.line(x.(0.88), y, x.(1.12), y, "s-m")
    d.line(x.(1.0), y - 40, x.(1.0), y + 34, "s-o dash")
    [0.9, 0.96, 0.99, 1.05, 1.1].each { |v| d.circle(x.(v), y, d.s(12, 9), "a-t") }
    d.t(x.(1.0), y - 48, ["Average: 1.00", "Average: 1.00"], "o-t", :mid)
    d.t(x.(0.9), y + 52, "0.90", "a-t", :mid)
    d.t(x.(1.1), y + 52, "1.10", "a-t", :mid)
    d.brace(x.(0.9), x.(1.1), y + 62)
    d.t(x.(1.0), y + 88, ["Range of the estimates: 0.20", "Range: 0.20"], "t", :mid)
    y + 96
  end

  # a value without growth and a value for growth
  DRAWINGS["models/graham-intrinsic-value"] = lambda do |d|
    u, h, y = d.w / 18.5, d.s(74, 64), 38
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["18.5 times the earnings of 4: 74", "18.5 x 4 = 74"])
    d.bar(1, y, 8.5 * u - 2, h, "u-a", ["8.5 times", "8.5"], :size => d.s(18, 15))
    5.times { |i| d.bar((8.5 + 2 * i) * u + 1, y, 2 * u - 2, h, "u-o", "2", :size => d.s(18, 15)) }
    d.mid(4.25 * u, y + h + 21, ["For no growth", "No growth"], "a-t")
    d.mid(13.5 * u, y + h + 21, ["2 for each of the 5 points of growth", "2 per point of growth"], "o-t")
    y + h + 30
  end

  # the company, with the tax it saves on top
  DRAWINGS["models/adjusted-present-value"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(1.7, 1.52), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 100 * u, wd, 100 * u, "u-a", "100", :size => d.s(20, 17))
    d.bar(x, base - 120 * u, wd, 20 * u - 2, "u-o", "20", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 110 * u + 5, ["Tax saved by the debt", "Tax saved"], "o-t")
    d.t(lx, base - 50 * u + 5, ["Value of the operations without debt", "Without debt"], "a-t")
    d.t(x - 14, base - 60 * u + 5, "Adjusted value: 120", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
  end

  # the cash at the start of each month
  DRAWINGS["models/cash-runway"] = lambda do |d|
    base, u, slot = d.s(206, 188), d.s(1.45, 1.28), d.w / 12.0
    12.times { |i| v = 120 - 10 * i; d.bar(i * slot + 2, base - v * u, slot - 4, v * u, i == 11 ? "u-o" : "u-a", v.to_s, :size => d.s(14, 10)); d.t((i + 0.5) * slot, base + 20, (i + 1).to_s, i == 11 ? "o-t" : "m", :mid, :bold => i == 11) }
    d.t(d.w, base - 100 * u, ["10 is used every month: after twelve months the cash is gone", "10 a month: gone after 12"], "t", :end)
    d.t(0, base + 42, "Month", "m", :start, :bold => false)
    d.line(0, base, d.w, base, "l")
    base + 48
  end

  # squares inside each other
  DRAWINGS["models/fundamental-growth-rate"] = lambda do |d|
    s = d.s(226, 200)
    x, y = d.s(300, 10), 10
    q, r = s * Math.sqrt(0.4), s * Math.sqrt(0.06)
    d.rect(x, y, s, s, "f-m", 4)
    d.rect(x, y + s - q, q, q, "u-a", 4)
    d.rect(x, y + s - r, r, r, "o-t", 2)
    d.t(x + s - 12, y + 26, ["Profit: 100", "Profit: 100"], "m", :end)
    d.t(x + q / 2, y + s - q + 26, ["Reinvested: 40", "Back in: 40"], "t", :mid)
    d.t(x + r / 2, y + s - r / 2 + 6, "6", "bg", :mid, :size => d.s(18, 16))
    lx = x + s + d.s(40, 20)
    d.path("M#{x + r} #{y + s - r / 2}H#{lx - 8}", "p-o", :width => 2)
    d.t(lx, y + s - r / 2 + 5, ["The new capital earns 15% of 40: 6 more profit", "15% of 40:|6 more"], "o-t")
    d.t(lx, y + s * 0.3, ["Next year the large square is 106", "Next year:|106"], "t")
    y + s + 12
  end

  # growth and profit on a field with a diagonal
  DRAWINGS["models/rule-of-40"] = lambda do |d|
    left, top, h = d.s(200, 30), 14, d.s(210, 190)
    w = d.s(440, 300)
    x = ->(v) { left + v * w / 60.0 }
    y = ->(v) { top + h - v * h / 50.0 }
    d.shape([[x.(0), y.(0)], [x.(40), y.(0)], [x.(0), y.(40)]], "f-o")
    d.shape([[x.(0), y.(40)], [x.(0), y.(50)], [x.(60), y.(50)], [x.(60), y.(0)], [x.(40), y.(0)]], "f-a")
    d.path("M#{x.(0)} #{y.(40)}L#{x.(40)} #{y.(0)}", "p-t", :width => 3)
    d.path("M#{x.(30)} #{y.(0)}V#{y.(15)}H#{x.(0)}", "p-a p-dash", :width => 2)
    d.circle(x.(30), y.(15), 9, "a-t")
    d.t(x.(30) + 16, y.(15) - 4, ["30% and 15%: 45%", "45%"], "a-t")
    d.t(x.(13), y.(8), ["Together below 40%", "Below 40%"], "o-t", :mid)
    d.t(x.(31), y.(38), ["Above 40%", "Above 40%"], "a-t")
    [0, 20, 40, 60].each { |v| d.t(x.(v), top + h + 20, "#{v}%", "m", v == 60 ? :end : :mid, :bold => false) }
    [20, 40].each { |v| d.t(left - 6, y.(v) + 5, "#{v}%", "m", :end, :bold => false) }
    d.t(d.s(x.(60) + 16, d.w), top + h + d.s(20, 40), ["Revenue growth", "Revenue growth"], "m", d.s(:start, :end))
    d.t(d.s(left - 50, x.(0) + 8), d.s(y.(46), y.(45)), ["Free cash|flow margin", "Cash margin"], "m", d.s(:end, :start))
    top + h + d.s(28, 48)
  end

  # spent and earned on one scale
  DRAWINGS["models/sales-efficiency"] = lambda do |d|
    u, h = d.w / 100.0, d.s(58, 52)
    d.t(0, 14, ["Spent on selling and marketing last period", "Spent last period"], "o-t")
    d.bar(0, 24, d.w, h, "u-o", "100", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["New revenue this period", "New revenue"], "a-t")
    d.bar(0, y, 90 * u, h, "u-a", "90", :size => d.s(18, 15))
    d.rect(90 * u + 2, y, 10 * u - 2, h, "g", 3)
    y + h + 6
  end

  # invoiced now, earned later
  DRAWINGS["models/calculated-billings"] = lambda do |d|
    h, y, u = d.s(74, 64), 38, d.w / 110.0
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Invoiced this year: 110", "Invoiced: 110"])
    d.bar(1, y, 100 * u - 2, h, "u-a", "100", :size => d.s(20, 17))
    d.bar(100 * u + 1, y, 10 * u - 2, h, "u-o", "10", :size => d.s(17, 13))
    d.mid(50 * u, y + h + 21, ["Revenue: delivered this year", "Revenue"], "a-t")
    d.t(d.w, y + h + 21, ["Deferred: 60 less 50", "Deferred"], "o-t", :end)
    y + h + 30
  end
end
