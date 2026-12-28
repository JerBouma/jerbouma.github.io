# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["economics/taylor-rule"] = lambda do |d|
    d.flow([2, :a, ["Neutral rate", "Neutral"]], [4, :o, ["Inflation", "Inflation"]], [1, :v, ["Above the target", "Target"]], [0.5, :g, ["Half the output gap", "Output"]], [nil, :m, ["Taylor rate", "Rate"]])
  end

  DRAWINGS["economics/balanced-approach-rule"] = lambda do |d|
    d.flow([2, :a, ["Neutral rate", "Neutral"]], [4, :o, ["Inflation", "Inflation"]], [1, :v, ["Above the target", "Target"]], [1, :g, ["The full output gap", "Output"]], [nil, :m, ["Balanced rate", "Rate"]])
  end

  DRAWINGS["economics/inertial-taylor-rule"] = lambda do |d|
    d.given(d.flow([2.61, :o, ["52% of the old rate", "Old rate"]], [1.43, :v, ["48% of the rule", "The rule"]], [nil, :m, ["Inertial rate", "Rate"]]), [["Kept each quarter: 0.85", "Kept: 0.85"], :a], [["Old rate: 5%", "Old rate: 5%"], :o], [["Rule: 3%", "Rule: 3%"], :v])
  end
end
