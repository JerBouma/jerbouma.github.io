# frozen_string_literal: true

# The drawings on the pages about rates, resources, work and risk, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  # five points of interest, of which two only keep up
  DRAWINGS["economics/real-interest-rate"] = lambda do |d|
    base, u = d.s(220, 200), d.s(36, 32)
    d.steps(base, u, [[0, 5, "u-m", "5%", ["The bond pays", "Bond pays"], "t"], [5, 3, "u-o", "-2%", ["Prices rise", "Prices rise"], "o-t"], [0, 3, "u-a", "3%", ["Real return", "Real return"], "a-t"]], :wide => d.s(700, d.w), :size => d.s(20, 16))
    base + 30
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

  # new credit of two years as a share of GDP
  DRAWINGS["economics/credit-impulse"] = lambda do |d|
    base, u, wd = d.s(214, 194), d.s(23, 20.5), d.s(190, 104)
    x1, x2 = d.s(190, 20), d.s(500, 160)
    d.bar(x1, base - 5 * u, wd, 5 * u, "u-a", "5", :size => d.s(20, 17))
    d.bar(x2, base - 5 * u, wd, 5 * u, "u-a", "5", :size => d.s(20, 17))
    d.bar(x2, base - 8 * u, wd, 3 * u - 2, "u-o", "3", :size => d.s(20, 17))
    d.line(x1, base - 5 * u - 1, x2, base - 5 * u - 1, "s-m dash")
    d.t(x1 + wd / 2, base + 22, ["New credit a year ago: 5% of GDP", "A year ago: 5%"], "m", :mid)
    d.t(x2 + wd / 2, base + 22, ["This year: 8% of GDP", "Now: 8%"], "a-t", :mid)
    d.t(x2 + wd + d.s(20, 8), base - 6.5 * u + 5, ["The impulse: 3 points", "Impulse"], "o-t")
    d.line(0, base, d.w, base, "l")
    base + 30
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

  # where the energy comes from
  DRAWINGS["economics/energy-import-dependency"] = lambda do |d|
    base, u, x, wd = d.s(222, 202), d.s(2, 1.8), d.s(290, 20), d.s(190, 124)
    d.bar(x, base - 60 * u, wd, 60 * u, "u-o", "60", :size => d.s(20, 17))
    d.bar(x, base - 100 * u, wd, 40 * u - 2, "u-a", "40", :size => d.s(20, 17))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 80 * u + 5, ["Produced in the country", "Produced here"], "a-t")
    d.t(lx, base - 30 * u + 5, ["Imports less exports", "Net imports"], "o-t")
    d.t(x - 14, base - 50 * u + 5, "Energy it uses: 100", "t", :end) if d.big?
    d.line(0, base, d.w, base, "l")
    base + 8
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

  # the water that may be used and the part that is
  DRAWINGS["economics/water-stress"] = lambda do |d|
    u, h = d.w / 100.0, d.s(56, 50)
    d.t(0, 14, ["Renewable freshwater: 100", "Fresh water: 100"], "a-t")
    d.strip(24, h, [[80, "u-a", ["Available for use: 80", "Available: 80"]], [20, "f-m f-more", ["For nature: 20", "20"]]], :size => d.s(16, 13))
    d.t(d.w, 14, "For nature", "m", :end) unless d.big?
    y = 24 + h + 34
    d.t(0, y - 10, "Withdrawn", "o-t")
    d.bar(1, y, 20 * u - 2, h, "u-o", "20", :size => d.s(17, 14))
    3.times { |i| d.rect((i + 1) * 20 * u + 1, y, 20 * u - 2, h, "g", 3) }
    d.t(80 * u + 12, y + h / 2 + 5, ["25% of the 80", "25%"], "t")
    y + h + 6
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

  # growth and unemployment, a dot per year
  DRAWINGS["economics/okun-s-law"] = lambda do |d|
    rnd = Random.new(5)
    cx, cy = d.s(370, 158), d.s(118, 108)
    ux, uy = d.s(74, 33), d.s(42, 38)
    d.line(cx - 4.4 * ux, cy, cx + 4.4 * ux, cy, "s-m")
    d.line(cx, 12, cx, 2 * cy - 12, "s-m")
    30.times { x = (rnd.rand - 0.5) * 7.6; y = -0.5 * x + (rnd.rand - 0.5) * 1.3; next if x.between?(0.1, 4) && y > -0.5 * x; d.circle(cx + x * ux, cy - y * uy, d.s(5, 4), "u-a") }
    d.path("M#{cx - 4.2 * ux} #{cy - 2.1 * uy}L#{cx + 4.2 * ux} #{cy + 2.1 * uy}", "p-a", :width => 3)
    d.path("M#{cx} #{cy}H#{cx + 2 * ux}V#{cy + uy}", "p-o", :width => 3)
    d.circle(cx + 2 * ux, cy + uy, 8, "o-t")
    d.t(cx + ux, cy - 9, ["2 points more growth", "+2 growth"], "o-t", :mid)
    d.t(cx + 2 * ux + 14, cy + d.s(26, 18), ["1 point less|unemployment", "-1"], "o-t")
    d.t(cx + 10, 20, ["Unemployment rises", "Jobless up"], "m")
    d.t(cx + 4.4 * ux, cy - d.s(30, 26), ["Growth above potential", "Growth"], "m", :end) if d.big?
    d.t(d.w, cy - 26, "Growth", "m", :end) unless d.big?
    d.t(0, 2 * cy - 14, ["Every dot is a year", "A dot is a year"], "a-t")
    2 * cy
  end

  # vacancies against job seekers
  DRAWINGS["economics/labour-market-tightness"] = lambda do |d|
    left, base, s = d.s(200, 34), d.s(232, 208), d.s(208, 186)
    wx = d.s(1.7, 1.42)
    x = ->(v) { left + v * s * wx / 110.0 }
    y = ->(v) { base - v * s / 110.0 }
    d.shape([[x.(0), y.(0)], [x.(110), y.(110)], [x.(0), y.(110)]], "f-a")
    d.shape([[x.(0), y.(0)], [x.(110), y.(110)], [x.(110), y.(0)]], "f-o")
    d.path("M#{x.(0)} #{y.(0)}L#{x.(110)} #{y.(110)}", "p-m p-dash")
    d.curve((24..104).step(8).map { |u| [x.(u), y.(2500.0 / u)] }, "p-t", :width => 3)
    d.circle(x.(50), y.(50), 9, "t")
    d.line(x.(50), y.(50), x.(110), y.(50), "s-t dash") if d.big?
    d.t(d.s(x.(110) + 12, x.(110)), d.s(y.(50) + 5, y.(110) - 8), ["50 vacancies for|50 job seekers: 1", "50 and 50: 1"], "t", d.s(:start, :end))
    d.t(x.(32), y.(98), ["Tight: more jobs than people", "Tight"], "a-t")
    d.t(x.(107), y.(6), ["Slack: more people than jobs", "Slack"], "o-t", :end)
    d.t(x.(0) - 10, y.(104), ["Vacancies", ""], "m", :end, :bold => false) if d.big?
    d.t(0, y.(110) - 8, "Vacancies", "m", :start, :bold => false) unless d.big?
    d.t(x.(110), base + 20, "Unemployed people", "m", :end, :bold => false)
    d.line(x.(0), base, x.(110), base, "l")
    base + 28
  end

  # who takes part in the labour market
  DRAWINGS["economics/labour-force-participation"] = lambda do |d|
    u, h = d.w / 100.0, d.s(74, 64)
    d.brace(1, 70 * u - 2, 30, :up => true)
    d.mid(35 * u, 16, "Labour force: 70")
    d.strip(38, h, [[55, "u-o", "55", ["Have a job", "Have a job"], "o-t"], [15, "u-a", "15", ["Look for one", "Looking"], "a-t"], [30, "f-m f-more", "30", ["Neither", "Neither"], "m"]], :size => d.s(20, 16))
    38 + h + 30
  end

  # what work earns out of all income
  DRAWINGS["economics/labour-share"] = lambda do |d|
    r = d.s(110, 94)
    cx, cy = d.s(400, 106), r + 8
    d.ring(cx, cy, r, [[50, "u-o"], [20, "f-o f-more"], [30, "u-m"]])
    d.t(cx, cy - 2, ["Income|100", "Income|100"], "t", :mid, :size => d.s(18, 15))
    lx = cx + r + d.s(36, 18)
    d.t(lx, cy - r * 0.1, ["Wages: 50", "Wages: 50"], "o-t")
    d.t(d.s(cx - r - 24, lx), cy + r * d.s(0.6, 0.45), ["The self-employed: 20", "Self-employed:|20"], "o-t", d.s(:end, :start))
    d.t(d.s(cx - r - 24, lx), cy - r * d.s(0.45, 0.7), ["Capital: 30", "Capital: 30"], "m", d.s(:end, :start))
    2 * r + 16
  end

  # pay against output
  DRAWINGS["economics/unit-labour-costs"] = lambda do |d|
    u, h = d.w / 100.0, d.s(60, 54)
    d.t(0, 14, ["Output of one worker: 100 units", "Output: 100 units"], "a-t")
    10.times { |i| d.bar(i * 10 * u + 1, 24, 10 * u - 2, h, "u-a", "10") }
    y = 24 + h + 34
    d.t(0, y - 10, ["Pay of that worker: 60", "Pay: 60"], "o-t")
    10.times { |i| d.bar(i * 10 * u + 1, y, 6 * u, h, "u-o", "6") }
    d.t(d.w, y + h + 22, ["0.6 of pay in every unit", "0.6 of pay in every unit"], "t", :end)
    y + h + 30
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

  # prices through the centuries, and the same money in the prices of now
  DRAWINGS["economics/millennium-of-uk-macro-data"] = lambda do |d|
    v = [22, 24, 21, 26, 24, 30, 27, 33, 30, 38, 34, 42, 39, 50, 47, 60, 56, 68, 74, 82, 90, 100]
    x, y = d.axes(0, 16, d.s(560, 210), d.s(188, 166), [0, 21], [0, 104])
    pts = v.each_with_index.map { |q, i| [x.(i), y.(q)] }
    d.shape(pts + [[x.(21), y.(0)], [0, y.(0)]], "f-o")
    d.path(d.poly(pts), "p-o", :width => 3)
    d.circle(x.(13), y.(50), 6, "o-t")
    d.circle(x.(21), y.(100), 6, "o-t")
    d.t(x.(13), y.(50) - d.s(14, 26), "Then: 50", "o-t", d.s(:mid, :end))
    d.t(x.(20), y.(100) + d.s(6, 6), "Now: 100", "o-t", :end)
    d.t(0, y.(0) + 20, "Price index", "m", :start, :bold => false)
    bx, wd, u = d.s(650, 238), d.s(100, 46), d.s(0.86, 0.76)
    d.bar(bx, y.(0) - 100 * u, wd, 100 * u, "f-a f-more", "100", :size => d.s(16, 13))
    d.bar(bx + wd + d.s(30, 8), y.(0) - 200 * u, wd, 200 * u, "u-a", "200", :size => d.s(16, 13))
    d.line(bx - 10, y.(0), d.w, y.(0), "l")
    d.t(bx + wd / 2, y.(0) + 20, "Then", "m", :mid)
    d.t(bx + wd * 1.5 + d.s(30, 8), y.(0) + 20, "Now", "a-t", :mid)
    d.t(bx + wd + d.s(15, 4), y.(0) + 38, ["The same money", "The same money"], "a-t", :mid)
    y.(0) + 46
  end

  # pushes that follow each other, one of them backwards
  DRAWINGS["economics/ofr-financial-stress-index"] = lambda do |d|
    x0, u = d.s(40, 6), d.s(640, 296)
    row = d.s(36, 33)
    at = 0.0
    [[0.5, ["Credit: 0.5", "Credit 0.5"]], [0.3, ["Equity valuation: 0.3", "Shares 0.3"]], [0.2, ["Safe assets: 0.2", "Safe assets 0.2"]], [0.1, ["Funding: 0.1", "Funding 0.1"]], [-0.1, ["Volatility: -0.1", "Volatility -0.1"]]].each_with_index do |(v, label), i|
      y = 38 + i * row
      a, b = x0 + at * u, x0 + (at + v) * u
      s = v.positive? ? 1 : -1
      hw = d.s(20, 14)
      t = d.s(20, 18)
      d.shape([[a, y], [b - s * hw, y], [b, y + t / 2.0], [b - s * hw, y + t], [a, y + t]], v.positive? ? "u-o" : "u-a")
      if i < 2
        d.t((a + b - s * hw) / 2, y + t / 2 + 5, label, "t", :mid)
      else
        d.t([a, b].min - 8, y + t / 2 + 5, label, v.positive? ? "o-t" : "a-t", :end)
      end
      at += v
      d.line(b, y + t / 2, b, y + row + 2, "s-m thin") if i < 4
    end
    b = 38 + 5 * row
    d.line(x0 + u, 28, x0 + u, b + 4, "s-t dash")
    d.t(x0 + u, 18, ["The index: 1.0", "The index: 1.0"], "t", d.s(:mid, :end))
    [0, 1].each { |v| d.t(x0 + v * u, b + 20, v.zero? ? ["0: normal stress", "0: normal"] : "1", "m", v.zero? ? :start : :mid, :bold => false) }
    d.line(x0, 28, x0, b + 4, "s-m")
    b + 28
  end

  # the share of articles against its average
  DRAWINGS["economics/economic-policy-uncertainty"] = lambda do |d|
    wd = d.w - d.s(220, 80)
    x, y = d.axes(0, 16, wd, d.s(184, 162), [0, 10], [0.04, 0.24])
    v = [0.11, 0.13, 0.1, 0.12, 0.14, 0.11, 0.13, 0.12, 0.15, 0.22, 0.18]
    pts = v.each_with_index.map { |q, i| [x.(i), y.(q)] }
    d.path(d.poly(pts), "p-o", :width => 4)
    d.line(0, y.(0.12), wd, y.(0.12), "s-m dash")
    d.circle(wd, y.(0.18), 7, "o-t")
    d.t(wd + 14, y.(0.18) + 5, ["Now: 0.18, index 150", "Now: 0.18|150"], "o-t")
    d.t(wd + 14, y.(0.12) + 5, ["Average: 0.12, index 100", "0.12|100"], "m")
    d.t(0, y.(0.04) + 20, ["Scaled share of newspaper articles about policy uncertainty", "Share of newspaper articles"], "m", :start, :bold => false)
    y.(0.04) + 28
  end

  # articles in a hundred thousand cells
  DRAWINGS["economics/geopolitical-risk-index"] = lambda do |d|
    base, u, wd = d.s(212, 192), d.s(31, 28), d.s(190, 110)
    x1, x2 = d.s(190, 30), d.s(500, 190)
    [[x1, 4, "u-m"], [x2, 6, "u-o"]].each { |x, n, cls| n.times { |i| d.bar(x, base - (i + 1) * u + 1, wd, u - 2, cls, "0.01") } }
    d.line(x1, base - 4 * u, x2 + wd, base - 4 * u, "s-t dash")
    d.t(x1 + wd / 2, base + 22, ["Base period: 0.04, index 100", "Base: 100"], "m", :mid)
    d.t(x2 + wd / 2, base + 22, ["Now: 0.06, index 150", "Now: 150"], "o-t", :mid)
    d.t(x1 + wd / 2, base - 4 * u - 12, ["Share of the articles", "Share of articles"], "m", :mid)
    d.line(0, base, d.w, base, "l")
    base + 30
  end

  # a contract that rolls up to the price of today
  DRAWINGS["economics/backwardation"] = lambda do |d|
    wd = d.w - d.s(60, 10)
    x, y = d.axes(0, 28, wd, d.s(180, 158), [12, 0], [69, 82])
    pts = (0..24).map { |i| m = 12 - i / 2.0; [x.(m), y.(80 * Math.exp(-0.10536 * m / 12.0))] }
    d.shape(pts + [[wd, y.(72)], [0, y.(72)]], "f-a")
    d.path(d.poly(pts), "p-a", :width => 4)
    d.line(0, y.(72), wd, y.(72), "s-m dash")
    d.circle(7, y.(72), 7, "a-t")
    d.circle(wd - 7, y.(80), 7, "o-t")
    d.path("M#{x.(0.9)} #{y.(72) - 4}V#{y.(79.2) + 14}", "p-t", :width => 2)
    d.t(4, y.(72) + 26, ["Bought at 72", "Bought at 72"], "a-t")
    d.t(wd - 22, y.(80) - d.s(4, 6), ["Delivered at 80", "Delivered at 80"], "o-t", :end)
    d.t(x.(1.3), y.(74.6), ["8 earned when prices stand still", "8 earned"], "t", :end)
    d.t(0, y.(69) + 20, ["12 months to delivery", "12 months to go"], "m", :start, :bold => false)
    d.t(wd, y.(69) + 20, "Delivery", "m", :end, :bold => false)
    y.(69) + 28
  end

  # what holding the goods for a year adds to the price
  DRAWINGS["economics/cost-of-carry"] = lambda do |d|
    base, u = d.s(218, 198), d.s(20, 18)
    d.steps(base, u, [[0, 2, "u-m", "100", ["Price today", "Today"], "m"], [2, 6, "u-o", "+4%", ["Interest", "Interest"], "o-t"], [6, 8, "u-o", "+2%", ["Storage", "Storage"], "o-t"], [8, 7, "f-a f-more", "-1%", ["Having it at hand", "At hand"], "a-t"], [0, 7, "u-a", "105.1", ["Futures price", "Futures"], "a-t"]], :size => d.s(17, 13))
    slot = d.w / 5.0
    [0, 4].each { |i| x = i * slot + slot * 0.13; d.path("M#{x - 3} #{base - 5}l#{slot * 0.74 + 6} -5", "inner", :width => 3) }
    base + 30
  end

  # five points of interest, three of them for higher prices
  DRAWINGS["economics/real-and-nominal-interest-rates"] = lambda do |d|
    base, u, x, wd = d.s(218, 198), d.s(39, 35), d.s(290, 40), d.s(190, 124)
    d.bar(x, base - 5 * u, wd, 3 * u - 2, "u-m", "3%", :size => d.s(22, 18))
    d.bar(x, base - 2 * u, wd, 2 * u, "u-o", "2%", :size => d.s(22, 18))
    lx = x + wd + d.s(24, 14)
    d.t(lx, base - 3.5 * u + 5, ["Makes up for higher prices", "Higher prices"], "m")
    d.t(lx, base - u + 5, ["The real rate: what the saver gains", "The real rate"], "o-t")
    d.path("M#{x - 8} #{base}h-7V#{base - 5 * u}h7", "p-t", :width => 1.5)
    d.t(x - 22, base - 2.5 * u + 5, ["The rate on the account: 5%", "5%"], "t", :end)
    d.line(0, base, d.w, base, "l")
    base + 8
  end
end
