# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  # the volatility of 1 to 20 equal holdings of 20% each with a correlation of 0.3, levelling off at 20% x sqrt(0.3)
  DRAWINGS["portfolio/diversification"] = lambda do |d|
    risk = ->(n) { 20 * Math.sqrt(1.0 / n + (1 - 1.0 / n) * 0.3) }
    floor = 20 * Math.sqrt(0.3)
    curve = (0..76).map { |i| n = 1 + i / 4.0; [n, risk.(n)] }
    y = d.plot(["Volatility of the portfolio", "Volatility"], [0.4, 20.4], [0, 23.5],
               [[:fill, [[1, 0], [20, 0], [20, floor], [1, floor]], :b], [:fill, curve + [[20, floor], [1, floor]], :o], [:line, curve, :t], [:line, [[1, floor], [20, floor]], :m, true],
                [:dot, 1, 20, :a, ["One share: 20%", "One share: 20%"], :right], [:dot, 2, risk.(2), :v, ["Two shares, half in each: 16%", "Two, half each: 16%"], :right],
                [:text, 10.5, 4.7, ["Market risk, which stays: 11%", "Market risk, stays: 11%"], :t]],
               :ticks => [1, 5, 10, 15, 20].map { |v| [v, v.to_s] }, :xname => ["Number of shares", "Number of shares"])
    d.given(y, ["Company risk, which spreading lowers", :o, :bar], ["Correlation between the shares: 0.3", :g])
  end
end
