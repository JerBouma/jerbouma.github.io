# frozen_string_literal: true

# Pages about variants of one metric share a drawing: the same layout, order and colours
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["ratios/net-external-financing"] = lambda do |d|
    d.raised([20, :a, "Shares issued", "Issued"], [-50, :a, "Bought back", "Bought"], [-30, :a, "Dividends", "Divid."], [40, :o, "Borrowed", "Loans"], [-30, :o, "Repaid", "Repaid"], :net => [[["From shareholders: -60", "Shares: -60"], :a], [["From lenders: 10", "Loans: 10"], :o]])
  end

  DRAWINGS["ratios/net-equity-financing"] = lambda do |d|
    d.raised([20, :a, "Shares issued", "Issued"], [-50, :a, "Bought back", "Bought"], [-30, :a, "Dividends", "Divid."], [40, :n, "Borrowed", "Loans"], [-30, :n, "Repaid", "Repaid"], :net => [[["From shareholders: -60", "Shares: -60"], :a]])
  end

  DRAWINGS["ratios/net-debt-financing"] = lambda do |d|
    d.raised([20, :n, "Shares issued", "Issued"], [-50, :n, "Bought back", "Bought"], [-30, :n, "Dividends", "Divid."], [40, :o, "Borrowed", "Loans"], [-30, :o, "Repaid", "Repaid"], :net => [[["From lenders: 10", "Loans: 10"], :o]])
  end

  DRAWINGS["ratios/dividend-payout-ratio"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [40, :o, ["Dividends", "Dividends"]], [60, :n, ["Kept in the company", "Kept"]], :tone => :a)
  end

  DRAWINGS["ratios/total-payout-ratio"] = lambda do |d|
    d.share(["Net income: 100", "Net income: 100"], [40, :o, ["Dividends", "Dividends"]], [30, :v, ["Share buybacks", "Buybacks"]], [30, :n, ["Kept in the company", "Kept"]], :tone => :a)
  end

  DRAWINGS["ratios/ball-operating-profitability"] = lambda do |d|
    d.flow([100, :a, ["Revenue", "Sales"]], [-40, :o, ["Goods", "Goods"]], [-25, :v, ["Overhead", "Staff"]], [nil, :m, ["Profit", "Profit"]], [100, :e, ["Total assets", "Assets"], :new])
  end

  DRAWINGS["ratios/asset-turnover-ratio"] = lambda do |d|
    d.rows(300, ["Assets: 200", :a, [[200, :a, nil, "200"]]], ["Sales in the year: 300", :o, [[200, :o, nil, ["Once the assets", "1 time"]], [100, :o, nil, ["Half of them", "0.5 times"]]]])
  end

  DRAWINGS["ratios/accounts-payables-turnover-ratio"] = lambda do |d|
    d.rows(300, ["Owed to suppliers: 60", :a, [[60, :a, nil, "60"]]], ["Bought in the year: 300", :o, [[60, :o, nil, "60", 5]]])
  end

  DRAWINGS["ratios/asset-coverage-ratio"] = lambda do |d|
    d.flow([350, :a, ["Total assets", "Assets"]], [-30, :v, ["Goodwill", "Goodw."]], [-20, :g, ["Intangibles", "Other"]], [-140, :y, ["Due within a year", "Due"]], [40, :e, ["Short-term debt", "Short"]], [nil, :m, ["Left for debt", "Left"]], [100, :o, ["Total debt", "Debt"], :new])
  end

  DRAWINGS["ratios/capex-per-share"] = lambda do |d|
    d.rows(20, ["Capital expenditure: 20", :a, [[20, :a, nil, "20"]]], ["10 shares, 2 for each", :o, [[2, :o, nil, "2", 10]]])
  end
end
