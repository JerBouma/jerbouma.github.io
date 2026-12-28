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
end
