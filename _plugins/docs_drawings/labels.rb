# frozen_string_literal: true

# Room for the labels in a graph. Each label starts where its drawing puts it and moves, as
# little as possible, until it is clear of every line, dot, bar edge and other label.
module DocsIllustrations
  CROWDED = [] # labels without a free place, for the offline check

  class Pen
    Box = Struct.new(:l, :t, :r, :b) do
      def shift(x, y)
        Box.new(l + x, t + y, r + x, b + y)
      end

      def near?(other, across, down)
        l < other.r + across && r > other.l - across && t < other.b + down && b > other.t - down
      end
    end

    # how far a label stays from a line, a dot and another label
    def clear
      @clear ||= big? ? [7, 6, 10] : [5, 4.5, 7]
    end

    def box_of(x, y, label, at, size: @size, bold: true)
      lines = label.to_s.split("|")
      wide = lines.map { |l| width_of(l, size) * (bold ? 1.06 : 1) }.max.to_f
      left = { :start => x, :mid => x - wide / 2, :end => x - wide }[at]
      Box.new(left, y - size * 0.74, left + wide, y + size * 0.06 + (lines.size - 1) * (size + 4))
    end

    # does the line from one point to another pass through the box, widened by room
    def crosses?(box, seg, room)
      x1, y1, x2, y2 = seg
      l, t, r, b = box.l - room, box.t - room, box.r + room, box.b + room
      return false if (x1 < l && x2 < l) || (x1 > r && x2 > r) || (y1 < t && y2 < t) || (y1 > b && y2 > b)
      from, to = 0.0, 1.0
      [[x2 - x1, l - x1, r - x1], [y2 - y1, t - y1, b - y1]].each do |d, lo, hi|
        if d.abs < 1e-9
          return false if lo.positive? || hi.negative?
        else
          a, z = [lo / d, hi / d].minmax
          from, to = [from, a].max, [to, z].min
          return false if from > to
        end
      end
      true
    end

    def touches?(box, dot, room)
      x, y, r = dot
      dx = x - x.clamp(box.l, box.r)
      dy = y - y.clamp(box.t, box.b)
      dx * dx + dy * dy < (r + room)**2
    end

    def clashes(box, hits, taken)
      a, b, c = clear
      hits[:segs].count { |q| crosses?(box, q, a) } + hits[:dots].count { |q| touches?(box, q, b) } * 3 + taken.count { |q| box.near?(q, c, c * 0.7) } * 5
    end

    # is there a line between the middle of one box and that of another
    def past_a_line?(from, to, segs)
      a, b = [from, to].map { |q| [(q.l + q.r) / 2.0, (q.t + q.b) / 2.0] }
      side = ->(p, q, o) { (q[0] - p[0]) * (o[1] - p[1]) - (q[1] - p[1]) * (o[0] - p[0]) }
      segs.any? do |x1, y1, x2, y2|
        c, e = [x1, y1], [x2, y2]
        side.(a, b, c) * side.(a, b, e) <= 0 && side.(c, e, a) * side.(c, e, b) <= 0 && a != b
      end
    end

    # the moves to try, nearest first; a move sideways counts for less than one up or down, labels are wide
    def moves
      @moves ||= begin
        far = big? ? [130, 84] : [84, 66]
        xs = (-far[0]..far[0]).step(big? ? 5 : 4).to_a | [0]
        ys = (-far[1]..far[1]).step(big? ? 4 : 3).to_a | [0]
        xs.product(ys).sort_by { |x, y| x.abs * 0.8 + y.abs }
      end
    end

    # place the labels [x, y, text, tone, at] in a frame [left, top, right, bottom] around the hits
    def settle(labels, hits, taken, frame)
      labels = labels.map { |x, y, label, tone, at| [x, y, label.is_a?(Array) ? s(*label) : label, tone, at] }.reject { |q| q[2].to_s.empty? }
      fixed, free = labels.partition { |x, y, l, _, at| box_of(x, y, l, at).t > frame[3] }
      fixed.each { |x, y, l, tone, at| lab(x, y, l, tone, at); taken << box_of(x, y, l, at) }
      free.each do |x, y, label, tone, at|
        box = box_of(x, y, label, at)
        # into the frame first
        x0 = [[0, frame[2] - box.r].min, frame[0] - box.l].max
        y0 = [[0, frame[3] - box.b].min, frame[1] - box.t].max
        start = box.shift(x0, y0)
        near = { :segs => hits[:segs], :dots => hits[:dots] }
        best = other = nil
        moves.each do |dx, dy|
          spot = start.shift(dx, dy)
          next if spot.l < frame[0] - 0.01 || spot.r > frame[2] + 0.01 || spot.t < frame[1] - 0.01 || spot.b > frame[3] + 0.01
          n = clashes(spot, near, taken)
          best = [n, spot, dx, dy] if best.nil? || n < best[0]
          next unless n.zero?
          # a free place on the same side of the lines is better than a nearer one past a line
          break if best && !past_a_line?(start, spot, hits[:segs]) && (other = [n, spot, dx, dy])
        end
        n, spot, dx, dy = other || best || [9, start, 0, 0]
        CROWDED << [@page, w, label, n] if n.positive?
        taken << spot
        t(x + x0 + dx, y + y0 + dy, label, ink(tone), at)
      end
    end
  end
end
