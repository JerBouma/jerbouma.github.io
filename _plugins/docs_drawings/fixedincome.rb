# Plain diagrams for the fixed income pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["fixedincome/affordable-loan"] = lambda do |d|
    d.rows(540, [["Payments of 1,500 a month: 540,000 in total", "1,500 a month: 540,000 in total"], :a, [[540, :a, nil, ["360 payments", "360 payments"]]]], [["Interest at 4% a year takes 225,808 of it", "Interest at 4% takes 225,808"], :o, [[314.2, :m, nil, ["Loan: 314,192", "Loan: 314,192"]], [225.8, :o, nil, ["Interest", "Interest"]]]], [["The loan runs for 360 months, or 30 years", "The loan runs for 360 months"], :v, [[18, :v, nil, "", 30]]], :high => d.s(46, 42))
  end

  DRAWINGS["fixedincome/amortization-schedule"] = lambda do |d|
    d.share(["First payment on a balance of 400,000", "First payment, balance 400,000"], [2393, :o, ["Interest at 7.18% a year", "Interest at 7.18%"], "2,393"], [316, :m, ["Repaid", "Repaid"], "316"], :tone => :a)
  end

  DRAWINGS["fixedincome/asset-swap-spread"] = lambda do |d|
    d.rows(103, [["Worth on the swap curve", "Worth on the swap curve"], :a, [[103, :a]]], [["Price in the market, 2 less", "Market price, 2 less"], :o, [[101, :o]], 103], [["Annuity, which spreads the 2 over the years", "Annuity, to spread the 2"], :v, [[4.6, :v]]], :high => d.s(46, 42))
  end

  DRAWINGS["fixedincome/bond-analytics"] = lambda do |d|
    d.share(["What the payments are worth today: 91.02", "Worth today: 91.02"], [8.16, :b, ["Nine coupons", "Coupons"], "8.16"], [82.86, :a, ["Last coupon and the repayment of 100", "Last coupon and the 100"], "82.86"])
  end

  DRAWINGS["fixedincome/bond-equivalent-yield"] = lambda do |d|
    d.plot(["Value of the bill", "Value of the bill"], [0, 365], [98.9, 103.4], [[:at, 91, :o, ["91 days", "91 days"]], [:line, [[0, 99.2], [91, 100]], :a], [:line, [[91, 100], [365, 102.4]], :m, true], [:dot, 0, 99.2, :a], [:dot, 91, 100, :a, ["100", "100"], :upleft], [:text, 105, 99.4, ["Discount yield: 0.8 of the 100 in 91 days, or 3.16% in 360", "Discount yield: 3.16%"], :a, :start], [:text, 362, 102.75, ["At this pace 3.23% in 365 days", "3.23% in a year"], :m, :end]], :ticks => [[0, "0"], [365, ["365 days", "365"]]])
  end

  DRAWINGS["fixedincome/bond-universe"] = lambda do |d|
    d.flow([5.0, :a, ["Yield of the bond", "Bond"]], [-4.2, :o, ["Treasury of the same maturity", "Treasury"]], [nil, :m, ["G-spread", "G-spread"]])
  end

  DRAWINGS["fixedincome/breakeven-inflation-rate"] = lambda do |d|
    d.pillars([["Nominal yield: 4.6%", "Nominal: 4.6%"], :a, [[4.6, :a, nil, "4.6%"]]], [["Real yield: 2.3%", "Real: 2.3%"], :o, [[2.3, :o, nil, "2.3%"], [2.3, :m, nil, "2.3%"]]], :note => ["Breakeven inflation", "Inflation"], :note_at => 3.45, :note_tone => :m)
  end

  DRAWINGS["fixedincome/bucketed-delta"] = lambda do |d|
    d.rows(112, [["Paid after one year: 6, and after two: 106", "Paid after year 1: 6, year 2: 106"], :v, [[6, :a], [106, :a]]], [["Worth today with both rates at 3%: 105.74", "Worth at 3%: 105.74"], :o, [[5.83, :o, nil, ["5.8", ""]], [99.91, :o]], 112], [["With the two-year rate at 4%: 1.91 less", "Two-year rate at 4%: 1.91 less"], :m, [[5.83, :m, nil, ["5.8", ""]], [98.0, :m]], 112])
  end

  DRAWINGS["fixedincome/carry-and-roll-down"] = lambda do |d|
    d.share(["Total over a year: 2.71", "Total: 2.71"], [1.5, :a, ["Carry: yield less financing", "Carry"], "1.50"], [1.21, :o, ["Roll-down: priced on a lower rate", "Roll-down"], "1.21"])
  end

  DRAWINGS["fixedincome/compounding"] = lambda do |d|
    d.plot(["Growth of 100", "Growth of 100"], [0, 20], [60, 500], [[:at, 20, :v, nil], [:line, ->(t) { 100 * 1.08**t }, :a], [:line, [[0, 100], [20, 260]], :m, true], [:text, 12.5, 385, ["8% a year on everything: 466", "8% a year: 466"], :a, :end], [:text, 19.6, 185, ["8% on the first 100 only: 260", "Without: 260"], :m, :end], [:text, 0.3, 215, ["Interest added once a year", "Once a year"], :o, :start]], :ticks => [[0, "0"], [10, "10"], [20, ["20 years", "20"]]])
  end

  DRAWINGS["fixedincome/convexity"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [2.5, 7.5], [80, 125], [[:line, ->(y) { r = y / 200.0; 2.5 * (1 - (1 + r)**-20) / r + 100 * (1 + r)**-20 }, :m], [:line, [[3, 117.17], [7, 85.79]], :t, true], [:dot, 3, 117.17, :a, ["Yield down: 117.17", "Down: 117.17"], :upright], [:dot, 7, 85.79, :o, ["Yield up: 85.79", "Up: 85.79"], :downleft], [:dot, 5, 100, :v, ["Price: 100", "Price: 100"], :downleft]], :ticks => [[3, "3%"], [4, "4%"], [5, "5%"], [6, "6%"], [7, "7%"]])
  end

  DRAWINGS["fixedincome/corporate-borrowing-cost-ecb"] = lambda do |d|
    d.areas(["The width is the share of new loans, the height the rate", "Width: share of loans, height: rate"], [60, 3.2, :o, ["Rate: 3.2%", "3.2%"], ["60% of the loans", "60%"], :a], [40, 4.2, :o, ["Rate: 4.2%", "4.2%"], ["40% of the loans", "40%"], :a])
  end

  DRAWINGS["fixedincome/credit-default-swap-cds-spread"] = lambda do |d|
    d.rows(4, [["Payment if the issuer defaults, worth today", "Payment on default, today"], :a, [[3, :a]]], [["Premium of 1 a year while it survives, worth today", "Premium of 1 a year, today"], :o, [[1, :o, nil, "", 4]]])
  end

  DRAWINGS["fixedincome/credit-spread"] = lambda do |d|
    d.share(["Yield of the company bond: 6%", "Company bond: 6%"], [4, :o, ["Government bond of the same maturity", "Government bond"], "4%"], [2, :m, ["For the credit risk", "Credit risk"], "2%"], :tone => :a)
  end

  DRAWINGS["fixedincome/dollar-duration"] = lambda do |d|
    d.rows(100, [["Price: 100", "Price: 100"], :o, [[100, :o]]], [["One point more yield takes off 1.88%", "One point more takes off 1.88%"], :a, [[98.12, :n, nil, "98.12"], [1.88, :a]]])
  end

  DRAWINGS["fixedincome/duration-metrics"] = lambda do |d|
    d.rows(4.558, [["Macaulay duration in years", "Macaulay duration in years"], :a, [[4.558, :a, nil, "4.558"]]], [["Modified duration: divided by 1 and half the yield of 6%", "Modified: divided by 1.03"], :o, [[4.425, :m, nil, "4.425"]], 4.558])
  end

  DRAWINGS["fixedincome/effective-duration"] = lambda do |d|
    d.ruler(["Price of the bond", "Price of the bond"], 91, 98, [[91.87, :o, ["Yield of 6%: 91.87", "6%: 91.87"]], [94.49, :v, ["Yield of 5%: 94.49", "5%: 94.49"], :down], [97.2, :a, ["Yield of 4%: 97.20", "4%: 97.20"]]], :spans => [[91.87, 94.49, :p, nil], [94.49, 97.2, :b, nil]])
  end

  DRAWINGS["fixedincome/effective-yield"] = lambda do |d|
    d.rows(100, [["Share in the value of the index", "Share in the index"], :a, [[60, :a, nil, "60%"], [40, :a, nil, "40%"]]], [["Yield of each bond", "Yield of each bond"], :o, [[60, :o, nil, "4.0%"], [40, :o, nil, "5.0%"]]])
  end

  DRAWINGS["fixedincome/eiopa-symmetric-adjustment"] = lambda do |d|
    d.ruler(["Equity index", "Equity index"], 96, 114, [[100, :o, ["Average of 36 months: 100", "Average: 100"], :down], [110, :a, ["Index today: 110", "Today: 110"]]], :spans => [[100, 108, :n, ["Band of 8%", "Band: 8%"]], [108, 110, :b, nil]])
  end

  DRAWINGS["fixedincome/excess-bond-premium"] = lambda do |d|
    d.stack(["Spread: 1.0 point", "Spread: 1.0 point"], [0.6, :o, ["Fitted spread, for expected default", "Fitted: default risk"]], [0.4, :a, ["What is left: the premium", "Left: the premium"]])
  end

  DRAWINGS["fixedincome/federal-reserve-svensson-parameters"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [0, 30], [-1.2, 5.4], [[:line, ->(m) { 4.2 }, :a, true], [:line, ->(m) { -d.slope(2.5).(m) }, :o], [:line, ->(m) { 1.5 * d.hump(2.5).(m) }, :v], [:line, ->(m) { d.hump(10).(m) }, :g], [:line, ->(m) { 4.2 - d.slope(2.5).(m) + 1.5 * d.hump(2.5).(m) + d.hump(10).(m) }, :m], [:dot, 10, 4.56, :m, ["Yield at ten years: 4.56%", "4.56%"], :up], [:text, 29.8, 3.65, ["Level: 4.2", "Level"], :a, :end], [:text, 4, -0.95, ["Slope", "Slope"], :o, :start], [:text, 4, 0.85, ["First hump", "Hump 1"], :v, :mid], [:text, 25, 0.68, ["Second hump", "Hump 2"], :g, :mid]], :ticks => [[0, ["0 years", "0"]], [10, "10"], [20, "20"], [30, "30"]], :zero => true)
  end

  DRAWINGS["fixedincome/federal-reserve-yield-curve"] = lambda do |d|
    d.rows(4.08, [["Compounded continuously", "Compounded continuously"], :a, [[4, :a, nil, "4.00%"]], 4.08], [["The same return as a yearly rate", "The same return, yearly"], :m, [[4.08, :m, nil, "4.08%"]]])
  end

  DRAWINGS["fixedincome/fitted-bond-curve"] = lambda do |d|
    d.terms(["What each term adds to the rate at seven years (%)", "Rate at seven years (%)"], [4.5, :a, ["Level", "Level"]], [-0.33, :o, ["Slope", "Slope"]], [0.2, :v, ["First hump", "Hump 1"]], [0.14, :g, ["Second hump", "Hump 2"]], [4.51, :m, ["Fitted rate", "Fitted"]])
  end

  DRAWINGS["fixedincome/forward-inflation-index"] = lambda do |d|
    d.plot(["Price index", "Price index"], [0, 12], [298, 311.5], [[:at, 12, :v, nil], [:line, [[0, 300], [12, 306]], :o], [:dot, 0, 300, :a], [:text, 0.05, 303.4, ["Today: 300", "Today: 300"], :a, :start], [:gap, 12, 306, 309.06, :g, nil, :left], [:text, 6.3, 302, ["Expected inflation: 2% a year", "2% a year"], :o, :start], [:dot, 12, 309.06, :m, ["Expected: 309.1", "309.1"], :left], [:text, 11.7, 307.2, ["Seasonal factor of the month: 1.01", "Season: 1.01"], :g, :end], [:text, 0.1, 298.6, ["Seasonal factor of the base month: 1.00", "Base month: 1.00"], :y, :start]], :ticks => [[0, "0"], [6, "6"], [12, ["12 months", "12"]]])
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
    d.ruler(["Yield (%)", "Yield (%)"], 4.0, 5.1, [[4.3, :o, ["Swap rate: 4.3%", "Swap: 4.3%"], :down], [4.8, :a, ["Yield of the bond: 4.8%", "Bond: 4.8%"]]], :spans => [[4.3, 4.8, :m, ["I-spread: 0.5", "0.5"]]])
  end

  DRAWINGS["fixedincome/inflation-swap-rate"] = lambda do |d|
    d.ranking([[4.5, :a, ["Nominal yield", "Nominal"], "4.5%"], [2.5, :o, ["Real yield", "Real"], "2.5%"], [1.95, :m, ["Inflation swap rate", "Swap rate"], "1.95%"]], ["Yearly rate for the same maturity", "Yearly rate"])
  end

  DRAWINGS["fixedincome/instantaneous-forward-curve"] = lambda do |d|
    d.plot(["What 1 paid later is worth today", "Worth today of 1 paid later"], [0, 40], [0, 1.05], [[:line, ->(t) { Math.exp(-0.05 * t) }, :a], [:line, [[0, 0.91], [28, 0.0606]], :o, true], [:dot, 10, 0.6065, :a, ["0.607 at ten years", "0.607"], :upright], [:text, 21, 0.13, ["The slope there: -0.0303 a year", "Slope: -0.0303"], :o, :end]], :ticks => [[0, "0"], [10, ["10 years", "10"]], [20, "20"], [40, "40"]])
  end

  DRAWINGS["fixedincome/issuer-spreads"] = lambda do |d|
    d.plot(["Spread of the issuer (points)", "Spread (points)"], [0, 12], [0.3, 1.18], [[:line, [[2, 0.5], [10, 1.0]], :m], [:line, [[5, 0.3], [5, 0.6875]], :v, true], [:dot, 2, 0.5, :a, ["First bond: 0.5", "First: 0.5"], :downright], [:dot, 10, 1.0, :o, ["Second bond: 1.0", "Second: 1.0"], :upleft], [:dot, 5, 0.6875, :m, ["0.69", "0.69"], :downright], [:at, 2, :g, ["2 years", "2"]], [:at, 5, :v, ["5 years", "5"]], [:at, 10, :y, ["10 years", "10"]]])
  end

  DRAWINGS["fixedincome/key-rate-duration"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [-1.5, 1.5], [88, 113], [[:line, [[-1.5, 111.7], [-1, 107.62], [0, 100], [1, 93.1], [1.5, 89.9]], :m], [:dot, -1, 107.62, :a, ["One point lower: 107.62", "Lower: 107.62"], :upright], [:dot, 0, 100, :v, ["Today: 100", "Today: 100"], :upright], [:dot, 1, 93.1, :o, ["One point higher: 93.10", "Higher: 93.10"], :downleft], [:line, [[-1, 89.5], [0, 89.5]], :g], [:text, -0.5, 90.6, ["Step: 1 point", "Step: 1 point"], :g]], :ticks => [[-1, "-1"], [0, "0"], [1, "+1"]], :xname => ["Change in the ten-year rate", "Ten-year rate"])
  end

  DRAWINGS["fixedincome/kim-wright-term-premium"] = lambda do |d|
    d.plot(["Rate over the next two years (%)", "Rate, next two years (%)"], [0, 2], [3.3, 5.1], [[:line, [[0, 4.8], [2, 3.6]], :p], [:level, 4.6, :a, ["Fitted yield: 4.6%", "Fitted: 4.6%"], :end], [:level, 4.2, :o, ["Expected on average: 4.2%", "Expected: 4.2%"], :start]], :ticks => [[0, "Today"], [1, ["1 year", "1 year"]], [2, ["2 years", "2"]]])
  end

  DRAWINGS["fixedincome/loan-payment"] = lambda do |d|
    d.share(["360 payments of 1,432: 515,610", "360 payments: 515,610"], [300, :a, ["The loan", "The loan"], "300,000"], [215.6, :o, ["Interest at 4% a year", "Interest at 4%"], "215,610"], :tone => :v)
  end

  DRAWINGS["fixedincome/macaulay-duration"] = lambda do |d|
    d.rows(417, [["Worth today: 100", "Worth today: 100"], :a, [[9.1, :a], [8.3, :a], [7.5, :a], [6.8, :a], [68.3, :a, nil, "68.3"]]], [["Each payment times the years until it is paid: 417", "Each payment times its years: 417"], :o, [[9.1, :o], [16.5, :o], [22.5, :o], [27.3, :o], [341.5, :o, nil, ["Five times 68.3: 341.5", "5 times 68.3"]]]])
  end

  DRAWINGS["fixedincome/mcculloch-cubic-spline"] = lambda do |d|
    d.plot(["Discount factor by maturity", "Discount factor by maturity"], [0, 10], [0, 1.15], [[:line, [[0, 1], [5, 0]], :o], [:line, [[0, 0], [5, 0.82], [10, 0]], :o], [:line, [[5, 0], [10, 0.65]], :o], [:line, [[0, 1], [5, 0.82], [10, 0.65]], :m, true], [:dot, 0, 1, :a, ["1", "1"], :upright], [:dot, 5, 0.82, :a, ["0.82", "0.82"], :up], [:dot, 10, 0.65, :a, ["0.65", "0.65"], :up], [:dot, 2.5, 0.91, :m, ["The sum: 0.91", "Sum: 0.91"], :upright], [:text, 7.5, 0.13, ["Basis functions", "Basis"], :o]], :ticks => [[0, "0"], [2.5, "2.5"], [5, ["5 years", "5"]], [10, "10"]])
  end

  DRAWINGS["fixedincome/moody-s-corporate-bond-yields"] = lambda do |d|
    d.pillars([["Aaa bonds: 5.1%", "Aaa: 5.1%"], :o, [[5.1, :o, nil, "5.1%"]]], [["Baa bonds: 6.0%", "Baa: 6.0%"], :a, [[5.1, :a, nil, "5.1%"], [0.9, :b, nil, "0.9%"]]], :line_at => 5.1, :note => ["For the weaker credit", "Weaker"], :note_at => 5.55, :note_tone => :a)
  end

  DRAWINGS["fixedincome/nelson-siegel-fitted-bond-curve"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [0, 20], [3.1, 4.75], [[:fill, (0..80).map { |i| [i / 4.0, 4.3] } + (0..80).map { |i| [i / 4.0, 4.3 - d.slope(2).(i / 4.0)] }.reverse, :o], [:fill, (0..80).map { |i| [i / 4.0, 4.3 - d.slope(2).(i / 4.0)] } + (0..80).map { |i| [i / 4.0, 4.3 - d.slope(2).(i / 4.0) + d.hump(2).(i / 4.0)] }.reverse, :v], [:line, ->(m) { 4.3 }, :a], [:line, ->(m) { 4.3 - d.slope(2).(m) }, :o], [:line, ->(m) { 4.3 - d.slope(2).(m) + d.hump(2).(m) }, :v], [:text, 19.8, 4.45, ["Level: 4.3", "Level: 4.3"], :a, :end], [:text, 6.2, 3.68, ["The slope takes off 0.37 at five years", "Slope: -0.37"], :o, :start], [:text, 2.6, 3.95, ["", ""], :v], [:dot, 5, 4.22, :v], [:text, 5, 4.44, ["Hump adds 0.29: 4.22", "Hump: +0.29"], :v]], :ticks => [[0, "0"], [5, ["5 years", "5"]], [10, "10"], [20, "20"]])
  end

  DRAWINGS["fixedincome/nelson-siegel-model"] = lambda do |d|
    d.plot(["Zero rate by maturity (%)", "Zero rate by maturity (%)"], [0, 15], [-1.0, 5.0], [[:line, ->(m) { 3.5 }, :a, true], [:line, d.slope(1.5), :o], [:line, ->(m) { -d.hump(1.5).(m) }, :v], [:line, ->(m) { 3.5 + d.slope(1.5).(m) - d.hump(1.5).(m) }, :m], [:dot, 5, 3.54, :m, ["Zero rate at five years: 3.54%", "3.54%"], :up], [:text, 14.8, 2.95, ["Level: 3.5", "Level"], :a, :end], [:text, 3, 0.75, ["Slope", "Slope"], :o, :start], [:text, 3, -0.78, ["Trough", "Trough"], :v, :mid]], :ticks => [[0, "0"], [5, ["5 years", "5"]], [10, "10"], [15, "15"]], :zero => true)
  end

  DRAWINGS["fixedincome/nelson-siegel-svensson"] = lambda do |d|
    d.flow([4, :a, ["Level", "Level"]], [-0.55, :o, ["Slope", "Slope"]], [0.57, :v, ["First hump", "Hump 1"]], [-0.21, :g, ["Second hump", "Hump 2"]], [nil, :m, ["Rate at five years", "Rate"]])
  end

  DRAWINGS["fixedincome/par-yield"] = lambda do |d|
    d.rows(1.94, [["Discount factors of the two payments: 1.94", "The two discount factors: 1.94"], :v, [[0.98, :v], [0.96, :v]]], [["The last one, 0.04 short of 1", "The last one, 0.04 short of 1"], :o, [[0.96, :o]], 1], [["That gap, twice a year: 0.08", "That gap, twice a year: 0.08"], :a, [[0.04, :a, nil, "", 2]]], :high => d.s(46, 42))
  end

  DRAWINGS["fixedincome/present-value"] = lambda do |d|
    d.rows(116, [["Paid: four coupons of 4 and the 100", "Paid: four times 4 and the 100"], :a, [[4, :a, nil, ["4", ""], 4], [100, :g]]], [["Worth today at a yield of 8%: 100", "Worth today at 8%: 100"], :o, [[3.85, :a, nil, ""], [3.7, :a, nil, ""], [3.56, :a, nil, ""], [3.42, :a, nil, ""], [85.48, :g, nil, ["The repayment: 85.48", "85.48"]]], 116])
  end

  DRAWINGS["fixedincome/rate-shift-ladder"] = lambda do |d|
    d.plot(["Price of the bond", "Price of the bond"], [-2.4, 2.4], [92, 109], [[:level, 100, :o, ["Unchanged: 100", "Now: 100"], :start], [:line, [[-2, 105.6], [-1, 102.75], [0, 100], [1, 97.34], [2, 94.76]], :a], [:dot, -2, 105.6, :a, ["105.60", "105.60"], :up], [:dot, -1, 102.75, :a, ["102.75", "102.75"], :up], [:dot, 0, 100, :o], [:dot, 1, 97.34, :a, ["97.34", "97.34"], :down], [:dot, 2, 94.76, :a, ["94.76", "94.76"], :down]], :ticks => [[-2, "-2"], [-1, "-1"], [0, "0"], [1, "+1"], [2, "+2"]], :xname => ["Shift of the curve in points", "Shift (points)"])
  end

  DRAWINGS["fixedincome/rating-transition-matrix"] = lambda do |d|
    d.share(["100 issuers rated BBB at the start", "100 issuers rated BBB"], [96, :a, ["Still BBB after a year, the other 4 moved", "Still BBB, 4 moved"], "96"], [4, :m, nil, "4"], :tone => :o)
  end

  DRAWINGS["fixedincome/short-rate-model"] = lambda do |d|
    d.plot(["Short rate (%)", "Short rate (%)"], [0, 8], [1.5, 4.7], [[:level, 4, :o, ["Long-run level: 4%", "Level: 4%"], :start], [:line, [0, 0.4, 0.2, 0.5, 0.1, -0.3, 0.2, 0.5, 0.2, -0.2, -0.4, 0.1, 0.4, 0.2, -0.2, 0.1, 0.3].each_with_index.map { |e, i| [i / 2.0, 4 - 2 * Math.exp(-0.25 * i) + e * 0.7] }, :g], [:line, ->(t) { 4 - 2 * Math.exp(-0.5 * t) }, :a], [:dot, 0, 2, :v, ["Today: 2%", "Today: 2%"], :downright], [:text, 3.4, 3.05, ["Pulled back at a speed of 0.5", "Speed: 0.5"], :a, :start], [:text, 7.9, 2.0, ["Random shocks of 1%", "Shocks: 1%"], :g, :end]], :ticks => [[0, "0"], [4, ["4 years", "4"]], [8, "8"]])
  end

  DRAWINGS["fixedincome/smith-wilson-curve"] = lambda do |d|
    d.plot(["Discount factor by maturity", "Discount factor by maturity"], [0, 40], [0.1, 1.08], [[:fill, (0..40).map { |t| [t, Math.exp(-0.041 * t)] } + (0..40).map { |t| [t, Math.exp(-0.041 * t) + 0.056 * [t / 10.0, 1].min] }.reverse, :o], [:line, ->(t) { Math.exp(-0.041 * t) }, :a], [:line, (0..40).map { |t| [t, Math.exp(-0.041 * t) + 0.056 * [t / 10.0, 1].min] }, :m], [:at, 10, :v, ["10 years", "10 years"]], [:dot, 10, 0.72, :m, ["0.72", "0.72"], :upright], [:text, 9.0, 0.42, ["Ultimate rate alone: 0.664", "Alone: 0.66"], :a, :end], [:text, 20, 0.62, ["The market prices add 0.056", "Market: +0.056"], :o, :start]], :ticks => [[0, "0"], [20, "20"], [40, "40"]])
  end

  DRAWINGS["fixedincome/survival-curve"] = lambda do |d|
    d.plot(["Chance of no default so far (%)", "Chance of no default (%)"], [0, 5], [87, 101.5], [[:fill, [[0, 87], [0, 100], [2, 98.02], [2, 87]], :p], [:fill, [[2, 87], [2, 98.02], [5, 89.58], [5, 87]], :p], [:line, ->(t) { 100 * Math.exp(-0.01 * [t, 2].min - 0.03 * [t - 2, 0].max) }, :m], [:dot, 5, 89.58, :m], [:text, 4.97, 93.6, ["89.6%", "89.6%"], :m, :end], [:text, 1, 100.4, ["Default rate: 1% a year", "1% a year"], :a, :mid], [:text, 3.7, 96.5, ["Default rate: 3% a year", "3% a year"], :a, :mid], [:text, 1, 89, ["For 2 years", "2 years"], :o], [:text, 3.4, 89, ["For 3 years", "3 years"], :o]], :ticks => [[0, "0"], [2, "2"], [5, ["5 years", "5"]]])
  end

  DRAWINGS["fixedincome/swap-rates"] = lambda do |d|
    d.rows(4.515, [["1 at the start", "1 at the start"], :a, [[1, :a]]], [["The same 1 paid at the end, worth 0.842", "1 at the end: 0.842"], :o, [[0.842, :o]], 1], [["Annuity: 1 a year for five years, worth 4.515", "Annuity, five years: 4.515"], :v, [[0.966, :v, nil, ["0.966", "0.97"]], [0.934, :v, nil, ["0.934", "0.93"]], [0.902, :v, nil, ["0.902", "0.90"]], [0.871, :v, nil, ["0.871", "0.87"]], [0.842, :v, nil, ["0.842", "0.84"]]]], :high => d.s(46, 42))
  end

  DRAWINGS["fixedincome/swaption-prices"] = lambda do |d|
    d.areas(["Value of the put on each payment, per unit", "Put on each payment, per unit"], [1, 3, :o, "0.003", ["Year 1: pays 4", "Pays 4"], :a], [1, 6, :o, "0.006", ["Year 2: pays 4", "Pays 4"], :a], [1, 9, :o, "0.009", ["Year 3: pays 104", "Pays 104"], :a])
  end

  DRAWINGS["fixedincome/taylor-series-price-change"] = lambda do |d|
    d.plot(["Change of the price (%)", "Change of the price (%)"], [0, 3.4], [-16, 1], [[:at, 3, :v, ["3 points more", "+3 points"]], [:line, [[0, 0], [3.4, -15.05]], :a], [:line, ->(x) { -4.425 * x + 0.5 * 22.9 * x * x / 100 }, :m], [:gap, 3, -13.28, -12.24, :o], [:text, 2.93, -4.0, ["Convexity adds back 1.0", "Convexity: +1.0"], :o, :end], [:text, 1.35, -9.4, ["Duration alone: -13.3", "Duration: -13.3"], :a, :end]], :ticks => [[0, "0"], [1, "1"], [2, "2"]])
  end

  DRAWINGS["fixedincome/term-premium"] = lambda do |d|
    d.rows(4.3, [["Fitted yield of the bond", "Fitted yield"], :a, [[4.3, :a, nil, "4.3%"]]], [["Expected average of the short rate", "Expected short rate"], :o, [[3.8, :o, nil, "3.8%"], [0.5, :m, nil, "0.5%"]]])
  end

  DRAWINGS["fixedincome/term-structure-of-interest-rates"] = lambda do |d|
    d.plot(["Rate in each year (%)", "Rate in each year (%)"], [0, 2], [2.4, 5.7], [[:fill, [[0, 3], [1, 3], [1, 4], [0, 4]], :m], [:fill, [[1, 4], [2, 4], [2, 5.01], [1, 5.01]], :m], [:line, [[0, 4], [2, 4]], :a], [:line, [[0, 3], [1, 3]], :o], [:line, [[1, 5.01], [2, 5.01]], :m, true], [:at, 1, :v, ["Year 1", "Year 1"]], [:at, 2, :g, ["Year 2", "Year 2"]], [:text, 0.05, 4.25, ["Two years: 4% a year", "2 years: 4%"], :a, :start], [:text, 0.05, 2.65, ["One year: 3%", "1 year: 3%"], :o, :start], [:text, 1.1, 5.25, ["Second year alone: 5.0%", "Then: 5.0%"], :m, :start]])
  end

  DRAWINGS["fixedincome/time-value-of-money"] = lambda do |d|
    d.plot(["What 100 is worth today", "What 100 is worth today"], [0, 10], [50, 108], [[:line, ->(t) { 100 * 1.05**-t }, :m], [:level, 100, :a, ["Paid later: 100", "Paid later: 100"], :end], [:at, 5, :v, ["Wait: 5 years", "5 years"]], [:dot, 5, 78.35, :m, ["Worth today: 78.4", "78.4"], :downleft], [:text, 5.6, 85, ["It loses 5% for each year of waiting", "5% a year"], :o, :start]], :ticks => [[0, "0"], [10, "10"]])
  end

  DRAWINGS["fixedincome/total-return"] = lambda do |d|
    d.plot(["Value of the index", "Value of the index"], [0, 5], [99.8, 101.15], [[:line, [[0, 100], [1, 100.3], [2, 100.1], [3, 100.6], [4, 100.5]], :a], [:line, [[4, 100.5], [5, 100.9]], :o], [:dot, 4, 100.5, :a, ["Day 4: 100.5", "Day 4: 100.5"], :down], [:dot, 5, 100.9, :m, ["100.9", "100.9"], :up], [:text, 4.35, 100.8, ["Return of day 5: 0.4%", "Day 5: 0.4%"], :o, :end]], :ticks => [[0, "Start"], [1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"]])
  end

  DRAWINGS["fixedincome/treasury-floating-rate-notes-frns"] = lambda do |d|
    d.zoom(["Paid after 91 days: 101.14", "Paid after 91 days: 101.14"], :a, [1.14, :a], [100, :n, nil, ["Price today: 100", "Price today: 100"]], [[1.01, :o, ["Index rate: 4.0% a year", "Rate: 4.0%"]], [0.13, :v, ["Margin: 0.5%", "0.5%"]]])
  end

  DRAWINGS["fixedincome/treasury-forward-prices"] = lambda do |d|
    d.ruler(["Price of the note", "Price of the note"], 98.8, 100.6, [[99.5, :o, ["Forward price: 99.5", "Forward: 99.5"], :down], [100, :a, ["Price today: 100", "Today: 100"]]], :spans => [[99.5, 100, :m, ["Carry: 0.5", "0.5"]]])
  end

  DRAWINGS["fixedincome/treasury-futures-basis"] = lambda do |d|
    d.terms(["What comes in and what goes out over 90 days", "In and out over 90 days"], [99, :a, ["Futures price times factor", "Futures"]], [0.5, :g, ["Accrued at delivery", "Accrued"]], [2, :v, ["Coupon on the way", "Coupon"]], [-99.5, :o, ["Price paid today", "Price paid"]], [-0.8, :y, ["Accrued interest paid", "Accrued"]], [1.2, :m, ["Left", "Left"]])
  end

  DRAWINGS["fixedincome/treasury-inflation-protected-securities-tips"] = lambda do |d|
    d.rows(4.5, [["Ordinary Treasury: nominal yield", "Ordinary: nominal yield"], :a, [[4.5, :a, nil, "4.5%"]]], [["Inflation-protected Treasury: real yield", "Protected: real yield"], :o, [[2, :o, nil, "2.0%"], [2.5, :m, nil, ["Expected inflation: 2.5%", "Inflation: 2.5%"]]]])
  end

  DRAWINGS["fixedincome/treasury-securities"] = lambda do |d|
    d.rows(104, [["Paid after half a year: 2, and after a year: 2 and 100", "Half a year: 2, a year: 2 and 100"], :v, [[2, :a, nil, ["2", ""]], [2, :a, nil, ["2", ""]], [100, :n]]], [["Worth today at a yield of 5%: 99.04", "Worth today at 5%: 99.04"], :o, [[1.95, :a, nil, ""], [1.9, :a, nil, ""], [95.18, :n, nil, "95.18"]], 104])
  end

  DRAWINGS["fixedincome/vasicek-fong-exponential-spline"] = lambda do |d|
    d.signed(["The nine weights", "The nine weights"], [0.55, 0.30, -0.20, 0.25, -0.15, 0.12, 0.08, 0.03, 0.02], :a, :labels => (1..9).map { |i| "a#{i}" })
  end

  DRAWINGS["fixedincome/yield-curve-spread"] = lambda do |d|
    d.plot(["Yield by maturity (%)", "Yield by maturity (%)"], [1, 12], [3.8, 4.7], [[:line, [[1, 3.92], [2, 4.0], [3, 4.1], [5, 4.28], [7, 4.4], [10, 4.5], [12, 4.54]], :m], [:line, [[2, 4.0], [10, 4.0]], :o, true], [:gap, 10, 4.0, 4.5, :m, ["0.5", "0.5"], :right], [:dot, 2, 4.0, :o, ["Two years: 4.0%", "2 years: 4.0%"], :downright], [:dot, 10, 4.5, :a, ["Ten years: 4.5%", "10 years: 4.5%"], :up]], :ticks => [[2, "2"], [5, "5"], [10, ["10 years", "10"]]])
  end

  DRAWINGS["fixedincome/yield-to-maturity"] = lambda do |d|
    d.share(["Price of 98.61 at a yield of 4.5%", "98.61 at a yield of 4.5%"], [11.11, :a, ["Six coupons of 2", "Coupons"], "11.11"], [87.5, :g, ["The repayment of 100", "The 100"], "87.50"], :tone => :o)
  end

  DRAWINGS["fixedincome/yield-to-worst"] = lambda do |d|
    d.pillars([["If held to maturity", "Maturity"], :a, [[5.0, :a, nil, "5.0%"]]], [["If called early", "Called"], :o, [[4.6, :o, nil, "4.6%"]]], :line_at => 4.6, :note => ["The worst: 4.6%", "4.6%"], :note_at => 4.6)
  end

  DRAWINGS["fixedincome/z-spread"] = lambda do |d|
    d.pillars([["3 after half a year", "Pays 3"], :a, [[3, :o, nil, "3.0%"], [1, :v, nil, "1%"]]], [["103 after a year", "Pays 103"], :a, [[3.4, :o, nil, "3.4%"], [1, :v, nil, "1%"]]], :note => ["Z-spread on both", "Z-spread"], :note_at => 3.9, :note_tone => :v)
  end

  DRAWINGS["fixedincome/zero-coupon-curve"] = lambda do |d|
    d.rows(104, [["Two payments a year, each half of the 4% coupon", "Two payments a year"], :o, [[2, :a], [2, :a], [100, :n]]], [["First coupon, times its discount factor of 0.9804", "First, times 0.9804"], :v, [[1.96, :v], [98.04, :m, nil, ["Left for the last payment: 98.04", "Last payment: 98.04"]]], 104])
  end

  DRAWINGS["fixedincome/bank-of-england-yield-curve"] = lambda do |d|
    d.given(d.plot(["Value today of 1 pound, by the year in which it is paid", "Value today of 1 pound"],[-0.3, 30.6],[0.0, 1.12],[[:line,[[0,1],[0.5,0.98],[1,0.961],[1.5,0.942],[2,0.923],[2.5,0.905],[3,0.887],[3.5,0.869],[4,0.852],[4.5,0.835],[5,0.819],[5.5,0.803],[6,0.787],[6.5,0.771],[7,0.756],[7.5,0.741],[8,0.726],[8.5,0.712],[9,0.698],[9.5,0.684],[10,0.67],[10.5,0.657],[11,0.644],[11.5,0.631],[12,0.619],[12.5,0.607],[13,0.595],[13.5,0.583],[14,0.571],[14.5,0.56],[15,0.549],[15.5,0.538],[16,0.527],[16.5,0.517],[17,0.507],[17.5,0.497],[18,0.487],[18.5,0.477],[19,0.468],[19.5,0.458],[20,0.449],[20.5,0.44],[21,0.432],[21.5,0.423],[22,0.415],[22.5,0.407],[23,0.399],[23.5,0.391],[24,0.383],[24.5,0.375],[25,0.368],[25.5,0.361],[26,0.353],[26.5,0.346],[27,0.34],[27.5,0.333],[28,0.326],[28.5,0.32],[29,0.313],[29.5,0.307],[30,0.301]],:m],[:dot,10,0.67032,:m,["In 10 years: 0.67", "0.67"],:upright],[:dot,25,0.367879,:n,["In 25 years: 0.37", "0.37"],:up]],:ticks=>[[0,["Today", "Today"]],[10,["10 years", "10"]],[25,["25 years", "25"]]]), [["Rate for 10 years: 0.04", "Rate: 0.04"],:a], [["Years: 10", "Years: 10"],:o])
  end
end
