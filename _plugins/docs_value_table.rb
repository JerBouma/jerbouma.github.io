# frozen_string_literal: true

require "cgi"

# The table under the drawing of a Finance Toolkit metric page: every term of the formula in its colour, what
# it is and its value in the example. The terms are the color: of the page's entry in
# _data/docs_illustrations/, the values come from its numbers: (the worked formula), and names: gives the full
# name of every term that is a symbol, with the value after a | where the formula has it in another form:
#   names:
#     S: Stock price
#     t: Time to expiry | 1 year
# "-" leaves a term out whose value stands in the row of another one (Mkt - RF as one number).
# also: lists values that the example needs but the formula doesn't show ("Volatility of the stock | 20%").
module DocsValueTable
  module_function

  TOKEN = /\[([aogvyem]):((?:[^\[\]]|\[[^\]]*\])*)\]/.freeze

  def any?(ill)
    ill["color"] && !ill["numbers"].to_s.empty?
  end

  def terms(ill)
    ill["color"].to_h { |term, tone| [term.to_s, tone.to_s] }
  end

  # [term, tone] of every place in the formula, in its order
  def places(formula, ill)
    # as in the formula under it, a term is only looked for on the left when the right doesn't have it
    left, equals, right = formula.partition("=")
    there = terms(ill).reject { |k, c| DocsMetricPages.paint_terms(right, { k => c }) != right }
    marked = (there.any? ? DocsMetricPages.paint_terms(left, there) : left) + equals + DocsMetricPages.paint_terms(right, terms(ill))
    marked.to_enum(:scan, /\\class\{il-(\w)\}\{/).map do
      tone, from = Regexp.last_match(1), Regexp.last_match.end(0)
      depth = 1
      upto = from
      while depth.positive?
        depth += { "{" => 1, "}" => -1 }.fetch(marked[upto], 0)
        upto += 1
      end
      tex = marked[from...(upto - 1)]
      [terms(ill).keys.find { |k| k == tex || "\\text{#{k}}" == tex } || tex, tone]
    end
  end

  # { term => its values in the worked formula }. Terms that share a colour are told apart by their order
  def worked(formula, ill)
    found = ill["numbers"].scan(TOKEN).group_by(&:first).transform_values { |v| v.map(&:last) }
    places(formula, ill).group_by(&:last).each_with_object({}) do |(tone, list), all|
      values = found[tone] or next
      names = list.map(&:first)
      if names.uniq.size == 1
        all[names.first] = values.uniq
      elsif names.size == values.size
        names.zip(values).group_by(&:first).each { |n, pairs| all[n] = pairs.map(&:last).uniq }
      elsif names.uniq.size == values.size
        names.uniq.zip(values) { |n, v| all[n] = [v] }
      end
    end
  end

  def readable(value)
    value.gsub("\\%", "%").gsub("\\$", "$").gsub("{,}", ",").gsub(/\\[,;!]/, " ").strip
  end

  # [term or nil, tone, name, value], and what is missing
  def rows(formula, ill)
    given = ill["names"].to_h.transform_keys(&:to_s)
    found = worked(formula, ill)
    order = places(formula, ill).map(&:first).uniq
    list = terms(ill).sort_by { |term, _| order.index(term) || order.size }.map do |term, tone|
      word = term[/\A\\text\{([^{}]*)\}\z/, 1] || (term unless term.match?(/[\\_^{}(]/) || term.size < 3)
      name, value = (given[term] || word).to_s.split("|").map(&:strip)
      value ||= found[term]&.map { |v| readable(v) }&.then { |v| v.size > 4 ? "#{v.first(2).join(', ')}, ..., #{v.last}" : v.size > 1 ? "#{v[0..-2].join(', ')} and #{v.last}" : v.first }
      [word == term || word ? nil : term, tone, name, value]
    end
    list.reject! { |_, _, name, _| name == "-" } # a term that the row of another one covers
    list + Array(ill["also"]).map { |row| name, value = row.split("|").map(&:strip); [nil, "m", name, value] }
  end

  # about how many characters wide a symbol is drawn
  def width(term)
    term.gsub(/\\(?:left|right|text|operatorname|texttt|mathbb|hat|bar|tilde|lvert|rvert)\b/, "").gsub(/\\[a-zA-Z]+/, "x").gsub(/[{}_^\\ ]/, "").size
  end

  # a page with a term that has no name or value stops the build
  def html(formula, ill, page_key = nil)
    rows = rows(formula, ill)
    missing = rows.select { |_, _, name, value| name.to_s.empty? || value.to_s.empty? }.map { |term, _, name, _| term || name }
    raise "docs_illustrations: #{page_key} has no name or value for #{missing.join(', ')} (names:)" if page_key && missing.any?
    symbols = rows.any?(&:first)
    lines = rows.map do |term, tone, name, value|
      plain = value.to_s.match?(/[\\^_]/) ? "\\(#{CGI.escapeHTML(value)}\\)" : CGI.escapeHTML(value.to_s)
      # a wide symbol stands on a line of its own, and of a whole expression only the name is shown
      wide = term ? width(term) : 0
      symbol = symbols && wide <= 30 ? %(<span class="docs-ill-values__term il-#{tone}">#{"\\(#{CGI.escapeHTML(term)}\\)" if term}</span>) : ""
      %(<div#{' class="docs-ill-values__wide"' if wide.between?(10, 30)}>#{symbol}<dt#{%( class="il-#{tone}") if wide > 30}>#{CGI.escapeHTML(name.to_s)}</dt><dd class="il-#{tone}">#{plain}</dd></div>)
    end
    %(<dl class="docs-ill-values">#{lines.join}</dl>)
  end
end
