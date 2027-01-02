# frozen_string_literal: true

# The drawings on the efficiency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/inventory-turnover-ratio"] = lambda do |d|
    d.rows(120, [["Average inventory", "Average inventory"], :o, [[20, :o]]], [["Cost of goods sold in the year: 120", "Goods sold: 120"], :a, [[20, :a, nil, nil, 6]]])
  end

  DRAWINGS["ratios/days-of-inventory-outstanding"] = lambda do |d|
    d.rows(292, [["Goods sold in a year: 292", "Sold in a year: 292"], :a, [[292, :a]]], [["Average inventory", "Inventory"], :o, [[40, :o]]], [["Inventory covers 50 of the 365 days", "It covers 50 of the 365 days"], :g, [[40, :g, nil, "50"], [252, :h, nil, "315"]]], :high => d.s(44, 40))
  end

  DRAWINGS["ratios/days-of-sales-outstanding"] = lambda do |d|
    d.rows(365, [["Revenue of the year: 365", "Revenue: 365"], :a, [[365, :a]]], [["Accounts receivable", "Receivables"], :o, [[50, :o]], nil, ["50 days of revenue", "50 days"]], [["Days in the year", "Days"], :g, [[50, :g], [315, :h, nil, ["The other 315 days", "315"]]]], :high => d.s(44, 40))
  end

  DRAWINGS["ratios/operating-cycle"] = lambda do |d|
    d.share(["From purchase to payment: 90 days", "90 days"], [50, :a, ["Days in stock", "Days in stock"]], [40, :o, ["Days until customers pay", "Until paid"]])
  end

  DRAWINGS["ratios/receivables-turnover"] = lambda do |d|
    d.given(d.donut(["Receivables|60", "Receivables|60"], [60, :o, ["Revenue: 360, collected in six rounds of 60", "Revenue:|6 x 60"], nil, 6]), ["Receivables on average: 60", :a])
  end

  DRAWINGS["ratios/sga-to-revenue-ratio"] = lambda do |d|
    d.stack(["Revenue: 100", "Revenue: 100"], [50, :b, ["Cost of goods sold", "Goods"]], [30, :o, ["Selling, general and administrative costs", "SG&A"]], [20, :a, ["Left as profit", "Profit"]])
  end

  DRAWINGS["ratios/operating-ratio"] = lambda do |d|
    d.rows(100,[["Revenue: 100", "Revenue: 100"],:a,[[100,:a,nil,["100", "100"]]]],[["Costs: 85", "Costs: 85"],:t,[[60,:o,nil,["Goods sold: 60", "Goods: 60"]],[25,:g,nil,["Other costs: 25", "25"]]]])
  end

  DRAWINGS["ratios/research-and-development-ratio"] = lambda do |d|
    d.share(["Revenue: 100", "Revenue: 100"], [20, :o, ["Research and development", "Research"]], [80, :a, ["Everything else", "Everything else"]])
  end

  DRAWINGS["ratios/research-and-development-to-market-cap"] = lambda do |d|
    d.grid([5, :o, ["Research: 5", "R&D 5"]], [95, :a, ["Market value: 100", "Value|100"]])
  end

  # five vintages of research, each worn a little further
  DRAWINGS["ratios/research-and-development-capital-to-assets"] = lambda do |d|
    x0, slot, u, base = d.s(30, 0), d.s(104, 47), d.s(13, 12), 34 + 10 * d.s(13, 12)
    [2, 4, 6, 8, 10].each_with_index do |v, i|
      x = x0 + i * slot
      w = slot - d.s(26, 9)
      d.rect(x, base - 10 * u, w, 10 * u, "g", 3)
      d.rect(x, base - v * u, w, v * u, "u-a", 3)
      d.t(x + w / 2, base - v * u / 2 + 5, v.to_s, "t", :mid)
      d.t(x + w / 2, base + 20, i == 4 ? "Now" : ["#{4 - i} years ago", "-#{4 - i}"], "m", :mid, :bold => false)
    end
    d.t(x0, 18, ["10 of research a year; dashed: the part worn off", "Dashed: worn off"])
    ax = d.s(620, 248)
    s = d.s(150, 90)
    ay = base - s
    d.rect(ax, ay, s, s, "f-o f-more", 3)
    k = s / 2.0
    d.rect(ax, base - k, k, k, "bg", 3)
    d.rect(ax, base - k, k, k, "u-a", 3)
    d.t(ax + k / 2, base - k / 2 + 6, "30", "t", :mid)
    d.t(ax + s / 2, ay + k * 0.6, ["Assets: 120", "120"], "t", :mid)
    d.t(ax, base + 20, ["Research capital of 30: 25% of assets", "25% of assets"], "a-t")
    base + 28
  end

  DRAWINGS["ratios/selling-and-marketing-ratio"] = lambda do |d|
    d.donut(["Revenue|100", "Revenue|100"], [25, :o, ["Selling and marketing: 25", "Selling: 25"]], [75, :a, ["Everything else: 75", "The rest: 75"]])
  end

  DRAWINGS["ratios/general-and-administrative-ratio"] = lambda do |d|
    d.share(["Revenue: 100", "Revenue: 100"], [10, :o, ["Overhead", "Overhead"]], [10, :a, ["Left for the rest of the business", "Rest of the business"], nil, 9])
  end

  DRAWINGS["ratios/stock-based-compensation-ratio"] = lambda do |d|
    d.grid([8, :o, ["Paid in shares: 8", "Shares|8"]], [92, :a, ["Revenue: 100", "Revenue|100"]])
  end

  DRAWINGS["ratios/deferred-revenue-ratio"] = lambda do |d|
    d.rows(100, [["Delivered this year: revenue", "Delivered: revenue"], :a, [[100, :a]]], [["Paid by customers, still to be delivered", "Paid, still to deliver"], :o, [[30, :o]]])
  end

  DRAWINGS["ratios/working-capital-turnover-ratio"] = lambda do |d|
    d.rows(150, [["Working capital", "Working capital"], :a, [[50, :a]]], [["Revenue of the year: 150", "Revenue: 150"], :o, [[50, :o, nil, nil, 3]]])
  end

  DRAWINGS["ratios/capex-intensity"] = lambda do |d|
    d.stack(["Revenue: 100", "Revenue: 100"], [80, :a, ["Left for everything else", "Everything else"]], [20, :o, ["Spent on long-term assets", "Capex"]])
  end

  # a waterfall of the asset base
  DRAWINGS["ratios/asset-growth"] = lambda do |d|
    d.pillars([["Start of the year", "Start"], :a, [[200, :a]]], [["End: 230", "End: 230"], :o, [[200, :b], [30, :o]]], :line_at => 200, :note => ["30 more, or 15%", "+15%"], :note_at => 215)
  end

  DRAWINGS["ratios/investment-to-assets"] = lambda do |d|
    d.rows(200, [["Assets at the start of the year", "Assets at the start"], :a, [[200, :a]]], [["Invested in the year", "Invested"], :o, [[16, :o], [4, :v]], nil, ["16 in plant and 4 in inventory", "Plant 16, stock 4"]])
  end

  DRAWINGS["ratios/inventory-investment"] = lambda do |d|
    d.rows(200, [["Average assets: 200", "Assets: 200"], :a, [[10, :a, nil, nil, 20]]], [["Inventory added in the year", "Inventory added"], :o, [[10, :o]], nil, ["10, one part in twenty", "10, one in twenty"]])
  end

  DRAWINGS["ratios/capital-allocation"] = lambda do |d|
    d.ranking([[30, :o, ["Research", "Research"]], [25, :a, ["Dividends", "Dividends"]], [20, :v, ["Capital expenditure", "Capex"]], [10, :g, ["Acquisitions", "Acquisitions"]], [10, :y, ["Working capital", "Working cap."]], [5, :e, ["Share buybacks", "Buybacks"]]], ["Where the 100 goes", "Where the 100 goes"])
  end

  DRAWINGS["ratios/fixed-asset-age"] = lambda do |d|
    d.share(["Fixed assets: 100", "Fixed assets: 100"], [10, :o, ["Written off this year", "This year"]], [10, :a, ["Nine more years of depreciation", "Nine more years of depreciation"], nil, 9])
  end

  DRAWINGS["ratios/useful-life-of-fixed-assets"] = lambda do |d|
    d.series(["Depreciation: 10 a year, for twelve years", "Depreciation: 10 a year, for twelve years"], (1..12).map { |i| [130 - 10 * i, i == 12 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] }, :size => d.s(15, 10))
  end

  # a slope that reaches the ground
  DRAWINGS["ratios/remaining-life-of-fixed-assets"] = lambda do |d|
    d.plot(["Value of the assets", "Value of the assets"], [-4, 10], [0, 150], [[:fill, [[-4, 140], [0, 100], [0, 0], [-4, 0]], :m], [:fill, [[0, 100], [10, 0], [0, 0]], :a], [:line, [[-4, 140], [0, 100]], :m], [:line, [[0, 100], [10, 0]], :a],
                                                                               [:line, [[3, 70], [4, 70], [4, 60]], :o], [:text, 4.2, 69, ["Depreciation: 10 a year", "10 a year"], :o, :start], [:dot, 0, 100, :a, ["Worth 100 now", "Now: 100"], :upright],
                                                                               [:text, 3.6, 22, ["10 years left", "10 years left"], :t], [:text, -2, 40, ["Past years", "Past"], :m]],
           :ticks => [[0, "Now"], [5, ["Year 5", "5"]], [10, ["Year 10", "10"]]])
  end

  DRAWINGS["ratios/net-long-term-asset-turnover"] = lambda do |d|
    d.rows(250, [["Net long-term assets", "Net long-term assets"], :a, [[100, :a]]], [["Revenue of the year: 250", "Revenue: 250"], :o, [[100, :o, nil, nil, 2], [50, :o]]])
  end

  DRAWINGS["ratios/fundamental-signals"] = lambda do |d|
    a, o = [[100, 102, 105, 107, 110], [100, 107, 114, 122, 130]].map { |l| l.each_with_index.map { |v, i| [i, v] } }
    d.plot(["Level, a year ago = 100", "Level, a year ago = 100"], [0, 4], [94, 136], [[:fill, o + a.reverse, :o], [:line, a, :a], [:line, o, :o], [:gap, 4, 110, 130, :t, ["20 points", "20 points"], :right],
                                                                                     [:dot, 4, 130, :o, ["Receivables: +30%", "Receivables: +30%"], :right], [:dot, 4, 110, :a, ["Revenue: +10%", "Sales: +10%"], :right]],
           :ticks => [[0, ["A year ago", "A year ago"]], [4, "Now"]], :right => [190, 130])
  end

  DRAWINGS["ratios/net-capital-expenditure"] = lambda do |d|
    d.rows(120, [["Capital expenditure: 120", "Capital expenditure: 120"], :o, [[100, :p, nil, ["Replaces depreciated assets: 100", "Replacement: 100"]], [20, :o, nil, ["Growth: 20", "20"]]]], [["Depreciation and amortization", "Depreciation"], :a, [[100, :a]]])
  end

  DRAWINGS["ratios/capex-to-operating-cash-flow-ratio"] = lambda do |d|
    d.share(["Cash from operations: 100", "Cash: 100"], [60, :o, ["Capital expenditure", "Capex"]], [40, :a, ["Free cash flow", "Free cash flow"]])
  end

  DRAWINGS["ratios/revenue-per-employee"] = lambda do |d|
    d.series(["Revenue of 500, brought in by five employees", "Revenue of 500, five employees"], (1..5).map { |i| [100, i == 1 ? :o : :a, d.big? ? "Employee #{i}" : i.to_s] }, :size => d.s(18, 15), :high => d.s(150, 134))
  end

  DRAWINGS["ratios/net-income-per-employee"] = lambda do |d|
    d.donut(["Net income|100", "Net income|100"], [20, :o, ["One employee: 20", "One of five:|20"]], [20, :a, ["The other four: 20 each", "The others:|20 each"], nil, 4])
  end
end
