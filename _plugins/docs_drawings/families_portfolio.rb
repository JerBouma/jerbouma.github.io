# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["portfolio/diversification"] = lambda do |d|
    each = d.panel(0) { d.t(0, 14, ["Two shares that move independently: a volatility of 20% each", "Each share: 20%"], "a-t"); d.plot("Each", [0, 12.6], [-24, 24], [[:line, ->(x) { 20 * Math.sin(x) }, :a], [:line, ->(x) { 20 * Math.sin(x - 1.571) }, :a, true]], high: d.s(90, 82), zero: true) }
    both = d.panel(each + 14) { d.t(0, 14, ["Half of the money in each: a volatility of 14%", "Half in each: 14%"], "o-t"); d.plot("Both", [0, 12.6], [-24, 24], [[:line, ->(x) { 10 * Math.sin(x) + 10 * Math.sin(x - 1.571) }, :o]], high: d.s(90, 82), zero: true, xname: "Time") }
    d.given(both, ["First share", :a, :line], ["Second share", :a, :dash], ["Weights of 50% and 50%", :v], ["Correlation of 0", :g])
  end
end
