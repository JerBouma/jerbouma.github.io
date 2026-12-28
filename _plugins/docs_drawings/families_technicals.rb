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

  DRAWINGS["technicals/volume-profile"] = lambda do |d|
    bands = [[12], [8, 13], [10, 15, 9], [11, 13], [4, 5]]
    left, row, top = d.s(60, 44), d.s(38, 36), 14
    unit = (d.w - left - d.s(130, 86)) / 34.0
    6.times { |i| d.t(left - 10, top + i * row + 5, (110 - 2 * i).to_s, { 2 => "v-t", 3 => "o-t" }.fetch(i, "m"), :end) }
    bands.each_with_index do |days, i|
    at, most = left, i == 2
    days.each { |v| d.bar(at + 1, top + i * row + 3, v * unit - 2, row - 6, most ? "u-a" : "u-m", v.to_s, :size => d.s(17, 14)); at += v * unit }
    d.t(at + 10, top + i * row + row / 2 + 5, most ? "34, the most" : days.sum.to_s, most ? "a-t" : "m") if days.size > 1
    end
    d.line(left, top - 6, left, top + 5 * row + 6, "l")
    d.given(top + 5 * row + 4, ["Left: price at the close", :m], ["One block: one day", :m, :bar])
  end

  DRAWINGS["technicals/williams-alligator"] = lambda do |d|
    d.given(d.plot("Price", [-0.6, 59.6], [88.79, 108.47], [[:line, [[0,100.05],[1,100.35],[2,100.9],[3,101.55],[4,102.15],[5,102.45],[6,101.55],[7,100.85],[8,100.35],[9,100.05],[10,102.1],[11,104.5],[12,105.75],[13,106.1],[14,105.7],[15,105.45],[16,105.35],[17,106.15],[18,106.5],[19,105.75],[20,103.25],[21,102.4],[22,101.8],[23,100.7],[24,99.8],[25,99.25],[26,97.2],[27,97.7],[28,97.8],[29,95.9],[30,95.55],[31,94.2],[32,93.55],[33,92.7],[34,91.4],[35,90.95],[36,91.55],[37,92.1],[38,92.15],[39,91.85],[40,90.95],[41,90.6],[42,90.1],[43,90.45],[44,91.15],[45,90.3],[46,90.5],[47,90.65],[48,91.6],[49,92.05],[50,92.55],[51,92.35],[52,93],[53,95.15],[54,97.7],[55,99.4],[56,100.4],[57,100.4],[58,101.3],[59,101.5]], :a, true], [:line, [[0,100.05],[1,100.11],[2,100.268],[3,100.524],[4,100.85],[5,101.17],[6,101.246],[7,101.167],[8,101.003],[9,100.813],[10,101.07],[11,101.756],[12,102.555],[13,103.264],[14,103.751],[15,104.091],[16,104.343],[17,104.704],[18,105.063],[19,105.201],[20,104.811],[21,104.328],[22,103.823],[23,103.198],[24,102.519],[25,101.865],[26,100.932],[27,100.285],[28,99.788],[29,99.011],[30,98.319],[31,97.495],[32,96.706],[33,95.905],[34,95.004],[35,94.193],[36,93.664],[37,93.352],[38,93.111],[39,92.859],[40,92.477],[41,92.102],[42,91.701],[43,91.451],[44,91.391],[45,91.173],[46,91.038],[47,90.961],[48,91.088],[49,91.281],[50,91.535],[51,91.698],[52,91.958],[53,92.597],[54,93.617],[55,94.774],[56,95.899],[57,96.799],[58,97.699],[59,98.459]], :g], [:line, [[0,100.05],[1,100.087],[2,100.189],[3,100.359],[4,100.583],[5,100.816],[6,100.908],[7,100.901],[8,100.832],[9,100.734],[10,100.905],[11,101.354],[12,101.904],[13,102.428],[14,102.837],[15,103.164],[16,103.437],[17,103.776],[18,104.117],[19,104.321],[20,104.187],[21,103.964],[22,103.693],[23,103.319],[24,102.879],[25,102.426],[26,101.772],[27,101.263],[28,100.83],[29,100.214],[30,99.631],[31,98.952],[32,98.277],[33,97.58],[34,96.807],[35,96.075],[36,95.51],[37,95.083],[38,94.717],[39,94.358],[40,93.932],[41,93.516],[42,93.089],[43,92.759],[44,92.558],[45,92.276],[46,92.054],[47,91.878],[48,91.843],[49,91.869],[50,91.954],[51,92.004],[52,92.128],[53,92.506],[54,93.155],[55,93.936],[56,94.744],[57,95.451],[58,96.182],[59,96.847]], :e], [:line, [[0,100.05],[1,100.073],[2,100.137],[3,100.245],[4,100.392],[5,100.55],[6,100.627],[7,100.644],[8,100.622],[9,100.578],[10,100.695],[11,100.987],[12,101.354],[13,101.719],[14,102.025],[15,102.289],[16,102.524],[17,102.803],[18,103.087],[19,103.292],[20,103.289],[21,103.221],[22,103.111],[23,102.926],[24,102.685],[25,102.421],[26,102.019],[27,101.687],[28,101.388],[29,100.966],[30,100.549],[31,100.061],[32,99.56],[33,99.032],[34,98.445],[35,97.869],[36,97.383],[37,96.976],[38,96.605],[39,96.239],[40,95.832],[41,95.43],[42,95.02],[43,94.668],[44,94.398],[45,94.083],[46,93.807],[47,93.564],[48,93.413],[49,93.308],[50,93.25],[51,93.181],[52,93.167],[53,93.319],[54,93.656],[55,94.098],[56,94.583],[57,95.03],[58,95.513],[59,95.973]], :m], [:dot, 59, 101.5, :a, "101.5", :upleft], [:dot, 58, 95.51, :m, "95.5", :down]], ticks: [[0, "Day 1"], [30, "Day 31"], [59, "Day 60"]]),
    ["Price", :a, :dash], ["Lips, the fastest", :g, :line], ["Teeth", :e, :line], ["Jaw, the slowest", :m, :line], ["Jaw averages 13 days", :o])
  end

  DRAWINGS["technicals/zero-lag-exponential-moving-average"] = lambda do |d|
    d.given(d.plot("Price", [-0.6, 28.6], [98.0, 116.0], [[:line, [[0,100],[1,100],[2,100],[3,100],[4,100],[5,100],[6,100.8],[7,101],[8,101.7],[9,101.8],[10,102.6],[11,102.9],[12,103.4],[13,103.9],[14,104.8],[15,104.7],[16,105.7],[17,106.1],[18,106.5],[19,106.8],[20,107.3],[21,107.9],[22,108.4],[23,108.7],[24,110],[25,110.2],[26,110.6],[27,111.1],[28,112]], :m], [:line, [[0,100],[1,100],[2,100],[3,100],[4,100],[5,100],[6,101.6],[7,102],[8,103.4],[9,103.6],[10,104.4],[11,104.8],[12,105.1],[13,106],[14,107],[15,106.5],[16,108],[17,108.3],[18,108.2],[19,108.9],[20,108.9],[21,109.7],[22,110.3],[23,110.6],[24,112.7],[25,112.5],[26,112.8],[27,113.5],[28,114]], :m, true], [:dot, 28, 112, :a, "112", :down], [:dot, 24, 110, :o, "110", :down], [:dot, 28, 114, :m, "114", :up]], ticks: [[0, "Day 1"], [14, "Day 15"], [28, "Day 29"]]),
    ["Price", :m, :line], ["Raised price", :m, :dash], ["Today", :a, :dot], ["4 days ago", :o, :dot], ["Averaged over 9 days", :v])
  end
end
