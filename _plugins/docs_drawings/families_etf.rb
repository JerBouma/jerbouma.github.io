# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["etf/active-share"] = lambda do |d|
    d.given(d.signed("Weights", [50, 20, nil, 30, 30, nil, 20, 50], %i[a o n a o n a o], labels: ["", "", "", "", "", "", "", ""], unit: "%").then { |y| 3.times { |i| d.t(((i * 3) + 1) * d.w / 8.0, y - 8, "Share #{i + 1}", "m", :mid) }; y + 2 }, ["Weight in fund A", :a, :bar], ["Weight in fund B", :o, :bar])
  end

  DRAWINGS["etf/concentration"] = lambda do |d|
    d.given(d.areas("Weights", [50, 50, :a, ["50% of 50%: 0.25", "0.25"], ["Weight 50%", "Weight 50%"], :m], [25, 25, :a, ["0.0625", "0.06"], "25%", :m], [12.5, 12.5, :a, ["0.016", ""], ["12.5%", "12.5"], :m], [12.5, 12.5, :a, ["0.016", ""], ["12.5%", "12.5"], :m]), [["The four areas add up to 0.34", "Areas together: 0.34"], :a], ["Equal to 2.9 holdings of the same size", :m])
  end
end
