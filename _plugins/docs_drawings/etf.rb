# Plain diagrams for the etf pages, drawn with the forms in shapes.rb
module DocsIllustrations
  DRAWINGS ||= {}

  DRAWINGS["etf/active-share"] = lambda do |d|
    d.signed(["Weight of each holding in fund A and in fund B (%)","Weight in fund A and in B (%)"],[50,20,30,30,20,50],[:a,:o,:a,:o,:a,:o],:labels=>[d.s("First, in A","1st, A"),d.s("First, in B","1st, B"),d.s("Second, in A","2nd, A"),d.s("Second, in B","2nd, B"),d.s("Third, in A","3rd, A"),d.s("Third, in B","3rd, B")])
  end

  DRAWINGS["etf/concentration"] = lambda do |d|
    d.given(d.areas(["Each holding, with its weight across and up","Weight across and up"],[50,50,:a,["50% squared: 0.25","0.25"],["50%","50%"],:m],[25,25,:a,["0.0625","0.06"],["25%","25%"],:m],[12.5,12.5,:a,nil,["12.5%",""],:m],[12.5,12.5,:a,nil,["12.5%",""],:m]), [["All squares together: 0.34","Together: 0.34"],:a])
  end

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
