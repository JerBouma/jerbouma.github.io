# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["fixedincome/kim-wright-term-premium"] = lambda do |d|
    d.rows(4.3, [["Fitted yield of the bond", "Fitted yield"], :a, [[4.3, :a, nil, "4.3%"]]], [["Expected average of the short rate", "Expected short rate"], :o, [[3.6, :o, nil, "3.6%"], [0.7, :m, nil, "0.7%"]]])
  end

  DRAWINGS["fixedincome/fitted-bond-curve"] = lambda do |d|
    first = ->(t, l) { x = [t, 0.001].max / l; (1 - Math.exp(-x)) / x }
    hump = ->(t, l) { first.(t, l) - Math.exp(-t / l) }
    level, slope, bulge = ->(_) { 4.5 }, ->(t) { -1.2 * first.(t, 2.0) }, ->(t) { 0.8 * hump.(t, 2.0) }
    second = ->(t) { 0.6 * hump.(t, 9.0) }
    rate = ->(t) { level.(t) + slope.(t) + bulge.(t) + second.(t) }
    items = [[:at, 7, :m, nil], [:line, level, :a, true], [:line, slope, :o], [:line, bulge, :v], [:line, second, :g], [:dots, [[0.6, 0.12], [1.5, -0.1], [2.4, 0.1], [3.5, -0.12], [4.6, 0.1], [5.8, -0.1], [8.4, 0.13], [9.6, -0.11], [11, 0.1], [12.6, -0.12], [14.2, 0.09]].map { |t, gap| [t, rate.(t) + gap] }, :n], [:line, rate, :m], [:dot, 7, rate.(7), :m]]
    items += [[:text, 0.2, 4.72, ["Level: 4.5", "Level: 4.5"], :a, :start], [:text, 7.3, -0.95, ["Slope at seven years: -0.33", "Slope: -0.33"], :o, :start], [:text, 3.2, 0.62, ["First curvature: +0.20", "Curvature 1: +0.20"], :v, :mid], [:text, 15, 0.62, ["Second curvature: +0.14", "Curvature 2: +0.14"], :g, :end], [:text, 7.3, 3.75, ["Rate at seven years: 4.51", "Rate: 4.51"], :m, :start]]
    d.given(d.plot(["Rate (%)", "Rate (%)"], [0, 15], [-1.4, 5.2], items, :zero => true, :ticks => [[0, "0"], [5, "5"], [10, "10"], [15, "15"]], :xname => ["Years to maturity", "Years to maturity"]), [["Yield of one bond", "Yield of one bond"], :n, :dot], [["Fitted curve: the four added up", "Curve: the four added up"], :m, :line])
  end

  DRAWINGS["fixedincome/nelson-siegel-fitted-bond-curve"] = lambda do |d|
    first = ->(t, l) { x = [t, 0.001].max / l; (1 - Math.exp(-x)) / x }
    hump = ->(t, l) { first.(t, l) - Math.exp(-t / l) }
    level, slope, bulge = ->(_) { 4.3 }, ->(t) { -1.0 * first.(t, 2.0) }, ->(t) { 1.0 * hump.(t, 2.0) }
    rate = ->(t) { level.(t) + slope.(t) + bulge.(t) }
    items = [[:at, 5, :m, nil], [:line, level, :a, true], [:line, slope, :o], [:line, bulge, :v], [:dots, [[0.6, 0.12], [1.5, -0.1], [2.4, 0.1], [3.5, -0.12], [6.3, 0.12], [7.4, -0.11], [8.8, 0.1], [10.4, -0.12], [12, 0.1], [13.8, -0.09]].map { |t, gap| [t, rate.(t) + gap] }, :n], [:line, rate, :m], [:dot, 5, rate.(5), :m]]
    items += [[:text, 0.2, 4.52, ["Level: 4.3", "Level: 4.3"], :a, :start], [:text, 5.3, -0.95, ["Slope at five years: -0.37", "Slope: -0.37"], :o, :start], [:text, 5.3, 0.55, ["Curvature at five years: +0.29", "Curvature: +0.29"], :v, :start], [:text, 5.3, 3.45, ["Rate at five years: 4.22", "Rate: 4.22"], :m, :start]]
    d.given(d.plot(["Rate (%)", "Rate (%)"], [0, 15], [-1.2, 5.0], items, :zero => true, :ticks => [[0, "0"], [5, "5"], [10, "10"], [15, "15"]], :xname => ["Years to maturity", "Years to maturity"]), [["Yield of one bond", "Yield of one bond"], :n, :dot], [["Fitted curve: the three added up", "Curve: the three added up"], :m, :line])
  end

  DRAWINGS["fixedincome/nelson-siegel-model"] = lambda do |d|
    first = ->(t, l) { x = [t, 0.001].max / l; (1 - Math.exp(-x)) / x }
    hump = ->(t, l) { first.(t, l) - Math.exp(-t / l) }
    level, slope, bulge = ->(_) { 3.5 }, ->(t) { 1.0 * first.(t, 1.5) }, ->(t) { -1.0 * hump.(t, 1.5) }
    rate = ->(t) { level.(t) + slope.(t) + bulge.(t) }
    items = [[:at, 5, :m, nil], [:line, level, :a, true], [:line, slope, :o], [:line, bulge, :v], [:line, rate, :m], [:dot, 5, rate.(5), :m]]
    items += [[:text, 15, 3.72, ["Level: 3.5", "Level: 3.5"], :a, :end], [:text, 5.3, 0.62, ["Slope at five years: +0.29", "Slope: +0.29"], :o, :start], [:text, 5.3, -0.74, ["Curvature at five years: -0.25", "Curvature: -0.25"], :v, :start], [:text, 5.3, 2.95, ["Rate at five years: 3.54", "Rate: 3.54"], :m, :start]]
    d.given(d.plot(["Rate (%)", "Rate (%)"], [0, 15], [-0.95, 4.7], items, :zero => true, :ticks => [[0, "0"], [5, "5"], [10, "10"], [15, "15"]], :xname => ["Years to maturity", "Years to maturity"]), [["Curve: the three added up", "Curve: the three added up"], :m, :line])
  end

  DRAWINGS["fixedincome/affordable-loan"] = lambda do |d|
    d.given(d.rows(540, [["Payments of 1,500 a month: 540,000 in total", "1,500 a month: 540,000 in total"], :a, [[540, :a, nil, ["360 payments", "360 payments"]]]], [["Loan of 314,192, and interest of 225,808 at 4% a year", "Loan 314,192, interest 225,808"], :o, [[314.2, :m, nil, ["Loan: 314,192", "Loan: 314,192"]], [225.8, :o, nil, ["Interest: 225,808", "Interest"]]]], :high => d.s(46, 42)), [["Monthly payment: 1,500", "Payment: 1,500"], :a], [["Interest: 4% a year, 0.333% a month", "Rate: 4% a year"], :o], [["Payments: 360 months, or 30 years", "360 months"], :v])
  end

  DRAWINGS["fixedincome/asset-swap-spread"] = lambda do |d|
    d.given(d.rows(103, [["Value on the swap curve: 103", "Value on the swap curve: 103"], :a, [[103, :a, nil, ""]]], [["Market price: 101, a difference of 2 points", "Market price: 101"], :o, [[101, :o, nil, "101"]], 103], [["Annuity of 4.6: the swap's value per point of spread", "Annuity: 4.6"], :v, [[4.6, :v, nil, ""]]], :high => d.s(46, 42)), [["Spread: 2 / (100 x 4.6) = 0.43%", "Spread: 2 / (100 x 4.6) = 0.43%"], :v])
  end

  DRAWINGS["fixedincome/bond-analytics"] = lambda do |d|
    d.share(["Worth today: 91.02", "Worth today: 91.02"], [8.16, :b, ["Nine coupons, 8.16", "Coupons"], "8.16"], [82.86, :a, ["Last coupon and the repayment of 100", "Last payment"], "82.86"])
  end

  DRAWINGS["fixedincome/bond-universe"] = lambda do |d|
    d.flow([5.0, :a, ["Bond yield", "Bond"], false, "5.0%"], [-4.2, :o, ["Treasury yield, 4.2%", "Treasury"], false, "4.2%"], [nil, :m, ["G-spread", "G-spread"], false, "0.8%"])
  end

  DRAWINGS["fixedincome/bucketed-delta"] = lambda do |d|
    items = [[:bar, 1, 0, -0.06, :m, 0.3], [:bar, 2, 0, -1.91, :m, 0.3], [:text, 1, -0.32, ["-0.06", "-0.06"], :t, :mid], [:text, 2, -2.17, ["-1.91", "-1.91"], :t, :mid], [:text, 1, 0.16, ["1-year rate", "1-year rate"], :v, :mid], [:text, 2, 0.16, ["2-year rate", "2-year rate"], :v, :mid]]
    d.given(d.plot(["Change of the price", "Change of the price"], [0.4, 2.6], [-2.4, 0.5], items, :zero => true), [["Pays 6 after a year and 106 after two", "Pays 6, then 106"], :a], [["Both rates are 3% now, and one rises by a point", "Rates: 3%, one rises a point"], :o])
  end

  DRAWINGS["fixedincome/carry-and-roll-down"] = lambda do |d|
    curve = ->(t) { 2.4 + 0.57 * t - 0.03 * t * t }
    items = [[:line, curve, :m], [:level, 3.0, :m, nil], [:text, 7, 2.78, ["Cost of borrowing: 3.0%", "Borrowing: 3.0%"], :m, :end], [:gap, 5, 3.0, 4.5, :a, ["Carry: 1.50", "Carry: 1.50"], :right], [:line, [[5, 4.5], [4, 4.5]], :o, true], [:gap, 4, 4.5, 4.2, :o, nil], [:dot, 4, 4.2, :o], [:text, 3.85, 4.34, ["In a year: 4.2%", "In a year: 4.2%"], :o, :end], [:dot, 5, 4.5, :a, ["Today: 4.5%", "Today: 4.5%"], :up]]
    d.given(d.plot(["Yield of the bond", "Yield of the bond"], [1, 7], [2.5, 5.0], items, :ticks => [[1, "1 year"], [4, "4"], [5, "5"], [7, "7 years"]]), [["Roll-down: 0.3 less yield, worth 1.21 of price", "Roll-down: 1.21 of price"], :o])
  end

  DRAWINGS["fixedincome/compounding"] = lambda do |d|
    d.given(d.plot(["Growth of 100", "Growth of 100"], [0, 20], [60, 500], [[:at, 20, :v, nil], [:line, ->(t) { 100 * 1.08**t }, :a], [:line, [[0, 100], [20, 260]], :m, true], [:text, 18.0, 440, ["Compounded: 466", "Compounded: 466"], :a, :end], [:text, 19.6, 185, ["Without compounding: 260", "Without: 260"], :m, :end], [:text, 0.3, 215, ["Compounded once a year", "Once a year"], :o, :start]], :ticks => [[0, "0"], [10, "10"], [20, ["20 years", "20"]]], :xname => "Years"), ["Rate: 8% a year", :a])
  end

  DRAWINGS["fixedincome/convexity"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [2.5, 7.5], [80, 125], [[:line, ->(y) { r = y / 200.0; 2.5 * (1 - (1 + r)**-20) / r + 100 * (1 + r)**-20 }, :m], [:line, [[3, 117.17], [7, 85.79]], :t, true], [:dot, 3, 117.17, :a, ["At 3%: 117.17", "3%: 117.17"], :upright], [:dot, 7, 85.79, :o, ["At 7%: 85.79", "7%: 85.79"], :downleft], [:dot, 5, 100, :v, ["At 5%: 100", "5%: 100"], :downleft], [:text, 4.6, 123, ["Estimate from duration alone", "Estimate from duration alone"], :t, :start], [:text, 3.6, 90, ["Actual price", "Actual price"], :m, :start]], :ticks => [[3, "3%"], [4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"]], :xname => "Yield")
  end

  DRAWINGS["fixedincome/credit-default-swap-cds-spread"] = lambda do |d|
    d.given(d.rows(4, [["Payment if the issuer defaults, worth today: 3", "Default payment: 3"], :a, [[3, :a, nil, "3"]]], [["Premium of 1 a year while it survives, worth 4 in total", "Premium: 1 a year"], :o, [[1, :o, nil, "1", 4]]]), ["Fair premium: 3 / 4 = 0.75 a year", :m])
  end

  DRAWINGS["fixedincome/duration-metrics"] = lambda do |d|
    price = ->(y, c, n) { (1..n).sum { |i| c / (1 + y / 200.0)**i } + 100 / (1 + y / 200.0)**n }
    at = price.(6, 2.0, 10)
    line = ->(y) { at * (1 - 0.04425 * (y - 6)) }
    items = [[:line, [[6, 72], [6, at]], :o, true], [:line, [[6, at], [7, at]], :n], [:line, ->(y) { price.(y, 2.0, 10) }, :m], [:line, line, :a, true], [:gap, 7, at, line.(7), :v, ["4.4% lower", "4.4% lower"], :right], [:dot, 6, at, :o, ["Yield: 6%", "Yield: 6%"], :downleft]]
    d.given(d.plot(["Price of the bond", "Price of the bond"], [2, 10], [72, 112], items, :ticks => [[2, "2%"], [4, "4%"], [6, "6%"], [8, "8%"], [10, "10%"]], :xname => ["Yield", "Yield"]),
            [["Macaulay duration: 4.558 years", "Macaulay duration: 4.558"], :a], [["Straight line: the modified duration of 4.425", "Straight line: slope of 4.425"], :a, :dash], [["Price of the bond", "Price"], :m, :line])
  end

  DRAWINGS["fixedincome/effective-duration"] = lambda do |d|
    price = ->(y, c, n) { (1..n).sum { |i| c / (1 + y / 200.0)**i } + 100 / (1 + y / 200.0)**n }
    curve = ->(y) { price.(y, 1.5, 6) }
    items = [[:line, curve, :m], [:line, [[3.4, 97.2], [4, 97.2]], :a, true], [:line, [[3.4, 91.87], [6, 91.87]], :o, true], [:gap, 3.5, 91.87, 97.2, :m, ["Gap: 5.33", "Gap: 5.33"], :right],
             [:dot, 4, 97.2, :a, ["At 4%: 97.20", "At 4%: 97.20"], :upright], [:dot, 5, 94.49, :v, ["At 5%: 94.49", "At 5%: 94.49"], :upright], [:dot, 6, 91.87, :o, ["At 6%: 91.87", "At 6%: 91.87"], :upright]]
    d.given(d.plot(["Price of the bond", "Price of the bond"], [3.4, 7.2], [88, 99.6], items, :ticks => [[4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"]], :xname => ["Yield", "Yield"]), [["5.33 / (2 points x 94.49) = 2.82% for each point", "5.33 / (2 x 94.49) = 2.82%"], :m])
  end

  DRAWINGS["fixedincome/effective-yield"] = lambda do |d|
    d.pillars([["First bond, 60% of the index", "First, 60%"], :a, [[4.0, :o, nil, "4.0%"]]], [["Second bond, 40% of the index", "Second, 40%"], :a, [[5.0, :o, nil, "5.0%"]]], [["Effective yield of the index", "Index"], :m, [[4.4, :m, nil, "4.4%"]]], line_at: 4.4, note: "4.4%", note_at: 4.4, note_tone: :m)
  end


  DRAWINGS["fixedincome/issuer-spreads"] = lambda do |d|
    d.plot(["Spread of the issuer (points)", "Spread (points)"], [0, 12], [0.3, 1.18], [[:line, [[2, 0.5], [10, 1.0]], :m], [:line, [[5, 0.3], [5, 0.6875]], :v, true], [:dot, 2, 0.5, :a, ["2-year bond: 0.5", "2 years: 0.5"], :downright], [:dot, 10, 1.0, :o, ["10-year bond: 1.0", "10 years: 1.0"], :upleft], [:dot, 5, 0.6875, :m, ["At 5 years: 0.69", "5 years: 0.69"], :downright], [:at, 2, :g, ["2 years", "2"]], [:at, 5, :v, ["5 years", "5"]], [:at, 10, :y, ["10 years", "10"]]], )
  end

  DRAWINGS["fixedincome/par-yield"] = lambda do |d|
    d.given(d.rows(100, [["Worth 100 today at a 4.12% coupon: 2.02 + 1.98 + 96.0", "Worth 100 at 4.12%"], :t, [[2.02, :v, nil, "2.02"], [1.98, :v, nil, "1.98"], [96.0, :o, nil, "96.0"]]]), [["Discount factors: 0.98 after 6 months, 0.96 after 1 year", "Discount factors: 0.98, 0.96"], :v], [["Coupon each half year: 2.06, which is 4.12% a year", "Coupon: 2.06 a half year"], :m], [["Repayment of 100 at one year, worth 96.0", "Repayment: 96.0"], :o], ["Payments a year: 2", :a])
  end
end
