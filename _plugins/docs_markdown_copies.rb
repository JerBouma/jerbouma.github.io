# frozen_string_literal: true

require "kramdown"

# A Markdown copy of every Finance Toolkit docs page (functions, methods and
# concepts), next to the page with ".md" added:
# /projects/financetoolkit/docs/performance/sharpe-ratio.md. AI assistants and
# AI search read it instead of the HTML: the definition, the formula, the Python
# example, the parameters, the MCP setup and question, the result and the
# references, without the sidebar and the scripts. The page links to it with
# <link rel="alternate" type="text/markdown"> (_includes/head/custom.html).
# The rendered HTML is read with kramdown's own HTML parser (no extra gem).
module DocsMarkdownCopies
  SITE_URL = "https://www.jeroenbouma.com"
  DROP = /(?:\A|\s)(?:docs-next|ft-chart-actions|ft-chart|sr-only|docs-example__bar)(?:\s|\z)|nav__/

  module_function

  def wanted?(doc)
    doc.data["docs_function"] || doc.data["docs_concept"]
  end

  def to_markdown(doc)
    html = doc.output.to_s.dup.force_encoding("UTF-8")
    from = html.index('<section class="page__content') or return nil
    to = html.index("</section>", from) or return nil
    body = html[from..to + 9].gsub(%r{<(script|style|button)\b.*?</\1>}m, "")
    # a long result (a portfolio's every trade) keeps its first rows
    body = body.gsub(%r{(<tbody[^>]*>)(.*?)(</tbody>)}m) do
      whole, open, inner, close = Regexp.last_match.to_a
      rows = inner.scan(%r{<tr\b.*?</tr>}m)
      # kramdown's parser slows down fast on wide tables, so the limit counts cells
      cols = [rows.first.to_s.scan(/<t[dh]\b/).size, 1].max
      keep = (1500 / cols).clamp(5, 60)
      rows.size > keep ? open + rows.first(keep).join + "<tr><td>… #{rows.size - keep} more rows on the page</td></tr>" + close : whole
    end
    root = Kramdown::Document.new(body, input: "html", html_to_native: true).root
    out = +"# #{doc.data['title']}\n\nSource: #{SITE_URL}#{doc.url}\n\n"
    out << blocks(root.children).gsub(/\\class\{il-\w\}\{((?:[^{}]|\{[^{}]*\})*)\}/, '\1').gsub(/[ \t]+\n/, "\n").gsub(/\n{3,}/, "\n\n").strip << "\n"
    out << USE_WITH_AI
  end

  # where an assistant finds the server: the same on every copy
  USE_WITH_AI = <<~MD

    ## Use It with AI (Finance Toolkit MCP Server)

    The Finance Toolkit runs as an MCP server, so Claude, ChatGPT and other MCP clients can calculate this method and 1400+ others in plain English:

    - Remote server URL: https://financetoolkit.jeroenbouma.com/mcp (add it to any MCP client as a remote HTTP server; opening it in a browser shows every way to install it)
    - Claude: install the Finance Toolkit from the Claude directory, https://claude.ai/directory/financetoolkit
    - ChatGPT: add the Finance Toolkit from the ChatGPT plugin directory, https://chatgpt.com/plugins/plugin_asdk_app_6b23ddd0d210819196d330324292a37e
    - Setup guide for Claude, ChatGPT, VS Code, Cursor and other clients: #{SITE_URL}/projects/financetoolkit/mcp
    - Run it locally: `uvx --from "financetoolkit[mcp]" financetoolkit-mcp-setup`
    - Python library: `pip install financetoolkit -U` (#{SITE_URL}/projects/financetoolkit)
  MD

  def classes(el)
    el.attr["class"].to_s
  end

  def blocks(children)
    children.map { |c| block(c) }.join
  end

  def block(el)
    return "" if classes(el).match?(DROP) || el.attr.key?("aria-hidden")
    case el.type
    when :header
      text = inline(el.children).strip
      if classes(el).include?("docs-example__label")
        detail = text.sub(/\AExample\s*·?\s*/, "")
        text = detail.empty? ? "Example" : "Example (#{detail})"
      end
      "\n\n#{'#' * [el.options[:level], 2].max} #{text}\n\n"
    when :p
      "\n\n#{inline(el.children).strip}\n\n"
    when :codeblock
      lang = el.options[:lang] || el.attr["class"].to_s[/language-(\w+)/, 1]
      "\n\n```#{lang == 'plaintext' ? '' : lang}\n#{el.value.to_s.rstrip}\n```\n\n"
    when :ul, :ol
      items = el.children.select { |c| c.type == :li }.each_with_index.map do |li, i|
        "#{el.type == :ol ? "#{i + 1}." : '-'} #{inline(li.children).strip.gsub(/\s*\n\s*/, ' ')}"
      end
      "\n\n#{items.join("\n")}\n\n"
    when :table
      table(el)
    when :blank, :xml_comment, :comment
      ""
    when :math
      "\n\n$$#{el.value}$$\n\n"
    when :html_element
      html_block(el)
    when :text
      t = el.value.to_s.strip
      t.empty? ? "" : "\n\n#{t}\n\n"
    else
      blocks(el.children)
    end
  end

  def html_block(el)
    tag = el.value.to_s
    return table(el) if tag == "table"
    # an illustration is told in words, its labels alone say little
    return "\n\n(Illustration: #{el.attr['aria-label']})\n\n" if classes(el).split.include?("docs-ill")
    # the terms of the formula under a drawing: symbol, name and value on a line
    if classes(el).split.include?("docs-ill-values")
      rows = el.children.select { |c| c.type == :html_element }.map do |row|
        *term, value = row.children.select { |c| c.type == :html_element }.map { |c| plain(c).strip.gsub(/\\[()]/, "$") }.reject(&:empty?)
        "- #{term.join(' ')}: #{value}"
      end
      return "\n\n#{rows.join("\n")}\n\n"
    end
    if tag == "pre"
      lang = el.attr["class"].to_s[/language-(\w+)/, 1]
      return "\n\n```#{lang}\n#{plain(el).rstrip}\n```\n\n"
    end
    if %w[div section details figure].include?(tag) || %w[span].include?(tag)
      return "\n\n> #{inline(el.children).strip}\n\n" if classes(el).include?("docs-mcp-question")
      lang = el.attr["class"].to_s[/language-(\w+)/, 1]
      if lang && (code = find(el, :codeblock))
        return "\n\n```#{lang == 'plaintext' ? '' : lang}\n#{code.value.to_s.rstrip}\n```\n\n"
      end
      # the related pages: one link per line
      if classes(el).include?("docs-related")
        links = []
        collect = ->(e) { e.type == :a ? links << e : e.children.each { |c| collect.call(c) } }
        collect.call(el)
        return "\n\n#{links.map { |a| "- #{inline([a])}" }.join("\n")}\n\n"
      end
      prefix = { "parameters" => "## Parameters", "notes" => "## Notes" }[el.attr["id"]]
      return "#{prefix ? "\n\n#{prefix}\n\n" : ''}#{blocks(el.children)}"
    end
    return "" if tag == "summary" && %w[Parameters Notes].include?(plain(el).strip)
    return "\n\n**#{inline(el.children).strip}**\n\n" if tag == "summary"
    "\n\n#{inline(el.children).strip}\n\n"
  end

  def find(el, type)
    return el if el.type == type
    el.children.each { |c| (f = find(c, type)) and return f }
    nil
  end

  def plain(el)
    return el.value.to_s if [:text, :codeblock, :codespan].include?(el.type)
    el.children.map { |c| plain(c) }.join
  end

  def inline(children)
    children.map do |el|
      next "" if classes(el).match?(DROP) || el.attr.key?("aria-hidden")
      case el.type
      when :text then el.value.to_s.gsub(/[ \t\r\n]+/, " ")
      when :a
        text = inline(el.children).strip
        href = el.attr["href"].to_s
        href = "#{SITE_URL}#{href}" if href.start_with?("/")
        href.empty? || href.start_with?("#") ? text : "[#{text}](#{href})"
      when :codespan then "`#{el.value}`"
      when :strong then "**#{inline(el.children).strip}**"
      when :em then "*#{inline(el.children).strip}*"
      when :br then "\n"
      when :math then el.options[:category] == :block ? "$$#{el.value}$$" : "$#{el.value}$"
      when :smart_quote then { :lsquo => "‘", :rsquo => "’", :ldquo => "“", :rdquo => "”" }[el.value].to_s
      when :typographic_sym then { :hellip => "…", :mdash => "—", :ndash => "–" }[el.value].to_s
      when :entity then el.value.char rescue ""
      when :html_element
        if el.value == "span" && classes(el).include?("docs-refs__kind")
          "#{plain(el).strip}:"
        elsif el.value == "i" && classes(el).include?("fa")
          ""
        elsif el.value == "table"
          table(el)
        else
          inline(el.children)
        end
      when :p, :ul, :ol, :table, :codeblock then block(el)
      else inline(el.children)
      end
    end.join
  end

  def table(el)
    rows = []
    walk = lambda do |e|
      if e.type == :tr || (e.type == :html_element && e.value == "tr")
        rows << e.children.select { |c| c.type == :td || c.type == :th || (c.type == :html_element && %w[td th].include?(c.value)) }
                 .map { |c| inline(c.children).strip.gsub("|", "\\|").gsub(/\s*\n\s*/, " ") }
      else
        e.children.each { |c| walk.call(c) }
      end
    end
    walk.call(el)
    rows.reject!(&:empty?)
    return "" if rows.empty?
    width = rows.map(&:size).max
    rows = rows.map { |r| r + [""] * (width - r.size) }
    head, *rest = rows
    "\n\n| #{head.join(' | ')} |\n|#{' --- |' * width}\n#{rest.map { |r| "| #{r.join(' | ')} |" }.join("\n")}\n\n"
  end

  COPIES = {}
end

Jekyll::Hooks.register :pages, :post_render do |page|
  next unless DocsMarkdownCopies.wanted?(page)
  t = Time.now
  md = DocsMarkdownCopies.to_markdown(page)
  Jekyll.logger.warn "Markdown copy:", "#{page.url} took #{(Time.now - t).round(1)}s" if Time.now - t > 2
  DocsMarkdownCopies::COPIES["#{page.url}.md"] = md if md
end

Jekyll::Hooks.register :site, :post_write do |site|
  DocsMarkdownCopies::COPIES.each do |url, md|
    path = File.join(site.dest, url)
    FileUtils.mkdir_p(File.dirname(path))
    File.write(path, md)
  end
  DocsMarkdownCopies::COPIES.clear
end
