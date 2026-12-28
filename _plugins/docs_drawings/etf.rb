# Plain diagrams for the etf pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["etf/contribution"] = lambda do |d|
    d.rows(103,[["The fund at the start: 100, of which 30 in one holding","The fund: 100, with 30 in one"],:a,[[30,:a,nil,"30"],[70,:n,nil,"70"]]],[["After that holding gains 10%: 103","It gains 10%: 103"],:o,[[30,:a,nil,"30"],[3,:o,nil,["3",""]],[70,:n,nil,"70"]]])
  end

  DRAWINGS["etf/holdings"] = lambda do |d|
    d.flow([40,:a,["Largest","1st"]],[30,:a,["Second","2nd"]],[20,:a,["Third","3rd"]],[nil,:m,["The three together","Together"]])
  end

  DRAWINGS["etf/liquidity"] = lambda do |d|
    d.rows(40,[["Assets of the fund: 40 billion","Assets: 40 billion"],:o,[[40,:o,nil,"40"]]],[["Traded on an average day: 2 billion","Traded a day: 2 billion"],:a,[[2,:a,nil,["2",""]]]])
  end

  DRAWINGS["etf/overlap"] = lambda do |d|
    d.rows(100,[["Fund A","Fund A"],:a,[[30,:v,nil,["Shared: 30%","30%"]],[70,:a,nil,["Only in fund A: 70%","Only in A: 70%"]]]],[["Fund B","Fund B"],:o,[[30,:v,nil,["Shared: 30%","30%"]],[70,:o,nil,["Only in fund B: 70%","Only in B: 70%"]]]])
  end

  DRAWINGS["etf/tracking"] = lambda do |d|
    d.signed(["Return of the fund less that of its index (points)","Fund less index (points)"],[0.1,-0.2,0.1,-0.1,0.3,-0.1],[:a,:o,:a,:o,:a,:o],:labels=>%w[Jan Feb Mar Apr May Jun])
  end
end
