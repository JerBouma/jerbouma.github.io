# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  class Pen
    # the Altman steps, then the score on a scale on which the distress and safe zones are named
    def altman_clear(parts, score, distress, safe, book: true, start: nil, top: 4.0)
      names = [["Working capital", "Working capital: a ratio"], ["Retained earnings", "Retained earnings: a ratio"], ["Operating profit", "Operating profit: a ratio"], book ? ["Book value", "Book value of equity"] : ["Market value", "Market value of equity"], ["Sales", "Sales: a ratio"]]
      steps = parts.each_with_index.map { |v, i| [v, %i[a o v g y][i], names[i], nil, format("%.2f", v)] }
      steps.unshift([start, :n, ["Constant", "Constant"], nil, format("%.2f", start)]) if start
      y = flow(*steps, [nil, :m, ["Score", "Score"], nil, score]) + 24
      x = ->(v) { 10 + v * (w - 20) / top.to_f }
      rect(x.(0), y + 14, x.(distress) - x.(0), 24, "f-o f-more", 3)
      rect(x.(distress), y + 14, x.(safe) - x.(distress), 24, "f-m f-more", 3)
      rect(x.(safe), y + 14, x.(top) - x.(safe), 24, "f-a f-more", 3)
      line(x.(distress), y + 8, x.(distress), y + 44, "s-o dash")
      line(x.(safe), y + 8, x.(safe), y + 44, "s-a dash")
      rect(x.(score.to_f) - 2, y + 10, 4, 32, "u-m", 1)
      t(x.(score.to_f), y + 4, ["Score #{score}", "#{score}"], "t", :mid)
      t(10, y + 60, ["Distress below #{distress}", "Distress: below #{distress}"], "o-t")
      t(w - 10, y + 60, ["Safe above #{safe}", "Safe: above #{safe}"], "a-t", :end)
      t(10, y + 76, ["In between: grey", "Grey: in between"], "m", :start, bold: false)
      y + 84
    end

    # the chance of the value of the assets in a year, and the distance from the value of 100 to the debt of 80
    def default_clear(drift, vol, arrow, *notes)
      centre = Math.log(100) + drift - vol**2 / 2
      height = ->(v) { Math.exp(-((Math.log(v) - centre) / vol)**2 / 2) / (v * vol * Math.sqrt(2 * Math::PI)) }
      top = height.(Math.exp(centre - vol**2))
      ys1 = top * 1.12
      hgt = s(196, 172)
      yy = ->(v) { 30 + (ys1 - v) * hgt / ys1 }
      xx = ->(v) { (v - 45) * w / 145.0 }
      from = plot(["How likely each value of the assets is in a year", "Value of the assets in a year"], [45, 190], [0, ys1],
                  [[:under, height, 45, 80, :o], [:line, height, :m], [:at, 100, :a], [:text, 52, top * 0.5, %w[Default Default], :o, :start]],
                  :ticks => [[80, ["Debt: 80", "80"]], [100, ["Today: 100", "100"]], [170, "170"]], :xname => ["Value of the assets in a year", "Value in a year"])
      arrow_y = yy.(ys1 * 0.12)
      arrow(xx.(100), arrow_y, xx.(80) + 2, arrow_y, "t")
      t(xx.(101), arrow_y - 8, arrow, "t", :start)
      given(from, *notes)
    end

    # the required return, the growth and the part that is paid out, for the payout models
    def payout_clear(paid_label, *paid)
      rows(10, [["Required return: 10%", "Required: 10%"], :v, [[10, :v, nil, "10%"]]],
           [["Growth: 4%, which leaves 6% for the payout", "Growth: 4%"], :o, [[4, :o, nil, "4%"]], 10, ["6% left over", "6% left"]],
           [paid_label, :a, paid], :high => s(46, 42))
    end

    # from the equity to the net income: each column is the one before times a factor, named below the drawing
    def dupont_clear(*items)
      ends, factors = items.partition { |q| q[0].is_a?(Numeric) }
      list = [[40, :m, ["Equity", "Equity"]], [80, :y, ["Assets", "Assets"]], [100, :g, ["Revenue", "Revenue"]], *ends]
      given(signed(nil, list.map { |q| q[0] }, list.map { |q| q[1] }, :labels => list.map { |q| q[2] }, :size => s(18, 15)), *factors)
    end

    # the risk of the shares and of the debt, over the financing that it is spread over: the unlevered beta
    def unlever_clear(lev, debt_risk, debt, *notes)
      risk = lev + debt_risk
      given(rows([risk, 1 + debt].max, [["Risk of the shares and the debt: #{num(risk.round(2))}", "Risk: #{num(risk.round(2))}"], :t, [[lev, :a, nil, num(lev)], [debt_risk, :v, nil, num(debt_risk.round(3))]]],
                 [["Financing: 1 of equity and #{num(debt.round(3))} of debt", "Financing: #{num((1 + debt).round(2))}"], :t, [[1, :m, nil, "1"], [debt, :o, nil, num(debt.round(3))]]], :high => s(46, 42)), *notes)
    end

    # six stocks, each dot a stock, ranked by score and by the return that followed
    def rank_clear
      given(plot(["Rank by return afterwards, for each rank by score", "Rank by return and by score"], [0.4, 6.6], [0.3, 6.7],
                 [[:line, [[0.6, 0.6], [6.4, 6.4]], :n, true], [:dots, [2, 1, 3, 5, 4, 6].each_with_index.map { |r, i| [i + 1, r] }, :a], [:text, 0.45, 6.6, ["Rank by return: 6 is the best", "By return"], :a, :start]],
                 ticks: [[1, ["Lowest score", "Lowest"]], [6, ["Highest score", "Highest"]]], :xname => ["Rank by score", "By score"]),
            [["Each dot is a stock: its rank by score and by its later return", "Dot: a stock"], :a, :dot], [["The same rank by both", "Same rank"], :n, :dash], ["Rank by return: 2, 1, 3, 5, 4, 6", :o])
    end
  end


  DRAWINGS["models/free-cash-flow-to-equity-valuation"] = lambda do |d|
    d.rows(160, [["The shareholders' cash, worth today: 160", "Shareholders' cash, today: 160"], :a, [[60, :a, nil, ["First ten years: 60", "Years 1-10: 60"]], [100, :b, nil, ["Every year after that: 100", "Later: 100"]]]], [["Ten shares with 16 each", "Ten shares with 16 each"], :o, [[16, :o, nil, nil, 10]]])
  end

  DRAWINGS["models/weighted-average-cost-of-capital-wacc"] = lambda do |d|
    d.given(d.areas(["Width is the share of the financing, height its cost after tax", "Width: share, height: cost"], [60, 9, :v, ["Cost of equity: 9%", "9%"], ["Equity: 60%", "Equity: 60%"], :a], [40, 4, :g, ["Debt after tax: 3%", "3%"], ["Debt: 40%, at 4%", "Debt: 40%, at 4%"], :o, [1, :y, nil]]), [["Yellow, on top of the debt: the 1% tax it saves", "Yellow: tax saved, 1%"], :y, :bar], ["Cost of debt: 4%", :g], ["Tax rate: 25%", :y])
  end

  DRAWINGS["models/intrinsic-valuation"] = lambda do |d|
    d.rows(200, [["Equity value today: 200", "Value: 200"], :a, [[74, :a, nil, ["First ten years: 74", "Years 1-10: 74"]], [126, :b, nil, ["Every year after that: 126", "Later: 126"]]]], [["Ten shares with 20 each", "Ten shares, 20 each"], :o, [[20, :o, nil, nil, 10]]])
  end

  DRAWINGS["models/walter-model"] = lambda do |d|
    d.given(d.rows(20, [["Earnings per share: 10", "Earnings: 10"], :o, [[4, :a, nil, ["Paid out: 4", "Paid: 4"]], [6, :o, nil, ["Kept: 6", "Kept: 6"]]]], [["Return on the kept earnings: 20%", "Kept earns 20%"], :v, [[20, :v, nil, "20%"]]], [["Required return: 10%, so the kept part counts twice", "Required: 10%"], :g, [[10, :g, nil, "10%"]]], :high => d.s(46, 42)), ["The 6 kept counts twice: 4 + 12 = 16", :m], ["Value: 16 / 10% = 160", :m])
  end

  DRAWINGS["models/present-value-of-growth-opportunities-pvgo"] = lambda do |d|
    d.rows(100, [["Share price: 100", "Share price"], :a, [[100, :a]]], [["Earnings per share: 5", "Earnings: 5"], :o, [[5, :o]]], [["Required return: 8%", "Required: 8%"], :v, [[8, :v, nil, "8%"]]], [["Value without growth: 62.5", "No growth: 62.5"], :m, [[62.5, :m]], 100, ["Growth: 37.5", "Growth: 37.5"]], :high => d.s(34, 32))
  end

  DRAWINGS["models/sustainable-growth-rate-sgr"] = lambda do |d|
    d.rows(20, [["Return on equity: 20%", "Return: 20%"], :a, [[20, :a, nil, "20%"]]], [["Kept in the company: 60% of 20%, which is 12%", "Kept: 60% of 20% = 12%"], :o, [[12, :o, nil, "12%"]], 20, ["Paid out: 8", "Paid out: 8"]])
  end

  DRAWINGS["models/tobin-s-q-ratio"] = lambda do |d|
    d.rows(250, [["What the market pays: 150 + 100 = 250", "Market: 250"], :t, [[150, :a, nil, ["Shares: 150", "Shares: 150"]], [100, :o, nil, ["Liabilities: 100", "Owed: 100"]]]], [["What the assets would cost to replace: 125", "Replacement cost: 125"], :v, [[125, :v]], 250, ["Gap above cost: 125", "Gap: 125"]])
  end

  DRAWINGS["models/reverse-discounted-cash-flow"] = lambda do |d|
    d.rows(1000, [["Without growth: 937, which is 63 short of the price", "No growth: 937"], :a, [[937, :b]], 1000], [["With growth of 1.5%: 1,000, the price", "Growth 1.5%: 1,000"], :a, [[1000, :a]]], [["Ten shares at the price of 100 each", "Ten shares at 100"], :o, [[100, :o, nil, nil, 10]]], :high => d.s(46, 42))
  end

  DRAWINGS["models/altman-z-score"] = lambda do |d|
    d.altman_clear([0.36, 0.56, 0.66, 0.54, 1.2], "3.32", 1.81, 2.99, book: false, top: 4.0)
  end

  DRAWINGS["models/altman-z-score-private-firms"] = lambda do |d|
    d.altman_clear([0.215, 0.339, 0.621, 0.378, 1.198], "2.75", 1.23, 2.90, top: 4.0)
  end

  DRAWINGS["models/altman-z-score-non-manufacturers"] = lambda do |d|
    d.altman_clear([1.968, 1.304, 1.344, 0.9451], "5.56", 1.10, 2.60, top: 6.0)
  end

  DRAWINGS["models/altman-emerging-market-score"] = lambda do |d|
    d.altman_clear([1.968, 1.304, 1.344, 0.9451], "8.81", 4.35, 5.85, start: 3.25, top: 10.0)
  end

  DRAWINGS["models/gordon-growth-model-ggm"] = lambda do |d|
    d.given(d.payout_clear(["Dividend: 4 a share", "Paid: 4"], [4, :a, nil, "4"]), ["Value: 4 x 1.04, divided by the 6% left, is 69", :m])
  end

  DRAWINGS["models/total-payout-model"] = lambda do |d|
    d.given(d.payout_clear(["Dividends and buybacks: 6 a share", "Paid: 6"], [4, :a, nil, "4"], [2, :b, nil, "2"]), ["Dividends: 4", :a, :bar], ["Buybacks: 2", :b, :bar], ["Value: 6 x 1.04, divided by the 6% left, is 104", :m])
  end

  DRAWINGS["models/merton-distance-to-default"] = lambda do |d|
    d.default_clear(0.05, 0.25, ["Gap of 20: 0.97 volatilities", "Gap 20: 0.97"], [["Assets: 100", "Assets: 100"], :a], [["Debt: 80", "Debt: 80"], :o], [["Interest rate: 0.05", "Interest: 0.05"], :v], [["Volatility: 0.25", "Volatility: 0.25"], :g], [["Years: 1", "Years: 1"], :y])
  end

  DRAWINGS["models/naive-distance-to-default"] = lambda do |d|
    d.default_clear(0.05, 0.25, ["Gap of 20 to the debt", "Gap 20"], [["Shares: 20", "Shares: 20"], :a], [["Debt: 80", "Debt: 80"], :o], [["Assets, the sum of the two: 100", "Assets: 100"], :m])
  end

  DRAWINGS["models/iterative-distance-to-default"] = lambda do |d|
    d.default_clear(0.08, 0.25, ["Gap of 20: 1.09 volatilities", "Gap 20: 1.09"], [["Assets: 100", "Assets: 100"], :a], [["Debt: 80", "Debt: 80"], :o], [["Growth of the assets: 0.08", "Growth: 0.08"], :v], [["Volatility: 0.25", "Volatility: 0.25"], :g], [["Years: 1", "Years: 1"], :y])
  end

  DRAWINGS["models/unlevered-beta"] = lambda do |d|
    d.unlever_clear(1.5, 0.15, 0.5, [["Levered beta, 1.5", "Levered beta"], :a, :bar], [["Debt risk after tax, 0.15", "Debt risk"], :v, :bar], [["Debt to equity, 0.5", "Debt"], :o, :bar], [["Tax rate: 50%, which halves the debt", "Tax rate: 50%"], :g])
  end

  DRAWINGS["models/harris-pringle-unlevered-beta"] = lambda do |d|
    d.unlever_clear(1.5, 0.3, 1, [["Levered beta, 1.5", "Levered beta"], :a, :bar], [["Debt beta, 0.3", "Debt beta"], :v, :bar], [["Debt to equity, 1", "Debt"], :o, :bar])
  end

  DRAWINGS["models/miles-ezzell-unlevered-beta"] = lambda do |d|
    d.unlever_clear(1.5, 0.296, 0.988, [["Levered beta, 1.5", "Levered beta"], :a, :bar], [["Debt beta times the tax factor, 0.296", "Debt risk"], :v, :bar], [["Debt to equity, 1, times 0.988", "Debt"], :o, :bar], [["Tax factor: 0.988", "Tax factor: 0.988"], :g])
  end

  DRAWINGS["models/dupont-analysis"] = lambda do |d|
    d.dupont_clear([["Equity multiplier: assets / equity = 2", "Multiplier: 2"], :y, :bar], [["Asset turnover: revenue / assets = 1.25", "Turnover: 1.25"], :g, :bar], [["Net profit margin: 18 / 100 = 18%", "Margin: 18%"], :v, :bar], [18, :v, ["Net income", "Net income"]])
  end

  DRAWINGS["models/factor-analysis"] = lambda do |d|
    d.rank_clear
  end

  DRAWINGS["models/five-variable-beneish-m-score"] = lambda do |d|
    d.terms(["What each index adds to the score", "What each index adds"], [-6.065, :n, ["Constant", "Constant"]], [0.823, :a, ["Receivables index", "Receivables"]], [0.906, :o, ["Gross margin index", "Margin"]], [0.593, :v, ["Asset quality index", "Assets"]], [0.717, :g, ["Sales growth index", "Sales"]], [0.107, :y, ["Depreciation index", "Depreciation"]], [-2.92, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/ohlson-o-score"] = lambda do |d|
    d.terms(["What each term adds to the score", "What each term adds"], [-1.32, :n, ["Constant", "Constant"]], [-2.81, :a, ["Size", "Size"]], [3.02, :o, ["Liabilities to assets", "Liabilities"]], [-0.29, :v, ["Working capital", "Working capital"]], [0.08, :g, ["Current ratio, inverted", "Current ratio"]], [0, :y, ["Negative equity: no", "Equity below 0"]], [-0.12, :e, ["Return on assets", "Return"]], [-0.37, :m, ["Cash flow to liabilities", "Cash flow"]], [0, :a, ["Two years of losses: no", "Losses: no"]], [-0.05, :o, ["Change in income", "Income"]], [-1.86, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/zmijewski-score"] = lambda do |d|
    d.given(d.terms(["What each ratio adds to the score", "What each ratio adds"], [-4.34, :n, ["Constant", "Constant"]], [-0.23, :a, ["Return on assets", "Return"]], [3.41, :o, ["Liabilities to assets", "Liabilities"]], [-0.01, :v, ["Current ratio", "Current ratio"]], [-1.16, :m, ["Score", "Score"]]), ["Chance of bankruptcy at -1.16: about 12%", :m])
  end

  DRAWINGS["models/fulmer-h-score"] = lambda do |d|
    d.terms(["What each ratio adds to the score", "What each ratio adds"], [1.11, :a, ["V1: Retained earnings to assets", "Retained earnings"]], [0.32, :o, ["V2: Sales to assets", "Sales"]], [0.01, :v, ["V3: EBT to equity", "EBT to equity"]], [0.25, :g, ["V4: Cash flow to liabilities", "Cash flow"]], [-0.04, :y, ["V5: Debt to assets", "Debt"]], [0.82, :e, ["V6: Current liabilities to assets", "Current liab."]], [2.88, :a, ["V7: Size, log of assets", "Size (log)"]], [0.11, :o, ["V8: Working capital to liabilities", "Working capital"]], [0.89, :v, ["V9: Interest cover, log", "Interest cover"]], [-6.075, :n, ["Constant", "Constant"]], [0.27, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/kaplan-zingales-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.1, :a, ["Cash flow", "Cash flow"]], [0.42, :o, ["Tobin's Q", "Tobin's Q"]], [0.94, :v, ["Debt", "Debt"]], [-0.39, :g, ["Dividends", "Dividends"]], [-0.13, :y, ["Cash", "Cash"]], [0.74, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/whited-wu-index"] = lambda do |d|
    d.terms(["What each term adds to the index", "What each term adds"], [-0.009, :a, ["Cash flow", "Cash flow"]], [-0.062, :o, ["Pays a dividend", "Dividend"]], [0.006, :v, ["Long-term debt", "Debt"]], [-0.304, :g, ["Size", "Size"]], [0.01, :y, ["Industry sales growth", "Industry"]], [-0.004, :e, ["Sales growth", "Sales"]], [-0.36, :m, ["Index", "Index"]])
  end

  DRAWINGS["models/accounting-conservatism"] = lambda do |d|
    d.given(d.signed(nil, [-2, -1, 1, -2, 20], [:a, :a, :a, :m, :o], labels: [["Accruals, 2 years ago", "2 years ago"], ["Accruals, last year", "Last year"], ["Accruals, this year", "This year"], ["Sum: -2, negated to 2", "Sum"], ["Average total assets: 20", "Assets"]], size: d.s(18, 15)), ["Sum: -2 / 20 = -10%, so profits are held back 10%", :m])
  end

  DRAWINGS["models/implied-cost-of-capital"] = lambda do |d|
    d.rows(25, [["Share price: 25", "Share price"], :v, [[25, :v]]], [["Earnings next year: 5", "Earnings: 5"], :o, [[5, :o]]], [["Earnings the year after: 6", "Earnings: 6"], :a, [[6, :a]], nil, ["Rise of 1, or 4% of the price", "Rise: 1 = 4%"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/claus-thomas-model"] = lambda do |d|
    d.given(d.rows(54.6, [["Price at a required return of 10%: 54.6", "Price at a return of 10%: 54.6"], :v, [[20, :a, nil, ["Book value: 20", "Book: 20"]], [9, :o, nil, ["Five years: 9", "9"]], [25.6, :g, nil, ["Later, growing 3%: 25.6", "Later: 25.6"]]]], [["Abnormal earnings of those five years: 12, before discounting", "Abnormal earnings: 12"], :o, [[12, :o]], nil, ["From 2 in the first year to 2.8 in the fifth", "Rising from 2 to 2.8 a year"]]), ["Growth after year five: 3%", :g])
  end

  DRAWINGS["models/ohlson-juettner-nauroth-model"] = lambda do |d|
    d.given(d.signed(nil, [5.0, 5.5, 5.95, 6.3, 6.55, 6.7, 6.79], [:o, :g, :n, :n, :n, :n, :n], labels: [d.s("Year 1", "1"), "2", "3", "4", "5", "6", "7"], xname: ["Year", "Year"]), [["Share price: 100", "Share price: 100"], :v], [["Growth in year 2: 10%", "Year 2: 10%"], :g], [["Growth in the end: 1%", "In the end: 1%"], :y], [["Base return from dividend and growth: 2%", "Base return: 2%"], :a], ["Return that fits the price: 9%", :m])
  end

  DRAWINGS["models/average-implied-cost-of-capital"] = lambda do |d|
    d.signed(nil, [6, 7, 8, 6, 5], [:a, :o, :v, :g, :y], labels: [["Easton", "Easton"], ["GLS", "GLS"], ["Claus-Thomas", "CT"], ["Ohlson-Juettner", "OJN"], ["Gordon", "Gordon"]], unit: "%", levels: [[6.4, :t, ["Average: 6.4%", "Average: 6.4%"], :end]], size: d.s(18, 15))
  end

  DRAWINGS["models/equity-duration"] = lambda do |d|
    d.given(d.rows(100, [["Share price: 100", "Share price"], :o, [[100, :o]]], [["Five payments of 20 a year", "Five of 20"], :a, [[20, :a, nil, nil, 5]]], [["Worth today at 10%: 75.8, plus 24.2 after year five", "Worth today: 75.8"], :a, [[18.2, :a], [16.5, :a], [15, :a], [13.7, :a], [12.4, :a], [24.2, :n, nil, ["After year five: 24.2", "24.2"]]]], :high => d.s(46, 42)), ["Value left after year five: 24.2", :n, :bar], ["Average wait for all the value: 6.0 years", :m], ["Each payment times its year, added up: 213", :a], ["Return asked: 10%", :v])
  end

  DRAWINGS["models/analyst-forecast-dispersion"] = lambda do |d|
    d.rows(1.1, [["Highest estimate: 1.10", "Highest: 1.10"], :o, [[1.1, :o, nil, "1.10"]]], [["Average estimate: 1.00", "Average: 1.00"], :v, [[1.0, :v, nil, "1.00"]]], [["Lowest estimate: 0.90", "Lowest: 0.90"], :a, [[0.9, :a, nil, "0.90"]], 1.1, ["Spread: 0.20", "0.20"]], :high => d.s(46, 42))
  end

  DRAWINGS["models/graham-intrinsic-value"] = lambda do |d|
    d.given(d.rows(18.5, [["Multiple of 18.5: 8.5 for no growth, plus 10 for growth of 5%", "Multiple: 18.5"], :t, [[8.5, :n, nil, ["8.5", "8.5"]], [10, :o, nil, ["10", "10"]]]], [["Bond yield: Graham's 4.4%, the rate used", "Bond yield: 4.4%"], :v, [[4.4, :v, nil, "4.4%"]]]), ["Earnings a share: 4", :a], ["Growth: 5%", :o], ["4 x 18.5 = 74", :m])
  end

  DRAWINGS["models/shumway-hazard-model"] = lambda do |d|
    d.signed(nil, [0.03, 0.09, 0.25, 0.67, 1.8, 4.74], [:n, :n, :n, :n, :a, :n], labels: [["Score -8", "-8"], ["-7", "-7"], ["-6", "-6"], ["-5", "-5"], ["-4: this company", "-4"], ["-3", "-3"]], unit: "%", xname: ["Score", "Score"], size: d.s(18, 15))
  end

  DRAWINGS["models/sales-efficiency"] = lambda do |d|
    u, h = d.w / 100.0, d.s(58, 52)
    d.t(0, 14, ["Spent on selling and marketing last period: 100", "Spent last period: 100"], "o-t")
    d.bar(0, 24, d.w, h, "u-o", "100", :size => d.s(18, 15))
    y = 24 + h + 34
    d.t(0, y - 10, ["New revenue this period: 90", "New revenue: 90"], "a-t")
    d.bar(0, y, 90 * u, h, "u-a", "90", :size => d.s(18, 15))
    d.rect(90 * u + 2, y, 10 * u - 2, h, "g", 3)
    d.t(0, y + h + 24, ["Grey: the 10 of spending that brought no new revenue", "Grey: 10 not matched"], "m", :start, :bold => false)
    y + h + 36
  end

  DRAWINGS["models/accrual-quality"] = lambda do |d|
    d.given(d.signed(nil, [1.0, -2.0, 0.5, 1.5, -1.0], :a, labels: [d.s("Year 1", "1"), "2", "3", "4", "5"], unit: "%", size: d.s(18, 15)), ["Standard deviation of the five: 1.5%", :m])
  end

  DRAWINGS["models/earnings-attributes"] = lambda do |d|
    d.given(d.plot(["Earnings per share, for those of the year before", "Earnings, for the year before"], [0.4, 5.8], [0.6, 5.4], [[:dots, [[1.024,1.38],[1.112,1.245],[1.274,1.825],[2.205,2.152],[2.836,3.115],[3.037,2.842],[3.533,3.367],[4.008,3.371],[4.266,4.428],[4.489,4.07],[4.614,4.106],[4.655,4.402],[4.845,4.18],[4.857,4.554],[5.13,4.346]], :n], [:line, [[0.5, 0.9], [5.6, 4.98]], :o], [:gap, 4, 3.7, 4, :g, nil], [:dot, 4, 4, :m, ["This year: 4.00", "4.00"], :upleft]], ticks: [[1, ["1", "1"]], [4, ["Last year: 4", "4"]], [5.4, ["5.4", "5.4"]]], xname: ["Last year's earnings per share", "Last year"]), [["Constant: 0.50", "Constant: 0.50"], :a], [["Persistence: 0.80", "Persistence: 0.80"], :o], [["Last year: 4", "Last year: 4"], :v], [["Not explained: 0.30", "The rest: 0.30"], :g])
  end

  DRAWINGS["models/leuz-earnings-management-measures"] = lambda do |d|
    d.given(d.signed(nil, [9.0, 4.0, 10.0, 10.0, 11.0, 16.0], [:a, :o, :a, :o, :a, :o], labels: [d.s("Year 1", "1"), "", d.s("Year 2", "2"), "", d.s("Year 3", "3"), ""]), [["Operating income, in each year", "Income"], :a], [["Cash flow, in each year", "Cash"], :o], [["Both divided by assets of 100", "Assets: 100"], :v], ["Spread of profit 1, of cash 6: 1 / 6 = 0.17", :m])
  end

  DRAWINGS["models/lintner-dividend-model"] = lambda do |d|
    d.given(d.signed(nil, [10.0, 12.0, 13.0, 13.5, 13.75, 13.88], %i[v n n n n n], labels: [d.s("Before", "Before"), d.s("Year 1", "1"), "2", "3", "4", "5"], levels: [[14, :m, ["Target: 14", "Target 14"], :end]], xname: ["Year", "Year"]), [["Profit: 28", "Profit: 28"], :g], [["b: 0.25", "b: 0.25"], :a], [["c: 0.5", "c: 0.5"], :o], [["Constant: 0", "Constant: 0"], :y], [["Error: 0", "Error: 0"], :e])
  end

  DRAWINGS["models/relative-valuation"] = lambda do |d|
    u, h = d.w / 25.0, d.s(58, 52)
    d.t(0, 14, ["Predicted P/E from growth, payout and risk: 20", "Predicted: 20"], "a-t")
    d.strip(24, h, [[5, "u-a", "5"]] * 4, :wide => 20 * u, :size => d.s(16, 13))
    y = 24 + h + 34
    d.t(0, y - 10, ["Actual P/E: 25", "Actual: 25"], "o-t")
    d.strip(y, h, [[5, "f-o f-more", "5"]] * 4 + [[5, "u-o", "5"]], :size => d.s(16, 13))
    d.line(20 * u, 18, 20 * u, y + h + 8, "s-t dash")
    d.t(20 * u - 10, y + h + 24, ["Predicted: 20", "20"], "a-t", :end)
    d.t(d.w, y + h + 24, "25", "o-t", :end)
    y + h + 32
  end

  DRAWINGS["models/creditgrades-model"] = lambda do |d|
    d.given(d.plot(["Chance that the company still pays, by year (%)", "Chance that it still pays (%)"], [-0.15, 5.3], [84.5, 102.5], [[:line, [[0, 100], [1, 99.8], [2, 98.6], [3, 96.2], [4, 93], [5, 89.3]], :m], [:dot, 0, 100, :v, ["Today: 100%", "100%"], :downright], [:dot, 5, 89.3, :y, ["After 5 years: 89.3%", "89.3%"], :downleft]], ticks: [[0, ["Today", "Today"]], [2, ["2 years", "2"]], [5, ["5 years", "5"]]], xname: ["Years", "Years"]), [["Interest rate: 4%", "Interest: 4%"], :a], [["Paid back after a default: 50%", "Paid back: 50%"], :o], [["Years: 5", "Years: 5"], :e], [["H, the value of defaults so far: 0.093", "H: 0.093"], :g])
  end

  DRAWINGS["models/magic-formula"] = lambda do |d|
    d.given(d.pillars([["Company A: 3", "A: 3"], :m, [[1, :a, nil, ["Yield 1", "1"]], [2, :o, nil, ["Return 2", "2"]]]], [["Company B: 4", "B: 4"], :m, [[3, :a, nil, ["Yield 3", "3"]], [1, :o, nil, ["Return 1", "1"]]]], [["Company C: 5", "C: 5"], :m, [[2, :a, nil, ["Yield 2", "2"]], [3, :o, nil, ["Return 3", "3"]]]]), [["Rank on earnings yield", "Yield"], :a, :bar], [["Rank on return on capital", "Return on capital"], :o, :bar])
  end

  DRAWINGS["models/mohanram-g-score"] = lambda do |d|
    names = [["Return on|assets", "Return"], ["Cash return|on assets", "Cash|return"], ["Cash above|profit", "Cash|flow"], ["Steady|profit", "Steady|profit"], ["Steady|sales", "Steady|sales"], ["Research", "Research"], ["Investment", "Investment"], ["Advertising", "Advertising"]]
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
    d.t(0, b + 20, ["1 means met, 0 not met. Six of eight is a high score", "1: met, 0: not met"], "t")
    b + 28
  end

  DRAWINGS["models/value-score"] = lambda do |d|
    d.given(d.flow([100, :o, ["Market value", "Market"]], [30, :v, ["Debt", "Debt"]], [10, :g, ["Minority interests", "Minority"]], [5, :y, ["Preferred stock", "Preferred"]], [-25, :e, ["Cash", "Cash"]], [nil, :m, ["Enterprise value", "Enterprise"]]), [["EBITDA of 12 is divided by the enterprise value of 120", "EBITDA: 12"], :a, :bar])
  end

  DRAWINGS["models/calculated-billings"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Revenue"]], [60, :o, ["Deferred revenue at year end", "Deferred, end"]], [-50, :v, ["Deferred revenue at start", "Deferred, start"]], [nil, :m, ["Calculated billings", "Billings"]])
  end

  DRAWINGS["models/justified-multiples"] = lambda do |d|
    d.given(d.rows(13, [["The price: 13 times earnings of 1", "Price: 13 times"], :m, [[1, :m, nil, "1", 13]]], [["Earnings of 1: half paid out", "Earnings: 1"], :a, [[0.5, :a, nil, "0.5"]], 1, ["Kept: 0.5", "Kept"]], :high => d.s(34, 32)), [["Required return: 8%, the rate investors ask", "Required return: 8%"], :v, :bar], [["Earnings growth: 4% a year", "Growth: 4%"], :o, :bar])
  end

  DRAWINGS["models/taffler-z-score"] = lambda do |d|
    d.flow([3.2, :n, ["Constant", "Constant"]], [1.22, :a, ["Profit", "Profit"]], [1.25, :o, ["Current assets", "Current assets"]], [-2.67, :v, ["Current liabilities", "Liabilities"]], [2.9, :g, ["Days without credit", "Days"]], [nil, :m, ["Score", "Score"]])
  end

  DRAWINGS["models/campbell-hilscher-szilagyi-score"] = lambda do |d|
    d.plot(["Chance of failure within a month, for each score (%)", "Chance of failure, by score (%)"], [-10.0, -2.0], [-0.8, 13.0], [[:line, [[-10,0.005],[-9.9,0.005],[-9.8,0.006],[-9.7,0.006],[-9.6,0.007],[-9.5,0.007],[-9.4,0.008],[-9.3,0.009],[-9.2,0.01],[-9.1,0.011],[-9,0.012],[-8.9,0.014],[-8.8,0.015],[-8.7,0.017],[-8.6,0.018],[-8.5,0.02],[-8.4,0.022],[-8.3,0.025],[-8.2,0.027],[-8.1,0.03],[-8,0.034],[-7.9,0.037],[-7.8,0.041],[-7.7,0.045],[-7.6,0.05],[-7.5,0.055],[-7.4,0.061],[-7.3,0.068],[-7.2,0.075],[-7.1,0.082],[-7,0.091],[-6.9,0.101],[-6.8,0.111],[-6.7,0.123],[-6.6,0.136],[-6.5,0.15],[-6.4,0.166],[-6.3,0.183],[-6.2,0.203],[-6.1,0.224],[-6,0.247],[-5.9,0.273],[-5.8,0.302],[-5.7,0.333],[-5.6,0.368],[-5.5,0.407],[-5.4,0.45],[-5.3,0.497],[-5.2,0.549],[-5.1,0.606],[-5,0.669],[-4.9,0.739],[-4.8,0.816],[-4.7,0.901],[-4.6,0.995],[-4.5,1.099],[-4.4,1.213],[-4.3,1.339],[-4.2,1.477],[-4.1,1.63],[-4,1.799],[-3.9,1.984],[-3.8,2.188],[-3.7,2.413],[-3.6,2.66],[-3.5,2.931],[-3.4,3.23],[-3.3,3.557],[-3.2,3.917],[-3.1,4.311],[-3,4.743],[-2.9,5.215],[-2.8,5.732],[-2.7,6.297],[-2.6,6.914],[-2.5,7.586],[-2.4,8.317],[-2.3,9.112],[-2.2,9.975],[-2.1,10.91],[-2,11.92]], :m], [:dot, -7, 0.0911051, :a, ["Score of -7: 0.09%", "-7: 0.09%"], :up], [:dot, -4, 1.8, :o, ["Score of -4: 1.8%", "-4: 1.8%"], :upleft]], ticks: [[-10, ["-10", "-10"]], [-7, ["-7", "-7"]], [-4, ["-4", "-4"]], [-2.3, ["-2", "-2"]]], xname: ["Score", "Score"])
  end

  DRAWINGS["models/accruals-ratio"] = lambda do |d|
    d.flow([100, :a, ["Net income", "Net income"]], [-80, :o, ["Operations", "Cash from operations"]], [30, :v, ["Investing", "Investing, added back"]], [nil, :m, ["Accruals", "Accruals"]], [500, :g, ["Assets", "Average total assets"], :new])
  end

  DRAWINGS["models/frankel-lee-value"] = lambda do |d|
    hi = d.s(196, 178)
    d.flow([60, :b, "Book value"], [8, :b, "Year 1"], [10, :b, "Year 2"], [42, :b, "Later"], [nil, :a, "Value"], high: hi)
    yy = hi + 22 - 100 * hi / 120.0
    d.line(0, yy, d.w, yy, "s-o dash")
    d.t(0, yy - 6, ["Price: 100", "Price: 100"], "o-t")
    hi + 52
  end

  DRAWINGS["models/organization-capital"] = lambda do |d|
    d.flow([50, :a, ["Stock last year", "Last year"]], [-7.5, :g, ["Wears out", "Wears out: 15%"]], [11, :o, ["Spending", "Spending"]], [-1, :v, ["Prices", "Price rise"]], [nil, :m, ["Stock this year", "This year"]])
  end

  DRAWINGS["models/enterprise-value-breakdown"] = lambda do |d|
    d.flow([100, :a, ["Market capitalization", "Market cap"]], [60, :o, ["Total debt", "Debt"]], [20, :v, ["Preferred", "Preferred equity"]], [15, :g, ["Minority", "Minority interest"]], [-25, :y, ["Cash", "Cash"]], [-10, :e, ["Short-term", "Short-term investments"]], [nil, :m, ["Enterprise value", "Enterprise value"]])
  end

  DRAWINGS["models/extended-dupont-analysis"] = lambda do |d|
    d.dupont_clear([["Equity multiplier: 2", "Multiplier: 2"], :y, :bar], [["Asset turnover: 1.25", "Turnover: 1.25"], :g, :bar], [["Operating margin: 30%", "Margin: 30%"], :v, :bar], [["Interest burden: 80% kept after interest", "Interest: 80%"], :a, :bar], [["Tax burden: 75% kept after tax", "Tax: 75%"], :o, :bar], [30, :v, ["Operating income", "Income"]], [24, :a, ["After interest", "After"]], [18, :o, ["Net income", "Net"]])
  end

  DRAWINGS["models/size-age-index"] = lambda do |d|
    d.signed(nil, [-3.39, 0.91, -0.4, -2.88], [:a, :o, :v, :m], labels: [["Size", "Size"], ["Size squared", "Size²"], ["Age", "Age"], ["Index", "Index"]], size: d.s(18, 15))
  end

  DRAWINGS["models/economic-value-added-momentum"] = lambda do |d|
    d.signed(nil, [10, 13, 100], [:a, :o, :g], labels: [["Value added last year", "Last year"], ["Value added this year", "This year"], ["Revenue last year", "Revenue"]], size: d.s(18, 15))
  end

  DRAWINGS["models/two-stage-dividend-discount-model"] = lambda do |d|
    paid = [2.2, 2.42, 2.66]
    now = [2.0, 2.0, 2.0]
    items = paid.each_with_index.flat_map { |v, i| [[:bar, i + 1, v, 0, :a, 0.26], [:text, i + 1, v + 1.6, ["2 today", "2"], :a, :mid]] }
    items += [[:bar, 4, 46.1, 34.6, :o, 0.3], [:bar, 4, 34.6, 0, :v, 0.3], [:text, 3.6, 44.5, ["Terminal value: 46.1", "Terminal: 46.1"], :o, :end], [:text, 3.6, 33, ["Worth today: 34.6", "Today: 34.6"], :v, :end], [:text, 2, 9.5, ["Three dividends: 6 together", "Dividends: 6"], :a, :mid]]
    d.given(d.plot(["Payments of the share", "Payments of the share"], [0.4, 4.6], [0, 50], items, :ticks => [[1, "Year 1"], [2, "2"], [3, "3"], [4, ["After year 3", "After"]]]), [["Discounted at 10% a year", "Discounted at 10%"], :v])
  end

  DRAWINGS["models/monte-carlo-intrinsic-valuation"] = lambda do |d|
    counts = [0, 1, 5, 10, 20, 34, 45, 62, 75, 85, 77, 88, 72, 76, 66, 50, 51, 42, 33, 26, 19, 14, 13, 9, 7, 5, 4, 3, 2, 2, 1, 1, 1, 1]
    bars = counts.each_with_index.map { |n, i| [:bar, 325 + i * 50, n, 0, :b, 21] }
    items = bars + [[:line, [[900, 0], [900, 96]], :a, true], [:text, 900, 101, ["Middle run: 900", "Middle: 900"], :a, :mid], [:text, 310, 84, ["575 or less", "575 or less"], :m, :start], [:text, 1480, 40, ["1,410 or more", "1,410 or more"], :m, :start], [:text, 310, 74, ["in 5% of runs", "in 5%"], :m, :start], [:text, 1480, 30, ["in 5% of runs", "in 5%"], :m, :start]]
    d.given(d.plot(["Runs", "Runs"], [280, 2020], [0, 112], items, :ticks => [[500, "500"], [1000, "1,000"], [1500, "1,500"], [2000, "2,000"]], :xname => ["Enterprise value", "Enterprise value"]), [["1,000 runs", "1,000 runs"], :m], [["Net cash: 50", "Net cash: 50"], :o], [["Shares: 10", "Shares: 10"], :v])
  end

  DRAWINGS["models/black-cox-model"] = lambda do |d|
    d.given(d.plot(["Value of the assets over two years, on two possible paths", "Value of the assets, two paths"], [-0.03, 2.05], [60.0, 133.0], [[:line, [[0,100],[0.1,103],[0.2,101],[0.3,106],[0.4,109],[0.5,105],[0.6,108],[0.7,112],[0.8,110],[0.9,107],[1,111],[1.1,115],[1.2,118],[1.3,114],[1.4,117],[1.5,121],[1.6,119],[1.7,124],[1.8,122],[1.9,126],[2,128]], :n], [:line, [[0,100],[0.1,97],[0.2,99],[0.3,94],[0.4,90],[0.5,92],[0.6,86],[0.7,82],[0.8,84],[0.9,79],[1,74],[1.1,76],[1.2,70],[1.3,72],[1.4,75],[1.5,79],[1.6,77],[1.7,82],[1.8,85],[1.9,83],[2,88]], :m], [:level, 70, :y, ["Limit: 70", "70"], :start], [:dot, 1.2, 70, :e, ["Default", "Default"], :downright], [:dot, 0, 100, :e], [:text, 1.0, 128, ["Upper path: stays above the limit", "Upper path"], :n, :end], [:text, 1.0, 64, ["Lower path: touches 70, then recovers", "Lower path"], :m, :end]], ticks: [[0, ["Today", "Today"]], [1, ["1 year", "1"]], [1.95, ["2 years", "2"]]], xname: ["Years", "Years"]), [["Drift: 0.03", "Drift: 0.03"], :o], [["Years: 2", "Years: 2"], :v], [["Volatility: 0.2", "Volatility: 0.2"], :g], [["Assets: 100", "Assets: 100"], :e], [["Limit: 70", "Limit: 70"], :y], [["Distance from 100 to 70, in logs: 0.357", "Distance in logs: 0.357"], :a], ["Chance of touching 70 in two years: 16%", :m])
  end

  DRAWINGS["models/capitalized-r-and-d"] = lambda do |d|
    d.rows(600, [["Capital, with the research as an asset: 600", "Capital: 600"], :v, [[600, :v]]], [["Adjusted income: 120, of which 30 is tax", "Income: 120"], :a, [[90, :a, nil, ["90 after tax", "90"]], [30, :o, nil, ["Tax, 25%: 30", "Tax: 30"]]], nil, ["90 is 15% of 600", "90 is 15% of 600"]])
  end

  DRAWINGS["models/cash-flow-return-on-investment-cfroi"] = lambda do |d|
    d.given(d.rows(134, [["Cash flow of 30 a year for four years, and 14 at the end", "Cash flow: 4 x 30, 14 at end"], :a, [[30, :a, nil, nil, 4], [14, :v]]], [["Present value at 12% of those cash flows: 100", "Present value: 100"], :o, [[26.8, :o], [23.9, :o], [21.4, :o], [19.1, :o], [8.9, :w]], 134, ["Discounting takes off 34", "Less 34"]]), ["The 14 at the end, worth 8.9 today", :v, :bar])
  end

  DRAWINGS["models/beneish-m-score"] = lambda do |d|
    d.given(d.terms(["What each index adds to the score", "What each index adds"], [-4.84, :n, ["Constant", "Constant"]], [0.92, :a, ["Receivables index", "Receivables"]], [0.528, :o, ["Gross margin index", "Margin"]], [0.404, :v, ["Asset quality index", "Assets"]], [0.892, :g, ["Sales growth index", "Sales"]], [0.115, :y, ["Depreciation index", "Depreciation"]], [-0.172, :e, ["Overhead index", "Overhead"]], [0.094, :m, ["Total accruals to assets", "Accruals"]], [-0.327, :a, ["Leverage index", "Leverage"]], [-2.39, :m, ["Score", "Score"]]), [["Cut-off: -1.78, where manipulation becomes likely", "Cut-off: -1.78"], :m])
  end
end
