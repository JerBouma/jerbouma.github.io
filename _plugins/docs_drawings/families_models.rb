# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["models/altman-z-score"] = lambda do |d|
    d.altman([0.36, 0.56, 0.66, 0.54, 1.2], "3.32", "Safe above 2.99, distress below 1.81", "Safe: above 2.99", :book => false)
  end

  DRAWINGS["models/altman-z-score-private-firms"] = lambda do |d|
    d.altman([0.215, 0.339, 0.621, 0.378, 1.198], "2.75", "Safe above 2.90, distress below 1.23", "Safe: above 2.90")
  end

  DRAWINGS["models/altman-z-score-non-manufacturers"] = lambda do |d|
    d.altman([1.968, 1.304, 1.344, 0.9451], "5.56", "Safe above 2.60, distress below 1.10", "Safe: above 2.60")
  end

  DRAWINGS["models/altman-emerging-market-score"] = lambda do |d|
    d.altman([1.968, 1.304, 1.344, 0.9451], "8.81", "Safe above 5.85, distress below 4.35", "Safe: above 5.85", :start => 3.25)
  end

  DRAWINGS["models/five-variable-beneish-m-score"] = lambda do |d|
    d.terms(["What each index adds to the score", "What each index adds"], [-6.065, :n, ["Constant", "Constant"]], [0.823, :a, ["Receivables", "Receivables"]], [0.906, :o, ["Gross margin", "Margin"]], [0.593, :v, ["Asset quality", "Assets"]], [0.717, :g, ["Sales growth", "Sales"]], [0.107, :y, ["Depreciation", "Depreciation"]], [-2.92, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/unlevered-beta"] = lambda do |d|
    d.unlever(0.15, 0.5, ["Tax rate: 50%, which halves the debt", "Tax rate: 50%"])
  end

  DRAWINGS["models/harris-pringle-unlevered-beta"] = lambda do |d|
    d.unlever(0.3, 1)
  end

  DRAWINGS["models/miles-ezzell-unlevered-beta"] = lambda do |d|
    d.unlever(0.296, 0.988, ["Tax factor: 0.988", "Tax factor: 0.988"])
  end

  DRAWINGS["models/dupont-analysis"] = lambda do |d|
    d.dupont([18, :v, ["Net income: 18%", "18%"]])
  end

  DRAWINGS["models/extended-dupont-analysis"] = lambda do |d|
    d.dupont([30, :v, ["Income: 30%", "30%"]], [24, :a, ["Interest: 80%", "80%"]], [18, :o, ["Tax: 75%", "75%"]])
  end

  DRAWINGS["models/gordon-growth-model-ggm"] = lambda do |d|
    d.payout_value([4, :a, nil, ["Dividends: 4", "Div.: 4"]])
  end

  DRAWINGS["models/total-payout-model"] = lambda do |d|
    d.payout_value([4, :a, nil, ["Dividends: 4", "Div.: 4"]], [2, :b, nil, ["Buybacks: 2", "Buy: 2"]])
  end

  DRAWINGS["models/free-cash-flow-to-equity-valuation"] = lambda do |d|
    d.rows(160, [["The shareholders' cash, worth today: 160", "Shareholders' cash, today: 160"], :a, [[60, :a, nil, ["First ten years: 60", "Years 1-10: 60"]], [100, :b, nil, ["Every year after that: 100", "Later: 100"]]]], [["Ten shares with 16 each", "Ten shares with 16 each"], :o, [[16, :o, nil, nil, 10]]])
  end

  DRAWINGS["models/merton-distance-to-default"] = lambda do |d|
    d.default_curve(0.05, 0.25, [["Assets: 100", "Assets: 100"], :a], [["Debt: 80", "Debt: 80"], :o], [["Interest rate: 0.05", "Rate: 0.05"], :v], [["Volatility: 0.25", "Vol.: 0.25"], :g], [["Years: 1", "Years: 1"], :y])
  end

  DRAWINGS["models/iterative-distance-to-default"] = lambda do |d|
    d.default_curve(0.08, 0.25, [["Assets: 100", "Assets: 100"], :a], [["Debt: 80", "Debt: 80"], :o], [["Growth of the assets: 0.08", "Growth: 0.08"], :v], [["Volatility: 0.25", "Vol.: 0.25"], :g], [["Years: 1", "Years: 1"], :y])
  end

  DRAWINGS["models/naive-distance-to-default"] = lambda do |d|
    d.default_curve(0.05, 0.25, [["Shares: 20", "Shares: 20"], :a], [["Debt: 80", "Debt: 80"], :o], [["Assets, the sum of the two: 100", "Assets: 100"], :m])
  end
end
