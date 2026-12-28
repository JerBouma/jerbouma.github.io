# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["fixedincome/kim-wright-term-premium"] = lambda do |d|
    d.rows(4.3, [["Fitted yield of the bond", "Fitted yield"], :a, [[4.3, :a, nil, "4.3%"]]], [["Expected average of the short rate", "Expected short rate"], :o, [[3.6, :o, nil, "3.6%"], [0.7, :m, nil, "0.7%"]]])
  end

  DRAWINGS["fixedincome/fitted-bond-curve"] = lambda do |d|
    d.given(d.flow([4.5, :a, ["Level, the long-run rate", "Level"]], [-0.33, :o, ["Slope, falling with term", "Slope"]], [0.2, :v, ["First bulge in the middle", "First bulge"]], [0.14, :g, ["Second bulge, further out", "Second bulge"]], [nil, :m, ["Rate at seven years", "Rate"]]), [["Bulges: humps in the curve at some terms", "Bulges: humps"], :v])
  end

  DRAWINGS["fixedincome/nelson-siegel-fitted-bond-curve"] = lambda do |d|
    d.given(d.flow([4.3, :a, ["Level, the long-run rate", "Level"]], [-0.37, :o, ["Slope, falling with term", "Slope"]], [0.29, :v, ["Bulge in the middle", "Bulge"]], [nil, :m, ["Rate at five years", "Rate"]]), [["Bulge: a hump in the curve at some term", "Bulge: a hump"], :v])
  end

  DRAWINGS["fixedincome/nelson-siegel-model"] = lambda do |d|
    d.given(d.flow([3.5, :a, ["Level, the long-run rate", "Level"]], [0.29, :o, ["Slope, rising with term", "Slope"]], [-0.25, :v, ["Trough: a dip at some term", "Trough"]], [nil, :m, ["Rate at five years", "Rate"]]), [["Trough: a dip in the curve at some term", "Trough: a dip"], :v])
  end

  DRAWINGS["fixedincome/affordable-loan"] = lambda do |d|
    d.given(d.rows(540, [["Payments of 1,500 a month: 540,000 in total", "1,500 a month: 540,000 in total"], :a, [[540, :a, nil, ["360 payments", "360 payments"]]]], [["Loan of 314,192, and interest of 225,808 at 4% a year", "Loan 314,192, interest 225,808"], :o, [[314.2, :m, nil, ["Loan: 314,192", "Loan: 314,192"]], [225.8, :o, nil, ["Interest: 225,808", "Interest"]]]], :high => d.s(46, 42)), [["Monthly payment: 1,500", "Payment: 1,500"], :a], [["Interest: 4% a year, 0.333% a month", "Rate: 4% a year"], :o], [["Payments: 360 months, or 30 years", "360 months"], :v])
  end

  DRAWINGS["fixedincome/asset-swap-spread"] = lambda do |d|
    d.given(d.rows(103, [["Worth on the swap curve: 103", "Worth on swap curve: 103"], :a, [[103, :a, nil, ""]]], [["Market price: 101, so the gap is 2 points", "Market: 101, gap 2"], :o, [[101, :o, nil, "101"]], 103], [["Annuity of 4.6: the swap's value per point of spread", "Annuity: 4.6"], :v, [[4.6, :v, nil, ""]]], :high => d.s(46, 42)), [["Spread = gap / (100 times annuity) = 0.43%", "Spread: 0.43%"], :v])
  end

  DRAWINGS["fixedincome/bond-analytics"] = lambda do |d|
    d.share(["Worth today: 91.02", "Worth today: 91.02"], [8.16, :b, ["Nine coupons, 8.16", "Coupons"], "8.16"], [82.86, :a, ["Last coupon and the repayment of 100", "Last payment"], "82.86"])
  end

  DRAWINGS["fixedincome/bond-universe"] = lambda do |d|
    d.flow([5.0, :a, ["Bond yield", "Bond"], false, "5.0%"], [-4.2, :o, ["Treasury yield, 4.2%", "Treasury"], false, "4.2%"], [nil, :m, ["G-spread, what is left", "G-spread"], false, "0.8%"])
  end

  DRAWINGS["fixedincome/bucketed-delta"] = lambda do |d|
    d.given(d.rows(112, [["Paid after one year: 6, and after two: 106", "Paid: 6, then 106"], :t, [[6, :a], [106, :a]]], [["Worth today at 3%: 5.83 + 99.91 = 105.74", "At 3%: 5.8 + 99.9 = 105.74"], :o, [[5.83, :o, nil, "5.8"], [99.91, :o, nil, "99.9"]], 112], [["Two-year rate at 4%: 5.83 + 98.00 = 103.83", "At 4%: 5.8 + 98.0 = 103.83"], :m, [[5.83, :m, nil, "5.8"], [98.0, :m, nil, "98.0"]], 112]), ["Payments: 6 and 106", :a], ["Paid after 1 and 2 years", :v])
  end

  DRAWINGS["fixedincome/carry-and-roll-down"] = lambda do |d|
    d.share(["Total over a year: 2.71", "Total: 2.71"], [1.5, :a, ["Carry: 4.5% yield less 3.0% financing", "Carry"], "1.50"], [1.21, :o, ["Roll-down: the bond ages onto a lower rate", "Roll-down"], "1.21"])
  end

  DRAWINGS["fixedincome/compounding"] = lambda do |d|
    d.given(d.plot(["Growth of 100", "Growth of 100"], [0, 20], [60, 500], [[:at, 20, :v, nil], [:line, ->(t) { 100 * 1.08**t }, :a], [:line, [[0, 100], [20, 260]], :m, true], [:text, 18.0, 440, ["Compounded: 466", "Compounded: 466"], :a, :end], [:text, 19.6, 185, ["Without compounding: 260", "Without: 260"], :m, :end], [:text, 0.3, 215, ["Compounded once a year", "Once a year"], :o, :start]], :ticks => [[0, "0"], [10, "10"], [20, ["20 years", "20"]]], :xname => "Years"), ["Rate: 8% a year", :a])
  end

  DRAWINGS["fixedincome/convexity"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [2.5, 7.5], [80, 125], [[:line, ->(y) { r = y / 200.0; 2.5 * (1 - (1 + r)**-20) / r + 100 * (1 + r)**-20 }, :m], [:line, [[3, 117.17], [7, 85.79]], :t, true], [:dot, 3, 117.17, :a, ["At 3%: 117.17", "3%: 117.17"], :upright], [:dot, 7, 85.79, :o, ["At 7%: 85.79", "7%: 85.79"], :downleft], [:dot, 5, 100, :v, ["At 5%: 100", "5%: 100"], :downleft], [:text, 4.6, 123, ["Straight-line estimate", "Straight line"], :t, :start], [:text, 3.6, 90, ["Actual price", "Actual price"], :m, :start]], :ticks => [[3, "3%"], [4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"]], :xname => "Yield")
  end

  DRAWINGS["fixedincome/credit-default-swap-cds-spread"] = lambda do |d|
    d.given(d.rows(4, [["Payment if the issuer defaults, worth today: 3", "Default payment: 3"], :a, [[3, :a, nil, "3"]]], [["Premium of 1 a year while it survives, worth 4 in total", "Premium: 1 a year"], :o, [[1, :o, nil, "1", 4]]]), ["Fair premium: 3 / 4 = 0.75 a year", :m])
  end

  DRAWINGS["fixedincome/duration-metrics"] = lambda do |d|
    d.given(d.rows(4.558, [["Macaulay duration: the average years to the payments, 4.558", "Macaulay: 4.558 years"], :a, [[4.558, :a, nil, "4.558"]]], [["Modified: Macaulay divided by 1.03, which is 4.425", "Modified: 4.425"], :o, [[4.425, :m, nil, "4.425"]], 4.558]), [["Yield to maturity: 6%", "Yield: 6%"], :o], [["Each point more yield costs about 4.4% of the price", "A point costs 4.4%"], :m])
  end

  DRAWINGS["fixedincome/effective-duration"] = lambda do |d|
    d.given(d.ruler(["Price of the bond at three yields", "Price of the bond"], 91, 98, [[91.87, :o, ["Price at 6%: 91.87", "6%: 91.87"]], [94.49, :v, ["Price at 5%: 94.49", "5%: 94.49"], :down], [97.2, :a, ["Price at 4%: 97.20", "4%: 97.20"]]], :spans => [[91.87, 94.49, :p, nil], [94.49, 97.2, :b, nil]]), [["Duration = (price at 4% less price at 6%) over (2 times 1% times price)", "Duration: gap over 2 x 1% x price"], :v])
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
