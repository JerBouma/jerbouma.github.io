# frozen_string_literal: true

# The drawings on the pages with scores, accruals and the cost of capital, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["models/taffler-z-score"] = lambda do |d|
    d.flow([3.2,:n,["Constant", "Start"]],[1.22,:a,["Profit", "Profit"]],[1.25,:o,["Current assets", "Assets"]],[-2.67,:v,["Current debts", "Debts"]],[2.9,:g,["Days without credit", "Days"]],[nil,:m,["Score", "Score"]])
  end

  DRAWINGS["models/piotroski-score"] = lambda do |d|
    d.given(d.signed(["Tests that are passed, 1, or failed, 0", "Tests: passed is 1, failed is 0"], [1, 1, 1, 0, 1, 1, 1, 0, 1], %i[a a a a o o o v v],
                     labels: [d.s("Return", "1"), d.s("Cash", "2"), d.s("Return up", "3"), d.s("Accruals", "4"), d.s("Leverage", "5"), d.s("Current", "6"), d.s("Shares", "7"), d.s("Margin", "8"), d.s("Turnover", "9")]),
            [["Profitability: 3", "Profitability: 3"], :a], [["Leverage and liquidity: 3", "Leverage: 3"], :o], [["Operating efficiency: 1", "Efficiency: 1"], :v])
  end

  DRAWINGS["models/beneish-m-score"] = lambda do |d|
    d.terms(["What each index adds to the score", "What each index adds"], [-4.84, :n, ["Constant", "Constant"]], [0.92, :a, ["Receivables", "Receivables"]], [0.528, :o, ["Gross margin", "Margin"]], [0.404, :v, ["Asset quality", "Assets"]], [0.892, :g, ["Sales growth", "Sales"]], [0.115, :y, ["Depreciation", "Depreciation"]], [-0.172, :e, ["Overhead", "Overhead"]], [0.094, :m, ["Accruals", "Accruals"]], [-0.327, :a, ["Leverage", "Leverage"]], [-2.39, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/ohlson-o-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [-1.32, :n, ["Constant", "Constant"]], [-2.81, :a, ["Size", "Size"]], [3.02, :o, ["Liabilities to assets", "Liabilities"]], [-0.29, :v, ["Working capital", "Working cap."]], [0.08, :g, ["Current ratio, inverted", "Current"]], [0, :y, ["Negative equity: no", "Neg. equity"]], [-0.12, :e, ["Return on assets", "Return"]], [-0.37, :m, ["Cash flow to liabilities", "Cash flow"]], [0, :a, ["Two years of losses: no", "Losses"]], [-0.05, :o, ["Change in income", "Income"]], [-1.86, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/zmijewski-score"] = lambda do |d|
    d.terms(["What each ratio adds to the score", "What each ratio adds"], [-4.34, :n, ["Constant", "Constant"]], [-0.23, :a, ["Return on assets", "Return"]], [3.41, :o, ["Liabilities to assets", "Liabilities"]], [-0.01, :v, ["Current ratio", "Current ratio"]], [-1.16, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/springate-score"] = lambda do |d|
    d.flow([0.41, :a, ["Working capital", "Working"]], [0.31, :o, ["Operating profit", "Profit"]], [0.2, :v, ["Profit before tax", "Pre-tax"]], [0.2, :g, ["Sales", "Sales"]], [nil, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/grover-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [0.057, :n, ["Constant", "Constant"]], [0.33, :a, ["Working capital", "Working cap."]], [0.34, :o, ["Operating income", "Income"]], [-0.001, :v, ["Return on assets", "Return"]], [0.73, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/fulmer-h-score"] = lambda do |d|
    d.given(d.signed(["What each of the nine ratios adds to the score", "What each ratio adds"],[1.11, 0.32, 0.01, 0.25, -0.04, 0.82, 2.88, 0.11, 0.89],[:a,:o,:v,:g,:y,:e,:a,:o,:v],:labels=>["V1","V2","V3","V4","V5","V6","V7","V8","V9"]), [["Constant: -6.075", "Constant: -6.075"],:m])
  end

  DRAWINGS["models/synthetic-credit-rating"] = lambda do |d|
    d.rows(8.5, [["Operating income: 40, or 4 times the interest", "Operating income: 40"], :a, [[4, :a, nil, "4x"]]], [["Interest expense: 10", "Interest expense: 10"], :o, [[1, :o, nil, "1x"]]], [["Rating that belongs to each coverage", "Rating at each coverage"], :m, [[3, :n, nil, ["BBB or lower", "BBB or lower"]], [1.25, :v, nil, "A-"], [1.25, :n, nil, "A"], [1, :n, nil, "A+"], [2, :n, nil, "AA"]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/magic-formula"] = lambda do |d|
    d.given(d.pillars([["Company A: 3", "A: 3"],:m,[[1,:a,nil,["1", "1"]],[2,:o,nil,["2", "2"]]]],[["Company B: 4", "B: 4"],:m,[[3,:a,nil,["3", "3"]],[1,:o,nil,["1", "1"]]]],[["Company C: 5", "C: 5"],:m,[[2,:a,nil,["2", "2"]],[3,:o,nil,["3", "3"]]]]), [["Rank on earnings yield", "Yield"],:a], [["Rank on return on capital", "Return on capital"],:o])
  end

  # eight signals, on or off
  DRAWINGS["models/mohanram-g-score"] = lambda do |d|
    names = [["Return on|assets", "Return"], ["Cash return|on assets", "Cash|return"], ["Cash above|profit", "Cash|flow"], ["Steady|profit", "Steady|profit"], ["Steady|sales", "Steady|sales"], ["Research", "Research"], ["Investment", "Invest-|ment"], ["Advertising", "Adver-|tising"]]
    on = [1, 1, 1, 0, 1, 1, 0, 1]
    per = d.s(8, 4)
    slot, h = d.w / per.to_f, d.s(96, 76)
    8.times do |i|
      x, y = i % per * slot, 4 + i / per * (h + 6)
      d.rect(x + 2, y, slot - 4, h, on[i] == 1 ? "u-a" : "f-o f-more", 4)
      d.t(x + slot / 2, y + d.s(36, 28), on[i].to_s, on[i] == 1 ? "t" : "o-t", :mid, :size => d.s(24, 19))
      d.t(x + slot / 2, y + d.s(62, 49), names[i], on[i] == 1 ? "t" : "o-t", :mid, :size => d.s(13, 11))
    end
    b = 4 + 8 / per * (h + 6)
    d.t(0, b + 20, ["Six of the eight signals are met. A score of 6 to 8 is high", "Six of the eight: a high score"], "t")
    b + 28
  end

  DRAWINGS["models/dechow-f-score"] = lambda do |d|
    d.rows(0.37, [["The average company", "The average company"], :o, [[0.37, :o, nil, "0.37%"]]], [["This company", "This company"], :a, [[0.31, :a, nil, "0.31%"]], 0.37])
  end

  DRAWINGS["models/montier-c-score"] = lambda do |d|
    d.signed(["Warning signs that are on, 1, or off, 0", "Warning signs: on is 1, off is 0"],[1.0, 1.0, 0.0, 1.0, 0.0, 1.0],[:a,:o,:v,:g,:y,:e],:labels=>[d.s("Profit above cash", "Cash"),d.s("Unpaid invoices", "Invoice"),d.s("Inventory", "Stock"),d.s("Other assets", "Other"),d.s("Depreciation", "Deprec."),d.s("Fast growth", "Growth")])
  end

  DRAWINGS["models/accruals-ratio"] = lambda do |d|
    d.flow([100, :a, ["Net income", "Income"]], [-80, :o, ["From operations", "Operating"]], [30, :v, ["Invested", "Invested"]], [nil, :m, ["Accruals", "Accruals"]], [500, :g, ["Average total assets", "Assets"], :new])
  end

  DRAWINGS["models/kaplan-zingales-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.1, :a, ["Cash flow", "Cash flow"]], [0.42, :o, ["Tobin's Q", "Tobin's Q"]], [0.94, :v, ["Debt", "Debt"]], [-0.39, :g, ["Dividends", "Dividends"]], [-0.13, :y, ["Cash", "Cash"]], [0.74, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/whited-wu-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.009, :a, ["Cash flow", "Cash flow"]], [-0.062, :o, ["Pays a dividend", "Dividend"]], [0.006, :v, ["Long-term debt", "Debt"]], [-0.304, :g, ["Size", "Size"]], [0.01, :y, ["Industry sales growth", "Industry"]], [-0.004, :e, ["Sales growth", "Sales"]], [-0.36, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/size-age-index"] = lambda do |d|
    d.signed(nil, [-3.39, 0.91, -0.4, -2.88], [:a, :o, :v, :m], :labels => [["Size", "Size"], ["Size squared", "Squared"], ["Age", "Age"], ["Index", "Index"]], :size => d.s(18, 15))
  end

  DRAWINGS["models/accrual-components"] = lambda do |d|
    d.share(["Total accruals: 6%", "Total accruals: 6%"], [3, :a, ["Working capital", "Working"], "3%"], [2, :o, ["Non-current operating", "Non-current"], "2%"], [1, :v, ["Financial", "Financial"], "1%"], :tone => :m)
  end

  DRAWINGS["models/accounting-conservatism"] = lambda do |d|
    d.signed(nil, [-2, -1, 1, -2, 20], [:a, :a, :a, :m, :o], :labels => [["Two years ago", "2 ago"], ["Last year", "Last"], ["This year", "Now"], ["Together", "Sum"], ["Total assets", "Assets"]], :size => d.s(18, 15))
  end

  DRAWINGS["models/benford-s-law-score"] = lambda do |d|
    d.signed(["How often each first digit is expected (%)", "How often each first digit is expected (%)"],[30.1, 17.6, 12.5, 9.7, 7.9, 6.7, 5.8, 5.1, 4.6],[:a,:n,:n,:n,:n,:n,:n,:n,:n],:labels=>[d.s("First digit 1", "1"),"2","3","4","5","6","7","8","9"])
  end

  DRAWINGS["models/earnings-consistency"] = lambda do |d|
    d.signed(["Change in earnings per share, by year", "Change in earnings per share"],[1.0, 2.0, 1.0, -1.0],:a,:labels=>[d.s("Year 1", "1"),"2","3","4"])
  end

  DRAWINGS["models/discretionary-accruals"] = lambda do |d|
    d.flow([10, :a, ["Total accruals", "Total"]], [-7, :o, ["Expected by the model", "Expected"]], [nil, :m, ["Discretionary accruals", "Left"]])
  end

  # seven tests on a list
  DRAWINGS["models/graham-criteria"] = lambda do |d|
    l = [[["Large enough", "Large enough"], 1], [["Strong finances", "Strong finances"], 0], [["Profit every year", "Profit every year"], 1], [["Long dividend record", "Dividend record"], 0], [["Earnings growth", "Earnings growth"], 1], [["Moderate price to earnings", "Price to earnings"], 1], [["Moderate price to assets", "Price to assets"], 1]]
    row, wd = d.s(33, 32), d.s(420, 230)
    l.each_with_index do |(n, ok), i|
      y = 4 + i * row
      d.rect(0, y, wd, row - 4, ok == 1 ? "f-a" : "f-o", 3)
      ok == 1 ? d.tick(20, y + row / 2 - 2, 14, "p-a") : d.cross(20, y + row / 2 - 2, 13, "p-o")
      d.t(42, y + row / 2 + 3, n, ok == 1 ? "a-t" : "o-t")
    end
    cx = wd + d.s(150, 56)
    r = d.s(92, 46)
    cy = 4 + 3.5 * row
    d.ring(cx, cy, r, [[1, "u-a"]] * 5 + [[1, "u-o"]] * 2, :inner => 0.66)
    d.t(cx, cy + d.s(8, 5), d.s("5 of 7", "5 of 7"), "t", :mid, :size => d.s(24, 14))
    4 + 7 * row
  end

  DRAWINGS["models/return-on-incremental-invested-capital-roiic"] = lambda do |d|
    d.rows(400, [["Capital before", "Capital before"], :g, [[300, :g]]], [["Capital now", "Capital now"], :v, [[400, :v]], nil], [["After-tax profit before", "After-tax profit before"], :o, [[60, :o]]], [["After-tax profit now", "After-tax profit now"], :a, [[80, :a]], nil, ["20 more, on 100 more capital", "20 more, on 100"]], :high => d.s(34, 32))
  end

  DRAWINGS["models/owner-earnings"] = lambda do |d|
    d.flow([50, :a, ["Net income", "Income"]], [20, :o, ["Depreciation", "Depr."]], [-15, :v, ["Maintenance", "Upkeep"]], [-5, :g, ["Working capital", "Working"]], [nil, :m, ["Owner earnings", "Owner"]])
  end

  # five years around their average
  DRAWINGS["models/normalized-earnings"] = lambda do |d|
    v = [60, 70, 50, 40, 30]
    mid, u, wd = d.s(112, 100), d.s(4, 3.6), d.w - d.s(170, 0)
    slot = wd / 5.0
    v.each_with_index do |q, i|
      x = (i + 0.5) * slot
      o = q - 50
      d.rect(x - slot * 0.36, o.positive? ? mid - o * u : mid, slot * 0.72, o.abs * u, o.positive? ? "u-a" : "f-a f-more", 3) unless o.zero?
      d.t(x, o.negative? ? mid - o * u + 20 : mid - o * u - 10, q.to_s, "a-t", :mid, :size => d.s(17, 14))
      d.t(x, mid + 20 * u + 44, d.big? ? "Year #{i + 1}" : (i + 1).to_s, "m", :mid, :bold => false)
    end
    d.line(0, mid, wd, mid, "s-o")
    d.t(d.s(wd + 12, wd), d.s(mid + 5, mid - 12), ["Normal level: 50", "Normal: 50"], "o-t", d.s(:start, :end))
    mid + 20 * u + 52
  end

  DRAWINGS["models/lintner-dividend-model"] = lambda do |d|
    d.given(d.signed(["Dividend by year, after profits rise from 20 to 28", "Dividend by year"], [10.0, 12.0, 13.0, 13.5, 13.75, 13.88], %i[v n n n n n], labels: [d.s("Before", "Before"), d.s("Year 1", "1"), "2", "3", "4", "5"], levels: [[14, :m, nil]]),
            [["Target of 14, the dashed line", "Target: 14"], :m], [["Profit: 28", "Profit: 28"], :g], [["b: 0.25", "b: 0.25"], :a], [["c: 0.5", "c: 0.5"], :o], [["Constant: 0", "Constant: 0"], :y], [["Chance: 0", "Chance: 0"], :e])
  end

  # the multiple that is explained and the one that is paid
  DRAWINGS["models/relative-valuation"] = lambda do |d|
    u, h = d.w / 25.0, d.s(58, 52)
    d.t(0, 14, ["What growth, payout and risk explain", "Explained by the regression"], "a-t")
    d.strip(24, h, [[5, "u-a", "5"]] * 4, :wide => 20 * u, :size => d.s(16, 13))
    y = 24 + h + 34
    d.t(0, y - 10, ["What the share trades at", "Trades at"], "o-t")
    d.strip(y, h, [[5, "f-o f-more", "5"]] * 4 + [[5, "u-o", "5"]], :size => d.s(16, 13))
    d.line(20 * u, 18, 20 * u, y + h + 8, "s-t dash")
    d.t(20 * u - 10, y + h + 24, "P/E of 20", "a-t", :end)
    d.t(d.w, y + h + 24, "25", "o-t", :end)
    y + h + 32
  end

  DRAWINGS["models/bottom-up-beta"] = lambda do |d|
    d.flow([0.8, :a, ["Industry beta", "Industry"]], [0.4, :o, ["Debt to equity of 0.5", "Debt"]], [-0.1, :g, ["Tax rate of 25%", "Tax"]], [nil, :m, ["Bottom-up beta", "Result"]])
  end

  DRAWINGS["models/fama-french-cost-of-equity"] = lambda do |d|
    d.share(["Cost of equity: 10%", "Cost of equity: 10%"], [3, :a, ["Risk free rate", "Risk free"], "3%"], [5, :o, ["Market: 1.0 x 5%", "Market"], "5%"], [1, :v, ["Size", "Size"], "1%"], [1, :g, ["Value", "Value"], "1%"], :tone => :m)
  end

  DRAWINGS["models/capitalized-r-and-d"] = lambda do |d|
    d.rows(600, [["Invested capital, with the research as an asset", "Capital, with the research"], :v, [[600, :v]]], [["Adjusted operating income: 120, of which 30 is tax", "Adjusted income: 120, tax 30"], :a, [[90, :a], [30, :o]], nil, ["90 is left: 15% of 600", "90: 15% of 600"]])
  end

  DRAWINGS["models/organization-capital"] = lambda do |d|
    d.flow([50, :a, ["Stock last year", "Stock"]], [-7.5, :g, ["Wears out: 15%", "Wears"]], [11, :o, ["Spending", "Spending"]], [-1, :v, ["Price rise", "Prices"]], [nil, :m, ["Stock this year", "Now"]])
  end

  DRAWINGS["models/cash-flow-return-on-investment-cfroi"] = lambda do |d|
    d.rows(134, [["Four years of 30, and 14 of assets at the end", "Four years of 30, 14 at the end"], :a, [[30, :a, nil, nil, 4], [14, :v]]], [["Worth today at 12% a year: 100, what the assets cost", "Worth today at 12%: 100"], :o, [[26.8, :o], [23.9, :o], [21.4, :o], [19.1, :o], [8.9, :w]], 134])
  end
end
