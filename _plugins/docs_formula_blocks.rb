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

  # does formula b use the result of a, as written or as its average?
  def self.uses?(b, a)
    name = name_of(a)
    !name.nil? && rhs_of(b).match?(/\\text\{(?:Average |Present Value of )?#{Regexp.escape(name)}s?\}/)
  end

  # [result, steps] when one formula is built from others in the run, otherwise nil. The result is
  # the one that uses others and is not used itself, wherever the docstring puts it; the same
  # name twice means alternatives, which stay as they are.
  def self.build_up(texs)
    names = texs.map { |t| name_of(t) }.compact
    return if names.uniq.size < names.size
    results = texs.select { |b| texs.any? { |a| a != b && uses?(b, a) } && texs.none? { |c| c != b && uses?(c, b) } }
    result = results.include?(texs.last) ? texs.last : (results.first if results.size == 1)
    return unless result
    # every other formula has to feed the result, directly or through another step; an
    # alternative that happens to sit in the same run must not be shown as one of its steps
    needed = [result]
    needed.each { |b| texs.each { |a| needed << a if !needed.include?(a) && uses?(b, a) } }
    [result, texs - [result]] if needed.size == texs.size
  end

  def self.card(run)
    texs = run.scan(BLOCK).map { |m| m[0].strip }
    where = run[/<p>Where\b.*?<\/p>/m]
    return run if texs.size < 2
    final, steps_tex = build_up(texs)
    return run unless final

    steps = steps_tex.each_with_index.map do |t, i|
      label = name_of(t)
      %(<li class="docs-formula__step"><span class="docs-formula__num">#{i + 1}</span><div><p class="docs-formula__name">#{label || "Step #{i + 1}"}</p>\\[#{t}\\]</div></li>)
    end
    title = name_of(final)
    out = +%(<div class="docs-formula">\n)
    out << %(<div class="docs-formula__final"><p class="docs-formula__label">Formula</p>\\[#{final}\\]</div>\n)
    # folded until asked for; the "Where ..." paragraph explains the steps' letters, so it folds with them
    explained = where ? %(<div class="docs-formula__where">#{where}</div>) : ""
    out << %(<details class="docs-formula__build"><summary>Built up from #{steps.size} #{steps.size == 1 ? "step" : "steps"}</summary><ol class="docs-formula__steps">#{steps.join}</ol>#{explained}</details>\n)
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
