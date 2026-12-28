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

  # two circles of the same size, 1.105 radius apart, so that the shared part is 30% of each
  DRAWINGS["etf/overlap"] = lambda do |d|
    r = d.s(104, 72)
    half = r * 1.105 / 2
    x, y = d.w / 2.0, r + 30
    d.circle(x - half, y, r, "u-a")
    d.circle(x + half, y, r, "u-o")
    up = Math.sqrt(r * r - half * half)
    d.path("M#{x.round(1)} #{(y - up).round(1)}A#{r} #{r} 0 0 1 #{x.round(1)} #{(y + up).round(1)}A#{r} #{r} 0 0 1 #{x.round(1)} #{(y - up).round(1)}Z", "u-v")
    d.t(x - half - r * 0.42, 14, ["Fund A", "Fund A"], "a-t", :mid)
    d.t(x + half + r * 0.42, 14, ["Fund B", "Fund B"], "o-t", :mid)
    d.t(x, y - 4, ["In both", "In both"], "in", :mid)
    d.t(x, y + 16, "30%", "in", :mid)
    [-1, 1].each do |side|
      d.t(x + side * (half + r * 0.4), y - 4, side.negative? ? ["Only in A", "Only in A"] : ["Only in B", "Only in B"], "in", :mid)
      d.t(x + side * (half + r * 0.4), y + 16, "70%", "in", :mid)
    end
    y + r + 8
  end

  DRAWINGS["etf/tracking"] = lambda do |d|
    d.signed(["Return of the fund less that of its index (points)","Fund less index (points)"],[0.1,-0.2,0.1,-0.1,0.3,-0.1],[:a,:o,:a,:o,:a,:o],:labels=>%w[Jan Feb Mar Apr May Jun])
  end
end
