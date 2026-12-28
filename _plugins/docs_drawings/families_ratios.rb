# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/dividend-payout-ratio"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [40, :o, ["Dividends", "Dividends"]], [60, :n, ["Kept in the company", "Kept"]], :tone => :a)
  end

  DRAWINGS["ratios/total-payout-ratio"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [40, :o, ["Dividends", "Dividends"]], [30, :v, ["Share buybacks", "Buybacks"]], [30, :n, ["Kept in the company", "Kept"]], :tone => :a)
  end

  DRAWINGS["ratios/asset-turnover-ratio"] = lambda do |d|
    d.rows(300, ["Assets: 200", :a, [[200, :a, nil, "200"]]], ["Sales in the year: 300", :o, [[200, :o, nil, ["200, once the assets", "200, once"]], [100, :o, nil, ["100, half of the assets", "100, half"]]]])
  end

  DRAWINGS["ratios/accounts-payables-turnover-ratio"] = lambda do |d|
    d.rows(300, ["Owed to suppliers: 60", :a, [[60, :a, nil, "60"]]], ["Bought in the year: 300", :o, [[60, :o, nil, "60", 5]]])
  end

  DRAWINGS["ratios/asset-coverage-ratio"] = lambda do |d|
    d.flow([350, :a, ["Total assets", "Assets"]], [-30, :v, ["Goodwill", "Goodw."]], [-20, :g, ["Intangibles", "Other"]], [-140, :y, ["Due within a year", "Due"]], [40, :e, ["Short-term debt", "Short"]], [nil, :m, ["Left for debt", "Left"]], [100, :o, ["Total debt", "Debt"], :new])
  end

  DRAWINGS["ratios/capex-per-share"] = lambda do |d|
    d.rows(20, ["Capital expenditure: 20", :a, [[20, :a, nil, "20"]]], ["10 shares, 2 for each", :o, [[2, :o, nil, "2", 10]]])
  end

  DRAWINGS["ratios/abnormal-capital-investment"] = lambda do |d|
    base, u = d.s(200, 180), d.s(12, 10.6)
    d.cols(base, u, [[10, "u-a", "10%", ["3 years ago", "3 yrs ago"], "m"], [10, "u-a", "10%", ["2 years ago", "2 yrs ago"], "m"], [10, "u-a", "10%", ["Last year", "Last year"], "m"], [15, "p-m f-none", nil, ["This year", "This year"], "o-t"]])
    slot = d.w / 4.0
    x = 3 * slot + slot * 0.14
    d.bar(x, base - 10 * u, slot * 0.72, 10 * u, "f-o f-more", "10%", :size => d.s(17, 14))
    d.bar(x, base - 15 * u, slot * 0.72, 5 * u - 2, "u-o", "+5%", :size => d.s(17, 14))
    d.line(0, base - 10 * u - 1, d.w, base - 10 * u - 1, "s-m dash")
    d.line(0, base, d.w, base, "l")
    d.given(base + 30, ["The usual 10% of sales", :m, :dash], ["This year: 15%, so 5% extra", :o, :bar])
  end

  DRAWINGS["ratios/asset-liquidity"] = lambda do |d|
    d.given(d.haircut(["Together worth 55 of the 100 on the books", "Worth 55 of the 100"], [[20, 20, :a, ["Cash", "Cash"], "100%"], [20, 15, :o, ["Other current assets", "Current"], "75%"], [40, 20, :v, ["Fixed assets", "Fixed"], "50%"], [20, 0, :g, ["Goodwill", "Goodwill"], "0%"]]), ["Dashed box: book value of each asset", :m], ["Coloured: what a sale would fetch", :a, :bar])
  end

  DRAWINGS["ratios/asset-tangibility"] = lambda do |d|
    d.given(d.haircut(["Together 66.6 of the 100 on the books", "Together 66.6 of the 100"], [[20, 20, :a, ["Cash", "Cash"], "100%"], [20, 14.3, :o, ["Receivables", "Owed"], "71.5%"], [20, 10.9, :v, ["Inventory", "Inventory"], "54.7%"], [40, 21.4, :g, ["Fixed assets", "Fixed"], "53.5%"]]), ["Dashed box: book value of each asset", :m], ["Coloured: the part lenders count", :a, :bar])
  end

  DRAWINGS["ratios/ball-operating-profitability"] = lambda do |d|
    d.flow([100, :a, ["Revenue: 100", "Sales"]], [-40, :o, ["Goods sold: 40", "Goods"]], [-25, :v, ["Staff and overheads: 25", "Overheads"]], [nil, :m, ["Profit: 35", "Profit"]], [100, :e, ["Divided by assets: 100", "Assets"], :new])
  end

  DRAWINGS["ratios/book-value-per-share"] = lambda do |d|
    d.given(d.zoom(["Shareholder equity: 35", "Equity: 35"], :a, [30, :a, nil, ["For the ordinary shares: 30", "Ordinary: 30"]], [5, :v, nil, ["Preferred: 5", "5"]], [[3, :o, ["Ten shares with 3 of book value each", "Ten shares, 3 each"], nil, 10]]), ["Ordinary shares, 30", :a, :bar], ["Preferred shares, 5", :v, :bar])
  end

  DRAWINGS["ratios/buyback-yield"] = lambda do |d|
    d.given(d.zoom(["Market value: 1,000", "Market value: 1,000"], :a, [40, :o], [960, :a, nil, ["The rest: 960", "The rest: 960"]], [[30, :o, ["Net: 3% of the market value", "Net: 3% of 1,000"]], [10, :v, ["Replaced by new shares", "New shares"]]]), ["Shares bought back, 40", :o, :bar], ["New shares issued, 10", :v, :bar])
  end

  DRAWINGS["ratios/capex-to-depreciation"] = lambda do |d|
    d.given(d.flow([200, :m, ["Start of year: 200", "Start"]], [-50, :a, ["Lost to depreciation: 50", "Depreciation"]], [75, :o, ["New capex: 75", "Capex"]], [nil, :m, ["End of year: 225", "End"]]), ["Capex 75 divided by depreciation 50 = 1.5", :o, nil])
  end

  DRAWINGS["ratios/cash-based-operating-profitability"] = lambda do |d|
    d.given(d.flow([100, :a, ["Revenue: 100", "Sales"]], [-75, :o, ["Costs: 75", "Costs"]], [-6, :v, ["Not collected: 6", "Not yet"]], [4, :g, ["Unpaid bills: 4", "Bills"]], [nil, :m, ["Cash profit: 23", "Cash"]]), ["Divided by the assets at the start: 115", :y, nil])
  end

  DRAWINGS["ratios/cash-conversion-efficiency"] = lambda do |d|
    d.share(["Revenue: 100", "Revenue: 100"], [40, :o, ["Operating cash: 40", "Cash: 40"]], [60, :b, ["Not turned into cash yet: 60", "Not cash: 60"]])
  end

  DRAWINGS["ratios/cash-interest-coverage"] = lambda do |d|
    y = d.rows(100, [["Cash before interest and tax: 100", "Cash before both: 100"], :t, [[60, :o, nil, ["From operations: 60", "Operations: 60"]], [20, :a, nil, ["Interest, added back: 20", "Interest: 20"]], [20, :v, nil, ["Taxes, added back: 20", "Taxes: 20"]]]], [["Interest paid: 20", "Interest: 20"], :a, [[20, :a]], 100])
    d.given(y, ["Empty box: room for five interests of 20", :m, nil])
  end

  DRAWINGS["ratios/cash-per-share"] = lambda do |d|
    d.share(["Cash and investments: 15", "Together: 15"], [10, :a, nil, ["Cash: 10", "Cash: 10"]], [5, :v, nil, ["Short-term investments: 5", "Short-term: 5"]], :under => [["Ten shares with 1.5 each", "Ten shares, 1.5 each"], :o])
  end

  DRAWINGS["ratios/average-age-of-fixed-assets"] = lambda do |d|
    d.given(d.flow(*(1..6).map { |i| [10, :a, "Year #{i}"] }, [nil, :m, ["So far: 60", "So far"]]), ["Written off so far: 60", :a, :bar], ["Written off each year: 10", :o])
  end

  DRAWINGS["ratios/cyclically-adjusted-p-e-ratio-cape"] = lambda do |d|
    d.given(d.signed(["Earnings per share in the prices of today, over ten years", "Real earnings per share"], [1.8, 2.1, 2.4, 0.6, 1.2, 2.2, 2.5, 1.4, 2.8, 3.0], :o, :labels => [d.s("Year 1", "1"), "2", "3", "4", "5", "6", "7", "8", "9", "10"], :levels => [[2, :o, ["Average: 2", "2"], :start]], :show => false), ["Bars: real earnings per share, years 1 to 10", :o, :bar], ["Their average, 2", :o, :dash], ["Share price: 60, so 60 divided by 2 = 30 times", :a, nil], ["Averaged over 10 years", :v])
  end

  DRAWINGS["ratios/days-of-accounts-payable-outstanding"] = lambda do |d|
    d.given(d.plot(["Goods bought since the start of the year", "Goods bought so far"], [0, 365], [0, 400], [[:line, [[0, 0], [365, 365]], :a], [:fill, [[305, 0], [305, 305], [365, 365], [365, 0]], :o], [:gap, 365, 305, 365, :o], [:line, [[305, 305], [365, 305]], :o, true], [:text, 300, 345, ["Last 60 days: not paid yet", "Last 60 days: unpaid"], :o, :end], [:text, 215, 80, ["Goods already paid for", "Already paid for"], :a], [:dot, 365, 365, :a, ["Bought: 365", "365"], :up], [:text, 4, 390, ["Goods bought so far, 1 a day", "Goods bought so far"], :m, :start]], :ticks => [[0, "0"], [305, ["Day 305", "305"]], [365, ["Day 365", "365"]]], :xname => "Day of the year"), ["Days in the year: 365", :g])
  end

  DRAWINGS["ratios/cash-productivity"] = lambda do |d|
    d.flow([500, :o, ["Market value: 500", "Market"]], [100, :v, ["Plus long-term debt: 100", "Debt"]], [-400, :g, ["Less total assets: 400", "Assets"]], [nil, :m, ["Left over: 200", "Left"]], [50, :a, ["Cash: 50, the divisor", "Cash"], :new])
  end

  DRAWINGS["ratios/cash-return-on-assets-croa"] = lambda do |d|
    a = d.s(224, 176)
    x = d.s(230, 0)
    top = 8
    d.rect(x, top, a, a * 0.25 - 2, "f-a f-more", 3)
    d.t(x + a / 2, top + a * 0.125 + 5, ["Stock and cash: 25", "Stock: 25"], "t", :mid)
    d.rect(x, top + a * 0.25, a * 0.62 - 2, a * 0.75, "u-a", 3)
    d.t(x + a * 0.31, top + a * 0.62, ["Buildings: 46", "Buildings|46"], "t", :mid)
    d.rect(x + a * 0.62, top + a * 0.25, a * 0.38, a * 0.75, "u-a", 3)
    d.t(x + a * 0.81, top + a * 0.62, ["Fleet: 29", "Fleet|29"], "t", :mid)
    s = a * Math.sqrt(0.2)
    bx = x + a + d.s(110, 44)
    d.rect(bx, top + a - s, s, s, "u-o", 3)
    d.t(bx + s / 2, top + a - s / 2 + 6, "20", "t", :mid, :size => d.s(20, 16))
    d.t(bx, top + a - s - d.s(12, 28), ["Cash from operations: 20", "Cash|20"], "o-t")
    d.t(bx, top + a + 16, ["Squares to the same scale", "Same scale"], "m", :start, :bold => false)
    d.t(x, top + a + 16, ["Assets: 100 in all", "Assets: 100"], "m", :start, :bold => false)
    top + a + 26
  end

  DRAWINGS["ratios/cash-to-assets-ratio"] = lambda do |d|
    r = d.s(118, 92)
    cx, cy = d.s(d.w / 2.0, 116), r + 24
    from = 0.05
    [[20, "u-o", ["Cash and short-term investments: 20", "Cash: 20"]], [15, "u-a", ["Receivables: 15", "Receivables: 15"]], [20, "f-a f-more", ["Inventory: 20", "Inventory: 20"]], [45, "u-a", ["Buildings and machines: 45", "Fixed: 45"]]].each_with_index do |(v, cls, label), i|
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
    d.given(cy + r + 28, ["Cash and short-term investments, 20", :o, :bar], ["Whole circle: total assets of 100", :m, nil])
  end

  DRAWINGS["ratios/cash-turnover-ratio"] = lambda do |d|
    d.rows(100, [["Average cash: 20", "Cash: 20"], :a, [[20, :a]]], [["Revenue of the year: 100", "Revenue: 100"], :o, [[20, :o, nil, nil, 5]]])
  end

  DRAWINGS["ratios/current-ratio"] = lambda do |d|
    d.pillars(["Current assets: 150", :a, [[60, :b, nil, "Stock 60"], [50, :a, nil, "Owed 50"], [40, :a, nil, "Cash 40"]]], ["Due within a year: 100", :o, [[100, :o, nil, "Due 100"]]], line_at: 100)
  end

  DRAWINGS["ratios/debt-service-coverage-ratio"] = lambda do |d|
    d.given(d.rows(100, [["Earned before interest and depreciation: 100", "Earned: 100"], :t, [[80, :a, nil, ["Operating income: 80", "Income: 80"]], [20, :v, nil, ["Depreciation: 20", "Depr."]]]], [["Due to the lenders this year: 50", "Due: 50"], :t, [[20, :o, nil, ["Interest: 20", "Interest"]], [30, :g, nil, ["Short-term debt repaid: 30", "Repaid: 30"]]], 100]), ["Depreciation, 20", :v, :bar], ["Dashed box: the rest of the 100 earned, room for 50 more", :m, nil], ["Debt due within 1 year", :y])
  end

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
    d.t(12, y.(25), ["Debt: 50, the same all the time", "Debt: 50"], "t")
    d.circle(w - (d.big? ? 0 : 5), y.(100), 6, "a-t")
    d.t(d.s(w + 14, w), d.s(y.(100) + 5, y.(68)), ["Market value now: 100", "Now: 100"], "a-t", d.s(:start, :end))
    d.t(d.s(12, 0), 16, ["Market value at the start: 150", "Start: 150"], "m")
    d.line(0, top + h, w, top + h, "l")
    top + h + 6
  end

  DRAWINGS["ratios/defensive-interval-ratio"] = lambda do |d|
    d.rows(180, [["Quick assets: 180", "Quick assets: 180"], :t, [[100, :a, nil, ["Cash: 100", "Cash: 100"]], [40, :v, nil, ["Short-term investments: 40", "Investments: 40"]], [40, :g, nil, ["Receivables: 40", "Receivables: 40"]]]], [["Daily cash costs: 20 a day", "Costs: 20 a day"], :o, [[20, :o, nil, nil, 9]]])
  end

  DRAWINGS["ratios/dirty-surplus"] = lambda do |d|
    d.given(d.flow([40, :o, ["Net income: 40", "Profit"]], [-10, :v, ["Dividends paid: 10", "Dividends"]], [5, :g, ["Shares issued: 5", "Issued"]], [-15, :y, ["Buybacks: 15", "Buyback"]], [10, :n, ["Other changes: 10", "Other"]], [nil, :a, ["Rise: 30", "Equity"]]), ["Divided by the equity a year ago: 200", :e, nil])
  end

  DRAWINGS["ratios/discretionary-cash-flow-to-debt"] = lambda do |d|
    d.given(d.flow([100, :b, ["Operating cash: 100", "Cash"]], [-40, :m, ["Capital spending: 40", "Capex"]], [-20, :m, ["Dividends paid: 20", "Dividends"]], [-10, :m, ["Buybacks: 10", "Buybacks"]], [nil, :o, ["Left for debt: 30", "Left"]], [150, :a, ["Debt: 150", "Debt"], :new]), ["Divided by the debt of 150: 30 is 20%", :a, nil])
  end

  DRAWINGS["ratios/dividend-adjusted-peg-ratio-pegy"] = lambda do |d|
    y = d.rows(36, [["Price to earnings: 36", "Price: 36"], :a, [[36, :a]]], [["Growth of 10 and dividend yield of 2, three times", "Growth 10, yield 2"], :o, [[10, :o], [2, :v], [10, :o], [2, :v], [10, :o], [2, :v]]])
    d.given(y, ["Growth, 10 each time", :o, :bar], ["Dividend yield, 2", :v, :bar])
  end

  DRAWINGS["ratios/dividend-streak"] = lambda do |d|
    d.given(d.signed(["Dividend per share, by year", "Dividend per share"], [1.0, 0.7, 0.8, 0.95, 1.05, 1.2, 1.3], [:n, :n, :v, :v, :v, :v, :o], :labels => [d.s("Year 1", "1"), "2", "3", "4", "5", "6", d.s("Year 7", "7")]), ["Rises that made the streak of 4", :v, :bar], ["This year's rise, a streak of 5", :o, :bar], ["Before the streak", :n, :bar], ["Streak a year ago: 4", :a])
  end

  DRAWINGS["ratios/dividend-yield"] = lambda do |d|
    d.given(d.grid([4, :o, ["Dividends paid: 4", "Paid 4"]], [96, :a, ["Rest of the price: 96", "Rest 96"]]), ["Whole grid: the share price of 100", :m, nil])
  end

  DRAWINGS["ratios/earnings-per-share-eps"] = lambda do |d|
    d.given(d.zoom(["Net income: 52", "Net income: 52"], :a, [50, :a, nil, ["For the ordinary shares: 50", "Ordinary: 50"]], [2, :v, nil, ["Preferred: 2", "2"]], [[5, :o, ["Ten shares with 5 of profit each", "Ten shares, 5 each"], nil, 10]]), ["Profit for the ordinary shares, 50", :a, :bar], ["Preferred dividends, 2", :v, :bar])
  end

  DRAWINGS["ratios/ebitda-interest-coverage"] = lambda do |d|
    y = d.rows(90, [["EBITDA, income plus depreciation: 90", "EBITDA: 90"], :t, [[70, :a, nil, ["Operating income: 70", "Income: 70"]], [20, :v, nil, ["Depreciation: 20", "Depr."]]]], [["Interest paid: 10", "Interest: 10"], :o, [[10, :o, nil, ["Interest: 10", "Interest"]]], 90])
    d.given(y, ["Depreciation, 20", :v, :bar], ["Interest, 10", :o, :bar], ["Dashed box: the rest of the 90, 8 more interests", :m, nil])
  end

  DRAWINGS["ratios/ebitda-margin"] = lambda do |d|
    d.given(d.stack(["Revenue: 100", "Revenue: 100"], [70, :b, ["Costs paid in cash: 70", "Costs"]], [10, :a, ["Depreciation: 10", "Depreciation"]], [20, :o, ["Operating income: 20", "Income"]]), ["Blue and orange together: EBITDA of 30", :a, nil])
  end

  DRAWINGS["ratios/ebitda-minus-capex-interest-coverage"] = lambda do |d|
    d.flow([110, :a, ["Operating income: 110", "Income"]], [40, :v, ["Depreciation: 40", "Depreciation"]], [-80, :g, ["Capital expenditure: 80", "Capex"]], [nil, :m, ["Left: 70", "Left"]], [10, :o, ["Interest: 10", "Interest"], :new])
  end

  DRAWINGS["ratios/effective-tax-rate"] = lambda do |d|
    y = d.rows(100, [["Income before tax: 100", "Income: 100"], :t, [[60, :a, nil, ["Earned at home: 60", "Home 60"]], [40, :o, nil, ["Earned abroad: 40", "Abroad 40"]]]], [["Tax paid: 21", "Tax: 21"], :t, [[15, :a, nil, ["25% of 60 = 15", "15"]], [6, :o, nil, ["15% of 40 = 6", "6"]]]])
    d.given(y, ["At home, taxed at 25%", :a, :bar], ["Abroad, taxed at 15%", :o, :bar])
  end

  DRAWINGS["ratios/enterprise-book-to-price"] = lambda do |d|
    y = d.rows(500, [["Book value, net debt counted: 200", "Book value: 200"], :t, [[100, :a, nil, ["Equity: 100", "Equity"]], [100, :o, nil, ["Net debt: 100", "Debt"]]]], [["Market value, net debt counted: 500", "Market value: 500"], :t, [[400, :v, nil, ["Market value of shares: 400", "Shares 400"]], [100, :o, nil, ["Net debt: 100", "Debt"]]]])
    d.given(y, ["Net debt, counted on both sides", :o, :bar])
  end

  DRAWINGS["ratios/equity-multiplier"] = lambda do |d|
    y = d.rows(200, [["Assets: 200", "Assets: 200"], :a, [[100, :a, nil, nil, 2]]], [["Equity: 100, the shareholders' part", "Equity: 100"], :o, [[100, :o, nil, ["Equity: 100", "Equity"]]], 200])
    d.given(y, ["Dashed box: liabilities, 100", :m, nil])
  end

  DRAWINGS["ratios/ev-to-ebit"] = lambda do |d|
    d.series(["Each column: the EBIT of all the years so far", "EBIT added up: 500 at year 10"], (1..10).map { |i| [50 * i, i == 10 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] })
  end

  DRAWINGS["ratios/ev-to-ebitda-ratio"] = lambda do |d|
    d.series(["Each column: the EBITDA of all the years so far", "EBITDA added up: 120 at year 10"], (1..10).map { |i| [12 * i, i == 10 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] })
  end

  DRAWINGS["ratios/factor-analysis"] = lambda do |d|
    d.given(d.plot(["Rank of six stocks by their return afterwards, for each rank by score", "Rank by return and by score"], [0.4, 6.6], [0.3, 6.7], [[:line, [[0.6, 0.6], [6.4, 6.4]], :n, true], [:dots, [2, 1, 3, 5, 4, 6].each_with_index.map { |r, i| [i + 1, r] }, :a], [:text, 0.5, 6.4, ["Rank by return", "Return"], :m, :start]], ticks: [[1, ["Lowest score", "Lowest"]], [6, ["Highest score", "Highest"]]], xname: "Rank by score"), [["Each dot: one stock, its rank by score and by return", "Each dot: a stock"], :a, :dot], [["Dashed line: the same rank by both", "Dashed: same rank"], :n, nil], ["Rank by return: 2, 1, 3, 5, 4, 6", :o])
  end

  DRAWINGS["ratios/factor-portfolios"] = lambda do |d|
    d.given(d.signed(["Return of five portfolios, from low to high on a ratio", "Return of five portfolios"], [0.2, 0.6, 0.9, 1.3, 1.9], [:n, :n, :n, :n, :m], unit: "%", labels: [d.s("Lowest fifth", "Low"), "2", "3", "4", d.s("Highest fifth", "High")]), ["Each bar: the return of one portfolio, in %", :n, nil], ["Highest fifth: three stocks", :m, nil], ["Weights: 50%, 30% and 20%", :a], ["Their returns: 4%, 1% and -2%", :o])
  end

  DRAWINGS["ratios/fixed-asset-turnover"] = lambda do |d|
    y = d.rows(280, [["Property, plant and equipment: 200", "Plant: 200"], :a, [[200, :a]]], [["Revenue of the year: 280", "Revenue: 280"], :o, [[280, :o]]])
    d.given(y, ["Fixed assets, on average", :a, :bar], ["Revenue in the year", :o, :bar])
  end

  DRAWINGS["ratios/forward-price-to-earnings-ratio-forward-pe"] = lambda do |d|
    y = d.rows(200, [["Last year's earnings of 8: price in 25 blocks", "Last year: 25 blocks"], :a, [[8, :a, nil, nil, 25]]], [["Expected earnings of 10: price in 20 blocks", "Expected: 20 blocks"], :o, [[10, :o, nil, nil, 20]]])
    d.given(y, ["A year of 8, last year's earnings", :a, :bar], ["A year of 10, the expected earnings", :o, :bar])
  end

  DRAWINGS["ratios/free-cash-flow-margin"] = lambda do |d|
    d.given(d.flow([100, :a, ["Revenue: 100", "Revenue"]], [-45, :m, ["Operating costs: 45", "Operating"]], [-12, :m, ["Investments: 12", "Investments"]], [-8, :m, ["Tax: 8", "Tax"]], [nil, :o, ["Free cash flow: 35", "Free cash"]]), ["Free cash flow divided by revenue: 35 of 100", :o, nil])
  end

  DRAWINGS["ratios/free-operating-cash-flow-to-debt-ratio"] = lambda do |d|
    y = d.rows(120, [["Total debt: 120", "Debt: 120"], :a, [[120, :a]]], [["Free operating cash flow: 100 less 40 = 60", "Free cash: 60"], :o, [[60, :o]], 120])
    d.given(y, ["Dashed box: the 60 of debt not covered", :m, nil])
  end

  DRAWINGS["ratios/gross-debt-to-ebitda-ratio"] = lambda do |d|
    y = d.rows(300, [["Total debt: 300", "Debt: 300"], :o, [[300, :o]]], [["EBITDA of the year: 100", "EBITDA: 100"], :a, [[100, :a], [100, :a], [100, :a]]])
    d.given(y, ["Each blue block: EBITDA of 100", :a, :bar])
  end

  DRAWINGS["ratios/market-capitalization"] = lambda do |d|
    x, top, w, h = d.s(120, 44), 30, d.s(480, 220), d.s(180, 156)
    s = w / 10.0
    d.rect(x, top, w, h, "f-o", 0)
    10.times { |i| d.rect(x + i * s + 1.5, top, s - 3, h, "u-o", 2) }
    d.path("M#{x - 10} #{top}h-7V#{top + h}h7", "p-o")
    d.t(x - d.s(28, 22), top + h / 2 + 5, ["Price: 50", "50"], "o-t", :end)
    d.path("M#{x} #{top + h + 8}v7H#{x + w}v-7", "p-a")
    d.t(x + w / 2, top + h + 34, ["10 shares", "10 shares"], "a-t", :mid)
    d.t(x + w / 2, top + h / 2 + 8, "500", "t", :mid, :size => d.s(38, 28))
    d.given(top + h + 42, ["All shares, 10 times 50", :o, :bar])
  end

  DRAWINGS["ratios/net-debt-financing"] = lambda do |d|
    d.raised([20, :n, "Shares issued", "Issued"], [-50, :n, "Shares bought back", "Buybacks"], [-30, :n, "Dividends paid", "Dividends"], [40, :o, "Money borrowed", "Borrowed"], [-30, :o, "Loans repaid", "Repaid"], :net => [[["From lenders: 10", "Loans: 10"], :o], [["Grey: shares and dividends, not counted here", "Grey: not counted"], :n]])
  end

  DRAWINGS["ratios/net-debt-to-price"] = lambda do |d|
    y = d.rows(200, [["Market value: 200", "Market value: 200"], :a, [[50, :a, nil, nil, 4]]], [["Net debt: 50", "Net debt: 50"], :o, [[50, :o]], 200])
    d.given(y, ["Blue blocks: the market value, four of 50", :a, :bar], ["Dashed box: the rest of the market value", :m, nil])
  end

  DRAWINGS["ratios/net-equity-financing"] = lambda do |d|
    d.raised([20, :a, "Shares issued", "Issued"], [-50, :a, "Shares bought back", "Buybacks"], [-30, :a, "Dividends paid", "Dividends"], [40, :n, "Money borrowed", "Borrowed"], [-30, :n, "Loans repaid", "Repaid"], :net => [[["From shareholders: -60", "Shares: -60"], :a], [["Grey: borrowing, not counted here", "Grey: not counted"], :n]])
  end

  DRAWINGS["ratios/net-external-financing"] = lambda do |d|
    d.raised([20, :a, "Shares issued", "Issued"], [-50, :a, "Shares bought back", "Buybacks"], [-30, :a, "Dividends paid", "Dividends"], [40, :o, "Money borrowed", "Borrowed"], [-30, :o, "Loans repaid", "Repaid"], :net => [[["From shareholders: -60", "Shares: -60"], :a], [["From lenders: 10", "Loans: 10"], :o]])
  end

  DRAWINGS["ratios/net-net-working-capital-per-share"] = lambda do |d|
    d.given(d.flow([100, :b, ["Cash: 100", "Cash"]], [60, :b, ["75% of unpaid invoices: 60", "Invoices"]], [30, :b, ["Half of the stock: 30", "Stock"]], [-70, :n, ["All debts: 70", "Debts"]], [nil, :a, ["Left: 120", "Left"]]), ["Divided by 10 shares: 12 each", :o, nil])
  end

  DRAWINGS["ratios/net-operating-assets"] = lambda do |d|
    d.flow([80, :a, ["Operating assets: 80", "Assets"]], [-30, :o, ["Operating liabilities: 30", "Liabilities"]], [nil, :m, ["Net operating assets: 50", "Net"]], [100, :g, ["All assets, to compare: 100", "All assets"], :new])
  end

  DRAWINGS["ratios/net-profit-margin"] = lambda do |d|
    d.given(d.flow([100, :a, ["Revenue: 100", "Revenue"]], [-40, :o, ["Goods: 40", "Goods"]], [-25, :v, ["Staff and offices: 25", "Staff"]], [-15, :g, ["Interest and tax: 15", "Interest, tax"]], [nil, :m, ["Net income: 20", "Net income"]]), ["Net income divided by revenue: 20%", :m, nil])
  end

  DRAWINGS["ratios/operating-leverage"] = lambda do |d|
    y = d.rows(100, [["Total assets: 100", "Total assets: 100"], :a, [[100, :a]]], [["Operating costs: 80", "Operating costs: 80"], :t, [[60, :o, nil, ["Cost of goods: 60", "Goods: 60"]], [20, :v, nil, ["Overhead: 20", "Overhead: 20"]]], 100])
    d.given(y, ["Overhead, 20", :v, :bar], ["Dashed box: 20 of the assets, not used by costs", :m, nil])
  end

  DRAWINGS["ratios/operating-profitability"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Sales"]], [-40, :o, ["Goods", "Goods"]], [-15, :v, ["Overhead", "Staff"]], [-10, :g, ["Research", "Research"]], [-5, :y, ["Interest", "Interest"]], [nil, :m, ["Operating profit: 30", "Profit"]], [100, :e, ["Book equity: 100", "Equity"], :new])
  end

  DRAWINGS["ratios/price-to-cash-flow-ratio-p-cf"] = lambda do |d|
    d.share(["Price of the share: 30", "Price: 30"], [10, :o, ["One year of cash flow: 10", "One year: 10"]], [10, :a, ["Two more years: 20", "Two more years: 20"], nil, 2])
  end

  DRAWINGS["ratios/research-and-development-surprise"] = lambda do |d|
    d.signed(["Research measures, in %", "Research measures (%)"], [12, 6, 30, 8], [:a, :o, :v, :g], :labels => [["Research to revenue", "To revenue"], ["Research to assets", "To assets"], ["Growth of research", "Growth"], ["Growth relative to assets", "Vs assets"]], :unit => "%", :levels => [[5, :t, ["Dashed: the usual 5%", "5%"], :start]])
  end

  DRAWINGS["ratios/return-on-invested-capital-roic"] = lambda do |d|
    d.given(d.rows(200, [["Invested capital: 200", "Capital: 200"], :t, [[120, :a, nil, ["Equity: 120", "Equity: 120"]], [80, :g, nil, ["Debt: 80", "Debt: 80"]]]], [["Operating income: 40", "Income: 40"], :t, [[30, :o, nil, ["Profit after tax: 30", "Profit: 30"]], [10, :v, nil, ["Tax: 10", "Tax"]]]]), ["30 of profit on 200 of capital: 15%", :m], ["Operating income: 40", :o], ["Tax rate: 25%", :v])
  end

  DRAWINGS["ratios/return-on-net-operating-assets-rnoa"] = lambda do |d|
    d.given(d.grid([15, :o, ["Operating income: 15", "Income: 15"]], [85, :a, ["Rest: 85", "Rest: 85"]]), ["Whole grid: the net assets of 100, one square each", :m, nil])
  end

  DRAWINGS["ratios/return-on-tangible-assets-rota"] = lambda do |d|
    d.given(d.rows(200, [["Total assets: 200", "Assets: 200"], :a, [[140, :a, nil, ["Tangible assets: 140", "Tangible: 140"]], [60, :v, nil, ["Goodwill: 60", "60"]]]], [["Net income: 14", "Net income: 14"], :o, [[14, :o]], nil, "14, a tenth of 140"]), ["Goodwill and other intangibles, 60", :v, :bar])
  end

  DRAWINGS["ratios/revenue-growth-rank"] = lambda do |d|
    d.given(d.areas("Rank", [1, 0.5, :a, "0.5", ["1", "1"], :o], [2, 0.7, :a, "0.7", ["2", "2"], :o], [3, 0.6, :a, "0.6", ["3", "3"], :o], [4, 0.8, :a, "0.8", ["4", "4"], :o], [5, 0.9, :a, "0.9", ["Weight 5", "Weight 5"], :o]), ["Height: rank in growth, 1 is the fastest grower", :a], ["Width: weight of the year, the latest on the right", :o], ["All weights together: 15", :v])
  end

  DRAWINGS["ratios/leverage-component-of-book-to-price"] = lambda do |d|
    d.given(d.rows(150, [["Without debt: 40 of book value on a price of 100, or 0.4", "Without debt: 40 of 100 is 0.4"], :t, [[40, :a, nil, ["Equity: 40", "40"]], [60, :p, nil, ["Rest of the market value: 60", "60"]]]], [["With net debt of 50 on both sides: 90 on 150, or 0.6", "With 50 of debt: 90 of 150 is 0.6"], :v, [[40, :a, nil, ["Equity: 40", "40"]], [50, :v, nil, ["Net debt: 50", "Debt: 50"]], [60, :p, nil, ["Rest of the market value: 60", "60"]]]]), ["Book value: 40", :a], ["Price: 100", :o])
  end
end
