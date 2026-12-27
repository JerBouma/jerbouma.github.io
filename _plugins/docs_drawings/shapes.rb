# frozen_string_literal: true

# Things that turn up in more than one drawing
module DocsIllustrations
  class Pen
    def barrel(x, y, wide, high, cls)
      path("M#{x} #{y - high}C#{x + wide * 0.36} #{y - high - 5} #{x + wide * 0.64} #{y - high - 5} #{x + wide} #{y - high}C#{x + wide * 1.1} #{y - high * 0.66} #{x + wide * 1.1} #{y - high * 0.33} #{x + wide} #{y}C#{x + wide * 0.64} #{y + 5} #{x + wide * 0.36} #{y + 5} #{x} #{y}C#{x - wide * 0.1} #{y - high * 0.33} #{x - wide * 0.1} #{y - high * 0.66} #{x} #{y - high}Z", cls)
      [0.27, 0.73].each { |k| line(x - wide * 0.05, y - high * k, x + wide * 1.05, y - high * k, "inner") }
    end

    def cloud(cx, cy, wide, cls)
      k = wide / 100.0
      path("M#{cx - 38 * k} #{cy + 18 * k}a#{17 * k} #{17 * k} 0 0 1 #{2 * k} #{-34 * k}a#{24 * k} #{24 * k} 0 0 1 #{45 * k} #{-8 * k}a#{20 * k} #{20 * k} 0 0 1 #{28 * k} #{42 * k}Z", cls)
    end

    def drop(x, y, high, cls)
      path("M#{x} #{y}C#{x + high * 0.18} #{y + high * 0.36} #{x + high * 0.36} #{y + high * 0.5} #{x + high * 0.36} #{y + high * 0.68}A#{high * 0.36} #{high * 0.34} 0 0 1 #{x - high * 0.36} #{y + high * 0.68}C#{x - high * 0.36} #{y + high * 0.5} #{x - high * 0.18} #{y + high * 0.36} #{x} #{y}Z", cls)
    end

    def home(x, y, wide, cls)
      shape([[x, y], [x, y - wide * 0.55], [x + wide / 2.0, y - wide], [x + wide, y - wide * 0.55], [x + wide, y]], cls)
      rect(x + wide * 0.4, y - wide * 0.32, wide * 0.2, wide * 0.32, "bg", 1)
    end

    def note(x, y, wide, high, cls, label = nil, size: 14)
      rect(x, y, wide, high, "bg", 4)
      rect(x, y, wide, high, cls, 4)
      rect(x + 5, y + 5, wide - 10, high - 10, "inner f-none", 3)
      circle(x + wide / 2.0, y + high / 2.0, high * 0.27, "inner")
      t(x + wide / 2.0, y + high / 2.0 + size * 0.36, label, "t", :mid, :size => size) if label
    end
  end
end
