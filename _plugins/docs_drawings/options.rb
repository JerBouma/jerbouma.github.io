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
    d.given(d.plot(["Value of an American and a European put","American and European put"],[70,120],[-0.5,31],[[:fill,(70..120).map{|x|[x,AMERICAN.(x.to_f)]}+(70..120).map{|x|[x,OPTION.(:put,:s=>x.to_f)]}.reverse,:o],[:line,->(x){OPTION.(:put,:s=>x)},:a],[:line,->(x){AMERICAN.(x)},:o],[:dot,81.2,18.8,:m,["Exercised at 81 and lower","Exercise: 81"],:upright]],:ticks=>[[70,"70"],[100,"100"],[120,"120"]]), [["European put: 5.57","European put: 5.57"],:a],[["Right to exercise early: 0.52","Early exercise: 0.52"],:o])
  end

  DRAWINGS["options/arbitrage"] = lambda do |d|
    d.given(d.pillars([["Call less put, in the market: 7","In the market: 7"],:v,[[7,:v,nil,"7.00"]]],[["Stock less the strike today: 4.88","Stock less strike: 4.88"],:a,[[4.88,:a,nil,"4.88"],[2.12,:n,nil,"2.12"]]],:note=>["Earned without risk","Without risk"],:note_at=>5.94,:note_tone=>:m), [["Call: 12","Call: 12"],:v],[["Put: 5","Put: 5"],:e], [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/asian-option"] = lambda do |d|
    d.given(d.plot(["Stock price, and its average so far dashed","Price, and average dashed"],[0,20],[94,120],[[:line,STOCK.each_with_index.map{|v,i|[i,v]},:m],[:line,(0..20).map{|i|[i,Math.exp(STOCK[0..i].sum{|v|Math.log(v)}/(i+1))]},:a,true],[:dot,20,107.6,:a,["Average","Average"],:upleft]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Mean of the log average: 4.62","Mean: 4.62"],:a],[["Its variance: 0.0133","Variance: 0.0133"],:v], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["N(d1): 0.597","N(d1): 0.597"],:e], [["N(d2): 0.552","N(d2): 0.552"],:e])
  end

  DRAWINGS["options/barone-adesi-whaley-approximation"] = lambda do |d|
    d.given(d.plot(["Premium for early exercise against the stock price","Premium for early exercise"],[78,125],[-0.1,3.2],[[:line,(82..125).map{|x|[x,2.614*(x/81.7)**-7.95]}.unshift([81.7,2.614]),:m],[:line,[[81.7,-0.1],[81.7,2.614]],:e,true],[:dot,81.7,2.614,:o,["At the critical price: 2.61","Critical price: 2.61"],:upright],[:dot,100,0.524,:a,["At 100: 0.52","At 100: 0.52"],:upright]],:ticks=>[[81.7,"81.7"],[100,"100"],[125,"125"]]), [["European put: 5.57","European put: 5.57"],:v],[["Critical price: 81.7","Critical: 81.7"],:e],[["Power: -7.95","Power: -7.95"],:g])
  end

  DRAWINGS["options/barrier-option"] = lambda do |d|
    d.given(d.plot(["Two paths of the stock price","Two paths of the stock price"],[0,20],[84,141],[[:level,130,:m,["Barrier: 130","Barrier: 130"],:start],[:line,[[0,100],[2,104],[4,101],[6,109],[8,115],[10,112],[12,121],[14,127],[15.5,132],[17,128],[20,124]],:v],[:line,[[0,100],[2,97],[4,102],[6,99],[8,105],[10,103],[12,109],[14,106],[16,112],[18,110],[20,115]],:o],[:dot,15.5,132,:v,["Knocked in","In"],:upleft],[:dot,20,115,:o],[:text,19.8,100,["Never knocked out","Not knocked out"],:o,:end]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Plain call: 10.45","Plain call: 10.45"],:a],[["Knock-out call: 3.33","Knock-out: 3.33"],:o],[["Knock-in call: 7.12","Knock-in: 7.12"],:v])
  end

  DRAWINGS["options/binary-option"] = lambda do |d|
    d.given(d.plot(["Value of the option, and its payoff at expiry dashed","Value, and payoff dashed"],[70,130],[-0.06,1.16],[[:line,[[70,0],[100,0],[100,1],[130,1]],:m,true],[:line,->(x){-OPTION.(:dual,:k=>10000.0/x)},:a],[:dot,100,0.532,:a,["Today: 0.53","Today: 0.53"],:upleft]],:ticks=>[[70,"70"],[100,"100"],[130,"130"]]), [["Payout: 1","Payout: 1"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance to end above the strike: 0.560","Chance: 0.560"],:e])
  end

  DRAWINGS["options/binomial-model"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,122.1]],:a],[:line,[[0,100],[1,81.9]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,122.1,:a,["Up: 122.1","Up: 122.1"],:upleft],[:dot,1,81.9,:o,["Down: 81.9","Down: 81.9"],:downleft],[:text,0.42,116.3,"58%",:t,:end],[:text,0.42,81.4,"42%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Up factor: 1.221","Up: 1.221"],:a], [["Down factor: 0.819","Down: 0.819"],:o])
  end

  DRAWINGS["options/bjerksund-stensland-1993-approximation"] = lambda do |d|
    d.given(d.plot(["Stock price and the trigger price","Stock and trigger price"],[0,20],[95,132],[[:line,[[0,100],[2,104],[4,101],[6,107],[8,111],[10,108],[12,113],[14,116],[16,114],[18,121],[19,125.1]],:m],[:line,[[0,125.1],[20,125.1]],:e],[:dot,19,125.1,:e,["Exercise","Exercise"],:upleft],[:text,0.2,127.6,["Trigger price: 125.1","Trigger: 125.1"],:e,:start]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Lowest trigger: 100","Lowest: 100"],:a],[["Highest trigger: 144.1","Highest: 144.1"],:o],[["Exponent: -0.838","Exponent: -0.838"],:v])
  end

  DRAWINGS["options/bjerksund-stensland-2002-approximation"] = lambda do |d|
    d.given(d.plot(["Stock price and the trigger price","Stock and trigger price"],[0,20],[95,132],[[:line,[[0,100],[2,104],[4,101],[6,107],[8,111],[10,108],[12,113],[14,116],[16,114],[17.5,121.6]],:m],[:line,[[0,125.1],[12.36,125.1]],:e],[:line,[[12.36,121.6],[20,121.6]],:e],[:line,[[12.36,95],[12.36,125.1]],:m,true],[:dot,17.5,121.6,:e,["Exercise","Exercise"],:up],[:text,0.2,127.6,["First trigger: 125.1","First: 125.1"],:e,:start],[:text,19.8,117.2,["Second: 121.6","121.6"],:e,:end]],:ticks=>[[0,["Today","Today"]],[12.36,["62% of the year","62%"]],[20,["1 year","1 year"]]]), [["Lowest trigger: 100","Lowest: 100"],:a],[["Highest trigger: 144.1","Highest: 144.1"],:o],[["Exponent: -0.670","Exponent: -0.670"],:v])
  end

  DRAWINGS["options/black-76-model"] = lambda do |d|
    d.given(d.rows(100,[["Futures price: 100, of which 53.98 counts","Futures: 100, 53.98 counts"],:a,[[53.98,:a,nil,"53.98"],[46.02,:b,nil,""]]],[["Strike: 100, of which 46.02 counts","Strike: 100, 46.02 counts"],:o,[[46.02,:o,nil,"46.02"],[53.98,:p,nil,""]]],[["The difference, 7.97, less a year of interest: 7.58","Difference, less interest: 7.58"],:y,[[7.58,:m,nil,""],[0.39,:y,nil,""]]],:high=>d.s(46,42)), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["N(d1): 0.5398","N(d1): 0.5398"],:e], [["N(d2): 0.4602","N(d2): 0.4602"],:e])
  end

  DRAWINGS["options/black-scholes-model"] = lambda do |d|
    d.given(d.plot(["Value of the call, and its payoff at expiry dashed","Value, and payoff dashed"],[70,130],[-1,34],[[:line,[[70,0],[100,0],[130,30]],:m,true],[:line,->(x){OPTION.(:call,:s=>x)},:a],[:dot,100,10.45,:a,["Today: 10.45","Today: 10.45"],:upleft],[:text,103,1.2,["Strike","Strike"],:o,:start],[:dot,100,0,:o]],:ticks=>[[70,"70"],[100,"100"],[130,"130"]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["N(d1): 0.637","N(d1): 0.637"],:e], [["N(d2): 0.560","N(d2): 0.560"],:e])
  end

  DRAWINGS["options/charm"] = lambda do |d|
    d.given(d.slope_at(["Delta of the call as time passes","Delta as time passes"], [0.0,0.98], ->(x) { OPTION.(:delta, :t=>1-x) }, 0.0, ["Today: -0.066 a year","-0.066 a year"], :g, :place=>:upright,:run=>0.9,:ticks=>[[0,["Today","Today"]],[0.5,["Time passed","Time passed"]],[0.98,["Expiry","Expiry"]]]), [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/chooser-options"] = lambda do |d|
    d.given(d.plot(["Value after half a year, for each stock price","Value after half a year"],[75,125],[-1,28],[[:line,->(x){OPTION.(:put,:s=>x,:t=>0.5)},:m,true],[:line,->(x){OPTION.(:call,:s=>x,:t=>0.5)},:m,true],[:line,->(x){[OPTION.(:put,:s=>x,:t=>0.5),OPTION.(:call,:s=>x,:t=>0.5)].max},:a],[:text,81,21,["Takes the put","The put"],:t,:start],[:text,119,23,["Takes the call","The call"],:t,:end]],:ticks=>[[75,"75"],[100,"100"],[125,"125"]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Chances: 0.637, 0.560, 0.336, 0.389","0.637, 0.560, 0.336, 0.389"],:e])
  end

  DRAWINGS["options/color"] = lambda do |d|
    d.given(d.slope_at(["Gamma of the call as time passes","Gamma as time passes"], [0.0,0.9], ->(x) { OPTION.(:gamma, :t=>1-x) }, 0.0, ["0.0105 a year","0.0105"], :g, :place=>:upright,:run=>0.9,:ticks=>[[0,["Today","Today"]],[0.45,["Time passed","Time passed"]],[0.9,["Expiry in 5 weeks","5 weeks left"]]]), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d1: 0.35","d1: 0.35"],:o], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/constant-elasticity-of-variance-cev-model"] = lambda do |d|
    d.given(d.plot(["Volatility for each stock price (%)","Volatility for each price (%)"],[80,120],[17,23.4],[[:level,20,:m,["Black-Scholes: 20%","Black-Scholes: 20%"]],[:line,->(x){20*Math.sqrt(100/x)},:a],[:dot,100,20,:a],[:text,82,22.9,["A lower price is more volatile","Low price: more volatile"],:a,:start]],:ticks=>[[80,"80"],[100,"100"],[120,"120"]]), [["Forward price: 105.13","Forward: 105.13"],:a],[["Strike: 100","Strike: 100"],:o],[["First chance: 0.6555","First: 0.6555"],:e],[["Second chance: 0.5792","Second: 0.5792"],:v],[["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/curran-approximation"] = lambda do |d|
    d.given(d.flow([64.69,:a,["Average price","Average"]],[-56.16,:o,["Strike","Strike"]],[-0.42,:y,["Interest","Interest"]],[nil,:m,["The call","Call"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance to end above the strike: 0.562","Chance: 0.562"],:e])
  end

  DRAWINGS["options/delta"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the stock price","Value against the stock price"], [70,130], ->(x) { OPTION.(:call, :s=>x) }, 100, ["Slope at 100: 0.64","Slope: 0.64"], :a, :place=>:upleft,:ticks=>[[70,"70"],[100,"100"],[130,"130"]], :xname=>nil), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["N(d1): 0.637","N(d1): 0.637"],:e])
  end

  DRAWINGS["options/delta-hedging-backtest"] = lambda do |d|
    d.given(d.rows(110,[["At expiry: 1 share of 110","At expiry: 1 share of 110"],:a,[[110,:a,nil,""]]],[["Paid with it: a loan of 99.2 and a payoff of 10","Loan of 99.2, payoff of 10"],:o,[[99.2,:o,nil,"99.2"],[10,:e,nil,"10"],[0.8,:m,nil,""]]]), [["Shares held: 1","Shares: 1"],:v],[["Cash: -99.2","Cash: -99.2"],:o],[["Payoff of the call: 10","Payoff: 10"],:e],[["0.25 years","0.25 years"],:g],[["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/delta-hedging-simulation"] = lambda do |d|
    d.given(d.signed(["Number of simulations for each result","Simulations for each result"],[2,6,13,24,31,24,13,6,2],[:n,:n,:n,:b,:b,:b,:n,:n,:n].map{|x| x==:b ? :m : :n},:labels=>["-2.5","-1.8","-1.2","-0.6","0","0.6","1.2","1.8","2.5"]), [["Vega: 37.5","Vega: 37.5"],:a],[["Volatility: 20%","Vol: 20%"],:v],[["Hedged 52 times, once a week","Hedged 52 times"],:o])
  end

  DRAWINGS["options/double-barrier-touch-option"] = lambda do |d|
    d.given(d.plot(["Stock price between two barriers","Stock price between barriers"],[0,20],[74,126],[[:fill,[[0,80],[20,80],[20,120],[0,120]],:o],[:level,120,:o,["Upper barrier: 120","Upper: 120"]],[:level,80,:o,["Lower barrier: 80","Lower: 80"]],[:line,[[0,100],[2,104],[4,99],[6,108],[8,113],[10,107],[12,101],[14,95],[16,91],[18,97],[20,102]],:m],[:dot,20,102,:m]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Payout: 100","Payout: 100"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance to stay between them: 37%","Chance to stay: 37%"],:o])
  end

  DRAWINGS["options/dual-delta"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against its strike","Value against the strike"], [70,130], ->(x) { OPTION.(:call, :k=>x) }, 100, ["Slope at 100: -0.53","Slope: -0.53"], :o, :place=>:upright,:ticks=>[[70,"70"],[100,"100"],[130,"130"]], :xname=>nil), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["N(d2): 0.560","N(d2): 0.560"],:e])
  end

  DRAWINGS["options/dual-gamma"] = lambda do |d|
    d.given(d.slope_at(["Dual delta against the strike","Dual delta against the strike"], [60,150], ->(x) { OPTION.(:dual, :k=>x) }, 100, ["Slope at 100: 0.019","Slope: 0.019"], :o, :place=>:upleft,:ticks=>[[60,"60"],[100,"100"],[150,"150"]]), [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Normal density at d2: 0.394","Density: 0.394"],:e])
  end

  DRAWINGS["options/epsilon"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the dividend yield","Value against the dividend yield"], [0.0,0.1], ->(x) { OPTION.(:call, :q=>x) }, 0.0, ["Without a dividend: -0.64 a point","-0.64 a point"], :m, :place=>:upright,:run=>0.5,:ticks=>[[0,"0%"],[0.05,"5%"],[0.1,"10%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["N(d1): 0.637","N(d1): 0.637"],:e])
  end

  DRAWINGS["options/escrowed-dividend-model"] = lambda do |d|
    d.given(d.rows(100,[["Stock price: 100","Stock price: 100"],:a,[[100,:a,nil,""]]],[["Dividend in half a year: 10.25, worth 10 today","Dividend: 10.25, worth 10 today"],:o,[[90,:m,nil,["Price the option is valued on: 90","For the option: 90"]],[10,:o,nil,"10"]]]), [["Dividend after 0.5 years","After 0.5 years"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/exact-inversion-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,119.6]],:a],[:line,[[0,100],[1,86.7]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,119.6,:a,["Up: 119.6","Up: 119.6"],:upleft],[:dot,1,86.7,:o,["Down: 86.7","Down: 86.7"],:downleft],[:text,0.42,115.2,"56%",:t,:end],[:text,0.42,83.4,"44%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["h(d1): 0.637","h(d1): 0.637"],:v], [["h(d2): 0.560","h(d2): 0.560"],:e])
  end

  DRAWINGS["options/exchange-options"] = lambda do |d|
    d.given(d.rows(100,[["First stock: 100, of which 73.5 counts","First stock: 100, 73.5 counts"],:a,[[73.46,:a,nil,"73.5"],[26.54,:b,nil,""]]],[["Second stock: 90, of which 59.9 counts","Second: 90, 59.9 counts"],:o,[[59.87,:o,nil,"59.9"],[30.13,:p,nil,""]]],[["Value of the option: 13.6","The option: 13.6"],:m,[[13.59,:m,nil,""]]],:high=>d.s(46,42)), [["1 year","1 year"],:g],[["No dividends","No dividends"],:m],[["N(d1): 0.735","N(d1): 0.735"],:e],[["N(d2): 0.665","N(d2): 0.665"],:e])
  end

  DRAWINGS["options/finite-difference-method"] = lambda do |d|
    d.given(d.signed(["What each part adds to the value for a year more","Added for a year more"],[3.03,-1.09,-0.28,1.66],[:a,:o,:g,:m],:labels=>[d.s("Curvature","Curve"),"Slope",d.s("Interest on the value","Interest"),"Together"]), [["Curvature: 151.3","Curvature: 151.3"],:a],[["Slope: -36.3","Slope: -36.3"],:o],[["Value: 5.57","Value: 5.57"],:g],[["Volatility: 20%","Vol: 20%"],:v],[["Rate: 5%","Rate: 5%"],:y],[["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/forward-start-options"] = lambda do |d|
    d.given(d.plot(["Stock price over the year","Stock price over the year"],[0,20],[94,122],[[:line,STOCK.each_with_index.map{|v,i|[i,v]},:a],[:line,[[10,94],[10,114]],:g,true],[:line,[[10,114],[20,114]],:o,true],[:dot,10,114,:g],[:text,9.7,96,["The option starts","Start"],:g,:end],[:text,20,115.4,["Strike, set on that day","Strike"],:o,:end]],:ticks=>[[0,["Today","Today"]],[10,["6 months","6 months"]],[20,["1 year","1 year"]]]), [["Stock: 100","Stock: 100"],:a],[["Starts after 0.5 years","After 0.5 years"],:g],[["Call for each dollar of stock: 0.0689","Call per dollar: 0.0689"],:o],[["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/gamma"] = lambda do |d|
    d.given(d.slope_at(["Delta of the call against the stock price","Delta against the stock price"], [60,140], ->(x) { OPTION.(:delta, :s=>x) }, 100, ["Slope at 100: 0.019","Slope: 0.019"], :a, :place=>:upleft,:ticks=>[[60,"60"],[100,"100"],[140,"140"]]), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e])
  end

  DRAWINGS["options/gamma-exposure"] = lambda do |d|
    d.given(d.plot(["Gamma for each stock price","Gamma for each stock price"],[70,135],[0,0.0245],[[:under,->(x){OPTION.(:gamma,:s=>x)},70,135,:a],[:line,->(x){OPTION.(:gamma,:s=>x)},:a],[:line,[[100,0],[100,0.0188]],:v,true],[:dot,100,0.0188,:v,["At 100: 0.02","At 100: 0.02"],:upright]],:ticks=>[[70,"70"],[100,"100"],[135,"135"]]), [["Gamma: 0.02","Gamma: 0.02"],:a],[["Open contracts: 5,000","Contracts: 5,000"],:o],[["Stock price: 100","Stock: 100"],:v])
  end

  DRAWINGS["options/garman-kohlhagen-model"] = lambda do |d|
    d.given(d.plot(["Value of the call, and without a foreign rate dashed","Value, no foreign rate dashed"],[80,120],[-0.5,27],[[:line,->(x){OPTION.(:call,:s=>x)},:m,true],[:line,->(x){OPTION.(:call,:s=>x,:q=>0.03)},:a],[:dot,100,8.65,:a,["At 100: 8.65","8.65"],:downright]],:ticks=>[[80,"80"],[100,"100"],[120,"120"]]), [["Exchange rate: 100","Spot: 100"],:a],[["Strike: 100","Strike: 100"],:o],[["Foreign rate: 3%","Foreign: 3%"],:v],[["Domestic rate: 5%","Domestic: 5%"],:y],[["1 year","1 year"],:g],[["N(d1): 0.579","N(d1): 0.579"],:e],[["N(d2): 0.500","N(d2): 0.500"],:e])
  end

  DRAWINGS["options/heston-model-calibration"] = lambda do |d|
    d.given(d.plot(["Variance of the stock over three years","Variance over three years"],[0,3],[0,0.1],[[:level,0.04,:o],[:text,3,0.02,["Long-run level: 0.04","Long run: 0.04"],:o,:end],[:line,(0..60).map{|i| t=i/20.0; [t,0.04+0.05*Math.exp(-2*t)+0.007*Math.sin(i*1.3)*Math.sin(i*0.47)]},:m],[:text,0.42,0.078,["Pulled back at a speed of 2","Speed: 2"],:a,:start]],:ticks=>[[0,["Today","Today"]],[1,["1 year","1"]],[2,["2 years","2"]],[3,["3 years","3"]]]), [["Speed: 2","Speed: 2"],:a],[["Long-run level: 0.04","Level: 0.04"],:o],[["Swings: 0.2","Swings: 0.2"],:v])
  end

  DRAWINGS["options/implied-move"] = lambda do |d|
    d.given(d.ruler(["Price at expiry","Price at expiry"],86,114,[[100,:v,["Stock: 100","Stock: 100"]],[92,:m,["8% lower: 92","92"],:down],[108,:m,["8% higher: 108","108"],:down]],:spans=>[[92,108,:n,nil]]), [["Call: 4","Call: 4"],:a],[["Put: 4","Put: 4"],:o],[["The two together: 8","Together: 8"],:m])
  end

  DRAWINGS["options/implied-volatility"] = lambda do |d|
    d.plot(["Black-Scholes price for each volatility","Price for each volatility"],[0.05,0.35],[3,17],[[:level,10.45,:o,["Market price: 10.45","Market: 10.45"],:start],[:line,->(v){OPTION.(:call,:v=>v)},:a],[:line,[[0.2,3],[0.2,10.45]],:v,true],[:dot,0.2,10.45,:v],[:text,0.285,12.1,["Black-Scholes price","Model price"],:a,:start]],:ticks=>[[0.05,"5%"],[0.2,["Implied volatility: 20%","20%"]],[0.35,"35%"]])
  end

  DRAWINGS["options/implied-volatility-term-structure"] = lambda do |d|
    d.plot(["At-the-money implied volatility (%)","At-the-money volatility (%)"],[7,180],[16,40],[[:line,->(x){19.6+18*Math.exp(-x/34.0)},:a],[:line,->(x){21.6+18*Math.exp(-x/34.0)},:o],[:line,[[30,16],[30,29]],:m,true],[:dot,30,27.05,:a],[:dot,30,29.05,:o],[:text,34,31.4,["Puts at 30 days: 29%","Puts: 29%"],:o,:start],[:text,34,17.6,["Calls at 30 days: 27%","Calls: 27%"],:a,:start]],:ticks=>[[30,["30 days","30"]],[90,["90 days","90"]],[180,["180 days","180"]]])
  end

  DRAWINGS["options/jarrow-rudd-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,125.9]],:a],[:line,[[0,100],[1,84.4]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,125.9,:a,["Up: 125.9","Up: 125.9"],:upleft],[:dot,1,84.4,:o,["Down: 84.4","Down: 84.4"],:downleft],[:text,0.42,117.9,"50%",:t,:end],[:text,0.42,82.4,"50%",:t,:end]],:left=>16), [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Drift: 3%","Drift: 3%"],:y])
  end

  DRAWINGS["options/ju-zhong-approximation"] = lambda do |d|
    d.given(d.terms(["Parts of the price of the American put","Parts of the price"],[5.574,:v,["European put","European"]],[0.524,:o,["Premium","Premium"]],[0.496,:y,["Premium, corrected","Corrected"]],[6.07,:m,["American put","American"]]), [["Stock: 100","Stock: 100"],:a],[["Critical price: 81.7","Critical: 81.7"],:e],[["Power: -7.95","Power: -7.95"],:g],[["Correction: -0.056","Correction: -0.056"],:y])
  end

  DRAWINGS["options/kirk-approximation"] = lambda do |d|
    d.given(d.rows(115.13,[["Forward price of the first stock: 105.13","First stock: 105.13"],:a,[[105.13,:a,nil,""]]],[["The second stock and the strike, as one asset: 115.13","Second and strike: 115.13"],:o,[[105.13,:o,nil,"105.13"],[10,:v,nil,"10"]]]), [["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y],[["N(d1): 0.3529","N(d1): 0.3529"],:e],[["N(d2): 0.2845","N(d2): 0.2845"],:e])
  end

  DRAWINGS["options/lambda"] = lambda do |d|
    d.given(d.rows(63.7, [["It moves like 0.637 of a stock at 100","It moves like 0.637 stocks"],:a,[[63.7,:a]]], [["The price of the call, 10.45, fits into that 6.09 times","Its price, 10.45, fits 6.09 times"],:o,[[10.45,:o,nil,"",6],[1.0,:p,nil,""]]], :high=>d.s(46,42)), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["N(d1): 0.637","N(d1): 0.637"],:e])
  end

  DRAWINGS["options/leisen-reimer-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,119.4]],:a],[:line,[[0,100],[1,87.1]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,119.4,:a,["Up: 119.4","Up: 119.4"],:upleft],[:dot,1,87.1,:o,["Down: 87.1","Down: 87.1"],:downleft],[:text,0.42,115.1,"56%",:t,:end],[:text,0.42,83.6,"44%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["h(d1): 0.634","h(d1): 0.634"],:v], [["h(d2): 0.558","h(d2): 0.558"],:e])
  end

  DRAWINGS["options/lookback-options"] = lambda do |d|
    d.given(d.plot(["Stock price, and the highest price so far dashed","Price, and highest dashed"],[0,20],[94,124],[[:line,(0..20).map{|i|[i,STOCK[0..i].max]},:o,true],[:line,STOCK.each_with_index.map{|v,i|[i,v]},:a],[:dot,9,117,:o,["Highest: 117","Highest: 117"],:upleft],[:dot,20,105,:a],[:text,20,98.5,["End: 105","End: 105"],:a,:end]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Carry: 5%","Carry: 5%"],:m],[["Chances: 0.637 and 0.560","0.637, 0.560"],:e],[["Correction: 0.0916","Correction: 0.0916"],:v])
  end

  DRAWINGS["options/max-pain"] = lambda do |d|
    d.given(d.plot(["Payout for each price at expiry","Payout for each price"],[90,120],[-8,215],[[:line,[[90,0],[100,0],[120,200]],:a,true],[:line,[[90,100],[110,0],[120,0]],:o,true],[:line,[[90,100],[100,50],[110,100],[120,200]],:m],[:dot,105,75,:m,["At 105: 75","At 105: 75"],:upleft],[:dot,100,50,:m]],:ticks=>[[90,"90"],[100,["Max pain: 100","100"]],[110,"110"],[120,"120"]]), [["10 calls, strike 100","10 calls"],:a],[["Each pays 5","Each pays 5"],:v],[["5 puts, strike 110","5 puts"],:o],[["Each pays 5","Each pays 5"],:g])
  end

  DRAWINGS["options/moneyness"] = lambda do |d|
    d.ruler(["Price at expiry","Price at expiry"],90,120,[[100,:a,["Forward price: 100","Forward: 100"]],[110,:o,["Strike: 110","Strike: 110"]]],:spans=>[[100,110,:n,["9.5% apart","9.5%"]]])
  end

  DRAWINGS["options/monte-carlo-asian-option"] = lambda do |d|
    d.given(d.plot(["Payoff on the ordinary average, up","Payoff on the ordinary average"],[0,40],[0,44],[[:line,[[0,0],[40,41.4]],:v],[:dots,[2,4,5,7,9,10,12,14,15,17,19,21,23,26,28,31,34,37].each_with_index.map{|x,i|[x,x*1.035+1.6*Math.sin(i*2.1)]},:a],[:text,25,20,["Slope: 1.03","Slope: 1.03"],:v,:start]],:xname=>["Payoff on the geometric average","On the geometric average"]), [["Average up: 5.90","Up: 5.90"],:a],[["Average across: 5.66","Across: 5.66"],:o],[["Exact geometric price: 5.55","Exact: 5.55"],:g])
  end

  DRAWINGS["options/monte-carlo-option-price"] = lambda do |d|
    d.given(d.plot(["Five simulated stock prices over a year","Five simulated stock prices"],[0,1],[76,134],[[:level,100,:o],[:line,[[0,100],[0.25,106],[0.5,113],[0.75,120],[1,130]],:a],[:line,[[0,100],[0.25,109],[0.5,104],[0.75,112],[1,118]],:a],[:line,[[0,100],[0.25,95],[0.5,101],[0.75,98],[1,104]],:a],[:line,[[0,100],[0.25,103],[0.5,95],[0.75,99],[1,92]],:m],[:line,[[0,100],[0.25,94],[0.5,90],[0.75,85],[1,81]],:m],[:dot,1,130,:a,"130",:right],[:dot,1,118,:a,"118",:right],[:dot,1,104,:a,"104",:right],[:dot,1,92,:m,"92",:right],[:dot,1,81,:m,"81",:right]],:right=>42,:ticks=>[[0,["Today","Today"]],[1,["1 year","1 year"]]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Payoffs: 30, 18, 4, 0 and 0","Payoffs: 30, 18, 4, 0, 0"],:a])
  end

  DRAWINGS["options/partial-derivative"] = lambda do |d|
    d.given(d.plot(["Price of the call for each strike","Call price for each strike"],[80,120],[0,27],[[:line,[[90,16.7],[110,6.04]],:m,true],[:line,->(x){OPTION.(:call,:k=>x)},:o],[:dots,[[90,16.7],[110,6.04]],:m],[:dot,100,10.45,:o],[:text,101,13.4,["The curve bends below the line","It bends below the line"],:t,:start]],:ticks=>[[80,"80"],[90,"90"],[100,"100"],[110,"110"],[120,"120"]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/put-call-parity"] = lambda do |d|
    d.given(d.rows(100,[["The stock: 100","The stock: 100"],:a,[[100,:a,nil,""]]],[["The strike, worth 95.12 today, and the call less the put","Strike today, and call less put"],:o,[[95.12,:o,nil,"95.12"],[4.88,:v,nil,d.s("4.88","")]]]), [["Call: 10.45","Call: 10.45"],:v],[["Put: 5.57","Put: 5.57"],:e], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/put-call-ratio"] = lambda do |d|
    d.rows(60,[["Puts traded: 60 contracts","Puts: 60 contracts"],:a,[[60,:a,nil,"60"]]],[["Calls traded: 40 contracts","Calls: 40 contracts"],:o,[[40,:o,nil,"40"]]])
  end

  DRAWINGS["options/qd-fixed-point-method"] = lambda do |d|
    d.given(d.plot(["Critical price for each time to expiry","Critical price"],[0,1],[76,102],[[:fill,[[0,76]]+[[0,100],[0.01,95.8],[0.05,92.3],[0.1,90.15],[0.25,86.8],[0.5,83.9],[0.75,82.1],[1,80.9]]+[[1,76]],:m],[:line,[[0,100],[0.01,95.8],[0.03,93.6],[0.05,92.3],[0.1,90.15],[0.17,88.3],[0.25,86.8],[0.37,85.2],[0.5,83.9],[0.62,82.95],[0.75,82.1],[0.87,81.45],[1,80.9]],:m],[:dot,0,100,:o,["Strike: 100","Strike: 100"],:right],[:dot,1,80.9,:g],[:text,1,86.5,["A year before: 80.9","A year: 80.9"],:g,:end],[:text,0.3,79,["Below the line: exercise","Exercise"],:t],[:text,0.6,93,["Above it: hold","Hold"],:t]],:ticks=>[[0,["At expiry","Expiry"]],[0.5,["6 months","6 months"]],[1,["1 year","1 year"]]]), [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Numerator: 1.54","Numerator: 1.54"],:a], [["Denominator: 1.81","Denominator: 1.81"],:v])
  end

  DRAWINGS["options/rho"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the interest rate","Value against the rate"], [0.0,0.1], ->(x) { OPTION.(:call, :r=>x) }, 0.05, ["Slope at 5%: 0.53 a point","0.53 a point"], :y, :place=>:upleft,:ticks=>[[0,"0%"],[0.05,"5%"],[0.1,"10%"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["N(d2): 0.560","N(d2): 0.560"],:e])
  end

  DRAWINGS["options/risk-neutral-density"] = lambda do |d|
    d.given(d.plot(["Density of the stock price at expiry","Density at expiry"],[50,170],[0,0.0236],[[:under,->(x){PDF.((Math.log(100/x)+0.03)/0.2)/(x*0.2)},50,170,:m],[:line,->(x){PDF.((Math.log(100/x)+0.03)/0.2)/(x*0.2)},:m],[:line,[[100,0],[100,0.01972]],:a,true],[:dot,100,0.01972,:a,["At 100: 0.0197","0.0197"],:upright]],:ticks=>[[50,"50"],[100,"100"],[170,"170"]]), [["Bend of the call prices at 100: 0.01876","Bend at 100: 0.01876"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/risk-neutral-pricing"] = lambda do |d|
    d.given(d.plot(["Stock price after a year, and what the call pays","Stock price after a year"],[0,1],[80,130],[[:line,[[0,100],[1,120]],:m],[:line,[[0,100],[1,90]],:m],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,120,:a,["120, so it pays 20","120: pays 20"],:upleft],[:dot,1,90,:a,["90, so it pays 0","90: pays 0"],:downleft],[:text,0.4,112,["Chance: 50.4%","50.4%"],:t,:end],[:text,0.4,91,["Chance: 49.6%","49.6%"],:t,:end]],:left=>16), [["Average payoff: 10.08","Average: 10.08"],:a], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/sabr-model"] = lambda do |d|
    d.given(d.plot(["Implied volatility for each strike (%)","Implied volatility (%)"],[75,130],[18,25],[[:line,[75,80,85,90,95,100,105,110,115,120,125,130].map{|k| f=100.0; l=Math.log(f/k); m=(f*k)**0.25; z=0.2*m*l; x=Math.log((Math.sqrt(1+0.6*z+z*z)+z+0.3)/1.3); [k,100*2/m*(k==100 ? 1 : z/x)*(1+0.25/24*4/(m*m)-0.3*0.5*0.4*2/4/m+1.73/24*0.16)]},:m],[:dot,90,21.47,:o,["Strike of 90: 21.5%","90: 21.5%"],:upright]],:ticks=>[[75,"75"],[100,"100"],[130,"130"]]), [["Level: 2","Level: 2"],:a],[["Price part: 9.74","Price part: 9.74"],:o],[["D: 1.000","D: 1"],:m],[["Smile: 1.036","Smile: 1.036"],:v],[["Drift: 0.0089","Drift: 0.0089"],:y],[["1 year","1 year"],:g])
  end

  DRAWINGS["options/skew-index"] = lambda do |d|
    d.given(d.plot(["Returns that the options expect","Returns the options expect"],[-5,4],[0,1.2],[[:line,d.bell(0,1),:m,true],[:line,->(x){z=x-0.18; Math.exp(-0.5*(z/(z<0 ? 1.28 : 0.82))**2)},:a],[:text,-4.9,0.42,["Larger falls than rises","Larger falls"],:a,:start],[:text,1.5,0.9,["Symmetric: an index of 100","Symmetric: 100"],:m,:start]],:ticks=>[[-4,["Large fall","Fall"]],[0,"0"],[3.2,["Large rise","Rise"]]]), [["Skewness: -0.5","Skewness: -0.5"],:a])
  end

  DRAWINGS["options/speed"] = lambda do |d|
    d.given(d.slope_at(["Gamma of the call against the stock price","Gamma against the stock price"], [50,160], ->(x) { OPTION.(:gamma, :s=>x) }, 100, ["Slope at 100: -0.0005","Slope: -0.0005"], :a, :place=>:upright,:run=>0.2,:ticks=>[[50,"50"],[100,"100"],[160,"160"]]), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d1: 0.35","d1: 0.35"],:o])
  end

  DRAWINGS["options/spread-options"] = lambda do |d|
    d.given(d.flow([37.10,:a,["First stock","First"]],[-29.65,:o,["Second stock","Second"]],[-3.12,:v,["Strike","Strike"]],[-0.21,:y,["Interest","Interest"]],[nil,:m,["The option","Option"]]), [["Both forward prices: 105.13","Forwards: 105.13"],:a],[["Strike: 10","Strike: 10"],:v],[["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y],[["Chances: 0.3529, 0.2820 and 0.3118","0.3529, 0.2820, 0.3118"],:e])
  end

  DRAWINGS["options/stock-price-simulation"] = lambda do |d|
    d.given(d.plot(["Stock price over three steps","Stock price over three steps"],[0,3],[48,184],[[:line,[[0,100],[1,83.3]],:m,true],[:line,[[1,120],[2,100]],:m,true],[:line,[[1,83.3],[2,100]],:m,true],[:line,[[1,83.3],[2,69.4]],:m,true],[:line,[[2,144],[3,172.8]],:m,true],[:line,[[2,100],[3,120]],:m,true],[:line,[[2,100],[3,83.3]],:m,true],[:line,[[2,69.4],[3,83.3]],:m,true],[:line,[[2,69.4],[3,57.9]],:m,true],[:line,[[0,100],[1,120],[2,144]],:g],[:line,[[2,144],[3,120]],:o],[:dots,[[1,120],[1,83.3],[2,144],[2,100],[2,69.4],[3,172.8],[3,120],[3,83.3],[3,57.9]],:n],[:dot,0,100,:a,["Start: 100","100"],:up],[:dot,1,120,:g,"120",:up],[:dot,2,144,:g,"144",:up],[:dot,3,120,:o,["End: 120","120"],:upleft]],:left=>10,:ticks=>[[1,["Step 1","1"]],[2,["Step 2","2"]],[3,["Step 3","3"]]]), [["Up: times 1.2","Up: 1.2"],:g],[["Down: divided by 1.2","Down: 0.833"],:o],[["2 of the 3 steps up","2 up"],:e],[["3 steps","3 steps"],:v])
  end

  DRAWINGS["options/strategy-payoff"] = lambda do |d|
    d.plot(["Result at expiry for each stock price","Result at expiry"],[80,120],[-13,17],[[:line,[[80,-5],[100,-5],[120,15]],:a,true],[:line,[[80,15],[100,-5],[120,-5]],:o,true],[:line,[[80,10],[100,-10],[120,10]],:m],[:dot,115,10,:a,["Call: 10","Call: 10"],:upleft],[:dot,115,-5,:o,["Put: -5","Put: -5"],:down],[:dot,115,5,:m,["Together: 5","5"],:right]],:ticks=>[[80,"80"],[100,"100"],[115,"115"]],:zero=>true)
  end

  DRAWINGS["options/surface-svi-parametrization"] = lambda do |d|
    d.given(d.plot(["Total variance for each strike","Total variance"],[-0.4,0.4],[0.02,0.1],[[:line,->(k){0.02*(1-1.5*k+Math.sqrt((5*k-0.3)**2+0.91))},:m],[:line,[[-0.2,0.02],[-0.2,0.0582]],:g,true],[:dot,-0.2,0.0582,:g,["At -20%: 0.058","-20%: 0.058"],:upright],[:dot,0,0.04,:a,["At the forward: 0.04","0.04"],:upright]],:ticks=>[[-0.4,"-40%"],[-0.2,"-20%"],[0,["Forward price","Forward"]],[0.4,"40%"]]), [["Variance at the forward: 0.04","At the forward: 0.04"],:a],[["Tilt: -0.3","Tilt: -0.3"],:v],[["Curvature: 5","Curvature: 5"],:o],[["Strike: -0.2","Strike: -0.2"],:g])
  end

  DRAWINGS["options/the-greeks"] = lambda do |d|
    d.plot(["Value of the call against the stock price","Value against the stock price"],[80,130],[0,33],[[:line,->(x){OPTION.(:call,:s=>x)},:m],[:line,[[100,10.45],[110,10.45]],:o],[:line,[[110,10.45],[110,16.85]],:a],[:line,[[88,2.77],[122,24.5]],:m,true],[:dot,100,10.45,:m],[:text,105,6.6,["The stock: 10","Stock: 10"],:o],[:text,111,12.6,["The call: 6.4","Call: 6.4"],:a,:start]],:ticks=>[[80,"80"],[100,"100"],[110,"110"],[130,"130"]])
  end

  DRAWINGS["options/theta"] = lambda do |d|
    d.given(d.terms(["What the call loses over a year","Lost over a year"], [3.75,:v,["Time value","Time value"]], [2.66,:y,["Interest on the strike","Interest"]], [0.0,:m,["Dividend","Dividend"]], [6.41,:m,["Total for a year","Total"]]), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Density: 0.375","Density: 0.375"],:e], [["N(d2): 0.560","N(d2): 0.560"],:e])
  end

  DRAWINGS["options/tian-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,133.9]],:a],[:line,[[0,100],[1,89.4]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,133.9,:a,["Up: 133.9","Up: 133.9"],:upleft],[:dot,1,89.4,:o,["Down: 89.4","Down: 89.4"],:downleft],[:text,0.42,121.2,"35%",:t,:end],[:text,0.42,84.5,"65%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Up factor: 1.339","Up: 1.339"],:a], [["Down factor: 0.894","Down: 0.894"],:o])
  end

  DRAWINGS["options/trigeorgis-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,122.4]],:a],[:line,[[0,100],[1,81.7]],:o],[:dot,0,100,:m,["Today: 100","100"],:up],[:dot,1,122.4,:a,["Up: 122.4","Up: 122.4"],:upleft],[:dot,1,81.7,:o,["Down: 81.7","Down: 81.7"],:downleft],[:text,0.42,116.4,"57%",:t,:end],[:text,0.42,81.3,"43%",:t,:end]],:left=>16), [["1 year","1 year"],:g], [["Drift: 3%","Drift: 3%"],:y], [["Size of a move, in logs: 0.202","Move in logs: 0.202"],:v])
  end

  DRAWINGS["options/turnbull-wakeman-approximation"] = lambda do |d|
    d.given(d.plot(["The average price, and the last price dashed","Average, and last price dashed"],[50,170],[0,1.16],[[:line,->(x){Math.exp(-0.5*((Math.log(x/105.1)+0.02)/0.2)**2)*0.58*100/x},:m,true],[:line,->(x){Math.exp(-0.5*((Math.log(x/102.54)+0.0067)/0.116)**2)*100/x},:a],[:line,[[100,0],[100,1.0]],:o],[:text,114,0.95,["Average price: 102.5 expected","Average: 102.5"],:a,:start],[:text,138,0.36,["Last price","Last price"],:m,:start]],:ticks=>[[50,"50"],[100,["Strike: 100","100"]],[170,"170"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["N(d1): 0.608","N(d1): 0.608"],:e], [["N(d2): 0.563","N(d2): 0.563"],:e])
  end

  DRAWINGS["options/ultima"] = lambda do |d|
    d.given(d.slope_at(["Vomma of the call against the volatility","Vomma against the volatility"], [0.1,0.4], ->(x) { OPTION.(:vomma, :v=>x) }, 0.2, ["Slope at 20%: -183","Slope: -183"], :v, :place=>:upright,:run=>0.2,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]]), [["Vega: 37.5","Vega: 37.5"],:a], [["d1: 0.35","d1: 0.35"],:o], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/vanna"] = lambda do |d|
    d.given(d.slope_at(["Delta of the call against the volatility","Delta against the volatility"], [0.08,0.4], ->(x) { OPTION.(:delta, :v=>x) }, 0.2, ["Slope at 20%: -0.28","Slope: -0.28"], :v, :place=>:upright,:run=>0.22,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]]), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/variance-swap"] = lambda do |d|
    d.given(d.rows(0.0475,[["Variance over the year: 0.0475, half known and half expected","Variance over the year: 0.0475"],:t,[[0.025,:a,nil,["Realized: 0.0250","0.0250"]],[0.0225,:v,nil,["Expected: 0.0225","0.0225"]]]],[["The strike, 20% squared: 0.04","Strike, 20% squared: 0.04"],:o,[[0.04,:o,nil,"0.0400"],[0.0075,:m,nil,"0.0075"]]]), [["Half a year gone","0.5 years gone"],:e],[["Of 1 year","Of 1 year"],:g],[["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/vega"] = lambda do |d|
    d.given(d.slope_at(["Value of the call against the volatility","Value against the volatility"], [0.1,0.3], ->(x) { OPTION.(:call, :v=>x) }, 0.2, ["Slope at 20%: 0.375 a point","0.375 a point"], :v, :place=>:upleft,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.3,"30%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e])
  end

  DRAWINGS["options/vera"] = lambda do |d|
    d.given(d.slope_at(["Rho of the call against the volatility","Rho against the volatility"], [0.08,0.4], ->(x) { OPTION.(:rho, :v=>x) }, 0.2, ["Slope at 20%: -65.7","Slope: -65.7"], :v, :place=>:upright,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Normal density at d2: 0.394","Density: 0.394"],:e], [["d1: 0.35","d1: 0.35"],:m])
  end

  DRAWINGS["options/veta"] = lambda do |d|
    d.given(d.slope_at(["Vega of the call as time passes","Vega as time passes"], [0.0,0.96], ->(x) { OPTION.(:vega, :t=>1-x) }, 0.0, ["Today: -0.00045 a day","-0.00045 a day"], :g, :place=>:upright,:run=>0.8,:ticks=>[[0,["Today","Today"]],[0.5,["Time passed","Time passed"]],[0.96,["Expiry","Expiry"]]]), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d1: 0.35","d1: 0.35"],:o], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/volatility-risk-premium"] = lambda do |d|
    d.pillars([["Implied volatility: 20%","Implied: 20%"],:a,[[20,:a,nil,"20%"]]],[["Realized volatility: 15%","Realized: 15%"],:o,[[15,:o,nil,"15%"],[5,:n,nil,"5%"]]],:note=>["The premium","Premium"],:note_at=>17.5,:note_tone=>:m)
  end

  DRAWINGS["options/volatility-skew"] = lambda do |d|
    d.plot(["Implied volatility from low to high strikes (%)","Implied volatility (%)"],[0,10],[15,31],[[:line,->(x){19+0.2353*(x-7)**2*(x<7 ? 1 : 0.7)},:m],[:dot,1.95,25.0,:o,["Put with a delta of 25: 25%","Put: 25%"],:upright],[:dot,7,19.0,:a,["Call with a delta of 25: 19%","Call: 19%"],:down]],:ticks=>[[1.95,["Low strike","Low strike"]],[7,["High strike","High strike"]]])
  end

  DRAWINGS["options/volatility-surface"] = lambda do |d|
    d.given(d.plot(["Implied volatility for each strike (%)","Implied volatility (%)"],[75,130],[17,27],[[:line,->(x){k=Math.log(x/100); 100*Math.sqrt(0.02*(1-1.5*k+Math.sqrt((5*k-0.3)**2+0.91)))},:a],[:dot,100,20,:a,["At 100: 20%","At 100: 20%"],:upright]],:ticks=>[[75,"75"],[100,"100"],[130,"130"]]), [["Total variance at 100: 0.04","Variance: 0.04"],:a],[["1 year","1 year"],:g])
  end

  DRAWINGS["options/vomma"] = lambda do |d|
    d.given(d.slope_at(["Vega of the call against the volatility","Vega against the volatility"], [0.08,0.4], ->(x) { OPTION.(:vega, :v=>x) }, 0.2, ["Slope at 20%: 9.85","Slope: 9.85"], :v, :place=>:upleft,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d1: 0.35","d1: 0.35"],:o], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/zomma"] = lambda do |d|
    d.given(d.slope_at(["Gamma of the call against the volatility","Gamma against the volatility"], [0.1,0.4], ->(x) { OPTION.(:gamma, :v=>x) }, 0.2, ["Slope at 20%: -0.089","Slope: -0.089"], :v, :place=>:upright,:run=>0.25,:ticks=>[[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]]), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Normal density at d1: 0.375","Density: 0.375"],:e], [["d1: 0.35","d1: 0.35"],:o], [["d2: 0.15","d2: 0.15"],:o])
  end

  DRAWINGS["options/haug-haug-lewis-model"] = lambda do |d|
    d.given(d.plot(["Share price before and after a dividend of 4", "Share price, dividend of 4"],[-0.02, 1.03],[78.0, 120.0],[[:line,[[0,100],[0.17,107],[0.33,103],[0.5,109]],:n],[:line,[[0.5,105],[0.67,110],[0.83,107],[1,114]],:n],[:line,[[0,100],[0.17,95],[0.33,97],[0.5,91]],:n],[:line,[[0.5,87],[0.67,90],[0.83,85],[1,82]],:n],[:line,[[0,100],[0.17,98],[0.33,102],[0.5,100]],:v],[:line,[[0.5,96],[0.67,99],[0.83,95],[1,98]],:v],[:gap,0.5,96,100,:g,nil]],:ticks=>[[0,["Today", "Today"]],[0.5,["Half a year", "0.5"]],[0.98,["One year", "1"]]]), [["Dividend: 4", "Dividend: 4"],:g], [["Interest rate: 0.05", "Interest: 0.05"],:a], [["Years to the dividend: 0.5", "Years: 0.5"],:o], [["Average value of the option then: 8.2", "Then worth: 8.2"],:y])
  end

  DRAWINGS["options/heston-nandi-garch-model"] = lambda do |d|
    d.given(d.plot(["Variance of tomorrow, for each surprise of today", "Variance, for each surprise"],[-3.1, 3.1],[0.6, 1.42],[[:line,[[-3,1.312],[-2.925,1.287],[-2.85,1.261],[-2.775,1.236],[-2.7,1.212],[-2.625,1.188],[-2.55,1.165],[-2.475,1.143],[-2.4,1.121],[-2.325,1.099],[-2.25,1.078],[-2.175,1.058],[-2.1,1.038],[-2.025,1.019],[-1.95,1],[-1.875,0.982],[-1.8,0.964],[-1.725,0.948],[-1.65,0.931],[-1.575,0.915],[-1.5,0.9],[-1.425,0.885],[-1.35,0.871],[-1.275,0.858],[-1.2,0.845],[-1.125,0.832],[-1.05,0.82],[-0.975,0.809],[-0.9,0.798],[-0.825,0.788],[-0.75,0.778],[-0.675,0.769],[-0.6,0.76],[-0.525,0.753],[-0.45,0.745],[-0.375,0.738],[-0.3,0.732],[-0.225,0.726],[-0.15,0.721],[-0.075,0.717],[0,0.712],[0.075,0.709],[0.15,0.706],[0.225,0.704],[0.3,0.702],[0.375,0.701],[0.45,0.7],[0.525,0.7],[0.6,0.7],[0.675,0.702],[0.75,0.703],[0.825,0.705],[0.9,0.708],[0.975,0.711],[1.05,0.715],[1.125,0.72],[1.2,0.724],[1.275,0.73],[1.35,0.736],[1.425,0.743],[1.5,0.75],[1.575,0.758],[1.65,0.766],[1.725,0.775],[1.8,0.784],[1.875,0.795],[1.95,0.805],[2.025,0.816],[2.1,0.828],[2.175,0.84],[2.25,0.853],[2.325,0.867],[2.4,0.88],[2.475,0.895],[2.55,0.91],[2.625,0.926],[2.7,0.942],[2.775,0.959],[2.85,0.976],[2.925,0.994],[3,1.012]],:m],[:dot,-2,1.0125,:y,["Fall of 2: 1.01", "-2: 1.01"],:downleft],[:dot,2,0.8125,:n,["Rise of 2: 0.81", "2: 0.81"],:downright]],:ticks=>[[-2,["-2", "-2"]],[0,["No surprise: 0", "0"]],[2,["2", "2"]]]), [["Base: 0.1", "Base: 0.1"],:a], [["Weight of today: 0.6", "Weight: 0.6"],:o], [["Variance today: 1", "Today: 1"],:v], [["Weight of the surprise: 0.05", "Surprise: 0.05"],:g], [["Lean: 0.5", "Lean: 0.5"],:e])
  end

  DRAWINGS["options/local-volatility-surface"] = lambda do |d|
    d.given(d.plot(["Expected variance up to one and two years, by strike", "Variance, by strike"],[79.0, 121.0],[1.8, 11.2],[[:line,[[80,5.214],[80.5,5.155],[81,5.098],[81.5,5.041],[82,4.986],[82.5,4.932],[83,4.879],[83.5,4.827],[84,4.776],[84.5,4.726],[85,4.677],[85.5,4.629],[86,4.582],[86.5,4.535],[87,4.49],[87.5,4.446],[88,4.403],[88.5,4.36],[89,4.318],[89.5,4.278],[90,4.238],[90.5,4.199],[91,4.16],[91.5,4.123],[92,4.086],[92.5,4.051],[93,4.016],[93.5,3.981],[94,3.948],[94.5,3.915],[95,3.883],[95.5,3.851],[96,3.821],[96.5,3.791],[97,3.762],[97.5,3.733],[98,3.705],[98.5,3.678],[99,3.651],[99.5,3.625],[100,3.6],[100.5,3.575],[101,3.551],[101.5,3.528],[102,3.505],[102.5,3.483],[103,3.461],[103.5,3.44],[104,3.419],[104.5,3.399],[105,3.38],[105.5,3.361],[106,3.343],[106.5,3.325],[107,3.307],[107.5,3.291],[108,3.274],[108.5,3.259],[109,3.243],[109.5,3.229],[110,3.214],[110.5,3.2],[111,3.187],[111.5,3.174],[112,3.162],[112.5,3.15],[113,3.138],[113.5,3.127],[114,3.117],[114.5,3.106],[115,3.097],[115.5,3.087],[116,3.078],[116.5,3.07],[117,3.061],[117.5,3.054],[118,3.046],[118.5,3.039],[119,3.033],[119.5,3.027],[120,3.021]],:n],[:line,[[80,10.437],[80.5,10.372],[81,10.308],[81.5,10.246],[82,10.185],[82.5,10.124],[83,10.065],[83.5,10.007],[84,9.95],[84.5,9.894],[85,9.839],[85.5,9.785],[86,9.732],[86.5,9.68],[87,9.63],[87.5,9.579],[88,9.53],[88.5,9.482],[89,9.435],[89.5,9.389],[90,9.343],[90.5,9.299],[91,9.255],[91.5,9.212],[92,9.17],[92.5,9.129],[93,9.088],[93.5,9.048],[94,9.01],[94.5,8.971],[95,8.934],[95.5,8.897],[96,8.862],[96.5,8.826],[97,8.792],[97.5,8.758],[98,8.725],[98.5,8.693],[99,8.661],[99.5,8.63],[100,8.6],[100.5,8.57],[101,8.541],[101.5,8.513],[102,8.485],[102.5,8.458],[103,8.431],[103.5,8.405],[104,8.38],[104.5,8.355],[105,8.331],[105.5,8.307],[106,8.284],[106.5,8.262],[107,8.24],[107.5,8.218],[108,8.197],[108.5,8.177],[109,8.157],[109.5,8.138],[110,8.119],[110.5,8.101],[111,8.083],[111.5,8.065],[112,8.048],[112.5,8.032],[113,8.016],[113.5,8.001],[114,7.986],[114.5,7.971],[115,7.957],[115.5,7.943],[116,7.93],[116.5,7.917],[117,7.904],[117.5,7.892],[118,7.881],[118.5,7.87],[119,7.859],[119.5,7.848],[120,7.838]],:m],[:gap,100,3.6,8.6,:a,["In a year: 0.05", "0.05"],:right],[:text,119,8.9,["Two years", "2 years"],:m,:end],[:text,119,4.1,["One year", "1 year"],:n,:end]],:ticks=>[[82,["80", "80"]],[100,["Strike 100", "100"]],[118,["120", "120"]]]), [["g, from the shape of the curve: 0.8", "g, the shape: 0.8"],:o])
  end

  DRAWINGS["options/model-free-implied-volatility"] = lambda do |d|
    d.given(d.signed(["Price of the option at each strike: puts below 100, calls above it", "Option price, by strike"],[0.22, 0.48, 1.03, 2.09, 3.95, 1.83, 0.67, 0.18, 0.03],:g,:labels=>["80","85","90","95","100","105","110","115","120"]), [["Strikes: 80 to 120", "Strikes: 80 to 120"],:v], [["Steps of 5", "Steps of 5"],:o], [["Years: 0.25", "Years: 0.25"],:a], [["Interest rate: 0.04", "Interest: 0.04"],:e], [["Forward price: 100", "Forward: 100"],:y])
  end

  DRAWINGS["options/risk-neutral-moments"] = lambda do |d|
    d.given(d.plot(["How likely each price is in three months, according to the options", "How likely each price is"],[60.0, 130.0],[0.0, 0.11],[[:line,[[60,0.001],[60.875,0.002],[61.75,0.002],[62.625,0.002],[63.5,0.003],[64.375,0.003],[65.25,0.004],[66.125,0.004],[67,0.005],[67.875,0.005],[68.75,0.006],[69.625,0.007],[70.5,0.007],[71.375,0.008],[72.25,0.009],[73.125,0.01],[74,0.011],[74.875,0.012],[75.75,0.014],[76.625,0.015],[77.5,0.016],[78.375,0.018],[79.25,0.019],[80.125,0.021],[81,0.022],[81.875,0.024],[82.75,0.026],[83.625,0.028],[84.5,0.03],[85.375,0.033],[86.25,0.035],[87.125,0.038],[88,0.041],[88.875,0.045],[89.75,0.048],[90.625,0.052],[91.5,0.057],[92.375,0.061],[93.25,0.066],[94.125,0.071],[95,0.075],[95.875,0.08],[96.75,0.084],[97.625,0.088],[98.5,0.092],[99.375,0.095],[100.25,0.097],[101.125,0.098],[102,0.099],[102.875,0.098],[103.75,0.097],[104.625,0.094],[105.5,0.091],[106.375,0.087],[107.25,0.082],[108.125,0.077],[109,0.071],[109.875,0.065],[110.75,0.059],[111.625,0.053],[112.5,0.047],[113.375,0.041],[114.25,0.036],[115.125,0.031],[116,0.026],[116.875,0.022],[117.75,0.018],[118.625,0.015],[119.5,0.012],[120.375,0.01],[121.25,0.008],[122.125,0.006],[123,0.005],[123.875,0.004],[124.75,0.003],[125.625,0.002],[126.5,0.002],[127.375,0.001],[128.25,0.001],[129.125,0.001],[130,0.001]],:m],[:line,[[60,0],[60.875,0],[61.75,0],[62.625,0],[63.5,0.001],[64.375,0.001],[65.25,0.001],[66.125,0.001],[67,0.002],[67.875,0.002],[68.75,0.002],[69.625,0.003],[70.5,0.004],[71.375,0.004],[72.25,0.005],[73.125,0.006],[74,0.007],[74.875,0.009],[75.75,0.01],[76.625,0.012],[77.5,0.014],[78.375,0.016],[79.25,0.019],[80.125,0.022],[81,0.025],[81.875,0.028],[82.75,0.031],[83.625,0.035],[84.5,0.039],[85.375,0.043],[86.25,0.047],[87.125,0.051],[88,0.055],[88.875,0.059],[89.75,0.063],[90.625,0.068],[91.5,0.071],[92.375,0.075],[93.25,0.078],[94.125,0.081],[95,0.084],[95.875,0.086],[96.75,0.088],[97.625,0.089],[98.5,0.089],[99.375,0.089],[100.25,0.089],[101.125,0.088],[102,0.086],[102.875,0.084],[103.75,0.082],[104.625,0.079],[105.5,0.075],[106.375,0.072],[107.25,0.068],[108.125,0.064],[109,0.06],[109.875,0.056],[110.75,0.051],[111.625,0.047],[112.5,0.043],[113.375,0.039],[114.25,0.035],[115.125,0.032],[116,0.028],[116.875,0.025],[117.75,0.022],[118.625,0.019],[119.5,0.017],[120.375,0.014],[121.25,0.012],[122.125,0.011],[123,0.009],[123.875,0.008],[124.75,0.006],[125.625,0.005],[126.5,0.004],[127.375,0.004],[128.25,0.003],[129.125,0.002],[130,0.002]],:n,true],[:text,72,0.021,["Large falls", "Falls"],:t,:mid],[:text,122,0.033,["Dashed: normal", "Normal"],:n,:mid]],:ticks=>[[70,["70", "70"]],[100,["Price today: 100", "100"]],[128,["128", "128"]]]), [["Interest rate: 0.04", "Interest: 0.04"],:a], [["Years: 0.25", "Years: 0.25"],:o], [["W: -0.0014", "W: -0.0014"],:v], [["V: 0.0113", "V: 0.0113"],:g], [["Expected return: -0.0055", "Expected: -0.0055"],:y])
  end
end
