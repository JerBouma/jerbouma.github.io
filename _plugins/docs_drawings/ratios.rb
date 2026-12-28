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
    d.donut(["Sales|100", "Sales|100"], [40, :o, ["Cash from operations: 40", "Cash: 40"]], [60, :a, ["Costs and unpaid invoices: 60", "The rest: 60"]])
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

  DRAWINGS["ratios/defensive-interval-ratio"] = lambda do |d|
    d.rows(180, [["What it can use: 180", "What it can use: 180"], :t, [[100, :a, nil, ["Cash: 100", "Cash: 100"]], [40, :v, nil, ["Investments: 40", "40"]], [40, :g, nil, ["Receivables: 40", "40"]]]], [["Nine days of costs, 20 a day", "Nine days of 20"], :o, [[20, :o, nil, nil, 9]]])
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

  DRAWINGS["ratios/asset-tangibility"] = lambda do |d|
    d.haircut(["Together 66.6 of the 100 on the books", "Together 66.6 of the 100"], [[20, 20, :a, ["Cash", "Cash"], "100%"], [20, 14.3, :o, ["Receivables", "Owed"], "71.5%"], [20, 10.9, :v, ["Inventory", "Inventory"], "54.7%"], [40, 21.4, :g, ["Fixed assets", "Fixed"], "53.5%"]])
  end

  DRAWINGS["ratios/asset-liquidity"] = lambda do |d|
    d.haircut(["Together worth 55 of the 100 on the books", "Worth 55 of the 100"], [[20, 20, :a, ["Cash", "Cash"], "100%"], [20, 15, :o, ["Other current assets", "Current"], "75%"], [40, 20, :v, ["Fixed assets", "Fixed"], "50%"], [20, 0, :g, ["Goodwill", "Goodwill"], "0%"]])
  end

  # --- Valuation ---------------------------------------------------------------------------------

  DRAWINGS["ratios/earnings-per-share-eps"] = lambda do |d|
    d.zoom(["Net income: 52", "Net income: 52"], :a, [50, :a, nil, ["For the ordinary shares: 50", "Ordinary: 50"]], [2, :v, nil, "2"], [[5, :o, ["Ten shares earn 5 each, after 2 of preferred dividends", "Ten shares, 5 each"], nil, 10]])
  end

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
    d.t(0, top - 10, "Price: 30 times the earnings", "a-t")
    d.t(x.(d.s(8.2, 7.4)), y.(19), ["Earnings that grow|15% a year", "Growth|of 15%"], "o-t", :end)
    d.t(x.(d.s(21, 19)), y.(d.s(16, 12)), ["Earnings that stand still", "No growth"], "m")
    [[12.2, "12 years", "o-t"], [30, "30 years", "m"]].each { |v, l, c| d.line(x.(v), top, x.(v), top + h, "s-m thin"); d.t(v == 30 ? d.w : x.(v), top + h + 20, l, c, v == 30 ? :end : :mid) }
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/forward-price-to-earnings-ratio-forward-pe"] = lambda do |d|
    d.rows(200, [["Price of 200 in last year's earnings of 8: 25 times", "In earnings of 8: 25 times"], :a, [[8, :a, nil, nil, 25]]], [["Price of 200 in expected earnings of 10: 20 times", "In expected earnings of 10: 20"], :o, [[10, :o, nil, nil, 20]]])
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

  DRAWINGS["ratios/book-value-per-share"] = lambda do |d|
    d.zoom(["Shareholder equity: 35", "Equity: 35"], :a, [30, :a, nil, ["For the ordinary shares: 30", "Ordinary: 30"]], [5, :v, nil, ["Preferred: 5", "5"]], [[3, :o, ["Ten shares with 3 of book value each", "Ten shares, 3 each"], nil, 10]])
  end

  DRAWINGS["ratios/price-to-book-ratio-pb"] = lambda do |d|
    d.stack(["Price: 60", "Price: 60"], [40, :o, ["Book value per share", "Book value"]], [20, :a, ["Paid on top of it", "Paid on top"]])
  end

  DRAWINGS["ratios/interest-debt-per-share"] = lambda do |d|
    d.share(["Debt and interest: 210", "Debt and interest: 210"], [180, :a, nil, ["Total debt: 180", "Debt: 180"]], [30, :o, nil, ["Interest: 30", "30"]], :under => [["100 shares with 2.1 each", "100 shares, 2.1 each"], :v])
  end

  DRAWINGS["ratios/capex-per-share"] = lambda do |d|
    y, u, slot = 40, d.s(62, 56), d.w / 10.0
    10.times do |i|
      d.bar(i * slot + 3, y, slot - 6, 2 * u, i.zero? ? "u-o" : "u-a", "-2", :size => d.s(19, 14))
      d.t((i + 0.5) * slot, y - 10, d.big? && i.zero? ? "Share 1" : (i + 1).to_s, "m", :mid, :bold => false)
    end
    d.line(0, y, d.w, y, "s-t")
    d.t(0, y + 2 * u + 22, ["Capital expenditure of 20 over ten shares, shown below zero", "20 over ten shares, below zero"], "t")
    y + 2 * u + 30
  end

  DRAWINGS["ratios/dividend-yield"] = lambda do |d|
    d.grid([4, :o, ["Dividends: 4", "Paid 4"]], [96, :a, ["Price: 100", "Price|100"]])
  end
end
