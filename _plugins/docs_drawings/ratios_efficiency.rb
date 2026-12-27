# frozen_string_literal: true

# The drawings on the efficiency pages, one of its own for each (see ratios.rb)
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/inventory-turnover-ratio"] = lambda do |d|
    d.rows(120, [["Average stock", "Average stock"], :o, [[20, :o]]], [["Cost of the goods sold in the year: 120", "Goods sold: 120"], :a, [[20, :a, nil, nil, 6]]])
  end

  DRAWINGS["ratios/asset-turnover-ratio"] = lambda do |d|
    d.rows(300, [["Assets", "Assets"], :a, [[200, :a]]], [["Sales in the year: 300", "Sales: 300"], :o, [[200, :o, nil, ["Once the assets: 200", "200"]], [100, :o, nil, ["and half: 100", "100"]]]])
  end

  DRAWINGS["ratios/cash-turnover-ratio"] = lambda do |d|
    d.rows(100, [["Average cash", "Average cash"], :a, [[20, :a]]], [["Revenue of the year: 100", "Revenue: 100"], :o, [[20, :o, nil, nil, 5]]])
  end

  DRAWINGS["ratios/days-of-inventory-outstanding"] = lambda do |d|
    d.rows(292, [["Goods sold in a year: 292", "Sold in a year: 292"], :a, [[292, :a]]], [["Stock", "Stock"], :o, [[40, :o]]], [["The stock covers 50 of the 365 days", "It covers 50 of the 365 days"], :g, [[40, :g, nil, "50"], [252, :h, nil, "315"]]], :high => d.s(44, 40))
  end

  DRAWINGS["ratios/days-of-sales-outstanding"] = lambda do |d|
    d.rows(365, [["Revenue of the year: 365", "Revenue: 365"], :a, [[365, :a]]], [["Receivables", "Receivables"], :o, [[50, :o]], nil, ["50 days of revenue", "50 days"]], [["Days in the year", "Days"], :g, [[50, :g], [315, :h, nil, ["The other 315 days", "315"]]]], :high => d.s(44, 40))
  end

  DRAWINGS["ratios/operating-cycle"] = lambda do |d|
    d.share(["From purchase to payment: 90 days", "90 days"], [50, :a, ["Days in stock", "Days in stock"]], [40, :o, ["Days until customers pay", "Until paid"]])
  end

  DRAWINGS["ratios/accounts-payables-turnover-ratio"] = lambda do |d|
    d.flow([60, :o, ["Paid once", "1x"]], [60, :o, ["Twice", "2x"]], [60, :o, ["Three times", "3x"]], [60, :o, ["Four times", "4x"]], [60, :o, ["Five times", "5x"]], [60, :a, ["Owed", "Owed"], :new])
  end

  DRAWINGS["ratios/days-of-accounts-payable-outstanding"] = lambda do |d|
    d.plot(["Goods bought since the start of the year", "Goods bought so far"], [0, 365], [0, 400], [[:line, [[0, 0], [365, 365]], :a], [:fill, [[305, 0], [305, 305], [365, 365], [365, 0]], :o], [:gap, 365, 305, 365, :o], [:line, [[305, 305], [365, 305]], :o, true], [:text, 300, 345, ["Not yet paid: 60", "Not paid: 60"], :o, :end], [:text, 150, 80, ["Paid", "Paid"], :a], [:dot, 365, 365, :a, ["Bought: 365", "365"], :up]], :ticks => [[0, "0"], [305, ["Day 305", "305"]], [365, ["365 days", "365"]]])
  end

  DRAWINGS["ratios/cash-conversion-efficiency"] = lambda do |d|
    d.share(["Revenue: 100", "Revenue: 100"], [40, :o, ["Collected as cash from operations", "Collected"]], [60, :b, ["Spent or not yet paid", "The rest"]])
  end

  DRAWINGS["ratios/receivables-turnover"] = lambda do |d|
    d.donut(["Owed|60", "Owed|60"], [60, :o, ["Revenue: 360, collected in six rounds of 60", "Revenue:|6 x 60"], nil, 6])
  end

  DRAWINGS["ratios/sga-to-revenue-ratio"] = lambda do |d|
    d.stack(["Revenue: 100", "Revenue: 100"], [50, :b, ["Cost of the goods", "Goods"]], [30, :o, ["Selling, general and administrative costs", "SG&A"]], [20, :a, ["Left as profit", "Profit"]])
  end

  DRAWINGS["ratios/fixed-asset-turnover"] = lambda do |d|
    d.rows(280, [["Property, plant and equipment", "Plant"], :a, [[200, :a]]], [["Revenue of the year: 280", "Revenue: 280"], :o, [[200, :o], [80, :o]]])
  end

  # a hundred seats
  DRAWINGS["ratios/operating-ratio"] = lambda do |d|
    rows = [11, 14, 16, 18, 20, 21]
    r0, step = d.s(74, 50), d.s(27, 20)
    cx, cy = d.s(430, 170), r0 + 5 * step + 18
    seats = rows.each_with_index.flat_map { |n, i| (0...n).map { |j| [j / (n - 1.0), r0 + i * step] } }.sort_by { |a, r| [a, r] }
    seats.each_with_index do |(a, r), i|
      t = Math::PI * (1 - a)
      d.circle(cx + r * Math.cos(t), cy - r * Math.sin(t), d.s(9.5, 6.6), i < 60 ? "u-o" : i < 85 ? "f-o f-more" : "f-m f-more")
    end
    d.t(cx, cy, "85", "t", :mid, :size => d.s(34, 24))
    d.t(cx, cy + 20, ["of 100 seats taken by costs", "of 100 go to costs"], "m", :mid, :bold => false)
    y = cy + 48
    [[d.s(200, 0), ["Goods sold: 60", "Goods: 60"], "o-t", :start], [d.s(430, 178), ["Operating expenses: 25", "Expenses: 25"], "o-t", :mid], [d.s(700, 340), ["Left: 15", "Left: 15"], "m", :end]].each { |x, l, c, a| d.t(x, y, l, c, a) }
    y + 8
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
    d.t(x0, 18, ["10 of research in every year. The dashed part has lost its value", "10 a year, dashed is worn off"])
    ax = d.s(620, 248)
    s = d.s(150, 90)
    ay = base - s
    d.rect(ax, ay, s, s, "f-o f-more", 3)
    k = s / 2.0
    d.rect(ax, base - k, k, k, "bg", 3)
    d.rect(ax, base - k, k, k, "u-a", 3)
    d.t(ax + k / 2, base - k / 2 + 6, "30", "t", :mid)
    d.t(ax + s / 2, ay + k * 0.6, ["Assets: 120", "120"], "t", :mid)
    d.t(ax, base + 20, ["Research capital is a quarter", "a quarter"], "a-t")
    base + 28
  end

  DRAWINGS["ratios/research-and-development-surprise"] = lambda do |d|
    d.signed(nil, [12, 6, 30, 8], [:a, :o, :v, :g], :labels => [["To revenue", "Revenue"], ["To assets", "Assets"], ["Growth", "Growth"], ["Growth to assets", "To assets"]], :unit => "%", :levels => [[5, :t, nil]], :size => d.s(18, 15))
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
  DRAWINGS["ratios/capex-to-depreciation"] = lambda do |d|
    top, h, slot = 26, d.s(200, 176), d.w / 4.0
    y = ->(v) { top + h - (v - 100) * h / 140.0 }
    bars = [[200, 100, "f-m f-more", ["Start of year", "Start"], "", "m"], [200, 150, "u-a", ["Lost to depreciation", "Lost"], "-50", "a-t"], [225, 150, "u-o", ["New investment", "Invested"], "+75", "o-t"], [225, 100, "f-m f-more", ["End of year", "End"], "+25", "m"]]
    bars.each_with_index do |(a, b, cls, label, v, tc), i|
      x, w = i * slot + slot * 0.13, slot * 0.74
      d.rect(x, y.(a), w, y.(b) - y.(a), cls, 3)
      d.t(x + w / 2, i == 3 ? y.(a) - 9 : (y.(a) + y.(b)) / 2 + 6, v, i == 3 ? "o-t" : "t", :mid, :size => d.s(18, 15)) unless v.empty?
      d.t(x + w / 2, top + h + 20, label, tc, :mid)
      next if i == 3
      lv = [200, 150, 225][i]
      d.line(x + w, y.(lv), (i + 1) * slot + slot * 0.13, y.(lv), "s-m dash")
    end
    d.line(3 * slot + slot * 0.13, y.(200), d.w - slot * 0.13, y.(200), "inner")
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/asset-growth"] = lambda do |d|
    d.pillars([["Start of the year", "Start"], :a, [[200, :a]]], [["End: 230", "End: 230"], :o, [[200, :b], [30, :o]]], :line_at => 200, :note => ["30 more, or 15%", "+15%"], :note_at => 215)
  end

  DRAWINGS["ratios/net-operating-assets"] = lambda do |d|
    d.flow([80, :a, ["Operating assets", "Assets"]], [-30, :o, ["Operating liabilities", "Liabilities"]], [nil, :m, ["Net operating assets", "Net"]], [100, :g, ["Total assets", "Total"], :new])
  end

  DRAWINGS["ratios/abnormal-capital-investment"] = lambda do |d|
    base, u, wd = d.s(208, 188), d.s(12, 10.6), d.w - d.s(210, 0)
    d.cols(base, u, [[10, "u-a", "10%", ["Three years ago", "3 ago"], "m"], [10, "u-a", "10%", ["Two years ago", "2 ago"], "m"], [10, "u-a", "10%", ["Last year", "Last"], "m"], [15, "p-m f-none", nil, ["This year", "Now"], "o-t"]], :wide => wd)
    slot = wd / 4.0
    x = 3 * slot + slot * 0.14
    d.rect(x, base - 15 * u, slot * 0.72, 15 * u, "bg", 3)
    d.bar(x, base - 10 * u, slot * 0.72, 10 * u, "f-o f-more", "10%", :size => d.s(17, 14))
    d.bar(x, base - 15 * u, slot * 0.72, 5 * u - 2, "u-o", "+5%", :size => d.s(17, 14))
    d.line(0, base - 10 * u - 1, wd, base - 10 * u - 1, "s-m dash")
    d.t(d.s(wd + 12, x - 10), base - 12.5 * u + 5, ["Half as much again", "Half as much again"], "o-t", d.s(:start, :end))
    d.t(wd + 12, base - 10 * u + 18, "The usual level: 10%", "m") if d.big?
    d.t(0, 16, ["Capital expenditure as a share of sales", "Capex as a share of sales"], "t")
    d.line(0, base, d.w, base, "l")
    base + 30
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

  DRAWINGS["ratios/operating-leverage"] = lambda do |d|
    d.rows(100, [["Total assets", "Total assets"], :a, [[100, :a]]], [["Operating costs: 80", "Operating costs: 80"], :t, [[60, :o, nil, ["Cost of goods: 60", "Goods: 60"]], [20, :v, nil, ["Overhead: 20", "20"]]], 100])
  end

  DRAWINGS["ratios/fixed-asset-age"] = lambda do |d|
    d.share(["Fixed assets: 100", "Fixed assets: 100"], [10, :o, ["Written off this year", "This year"]], [10, :a, ["Nine more years at this rate", "Nine more years"], nil, 9])
  end

  DRAWINGS["ratios/average-age-of-fixed-assets"] = lambda do |d|
    d.flow(*(1..6).map { |i| [10, i == 6 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] }, [nil, :m, ["Written off", "Total"]])
  end

  DRAWINGS["ratios/useful-life-of-fixed-assets"] = lambda do |d|
    d.series(["10 is written off each year: twelve years in all", "10 a year: twelve years"], (1..12).map { |i| [130 - 10 * i, i == 12 ? :o : :a, d.big? ? "Year #{i}" : i.to_s] }, :size => d.s(15, 10))
  end

  # a slope that reaches the ground
  DRAWINGS["ratios/remaining-life-of-fixed-assets"] = lambda do |d|
    top, h, left = 34, d.s(200, 176), d.s(250, 80)
    w = d.w - left - 12
    x, y = ->(v) { left + v * w / 10.0 }, ->(v) { top + h - v * h / 100.0 }
    d.shape([[0, y.(136)], [x.(0), y.(100)], [x.(0), y.(0)], [0, y.(0)]].map { |a, b| [a, [b, 4].max] }, "f-m")
    d.shape([[x.(0), y.(100)], [x.(10), y.(0)], [x.(0), y.(0)]], "f-a f-more")
    d.path(d.poly([[x.(0), y.(100)], [x.(10), y.(0)]]), "p-a", :width => 3)
    d.path("M#{x.(3)} #{y.(70)}H#{x.(4)}V#{y.(60)}", "p-o", :width => 2.5)
    d.t(x.(4) + 8, y.(66), ["10 a year", "10 a year"], "o-t")
    d.circle(x.(0), y.(100), 7, "a-t")
    d.t(x.(0) + 14, y.(100) + 2, ["Worth 100 now", "100 now"], "a-t")
    d.t(x.(5), y.(16), ["10 years left", "10 years left"], "t", d.s(:mid, :end))
    d.t(d.s(20, 6), y.(24), ["Already|depreciated", "Past"], "m", :start, :bold => false)
    [0, 5, 10].each { |v| d.t(x.(v), top + h + 20, v.zero? ? "Now" : ["Year #{v}", v.to_s], "m", v == 10 ? :end : :mid, :bold => false) }
    d.line(0, top + h, d.w, top + h, "l")
    top + h + 26
  end

  DRAWINGS["ratios/net-long-term-asset-turnover"] = lambda do |d|
    d.rows(250, [["Net long-term assets", "Net long-term assets"], :a, [[100, :a]]], [["Revenue of the year: 250", "Revenue: 250"], :o, [[100, :o, nil, nil, 2], [50, :o]]])
  end

  DRAWINGS["ratios/fundamental-signals"] = lambda do |d|
    wd = d.w - d.s(220, 84)
    x, y = d.axes(0, 16, wd, d.s(184, 164), [0, 4], [94, 133])
    a, o = [[100, 102, 105, 107, 110], [100, 107, 114, 122, 130]].map { |l| l.each_with_index.map { |v, i| [x.(i), y.(v)] } }
    d.shape(o + a.reverse, "f-o")
    d.path(d.poly(a), "p-a", :width => 4)
    d.path(d.poly(o), "p-o", :width => 4)
    d.t(wd + 12, y.(130) + 5, ["Receivables: +30%", "Owed|+30%"], "o-t")
    d.t(wd + 12, y.(120) + 5, ["20 points apart", "20 apart"], "t")
    d.t(wd + 12, y.(110) + 5, ["Revenue: +10%", "Sales|+10%"], "a-t")
    d.t(0, y.(94) + 20, "A year ago", "m", :start, :bold => false)
    d.t(wd, y.(94) + 20, "Now", "m", :end, :bold => false)
    y.(94) + 28
  end

  DRAWINGS["ratios/net-capital-expenditure"] = lambda do |d|
    d.rows(120, [["Capital expenditure: 120", "Capital expenditure: 120"], :o, [[100, :p, nil, ["Replaces what wears out: 100", "Replaces: 100"]], [20, :o, nil, ["Growth: 20", "20"]]]], [["Depreciation and amortization", "Depreciation"], :a, [[100, :a]]])
  end

  DRAWINGS["ratios/capex-to-operating-cash-flow-ratio"] = lambda do |d|
    d.share(["Cash from operations: 100", "Cash: 100"], [60, :o, ["Capital expenditure", "Capex"]], [40, :a, ["Left over", "Left over"]])
  end

  DRAWINGS["ratios/revenue-per-employee"] = lambda do |d|
    d.series(["Revenue of 500, brought in by five employees", "Revenue of 500, five employees"], (1..5).map { |i| [100, i == 1 ? :o : :a, d.big? ? "Employee #{i}" : i.to_s] }, :size => d.s(18, 15), :high => d.s(150, 134))
  end

  DRAWINGS["ratios/net-income-per-employee"] = lambda do |d|
    d.donut(["Income|100", "Income|100"], [20, :o, ["One employee: 20", "One of five:|20"]], [20, :a, ["The other four: 20 each", "The others:|20 each"], nil, 4])
  end
end
