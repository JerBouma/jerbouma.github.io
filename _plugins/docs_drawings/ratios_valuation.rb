# frozen_string_literal: true

# The drawings on the rest of the valuation pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/weighted-dividend-yield"] = lambda do |d|
    d.given(d.zoom(["Dividends paid: 4", "Dividends paid: 4"], :o, [4, :o], [0, :o], [[0.4, :v, ["Ten shares receive 0.4 each, 4% of the price of 10", "Ten shares: 0.4 each"], nil, 10]]), ["Share price: 10", :a])
  end

  DRAWINGS["ratios/dividend-growth"] = lambda do |d|
    d.pillars([["Last year", "Last year"], :a, [[1.0, :a, nil, "1.00"]]], [["This year: 1.20", "Now: 1.20"], :o, [[1.0, :b, nil, "1.00"], [0.2, :o, nil, "0.20"]]], :line_at => 1.0, :note => ["20% more", "+20%"], :note_at => 1.1)
  end

  DRAWINGS["ratios/price-to-free-cash-flow-ratio-p-fcf"] = lambda do |d|
    d.given(d.share(["Market value: 500", "Market value: 500"], [25, :o, ["Free cash flow", "Cash flow"]], [25, :a, ["20 years of it make up the value", "20 of them in all"], nil, 19]), ["Free cash flow: 25", :o])
  end

  # shares wide, price high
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

  DRAWINGS["ratios/tangible-asset-value"] = lambda do |d|
    d.flow([300, :a, ["Total assets", "Assets"]], [-200, :o, ["Total liabilities", "Liabilities"]], [-20, :v, ["Goodwill", "Goodwill"]], [nil, :m, ["Tangible value", "Tangible"]])
  end

  DRAWINGS["ratios/net-current-asset-value"] = lambda do |d|
    d.flow([100, :a, ["Current assets", "Current assets"]], [-60, :o, ["Total liabilities", "Liabilities"]], [nil, :a, ["Left for the owners", "Left"]])
  end

  DRAWINGS["ratios/ev-to-free-cash-flow-ratio"] = lambda do |d|
    d.rows(800, [["Enterprise value", "Enterprise value"], :o, [[800, :o]]], [["Free cash flow of 40: twenty years of it", "Free cash of 40, twenty years"], :a, [[40, :a], [40, :b, nil, nil, 19]]])
  end

  DRAWINGS["ratios/shareholder-yield"] = lambda do |d|
    d.zoom(["Market value: 1,000", "Market value: 1,000"], :m, [50, :m], [950, :n, nil, ["Remaining value: 950", "Remaining value: 950"]], [[20, :a, ["Dividends: 2%", "Dividends: 2%"]], [30, :o, ["Share buybacks: 3%", "Buybacks: 3%"]]])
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
    d.stack(["Market value: 300", "Market value: 300"], [100, :a, ["Tangible book value", "Tangible"]], [200, :o, ["Price above the book value", "Price above the book value"]])
  end

  DRAWINGS["ratios/assets-to-market"] = lambda do |d|
    d.rows(300, [["Total assets: 300", "Total assets: 300"], :o, [[100, :o, nil, nil, 3]]], [["What the market pays for the shares", "Market value"], :a, [[100, :a]]])
  end

  DRAWINGS["ratios/operating-cash-flow-per-share"] = lambda do |d|
    d.share(["Cash from operations: 30", "Cash: 30"], [3, :a, nil, nil, 10], :tone => :a, :under => [["Ten shares with 3 of cash each", "Ten shares, 3 each"], :o])
  end

  DRAWINGS["ratios/free-cash-flow-per-share"] = lambda do |d|
    x, y, wd, h = d.s(110, 58), 12, d.s(700, 270), d.s(140, 124)
    d.rect(x, y, wd, h, "u-a", 3)
    d.rect(x, y, wd / 10.0, h, "u-o", 3)
    (1..9).each { |i| d.line(x + i * wd / 10.0, y + 34, x + i * wd / 10.0, y + h, "inner") }
    d.t(x + wd * 0.55, y + 23, ["Free cash flow: 10 x 2 = 20", "10 x 2 = 20"], "t", :mid, :size => d.s(20, 16))
    d.path("M#{x - 8} #{y}h-7V#{y + h}h7", "p-o", :width => 1.5)
    d.t(x - 24, y + h / 2, ["2 per|share", "2 per|share"], "o-t", :end)
    d.brace(x, x + wd, y + h + 6)
    d.t(x + wd / 2, y + h + 32, ["Ten shares", "Ten shares"], "m", :mid)
    y + h + 40
  end

  DRAWINGS["ratios/tangible-book-value-per-share"] = lambda do |d|
    z, h, x = d.s(112, 52), d.s(84, 72), d.s(80, 0)
    10.times { |i| d.bar(x + i % 5 * z + 1, 6 + i / 5 * (h + 4), z - 4, h, "u-a", "5", :size => d.s(22, 18)) }
    lx = x + 5 * z + d.s(24, 8)
    d.t(lx, 6 + h / 2, ["Ten shares with 5 each", "10 with 5"], "o-t")
    d.t(lx, 6 + h * 1.5 + 9, ["Tangible book value: 50", "Book: 50"], "a-t")
    6 + 2 * (h + 4) + 4
  end

  DRAWINGS["ratios/retention-ratio"] = lambda do |d|
    d.rows(100,[["Net income", "Net income"],:t,[[40,:o,nil,["Paid out: 40%", "Paid: 40%"]],[60,:n,nil,["Kept: 60%", "Kept: 60%"]]]])
  end

  # three rays from one point
  DRAWINGS["ratios/leverage"] = lambda do |d|
    left, top, h = d.s(60, 6), 30, d.s(200, 176)
    w = d.s(560, 210)
    base = top + h
    y = ->(v) { base - v * h / 30.0 }
    rays = [[30, "f-v", ["Net income: from 20 to 26, +30%", "Net income|+30%"], "v-t", "p-v"], [20, "f-o", ["Operating income: 30 to 36, +20%", "Operating|+20%"], "o-t", "p-o"], [10, "f-a", ["Revenue: +10%", "Revenue|+10%"], "a-t", "p-a"]]
    rays.each_with_index do |(v, fill, label, tc, line), i|
      lower = [20, 10, 0][i]
      d.shape([[left, base], [left + w, y.(v)], [left + w, y.(lower)]], fill)
      d.path("M#{left} #{base}L#{left + w} #{y.(v)}", line, :width => 4)
      d.t(left + w + 14, y.(v) + 5, label, tc)
    end
    d.circle(left, base, 7, "t")
    d.t(left, base + 24, ["Last year", "Last year"], "m", :start, :bold => false)
    d.t(left + w, base + 24, "This year", "m", :end, :bold => false)
    d.given(base + 32, [["Extra because interest stays the same", "Extra from fixed interest"], :v, :bar], [["Extra because other fixed costs stay the same", "Extra from other fixed costs"], :o, :bar])
  end
end
