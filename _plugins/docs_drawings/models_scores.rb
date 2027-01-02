# frozen_string_literal: true

# The drawings on the pages with scores, accruals and the cost of capital, one of its own for each
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["models/piotroski-score"] = lambda do |d|
    d.given(d.signed(["Tests that are passed, 1, or failed, 0", "Tests: passed is 1, failed is 0"], [1, 1, 1, 0, 1, 1, 1, 0, 1], %i[a a a a o o o v v],
                     labels: [d.s("Return", "1"), d.s("Cash", "2"), d.s("Return up", "3"), d.s("Accruals", "4"), d.s("Leverage", "5"), d.s("Current", "6"), d.s("Shares", "7"), d.s("Margin", "8"), d.s("Turnover", "9")]),
            [["Profitability: 3", "Profitability: 3"], :a], [["Leverage and liquidity: 3", "Leverage: 3"], :o], [["Operating efficiency: 1", "Efficiency: 1"], :v])
  end

  DRAWINGS["models/springate-score"] = lambda do |d|
    d.flow([0.41, :a, ["Working capital", "Working"]], [0.31, :o, ["Operating profit", "Profit"]], [0.2, :v, ["Profit before tax", "Pre-tax"]], [0.2, :g, ["Sales", "Sales"]], [nil, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/grover-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [0.057, :n, ["Constant", "Constant"]], [0.33, :a, ["Working capital", "Working cap."]], [0.34, :o, ["Operating income", "Income"]], [-0.001, :v, ["Return on assets", "Return"]], [0.73, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/synthetic-credit-rating"] = lambda do |d|
    d.rows(8.5, [["Operating income: 40, or 4 times the interest", "Operating income: 40"], :a, [[4, :a, nil, "4x"]]], [["Interest expense: 10", "Interest expense: 10"], :o, [[1, :o, nil, "1x"]]], [["Rating that belongs to each coverage", "Rating at each coverage"], :m, [[3, :n, nil, ["BBB or lower", "BBB or lower"]], [1.25, :v, nil, "A-"], [1.25, :n, nil, "A"], [1, :n, nil, "A+"], [2, :n, nil, "AA"]]], :high => d.s(46, 42))
  end

  # eight signals, on or off
  DRAWINGS["models/dechow-f-score"] = lambda do |d|
    d.rows(0.37, [["The average company", "The average company"], :o, [[0.37, :o, nil, "0.37%"]]], [["This company", "This company"], :a, [[0.31, :a, nil, "0.31%"]], 0.37])
  end

  DRAWINGS["models/montier-c-score"] = lambda do |d|
    d.signed(["Warning signs that are on, 1, or off, 0", "Warning signs: on is 1, off is 0"],[1.0, 1.0, 0.0, 1.0, 0.0, 1.0],[:a,:o,:v,:g,:y,:e],:labels=>[d.s("Profit above cash", "Cash"),d.s("Unpaid invoices", "Invoice"),d.s("Inventory", "Stock"),d.s("Other assets", "Other"),d.s("Depreciation", "Deprec."),d.s("Fast growth", "Growth")])
  end

  DRAWINGS["models/accrual-components"] = lambda do |d|
    d.share(["Total accruals: 6%", "Total accruals: 6%"], [3, :a, ["Working capital", "Working"], "3%"], [2, :o, ["Non-current operating", "Non-current"], "2%"], [1, :v, ["Financial", "Financial"], "1%"], :tone => :m)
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

  # the multiple that is explained and the one that is paid
  DRAWINGS["models/bottom-up-beta"] = lambda do |d|
    d.flow([0.8, :a, ["Industry beta", "Industry"]], [0.4, :o, ["Debt to equity of 0.5", "Debt"]], [-0.1, :g, ["Tax rate of 25%", "Tax"]], [nil, :m, ["Bottom-up beta", "Result"]])
  end

  DRAWINGS["models/fama-french-cost-of-equity"] = lambda do |d|
    d.share(["Cost of equity: 10%", "Cost of equity: 10%"], [3, :a, ["Risk-free rate", "Risk-free"], "3%"], [5, :o, ["Market: 1.0 x 5%", "Market"], "5%"], [1, :v, ["Size", "Size"], "1%"], [1, :g, ["Value", "Value"], "1%"], :tone => :m)
  end

end
