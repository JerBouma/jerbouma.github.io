# frozen_string_literal: true

# The drawings on the rest of the valuation pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/weighted-dividend-yield"] = lambda do |d|
    d.zoom(["Dividends paid: 4", "Dividends paid: 4"], :o, [4, :o], [0, :o], [[0.4, :v, ["Ten shares receive 0.4 each, 4% of the price of 10", "Ten shares: 0.4 each"], nil, 10]])
  end

  DRAWINGS["ratios/dividend-growth"] = lambda do |d|
    d.pillars([["Last year", "Last year"], :a, [[1.0, :a, nil, "1.00"]]], [["This year: 1.20", "Now: 1.20"], :o, [[1.0, :b, nil, "1.00"], [0.2, :o, nil, "0.20"]]], :line_at => 1.0, :note => ["20% more", "+20%"], :note_at => 1.1)
  end

  DRAWINGS["ratios/price-to-cash-flow-ratio-p-cf"] = lambda do |d|
    d.share(["Price of the share: 30", "Price: 30"], [10, :o, ["Cash flow of a year", "One year"]], [10, :a, ["Two more years", "Two more years"], nil, 2])
  end

  DRAWINGS["ratios/price-to-free-cash-flow-ratio-p-fcf"] = lambda do |d|
    d.share(["Market value: 500", "Market value: 500"], [25, :o, ["Free cash flow", "Cash flow"]], [25, :a, ["20 years of it make up the value", "20 of them in all"], nil, 19])
  end

  # shares wide, price high
  DRAWINGS["ratios/market-capitalization"] = lambda do |d|
    x, top, w, h = d.s(120, 44), 30, d.s(480, 220), d.s(180, 156)
    s = w / 10.0
    d.rect(x, top, w, h, "f-o", 0)
    10.times { |i| d.rect(x + i * s + 1.5, top, s - 3, h, "u-o", 2) }
    d.path("M#{x - 10} #{top}h-7V#{top + h}h7", "p-o")
    d.t(x - d.s(28, 22), top + h / 2 + 5, ["Price: 50", "50"], "o-t", :end)
    d.path("M#{x} #{top + h + 8}v7H#{x + w}v-7", "p-m")
    d.t(x + w / 2, top + h + 34, ["10 shares", "10 shares"], "t", :mid)
    d.t(x + w / 2, top + h / 2 + 8, "500", "t", :mid, :size => d.s(38, 28))
    d.t(x + w + d.s(24, 8), top + h * 0.4, ["The area is what|all the shares|cost together", "The area|is the|value"], "m", :start, :bold => false)
    top + h + 42
  end

  DRAWINGS["ratios/ev-to-sales-ratio"] = lambda do |d|
    d.rows(500, [["Revenue of a year", "Revenue"], :a, [[100, :a]]], [["Enterprise value: 500", "Enterprise value: 500"], :o, [[100, :o, nil, nil, 5]]])
  end

  DRAWINGS["ratios/ev-to-operating-cashflow-ratio"] = lambda do |d|
    per, z, h = 10, d.s(74, 34), d.s(74, 60)
    20.times { |i| d.bar(i % per * z + 1, 26 + i / per * (h + 4), z - 4, h, i.zero? ? "u-a" : "u-o", i.zero? || d.big? ? "100" : nil, :size => d.s(16, 11)) }
    d.t(0, 16, ["Cash flow of a year: 100", "One year: 100"], "a-t")
    d.t(per * z - 4, 16, ["Enterprise value: 2,000", "Value: 2,000"], "o-t", :end)
    d.t(per * z + 18, 26 + h + 6, "20 years of cash flow", "t") if d.big?
    26 + 2 * (h + 4) + 4
  end

  # a curve: a low price is a high yield
  DRAWINGS["ratios/earnings-yield"] = lambda do |d|
    left, top, h = d.s(60, 34), 30, d.s(196, 172)
    w = d.w - left - d.s(180, 6)
    x = ->(v) { left + (v - 4) * w / 36.0 }
    y = ->(v) { top + h - v * h / 25.0 }
    pts = (0..72).map { |i| v = 4 + i * 0.5; [x.(v), y.(100.0 / v)] }
    d.path(d.poly(pts) + "L#{x.(40)} #{y.(0)}L#{x.(4)} #{y.(0)}Z", "f-m")
    d.path(d.poly(pts), "p-t", :width => 3)
    d.path("M#{left} #{y.(10)}H#{x.(10)}V#{y.(0)}", "p-m p-dash")
    d.circle(x.(10), y.(10), 8, "o-t")
    d.t(x.(10) + 16, y.(10) - 6, ["This share: a P/E of 10 yields 10%", "P/E of 10: 10%"], "o-t")
    d.circle(x.(5), y.(20), 5, "t")
    d.t(x.(5) + 14, y.(20) + 2, ["Cheap: a P/E of 5 yields 20%", "P/E of 5: 20%"], "m")
    d.circle(x.(33.3), y.(3), 5, "t")
    d.t(x.(33.3), y.(3) - 14, ["Expensive: a P/E of 33 yields 3%", "33: 3%"], "m", :mid)
    [5, 10, 20, 30, 40].each { |v| d.t(x.(v), top + h + 20, v.to_s, v == 10 ? "a-t" : "m", :mid, :bold => v == 10) }
    [10, 20].each { |v| d.t(left - 8, y.(v) + 5, "#{v}%", v == 10 ? "o-t" : "m", :end, :bold => v == 10) }
    d.t(0, 14, "Earnings yield", "t")
    d.t(d.s(d.w - 150, d.w), top + h + d.s(20, 40), "P/E", "t", d.s(:start, :end))
    d.line(left, top + h, left + w, top + h, "l")
    top + h + d.s(26, 46)
  end

  DRAWINGS["ratios/total-payout-ratio"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [40, :o, ["Dividends", "Dividends"]], [60, :v, ["Share buybacks", "Buybacks"]], :tone => :a)
  end

  DRAWINGS["ratios/tangible-asset-value"] = lambda do |d|
    d.flow([300, :a, ["Total assets", "Assets"]], [-200, :o, ["Total liabilities", "Liabilities"]], [-20, :v, ["Goodwill", "Goodwill"]], [nil, :m, ["Tangible value", "Tangible"]])
  end

  DRAWINGS["ratios/net-current-asset-value"] = lambda do |d|
    d.flow([100, :a, ["Current assets", "Current assets"]], [-60, :o, ["Total liabilities", "Liabilities"]], [nil, :a, ["Left for the owners", "Left"]])
  end

  DRAWINGS["ratios/ev-to-ebit"] = lambda do |d|
    d.series(["EBIT added up: ten years make the value of 500", "Ten years of EBIT make 500"], (1..10).map { |i| [50 * i, i == 10 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] })
  end

  DRAWINGS["ratios/ev-to-free-cash-flow-ratio"] = lambda do |d|
    d.rows(800, [["Enterprise value", "Enterprise value"], :o, [[800, :o]]], [["Free cash flow of 40: twenty years of it", "Free cash of 40, twenty years"], :a, [[40, :a], [40, :b, nil, nil, 19]]])
  end

  DRAWINGS["ratios/buyback-yield"] = lambda do |d|
    d.zoom(["Market value: 1,000", "Market value: 1,000"], :a, [40, :o], [960, :a, nil, ["The rest: 960", "The rest: 960"]], [[30, :o, ["Bought back on balance", "On balance"]], [10, :v, ["Replaced by new shares", "New shares"]]])
  end

  DRAWINGS["ratios/shareholder-yield"] = lambda do |d|
    d.zoom(["Market value: 1,000", "Market value: 1,000"], :m, [50, :m], [950, :n, nil, ["The rest: 950", "The rest: 950"]], [[20, :a, ["Dividends: 2%", "Dividends: 2%"]], [30, :o, ["Share buybacks: 3%", "Buybacks: 3%"]]])
  end

  DRAWINGS["ratios/sbc-adjusted-free-cash-flow"] = lambda do |d|
    d.flow([500, :a, ["Free cash flow", "Free cash"]], [-120, :o, ["Paid to staff in shares", "Paid in shares"]], [nil, :a, ["Adjusted", "Adjusted"]])
  end

  DRAWINGS["ratios/price-to-sales-ratio-ps"] = lambda do |d|
    d.pillars([["Revenue", "Revenue"], :a, [[100, :a]]], [["Market value: 400", "Value: 400"], :o, [[100, :o, nil, nil, 4]]], :line_at => 100, :note => ["4 times the revenue", "4x"], :note_at => 200)
  end

  DRAWINGS["ratios/free-cash-flow-payout-ratio"] = lambda do |d|
    d.donut(["Cash|100", "Cash|100"], [60, :o, ["Paid in dividends: 60", "Dividends:|60"]], [40, :a, ["Kept: 40", "Kept: 40"]])
  end

  DRAWINGS["ratios/ev-to-invested-capital"] = lambda do |d|
    d.rows(300, [["Invested capital", "Invested capital"], :a, [[100, :a]]], [["Enterprise value: 300", "Enterprise value: 300"], :o, [[100, :o, nil, nil, 3]]])
  end

  DRAWINGS["ratios/price-to-tangible-book"] = lambda do |d|
    d.stack(["Market value: 300", "Market value: 300"], [100, :a, ["Tangible book value", "Tangible"]], [200, :o, ["Paid on top of it", "On top"]])
  end

  DRAWINGS["ratios/net-equity-financing"] = lambda do |d|
    d.signed(nil, [20, -80, -60, 200], [:a, :o, :v, :g], :labels => [["Raised", "Raised"], ["Buybacks and dividends", "Paid out"], ["Net financing", "Net"], ["Average assets", "Assets"]], :size => d.s(18, 15))
  end

  DRAWINGS["ratios/net-debt-financing"] = lambda do |d|
    d.flow([50, :a, ["Borrowed", "Borrowed"]], [-40, :o, ["Repaid", "Repaid"]], [nil, :v, ["Net financing", "Net"]], [200, :g, ["Average assets", "Assets"], :new])
  end

  DRAWINGS["ratios/cash-productivity"] = lambda do |d|
    d.flow([500, :o, ["Market value", "Market"]], [100, :v, ["Long-term debt", "Debt"]], [-400, :g, ["Total assets", "Assets"]], [nil, :m, ["Above the assets", "Above"]], [50, :a, ["Cash", "Cash"], :new])
  end

  # book on the left, market on the right
  DRAWINGS["ratios/enterprise-book-to-price"] = lambda do |d|
    cx, u = d.s(330, 118), d.s(1.05, 0.5)
    h, gap = d.s(62, 52), 8
    rows = [[["Shares", "Shares"], 100, 400, "u-a", "u-o"], [["Net debt", "Net debt"], 100, 100, "f-a f-more", "f-o f-more"]]
    rows.each_with_index do |(name, l, r, a, b), i|
      y = 40 + i * (h + gap + 20)
      d.t(cx, y - 7, name, "m", :mid)
      d.rect(cx - 3 - l * u, y, l * u, h, a, 3)
      d.rect(cx + 3, y, r * u, h, b, 3)
      d.t(cx - 3 - l * u / 2, y + h / 2 + 6, l.to_s, "t", :mid, :size => d.s(18, 14))
      d.t(cx + 3 + r * u / 2, y + h / 2 + 6, r.to_s, "t", :mid, :size => d.s(18, 14))
    end
    b = 40 + 2 * h + gap + 20
    d.line(cx, 40, cx, b + 6, "s-m")
    d.t(cx - 10, b + 24, ["In the books: 200", "Books: 200"], "a-t", :end)
    d.t(cx + 10, b + 24, ["On the market: 500", "Market: 500"], "o-t")
    b + 32
  end

  DRAWINGS["ratios/net-debt-to-price"] = lambda do |d|
    d.rows(200, [["Market value: 200", "Market value: 200"], :a, [[50, :a, nil, nil, 4]]], [["Net debt", "Net debt"], :o, [[50, :o]], 200])
  end

  DRAWINGS["ratios/assets-to-market"] = lambda do |d|
    d.rows(300, [["Total assets: 300", "Total assets: 300"], :o, [[100, :o, nil, nil, 3]]], [["What the market pays for the shares", "Market value"], :a, [[100, :a]]])
  end

  DRAWINGS["ratios/dividend-adjusted-peg-ratio-pegy"] = lambda do |d|
    d.rows(36, [["Price to earnings", "Price to earnings"], :a, [[36, :a]]], [["Growth of 10 and dividend yield of 2, three times", "Growth 10 and yield 2, three times"], :o, [[10, :o], [2, :v], [10, :o], [2, :v], [10, :o], [2, :v]]])
  end

  DRAWINGS["ratios/operating-cash-flow-per-share"] = lambda do |d|
    d.share(["Cash from operations: 30", "Cash: 30"], [3, :a, nil, nil, 10], :tone => :a, :under => [["Ten shares with 3 of cash each", "Ten shares, 3 each"], :o])
  end

  DRAWINGS["ratios/free-cash-flow-per-share"] = lambda do |d|
    x, y, wd, h = d.s(110, 58), 12, d.s(700, 270), d.s(140, 124)
    d.rect(x, y, wd, h, "u-a", 3)
    d.rect(x, y, wd / 10.0, h, "u-o", 3)
    (1..9).each { |i| d.line(x + i * wd / 10.0, y, x + i * wd / 10.0, y + h, "inner") }
    d.t(x + wd * 0.55, y + h / 2 + 6, ["Free cash flow: 10 x 2 = 20", "10 x 2 = 20"], "t", :mid, :size => d.s(20, 16))
    d.path("M#{x - 8} #{y}h-7V#{y + h}h7", "p-o", :width => 1.5)
    d.t(x - 24, y + h / 2, ["2 per|share", "2 per|share"], "o-t", :end)
    d.brace(x, x + wd, y + h + 6)
    d.t(x + wd / 2, y + h + 32, ["Ten shares", "Ten shares"], "m", :mid)
    y + h + 40
  end

  DRAWINGS["ratios/cash-per-share"] = lambda do |d|
    d.share(["Cash and investments: 15", "Together: 15"], [10, :a, nil, ["Cash: 10", "Cash: 10"]], [5, :v, nil, ["Short-term investments: 5", "Short: 5"]], :under => [["Ten shares with 1.5 each", "Ten shares, 1.5 each"], :o])
  end

  DRAWINGS["ratios/tangible-book-value-per-share"] = lambda do |d|
    z, h, x = d.s(112, 52), d.s(84, 72), d.s(80, 0)
    10.times { |i| d.bar(x + i % 5 * z + 1, 6 + i / 5 * (h + 4), z - 4, h, i.zero? ? "u-o" : "u-a", "5", :size => d.s(22, 18)) }
    lx = x + 5 * z + d.s(24, 8)
    d.t(lx, 6 + h / 2, ["One share: 5", "One: 5"], "o-t")
    d.t(lx, 6 + h * 1.5 + 9, ["Ten shares: 50 of tangible book value", "Ten: 50"], "a-t")
    6 + 2 * (h + 4) + 4
  end

  DRAWINGS["ratios/retention-ratio"] = lambda do |d|
    d.stack(["Net income: 100", "Net income: 100"], [60, :a, ["Kept to reinvest", "Kept"]], [40, :o, ["Paid in dividends", "Dividends"]])
  end

  # three rays from one point
  DRAWINGS["ratios/leverage"] = lambda do |d|
    left, top, h = d.s(60, 6), 30, d.s(200, 176)
    w = d.s(560, 210)
    base = top + h
    y = ->(v) { base - v * h / 30.0 }
    rays = [[30, "f-o", ["Net income: from 20 to 26, +30%", "Net income|+30%"], "o-t", "p-o"], [20, "f-a", ["Operating income: 30 to 36, +20%", "Operating|+20%"], "a-t", "p-a"], [10, "f-m f-more", ["Revenue: +10%", "Revenue|+10%"], "m", "p-m"]]
    rays.each_with_index do |(v, fill, label, tc, line), i|
      lower = [20, 10, 0][i]
      d.shape([[left, base], [left + w, y.(v)], [left + w, y.(lower)]], fill)
      d.path("M#{left} #{base}L#{left + w} #{y.(v)}", line, :width => 4)
      d.t(left + w + 14, y.(v) + 5, label, tc)
    end
    d.circle(left, base, 7, "t")
    d.t(left + w * 0.98, y.(23.6), ["interest", "interest"], "o-t", :end, :bold => false)
    d.t(left + w * 0.98, y.(14), ["fixed costs", "fixed costs"], "a-t", :end, :bold => false)
    d.t(left, base + 24, ["Last year", "Last year"], "m", :start, :bold => false)
    d.t(left + w, base + 24, "This year", "m", :end, :bold => false)
    base + 32
  end
end
