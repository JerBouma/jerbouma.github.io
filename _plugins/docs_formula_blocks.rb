# A documentation page that builds a result from several formulas (a valuation, a
# multi-step ratio) lists them one under the other, every one at full size. This turns
# every such run into one card: the results first, and folded under them the formulas
# they are built from, each with the name of what it calculates and the "Where ..."
# paragraph that explains the letters. A run of formulas that don't use each other
# (alternatives) is one card with all of them shown.
module DocsFormulaBlocks
  BLOCK = /\\\[(.+?)\\\]/m
  RUN = /(?:^\\\[(?:(?!\\\]).)+\\\][ \t]*\n+){2,}(?:<p>Where\b.*?<\/p>\s*\n)?/m
  LHS = /\A\s*\\text\{([^}]+)\}(?:_\{[^}]*\}|_\w)?\s*=(.*)\z/m

  def self.name_of(tex)
    tex[LHS, 1]
  end

  def self.rhs_of(tex)
    tex[LHS, 2].to_s
  end

  # does formula b use the result of a, as written or as its average?
  def self.uses?(b, a)
    name = name_of(a)
    !name.nil? && rhs_of(b).match?(/\\text\{(?:Average |Present Value of )?#{Regexp.escape(name)}s?\}/)
  end

  # [results, steps] of a run. A result uses other formulas and is used by none; the same name
  # twice (two variants) gives two results. A p-value is shown together with its statistic.
  def self.split(texs)
    used = ->(a) { texs.any? { |b| b != a && uses?(b, a) } }
    results = texs.select { |b| !used.(b) && texs.any? { |a| a != b && uses?(b, a) } }
    return [texs, []] if results.empty?
    results += texs.select { |a| results.any? { |b| name_of(b) == "P Value" && uses?(b, a) } }
    # a formula with the name of a result is a variant of it, and belongs next to it
    names = results.map { |t| name_of(t) }.compact
    results = texs.select { |t| results.include?(t) || names.include?(name_of(t)) }
    [results, texs - results]
  end

  def self.card(run)
    texs = run.scan(BLOCK).map { |m| m[0].strip }
    where = run[/<p>Where\b.*?<\/p>/m]
    return run if texs.size < 2
    results, steps_tex = split(texs)

    steps = steps_tex.each_with_index.map do |t, i|
      %(<li class="docs-formula__step"><span class="docs-formula__num">#{i + 1}</span><div><p class="docs-formula__name">#{name_of(t) || "Step #{i + 1}"}</p>\\[#{t}\\]</div></li>)
    end
    explained = where ? %(<div class="docs-formula__where">#{where}</div>) : ""
    out = +%(<div class="docs-formula">\n)
    out << %(<div class="docs-formula__final"><p class="docs-formula__label">#{results.size > 1 ? "Formulas" : "Formula"}</p>#{results.map { |t| "\\[#{t}\\]" }.join("\n")}</div>\n)
    if steps.empty?
      out << explained << "\n" if where
    else
      # folded until asked for; the "Where ..." paragraph explains the steps' letters, so it folds with them
      out << %(<details class="docs-formula__build"><summary>Built up from #{steps.size} #{steps.size == 1 ? "step" : "steps"}</summary><ol class="docs-formula__steps">#{steps.join}</ol>#{explained}</details>\n)
    end
    out << "</div>\n\n"
    out
  end

  def self.rewrite(html)
    return html unless html.include?("\\[")
    html.gsub(RUN) { |run| card(run) }
  end
end

Jekyll::Hooks.register [:pages, :documents], :post_convert do |doc|
  path = doc.respond_to?(:url) ? doc.url.to_s : ""
  next unless path.include?("/financetoolkit/docs") || path.include?("/financescenarios/docs")
  doc.content = DocsFormulaBlocks.rewrite(doc.content)
end
