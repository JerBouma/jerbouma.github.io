# Plain diagrams for the general pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["analyst-consensus"] = lambda do |d|
    d.given(d.signed(["Number of analysts","Number of analysts"],[4,8,6,2,0],[:g,:a,:y,:o,:e],:labels=>[d.s("Strong buy","Strong|buy"),"Buy","Hold","Sell",d.s("Strong sell","Strong|sell")]), [["Strong buy counts as 1, strong sell as 5","1 is strong buy, 5 is strong sell"],:m], [["Number of analysts: 20","20 analysts"],:m])
  end

  DRAWINGS["balance-sheet-statements"] = lambda do |d|
    d.rows(200,[["Total assets: 200","Total assets: 200"],:a,[[50,:o,nil,["Inventory: 50","Inventory: 50"]],[150,:b,nil,["Other assets: 150","Other: 150"]]]],[["Paid for by","Paid for by"],:m,[[120,:m,nil,["Debts: 120","Debts: 120"]],[80,:n,nil,["Equity: 80","Equity: 80"]]]])
  end

  DRAWINGS["cash-flow-statements"] = lambda do |d|
    d.given(d.signed(["Revenue, and the cash flows of the year","Revenue and cash flows"],[100,30,-12,-10],[:a,:o,:n,:n],:labels=>["Revenue",d.s("Operations","Operating"),d.s("Investments","Investing"),d.s("Lenders and shareholders","Financing")]), [["Up: money in, down: money out","Down: money out"],:m])
  end

  DRAWINGS["commitment-of-traders"] = lambda do |d|
    d.rows(200,[["Open interest: 200 contracts","Open interest: 200"],:a,[[200,:a,nil,"200"]]],[["Speculators long: 90 contracts, 50 of them offset by the short ones","Speculators long: 90, 50 offset"],:o,[[50,:n,nil,"50"],[40,:o,nil,["Net long: 40","Net 40"]]]],[["Speculators short: 50","Speculators short: 50"],:m,[[50,:n,nil,"50"]]],:high=>d.s(46,42))
  end

  DRAWINGS["earnings-surprise"] = lambda do |d|
    d.pillars([["Estimate: 2.00","Estimate: 2.00"],:o,[[2.0,:o,nil,"2.00"]]],[["Reported: 2.50","Reported: 2.50"],:a,[[2.0,:b,nil,""],[0.5,:a,nil,"0.50"]]],:note=>["Surprise: 0.50","Surprise"],:note_at=>2.25,:note_tone=>:a)
  end

  DRAWINGS["income-statements"] = lambda do |d|
    d.flow([100,:a,["Revenue","Revenue"]],[-45,:n,["Cost of goods","Goods"]],[-25,:n,["Running costs","Running"]],[-15,:n,["Interest and tax","Int., tax"]],[nil,:o,["Net income","Income"]])
  end

  DRAWINGS["short-interest"] = lambda do |d|
    d.rows(12,[["Sold short: 12 million shares","Sold short: 12 million"],:a,[[12,:a,nil,"12"]]],[["Traded on an average day: 3 million shares","Traded a day: 3 million"],:o,[[3,:o,nil,"3",4]]])
  end

  DRAWINGS["discovery/instrument-categories"] = lambda do |d|
    d.share(["All listings of Dutch companies: 761", "All Dutch listings: 761"], [78, :a, ["Industrial goods", "Industrial"], "78"], [683, :n, ["All other industry groups", "All other groups"], "683"])
  end

  # the profit of a short seller for each price at which the stock is bought back
  DRAWINGS["short-selling"] = lambda do |d|
    d.given(d.plot(["Profit for each price at which the stock is bought back", "Profit for each price"], [0, 200], [-1150, 1150],
                   [[:line, [[0, 980], [200, -1020]], :t], [:line, [[100, -1150], [100, -20]], :o, true], [:text, 97, -760, ["Sold at 100", "Sold at 100"], :o, :end], [:dot, 80, 180, :a, ["Bought back at 80: 180", "At 80: 180"], :upright],
                    [:dot, 150, -520, :n, ["At 150: -520", "150: -520"], :upright]],
                   :ticks => [[0, "0"], [50, "50"], [100, "100"], [150, "150"], [200, "200"]], :xname => ["Price of the stock", "Price of the stock"], :zero => true, :high => d.s(230, 210)),
            ["Number of shares: 10", :g], ["Cost of borrowing: 20", :v])
  end
end
