# A documentation page that builds a result from several formulas (a valuation, a
# multi-step ratio) lists them one under the other, every one at full size. This turns
# such a run into one card: the final formula first, and under it the steps it is built
# from, each with the name of what it calculates and the "Where ..." paragraph that
# explains the letters. Only a run whose last formula uses the names of the earlier ones
# is changed; formulas that are alternatives of each other stay as they are.
module DocsFormulaBlocks
  BLOCK = /\\\[(.+?)\\\]/m
  RUN = /(?:^\\\[.+?\\\][ \t]*\n+){2,}(?:<p>Where\b.*?<\/p>\s*\n)?/m
  LHS = /\A\s*\\text\{([^}]+)\}(?:_\{[^}]*\}|_\w)?\s*=(.*)\z/m

  def self.name_of(tex)
    tex[LHS, 1]
  end

  def self.rhs_of(tex)
    tex[LHS, 2].to_s
  end

  def self.card(run)
    texs = run.scan(BLOCK).map { |m| m[0].strip }
    where = run[/<p>Where\b.*?<\/p>/m]
    return run if texs.size < 2
    names = texs[0..-2].map { |t| name_of(t) }
    final = texs.last
    # a build-up: the last formula uses the name of at least one earlier step
    return run unless names.compact.any? { |n| rhs_of(final).include?("\\text{#{n}}") }

    steps = texs[0..-2].each_with_index.map do |t, i|
      label = name_of(t)
      %(<li class="docs-formula__step"><span class="docs-formula__num">#{i + 1}</span><div><p class="docs-formula__name">#{label || "Step #{i + 1}"}</p>\\[#{t}\\]</div></li>)
    end
    title = name_of(final)
    out = +%(<div class="docs-formula">\n)
    out << %(<div class="docs-formula__final"><p class="docs-formula__label">Formula</p>\\[#{final}\\]</div>\n)
    out << %(<details class="docs-formula__build" open><summary>Built up from #{steps.size} steps</summary><ol class="docs-formula__steps">#{steps.join}</ol></details>\n)
    out << %(<div class="docs-formula__where">#{where}</div>\n) if where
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
