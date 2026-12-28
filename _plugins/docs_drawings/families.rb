# frozen_string_literal: true

# Drawings for pages about variants of one metric. They keep the same layout, order and colours,
# so a reader who goes from one variant to the next sees only what the variant changes.
module DocsIllustrations
  class Pen
    # the weighted ratios of an Altman score as steps, then the score and its limits
    def altman(parts, score, limits, limits_short, book: true, start: nil)
      names = [["Working capital", "Capital"], ["Retained earnings", "Retained"], ["Operating profit", "EBIT"], book ? ["Book value", "Book"] : ["Market value", "Value"], ["Sales", "Sales"]]
      steps = parts.each_with_index.map { |v, i| [v, %i[a o v g y][i], names[i], nil, format("%.2f", v)] }
      steps.unshift([start, :n, ["Constant", "Start"], nil, format("%.2f", start)]) if start
      given(flow(*steps, [nil, :m, ["Score", "Score"], nil, score]), [[limits, limits_short], :m])
    end

    # the risk of the shares and the debt, above the financing that it is spread over
    def unlever(debt_risk, debt, *notes)
      total, base = [1.5 + debt_risk, 1 + debt].map { |v| num(v.round(2)) }
      from = rows(2, [["Risk of the shares and of the debt: #{total}", "Risk of both: #{total}"], :t, [[1.5, :a, nil, ["Levered beta: 1.5", "Beta: 1.5"]], [debt_risk, :v, nil, [num(debt_risk), num(debt_risk.round(2))]]]],
                  [["Spread over #{base} of financing", "Spread over #{base} of financing"], :t, [[1, :m, nil, ["Equity: 1", "Equity: 1"]], [debt, :o, nil, ["Debt: #{num(debt)}", "Debt: #{num(debt.round(2))}"]]]])
      given(from, [["Debt beta: 0.3", "Debt beta: 0.3"], :v], [["Debt to equity: 1", "Debt/equity: 1"], :o], *notes.map { |n| [n, :g] })
    end

    # from the equity to the net income, each column a factor times the one before
    def dupont(*ends)
      list = [[40, :m, %w[Equity Equity]], [80, :y, ["Assets: 2x", "2x"]], [100, :g, ["Revenue: 1.25x", "1.25x"]], *ends]
      signed(["Each column is the one before it times one factor", "Each column is a factor times the last"], list.map { |q| q[0] }, list.map { |q| q[1] }, :labels => list.map { |q| s(*q[2]) }, :size => s(18, 15))
    end

    # the return that is required, the part that growth gives and the payout that covers the rest
    def payout_value(*paid)
      rows(10, [["Required return: 10%", "Required return: 10%"], :v, [[10, :v, nil, "10%"]]],
           [["Growth: 4%, which leaves 6%", "Growth: 4%, which leaves 6%"], :o, [[4, :o, nil, "4%"]], 10],
           [["Paid out per share", "Paid out per share"], :a, paid], :high => s(46, 42))
    end

    # the value of assets of 100 in a year, with the part below a debt of 80 shaded
    def default_curve(drift, vol, *notes)
      centre = Math.log(100) + drift - vol**2 / 2
      height = ->(v) { Math.exp(-((Math.log(v) - centre) / vol)**2 / 2) / (v * vol * Math.sqrt(2 * Math::PI)) }
      top = height.(Math.exp(centre - vol**2))
      given(plot(["How likely each value of the assets is in a year", "Value of the assets in a year"], [45, 190], [0, top * 1.12],
                 [[:under, height, 45, 80, :o], [:line, height, :m], [:at, 100, :a], [:text, 52, top * 0.5, %w[Default Default], :o, :start]],
                 :ticks => [[80, ["Debt: 80", "80"]], [100, ["Today: 100", "100"]], [170, "170"]]), *notes)
    end

    # money raised from shareholders and lenders, and paid back to them
    def raised(*list, net:)
      from = signed(["Money raised and paid back in a year (million)", "Raised and paid back (million)"], list.map { |q| q[0] }, list.map { |q| q[1] }, :labels => list.map { |q| s(q[2], q[3]) })
      given(from, *net, [["Average assets: 200", "Assets: 200"], :v])
    end
  end
end
