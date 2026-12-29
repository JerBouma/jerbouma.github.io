# Plain diagrams for the portfolio pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["portfolio/gross-leverage"] = lambda do |d|
    d.pillars([["Gross value: 200","Gross: 200"],:a,[[150,:a,nil,["150 long","150"]],[50,:b,nil,["50 short","50"]]]],[["Net value: 100","Net: 100"],:o,[[100,:o,nil,"100"]]])
  end

  DRAWINGS["portfolio/money-weighted-return"] = lambda do |d|
    d.given(d.signed(["Cash flows of the investor","Cash flows"],[-100,10,105],[:o,:a,:a].map{:a},:labels=>[d.s("Today","Today"),d.s("After 365 days","365 days"),d.s("After 730 days","730 days")]), [["Yearly rate: 7.59%","Yearly rate: 7.59%"],:o],[["Days: 0, 365 and 730","Days: 0, 365, 730"],:g])
  end

  DRAWINGS["portfolio/portfolio-overview"] = lambda do |d|
    d.pillars([["Portfolio: 12%","Portfolio: 12%"],:a,[[12,:a,nil,"12%"]]],[["Benchmark: 10%","Benchmark: 10%"],:o,[[10,:o,nil,"10%"],[2,:n,nil,"2%"]]],:note=>["Alpha","Alpha"],:note_at=>11,:note_tone=>:m)
  end

  DRAWINGS["portfolio/portfolio-performance"] = lambda do |d|
    d.rows(110,[["Given back so far: 110","Given back so far: 110"],:t,[[90,:a,nil,["Current value: 90","Value: 90"]],[15,:g,nil,["Received for shares sold: 15","Sold: 15"]],[5,:v,nil,["Dividends: 5","Dividends: 5"]]]],[["Invested: 100, so a gain of 10","Invested: 100, a gain of 10"],:o,[[100,:o,nil,"100"],[10,:n,nil,"10"]]])
  end

  DRAWINGS["portfolio/position-timing"] = lambda do |d|
    d.areas(["Units sold across, days held up","Units across, days held up"],[2,10,:a,["10 days","10 days"],["2 units","2 units"],:o],[3,4,:a,["4 days","4 days"],["3 units","3 units"],:o])
  end

  DRAWINGS["portfolio/positions-overview"] = lambda do |d|
    d.given(d.flow([120,:a,["Current value","Value"]],[20,:v,["Dividends","Dividends"]],[-100,:o,["Invested","Invested"]],[nil,:m,["Gain","Gain"]]), [["Nothing sold yet: 0","Sold: 0"],:g])
  end

  DRAWINGS["portfolio/return-contributions"] = lambda do |d|
    d.given(d.areas(["Weight across, return up, contribution as the area","Weight across, return up"],[30,7,:a,["Adds 2.1 points","2.1"],["30%, returns 7%","30%, 7%"],:o],[50,4,:n,["Adds 2.0 points","2.0"],["50%, returns 4%","50%, 4%"],:m],[20,10,:n,["2.0","2.0"],["20%, returns 10%","20%, 10%"],:m]), [["Weight: 30%","Weight: 30%"],:o],[["Return: 7%","Return: 7%"],:a])
  end

  DRAWINGS["portfolio/trade-list"] = lambda do |d|
    d.given(d.plot(["Price of the share during the trade","Price during the trade"],[0,12],[92,128],[[:line,[[0,97],[1,99],[2,100],[3,104],[4,102],[5,108],[6,113],[7,110],[8,116],[9,120],[10,117],[12,119]],:m],[:line,[[2,100],[9,100]],:o,true],[:gap,9,100,120,:a,["20 a share","+20"],:right],[:dot,2,100,:o,["Bought at 100","Bought: 100"],:down],[:dot,9,120,:m,["Sold at 120","Sold: 120"],:up]]), [["10 shares","10 shares"],:v],[["Profit: 200","Profit: 200"],:a])
  end

  DRAWINGS["portfolio/trade-statistics"] = lambda do |d|
    d.signed(["Result of five closed trades","Result of five trades"],[100,-60,120,80,-40],[:a,:o,:a,:a,:o],:labels=>[d.s("Trade 1","1"),d.s("Trade 2","2"),d.s("Trade 3","3"),d.s("Trade 4","4"),d.s("Trade 5","5")])
  end

  DRAWINGS["portfolio/transactions-overview"] = lambda do |d|
    d.rows(120,[["Invested: 80 of shares and 20 of costs","Invested: 80 and 20 of costs"],:o,[[80,:o,nil,"80"],[20,:p,nil,"20"]]],[["Value now: 120, a return of 20","Value now: 120, a return of 20"],:a,[[100,:n,nil,["What was put in: 100","Put in: 100"]],[20,:a,nil,["Gain: 20","20"]]]])
  end

  DRAWINGS["portfolio/transactions-performance"] = lambda do |d|
    d.plot(["Return since the purchases (%)","Return since the purchases (%)"],[0,10],[-2.5,10],[[:line,[[0,0],[1,1.1],[2,0.6],[3,2.2],[4,3.4],[5,2.9],[6,4.4],[7,5.6],[8,5.1],[9,7],[10,8]],:a],[:line,[[0,0],[1,0.8],[2,1.2],[3,1.0],[4,2.0],[5,2.6],[6,2.2],[7,3.4],[8,3.1],[9,4.3],[10,5]],:o],[:gap,10,5,8,:m,nil],[:dot,10,8,:a,"8%",:right],[:dot,10,5,:o,"5%",:right],[:text,6.2,7.2,["The purchases","Purchases"],:a,:end],[:text,7.2,1,["The benchmark","Benchmark"],:o,:start]],:right=>44,:zero=>true)
  end

  DRAWINGS["portfolio/turnover"] = lambda do |d|
    d.pillars([["Yesterday: 100","Before: 100"],:v,[[100,:v,nil,"100"]]],[["Today: 110","Today: 110"],:o,[[110,:o,nil,"110"]]],[["Traded today: 21","Traded: 21"],:a,[[21,:a,nil,"21"]]])
  end

  DRAWINGS["portfolio/public-market-equivalent-pme"] = lambda do |d|
    d.given(d.rows(141, [["In the position: 141", "In the position: 141"], :t, [[130, :v, nil, ["Value now: 130", "Value now: 130"]], [11, :a, nil, "11"]]], [["The same money in the benchmark: 120", "Same money in the benchmark: 120"], :t, [[120, :o, nil, ["100 that grew to 120", "100 grew to 120"]], [21, :n, nil, "21"]]]),
            [["Dividend: 10, now 11", "Dividend: 10, now 11"], :a], [["Growth of the benchmark: 1.2 in two years, 1.1 in the last", "Benchmark: 1.2 and 1.1"], :g])
  end
end
