# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["fixedincome/kim-wright-term-premium"] = lambda do |d|
    d.rows(4.3, [["Fitted yield of the bond", "Fitted yield"], :a, [[4.3, :a, nil, "4.3%"]]], [["Expected average of the short rate", "Expected short rate"], :o, [[3.6, :o, nil, "3.6%"], [0.7, :m, nil, "0.7%"]]])
  end

  DRAWINGS["fixedincome/fitted-bond-curve"] = lambda do |d|
    d.flow([4.5, :a, ["Level", "Level"]], [-0.33, :o, ["Slope", "Slope"]], [0.2, :v, ["First hump", "Hump 1"]], [0.14, :g, ["Second hump", "Hump 2"]], [nil, :m, ["Rate at seven years", "Rate"]])
  end

  DRAWINGS["fixedincome/nelson-siegel-fitted-bond-curve"] = lambda do |d|
    d.flow([4.3, :a, ["Level", "Level"]], [-0.37, :o, ["Slope", "Slope"]], [0.29, :v, ["Hump", "Hump"]], [nil, :m, ["Rate at five years", "Rate"]])
  end

  DRAWINGS["fixedincome/nelson-siegel-model"] = lambda do |d|
    d.flow([3.5, :a, ["Level", "Level"]], [0.29, :o, ["Slope", "Slope"]], [-0.25, :v, ["Trough", "Trough"]], [nil, :m, ["Rate at five years", "Rate"]])
  end
end
