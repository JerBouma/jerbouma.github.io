# frozen_string_literal: true

# The drawings on the ratio pages. Every page has its own: d is the pen, d.s picks the wide or the
# narrow value, and each drawing returns its height.
module DocsIllustrations
  DRAWINGS ||= {}

  # --- Liquidity ---------------------------------------------------------------------------------

  DRAWINGS["ratios/quick-ratio"] = lambda do |d|
    d.rows(100, [["Quick assets: 50", "Quick assets: 50"], :t, [[20, :a, nil, ["Cash: 20", "20"]], [10, :v], [20, :g, nil, ["Receivables: 20", "20"]]], nil, ["Investments: 10", "Cash 20, short 10"]], [["Current liabilities", "Current liabilities"], :o, [[100, :o]]])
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

  DRAWINGS["ratios/working-capital"] = lambda do |d|
    d.rows(150, [["Current assets: 150", "Current assets: 150"], :a, [[100, :b], [50, :a, nil, ["Working capital: 50", "Left: 50"]]]], [["Current liabilities", "Current liabilities"], :o, [[100, :o]]])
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

  DRAWINGS["ratios/operating-cash-flow-sales-ratio"] = lambda do |d|
    d.donut(["Revenue|100", "Revenue|100"], [40, :o, ["Cash from operations: 40", "Cash: 40"]], [60, :a, ["Costs and unpaid invoices: 60", "The rest: 60"]])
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
      d.t((i + 0.5) * slot, top + h + 20, i.zero? ? ["This year", "Now"] : ["In #{i} year#{'s' if i > 1}", i == 1 ? "1 year" : i.to_s], i.zero? ? "a-t" : "m", :mid, :bold => i.zero?)
    end
    d.rect(pad - 6, y.(60), slot - 2 * pad + 12, top + h - y.(60) + 3, "d f-none", 6)
    d.t(pad - 6, y.(60) - 28, ["Cash flow: 60", "Cash flow: 60"], "o-t")
    d.t(pad - 6, y.(60) - 10, ["covers the 50 that is due", "Due: 50"], "m", :start, :bold => false)
    d.t(d.w, 16, ["Grey: due later, not in the ratio", "Grey: due later, not in the ratio"], "m", :end, :bold => false)
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  # a pie with the cash slice pulled out
  # --- Valuation ---------------------------------------------------------------------------------

  DRAWINGS["ratios/revenue-per-share-rps"] = lambda do |d|
    d.share(["Revenue: 50", "Revenue: 50"], [5, :a, nil, nil, 10], :tone => :a, :under => [["Ten shares with 5 of revenue each", "Ten shares, 5 each"], :o])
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
    d.t(0, top - 10, ["Price: 30 times the earnings of a year", "Price: 30 years of earnings"], "a-t")
    d.t(x.(d.s(8.2, 7.4)), y.(19), ["Earnings added up,|growing 15% a year", "Growing|15% a year"], "o-t", :end)
    d.t(x.(d.s(21, 19)), y.(d.s(16, 12)), ["Earnings added up, without growth", "No growth"], "m")
    [[12.2, "12 years", "o-t"], [30, "30 years", "m"]].each { |v, l, c| d.line(x.(v), top, x.(v), top + h, "s-m thin"); d.t(v == 30 ? d.w : x.(v), top + h + 20, l, c, v == 30 ? :end : :mid) }
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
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
    d.t(x.(2), y.(34), ["PEG above 2: expensive", "Expensive"], "o-t")
    d.t(x.(d.s(18, 15.5)), y.(5), ["PEG below 1: cheap", "Cheap"], "a-t")
    [0, 10, 20].each { |v| d.t(x.(v), top + h + 18, "#{v}%", "m", :mid, :bold => false) }
    [20, 40].each { |v| d.t(left - 8, y.(v) + 5, v.to_s, "m", :end, :bold => false) }
    d.t(d.w, top + h + d.s(18, 34), "Expected growth", "m", :end, :bold => false)
    d.t(0, 14, "Forward P/E", "m", :start, :bold => false)
    d.path("M#{x.(0)} #{top}L#{x.(0)} #{top + h}L#{x.(25)} #{top + h}", "p-m")
    top + h + d.s(26, 40)
  end

  DRAWINGS["ratios/price-to-book-ratio-pb"] = lambda do |d|
    d.stack(["Price: 60", "Price: 60"], [40, :o, ["Book value per share", "Book value"]], [20, :a, ["Price above the book value", "Price above the book value"]])
  end

  DRAWINGS["ratios/interest-debt-per-share"] = lambda do |d|
    d.share(["Debt and interest: 210", "Debt and interest: 210"], [180, :a, nil, ["Total debt: 180", "Debt: 180"]], [30, :o, nil, ["Interest: 30", "30"]], :under => [["100 shares with 2.1 each", "100 shares, 2.1 each"], :v])
  end

  DRAWINGS["ratios/composite-debt-issuance"] = lambda do |d|
    d.signed(["Total debt, by year (million)", "Total debt (million)"],[100.0, 104.0, 118.0, 115.0, 137.0, 150.0],[:o,:n,:n,:n,:n,:a],:labels=>[d.s("Five years ago", "5 ago"),"4","3","2","1",d.s("Today", "Now")])
  end

  DRAWINGS["ratios/composite-equity-issuance"] = lambda do |d|
    d.given(d.plot(["Market value and total return since five years ago", "Market value and return"],[-1.0, 61.0],[92.0, 192.0],[[:fill,[[0,100],[1,102.186],[2,104.34],[3,106.38],[4,108.23],[5,109.825],[6,111.116],[7,112.073],[8,112.693],[9,112.997],[10,113.028],[11,112.849],[12,112.537],[13,112.176],[14,111.854],[15,111.655],[16,111.654],[17,111.916],[18,112.491],[19,113.414],[20,114.699],[21,116.346],[22,118.332],[23,120.616],[24,123.138],[25,125.823],[26,128.579],[27,131.308],[28,133.907],[29,136.279],[30,138.339],[31,140.021],[32,141.286],[33,142.124],[34,142.558],[35,142.639],[36,142.443],[37,142.065],[38,141.611],[39,141.192],[40,140.914],[41,140.875],[42,141.157],[43,141.828],[44,142.932],[45,144.493],[46,146.512],[47,148.963],[48,151.799],[49,154.948],[50,158.314],[51,161.787],[52,165.243],[53,168.551],[54,171.589],[55,174.246],[56,176.435],[57,178.103],[58,179.231],[59,179.844],[60,180],[60,150],[59,150.326],[58,150.27],[57,149.778],[56,148.827],[55,147.428],[54,145.622],[53,143.479],[52,141.091],[51,138.561],[50,135.999],[49,133.512],[48,131.197],[47,129.138],[46,127.399],[45,126.027],[44,125.044],[43,124.456],[42,124.244],[41,124.373],[40,124.786],[39,125.413],[38,126.168],[37,126.957],[36,127.682],[35,128.247],[34,128.565],[33,128.564],[32,128.194],[31,127.433],[30,126.286],[29,124.784],[28,122.985],[27,120.965],[26,118.811],[25,116.618],[24,114.478],[23,112.474],[22,110.68],[21,109.154],[20,107.936],[19,107.051],[18,106.504],[17,106.281],[16,106.355],[15,106.68],[14,107.195],[13,107.831],[12,108.507],[11,109.14],[10,109.645],[9,109.949],[8,109.987],[7,109.714],[6,109.108],[5,108.169],[4,106.923],[3,105.414],[2,103.707],[1,101.876],[0,100]],:n],[:line,[[0,100],[1,102.186],[2,104.34],[3,106.38],[4,108.23],[5,109.825],[6,111.116],[7,112.073],[8,112.693],[9,112.997],[10,113.028],[11,112.849],[12,112.537],[13,112.176],[14,111.854],[15,111.655],[16,111.654],[17,111.916],[18,112.491],[19,113.414],[20,114.699],[21,116.346],[22,118.332],[23,120.616],[24,123.138],[25,125.823],[26,128.579],[27,131.308],[28,133.907],[29,136.279],[30,138.339],[31,140.021],[32,141.286],[33,142.124],[34,142.558],[35,142.639],[36,142.443],[37,142.065],[38,141.611],[39,141.192],[40,140.914],[41,140.875],[42,141.157],[43,141.828],[44,142.932],[45,144.493],[46,146.512],[47,148.963],[48,151.799],[49,154.948],[50,158.314],[51,161.787],[52,165.243],[53,168.551],[54,171.589],[55,174.246],[56,176.435],[57,178.103],[58,179.231],[59,179.844],[60,180]],:a],[:line,[[0,100],[1,101.876],[2,103.707],[3,105.414],[4,106.923],[5,108.169],[6,109.108],[7,109.714],[8,109.987],[9,109.949],[10,109.645],[11,109.14],[12,108.507],[13,107.831],[14,107.195],[15,106.68],[16,106.355],[17,106.281],[18,106.504],[19,107.051],[20,107.936],[21,109.154],[22,110.68],[23,112.474],[24,114.478],[25,116.618],[26,118.811],[27,120.965],[28,122.985],[29,124.784],[30,126.286],[31,127.433],[32,128.194],[33,128.564],[34,128.565],[35,128.247],[36,127.682],[37,126.957],[38,126.168],[39,125.413],[40,124.786],[41,124.373],[42,124.244],[43,124.456],[44,125.044],[45,126.027],[46,127.399],[47,129.138],[48,131.197],[49,133.512],[50,135.999],[51,138.561],[52,141.091],[53,143.479],[54,145.622],[55,147.428],[56,148.827],[57,149.778],[58,150.27],[59,150.326],[60,150]],:v],[:text,56,184,["Market value: 180", "Company 180"],:a,:end],[:text,60,d.s(130,121),["Total return: 150", "Holder 150"],:v,:end]],:ticks=>[[0,["Five years ago", "Start"]],[30,["Halfway", "Halfway"]],[60,["Today", "Today"]]]), [["Market value of the company at the start: 100", "Company at start: 100"],:o], [["Investment of a shareholder at the start: 100", "Holder at start: 100"],:g], [["Shaded: from new shares", "Shaded: from new shares"], :m])
  end

  DRAWINGS["ratios/dividend-events"] = lambda do |d|
    d.given(d.plot(["Dividend by month over three years", "Dividend, by month"],[0.0, 37.0],[0.0, 1.35],[[:bar,1,0,0.035,:n,0.3],[:bar,2,0,0.035,:n,0.3],[:bar,3,0,0.035,:n,0.3],[:bar,4,0,0.035,:n,0.3],[:bar,5,0,0.035,:n,0.3],[:bar,6,0,0.035,:n,0.3],[:bar,7,0,0.035,:n,0.3],[:bar,8,0,0.035,:n,0.3],[:bar,9,0,0.035,:n,0.3],[:bar,10,0,0.035,:n,0.3],[:bar,11,0,0.035,:n,0.3],[:bar,12,0,0.035,:o,0.3],[:bar,13,0,0.035,:o,0.3],[:bar,14,0,0.035,:o,0.3],[:bar,15,0,0.035,:o,0.3],[:bar,16,0,0.035,:o,0.3],[:bar,17,0,0.035,:o,0.3],[:bar,18,0,0.035,:o,0.3],[:bar,19,0,0.035,:o,0.3],[:bar,20,0,0.035,:o,0.3],[:bar,21,0,0.035,:o,0.3],[:bar,22,0,0.035,:o,0.3],[:bar,23,0,0.035,:o,0.3],[:bar,24,0,0.035,:o,0.3],[:bar,25,0,0.035,:o,0.3],[:bar,26,0,0.035,:o,0.3],[:bar,27,0,0.035,:o,0.3],[:bar,28,0,0.035,:o,0.3],[:bar,29,0,0.035,:o,0.3],[:bar,30,0,0.035,:o,0.3],[:bar,31,0,0.035,:o,0.3],[:bar,32,0,0.035,:o,0.3],[:bar,33,0,0.035,:o,0.3],[:bar,34,0,0.035,:o,0.3],[:bar,35,0,0.035,:o,0.3],[:bar,36,0,1,:a,0.34],[:fill,[[11.5,0],[35.5,0],[35.5,0.16],[11.5,0.16]],:p],[:text,23.5,0.26,["24 months without a dividend", "24 months without"],:o,:mid],[:text,35.2,1.08,["First dividend", "First"],:a,:end]],:ticks=>[[1,["Month 1", "1"]],[18,["18", "18"]],[36,["36", "36"]]]), [["Paid this month: 1", "Paid now: 1"],:a], [["Paid in the 24 months before: 0", "Paid before: 0"],:o])
  end

  DRAWINGS["ratios/dividend-omission"] = lambda do |d|
    d.given(d.plot(["Dividend by month over a year", "Dividend, by month"],[0.3, 13.2],[0.0, 1.35],[[:bar,1,0,0.8,:n,0.36],[:bar,4,0,0.8,:n,0.36],[:bar,7,0,0.8,:n,0.36],[:line,[[9.64,0],[9.64,0.8],[10.36,0.8],[10.36,0]],:a,true],[:text,10,0.95,["Expected, not paid", "Missing"],:a,:mid]],:ticks=>[[1,["Month 1", "1"]],[4,["4", "4"]],[7,["7", "7"]],[10,["10", "10"]],[12.6,["13", "13"]]]), [["Expected this month: 1", "Expected: 1"],:a], [["Paid: 0", "Paid: 0"],:o])
  end

  DRAWINGS["ratios/expected-dividend-month"] = lambda do |d|
    d.given(d.signed(["Months since the last dividend", "Months since the last dividend"],[0.0, 1.0, 2.0, 3.0, 1.0, 2.0, 3.0],[:n,:n,:n,:a,:n,:n,:a],:labels=>[d.s("Jan", "J"),d.s("Feb", "F"),d.s("Mar", "M"),d.s("Apr", "A"),d.s("May", "M"),d.s("Jun", "J"),d.s("Jul", "J")]), [["Months between dividends: 3", "Between dividends: 3"],:o])
  end

  DRAWINGS["ratios/expected-dividend-yield"] = lambda do |d|
    d.given(d.plot(["Share price, with the days on which a dividend was paid", "Share price, with dividends"],[-1.0, 62.0],[92.88, 105.14],[[:line,[[0,98.291],[1,97.39],[2,98.396],[3,97.429],[4,95.878],[5,96.517],[6,97.324],[7,96.52],[8,96.061],[9,98.613],[10,97.748],[11,97.342],[12,98.453],[13,99.174],[14,100.675],[15,101.461],[16,101.144],[17,101.3],[18,100.855],[19,101.63],[20,102.138],[21,101.08],[22,101.566],[23,100.879],[24,100.994],[25,100.701],[26,101.006],[27,98.72],[28,99.17],[29,97.939],[30,99.044],[31,98.029],[32,97.613],[33,97.024],[34,97.306],[35,98.309],[36,98.551],[37,98.581],[38,98.779],[39,98.735],[40,98.834],[41,98.22],[42,98.149],[43,99.524],[44,100.58],[45,99.096],[46,98.956],[47,99.191],[48,98.771],[49,98.235],[50,98.25],[51,99.214],[52,100.239],[53,100.345],[54,101.167],[55,101.147],[56,101.57],[57,101.449],[58,100.137],[59,99.591],[60,100]],:m],[:dot,3,97.429,:o],[:dot,22,101.566,:o],[:dot,41,98.22,:o],[:dot,60,100,:a]],:ticks=>[[3,["Month 1", "1"]],[22,["Month 4", "4"]],[41,["Month 7", "7"]],[60,["Month 10", "10"]]],:xname=>"Month"), [["Orange dots: dividends of 0.50 paid", "Orange: dividends of 0.50"],:o,:dot], [["Blue dot: this month, one dividend expected", "Blue: expected now"],:a,:dot], ["Share price",:m,:line], ["Share price: 100", :v])
  end

  DRAWINGS["ratios/firm-age"] = lambda do |d|
    d.ruler(["Years on the stock exchange","Years on the exchange"],2003,2028,[[2005,:o,["First trade: end of 2005","2005"]],[2025,:a,["End of 2025","2025"]]],:spans=>[[2005,2025,:n,["7,305 days","7,305 days"]]],:ends=>false)
  end

  DRAWINGS["ratios/market-cap-to-gdp"] = lambda do |d|
    d.rows(40,[["Market value of the companies: 30 trillion", "Market value: 30 trillion"],:a,[[12,:a,nil,["Largest company: 12", "1st: 12"]],[10,:a,nil,["Second: 10", "2nd: 10"]],[8,:a,nil,["Third: 8", "3rd: 8"]]]],[["GDP of the country: 40 trillion", "GDP: 40 trillion"],:o,[[40,:o,nil,["40", "40"]]]])
  end

  DRAWINGS["ratios/net-share-issuance"] = lambda do |d|
    d.signed(["Shares outstanding, by year (million)", "Shares, by year (million)"],[112.0, 108.0, 104.0, 100.0, 96.0],[:n,:n,:n,:o,:a],:labels=>[d.s("Year 1", "1"),"2","3","4",d.s("Year 5", "5")],:high=>d.s(170, 150))
  end

  DRAWINGS["ratios/recent-ipo-indicator"] = lambda do |d|
    d.ruler(["Years since the first trading day","Years since the first trade"],0,5,[[2.5,:a,["This company: 2.5","2.5"]]],:spans=>[[0.5,3,:n,["0.5 to 3 years: counts as recent","0.5 to 3: recent"]]])
  end

  # the last four quarters, one of each season
  DRAWINGS["ratios/trailing-twelve-months"] = lambda do |d|
    tones = [:n, :n, :n, :n, :a, :o, :v, :g]
    bars = [24, 22, 23, 35, 26, 24, 25, 39].each_with_index.flat_map { |v, i| [[:bar, i + 1, 0, v, tones[i], 0.36], [:text, i + 1, v + 1.2, v.to_s, tones[i]]] }
    d.given(d.plot(["Revenue per quarter", "Revenue per quarter"], [0.4, 8.6], [0, 54],
                   [*bars, [:line, [[4.64, 46], [4.64, 48], [8.36, 48], [8.36, 46]], :m], [:text, 6.5, 50, ["Trailing twelve months: 114", "Last four: 114"], :m]],
                   :ticks => (1..8).map { |i| [i, ["Q#{(i - 1) % 4 + 1}", "Q#{(i - 1) % 4 + 1}"]] }, :high => d.s(210, 200)))
  end
end
