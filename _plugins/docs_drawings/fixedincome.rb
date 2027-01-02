# Plain diagrams for the fixed income pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["fixedincome/amortization-schedule"] = lambda do |d|
    r, pay = 0.0718 / 12, 2709.74
    interest = (0..60).map { |i| k = i * 6; left = 400_000 * (1 + r)**k - pay * ((1 + r)**k - 1) / r; [i / 2.0, [left * r, 0].max] }
    items = [[:fill, interest + [[30, pay], [0, pay]], :n], [:fill, interest + [[30, 0], [0, 0]], :o], [:line, interest, :o], [:line, [[0, pay], [30, pay]], :m], [:dot, 0, 2393, :o],
             [:text, 7, 1000, ["Interest", "Interest"], :o, :mid], [:text, 22.5, 2050, ["Repaid", "Repaid"], :m, :mid], [:text, 1, 1850, ["First month: 2,393", "First: 2,393"], :o, :start], [:text, 30, 2830, ["Payment: 2,710 every month", "Payment: 2,710 a month"], :m, :end]]
    d.given(d.plot(["Payment of each month", "Payment of each month"], [0, 30], [0, 3060], items, :left => 8, :ticks => [[0, "Start"], [10, "Year 10"], [20, "Year 20"], [30, "Year 30"]]), [["Balance at the start: 400,000", "Balance at the start: 400,000"], :a], [["Rate: 7.18% a year", "Rate: 7.18% a year"], :o])
  end

  DRAWINGS["fixedincome/bond-equivalent-yield"] = lambda do |d|
    d.plot(["Value of the bill", "Value of the bill"], [0, 365], [98.9, 103.4], [[:at, 91, :o, ["91 days", "91 days"]], [:line, [[0, 99.2], [91, 100]], :a], [:line, [[91, 100], [365, 102.4]], :m, true], [:dot, 0, 99.2, :a], [:dot, 91, 100, :a, ["100", "100"], :upleft], [:text, 105, 99.4, ["Discount yield: 0.8 of the 100 in 91 days, or 3.16% in 360", "Discount yield: 3.16%"], :a, :start], [:text, 362, 102.75, ["Bond equivalent yield: 3.23% in 365 days", "Yield: 3.23% in 365 days"], :m, :end]], :ticks => [[0, "0"], [365, ["365 days", "365"]]])
  end

  DRAWINGS["fixedincome/breakeven-inflation-rate"] = lambda do |d|
    nominal, real = ->(t) { 4.75 - 0.6 * Math.exp(-t / 7.2) }, ->(t) { 2.5 - 0.8 * Math.exp(-t / 7.2) }
    items = [[:fill, (1..30).map { |t| [t, nominal.(t)] } + (1..30).map { |t| [31 - t, real.(31 - t)] }, :n], [:line, nominal, :a], [:line, real, :o], [:gap, 10, 2.3, 4.6, :m, ["Expected inflation: 2.3%", "Inflation: 2.3%"], :right], [:dot, 10, 4.6, :a, ["Normal Treasury: 4.6%", "Normal: 4.6%"], :up], [:dot, 10, 2.3, :o, ["Inflation-protected: 2.3%", "Protected: 2.3%"], :down]]
    d.plot(["Yield of US government bonds", "Yield of US government bonds"], [1, 30], [1.2, 5.3], items, :ticks => [[2, "2 years"], [10, "10"], [20, "20"], [30, "30"]])
  end

  DRAWINGS["fixedincome/corporate-borrowing-cost-ecb"] = lambda do |d|
    d.areas(["The width is the share of new loans, the height the rate", "Width: share of loans, height: rate"], [60, 3.2, :o, ["Rate: 3.2%", "3.2%"], ["60% of the loans", "60%"], :a], [40, 4.2, :o, ["Rate: 4.2%", "4.2%"], ["40% of the loans", "40%"], :a])
  end

  DRAWINGS["fixedincome/credit-spread"] = lambda do |d|
    d.share(["Yield of the company bond: 6%", "Company bond: 6%"], [4, :o, ["Government bond of the same maturity", "Government bond"], "4%"], [2, :m, ["Credit spread", "Credit spread"], "2%"], :tone => :a)
  end

  DRAWINGS["fixedincome/dollar-duration"] = lambda do |d|
    price = ->(y, c, n) { (1..n).sum { |i| c / (1 + y / 200.0)**i } + 100 / (1 + y / 200.0)**n }
    line = ->(y) { 100 - 1.88 * (y - 5) }
    items = [[:line, line, :n, true], [:line, ->(y) { price.(y, 2.5, 4) }, :m], [:line, [[5, 100], [6, 100]], :m, true], [:gap, 6, 100, 98.12, :a, ["1.88 lower", "1.88 lower"], :right], [:dot, 5, 100, :o, ["Price: 100", "Price: 100"], :upright]]
    d.given(d.plot(["Price of the bond", "Price of the bond"], [3.6, 7.4], [95, 103.2], items, :ticks => [[4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"]], :xname => ["Yield", "Yield"]),
            [["Modified duration: 1.88% for each point", "Modified duration: 1.88"], :a], [["Curve: the price at each yield", "Curve: price at each yield"], :m, :line])
  end

  DRAWINGS["fixedincome/eiopa-symmetric-adjustment"] = lambda do |d|
    d.ruler(["Equity index", "Equity index"], 96, 114, [[100, :o, ["Average of 36 months: 100", "Average: 100"], :down], [110, :a, ["Index today: 110", "Today: 110"]]], :spans => [[100, 108, :n, ["Band of 8%", "Band: 8%"]], [108, 110, :b, nil]])
  end

  DRAWINGS["fixedincome/excess-bond-premium"] = lambda do |d|
    d.stack(["Spread: 1.0 point", "Spread: 1.0 point"], [0.6, :o, ["Fitted spread, for expected default", "Fitted: default risk"]], [0.4, :a, ["Excess bond premium", "Excess bond premium"]])
  end

  DRAWINGS["fixedincome/federal-reserve-svensson-parameters"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [0, 30], [-2.3, 5.4], [[:line, ->(m) { 4.2 }, :a, true], [:line, ->(m) { -d.slope(2.5).(m) }, :o], [:line, ->(m) { 1.5 * d.hump(2.5).(m) }, :v], [:line, ->(m) { d.hump(10).(m) }, :g], [:line, ->(m) { 4.2 - d.slope(2.5).(m) + 1.5 * d.hump(2.5).(m) + d.hump(10).(m) }, :m], [:dot, 10, 4.56, :m, ["Yield at ten years: 4.56%", "4.56%"], :up], [:text, 29.8, 3.65, ["Level: 4.2", "Level"], :a, :end], [:text, 4, -0.95, ["Slope", "Slope"], :o, :start], [:text, 4, 0.85, ["First curvature", "Curvature 1"], :v, :mid], [:text, 25, 0.68, ["Second curvature", "Curvature 2"], :g, :mid]], :ticks => [[0, ["0 years", "0"]], [10, "10"], [20, "20"], [30, "30"]], :zero => true)
  end

  DRAWINGS["fixedincome/federal-reserve-yield-curve"] = lambda do |d|
    d.rows(4.08, [["Compounded continuously", "Compounded continuously"], :a, [[4, :a, nil, "4.00%"]], 4.08], [["The same return as a yearly rate", "The same return, yearly"], :m, [[4.08, :m, nil, "4.08%"]]])
  end

  DRAWINGS["fixedincome/forward-inflation-index"] = lambda do |d|
    d.plot(["Price index", "Price index"], [0, 12], [298, 311.5], [[:at, 12, :v, nil], [:line, [[0, 300], [12, 306]], :o], [:dot, 0, 300, :a], [:text, 0.05, 303.4, ["Today: 300", "Today: 300"], :a, :start], [:gap, 12, 306, 309.06, :g, nil, :left], [:text, 6.3, 302, ["Expected inflation: 2% a year", "2% a year"], :o, :start], [:dot, 12, 309.06, :m, ["Expected: 309.1", "309.1"], :left], [:text, 11.7, 307.2, ["Seasonal factor of that month: 1.01", "Seasonal factor of that month: 1.01"], :g, :end], [:text, 0.1, 298.6, ["Seasonal factor of the base month: 1.00", "Seasonal factor of the base month: 1.00"], :y, :start]], :ticks => [[0, "0"], [6, "6"], [12, ["12 months", "12"]]])
  end

  DRAWINGS["fixedincome/forward-rate"] = lambda do |d|
    d.plot(["Growth of 100", "Growth of 100"], [0, 2], [99, 110.5], [[:at, 1, :v, ["Year 1", "Year 1"]], [:at, 2, :g, ["Year 2", "Year 2"]], [:line, [[0, 100], [1, 104.5], [2, 109.2]], :a], [:line, [[0, 100], [1, 104]], :o], [:line, [[1, 104], [2, 109.2]], :m, true], [:text, 0.95, 105.8, ["Two years at 4.5% a year", "4.5% a year"], :a, :end], [:text, 0.98, 101.2, ["One year at 4%", "4%"], :o, :end], [:text, 1.55, 103.8, ["The second year: 5.0%", "Then 5.0%"], :m, :start]], :ticks => [[0, "0"]])
  end

  DRAWINGS["fixedincome/forward-rate-agreements-fras"] = lambda do |d|
    d.plot(["What 1 paid on that date is worth today", "Worth today of 1 paid then"], [0, 6], [0.964, 1.003], [[:line, [[0, 1], [3, 0.98], [6, 0.97]], :m], [:line, [[3, 0.967], [6, 0.967]], :v], [:dot, 3, 0.98, :a, ["Start: 0.98", "Start: 0.98"], :upright], [:dot, 6, 0.97, :o], [:text, 5.95, 0.9785, ["End: 0.97", "End: 0.97"], :o, :end], [:text, 2.9, 0.967, ["Three months, or 0.25 years", "0.25 years"], :v, :end]], :ticks => [[0, "Today"], [3, ["3 months", "3 months"]], [6, ["6 months", "6"]]])
  end

  DRAWINGS["fixedincome/fx-forward-rates"] = lambda do |d|
    d.plot(["Growth of 100 in each currency", "Growth of 100"], [0, 1], [99.4, 103.6], [[:at, 1, :g, ["One year", "One year"]], [:line, [[0, 100], [1, 103]], :o], [:line, [[0, 100], [1, 101]], :v], [:dot, 0, 100, :a], [:text, 0.01, 101.7, ["Exchanged today at 1.0000", "Today at 1.0000"], :a, :start], [:text, 0.93, 103.2, ["The currency: 3%", "Currency: 3%"], :o, :end], [:text, 0.97, 100.2, ["The base currency: 1%", "Base: 1%"], :v, :end]])
  end

  DRAWINGS["fixedincome/hqm-corporate-bond-spread"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [1, 30], [3.7, 5.5], [[:line, [[1, 4.25], [5, 4.55], [10, 4.9], [20, 5.2], [30, 5.25]], :a], [:line, [[1, 4.0], [5, 4.1], [10, 4.4], [20, 4.75], [30, 4.8]], :o], [:gap, 10, 4.4, 4.9, :m, ["0.5", "0.5"], :right], [:dot, 10, 4.9, :a, ["Corporate: 4.9%", "Corporate: 4.9%"], :upleft], [:dot, 10, 4.4, :o, ["Treasury: 4.4%", "Treasury: 4.4%"], :downright]], :ticks => [[1, ["1 year", "1"]], [10, "10"], [20, "20"], [30, "30"]])
  end

  DRAWINGS["fixedincome/i-spread"] = lambda do |d|
    swap = ->(t) { 4.75 - 1.15 * Math.exp(-(t + 1) / 8.5) }
    items = [[:line, swap, :o], [:gap, 7, swap.(7), 4.8, :m, ["I-spread: 0.5", "I-spread: 0.5"], :right], [:dot, 7, swap.(7), :o, ["Swap: 4.3%", "Swap: 4.3%"], :downright], [:dot, 7, 4.8, :a, ["Bond: 4.8%", "Bond: 4.8%"], :up]]
    d.given(d.plot(["Yield", "Yield"], [1, 15], [3.6, 5.1], items, :ticks => [[1, "1 year"], [7, "7"], [15, "15"]]), [["Swap rate for each maturity", "Swap rate for each maturity"], :o, :line])
  end

  DRAWINGS["fixedincome/inflation-swap-rate"] = lambda do |d|
    d.ranking([[4.5, :a, ["Nominal yield", "Nominal"], "4.5%"], [2.5, :o, ["Real yield", "Real"], "2.5%"], [1.95, :m, ["Inflation swap rate", "Swap rate"], "1.95%"]], ["Yearly rate for the same maturity", "Yearly rate"])
  end

  DRAWINGS["fixedincome/instantaneous-forward-curve"] = lambda do |d|
    d.plot(["What 1 paid later is worth today", "Worth today of 1 paid later"], [0, 40], [0, 1.05], [[:line, ->(t) { Math.exp(-0.05 * t) }, :a], [:line, [[0, 0.91], [28, 0.0606]], :o, true], [:dot, 10, 0.6065, :a, ["Worth today: 0.607 at ten years", "Worth: 0.607"], :upright], [:text, 21, 0.13, ["Dashed: slope there, -0.0303 a year", "Dashed: -0.0303"], :o, :end]], :ticks => [[0, "0"], [10, ["10 years", "10"]], [20, "20"], [40, "40"]])
  end

  DRAWINGS["fixedincome/key-rate-duration"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [-1.5, 1.5], [88, 113], [[:line, [[-1.5, 111.7], [-1, 107.62], [0, 100], [1, 93.1], [1.5, 89.9]], :m], [:dot, -1, 107.62, :a, ["One point lower: 107.62", "Lower: 107.62"], :upright], [:dot, 0, 100, :v, ["Today: 100", "Today: 100"], :upright], [:dot, 1, 93.1, :o, ["One point higher: 93.10", "Higher: 93.10"], :downleft], [:line, [[-1, 89.5], [0, 89.5]], :g], [:text, -0.5, 90.6, ["Step: 1 point", "Step: 1 point"], :g]], :ticks => [[-1, "-1"], [0, "0"], [1, "+1"]], :xname => ["Change in the ten-year rate", "Ten-year rate"])
  end

  DRAWINGS["fixedincome/loan-payment"] = lambda do |d|
    r, pay = 0.04 / 12, 1432.25
    left = (0..60).map { |i| k = i * 6; [i / 2.0, [(300_000 * (1 + r)**k - pay * ((1 + r)**k - 1) / r) / 1000, 0].max] }
    items = [[:fill, left + [[0, 0]], :b], [:line, left, :a], [:dot, 0, 300, :a, ["Loan: 300,000", "Loan: 300,000"], :upright], [:line, [[0, 18], [30, 18]], :v], [:text, 11, 32, ["360 payments of 1,432", "360 payments of 1,432"], :v, :mid]]
    d.given(d.plot(["Loan that is left", "Loan that is left"], [0, 30], [0, 350], items, :left => 8, :ticks => [[0, "Start"], [10, "Year 10"], [20, "Year 20"], [30, "Year 30"]]), [["Interest: 0.333% a month on what is left", "Interest: 0.333% a month"], :o])
  end

  DRAWINGS["fixedincome/macaulay-duration"] = lambda do |d|
    worth = [9.1, 8.3, 7.5, 6.8, 68.3]
    items = worth.each_with_index.map { |v, i| [:bar, i + 1, v, 0, :a, 0.3] }
    items += worth.each_with_index.map { |v, i| [:text, i + 1, v + 3, d.s("#{i + 1} x #{d.num(v)} = #{d.num([9.1, 16.5, 22.5, 27.3, 341.5][i])}", d.num([9.1, 16.5, 22.5, 27.3, 341.5][i])), :o, :mid] }
    items += [[:fill, [[4.17, 0], [4.02, -10], [4.32, -10]], :m], [:text, 3.92, -9, ["Weighted average: 4.17 years", "Average: 4.17 years"], :m, :end]]
    d.given(d.plot(["Payments of the bond", "Payments of the bond"], [0.4, 5.6], [-12, 78], items, :zero => true, :ticks => (1..5).map { |i| [i, i == 1 ? "Year 1" : i.to_s] }),
            [["Payments, worth 100 together today", "Payments, worth 100 today"], :a, :bar], [["Each payment times its years, 417 together", "Times their years: 417"], :o])
  end

  DRAWINGS["fixedincome/mcculloch-cubic-spline"] = lambda do |d|
    d.plot(["Discount factor by maturity", "Discount factor by maturity"], [0, 10], [0, 1.15], [[:line, [[0, 1], [5, 0]], :o], [:line, [[0, 0], [5, 0.82], [10, 0]], :o], [:line, [[5, 0], [10, 0.65]], :o], [:line, [[0, 1], [5, 0.82], [10, 0.65]], :m, true], [:dot, 0, 1, :a, ["1", "1"], :upright], [:dot, 5, 0.82, :a, ["0.82", "0.82"], :up], [:dot, 10, 0.65, :a, ["0.65", "0.65"], :up], [:dot, 2.5, 0.91, :m, ["The sum: 0.91", "Sum: 0.91"], :upright], [:text, 7.5, 0.13, ["Basis functions", "Basis"], :o], [:text, 6.3, 0.92, ["Dashed: the sum of the three", "Dashed: sum"], :m, :start]], :ticks => [[0, "0"], [2.5, "2.5"], [5, ["5 years", "5"]], [10, "10"]])
  end

  DRAWINGS["fixedincome/moody-s-corporate-bond-yields"] = lambda do |d|
    d.pillars([["Aaa bonds: 5.1%", "Aaa: 5.1%"], :o, [[5.1, :o, nil, "5.1%"]]], [["Baa bonds: 6.0%", "Baa: 6.0%"], :a, [[6.0, :a, nil, "6.0%"]]], :line_at => 5.1, :note => ["Difference: 0.9 points", "Difference: 0.9 points"], :note_at => 5.55, :note_tone => :a)
  end

  DRAWINGS["fixedincome/nelson-siegel-svensson"] = lambda do |d|
    first = ->(t, l) { x = [t, 0.001].max / l; (1 - Math.exp(-x)) / x }
    hump = ->(t, l) { first.(t, l) - Math.exp(-t / l) }
    level, slope, bulge = ->(_) { 4.0 }, ->(t) { -1.5 * first.(t, 2.0) }, ->(t) { 2.0 * hump.(t, 2.0) }
    second = ->(t) { -1.0 * hump.(t, 8.0) }
    rate = ->(t) { level.(t) + slope.(t) + bulge.(t) + second.(t) }
    items = [[:at, 5, :m, nil], [:line, level, :a, true], [:line, slope, :o], [:line, bulge, :v], [:line, second, :g], [:line, rate, :m], [:dot, 5, rate.(5), :m]]
    items += [[:text, 15, 4.25, ["Level: 4", "Level: 4"], :a, :end], [:text, 5.3, -1.2, ["Slope at five years: -0.55", "Slope: -0.55"], :o, :start], [:text, 5.3, 0.85, ["First curvature at five years: +0.57", "Curvature 1: +0.57"], :v, :start], [:text, 15, -0.8, ["Second curvature: -0.21", "Curvature 2: -0.21"], :g, :end], [:text, 5.3, 3.25, ["Rate at five years: 3.81", "Rate: 3.81"], :m, :start]]
    d.given(d.plot(["Rate (%)", "Rate (%)"], [0, 15], [-2.6, 4.6], items, :zero => true, :ticks => [[0, "0"], [5, "5"], [10, "10"], [15, "15"]], :xname => ["Years to maturity", "Years to maturity"]), [["Curve: the four added up", "Curve: the four added up"], :m, :line])
  end

  DRAWINGS["fixedincome/present-value"] = lambda do |d|
    items = [3.85, 3.7, 3.56, 3.42].each_with_index.flat_map { |v, i| [[:bar, i + 1, 4, v, :n, 0.3], [:bar, i + 1, v, 0, :a, 0.3]] }
    items += [[:bar, 4, 104, 88.9, :n, 0.3], [:bar, 4, 88.9, 3.42, :g, 0.3], [:text, 4, 44, ["85.48", "85.48"], :t, :mid], [:text, 4, 93.5, ["Discount", "Discount"], :t, :mid]]
    items += [3.85, 3.7, 3.56].each_with_index.map { |v, i| [:text, i + 1, 8, v.to_s, :a, :mid] } + [[:text, 3.6, 8, ["3.42", "3.42"], :a, :end]]
    d.given(d.plot(["Payments of the bond", "Payments of the bond"], [0.4, 4.6], [0, 110], items, :ticks => [[1, "Half a year"], [2, "1"], [3, "1.5"], [4, "2 years"]]),
            [["Coupons of 4, worth 14.52 today", "Coupons: worth 14.52"], :a, :bar], [["Repayment of 100, worth 85.48", "Repayment: worth 85.48"], :g, :bar], [["Discounted at a yield of 8%", "Discounted at 8%"], :o])
  end

  DRAWINGS["fixedincome/rate-shift-ladder"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [-2.4, 2.4], [92, 109], [[:level, 100, :o, ["Unchanged: 100", "Now: 100"], :start], [:line, [[-2, 105.6], [-1, 102.75], [0, 100], [1, 97.34], [2, 94.76]], :a], [:dot, -2, 105.6, :a, ["105.60", "105.60"], :up], [:dot, -1, 102.75, :a, ["102.75", "102.75"], :up], [:dot, 0, 100, :o], [:dot, 1, 97.34, :a, ["97.34", "97.34"], :down], [:dot, 2, 94.76, :a, ["94.76", "94.76"], :down]], :ticks => [[-2, "-2"], [-1, "-1"], [0, "0"], [1, "+1"], [2, "+2"]], :xname => ["Shift of the curve in points", "Shift (points)"])
  end

  DRAWINGS["fixedincome/rating-transition-matrix"] = lambda do |d|
    from = d.heat([["A", :m], ["BBB", :o], ["BB", :m], ["B", :m], [["Default", "Def."], :m]], [[95, 5, 0, 0, 0], [2, 96, 2, 0, 0], [0, 5, 88, 6, 1], [0, 0, 6, 89, 5], [0, 0, 0, 0, 100]], [1, 1], :most => 150.0)
    d.given(from, [["Row: rating at the start. Column: a year later", "Row: start. Column: a year later"], :m], [["Rated BBB at the start: 100 issuers", "BBB at the start: 100"], :o], [["Still BBB after a year: 96", "Still BBB: 96"], :a])
  end

  DRAWINGS["fixedincome/short-rate-model"] = lambda do |d|
    d.plot(["Short rate (%)", "Short rate (%)"], [0, 8], [1.5, 4.7], [[:level, 4, :o, ["Long-run level: 4%", "Level: 4%"], :start], [:line, [0, 0.4, 0.2, 0.5, 0.1, -0.3, 0.2, 0.5, 0.2, -0.2, -0.4, 0.1, 0.4, 0.2, -0.2, 0.1, 0.3].each_with_index.map { |e, i| [i / 2.0, 4 - 2 * Math.exp(-0.25 * i) + e * 0.7] }, :g], [:line, ->(t) { 4 - 2 * Math.exp(-0.5 * t) }, :a], [:dot, 0, 2, :v, ["Today: 2%", "Today: 2%"], :downright], [:text, 3.4, 3.05, ["Mean reversion speed: 0.5", "Speed: 0.5"], :a, :start], [:text, 7.9, 2.0, ["Random shocks of 1%", "Shocks: 1%"], :g, :end], [:text, 4.2, 2.7, ["Path with random shocks", "One shock path"], :g, :start]], :ticks => [[0, "0"], [4, ["4 years", "4"]], [8, "8"]])
  end

  DRAWINGS["fixedincome/smith-wilson-curve"] = lambda do |d|
    d.plot(["Discount factor by maturity", "Discount factor by maturity"], [0, 40], [0.1, 1.08], [[:fill, (0..40).map { |t| [t, Math.exp(-0.041 * t)] } + (0..40).map { |t| [t, Math.exp(-0.041 * t) + 0.056 * [t / 10.0, 1].min] }.reverse, :o], [:line, ->(t) { Math.exp(-0.041 * t) }, :a], [:line, (0..40).map { |t| [t, Math.exp(-0.041 * t) + 0.056 * [t / 10.0, 1].min] }, :m], [:at, 10, :v, ["10 years", "10 years"]], [:dot, 10, 0.72, :m, ["With market prices: 0.72", "With: 0.72"], :upright], [:text, 9.0, 0.42, ["Without prices: 0.664", "Without: 0.664"], :a, :end], [:text, 20, 0.62, ["The market prices add 0.056", "Market: +0.056"], :o, :start]], :ticks => [[0, "0"], [20, "20"], [40, "40"]])
  end

  DRAWINGS["fixedincome/survival-curve"] = lambda do |d|
    d.plot(["Chance of no default so far (%)", "Chance of no default (%)"], [0, 5], [87, 101.5], [[:fill, [[0, 87], [0, 100], [2, 98.02], [2, 87]], :p], [:fill, [[2, 87], [2, 98.02], [5, 89.58], [5, 87]], :p], [:line, ->(t) { 100 * Math.exp(-0.01 * [t, 2].min - 0.03 * [t - 2, 0].max) }, :m], [:dot, 5, 89.58, :m], [:text, 4.97, 93.6, ["89.6%", "89.6%"], :m, :end], [:text, 1, 100.4, ["Default rate: 1% a year", "1% a year"], :a, :mid], [:text, 3.7, 96.5, ["Default rate: 3% a year", "3% a year"], :a, :mid], [:text, 1, 89, ["For 2 years", "2 years"], :o], [:text, 3.4, 89, ["For 3 years", "3 years"], :o]], :ticks => [[0, "0"], [2, "2"], [5, ["5 years", "5"]]])
  end

  DRAWINGS["fixedincome/swap-rates"] = lambda do |d|
    d.rows(4.515, [["Floating leg: 1 paid at the start", "Start: 1"], :a, [[1, :a]]], [["Floating leg: the same 1 paid at the end, worth 0.842", "End: 0.842"], :o, [[0.842, :o]], 1], [["Fixed leg: the annuity, five yearly factors, worth 4.515", "Annuity: 4.515"], :v, [[0.966, :v, nil, ["0.966", "0.97"]], [0.934, :v, nil, ["0.934", "0.93"]], [0.902, :v, nil, ["0.902", "0.90"]], [0.871, :v, nil, ["0.871", "0.87"]], [0.842, :v, nil, ["0.842", "0.84"]]]], :high => d.s(46, 42))
  end

  DRAWINGS["fixedincome/swaption-prices"] = lambda do |d|
    d.given(d.areas(["Value of the put on each payment, per unit", "Put on each payment, per unit"], [1, 3, :o, "0.003", ["Year 1: pays 4", "Year 1"], :a], [1, 6, :o, "0.006", ["Year 2: pays 4", "Year 2"], :a], [1, 9, :o, "0.009", ["Year 3: pays 104", "Year 3"], :a]), ["Year 1: 4 x 0.003 = 0.01", :m], ["Year 2: 4 x 0.006 = 0.02", :m], ["Year 3: 104 x 0.009 = 0.94", :m])
  end

  DRAWINGS["fixedincome/taylor-series-price-change"] = lambda do |d|
    d.plot(["Change of the price (%)", "Change of the price (%)"], [0, 3.4], [-16, 1], [[:at, 3, :v, ["3 points more", "+3 points"]], [:line, [[0, 0], [3.4, -15.05]], :a], [:line, ->(x) { -4.425 * x + 0.5 * 22.9 * x * x / 100 }, :m], [:gap, 3, -13.28, -12.24, :o], [:text, 2.93, -4.0, ["Convexity: +1.0", "Convexity: +1.0"], :o, :end], [:text, 1.35, -9.4, ["Duration alone: -13.3", "Duration: -13.3"], :a, :end]], :ticks => [[0, "0"], [1, "1"], [2, "2"]])
  end

  DRAWINGS["fixedincome/term-premium"] = lambda do |d|
    d.rows(4.3, [["Fitted yield of the bond", "Fitted yield"], :a, [[4.3, :a, nil, "4.3%"]]], [["Expected average of the short rate", "Expected short rate"], :o, [[3.8, :o, nil, "3.8%"], [0.5, :m, nil, "0.5%"]]])
  end

  DRAWINGS["fixedincome/term-structure-of-interest-rates"] = lambda do |d|
    d.plot(["Rate in each year (%)", "Rate in each year (%)"], [0, 2], [2.4, 5.7], [[:fill, [[0, 3], [1, 3], [1, 4], [0, 4]], :m], [:fill, [[1, 4], [2, 4], [2, 5.01], [1, 5.01]], :m], [:line, [[0, 4], [2, 4]], :a], [:line, [[0, 3], [1, 3]], :o], [:line, [[1, 5.01], [2, 5.01]], :m, true], [:at, 1, :v, ["Year 1", "Year 1"]], [:at, 2, :g, ["Year 2", "Year 2"]], [:text, 0.05, 4.25, ["Two years: 4% a year", "2 years: 4%"], :a, :start], [:text, 0.05, 2.65, ["One year: 3%", "1 year: 3%"], :o, :start], [:text, 1.1, 5.25, ["Second year alone: 5.0%", "Then: 5.0%"], :m, :start]])
  end

  DRAWINGS["fixedincome/time-value-of-money"] = lambda do |d|
    d.plot(["What 100 is worth today", "What 100 is worth today"], [0, 10], [50, 108], [[:line, ->(t) { 100 * 1.05**-t }, :m], [:level, 100, :a, ["Paid later: 100", "Paid later: 100"], :end], [:at, 5, :v, ["Time: 5 years", "Time: 5 years"]], [:dot, 5, 78.35, :m, ["Worth today: 78.4", "78.4"], :downleft], [:text, 5.6, 85, ["Discount rate: 5% a year", "Rate: 5%"], :o, :start]], :ticks => [[0, "0"], [10, "10"]])
  end

  DRAWINGS["fixedincome/total-return"] = lambda do |d|
    d.plot(["Value of the index", "Value of the index"], [0, 5], [99.8, 101.15], [[:line, [[0, 100], [1, 100.3], [2, 100.1], [3, 100.6], [4, 100.5]], :a], [:line, [[4, 100.5], [5, 100.9]], :o], [:dot, 4, 100.5, :a, ["Day 4: 100.5", "Day 4: 100.5"], :down], [:dot, 5, 100.9, :m, ["Index after 5 days: 100.9", "100.9"], :up], [:text, 4.35, 100.8, ["Return of day 5: 0.4%", "Day 5: 0.4%"], :o, :end], [:text, 0.1, 101.0, ["Index value", "Index"], :a, :start]], :ticks => [[0, "Start"], [1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"]], :xname => "Days")
  end

  DRAWINGS["fixedincome/treasury-floating-rate-notes-frns"] = lambda do |d|
    d.given(d.zoom(["Paid after 91 days: 101.14", "Paid after 91 days: 101.14"], :a, [1.14, :a], [100, :n, nil, ["Price today: 100", "Price today: 100"]], [[1.01, :o, ["Index rate: 4.0% a year", "Rate: 4.0%"]], [0.13, :v, ["Margin over the index: 0.5%", "Margin: 0.5%"]]]), ["Interest over 91 days: 1.01 plus a margin of 0.13", :m])
  end

  DRAWINGS["fixedincome/treasury-forward-prices"] = lambda do |d|
    d.given(d.ruler(["Price of the note", "Price of the note"], 98.8, 100.6, [[99.5, :m, ["Forward price: 99.5", "Forward: 99.5"], :down], [100, :a, ["Price today: 100", "Today: 100"]]], spans: [[99.5, 100, :m, ["Carry: 0.5, coupon less interest", "Carry 0.5"]]]),
            [["Borrowing at 4% a year, the repo rate, costs 2", "Borrowing costs 2, at 4% a year"], :v], [["180 days", "180 days"], :g], [["Coupon paid on the last day: 2.5", "Coupon: 2.5"], :o], [["Interest accrued today: 0", "Accrued today: 0"], :y], [["Interest accrued at delivery: 0", "Accrued then: 0"], :e])
  end

  DRAWINGS["fixedincome/treasury-futures-basis"] = lambda do |d|
    d.given(d.terms(["What comes in and what goes out over 90 days", "In and out over 90 days"], [99, :a, ["Futures price times factor: 99", "Futures"]], [0.5, :g, ["Accrued at delivery: 0.5", "Accrued"]], [2, :v, ["Coupon received: 2", "Coupon"]], [-99.5, :o, ["Note price paid today: 99.5", "Price paid"]], [-0.8, :y, ["Accrued interest paid: 0.8", "Accrued paid"]], [1.2, :m, ["Gain: 1.2", "Gain: 1.2"]]), ["Paid today: 99.5 + 0.8 = 100.3", :o], ["1.2 on 100.3 in 90 days: 4.8% a year", :m])
  end

  DRAWINGS["fixedincome/treasury-inflation-protected-securities-tips"] = lambda do |d|
    d.rows(4.5, [["Ordinary Treasury: nominal yield", "Ordinary: nominal yield"], :a, [[4.5, :a, nil, "4.5%"]]], [["Inflation-protected Treasury: real yield", "Protected: real yield"], :o, [[2, :o, nil, "2.0%"], [2.5, :m, nil, ["Expected inflation: 2.5%", "Inflation: 2.5%"]]]])
  end

  DRAWINGS["fixedincome/treasury-securities"] = lambda do |d|
    d.given(d.rows(104, [["Paid after half a year: 2, and after a year: 2 and 100", "Half a year: 2, a year: 2 and 100"], :t, [[2, :a, nil, "2"], [2, :a, nil, "2"], [100, :n, nil, "100"]]], [["Worth today at 5%: 1.95 + 1.90 + 95.18 = 99.04", "At 5%: 1.95 + 1.90 + 95.18 = 99.04"], :o, [[1.95, :a, nil, ""], [1.9, :a, nil, ""], [95.18, :n, nil, "95.18"]], 104]), ["Coupon: 2", :a], ["Half years: 1 and 2", :v])
  end

  DRAWINGS["fixedincome/vasicek-fong-exponential-spline"] = lambda do |d|
    d.given(d.signed(nil, [0.55, 0.30, -0.20, 0.25, -0.15, 0.12, 0.08, 0.03, 0.02], :a, :labels => (1..9).map { |i| i.to_s }, :xname => "Term"), [["Sum of the nine weights: 1.00", "Sum: 1.00"], :a])
  end

  DRAWINGS["fixedincome/yield-curve-spread"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [1, 12], [3.8, 4.7], [[:line, [[1, 3.92], [2, 4.0], [3, 4.1], [5, 4.28], [7, 4.4], [10, 4.5], [12, 4.54]], :m], [:line, [[2, 4.0], [10, 4.0]], :o, true], [:gap, 10, 4.0, 4.5, :m, ["0.5", "0.5"], :right], [:dot, 2, 4.0, :o, ["Two years: 4.0%", "2 years: 4.0%"], :downright], [:dot, 10, 4.5, :a, ["Ten years: 4.5%", "10 years: 4.5%"], :up]], :ticks => [[2, "2"], [5, "5"], [10, ["10 years", "10"]]])
  end

  DRAWINGS["fixedincome/yield-to-maturity"] = lambda do |d|
    price = ->(y, c, n) { (1..n).sum { |i| c / (1 + y / 200.0)**i } + 100 / (1 + y / 200.0)**n }
    curve = ->(y) { price.(y, 2.0, 6) }
    items = [[:line, [[1, 98.61], [4.5, 98.61]], :m, true], [:line, [[4.5, 88], [4.5, 98.61]], :o, true], [:line, curve, :m], [:dot, 4.5, 98.61, :m], [:text, 1.1, 96.4, ["Price in the market: 98.61", "Price: 98.61"], :m, :start], [:text, 4.62, 89.2, ["Yield to maturity: 4.5%", "Yield: 4.5%"], :o, :start]]
    d.given(d.plot(["Value of the payments", "Value of the payments"], [1, 8], [88, 110], items, :ticks => [[2, "2%"], [4, "4%"], [6, "6%"], [8, "8%"]], :xname => ["Yield", "Yield"]),
            [["Six coupons of 2", "Six coupons of 2"], :a], [["Repayment of 100", "Repayment of 100"], :g], [["Curve: their value at each yield", "Curve: value at each yield"], :m, :line])
  end

  DRAWINGS["fixedincome/yield-to-worst"] = lambda do |d|
    d.pillars([["If held to maturity", "Maturity"], :a, [[5.0, :a, nil, "5.0%"]]], [["If called early", "Called"], :o, [[4.6, :o, nil, "4.6%"]]], :line_at => 4.6, :note => ["Yield to worst: 4.6%", "To worst: 4.6%"], :note_at => 4.6)
  end

  DRAWINGS["fixedincome/z-spread"] = lambda do |d|
    curve = ->(t) { 2.45 + 1.25 * t - 0.3 * t * t }
    items = [[:fill, (0..20).map { |i| t = 0.2 + i * 0.05; [t, curve.(t) + 1] } + (0..20).map { |i| t = 1.2 - i * 0.05; [t, curve.(t)] }, :v], [:line, curve, :o], [:line, ->(t) { curve.(t) + 1 }, :v], [:dots, [[0.5, 3.0], [1, 3.4]], :o], [:dots, [[0.5, 4.0], [1, 4.4]], :v],
             [:text, 0.5, 2.68, ["3.0%", "3.0%"], :o, :mid], [:text, 1, 3.08, ["3.4%", "3.4%"], :o, :mid], [:text, 0.5, 4.14, ["4.0%", "4.0%"], :v, :mid], [:text, 1, 4.54, ["4.4%", "4.4%"], :v, :mid], [:text, 0.75, 3.72, ["Z-spread: 1 point", "Z-spread: 1"], :v, :mid]]
    d.given(d.plot(["Rate for each payment", "Rate for each payment"], [0.2, 1.2], [2.2, 4.9], items, :ticks => [[0.5, "6 months"], [1, "1 year"]]), [["Government rates", "Government rates"], :o, :line], [["Payments: 3 and 103", "Payments: 3 and 103"], :a], [["Accrued interest: 0", "Accrued: 0"], :m])
  end

  DRAWINGS["fixedincome/zero-coupon-curve"] = lambda do |d|
    d.given(d.rows(104, [["Price 100: coupons of 2 and the last payment of 102", "Price: 100"], :t, [[2, :a], [2, :a], [100, :n]]], [["First coupon, 2, times its factor 0.9804 = 1.96", "First coupon: 1.96"], :v, [[1.96, :v], [98.04, :m, nil, ["Last payment of 102 is worth 98.04", "Last: 98.04"]]], 104]), ["Last payment: 102, worth 98.04 today", :m], ["Factor for one year: 98.04 / 102 = 0.9612", :m], ["Coupon: 4% a year", :a], ["Payments a year: 2", :o])
  end

  DRAWINGS["fixedincome/bank-of-england-yield-curve"] = lambda do |d|
    d.given(d.plot(["Value today of 1 pound, by the year in which it is paid", "Value today of 1 pound"],[-0.3, 30.6],[0.0, 1.12],[[:line,[[0,1],[0.5,0.98],[1,0.961],[1.5,0.942],[2,0.923],[2.5,0.905],[3,0.887],[3.5,0.869],[4,0.852],[4.5,0.835],[5,0.819],[5.5,0.803],[6,0.787],[6.5,0.771],[7,0.756],[7.5,0.741],[8,0.726],[8.5,0.712],[9,0.698],[9.5,0.684],[10,0.67],[10.5,0.657],[11,0.644],[11.5,0.631],[12,0.619],[12.5,0.607],[13,0.595],[13.5,0.583],[14,0.571],[14.5,0.56],[15,0.549],[15.5,0.538],[16,0.527],[16.5,0.517],[17,0.507],[17.5,0.497],[18,0.487],[18.5,0.477],[19,0.468],[19.5,0.458],[20,0.449],[20.5,0.44],[21,0.432],[21.5,0.423],[22,0.415],[22.5,0.407],[23,0.399],[23.5,0.391],[24,0.383],[24.5,0.375],[25,0.368],[25.5,0.361],[26,0.353],[26.5,0.346],[27,0.34],[27.5,0.333],[28,0.326],[28.5,0.32],[29,0.313],[29.5,0.307],[30,0.301]],:m],[:dot,10,0.67032,:m,["In 10 years: 0.67", "0.67"],:upright],[:dot,25,0.367879,:n,["In 25 years: 0.37", "0.37"],:up]],:ticks=>[[0,["Today", "Today"]],[10,["10 years", "10"]],[25,["25 years", "25"]]]), [["Rate for 10 years: 0.04", "Rate: 0.04"],:a], [["Years: 10", "Years: 10"],:o])
  end

  DRAWINGS["fixedincome/constant-maturity-swap-cms"] = lambda do |d|
    swap = [4.0, 4.1, 4.2, 4.3, 4.4].each_with_index.map { |v, i| [i + 1, v] }
    cms = [4.0, 4.15, 4.3, 4.45, 4.6].each_with_index.map { |v, i| [i + 1, v] }
    items = [[:fill, cms + swap.reverse, :v], [:line, swap, :o], [:line, cms, :a], [:dots, swap, :o], [:dots, cms, :a],
             [:text, 3.3, 4.53, ["Paid by the swap (CMS rate)", "CMS rate"], :a, :end], [:text, 5, 4.14, ["Forward 10-year swap rate", "Forward swap rate"], :o, :end]]
    d.given(d.plot(["Ten-year swap rate for each payment", "Ten-year swap rate"], [0.7, 5.3], [3.9, 4.7], items, :ticks => (1..5).map { |i| [i, i.to_s] }, :xname => ["Year of the payment", "Year of the payment"]),
            [["Average CMS rate: 4.29%", "Average CMS rate: 4.29%"], :a, :line], [["Average unadjusted rate: 4.19%", "Average unadjusted rate: 4.19%"], :o, :line], [["Average convexity adjustment: 0.10%", "Convexity adjustment: 0.10%"], :v, :bar])
  end

  DRAWINGS["fixedincome/traded-swap-rates"] = lambda do |d|
    trades = { 1 => [4.74, 4.78, 4.80, 4.83, 4.85], 2 => [4.66, 4.68, 4.72, 4.74, 4.79], 3 => [4.55, 4.57, 4.60, 4.65, 4.67], 4 => [4.60, 4.62, 4.65, 4.70, 4.72], 5 => [4.74, 4.76, 4.79, 4.81, 4.86] }
    middle = trades.map { |x, v| [x, v[2]] }
    items = [[:line, middle, :a], [:dots, trades.flat_map { |x, v| (v - [v[2]]).map { |y| [x, y] } }, :o], *middle.map { |x, y| [:dot, x, y, :a] }, [:text, 4.16, 4.61, ["Median of five: 4.65%", "4.65%"], :a, :start]]
    d.given(d.plot(["Fixed rate (%)", "Fixed rate (%)"], [0.6, 5.4], [4.5, 4.9], items, :ticks => { 1 => "1 year", 2 => "2", 3 => "5", 4 => "10", 5 => "30" }.to_a, :xname => ["Maturity of the swap in years", "Maturity of the swap in years"]),
            [["One swap traded that day", "One swap traded that day"], :o, :dot], [["Median rate of each maturity", "Median rate of each maturity"], :a, :line])
  end

  # a hundred equal loans, two of which default
  DRAWINGS["fixedincome/credit-risk"] = lambda do |d|
    columns = d.s(25, 20)
    rows = 100 / columns
    failed = d.s([32, 69], [27, 74])
    loans = (0..99).flat_map do |i|
      x, y = i % columns + 1, rows - 1 - i / columns
      failed.include?(i) ? [[:bar, x, y + 0.1, y + 0.58, :v, 0.4], [:bar, x, y + 0.58, y + 0.9, :o, 0.4]] : [[:bar, x, y + 0.1, y + 0.9, :n, 0.4]]
    end
    d.given(d.plot(["A hundred loans of 1,000 each", "A hundred loans of 1,000"], [0.4, columns + 0.6], [0, rows], loans, :ticks => [], :high => d.s(150, 110)),
            ["Two loans default: 2%", :o, :bar], ["Lost on each of them: 60%", :v, :bar], ["Lent in total: 100,000", :g])
  end

  # the step from one rate to the next, counted in hundredths of a percentage point
  DRAWINGS["fixedincome/basis-points"] = lambda do |d|
    marks = (0..25).map { |i| [:line, [[i % 5 == 0 ? 5.55 : 5.75, 4 + i / 100.0], [6.25, 4 + i / 100.0]], i % 5 == 0 ? :g : :n] }
    d.given(d.plot(["Interest rate", "Interest rate"], [0, 10], [3.95, 4.31],
                   [*marks, [:line, [[0, 4], [5, 4], [5, 4.25], [10, 4.25]], :t], [:text, 2, 4.02, ["Before: 4.00%", "Before: 4%"], :o], [:text, 8, 4.27, ["After: 4.25%", "After: 4.25%"], :a],
                    [:text, 6.5, 4.12, ["25 basis points", "25 basis points"], :g, :start]],
                   :ticks => [], :high => d.s(210, 190)),
            ["Each small mark is one basis point, 0.01%", :g, :line])
  end

  DRAWINGS["fixedincome/mortgage-pass-through-cash-flows"] = lambda do |d|
    r, left, rows = 0.0718 / 12, 1_000_000.0, []
    (1..360).each do |k|
      smm = 1 - (1 - 0.002 * [k, 30].min)**(1 / 12.0)
      planned = left * r / (1 - (1 + r)**-(361 - k)) - left * r
      early = smm * (left - planned)
      rows << [k / 12.0, left * 0.0643 / 12, planned, early]
      left -= planned + early
    end
    rows = rows.each_with_index.select { |_, i| (i % 6).zero? || i == 29 || i == 359 }.map(&:first)
    sums = ->(n) { rows.map { |x, *v| [x, v.first(n).sum] } }
    between = ->(n) { sums.(n) + sums.(n - 1).reverse }
    items = [[:fill, between.(1), :n], [:fill, between.(2), :g], [:fill, between.(3), :o], [:line, sums.(3), :m], [:dot, 2.5, 10_378, :m, ["Month 30: 10,378", "Month 30: 10,378"], :right],
             [:text, 5, 1700, ["Interest", "Interest"], :m, :mid], [:text, 21, 3300, ["Repaid on schedule", "On schedule"], :g, :start], [:text, 9.5, 8000, ["Repaid early", "Repaid early"], :o, :start]]
    d.given(d.plot(["Paid to the investors each month", "Paid to the investors each month"], [0, 30], [0, 11_600], items, :ticks => [[0, "Start"], [10, "Year 10"], [20, "Year 20"], [30, "Year 30"]]),
            [["Pool left in month 30: 905,512", "Pool left: 905,512"], :a], [["On schedule: 873", "On schedule: 873"], :g], [["Early: 0.5143% of the rest", "Early: 0.5143%"], :o])
  end

  DRAWINGS["fixedincome/mortgage-pass-through-measures"] = lambda do |d|
    fast, slow = [40, 30, 15, 10, 5], [10, 15, 20, 25, 30]
    items = fast.each_with_index.flat_map { |v, i| [[:bar, i + 0.81, 0, v, :a, 0.17], [:bar, i + 1.19, 0, slow[i], :n, 0.17], [:text, i + 0.81, v + 1.5, v.to_s, :a], [:text, i + 1.19, slow[i] + 1.5, slow[i].to_s, :m]] }
    items += [[:line, [[2.1, 23], [2.1, 43]], :a, true], [:line, [[3.5, 0], [3.5, 43]], :m, true], [:text, 2.1, 45.5, ["Fast: 2.1 years on average", "Fast: 2.1 years"], :a], [:text, 3.6, 45.5, ["Slow: 3.5 years on average", "Slow: 3.5 years"], :m, :start]]
    d.plot(["Principal repaid after each year, of 100", "Principal repaid each year, of 100"], [0.5, 5.5], [0, 50], items, :ticks => (1..5).map { |i| [i, ["Year #{i}", i.to_s]] })
  end

  # what the bonds pay each year, as high as what is due
  DRAWINGS["fixedincome/dedicated-bond-portfolio"] = lambda do |d|
    d.given(d.plot(["Received from the bonds", "Received from the bonds"], [0.4, 2.6], [0, 12_500],
                   [[:bar, 1, 0, 10_000, :n, 0.3], [:bar, 1, 10_000, 10_400, :b, 0.3], [:bar, 2, 0, 10_400, :b, 0.3],
                    [:text, 1, 11_400, ["Due: 10,400", "Due: 10,400"], :t], [:text, 2, 11_400, ["Due: 10,400", "Due: 10,400"], :t]],
                   :ticks => [[1, "Year 1"], [2, "Year 2"]], :high => d.s(210, 190)),
            ["Paid by the bill", :n, :bar], ["Paid by the bond", :a, :bar])
  end

  DRAWINGS["fixedincome/dedicated-portfolio-cash-flows"] = lambda do |d|
    d.flow([3000, :a, ["Cash before", "Cash before"]], [8000, :o, ["From the bonds", "From the bonds"]], [60, :v, ["Interest", "Interest on the cash"]], [-10_000, :g, ["Amount due", "Amount due"], false, "-10,000"], [nil, :m, ["Cash left", "Cash left"]])
  end

  DRAWINGS["fixedincome/immunized-bond-portfolio"] = lambda do |d|
    d.ruler(["Duration in years", "Duration in years"], 0, 20,
            [[5, :o, ["Half in this bond: 5 years", "Half here: 5"]], [15, :o, ["Half in this bond: 15 years", "Half here: 15"]], [10, :v, ["Amount due: 10 years", "Amount due: 10"], :down], [0, :m, "0", :down], [20, :m, "20", :down]])
  end

  # both values for each change in rates: the bonds pay after 2 and 18 years, the amount is due after 10
  DRAWINGS["fixedincome/immunized-portfolio-surplus"] = lambda do |d|
    bonds = ->(h) { 50 * Math.exp(-0.02 * h) + 50 * Math.exp(-0.18 * h) }
    due = ->(h) { 100 * Math.exp(-0.1 * h) }
    d.given(d.plot(["Value today", "Value today"], [-3.3, 3.3], [70, 145],
                   [[:line, due, :o], [:line, bonds, :a], [:dot, -3, 138.9, :a, ["Bonds: 138.9", "Bonds: 138.9"], :right], [:dot, -3, 135.0, :o, ["Amount due: 135.0", "Due: 135.0"], :downleft], [:dot, 0, 100, :m, ["Equal at 100", "Equal at 100"], :upright]],
                   :ticks => [[-3, "-3%"], [-1.5, "-1.5%"], [0, "0%"], [1.5, "+1.5%"], [3, "+3%"]], :xname => ["Change in all rates", "Change in all rates"], :high => d.s(250, 220)),
            ["Value of the bonds", :a, :line], ["Value of the amount due", :o, :line])
  end
end
