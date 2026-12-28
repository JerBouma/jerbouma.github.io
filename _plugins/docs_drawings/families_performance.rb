# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["performance/beta"] = lambda do |d|
    d.beta_days(:all, [["How the two move together: 4.15", "Together: 4.15"], :a], [["How the market moves: 3.33", "Market: 3.33"], :o])
  end

  DRAWINGS["performance/upside-beta"] = lambda do |d|
    d.beta_days(:up, [["How the two move together: 0.88", "Together: 0.88"], :a], [["How the market moves: 0.77", "Market: 0.77"], :o])
  end

  DRAWINGS["performance/downside-beta"] = lambda do |d|
    d.beta_days(:down, [["How the two move together: 0.85", "Together: 0.85"], :a], [["How the market moves: 0.73", "Market: 0.73"], :o])
  end

  DRAWINGS["performance/blume-adjusted-beta"] = lambda do |d|
    d.pulled(1.335, "Blume")
  end

  DRAWINGS["performance/vasicek-beta"] = lambda do |d|
    d.pulled(1.125, "Vasicek", [["Variance of the estimate: 0.75", "Estimate: 0.75"], :g], [["Variance between stocks: 0.25", "Stocks: 0.25"], :v], :average => :a)
  end

  DRAWINGS["performance/frazzini-pedersen-beta"] = lambda do |d|
    d.pulled(1.3, "Used")
  end

  DRAWINGS["performance/dimson-beta"] = lambda do |d|
    d.flow([0.3, :a, ["Market the day before", "Before"]], [0.6, :a, ["Same day", "Same day"]], [0.3, :a, ["Day after", "After"]], [nil, :m, ["Beta", "Beta"]])
  end

  DRAWINGS["performance/scholes-williams-beta"] = lambda do |d|
    d.flow([0.3, :a, ["Market the day before", "Before"]], [0.6, :o, ["Same day", "Same day"]], [0.3, :v, ["Day after", "After"]], [-0.2, :g, ["Autocorrelation", "Autocorr."]], [nil, :m, ["Beta", "Beta"]])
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
    d.flow([1.2, :a, ["Sortino Ratio", "Sortino"]], [-0.35, :n, ["Divided by the root of 2", "Root of 2"]], [nil, :m, ["Adjusted, next to a Sharpe Ratio", "Adjusted"]])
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
    d.matched(20, 15, 9.5, ["Volatility", "Volatility"], { :fund => :o, :market => :g, :risk => :v }, [["Volatility of the fund: 20%", "Fund: 20%"], :v], [["Volatility of the market: 15%", "Market: 15%"], :g])
  end

  DRAWINGS["performance/m2-for-sortino"] = lambda do |d|
    d.matched(10, 6, 8, ["Downside deviation", "Downside deviation"], { :fund => :n, :market => :v, :risk => :n }, [["Sortino Ratio: 1", "Sortino Ratio: 1"], :o], [["Downside deviation of the benchmark: 6%", "Benchmark: 6%"], :v])
  end

  DRAWINGS["performance/appraisal-ratio"] = lambda do |d|
    d.signed(["Alpha of a fund and the risk it is set against", "Alpha, and its risk"], [3, 6], [:a, :o], :labels => [d.s("Jensen Alpha (%)", "Alpha (%)"), d.s("Swings beyond the market (%)", "Own swings (%)")])
  end

  DRAWINGS["performance/modified-jensen-alpha"] = lambda do |d|
    d.signed(["Alpha of a fund and the risk it is set against", "Alpha, and its risk"], [3, 1.2], [:a, :o], :labels => [d.s("Jensen Alpha (%)", "Alpha (%)"), d.s("Beta", "Beta")])
  end

  DRAWINGS["performance/alternative-jensen-alpha"] = lambda do |d|
    d.given(d.signed(["Alpha of a fund and the risk it is set against", "Alpha, and its risk"], [3, 18], [:a, :n], :labels => [d.s("Jensen Alpha (%)", "Alpha (%)"), d.s("Market risk (%)", "Market risk (%)")]), [["Beta: 1.2", "Beta: 1.2"], :o], [["Volatility of the market: 15%", "Market: 15%"], :v])
  end

  DRAWINGS["performance/farinelli-tibiletti-ratio"] = lambda do |d|
    d.rows(2.46, [["Gains, order 1: 29.5 over twelve months", "Gains, order 1"], :a, [[2.46, :a]]], [["Losses, order 2: the root of 62 over twelve", "Losses, order 2"], :o, [[2.27, :o]], 2.46])
  end

  DRAWINGS["performance/burke-ratio"] = lambda do |d|
    d.falls({ :fall => :o, :free => :v, :fund => :a })
  end

  DRAWINGS["performance/momentum"] = lambda do |d|
    d.months(0..10)
  end

  DRAWINGS["performance/six-minus-one-momentum"] = lambda do |d|
    d.months(6..10)
  end

  DRAWINGS["performance/intermediate-momentum"] = lambda do |d|
    d.months(0..5)
  end

  DRAWINGS["performance/short-term-reversal"] = lambda do |d|
    d.months(11..11)
  end

  DRAWINGS["performance/medium-term-reversal"] = lambda do |d|
    d.months(0..5, [4, -2, 5, 3, -1, 4, 2, -1, 1, 3, 0, -2, 2, 1, -1, 3, 2, -1])
  end

  DRAWINGS["performance/long-term-reversal"] = lambda do |d|
    d.months(0..47, DocsIllustrations::Pen::FIVE_YEARS)
  end

  DRAWINGS["performance/modified-burke-ratio"] = lambda do |d|
    d.falls({ :fall => :o, :free => :v, :fund => :a }, [["Months: 7", "Months: 7"], :g])
  end
end
