# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["economics/gdp-deflator"] = lambda do |d|
    base, x, wd, u = d.s(216, 196), d.s(180, 62), d.s(420, 200), d.s(94, 84)
    d.bar(x, base - u, wd, u - 1, "u-o", ["Base year prices: 100", "Base: 100"], :size => d.s(15, 13))
    d.bar(x, base - 2 * u, wd, u - 1, "u-a", ["Price rise: another 100", "Rise: 100"], :size => d.s(15, 13))
    d.t(x - 12, base - u + 5, ["Base", "Base"], "o-t", :end)
    d.t(x - 12, base - 2 * u + 9, ["Now", "Now"], "a-t", :end)
    d.brace(x, x + wd, base + 5)
    d.t(x + wd / 2, base + 30, ["The same goods", "The same goods"], "t", :mid)
    d.t(x + wd + d.s(24, 10), base - u + 5, ["At current prices: 200,|so the deflator is 200", "Now:|200"], "a-t")
    base + 38
  end

  DRAWINGS["economics/fixed-investment-to-gdp"] = lambda do |d|
    h, u = d.s(56, 50), d.w / 100.0
    d.strip(24, h, [[22, "u-o", "22", ["Investment", "Investment"], "o-t"], [78, "f-a f-more", ["The rest of the output: 78", "The rest: 78"]]])
    d.t(0, 14, "Output: 100", "a-t")
    y = 24 + h + d.s(44, 40)
    d.shape([[1, 24 + h + 2], [22 * u - 1, 24 + h + 2], [d.w - 1, y - 2], [1, y - 2]], "f-o")
    d.strip(y, h, [[10, "u-o", "10", ["Machinery and equipment", "Machinery"], "o-t"], [8, "u-o", "8", ["Buildings", "Buildings"], "o-t"], [4, "u-o", "4", ["Homes", "Homes"], "o-t"]])
    y + h + 30
  end

  DRAWINGS["economics/exports-to-gdp"] = lambda do |d|
    y, h = 40, d.s(74, 64)
    x = d.w * 0.7
    d.strip(y, h, [[70, "u-a", ["Sold at home: 70", "At home: 70"]], [30, "u-o", ["Sold abroad: 30", "Abroad: 30"]]], :wide => d.w - 18, :size => d.s(17, 13))
    d.shape([[d.w - 18, y - 8], [d.w, y + h / 2.0], [d.w - 18, y + h + 8]], "u-o")
    bx = (d.w - 18) * 0.7
    d.line(bx, 12, bx, y + h + 28, "s-t dash")
    d.t(bx - 10, 22, ["At home", "At home"], "m", :end)
    d.t(bx + 10, 22, ["Abroad", "Abroad"], "m")
    d.t(0, y + h + 24, ["Output of the country: 100", "Output: 100"], "a-t") if x
    y + h + 32
  end

  DRAWINGS["economics/account-balance-to-gdp"] = lambda do |d|
    d.flow([50, :a, ["Exports", "Exports"]], [-40, :o, ["Imports", "Imports"]], [8, :v, ["Primary income", "Income"]], [-5, :g, ["Secondary income", "Transfers"]], [nil, :m, ["Balance", "Balance"]], [100, :y, ["GDP", "GDP"], :new])
  end

  DRAWINGS["economics/debt-to-gdp"] = lambda do |d|
    m, h = d.w / 12.0, d.s(56, 50)
    d.t(0, 16, ["Output in a year, one block per month: 100", "Output of a year: 100"], "a-t")
    names = d.s(%w[Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec], %w[J F M A M J J A S O N D])
    12.times { |i| d.bar(i * m + 1, 26, m - 2, h, "u-a", names[i]) }
    y = 36 + h
    d.bar(1, y, 7.2 * m - 1, h, "u-o", ["Government debt: 60", "Debt: 60"], :size => d.s(16, 14))
    d.line(7.2 * m, 20, 7.2 * m, y + h + 8, "s-t dash")
    d.t(7.2 * m + 10, y + h / 2 + 5, ["The debt equals 7.2 months of output", "= 7.2 months"], "t")
    y + h + 12
  end

  DRAWINGS["economics/deficit-to-gdp"] = lambda do |d|
    d.rows(100, [["Output in the year: 100", "Output: 100"], :g, [[100, :g]]], [["Government revenue: 38", "Revenue: 38"], :a, [[38, :a]]], [["Government spending: 40", "Spending: 40"], :o, [[40, :o]], nil, ["Deficit: 2, or -2% of GDP", "Deficit: 2"]], :high => d.s(46, 42))
  end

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
    d.t(x2 - 8, y40 + 5, ["Government spends 40", "Government: 40"], "t", :end)
    d.t(x2 - 8, y60 + 5, ["Households and firms: 60", "Others: 60"], "a-t", :end)
    y60 + 30 * u + 8
  end

  DRAWINGS["economics/household-savings-rate"] = lambda do |d|
    base, u, x, wd = d.s(226, 206), d.s(2.05, 1.85), d.s(290, 20), d.s(190, 120)
    at = 0
    [[30, "f-m f-more", "Housing"], [25, "f-m f-more", "Food"], [20, "f-m f-more", "Everything else"], [25, "u-o", "Saved"]].each do |v, cls, l|
    d.bar(x, base - (at + v) * u, wd, v * u - 2, cls, v.to_s, :size => d.s(17, 15))
    d.t(x + wd + d.s(24, 14), base - (at + v / 2.0) * u + 5, l, cls == "u-o" ? "o-t" : "m")
    at += v
    end
    d.line(0, base, d.w, base, "l")
    d.given(base + 8, ["Income after tax: 100", :a])
  end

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

  DRAWINGS["economics/national-activity-index"] = lambda do |d|
    d.signed(nil, [0.30, 0.15, -0.10, -0.05, 0.30], %i[a a a a m], labels: [d.s("Production", "Output"), d.s("Employment", "Jobs"), d.s("Consumption", "Spending"), d.s("Sales", "Sales"), d.s("Index", "Index")], size: d.s(18, 15))
  end

  DRAWINGS["economics/natural-rate-of-interest"] = lambda do |d|
    d.flow([1.5, :a, ["Trend growth: 1.5%", "Growth"]], [0.5, :o, ["Other causes: 0.5%", "Other"]], [nil, :m, ["Natural rate: 2%", "Rate"]])
  end

  # the futures curve: a price per month of delivery, with the first and the last contract marked
  DRAWINGS["economics/commodity-term-structure"] = lambda do |d|
    v = [80, 78.4, 76.9, 75.5, 74.2, 73, 72]
    curve = v.each_with_index.map { |q, i| [i * 2, q] }
    d.plot(nil, [-0.7, 13.4], [68.5, 82.5], [[:line, curve, :m], [:dots, curve[1..-2], :m], [:line, [[0, 80], [12, 80]], :a, true], [:gap, 12, 80, 72, :t, ["8 cheaper", "8 cheaper"], :left],
                                             [:dot, 0, 80, :a, ["Front contract: 80", "Front: 80"], :upright], [:dot, 12, 72, :o, ["Far contract: 72", "Far: 72"], :down]],
           :ticks => [[0, "Now"], [6, "6"], [12, "12"]], :xname => ["Months until delivery", "Months until delivery"])
  end

  DRAWINGS["economics/cost-of-carry"] = lambda do |d|
    base, u = d.s(218, 198), d.s(20, 18)
    d.steps(base, u, [[0, 2, "u-a", "100", ["Price today", "Today"], "a-t"], [2, 6, "u-o", "+4%", ["Interest", "Interest"], "o-t"], [6, 8, "u-v", "+2%", ["Storage", "Storage"], "v-t"], [8, 7, "u-g", "-1%", ["Benefit of holding it", "Benefit"], "g-t"], [0, 7, "u-m", "105.1", ["Futures price", "Futures"], "m"]], :size => d.s(17, 13))
    slot = d.w / 5.0
    [0, 4].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 5}l#{slot * 0.74 + 6} -5", "inner", :width => 3) }
    base + 30
  end

  DRAWINGS["economics/credit-impulse"] = lambda do |d|
    d.given(d.signed(nil, [5, 8, 3], [:v, :a, :m], labels: [["New credit a year earlier: 5% of GDP", "A year earlier"], ["New credit this year: 8% of GDP", "This year"], ["Change: 8 minus 5 = 3 points", "Change: 3"]], unit: "%", size: d.s(18, 15)), ["GDP this year: 100", :o], ["GDP a year earlier: 100", :g])
  end

  DRAWINGS["economics/homicide-rate"] = lambda do |d|
    d.given(d.signed(nil, [1.0, 6.0], [:a, :n], labels: ["Country A", "Country B"], size: d.s(18, 15)), ["Country A: 90 victims in a year", :a, :bar], ["Among 9 million people", :o], ["Country B: 60 victims among 1 million people", :n, :bar])
  end

  DRAWINGS["economics/net-international-investment-position-to-gdp"] = lambda do |d|
    d.given(d.rows(900, [["Owned abroad: 500 billion dollars, or 450 euros", "Owned abroad: 450"], :a, [[450, :a, nil, "450"]]], [["Owned here by foreigners: 300 billion dollars, or 270 euros", "Owed here: 270"], :o, [[270, :o, nil, "270"]]], [["Net position: 450 minus 270 = 180 billion euros", "Net: 180"], :t, [[180, :m, nil, "180"]], nil, ["20% of GDP", "20%"]], [["GDP: 900 billion euros", "GDP: 900"], :g, [[900, :g, nil, "900"]]], :high => d.s(40, 38)), [["500 and 300 billion dollars, at 0.90 euro each", "At 0.90 euro a dollar"], :v])
  end

  DRAWINGS["economics/velocity-of-money"] = lambda do |d|
    d.given(d.rows(1000, [["Round 1: 500 spent on goods and services", "Round 1: 500"], :a, [[500, :a, nil, "500"]], nil, ["Returned as wages, then spent again", "Back as wages"]], [["Round 2: the same 500 spent again", "Round 2: 500"], :a, [[500, :a, nil, "500"]]], [["Spent in a year: 1,000", "Spent: 1,000"], :o, [[500, :o, nil, "500"], [500, :o, nil, "500"]]], :high => d.s(46, 42)), [["The money, 500", "Money"], :a, :bar], [["Spending in a year, which is GDP", "GDP"], :o, :bar])
  end

  DRAWINGS["economics/environmental-taxes"] = lambda do |d|
    d.given(d.flow([15, :b, ["Energy taxes", "Energy"]], [5, :b, ["Transport taxes", "Transport"]], [1, :b, ["Pollution taxes", "Pollution"]], [nil, :a, ["Total: 21 billion", "Total"]]), [["GDP: 1,000 billion", "GDP: 1,000 billion"], :o])
  end

  DRAWINGS["economics/ofr-financial-stress-index"] = lambda do |d|
    d.flow([0.5, :a, ["Credit", "Credit"]], [0.3, :o, ["Equity valuation", "Equity"]], [0.2, :v, ["Safe assets", "Safe"]], [0.1, :g, ["Funding", "Funding"]], [-0.1, :y, ["Volatility", "Volatility"]], [nil, :m, ["Stress index", "Index"]])
  end

  DRAWINGS["economics/net-liquidity"] = lambda do |d|
    d.flow([100, :a, ["Assets of the central bank", "Assets"]], [-20, :o, ["Treasury account", "Treasury"]], [-10, :g, ["Overnight reverse repo", "Repo"]], [nil, :m, ["Net liquidity", "Net"]])
  end

  DRAWINGS["economics/trade-balance"] = lambda do |d|
    u, h = d.w / 100.0, d.s(56, 50)
    d.t(0, 14, ["Sold abroad: 90", "Sold: 90"], "a-t")
    d.bar(0, 24, 90 * u, h, "u-a", "90", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["Bought abroad: 100", "Bought: 100"], "o-t")
    d.bar(0, y, 100 * u, h, "u-o", "100", :size => d.s(18, 15))
    d.rect(90 * u + 1, 24, 10 * u - 2, h, "g", 3)
    d.t(0, y + h + 24, ["Grey: the deficit of 10", "Grey: the deficit of 10"], "m", :start, :bold => false)
    y + h + 36
  end

  DRAWINGS["economics/inertial-taylor-rule"] = lambda do |d|
    d.given(d.flow([2.61, :o, ["Previous rate, weight 52%", "Previous rate, weight 52%"]], [1.43, :v, ["Rate of the rule, weight 48%", "Rate of the rule, weight 48%"]], [nil, :m, ["Rate: 4.0%", "Rate"]]), [["Weight of the previous rate each quarter: 85%", "Weight each quarter: 85%"], :a], [["Old rate: 5%", "Old rate: 5%"], :o], [["The rule: 3%", "Rule: 3%"], :v])
  end

  DRAWINGS["economics/expenditure-by-function-to-gdp"] = lambda do |d|
    d.t(0, 14, ["Government spending: 45 of the GDP of 100", "Spending: 45"], "a-t")
    d.strip(24, d.s(56, 50), [[19, "f-m f-more", "19"], [8, "u-a", "8"], [5, "f-o f-more", "5"], [13, "f-v f-more", "13"]], total: 100)
    y = 24 + d.s(56, 50) + 56
    d.t(0, y - 12, ["GDP: 100", "GDP: 100"], "o-t")
    d.strip(y, d.s(56, 50), [[100, "u-o", "100"]])
    d.given(y + d.s(56, 50) + 30, [["Pensions and support, 19", "Pensions 19"], :n], [["Health, 8", "Health 8"], :a], [["Light orange: schools, 5", "Orange: schools 5"], :o], [["Light violet: the other 13", "Violet: other 13"], :v])
  end

  DRAWINGS["economics/commodity-prices"] = lambda do |d|
    d.given(d.rows(50, [["The price in US dollars: 50", "US dollars: 50"], :o, [[50, :o]]], [["In euros, at 0.9 euro for each dollar: 45", "Euros: 45"], :a, [[45, :a]], 50]), ["One dollar is 0.9 euro: 50 x 0.9 = 45", :m])
  end

  DRAWINGS["economics/taylor-rule"] = lambda do |d|
    d.given(d.flow([2, :a, ["Neutral rate: 2%", "Neutral"]], [4, :o, ["Inflation: 4%", "Inflation"]], [1, :v, ["Above target", "Target gap"]], [0.5, :g, ["Output gap", "Output gap"]], [nil, :m, ["Taylor rate: 7.5%", "Rate"]]), [["Above target: half of the 2 points inflation is over", "Above target: half of 2"], :v, :bar], [["Output gap: half of the 1% gap", "Output gap: half of 1"], :g, :bar])
  end

  DRAWINGS["economics/balanced-approach-rule"] = lambda do |d|
    d.given(d.flow([2, :a, ["Neutral rate: 2%", "Neutral"]], [4, :o, ["Inflation: 4%", "Inflation"]], [1, :v, ["Above target", "Target gap"]], [1, :g, ["Output gap", "Output gap"]], [nil, :m, ["Balanced rate: 8%", "Rate"]]), [["Above target: half of the 2 points inflation is over", "Above target: half of 2"], :v, :bar], [["Output gap: the full 1%", "Output gap: 1"], :g, :bar])
  end
end
