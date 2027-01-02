# Plain diagrams for the portfolio optimization pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}
  # ten yearly returns of a volatile Stock A and a calmer Stock B, the mix of 60% and 40%, and how the mix adds up
  RA = [12, -18, 9, 22, -25, 14, 6, -9, 17, 3].freeze
  RB = [4, -8, 3, 9, -5, 6, 2, -3, 7, 1].freeze
  MIXED = [8.8, -14, 6.6, 16.8, -17, 10.8, 4.4, -6.6, 13, 2.2].freeze
  ADDED = [0, 8.8, -5.2, 1.4, 18.2, 1.2, 12, 16.4, 9.8, 22.8, 25].freeze
  TOPS = [0, 8.8, 8.8, 8.8, 18.2, 18.2, 18.2, 18.2, 18.2, 22.8, 25].freeze
  FELL = [0, 14, 7.4, 0, 17, 6.2, 1.8, 8.4, 0, 0].freeze
  YEARS = (1..10).map(&:to_s).freeze
  # the volatility and the expected return of a mix with a share w of Stock A: 20% and 8% against 8% and 4%, correlation 0.2
  RISK = ->(w) { Math.sqrt((w * 20)**2 + ((1 - w) * 8)**2 + 2 * w * (1 - w) * 32) }
  FRONTIER = (0..48).map { |i| w = 0.08 + i / 50.0; [RISK.(w), 4 + 4 * w] }.freeze

  DRAWINGS["portfolio-optimization/black-litterman"] = lambda do |d|
    top = ->(at, sd) { 0.4 / sd }
    curve = ->(at, sd) { (0..80).map { |i| x = 3 + i * 0.1375; [x, top.(at, sd) * Math.exp(-((x - at) / sd)**2 / 2)] } }
    d.given(d.plot(["Likelihood", "Likelihood"], [3, 14], [0, 0.53], [[:fill, curve.(8.5, 0.92), :n], [:line, curve.(8.5, 0.92), :m], [:line, curve.(7, 1.3), :a], [:line, curve.(10, 1.3), :o], [:text, 5.9, 0.29, ["Market: 7%", "Market: 7%"], :a, :end], [:text, 11.1, 0.29, ["Investor's view: 10%", "View: 10%"], :o, :start], [:text, 8.5, 0.47, ["Result: 8.5%", "Result: 8.5%"], :m, :mid]], :ticks => [[4, "4"], [7, "7"], [10, "10"], [13, "13"]], :xname => "Expected return (%)"), [["Weight of the own view: 0.5", "Weight of the view: 0.5"], :v])
  end

  DRAWINGS["portfolio-optimization/brinson-attribution"] = lambda do |d|
    d.given(d.plot(["Weight of the sector across, its return up (%)","Weight across, return up (%)"],[0,34],[-2.4,11.5],[[:fill,[[0,0],[20,0],[20,5],[0,5]],:n],[:fill,[[0,5],[20,5],[20,10],[0,10]],:e],[:fill,[[20,-1],[30,-1],[30,5],[20,5]],:a],[:level,-1,:v,nil,:end],[:text,10,7,["Selection: 1%","Selection: 1%"],:t],[:text,25,1.6,["Allocation: 0.6%","0.6%"],:t],[:text,10,2,["The benchmark","Benchmark"],:t]],:ticks=>[[20,"20%"],[30,"30%"]],:xname=>"Weight of the sector"), [["Weight in the portfolio: 30%","Weight: 30%"],:a], [["Weight in the benchmark: 20%","Benchmark: 20%"],:o], [["Return in the portfolio: 10%","Return: 10%"],:e], [["Return in the benchmark: 5%","Benchmark: 5%"],:g], [["Return of the whole benchmark: -1%","Whole: -1%"],:v,:dash],["Allocation, a larger weight: 0.6%",:a,:bar])
  end

  DRAWINGS["portfolio-optimization/capm-expected-return"] = lambda do |d|
    d.given(d.plot(["Expected return for each beta (%)","Expected return (%)"],[0,1.6],[-1.4,9.6],[[:line,[[0,1],[1.6,9]],:m],[:dot,0,1,:g,["Risk-free rate: 1%", "Risk-free: 1%"],:downright],[:dot,1,6,:a,["The market: 6%","Market: 6%"],:upleft],[:line,[[1.2,0],[1.2,7]],:o,true],[:dot,1.2,7,:o,["The stock: 7%","Stock: 7%"],:downright]],:ticks=>[[0,"0"],[1,"1"]],:xname=>"Beta"), [["Beta: 1.2","Beta: 1.2"],:o], [["Market: 0.5% a month, 6% a year","Market: 0.5% a month"],:a], [["12 months in a year","12 months"],:v])
  end

  DRAWINGS["portfolio-optimization/centroid-expected-return"] = lambda do |d|
    d.given(d.plot(["Place of each stock on a normal curve, by its rank","Place by rank"],[-3,3],[0,1.2],[[:line,d.bell(0,1),:m],*[-1.034,-0.3,0.3,1.034].map{|c|[:line,[[c,0],[c,Math.exp(-c*c/2)]],:a,true]},[:dots,[-1.034,-0.3,0.3,1.034].map{|c|[c,Math.exp(-c*c/2)]},:a],[:text,0.3,1.13,["2nd: 0.3","2nd"],:a,:mid],[:text,-0.3,1.13,["3rd: -0.3","3rd"],:a,:mid],[:text,1.2,0.68,["Best: 1.034","Best: 1.03"],:a,:start],[:text,-1.2,0.68,["Worst: -1.034","Worst: -1.03"],:a,:end]],:ticks=>[[-1.034,"-1.03"],[1.034,"1.03"]],:xname=>["Score", "Score"]), [["Place of the best stock: 1.034","Best: 1.034"],:a], [["Volatility: 20%","Volatility: 20%"],:o])
  end

  DRAWINGS["portfolio-optimization/codependence-matrix"] = lambda do |d|
    d.plot(["Distance for each correlation","Distance"],[-1,1],[0,1.08],[[:line,(0..80).map{|i| r=-1+i/40.0; [r,Math.sqrt((1-r)/2)]},:m],[:line,[[0.966,0],[0.966,0.13]],:a,true],[:dot,0.966,0.13,:a,["Correlation 0.966: distance 0.13","0.966: 0.13"],:left],[:dot,0,0.707,:m,["Correlation 0: distance 0.71","0: 0.71"],:upright],[:text,-0.98,0.82,["Opposite stocks: distance 1","Opposite: 1"],:m,:start]],:ticks=>[[-1,"-1"],[0,"0"],[1,"1"]],:xname=>"Correlation")
  end

  DRAWINGS["portfolio-optimization/coskewness-matrix"] = lambda do |d|
    d.given(d.signed(["Distance from the average, to the third power (thousands)","Distance to the third power"],[0.7,-9.4,0.2,6.8,-22.2,1.3,0,-1.8,2.7,0],[:a,:a,:a,:a,:a,:a,:a,:a,:a,:a],:labels=>YEARS,:xname=>"Year"), [["Average of the ten: -2,169","Average: -2,169"],:a], [["Spread of Stock A: 14.74, to the third power","Spread: 14.74, cubed"],:o])
  end

  DRAWINGS["portfolio-optimization/covariance-estimate"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:level,1.6,:o,["Average of B: 1.6","1.6"],:start],[:at,3.1,:a,nil],[:dots,[[12,4],[-18,-8],[9,3],[22,9],[-25,-5],[14,6],[6,2],[-9,-3],[17,7],[3,1]],:m],[:line,[[22,1.6],[22,9]],:o],[:line,[[3.1,9],[22,9]],:a]],:ticks=>[[-25,"-25"],[3.1,["Average of Stock A: 3.1","3.1"]],[20,"20"]],:xname=>"Return of Stock A (%)"), [["Year 4: 18.9 above A's average, 7.4 above B's","Year 4: +18.9, +7.4"],:a], [["Stock B's deviation: +7.4", "B: +7.4"],:o], [["Ten years, one dot each","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/critical-line-weights"] = lambda do |d|
    d.given(d.plot(["Weight of each stock for each target return (%)","Weight for each target (%)"],[4.32,8],[-5,108],[[:line,[[4.32,8],[6.4,60]],:v],[:line,[[4.32,92],[6.4,40]],:v],[:line,[[6.4,60],[8,60]],:o],[:line,[[6.4,40],[8,40]],:a],[:at,6.4,:m,nil],[:text,5.4,14,["Stock A","Stock A"],:v,:start],[:text,4.9,93,["Stock B","Stock B"],:v,:start],[:text,8,66,["Stock A: 60%, at its limit","A: 60%, its limit"],:o,:end],[:text,8,27,["Stock B: 40%","B: 40%"],:a,:end]],:ticks=>[[4.32,"4.3"],[6.4,["Limit reached: 6.4","6.4"]],[8,"8"]],:xname=>"Target return (%)"), [["At a limit: 60%","At a limit: 60%"],:o], [["Free: 40%","Free: 40%"],:a])
  end

  DRAWINGS["portfolio-optimization/discrete-allocation"] = lambda do |d|
    d.given(d.rows(400,[["Target for Stock A: 400","Target for Stock A: 400"],:g,[[400,:g,nil,"400"]]],[["What it buys: one whole share, and cash","One share, and cash"],:t,[[300,:a,nil,["One share: 300","1 share: 300"]],[100,:o,nil,["Left as cash: 100","Cash: 100"]]]]), [["To invest: 1,000","To invest: 1,000"],:m])
  end

  DRAWINGS["portfolio-optimization/distance-correlation"] = lambda do |d|
    d.given(d.plot(["Y, the square of X, up","Y, the square of X, up"],[-6.6,6.6],[-3,47],[[:line,->(x){x*x},:b],[:line,[[-6.6,12.4],[6.6,12.2]],:m,true],[:dots,[[-6,36],[-4,16],[-3,9],[-1,1],[0,0],[1,1],[2,4],[3,9],[4,16],[6,36]],:a],[:text,0,17,["Line of best fit: slope of zero", "Line of best fit: slope of zero"],:m]],:ticks=>[[-6,"-6"],[0,"0"],[6,"6"]],:xname=>["X (%)","X (%)"]), [["Dependence of X and Y: 6.97","Together: 6.97"],:a], [["Spread of X alone: 6.50","Spread X: 6.50"],:o], [["Spread of Y alone: 96.5","Spread Y: 96.5"],:v])
  end

  DRAWINGS["portfolio-optimization/efficient-frontier"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk (%)","Return for each risk (%)"],[6,21],[3.6,8.6],[[:line,FRONTIER,:m],[:dot,7.84,4.32,:m,["Lowest risk mix","Lowest risk"],:right],[:dot,11.49,6,:o,["Half in each: 11.5% volatility","Half in each"],:upleft],[:dot,20,8,:m,["Only Stock A","Only A"],:down]],:ticks=>[[8,"8"],[11.49,"11.5"],[20,"20"]],:xname=>"Volatility (%)"), [["Weights: 0.5 and 0.5","Weights: 0.5, 0.5"],:o], [["Variances: 400 and 64, covariance: 32","Variances: 400, 64, cov. 32"],:a])
  end

  DRAWINGS["portfolio-optimization/expected-returns-estimate"] = lambda do |d|
    d.signed(["Expected return of Stock A (%)","Expected return of Stock A"],[3.1,2.0,4.9],[:a,:o,:v],:labels=>[d.s("Average","Average"),d.s("Compounded","Compound"),d.s("Recent years weigh more","Recent")],:unit=>"%")
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-covariance"] = lambda do |d|
    d.given(d.signed(["Weight of each year (%)","Weight of each year (%)"],[0.4,0.7,1.1,1.9,3.1,5.2,8.7,14.5,24.1,40.2],:g,:labels=>YEARS,:xname=>"Year"), [["Year 9: Stock A 12.1 above its average","Year 9, A: +12.1"],:a], [["Stock B 4.8 above its average","B: +4.8"],:o], [["Weight of year 9: 0.241","Weight: 0.241"],:g])
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-geometric-mean"] = lambda do |d|
    d.given(d.plot(["Return after each month (%)","Return after each month (%)"],[0,12],[0,46],[[:line,->(x){3*x},:m,true],[:line,->(x){100*(1.03**x-1)},:a],[:dot,12,42.6,:a,"42.6",:right],[:dot,12,36,:m,"36",:right],[:text,7,29,["With compounding","Compounded"],:a,:end],[:text,8,17,["Without compounding", "Without compounding"],:m,:start]],:right=>50,:ticks=>[[0,["Start","Start"]],[6,["6 months","6"]],[12,["12 months","12"]]]), [["Weighted average: 3% a month","Average: 3% a month"],:a], [["12 months in a year","12 months"],:g])
  end

  DRAWINGS["portfolio-optimization/factor-attribution"] = lambda do |d|
    d.given(d.flow([3.0,:v,["Market","Market"]],[0.4,:n,["Size","Size"]],[0.2,:n,["Value","Value"]],[0.5,:n,["Stock selection", "Selection"]],[nil,:m,["Portfolio","Total"]]), [["Market exposure, the beta: 1.2","Exposure: 1.2"],:a], [["Return of the market that month: 2.5%","Market: 2.5%"],:o])
  end

  DRAWINGS["portfolio-optimization/factor-model-covariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock A, up (%)","Return of Stock A, up (%)"],[-12,15],[-30,30],[[:line,->(x){3.1+1.983*(x-2.3)},:a],[:dots,[[7,12],[-4.67,-18],[2.67,9],[13,22],[-10.33,-25],[7.67,14],[3,6],[-4.67,-9],[10,17],[2.67,3]],:m],[:text,3,-14,["Slope: 1.98","Slope: 1.98"],:a,:start]],:ticks=>[[-10,"-10"],[0,"0"],[10,"10"]],:xname=>["Return of the market (%)","Market (%)"]), [["Stock A moves 1.98 times the market","A: 1.98"],:a], [["Stock C: 0.33 times","C: 0.33"],:v], [["Variance of the market: 60.0","Market: 60.0"],:o], [["Dots: one year each","Dots: a year"],:m], [["Shared beyond the market: 0","Beyond market: 0"],:g])
  end

  DRAWINGS["portfolio-optimization/geodesic-shrinkage"] = lambda do |d|
    d.given(d.signed(["Strength of the two patterns, before and after","Strength of the patterns"],[242.5,172.0,1.6,14.1],[:a,:m,:a,:m],:labels=>[d.s("First eigenvalue","First"),["After shrinking", "After"],d.s("Second eigenvalue","Second"),["After shrinking", "After"]],:levels=>[[122.1,:o,["Target: 122.1","Target: 122.1"],:end]]), [["Halfway to the target: 0.5","Halfway: 0.5"],:v], [["Eigenvectors: unchanged", "Eigenvectors: unchanged"],:g])
  end

  DRAWINGS["portfolio-optimization/geometric-mean"] = lambda do |d|
    d.given(d.plot(["Growth of 100 in Stock A","Growth of 100 in Stock A"],[0,10],[84,140],[[:line,->(x){100*1.031**x},:m,true],[:line,[100,112,91.8,100.1,122.1,91.6,104.4,110.7,100.7,117.9,121.4].each_with_index.map{|v,i|[i,v]},:a],[:dot,10,121.4,:a,"121.4",:right],[:dot,10,135.7,:m,"135.7",:right],[:text,6.2,130,["If it earned 3.1% every year","If 3.1% every year"],:m,:end]],:right=>54,:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]],:xname=>"Year"), [["Grew 1.214 times in ten years, 2.0% a year","Grew 1.214 times"],:a], [["10 years","10 years"],:o])
  end

  DRAWINGS["portfolio-optimization/gerber-covariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[-27,-5],[24,-5],[24,5],[-27,5]],:n],[:fill,[[-5,-9.5],[5,-9.5],[5,10.5],[-5,10.5]],:n],[:dots,[[12,4],[9,3],[-25,-5],[6,2],[-9,-3],[3,1]],:m],[:dots,[[-18,-8],[22,9],[14,6],[17,7]],:a],[:text,-26,7,["Dots outside both bands count","Outside: counts"],:a,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Gerber statistic: 0.44, from the four dots that count","Gerber: 0.44"],:a], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/gerber-statistic"] = lambda do |d|
    d.given(d.plot(["Return of Stock B", "Return of Stock B"], [-27, 24], [-9.5, 10.5], [[:fill, [[5, 5], [24, 5], [24, 10.5], [5, 10.5]], :a], [:fill, [[-27, -9.5], [-5, -9.5], [-5, -5], [-27, -5]], :a], [:fill, [[-27, 5], [-5, 5], [-5, 10.5], [-27, 10.5]], :o], [:fill, [[5, -9.5], [24, -9.5], [24, -5], [5, -5]], :o], [:dots, [[12, 4], [9, 3], [-25, -5], [6, 2], [-9, -3], [3, 1]], :m], [:dots, [[-18, -8], [22, 9], [14, 6], [17, 7]], :a]], :ticks => [[-25, "-25"], [-5, "-5"], [5, "5"], [20, "20"]], :xname => "Return of Stock A (%)"), [["Both above 5%, same direction: 4", "Both above 5%, same direction: 4"], :a, :bar], [["Both above 5%, opposite directions: 0", "Opposite directions: 0"], :o, :bar], [["Neither stock: 1. Only one stock: 5", "Neither: 1. Only one: 5"], :m, :dot], [["Years in total: 10", "Years in total: 10"], :g])
  end

  DRAWINGS["portfolio-optimization/growth-optimal-kelly"] = lambda do |d|
    d.given(d.plot(["Growth a year for each share in the stock (%)","Growth a year (%)"],[0,2.6],[0,5],[[:line,->(f){1+5*f-2*f*f},:m],[:line,[[1.25,0],[1.25,4.125]],:v,true],[:dot,1.25,4.125,:v,["Fastest growth: 4.1% at 125%","Fastest: 4.1%"],:up],[:dot,0,1,:g,["Only cash: 1%","Cash: 1%"],:downright]],:ticks=>[[0,"0%"],[1.25,"125%"],[2.25,"225%"]],:xname=>"Share in the stock"), [["Return of the stock: 6%","Return: 6%"],:a], [["Rate on cash: 1%","Cash: 1%"],:g], [["Volatility: 20%","Volatility: 20%"],:o])
  end

  DRAWINGS["portfolio-optimization/hierarchical-equal-risk-contribution-herc"] = lambda do |d|
    d.tree([[1, 0, 2, 0, 0.35], [1.5, 0.35, 3.8, 0, 0.95]], [[1.62, 0.6, ["A and B together: 50%", "A and B: 50%"], :m, :start], [3.92, 0.6, ["50%", "50%"], :m, :start]], [[1, ["Stock A: 25%", "A: 25%"]], [2, ["Stock B: 25%", "B: 25%"]], [3.8, ["Stock C: 50%", "C: 50%"]]], [["Height of a line: distance between the stocks", "Height: distance between stocks"], :m, :line])
  end

  DRAWINGS["portfolio-optimization/historical-mean"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%)","Return of Stock A (%)"],RA,:a,:labels=>YEARS,:levels=>[[3.1,:m,nil]]), [["Sum of the ten returns: 31%","Sum: 31%"],:a], [["Dashed: the average, 3.1%","Dashed: average"],:m], [["10 years","10 years"],:o])
  end

  DRAWINGS["portfolio-optimization/inverse-volatility"] = lambda do |d|
    d.given(d.areas(["Weight across, volatility up","Weight across, volatility up"],[28.6,20,:a,["20%","20%"],["28.6% in Stock A","28.6% A"],:m],[71.4,8,:o,["8%","8%"],["71.4% in Stock B","71.4% in B"],:m]), [["Volatility of Stock A: 20%","Volatility of A: 20%"],:a], [["Of Stock B: 8%","Of B: 8%"],:o], [["Width: share of the money, height: volatility","Width: share, height: volatility"],:m])
  end

  DRAWINGS["portfolio-optimization/kendall-rank-correlation"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:line,[[-25,-5],[-18,-8]],:o],[:line,[[14,6],[22,9]],:a],[:dots,[[12,4],[-18,-8],[9,3],[22,9],[-25,-5],[14,6],[6,2],[-9,-3],[17,7],[3,1]],:m],[:text,-15.5,-8,["The one pair in opposite order","Opposite order"],:o,:start],[:text,13.4,8.4,["Same order","Same order"],:a,:end]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Same order: 44 of the 45 pairs","Same order: 44"],:a], [["Opposite order: 1 pair","Opposite: 1"],:o], [["All pairs of years: 45","All pairs: 45"],:g], [["Ties, equal returns: 0","Ties: 0"],:v])
  end

  DRAWINGS["portfolio-optimization/look-through-exposure"] = lambda do |d|
    d.given(d.areas(["Weight across, share in technology up","Weight across, technology up"],[50,20,:a,["Technology via the fund: 10%","Via fund: 10%"],["50% in a fund","50% in a fund"],:o],[50,60,:a,["Technology via the stock: 30%","Via stock: 30%"],["50% in one stock","50% in a stock"],:o]), [["Weights: 50% and 50%","Weights: 50%, 50%"],:o], [["Shares in technology: 20% and 60%","Technology: 20%, 60%"],:a])
  end

  DRAWINGS["portfolio-optimization/lower-tail-dependence"] = lambda do |d|
    d.given(d.plot(["Return of Stock C, up (%)","Return of Stock C, up (%)"],[-9.5,10],[-5.5,9.5],[[:fill,[[-9.5,-5.5],[-1,-5.5],[-1,9.5],[-9.5,9.5]],:o],[:fill,[[-9.5,-5.5],[10,-5.5],[10,0],[-9.5,0]],:n],[:dots,[[4,5],[3,-4],[9,8],[6,3],[2,1],[7,6],[1,4]],:m],[:dots,[[-8,2]],:o],[:dots,[[-5,-1],[-3,-2]],:a],[:text,-9.2,7.6,["Worst years of Stock B","Worst of B"],:o,:start],[:text,9.7,-4.6,["Worst years of Stock C","Worst of C"],:m,:end]],:ticks=>[[-8,"-8"],[0,"0"],[8,"8"]],:xname=>["Return of Stock B (%)","Return of B (%)"]), [["Bad for both: 2 years","Bad for both: 2"],:a], [["Bad for Stock B: 3 years","Bad for B: 3"],:o])
  end

  DRAWINGS["portfolio-optimization/maximum-diversification"] = lambda do |d|
    d.pillars([["Weighted volatility of the stocks: 11.43%","Stocks: 11.43%"],:a,[[5.71,:a,nil,["Stock A: 5.71%","A: 5.71%"]],[5.72,:b,nil,["Stock B: 5.71%","B: 5.71%"]]]],[["Volatility of the mix: 8.85%","The mix: 8.85%"],:o,[[8.85,:o,nil,"8.85%"],[2.58,:n,nil,"2.58%"]]],:note=>["Reduction from diversification", "Reduction"],:note_at=>10.2,:note_tone=>:m)
  end

  DRAWINGS["portfolio-optimization/maximum-omega-ratio"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%)","Return of Stock A (%)"],RA,RA.map{|v| v>0 ? :a : :o},:labels=>YEARS), [["Gains added up: 83 points","Gains: 83"],:a], [["Losses added up: 52 points","Losses: 52"],:o])
  end

  DRAWINGS["portfolio-optimization/maximum-sharpe-ratio"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk (%)","Return for each risk (%)"],[0,21],[-1.2,9.6],[[:line,FRONTIER,:m],[:line,[[0,1],[17,8.963]],:v,true],[:dot,0,1,:g,["Risk-free: 1%", "1%"],:downright],[:dot,8.67,5.06,:v,["Best mix","Best mix"],:upleft],[:dot,20,8,:n,["Only Stock A","Only A"],:down],[:dot,8,4,:n,["Only Stock B","Only B"],:down]],:ticks=>[[0,"0"],[8.67,"8.7"],[20,"20"]],:xname=>"Volatility (%)"), [["Best mix: return 5.06%","Best: 5.06%"],:a], [["Risk-free rate: 1%", "Risk-free: 1%"],:g], [["Dashed: lines from the risk-free rate", "Dashed: from 1%"],:v], [["Volatility: 8.67%","Volatility: 8.67%"],:o])
  end

  DRAWINGS["portfolio-optimization/mean-variance"] = lambda do |d|
    d.given(d.plot(["Return", "Return"], [6, 21.5], [3.4, 8.7], [[:level, 6, :m, nil], [:line, FRONTIER, :m], [:dot, 8, 4, :a, ["Only Stock B: 4%", "Only B: 4%"], :right], [:dot, 20, 8, :a, ["Only Stock A: 8%", "Only A: 8%"], :down], [:dot, 11.49, 6, :o, ["Half in each: 6%", "Half in each: 6%"], :upleft]], :ticks => [[8, "8"], [11.49, "11.5"], [20, "20"]], :xname => "Volatility (%)"), [["Returns: 8% and 4%", "Returns: 8% and 4%"], :a], [["Shares: 0.5 and 0.5", "Shares: 0.5 and 0.5"], :o], [["Return asked for: 6%", "Return asked for: 6%"], :m, :dash])
  end

  DRAWINGS["portfolio-optimization/minimum-covariance-determinant"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[1,-0.4],[1,2.4],[21,10.3],[24,10.3],[24,7.6],[4,-0.4]],:a],[:dots,[[12,4],[9,3],[22,9],[14,6],[6,2],[17,7],[3,1]],:a],[:dots,[[-18,-8],[-25,-5],[-9,-3]],:m],[:text,-26,5,["The seven closest years","Seven closest years"],:a,:start],[:text,-14,-8,["Left out","Left out"],:m,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Covariance of the years that are kept","Covariance of the kept years"],:a], [["Correction for the spread of the years left out","Correction"],:o])
  end

  DRAWINGS["portfolio-optimization/minimum-tracking-error"] = lambda do |d|
    d.plot(["Tracking error for each share of Stock A (%)","Tracking error (%)"],[0,1],[0,13.5],[[:line,->(x){(x-0.6).abs*20},:m],[:dot,0.6,0,:o],[:text,0.6,7.5,["The benchmark: 0%","Benchmark: 0%"],:o],[:dot,0.8,4,:a,["80% in Stock A: 4%","80%: 4%"],:upleft]],:ticks=>[[0,"0%"],[0.6,["60%","60%"]],[1,"100%"]],:xname=>"Share in Stock A")
  end

  DRAWINGS["portfolio-optimization/minimum-variance"] = lambda do |d|
    d.plot(["Volatility of the mix for each share of Stock A (%)","Volatility of the mix (%)"],[0,1],[3.5,21],[[:line,RISK,:m],[:line,[[0.08,3.5],[0.08,7.84]],:o,true],[:dot,0.08,7.84,:o,["Lowest: 7.84%","Lowest: 7.84%"],:downright],[:dot,1,20,:a,["Only Stock A: 20%","Only A: 20%"],:upleft],[:dot,0,8,:v,["Only Stock B: 8%","Only B: 8%"],:upright]],:ticks=>[[0.08,["8%","8%"]],[0.5,"50%"],[1,"100%"]],:xname=>"Share in Stock A")
  end

  DRAWINGS["portfolio-optimization/mutual-information"] = lambda do |d|
    d.given(d.plot(["Y, the square of X, up","Y, the square of X, up"],[-6.6,6.6],[-3,42],[[:fill,[[-6.6,6],[-2,6],[-2,42],[-6.6,42]],:a],[:fill,[[-2,-3],[2.5,-3],[2.5,6],[-2,6]],:a],[:fill,[[2.5,6],[6.6,6],[6.6,42],[2.5,42]],:a],[:dots,[[-6,36],[-4,16],[-3,9],[-1,1],[0,0],[1,1],[2,4],[3,9],[4,16],[6,36]],:m],[:text,-2.2,37,["Falls: 3 of 10","Falls: 3"],:a,:end],[:text,0.25,10,["Flat: 4 of 10","Flat: 4"],:a],[:text,2.7,37,["Rises: 3 of 10","Rises: 3"],:a,:start]],:ticks=>[[-4.3,["X falls","Falls"]],[0.25,["X hardly moves","Flat"]],[4.5,["X rises","Rises"]]]), [["Chance of each group of X: 0.3, 0.4 and 0.3","X: 0.3, 0.4, 0.3"],:o], [["Chance of a large Y: 0.6, of a small Y: 0.4","Large Y: 0.6"],:v])
  end

  DRAWINGS["portfolio-optimization/portfolio-risk-metrics"] = lambda do |d|
    d.given(d.plot(["Return of the mix in each year (%)","Return of the mix (%)"],[1,10],[-19,19],[[:fill,[[1,-8.9],[10,-8.9],[10,13.9],[1,13.9]],:o],[:level,2.5,:a,nil],[:dots,MIXED.each_with_index.map{|v,i|[i+1,v]},:m]],:left=>8,:right=>8,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]],:xname=>"Year"), [["Average return: 2.5%","Average: 2.5%"],:a], [["Band: one standard deviation, 11.45% each way","Band: 11.45%"],:o])
  end

  DRAWINGS["portfolio-optimization/random-matrix-statistics"] = lambda do |d|
    d.given(d.plot(["Eigenvalues that pure noise would give","Eigenvalues from pure noise"],[0,3],[0,1.25],[[:under,->(x){x<=0.2047||x>=2.3954 ? 0 : 3.3333/(2*Math::PI*x)*Math.sqrt((2.3954-x)*(x-0.2047))},0.2,2.4,:m],[:line,(0..80).map{|i| x=0.2047+2.1907*i/80; [x,3.3333/(2*Math::PI*x)*Math.sqrt([(2.3954-x)*(x-0.2047),0].max)]},:m],[:dot,2.42,0,:a],[:text,2.46,0.2,["2.42: above the noise", "2.42: above the noise"],:a,:start],[:dots,[[0.03,0],[0.54,0]],:n]],:ticks=>[[0,"0"],[1,"1"],[2.4,["2.40","2.40"]]],:xname=>"Eigenvalue"), [["Years per stock, 10 over 3: 3.33","Years: 3.33"],:o], [["Variance of each stock: 1","Variance: 1"],:v], [["Curve: eigenvalues from pure noise","Curve: pure noise"],:m])
  end

  DRAWINGS["portfolio-optimization/return-contributions"] = lambda do |d|
    d.rows(12,[["Return of the portfolio: 12%","Return: 12%"],:t,[[6,:a,nil,["Stock A: 6%","A: 6%"]],[6,:a,nil,["Stock B: 6%","B: 6%"]]]],[["Stock A: half of the money, up 12%","A: half of the money, up 12%"],:m,[[6,:a,nil,"6%"],[6,:n,nil,""]]],[["Stock B: half of the money, up 12%","B: half of the money, up 12%"],:m,[[6,:n,nil,""],[6,:a,nil,"6%"]]],:high=>d.s(40,36))
  end

  DRAWINGS["portfolio-optimization/semicovariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[0,0],[-18,0],[-18,-8],[0,-8]],:n],[:fill,[[0,0],[-25,0],[-25,-5],[0,-5]],:n],[:fill,[[0,0],[-9,0],[-9,-3],[0,-3]],:n],[:line,[[-27,0],[24,0]],:m],[:line,[[0,-9.5],[0,10.5]],:m],[:dots,[[12,4],[9,3],[22,9],[14,6],[6,2],[17,7],[3,1]],:n],[:dots,[[-18,-8],[-25,-5],[-9,-3]],:e],[:text,-26,5,["Only these three years count","Three years count"],:e,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Losses of Stock A: 18, 25 and 9","A: 18, 25, 9"],:a], [["Losses of Stock B: 8, 5 and 3","B: 8, 5, 3"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/spearman-rank-correlation"] = lambda do |d|
    d.given(d.plot(["Rank of each year, for Stock A and for Stock B","Rank for Stock A and Stock B"],[0,1],[0.4,10.8],[*(3..10).map{|k|[:line,[[0,k],[1,k]],:n]},[:line,[[0,1],[1,2]],:e],[:line,[[0,2],[1,1]],:e],[:dots,(1..10).map{|k|[0,k]},:a],[:dots,(1..10).map{|k|[1,k]},:o]],:left=>8,:right=>8,:ticks=>[[0,["Stock A","Stock A"]],[1,["Stock B","Stock B"]]],:high=>d.s(210,190)), [["Ranks of Stock A","Ranks of A"],:a], [["Ranks of Stock B","Ranks of B"],:o], [["Two years trade places","Two trade places"],:e], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/stress-test"] = lambda do |d|
    d.given(d.signed(["Effect on the portfolio (points)","Effect on the portfolio"],[-12,-4,0,-16],[:a,:a,:m,:n],:labels=>[d.s("60% in Stock A","60% in A"),d.s("40% in Stock B","40% in B"),"Cash",d.s("Portfolio","Together")]), [["Crash: Stock A falls 20%, Stock B 10%","Falls: -20%, -10%"],:a], [["Weights: 60% and 40%","Weights: 60%, 40%"],:o], [["All the money is invested","All invested"],:g], [["Cash: 0%, so no loss","Cash: 0%"],:m])
  end

  DRAWINGS["portfolio-optimization/worst-case-mean-variance-weights"] = lambda do |d|
    d.given(d.ruler(["Return of the mix a year (%)","Return a year (%)"],-9,14,[[2.5,:a,["Estimate: 2.5","Estimate: 2.5"]],[-6.36,:m,["Worst case: -6.4","Worst: -6.4"],:down]],:spans=>[[-6.36,2.5,:p,["Uncertainty: 8.9", "Uncertainty: 8.9"]]]), [["How careful to be: 2.45 times the uncertainty","Factor: 2.45"],:o], [["Uncertainty of the estimate: 3.62","Uncertainty: 3.62"],:v])
  end

  DRAWINGS["portfolio-optimization/augmented-black-litterman-model"] = lambda do |d|
    d.given(d.signed(["Expected return a year (%)", "Expected return a year (%)"],[1.0, 3.0, 7.0, 7.8],[:g,:o,:a,:m],:labels=>[d.s("Value, by market", "Value"),d.s("Value, view", "View"),d.s("Stock, by market", "Stock"),d.s("Stock, with view", "With view")]), [["The stock takes over 40% of the view", "Takes over 40%"],:v])
  end

  DRAWINGS["portfolio-optimization/bayesian-black-litterman-model"] = lambda do |d|
    d.given(d.plot(["Expected return, for each sensitivity to the market (%)", "Return, for each sensitivity (%)"],[0.0, 2.0],[-0.6, 11.6],[[:line,[[0,0],[2,8]],:n,true],[:line,[[0,0],[2,10]],:v],[:gap,1.2,6,7,:a,nil],[:dot,1.2,7,:m,["Stock: 7%", "7%"],:upleft],[:text,1.93,5.6,["Before the view", "Before"],:n,:end]],:ticks=>[[0.05,["0", "0"]],[1.2,["Sensitivity: 1.2", "1.2"]],[1.95,["2", "2"]]],:xname=>"Sensitivity to the market"), [["Alpha, the return with no market: 1%", "Alpha: 1%"],:a], [["Sensitivity to the market: 1.2", "Sensitivity: 1.2"],:o], [["Market return with the view: 5%", "Market: 5%"],:v])
  end

  DRAWINGS["portfolio-optimization/cokurtosis-matrix"] = lambda do |d|
    d.given(d.signed(["Distance to the average, to the fourth power (in thousands)", "Distance to the fourth (thousands)"],[6.0, 198.0, 1.0, 128.0, 623.0, 14.0, 0.0, 21.0, 37.0, 0.0],:a,:labels=>[d.s("Year 1", "1"),"2","3","4","5","6","7","8","9","10"],:xname=>"Year"), [["Average of the ten years: 103 thousand (102,973)", "Average: 103 thousand"],:a], [["Volatility: 14.74%", "Volatility: 14.74%"],:o])
  end

  DRAWINGS["portfolio-optimization/constant-conditional-correlation-garch-covariance"] = lambda do |d|
    d.given(d.plot(["Expected volatility of two stocks, by day (%)", "Expected volatility (%)"],[-1.0, 63.0],[5.75, 55.35],[[:line,[[0,28.078],[1,32.983],[2,42.332],[3,39.425],[4,37.175],[5,34.85],[6,32.403],[7,37.715],[8,34.969],[9,34.057],[10,50.352],[11,46.28],[12,42.843],[13,39.622],[14,37.665],[15,37.419],[16,34.944],[17,32.903],[18,30.699],[19,30.395],[20,28.448],[21,26.664],[22,28.882],[23,27.588],[24,26.357],[25,24.895],[26,24.025],[27,27.928],[28,26.338],[29,24.922],[30,25.129],[31,24.993],[32,23.789],[33,23.754],[34,23.082],[35,22.016],[36,21.7],[37,29.756],[38,29.735],[39,29.496],[40,32.425],[41,30.317],[42,29.242],[43,27.727],[44,28.011],[45,26.282],[46,24.778],[47,26.387],[48,25.786],[49,24.404],[50,24.979],[51,23.709],[52,23.792],[53,23.123],[54,22.528],[55,21.593],[56,21.539],[57,20.752],[58,26.867],[59,26.086],[60,25]],:a],[:line,[[0,11.572],[1,12.472],[2,12.816],[3,13.189],[4,12.639],[5,14.63],[6,13.911],[7,13.756],[8,13.543],[9,13.405],[10,13.817],[11,13.482],[12,12.841],[13,12.645],[14,13.221],[15,12.835],[16,12.447],[17,11.895],[18,12.38],[19,12.192],[20,11.708],[21,11.287],[22,10.873],[23,11.617],[24,11.203],[25,10.772],[26,10.401],[27,10.051],[28,9.745],[29,10.695],[30,11.325],[31,11.22],[32,12.916],[33,12.326],[34,12.833],[35,12.39],[36,13.031],[37,13.688],[38,13.448],[39,15.873],[40,16.02],[41,16.091],[42,15.677],[43,16.291],[44,16.601],[45,15.699],[46,14.87],[47,14.578],[48,14.43],[49,14.224],[50,13.532],[51,13.596],[52,12.945],[53,13.048],[54,13.207],[55,14.878],[56,14.117],[57,13.663],[58,16.288],[59,15.831],[60,15]],:o],[:dot,60,25,:a,["Stock A: 25%", "A: 25%"],:up],[:dot,60,15,:o,["Stock B: 15%", "B: 15%"],:down]],:ticks=>[[0,["Day 1", "1"]],[30,["Day 31", "31"]],[60,["Day 61", "61"]]]), [["Correlation of the two, fixed: 0.6", "Correlation: 0.6"],:v], [["Blue: Stock A, orange: Stock B", "Blue: A, orange: B"],:m])
  end

  DRAWINGS["portfolio-optimization/generic-non-parametric-representation-codependence"] = lambda do |d|
    d.given(d.plot(["How often each daily return occurs, for two stocks", "How often each return occurs"],[-6.0, 6.0],[0.0, 1.03],[[:fill,[[-6,0],[-5.85,0],[-5.7,0],[-5.55,0],[-5.4,0],[-5.25,0],[-5.1,0],[-4.95,0],[-4.8,0],[-4.65,0],[-4.5,0],[-4.35,0],[-4.2,0.001],[-4.05,0.001],[-3.9,0.002],[-3.75,0.003],[-3.6,0.004],[-3.45,0.007],[-3.3,0.01],[-3.15,0.015],[-3,0.022],[-2.85,0.032],[-2.7,0.045],[-2.55,0.062],[-2.4,0.084],[-2.25,0.112],[-2.1,0.147],[-1.95,0.189],[-1.8,0.238],[-1.65,0.295],[-1.5,0.359],[-1.35,0.428],[-1.2,0.501],[-1.05,0.576],[-0.9,0.65],[-0.75,0.721],[-0.6,0.783],[-0.45,0.836],[-0.3,0.876],[-0.15,0.901],[0,0.909],[0.15,0.901],[0.3,0.876],[0.45,0.836],[0.6,0.783],[0.75,0.721],[0.9,0.65],[1.05,0.576],[1.2,0.501],[1.35,0.428],[1.5,0.359],[1.65,0.295],[1.8,0.238],[1.95,0.189],[2.1,0.147],[2.25,0.112],[2.4,0.084],[2.55,0.062],[2.7,0.045],[2.85,0.032],[3,0.022],[3.15,0.015],[3.3,0.01],[3.45,0.007],[3.6,0.004],[3.75,0.003],[3.9,0.002],[4.05,0.001],[4.2,0.001],[4.35,0],[4.5,0],[4.65,0],[4.8,0],[4.95,0],[5.1,0],[5.25,0],[5.4,0],[5.55,0],[5.7,0],[5.85,0],[6,0],[6,0.009],[5.85,0.011],[5.7,0.013],[5.55,0.016],[5.4,0.019],[5.25,0.023],[5.1,0.028],[4.95,0.034],[4.8,0.04],[4.65,0.047],[4.5,0.055],[4.35,0.064],[4.2,0.075],[4.05,0.086],[3.9,0.099],[3.75,0.113],[3.6,0.128],[3.45,0.145],[3.3,0.162],[3.15,0.181],[3,0.201],[2.85,0.222],[2.7,0.243],[2.55,0.266],[2.4,0.288],[2.25,0.311],[2.1,0.333],[1.95,0.356],[1.8,0.377],[1.65,0.398],[1.5,0.418],[1.35,0.436],[1.2,0.452],[1.05,0.466],[0.9,0.478],[0.75,0.488],[0.6,0.494],[0.45,0.499],[0.3,0.5],[0.15,0.499],[0,0.494],[-0.15,0.488],[-0.3,0.478],[-0.45,0.466],[-0.6,0.452],[-0.75,0.436],[-0.9,0.418],[-1.05,0.398],[-1.2,0.377],[-1.35,0.356],[-1.5,0.333],[-1.65,0.311],[-1.8,0.288],[-1.95,0.266],[-2.1,0.243],[-2.25,0.222],[-2.4,0.201],[-2.55,0.181],[-2.7,0.162],[-2.85,0.145],[-3,0.128],[-3.15,0.113],[-3.3,0.099],[-3.45,0.086],[-3.6,0.075],[-3.75,0.064],[-3.9,0.055],[-4.05,0.047],[-4.2,0.04],[-4.35,0.034],[-4.5,0.028],[-4.65,0.023],[-4.8,0.019],[-4.95,0.016],[-5.1,0.013],[-5.25,0.011],[-5.4,0.009],[-5.55,0.007],[-5.7,0.006],[-5.85,0.004],[-6,0.004]],:v],[:line,[[-6,0],[-5.85,0],[-5.7,0],[-5.55,0],[-5.4,0],[-5.25,0],[-5.1,0],[-4.95,0],[-4.8,0],[-4.65,0],[-4.5,0],[-4.35,0],[-4.2,0.001],[-4.05,0.001],[-3.9,0.002],[-3.75,0.003],[-3.6,0.004],[-3.45,0.007],[-3.3,0.01],[-3.15,0.015],[-3,0.022],[-2.85,0.032],[-2.7,0.045],[-2.55,0.062],[-2.4,0.084],[-2.25,0.112],[-2.1,0.147],[-1.95,0.189],[-1.8,0.238],[-1.65,0.295],[-1.5,0.359],[-1.35,0.428],[-1.2,0.501],[-1.05,0.576],[-0.9,0.65],[-0.75,0.721],[-0.6,0.783],[-0.45,0.836],[-0.3,0.876],[-0.15,0.901],[0,0.909],[0.15,0.901],[0.3,0.876],[0.45,0.836],[0.6,0.783],[0.75,0.721],[0.9,0.65],[1.05,0.576],[1.2,0.501],[1.35,0.428],[1.5,0.359],[1.65,0.295],[1.8,0.238],[1.95,0.189],[2.1,0.147],[2.25,0.112],[2.4,0.084],[2.55,0.062],[2.7,0.045],[2.85,0.032],[3,0.022],[3.15,0.015],[3.3,0.01],[3.45,0.007],[3.6,0.004],[3.75,0.003],[3.9,0.002],[4.05,0.001],[4.2,0.001],[4.35,0],[4.5,0],[4.65,0],[4.8,0],[4.95,0],[5.1,0],[5.25,0],[5.4,0],[5.55,0],[5.7,0],[5.85,0],[6,0]],:m],[:line,[[-6,0.004],[-5.85,0.004],[-5.7,0.006],[-5.55,0.007],[-5.4,0.009],[-5.25,0.011],[-5.1,0.013],[-4.95,0.016],[-4.8,0.019],[-4.65,0.023],[-4.5,0.028],[-4.35,0.034],[-4.2,0.04],[-4.05,0.047],[-3.9,0.055],[-3.75,0.064],[-3.6,0.075],[-3.45,0.086],[-3.3,0.099],[-3.15,0.113],[-3,0.128],[-2.85,0.145],[-2.7,0.162],[-2.55,0.181],[-2.4,0.201],[-2.25,0.222],[-2.1,0.243],[-1.95,0.266],[-1.8,0.288],[-1.65,0.311],[-1.5,0.333],[-1.35,0.356],[-1.2,0.377],[-1.05,0.398],[-0.9,0.418],[-0.75,0.436],[-0.6,0.452],[-0.45,0.466],[-0.3,0.478],[-0.15,0.488],[0,0.494],[0.15,0.499],[0.3,0.5],[0.45,0.499],[0.6,0.494],[0.75,0.488],[0.9,0.478],[1.05,0.466],[1.2,0.452],[1.35,0.436],[1.5,0.418],[1.65,0.398],[1.8,0.377],[1.95,0.356],[2.1,0.333],[2.25,0.311],[2.4,0.288],[2.55,0.266],[2.7,0.243],[2.85,0.222],[3,0.201],[3.15,0.181],[3.3,0.162],[3.45,0.145],[3.6,0.128],[3.75,0.113],[3.9,0.099],[4.05,0.086],[4.2,0.075],[4.35,0.064],[4.5,0.055],[4.65,0.047],[4.8,0.04],[4.95,0.034],[5.1,0.028],[5.25,0.023],[5.4,0.019],[5.55,0.016],[5.7,0.013],[5.85,0.011],[6,0.009]],:m],[:text,0.75,0.93,["Stock with low volatility", "Low volatility"],:t,:start],[:text,3.1,0.27,["Stock with high volatility", "High volatility"],:t,:start]],:ticks=>[[-5,["-5%", "-5%"]],[0,["0%", "0%"]],[5,["5%", "5%"]]],:xname=>"Daily return"), [["Rank distance of the two: 0.12", "Rank: 0.12"],:o], [["Shape distance of the two: 0.30", "Shape: 0.30"],:v], [["Weight of the rank: 0.5", "Weight: 0.5"],:a])
  end

  DRAWINGS["portfolio-optimization/j-logo-covariance"] = lambda do |d|
    d.given(d.plot(["Links between five stocks that are kept", "Links that are kept"],[0.0, 10.0],[-0.25, 4.4],[[:line,[[1.2,2],[4.2,3.5]],:a],[:line,[[1.2,2],[5.6,2]],:a],[:line,[[1.2,2],[4.2,0.5]],:a],[:line,[[8.8,2],[4.2,3.5]],:a],[:line,[[8.8,2],[5.6,2]],:a],[:line,[[8.8,2],[4.2,0.5]],:a],[:line,[[4.2,3.5],[5.6,2]],:o],[:line,[[5.6,2],[4.2,0.5]],:o],[:line,[[4.2,3.5],[4.2,0.5]],:o],[:dot,1.2,2,:a,["Stock A", "A"],:up],[:dot,4.2,3.5,:o,["Stock B", "B"],:up],[:dot,5.6,2,:o,["C", "C"],:upright],[:dot,4.2,0.5,:o,["Stock D", "D"],:downright],[:dot,8.8,2,:a,["Stock E", "E"],:up]]), [["Scores of the two groups: 1.9 and 1.6", "Scores: 1.9, 1.6"],:a], [["The three shared stocks: 1.2", "Shared: 1.2"],:o], [["Dots are stocks, lines the links kept", "Dots: stocks, lines: links"],:m])
  end

  DRAWINGS["portfolio-optimization/mm-estimator"] = lambda do |d|
    d.given(d.plot(["How much a day counts, for each distance from the average", "Weight, for each distance"],[0.0, 6.05],[0.0, 1.65],[[:line,[[0,0],[0.075,0.001],[0.15,0.004],[0.225,0.009],[0.3,0.017],[0.375,0.026],[0.45,0.037],[0.525,0.051],[0.6,0.066],[0.675,0.083],[0.75,0.102],[0.825,0.122],[0.9,0.144],[0.975,0.168],[1.05,0.193],[1.125,0.219],[1.2,0.246],[1.275,0.275],[1.35,0.304],[1.425,0.334],[1.5,0.365],[1.575,0.397],[1.65,0.429],[1.725,0.461],[1.8,0.493],[1.875,0.525],[1.95,0.557],[2.025,0.589],[2.1,0.62],[2.175,0.651],[2.25,0.681],[2.325,0.71],[2.4,0.738],[2.475,0.765],[2.55,0.791],[2.625,0.815],[2.7,0.839],[2.775,0.86],[2.85,0.881],[2.925,0.899],[3,0.916],[3.075,0.932],[3.15,0.945],[3.225,0.957],[3.3,0.967],[3.375,0.976],[3.45,0.983],[3.525,0.989],[3.6,0.993],[3.675,0.996],[3.75,0.998],[3.825,0.999],[3.9,1],[3.975,1],[4.05,1],[4.125,1],[4.2,1],[4.275,1],[4.35,1],[4.425,1],[4.5,1],[4.575,1],[4.65,1],[4.725,1],[4.8,1],[4.875,1],[4.95,1],[5.025,1],[5.1,1],[5.175,1],[5.25,1],[5.325,1],[5.4,1],[5.475,1],[5.55,1],[5.625,1],[5.7,1],[5.775,1],[5.85,1],[5.925,1],[6,1]],:m],[:line,[[0,0],[0.075,0.001],[0.15,0.004],[0.225,0.009],[0.3,0.017],[0.375,0.026],[0.45,0.038],[0.525,0.052],[0.6,0.068],[0.675,0.085],[0.75,0.105],[0.825,0.128],[0.9,0.152],[0.975,0.178],[1.05,0.207],[1.125,0.237],[1.2,0.27],[1.275,0.305],[1.35,0.342],[1.425,0.381],[1.5,0.422],[1.575,0.465],[1.65,0.51],[1.725,0.558],[1.8,0.607],[1.875,0.659],[1.95,0.713],[2.025,0.769],[2.1,0.827],[2.175,0.887],[2.25,0.949],[2.325,1.014],[2.4,1.08],[2.475,1.149],[2.55,1.219],[2.625,1.292],[2.7,1.367],[2.775,1.444],[2.85,1.523],[2.925,1.6]],:n,true],[:at,4,:o,nil],[:dot,2,0.578125,:a,["Distance 2: 0.58", "0.58"],:downright],[:text,2.75,1.5,["Dashed: ordinary covariance", "Ordinary"],:n,:end],[:text,4.9,1.08,["Crash: weight of 1", "Crash: weight of 1"],:t,:mid]],:ticks=>[[0.12,["0", "0"]],[2,["2", "2"]],[4,["4", "4"]],[5.9,["6", "6"]]],:xname=>"Distance from the average"), [["A day at distance 2: weight 0.58", "Distance 2: 0.58"],:a], [["Limit at a distance of 4", "Limit at a distance of 4"],:o])
  end

  DRAWINGS["portfolio-optimization/nonparametric-eigenvalue-regularized-covariance-matrix-estimator"] = lambda do |d|
    d.given(d.signed(["Covariance of two stocks, for five ways to split the data", "Covariance, for five splits"],[0.036, 0.043, 0.038, 0.044, 0.039],:a,:labels=>[d.s("Split 1", "1"),"2","3","4","5"],:levels=>[[0.04,:o,nil]]), [["Average of the five splits: 0.040", "Average: 0.040"],:o,:dash])
  end

  DRAWINGS["portfolio-optimization/regime-adjusted-exponentially-weighted-covariance"] = lambda do |d|
    d.given(d.signed(["Size of the moves, where 1 is as expected, by week", "Size of the moves, 1 = expected"],[0.9, 1.1, 0.8, 1.0, 1.2, 1.5, 1.3, 1.6, 1.2, 1.4],[:n,:n,:n,:n,:n,:a,:a,:a,:a,:a],:labels=>[d.s("Week 1", "1"),"2","3","4","5","6","7","8","9","10"],:levels=>[[1,:n,nil]],:xname=>"Week"), [["Average of the latest weeks: 1.3", "Latest average: 1.3"],:a], [["Dashed: equal to the forecast, 1", "Dashed: equal to the forecast, 1"],:n], [["Variance of the portfolio: 0.04", "Variance: 0.04"],:o])
  end

  DRAWINGS["portfolio-optimization/rocke-s-estimator"] = lambda do |d|
    d.given(d.plot(["How much a day counts, for each squared distance", "Weight, for each distance"],[0.0, 2.25],[-0.08, 1.25],[[:line,[[0,0],[0.028,0],[0.055,0],[0.083,0],[0.11,0],[0.138,0],[0.165,0],[0.193,0],[0.22,0],[0.248,0],[0.275,0],[0.303,0],[0.33,0],[0.358,0],[0.385,0],[0.413,0],[0.44,0.003],[0.468,0.009],[0.495,0.018],[0.523,0.029],[0.55,0.043],[0.578,0.059],[0.605,0.078],[0.633,0.098],[0.66,0.12],[0.688,0.145],[0.715,0.171],[0.743,0.198],[0.77,0.227],[0.798,0.256],[0.825,0.287],[0.853,0.319],[0.88,0.352],[0.908,0.385],[0.935,0.419],[0.963,0.453],[0.99,0.488],[1.018,0.522],[1.045,0.556],[1.073,0.59],[1.1,0.624],[1.128,0.657],[1.155,0.689],[1.183,0.721],[1.21,0.752],[1.238,0.781],[1.265,0.81],[1.293,0.837],[1.32,0.862],[1.348,0.886],[1.375,0.908],[1.403,0.928],[1.43,0.945],[1.458,0.961],[1.485,0.974],[1.513,0.985],[1.54,0.993],[1.568,0.998],[1.595,1],[1.623,1],[1.65,1],[1.678,1],[1.705,1],[1.733,1],[1.76,1],[1.788,1],[1.815,1],[1.843,1],[1.87,1],[1.898,1],[1.925,1],[1.953,1],[1.98,1],[2.008,1],[2.035,1],[2.063,1],[2.09,1],[2.118,1],[2.145,1],[2.173,1],[2.2,1]],:m],[:dot,0.8,0.259259,:a,["Distance 0.8: 0.26", "0.26"],:downright],[:text,0.2,0.1,["Normal day", "Normal"],:t,:mid],[:text,1.9,1.08,["Extreme day", "Extreme"],:t,:mid]],:ticks=>[[0.4,["0.4", "0.4"]],[0.8,["0.8", "0.8"]],[1.6,["1.6", "1.6"]]],:xname=>"Squared distance"), [["A day at squared distance 0.8", "Distance: 0.8"],:a], [["Width of the rise: 0.6", "Width: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/schur-complementary-allocation"] = lambda do |d|
    d.tree([[0.9, 0, 1.7, 0, 0.45], [3.3, 0, 4.1, 0, 0.25], [1.3, 0.45, 3.7, 0.25, 0.95]], [[1.42, 0.7, ["Variance: 0.04", "Variance: 0.04"], :a, :start], [3.58, 0.7, ["Variance: 0.01", "Var.: 0.01"], :o, :end]], [[1.3, ["Group 1: 20% of the money", "Group 1: 20%"]], [3.7, ["Group 2: 80% of the money", "Group 2: 80%"]]], [["Lines that join: stocks that move together", "Joined: stocks that move together"], :m, :line])
  end

  DRAWINGS["portfolio-optimization/stacking-weights"] = lambda do |d|
    d.given(d.rows(100,[["Method 1, which gets 60%", "Method 1: 60%"],:o,[[30,:a,nil,["Stock A: 30%", "A: 30%"]],[18,:n,nil,["Stock B: 18%", "B: 18%"]],[12,:n,nil,["Stock C: 12%", "C: 12%"]]]],[["Method 2, which gets 40%", "Method 2: 40%"],:o,[[8,:a,nil,["Stock A: 8%", "A: 8%"]],[16,:n,nil,["Stock B: 16%", "B: 16%"]],[16,:n,nil,["Stock C: 16%", "C: 16%"]]]],[["Together: the combined weights", "Combined"],:m,[[38,:b,nil,["Stock A: 38%", "A: 38%"]],[34,:n,nil,["B: 34%", "B: 34%"]],[28,:n,nil,["C: 28%", "C: 28%"]]]]), [["Stock A in the two methods: 0.5 and 0.2", "A: 0.5 and 0.2"],:a], [["Money for each method: 0.6 and 0.4", "Methods: 0.6, 0.4"],:o])
  end

end
