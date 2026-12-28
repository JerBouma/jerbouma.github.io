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

  DRAWINGS["portfolio-optimization/absolute-angular-codependence"] = lambda do |d|
    d.plot(["Codependence for each correlation","Codependence"],[-1.05,1.05],[0,1.14],[[:line,[[-1,1],[0,0],[1,1]],:m],[:line,[[-0.97,0],[-0.97,0.97]],:a,true],[:dot,-0.97,0.97,:a],[:text,-0.86,1.0,["Correlation of -0.97: 0.97","-0.97 gives 0.97"],:a,:start],[:text,0,0.28,["No relation: 0","None: 0"],:m]],:ticks=>[[-0.97,"-0.97"],[0,"0"],[1,"1"]])
  end

  DRAWINGS["portfolio-optimization/average-drawdown-contribution"] = lambda do |d|
    d.given(d.signed(["Fall of Stock A since the last high of the mix (points)","Fall of A since the high"],[0,-18,-9,0,-25,-11,-5,-14,0,0],:a,:labels=>YEARS,:levels=>[[-8.2,:m,nil]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 8.2","For its weight: 8.2"],:a])
  end

  DRAWINGS["portfolio-optimization/bayes-stein-shrinkage"] = lambda do |d|
    d.given(d.plot(["Average return, and what is left after shrinking (%)","Before and after shrinking (%)"],[0,1],[0.7,3.7],[[:level,1.16,:o,nil],[:line,[[0,3.1],[1,1.37]],:n],[:line,[[0,1.6],[1,1.2]],:n],[:line,[[0,2.2],[1,1.27]],:n],[:dot,0,3.1,:a,["Stock A: 3.1%","A: 3.1%"],:upright],[:dot,0,1.6,:a,["Stock B: 1.6%","B: 1.6%"],:down],[:dot,0,2.2,:a,["Stock C: 2.2%","C: 2.2%"],:upright],[:dot,1,1.37,:m],[:text,1,1.8,["Stock A: 1.37%","A: 1.37%"],:m,:end],[:dot,1,1.2,:m],[:dot,1,1.27,:m],[:text,1,0.92,["Lowest-risk mix: 1.16%","Lowest risk: 1.16%"],:o,:end]],:left=>d.s(36,26)), [["Pull: 0.89","Pull: 0.89"],:v], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/black-litterman"] = lambda do |d|
    d.given(d.ruler(["Expected return of Stock A","Expected return of Stock A"],6,11,[[7,:a,["Implied by the market: 7%","Market: 7%"]],[10,:o,["Own view: 10%","View: 10%"]],[8.5,:m,["Result: 8.5%","Result: 8.5%"],:down]],:spans=>[[7,8.5,:w,["Halfway","Half"]]]), [["Weight of the view: 0.5","Weight of the view: 0.5"],:v])
  end

  DRAWINGS["portfolio-optimization/brinson-attribution"] = lambda do |d|
    d.given(d.plot(["Weight of the sector across, its return up (%)","Weight across, return up (%)"],[0,34],[-2.4,11.5],[[:fill,[[0,0],[20,0],[20,5],[0,5]],:n],[:fill,[[0,5],[20,5],[20,10],[0,10]],:e],[:fill,[[20,-1],[30,-1],[30,5],[20,5]],:a],[:level,-1,:v,nil],[:text,10,7,["Selection: 1%","Selection"],:t],[:text,25,1.6,["Allocation: 0.6%","Alloc."],:t],[:text,10,2,["The benchmark","Benchmark"],:t]],:ticks=>[[20,"20%"],[30,"30%"]]), [["Weight in the portfolio: 30%","Weight: 30%"],:a], [["In the benchmark: 20%","Benchmark: 20%"],:o], [["Return in the portfolio: 10%","Return: 10%"],:e], [["In the benchmark: 5%","Benchmark: 5%"],:g], [["Whole benchmark: -1%","Whole: -1%"],:v])
  end

  DRAWINGS["portfolio-optimization/capm-expected-return"] = lambda do |d|
    d.given(d.plot(["Expected return for each beta (%)","Expected return (%)"],[0,1.6],[-1.4,9.6],[[:line,[[0,1],[1.6,9]],:m],[:dot,0,1,:g,["Risk free rate: 1%","Risk free: 1%"],:downright],[:dot,1,6,:a,["The market: 6%","Market: 6%"],:upleft],[:line,[[1.2,0],[1.2,7]],:o,true],[:dot,1.2,7,:o,["The stock: 7%","Stock: 7%"],:downright]],:ticks=>[[0,"0"],[1,"1"]],:xname=>nil), [["Beta: 1.2","Beta: 1.2"],:o], [["Market: 0.5% a month","Market: 0.5% a month"],:a], [["12 months","12 months"],:v])
  end

  DRAWINGS["portfolio-optimization/centroid-expected-return"] = lambda do |d|
    d.given(d.plot(["Place of each stock on a normal curve, by its rank","Place by rank"],[-3,3],[0,1.2],[[:line,d.bell(0,1),:m],*[-1.034,-0.3,0.3,1.034].map{|c|[:line,[[c,0],[c,Math.exp(-c*c/2)]],:a,true]},[:dots,[-1.034,-0.3,0.3,1.034].map{|c|[c,Math.exp(-c*c/2)]},:a],[:text,1.2,0.68,["Best: 1.034","Best: 1.03"],:a,:start],[:text,-1.2,0.68,["Worst: -1.034","Worst: -1.03"],:a,:end]],:ticks=>[[-1.034,"-1.03"],[1.034,"1.03"]]), [["Place of the best stock: 1.034","Best: 1.034"],:a], [["Volatility: 20%","Volatility: 20%"],:o])
  end

  DRAWINGS["portfolio-optimization/codependence-matrix"] = lambda do |d|
    d.plot(["Distance for each correlation","Distance"],[-1,1],[0,1.08],[[:line,(0..80).map{|i| r=-1+i/40.0; [r,Math.sqrt((1-r)/2)]},:m],[:line,[[0.966,0],[0.966,0.13]],:a,true],[:dot,0.966,0.13,:a,["Correlation: 0.966","0.966"],:left],[:dot,0,0.707,:m,["No relation: 0.71","None: 0.71"],:upright],[:text,-0.98,0.82,["Opposite: 1","Opposite: 1"],:m,:start]],:ticks=>[[-1,"-1"],[0,"0"],[1,"1"]])
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-contribution"] = lambda do |d|
    d.given(d.plot(["Return of Stock A added up (%)","Return of A added up (%)"],[0,10],[-12,36],[[:line,[0,12,-6,3,25,0,14,20,11,28,31].each_with_index.map{|v,i|[i,v]},:m],[:line,[[1,12],[2,12]],:a,true],[:line,[[4,25],[5,25]],:a,true],[:gap,2,-6,12,:a,["18","18"],:right],[:gap,5,0,25,:a,["25","25"],:right]],:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 21.5","For its weight: 21.5"],:a])
  end

  DRAWINGS["portfolio-optimization/conditional-drawdown-at-risk-parity"] = lambda do |d|
    d.given(d.plot(["Return of the mix added up, and its highest point dashed (%)","Return added up (%)"],[0,10],[-7,24],[[:line,[[0,0],[1,5.9],[2,5.9],[3,5.9],[4,11.9],[5,11.9],[6,11.9],[7,13],[8,13],[9,18],[10,19.5]],:n,true],[:line,[[0,0],[1,5.9],[2,-4.5],[3,-0.1],[4,11.9],[5,2.3],[6,10.2],[7,13],[8,8.7],[9,18],[10,19.5]],:m],[:gap,2,-4.5,5.9,:v,["10.3","10.3"],:right],[:gap,5,2.3,11.9,:v,["9.6","9.6"],:right]],:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Average of the two falls: 9.98%","Average fall: 9.98%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-contribution"] = lambda do |d|
    d.given(d.signed(["Return of Stock A (%)","Return of Stock A (%)"],RA,[:n,:a,:n,:n,:a,:n,:n,:n,:n,:n],:labels=>YEARS), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 21.5","For its weight: 21.5"],:a])
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-parity"] = lambda do |d|
    d.given(d.pillars([["Year 2: a loss of 10.3%","Year 2: 10.3%"],:t,[[4.2,:a,nil,"4.2"],[6.1,:o,nil,"6.1"]]],[["Year 5: a loss of 9.6%","Year 5: 9.6%"],:t,[[5.8,:a,nil,"5.8"],[3.8,:o,nil,"3.8"]]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Average of the two: 9.98%","Average: 9.98%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/conditional-value-at-risk-range-parity"] = lambda do |d|
    d.given(d.stacked(["Return of the mix in each year, by stock (points)","Return of the mix, by stock"],[[3.14,2.95,false,"1"],[-4.7,-5.91,true,"2"],[2.35,2.22,false,"3"],[5.75,6.65,true,"4"],[-6.53,-3.69,true,"5"],[3.66,4.43,false,"6"],[1.57,1.48,false,"7"],[-2.35,-2.22,false,"8"],[4.44,5.17,true,"9"],[0.78,0.74,false,"10"]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Range: 21.4%","Range: 21.4%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/coskewness-matrix"] = lambda do |d|
    d.given(d.signed(["Distance from the average, to the third power (thousands)","Distance to the third power"],[0.7,-9.4,0.2,6.8,-22.2,1.3,0,-1.8,2.7,0],[:a,:a,:a,:a,:a,:a,:a,:a,:a,:a],:labels=>YEARS), [["Their average: -2,169","Average: -2,169"],:a], [["Spread of Stock A: 14.74, three times","Spread: 14.74, 3 times"],:o])
  end

  DRAWINGS["portfolio-optimization/covariance-estimate"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:level,1.6,:o,["Average of Stock B: 1.6","1.6"],:start],[:at,3.1,:a,nil],[:dots,[[12,4],[-18,-8],[9,3],[22,9],[-25,-5],[14,6],[6,2],[-9,-3],[17,7],[3,1]],:m],[:line,[[22,1.6],[22,9]],:o],[:line,[[3.1,9],[22,9]],:a]],:ticks=>[[-25,"-25"],[3.1,["Average of Stock A: 3.1","3.1"]],[20,"20"]],:xname=>nil), [["Year 4, Stock A: 18.9 above average","Year 4, A: +18.9"],:a], [["Stock B: 7.4 above","B: +7.4"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/critical-line-weights"] = lambda do |d|
    d.given(d.plot(["Weight of each stock for each target return (%)","Weight for each target (%)"],[4.32,8],[-5,108],[[:line,[[4.32,8],[6.4,60]],:v],[:line,[[4.32,92],[6.4,40]],:v],[:line,[[6.4,60],[8,60]],:o],[:line,[[6.4,40],[8,40]],:a],[:at,6.4,:m,nil],[:text,5.4,14,["Stock A","Stock A"],:v,:start],[:text,4.9,93,["Stock B","Stock B"],:v,:start],[:text,8,66,["Stock A: 60%, at its limit","A: 60%, its limit"],:o,:end],[:text,8,27,["Stock B: 40%","B: 40%"],:a,:end]],:ticks=>[[4.32,"4.3"],[6.4,["Corner: 6.4","6.4"]],[8,"8"]]), [["At a limit: 60%","At a limit: 60%"],:o], [["Free: 40%","Free: 40%"],:a])
  end

  DRAWINGS["portfolio-optimization/denoised-and-detoned-covariance"] = lambda do |d|
    d.given(d.signed(["Correlation of Stock A and Stock B","Correlation of A and B"],[0.808,0.917,-0.109],[:m,:n,:a],:labels=>[d.s("Without noise","No noise"),d.s("Common pattern","Common"),d.s("What is left","Left")]), [["Left for the pair: -0.109","Left: -0.109"],:a], [["On the diagonal: 0.179","Diagonal: 0.179"],:o], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/denoised-covariance"] = lambda do |d|
    d.given(d.signed(["Strength of the three patterns in the returns","Strength of the patterns"],[2.42,0.54,0.29,0.03,0.29],[:m,:n,:m,:n,:m],:labels=>[d.s("First, kept","1st"),d.s("Second","2nd"),"After",d.s("Third","3rd"),"After"],:levels=>[[2.4,:e,nil]],:notes=>[[1.0,2.1,["Noise reaches up to 2.40","Noise: up to 2.40"],:e,:end]]), [["Cleaned correlation: 0.808","Cleaned: 0.808"],:a], [["On the diagonal: 1.096","Diagonal: 1.096"],:o], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/detoned-correlation"] = lambda do |d|
    d.given(d.rows(0.736,[["Correlation of Stock A and Stock C: 0.571","Correlation of A and C: 0.571"],:m,[[0.571,:m,nil,"0.571"]]],[["Explained by what all stocks share: 0.736","Shared by all: 0.736"],:t,[[0.571,:n,nil,""],[0.165,:a,nil,["0.164 too much","0.164"]]]]), [["Left for the pair: -0.164","Left: -0.164"],:a], [["Left for Stock A: 0.083","Stock A: 0.083"],:o], [["For Stock C: 0.410","Stock C: 0.410"],:v])
  end

  DRAWINGS["portfolio-optimization/detoned-covariance"] = lambda do |d|
    d.given(d.flow([0.966,:m,["Correlation","Total"]],[-0.917,:n,["Moves with the whole market","Market"]],[nil,:a,["What is left","Left"]]), [["Left for the pair: 0.049","Left: 0.049"],:a], [["On the diagonal: 0.083","Diagonal: 0.083"],:o], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/discrete-allocation"] = lambda do |d|
    d.given(d.rows(400,[["Target for Stock A: 400","Target for Stock A: 400"],:g,[[400,:g,nil,"400"]]],[["What it buys: one share, and cash","One share, and cash"],:t,[[300,:a,nil,["One share: 300","1 share: 300"]],[100,:o,nil,["Cash: 100","100"]]]]), [["To invest: 1,000","To invest: 1,000"],:m])
  end

  DRAWINGS["portfolio-optimization/distance-correlation"] = lambda do |d|
    d.given(d.plot(["Y, the square of X, up","Y, the square of X, up"],[-6.6,6.6],[-3,47],[[:line,->(x){x*x},:b],[:line,[[-6.6,12.4],[6.6,12.2]],:m,true],[:dots,[[-6,36],[-4,16],[-3,9],[-1,1],[0,0],[1,1],[2,4],[3,9],[4,16],[6,36]],:a],[:text,0,17,["A straight line finds nothing","No straight line"],:m]],:ticks=>[[-6,"-6"],[0,"0"],[6,"6"]],:xname=>["X (%)","X (%)"]), [["X and Y together: 6.97","Together: 6.97"],:a], [["X with itself: 6.50","X: 6.50"],:o], [["Y with itself: 96.5","Y: 96.5"],:v])
  end

  DRAWINGS["portfolio-optimization/efficient-frontier"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk (%)","Return for each risk (%)"],[6,21],[3.6,8.6],[[:line,FRONTIER,:m],[:dot,7.84,4.32,:m,["Lowest risk","Lowest risk"],:right],[:dot,11.49,6,:o,["Half in each stock","Half in each"],:upleft],[:dot,20,8,:m,["Only Stock A","Only A"],:down]],:ticks=>[[8,"8"],[11.49,"11.5"],[20,"20"]],:xname=>nil), [["Weights: 0.5 and 0.5","Weights: 0.5, 0.5"],:o], [["Variances: 400 and 64, covariance: 32","Variances: 400, 64, cov. 32"],:a])
  end

  DRAWINGS["portfolio-optimization/expected-returns-estimate"] = lambda do |d|
    d.signed(["Expected return of Stock A (%)","Expected return of Stock A"],[3.1,2.0,4.9],[:a,:o,:v],:labels=>[d.s("Average","Average"),d.s("Compounded","Compound"),d.s("Recent years weigh more","Recent")],:unit=>"%")
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-covariance"] = lambda do |d|
    d.given(d.signed(["Weight of each year (%)","Weight of each year (%)"],[0.4,0.7,1.1,1.9,3.1,5.2,8.7,14.5,24.1,40.2],:g,:labels=>YEARS), [["Year 9, Stock A: 12.1 above average","Year 9, A: +12.1"],:a], [["Stock B: 4.8 above","B: +4.8"],:o], [["Weight: 0.241","Weight: 0.241"],:g])
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-geometric-mean"] = lambda do |d|
    d.given(d.plot(["Return after each month (%)","Return after each month (%)"],[0,12],[0,46],[[:line,->(x){3*x},:m,true],[:line,->(x){100*(1.03**x-1)},:a],[:dot,12,42.6,:a,"42.6",:right],[:dot,12,36,:m,"36",:right],[:text,7,29,["With compounding","Compounded"],:a,:end],[:text,8,17,["Added up","Added up"],:m,:start]],:right=>50,:ticks=>[[0,["Start","Start"]],[6,["6 months","6"]],[12,["12 months","12"]]]), [["Weighted average: 3% a month","Average: 3% a month"],:a], [["12 months in a year","12 months"],:g])
  end

  DRAWINGS["portfolio-optimization/exponentially-weighted-mean"] = lambda do |d|
    d.given(d.signed(["Weight times return, for each year (points)","Weight times return"],[0,-0.1,0.1,0.4,-0.8,0.7,0.5,-1.3,4.1,1.2],%i[n n n n n b b a a a],:labels=>YEARS), [["All years together: 4.9%","Together: 4.9%"],:a], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/factor-attribution"] = lambda do |d|
    d.given(d.flow([3.0,:v,["Market","Market"]],[0.4,:n,["Size","Size"]],[0.2,:n,["Value","Value"]],[0.5,:n,["The stocks themselves","Specific"]],[nil,:m,["Portfolio","Total"]]), [["Exposure to the market: 1.2","Exposure: 1.2"],:a], [["Return of the market: 2.5%","Market: 2.5%"],:o])
  end

  DRAWINGS["portfolio-optimization/factor-model-covariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock A, up (%)","Return of Stock A, up (%)"],[-12,15],[-30,30],[[:line,->(x){3.1+1.983*(x-2.3)},:a],[:dots,[[7,12],[-4.67,-18],[2.67,9],[13,22],[-10.33,-25],[7.67,14],[3,6],[-4.67,-9],[10,17],[2.67,3]],:m],[:text,3,-14,["Slope: 1.98","Slope: 1.98"],:a,:start]],:ticks=>[[-10,"-10"],[0,"0"],[10,"10"]],:xname=>["Return of the market (%)","Market (%)"]), [["Stock A moves 1.98 times the market","A: 1.98"],:a], [["Stock C: 0.33 times","C: 0.33"],:v], [["Variance of the market: 60.0","Market: 60.0"],:o], [["Shared by the two outside it: 0","Outside it: 0"],:g])
  end

  DRAWINGS["portfolio-optimization/fixed-shrinkage"] = lambda do |d|
    d.given(d.rows(200,[["Variance of Stock A: 198.2","Variance of A: 198.2"],:t,[[173.8,:a,nil,"173.8"],[24.4,:o,nil,"24.4"]]],[["Variance of Stock B: 45.9","Variance of B: 45.9"],:t,[[21.5,:a,nil,d.s("21.5","")],[24.4,:o,nil,"24.4"]]],[["Covariance: 59.0","Covariance: 59.0"],:t,[[59.0,:a,nil,"59"]]],:high=>d.s(46,42)), [["80% of the sample","80% of the sample"],:a], [["20% of the average variance, 122.1","20% of 122.1"],:o], [["Shrinkage: 0.2","Shrinkage: 0.2"],:v], [["On the diagonal: 1","Diagonal: 1"],:g])
  end

  DRAWINGS["portfolio-optimization/geodesic-shrinkage"] = lambda do |d|
    d.given(d.signed(["Strength of the two patterns, before and after","Strength of the patterns"],[242.5,172.0,1.6,14.1],[:a,:m,:a,:m],:labels=>[d.s("First pattern","First"),"After",d.s("Second pattern","Second"),"After"],:levels=>[[122.1,:o,["Target: 122.1","Target: 122.1"],:end]]), [["Shrinkage: 0.5","Shrinkage: 0.5"],:v], [["Direction of each pattern, unchanged","Directions: unchanged"],:g])
  end

  DRAWINGS["portfolio-optimization/geometric-mean"] = lambda do |d|
    d.given(d.plot(["Growth of 100 in Stock A","Growth of 100 in Stock A"],[0,10],[84,140],[[:line,->(x){100*1.031**x},:m,true],[:line,[100,112,91.8,100.1,122.1,91.6,104.4,110.7,100.7,117.9,121.4].each_with_index.map{|v,i|[i,v]},:a],[:dot,10,121.4,:a,"121.4",:right],[:dot,10,135.7,:m,"135.7",:right],[:text,6.2,130,["3.1% every year","3.1% a year"],:m,:end]],:right=>54,:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]]), [["Growth: 1.214","Growth: 1.214"],:a], [["10 years","10 years"],:o], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/gerber-covariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[-27,-5],[24,-5],[24,5],[-27,5]],:n],[:fill,[[-5,-9.5],[5,-9.5],[5,10.5],[-5,10.5]],:n],[:dots,[[12,4],[9,3],[-25,-5],[6,2],[-9,-3],[3,1]],:m],[:dots,[[-18,-8],[22,9],[14,6],[17,7]],:a],[:text,-26,7,["Outside both bands: counts","Outside: counts"],:a,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Gerber statistic: 0.44","Gerber: 0.44"],:a], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/gerber-statistic"] = lambda do |d|
    d.given(d.rows(10,[["Ten years, by how the two stocks moved","Ten years"],:g,[[1,:a,nil,"",4],[1,:n,nil,"",5],[1,:m,nil,"",1]]]), [["Both moved a lot, in the same direction: 4","Same direction: 4"],:a], [["In opposite directions: 0","Opposite: 0"],:o], [["Only one moved a lot: 5","Only one: 5"],:m], [["Neither did: 1","Neither: 1"],:m], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-contribution"] = lambda do |d|
    d.given(d.slope_at(["Average gap between two years, for each weight of Stock A","Average gap for each weight"],[0.0,1.0],->(x){m=RA.zip(RB).map{|a,b| a*x+b*0.4}; m.sum{|p| m.sum{|q| (p-q).abs}}/90.0},0.6,["Slope: 18.1","Slope: 18.1"],:a,:ticks=>[[0,"0"],[0.6,["Weight: 0.6","0.6"]],[1,"1"]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 18.07","For its weight: 18.07"],:a])
  end

  DRAWINGS["portfolio-optimization/gini-mean-difference-risk-parity"] = lambda do |d|
    d.given(d.plot(["Returns of the mix, from the worst year to the best (%)","Returns, worst to best (%)"],[1,10],[-13,16],[[:line,[[1,-10.7],[10,-10.7]],:n,true],[:gap,10,-10.7,12.5,:v,nil],[:text,9.8,-6,["Largest gap: 23.2","23.2"],:v,:end],[:dots,[-10.7,-10.4,-4.6,1.5,3.1,4.6,6.1,8.1,9.7,12.5].each_with_index.map{|v,i|[i+1,v]},:m]],:zero=>true,:right=>8,:ticks=>[[1,["Worst","Worst"]],[10,["Best","Best"]]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Average gap: 9.50%","Average gap: 9.50%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/growth-optimal-kelly"] = lambda do |d|
    d.given(d.plot(["Growth a year for each share in the stock (%)","Growth a year (%)"],[0,2.6],[0,5],[[:line,->(f){1+5*f-2*f*f},:m],[:line,[[1.25,0],[1.25,4.125]],:v,true],[:dot,1.25,4.125,:v,["Fastest: 4.1%","Fastest: 4.1%"],:up],[:dot,0,1,:g,["Only cash: 1%","Cash: 1%"],:downright]],:ticks=>[[0,"0%"],[1.25,"125%"],[2.25,"225%"]]), [["Return of the stock: 6%","Return: 6%"],:a], [["Rate on cash: 1%","Cash: 1%"],:g], [["Volatility: 20%","Volatility: 20%"],:o])
  end

  DRAWINGS["portfolio-optimization/hierarchical-equal-risk-contribution-herc"] = lambda do |d|
    d.rows(100,[["First split: the group of A and B, and Stock C","First: A and B, and C"],:t,[[50,:n,nil,["A and B: 50%","A and B: 50%"]],[50,:g,nil,["Stock C: 50%","C: 50%"]]]],[["Second split: inside the group","Second: inside the group"],:t,[[25,:a,nil,["Stock A: 25%","A: 25%"]],[25,:o,nil,["Stock B: 25%","B: 25%"]],[50,:n,nil,""]]])
  end

  DRAWINGS["portfolio-optimization/historical-mean"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%)","Return of Stock A (%)"],RA,:a,:labels=>YEARS,:levels=>[[3.1,:m,nil]]), [["All returns together: 31%","Together: 31%"],:a], [["10 years","10 years"],:o], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/inverse-volatility"] = lambda do |d|
    d.given(d.areas(["Weight across, volatility up","Weight across, volatility up"],[28.6,20,:a,["20%","20%"],["28.6% in Stock A","28.6% A"],:m],[71.4,8,:o,["8%","8%"],["71.4% in Stock B","71.4% in B"],:m]), [["Volatility of Stock A: 20%","Volatility of A: 20%"],:a], [["Of Stock B: 8%","Of B: 8%"],:o])
  end

  DRAWINGS["portfolio-optimization/james-stein-shrinkage"] = lambda do |d|
    d.given(d.ruler(["Average return, with the result below (%)","Average, result below (%)"],1.2,3.5,[[1.6,:a,["Stock B: 1.6","B: 1.6"]],[2.2,:a,["Stock C: 2.2","C: 2.2"]],[3.1,:a,["Stock A: 3.1","A: 3.1"]],[1.95,:m,"1.95",:down],[2.7,:m,"2.7",:down],[2.3,:o,["2.3","2.3"],:down]]), [["Average of the three: 2.3%","Average of all: 2.3%"],:o], [["Pull: 0.5","Pull: 0.5"],:v], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/kendall-rank-correlation"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:line,[[-25,-5],[-18,-8]],:o],[:line,[[14,6],[22,9]],:a],[:dots,[[12,4],[-18,-8],[9,3],[22,9],[-25,-5],[14,6],[6,2],[-9,-3],[17,7],[3,1]],:m],[:text,-15.5,-8,["The one pair in opposite order","Opposite order"],:o,:start],[:text,13.4,8.4,["Same order","Same order"],:a,:end]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Same order: 44 pairs","Same order: 44"],:a], [["Opposite order: 1","Opposite: 1"],:o], [["All pairs: 45","All pairs: 45"],:g], [["Ties: 0","Ties: 0"],:v])
  end

  DRAWINGS["portfolio-optimization/kurtosis-contribution"] = lambda do |d|
    d.given(d.signed(["Distance of the mix from its average, to the fourth power (thousands)","Distance to the fourth power"],[1.6,74.1,0.3,41.8,144.6,4.7,0,6.9,12.2,0],:a,:labels=>YEARS), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 464","For its weight: 464"],:a])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-constant-correlation-shrinkage"] = lambda do |d|
    d.given(d.ruler(["Covariance of Stock A and Stock B","Covariance of A and B"],48,80,[[53.7,:o,["Target: 53.7","Target: 53.7"]],[73.7,:a,["Sample: 73.7","Sample: 73.7"]],[62.3,:m,["Result: 62.3","Result: 62.3"],:down]],:spans=>[[62.3,73.7,:w,["57% of the way","57%"]]]), [["Shrinkage: 0.57","Shrinkage: 0.57"],:v])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-shrinkage"] = lambda do |d|
    d.given(d.plot(["Covariance for each amount of shrinkage","Covariance"],[0,1],[-4,86],[[:line,[[0,73.7],[1,0]],:m],[:line,[[0.231,-4],[0.231,56.7]],:v,true],[:dot,0,73.7,:a,["Sample: 73.7","Sample: 73.7"],:upright],[:dot,1,0,:o],[:text,1,14,["Target: 0","Target: 0"],:o,:end],[:dot,0.231,56.7,:m,["Result: 56.7","56.7"],:upright]],:ticks=>[[0,"0%"],[0.231,["Shrinkage: 23%","23%"]],[1,"100%"]]), [["Shrinkage: 0.231","Shrinkage: 0.231"],:v])
  end

  DRAWINGS["portfolio-optimization/look-through-exposure"] = lambda do |d|
    d.given(d.areas(["Weight across, share in technology up","Weight across, technology up"],[50,20,:a,["Adds 10%","Adds 10%"],["50% in a fund","50% in a fund"],:o],[50,60,:a,["Adds 30%","Adds 30%"],["50% in one stock","50% in a stock"],:o]), [["Weights: 50% and 50%","Weights: 50%, 50%"],:o], [["Shares in technology: 20% and 60%","Technology: 20%, 60%"],:a])
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-contribution"] = lambda do |d|
    d.given(d.flow([18,:a,["Year 2","Year 2"]],[25,:a,["Year 5","Year 5"]],[9,:a,["Year 8","Year 8"]],[nil,:m,["Together","Together"]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 5.2","For its weight: 5.2"],:a])
  end

  DRAWINGS["portfolio-optimization/lower-partial-moment-risk-parity"] = lambda do |d|
    d.given(d.rows(10.4,[["Loss in year 2: 10.4","Year 2: 10.4"],:t,[[4.2,:a,nil,"4.2"],[6.1,:o,nil,"6.1"]]],[["Loss in year 5: 9.7","Year 5: 9.7"],:t,[[5.9,:a,nil,"5.9"],[3.8,:o,nil,"3.8"]]],[["Loss in year 8: 4.4","Year 8: 4.4"],:t,[[2.1,:a,nil,"2.1"],[2.3,:o,nil,"2.3"]]],:high=>d.s(40,36)), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Average shortfall: 2.45%","Shortfall: 2.45%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/lower-tail-dependence"] = lambda do |d|
    d.given(d.plot(["Return of Stock C, up (%)","Return of Stock C, up (%)"],[-9.5,10],[-5.5,9.5],[[:fill,[[-9.5,-5.5],[-1,-5.5],[-1,9.5],[-9.5,9.5]],:o],[:fill,[[-9.5,-5.5],[10,-5.5],[10,0],[-9.5,0]],:n],[:dots,[[4,5],[3,-4],[9,8],[6,3],[2,1],[7,6],[1,4]],:m],[:dots,[[-8,2]],:o],[:dots,[[-5,-1],[-3,-2]],:a],[:text,-9.2,7.6,["Worst years of Stock B","Worst of B"],:o,:start],[:text,9.7,-4.6,["Worst years of Stock C","Worst of C"],:m,:end]],:ticks=>[[-8,"-8"],[0,"0"],[8,"8"]],:xname=>["Return of Stock B (%)","Return of B (%)"]), [["Bad for both: 2 years","Bad for both: 2"],:a], [["Bad for Stock B: 3 years","Bad for B: 3"],:o])
  end

  DRAWINGS["portfolio-optimization/maximum-diversification"] = lambda do |d|
    d.pillars([["Weighted volatility of the stocks: 11.43%","Stocks: 11.43%"],:a,[[5.71,:a,nil,["Stock A: 5.71%","A: 5.71%"]],[5.72,:b,nil,["Stock B: 5.71%","B: 5.71%"]]]],[["Volatility of the mix: 8.85%","The mix: 8.85%"],:o,[[8.85,:o,nil,"8.85%"],[2.58,:n,nil,"2.58%"]]],:note=>["Spread away","Gone"],:note_at=>10.2,:note_tone=>:m)
  end

  DRAWINGS["portfolio-optimization/maximum-drawdown-contribution"] = lambda do |d|
    d.given(d.plot(["Fall from the highest point in year 4 (points)","Fall from year 4 (points)"],[0,1],[-28,2],[[:line,[[0,0],[1,-25]],:a],[:line,[[0,0],[1,-17]],:m],[:line,[[0,0],[1,-5]],:n],[:dot,1,-25,:a,["Stock A: 25","A: 25"],:right],[:dot,1,-17,:m,["The mix: 17","Mix: 17"],:right],[:dot,1,-5,:n,["Stock B: 5","B: 5"],:right]],:right=>d.s(110,72),:zero=>true,:ticks=>[[0,["Year 4","Year 4"]],[1,["Year 5","Year 5"]]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 25","For its weight: 25"],:a])
  end

  DRAWINGS["portfolio-optimization/maximum-omega-ratio"] = lambda do |d|
    d.given(d.signed(["Yearly return of Stock A (%)","Return of Stock A (%)"],RA,RA.map{|v| v>0 ? :a : :o},:labels=>YEARS), [["Gains together: 83","Gains: 83"],:a], [["Losses together: 52","Losses: 52"],:o])
  end

  DRAWINGS["portfolio-optimization/maximum-sharpe-ratio"] = lambda do |d|
    d.given(d.plot(["Return for each level of risk (%)","Return for each risk (%)"],[0,21],[-1.2,9.6],[[:line,FRONTIER,:m],[:line,[[0,1],[17,8.963]],:v,true],[:dot,0,1,:g,["Risk free: 1%","1%"],:downright],[:dot,8.67,5.06,:v,["Best mix","Best mix"],:upleft],[:dot,20,8,:n,["Only Stock A","Only A"],:down],[:dot,8,4,:n,["Only Stock B","Only B"],:down]],:ticks=>[[0,"0"],[8.67,"8.7"],[20,"20"]],:xname=>nil), [["Return: 5.06%","Return: 5.06%"],:a], [["Risk free rate: 1%","Risk free: 1%"],:g], [["Volatility: 8.67%","Volatility: 8.67%"],:o])
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-contribution"] = lambda do |d|
    d.given(d.signed(["Distance of Stock A from its average (points)","Distance of Stock A"],[8.9,21.1,5.9,18.9,28.1,10.9,2.9,12.1,13.9,0.1],:a,:labels=>YEARS,:levels=>[[12.28,:m,nil]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 12.28","For its weight: 12.28"],:a])
  end

  DRAWINGS["portfolio-optimization/mean-absolute-deviation-risk-parity"] = lambda do |d|
    d.given(d.stacked(["Distance of each year from the average (points)","Distance from the average"],[[2.3,1.78,true,"1"],[5.45,7.12,true,"2"],[1.53,1.04,true,"3"],[4.89,5.49,true,"4"],[7.26,4.89,true,"5"],[2.82,3.26,true,"6"],[0.75,0.3,true,"7"],[3.13,3.41,true,"8"],[3.59,4.0,true,"9"],[0.03,0.44,true,"10"]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Average distance: 6.35%","Average distance: 6.35%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-average-drawdown-optimization"] = lambda do |d|
    d.given(d.signed(["Distance below the highest point so far (points)","Below the highest point"],FELL,:a,:labels=>YEARS,:levels=>[[5.48,:m,nil]]), [["All distances: 54.8","All: 54.8"],:a], [["Average: 5.5","Average: 5.5"],:m], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-drawdown-at-risk-optimization"] = lambda do |d|
    d.given(d.plot(["Return added up, and its highest point dashed (%)","Return added up (%)"],[0,10],[-8,28],[[:line,TOPS.each_with_index.map{|v,i|[i,v]},:n,true],[:line,ADDED.each_with_index.map{|v,i|[i,v]},:m],[:gap,2,-5.2,8.8,:o,["14","14"],:right],[:gap,5,1.2,18.2,:a,["17","17"],:right]],:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]]), [["Edge of the tail: 14","Edge: 14"],:o], [["Beyond it: 3","Beyond: 3"],:a], [["Tail: 0.2 of the years","Tail: 0.2"],:v], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-optimization"] = lambda do |d|
    d.given(d.signed(["Losses from the largest to the smallest (%)","Losses, largest first (%)"],[17,14,6.6],[:a,:o,:n],:labels=>[d.s("Year 5","Year 5"),d.s("Year 2","Year 2"),d.s("Year 8","Year 8")],:levels=>[[14,:o,["Loss at the edge of the tail: 14%","Edge: 14%"]]]), [["Beyond the edge: 3","Beyond: 3"],:a], [["Tail: 0.2 of the years","Tail: 0.2"],:v], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-conditional-value-at-risk-range-optimization"] = lambda do |d|
    d.signed(["Return of the mix (%)","Return of the mix (%)"],MIXED,[:n,:o,:n,:a,:o,:n,:n,:n,:a,:n],:labels=>YEARS,:levels=>[[14.9,:a,["Best two: 14.9%","Best two: 14.9%"],:start],[-15.5,:o,["Worst two: -15.5%","Worst two: -15.5%"],:end]])
  end

  DRAWINGS["portfolio-optimization/mean-gini-mean-difference-optimization"] = lambda do |d|
    d.given(d.signed(["Returns of the mix, from the worst year to the best (%)","Returns, worst to best (%)"],MIXED.sort,[:a,:n,:n,:n,:n,:n,:n,:n,:n,:o]), [["One year: 16.8%","One year: 16.8%"],:o], [["Another year: -17%","Another: -17%"],:a], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-lower-partial-moment-optimization"] = lambda do |d|
    d.given(d.flow([14,:a,["Loss in year 2","Year 2"]],[17,:a,["Loss in year 5","Year 5"]],[6.6,:a,["Loss in year 8","Year 8"]],[nil,:m,["Together","Together"]]), [["Measured from: 0%","From: 0%"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-maximum-drawdown-optimization"] = lambda do |d|
    d.plot(["Return of the mix added up (%)","Return added up (%)"],[0,10],[-8,28],[[:fill,[[4,-8],[5,-8],[5,1.2],[4,18.2]],:a],[:line,ADDED.each_with_index.map{|v,i|[i,v]},:m],[:line,[[4,18.2],[5,18.2]],:a,true],[:line,[[5,18.2],[5,1.2]],:a],[:text,5.15,20.5,["Largest fall: 17 points","Largest: 17"],:a,:start],[:dot,4,18.2,:m],[:dot,5,1.2,:m]],:ticks=>[[0,["Start","Start"]],[5,"5"],[10,["Year 10","10"]]])
  end

  DRAWINGS["portfolio-optimization/mean-range-optimization"] = lambda do |d|
    d.plot(["Return of the mix in each year (%)","Return of the mix (%)"],[1,10],[-22,22],[[:fill,[[1,-17],[10,-17],[10,16.8],[1,16.8]],:n],[:level,16.8,:a,["Best year: 16.8%","Best: 16.8%"]],[:level,-17,:o,["Worst year: -17%","Worst: -17%"]],[:line,MIXED.each_with_index.map{|v,i|[i+1,v]},:m],[:dot,4,16.8,:a],[:dot,5,-17,:o]],:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]])
  end

  DRAWINGS["portfolio-optimization/mean-risk-weights"] = lambda do |d|
    d.given(d.plot(["Return of the mix, and its distance to the average (%)","Return of the mix (%)"],[1,10],[-19,19],[[:level,2.5,:o,nil],*MIXED.each_with_index.map{|v,i|[:line,[[i+1,2.5],[i+1,v]],:b]},[:dots,MIXED.each_with_index.map{|v,i|[i+1,v]},:a]],:left=>8,:right=>8,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]]), [["Return in each year","Return"],:a], [["Average: 2.5%","Average: 2.5%"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-semideviation-optimization"] = lambda do |d|
    d.given(d.signed(["Return of the mix (%)","Return of the mix (%)"],MIXED,[:n,:a,:n,:n,:a,:n,:n,:a,:n,:a],:labels=>YEARS,:levels=>[[2.5,:o,nil]]), [["Years below the average","Below the average"],:a], [["Average: 2.5%","Average: 2.5%"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-optimization"] = lambda do |d|
    d.given(d.pillars([["The worst year: 17%","Worst year: 17%"],:a,[[17,:a,nil,"17%"]]],[["The two worst years: 15.5%","Two worst: 15.5%"],:a,[[15.5,:a,nil,"15.5%"]]]), [["Weights: 0.5 and 0.5","Weights: 0.5, 0.5"],:o])
  end

  DRAWINGS["portfolio-optimization/mean-tail-gini-range-optimization"] = lambda do |d|
    d.given(d.signed(["Average of the best and of the worst years (%)","Best and worst years (%)"],[16.8,14.9,-15.5,-17],[:a,:a,:v,:v],:labels=>[d.s("Best year","Best"),d.s("Two best years","Two best"),d.s("Two worst years","Two worst"),d.s("Worst year","Worst")]), [["Weights: 0.5 and 0.5","Weights: 0.5, 0.5"],:o])
  end

  DRAWINGS["portfolio-optimization/mean-ulcer-index-optimization"] = lambda do |d|
    d.given(d.plot(["Distance below the highest point so far (points)","Below the highest point"],[1,10],[-19,2],[[:fill,[*FELL.each_with_index.map{|v,i|[i+1,-v]}],:a],[:line,FELL.each_with_index.map{|v,i|[i+1,-v]},:a],[:text,2.4,-14,["Year 2: 14","14"],:a,:start],[:text,5.4,-17,["Year 5: 17","17"],:a,:start]],:zero=>true,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]]), [["Distances: 14, 7.4, 17, 6.2, 1.8 and 8.4","14, 7.4, 17, 6.2, 1.8, 8.4"],:a], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/mean-variance"] = lambda do |d|
    d.given(d.areas(["Share of the money across, expected return up","Share across, return up"],[50,8,:a,["Adds 4 points","Adds 4"],["Half in Stock A","Half in A"],:o],[50,4,:a,["Adds 2 points","Adds 2"],["Half in Stock B","Half in B"],:o]), [["Returns: 8% and 4%","Returns: 8%, 4%"],:a], [["Weights: 50% each","Weights: 50%"],:o], [["Volatility of the mix: 11.5%","Volatility: 11.5%"],:m])
  end

  DRAWINGS["portfolio-optimization/mean-worst-realization-optimization"] = lambda do |d|
    d.plot(["Return of the mix in each year (%)","Return of the mix (%)"],[1,10],[-21,20],[[:line,MIXED.each_with_index.map{|v,i|[i+1,v]},:m],[:dot,5,-17,:a,["Worst year: -17%","Worst: -17%"],:right]],:zero=>true,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]])
  end

  DRAWINGS["portfolio-optimization/minimum-covariance-determinant"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[1,-0.4],[1,2.4],[21,10.3],[24,10.3],[24,7.6],[4,-0.4]],:a],[:dots,[[12,4],[9,3],[22,9],[14,6],[6,2],[17,7],[3,1]],:a],[:dots,[[-18,-8],[-25,-5],[-9,-3]],:m],[:text,-26,5,["The seven closest years","Seven closest years"],:a,:start],[:text,-14,-8,["Left out","Left out"],:m,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Covariance of the years that are kept","Covariance of the kept years"],:a], [["Correction for the years left out","Correction"],:o])
  end

  DRAWINGS["portfolio-optimization/minimum-tracking-error"] = lambda do |d|
    d.plot(["Tracking error for each share of Stock A (%)","Tracking error (%)"],[0,1],[0,13.5],[[:line,->(x){(x-0.6).abs*20},:m],[:dot,0.6,0,:o],[:text,0.6,7.5,["The benchmark: 0%","Benchmark: 0%"],:o],[:dot,0.8,4,:a,["80% in Stock A: 4%","80%: 4%"],:upleft]],:ticks=>[[0,"0%"],[0.6,["60% in Stock A","60%"]],[1,"100%"]])
  end

  DRAWINGS["portfolio-optimization/minimum-variance"] = lambda do |d|
    d.plot(["Volatility of the mix for each share of Stock A (%)","Volatility of the mix (%)"],[0,1],[3.5,21],[[:line,RISK,:m],[:line,[[0.08,3.5],[0.08,7.84]],:o,true],[:dot,0.08,7.84,:o,["Lowest: 7.84%","Lowest: 7.84%"],:downright],[:dot,1,20,:a,["Only Stock A: 20%","Only A: 20%"],:upleft],[:dot,0,8,:v,["Only Stock B: 8%","B: 8%"],:upright]],:ticks=>[[0.08,["8%","8%"]],[0.5,"50%"],[1,"100%"]])
  end

  DRAWINGS["portfolio-optimization/mutual-information"] = lambda do |d|
    d.given(d.plot(["Y, the square of X, up","Y, the square of X, up"],[-6.6,6.6],[-3,42],[[:fill,[[-6.6,6],[-2,6],[-2,42],[-6.6,42]],:a],[:fill,[[-2,-3],[2.5,-3],[2.5,6],[-2,6]],:a],[:fill,[[2.5,6],[6.6,6],[6.6,42],[2.5,42]],:a],[:dots,[[-6,36],[-4,16],[-3,9],[-1,1],[0,0],[1,1],[2,4],[3,9],[4,16],[6,36]],:m],[:text,-2.2,37,["3 of 10","3 of 10"],:a,:end],[:text,0.25,10,["4 of 10","4 of 10"],:a],[:text,2.7,37,["3 of 10","3 of 10"],:a,:start]],:ticks=>[[-4.3,["X falls","Falls"]],[0.25,["X hardly moves","Flat"]],[4.5,["X rises","Rises"]]]), [["Chance of each group of X: 0.3, 0.4 and 0.3","X: 0.3, 0.4, 0.3"],:o], [["Of a large Y: 0.6, of a small Y: 0.4","Y: 0.6, 0.4"],:v])
  end

  DRAWINGS["portfolio-optimization/oracle-approximating-shrinkage"] = lambda do |d|
    d.given(d.signed(["Before and after shrinking","Before and after"],[217.3,182.0,26.8,62.2,73.7,46.4],[:a,:m,:a,:m,:a,:m],:labels=>[d.s("Variance of A","Var. A"),"After",d.s("Variance of B","Var. B"),"After",d.s("Covariance","Cov."),"After"],:levels=>[[122.1,:o,["Average variance: 122.1","Average: 122.1"]]]), [["Shrinkage: 0.371","Shrinkage: 0.371"],:v], [["On the diagonal: 1","Diagonal: 1"],:g])
  end

  DRAWINGS["portfolio-optimization/portfolio-risk-metrics"] = lambda do |d|
    d.given(d.plot(["Return of the mix in each year (%)","Return of the mix (%)"],[1,10],[-19,19],[[:fill,[[1,-8.9],[10,-8.9],[10,13.9],[1,13.9]],:o],[:level,2.5,:a,nil],[:dots,MIXED.each_with_index.map{|v,i|[i+1,v]},:m]],:left=>8,:right=>8,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]]), [["Average: 2.5%","Average: 2.5%"],:a], [["Standard deviation: 11.45%","Std. deviation: 11.45%"],:o], [["1 return a year","1 a year"],:g])
  end

  DRAWINGS["portfolio-optimization/random-matrix-statistics"] = lambda do |d|
    d.given(d.plot(["Eigenvalues that pure noise would give","Eigenvalues from pure noise"],[0,3],[0,1.25],[[:under,->(x){x<=0.2047||x>=2.3954 ? 0 : 3.3333/(2*Math::PI*x)*Math.sqrt((2.3954-x)*(x-0.2047))},0.2,2.4,:m],[:line,(0..80).map{|i| x=0.2047+2.1907*i/80; [x,3.3333/(2*Math::PI*x)*Math.sqrt([(2.3954-x)*(x-0.2047),0].max)]},:m],[:dot,2.42,0,:a],[:text,2.46,0.2,["2.42: a real pattern","2.42"],:a,:start],[:dots,[[0.03,0],[0.54,0]],:n]],:ticks=>[[0,"0"],[1,"1"],[2.4,["Upper edge: 2.40","2.40"]]]), [["Years for each stock: 10/3","10 years, 3 stocks"],:o], [["Variance: 1","Variance: 1"],:v])
  end

  DRAWINGS["portfolio-optimization/return-contributions"] = lambda do |d|
    d.rows(12,[["Return of the portfolio: 12%","Return: 12%"],:t,[[6,:a,nil,["Stock A: 6%","A: 6%"]],[6,:a,nil,["Stock B: 6%","B: 6%"]]]],[["Stock A: half of the money, up 12%","A: half of the money, up 12%"],:m,[[6,:a,nil,"6%"],[6,:n,nil,""]]],[["Stock B: half of the money, up 12%","B: half of the money, up 12%"],:m,[[6,:n,nil,""],[6,:a,nil,"6%"]]],:high=>d.s(40,36))
  end

  DRAWINGS["portfolio-optimization/risk-contributions"] = lambda do |d|
    d.given(d.areas(["Weight across, risk for each unit of weight up","Weight across, its risk up"],[60,15.5,:a,["Adds 9.3 points","Adds 9.3"],["60% in Stock A","60% in A"],:o],[40,5.34,:n,["Adds 2.1 points","Adds 2.1"],["40% in Stock B","40% in B"],:m]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 15.52","For its weight: 15.52"],:a])
  end

  DRAWINGS["portfolio-optimization/risk-parity"] = lambda do |d|
    d.given(d.pillars([["Share of the money","Money"],:t,[[26,:a,nil,["Stock A: 26%","26%"]],[74,:o,nil,["Stock B: 74%","74%"]]]],[["Share of the risk","Risk"],:t,[[50,:a,nil,["Stock A: 50%","50%"]],[50,:o,nil,["Stock B: 50%","50%"]]]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Volatility of the mix: 8.01%","Volatility: 8.01%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/semicovariance"] = lambda do |d|
    d.given(d.plot(["Return of Stock B, up (%)","Return of Stock B, up (%)"],[-27,24],[-9.5,10.5],[[:fill,[[0,0],[-18,0],[-18,-8],[0,-8]],:n],[:fill,[[0,0],[-25,0],[-25,-5],[0,-5]],:n],[:fill,[[0,0],[-9,0],[-9,-3],[0,-3]],:n],[:line,[[-27,0],[24,0]],:m],[:line,[[0,-9.5],[0,10.5]],:m],[:dots,[[12,4],[9,3],[22,9],[14,6],[6,2],[17,7],[3,1]],:n],[:dots,[[-18,-8],[-25,-5],[-9,-3]],:e],[:text,-26,5,["Only these three years count","Three years count"],:e,:start]],:ticks=>[[-25,"-25"],[0,"0"],[20,"20"]],:xname=>["Return of Stock A (%)","Return of Stock A (%)"]), [["Losses of Stock A: 18, 25 and 9","A: 18, 25, 9"],:a], [["Losses of Stock B: 8, 5 and 3","B: 8, 5, 3"],:o], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/semideviation-contribution"] = lambda do |d|
    d.given(d.areas(["Loss of the mix across, loss of Stock A up (%)","Loss of the mix across, of A up"],[14,18,:a,["18%","18%"],["Year 2: 14%","14%"],:m],[17,25,:a,["25%","25%"],["Year 5: 17%","17%"],:m],[6.6,9,:a,["9%","9%"],["Year 8: 6.6%","6.6%"],:m]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 10.13","For its weight: 10.13"],:a])
  end

  DRAWINGS["portfolio-optimization/semideviation-risk-parity"] = lambda do |d|
    d.given(d.stacked(["Return of the mix in each year, by stock (points)","Return of the mix, by stock"],[[2.83,3.06,false,"1"],[-4.24,-6.11,true,"2"],[2.12,2.29,false,"3"],[5.19,6.88,false,"4"],[-5.89,-3.82,true,"5"],[3.3,4.59,false,"6"],[1.41,1.53,false,"7"],[-2.12,-2.29,true,"8"],[4.01,5.35,false,"9"],[0.71,0.76,false,"10"]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Semideviation: 4.70%","Semideviation: 4.70%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/spearman-rank-correlation"] = lambda do |d|
    d.given(d.plot(["Rank of each year, for Stock A and for Stock B","Rank for Stock A and Stock B"],[0,1],[0.4,10.8],[*(3..10).map{|k|[:line,[[0,k],[1,k]],:n]},[:line,[[0,1],[1,2]],:e],[:line,[[0,2],[1,1]],:e],[:dots,(1..10).map{|k|[0,k]},:a],[:dots,(1..10).map{|k|[1,k]},:o]],:left=>8,:right=>8,:ticks=>[[0,["Stock A","Stock A"]],[1,["Stock B","Stock B"]]],:high=>d.s(210,190)), [["Ranks of Stock A","Ranks of A"],:a], [["Ranks of Stock B","Ranks of B"],:o], [["Two years trade places","Two trade places"],:e], [["10 years","10 years"],:g])
  end

  DRAWINGS["portfolio-optimization/spectral-denoised-covariance"] = lambda do |d|
    d.given(d.rows(3,[["The three patterns in the returns add up to 3","Three patterns, 3 together"],:t,[[2.42,:a,nil,["Kept: 2.42","Kept: 2.42"]],[0.54,:n,nil,"0.54"],[0.04,:n,nil,""]]],[["What is left of them","What is left"],:t,[[2.42,:a,nil,["2.42","2.42"]]]]), [["Left for the pair: 0.917","Left: 0.917"],:a], [["On the diagonal: 0.917","Diagonal: 0.917"],:o], [["Volatility of Stock A: 15.5%","A: 15.5%"],:v], [["Of Stock B: 5.46%","B: 5.46%"],:g])
  end

  DRAWINGS["portfolio-optimization/squared-angular-codependence"] = lambda do |d|
    d.plot(["Codependence for each correlation","Codependence"],[-1.05,1.05],[0,1.14],[[:line,->(x){x.abs>1 ? 1 : x*x},:m],[:dot,-0.97,0.941,:a],[:text,-0.86,0.96,["-0.97 squared: 0.94","-0.97: 0.94"],:a,:start],[:dot,0.3,0.09,:m],[:text,0.27,0.26,["0.3 squared: 0.09","0.3: 0.09"],:m,:end]],:ticks=>[[-0.97,"-0.97"],[0,"0"],[0.3,"0.3"],[1,"1"]])
  end

  DRAWINGS["portfolio-optimization/stress-test"] = lambda do |d|
    d.given(d.signed(["Effect on the portfolio (points)","Effect on the portfolio"],[-12,-4,0,-16],[:a,:a,:m,:n],:labels=>[d.s("60% in Stock A","60% in A"),d.s("40% in Stock B","40% in B"),"Cash",d.s("Portfolio","Together")]), [["Falls: -20% and -10%","Falls: -20%, -10%"],:a], [["Weights: 60% and 40%","Weights: 60%, 40%"],:o], [["Invested: 1","Invested: 1"],:g], [["Return on cash: 0%","Cash: 0%"],:m])
  end

  DRAWINGS["portfolio-optimization/ulcer-index-contribution"] = lambda do |d|
    d.given(d.areas(["Fall of the mix across, fall of Stock A up (points)","Fall of the mix across, of A up"],[14,18,:a,"18",["14","14"],:m],[7.4,9,:a,"9",["7.4","7"],:m],[17,25,:a,"25",["17","17"],:m],[6.2,11,:a,"11",["6.2","6"],:m],[1.8,5,:a,"",["1.8",""],:m],[8.4,14,:a,"14",["8.4","8"],:m]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 11.62","For its weight: 11.62"],:a])
  end

  DRAWINGS["portfolio-optimization/ulcer-index-risk-parity"] = lambda do |d|
    d.given(d.plot(["Distance below the highest point so far (%)","Below the highest point (%)"],[1,10],[-11.5,1],[[:fill,[[1,0],[2,-10.4],[3,-6],[4,0],[5,-9.8],[6,-1.9],[7,0],[8,-4.5],[9,0],[10,0]],:v],[:line,[[1,0],[2,-10.4],[3,-6],[4,0],[5,-9.8],[6,-1.9],[7,0],[8,-4.5],[9,0],[10,0]],:v],[:text,2.4,-10.4,["Year 2: -10.4%","-10.4%"],:v,:start],[:text,5.4,-9.8,["Year 5: -9.8%","-9.8%"],:v,:start]],:zero=>true,:ticks=>[[1,["Year 1","1"]],[5,"5"],[10,["Year 10","10"]]]), [["Stock A","Stock A"],:a], [["Stock B","Stock B"],:o], [["Ulcer Index: 5.13%","Ulcer Index: 5.13%"],:v], [["Share of each: 0.5","Each: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/value-at-risk-contribution"] = lambda do |d|
    d.given(d.pillars([["Stock A lost 18%","A lost 18%"],:a,[[18,:a,nil,"18%"]]],[["Stock B lost 8%","B lost 8%"],:m,[[8,:n,nil,"8%"]]],[["The mix lost 14%","The mix: 14%"],:t,[[10.8,:a,nil,"10.8"],[3.2,:n,nil,"3.2"]]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 18","For its weight: 18"],:a])
  end

  DRAWINGS["portfolio-optimization/worst-case-mean-variance-weights"] = lambda do |d|
    d.given(d.ruler(["Return of the mix a year (%)","Return a year (%)"],-9,14,[[2.5,:a,["Estimate: 2.5","Estimate: 2.5"]],[-6.36,:m,["Worst case: -6.4","Worst: -6.4"],:down]],:spans=>[[-6.36,2.5,:p,["2.45 times 3.62","2.45 x 3.62"]]]), [["Safety margin: 2.45","Margin: 2.45"],:o], [["Uncertainty of the estimate: 3.62","Uncertainty: 3.62"],:v])
  end

  DRAWINGS["portfolio-optimization/worst-realization-contribution"] = lambda do |d|
    d.given(d.rows(17,[["Loss of the mix in its worst year: 17%","Worst year: 17%"],:t,[[15,:a,nil,["Stock A: 15","A: 15"]],[2,:n,nil,"2"]]]), [["Weight of Stock A: 0.6","Weight: 0.6"],:o], [["Adds for its weight: 25","For its weight: 25"],:a])
  end

  DRAWINGS["portfolio-optimization/augmented-black-litterman-model"] = lambda do |d|
    d.given(d.signed(["Expected return a year (%)", "Expected return a year (%)"],[1.0, 3.0, 7.0, 7.8],[:g,:o,:a,:m],:labels=>[d.s("Value, by the market", "Market"),d.s("Value, own view", "View"),d.s("Stock, by the market", "Stock"),d.s("Stock, with the view", "With view")]), [["Share of the view that a stock takes over: 0.4", "Share taken over: 0.4"],:v])
  end

  DRAWINGS["portfolio-optimization/bayesian-black-litterman-model"] = lambda do |d|
    d.given(d.plot(["Expected return, for each sensitivity to the market (%)", "Return, for each sensitivity (%)"],[0.0, 2.0],[-0.6, 11.6],[[:line,[[0,0],[2,8]],:n,true],[:line,[[0,0],[2,10]],:v],[:gap,1.2,6,7,:a,nil],[:dot,1.2,7,:m,["Stock: 7%", "7%"],:upleft],[:text,1.93,5.6,["Before the view", "Before"],:n,:end]],:ticks=>[[0.05,["0", "0"]],[1.2,["Sensitivity: 1.2", "1.2"]],[1.95,["2", "2"]]]), [["Alpha: 1%", "Alpha: 1%"],:a], [["Sensitivity: 1.2", "Sensitivity: 1.2"],:o], [["Market with the view: 5%", "Market: 5%"],:v])
  end

  DRAWINGS["portfolio-optimization/bodnar-okhrin-parolya-shrinkage"] = lambda do |d|
    d.given(d.signed(["Average return a month: measured, and as the method uses it (%)", "Return: measured and used (%)"],[1.2, 0.81, 0.2, 0.41, 0.4, 0.49],[:a,:m,:a,:m,:a,:m],:labels=>[d.s("Stock A", "A"),d.s("Used", "Used"),d.s("Stock B", "B"),d.s("Used", "Used"),d.s("Stock C", "C"),d.s("Used", "Used")],:levels=>[[0.6,:o,nil]]), [["Target, the dashed line: 0.6%", "Target: 0.6%"],:o], [["Weight of the average: 0.4", "Weight: 0.4"],:v], [["Weight of the target: 0.55", "Of target: 0.55"],:g], [["Months in a year: 12", "Months: 12"],:y])
  end

  DRAWINGS["portfolio-optimization/cokurtosis-matrix"] = lambda do |d|
    d.given(d.signed(["Distance to the average, to the fourth power (in thousands)", "Distance to the fourth (thousands)"],[6.0, 198.0, 1.0, 128.0, 623.0, 14.0, 0.0, 21.0, 37.0, 0.0],:a,:labels=>[d.s("Year 1", "1"),"2","3","4","5","6","7","8","9","10"]), [["Average of the bars: 102,973", "Average: 102,973"],:a], [["Volatility: 14.74%", "Volatility: 14.74%"],:o])
  end

  DRAWINGS["portfolio-optimization/constant-conditional-correlation-garch-covariance"] = lambda do |d|
    d.given(d.plot(["Expected volatility of two stocks, by day (%)", "Expected volatility (%)"],[-1.0, 63.0],[5.75, 55.35],[[:line,[[0,28.078],[1,32.983],[2,42.332],[3,39.425],[4,37.175],[5,34.85],[6,32.403],[7,37.715],[8,34.969],[9,34.057],[10,50.352],[11,46.28],[12,42.843],[13,39.622],[14,37.665],[15,37.419],[16,34.944],[17,32.903],[18,30.699],[19,30.395],[20,28.448],[21,26.664],[22,28.882],[23,27.588],[24,26.357],[25,24.895],[26,24.025],[27,27.928],[28,26.338],[29,24.922],[30,25.129],[31,24.993],[32,23.789],[33,23.754],[34,23.082],[35,22.016],[36,21.7],[37,29.756],[38,29.735],[39,29.496],[40,32.425],[41,30.317],[42,29.242],[43,27.727],[44,28.011],[45,26.282],[46,24.778],[47,26.387],[48,25.786],[49,24.404],[50,24.979],[51,23.709],[52,23.792],[53,23.123],[54,22.528],[55,21.593],[56,21.539],[57,20.752],[58,26.867],[59,26.086],[60,25]],:a],[:line,[[0,11.572],[1,12.472],[2,12.816],[3,13.189],[4,12.639],[5,14.63],[6,13.911],[7,13.756],[8,13.543],[9,13.405],[10,13.817],[11,13.482],[12,12.841],[13,12.645],[14,13.221],[15,12.835],[16,12.447],[17,11.895],[18,12.38],[19,12.192],[20,11.708],[21,11.287],[22,10.873],[23,11.617],[24,11.203],[25,10.772],[26,10.401],[27,10.051],[28,9.745],[29,10.695],[30,11.325],[31,11.22],[32,12.916],[33,12.326],[34,12.833],[35,12.39],[36,13.031],[37,13.688],[38,13.448],[39,15.873],[40,16.02],[41,16.091],[42,15.677],[43,16.291],[44,16.601],[45,15.699],[46,14.87],[47,14.578],[48,14.43],[49,14.224],[50,13.532],[51,13.596],[52,12.945],[53,13.048],[54,13.207],[55,14.878],[56,14.117],[57,13.663],[58,16.288],[59,15.831],[60,15]],:o],[:dot,60,25,:a,["Stock A: 25%", "25%"],:up],[:dot,60,15,:o,["Stock B: 15%", "15%"],:down]],:ticks=>[[0,["Start", "Start"]],[30,["30", "30"]],[60,["Day 61", "61"]]]), [["Correlation: 0.6", "Correlation: 0.6"],:v])
  end

  DRAWINGS["portfolio-optimization/drawdown-at-risk-contribution"] = lambda do |d|
    d.given(d.plot(["Total return of the mix, with the drawdowns below the peak (%)", "Total return, with drawdowns (%)"],[-0.15, 10.4],[-10.0, 31.0],[[:fill,[[0,0],[1,8.8],[2,8.8],[3,8.8],[4,18.2],[5,18.2],[6,18.2],[7,18.2],[8,18.2],[9,22.8],[10,25],[10,25],[9,22.8],[8,9.8],[7,16.4],[6,12],[5,1.2],[4,18.2],[3,1.4],[2,-5.2],[1,8.8],[0,0]],:n],[:line,[[0,0],[1,8.8],[2,8.8],[3,8.8],[4,18.2],[5,18.2],[6,18.2],[7,18.2],[8,18.2],[9,22.8],[10,25]],:n,true],[:line,[[0,0],[1,8.8],[2,-5.2],[3,1.4],[4,18.2],[5,1.2],[6,12],[7,16.4],[8,9.8],[9,22.8],[10,25]],:m],[:gap,2,-5.2,8.8,:a,["14%", "14%"],:right],[:gap,5,1.2,18.2,:n,["17%", "17%"],:right]],:ticks=>[[0,["Start", "Start"]],[2,["Year 2", "2"]],[5,["Year 5", "5"]],[10,["10", "10"]]]), [["Stock A in that fall: -18%", "A in that fall: -18%"],:a], [["Weight in the mix: 0.6", "Weight: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/entropic-drawdown-at-risk-contribution"] = lambda do |d|
    d.given(d.signed(["Drawdown of the mix, by year (%)", "Drawdown of the mix (%)"],[0.0, -14.0, -7.4, 0.0, -17.0, -6.2, -1.8, -8.4, 0.0, 0.0],[:n,:b,:n,:n,:a,:n,:n,:n,:n,:n],:labels=>[d.s("Year 1", "1"),"2","3","4","5","6","7","8","9","10"]), [["Year 5 counts for 76%, year 2 for 20%", "Year 5: 76%, year 2: 20%"],:m], [["Drawdown of Stock A, weighted: 23.1%", "Drawdown of A: 23.1%"],:a], [["Weight in the mix: 0.6", "Weight: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/entropic-value-at-risk-contribution"] = lambda do |d|
    d.given(d.signed(["How much each of the ten years counts (%)", "How much each year counts (%)"],[0.0, 26.0, 0.0, 0.0, 71.0, 0.0, 0.0, 2.0, 0.0, 0.0],:b,:labels=>[d.s("Year 1", "1"),"2","3","4","5","6","7","8","9","10"],:show=>false), [["Year 5: 71%. Year 2: 26%", "Year 5: 71%. 2: 26%"],:m], [["Loss of Stock A, weighted: 22.7%", "Loss of A: 22.7%"],:a], [["Weight in the mix: 0.6", "Weight: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/generic-non-parametric-representation-codependence"] = lambda do |d|
    d.given(d.plot(["How often each daily return occurs, for two stocks", "How often each return occurs"],[-6.0, 6.0],[0.0, 1.03],[[:fill,[[-6,0],[-5.85,0],[-5.7,0],[-5.55,0],[-5.4,0],[-5.25,0],[-5.1,0],[-4.95,0],[-4.8,0],[-4.65,0],[-4.5,0],[-4.35,0],[-4.2,0.001],[-4.05,0.001],[-3.9,0.002],[-3.75,0.003],[-3.6,0.004],[-3.45,0.007],[-3.3,0.01],[-3.15,0.015],[-3,0.022],[-2.85,0.032],[-2.7,0.045],[-2.55,0.062],[-2.4,0.084],[-2.25,0.112],[-2.1,0.147],[-1.95,0.189],[-1.8,0.238],[-1.65,0.295],[-1.5,0.359],[-1.35,0.428],[-1.2,0.501],[-1.05,0.576],[-0.9,0.65],[-0.75,0.721],[-0.6,0.783],[-0.45,0.836],[-0.3,0.876],[-0.15,0.901],[0,0.909],[0.15,0.901],[0.3,0.876],[0.45,0.836],[0.6,0.783],[0.75,0.721],[0.9,0.65],[1.05,0.576],[1.2,0.501],[1.35,0.428],[1.5,0.359],[1.65,0.295],[1.8,0.238],[1.95,0.189],[2.1,0.147],[2.25,0.112],[2.4,0.084],[2.55,0.062],[2.7,0.045],[2.85,0.032],[3,0.022],[3.15,0.015],[3.3,0.01],[3.45,0.007],[3.6,0.004],[3.75,0.003],[3.9,0.002],[4.05,0.001],[4.2,0.001],[4.35,0],[4.5,0],[4.65,0],[4.8,0],[4.95,0],[5.1,0],[5.25,0],[5.4,0],[5.55,0],[5.7,0],[5.85,0],[6,0],[6,0.009],[5.85,0.011],[5.7,0.013],[5.55,0.016],[5.4,0.019],[5.25,0.023],[5.1,0.028],[4.95,0.034],[4.8,0.04],[4.65,0.047],[4.5,0.055],[4.35,0.064],[4.2,0.075],[4.05,0.086],[3.9,0.099],[3.75,0.113],[3.6,0.128],[3.45,0.145],[3.3,0.162],[3.15,0.181],[3,0.201],[2.85,0.222],[2.7,0.243],[2.55,0.266],[2.4,0.288],[2.25,0.311],[2.1,0.333],[1.95,0.356],[1.8,0.377],[1.65,0.398],[1.5,0.418],[1.35,0.436],[1.2,0.452],[1.05,0.466],[0.9,0.478],[0.75,0.488],[0.6,0.494],[0.45,0.499],[0.3,0.5],[0.15,0.499],[0,0.494],[-0.15,0.488],[-0.3,0.478],[-0.45,0.466],[-0.6,0.452],[-0.75,0.436],[-0.9,0.418],[-1.05,0.398],[-1.2,0.377],[-1.35,0.356],[-1.5,0.333],[-1.65,0.311],[-1.8,0.288],[-1.95,0.266],[-2.1,0.243],[-2.25,0.222],[-2.4,0.201],[-2.55,0.181],[-2.7,0.162],[-2.85,0.145],[-3,0.128],[-3.15,0.113],[-3.3,0.099],[-3.45,0.086],[-3.6,0.075],[-3.75,0.064],[-3.9,0.055],[-4.05,0.047],[-4.2,0.04],[-4.35,0.034],[-4.5,0.028],[-4.65,0.023],[-4.8,0.019],[-4.95,0.016],[-5.1,0.013],[-5.25,0.011],[-5.4,0.009],[-5.55,0.007],[-5.7,0.006],[-5.85,0.004],[-6,0.004]],:v],[:line,[[-6,0],[-5.85,0],[-5.7,0],[-5.55,0],[-5.4,0],[-5.25,0],[-5.1,0],[-4.95,0],[-4.8,0],[-4.65,0],[-4.5,0],[-4.35,0],[-4.2,0.001],[-4.05,0.001],[-3.9,0.002],[-3.75,0.003],[-3.6,0.004],[-3.45,0.007],[-3.3,0.01],[-3.15,0.015],[-3,0.022],[-2.85,0.032],[-2.7,0.045],[-2.55,0.062],[-2.4,0.084],[-2.25,0.112],[-2.1,0.147],[-1.95,0.189],[-1.8,0.238],[-1.65,0.295],[-1.5,0.359],[-1.35,0.428],[-1.2,0.501],[-1.05,0.576],[-0.9,0.65],[-0.75,0.721],[-0.6,0.783],[-0.45,0.836],[-0.3,0.876],[-0.15,0.901],[0,0.909],[0.15,0.901],[0.3,0.876],[0.45,0.836],[0.6,0.783],[0.75,0.721],[0.9,0.65],[1.05,0.576],[1.2,0.501],[1.35,0.428],[1.5,0.359],[1.65,0.295],[1.8,0.238],[1.95,0.189],[2.1,0.147],[2.25,0.112],[2.4,0.084],[2.55,0.062],[2.7,0.045],[2.85,0.032],[3,0.022],[3.15,0.015],[3.3,0.01],[3.45,0.007],[3.6,0.004],[3.75,0.003],[3.9,0.002],[4.05,0.001],[4.2,0.001],[4.35,0],[4.5,0],[4.65,0],[4.8,0],[4.95,0],[5.1,0],[5.25,0],[5.4,0],[5.55,0],[5.7,0],[5.85,0],[6,0]],:m],[:line,[[-6,0.004],[-5.85,0.004],[-5.7,0.006],[-5.55,0.007],[-5.4,0.009],[-5.25,0.011],[-5.1,0.013],[-4.95,0.016],[-4.8,0.019],[-4.65,0.023],[-4.5,0.028],[-4.35,0.034],[-4.2,0.04],[-4.05,0.047],[-3.9,0.055],[-3.75,0.064],[-3.6,0.075],[-3.45,0.086],[-3.3,0.099],[-3.15,0.113],[-3,0.128],[-2.85,0.145],[-2.7,0.162],[-2.55,0.181],[-2.4,0.201],[-2.25,0.222],[-2.1,0.243],[-1.95,0.266],[-1.8,0.288],[-1.65,0.311],[-1.5,0.333],[-1.35,0.356],[-1.2,0.377],[-1.05,0.398],[-0.9,0.418],[-0.75,0.436],[-0.6,0.452],[-0.45,0.466],[-0.3,0.478],[-0.15,0.488],[0,0.494],[0.15,0.499],[0.3,0.5],[0.45,0.499],[0.6,0.494],[0.75,0.488],[0.9,0.478],[1.05,0.466],[1.2,0.452],[1.35,0.436],[1.5,0.418],[1.65,0.398],[1.8,0.377],[1.95,0.356],[2.1,0.333],[2.25,0.311],[2.4,0.288],[2.55,0.266],[2.7,0.243],[2.85,0.222],[3,0.201],[3.15,0.181],[3.3,0.162],[3.45,0.145],[3.6,0.128],[3.75,0.113],[3.9,0.099],[4.05,0.086],[4.2,0.075],[4.35,0.064],[4.5,0.055],[4.65,0.047],[4.8,0.04],[4.95,0.034],[5.1,0.028],[5.25,0.023],[5.4,0.019],[5.55,0.016],[5.7,0.013],[5.85,0.011],[6,0.009]],:m],[:text,0.75,0.93,["Calm stock", "Calm"],:t,:start],[:text,3.1,0.27,["Volatile stock", "Volatile"],:t,:start]],:ticks=>[[-5,["-5%", "-5%"]],[0,["0%", "0%"]],[5,["5%", "5%"]]]), [["Distance in rank: 0.12", "In rank: 0.12"],:o], [["Distance in shape: 0.30", "In shape: 0.30"],:v], [["Weight of the rank: 0.5", "Weight: 0.5"],:a])
  end

  DRAWINGS["portfolio-optimization/j-logo-covariance"] = lambda do |d|
    d.given(d.plot(["Links between five stocks that are kept", "Links that are kept"],[0.0, 10.0],[-0.25, 4.4],[[:line,[[1.2,2],[4.2,3.5]],:a],[:line,[[1.2,2],[5.6,2]],:a],[:line,[[1.2,2],[4.2,0.5]],:a],[:line,[[8.8,2],[4.2,3.5]],:a],[:line,[[8.8,2],[5.6,2]],:a],[:line,[[8.8,2],[4.2,0.5]],:a],[:line,[[4.2,3.5],[5.6,2]],:o],[:line,[[5.6,2],[4.2,0.5]],:o],[:line,[[4.2,3.5],[4.2,0.5]],:o],[:dot,1.2,2,:a,["Stock A", "A"],:up],[:dot,4.2,3.5,:o,["Stock B", "B"],:up],[:dot,5.6,2,:o,["C", "C"],:upright],[:dot,4.2,0.5,:o,["Stock D", "D"],:downright],[:dot,8.8,2,:a,["Stock E", "E"],:up]]), [["Two groups of four: 1.9 and 1.6", "Groups: 1.9 and 1.6"],:a], [["The three that both share: 1.2", "Shared: 1.2"],:o])
  end

  DRAWINGS["portfolio-optimization/ledoit-wolf-single-factor-shrinkage"] = lambda do |d|
    d.given(d.signed(["Covariance of two pairs of stocks", "Covariance of two pairs"],[0.04, 0.03, 0.037, 0.01, 0.025, 0.015],[:a,:o,:m,:a,:o,:m],:labels=>[d.s("A and B: measured", "A, B"),d.s("Market model", "Model"),d.s("Used", "Used"),d.s("A and C: measured", "A, C"),d.s("Market model", "Model"),d.s("Used", "Used")]), [["Share of the model: 0.3", "Share: 0.3"],:v])
  end

  DRAWINGS["portfolio-optimization/mm-estimator"] = lambda do |d|
    d.given(d.plot(["How much a day counts, for each distance from the average", "Weight, for each distance"],[0.0, 6.05],[0.0, 1.65],[[:line,[[0,0],[0.075,0.001],[0.15,0.004],[0.225,0.009],[0.3,0.017],[0.375,0.026],[0.45,0.037],[0.525,0.051],[0.6,0.066],[0.675,0.083],[0.75,0.102],[0.825,0.122],[0.9,0.144],[0.975,0.168],[1.05,0.193],[1.125,0.219],[1.2,0.246],[1.275,0.275],[1.35,0.304],[1.425,0.334],[1.5,0.365],[1.575,0.397],[1.65,0.429],[1.725,0.461],[1.8,0.493],[1.875,0.525],[1.95,0.557],[2.025,0.589],[2.1,0.62],[2.175,0.651],[2.25,0.681],[2.325,0.71],[2.4,0.738],[2.475,0.765],[2.55,0.791],[2.625,0.815],[2.7,0.839],[2.775,0.86],[2.85,0.881],[2.925,0.899],[3,0.916],[3.075,0.932],[3.15,0.945],[3.225,0.957],[3.3,0.967],[3.375,0.976],[3.45,0.983],[3.525,0.989],[3.6,0.993],[3.675,0.996],[3.75,0.998],[3.825,0.999],[3.9,1],[3.975,1],[4.05,1],[4.125,1],[4.2,1],[4.275,1],[4.35,1],[4.425,1],[4.5,1],[4.575,1],[4.65,1],[4.725,1],[4.8,1],[4.875,1],[4.95,1],[5.025,1],[5.1,1],[5.175,1],[5.25,1],[5.325,1],[5.4,1],[5.475,1],[5.55,1],[5.625,1],[5.7,1],[5.775,1],[5.85,1],[5.925,1],[6,1]],:m],[:line,[[0,0],[0.075,0.001],[0.15,0.004],[0.225,0.009],[0.3,0.017],[0.375,0.026],[0.45,0.038],[0.525,0.052],[0.6,0.068],[0.675,0.085],[0.75,0.105],[0.825,0.128],[0.9,0.152],[0.975,0.178],[1.05,0.207],[1.125,0.237],[1.2,0.27],[1.275,0.305],[1.35,0.342],[1.425,0.381],[1.5,0.422],[1.575,0.465],[1.65,0.51],[1.725,0.558],[1.8,0.607],[1.875,0.659],[1.95,0.713],[2.025,0.769],[2.1,0.827],[2.175,0.887],[2.25,0.949],[2.325,1.014],[2.4,1.08],[2.475,1.149],[2.55,1.219],[2.625,1.292],[2.7,1.367],[2.775,1.444],[2.85,1.523],[2.925,1.6]],:n,true],[:at,4,:o,nil],[:dot,2,0.578125,:a,["Distance 2: 0.58", "0.58"],:downright],[:text,2.75,1.5,["Dashed: ordinary covariance", "Ordinary"],:n,:end],[:text,4.9,1.08,["A crash counts as 1", "Crash: 1"],:t,:mid]],:ticks=>[[0.12,["0", "0"]],[2,["2", "2"]],[4,["4", "4"]],[5.9,["6", "6"]]]), [["Distance: 2", "Distance: 2"],:a], [["Limit: 4", "Limit: 4"],:o])
  end

  DRAWINGS["portfolio-optimization/nonparametric-eigenvalue-regularized-covariance-matrix-estimator"] = lambda do |d|
    d.given(d.signed(["Covariance of two stocks, for five ways to split the data", "Covariance, for five splits"],[0.036, 0.043, 0.038, 0.044, 0.039],:a,:labels=>[d.s("Split 1", "1"),"2","3","4","5"],:levels=>[[0.04,:n,nil]]), [["Number of splits: 5", "Splits: 5"],:o])
  end

  DRAWINGS["portfolio-optimization/regime-adjusted-exponentially-weighted-covariance"] = lambda do |d|
    d.given(d.signed(["Size of the moves, where 1 is as expected, by week", "Size of the moves, 1 = expected"],[0.9, 1.1, 0.8, 1.0, 1.2, 1.5, 1.3, 1.6, 1.2, 1.4],[:n,:n,:n,:n,:n,:a,:a,:a,:a,:a],:labels=>[d.s("Week 1", "1"),"2","3","4","5","6","7","8","9","10"],:levels=>[[1,:n,nil]]), [["Average of the latest weeks: 1.3", "Latest average: 1.3"],:a], [["Variance: 0.04", "Variance: 0.04"],:o])
  end

  DRAWINGS["portfolio-optimization/rocke-s-estimator"] = lambda do |d|
    d.given(d.plot(["How much a day counts, for each squared distance", "Weight, for each distance"],[0.0, 2.25],[-0.08, 1.25],[[:line,[[0,0],[0.028,0],[0.055,0],[0.083,0],[0.11,0],[0.138,0],[0.165,0],[0.193,0],[0.22,0],[0.248,0],[0.275,0],[0.303,0],[0.33,0],[0.358,0],[0.385,0],[0.413,0],[0.44,0.003],[0.468,0.009],[0.495,0.018],[0.523,0.029],[0.55,0.043],[0.578,0.059],[0.605,0.078],[0.633,0.098],[0.66,0.12],[0.688,0.145],[0.715,0.171],[0.743,0.198],[0.77,0.227],[0.798,0.256],[0.825,0.287],[0.853,0.319],[0.88,0.352],[0.908,0.385],[0.935,0.419],[0.963,0.453],[0.99,0.488],[1.018,0.522],[1.045,0.556],[1.073,0.59],[1.1,0.624],[1.128,0.657],[1.155,0.689],[1.183,0.721],[1.21,0.752],[1.238,0.781],[1.265,0.81],[1.293,0.837],[1.32,0.862],[1.348,0.886],[1.375,0.908],[1.403,0.928],[1.43,0.945],[1.458,0.961],[1.485,0.974],[1.513,0.985],[1.54,0.993],[1.568,0.998],[1.595,1],[1.623,1],[1.65,1],[1.678,1],[1.705,1],[1.733,1],[1.76,1],[1.788,1],[1.815,1],[1.843,1],[1.87,1],[1.898,1],[1.925,1],[1.953,1],[1.98,1],[2.008,1],[2.035,1],[2.063,1],[2.09,1],[2.118,1],[2.145,1],[2.173,1],[2.2,1]],:m],[:dot,0.8,0.259259,:a,["Distance 0.8: 0.26", "0.26"],:downright],[:text,0.2,0.1,["Normal day", "Normal"],:t,:mid],[:text,1.9,1.08,["Extreme day", "Extreme"],:t,:mid]],:ticks=>[[0.4,["0.4", "0.4"]],[0.8,["0.8", "0.8"]],[1.6,["1.6", "1.6"]]]), [["Squared distance: 0.8", "Distance: 0.8"],:a], [["Half the width of the rise: 0.6", "Half the width: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/schur-complementary-allocation"] = lambda do |d|
    d.rows(100,[["Variance of two groups of stocks", "Variance of two groups"],:t,[[80,:a,nil,["Group 1: 0.04", "Group 1: 0.04"]],[20,:o,nil,["2: 0.01", "0.01"]]]],[["Money that each group gets", "Money for each group"],:t,[[20,:b,nil,["20%", "20%"]],[80,:p,nil,["Group 2: 80%", "Group 2: 80%"]]]])
  end

  DRAWINGS["portfolio-optimization/stacking-weights"] = lambda do |d|
    d.given(d.rows(100,[["Method 1, which gets 60%", "Method 1: 60%"],:o,[[30,:a,nil,["Stock A: half", "A: half"]],[18,:n,nil,["B", "B"]],[12,:n,nil,["C", "C"]]]],[["Method 2, which gets 40%", "Method 2: 40%"],:o,[[8,:a,nil,["A", "A"]],[16,:n,nil,["B", "B"]],[16,:n,nil,["C", "C"]]]],[["Together", "Together"],:m,[[38,:b,nil,["Stock A: 38%", "A: 38%"]],[34,:n,nil,["B: 34%", "B: 34%"]],[28,:n,nil,["C: 28%", "C: 28%"]]]]), [["Stock A in the two methods: 0.5 and 0.2", "A: 0.5 and 0.2"],:a], [["Weights of the methods: 0.6 and 0.4", "Methods: 0.6, 0.4"],:o])
  end

  DRAWINGS["portfolio-optimization/tail-gini-contribution"] = lambda do |d|
    d.given(d.signed(["Loss of Stock A in the worst years of the mix, on average (%)", "Loss of A in the worst years (%)"],[25.0, 21.5, 17.33],:b,:labels=>[d.s("Worst year", "Worst"),d.s("Worst two", "Two"),d.s("Worst three", "Three")],:levels=>[[20.89,:a,nil]]), [["Weighted average, the dashed line: 20.9%", "Average: 20.9%"],:a], [["Weight in the mix: 0.6", "Weight: 0.6"],:o])
  end

  DRAWINGS["portfolio-optimization/tail-gini-range-risk-parity"] = lambda do |d|
    d.given(d.signed(["Ten yearly returns of the mix, from the worst to the best (%)", "Ten returns, worst to best (%)"],[-10.7, -10.4, -4.6, 1.5, 3.1, 4.6, 6.2, 8.2, 9.7, 12.5],[:v,:v,:v,:n,:n,:n,:n,:v,:v,:v],:labels=>[d.s("Worst", "Worst"),"2","3","4","5","6","7","8","9",d.s("Best", "Best")]), [["Tail Gini range: 21.05%", "Range: 21.05%"],:v], [["Share of each stock: 0.5", "Share: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/tail-gini-risk-parity"] = lambda do |d|
    d.given(d.pillars([["Worst year: 10.5%", "Worst: 10.5"],:m,[[5.25,:v,nil,["5.25", "5.25"]],[5.25,:w,nil,["5.25", "5.25"]]]],[["Worst two: 10.2%", "Two: 10.2"],:m,[[5.375,:v,nil,["5.38", "5.38"]],[4.875,:w,nil,["4.88", "4.88"]]]],[["Worst three: 8.3%", "Three: 8.3"],:m,[[4.333,:v,nil,["4.33", "4.33"]],[4,:w,nil,["4.00", "4.00"]]]]), [["Stock A", "A"],:v], [["Share of each stock: 0.5", "Share: 0.5"],:g])
  end

  DRAWINGS["portfolio-optimization/targeted-shrinkage-covariance"] = lambda do |d|
    d.given(d.signed(["Strength of each pattern in the returns of eight stocks", "Strength of each pattern"],[3.4, 1.9, 0.8, 0.6, 0.5, 0.35, 0.25, 0.2],[:a,:a,:o,:o,:o,:o,:o,:o],:labels=>["1","2","3","4","5","6","7","8"],:levels=>[[1.35,:m,["Limit of pure noise", "Limit"],:end]]), [["Kept as it is: 0.45", "Kept: 0.45"],:a], [["Noise: 0.10", "Noise: 0.10"],:o], [["Share of the noise that stays: 0.3", "Share that stays: 0.3"],:v])
  end
end
