# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["technicals/price-transform"] = lambda do |d|
    d.one_day("Typical price", 106)
  end

  DRAWINGS["technicals/average-price"] = lambda do |d|
    d.one_day("Average price", 105, :open => true)
  end

  DRAWINGS["technicals/median-price"] = lambda do |d|
    d.one_day("Median price", 105, :close => false)
  end

  DRAWINGS["technicals/weighted-close-price"] = lambda do |d|
    d.one_day("Weighted close", 106.5)
  end

  DRAWINGS["technicals/pivot-points"] = lambda do |d|
    d.levels_from([[112, "Resistance"], [106, "Pivot", :m, true], [102, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v])
  end

  DRAWINGS["technicals/fibonacci-pivot-points"] = lambda do |d|
    d.levels_from([[116, "R3"], [112.18, "R2"], [109.82, "R1", :v, true], [106, "Pivot", :a, true], [102.18, "S1"], [99.82, "S2"], [96, "S3"]], [["Pivot: 106", "Pivot: 106"], :a], [["Ratio of R1: 0.382", "Ratio: 0.382"], :v], [["High: 110", "High: 110"], :o], [["Low: 100", "Low: 100"], :g])
  end

  DRAWINGS["technicals/camarilla-pivot-points"] = lambda do |d|
    d.levels_from([[113.5, "R4"], [110.75, "R3", :m, true], [109.833], [108.917], [108, "Close", :a, true], [107.083], [106.167], [105.25, "S3"], [102.5, "S4"]], [["Close: 108", "Close: 108"], :a], [["High: 110", "High: 110"], :o], [["Low: 100", "Low: 100"], :v], [["Divisor of R3: 4", "Divisor: 4"], :g])
  end

  DRAWINGS["technicals/woodie-pivot-points"] = lambda do |d|
    d.levels_from([[113, "Resistance"], [106.5, "Pivot", :m, true], [103, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v])
  end

  DRAWINGS["technicals/demark-pivot-points"] = lambda do |d|
    d.levels_from([[114, "Resistance"], [107, "Pivot", :m, true], [104, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v], [["Open: 104", "Open: 104"], :g])
  end

  DRAWINGS["technicals/bollinger-bands"] = lambda do |d|
    d.bands(:bollinger, [["Middle band: 111.5", "Middle: 111.5"], :a], [["Multiplier: 2", "Multiplier: 2"], :v], [["Standard deviation: 1.63", "Std. deviation: 1.63"], :o])
  end

  DRAWINGS["technicals/price-bands"] = lambda do |d|
    d.bands(:price, [["Middle band: 111.5", "Middle: 111.5"], :a], [["Multiplier: 2", "Multiplier: 2"], :v], [["Width: 1.33", "Width: 1.33"], :o])
  end

  DRAWINGS["technicals/moving-average-envelope"] = lambda do |d|
    d.bands(:envelope, [["Middle band: 111.5", "Middle: 111.5"], :a], [["Distance: 2.5%", "Distance: 2.5%"], :o])
  end

  DRAWINGS["technicals/keltner-channels"] = lambda do |d|
    d.bands(:keltner, [["Middle line: 111.2", "Middle: 111.2"], :a], [["Multiplier: 2", "Multiplier: 2"], :v], [["Average true range: 2.02", "Range: 2.02"], :o])
  end

  DRAWINGS["technicals/original-keltner-channels"] = lambda do |d|
    d.bands(:original, [["Middle line: 112.75", "Middle: 112.75"], :a], [["Multiplier: 1", "Multiplier: 1"], :v], [["Average range: 2.14", "Range: 2.14"], :o])
  end

  DRAWINGS["technicals/aberration-bands"] = lambda do |d|
    d.bands(:aberration, [["Middle band: 114.0", "Middle: 114.0"], :a], [["Average true range: 1.9", "Range: 1.9"], :o])
  end

  DRAWINGS["technicals/moving-average-convergence-divergence-macd"] = lambda do |d|
    d.crossing(["MACD line and signal line, with their gap as bars", "MACD and signal line"], Market::MACD, Market::MACD_SIGNAL, [["MACD line: 3.57", "MACD: 3.57"], :a], [["Signal line: 2.74", "Signal: 2.74"], :o])
  end

  DRAWINGS["technicals/percentage-price-oscillator"] = lambda do |d|
    d.crossing(["Oscillator and signal line (%), with their gap as bars", "Oscillator, signal line (%)"], Market::PPO, Market::PPO_SIGNAL, [["Oscillator: 0.8%", "Oscillator: 0.8%"], :a], [["Signal line: 1.27%", "Signal: 1.27%"], :o])
  end

  DRAWINGS["technicals/rate-of-change-roc"] = lambda do |d|
    d.ten_days(["6% lower", "-6%"])
  end

  DRAWINGS["technicals/momentum"] = lambda do |d|
    d.ten_days(["3 lower", "-3"])
  end

  DRAWINGS["technicals/midpoint"] = lambda do |d|
    d.halfway(:close)
  end

  DRAWINGS["technicals/midpoint-price"] = lambda do |d|
    d.halfway(:range)
  end

  DRAWINGS["technicals/average-true-range-atr"] = lambda do |d|
    d.day_ranges(["True range of each day, and its average", "True range, and average"], Market::RANGES, Market::RANGE_LINE, [[0, %w[Start Start]], [20, %w[20 20]], [39, ["Day 40", "40"]]], [["True range today: 4.4", "Today: 4.4"], :a], [["Window: 14 days", "Window: 14 days"], :o], [["Average yesterday: 3.91", "Yesterday: 3.91"], :m])
  end

  DRAWINGS["technicals/normalized-average-true-range"] = lambda do |d|
    d.day_ranges(["True range of each day, and its average", "True range, and average"], Market::RANGES, Market::RANGE_LINE, [[0, %w[Start Start]], [20, %w[20 20]], [39, ["Day 40", "40"]]], [["Average true range: 3.94", "Range: 3.94"], :a], [["Close: 98.50", "Close: 98.50"], :o])
  end

  DRAWINGS["technicals/average-day-range"] = lambda do |d|
    d.day_ranges(["Range from low to high of each day, and the average", "Daily range, and average"], [6, 4, 8, 5, 7], 6, [[0, ["Day 1", "Day 1"]], [1, "2"], [2, "3"], [3, "4"], [4, ["Day 5", "Day 5"]]], [["Highs: 104, 104, 107, 108, 109", "Highs: 104 to 109"], :a], [["Lows: 98, 100, 99, 103, 102", "Lows: 98 to 102"], :o], [["5 days", "5 days"], :v])
  end

  DRAWINGS["technicals/relative-strength-index-rsi"] = lambda do |d|
    d.rises_and_falls(["Price change on each day", "Price change"], [2, -1, 1.5, -0.5, 2.5, -1.5, 1, -1], [["Average rise to average fall: 7 / 4 = 1.75", "Rise to fall: 1.75"], :a], :labels => ["Day 1", "2", "3", "4", "5", "6", "7", "8"])
  end

  DRAWINGS["technicals/laguerre-rsi"] = lambda do |d|
    d.rises_and_falls(["How far each filter lies above the next, slower one", "Filter above the next one"], [3, -1, 4], [["Above: 3 + 4 = 7", "Above: 3 + 4 = 7"], :a], [["Below: 1", "Below: 1"], :o], :labels => [d.s("First to second", "1 to 2"), d.s("Second to third", "2 to 3"), d.s("Third to fourth", "3 to 4")])
  end

  DRAWINGS["technicals/dynamic-momentum-index"] = lambda do |d|
    d.rises_and_falls(["Price change on each day, with the window in colour", "Change, window in colour"], [0.6, -0.8, 1.1, -0.4, 0.5, -1.0, 1.4, -0.5, 2.0, -1.7, 1.5, -1.3, 2.5], [["Rises in the window: 6", "Rises: 6"], :a], [["Falls in the window: 3", "Falls: 3"], :o], [["Window: 5 days", "Window: 5 days"], :v], :from => 8, :show => false)
  end

  DRAWINGS["technicals/intraday-momentum-index"] = lambda do |d|
    d.rises_and_falls(["Price change from the open to the close, by day", "Change from open to close"], [1.5, -1.5, 1.5, -2.5, 1, -2], [["Gains within the day: 4", "Gains: 4"], :a], [["Losses within the day: 6", "Losses: 6"], :o], :labels => ["Day 1", "2", "3", "4", "5", "Day 6"])
  end

  DRAWINGS["technicals/relative-momentum-index"] = lambda do |d|
    d.rises_and_falls(["Price change over 5 days, for each day", "Change over 5 days"], [3.0, 2.2, 1.4, -0.8, -1.9, -1.2, 0.6, 1.8, 2.7, 3.4, 2.1, -1.1, -2.0, -0.6], [["Average rise to average fall: 1.5", "Rise to fall: 1.5"], :a], :show => false)
  end

  DRAWINGS["technicals/moving-average"] = lambda do |d|
    d.weights([1, 1, 1, 1, 1], [["5 days", "5 days"], :a], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/exponential-moving-average"] = lambda do |d|
    d.weights([23.7, 7.9, 10.5, 14.1, 18.8, 25], [["Weight of today: 25%", "Today: 25%"], :v], [["Close: 104", "Close: 104"], :o], [["Average yesterday: 100", "Yesterday: 100"], :a], :tones => [:a, :a, :a, :a, :a, :v], :labels => [d.s("All days before", "Before"), "Day 1", "2", "3", "4", d.s("Day 5, today", "Today")], :title => ["Weight of each day (%)", "Weight of each day (%)"])
  end

  DRAWINGS["technicals/triangular-moving-average"] = lambda do |d|
    d.weights([1, 2, 3, 4, 5, 4, 3, 2, 1], [["Five averages: 101, 102, 103, 102, 104", "Averages: 101 to 104"], :a], [["5 of them", "5 of them"], :o])
  end

  DRAWINGS["technicals/weighted-moving-average"] = lambda do |d|
    d.weights([1, 2, 3, 4, 5], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/sine-weighted-moving-average"] = lambda do |d|
    d.weights([0.5, 0.87, 1, 0.87, 0.5], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/fibonacci-weighted-moving-average"] = lambda do |d|
    d.weights([1, 1, 2, 3, 5], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/pascal-weighted-moving-average"] = lambda do |d|
    d.weights([1, 4, 6, 4, 1], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/arnaud-legoux-moving-average"] = lambda do |d|
    d.weights([0, 0.06, 0.49, 1, 0.49], [["Closes: 100, 102, 101, 104, 106", "Closes: 100 to 106"], :o])
  end

  DRAWINGS["technicals/volume-weighted-moving-average"] = lambda do |d|
    d.weights([10, 10, 40, 20], [["Closes: 101, 102, 104, 104", "Closes: 101 to 104"], :o], :title => ["Weight of each day: the volume in millions", "Weight: volume in millions"])
  end

  DRAWINGS["technicals/elastic-volume-weighted-moving-average"] = lambda do |d|
    d.weights([80, 20], [["Volume together: 100", "Together: 100"], :a], [["Volume today: 20", "Today: 20"], :v], [["Average yesterday: 100", "Yesterday: 100"], :o], [["Close: 105", "Close: 105"], :g], :tones => %i[a v], :labels => [d.s("All days before", "Before"), "Today"], :title => ["Weight of each day: the volume in millions", "Weight: volume in millions"])
  end

  DRAWINGS["technicals/volume-adjusted-moving-average"] = lambda do |d|
    d.weights([50, 156, 102], [["Closes: 100, 104, 102", "Closes: 100, 104, 102"], :o], :labels => [d.s("Half the volume", "Half"), d.s("1.5 times the volume", "1.5 times"), d.s("The usual volume", "Usual")])
  end

  DRAWINGS["technicals/swiss-army-knife-filter"] = lambda do |d|
    d.filtered(:band, :prices => { 0 => :a, 2 => :o }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Price: 105.3", "Price: 105.3"], :a], [["2 days ago: 104.1", "2 days ago: 104.1"], :o], [["Output: -1.06", "Output: -1.06"], :y], [["and -1.57", "-1.57"], :e], [["Alpha: 0.94", "Alpha: 0.94"], :v], [["Beta: 0.95", "Beta: 0.95"], :g]])
  end

  DRAWINGS["technicals/high-pass-filter"] = lambda do |d|
    d.filtered(:high, :prices => { 0 => :o, 1 => :v }, :outputs => { 1 => :a }, :notes => [[["Alpha: 0.15", "Alpha: 0.15"], :g], [["Price today: 105.3", "Price: 105.3"], :o], [["Yesterday: 104.8", "Before: 104.8"], :v], [["Output yesterday: 0.99", "Output: 0.99"], :a]])
  end

  DRAWINGS["technicals/two-pole-high-pass-filter"] = lambda do |d|
    d.filtered(:two_high, :prices => { 0 => :a, 1 => :o, 2 => :g }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Alpha: 0.22", "Alpha: 0.22"], :v], [["Prices: 105.3", "Prices: 105.3"], :a], [["104.8", "104.8"], :o], [["104.1", "104.1"], :g], [["Outputs: 1.34", "Outputs: 1.34"], :y], [["1.15", "1.15"], :e]])
  end

  DRAWINGS["technicals/butterworth-filter"] = lambda do |d|
    d.filtered(:butterworth, :prices => { 0 => :a, 1 => :o, 2 => :g }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Alpha: 0.54", "Alpha: 0.54"], :v], [["Prices: 105.3", "Prices: 105.3"], :a], [["104.8", "104.8"], :o], [["104.1", "104.1"], :g], [["Outputs: 103.3", "Outputs: 103.3"], :y], [["102.98", "102.98"], :e]])
  end

  DRAWINGS["technicals/gaussian-filter"] = lambda do |d|
    d.filtered(:gaussian, :prices => { 0 => :o }, :outputs => { 1 => :a, 2 => :g }, :notes => [[["Price: 105.3", "Price: 105.3"], :o], [["Line the day before: 103.79", "Line before: 103.79"], :a], [["Two days before: 103.26", "2 before: 103.26"], :g], [["Alpha: 0.54", "Alpha: 0.54"], :v]])
  end

  DRAWINGS["technicals/decycler"] = lambda do |d|
    d.filtered(:decycler, :prices => { 0 => :a }, :notes => [[["Price: 105.3", "Price: 105.3"], :a], [["Short waves: 1.38", "Short waves: 1.38"], :o]])
  end

  DRAWINGS["technicals/roofing-filter"] = lambda do |d|
    d.filtered(:roofing, :outputs => { 1 => :v, 2 => :g }, :notes => [[["High pass: 0.93", "High pass: 0.93"], :a], [["Yesterday: 0.62", "Yesterday: 0.62"], :o], [["Outputs: -0.96", "Outputs: -0.96"], :v], [["-1.62", "-1.62"], :g], [["Constants: 0.64", "Constants: 0.64"], :y], [["1.16", "1.16"], :e]])
  end
end
