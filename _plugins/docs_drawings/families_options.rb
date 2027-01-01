# frozen_string_literal: true

# Pages about one option Greek or approximation share a drawing: the same layout and colours
module DocsIllustrations
  class Pen
    # a curve with the dashed straight line of its slope at one point. The line gets its own name, at name_at [x, y, align]
    def tangent_curve(title, xs, function, at, label, tone, place: :upleft, run: 0.32, room: 0.14, **rest)
      values = (0..60).map { |i| function.(xs[0] + (xs[1] - xs[0]) * i / 60.0) }
      lo, hi = values.minmax
      pad = (hi - lo) * room
      step = (xs[1] - xs[0]) / 2000.0
      near = [at, xs[0] + step].max
      slope = (function.(near + step) - function.(near - step)) / (2 * step)
      line = [-1, 1].map { |side| v = (at + side * run * (xs[1] - xs[0])).clamp(*xs); [v, function.(at) + slope * (v - at)] }
      line = line.map { |v, height| inside = height.clamp(lo - pad, hi + pad); [slope.zero? ? v : at + (inside - function.(at)) / slope, inside] }
      plot(title, xs, [lo - pad, hi + pad], [[:line, line, :m, true], [:line, function, tone], [:dot, at, function.(at), tone, label, place]], **rest)
    end
  end

  DRAWINGS["options/arbitrage"] = lambda do |d|
    d.given(d.pillars([["Options in the market","Options"],:v,[[7,:v,nil,"7.00"]]],[["Stock less the strike, in today's money","Stock less strike"],:a,[[4.88,:a,nil,"4.88"],[2.12,:n,nil,"2.12"]]],:note=>["Gain without risk: 2.12","Gain: 2.12"],:note_at=>5.94,:note_tone=>:m), [["Call in the market: 12","Call: 12"],:v],[["Put in the market: 5","Put: 5"],:e], [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/asian-option"] = lambda do |d|
    d.given(d.plot(["Stock price, and its average so far dashed","Price, and average dashed"],[0,20],[94,120],[[:line,STOCK.each_with_index.map{|v,i|[i,v]},:m],[:line,(0..20).map{|i|[i,Math.exp(STOCK[0..i].sum{|v|Math.log(v)}/(i+1))]},:a,true],[:dot,20,107.8,:a,["Average: 107.8","107.8"],:up],[:text,1,118,["Stock price","Stock price"],:m,:start]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]]), [["Mean of the log average: 4.62","Log mean: 4.62"],:a],[["Variance of the log average: 0.0133","Variance: 0.0133"],:v], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Weight on the average, N(d1): 0.597","Weight, N(d1): 0.597"],:e], [["Chance of ending above the strike, N(d2): 0.552","Chance above strike, N(d2): 0.552"],:e], ["Average price so far", :a, :dash])
  end

  DRAWINGS["options/barone-adesi-whaley-approximation"] = lambda do |d|
    d.given(d.plot(["Premium for early exercise against the stock price","Premium for early exercise"],[78,125],[-0.1,3.2],[[:line,(82..125).map{|x|[x,2.614*(x/81.7)**-7.95]}.unshift([81.7,2.614]),:m],[:line,[[81.7,-0.1],[81.7,2.614]],:e,true],[:dot,81.7,2.614,:o,["Premium at 81.7: 2.61","Premium: 2.61"],:upright],[:dot,100,0.524,:a,["Premium at 100: 0.52","At 100: 0.52"],:upright],[:text,83,0.3,["Exercise early below here","Exercise below"],:e,:start]],:ticks=>[[81.7,"81.7"],[100,"100"],[125,"125"]],:xname=>"Stock price"), [["European put, without early exercise: 5.57","European put: 5.57"],:v],[["Critical stock price: 81.7","Critical price: 81.7"],:e],[["Fading rate, lambda: -7.95","Lambda: -7.95"],:g])
  end

  DRAWINGS["options/binary-option"] = lambda do |d|
    d.given(d.plot(["Value of the option, and its payoff at expiry dashed","Value, and payoff dashed"],[70,130],[-0.06,1.16],[[:line,[[70,0],[100,0],[100,1],[130,1]],:m,true],[:line,->(x){-OPTION.(:dual,:k=>10000.0/x)},:a],[:dot,100,0.532,:a,["Value today: 0.53","Today: 0.53"],:upleft],[:text,113,1.08,["Payoff at expiry","Payoff"],:m,:start]],:ticks=>[[70,"70"],[100,"100"],[130,"130"]],:xname=>"Stock price"), [["Pays 1 if the stock ends above the strike","Pays 1 above strike"],:m], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance of ending above the strike, N(d2): 0.560","Chance above strike, N(d2): 0.560"],:e])
  end

  DRAWINGS["options/bjerksund-stensland-1993-approximation"] = lambda do |d|
    d.given(d.plot(["Stock price and the trigger price","Stock and trigger price"],[0,20],[95,132],[[:line,[[0,100],[2,104],[4,101],[6,107],[8,111],[10,108],[12,113],[14,116],[16,114],[18,121],[19,125.1]],:m],[:line,[[0,125.1],[20,125.1]],:e],[:dot,19,125.1,:e,["Exercise","Exercise"],:upleft],[:text,0.2,127.6,["Trigger price: 125.1","Trigger: 125.1"],:e,:start],[:text,1,96.5,["Stock price","Stock price"],:m,:start]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]],:xname=>"Years"), [["Lowest possible trigger: 100","Lowest: 100"],:a],[["Highest possible trigger: 144.1","Highest: 144.1"],:o],[["Exponent h(T): -0.838","Exponent: -0.838"],:v])
  end

  DRAWINGS["options/bjerksund-stensland-2002-approximation"] = lambda do |d|
    d.given(d.plot(["Stock price and the trigger price","Stock and trigger price"],[0,20],[95,132],[[:line,[[0,100],[2,104],[4,101],[6,107],[8,111],[10,108],[12,113],[14,116],[16,114],[17.5,121.6]],:m],[:line,[[0,125.1],[12.36,125.1]],:e],[:line,[[12.36,121.6],[20,121.6]],:e],[:at,12.36,:m,["62% of the year","62%"]],[:dot,17.5,121.6,:e],[:text,0.2,127.6,["First trigger: 125.1","First: 125.1"],:e,:start],[:text,19.8,124.2,["Second trigger: 121.6","Second: 121.6"],:e,:end],[:text,1,96.5,["Stock price","Stock price"],:m,:start]],:ticks=>[[0,["Today","Today"]],[20,["1 year","1 year"]]],:xname=>"Years"), [["Lowest possible trigger: 100","Lowest: 100"],:a],[["Highest possible trigger: 144.1","Highest: 144.1"],:o],[["Exponent h(t): -0.670","Exponent: -0.670"],:v])
  end

  DRAWINGS["options/black-76-model"] = lambda do |d|
    d.given(d.flow([53.98,:a,["Futures price times N(d1)", "Futures price times N(d1)"]],[-46.02,:o,["Strike price times N(d2)", "Strike price times N(d2)"]],[-0.39,:y,["Discount of a year of interest", "Discount of a year"]],[7.58,:m,["Value of the call","Call value"],:new]), ["Futures price: 100", :a], ["Strike: 100", :o], ["1 year", :g], ["Rate: 5%", :y], ["Weight on the futures, N(d1): 0.5398", :e], ["Chance of ending above the strike, N(d2): 0.4602", :e])
  end

  DRAWINGS["options/black-scholes-model"] = lambda do |d|
    d.given(d.plot(["Value of the call, and its payoff at expiry dashed","Value, and payoff dashed"],[70,130],[-1,34],[[:line,[[70,0],[100,0],[130,30]],:m,true],[:line,->(x){OPTION.(:call,:s=>x)},:a],[:dot,100,10.45,:a,["Value today: 10.45","Value today: 10.45"],:upleft],[:text,116,6,["Payoff at expiry","Payoff at expiry"],:m,:start],[:text,103,1.2,["Strike","Strike"],:o,:start],[:dot,100,0,:o]],:ticks=>[[70,"70"],[100,"100"],[130,"130"]],:xname=>"Stock price"), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Weight on the stock, N(d1): 0.637","Weight, N(d1): 0.637"],:e], [["Chance of ending above the strike, N(d2): 0.560","Chance above strike, N(d2): 0.560"],:e])
  end

  DRAWINGS["options/chooser-options"] = lambda do |d|
    d.given(d.plot(["Value after half a year, for each stock price","Value after half a year"],[75,125],[-1,28],[[:line,->(x){OPTION.(:put,:s=>x,:t=>0.5)},:m,true],[:line,->(x){OPTION.(:call,:s=>x,:t=>0.5)},:m,true],[:line,->(x){[OPTION.(:put,:s=>x,:t=>0.5),OPTION.(:call,:s=>x,:t=>0.5)].max},:a],[:text,80,22,["Put, dashed","Put"],:m,:start],[:text,100,15,["Higher of the two values", "Higher of the two"],:a,:mid],[:text,125,7,["Call, dashed","Call"],:m,:end]],:ticks=>[[75,"75"],[100,"100"],[125,"125"]],:xname=>"Stock price"), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Chances used: 0.637, 0.560, 0.336, 0.389","Chances: 0.637, 0.560, 0.336, 0.389"],:e])
  end

  DRAWINGS["options/color"] = lambda do |d|
    d.given(d.tangent_curve(["Gamma of the call as time passes","Gamma as time passes"], [0.0,0.9], ->(x) { OPTION.(:gamma, :t=>1-x) }, 0.0, nil, :g, place: :up, run: 0.9, ticks: [[0,["Today","Today"]],[0.45,["Time passed","Time passed"]],[0.9,["Expiry in 5 weeks","5 weeks left"]]], xname: "Time"), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["If this rate kept going", :m, :dash], ["Today: gamma rises 0.0105 a year", :g, :dot])
  end

  DRAWINGS["options/curran-approximation"] = lambda do |d|
    d.given(d.flow([64.69,:a,["Expected average","Average"]],[-56.16,:o,["Strike paid","Strike"]],[-0.42,:y,["Interest, a year","Interest"]],[nil,:m,["Call value","Call"]]), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance of ending above the strike: 0.562","Chance above strike: 0.562"],:e], ["Volatility: 20%", :v])
  end

  DRAWINGS["options/delta-hedging-backtest"] = lambda do |d|
    d.given(d.rows(110,[["Share worth 110 at expiry","Share worth 110"],:a,[[110,:a,nil,""]]],[["Loan of 99.2 and payoff of 10, which leaves 0.8","Loan 99.2, payoff 10, left 0.8"],:t,[[99.2,:o,nil,"99.2"],[10,:e,nil,"10"],[0.8,:m,nil,""]]]), [["Shares held: 1","Shares: 1"],:v],[["0.25 years","0.25 years"],:g],[["Rate: 5%","Rate: 5%"],:y], ["Loan: 99.2", :o], ["Payoff of the call: 10", :e])
  end

  DRAWINGS["options/delta-hedging-simulation"] = lambda do |d|
    counts = [0, 1, 2, 3, 5, 9, 11, 19, 30, 38, 53, 54, 73, 77, 88, 90, 77, 75, 68, 65, 51, 34, 29, 18, 13, 7, 4, 3, 2, 1, 0]
    bars = counts.each_with_index.map { |n, i| v = -3.0 + i * 0.2; [:bar, v, n, 0, v.abs <= 0.95 ? :g : :n, 0.088] }
    items = bars + [[:line, [[-0.92, 94], [0.92, 94]], :g], [:text, 0, 98, ["0.92 on each side", "0.92 on each side"], :g, :mid]]
    d.given(d.plot(["Runs", "Runs"], [-3.2, 3.2], [0, 106], items, :ticks => [[-2, "-2"], [0, "0"], [2, "2"]], :xname => ["Hedging result per option", "Hedging result"]), [["Vega: 37.5", "Vega: 37.5"], :a], [["Volatility: 20%", "Vol.: 20%"], :v], [["Hedged 52 times, once a week", "Hedged 52 times"], :o], [["1,000 runs", "1,000 runs"], :m])
  end

  DRAWINGS["options/dual-delta"] = lambda do |d|
    d.given(d.tangent_curve(["Value of the call against its strike","Value against the strike"], [70,130], ->(x) { OPTION.(:call, :k=>x) }, 100, ["Slope at 100: -0.53","Slope: -0.53"], :o, place: :upright, ticks: [[70,"70"],[100,"100"],[130,"130"]], xname: "Strike"), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Chance of ending above the strike, N(d2): 0.560","Chance above strike, N(d2): 0.560"],:e], ["Straight line with the same slope", :m, :dash])
  end

  DRAWINGS["options/dual-gamma"] = lambda do |d|
    d.given(d.tangent_curve(["Dual delta against the strike","Dual delta against the strike"], [60,150], ->(x) { OPTION.(:dual, :k=>x) }, 100, ["Slope at 100: 0.019","Slope: 0.019"], :o, place: :upleft, ticks: [[60,"60"],[100,"100"],[150,"150"]], xname: "Strike"), [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Density at d2, phi(d2): 0.394", "Density: 0.394"],:e], ["Straight line with the same slope", :m, :dash])
  end

  DRAWINGS["options/charm"] = lambda do |d|
    d.given(d.tangent_curve(["Delta of the call as time passes","Delta as time passes"], [0.0,0.98], ->(x) { OPTION.(:delta, :t=>1-x) }, 0.0, ["Rate today: -0.066 a year", "-0.066 a year"], :g, place: :upright, run: 0.9, ticks: [[0,["Today","Today"]],[0.5,["Time passed","Time passed"]],[0.98,["Expiry","Expiry"]]], xname: "Time"), [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["If this rate kept going", :m, :dash])
  end

  DRAWINGS["options/escrowed-dividend-model"] = lambda do |d|
    d.given(d.rows(100,[["Stock price: 100","Stock price: 100"],:a,[[100,:a,nil,""]]],[["Dividend: 10.25 in half a year, worth 10 today","Dividend: 10.25, worth 10 today"],:o,[[90,:m,nil,["Adjusted stock price: 90", "Adjusted: 90"]],[10,:o,nil,"10"]]]), [["Dividend after 0.5 years","After 0.5 years"],:g], [["Rate: 5%","Rate: 5%"],:y])
  end

  DRAWINGS["options/exact-inversion-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,119.6]],:a],[:line,[[0,100],[1,86.7]],:o],[:dot,0,100,:m,["Today: 100","Today: 100"],:up],[:dot,1,119.6,:a,["Up: 119.6","Up: 119.6"],:upleft],[:dot,1,86.7,:o,["Down: 86.7","Down: 86.7"],:downleft],[:text,0.42,116.3,["Chance of up: 56%","Up: 56%"],:e,:end],[:text,0.42,81.4,["Chance of down: 44%","Down: 44%"],:m,:end]],:ticks=>[[0,["Today","Today"]],[1,["1 year","1 year"]]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Approximation of N(d1): 0.637", "N(d1): 0.637"],:v], [["Approximation of N(d2): 0.560", "N(d2): 0.560"],:e])
  end

  DRAWINGS["options/exchange-options"] = lambda do |d|
    d.given(d.rows(100,[["First stock: 100 times N(d1) is 73.5", "First stock: 73.5"],:a,[[73.46,:a,nil,"73.5"],[26.54,:b,nil,""]]],[["Second stock: 90 times N(d2) is 59.9", "Second stock: 59.9"],:o,[[59.87,:o,nil,"59.9"],[30.13,:p,nil,""]]],[["Option: 73.5 less 59.9 is 13.6","Option: 13.6"],:m,[[13.59,:m,nil,"13.6"]]],:high=>d.s(46,42)), [["1 year","1 year"],:g],[["No dividends","No dividends"],:m],[["Weight on the first stock, N(d1): 0.735","Weight, N(d1): 0.735"],:e],[["Weight on the second stock, N(d2): 0.665","Weight, N(d2): 0.665"],:e])
  end

  DRAWINGS["options/finite-difference-method"] = lambda do |d|
    d.given(d.signed(nil,[3.03,-1.09,-0.28,1.66],[:a,:o,:y,:m],labels: [d.s("Curvature term","Curve"),"Slope term",d.s("Interest term","Interest term"),"Total"]), [["Curvature of the value: 151.3","Curvature: 151.3"],:a],[["Slope of the value: -36.3","Slope: -36.3"],:o],[["Value of the put: 5.57","Value: 5.57"],:g],[["Volatility: 20%","Vol: 20%"],:v],[["Rate: 5%","Rate: 5%"],:y],[["No dividend","No dividend"],:m])
  end

  DRAWINGS["options/garman-kohlhagen-model"] = lambda do |d|
    d.given(d.plot(["Value of the call, and without a foreign rate dashed","Value, no foreign rate dashed"],[80,120],[-0.5,27],[[:line,->(x){OPTION.(:call,:s=>x)},:m,true],[:line,->(x){OPTION.(:call,:s=>x,:q=>0.03)},:a],[:dot,100,8.65,:a,["Option value: 8.65","Value: 8.65"],:downright],[:text,82,20,["Dashed: no foreign rate","Dashed: no foreign"],:m,:start]],:ticks=>[[80,"80"],[100,"100"],[120,"120"]],:xname=>"Exchange rate"), [["Exchange rate today: 100","Exchange rate: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["Foreign rate: 3%","Foreign rate: 3%"],:v], [["Domestic rate: 5%","Domestic rate: 5%"],:y], [["1 year","1 year"],:g], [["Weight on the exchange rate, N(d1): 0.579","Weight, N(d1): 0.579"],:e], [["Chance of ending above the strike, N(d2): 0.500","Chance above strike, N(d2): 0.500"],:e])
  end

  DRAWINGS["options/heston-model-calibration"] = lambda do |d|
    d.given(d.plot(["Variance of the stock over three years","Variance over three years"],[0,3],[0,0.1],[[:level,0.04,:o],[:text,3,0.02,["Long-run level: 0.04","Long run: 0.04"],:o,:end],[:line,(0..60).map{|i| t=i/20.0; [t,0.04+0.05*Math.exp(-2*t)+0.007*Math.sin(i*1.3)*Math.sin(i*0.47)]},:m],[:text,0.42,0.078,["Mean reversion speed: 2", "Mean reversion speed: 2"],:a,:start],[:text,1.6,0.095,["Variance over time","Variance"],:m,:start]],:ticks=>[[0,["Today","Today"]],[1,["1 year","1 year"]],[2,["2 years","2 years"]],[3,["3 years","3 years"]]],:xname=>"Time"), [["Mean reversion speed, kappa: 2","Speed: 2"],:a],[["Level it returns to, theta: 0.04","Level: 0.04"],:o],[["Size of the swings, sigma: 0.2","Swings: 0.2"],:v])
  end

  DRAWINGS["options/ju-zhong-approximation"] = lambda do |d|
    d.given(d.flow([5.574,:v,["European put","European"]],[0.524,:o,["Early-exercise premium","Premium"]],[-0.028,:y,["Correction of the premium","Correction"]],[6.07,:m,["American put","American"],:new]), ["Premium scale: 2.61", :o], ["Stock: 100", :a], ["Critical stock price: 81.7", :e], ["Fading rate, lambda: -7.95", :g], ["Correction, chi(S): -0.056", :y])
  end

  DRAWINGS["options/kirk-approximation"] = lambda do |d|
    d.given(d.rows(115.13,[["First stock, forward price: 105.13","First stock: 105.13"],:a,[[105.13,:a,nil,""]]],[["Second stock plus the strike of 10, as one asset: 115.13","Second plus strike: 115.13"],:o,[[105.13,:o,nil,"105.13"],[10,:v,nil,"10"]]]), [["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y],[["Weight on the first stock, N(d1): 0.3529","Weight, N(d1): 0.3529"],:e],[["Chance of ending above the strike, N(d2): 0.2845","Chance above strike, N(d2): 0.2845"],:e], ["Weighted: 37.10 less 32.75, less interest: 4.13", :m])
  end

  DRAWINGS["options/lambda"] = lambda do |d|
    d.given(d.rows(63.7, [["Stock position with the same price change: 63.7", "Equal stock position: 63.7"],:a,[[63.7,:a]]], [["Price of the call: 10.45, or 63.7 divided by 6.09", "Price of the call: 10.45"],:o,[[10.45,:o,nil,"",6],[1.0,:p,nil,""]]], :high=>d.s(46,42)), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Weight on the stock, N(d1): 0.637","Weight, N(d1): 0.637"],:e])
  end

  DRAWINGS["options/leisen-reimer-tree"] = lambda do |d|
    d.given(d.plot(["Stock price after one step of a year","Stock price after a year"],[0,1],[69,143],[[:line,[[0,100],[1,119.4]],:a],[:line,[[0,100],[1,87.1]],:o],[:dot,0,100,:m,["Today: 100","Today: 100"],:up],[:dot,1,119.4,:a,["Up: 119.4","Up: 119.4"],:upleft],[:dot,1,87.1,:o,["Down: 87.1","Down: 87.1"],:downleft],[:text,0.42,115.1,["Chance of up: 56%","Up: 56%"],:e,:end],[:text,0.42,83.6,["Chance of down: 44%","Down: 44%"],:m,:end]],:ticks=>[[0,["Today","Today"]],[1,["1 year","1 year"]]],:left=>16), [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Approximation of N(d1): 0.634", "N(d1): 0.634"],:v], [["Approximation of N(d2): 0.558", "N(d2): 0.558"],:e])
  end

  DRAWINGS["options/max-pain"] = lambda do |d|
    d.given(d.plot(["Payout for each price at expiry","Payout for each price"],[90,120],[-8,215],[[:line,[[90,0],[100,0],[120,200]],:a,true],[:line,[[90,100],[110,0],[120,0]],:o,true],[:line,[[90,100],[100,50],[110,100],[120,200]],:m],[:text,92,150,["Total of both","Total"],:m,:start],[:text,104,190,["Calls, dashed","Calls"],:a,:start],[:text,91,30,["Puts, dashed","Puts"],:o,:start],[:dot,105,75,:m,["At 105: 75","At 105: 75"],:upleft],[:dot,100,50,:m]],:ticks=>[[90,"90"],[100,["Max pain: 100","100"]],[110,"110"],[120,"120"]],:xname=>"Price at expiry"), [["10 calls: each pays the price above 100","10 calls"],:a],[["5 puts: each pays the price below 110","5 puts"],:o],[["Calls and puts together at 105: 75","Total at 105: 75"],:m], ["A call pays 105 - 100 = 5", :v], ["A put pays 110 - 105 = 5", :g])
  end

  DRAWINGS["options/put-call-parity"] = lambda do |d|
    items = [[:line, [[70, 0], [100, 0], [130, 30]], :v], [:line, [[70, -30], [100, 0], [130, 0]], :e], [:line, [[70, -30], [130, 30]], :a, true], [:at, 100, :o, "Strike: 100"],
             [:text, 116, 24, ["Call bought", "Call bought"], :v, :end], [:text, 84, -21.5, ["Put sold", "Put sold"], :e, :start], [:text, 129, -16, ["Dashed: the two together, the stock less 100", "Together: stock less 100"], :a, :end]]
    d.given(d.plot(["Result at expiry", "Result at expiry"], [70, 130], [-34, 36], items, :zero => true, :ticks => [[75, "75"], [125, "125"]], :xname => ["Stock price", "Stock price"]),
            [["Stock: 100", "Stock: 100"], :a], [["Call: 10.45", "Call: 10.45"], :v], [["Put: 5.57", "Put: 5.57"], :e], [["1 year", "1 year"], :g], [["Rate: 5%", "Rate: 5%"], :y], [["No dividend", "No dividend"], :m])
  end

  DRAWINGS["options/partial-derivative"] = lambda do |d|
    d.given(d.plot(["Price of the call for each strike","Call price for each strike"],[80,120],[0,27],[[:line,->(x){OPTION.(:call,:k=>x)},:o],[:line,[[90,16.7],[110,6.04]],:m,true],[:dots,[[90,16.7],[110,6.04]],:m],[:dot,100,10.45,:o,["Call at 100: 10.45","10.45"],:upright],[:text,101,17.5,["Call price, below the straight line", "Call price"],:t,:start],[:text,80.5,7,["Dashed: straight line from 90 to 110","Dashed: straight line"],:m,:start]],:ticks=>[[80,"80"],[90,"90"],[100,"100"],[110,"110"],[120,"120"]],:xname=>"Strike"), [["Stock: 100","Stock: 100"],:a], [["Strike: 100","Strike: 100"],:o], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Second derivative: 0.0188","Second derivative: 0.0188"],:e])
  end

  DRAWINGS["options/speed"] = lambda do |d|
    d.given(d.tangent_curve(["Gamma of the call against the stock price","Gamma against the stock price"], [50,160], ->(x) { OPTION.(:gamma, :s=>x) }, 100, ["Slope at 100: -0.0005 a dollar", "Slope: -0.0005"], :a, place: :upright, run: 0.2, ticks: [[50,"50"],[100,"100"],[160,"160"]], xname: "Stock price"), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], ["Straight line with the same slope", :m, :dash])
  end

  DRAWINGS["options/spread-options"] = lambda do |d|
    d.given(d.flow([37.10,:a,["First stock","First"]],[-29.65,:o,["Second stock","Second"]],[-3.12,:v,["Strike","Strike"]],[-0.21,:y,["Interest","Interest"]],[nil,:m,["The option","Option"]]), [["Forward prices: 105.13 each","Forwards: 105.13"],:a],[["Strike: 10","Strike: 10"],:v],[["1 year","1 year"],:g],[["Rate: 5%","Rate: 5%"],:y],[["Chances used: 0.3529, 0.2820 and 0.3118","Chances: 0.3529, 0.2820, 0.3118"],:e])
  end

  DRAWINGS["options/variance-swap"] = lambda do |d|
    d.given(d.rows(0.0475,[["Variance over the year: 0.0475, half known and half expected","Variance: 0.0475"],:t,[[0.025,:a,nil,"Realised: 0.0250"],[0.0225,:v,nil,"Expected: 0.0225"]]],[["Strike of 20% squared: 0.04, and the gap of 0.0075","Strike: 0.0400, gap 0.0075"],:o,[[0.04,:o,nil,"Strike: 0.0400"],[0.0075,:m,nil,"0.0075"]]]), [["Half a year gone","Half a year gone"],:e],[["Of 1 year","Of 1 year"],:g],[["Rate: 5%","Rate: 5%"],:y], [["Difference of 0.0075, discounted for half a year: 0.0073", "Discounted difference: 0.0073"], :m], ["Realised variance: 0.050 a year", :a], ["Expected variance: 0.045 a year", :v])
  end

  DRAWINGS["options/haug-haug-lewis-model"] = lambda do |d|
    d.given(d.plot(["Share price, with a dividend of 4 at half a year","Share price, dividend of 4"],[0,1],[78,120],[[:line,[[0,100],[0.25,104],[0.5,100]],:m],[:line,[[0.5,96],[0.75,102],[1,106]],:m],[:gap,0.5,100,96,:g,["Dividend 4","Dividend: 4"],:downright],[:dot,0.5,100,:v,["Just before: 100","Before: 100"],:up],[:dot,0.5,96,:m,["Just after: 96","After: 96"],:downleft]],:ticks=>[[0,["Today","Today"]],[0.5,["Dividend day","Dividend"]],[1,["1 year","1 year"]]],:xname=>"Time"), [["Dividend: 4","Dividend: 4"],:g], [["Interest rate: 5%","Interest: 5%"],:a], [["Half a year to the dividend","Half a year"],:o], [["Average value just after the drop: 8.2","Value after drop: 8.2"],:y])
  end

  DRAWINGS["options/ultima"] = lambda do |d|
    d.given(d.tangent_curve(["Vomma of the call against the volatility","Vomma against the volatility"], [0.1,0.4], ->(x) { OPTION.(:vomma, :v=>x) }, 0.2, ["-1.83 a point","-1.83 a point"], :v, place: :upright, run: 0.2, ticks: [[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]], xname: "Volatility"), [["Vega: 37.5","Vega: 37.5"],:a], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["Straight line with the same slope", :m, :dash], [["Per 100 points of volatility: -183", "Per 100 points: -183"], :v])
  end

  DRAWINGS["options/vanna"] = lambda do |d|
    d.given(d.tangent_curve(["Delta of the call against the volatility","Delta against the volatility"], [0.08,0.4], ->(x) { OPTION.(:delta, :v=>x) }, 0.2, ["-0.0028 a point","-0.0028 a point"], :v, place: :upright, run: 0.22, ticks: [[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]], xname: "Volatility"), [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["Straight line with the same slope", :m, :dash], [["Per 100 points of volatility: -0.28", "Per 100 points: -0.28"], :v])
  end

  DRAWINGS["options/vera"] = lambda do |d|
    d.given(d.tangent_curve(["Rho of the call against the volatility","Rho against the volatility"], [0.08,0.4], ->(x) { OPTION.(:rho, :v=>x) }, 0.2, ["-0.66 a point","-0.66 a point"], :v, place: :upright, ticks: [[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]], xname: "Volatility"), [["Strike: 100","Strike: 100"],:o], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["Density at d2, phi(d2): 0.394", "Density: 0.394"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:m], ["Straight line with the same slope", :m, :dash], [["Per 100 points of volatility: -65.7", "Per 100 points: -65.7"], :v])
  end

  DRAWINGS["options/veta"] = lambda do |d|
    d.given(d.tangent_curve(["Vega of the call as time passes","Vega as time passes"], [0.0,0.96], ->(x) { OPTION.(:vega, :t=>1-x) }, 0.0, ["Today: -0.00045 a day","-0.00045 a day"], :g, place: :upright, run: 0.8, ticks: [[0,["Today","Today"]],[0.5,["Time passed","Time passed"]],[0.96,["Expiry","Expiry"]]], xname: "Time"), [["Stock: 100","Stock: 100"],:a], [["Volatility: 20%","Vol: 20%"],:v], [["1 year","1 year"],:g], [["Rate: 5%","Rate: 5%"],:y], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["Straight line with the same slope", :m, :dash])
  end

  DRAWINGS["options/vomma"] = lambda do |d|
    d.given(d.tangent_curve(["Vega of the call against the volatility","Vega against the volatility"], [0.08,0.4], ->(x) { OPTION.(:vega, :v=>x) }, 0.2, ["0.10 a point","0.10 a point"], :v, place: :upleft, ticks: [[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]], xname: "Volatility"), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["Straight line with the same slope", :m, :dash], [["Per 100 points of volatility: 9.85", "Per 100 points: 9.85"], :v])
  end

  DRAWINGS["options/zomma"] = lambda do |d|
    d.given(d.tangent_curve(["Gamma of the call against the volatility","Gamma against the volatility"], [0.1,0.4], ->(x) { OPTION.(:gamma, :v=>x) }, 0.2, ["-0.0009 a point","-0.0009 a point"], :v, place: :upright, run: 0.25, ticks: [[0.1,"10%"],[0.2,"20%"],[0.4,"40%"]], xname: "Volatility"), [["Stock: 100","Stock: 100"],:a], [["1 year","1 year"],:g], [["No dividend","No dividend"],:m], [["Density at d1, phi(d1): 0.375", "Density: 0.375"],:e], [["Scaled distance to the strike (d1): 0.35", "d1: 0.35"],:o], [["Scaled distance to the strike (d2): 0.15", "d2: 0.15"],:o], ["Straight line with the same slope", :m, :dash], [["Per 100 points of volatility: -0.089", "Per 100 points: -0.089"], :v])
  end
end
