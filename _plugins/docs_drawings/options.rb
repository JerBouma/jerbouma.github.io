# Plain diagrams for the options pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}
  # the normal curve and Black-Scholes, for a strike of 100, one year, 20% volatility and a rate of 5%
  CDF = ->(v) { 0.5 * (1 + Math.erf(v / Math.sqrt(2))) }
  PDF = ->(v) { Math.exp(-v * v / 2) / Math.sqrt(2 * Math::PI) }
  D1 = ->(s, k, t, v, r, q) { (Math.log(s / k) + (r - q + v * v / 2) * t) / (v * Math.sqrt(t)) }
  OPTION = lambda do |what, s: 100.0, k: 100.0, t: 1.0, v: 0.2, r: 0.05, q: 0.0|
    a = D1.(s, k, t, v, r, q)
    b = a - v * Math.sqrt(t)
    held, paid = Math.exp(-q * t), Math.exp(-r * t)
    case what
    when :call then s * held * CDF.(a) - k * paid * CDF.(b)
    when :put then k * paid * CDF.(-b) - s * held * CDF.(-a)
    when :delta then held * CDF.(a)
    when :gamma then held * PDF.(a) / (s * v * Math.sqrt(t))
    when :vega then s * held * PDF.(a) * Math.sqrt(t)
    when :vomma then s * held * PDF.(a) * Math.sqrt(t) * a * b / v
    when :rho then k * t * paid * CDF.(b)
    when :dual then -paid * CDF.(b)
    end
  end
  # an American put on the same stock: exercised at 81.7 and below
  AMERICAN = ->(s) { s <= 81.7 ? 100 - s : OPTION.(:put, :s => s) + 2.614 * (s / 81.7)**-7.95 }
  # a stock price over one year
  STOCK = [100, 103, 99, 104, 109, 106, 112, 108, 113, 117, 114, 111, 115, 110, 112, 107, 109, 104, 106, 103, 105].freeze

  DRAWINGS["options/american-options"] = lambda do |d|
    d.given(d.plot(["Value of an American and a European put","American and European put"],[70,120],[-0.5,31],[[:fill,(70..120).map{|x|[x,AMERICAN.(x.to_f)]}+(70..120).map{|x|[x,OPTION.(:put,:s=>x.to_f)]}.reverse,:o],[:line,->(x){OPTION.(:put,:s=>x)},:a],[:line,->(x){AMERICAN.(x)},:o],[:dot,81.2,18.8,:m,["Early exercise at a price of 81 and lower", "Early exercise"],:upright]],:ticks=>[[70,"70"],[100,"100"],[120,"120"]]), [["European put: 5.57","European put: 5.57"],:a],[["Right to exercise early: 0.52","Early exercise: 0.52"],:o])
  end

  DRAWINGS["options/barrier-option"] = lambda do |d|
    d.given(d.plot(["Two paths of the stock price","Two paths of the stock price"],[0,20],[84,141],[[:level,130,:m,["Barrier: 130","Barrier: 130"],:start],[:line,[[0,100],[2,104],[4,101],[6,109],[8,115],[10,112],[12,121],[14,127],[15.5,132],[17,128],[20,124]],:v],[:line,[[0,100],[2,97],[4,102],[6,99],[8,105],[10,103],[12,109],[14,106],[16,112],[18,110],[20,115]],:o],[:dot,15.5,132,:v,["Knocked in","In"],:upleft],[:dot,20,115,:o],[:text,19.8,100,["Never knocked out","Not knocked out"],:o,:end]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Plain call: 10.45","Plain call: 10.45"],:a],[["Knock-out call: 3.33","Knock-out: 3.33"],:o],[["Knock-in call: 7.12","Knock-in: 7.12"],:v])
  end

  DRAWINGS["options/binomial-model"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,122.1]],:a],[:line,[[0,100],[1,81.9]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,122.1,:a,["Up: 122.1","Up: 122.1"],:upleft],[:dot,1,81.9,:o,["Down: 81.9","Down: 81.9"],:downleft],[:text,0.42,116.3,"58%",:t,:end],[:text,0.42,81.4,"42%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Up factor: 1.221","Up: 1.221"],:a], [["Down factor: 0.819","Down: 0.819"],:o])
  end

  DRAWINGS["options/constant-elasticity-of-variance-cev-model"] = lambda do |d|
    d.given(d.plot(["Volatility for each stock price (%)","Volatility for each price (%)"],[80,120],[17,23.4],[[:level,20,:m,["Black-Scholes: 20%","Black-Scholes: 20%"]],[:line,->(x){20*Math.sqrt(100/x)},:a],[:dot,100,20,:a],[:text,82,22.9,["A lower price is more volatile","Low price: more volatile"],:a,:start]],:ticks=>[[80,"80"],[100,"100"],[120,"120"]]), [["Forward price: 105.13","Forward: 105.13"],:a],[["Strike: 100","Strike: 100"],:o],[["First chance: 0.6555","First: 0.6555"],:e],[["Second chance: 0.5792","Second: 0.5792"],:v],[["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/delta"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the stock price","Value against the stock price"], [70,130], ->(x) { OPTION.(:call, :s=>x) }, 100, ["Slope at 100: 0.64","Slope: 0.64"], :a, :place=>:upleft,:ticks=>[[70,"70"],[100,"100"],[130,"130"]], :xname=>nil), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["N(d1): 0.637","N(d1): 0.637"],:e])
  end

  DRAWINGS["options/double-barrier-touch-option"] = lambda do |d|
    d.given(d.plot(["Stock price between two barriers","Stock price between barriers"],[0,20],[74,126],[[:fill,[[0,80],[20,80],[20,120],[0,120]],:o],[:level,120,:o,["Upper barrier: 120","Upper: 120"]],[:level,80,:o,["Lower barrier: 80","Lower: 80"]],[:line,[[0,100],[2,104],[4,99],[6,108],[8,113],[10,107],[12,101],[14,95],[16,91],[18,97],[20,102]],:m],[:dot,20,102,:m]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Payout: 100","Payout: 100"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance to stay between them: 37%","Chance to stay: 37%"],:o])
  end

  DRAWINGS["options/epsilon"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the dividend yield","Value against the dividend yield"], [0.0,0.1], ->(x) { OPTION.(:call, :q=>x) }, 0.0, ["Without a dividend: -0.64 a point","-0.64 a point"], :m, :place=>:upright,:run=>0.5,:ticks=>[[0,"0%"],[0.05,"5%"],[0.1,"10%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["N(d1): 0.637","N(d1): 0.637"],:e])
  end

  DRAWINGS["options/forward-start-options"] = lambda do |d|
    d.given(d.plot(["Stock price over the year","Stock price over the year"],[0,20],[94,122],[[:line,STOCK.each_with_index.map{|v,i|[i,v]},:a],[:line,[[10,94],[10,114]],:g,true],[:line,[[10,114],[20,114]],:o,true],[:dot,10,114,:g],[:text,9.7,96,["The option starts","Start"],:g,:end],[:text,20,115.4,["Strike, set on that day","Strike"],:o,:end]],:ticks=>[[0,["Today","Today"]],[10,["6 months","6 months"]],[20,["1 year","1 year"]]]), [["Stock: 100","Stock: 100"],:a],[["Starts after 0.5 years","After 0.5 years"],:g],[["Call for each dollar of stock: 0.0689","Call per dollar: 0.0689"],:o],[["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/gamma"] = lambda do |d|
    d.given(d.slope_at(["Delta of the call against the stock price","Delta against the stock price"], [60,140], ->(x) { OPTION.(:delta, :s=>x) }, 100, ["Slope at 100: 0.019","Slope: 0.019"], :a, :place=>:upleft,:ticks=>[[60,"60"],[100,"100"],[140,"140"]]), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Standard normal density at d1: 0.375", "Standard normal density at d1: 0.375"],:e])
  end

  DRAWINGS["options/gamma-exposure"] = lambda do |d|
    d.given(d.plot(["Gamma for each stock price","Gamma for each stock price"],[70,135],[0,0.0245],[[:under,->(x){OPTION.(:gamma,:s=>x)},70,135,:a],[:line,->(x){OPTION.(:gamma,:s=>x)},:a],[:line,[[100,0],[100,0.0188]],:v,true],[:dot,100,0.0188,:v,["At 100: 0.02","At 100: 0.02"],:upright]],:ticks=>[[70,"70"],[100,"100"],[135,"135"]]), [["Gamma: 0.02","Gamma: 0.02"],:a],[["Open contracts: 5,000","Contracts: 5,000"],:o],[["Stock price: 100","Stock: 100"],:v])
  end

  DRAWINGS["options/implied-move"] = lambda do |d|
    past = [97, 98.5, 97.6, 99, 101, 100.2, 101.5, 99.4, 98.8, 100].each_with_index.map { |v, i| [i - 9, v] }
    edge = ->(side) { (0..20).map { |i| [i / 2.0, 100 + side * 8 * Math.sqrt(i / 20.0)] } }
    items = [[:fill, edge.(1) + edge.(-1).reverse, :n], [:line, edge.(1), :m], [:line, edge.(-1), :m], [:line, past, :m], [:line, [[0, 100], [10, 100]], :v, true], [:dot, 0, 100, :v, ["Stock: 100", "Stock: 100"], :upleft],
             [:text, 9.8, 109.3, ["8% higher: 108", "108"], :m, :end], [:text, 9.8, 89.6, ["8% lower: 92", "92"], :m, :end]]
    d.given(d.plot(["Price of the stock", "Price of the stock"], [-9, 10], [87, 112], items, :ticks => [[0, "Today"], [10, "Expiry"]]), [["Call: 4", "Call: 4"], :a], [["Put: 4", "Put: 4"], :o], [["Shaded: the implied range until expiry", "Shaded: the implied range"], :m, :bar])
  end

  DRAWINGS["options/implied-volatility"] = lambda do |d|
    d.plot(["Black-Scholes price for each volatility","Price for each volatility"],[0.05,0.35],[3,17],[[:level,10.45,:o,["Market price: 10.45","Market: 10.45"],:start],[:line,->(v){OPTION.(:call,:v=>v)},:a],[:line,[[0.2,3],[0.2,10.45]],:v,true],[:dot,0.2,10.45,:v],[:text,0.285,12.1,["Black-Scholes price","Model price"],:a,:start]],:ticks=>[[0.05,"5%"],[0.2,["Implied volatility: 20%","20%"]],[0.35,"35%"]])
  end

  DRAWINGS["options/implied-volatility-term-structure"] = lambda do |d|
    d.plot(["At-the-money implied volatility (%)","At-the-money volatility (%)"],[7,180],[16,40],[[:line,->(x){19.6+18*Math.exp(-x/34.0)},:a],[:line,->(x){21.6+18*Math.exp(-x/34.0)},:o],[:line,[[30,16],[30,29]],:m,true],[:dot,30,27.05,:a],[:dot,30,29.05,:o],[:text,34,31.4,["Puts at 30 days: 29%","Puts: 29%"],:o,:start],[:text,34,17.6,["Calls at 30 days: 27%","Calls: 27%"],:a,:start]],:ticks=>[[30,["30 days","30"]],[90,["90 days","90"]],[180,["180 days","180"]]],:xname=>"Days to expiry")
  end

  DRAWINGS["options/jarrow-rudd-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,125.9]],:a],[:line,[[0,100],[1,84.4]],:o],[:dot,0,100,:m,["Today: 100", "Today: 100"],:up],[:dot,1,125.9,:a,["Up: 125.9","Up: 125.9"],:upleft],[:dot,1,84.4,:o,["Down: 84.4","Down: 84.4"],:downleft],[:text,0.42,117.9,"50%",:t,:end],[:text,0.42,82.4,"50%",:t,:end]],:left=>16), [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Drift: 3%","Drift: 3%"],:y])
  end

  DRAWINGS["options/lookback-options"] = lambda do |d|
    d.given(d.plot(["Stock price, and the highest price so far dashed","Price, and highest dashed"],[0,20],[94,124],[[:line,(0..20).map{|i|[i,STOCK[0..i].max]},:o,true],[:line,STOCK.each_with_index.map{|v,i|[i,v]},:a],[:dot,9,117,:o,["Highest: 117","Highest: 117"],:upleft],[:text,0.5,122,["Highest price so far, dashed","Highest, dashed"],:o,:start],[:dot,20,105,:a],[:text,20,98.5,["Stock price ends at 105","End: 105"],:a,:end]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Cost of carry: 5%","Cost of carry: 5%"],:m],[["Chances used: 0.637 and 0.560","Chances: 0.637, 0.560"],:e],[["Lookback correction: 0.0916","Correction: 0.0916"],:v])
  end

  DRAWINGS["options/moneyness"] = lambda do |d|
    items = [[:fill, [[110, 0], [130, 20], [130, 0]], :b], [:line, [[85, 0], [110, 0], [130, 20]], :m], [:line, [[100, 0], [100, 9]], :a, true], [:line, [[110, 0], [110, 9]], :o, true], [:dot, 100, 0, :a], [:dot, 110, 0, :o], [:text, 100, 10, ["Forward: 100", "Forward: 100"], :a, :end], [:text, 110, 10, ["Strike: 110", "Strike: 110"], :o, :mid],
             [:text, 96, 3, ["Out of the money", "Out of|the money"], :m, :end], [:text, 128, 3, ["In the money", "In the money"], :m, :end], [:line, [[100, 5.5], [110, 5.5]], :g], [:text, 105, 6.4, ["9.5%", "9.5%"], :g, :mid]]
    d.plot(["What the call pays at expiry", "What the call pays at expiry"], [85, 130], [-1.5, 21], items, :zero => true, :ticks => [[90, "90"], [100, "100"], [110, "110"], [120, "120"]], :xname => ["Stock price", "Stock price"])
  end

  DRAWINGS["options/monte-carlo-asian-option"] = lambda do |d|
    d.given(d.plot(["Payoff on the ordinary average, up","Payoff on the ordinary average"],[0,40],[0,44],[[:line,[[0,0],[40,41.4]],:v],[:dots,[2,4,5,7,9,10,12,14,15,17,19,21,23,26,28,31,34,37].each_with_index.map{|x,i|[x,x*1.035+1.6*Math.sin(i*2.1)]},:a],[:text,1,43,["Payoff on the ordinary average","On the ordinary average"],:m,:start]],:xname=>["Payoff on the geometric average","On the geometric average"]), [["Ordinary average, simulated: 5.90","Ordinary: 5.90"],:a,:dot],[["Slope of the line: 1.03", "Slope: 1.03"], :v, :line],[["Geometric average, simulated: 5.66","Geometric: 5.66"],:o],[["Its exact price: 5.55, so 0.11 too high","Exact: 5.55"],:g],["Corrected: 5.90 less 1.03 x 0.11 = 5.79", :m])
  end

  DRAWINGS["options/monte-carlo-option-price"] = lambda do |d|
    d.given(d.plot(["Five simulated stock prices over a year","Five simulated stock prices"],[0,1],[76,134],[[:level,100,:o],[:line,[[0,100],[0.25,106],[0.5,113],[0.75,120],[1,130]],:a],[:line,[[0,100],[0.25,109],[0.5,104],[0.75,112],[1,118]],:a],[:line,[[0,100],[0.25,95],[0.5,101],[0.75,98],[1,104]],:a],[:line,[[0,100],[0.25,103],[0.5,95],[0.75,99],[1,92]],:m],[:line,[[0,100],[0.25,94],[0.5,90],[0.75,85],[1,81]],:m],[:dot,1,130,:a,"130",:right],[:dot,1,118,:a,"118",:right],[:dot,1,104,:a,"104",:right],[:dot,1,92,:m,"92",:right],[:dot,1,81,:m,"81",:right]],:right=>42,:ticks=>[[0,["Today","Today"]],[1,["1 year","1 year"]]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Payoffs: 30, 18, 4, 0 and 0","Payoffs: 30, 18, 4, 0, 0"],:a])
  end

  DRAWINGS["options/put-call-ratio"] = lambda do |d|
    d.rows(60,[["Puts traded: 60 contracts","Puts: 60 contracts"],:a,[[60,:a,nil,"60"]]],[["Calls traded: 40 contracts","Calls: 40 contracts"],:o,[[40,:o,nil,"40"]]])
  end

  DRAWINGS["options/qd-fixed-point-method"] = lambda do |d|
    d.given(d.plot(["Critical price for each time to expiry","Critical price"],[0,1],[76,102],[[:fill,[[0,76]]+[[0,100],[0.01,95.8],[0.05,92.3],[0.1,90.15],[0.25,86.8],[0.5,83.9],[0.75,82.1],[1,80.9]]+[[1,76]],:m],[:line,[[0,100],[0.01,95.8],[0.03,93.6],[0.05,92.3],[0.1,90.15],[0.17,88.3],[0.25,86.8],[0.37,85.2],[0.5,83.9],[0.62,82.95],[0.75,82.1],[0.87,81.45],[1,80.9]],:m],[:dot,0,100,:o,["Strike: 100","Strike: 100"],:right],[:dot,1,80.9,:g],[:text,1,86.5,["A year before: 80.9","A year: 80.9"],:g,:end],[:text,0.3,79,["Exercise now, below the line","Exercise now"],:t,:start],[:text,0.6,93,["Keep the option, above the line","Keep the option"],:t,:start],[:text,0.35,88.5,["Critical price line","Critical price"],:m,:start]],:ticks=>[[0,["At expiry","Expiry"]],[0.5,["6 months","6 months"]],[1,["1 year","1 year"]]]), [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Numerator term, N: 1.54","Numerator: 1.54"],:a], [["Denominator term, D: 1.81","Denominator: 1.81"],:v])
  end

  DRAWINGS["options/rho"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the interest rate","Value against the rate"], [0.0,0.1], ->(x) { OPTION.(:call, :r=>x) }, 0.05, ["Slope at 5%: 0.53 a point","0.53 a point"], :y, :place=>:upleft,:ticks=>[[0,"0%"],[0.05,"5%"],[0.1,"10%"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["N(d2): 0.560","N(d2): 0.560"],:e])
  end

  DRAWINGS["options/risk-neutral-density"] = lambda do |d|
    d.given(d.plot(["Density of the stock price at expiry","Density at expiry"],[50,170],[0,0.0236],[[:under,->(x){PDF.((Math.log(100/x)+0.03)/0.2)/(x*0.2)},50,170,:m],[:line,->(x){PDF.((Math.log(100/x)+0.03)/0.2)/(x*0.2)},:m],[:line,[[100,0],[100,0.01972]],:a,true],[:dot,100,0.01972,:a,["At 100: 0.0197","0.0197"],:upright]],:ticks=>[[50,"50"],[100,"100"],[170,"170"]]), [["Curvature at 100: 0.01876", "Curvature: 0.01876"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/risk-neutral-pricing"] = lambda do |d|
    d.given(d.plot(["Stock price after a year, and what the call pays","Stock price after a year"],[0,1],[80,130],[[:line,[[0,100],[1,120]],:m],[:line,[[0,100],[1,90]],:m],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,120,:a,["120, so it pays 20","120: pays 20"],:upleft],[:dot,1,90,:a,["90, so it pays 0","90: pays 0"],:downleft],[:text,0.4,112,["Chance: 50.4%","50.4%"],:t,:end],[:text,0.4,91,["Chance: 49.6%","49.6%"],:t,:end]],:left=>16), [["Average payoff: 10.08","Average: 10.08"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/sabr-model"] = lambda do |d|
    d.given(d.plot(["Implied volatility for each strike (%)","Implied volatility (%)"],[75,130],[18,25],[[:line,[75,80,85,90,95,100,105,110,115,120,125,130].map{|k| f=100.0; l=Math.log(f/k); m=(f*k)**0.25; z=0.2*m*l; x=Math.log((Math.sqrt(1+0.6*z+z*z)+z+0.3)/1.3); [k,100*2/m*(k==100 ? 1 : z/x)*(1+0.25/24*4/(m*m)-0.3*0.5*0.4*2/4/m+1.73/24*0.16)]},:m],[:dot,90,21.47,:o,["Strike of 90: 21.5%","90: 21.5%"],:upright]],:ticks=>[[75,"75"],[100,"100"],[130,"130"]]), [["Initial volatility: 2", "Alpha: 2"],:a],[["Price part: 9.74","Price part: 9.74"],:o],[["D: 1.000","D: 1"],:m],[["Smile: 1.036","Smile: 1.036"],:v],[["Second-order term, I: 0.0089", "I: 0.0089"],:y],[["1 year","1 year"],:g])
  end

  DRAWINGS["options/skew-index"] = lambda do |d|
    d.given(d.plot(["Returns that the options expect","Returns the options expect"],[-5,4],[0,1.2],[[:line,d.bell(0,1),:m,true],[:line,->(x){z=x-0.18; Math.exp(-0.5*(z/(z<0 ? 1.28 : 0.82))**2)},:a],[:text,-4.9,0.42,["Larger falls than rises","Larger falls"],:a,:start],[:text,1.5,0.9,["Dashed: symmetric curve","Dashed: symmetric"],:m,:start]],:ticks=>[[-4,["Large fall","Fall"]],[0,"0"],[3.2,["Large rise","Rise"]]],:xname=>"Return"), [["Skewness: -0.5","Skewness: -0.5"],:a], [["Index: 100 less 10 times skewness = 105","Index: 105"],:o])
  end

  DRAWINGS["options/stock-price-simulation"] = lambda do |d|
    d.given(d.plot(["Stock price over three steps","Stock price over three steps"],[0,3],[48,184],[[:line,[[0,100],[1,83.3]],:m,true],[:line,[[1,120],[2,100]],:m,true],[:line,[[1,83.3],[2,100]],:m,true],[:line,[[1,83.3],[2,69.4]],:m,true],[:line,[[2,144],[3,172.8]],:m,true],[:line,[[2,100],[3,120]],:m,true],[:line,[[2,100],[3,83.3]],:m,true],[:line,[[2,69.4],[3,83.3]],:m,true],[:line,[[2,69.4],[3,57.9]],:m,true],[:line,[[0,100],[1,120],[2,144]],:g],[:line,[[2,144],[3,120]],:o],[:dots,[[1,120],[1,83.3],[2,144],[2,100],[2,69.4],[3,172.8],[3,120],[3,83.3],[3,57.9]],:n],[:dot,0,100,:a,["Start: 100","100"],:up],[:dot,1,120,:g,"120",:up],[:dot,2,144,:g,"144",:up],[:text,1.05,170,["Other possible paths", "Other possible paths"],:m,:start],[:dot,3,120,:o,["End: 120","120"],:upleft]],:left=>10,:ticks=>[[1,["Step 1","1"]],[2,["Step 2","2"]],[3,["Step 3","3"]]]), [["Rise: times 1.2, up 20% each step","Rise: times 1.2"],:g],[["Fall: divided by 1.2, down 17%","Fall: 0.833"],:o],[["Two of the three steps are rises","Two rises"],:e],[["Three steps","3 steps"],:v])
  end

  DRAWINGS["options/strategy-payoff"] = lambda do |d|
    d.plot(["Result at expiry for each stock price","Result at expiry"],[80,120],[-13,17],[[:line,[[80,-5],[100,-5],[120,15]],:a,true],[:line,[[80,15],[100,-5],[120,-5]],:o,true],[:line,[[80,10],[100,-10],[120,10]],:m],[:dot,115,10,:a,["Call: 10","Call: 10"],:upleft],[:dot,115,-5,:o,["Put: -5","Put: -5"],:down],[:dot,115,5,:m,["Result: 5", "Result: 5"],:down],[:text,81,1.5,["Zero: no gain or loss","Zero"],:m,:start]],:ticks=>[[80,"80"],[100,"100"],[115,"115"]],:zero=>true,:xname=>"Stock price at expiry")
  end

  DRAWINGS["options/surface-svi-parametrization"] = lambda do |d|
    d.given(d.plot(["Total variance for each strike","Total variance"],[-0.4,0.4],[0.02,0.1],[[:line,->(k){0.02*(1-1.5*k+Math.sqrt((5*k-0.3)**2+0.91))},:m],[:line,[[-0.2,0.02],[-0.2,0.0582]],:g,true],[:dot,-0.2,0.0582,:g,["At k = -0.2: 0.058","k -0.2: 0.058"],:upright],[:dot,0,0.04,:a,["At the forward: 0.04","0.04"],:upright]],:ticks=>[[-0.4,"-0.4"],[-0.2,"-0.2"],[0,["Forward","Forward"]],[0.4,"0.4"]],:xname=>"Log strike"), [["Total variance at the forward, theta: 0.04","At the forward: 0.04"],:a],[["Tilt, rho: -0.3","Tilt: -0.3"],:v],[["Curvature, phi: 5","Curvature: 5"],:o],[["Log strike, k: -0.2, about 18% below the forward","Log strike: -0.2"],:g])
  end

  DRAWINGS["options/the-greeks"] = lambda do |d|
    d.plot(["Value of the call against the stock price","Value against the stock price"],[80,130],[0,33],[[:line,->(x){OPTION.(:call,:s=>x)},:m],[:line,[[100,10.45],[110,10.45]],:o],[:line,[[110,10.45],[110,16.85]],:a],[:line,[[88,2.77],[122,24.5]],:m,true],[:dot,100,10.45,:m],[:text,105,6.6,["The stock: 10","Stock: 10"],:o],[:text,111,12.6,["The call: 6.4","Call: 6.4"],:a,:start]],:ticks=>[[80,"80"],[100,"100"],[110,"110"],[130,"130"]])
  end

  DRAWINGS["options/theta"] = lambda do |d|
    cdf = ->(x) { 0.5 * (1 + Math.erf(x / Math.sqrt(2))) }
    call = ->(t) { u = [t, 0.0001].max; a = (0.07 * u) / (0.2 * Math.sqrt(u)); 100 * cdf.(a) - 100 * Math.exp(-0.05 * u) * cdf.(a - 0.2 * Math.sqrt(u)) }
    slope = ->(v) { call.(1) - 6.41 * v }
    line = (0..80).map { |i| [i / 80.0, call.(1 - i / 80.0)] }
    items = [[:line, [[0, slope.(0)], [0.62, slope.(0.62)]], :v, true], [:line, line, :m], [:dot, 0, call.(1), :m, ["Today: 10.45", "Today: 10.45"], :upright], [:text, 0.6, 3.6, ["Loss at the rate of today: 6.41 a year", "Rate today: 6.41 a year"], :v, :end], [:text, 0.98, 6.6, ["Largest loss just before expiry", "Largest loss"], :m, :end]]
    d.given(d.plot(["Value of the call", "Value of the call"], [0, 1], [0, 12.6], items, :left => 8, :ticks => [[0, "Today"], [0.5, "Half a year"], [1, "Expiry"]]),
            [["Stock: 100", "Stock: 100"], :a], [["Strike: 100", "Strike: 100"], :o], [["Volatility: 20%", "Vol.: 20%"], :v], [["1 year left", "1 year left"], :g], [["Rate: 5%", "Rate: 5%"], :y], [["Density 0.375, N(d2) 0.560", "Density 0.375, N(d2) 0.560"], :e], [["No dividend", "No dividend"], :m])
  end

  DRAWINGS["options/tian-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,133.9]],:a],[:line,[[0,100],[1,89.4]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,133.9,:a,["Up: 133.9","Up: 133.9"],:upleft],[:dot,1,89.4,:o,["Down: 89.4","Down: 89.4"],:downleft],[:text,0.42,121.2,"35%",:t,:end],[:text,0.42,84.5,"65%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Up factor: 1.339","Up: 1.339"],:a], [["Down factor: 0.894","Down: 0.894"],:o])
  end

  DRAWINGS["options/trigeorgis-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,122.4]],:a],[:line,[[0,100],[1,81.7]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,122.4,:a,["Up: 122.4","Up: 122.4"],:upleft],[:dot,1,81.7,:o,["Down: 81.7","Down: 81.7"],:downleft],[:text,0.42,116.4,"57%",:t,:end],[:text,0.42,81.3,"43%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Drift: 3%","Drift: 3%"],:y], [["Size of a move, in logs: 0.202","Move in logs: 0.202"],:v])
  end

  DRAWINGS["options/turnbull-wakeman-approximation"] = lambda do |d|
    d.given(d.plot(["The average price, and the last price dashed","Average, and last price dashed"],[50,170],[0,1.16],[[:line,->(x){Math.exp(-0.5*((Math.log(x/105.1)+0.02)/0.2)**2)*0.58*100/x},:m,true],[:line,->(x){Math.exp(-0.5*((Math.log(x/102.54)+0.0067)/0.116)**2)*100/x},:a],[:line,[[100,0],[100,1.0]],:o],[:text,114,0.95,["Average price","Average price"],:a,:start],[:text,138,0.36,["Last price","Last price"],:m,:start]],:ticks=>[[50,"50"],[100,["Strike: 100","100"]],[170,"170"]]), ["Expected average price: 102.5", :a, :line], ["Strike: 100", :o, :line], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Weight on the average, N(d1): 0.608","Weight, N(d1): 0.608"],:e], [["Chance of ending above the strike, N(d2): 0.563","Chance above strike, N(d2): 0.563"],:e])
  end

  DRAWINGS["options/vega"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the volatility","Value against the volatility"], [0.1,0.3], ->(x) { OPTION.(:call, :v=>x) }, 0.2, ["Slope at 20%: 0.375 a point","0.375 a point"], :v, :place=>:upleft,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.3,"30%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e])
  end

  DRAWINGS["options/volatility-risk-premium"] = lambda do |d|
    implied, realized = [18.5, 18.0, 18.8, 19.6, 19.0, 18.4, 18.9, 20.4, 21.2, 20.1, 19.2, 18.7, 19.0, 19.5, 20.0], [15.2, 14.6, 15.0, 16.1, 16.4, 15.3, 14.8, 17.2, 22.4, 19.0, 15.6, 14.2, 14.0, 14.6, 15.0]
    line = ->(q) { q.each_with_index.map { |v, i| [i - 14, v] } }
    items = [[:fill, line.(implied) + line.(realized).reverse, :n], [:line, line.(realized), :o], [:line, line.(implied), :a], [:dot, 0, 20, :a, ["Implied: 20%", "Implied: 20%"], :right], [:dot, 0, 15, :o, ["Realized: 15%", "Realized: 15%"], :right], [:gap, 0, 15, 20, :m, ["5 points", "5 points"], :right]]
    d.given(d.plot(["Volatility", "Volatility"], [-14, 0], [12.5, 23.5], items, :right => [150, 104], :ticks => [[-12, "A year ago"], [0, "Now"]]), [["Implied volatility, from option prices", "Implied volatility"], :a, :line], [["Realized volatility afterwards", "Realized volatility afterwards"], :o, :line])
  end

  DRAWINGS["options/volatility-skew"] = lambda do |d|
    d.plot(["Implied volatility from low to high strikes (%)","Implied volatility (%)"],[0,10],[15,31],[[:line,->(x){19+0.2353*(x-7)**2*(x<7 ? 1 : 0.7)},:m],[:dot,1.95,25.0,:o,["Put with a delta of 25: 25%","Put: 25%"],:upright],[:dot,7,19.0,:a,["Call with a delta of 25: 19%","Call: 19%"],:down]],:ticks=>[[1.95,["Low strike","Low strike"]],[7,["High strike","High strike"]]])
  end

  DRAWINGS["options/volatility-surface"] = lambda do |d|
    d.given(d.plot(["Implied volatility for each strike (%)","Implied volatility (%)"],[75,130],[17,27],[[:line,->(x){k=Math.log(x/100); 100*Math.sqrt(0.02*(1-1.5*k+Math.sqrt((5*k-0.3)**2+0.91)))},:a],[:dot,100,20,:a,["At 100: 20%","At 100: 20%"],:upright]],:ticks=>[[75,"75"],[100,"100"],[130,"130"]]), [["Total variance at 100: 0.04","Variance: 0.04"],:a],[["1 year","1 year"],:g])
  end

  DRAWINGS["options/heston-nandi-garch-model"] = lambda do |d|
    d.given(d.plot(["Variance of tomorrow, for each surprise of today", "Variance, for each surprise"],[-3.1, 3.1],[0.6, 1.42],[[:line,[[-3,1.312],[-2.925,1.287],[-2.85,1.261],[-2.775,1.236],[-2.7,1.212],[-2.625,1.188],[-2.55,1.165],[-2.475,1.143],[-2.4,1.121],[-2.325,1.099],[-2.25,1.078],[-2.175,1.058],[-2.1,1.038],[-2.025,1.019],[-1.95,1],[-1.875,0.982],[-1.8,0.964],[-1.725,0.948],[-1.65,0.931],[-1.575,0.915],[-1.5,0.9],[-1.425,0.885],[-1.35,0.871],[-1.275,0.858],[-1.2,0.845],[-1.125,0.832],[-1.05,0.82],[-0.975,0.809],[-0.9,0.798],[-0.825,0.788],[-0.75,0.778],[-0.675,0.769],[-0.6,0.76],[-0.525,0.753],[-0.45,0.745],[-0.375,0.738],[-0.3,0.732],[-0.225,0.726],[-0.15,0.721],[-0.075,0.717],[0,0.712],[0.075,0.709],[0.15,0.706],[0.225,0.704],[0.3,0.702],[0.375,0.701],[0.45,0.7],[0.525,0.7],[0.6,0.7],[0.675,0.702],[0.75,0.703],[0.825,0.705],[0.9,0.708],[0.975,0.711],[1.05,0.715],[1.125,0.72],[1.2,0.724],[1.275,0.73],[1.35,0.736],[1.425,0.743],[1.5,0.75],[1.575,0.758],[1.65,0.766],[1.725,0.775],[1.8,0.784],[1.875,0.795],[1.95,0.805],[2.025,0.816],[2.1,0.828],[2.175,0.84],[2.25,0.853],[2.325,0.867],[2.4,0.88],[2.475,0.895],[2.55,0.91],[2.625,0.926],[2.7,0.942],[2.775,0.959],[2.85,0.976],[2.925,0.994],[3,1.012]],:m],[:dot,-2,1.0125,:y,["Fall of 2: 1.01", "Fall: 1.01"],:upright],[:dot,2,0.8125,:n,["Rise of 2: 0.81", "Rise: 0.81"],:downright],[:text,3,1.36,["Variance tomorrow","Variance tomorrow"],:m,:end]],:ticks=>[[-2,["Fall of 2", "Fall of 2"]],[0,["None", "None"]],[2,["Rise of 2", "Rise of 2"]]],:xname=>["Unexpected return today", "Unexpected return"]), [["Base level, omega: 0.1", "Base: 0.1"],:a], [["Weight on today, beta: 0.6", "Weight: 0.6"],:o], [["Variance today: 1", "Today: 1"],:v], [["Weight of the surprise, alpha: 0.05", "Surprise: 0.05"],:g], [["Asymmetry, gamma: 0.5", "Gamma: 0.5"],:e])
  end

  DRAWINGS["options/local-volatility-surface"] = lambda do |d|
    d.given(d.plot(["Expected variance up to one and two years, by strike", "Variance, by strike"],[79.0, 121.0],[1.8, 11.2],[[:line,[[80,5.214],[80.5,5.155],[81,5.098],[81.5,5.041],[82,4.986],[82.5,4.932],[83,4.879],[83.5,4.827],[84,4.776],[84.5,4.726],[85,4.677],[85.5,4.629],[86,4.582],[86.5,4.535],[87,4.49],[87.5,4.446],[88,4.403],[88.5,4.36],[89,4.318],[89.5,4.278],[90,4.238],[90.5,4.199],[91,4.16],[91.5,4.123],[92,4.086],[92.5,4.051],[93,4.016],[93.5,3.981],[94,3.948],[94.5,3.915],[95,3.883],[95.5,3.851],[96,3.821],[96.5,3.791],[97,3.762],[97.5,3.733],[98,3.705],[98.5,3.678],[99,3.651],[99.5,3.625],[100,3.6],[100.5,3.575],[101,3.551],[101.5,3.528],[102,3.505],[102.5,3.483],[103,3.461],[103.5,3.44],[104,3.419],[104.5,3.399],[105,3.38],[105.5,3.361],[106,3.343],[106.5,3.325],[107,3.307],[107.5,3.291],[108,3.274],[108.5,3.259],[109,3.243],[109.5,3.229],[110,3.214],[110.5,3.2],[111,3.187],[111.5,3.174],[112,3.162],[112.5,3.15],[113,3.138],[113.5,3.127],[114,3.117],[114.5,3.106],[115,3.097],[115.5,3.087],[116,3.078],[116.5,3.07],[117,3.061],[117.5,3.054],[118,3.046],[118.5,3.039],[119,3.033],[119.5,3.027],[120,3.021]],:n],[:line,[[80,10.437],[80.5,10.372],[81,10.308],[81.5,10.246],[82,10.185],[82.5,10.124],[83,10.065],[83.5,10.007],[84,9.95],[84.5,9.894],[85,9.839],[85.5,9.785],[86,9.732],[86.5,9.68],[87,9.63],[87.5,9.579],[88,9.53],[88.5,9.482],[89,9.435],[89.5,9.389],[90,9.343],[90.5,9.299],[91,9.255],[91.5,9.212],[92,9.17],[92.5,9.129],[93,9.088],[93.5,9.048],[94,9.01],[94.5,8.971],[95,8.934],[95.5,8.897],[96,8.862],[96.5,8.826],[97,8.792],[97.5,8.758],[98,8.725],[98.5,8.693],[99,8.661],[99.5,8.63],[100,8.6],[100.5,8.57],[101,8.541],[101.5,8.513],[102,8.485],[102.5,8.458],[103,8.431],[103.5,8.405],[104,8.38],[104.5,8.355],[105,8.331],[105.5,8.307],[106,8.284],[106.5,8.262],[107,8.24],[107.5,8.218],[108,8.197],[108.5,8.177],[109,8.157],[109.5,8.138],[110,8.119],[110.5,8.101],[111,8.083],[111.5,8.065],[112,8.048],[112.5,8.032],[113,8.016],[113.5,8.001],[114,7.986],[114.5,7.971],[115,7.957],[115.5,7.943],[116,7.93],[116.5,7.917],[117,7.904],[117.5,7.892],[118,7.881],[118.5,7.87],[119,7.859],[119.5,7.848],[120,7.838]],:m],[:gap,100,3.6,8.6,:a,["Extra variance in year two: 0.05", "Extra: 0.05"],:right],[:text,121,10.6,["Total variance up to one or two years", "Variance"],:t,:end],[:text,119,8.9,["Two years", "2 years"],:m,:end],[:text,119,4.1,["One year", "1 year"],:n,:end]],:ticks=>[[80,["80", "80"]],[100,["100", "100"]],[120,["120", "120"]]],:xname=>"Strike"), [["Shape of the curve, g(k): 0.8", "Shape, g(k): 0.8"],:o])
  end

  DRAWINGS["options/model-free-implied-volatility"] = lambda do |d|
    d.given(d.signed(nil,[0.22, 0.48, 1.03, 2.09, 3.95, 1.83, 0.67, 0.18, 0.03],:g,:labels=>["80","85","90","95","100","105","110","115","120"],:xname=>"Strike"), [["Strikes K, from 80 to 120", "Strikes: 80 to 120"],:v], [["Gap between strikes, delta K: 5", "Gap: 5"],:o], [["Time to expiry, T: 0.25 years", "Years: 0.25"],:a], [["Interest, R: 0.04", "Interest: 0.04"],:e], [["Forward price, F: 100", "Forward: 100"],:y], [["Bars: price of the option at each strike", "Bars: option price"],:m])
  end

  DRAWINGS["options/risk-neutral-moments"] = lambda do |d|
    d.given(d.plot(["How likely each price is in three months, according to the options", "How likely each price is"],[60.0, 130.0],[0.0, 0.11],[[:line,[[60,0.001],[60.875,0.002],[61.75,0.002],[62.625,0.002],[63.5,0.003],[64.375,0.003],[65.25,0.004],[66.125,0.004],[67,0.005],[67.875,0.005],[68.75,0.006],[69.625,0.007],[70.5,0.007],[71.375,0.008],[72.25,0.009],[73.125,0.01],[74,0.011],[74.875,0.012],[75.75,0.014],[76.625,0.015],[77.5,0.016],[78.375,0.018],[79.25,0.019],[80.125,0.021],[81,0.022],[81.875,0.024],[82.75,0.026],[83.625,0.028],[84.5,0.03],[85.375,0.033],[86.25,0.035],[87.125,0.038],[88,0.041],[88.875,0.045],[89.75,0.048],[90.625,0.052],[91.5,0.057],[92.375,0.061],[93.25,0.066],[94.125,0.071],[95,0.075],[95.875,0.08],[96.75,0.084],[97.625,0.088],[98.5,0.092],[99.375,0.095],[100.25,0.097],[101.125,0.098],[102,0.099],[102.875,0.098],[103.75,0.097],[104.625,0.094],[105.5,0.091],[106.375,0.087],[107.25,0.082],[108.125,0.077],[109,0.071],[109.875,0.065],[110.75,0.059],[111.625,0.053],[112.5,0.047],[113.375,0.041],[114.25,0.036],[115.125,0.031],[116,0.026],[116.875,0.022],[117.75,0.018],[118.625,0.015],[119.5,0.012],[120.375,0.01],[121.25,0.008],[122.125,0.006],[123,0.005],[123.875,0.004],[124.75,0.003],[125.625,0.002],[126.5,0.002],[127.375,0.001],[128.25,0.001],[129.125,0.001],[130,0.001]],:m],[:line,[[60,0],[60.875,0],[61.75,0],[62.625,0],[63.5,0.001],[64.375,0.001],[65.25,0.001],[66.125,0.001],[67,0.002],[67.875,0.002],[68.75,0.002],[69.625,0.003],[70.5,0.004],[71.375,0.004],[72.25,0.005],[73.125,0.006],[74,0.007],[74.875,0.009],[75.75,0.01],[76.625,0.012],[77.5,0.014],[78.375,0.016],[79.25,0.019],[80.125,0.022],[81,0.025],[81.875,0.028],[82.75,0.031],[83.625,0.035],[84.5,0.039],[85.375,0.043],[86.25,0.047],[87.125,0.051],[88,0.055],[88.875,0.059],[89.75,0.063],[90.625,0.068],[91.5,0.071],[92.375,0.075],[93.25,0.078],[94.125,0.081],[95,0.084],[95.875,0.086],[96.75,0.088],[97.625,0.089],[98.5,0.089],[99.375,0.089],[100.25,0.089],[101.125,0.088],[102,0.086],[102.875,0.084],[103.75,0.082],[104.625,0.079],[105.5,0.075],[106.375,0.072],[107.25,0.068],[108.125,0.064],[109,0.06],[109.875,0.056],[110.75,0.051],[111.625,0.047],[112.5,0.043],[113.375,0.039],[114.25,0.035],[115.125,0.032],[116,0.028],[116.875,0.025],[117.75,0.022],[118.625,0.019],[119.5,0.017],[120.375,0.014],[121.25,0.012],[122.125,0.011],[123,0.009],[123.875,0.008],[124.75,0.006],[125.625,0.005],[126.5,0.004],[127.375,0.004],[128.25,0.003],[129.125,0.002],[130,0.002]],:n,true],[:text,72,0.021,["Large falls", "Falls"],:t,:mid],[:text,122,0.033,["Dashed: normal", "Normal"],:n,:mid],[:text,106,0.104,["Risk-neutral, from options", "Risk-neutral"],:m,:start]],:ticks=>[[70,["70", "70"]],[100,["Price today: 100", "100"]],[128,["128", "128"]]],:xname=>"Price in three months"), [["Interest rate, r: 0.04", "Interest: 0.04"],:a], [["Years, T: 0.25", "Years: 0.25"],:o], [["Direction term, W: -0.0014", "W: -0.0014"],:v], [["Size term, V: 0.0113", "V: 0.0113"],:g], [["Mean, mu: -0.0055", "Mean: -0.0055"],:y])
  end

  DRAWINGS["options/touch-options"] = lambda do |d|
    d.given(d.plot(["Price of the stock", "Price of the stock"], [0, 40], [93, 115], [[:level, 110, :o, nil], [:line, ->(x) { 100 + 12 * Math.sin(Math::PI * x / 35.0) }, :a], [:dot, 11, 110, :o, nil]], :ticks => [[0, "Start"], [20, "Middle"], [40, "Expiry"]]), ["Price of the stock", :a, :line], ["Barrier: 110", :o, :dash], ["First touch: the option pays out", :o, :dot])
  end

  DRAWINGS["options/autocallable-note"] = lambda do |d|
    early = [[0, 100], [0.25, 93], [0.5, 97], [0.75, 86], [1, 91], [1.25, 84], [1.5, 96], [1.75, 99], [2, 106]]
    loss = [[0, 100], [0.25, 104], [0.5, 92], [0.75, 95], [1, 82], [1.25, 85], [1.5, 74], [1.75, 79], [2, 72], [2.25, 63], [2.5, 67], [2.75, 55], [3, 50]]
    levels = [[100, "Repaid early above 100", 3.1, :end], [70, "Coupon above 70", 0.02, :start], [60, "Loss below 60 at the end", 0.02, :start]].flat_map { |v, l, x, at| [[:level, v, :m, nil], [:text, x, v - 6.5, [l, l], :m, at]] }
    items = levels + [[:line, early, :g], [:line, loss, :e], [:dot, 2, 106, :g, ["Year 2: 100 repaid", "Repaid: 100"], :up], [:dot, 3, 50, :e, ["Year 3: 50 repaid", "Repaid: 50"], :left]]
    d.given(d.plot(["Price of the stock, 100 at the start", "Price of the stock, 100 at the start"], [0, 3.12], [42, 122], items, :ticks => [[0, "Start"], [1, "Year 1"], [2, "Year 2"], [3, "Year 3"]]),
            [["Issue price: 100", "Issue price: 100"], :a], [["Value today of what is repaid, on average: 90", "Repaid, on average: 90"], :o], [["Years of coupons, on average: 1.25", "Years of coupons: 1.25"], :v])
  end

  DRAWINGS["options/volatility-swap"] = lambda do |d|
    curve = ->(v) { (v * v - 529) / 46.0 }
    items = [[:line, curve, :a], [:line, ->(v) { v - 20.0 }, :o], [:dot, 20, 0, :o, ["Strike: 20%", "20%"], :upleft], [:dot, 23, 0, :a, ["Strike: 23%", "23%"], :downright],
             [:text, 34.5, 21.5, ["Variance swap", "Variance swap"], :a, :end], [:text, 44.5, 7, ["Volatility swap", "Volatility swap"], :o, :end]]
    d.plot(["Payoff in points of volatility", "Payoff in points of volatility"], [5, 45], [-17, 34], items, :ticks => [[10, "10%"], [20, "20%"], [30, "30%"], [40, "40%"]], :xname => ["Volatility the stock realizes", "Realized volatility"], :zero => true)
  end

  DRAWINGS["options/weighted-variance-swap"] = lambda do |d|
    side = ->(v) { Math.exp(-0.5 * ((v - 100) / (v < 100 ? 13.0 : 7.0))**2) }
    items = [[:under, side, 60, 100, :a], [:under, side, 100, 125, :n], [:line, side, :m], [:at, 100, :m, ["Forward price: 100", "Forward: 100"]],
             [:text, 80, 0.72, ["Below: 0.026", "Below: 0.026"], :a, :end], [:text, 109, 0.72, ["Above: 0.014", "Above: 0.014"], :m, :start]]
    d.given(d.plot(["Variance expected at each price of the stock", "Variance expected at each price"], [60, 125], [0, 1.12], items, :ticks => [[70, "70"], [120, "120"]]), [["Fair variance, both together: 0.040", "Fair variance, both: 0.040"], :o])
  end

  # a thousand simulated years as a cloud of paths, with their endings counted beside it
  DRAWINGS["options/monte-carlo-simulation"] = lambda do |d|
    counts = [0, 0, 1, 2, 5, 5, 7, 17, 25, 22, 22, 39, 52, 51, 67, 62, 70, 65, 56, 62, 45, 45, 43, 47, 37, 33, 25, 17, 17, 14, 10, 6, 8, 7, 3, 3, 5, 2, 1, 0, 1, 0, 1, 0]
    ends = counts.each_with_index.flat_map { |n, i| (1..n).map { |k| 60 + 2.5 * (i + (k - 0.5) / n) } }
    chance = Random.new(5)
    normal = -> { Math.sqrt(-2 * Math.log(1 - chance.rand)) * Math.cos(2 * Math::PI * chance.rand) }
    steps = 12
    # a random walk from 100 that is bent to arrive at each ending, with a volatility of 15% a year
    paths = ends.shuffle(:random => chance).map do |last|
      walk = (1..steps).inject([0.0]) { |sum, _| sum << (sum.last + normal.call * 0.15 / Math.sqrt(steps)) }
      (0..steps).map { |i| 100 * Math.exp(walk[i] + i / steps.to_f * (Math.log(last / 100.0) - walk.last)) }
    end
    bars = counts.each_with_index.reject { |n, _| n.zero? }.map do |n, i|
      low, high, far = 60 + i * 2.5 + 0.2, 62.5 + i * 2.5 - 0.2, 1.03 + n / 70.0 * 0.27
      [:block, [[1.03, low], [far, low], [far, high], [1.03, high]], :b]
    end
    d.given(d.plot(["Value of the investment", "Value of the investment"], [0, 1.3], [60, 170],
                   [[:cloud, paths, :a, (0..steps).map { |i| i / steps.to_f }], *bars, [:line, [[0, 100], [1, 106.2], [1.3, 106.2]], :t],
                    [:text, 0, d.s(114, 128), ["Start: 100", "Start:|100"], :t, :start], [:text, 1.3, 146, ["Average:|106.2", "Average:|106.2"], :t, :end]],
                   :ticks => [[0, "Now"], [0.5, "Half a year"], [1, "One year"]], :high => d.s(240, 210)),
            ["Simulated values, 106,184 together", :a, :line], ["1,000 simulations", :o], ["Average", :t, :line])
  end

  # random paths of a price, with their average and the one in the middle
  DRAWINGS["options/geometric-brownian-motion"] = lambda do |d|
    rest = [[[0,100],[0.25,112.581],[0.5,117.931],[0.75,104.921],[1,107.592],[1.25,92.97],[1.5,105.516],[1.75,108.548],[2,106.352],[2.25,110.319],[2.5,113.359],[2.75,85.479],[3,80.616],[3.25,58.576],[3.5,47.695],[3.75,39.688],[4,41.353],[4.25,38.658],[4.5,39.239],[4.75,45.092],[5,39.296],[5.25,40.646],[5.5,38.701],[5.75,32.054],[6,26.248],[6.25,24.924],[6.5,30.589],[6.75,33.13],[7,30.914],[7.25,34.155],[7.5,28.527],[7.75,29.308],[8,27.113],[8.25,24.88],[8.5,25.459],[8.75,24.646],[9,28.636],[9.25,29.18],[9.5,39.163],[9.75,35.345],[10,35.701]],[[0,100],[0.25,99.736],[0.5,89.983],[0.75,84.675],[1,69.314],[1.25,81.121],[1.5,80.863],[1.75,79.614],[2,95.599],[2.25,88.528],[2.5,83.993],[2.75,78.625],[3,78.122],[3.25,64.667],[3.5,67.791],[3.75,55.385],[4,65.554],[4.25,80.149],[4.5,63.573],[4.75,93.309],[5,77.556],[5.25,73.475],[5.5,66.815],[5.75,74.381],[6,79.821],[6.25,76.769],[6.5,50.958],[6.75,50.583],[7,55.336],[7.25,67.395],[7.5,72.052],[7.75,60.13],[8,49.19],[8.25,44.638],[8.5,42.954],[8.75,33.757],[9,37.672],[9.25,36.333],[9.5,40.447],[9.75,51.692],[10,57.695]],[[0,100],[0.25,110.448],[0.5,125.373],[0.75,131.777],[1,111.51],[1.25,105.436],[1.5,108.206],[1.75,123.17],[2,129.914],[2.25,122.958],[2.5,122.773],[2.75,132.08],[3,127.302],[3.25,109.694],[3.5,102.198],[3.75,100.164],[4,82.564],[4.25,96.288],[4.5,85.997],[4.75,89.032],[5,80.479],[5.25,73.831],[5.5,85.568],[5.75,93.364],[6,106.075],[6.25,109.542],[6.5,107.06],[6.75,111.462],[7,104.236],[7.25,139.51],[7.5,143.653],[7.75,136.454],[8,108.812],[8.25,100.549],[8.5,80.657],[8.75,62.754],[9,82.551],[9.25,93.36],[9.5,74.857],[9.75,80.533],[10,80.252]],[[0,100],[0.25,95.421],[0.5,78.426],[0.75,72.7],[1,95.398],[1.25,96.734],[1.5,113.453],[1.75,119.723],[2,157.961],[2.25,158.51],[2.5,190.213],[2.75,183.368],[3,186.155],[3.25,192.913],[3.5,190.366],[3.75,171.754],[4,172.101],[4.25,128.659],[4.5,139.285],[4.75,140.169],[5,141.782],[5.25,160.592],[5.5,172.669],[5.75,140.893],[6,168.961],[6.25,167.316],[6.5,161.148],[6.75,152.162],[7,145.875],[7.25,114.962],[7.5,106.217],[7.75,94.08],[8,141.828],[8.25,126.316],[8.5,122.761],[8.75,88.231],[9,90.796],[9.25,98.62],[9.5,134.658],[9.75,111.013],[10,108.329]],[[0,100],[0.25,109.301],[0.5,101.689],[0.75,151.764],[1,109.708],[1.25,105.283],[1.5,125.076],[1.75,149.574],[2,149.748],[2.25,175.577],[2.5,176.472],[2.75,203.25],[3,182.713],[3.25,158.551],[3.5,129.464],[3.75,132.478],[4,152.851],[4.25,120.547],[4.5,122.661],[4.75,174.339],[5,176.74],[5.25,146.605],[5.5,160.52],[5.75,159.816],[6,140.907],[6.25,137.508],[6.5,140.559],[6.75,143.085],[7,161.23],[7.25,140.905],[7.5,165.325],[7.75,188.763],[8,161.882],[8.25,166.082],[8.5,152.768],[8.75,139.971],[9,127.299],[9.25,124.149],[9.5,121.596],[9.75,147.081],[10,157.617]],[[0,100],[0.25,97.45],[0.5,102.416],[0.75,94.923],[1,101.808],[1.25,97.183],[1.5,127.748],[1.75,158.127],[2,151.641],[2.25,165.11],[2.5,144.808],[2.75,125.873],[3,114.364],[3.25,102.73],[3.5,86.64],[3.75,119.673],[4,125.822],[4.25,112.586],[4.5,96.126],[4.75,117.909],[5,107.236],[5.25,89.257],[5.5,83.353],[5.75,81.99],[6,107.243],[6.25,95.802],[6.5,98.076],[6.75,107.946],[7,134.729],[7.25,142.262],[7.5,117.889],[7.75,137.675],[8,153.007],[8.25,116.434],[8.5,151.405],[8.75,152.833],[9,142.023],[9.25,183.67],[9.5,189.593],[9.75,177.548],[10,203.399]],[[0,100],[0.25,100.988],[0.5,80.34],[0.75,74.314],[1,70.398],[1.25,75.454],[1.5,76.298],[1.75,86.759],[2,88.27],[2.25,90.652],[2.5,98.145],[2.75,93.633],[3,79.873],[3.25,88.733],[3.5,91.943],[3.75,105.538],[4,118.517],[4.25,127.683],[4.5,143.52],[4.75,151.588],[5,142.19],[5.25,135.781],[5.5,180.565],[5.75,173.409],[6,157.584],[6.25,166.705],[6.5,175.832],[6.75,173.58],[7,148.878],[7.25,168.759],[7.5,208.616],[7.75,176.517],[8,161.15],[8.25,175.876],[8.5,229.812],[8.75,234.082],[9,261.643],[9.25,323.679],[9.5,302.577],[9.75,334],[10,370.617]]]
    one = [[0,100],[0.125,105.773],[0.25,117.672],[0.375,124.265],[0.5,110.351],[0.625,123.861],[0.75,132.419],[0.875,127.547],[1,138.323],[1.125,146.603],[1.25,154.222],[1.375,157.728],[1.5,170.43],[1.625,160.723],[1.75,161.075],[1.875,156.053],[2,169.556],[2.125,173.619],[2.25,171.625],[2.375,161.071],[2.5,159.817],[2.625,163.1],[2.75,161.515],[2.875,188.919],[3,214.34],[3.125,163.935],[3.25,136.808],[3.375,136.935],[3.5,133.512],[3.625,139.257],[3.75,145.305],[3.875,185.478],[4,168.082],[4.125,164.658],[4.25,208.514],[4.375,227.708],[4.5,249.101],[4.625,240.521],[4.75,205.916],[4.875,213.727],[5,220.463],[5.125,197.357],[5.25,187.17],[5.375,189.396],[5.5,174.706],[5.625,176.293],[5.75,181.588],[5.875,185.858],[6,179.603],[6.125,195.037],[6.25,218.586],[6.375,230.599],[6.5,215.586],[6.625,237.562],[6.75,229.685],[6.875,257.09],[7,233.975],[7.125,262.874],[7.25,267.471],[7.375,238.896],[7.5,235.616],[7.625,241.63],[7.75,253.613],[7.875,233.014],[8,211.265],[8.125,220.026],[8.25,213.515],[8.375,223.219],[8.5,246.702],[8.625,211.192],[8.75,221.233],[8.875,256.871],[9,253.784],[9.125,237.449],[9.25,262.226],[9.375,274.666],[9.5,307.983],[9.625,302.746],[9.75,263.8],[9.875,265.865],[10,258.571]]
    d.given(d.plot(["Price of the stock", "Price of the stock"], [0, 12.6], [0, 440],
                   rest.map { |q| [:line, q, :n, true] } + [[:line, one, :e], [:line, (0..40).map { |i| [i / 4.0, 100 * Math.exp(0.02 * i)] }, :o], [:line, (0..40).map { |i| [i / 4.0, 100 * Math.exp(0.00875 * i)] }, :t],
                    [:dot, 0, 100, :a], [:text, 0, 40, ["Now: 100", "Now: 100"], :a, :start], [:dot, 10, 258.6, :e, "259", :right], [:dot, 10, 222.6, :o, "223", :right], [:text, 10.3, 134, "142", :t, :start]],
                   :ticks => [[0, "Now"], [5, "Year 5"], [10, "Year 10"]], :high => d.s(230, 210)),
            ["Average of all paths, 8% a year", :o, :line], [["Median path, 3.5% a year", "Median: 3.5% a year"], :t, :line], ["One path, with a random part of 2", :e, :line], ["Other paths", :n, :dash], ["Volatility: 30%", :v], ["10 years", :g])
  end

  # the implied volatility of each strike: a smile, a skew and the flat line of the model
  DRAWINGS["options/volatility-smile"] = lambda do |d|
    smile = ->(k) { 16 + 0.018 * (k - 100)**2 }
    skew = ->(k) { 20 - 0.34 * (k - 100) + 0.0045 * (k - 100)**2 }
    d.given(d.plot(["Implied volatility (%)", "Implied volatility (%)"], [70, 130], [8, 38],
                   [[:line, [[100, 8], [100, 34]], :m, true], [:text, 101, 35, ["Price of the stock now", "Price now"], :m, :start], [:line, [[70, 18], [130, 18]], :m], [:line, smile, :a], [:line, skew, :o]],
                   :ticks => [[75, "75"], [100, "100"], [125, "125"]], :xname => ["Strike price", "Strike price"]),
            ["Smile, usual for currencies", :a, :line], ["Skew, usual for stock indices", :o, :line], ["Black-Scholes: the same at every strike", :m, :line])
  end

  # a volatility that moves at random around its long-term level
  DRAWINGS["options/stochastic-volatility"] = lambda do |d|
    walk = [[0, 30.0], [1, 34.1], [2, 26.0], [3, 26.7], [4, 29.9], [5, 26.0], [6, 18.2], [7, 18.2], [8, 20.5], [9, 24.7], [10, 17.8], [11, 11.4], [12, 15.7], [13, 18.3], [14, 24.3], [15, 27.6], [16, 26.1], [17, 23.9], [18, 32.8], [19, 29.7], [20, 24.5], [21, 18.0], [22, 18.8], [23, 19.6], [24, 18.1], [25, 18.2], [26, 19.6], [27, 22.5], [28, 26.5], [29, 26.4], [30, 15.5], [31, 19.0], [32, 11.5], [33, 12.7], [34, 8.9], [35, 11.6], [36, 10.0], [37, 13.0], [38, 24.0], [39, 23.2], [40, 26.2], [41, 18.4], [42, 17.4], [43, 20.4], [44, 20.0], [45, 21.5], [46, 21.7], [47, 16.4], [48, 19.3]]
    d.given(d.plot(["Volatility of the stock over four years", "Volatility over four years"], [d.s(-6, -14), 48], [0, 42],
                   [[:line, walk, :t], [:line, [[0, 20], [48, 20]], :g, true],
                    [:dot, 0, 30, :a, ["Now: 30%", "Now: 30%"], :left], [:dot, 1, 34.1, :m, ["Next month: 34%", "34%"], :right]],
                   :ticks => [[0, ["Start", "Start"]], [12, ["Year 1", "1"]], [24, ["Year 2", "2"]], [36, ["Year 3", "3"]], [48, ["Year 4", "4"]]], :high => d.s(220, 200)),
            ["Long-term level: 20%", :g, :dash], ["Mean reversion speed: 2", :o], ["Size of the swings: 0.4", :v], ["One month: 1/12", :e], ["Random draw: 1", :m])
  end

  # what a call and a put are worth at expiration
  DRAWINGS["options/call-and-put-options"] = lambda do |d|
    d.given(d.plot(["Value at expiration for each stock price", "Value at expiration"], [60, 140], [0, 46],
                   [[:line, [[60, 0], [100, 0], [140, 40]], :g], [:line, [[60, 40], [100, 0], [140, 0]], :v], [:line, [[100, 0], [100, 38]], :o, true], [:text, 100, 41, ["Strike price: 100", "Strike: 100"], :o],
                    [:line, [[120, 0], [120, 20]], :a, true], [:dot, 120, 20, :a, ["Stock at 120, call worth 20", "At 120: 20"], :upleft], [:text, 133, 24, "Call", :g], [:text, 67, 24, "Put", :v]],
                   :ticks => [[60, "60"], [80, "80"], [100, "100"], [120, "120"], [140, "140"]], :xname => ["Price of the stock", "Price of the stock"], :high => d.s(220, 200)),
            ["Call, the right to buy", :g, :line], ["Put, the right to sell", :v, :line])
  end

  # the variance of each expiry, with a step on the day of the announcement
  DRAWINGS["options/earnings-volatility"] = lambda do |d|
    d.plot(["Variance up to the expiry", "Variance up to the expiry"], [0, 42], [0, 0.0185],
           [[:line, [[0, 0], [20, 0.0045]], :o], [:line, [[20, 0.0045], [20, 0.0109]], :m, true], [:line, [[20, 0.0109], [42, 0.01585]], :a],
            [:dot, 20, 0.0045, :o, ["Just before: 0.0045", "Before: 0.0045"], :right], [:dot, 20, 0.0109, :a, ["Right after: 0.0109", "After: 0.0109"], :upleft]],
           :ticks => [[0, "Now"], [20, ["Announcement", "Announcement"]], [40, ["40 days", "40 days"]]], :xname => ["Expiry of the options", "Expiry of the options"], :high => d.s(230, 210))
  end

  DRAWINGS["options/implied-dividends"] = lambda do |d|
    d.rows(50, [["Stock price: 50", "Stock price: 50"], :a, [[50, :a, nil, "50"]]], [["The same shares through options: 47", "Through options: 47"], :o, [[47, :o, nil, "47"]], 50]) .then { |y| d.given(y, [["Dividends the options expect: 3", "Dividends expected: 3"], :m]) }
  end

  # the prices at expiration as the options have them, and as an investor who wants a reward for risk expects them
  DRAWINGS["options/option-implied-returns"] = lambda do |d|
    priced, expected = d.bell(1.0, 0.2), d.bell(1.04, 0.2)
    d.given(d.plot(["Probability density", "Probability density"], [0.4, 1.7], [0, 1.2],
                   [[:line, priced, :n, true], [:line, expected, :a], [:line, [[1, 0], [1, 1]], :n, true], [:line, [[1.04, 0], [1.04, 1]], :a],
                    [:text, 0.97, 1.08, ["Forward price: 1", "Forward: 1"], :m, :end], [:text, 1.07, 1.08, ["Expected price: 1.04", "Expected: 1.04"], :a, :start]],
                   :ticks => [[0.6, "0.6"], [0.8, "0.8"], [1.0, "1"], [1.2, "1.2"], [1.4, "1.4"]], :xname => ["Price at expiration, relative to the forward price", "Price relative to the forward price"], :high => d.s(220, 200)),
            ["Expected by the investor", :a, :line], ["According to the option prices", :n, :dash])
  end
end
