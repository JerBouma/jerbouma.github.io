# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["technicals/price-transform"] = lambda do |d|
    d.tech_one_day("Typical", 106)
  end

  DRAWINGS["technicals/average-price"] = lambda do |d|
    d.tech_one_day("Average", 105, :open => true)
  end

  DRAWINGS["technicals/median-price"] = lambda do |d|
    d.tech_one_day("Median", 105, :close => false)
  end

  DRAWINGS["technicals/weighted-close-price"] = lambda do |d|
    d.tech_one_day("Weighted", 106.5)
  end

  DRAWINGS["technicals/pivot-points"] = lambda do |d|
    d.tech_levels([[112, "Resistance"], [106, "Pivot", :m, true], [102, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v])
  end

  DRAWINGS["technicals/fibonacci-pivot-points"] = lambda do |d|
    d.tech_levels([[116, "R3"], [112.18, "R2"], [109.82, "R1", :v, true], [106, "Pivot", :a, true], [102.18, "S1"], [99.82, "S2"], [96, "S3"]], [["Pivot: 106", "Pivot: 106"], :a], [["R1: pivot plus 0.382 of the range", "R1: 0.382 of range"], :v], [["High: 110", "High: 110"], :o], [["Low: 100", "Low: 100"], :g])
  end

  DRAWINGS["technicals/camarilla-pivot-points"] = lambda do |d|
    d.tech_levels([[113.5, "R4"], [110.75, "R3", :m, true], [109.833, nil], [108.917, nil], [108, "Close", :a, true], [107.083, nil], [106.167, nil], [105.25, "S3"], [102.5, "S4"]], [["Close: 108", "Close: 108"], :a], [["High: 110", "High: 110"], :o], [["Low: 100", "Low: 100"], :v], [["R3: the close plus 2.75, a quarter of 1.1 times the range", "R3: close + 2.75"], :g], [["R1: 108.9, R2: 109.8, S1: 107.1, S2: 106.2", "R1: 108.9, R2: 109.8"], :m], :range => [99, 114.6])
  end

  DRAWINGS["technicals/woodie-pivot-points"] = lambda do |d|
    d.tech_levels([[113, "Resistance"], [106.5, "Pivot", :m, true], [103, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v])
  end

  DRAWINGS["technicals/demark-pivot-points"] = lambda do |d|
    d.tech_levels([[114, "Resistance"], [107, "Pivot", :m, true], [104, "Support"]], [["High: 110", "High: 110"], :a], [["Low: 100", "Low: 100"], :o], [["Close: 108", "Close: 108"], :v], [["Open: 104", "Open: 104"], :g])
  end

  DRAWINGS["technicals/bollinger-bands"] = lambda do |d|
    d.bands(:bollinger, [["Price", "Price"], :n, :dash], [["Middle band: 111.5", "Middle: 111.5"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Multiplier: 2", "Multiplier: 2"], :v], [["Standard deviation: 1.63", "Std. deviation: 1.63"], :o])
  end

  DRAWINGS["technicals/price-bands"] = lambda do |d|
    d.bands(:price, [["Price", "Price"], :n, :dash], [["Middle band: 111.5", "Middle: 111.5"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Multiplier: 2", "Multiplier: 2"], :v], [["Width: 1.33", "Width: 1.33"], :o])
  end

  DRAWINGS["technicals/moving-average-envelope"] = lambda do |d|
    d.bands(:envelope, [["Price", "Price"], :n, :dash], [["Middle band: 111.5", "Middle: 111.5"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Distance: 2.5%", "Distance: 2.5%"], :o])
  end

  DRAWINGS["technicals/keltner-channels"] = lambda do |d|
    d.bands(:keltner, [["Price", "Price"], :n, :dash], [["Middle line: 111.2", "Middle: 111.2"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Multiplier: 2", "Multiplier: 2"], :v], [["Average true range: 2.02", "Range: 2.02"], :o])
  end

  DRAWINGS["technicals/original-keltner-channels"] = lambda do |d|
    d.bands(:original, [["Price", "Price"], :n, :dash], [["Middle line: 112.75", "Middle: 112.75"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Multiplier: 1", "Multiplier: 1"], :v], [["Average range: 2.14", "Range: 2.14"], :o])
  end

  DRAWINGS["technicals/aberration-bands"] = lambda do |d|
    d.bands(:aberration, [["Price", "Price"], :n, :dash], [["Middle band: 114.0", "Middle: 114.0"], :a, :line], [["Upper and lower bands", "Upper and lower"], :m, :line], [["Average true range: 1.9", "Range: 1.9"], :o])
  end

  DRAWINGS["technicals/moving-average-convergence-divergence-macd"] = lambda do |d|
    d.crossing(["MACD line and signal line, with their gap as bars", "MACD and signal line"], Market::MACD, Market::MACD_SIGNAL, [["MACD line: 3.57", "MACD: 3.57"], :a, :line], [["Signal line: 2.74", "Signal: 2.74"], :o, :line], [["Gap between them, as bars", "Gap: bars"], :n, :bar])
  end

  DRAWINGS["technicals/percentage-price-oscillator"] = lambda do |d|
    d.crossing(["Oscillator and signal line (%), with their gap as bars", "Oscillator, signal line (%)"], Market::PPO, Market::PPO_SIGNAL, [["Oscillator: 0.8%", "Oscillator: 0.8%"], :a, :line], [["Signal line: 1.27%", "Signal: 1.27%"], :o, :line], [["Gap between them, as bars", "Gap: bars"], :n, :bar])
  end

  DRAWINGS["technicals/rate-of-change-roc"] = lambda do |d|
    price = [59.02, 58.56, 56.47, 55.25, 53.65, 52.26, 51.13, 50.31, 50.23, 51.03, 51.32, 52.56, 52.65, 52.97, 53.86, 54.38, 54.04, 53.14, 52.32, 52.08, 51.16, 50.53, 50.09, 50.3, 50.58, 51, 50.9, 50, 53.6, 53, 53.3, 54.4, 55, 55.6, 56.3, 55.4, 54, 52.2, 52, 50]
    d.under_price(0, price, [[[2.14, 1.45, -2.98, -5.61, -7.94, -10.56, -14.14, -17.34, -17.61, -14.96, -13.05, -10.25, -6.77, -4.13, 0.39, 4.05, 5.69, 5.61, 4.15, 2.07, -0.31, -3.86, -4.86, -5.05, -6.09, -6.21, -5.81, -5.9, 2.45, 1.76, 4.18, 7.66, 9.81, 10.54, 11.32, 8.63, 6.09, 4.4, -2.99, -5.66], :e]], [-19.4, 19.4], [0],
                  [["Price 10 days ago: 53", "Price 10 days ago: 53"], :o, :dot], [["Price today: 50", "Price today: 50"], :a, :dot], :name => ["Rate of change", "Rate of change"], :top => [[:line, [[29, 53], [39, 53]], :o, true], [:gap, 39, 50, 53, :e, nil], [:dot, 29, 53, :o], [:dot, 39, 50, :a]], :last => "-6%")
  end

  DRAWINGS["technicals/momentum"] = lambda do |d|
    price = [59.02, 58.56, 56.47, 55.25, 53.65, 52.26, 51.13, 50.31, 50.23, 51.03, 51.32, 52.56, 52.65, 52.97, 53.86, 54.38, 54.04, 53.14, 52.32, 52.08, 51.16, 50.53, 50.09, 50.3, 50.58, 51, 50.9, 50, 53.6, 53, 53.3, 54.4, 55, 55.6, 56.3, 55.4, 54, 52.2, 52, 50]
    d.under_price(0, price, [[[1.24, 0.84, -1.74, -3.28, -4.62, -6.17, -8.42, -10.56, -10.73, -8.97, -7.7, -6, -3.83, -2.28, 0.21, 2.12, 2.91, 2.82, 2.09, 1.06, -0.16, -2.03, -2.56, -2.67, -3.28, -3.38, -3.14, -3.14, 1.28, 0.92, 2.14, 3.87, 4.91, 5.3, 5.72, 4.4, 3.1, 2.2, -1.6, -3], :e]], [-11.8, 11.8], [0],
                  [["Price 10 days ago: 53", "Price 10 days ago: 53"], :o, :dot], [["Price today: 50", "Price today: 50"], :a, :dot], :name => ["Momentum", "Momentum"], :top => [[:line, [[29, 53], [39, 53]], :o, true], [:gap, 39, 50, 53, :e, nil], [:dot, 29, 53, :o], [:dot, 39, 50, :a]], :last => "-3")
  end

  DRAWINGS["technicals/midpoint"] = lambda do |d|
    d.tech_halfway(:close)
  end

  DRAWINGS["technicals/midpoint-price"] = lambda do |d|
    d.tech_halfway(:range)
  end

  DRAWINGS["technicals/average-true-range-atr"] = lambda do |d|
    d.day_ranges(["True range of each day, and its average", "True range, and average"], Market::RANGES, Market::RANGE_LINE, [[0, %w[Start Start]], [20, %w[20 20]], [39, ["Day 40", "40"]]], [["True range of each day", "Each day"], :b, :bar], [["ATR, the average: 3.91 yesterday", "ATR yesterday: 3.91"], :m, :line], [["True range today: 4.4", "True range today: 4.4"], :a], [["Averaged over 14 days", "14 days"], :o])
  end

  DRAWINGS["technicals/normalized-average-true-range"] = lambda do |d|
    d.given(d.day_ranges(["True range of each day, and its average", "True range, and average"], Market::RANGES, Market::RANGE_LINE, [[0, %w[Start Start]], [20, %w[20 20]], [39, ["Day 40", "40"]]], [["Range of each day", "Range"], :b, :bar], [["Average true range: 3.94", "Range: 3.94"], :m, :line], [["Close: 98.50", "Close: 98.50"], :o]), ["Share of the price: 3.94 / 98.50 = 4%", :m])
  end

  DRAWINGS["technicals/average-day-range"] = lambda do |d|
    d.day_ranges(["Range from low to high of each day, and the average", "Daily range, and average"], [6, 4, 8, 5, 7], 6, [[0, ["Day 1", "Day 1"]], [1, "2"], [2, "3"], [3, "4"], [4, ["Day 5", "Day 5"]]], [["Daily range, high less low", "Daily range"], :b, :bar], [["Average range: 6", "Average: 6"], :m, :line], [["Highs: 104, 104, 107, 108, 109", "Highs: 104 to 109"], :a], [["Lows: 98, 100, 99, 103, 102", "Lows: 98 to 102"], :o], [["Averaged over 5 days", "5 days"], :v])
  end

  DRAWINGS["technicals/relative-strength-index-rsi"] = lambda do |d|
    price = [58.93, 56.95, 56.13, 55.94, 57.57, 58.81, 60.06, 59.1, 61.05, 60.02, 60.66, 60.65, 59.68, 58.42, 56.99, 56.62, 56.3, 57.75, 56.54, 55.87, 54.52, 54.63, 52.36, 50.73, 50.07, 48.07, 48.06, 48.25, 49.46, 51.18, 51.05, 50.1, 49.35, 51.35, 50.35, 51.85, 51.35, 53.85, 52.35, 53.35, 52.35]
    d.under_price(0, price, [[[42.55, 36.22, 35.25, 21.09, 21.86, 37.11, 48.7, 48.81, 60.61, 66.89, 75.45, 77.04, 63.09, 47.58, 31.42, 33.84, 10.65, 32.45, 20.66, 18.89, 18.01, 22.59, 20.15, 17.34, 16.71, 1.12, 1.27, 3.64, 18.69, 32.2, 41.32, 45.38, 44.84, 73.55, 64.43, 69.47, 61.08, 64.33, 56.1, 65.14, 63.64], :e]], [0, 100], [70, 30],
                  [["Rises of the last 8 days: 7", "Rises of the last 8 days: 7"], :a, :line], [["Falls of the last 8 days: 4", "Falls of the last 8 days: 4"], :o, :line], [["RS: 7 / 4 = 1.75", "RS: 7 / 4 = 1.75"], :a], [["Shaded: overbought above 70, oversold below 30", "Above 70 overbought, below 30 oversold"], :m, :bar], :name => ["RSI", "RSI"], :top => d.last_moves(0, price, 8), :zones => true, :last => "63.6")
  end

  DRAWINGS["technicals/laguerre-rsi"] = lambda do |d|
    price = [88.24, 85.49, 83.98, 84.59, 82.96, 82.11, 81.8, 83.17, 84.44, 84.81, 84.5, 85.21, 85.68, 85.44, 84.4, 84.54, 84.04, 82.78, 83.01, 83.5, 82.66, 82.88, 84.19, 85.14, 87.07, 86.21, 88.1, 89.03, 90.48, 90.31, 88.6, 88.41, 88.45, 89.09, 87.77, 87.98, 88.71, 88.48, 88.15, 89.07, 89.59, 89.06, 89.92, 89.47, 87.27, 88.69, 88.35, 89.63, 91.31, 91.03]
    d.under_price(0, price, [[[0, 0, 0, 0, 0, 0, 0, 0, 0, 5.56, 6.52, 12.16, 20.34, 28.89, 34.29, 47.37, 58.33, 41.67, 40, 35.71, 0, 0, 15, 36.36, 52, 54.9, 75, 85.19, 96.55, 98.41, 100, 100, 100, 100, 89.58, 85, 92.59, 88.24, 77.78, 76.92, 76.92, 66.67, 91.67, 85.71, 53.33, 73.68, 62.5, 65.22, 66.67, 67.86], :e]], [0, 100], [80, 20],
                  [["Faster filter above the next: 1.9", "Faster filter above the next: 1.9"], :a], [["Faster filter below the next: 0.9", "Faster filter below the next: 0.9"], :o], [["Shaded: overbought above 80, oversold below 20", "Above 80 overbought, below 20 oversold"], :m, :bar], :name => ["Laguerre RSI", "Laguerre RSI"], :zones => true, :last => "67.9")
  end

  DRAWINGS["technicals/dynamic-momentum-index"] = lambda do |d|
    price = [58.33, 57.23, 56.27, 55.5, 54.93, 54.88, 55.42, 55.63, 56.48, 56.54, 56.76, 57.37, 57.73, 57.5, 56.87, 56.31, 56.15, 55.46, 54.93, 54.52, 54.73, 55.04, 55.55, 55.15, 54.79, 55.53, 57.8, 57.32, 59.2, 62.18, 64.96, 66.84, 67.29, 69.29, 67.59, 69.09, 67.79, 70.29]
    d.under_price(0, price, [[[37.41, 31.45, 28.09, 23.01, 19.78, 20.06, 23.68, 18.91, 18.43, 18.38, 21.92, 29.22, 33.22, 38.66, 39.82, 43.08, 48.96, 55.07, 50.44, 39.55, 31.33, 31.71, 30.26, 23.46, 24.93, 42.51, 70.33, 76.53, 82.14, 86.37, 92.71, 96.12, 95.45, 100, 80.71, 77.44, 56.84, 66.67], :e]], [0, 100], [70, 30],
                  [["Rises of the last 5 days: 6", "Rises of the last 5 days: 6"], :a, :line], [["Falls of the last 5 days: 3", "Falls of the last 5 days: 3"], :o, :line], [["Window: 14 days when calm, now 5", "Window: 14 when calm, now 5"], :m], [["Shaded: overbought above 70, oversold below 30", "Above 70 overbought, below 30 oversold"], :m, :bar], :name => ["Dynamic momentum index", "Dynamic momentum index"], :top => d.last_moves(0, price, 5), :zones => true, :last => "66.7")
  end

  DRAWINGS["technicals/intraday-momentum-index"] = lambda do |d|
    price = [50.23, 49.03, 48.71, 46.17, 45.44, 45.33, 47.51, 48.86, 50.28, 48.8, 51.54, 49.84, 50.87, 50.74, 49.46, 47.98, 46.31, 46.07, 45.71, 47.68, 45.83, 45.16, 43.49, 45.27, 43.03, 44.4, 41.98, 42.46, 40.8]
    d.under_price(0, price, [[[52.39, 50.16, 51.97, 24.44, 0, 0, 27.29, 46.07, 57.95, 67.64, 84.07, 75.29, 71.85, 65.75, 46.59, 44.21, 12.03, 13.74, 0, 25.02, 24.02, 26.6, 27, 45.35, 38.41, 38.79, 33.26, 42.78, 40], :e]], [0, 100], [70, 30],
                  [["Gains within the last 6 days: 4", "Gains in the last 6 days: 4"], :a, :bar], [["Losses within the last 6 days: 6", "Losses in the last 6 days: 6"], :o, :bar], [["Shaded: overbought above 70, oversold below 30", "Above 70 overbought, below 30 oversold"], :m, :bar], :name => ["Intraday momentum index", "Intraday momentum index"], :top => [[:candle, 0, 50.75, 51.01, 49.86, 50.23, :n], [:candle, 1, 50.01, 50.77, 48.42, 49.03, :n], [:candle, 2, 49.08, 49.35, 48.21, 48.71, :n], [:candle, 3, 48.15, 48.68, 45.86, 46.17, :n], [:candle, 4, 46.26, 46.97, 45.16, 45.44, :n], [:candle, 5, 45.52, 45.99, 44.77, 45.33, :n], [:candle, 6, 45.88, 48.01, 45.27, 47.51, :n], [:candle, 7, 47.62, 49.58, 46.75, 48.86, :n], [:candle, 8, 49.04, 50.68, 48.39, 50.28, :n], [:candle, 9, 49.76, 50.45, 48.40, 48.80, :n], [:candle, 10, 49.59, 51.75, 48.71, 51.54, :n], [:candle, 11, 50.87, 51.28, 49.42, 49.84, :n], [:candle, 12, 50.23, 51.69, 49.62, 50.87, :n], [:candle, 13, 50.75, 51.28, 50.00, 50.74, :n], [:candle, 14, 50.44, 50.66, 48.77, 49.46, :n], [:candle, 15, 49.23, 49.70, 47.71, 47.98, :n], [:candle, 16, 47.74, 48.40, 45.46, 46.31, :n], [:candle, 17, 46.44, 46.79, 45.43, 46.07, :n], [:candle, 18, 46.04, 46.44, 44.99, 45.71, :n], [:candle, 19, 46.23, 48.39, 45.88, 47.68, :n], [:candle, 20, 47.04, 47.82, 45.17, 45.83, :n], [:candle, 21, 45.83, 46.51, 44.38, 45.16, :n], [:candle, 22, 44.85, 45.35, 42.76, 43.49, :n], [:candle, 23, 43.77, 46.08, 43.49, 45.27, :a], [:candle, 24, 44.53, 45.32, 42.55, 43.03, :o], [:candle, 25, 42.90, 44.94, 42.60, 44.40, :a], [:candle, 26, 44.48, 45.17, 41.57, 41.98, :o], [:candle, 27, 41.46, 43.27, 41.07, 42.46, :a], [:candle, 28, 42.80, 43.40, 40.32, 40.80, :o]], :dashed => false, :zones => true, :last => "40")
  end

  DRAWINGS["technicals/relative-momentum-index"] = lambda do |d|
    price = [53.48, 54.18, 54.43, 55.52, 55.6, 55.88, 56.66, 57.11, 56.81, 56.02, 55.31, 55.1, 54.29, 53.74, 53.36, 53.54, 53.78, 54.15, 53.88, 53.65, 54.09, 55.35, 55.1, 56.04, 57.45, 58.7, 58.35, 57.3, 57.44, 56.25, 56.1, 56.45, 57.9, 59.24, 58.95, 59.5, 58.55, 56.2, 56.44, 57.65]
    d.under_price(0, price, [[[18.74, 16.88, 13.76, 11.75, 11.6, 13.28, 16.76, 21.45, 25.29, 28.93, 32.68, 36.86, 41.33, 44.74, 47.67, 48.65, 47.73, 44.87, 40.37, 34.46, 27.91, 23.52, 22.03, 28.93, 41.49, 54.42, 65.56, 76.58, 86.5, 88.6, 83.99, 78.38, 78.75, 79.88, 81.3, 82.36, 82.96, 77.58, 68.13, 59.93], :e]], [0, 100], [70, 30],
                  [["Rises over 5 days, 17.2, over falls, 11.5: 1.5", "Rises over falls: 17.2 / 11.5 = 1.5"], :a], [["Shaded: overbought above 70, oversold below 30", "Above 70 overbought, below 30 oversold"], :m, :bar], :name => ["Relative momentum index", "Relative momentum index"], :zones => true, :last => "60")
  end

  DRAWINGS["technicals/moving-average"] = lambda do |d|
    d.given(d.plot(["Price", "Price"], [-0.6, 36.6], [92.8, 107.5], [[:line, [[0, 100.11], [1, 100.85], [2, 100.64], [3, 101.17], [4, 101.83], [5, 102.49], [6, 102.85], [7, 103.63], [8, 103.21], [9, 102.82], [10, 102.10], [11, 102.39], [12, 102.58], [13, 102.36], [14, 101.38], [15, 100.62], [16, 100.24], [17, 99.75], [18, 100.93], [19, 102.62], [20, 100.49], [21, 97.34], [22, 95.58], [23, 94.23], [24, 93.79], [25, 93.81], [26, 96.15], [27, 96.10], [28, 95.66], [29, 97.68], [30, 99.41], [31, 101.00], [32, 100.00], [33, 102.00], [34, 101.00], [35, 104.00], [36, 106.00]], :m, true], [:line, [[0, 99.71], [1, 100.16], [2, 100.36], [3, 100.47], [4, 100.92], [5, 101.39], [6, 101.79], [7, 102.39], [8, 102.80], [9, 103.00], [10, 102.92], [11, 102.83], [12, 102.62], [13, 102.45], [14, 102.16], [15, 101.87], [16, 101.44], [17, 100.87], [18, 100.58], [19, 100.83], [20, 100.81], [21, 100.23], [22, 99.39], [23, 98.05], [24, 96.29], [25, 94.95], [26, 94.71], [27, 94.82], [28, 95.10], [29, 95.88], [30, 97.00], [31, 97.97], [32, 98.75], [33, 100.02], [34, 100.68], [35, 101.60], [36, 102.60]], :e], [:dots, [[32, 100], [33, 102], [34, 101], [35, 104], [36, 106]], :o], [:dot, 36, 102.6, :e]], :ticks => [[0, ["Start", "Start"]], [18, "19"], [36, ["Day 37", "37"]]]), [["Price", "Price"], :m, :dash], [["5-day average, today 102.6", "5-day average: 102.6"], :e, :line], [["Last closes: 100, 102, 101, 104, 106", "Last closes: 100 to 106"], :o, :dot], [["Averaged over 5 days", "Averaged over 5 days"], :a])
  end

  DRAWINGS["technicals/exponential-moving-average"] = lambda do |d|
    d.given(d.plot(["Price", "Price"], [-0.6, 36.6], [97.4, 114.9], [[:line, [[0, 109.69], [1, 109.91], [2, 111.45], [3, 113.26], [4, 113.40], [5, 112.07], [6, 110.72], [7, 110.09], [8, 107.22], [9, 105.54], [10, 103.33], [11, 101.42], [12, 99.87], [13, 98.75], [14, 98.64], [15, 99.73], [16, 100.13], [17, 101.84], [18, 101.96], [19, 102.41], [20, 103.62], [21, 104.34], [22, 103.87], [23, 102.63], [24, 101.50], [25, 101.18], [26, 99.91], [27, 99.05], [28, 98.44], [29, 98.73], [30, 99.11], [31, 99.69], [32, 99.26], [33, 98.91], [34, 99.59], [35, 101.58], [36, 104.00]], :m, true], [:line, [[0, 109.46], [1, 109.57], [2, 110.04], [3, 110.85], [4, 111.48], [5, 111.63], [6, 111.40], [7, 111.07], [8, 110.11], [9, 108.97], [10, 107.56], [11, 106.03], [12, 104.49], [13, 103.05], [14, 101.95], [15, 101.39], [16, 101.08], [17, 101.27], [18, 101.44], [19, 101.68], [20, 102.17], [21, 102.71], [22, 103.00], [23, 102.91], [24, 102.56], [25, 102.21], [26, 101.64], [27, 100.99], [28, 100.35], [29, 99.95], [30, 99.74], [31, 99.73], [32, 99.61], [33, 99.44], [34, 99.47], [35, 100.00], [36, 101.00]], :e], [:dot, 36, 104, :o], [:dot, 35, 100, :a], [:dot, 36, 101, :e]], :ticks => [[0, ["Start", "Start"]], [18, "19"], [36, ["Day 37", "37"]]]), [["Price", "Price"], :m, :dash], [["Average, today 101", "Average, today 101"], :e, :line], [["Close today: 104", "Close today: 104"], :o, :dot], [["Average yesterday: 100", "Average yesterday: 100"], :a, :dot], [["Weight of today: 0.25", "Weight of today: 0.25"], :v])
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
    d.weights([80, 20], [["Volume before today: 80 million", "Before: 80"], :a, :bar], [["Volume today: 20 million", "Today: 20"], :v, :bar], [["Total: 100 million", "Total: 100"], :a], [["Average yesterday: 100", "Yesterday: 100"], :o], [["Close today: 105", "Close: 105"], :g], :tones => %i[a v], :labels => [d.s("All days before", "Before"), "Today"], :title => ["Weight of each day: the volume in millions", "Weight: volume in millions"])
  end

  DRAWINGS["technicals/volume-adjusted-moving-average"] = lambda do |d|
    d.weights([50, 156, 102], [["Closes: 100, 104, 102", "Closes: 100, 104, 102"], :o], :labels => [d.s("Half the volume", "Half"), d.s("1.5 times the volume", "1.5 times"), d.s("The usual volume", "Usual")])
  end

  DRAWINGS["technicals/swiss-army-knife-filter"] = lambda do |d|
    d.given(d.filtered(:band, :prices => { 0 => :a, 2 => :o }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Price", "Price"], :n, :dash], [["Filtered line", "Filtered line"], :m, :line], [["Price today: 105.3", "Today: 105.3"], :a, :dot], [["2 days ago: 104.1", "2 days ago: 104.1"], :o, :dot], [["Filter yesterday: -1.06", "Filter: -1.06"], :y, :dot], [["Filter 2 days ago: -1.57", "Filter: -1.57"], :e, :dot], [["Alpha: 0.94", "Alpha: 0.94"], :v], [["Beta: 0.95", "Beta: 0.95"], :g]]), ["The filter swings around the straight line, zero", :m])
  end

  DRAWINGS["technicals/high-pass-filter"] = lambda do |d|
    d.given(d.filtered(:high, :prices => { 0 => :o, 1 => :v }, :outputs => { 1 => :a }, :notes => [[["Price", "Price"], :n, :dash], [["Filtered line", "Filtered line"], :m, :line], [["Price today: 105.3", "Today: 105.3"], :o, :dot], [["Yesterday: 104.8", "Yesterday: 104.8"], :v, :dot], [["Filter yesterday: 0.99", "Filter: 0.99"], :a, :dot], [["Alpha: 0.15", "Alpha: 0.15"], :g]]), ["The filter swings around the straight line, zero", :m])
  end

  DRAWINGS["technicals/two-pole-high-pass-filter"] = lambda do |d|
    d.given(d.filtered(:two_high, :prices => { 0 => :a, 1 => :o, 2 => :g }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Price", "Price"], :n, :dash], [["Filtered line", "Filtered line"], :m, :line], [["Price today: 105.3", "Today: 105.3"], :a, :dot], [["Yesterday: 104.8", "Yesterday: 104.8"], :o, :dot], [["2 days ago: 104.1", "2 days ago: 104.1"], :g, :dot], [["Filter yesterday: 1.34", "Filter: 1.34"], :y, :dot], [["Filter 2 days ago: 1.15", "Filter: 1.15"], :e, :dot], [["Alpha: 0.22", "Alpha: 0.22"], :v]]), ["The filter swings around the straight line, zero", :m])
  end

  DRAWINGS["technicals/butterworth-filter"] = lambda do |d|
    d.filtered(:butterworth, :prices => { 0 => :a, 1 => :o, 2 => :g }, :outputs => { 1 => :y, 2 => :e }, :notes => [[["Price", "Price"], :n, :dash], [["Filtered line", "Filtered line"], :m, :line], [["Price today: 105.3", "Today: 105.3"], :a, :dot], [["Yesterday: 104.8", "Yesterday: 104.8"], :o, :dot], [["2 days ago: 104.1", "2 days ago: 104.1"], :g, :dot], [["Filter yesterday: 103.3", "Filter yesterday: 103.3"], :y, :dot], [["Filter 2 days ago: 102.98", "Filter 2 days: 102.98"], :e, :dot], [["Alpha: 0.54", "Alpha: 0.54"], :v]])
  end

  DRAWINGS["technicals/gaussian-filter"] = lambda do |d|
    d.filtered(:gaussian, :prices => { 0 => :o }, :outputs => { 1 => :a, 2 => :g }, :notes => [[["Price", "Price"], :n, :dash], [["Filtered line", "Filtered line"], :m, :line], [["Price today: 105.3", "Today: 105.3"], :o, :dot], [["Filter yesterday: 103.79", "Filter yesterday: 103.79"], :a, :dot], [["Filter 2 days ago: 103.26", "Filter 2 days: 103.26"], :g, :dot], [["Alpha: 0.54", "Alpha: 0.54"], :v]])
  end

  DRAWINGS["technicals/decycler"] = lambda do |d|
    d.filtered(:decycler, :prices => { 0 => :a }, :notes => [[["Price", "Price"], :n, :dash], [["Decycler: the trend", "Decycler"], :m, :line], [["Price today: 105.3", "Price: 105.3"], :a, :dot], [["Short waves: 1.38", "Short waves: 1.38"], :o]])
  end

  DRAWINGS["technicals/roofing-filter"] = lambda do |d|
    d.given(d.filtered(:roofing, :outputs => { 1 => :v, 2 => :g }, :notes => [[["Price", "Price"], :n, :dash], [["Roofing filter, around zero", "Roofing filter"], :m, :line], [["Filter yesterday: -0.96", "Filter: -0.96"], :v, :dot], [["Filter 2 days ago: -1.62", "Filter 2: -1.62"], :g, :dot], [["High pass: 0.93", "High pass: 0.93"], :a], [["Yesterday: 0.62", "Yesterday: 0.62"], :o], [["Constants: 0.64", "Constants: 0.64"], :y], [["1.16", "1.16"], :e]]), ["The filter swings around the straight line, zero", :m])
  end

  DRAWINGS["technicals/volume-profile"] = lambda do |d|
    bands = [[12], [8, 13], [10, 15, 9], [11, 13], [4, 5]]
    left, row, top = d.s(60, 44), d.s(38, 36), 14
    unit = (d.w - left - d.s(130, 86)) / 34.0
    6.times { |i| d.t(left - 10, top + i * row + 5, (110 - 2 * i).to_s, { 2 => "o-t", 3 => "o-t" }.fetch(i, "m"), :end) }
    bands.each_with_index do |days, i|
    at, most = left, i == 2
    days.each { |v| d.bar(at + 1, top + i * row + 3, v * unit - 2, row - 6, most ? "u-a" : "u-m", v.to_s, :size => d.s(17, 14)); at += v * unit }
    d.t(at + 10, top + i * row + row / 2 + 5, most ? "34, the most" : days.sum.to_s, most ? "a-t" : "m") if days.size > 1
    end
    d.line(left, top - 6, left, top + 5 * row + 6, "l")
    d.given(top + 5 * row + 4, ["Left: price at the close", :m], ["One block: one day", :m, :bar], [["Close from 104 to 106: counts as 1", "Close from 104 to 106: 1"], :o])
  end

  DRAWINGS["technicals/williams-alligator"] = lambda do |d|
    d.given(d.plot("Price", [-0.6, 59.6], [88.79, 108.47], [[:line, [[0,100.05],[1,100.35],[2,100.9],[3,101.55],[4,102.15],[5,102.45],[6,101.55],[7,100.85],[8,100.35],[9,100.05],[10,102.1],[11,104.5],[12,105.75],[13,106.1],[14,105.7],[15,105.45],[16,105.35],[17,106.15],[18,106.5],[19,105.75],[20,103.25],[21,102.4],[22,101.8],[23,100.7],[24,99.8],[25,99.25],[26,97.2],[27,97.7],[28,97.8],[29,95.9],[30,95.55],[31,94.2],[32,93.55],[33,92.7],[34,91.4],[35,90.95],[36,91.55],[37,92.1],[38,92.15],[39,91.85],[40,90.95],[41,90.6],[42,90.1],[43,90.45],[44,91.15],[45,90.3],[46,90.5],[47,90.65],[48,91.6],[49,92.05],[50,92.55],[51,92.35],[52,93],[53,95.15],[54,97.7],[55,99.4],[56,100.4],[57,100.4],[58,101.3],[59,101.5]], :a, true], [:line, [[0,100.05],[1,100.11],[2,100.268],[3,100.524],[4,100.85],[5,101.17],[6,101.246],[7,101.167],[8,101.003],[9,100.813],[10,101.07],[11,101.756],[12,102.555],[13,103.264],[14,103.751],[15,104.091],[16,104.343],[17,104.704],[18,105.063],[19,105.201],[20,104.811],[21,104.328],[22,103.823],[23,103.198],[24,102.519],[25,101.865],[26,100.932],[27,100.285],[28,99.788],[29,99.011],[30,98.319],[31,97.495],[32,96.706],[33,95.905],[34,95.004],[35,94.193],[36,93.664],[37,93.352],[38,93.111],[39,92.859],[40,92.477],[41,92.102],[42,91.701],[43,91.451],[44,91.391],[45,91.173],[46,91.038],[47,90.961],[48,91.088],[49,91.281],[50,91.535],[51,91.698],[52,91.958],[53,92.597],[54,93.617],[55,94.774],[56,95.899],[57,96.799],[58,97.699],[59,98.459]], :g], [:line, [[0,100.05],[1,100.087],[2,100.189],[3,100.359],[4,100.583],[5,100.816],[6,100.908],[7,100.901],[8,100.832],[9,100.734],[10,100.905],[11,101.354],[12,101.904],[13,102.428],[14,102.837],[15,103.164],[16,103.437],[17,103.776],[18,104.117],[19,104.321],[20,104.187],[21,103.964],[22,103.693],[23,103.319],[24,102.879],[25,102.426],[26,101.772],[27,101.263],[28,100.83],[29,100.214],[30,99.631],[31,98.952],[32,98.277],[33,97.58],[34,96.807],[35,96.075],[36,95.51],[37,95.083],[38,94.717],[39,94.358],[40,93.932],[41,93.516],[42,93.089],[43,92.759],[44,92.558],[45,92.276],[46,92.054],[47,91.878],[48,91.843],[49,91.869],[50,91.954],[51,92.004],[52,92.128],[53,92.506],[54,93.155],[55,93.936],[56,94.744],[57,95.451],[58,96.182],[59,96.847]], :e], [:line, [[0,100.05],[1,100.073],[2,100.137],[3,100.245],[4,100.392],[5,100.55],[6,100.627],[7,100.644],[8,100.622],[9,100.578],[10,100.695],[11,100.987],[12,101.354],[13,101.719],[14,102.025],[15,102.289],[16,102.524],[17,102.803],[18,103.087],[19,103.292],[20,103.289],[21,103.221],[22,103.111],[23,102.926],[24,102.685],[25,102.421],[26,102.019],[27,101.687],[28,101.388],[29,100.966],[30,100.549],[31,100.061],[32,99.56],[33,99.032],[34,98.445],[35,97.869],[36,97.383],[37,96.976],[38,96.605],[39,96.239],[40,95.832],[41,95.43],[42,95.02],[43,94.668],[44,94.398],[45,94.083],[46,93.807],[47,93.564],[48,93.413],[49,93.308],[50,93.25],[51,93.181],[52,93.167],[53,93.319],[54,93.656],[55,94.098],[56,94.583],[57,95.03],[58,95.513],[59,95.973]], :m], [:dot, 59, 101.5, :a, "101.5", :upleft], [:dot, 58, 95.51, :m, "95.5", :down]], ticks: [[0, "Day 1"], [30, "Day 31"], [59, "Day 60"]]),
    ["Price", :a, :dash], ["Lips, the fastest", :g, :line], ["Teeth", :e, :line], ["Jaw, the slowest", :m, :line], ["Jaw averages 13 days", :o])
  end

  DRAWINGS["technicals/zero-lag-exponential-moving-average"] = lambda do |d|
    d.given(d.plot("Price", [-0.6, 28.6], [98.0, 116.0], [[:line, [[0,100],[1,100],[2,100],[3,100],[4,100],[5,100],[6,100.8],[7,101],[8,101.7],[9,101.8],[10,102.6],[11,102.9],[12,103.4],[13,103.9],[14,104.8],[15,104.7],[16,105.7],[17,106.1],[18,106.5],[19,106.8],[20,107.3],[21,107.9],[22,108.4],[23,108.7],[24,110],[25,110.2],[26,110.6],[27,111.1],[28,112]], :m], [:line, [[0,100],[1,100],[2,100],[3,100],[4,100],[5,100],[6,101.6],[7,102],[8,103.4],[9,103.6],[10,104.4],[11,104.8],[12,105.1],[13,106],[14,107],[15,106.5],[16,108],[17,108.3],[18,108.2],[19,108.9],[20,108.9],[21,109.7],[22,110.3],[23,110.6],[24,112.7],[25,112.5],[26,112.8],[27,113.5],[28,114]], :m, true], [:dot, 28, 112, :a, "112", :down], [:dot, 24, 110, :o, "110", :down], [:dot, 28, 114, :m, "114", :up]], ticks: [[0, "Day 1"], [14, "Day 15"], [28, "Day 29"]]),
    ["Price", :m, :line], ["Raised price", :m, :dash], ["Today", :a, :dot], ["4 days ago", :o, :dot], ["Averaged over 9 days", :v])
  end

  class Pen
    # one day with one price measure: the labels on the phone keep the name of the line
    def tech_one_day(name, value, close: true, open: false)
      top = 110
      marks = [[:text, 1.2, 109.4, ["High: 110", "High: 110"], :a, :start], [:text, 1.2, 99.6, ["Low: 100", "Low: 100"], :o, :start],
               [:text, 1.2, value - 0.6, ["#{name}: #{num(value)}", "#{name}: #{num(value)}"], :m, :start]]
      marks << [:text, 1.2, 107.4, ["Close: 108", "Close: 108"], :v, :start] if close
      marks << [:text, 1.2, 101.4, ["Open: 102", "Open: 102"], :g, :start] if open
      plot(["One day, with the price measure", "One day"], [-1.2, 3], [98.5, top + 2], [[:candle, 0.4, 102, top, 100, 108, :n], [:line, [[-0.4, value], [1.05, value]], :m], *marks])
    end

    # yesterday, and the levels that follow from it for today; the phone shows each level with its name
    def tech_levels(list, *notes, range: [94.5, 117.5])
      items = list.flat_map do |v, name, tone, solid|
        line = [:line, [[1, v], [7.9, v]], tone || :n, !solid]
        name ? [line, [:text, 8.2, v - 0.012 * (range[1] - range[0]), name.include?(",") ? name : "#{name}: #{num(v.round(2))}", tone || :t, :start]] : [line]
      end
      items << [:text, 8.2, 109.2, "R1, R2", :m, :start] << [:text, 8.2, 106.45, "S1, S2", :m, :start] if range[0] == 99
      from = plot(["Yesterday, and the levels it gives for today", "Yesterday and today"], [-0.8, 12.5], range, [[:candle, 0, 104, 110, 100, 108, :n], *items], :ticks => [[0, ["Yesterday", "Yesterday"]], [5.3, ["Today", "Today"]]])
      given(from, *notes)
    end
  end

  class Pen
    # the highest and lowest of twenty days, with the middle of the range as a line; every shape is named
    def tech_halfway(kind)
      last = ->(list) { list.last(20) }
      close, high, low = last.(Market::CLOSE), last.(Market::HIGH), last.(Market::LOW)
      top, bottom = kind == :close ? [close.max, close.min] : [high.max, low.min]
      items = kind == :close ? [[:line, close.each_with_index.map { |v, i| [i, v] }, :n]] : close.each_index.map { |i| [:bar, i, low[i], high[i], :n, 0.26] }
      items += [[:level, top, :a, nil], [:level, bottom, :o, nil], [:line, [[-0.4, (top + bottom) / 2], [19.4, (top + bottom) / 2]], :m]]
      title = kind == :close ? ["Close over 20 days, with the middle of its range", "Close, and its middle"] : ["Daily ranges over 20 days, with the middle", "Daily ranges, middle"]
      given(plot(title, [-0.6, 19.6], [106, 117], items, :ticks => [[0, %w[Start Start]], [10, %w[10 10]], [19, ["Day 20", "20"]]]),
            kind == :close ? [["Close each day", "Close"], :n, :line] : [["Range of each day", "Range"], :n, :bar],
            [[kind == :close ? "Highest close: #{num(top)}" : "Highest high: #{num(top)}", "Highest: #{num(top)}"], :a, :dash],
            [[kind == :close ? "Lowest close: #{num(bottom)}" : "Lowest low: #{num(bottom)}", "Lowest: #{num(bottom)}"], :o, :dash],
            [["Middle of the range: #{num((top + bottom) / 2)}", "Middle: #{num((top + bottom) / 2)}"], :m, :line])
    end

    # the price today against that of ten days ago, with the change between them
    def tech_ten_days(change)
      days = [50.9, 50, 53.6, 53, 53.3, 54.4, 55, 55.6, 56.3, 55.4, 54, 52.2, 52, 50]
      plot(["Price over two weeks", "Price over two weeks"], [-0.6, 13.6], [48.8, 57.2], [
             [:line, days.each_with_index.map { |v, i| [i, v] }, :m], [:line, [[3, 53], [13, 53]], :n, true], [:gap, 13, 50.3, 53, :m, nil],
             [:dot, 3, 53, :o, ["10 days ago: 53", "53"], :down], [:dot, 13, 50, :a, ["Today: 50", "50"], :left], [:text, 13.5, 53.35, change, :t, :end]
           ], :ticks => [[0, %w[Start Start]], [7, %w[7 7]], [13, ["Day 14", "14"]]])
    end
  end

  class Pen
    # six stocks by their rank by score (across) and by return (up), with the ranks named on the axis
    def tech_rank_by_rank
      given(plot(["Rank by return against rank by score", "Rank by return and by score"], [0.4, 6.6], [0.3, 6.7],
                 [[:line, [[0.6, 0.6], [6.4, 6.4]], :n, true], [:dots, [2, 1, 3, 5, 4, 6].each_with_index.map { |r, i| [i + 1, r] }, :a]],
                 ticks: [[1, ["Lowest score", "Lowest"]], [6, ["Highest score", "Highest"]]], xname: "Rank by score"),
            [["Each dot: one stock, by its two ranks", "Each dot: one stock"], :a, :dot],
            [["Same rank on both", "Same rank"], :n, :dash],
            [["Rank by score: 1 to 6", "By score: 1 to 6"], :a], [["Rank by return: 2, 1, 3, 5, 4, 6", "By return: 2, 1, 3, 5, 4, 6"], :o])
    end
  end
end
