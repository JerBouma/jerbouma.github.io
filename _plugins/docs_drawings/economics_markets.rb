# frozen_string_literal: true

# The drawings on the pages about rates, resources, work and risk, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["economics/real-interest-rate"] = lambda do |d|
    d.flow([5, :a, ["Nominal interest rate", "Nominal"]], [-2, :o, ["Inflation", "Inflation"]], [nil, :m, ["Real interest rate", "Real"]])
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

  # the balance sheet without what is parked
  DRAWINGS["economics/net-liquidity"] = lambda do |d|
    r = d.s(110, 94)
    cx, cy = d.s(400, 106), r + 8
    d.ring(cx, cy, r, [[20, "u-o"], [10, "u-m"], [70, "u-a"]])
    d.t(cx, cy - 2, ["Assets|100", "Assets|100"], "t", :mid, :size => d.s(18, 15))
    lx = cx + r + d.s(36, 18)
    d.t(lx, cy - r * 0.6, ["The Treasury's cash account: 20", "Treasury:|20"], "o-t")
    d.t(lx, cy + r * 0.06, ["Overnight reverse repos: 10", "Repos:|10"], "m")
    d.t(d.s(cx - r - 24, lx), d.s(cy + 4, cy + r * 0.7), ["Net liquidity: 70", "Net: 70"], "a-t", d.s(:end, :start))
    2 * r + 16
  end

  # the rate at which saving meets investment
  DRAWINGS["economics/natural-rate-of-interest"] = lambda do |d|
    h, y = d.s(74, 64), 38
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Natural rate: 2%", "Natural rate: 2%"])
    d.strip(y, h, [[1.5, "u-a", "1.5%", ["Trend growth of the economy", "Trend growth"], "a-t"], [0.5, "u-o", "0.5%", ["Other determinants", "Other"], "o-t"]], :size => d.s(22, 18))
    y + h + 30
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

  DRAWINGS["economics/credit-impulse"] = lambda do |d|
    d.rows(100, [["GDP this year", "GDP this year"], :o, [[100, :o]]], [["New credit this year", "New credit this year"], :a, [[8, :a]]], [["GDP a year earlier", "GDP a year earlier"], :g, [[100, :g]]], [["New credit a year earlier", "New credit a year earlier"], :v, [[5, :v]]], :high => d.s(34, 32))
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

  DRAWINGS["economics/energy-import-dependency"] = lambda do |d|
    d.rows(120, [["Energy used: 120", "Energy used: 120"], :t, [[100, :a, nil, ["Inland: 100", "Inland: 100"]], [20, :v, nil, ["Ships: 20", "20"]]]], [["Net imports", "Net imports"], :o, [[60, :o]], nil, ["Half of the energy", "Half"]])
  end

  # a hundred people, three without
  DRAWINGS["economics/electricity-access"] = lambda do |d|
    per, z = d.s(25, 10), d.s(30, 25)
    b = d.cells(0, 4, z, per, [[97, "u-o"], [3, "off"]])
    lx = per * z + d.s(18, 8)
    d.t(lx, 4 + z * d.s(1, 3), ["97 with electricity", "97 with"], "o-t")
    d.t(lx, 4 + z * d.s(3.6, 9.6), ["3 without", "3 without"], "m")
    b + 4
  end

  # safely managed and not, as a share of the people
  DRAWINGS["economics/safe-drinking-water"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, "100 people")
    d.strip(38, d.s(78, 66), [[88, "u-o", "88", ["Safely managed drinking water", "Safely managed water"], "o-t"], [12, "f-m f-more", "12", ["Without", "Without"], "m"]], :size => d.s(22, 17))
    38 + d.s(78, 66) + 30
  end

  DRAWINGS["economics/water-stress"] = lambda do |d|
    d.rows(100, [["Renewable freshwater: 100", "Freshwater: 100"], :a, [[80, :a, nil, ["Available: 80", "Available: 80"]], [20, :v, nil, ["For nature: 20", "20"]]]], [["Withdrawn", "Withdrawn"], :o, [[20, :o]], nil, ["A quarter of what is available", "A quarter"]])
  end

  # recycled and not
  DRAWINGS["economics/municipal-recycling-rate"] = lambda do |d|
    r = d.s(108, 92)
    cx, cy = d.s(380, 102), r + 8
    d.ring(cx, cy, r, [[55, "u-o"], [45, "f-m f-more"]])
    d.t(cx, cy - 2, ["Waste|100", "Waste|100"], "t", :mid, :size => d.s(18, 15))
    lx = cx + r + d.s(40, 20)
    d.t(lx, cy - r * 0.2, ["Recycled or composted: 55", "Recycled: 55"], "o-t")
    d.t(d.s(cx - r - 40, lx), cy + d.s(5, r * 0.6), ["Burned or dumped: 45", "Other: 45"], "m", d.s(:end, :start))
    2 * r + 16
  end

  # what goes into the economy: new material and recycled waste
  DRAWINGS["economics/circular-material-use-rate"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(2, 1.8), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 70 * u, wd, 70 * u, "u-a", "70", :size => d.s(20, 17))
    d.bar(x, base - 100 * u, wd, 30 * u - 2, "u-o", "30", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 85 * u + 5, ["Recycled waste, used again", "Recycled waste"], "o-t")
    d.t(lx, base - 35 * u + 5, ["New material from nature", "New material"], "a-t")
    d.t(x - 14, base - 50 * u + 5, "Materials used: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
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

  # hours along, output per hour up
  DRAWINGS["economics/labour-productivity"] = lambda do |d|
    base, x, wd, u = d.s(196, 176), d.s(140, 62), d.s(560, 262), d.s(80, 70)
    d.bar(x, base - 2 * u, wd, 2 * u, "u-a", ["Output: 500 hours x 2 = 1,000", "Output: 1,000"], :size => d.s(19, 16))
    d.line(x, base - u, x + wd, base - u, "inner")
    d.path("M#{x - 8} #{base}h-7V#{base - 2 * u}h7", "p-t", :width => 1.5)
    d.t(x - 24, base - u - 3, ["2 per|hour", "2 per|hour"], "t", :end)
    d.brace(x, x + wd, base + 6, :cls => "p-o")
    d.t(x + wd / 2, base + 32, ["Hours worked: 500", "Hours worked: 500"], "o-t", :mid)
    base + 40
  end

  # nine of ten
  DRAWINGS["economics/education-completion-rate"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true)
    d.mid(d.w / 2, 16, ["Young people of the right age: 100", "Young people: 100"])
    d.strip(38, d.s(74, 64), [[10, "u-o", "10"]] * 9 + [[10, "f-m f-more", "10"]], :size => d.s(17, 13))
    d.mid(d.w * 0.45, 38 + d.s(74, 64) + 21, ["Finished the level: 90", "Finished: 90"], "o-t")
    d.mid(d.w * 0.95, 38 + d.s(74, 64) + 21, ["Did not", "Did not"], "m")
    38 + d.s(74, 64) + 30
  end

  # a hundred people, eighty-five online
  DRAWINGS["economics/internet-usage"] = lambda do |d|
    per, z = d.s(20, 10), d.s(36, 25)
    b = d.cells(d.s(20, 0), 4, z, per, [[85, "u-o"], [15, "f-m f-more"]])
    lx = d.s(20, 0) + per * z + d.s(20, 8)
    d.t(lx, 4 + z * d.s(1.6, 4), ["Online: 85", "Online|85"], "o-t")
    d.t(lx, 4 + z * d.s(4.6, 9.2), ["Not online: 15", "Not|15"], "m")
    b + 4
  end

  # four weeks around their average
  DRAWINGS["economics/initial-jobless-claims"] = lambda do |d|
    base, u, wd = d.s(212, 192), d.s(1.55, 1.35), d.w - d.s(170, 0)
    xs = d.cols(base, u, [200, 210, 220, 230].each_with_index.map { |v, i| [v - 120, "u-a", v.to_s, "Week #{i + 1}", "m"] }, :wide => wd)
    d.line(0, base - 95 * u, wd, base - 95 * u, "s-o dash")
    d.t(d.s(wd + 12, 0), d.s(base - 95 * u + 5, 16), ["Average: 215", "Average: 215 thousand"], "o-t")
    d.t(d.s(xs[0] - 60, xs[0] - 28), base + 42, ["In thousands of new claims", "In thousands of new claims"], "m", :start, :bold => false)
    d.line(0, base, wd, base, "l")
    base + 50
  end

  # posts that are filled and open
  DRAWINGS["economics/job-vacancy-rate"] = lambda do |d|
    per, z = d.s(20, 10), d.s(36, 25)
    b = d.cells(d.s(20, 0), 4, z, per, [[90, "u-a"], [10, "u-o"]])
    lx = d.s(20, 0) + per * z + d.s(20, 8)
    d.t(lx, 4 + z * d.s(1.6, 4), ["Filled: 90", "Filled|90"], "a-t")
    d.t(lx, 4 + z * d.s(4.6, 9.4), ["Open: 10", "Open 10"], "o-t")
    b + 4
  end

  DRAWINGS["economics/okun-s-law"] = lambda do |d|
    d.plot(["Change in unemployment", "Change in unemployment"], [0, 3], [-1.1, 0.9], [[:line, ->(x) { 0.5 - 0.5 * x }, :a], [:text, 0.95, 0.2, ["Slope: -0.5", "Slope: -0.5"], :a], [:dot, 0, 0.5, :v, ["Intercept: 0.5", "Intercept: 0.5"], :upright], [:at, 2, :o, ["Growth: 2%", "Growth: 2%"]], [:dot, 2, -0.3, :g], [:text, 2.06, -0.12, ["The year itself: an error of 0.2", "Error: 0.2"], :g, :start]], :zero => true, :ticks => [[0, "0"], [1, "1"], [3, "3"]], :xname => ["Real GDP growth (%)", "GDP growth (%)"])
  end

  DRAWINGS["economics/labour-market-tightness"] = lambda do |d|
    d.rows(950, [["People in work", "People in work"], :m, [[950, :m]]], [["Vacancies", "Vacancies"], :a, [[50, :a]], nil, ["1 for every 19 occupied posts", "1 for every 19 posts"]], [["Unemployed", "Unemployed"], :o, [[50, :o]], nil, ["19 people in work for each of them", "19 in work for each"]], :high => d.s(44, 40))
  end

  DRAWINGS["economics/labour-force-participation"] = lambda do |d|
    d.share(["Population of working age: 100", "Population: 100"], [55, :o, ["Employed", "Employed"]], [15, :a, ["Unemployed", "Seeking"]], [30, :n, ["Neither", "Neither"]], :tone => :v)
  end

  DRAWINGS["economics/labour-share"] = lambda do |d|
    d.pillars([["GDP", "GDP"], :a, [[100, :a]]], [["Who receives it", "Who gets it"], :t, [[50, :o, nil, ["Wages: 50", "Wages: 50"]], [20, :v, nil, ["Self-employed: 20", "Self: 20"]], [30, :n, nil, ["Capital: 30", "Capital: 30"]]]], :note => ["70 goes to labour", "70"], :note_at => 35)
  end

  DRAWINGS["economics/unit-labour-costs"] = lambda do |d|
    d.rows(500, [["Real output of 500", "Output of 500"], :a, [[500, :a]]], [["Five people at work: 100 of output each", "Five workers: 100 each"], :g, [[100, :g, nil, nil, 5]]], [["Pay of 240", "Pay of 240"], :o, [[240, :o]]], [["Four of them are employees: 60 of pay each", "Four employees: 60 each"], :v, [[60, :v, nil, nil, 4]]], :high => d.s(34, 32))
  end

  # everyone on benefits, week by week
  DRAWINGS["economics/continuing-jobless-claims"] = lambda do |d|
    wd = d.w - d.s(210, 0)
    x, y = d.axes(0, d.s(20, 40), wd, d.s(180, 152), [0, 3], [1.5, 2.2])
    v = [1.8, 1.9, 2.0, 2.1]
    pts = v.each_with_index.map { |q, i| [x.(i * 0.92 + 0.12), y.(q)] }
    d.shape(pts + [[pts.last[0], y.(1.5)], [pts[0][0], y.(1.5)]], "f-a f-more")
    d.path(d.poly(pts), "p-a", :width => 4)
    d.line(0, y.(1.95), wd, y.(1.95), "s-o dash")
    v.each_with_index { |q, i| d.circle(*pts[i], 6, "a-t"); d.t(pts[i][0], pts[i][1] - 14, q.to_s, "a-t", :mid); d.mid(pts[i][0], y.(1.5) + 20, ["Week #{i + 1}", "Wk #{i + 1}"], "m", :bold => false) }
    d.t(d.s(wd + 12, 0), d.s(y.(1.95) + 5, 16), ["Average: 1.95 million", "Average: 1.95 million"], "o-t")
    y.(1.5) + 28
  end

  # insured workers, some of them on benefits
  DRAWINGS["economics/insured-unemployment-rate"] = lambda do |d|
    d.brace(1, d.w - 1, 30, :up => true, :cls => "p-a")
    d.mid(d.w / 2, 16, ["Workers with unemployment insurance: 100", "Insured workers: 100"], "a-t")
    d.strip(38, d.s(74, 64), [[20, "u-o", "20", ["Still claiming benefits", "Claiming"], "o-t"], [80, "u-a", "80", ["At work", "At work"], "a-t"]], :size => d.s(20, 17))
    38 + d.s(74, 64) + 30
  end

  # the return on shares over that on the Treasury
  DRAWINGS["economics/implied-equity-risk-premium"] = lambda do |d|
    base, u, wd = d.s(218, 198), d.s(23.5, 21), d.s(190, 104)
    x1, x2 = d.s(190, 20), d.s(470, 150)
    d.bar(x1, base - 4 * u, wd, 4 * u, "u-o", "4%", :size => d.s(20, 17))
    d.bar(x2, base - 4 * u, wd, 4 * u, "u-o", "4%", :size => d.s(20, 17))
    d.bar(x2, base - 8 * u, wd, 4 * u - 2, "u-a", "4%", :size => d.s(20, 17))
    d.line(x1, base - 4 * u - 1, x2, base - 4 * u - 1, "s-m dash")
    d.t(x2 + wd + d.s(20, 10), base - 6 * u + 5, ["The premium for the risk", "Premium"], "a-t")
    d.t(x1 + wd / 2, base + 22, ["10-year Treasury", "Treasury"], "o-t", :mid)
    d.t(x2 + wd / 2, base + 22, ["Shares: 8%", "Shares: 8%"], "t", :mid)
    d.line(0, base, d.w, base, "l")
    base + 30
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

  # two yields from zero, the bond a little further
  DRAWINGS["economics/equity-bond-yield-gap"] = lambda do |d|
    u, h, wd = (d.w - d.s(170, 0)) / 4.5, d.s(56, 50), d.w
    d.t(0, 14, ["Earnings yield of shares", "Shares"], "a-t")
    d.bar(0, 24, 4 * u, h, "u-a", "4%", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["Yield of the 10-year bond", "10-year bond"], "o-t")
    d.bar(0, y, 4.5 * u, h, "u-o", "4.5%", :size => d.s(18, 15))
    d.line(4 * u, 20, 4 * u, y + h + 6, "s-t dash")
    d.line(4.5 * u, 20, 4.5 * u, y, "s-t dash")
    d.t(d.s(4.5 * u + 14, 4.25 * u), 24 + h / 2 + 5, ["Gap: -0.5 points", "-0.5"], "t", d.s(:start, :mid))
    y + h + 8 + wd * 0
  end

  # unemployment through a turning point, with the line of the signal
  DRAWINGS["economics/sahm-rule"] = lambda do |d|
    v = [4.6, 4.5, 4.35, 4.25, 4.12, 4.05, 4.0, 4.02, 4.1, 4.24, 4.45, 4.7, 4.88, 5.0]
    wd = d.w - d.s(200, 6)
    x, y = d.axes(0, 20, wd, d.s(190, 168), [0, 13], [3.7, 5.15])
    pts = v.each_with_index.map { |q, i| [x.(i), y.(q)] }
    d.rect(0, 20, wd, y.(4.5) - 20, "f-o", 0)
    d.line(0, y.(4.5), wd, y.(4.5), "s-o dash")
    d.path(d.poly(pts), "p-a", :width => 4)
    d.path("M#{x.(6)} #{y.(4)}H#{wd}", "p-m p-dash")
    d.circle(x.(6), y.(4), 7, "o-t")
    d.circle(wd - d.s(0, 6), y.(5), 7, "a-t")
    d.t(x.(1.9), y.(4.5) - 12, ["Signal: half a point above the low", "Signal: 0.5 above the low"], "o-t")
    d.t(x.(6), y.(4) + 24, "Low: 4.0%", "o-t", :mid)
    d.big? ? d.t(wd + 14, y.(5) + 5, "Now: 5.0%, so 1 point|above the low", "a-t") : d.t(wd - 18, y.(5) + 4, "Now: 5.0%", "a-t", :end)
    y.(3.7) + 8
  end

  DRAWINGS["economics/millennium-of-uk-macro-data"] = lambda do |d|
    d.rows(200, [["The money in its own year", "The money then"], :a, [[100, :a]]], [["Prices then", "Prices then"], :v, [[50, :v]]], [["Prices now", "Prices now"], :o, [[100, :o]], nil, ["Twice as high", "Twice as high"]], [["The money in current prices", "The money in current prices"], :m, [[200, :m]]], :high => d.s(34, 32))
  end

  DRAWINGS["economics/ofr-financial-stress-index"] = lambda do |d|
    d.flow([0.5, :a, ["Credit", "Credit"]], [0.3, :o, ["Equity valuation", "Equity"]], [0.2, :v, ["Safe assets", "Safe"]], [0.1, :g, ["Funding", "Fund."]], [-0.1, :y, ["Volatility", "Volat."]], [nil, :m, ["Index", "Index"]])
  end

  DRAWINGS["economics/economic-policy-uncertainty"] = lambda do |d|
    d.rows(0.18, [["Average share in the base period", "Base period"], :a, [[0.12, :a]]], [["Average share now", "Now"], :o, [[0.12, :o], [0.06, :p, nil, "+0.06"]]])
  end

  DRAWINGS["economics/geopolitical-risk-index"] = lambda do |d|
    d.pillars([["Base period", "Base"], :a, [[4, :a, nil, "4%"]]], [["Now", "Now"], :o, [[6, :o, nil, "6%"]]], :line_at => 4, :note => ["Half as much again", "+50%"], :note_at => 5)
  end

  DRAWINGS["economics/backwardation"] = lambda do |d|
    d.plot(["Futures price", "Futures price"], [0, 12], [66, 84], [[:line, [[0, 80], [12, 72]], :m], [:dot, 0, 80, :o, ["Front: 80", "Front: 80"], :upright], [:dot, 12, 72, :a, ["Far: 72", "Far: 72"], :up], [:text, 6, 68, ["12 months apart", "12 months apart"], :v]], :ticks => [[0, "0"], [6, "6"], [12, "12"]], :xname => ["Months to delivery", "Months to delivery"])
  end

  # what holding the goods for a year adds to the price
  DRAWINGS["economics/cost-of-carry"] = lambda do |d|
    base, u = d.s(218, 198), d.s(20, 18)
    d.steps(base, u, [[0, 2, "u-a", "100", ["Price today", "Today"], "a-t"], [2, 6, "u-o", "+4%", ["Interest", "Interest"], "o-t"], [6, 8, "u-v", "+2%", ["Storage", "Storage"], "v-t"], [8, 7, "u-g", "-1%", ["Having it at hand", "At hand"], "g-t"], [0, 7, "u-m", "105.1", ["Futures price", "Futures"], "m"]], :size => d.s(17, 13))
    slot = d.w / 5.0
    [0, 4].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 5}l#{slot * 0.74 + 6} -5", "inner", :width => 3) }
    base + 30
  end

  DRAWINGS["economics/real-and-nominal-interest-rates"] = lambda do |d|
    d.rows(5, [["Interest on the account", "Interest"], :a, [[5, :a, nil, "5%"]]], [["What it is made of", "What it is made of"], :t, [[3, :o, nil, ["Higher prices: 3%", "Prices: 3%"]], [2, :m, nil, ["Real rate: 2%", "Real: 2%"]]]])
  end

  DRAWINGS["economics/contango"] = lambda do |d|
    d.plot(["Futures price", "Futures price"], [0, 12], [97, 107], [[:line, [[0, 100], [12, 105]], :m], [:line, [[0, 100], [12, 100]], :o, true], [:dot, 0, 100, :o, ["Front: 100", "Front: 100"], :upleft], [:gap, 12, 100, 105, :a], [:dot, 12, 105, :a, ["Far: 105", "Far: 105"], :upleft], [:text, 11.7, 101.5, ["5 for interest and storage", "Interest and storage"], :t, :end]], :ticks => [[0, "0"], [6, "6"], [12, "12"]], :xname => ["Months to delivery", "Months to delivery"])
  end
end
