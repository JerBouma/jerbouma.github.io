# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # ten days of a stock against the market (upside and downside days when tones says so), both axes named, the slope named
    def beta_named(tones, *notes)
      days = [[2, 2.9], [1, 1], [1.5, 2.2], [0.5, 1.1], [3, 3.6], [1.2, 1.4], [-1.5, -1.6], [-0.5, -0.8], [-2.5, -3.2], [-2, -2.3]]
      kept, left = days.partition { |x, _| x.positive? ? tones != :down : tones != :up }
      mx, my = [0, 1].map { |i| kept.sum { |q| q[i] } / kept.size.to_f }
      slope = kept.sum { |x, y| (x - mx) * (y - my) } / kept.sum { |x, _| (x - mx)**2 }
      ends = [kept.map(&:first).min - 0.3, kept.map(&:first).max + 0.3].map { |x| [x, my + slope * (x - mx)] }
      items = [[:level, 0, :n, "0%"], [:at, 0, :n, nil], [:dots, left, :n], [:dots, kept, :m], [:line, ends, :m]]
      items << [:text, tones == :down ? -2.9 : 0.12, tones == :down ? 1.2 : 3.9, ["Slope, the Beta: #{num(slope.round(2))}", "Beta: #{num(slope.round(2))}"], :m, :start]
      items << [:text, -3.1, 4.6, ["Stock return (%)", "Stock (%)"], :m, :start]
      given(plot(["Stock return, for each market return (%)", "Stock, for the market (%)"], [-3.2, 3.6], [-4.4, 5], items,
                 :ticks => [[-2.5, "-2.5%"], [0, "0%"], [3, "3%"]], :xname => ["Market return (%)", "Market (%)"]), *notes)
    end

    # a beta measured and pulled towards the average of 1: the average, the adjusted beta and the raw beta, each named
    def pulled_named(used, name, raw, *notes)
      from = ruler(["Beta", "Beta"], 0.9, 1.6, [[1, :m, ["Average beta: 1", "Average: 1"], :up], [used, :t, ["#{name} beta: #{num(used)}", "#{name}: #{num(used)}"], :down], [raw, :o, ["Raw beta: #{num(raw)}", "Raw: #{num(raw)}"]]],
                   :spans => [[1, used, :n, nil], [used, raw, :p, nil]])
      notes.empty? ? from : given(from, *notes)
    end

    # six stocks ranked by score, against the rank by the return that followed, with the same-rank line named
    def rank_named
      given(plot(["Rank by return afterwards, for each rank by score", "Rank by return"], [0.4, 6.6], [0.3, 6.7],
                 [[:line, [[0.6, 0.6], [6.4, 6.4]], :n, true], [:dots, [2, 1, 3, 5, 4, 6].each_with_index.map { |r, i| [i + 1, r] }, :a], [:text, 3.4, 1.3, ["Dashed: the same rank", "Same rank"], :m, :start]],
                 ticks: [[1, ["Lowest score", "Lowest"]], [6, ["Highest score", "Highest"]]], xname: ["Rank by score", "Score"]),
            [["Rank by score: 1 to 6", "By score: 1 to 6"], :a], [["Rank by return: 2, 1, 3, 5, 4, 6", "By return: 2, 1, 3, 5, 4, 6"], :o])
    end

    # the return a fund would have had with the risk of the market: the two risks named under their dashed lines
    def matched_named(fund, market, result, risk, tones, *notes)
      items = [[:line, [[0, 2], [fund, 12]], :m], [:at, market, tones[:market], ["Benchmark risk: #{market}%", "#{market}%"]], [:at, fund, tones[:risk], ["Fund risk: #{fund}%", "#{fund}%"]],
               [:dot, 0, 2, :a, ["Risk free rate: 2%", "Risk free: 2%"], :downright], [:dot, fund, 12, tones[:fund], ["Fund: 12%", "Fund: 12%"], :upleft], [:dot, market, result, :m, ["Matched: #{num(result)}%", "Matched: #{num(result)}%"], :upleft]]
      from = plot(["Return, for each level of risk (%)", "Return, for each risk (%)"], [0, fund * 1.2], [0, 14.5], items, :ticks => [[0, "0%"]], :xname => risk)
      given(from, *notes)
    end

    # the falls of a fund from 100 to 110, each one named as a fall
    def falls_named(tones, *notes)
      items = [[:line, [100, 95, 104, 80, 92, 101, 96, 110].each_with_index.map { |v, i| [i, v] }, :m]]
      items += [[[0, 100], [1, 95]], [[2, 104], [3, 80]], [[5, 101], [6, 96]]].map { |l| [:line, l, tones[:fall]] }
      items += [[:line, [[0, 100], [7, 102]], tones[:free], true], [:text, 0.05, 90, ["Fall: -5%", "-5%"], tones[:fall], :start], [:text, 2.7, 94, ["Fall: -23%", "-23%"], tones[:fall], :start], [:text, 5.05, 94, ["Fall: -5%", "-5%"], tones[:fall], :start],
                [:text, 6.9, 81, ["Risk free: 102", "Risk free: 102"], tones[:free], :end], [:dot, 7, 110, tones[:fund], "110", :up]]
      from = plot(["Value of the fund over seven months", "Value of the fund"], [0, 7], [72, 118], items, xname: ["Month", "Month"])
      notes.empty? ? from : given(from, *notes)
    end
  end


  DRAWINGS["performance/beta"] = lambda do |d|
    d.beta_named(:all, [["Covariance of the two: 4.15", "Covariance: 4.15"], :a], [["Variance of the market: 3.33", "Variance: 3.33"], :o])
  end

  DRAWINGS["performance/upside-beta"] = lambda do |d|
    d.beta_named(:up, [["Covariance on rising days: 0.88", "Covariance: 0.88"], :a], [["Variance of the market: 0.77", "Variance: 0.77"], :o])
  end

  DRAWINGS["performance/downside-beta"] = lambda do |d|
    d.beta_named(:down, [["Covariance on falling days: 0.85", "Covariance: 0.85"], :a], [["Variance of the market: 0.73", "Variance: 0.73"], :o])
  end

  DRAWINGS["performance/blume-adjusted-beta"] = lambda do |d|
    d.pulled_named(1.335, "Blume", 1.5)
  end

  DRAWINGS["performance/vasicek-beta"] = lambda do |d|
    d.given(d.pulled_named(1.125, "Vasicek", 1.5, [["Variance of the estimate: 0.75", "Estimate: 0.75"], :g], [["Variance between stocks: 0.25", "Stocks: 0.25"], :v]), ["Average beta of all stocks: 1", :a])
  end

  DRAWINGS["performance/frazzini-pedersen-beta"] = lambda do |d|
    d.pulled_named(1.3, "Frazzini-Pedersen", 1.5)
  end

  DRAWINGS["performance/dimson-beta"] = lambda do |d|
    d.flow([0.3, :a, ["Market the day before", "Before"]], [0.6, :a, ["Same day", "Same day"]], [0.3, :a, ["Day after", "After"]], [nil, :m, ["Beta", "Beta"]])
  end

  DRAWINGS["performance/scholes-williams-beta"] = lambda do |d|
    d.given(d.flow([0.3, :a, ["Market the day before", "Before"]], [0.6, :o, ["Same day", "Same day"]], [0.3, :v, ["Market the day after", "Day after"]], [-0.2, :g, ["Autocorrelation of the market", "Autocorrelation"]], [nil, :m, ["Beta", "Beta"]]), ["Autocorrelation: 0.1", :g])
  end

  DRAWINGS["performance/q5-model"] = lambda do |d|
    d.terms(["What each part adds to the excess return (%)", "What each part adds (%)"], [0.2, :e, ["Intercept", "Intercept"]], [5, :a, ["Market", "Market"]], [0.6, :o, ["Size", "Size"]], [0.2, :v, ["Investment", "Investment"]], [0.1, :g, ["Profitability", "Profit"]], [0.1, :y, ["Expected growth", "Growth"]], [0.1, :m, ["Residual", "Residual"]], [6.3, :m, ["Excess return", "Together"]])
  end

  DRAWINGS["performance/active-premium"] = lambda do |d|
    d.signed(["Return a year (%)", "Return a year (%)"], [12, 9, 3], [:a, :o, :m], :labels => [d.s("Fund", "Fund"), d.s("Benchmark", "Benchmark"), d.s("Active Premium", "Premium")])
  end

  DRAWINGS["performance/lo-annualized-sharpe-ratio"] = lambda do |d|
    d.given(d.flow([0.5, :a, ["Sharpe Ratio of a quarter", "Quarter"]], [0.3, :o, ["Scaled to a year", "Scaled"]], [nil, :m, ["Of a year, by Lo", "Year"]]), [["Lo's factor: 1.6", "Lo's factor: 1.6"], :o])
  end

  DRAWINGS["performance/smart-sharpe-ratio"] = lambda do |d|
    d.given(d.flow([1.0, :a, ["Sharpe Ratio", "Sharpe"]], [-0.2, :o, ["Autocorrelation", "Autocorr."]], [nil, :m, ["Smart Sharpe Ratio", "Smart"]]), [["Risk added by autocorrelation: 25%", "Added risk: 25%"], :o])
  end

  DRAWINGS["performance/smart-sortino-ratio"] = lambda do |d|
    d.given(d.flow([1.2, :a, ["Sortino Ratio", "Sortino"]], [-0.29, :o, ["Autocorrelation", "Autocorr."]], [nil, :m, ["Smart Sortino Ratio", "Smart"]]), [["Autocorrelation: 0.3", "Autocorrelation: 0.3"], :o], [["Months: 12", "Months: 12"], :v])
  end

  DRAWINGS["performance/adjusted-sortino-ratio"] = lambda do |d|
    d.flow([1.2, :a, ["Sortino Ratio", "Sortino"]], [-0.35, :n, ["Cut by 0.35: the square root of 2", "Cut by 0.35"]], [nil, :m, ["Adjusted, next to a Sharpe Ratio", "Adjusted"]])
  end

  DRAWINGS["performance/probabilistic-sharpe-ratio-psr"] = lambda do |d|
    d.true_ratio(0.5, 0.3, 0, "95%", ["Benchmark: 0", "Limit: 0"], [["Returns: 20", "Returns: 20"], :v], [["Skewness: -1", "Skewness: -1"], :g], [["Kurtosis: 5", "Kurtosis: 5"], :y])
  end

  DRAWINGS["performance/deflated-sharpe-ratio-dsr"] = lambda do |d|
    d.true_ratio(0.5, 0.3, 0.25, "80%", ["Best of 20 by luck: 0.25", "Luck: 0.25"])
  end

  DRAWINGS["performance/probabilistic-sortino-ratio"] = lambda do |d|
    d.true_ratio(0.2, 0.177, 0, "87%", ["Limit: 0", "Limit: 0"], [["Months: 37", "Months: 37"], :o], [["Skewness: -0.5", "Skewness: -0.5"], :v], [["Kurtosis: 4", "Kurtosis: 4"], :g], :line => :t)
  end

  DRAWINGS["performance/probabilistic-adjusted-sortino-ratio"] = lambda do |d|
    d.true_ratio(0.14, 0.1736, 0, "79%", ["Limit: 0", "Limit: 0"], [["Months: 37", "Months: 37"], :o], [["Skewness: -0.5", "Skewness: -0.5"], :v], [["Kurtosis: 4", "Kurtosis: 4"], :g], :line => :t)
  end

  DRAWINGS["performance/treynor-ratio"] = lambda do |d|
    d.per_risk(1.5, 1, 6, ["6% for a Beta of 1", "6% for|Beta 1"], [["Beta: 1.5", "Beta: 1.5"], :v], :ticks => [[0, "0"], [0.5, "0.5"], [1, "1"], [1.5, "1.5"]])
  end

  DRAWINGS["performance/modified-treynor-ratio"] = lambda do |d|
    d.per_risk(22.5, 10, 4, ["4% for 10% of risk", "4% for|10% risk"], [["Beta: 1.5", "Beta: 1.5"], :v], [["Volatility of the market: 15%", "Market: 15%"], :g], :ticks => [[0, "0%"], [10, "10%"], [22.5, "22.5%"]])
  end

  DRAWINGS["performance/m2-ratio"] = lambda do |d|
    d.matched_named(20, 15, 9.5, ["Volatility", "Volatility"], { :fund => :o, :market => :g, :risk => :v }, [["Volatility of the fund: 20%", "Fund: 20%"], :v], [["Volatility of the market: 15%", "Market: 15%"], :g])
  end

  DRAWINGS["performance/m2-for-sortino"] = lambda do |d|
    d.matched_named(10, 6, 8, ["Downside deviation", "Downside deviation"], { :fund => :n, :market => :v, :risk => :n }, [["Sortino Ratio: 1", "Sortino Ratio: 1"], :o], [["Downside deviation of the benchmark: 6%", "Benchmark: 6%"], :v])
  end

  DRAWINGS["performance/appraisal-ratio"] = lambda do |d|
    d.given(d.signed(["Alpha of a fund and the risk it is set against", "Alpha, and its risk"], [3, 6], [:a, :o], :labels => [d.s("Jensen Alpha (%)", "Alpha (%)"), d.s("Swings beyond the market (%)", "Own swings (%)")]), [["Ratio: 3 / 6 = 0.5", "Ratio: 0.5"], :m])
  end

  DRAWINGS["performance/modified-jensen-alpha"] = lambda do |d|
    d.above_line(1.2, [["Beta: 1.2", "Beta: 1.2"], :o, :dash], [["Line: the return that each Beta calls for", "Line: return for each Beta"], :m, :line], xname: ["Beta", "Beta"], ticks: [[0, "0"], [0.5, "0.5"], [1.2, "1.2"], [2, "2"]])
  end

  DRAWINGS["performance/alternative-jensen-alpha"] = lambda do |d|
    d.above_line(18.0, [["Beta: 1.2", "Beta: 1.2"], :o], [["times market swings of 15%", "times market swings of 15%"], :v], [["= 18% market risk", "= 18% market risk"], :o, :dash], [["Line: the return that each risk calls for", "Line: return for each risk"], :m, :line], xname: ["Market risk of the fund", "Market risk"], ticks: [[0, "0%"], [9, "9%"], [18, "18%"], [27, "27%"]])
  end

  DRAWINGS["performance/farinelli-tibiletti-ratio"] = lambda do |d|
    d.rows(2.46, [["Upside gains: 29.5 over twelve months", "Upside gains"], :a, [[2.46, :a]]], [["Downside losses: root of 62 over twelve", "Downside losses"], :o, [[2.27, :o]], 2.46])
  end

  DRAWINGS["performance/burke-ratio"] = lambda do |d|
    d.falls_named({ :fall => :o, :free => :v, :fund => :a })
  end

  DRAWINGS["performance/momentum"] = lambda do |d|
    d.months(0..10)
  end

  DRAWINGS["performance/six-minus-one-momentum"] = lambda do |d|
    d.given(d.months(6..10), [["Used: two to six months ago", "Used: 2 to 6 months ago"], :a], [["Months not used", "Not used"], :n])
  end

  DRAWINGS["performance/intermediate-momentum"] = lambda do |d|
    d.months(0..5)
  end

  DRAWINGS["performance/short-term-reversal"] = lambda do |d|
    d.given(d.months(11..11), [["Used: the last month, a fall of 4%", "Used: last month"], :a], [["Months not used", "Not used"], :n])
  end

  DRAWINGS["performance/medium-term-reversal"] = lambda do |d|
    d.given(d.months(0..5, [4, -2, 5, 3, -1, 4, 2, -1, 1, 3, 0, -2, 2, 1, -1, 3, 2, -1]), [["The months that count", "Months that count"], :a], [["Months not used", "Months not used"], :n])
  end

  DRAWINGS["performance/long-term-reversal"] = lambda do |d|
    d.months(0..47, DocsIllustrations::Pen::FIVE_YEARS)
  end

  DRAWINGS["performance/modified-burke-ratio"] = lambda do |d|
    d.falls_named({ :fall => :o, :free => :v, :fund => :a }, [["Divided by the 7 months of history", "Months: 7"], :g])
  end
end
